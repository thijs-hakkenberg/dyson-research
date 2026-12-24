// Runs the website's local-production simulator unchanged, with its default and with equal yearly output (A-029).
// SITE=<website checkout>; $SITE/node_modules/.bin/esbuild rerun_isru_simulator.ts --bundle --platform=node --format=esm --alias:\$lib=$SITE/src/lib --outfile=/tmp/b.mjs && node /tmp/b.mjs
import { DEFAULT_ISRU_ECONOMICS_CONFIG as D } from '$lib/services/simulation/isru-economics/monte-carlo';
import { sampleParameters, calculateEarthTrajectoryWithUncertainty as E, calculateISRUTrajectoryWithUncertainty as I, findCrossoverPointDetailed as X } from '$lib/services/simulation/isru-economics/cost-model';
import { SeededRandom } from '$lib/services/simulation-core';
for (const [n,c] of [['default',{}],['earth 500/yr',{earthProductionRatePerYear:500}],['earth 500/yr, r=0',{earthProductionRatePerYear:500,discountRate:0}],['earth 500/yr, first unit 22.5M',{earthProductionRatePerYear:500,firstUnitManufacturingCost:22.5e6}],['default, first unit 22.5M',{firstUnitManufacturingCost:22.5e6}]] as any){
 const cfg={...D,...c}; const x:number[]=[]; const N=300;
 let ye=0,yi=0;
 for(let i=0;i<N;i++){const p=sampleParameters(cfg,new SeededRandom(1000+i*7919));const e=E(cfg,p),s=I(cfg,p);ye=e.length;yi=s.length;const r=X(e,s);if(r)x.push(r.unitCount)}
 x.sort((a,b)=>a-b);const q=(f:number)=>x[Math.floor(f*x.length)];console.log(n,'crossover %',(100*x.length/N).toFixed(0),q(.1),q(.5),q(.9),'years to 10,000 units earth',ye,'local',yi)}
