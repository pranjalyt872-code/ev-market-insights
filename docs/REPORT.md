# Project Documentation

## 1. Problem understanding
EV makers, consultants and researchers need one view of sales, battery technology, range, manufacturing location and customer ratings.
- Emily (Strategy Director): leading categories and manufacturers, satisfaction, high-growth segments.
- David (BI Manager): market share, battery mix, manufacturing countries, ratings.
- Dr. Sarah (Researcher): battery comparison, range, global manufacturing, adoption.

## 2. Data collection and database
Synthetic sample data (`generate_data.py`, seed 42): 8 manufacturers, 6 categories, 2021-2025, 360 rows.
Stored in SQLite (`data/ev.db`, table `ev_sales`). SQL operations are in `sql/queries.sql`.

## 3. Data preparation
`build_db.py` removes rows with missing values and duplicate model-year pairs, sets data types,
adds `revenue_usd`, and exports `data/ev_prepared.csv` for Tableau.

## 4. Visualizations, dashboard and story
See `tableau/GUIDE.md`: 8 charts, 1 dashboard, 5 story scenes.

## 5. Performance testing
| Item | Value |
|---|---|
| Rows loaded in DB | 360 |
| Data filters (planned) | 4 |
| Calculated fields (planned) | 4 |
| Visualizations (planned) | 8 |

Update the planned values after building in Tableau.

## 6. Web integration
Flask app (`app.py`) with Overview, Dashboard and Story pages; Tableau Public views are embedded by iframe.

## 7. Findings (sample data only)
- Units sold rose from 2.89 million (2021) to 6.24 million (2025).
- SUVs lead category sales, followed by sedans.
- NMC and LFP are the most used battery types.
- India is the largest manufacturing country in this sample.

## 8. Demo video outline
Problem, data and SQL, Tableau dashboard, story, Flask site, conclusion.
