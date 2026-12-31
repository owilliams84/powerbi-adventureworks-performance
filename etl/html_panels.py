"""The HTML panel on page 01, Executive summary: from sales to profit, by channel. Template,
stylesheet and the measure that fills it. Installed by etl/build_model.py, placed by
etl/build_report.py, and worked out a second time in pandas by etl/html_panels_preview.py.
"""

from __future__ import annotations

from pathlib import Path

from milestone_html import BASE_CSS, STILL, dax, fmt
from milestone_pbir import add_table_refs, measure as M, measure_table_tmdl, write_lines

ENTITY = "Panel Metrics"
PROFIT_MEASURE = "Channel Profit HTML"
TITLE = "What each channel sells, and what it keeps"   # for the About and How to use pages

LONGEST = 500    # px for the bigger channel's sales
PROFIT_CSS = BASE_CSS + """
.ln { display: flex; height: 84px; padding-top: 6px; } .nm { width: 130px; padding-top: 6px; font-size: 14px; line-height: 1.4; } .nm b { font-size: 17px; color: #000000; }
.tr { position: relative; flex: 1; } .tr i { position: absolute; height: 26px; }
.sal { top: 6px; background: #C7C7CC; transform-origin: left; animation: ex .9s ease-out backwards; }
.kept { top: 38px; background: #000000; transform-origin: left; animation: ex .7s ease-out 1.1s backwards; }
.lost { top: 38px; background: #B3261E; transform-origin: right; animation: ex .7s ease-out 1.1s backwards; }
@keyframes ex { from { transform: scaleX(0); } } @keyframes show { from { opacity: 0; } }
.tr span { position: absolute; font-size: 14px; white-space: nowrap; } .sv { top: 9px; }
.gv { top: 41px; font-weight: 600; color: #000000; animation: show .4s 1.7s backwards; }
""" + STILL

T = {
    "profit": "<div class='panel'><h2>{title}</h2><p class='note'>Sales (grey) and the gross profit left from them "
              "(black, or red for a loss). {period}</p>{rows}</div>",
    "row": "<div class='ln'><p class='nm'><b>{name}</b><br>{share}% of sales</p><div class='tr'>"
           "<i class='sal' style='left:{z}px;width:{s}px'></i><i class='{tone}' style='left:{gl}px;width:{g}px'></i>"
           "<span class='sv' style='left:{sx}px'>{sold} sold</span><span class='gv' style='left:{gx}px'>{result}</span></div></div>",
}


def pounds(v: str) -> str:
    return (f'"£" & IF(ABS({v}) >= 999500, {fmt(f"ROUND(ABS({v}) / 1000000, 9)", "0.0")} & "m", '
            f'IF(ABS({v}) >= 999.5, {fmt(f"ROUND(ABS({v}) / 1000, 9)")} & "k", {fmt(f"ROUND(ABS({v}), 9)")}))')


def profit_dax() -> str:
    result = f'IF([@G] < 0, "lost ", "kept ") & {pounds("[@G]")}'
    return f"""
VAR _channels =
    FILTER(ADDCOLUMNS(VALUES('Channel'[Channel]), "@S", [Sales], "@G", [Gross Profit]), [@S] > 0)
VAR _n = COUNTROWS(_channels)
VAR _every = CALCULATE([Sales], REMOVEFILTERS('Channel'))
VAR _top = MAXX(_channels, [@S])
VAR _px = DIVIDE({LONGEST}, _top)
VAR _z = INT(MAX(0, -_px * MINX(_channels, [@G]))) + 12
VAR _big = TOPN(1, _channels, [@S], DESC, 'Channel'[Channel], ASC)
VAR _small = EXCEPT(_channels, _big)
VAR _many = MAXX(_big, 'Channel'[Channel]) = "Reseller"
VAR _sales = SUMX(_channels, [@S])
VAR _profit = SUMX(_channels, [@G])
VAR _bigProfit = SUMX(_big, [@G])
VAR _smallProfit = SUMX(_small, [@G])
VAR _start =
    IF(_many, "Resellers bring in ", "Online brings in ") & {fmt('ROUND(100 * DIVIDE(_top, _sales), 9)')} & "% of sales"
VAR _title =
    SWITCH(
        TRUE(),
        _n = 1, IF(_many, "Resellers", "Online") & " sold " & {pounds('_top')} & " and " & IF(_bigProfit < 0, "lost ", "kept ") & {pounds('_bigProfit')},
        _bigProfit < 0 && _smallProfit < 0, "Both channels sell at a loss",
        _bigProfit < 0, _start & " and " & IF(_many, "lose", "loses") & " money",
        _bigProfit < _smallProfit, _start & " but less than half of the gross profit",
        _smallProfit < 0, _start & " and all of the gross profit",
        _start & " and " & {fmt('ROUND(100 * DIVIDE(_bigProfit, _profit), 9)')} & "% of the gross profit"
    )
VAR _period =
    SWITCH(
        TRUE(),
        ISFILTERED('Date'[Month Start]) && COUNTROWS(VALUES('Date'[Month Start])) = 1, {fmt("MIN('Date'[Month Start])", 'mmmm yyyy')} & ".",
        ISBLANK([Period Label]), "All the years picked.",
        [Period Label] & ".")
VAR _rows =
    CONCATENATEX(
        _channels,
        {dax(T['row'], name="IF('Channel'[Channel] = \"Reseller\", \"Resellers\", \"Online\")",
             share=fmt('ROUND(100 * DIVIDE([@S], _every), 9)'), z='_z', s=fmt('ROUND(_px * [@S], 9)', '0.0'),
             tone='IF([@G] < 0, "lost", "kept")', gl=fmt('ROUND(_z + MIN(0, _px * [@G]), 9)', '0.0'), g=fmt('ROUND(_px * ABS([@G]), 9)', '0.0'),
             sx=fmt('ROUND(_z + _px * [@S] + 8, 9)', '0.0'), sold=pounds('[@S]'),
             gx=fmt('ROUND(_z + MAX(0, _px * [@G]) + 8, 9)', '0.0'), result=result)},
        "",
        [@S], DESC
    )
RETURN
    IF(_n > 0, {dax(T['profit'], title='_title', period='_period', rows='_rows')})"""


def measures() -> list[dict]:
    return [M(PROFIT_MEASURE, profit_dax(), None,
              "The executive summary's moving chart as HTML: each channel's sales and the gross profit or loss left from "
              "them, for the year, channel and anything clicked on the page.")]


def install_model(defn: Path, tag) -> None:
    write_lines(defn / "tables" / f"{ENTITY}.tmdl", measure_table_tmdl(
        ENTITY, measures(), tag, "The HTML panel on page 01. Generated by etl/html_panels.py - edit that, not this."))
    add_table_refs(defn / "model.tmdl", [ENTITY], after="ref table Metrics")
