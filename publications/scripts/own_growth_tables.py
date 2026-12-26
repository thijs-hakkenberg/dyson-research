"""Takes the few numbers own_growth_model.py needs out of the large BEA workbooks (A-053). Needs openpyxl and the files named below in one folder:
  https://apps.bea.gov/industry/iTables%20Static%20Files/AllTablesIO.zip   (unpacked: use and make tables after redefinitions, summary level)
  https://apps.bea.gov/national/FA2004/Details/xls/detailnonres_{stk1,inv1}.xlsx   (current-cost net stock and yearly investment by industry and asset)
  python own_growth_tables.py <folder>
"""
import gzip
import json
import sys
from pathlib import Path

OUT = Path(__file__).parent.parent / "data" / "own-growth" / "bea-extract.json.gz"
YEARS = [str(y) for y in range(1997, 2024)]
FA = {  # fixed-asset code -> input-output code, where they differ in more than trailing zeros
    "110C": "111CA", "113F": "113FF", "2110": "211", "2120": "212", "2130": "213", "2211": "22", "2212": "22", "2213": "22", "2300": "23",
    "336M": "3361MV", "336O": "3364OT", "3380": "339", "3390": "339", "3110": "311FT", "3120": "311FT", "313T": "313TT", "315A": "315AL",
    "4210": "42", "4220": "42", "442R": "4A0", "487S": "487OS", "5310": "ORE", "5320": "532RL", "5500": "55", "6100": "61", "8100": "81",
    "5210": "521CI", "5221": "521CI", "5223": "521CI", "5229": "521CI", "524A": "524", "5243": "524", "622H": "622", "711A": "711AS", "5411": "5411", "5415": "5415", "5412": "5412OP",
}


def num(v):
    return float(v) if isinstance(v, (int, float)) else 0.0


def matrix(book, year, head=6):
    R = list(book[year].iter_rows(values_only=True))
    codes, names = R[head - 1], R[head]
    cols = {str(c): j for j, c in enumerate(codes) if c}
    rows = {str(r[0]): r for r in R[head + 1:] if r[0] and len(str(r[0])) < 8}
    total = next(r for r in R if r[1] == "Total Industry Output") if any(r[1] == "Total Industry Output" for r in R) else None
    return cols, rows, total, {str(c): n for c, n in zip(codes, names) if c}


def main(folder):
    import openpyxl
    folder, out = Path(folder), {"years": {}}
    use = openpyxl.load_workbook(folder / "IOUse_After_Redefinitions_PRO_1997-2023_Summary.xlsx", read_only=True)
    make = openpyxl.load_workbook(folder / "IOMake_After_Redefinitions_PRO_1997-2023_Summary.xlsx", read_only=True)
    for y in YEARS:
        uc, ur, tot, names = matrix(use, y)
        mc, mr, _, _ = matrix(make, y)
        ind = [c for c in uc if c in mr]
        com = [c for c in ur if c in mc and not c.startswith("V")]
        out["industries"], out["commodities"], out["names"] = ind, com, {c: names[c] for c in ind}
        out["years"][y] = dict(use=[[num(ur[c][uc[i]]) for i in ind] for c in com], make=[[num(mr[i][mc[c]]) for c in com] for i in ind],
                               output=[num(tot[uc[i]]) for i in ind], wages=[num(ur["V001"][uc[i]]) for i in ind],
                               equipment=[num(ur[c][uc["F02E"]]) for c in com], structures=[num(ur[c][uc["F02S"]]) for c in com])
    import re
    for key, file in (("stock", "stk.xlsx"), ("invest", "inv.xlsx")):
        w = openpyxl.load_workbook(folder / file, read_only=True)     # the sheets hold formulas that point to the sheet Datasets
        data = list(w["Datasets"].iter_rows(values_only=True))
        res = {}
        for s in w.sheetnames:
            if s in ("readme", "Datasets"):
                continue
            R = list(w[s].iter_rows(values_only=True))
            h = [str(c) for c in R[5]]
            tab = res.setdefault(FA.get(s, s.rstrip("0")), {"equipment": {}, "structures": {}})
            for r in R[6:]:
                name = str(r[0] or "").strip().lower()
                if name in tab:
                    for y in h[2:]:
                        if int(y) >= 1965:
                            col, line = re.fullmatch(r"=Datasets!([A-Z]+)(\d+)", r[h.index(y)]).groups()
                            tab[name][y] = tab[name].get(y, 0) + num(data[int(line) - 1][openpyxl.utils.column_index_from_string(col) - 1])
        out[key] = res
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_bytes(gzip.compress(json.dumps(out).encode(), mtime=0))
    miss = [i for i in out["industries"] if i not in out["stock"]]
    print("industries", len(out["industries"]), "without stock:", miss, "unused stock:", [k for k in out["stock"] if k not in out["industries"]], OUT.stat().st_size)


if __name__ == "__main__":
    main(sys.argv[1])
