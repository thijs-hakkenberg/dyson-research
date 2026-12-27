"""Takes the numbers for growth_history_model.py (A-054) out of downloaded files. Needs openpyxl.
  ind/stk2.xlsx, ind/inv2.xlsx   https://apps.bea.gov/national/FA2004/Details/xls/detailnonres_{stk2,inv2}.xlsx   (quantities)
  ind/IOUse_Before_Redefinitions_PRO_{1947-1962,1963-1996}_Summary.xlsx   https://apps.bea.gov/industry/xls/io-annual/
  fred/<naics>.csv, util/<naics>.csv (use of capacity), go/fred_IPMANSICS.csv   https://fred.stlouisfed.org (Federal Reserve G.17, output index)
  python growth_history_tables.py <folder>
"""
import csv, gzip, json, re, sys
from pathlib import Path
from own_growth_tables import num

OUT = Path(__file__).parent.parent / "data" / "growth-history" / "extract.json.gz"
MFG = ["3210", "3270", "3310", "3320", "3330", "3340", "3350", "336M", "336O", "3370", "3380", "3390", "3110", "3120", "313T", "315A", "3220", "3230", "3240", "3250", "3260"]


def sheet(w, data, s, col_of):
    R = list(w[s].iter_rows(values_only=True))
    h = [str(c) for c in R[5]]
    for r in R[6:]:
        name = str(r[0] or "").strip().lower()
        if name in ("equipment", "structures"):
            out = {}
            for y in h[2:]:
                m = re.fullmatch(r"=Datasets!([A-Z]+)(\d+)", str(r[h.index(y)]))
                if m:
                    out[y] = num(data[int(m[2]) - 1][col_of(m[1]) - 1])
            yield name, out


def main(folder):
    import openpyxl
    folder, res = Path(folder), {}
    for key in ("stk2", "inv2"):
        w = openpyxl.load_workbook(folder / "ind" / f"{key}.xlsx", read_only=True)
        data = list(w["Datasets"].iter_rows(values_only=True))
        res[key + "_title"] = str(next(iter(w["3330"].iter_rows(min_row=2, max_row=3, values_only=True)))[0])
        res[key] = {s: dict(sheet(w, data, s, openpyxl.utils.column_index_from_string)) for s in MFG}
    yearly = lambda f: {y: sum(v) / len(v) for y, v in group(f).items() if len(v) == 12}
    def group(f):
        g = {}
        for r in list(csv.reader(open(f)))[1:]:
            if r[1] not in (".", ""):
                g.setdefault(r[0][:4], []).append(float(r[1]))
        return g
    res["output"] = {p.stem: yearly(p) for p in sorted((folder / "fred").glob("*.csv"))}
    res["output"]["manufacturing"] = yearly(folder / "go" / "fred_IPMANSICS.csv")
    res["use_of_capacity"] = {p.stem: yearly(p) for p in sorted((folder / "util").glob("*.csv"))}
    OUT.write_bytes(gzip.compress(json.dumps(res).encode(), mtime=0))
    print(res["stk2_title"], "|", res["inv2_title"], OUT.stat().st_size)


if __name__ == "__main__":
    main(sys.argv[1])
