# Tableau steps (Tableau Public, free)

## Connect the data
Tableau Public: Connect > Text file > `data/ev_prepared.csv` (this is the export of the database).
Tableau Desktop can connect to `data/ev.db` through "Other Databases (ODBC)" with a SQLite ODBC driver.
If your course requires a live DB connection, ask your evaluator whether the CSV export is accepted.

`year` should be a dimension: drag it from Measures to Dimensions.

## Calculated fields (Analysis > Create Calculated Field)
- Total Revenue: `SUM([revenue_usd])`
- Avg Price per kWh: `SUM([price_usd]) / SUM([battery_kwh])`
- Range Efficiency: `SUM([range_km]) / SUM([battery_kwh])`
- Market Share: `SUM([units_sold]) / TOTAL(SUM([units_sold]))`

## Sheets (8 unique charts)
| Sheet | Build | Chart |
|---|---|---|
| KPIs | units_sold, Total Revenue, AVG rating as text | Cards |
| Sales trend | year x SUM(units_sold) | Line |
| Sales by category | category x SUM(units_sold) | Bar |
| Market share | manufacturer colour, Market Share angle | Pie (filter to Top 10 manufacturers) |
| Battery adoption | year x units_sold, battery_type colour | Stacked bar |
| Range vs price | AVG(price_usd) x AVG(range_km), model detail, category colour | Scatter |
| Manufacturing map | country (role: Country), SUM(units_sold) | Map |
| Ratings | manufacturer x category, AVG(customer_rating) | Heat map (Top 10 manufacturers) |

## Dashboard
New Dashboard > Size: Automatic. Add KPIs on top, then the charts.
Add filters for year, category, manufacturer, battery_type; set "Apply to worksheets > All using this data source".
Use Device Preview > add Phone layout.

## Story (5 scenes)
1. Sales growth  2. Leading categories  3. Manufacturers  4. Battery technology  5. Countries and ratings
Write each caption from what your charts show.

## Publish
File > Save to Tableau Public. Then copy the share link of the dashboard and of the story into
`DASHBOARD_URL` and `STORY_URL` in `app.py`.
