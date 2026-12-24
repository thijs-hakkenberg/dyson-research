/**
 * Runs the website's own simulators, unchanged, and stores what they give (A-024, CI-51).
 * Started by rerun_browser_simulators.sh, which bundles it against a checkout of the website.
 * usage: node bundle.mjs <part> <outdir>     parts: dynamics depots coordination orbit
 */
import { writeFileSync } from 'node:fs';
import { join } from 'node:path';
import { runSwarmDynamicsMonteCarlo, DEFAULT_SWARM_DYNAMICS_CONFIG } from '$lib/services/simulation/swarm-dynamics/monte-carlo';
import { DepotLogisticsSimulator } from '$lib/services/simulation/depot-logistics/discrete-event-sim';
import { DEFAULT_DEPOT_LOGISTICS_CONFIG } from '$lib/services/simulation/depot-logistics/monte-carlo';
import { SwarmCoordinationSimulator } from '$lib/services/simulation/swarm-coordination/discrete-event-sim';
import { DEFAULT_SWARM_COORDINATION_CONFIG } from '$lib/services/simulation/swarm-coordination/monte-carlo';
import { calculateBandwidthRequirement, calculateCommunicationOverhead } from '$lib/services/simulation/swarm-coordination/message-passing';
import { estimateBottleneckThreshold } from '$lib/services/simulation/swarm-coordination/topology';
import { runOrbitalTradeMonteCarlo, DEFAULT_ORBITAL_TRADE_CONFIG } from '$lib/services/simulation/orbital-trade/monte-carlo';
import { ORBITAL_LOCATIONS, calculateTransferDeltaV } from '$lib/services/simulation/orbital-trade/delta-v-calculator';

const SEED = 20261224;
const [part, outdir] = process.argv.slice(2);
const quant = (v: number[]) => {
	const s = [...v].sort((a, b) => a - b);
	const q = (p: number) => s[Math.min(s.length - 1, Math.floor(p * s.length))];
	return { n: s.length, mean: s.reduce((a, b) => a + b, 0) / s.length, p10: q(0.1), p50: q(0.5), p90: q(0.9) };
};
const save = (x: unknown) => {
	const f = join(outdir, `${part}.json`);
	writeFileSync(f, JSON.stringify(x, null, 1) + '\n');
	console.log(f);
};

async function dynamics() {
	const runs = 2000; // the page used 100
	const base = { ...DEFAULT_SWARM_DYNAMICS_CONFIG, collectorMassKg: 1850, swarmSize: 10, simulationYears: 1, seed: SEED };
	// The swarm size only sets how long the run takes: none of the numbers stored here depends on it (checked below).
	const check = [];
	for (const n of [10, 1000]) check.push({ swarm: n, collision: (await runSwarmDynamicsMonteCarlo({ ...base, swarmSize: n, interUnitSpacingM: 5000 }, 100)).result.collisionProbPerUnitYear });
	const spacing = [];
	for (const [area, mass] of [[100, 50], [1000, 185], [10000, 1850], [10000, 500]])
		for (const au of [0.5, 0.7, 1.0])
			for (const m of [1000, 2000, 5000]) {
				const o = await runSwarmDynamicsMonteCarlo({ ...base, collectorAreaM2: area, collectorMassKg: mass, orbitalDistanceAU: au, interUnitSpacingM: m }, runs);
				spacing.push({ area, mass, au, spacing_m: m, collision_per_unit_year: o.result.collisionProbPerUnitYear, spacing_for_1e6_m: o.result.safeSpacingM, close_velocity_ms: o.result.velocityUncertaintyMs });
			}
	const keeping = [];
	for (const [area, mass] of [[10000, 1850], [10000, 500], [100, 50]])
		for (const au of [0.3, 0.5, 0.7, 1.0]) {
			const o = await runSwarmDynamicsMonteCarlo({ ...base, collectorAreaM2: area, collectorMassKg: mass, orbitalDistanceAU: au }, runs);
			keeping.push({ area, mass, au, needed_ms_year: o.result.requiredDeltaVPerYear, light_pressure_ms_year: o.result.srpDeltaVPerYear, authority: o.result.srpControlAuthority, sufficient_pct: o.result.srpSufficientPct });
		}
	save({ runs, seed: SEED, check, spacing, keeping });
}

function depots() {
	const count = [50_000, 100_000, 150_000, 200_000, 500_000].map((km) => {
		const s: any = new DepotLogisticsSimulator({ ...DEFAULT_DEPOT_LOGISTICS_CONFIG, depotSpacingKm: km, swarmSizeMillions: 1e-9, inspectorCount: 0, servicerCount: 0, simulationDays: 1, seed: SEED });
		return { spacing_km: km, depots: s.state.depots.size };
	});
	// Full fleet of the page (20,000 + 2,000 drones), a full year, but few failures: 2% of 5,000 units instead of 10 million.
	// The code compares every failure with every depot, so the page's own case would take weeks. Fewer failures means no
	// queues, so the repair times are the best the simulator can give.
	const runs = [];
	for (const km of [150_000, 200_000, 500_000]) {
		const t0 = Date.now();
		const reps = [];
		for (let i = 0; i < 3; i++) {
			const s = new DepotLogisticsSimulator({ ...DEFAULT_DEPOT_LOGISTICS_CONFIG, depotSpacingKm: km, swarmSizeMillions: 0.005, inspectorCount: 20_000, servicerCount: 2_000, simulationDays: 365, seed: SEED + i });
			const { config, depotStats, ...r } = s.run();
			reps.push(r);
		}
		runs.push({ spacing_km: km, seconds: (Date.now() - t0) / 1000, reps });
		console.log(km, runs.at(-1)!.seconds);
	}
	save({ seed: SEED, count, runs });
}

