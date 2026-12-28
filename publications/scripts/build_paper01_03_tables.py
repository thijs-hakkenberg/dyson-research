"""Numbers and tables for Paper 01 version AQ and Paper 03 version O, written from the stored rechecks (A-043)."""
import json
from pathlib import Path

PUB = Path(__file__).resolve().parents[1]
P1, P3 = PUB / "drafts/01-isru-economic-crossover", PUB / "drafts/03-multi-model-ai-consensus"
CASES = [("paper", "Own dates, spacecraft price (version AP)"), ("equal dates", "Equal dates, spacecraft price"),
         ("truss price on Earth, own dates", "Own dates, truss price"),
         ("equal dates and truss price", "Equal dates, truss price (headline)"),
         ("equal dates, both routes spacecraft-class", "Equal dates, both routes at spacecraft price"),
         ("equal dates and truss price, r=3%", "Headline at 3\\% discount rate"),
         ("equal dates, truss price, Earth learning 0.90", "Headline, slower learning on Earth (0.90)"),
         ("equal dates and truss price, capital x0.5", "Headline, capital $\\times$0.5"),
         ("equal dates and truss price, capital x0.2", "Headline, capital $\\times$0.2"),
         ("equal dates and truss price, capital x0.1", "Headline, capital $\\times$0.1")]


def macro(d):
    return "".join(f"\\newcommand{{\\{k}}}{{{v}}}\n" for k, v in d.items())


def paper01():
    r = json.loads((PUB / "data/paper01-recheck/results.json").read_text())
    c, size = r["cases"], r["plant_size"]
    rows = []
    for key, name in CASES:
        x = c[key]
        lo, mid, hi = x["isru_over_earth_at_20000"]
        rows.append(f"{name} & {x['crossover_pct']:.1f} & {x['crossover_by_20000_pct']:.1f} & {mid:.2f} ({lo:.2f}--{hi:.2f}) \\\\")
    plant = []
    for f in (1, 10, 100):
        v = [size[f"{p} price, output x{f}, capital ~ output^{e}"] for p in ("spacecraft-class", "truss") for e in ("0.6", "1.0")]
        plant.append(f"$\\times${f} & " + " & ".join(f"{x:.0f}" for x in v) + " \\\\")
    h, rank = c["equal dates and truss price"], r["rank_correlation_of_ratio"]["equal dates and truss price"]
    m = macro({"Hpct": f"{h['crossover_pct']:.1f}", "Hratio": f"{h['isru_over_earth_at_20000'][1]:.1f}",
               "Hlo": f"{h['isru_over_earth_at_20000'][0]:.1f}", "Hhi": f"{h['isru_over_earth_at_20000'][2]:.1f}",
               "Oldpct": f"{c['paper']['crossover_pct']:.1f}", "Datespct": f"{c['equal dates']['crossover_pct']:.1f}",
               "Trusspct": f"{c['truss price on Earth, own dates']['crossover_pct']:.1f}",
               "RankK": f"{rank['K']:.2f}", "RankL": f"{rank['LR_E']:.2f}", "Draws": f"{r['n']:,}".replace(",", "{,}")})
    return {P1 / "tables/aq_numbers.tex": m, P1 / "tables/aq_cases.tex": "\n".join(rows) + "\n",
            P1 / "tables/aq_plant.tex": "\n".join(plant) + "\n"}


def paper03():
    r = json.loads((PUB / "data/paper03-recount/results.json").read_text())
    p, ci, b = r["counts"]["paper"], r["conclusion_input"]["paper"], r["baselines"]
    rows = []
    for v, n in (("claude", "Claude"), ("gemini", "Gemini"), ("gpt", "GPT")):
        x = p["by_voter"][v]
        rows.append(f"{n} & {x['total']} & {x['approve']} & {x['neutral']} & {x['reject']} & {100*x['approve_share']:.0f} & "
                    f"{100*x['self_approve_share']:.0f} & {100*x['peer_approve_share']:.0f} & "
                    f"{p['stored_winners'].get(v, 0)} & {p['winners_without_ties'].get(v, 0)} & {p['winners_if_list_reversed'][v]} \\\\")
    names = {"decision_tfidf_cosine": "Decision sentences", "heading_jaccard": "Headings", "keyword_jaccard": "Key words",
             "ngram_tfidf_cosine": "Word groups", "tech_param_jaccard": "Technical parameters", "tfidf_cosine": "Whole text"}
    sim = []
    for k, n in names.items():
        s = r["similarity"][k]
        q = s["same_questions"]
        sim.append(f"{n} & {s['as_printed']['delta']:+.3f} & {q['delta']:+.3f} & {q['ci95'][0]:+.3f} to {q['ci95'][1]:+.3f} \\\\")
    trials = [f"{q} & {t['mean_rounds']:.1f} & {100*t['round1_stability']:.0f} & {100*t['last_stability']:.0f} & {t['unanimous']}/5 & "
              f"{100*t['approve_mean']:.0f} \\\\" for q, t in r["trials"]["per_question"].items()]
    d = b["same_15_questions"]
    m = macro({"Votes": p["total"], "App": p["approve"], "Neu": p["neutral"], "Rej": p["reject"], "Rounds": p["rounds"],
               "Tied": p["rounds_with_tie_at_top"], "TiedPct": f"{100*p['rounds_with_tie_at_top']/p['rounds']:.0f}",
               "SelfPct": f"{100*p['self_approve_share']:.0f}", "PeerPct": f"{100*p['peer_approve_share']:.0f}",
               "Corr": f"{p['self_peer_r']:.2f}", "CorrP": f"{p['self_peer_p']:.2f}", "MeanRounds": f"{p['mean_rounds']:.1f}",
               "OnlyClaude": ci["only_claude"], "LastTied": ci["last_round_tied"], "BadBallots": p["parse_failure_ballots"],
               "FewerWords": f"{100*(1-d['deliberation']['wordCount']/d['aggregation']['wordCount']):.0f}"})
    return {P3 / "tables-o/numbers.tex": m, P3 / "tables-o/votes.tex": "\n".join(rows) + "\n",
            P3 / "tables-o/similarity.tex": "\n".join(sim) + "\n", P3 / "tables-o/trials.tex": "\n".join(trials) + "\n"}


if __name__ == "__main__":
    for path, text in {**paper01(), **paper03()}.items():
        path.parent.mkdir(exist_ok=True)
        path.write_text(text)
        print(path.relative_to(PUB))
