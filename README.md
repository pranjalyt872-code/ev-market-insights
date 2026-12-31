# Electric Vehicle Market Performance & Insights

SQLite + Tableau + Flask project analysing EV sales, battery technology, range, manufacturers and ratings.

> The dataset is **synthetic sample data** created by `generate_data.py`. It is not real market data.

## Run
    pip install -r requirements.txt
    python generate_data.py
    python build_db.py
    python app.py

Open http://127.0.0.1:5000

## Folders
- `data/` raw CSV, cleaned CSV, SQLite database
- `sql/` analysis queries
- `tableau/GUIDE.md` steps to build charts, dashboard and story
- `docs/REPORT.md` project documentation
- `templates/`, `static/` website
