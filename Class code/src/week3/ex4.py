"""
4. 
sensitivity analysis

"""

import pandas as pd

COLUMNS = ["order_id", "order_date", "region", "quantity", "unit_price"]

clean = pd.read_csv("data/sales_clean.csv", dtype="string")
errors = pd.read_csv("data/sales_errors.csv", dtype="string")

# Convert clean numeric columns.
for column in ["quantity", "unit_price"]:
    clean[column] = pd.to_numeric(clean[column], errors="raise")

clean_revenue = (clean["quantity"] * clean["unit_price"]).sum()

# Exclude records previously identified as duplicates.
errors = errors.loc[
    ~errors["error_reason"].str.contains("duplicate", case=False, na=False)
].copy()

# Standardise rejected records.
for column in COLUMNS:
    errors[column] = errors[column].str.strip()

errors[COLUMNS] = errors[COLUMNS].replace("", pd.NA)
errors["region"] = errors["region"].str.lower()

errors["order_date"] = pd.to_datetime(
    errors["order_date"], format="%Y-%m-%d", errors="coerce"
)
clean["order_date"] = pd.to_datetime(
    clean["order_date"], format="%Y-%m-%d", errors="raise"
)

# Missing IDs and invalid dates cannot be imputed.
errors = errors.dropna(subset=["order_id", "order_date"])

# Keep region imputation identical across all scenarios.
valid_regions = ["north", "south", "east", "west"]
region_modes = clean["region"].mode()

errors["region"] = errors["region"].where(
    errors["region"].isin(valid_regions)
)

if not region_modes.empty:
    errors["region"] = errors["region"].fillna(region_modes.iloc[0])

# Mark invalid numeric values as missing.
for column in ["quantity", "unit_price"]:
    errors[column] = pd.to_numeric(errors[column], errors="coerce")
    errors[column] = errors[column].mask(
        errors[column].isin([float("inf"), float("-inf")])
    )

errors["quantity"] = errors["quantity"].where(
    (errors["quantity"] > 0) & (errors["quantity"] % 1 == 0)
)
errors["unit_price"] = errors["unit_price"].where(
    errors["unit_price"] >= 0
)

# Test three different imputation assumptions.
scenarios = {
    "Lower values": 0.25,
    "Median values": 0.50,
    "Higher values": 0.75,
}

results = []

for scenario, percentile in scenarios.items():
    repaired = errors[COLUMNS].copy()

    quantity_fill = clean["quantity"].quantile(percentile)
    price_fill = clean["unit_price"].quantile(percentile)

    if pd.notna(quantity_fill):
        quantity_fill = round(quantity_fill)
        repaired["quantity"] = repaired["quantity"].fillna(quantity_fill)

    if pd.notna(price_fill):
        repaired["unit_price"] = repaired["unit_price"].fillna(price_fill)

    repaired = repaired.dropna(subset=COLUMNS)

    # Combine with clean data and prevent exact duplicate records.
    combined = pd.concat(
        [clean[COLUMNS], repaired],
        ignore_index=True,
    ).drop_duplicates()

    revenue = (combined["quantity"] * combined["unit_price"]).sum()

    results.append({
        "scenario": scenario,
        "quantity_fill": quantity_fill,
        "price_fill": price_fill,
        "total_rows": len(combined),
        "total_revenue": revenue,
    })

report = pd.DataFrame(results)

# Compare each scenario against median imputation.
baseline = report.loc[
    report["scenario"] == "Median values", "total_revenue"
].iloc[0]

report["difference_from_median"] = report["total_revenue"] - baseline
report["difference_percent"] = (
    report["difference_from_median"] / baseline * 100
    if baseline != 0 else float("nan")
)

print(f"Revenue from clean records only: {clean_revenue:,.2f}")
print(report.round(2).to_string(index=False))

report.to_csv("data/sensitivity_analysis.csv", index=False)