function coordination() {
	const base = { ...DEFAULT_SWARM_COORDINATION_CONFIG, seed: SEED };
	const formula = [];
	for (const topology of ['centralized', 'hierarchical', 'mesh'] as const)
		for (const n of [100, 1000, 10_000, 50_000, 100_000, 1_000_000])
			formula.push({ topology, nodes: n, overhead_pct: calculateCommunicationOverhead(calculateBandwidthRequirement(topology, n, 100, 10), 1, n), bottleneck_nodes: estimateBottleneckThreshold(topology, 100, 1) });
	// as shipped: 100 nodes, 5 days, 10 runs. `reached_s` is the simulated time at which the event limit stops the run.
	const shipped = [];
	for (const h of [1, 6, 24, 48, 168]) {
		const r = [];
		for (let i = 0; i < 10; i++) {
			const s: any = new SwarmCoordinationSimulator({ ...base, nodeCount: 100, simulationDays: 5, coordinatorDutyCycleHours: h, seed: SEED + i });
			const o = s.run();
			let last = 0;
			for (const c of s.state.network.clusters) last = Math.max(last, c.lastHandoffTime);
			r.push({ variance: o.powerVariancePercent, availability: o.coordinatorAvailabilityPercent, overhead: o.communicationOverheadPercent, last_handoff_s: last });
		}
		const s: any = new SwarmCoordinationSimulator({ ...base, nodeCount: 100, simulationDays: 5, coordinatorDutyCycleHours: h });
		const p = s.processEvent.bind(s);
		let reached = 0;
		s.processEvent = (e: any) => { reached = e.time; p(e); };
		s.run();
		shipped.push({ duty_h: h, simulated_s: 5 * 86400, reached_s: reached, power_variance: quant(r.map((x) => x.variance)), availability: quant(r.map((x) => x.availability)), overhead: quant(r.map((x) => x.overhead)), last_handoff_s: Math.max(...r.map((x) => x.last_handoff_s)) });
	}
	// the same code driven past its event limit, without the state messages, which touch neither power nor handover
	const complete = [];
	for (const h of [1, 6, 24, 48, 168]) {
		const r = [];
		for (let i = 0; i < 100; i++) {
			const orig = (SwarmCoordinationSimulator.prototype as any).scheduleStateSyncEvents;
			(SwarmCoordinationSimulator.prototype as any).scheduleStateSyncEvents = () => {};
			const s: any = new SwarmCoordinationSimulator({ ...base, nodeCount: 100, simulationDays: 365, coordinatorDutyCycleHours: h, seed: SEED + i });
			(SwarmCoordinationSimulator.prototype as any).scheduleStateSyncEvents = orig;
			const o = s.run();
			r.push(o);
		}
		complete.push({ duty_h: h, power_variance: quant(r.map((x) => x.powerVariancePercent)), availability: quant(r.map((x) => x.coordinatorAvailabilityPercent)), failed_handoffs: quant(r.map((x) => x.failedHandoffs)) });
	}
	save({ seed: SEED, formula, shipped, complete });
}

async function orbit() {
	const cfg = { ...DEFAULT_ORBITAL_TRADE_CONFIG, seed: SEED };
	const show = (o: any) => ({ recommendation: o.recommendation, robust: o.robustParetoFrontier, stats: o.locationStats.map((s: any) => ({ location: s.location, score: s.meanScore, sd: s.stdDevScore, recommended: s.recommendationFrequency })) });
	const table = Object.values(ORBITAL_LOCATIONS).map((l) => ({ id: l.id, from_leo_kms: l.deltaVFromEarth, latency_min: l.commLatencyMinutes, to_1au_kms: calculateTransferDeltaV(l.id, 'helio_1au') }));
	const shipped = show(await runOrbitalTradeMonteCarlo(cfg, 5000));
	const right: Record<string, number> = JSON.parse(process.env.CORRECTED ?? '{}');
	for (const [k, v] of Object.entries(right)) (ORBITAL_LOCATIONS as any)[k].deltaVFromEarth = v;
	const corrected = Object.keys(right).length ? show(await runOrbitalTradeMonteCarlo(cfg, 5000)) : null;
	save({ runs: 5000, seed: SEED, table, shipped, corrected_input: right, corrected });
}

await ({ dynamics, depots, coordination, orbit } as Record<string, () => unknown>)[part]();
