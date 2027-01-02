# Project Documentation

## 1. Problem understanding
EV makers, consultants and researchers need one view of sales, battery technology, range, manufacturing location and customer ratings.
- Emily (Strategy Director): leading categories and manufacturers, satisfaction, high-growth segments.
- David (BI Manager): market share, battery mix, manufacturing countries, ratings.
- Dr. Sarah (Researcher): battery comparison, range, global manufacturing, adoption.

## 2. Data collection and database
Mentor-provided dataset (`data/archive.zip`, train and test files combined): 200 manufacturers, 15 categories, 2018-2026, 299,999 vehicles.
Stored in SQLite (`data/ev.db`, table `ev_sales`). SQL operations are in `sql/queries.sql`.

## 3. Data preparation
`build_db.py` removes duplicate vehicle IDs, keeps missing values as empty, selects and renames columns,
adds `revenue_usd`, and exports `data/ev_prepared.csv` for Tableau.

## 4. Visualizations, dashboard and story
See `tableau/GUIDE.md`: 8 charts, 1 dashboard, 5 story scenes.

## 5. Performance testing
| Item | Value |
|---|---|
| Rows loaded in DB | 299,999 |
| Data filters | 1 |
| Calculated fields | 4 |
| Visualizations | 8 |

 

## 6. Web integration
Flask app (`app.py`) with Overview, Dashboard and Story pages; Tableau Public views are embedded by iframe.

## 7. Findings
- Units sold were 256.8 million for model year 2018 and 255.7 million for 2026.
- Two-Wheeler Scooter leads category sales, followed by Sedan.
- NMC and LFP are the most used battery types.
- China is the largest manufacturing country in this dataset.

## 8. Demo video outline
Problem, data and SQL, Tableau dashboard, story, Flask site, conclusion.
