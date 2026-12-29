"""Descriptions for the measures that had none in build_model.py.
Read by the Metric definitions page."""

DESCRIPTIONS = {
    # ---- Base ----
    "Cost": "Total product cost of the lines sold, in pounds.",
    "Gross Profit": "Sales less product cost.",
    "Gross Margin %": "Gross profit divided by sales.",
    "Units": "Quantity sold, summed over order lines.",
    "Average Order Value": "Sales divided by distinct orders.",
    "Units per Order": "Units divided by distinct orders.",
    "Sales per Customer": "Sales divided by distinct buying accounts (internet customers plus resellers).",
    "Discount Rate": "Discount divided by list value: the share of the list price given away.",
    "Discounted Sales Share": "Sales on lines that carried any discount, divided by all sales.",
    "Sales Share of Channels": "Sales divided by sales across both channels, ignoring any channel filter. Other filters still apply.",
    "Sales Share of Regions": "Sales divided by sales across every territory, ignoring any region, country or group filter. Other filters still apply.",

    # ---- Prior year ----
    "Gross Profit PY": "Gross profit in the prior fiscal year. For FY2020, which ends on 15 Jun, the prior year is cut at the same day of its fiscal year. Blank in the first year or when no single year is selected.",
    "Gross Margin % PY": "Prior-year gross profit divided by prior-year sales, on the same like-for-like cut as Sales PY. Blank in the first year.",
    "Orders PY": "Distinct orders in the prior fiscal year, cut at the same day of the fiscal year when the year on screen is the one the data ends in. Blank in the first year.",
    "Customers PY": "Distinct buying accounts in the prior fiscal year, cut at the same day of the fiscal year when the year on screen is the one the data ends in. Blank in the first year.",
    "Average Order Value PY": "Prior-year sales divided by prior-year orders, on the same like-for-like cut. Blank in the first year.",
    "Sales vs PY": "Change in sales on the prior fiscal year, in pounds. Blank where there are no prior-year sales, including the first year.",
    "Sales vs PY %": "Change in sales on the prior fiscal year, divided by prior-year sales. Blank where there are no prior-year sales, including the first year.",

    # ---- Customers ----
    "Returning Customers": "Customers less new customers: accounts that first ordered in an earlier fiscal year. Needs a single fiscal year on screen; without one it equals all customers.",
    "New Customer Share": "New customers divided by all customers in the fiscal year on screen. Blank when no single year is selected.",
    "Sales from Returning Customers": "Sales to accounts whose first order was in a fiscal year before the one on screen. Zero rather than blank when there are none; blank when no single year is selected.",
    "Returning Sales Share": "Sales from returning customers divided by all sales in the fiscal year on screen.",

    # ---- Labels ----
    "Period Label": "The fiscal year on screen with its dates, such as 'FY2019 (Jul 2018 to Jun 2019)'. The year the data ends in shows the last order date instead of June. Blank when no single year is selected.",
    "Scope Label": "The channel in view as text: the channel's name followed by 'channel' when one is selected, otherwise 'both channels'.",
    "Title Standfirst": "Sentence under each page title: the period, the channel scope, sales, the change on the prior year, orders and gross margin. Follows the year and channel slicers.",
    "Subtitle Waterfall": "Subtitle of the waterfall of sales change by category on the executive summary. Names the comparison year, or says there is nothing to compare in the first year.",
    "Subtitle Growth": "Subtitle of the growth by region bar chart on the regions page. Names the comparison year, or says there is nothing to compare in the first year.",
    "Subtitle Margin": "Subtitle of the margin chart for the 8 biggest subcategories on the products page. Names the comparison year, or says only this year's margin is shown in the first year.",
    "Subtitle Discounts": "Subtitle of the discount scatter on the regions page: the share of sales that carried a discount and what it was worth. Says there are no discounts when the discount in view is £1 or less.",

    # ---- Cards ----
    "Card Sales": "SVG KPI card: total sales, the percentage change on the prior year (green up, red down) and a 36-month sales sparkline with the year on screen in black. Blank when there are no sales.",
    "Card Gross Profit": "SVG KPI card: gross profit, the percentage change on the prior year (divided by its absolute value) and a 36-month sparkline with the year on screen in black.",
    "Card Gross Margin": "SVG KPI card: gross margin, the change on the prior year in percentage points and a 36-month sparkline with the year on screen in black. The sparkline is not anchored at zero.",
    "Card Orders": "SVG KPI card: distinct orders, the percentage change on the prior year and a 36-month sparkline with the year on screen in black.",
    "Card Average Order": "SVG KPI card: average order value, the percentage change on the prior year and a 36-month sparkline with the year on screen in black.",
    "Card Customers": "SVG KPI card: distinct buying accounts, the percentage change on the prior year and a 36-month sparkline with the year on screen in black.",
    "Card Customers Total": "SVG card on the customers page: the customer count with a line saying how far it is up or down on the prior year (green or red), or that there is no prior year to compare.",
    "Card New Customers": "SVG card on the customers page: new customers in the fiscal year on screen, with their share of all customers underneath.",
    "Card Returning Customers": "SVG card on the customers page: the count of returning customers, noted as having first ordered in an earlier fiscal year.",
    "Card Returning Sales": "SVG card on the customers page: sales from returning customers in short pounds, with their share of the year's sales underneath.",
    "Tip Card": "The whole report tooltip as one SVG: what is hovered, its sales, change on the prior year, margin, orders and a 36-month sales line with the year on screen in black. Blank when there are no sales.",

    # ---- Formatting ----
    "Cell Season": "SVG cell for the seasonality heat map: sales in £ millions on a five-step grey shade set by the cell's share of the biggest year and month cell. Blank when there are no sales.",
    "Cell Buyer": "SVG cell for the buyer type by category heat map: sales in short pounds on a five-step grey shade set by the cell's share of the biggest cell in the grid. Blank when there are no sales.",
    "Cell Region": "SVG cell for the region by category heat map: sales in short pounds on a five-step grey shade set by the cell's share of the biggest cell in the grid. Blank when there are no sales.",
    "Bar Subcategory Sales": "SVG black bar for the subcategories table: sales scaled to the largest subcategory in view. Blank when sales are zero or negative.",
    "Bar Region Sales": "SVG black bar for the regions table: sales scaled to the largest region in view. Blank when sales are zero or negative.",
    "Bar Discount": "SVG orange bar for the volume discounts table: discount scaled to the order-size band with the largest discount. Blank when there is no discount.",
    "Model Profit Colour": "Bar colour for the gross profit by model chart: grey where gross profit is negative, black otherwise.",

    # ---- Ranks ----
    "Product Rank": "Rank of the product by sales among all products with sales, 1 being the largest. Ties are broken alphabetically. Blank without a single product or where sales are not positive.",
    "Subcategory Rank": "Rank of the subcategory by sales among all subcategories with sales, 1 being the largest. Ties are broken alphabetically. Blank without a single subcategory or where sales are not positive.",
    "Reseller Rank": "Rank of the reseller by sales among resellers with sales, 1 being the largest. The '(Internet sale)' placeholder is never ranked. Ties are broken alphabetically.",
    "Model Profit Rank": "Rank of the product model by gross profit among models with sales, 1 being the most profitable. Ties are broken alphabetically. Blank for a model with no sales.",
    "Model Loss Rank": "Rank of the product model by gross profit from the bottom, among models with sales: 1 is the least profitable. Ties are broken alphabetically. Blank for a model with no sales.",

    # ---- Drill-through ----
    "Drill Product Standfirst": "Sentence under the product detail title: the subcategory and category, the list price when one product is drilled, then the same sentence as Title Standfirst.",
    "Drill Region Title": "Title of the region detail page: the region drilled to, with its country where the two differ, or 'All regions' when no single region is in view.",
    "Drill Region Standfirst": "Sentence under the region detail title: the territory group when there is one in view, then the same sentence as Title Standfirst.",
    "Subtitle Margin Month": "Subtitle of the margin by month chart on the product detail page. Names the comparison year, or says only this year's margin is shown in the first year.",
    "Subtitle Category Growth": "Subtitle of the sales by category chart on the region detail page. Names the comparison year, or says there is nothing to compare in the first year.",
    "Subtitle Sub Growth": "Subtitle of the subcategory growth chart on the region detail page. Names the comparison year and notes that launches with little or no prior year are left out.",
}
