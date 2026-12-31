"""Draw page 01's HTML panel without Power BI, check it against HTML Content Secure's published
rules, and write the DAX that checks the live model.

    python etl/html_panels_preview.py [out.html] [state, such as "FY2018"]

The figures are worked out in pandas from data/, for every year and channel choice and for clicks
on a category, a region and a month, then put through the templates the measure uses.
etl/checks/verify_html_panels.dax asks the model whether its measure returns exactly that text.
"""

from __future__ import annotations

import sys
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path

import pandas as pd

import milestone_html as mh
from html_panels import LONGEST, PROFIT_CSS, PROFIT_MEASURE, T
from milestone_html import fill

ROOT = Path(__file__).resolve().parents[1]
PERIODS = {"FY2018": "FY2018 (Jul 2017 to Jun 2018).", "FY2019": "FY2019 (Jul 2018 to Jun 2019).",
           "FY2020": "FY2020 (Jul 2019 to 15 Jun 2020)."}


def rounded(x: float, places: int = 0) -> str:
    n = Decimal(str(round(float(x), 9))).quantize(Decimal(1).scaleb(-places), ROUND_HALF_UP)
    return str(abs(n) if n == 0 else n)


def pounds(v: float) -> str:
    v = abs(v)
    return "£" + (rounded(v / 1e6, 1) + "m" if v >= 999500 else rounded(v / 1e3) + "k" if v >= 999.5 else rounded(v))


def panel(f: pd.DataFrame, every: float, period: str) -> str:
    g = f.groupby("Channel").agg(S=("SalesAmount", "sum"), C=("TotalProductCost", "sum"))
    g = g.assign(G=g.S - g.C)[g.S > 0].sort_values("S", ascending=False)
    px = LONGEST / g.S.max()
    z = int(max(0, -px * g.G.min())) + 12
    big, many = g.iloc[0], g.index[0] == "Reseller"
    start = f"{'Resellers bring' if many else 'Online brings'} in {rounded(100 * big.S / g.S.sum())}% of sales"
    if len(g) == 1:
        title = f"{'Resellers' if many else 'Online'} sold {pounds(big.S)} and {'lost' if big.G < 0 else 'kept'} {pounds(big.G)}"
    else:
        small = g.iloc[1]
        title = ("Both channels sell at a loss" if big.G < 0 and small.G < 0
                 else f"{start} and {'lose' if many else 'loses'} money" if big.G < 0
                 else f"{start} but less than half of the gross profit" if big.G < small.G
                 else f"{start} and all of the gross profit" if small.G < 0
                 else f"{start} and {rounded(100 * big.G / g.G.sum())}% of the gross profit")
    rows = "".join(fill(
        T["row"], name="Resellers" if c == "Reseller" else "Online", share=rounded(100 * r.S / every), z=z, s=rounded(px * r.S, 1),
        tone="lost" if r.G < 0 else "kept", gl=rounded(z + min(0, px * r.G), 1), g=rounded(px * abs(r.G), 1),
        sx=rounded(z + px * r.S + 8, 1), sold=pounds(r.S), gx=rounded(z + max(0, px * r.G) + 8, 1),
        result=("lost " if r.G < 0 else "kept ") + pounds(r.G)) for c, r in g.iterrows())
    return fill(T["profit"], title=title, period=period, rows=rows)


def main() -> None:
    data = ROOT / "data"
    f = pd.read_csv(data / "fact_sales.csv", parse_dates=["OrderDate"])
    for dim, key, cols in (("channel", "ChannelKey", ["Channel"]), ("product", "ProductKey", ["Category"]),
                           ("territory", "SalesTerritoryKey", ["Region"])):
        f = f.merge(pd.read_csv(data / f"dim_{dim}.csv")[[key] + cols], validate="m:1")
    f["FY"] = "FY" + (f.OrderDate.dt.year + (f.OrderDate.dt.month >= 7)).astype(str)
    mh.check_css(PROFIT_CSS)
    rows, shown = [], {}

    def add(label, where, d, period):
        """d before any channel choice; each of the three channel states is one check."""
        for channel in ("", "Internet", "Reseller"):
            seen = d[d.Channel == channel] if channel else d
            if seen.empty:
                continue
            text = panel(seen, d.SalesAmount.sum(), period)
            mh.check(text)
            name = label + (f", {channel}" if channel else "")
            shown[name] = text
            both = [w for w in (where, f"'Channel'[Channel] = \"{channel}\"" if channel else "") if w]
            rows.append((name, f"CALCULATE([{PROFIT_MEASURE}]{''.join(', ' + w for w in both)})", text))

    add("No year", "", f, "All the years picked.")
    for fy, period in PERIODS.items():
        year = f"'Date'[Fiscal Year] = \"{fy}\""
        d = f[f.FY == fy]
        add(fy, year, d, period)
        for c in sorted(d.Category.unique()):
            add(f"{fy}, {c}", f"{year}, 'Product'[Category] = \"{c}\"", d[d.Category == c], period)
        for r in sorted(d.Region.unique()):
            add(f"{fy}, {r}", f"{year}, 'Territory'[Region] = \"{r}\"", d[d.Region == r], period)
    add("November 2019", "'Date'[Month Start] = DATE(2019, 11, 1)", f[f.OrderDate.dt.strftime("%Y-%m") == "2019-11"], "November 2019.")
    (ROOT / "etl" / "checks").mkdir(exist_ok=True)
    (ROOT / "etl" / "checks" / "verify_html_panels.dax").write_text(mh.checks_query(
        "// Page 01, the channel profit panel: run in Power BI Desktop's DAX query view, after a refresh.\n"
        f"// {len(rows)} checks. Each compares the measure with the text worked out in pandas by etl/html_panels_preview.py,\n"
        "// which wrote this file. Every row should say True.\n", rows), encoding="utf-8", newline="\n")
    print(f"HTML and stylesheet pass the visual's published rules; {len(rows)} checks written")
    if len(sys.argv) > 1:
        import build_report
        Path(sys.argv[1]).write_text(mh.preview(build_report.page_summary()[1], {
            PROFIT_MEASURE: shown[sys.argv[2] if len(sys.argv) > 2 else "FY2020"]}), encoding="utf-8")


if __name__ == "__main__":
    main()
