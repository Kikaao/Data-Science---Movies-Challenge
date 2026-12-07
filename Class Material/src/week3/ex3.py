"""
3. Imputation of data
imputation of data
"""

import pandas as pd

CLEAN_PATH = "data/sales_clean.csv"
ERROR_PATH = "data/sales_errors.csv"
IMPUTED_PATH = "data/sales_imputed.csv"
UNRESOLVED_PATH = "data/sales_unresolved.csv"

COLUMNS = ["order_id", "order_date", "region", "quantity", "unit_price"]
VALID_REGIONS = ["north", "south", "east", "west"]

# 1. Read clean data and original rejected records.
clean = pd.read_csv(CLEAN_PATH, dtype="string", keep_default_na=False)
errors = pd.read_csv(ERROR_PATH, dtype="string", keep_default_na=False)


def prepare(data):
    """Standardise values and mark invalid fields as missing."""
    df = data[COLUMNS].copy()

    for column in COLUMNS:
        df[column] = df[column].str.strip()

    df = df.replace("", pd.NA)

    df["region"] = df["region"].str.lower()
    df["region"] = df["region"].where(df["region"].isin(VALID_REGIONS))

    df["order_date"] = pd.to_datetime(
        df["order_date"], format="%Y-%m-%d", errors="coerce"
    )

    for column in ["quantity", "unit_price"]:
        df[column] = pd.to_numeric(df[column], errors="coerce")
        df[column] = df[column].mask(
            df[column].isin([float("inf"), float("-inf")])
        )

    df["quantity"] = df["quantity"].where(
        (df["quantity"] > 0) & (df["quantity"] % 1 == 0)
    )
    df["unit_price"] = df["unit_price"].where(df["unit_price"] >= 0)

    return df


clean = prepare(clean)
repaired = prepare(errors)

# 2. Calculate replacement values from clean records only.
region_modes = clean["region"].mode()
median_quantity = clean["quantity"].median()
median_price = clean["unit_price"].median()

# 3. Fill missing or invalid values.
if not region_modes.empty:
    repaired["region"] = repaired["region"].fillna(region_modes.iloc[0])

if pd.notna(median_quantity):
    repaired["quantity"] = repaired["quantity"].fillna(
        round(median_quantity)
    )

if pd.notna(median_price):
    repaired["unit_price"] = repaired["unit_price"].fillna(median_price)

# 4. Keep only complete records; never invent IDs or dates.
complete = repaired[COLUMNS].notna().all(axis=1)

# Previously rejected duplicates must not be added again.
was_duplicate = errors["error_reason"].str.contains(
    "duplicate", case=False, na=False
)

candidates = repaired.loc[complete & ~was_duplicate].copy()

# 5. Exclude duplicates of clean rows and other repaired rows.
combined = pd.concat([clean[COLUMNS], candidates[COLUMNS]], ignore_index=True)
duplicate_flags = combined.duplicated(keep="first")

candidate_duplicates = duplicate_flags.iloc[len(clean):].to_numpy()
imputed = candidates.loc[~candidate_duplicates].copy()
imputed["quantity"] = imputed["quantity"].astype(int)

# Preserve original records that could not be added.
unresolved = errors.loc[~errors.index.isin(imputed.index)].copy()

# 6. Save separately; leave the clean file unchanged.
imputed.to_csv(IMPUTED_PATH, index=False, date_format="%Y-%m-%d")
unresolved.to_csv(UNRESOLVED_PATH, index=False)

print(f"Error records read:       {len(errors)}")
print(f"Records ready to add:     {len(imputed)}")
print(f"Unresolved or duplicates: {len(unresolved)}")
print(f"Imputed data saved to:    {IMPUTED_PATH}")