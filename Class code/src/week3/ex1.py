"""
1. Mock values in csv
"""
REQUIRED_COLUMNS = [
    "order_id",
    "order_date",
    "region",
    "quantity",
    "unit_price",
]

# for the above columns, we will generate mock values for each column
# with problems that need sanitation. 
# For example, the order_id column will have some missing values, 
# the order_date column will have some invalid dates, 
# the region column will have some invalid regions, 
# the quantity column will have some negative values, 
# and the unit_price column will have some negative values.

# give code to mock values for each column in the REQUIRED_COLUMNS list, with problems that need sanitation.

import csv
import random
from datetime import date, timedelta
from pathlib import Path

REQUIRED_COLUMNS = [
    "order_id",
    "order_date",
    "region",
    "quantity",
    "unit_price",
]

VALID_REGIONS = ["North", "South", "East", "West"]
OUTPUT_FILE = Path("data/sales.csv")

rng = random.Random(42)

# --------------------------------------------------
# 1. Generate valid records
# --------------------------------------------------
rows = []

for i in range(1, 101):
    rows.append({
        "order_id": f"{i:05d}",  # Leading zeros must be preserved.
        "order_date": (
            date(2026, 1, 1) + timedelta(days=rng.randint(0, 180))
        ).isoformat(),
        "region": rng.choice(VALID_REGIONS),
        "quantity": rng.randint(1, 20),
        "unit_price": round(rng.uniform(5, 500), 2),
    })

# --------------------------------------------------
# 2. Define deliberate problems for each column
# --------------------------------------------------
problem_values = {
    "order_id": [
        "",             # Missing identifier
        "   ",          # Whitespace-only identifier
        " 00101 ",      # Leading/trailing whitespace
    ],
    "order_date": [
        "",             # Missing date
        "2026-02-30",   # Impossible date
        "2026-13-01",   # Invalid month
        "not-a-date",   # Non-date text
        "15/03/2026",   # Different format: DD/MM/YYYY
    ],
    "region": [
        "",             # Missing region
        "Unknown",      # Outside the allowed set
        "Nroth",        # Typographical error
        " north ",      # Whitespace and inconsistent case
        "SOUTH",        # Inconsistent case
        "123",          # Invalid region
    ],
    "quantity": [
        "",             # Missing quantity
        -5,             # Negative quantity
        0,              # Zero quantity
        2.5,            # Fractional quantity
        "ten",          # Non-numeric text
        "inf",          # Infinite value
    ],
    "unit_price": [
        "",             # Missing price
        -29.99,         # Negative price
        "free",         # Non-numeric text
        "€49.99",       # Currency symbol
        "49,99",        # Decimal comma
        "inf",          # Infinite value
    ],
}

# Each added record contains one deliberate problem.
next_id = 101

for column, values in problem_values.items():
    for value in values:
        record = {
            "order_id": f"{next_id:05d}",
            "order_date": "2026-03-15",
            "region": "North",
            "quantity": 3,
            "unit_price": 49.99,
        }
        record[column] = value
        rows.append(record)
        next_id += 1

# --------------------------------------------------
# 3. Add exact duplicate records
# --------------------------------------------------
rows.extend([rows[0].copy(), rows[1].copy(), rows[2].copy()])

# Mix valid and problematic records.
rng.shuffle(rows)

# --------------------------------------------------
# 4. Write the CSV
# --------------------------------------------------
with OUTPUT_FILE.open("w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=REQUIRED_COLUMNS)
    writer.writeheader()
    writer.writerows(rows)

print(f"Created: {OUTPUT_FILE.resolve()}")
print(f"Total records: {len(rows)}")
print(f"Records with deliberate issues: {sum(map(len, problem_values.values()))}")
print("Exact duplicate copies added: 3")