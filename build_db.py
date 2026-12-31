"""Cleans data/ev_raw.csv, loads it into SQLite and exports a file for Tableau."""
import csv
import sqlite3

TEXT = ["model", "manufacturer", "category", "battery_type", "country"]
NUMBERS = {"battery_kwh": float, "range_km": int, "price_usd": int, "units_sold": int,
           "year": int, "customer_rating": float, "fast_charge_min": int}


def clean(rows):
    seen, result = set(), []
    for row in rows:
        if any(not (row.get(col) or "").strip() for col in TEXT + list(NUMBERS)):
            continue  # drop rows with missing values
        item = {col: row[col].strip() for col in TEXT}
        item.update({col: cast(row[col]) for col, cast in NUMBERS.items()})
        key = (item["model"], item["year"])
        if key in seen:
            continue  # drop duplicates
        seen.add(key)
        item["revenue_usd"] = item["price_usd"] * item["units_sold"]
        result.append(item)
    return result


def main():
    with open("data/ev_raw.csv", newline="") as f:
        rows = clean(csv.DictReader(f))
    cols = list(rows[0])

    with open("data/ev_prepared.csv", "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=cols)
        writer.writeheader()
        writer.writerows(rows)

    db = sqlite3.connect("data/ev.db")
    types = {c: "TEXT" if c in TEXT else "REAL" if NUMBERS.get(c) is float else "INTEGER" for c in cols}
    db.execute("DROP TABLE IF EXISTS ev_sales")
    db.execute(f"CREATE TABLE ev_sales ({', '.join(f'{c} {types[c]}' for c in cols)})")
    db.executemany(f"INSERT INTO ev_sales VALUES ({', '.join('?' * len(cols))})",
                   [[r[c] for c in cols] for r in rows])
    db.commit()
    db.close()
    print(f"Loaded {len(rows)} clean rows into data/ev.db")


if __name__ == "__main__":
    main()
