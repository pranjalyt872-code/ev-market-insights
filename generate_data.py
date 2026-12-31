"""Creates SAMPLE (synthetic) EV data for practice. These are not real market figures."""
import csv
import random
from pathlib import Path

random.seed(42)

MAKERS = {
    "Tesla": ["USA", "China", "Germany"],
    "BYD": ["China", "Thailand"],
    "Tata Motors": ["India"],
    "Mahindra": ["India"],
    "Hyundai": ["South Korea", "India"],
    "Volkswagen": ["Germany", "China"],
    "Ola Electric": ["India"],
    "Volvo": ["Sweden", "China"],
}
MAKES = {
    "Tesla": ["Sedan", "SUV", "Truck"],
    "BYD": ["Hatchback", "Sedan", "SUV", "Bus", "Truck"],
    "Tata Motors": ["Hatchback", "Sedan", "SUV", "Bus", "Truck"],
    "Mahindra": ["SUV"],
    "Hyundai": ["Hatchback", "Sedan", "SUV"],
    "Volkswagen": ["Hatchback", "Sedan", "SUV"],
    "Ola Electric": ["Two-Wheeler"],
    "Volvo": ["SUV", "Bus", "Truck"],
}
# category: (battery kWh, price USD, annual units)
CATEGORY = {
    "Hatchback": ((25, 60), (10000, 32000), (3000, 60000)),
    "Sedan": ((45, 90), (25000, 75000), (4000, 90000)),
    "SUV": ((40, 110), (18000, 90000), (5000, 120000)),
    "Bus": ((200, 450), (180000, 450000), (100, 4000)),
    "Truck": ((150, 600), (80000, 300000), (100, 8000)),
    "Two-Wheeler": ((2, 6), (900, 3000), (20000, 200000)),
}
# battery: (selection weight, km per kWh multiplier)
BATTERY = {"LFP": (40, 0.95), "NMC": (35, 1.05), "NCA": (15, 1.10),
           "Sodium-Ion": (7, 0.85), "Solid-State": (3, 1.25)}
KM_PER_KWH = {"Hatchback": 7.0, "Sedan": 6.8, "SUV": 5.6,
              "Bus": 1.0, "Truck": 0.9, "Two-Wheeler": 35.0}


def main():
    rows = []
    for maker, categories in MAKES.items():
        for category in categories:
            for variant in range(1, 4):
                kwh_r, price_r, units_r = CATEGORY[category]
                battery = random.choices(list(BATTERY), [w for w, _ in BATTERY.values()])[0]
                kwh = round(random.uniform(*kwh_r), 1)
                price = random.randint(*price_r)
                units = random.randint(*units_r)
                country = random.choice(MAKERS[maker])
                rating = round(random.uniform(3.4, 4.9), 1)
                for year in range(2021, 2026):
                    growth = 1.22 ** (year - 2021)
                    rows.append({
                        "model": f"{maker} {category} V{variant}",
                        "manufacturer": maker,
                        "category": category,
                        "battery_type": battery,
                        "battery_kwh": kwh,
                        "range_km": round(kwh * KM_PER_KWH[category] * BATTERY[battery][1]
                                          * random.uniform(0.95, 1.05)),
                        "price_usd": price,
                        "units_sold": round(units * growth * random.uniform(0.85, 1.15)),
                        "year": year,
                        "country": country,
                        "customer_rating": rating,
                        "fast_charge_min": random.randint(18, 75),
                    })
    Path("data").mkdir(exist_ok=True)
    with open("data/ev_raw.csv", "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)
    print(f"Wrote {len(rows)} rows to data/ev_raw.csv")


if __name__ == "__main__":
    main()
