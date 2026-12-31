# AdventureWorks Performance (Power BI)

A four-page executive report on Microsoft's free **AdventureWorks Sales.xlsx** sample, in the Milestone BI
house style. It is the native Power BI version of the d3.js dashboard in `../aw-dashboard/`.

| Page | What it answers |
|---|---|
| 00 About | What the report answers, a card per page with a button to it, the data and its caveats, and a coverage line from a hidden measure |
| 00 How to use | Getting around, filtering, what each page lets you do (drill-through and tooltips included), what the colours mean |
| 01 Executive summary | Six KPI cards with 36-month sparklines, monthly sales by channel, a seasonality heat map, what each channel sells and what it keeps, top regions |
| 02 Products & margin | Margin against sales by subcategory (log scatter), top 10 products, margin last year vs this year, the most and least profitable models, a subcategory table |
| 03 Customers & channels | New vs returning customers, channel economics, channel mix by category, buyer type × category, sales by order size, top resellers |
| 04 Regions & discounts | Region × category heat map, a regions table, growth by region, what discounts cost, volume-discount bands |
| Product detail (drill-through) | Right-click a product or a model: KPI cards, monthly sales by channel, margin by month against the prior year, top regions, buyer types, every size and colour |
| Region detail (drill-through) | Right-click a region: KPI cards, monthly sales by channel, category mix, top 10 products, category growth, growth in the biggest subcategories |
| Tooltip: 36-month trend | Hover the top regions bar or the scatter: sales, change, margin, orders and the monthly line with the year on screen in black |

The drill-through and tooltip pages are hidden from the page tabs. A drill brings only the drilled field;
the year and channel come across through the slicers' sync groups, so they can still be changed there.

Comparisons are fiscal year (July to June) on fiscal year. The data ends on 15 June 2020, so FY2020 is
compared with FY2019 **to the same day**.

## What each channel keeps

Page 01's channel panel is a DAX measure that returns HTML: each channel's sales as a bar, and under it the
profit or loss left from them. It replaced the category treemap and the year-on-year waterfall.

- **Drawn by [HTML Content Secure](https://html-content.com/)**, a free AppSource visual certified by
  Microsoft: no scripts, nothing loaded from outside. Desktop downloads it when the report opens, so
  the first open needs an internet connection.
- **They do not sort, export or cross-filter.** The tables and slicers on the page are still native visuals.

`etl/html_panels.py` holds the templates and the stylesheet. `etl/html_panels_preview.py` works every
figure out again in pandas, draws the panels without Power BI and writes
`etl/checks/verify_html_panels.dax`: 127 checks that the model returns exactly that HTML, for the slicer choices listed in the file.

## Metric definitions: the model documents itself

![Metric definitions page](screenshots/08-metric-definitions.png)

The fifth page on the rail is a data dictionary nobody maintains. Three calculated tables read the
model's own metadata with `INFO.VIEW.MEASURES()` at refresh, so the page lists every measure with
the description stored on it, its formula line by line, the measures it is built from and everything
that calls it. It opens on `Sales PY`, the like-for-like prior fiscal year: fifteen lines, built
from `Sales`, called by seven other measures.

- 88 measures, all with a written description (58 had none before this page). The build fails on a
  measure without one.
- 122 calls from one measure to another, found in DAX by searching each formula for the other
  names. The same parse written independently in Python finds the same 122.
- The formula is split into one row per line (`PATHITEM` over the line breaks) because a formula in
  a single cell cannot scroll.

The page is a kit, `etl/milestone_dictionary.py`; the per-report part is `etl/definitions_config.py`.

## Build

Everything is generated: close Power BI Desktop first, then

```powershell
python -I etl\prepare_data.py "..\data\AdventureWorks Sales.xlsx"   # star-schema CSVs in data\
powershell -ExecutionPolicy Bypass -File etl\cycle.ps1             # model + report, validate, open, refresh, check, screenshot
```

`cycle.ps1` runs `build_model.py` (TMDL), `check_tmdl.ps1` (Desktop's own parser), `build_report.py`
(PBIR, with the About and How to use pages from `etl/report_help.py`), `powerbi-report-author validate`,
opens the PBIP, refreshes over XMLA, runs `compare.py` (DAX against pandas, three year/channel states, every breakdown the pages show, and both
drill-through pages pinned to a region and a model) and captures each
page to `screenshots\`.

To publish to a workspace (My workspace by default) and refresh there, with the Azure CLI signed in:

```powershell
python etl\publish_to_service.py
python etl\compare.py --service      # the same cross-check against the published dataset
```

`prepare_data.py` takes the path to `AdventureWorks Sales.xlsx`, downloaded from the link below; it is not
kept in this repository, only the CSVs shaped from it.

## Data

`data/` holds CSVs shaped from Microsoft's
[AdventureWorks Sales sample](https://github.com/microsoft/powerbi-desktop-samples/tree/main/AdventureWorks%20Sales%20Sample)
(MIT licence). The model reads them from this repository's raw URLs, so the published copy refreshes in the
Power BI Service with anonymous Web credentials. `python etl\build_model.py --local` reads them from disk instead.
