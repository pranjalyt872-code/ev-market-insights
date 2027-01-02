"""Cleans the CSV files in data/archive.zip, loads it into SQLite and exports a file for Tableau."""
import csv
import io
import sqlite3
import zipfile

TEXT = ["model", "manufacturer", "category", "battery_type", "country", "market_region"]
NUMBERS = {"battery_kwh": float, "range_km": int, "price_usd": float, "units_sold": int,
           "year": int, "customer_rating": float, "fast_charge_min": float}
# our column name: column name in the source files
SOURCE = {col: col for col in TEXT + list(NUMBERS)}
SOURCE.update({"model": "model_name", "country": "manufacturing_country",
               "battery_kwh": "battery_capacity_kwh", "units_sold": "annual_sales_units",
               "year": "model_year", "fast_charge_min": "charging_dc_fast_time_min"})


def clean(rows):
    seen, result = set(), []
    for row in rows:
        key = row["vehicle_id"]
        if key in seen:
            continue  # drop duplicate vehicles
        seen.add(key)
        item = {new: (row[old] or "").strip() for new, old in SOURCE.items()}
        for col, cast in NUMBERS.items():
            # keep the row when a value is missing; store it as empty (NULL)
            item[col] = cast(float(item[col])) if item[col] else None
        units = item["units_sold"]
        item["revenue_usd"] = None if units is None else round(item["price_usd"] * units, 2)
        result.append(item)
    return result


def read_rows():
    with zipfile.ZipFile("data/archive.zip") as archive:
        for name in ("ev_market_train.csv", "ev_market_test.csv"):
            with archive.open(name) as f:
                yield from csv.DictReader(io.TextIOWrapper(f, encoding="utf-8-sig", newline=""))


def main():
    rows = clean(read_rows())
    cols = list(rows[0])

    with open("data/ev_prepared.csv", "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=cols)
        writer.writeheader()
        writer.writerows(rows)

    db = sqlite3.connect("data/ev.db")
    types = {c: "TEXT" if c in TEXT else "REAL" if NUMBERS.get(c, float) is float else "INTEGER" for c in cols}
    db.execute("DROP TABLE IF EXISTS ev_sales")
    db.execute(f"CREATE TABLE ev_sales ({', '.join(f'{c} {types[c]}' for c in cols)})")
    db.executemany(f"INSERT INTO ev_sales VALUES ({', '.join('?' * len(cols))})",
                   [[r[c] for c in cols] for r in rows])
    db.commit()
    db.close()
    print(f"Loaded {len(rows)} clean rows into data/ev.db")


if __name__ == "__main__":
    main()
