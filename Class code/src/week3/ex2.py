"""
2. Sanitisation of CSV data.
Save clean records and rejected records separately.
"""

import pandas as pd

DATA_PATH = "data/sales.csv"
CLEANED_DATA_PATH = "data/sales_clean.csv"
ERROR_DATA_PATH = "data/sales_errors.csv"

REQUIRED_COLUMNS = [
    "order_id", "order_date", "region", "quantity", "unit_price"
]

# Preserve original values for the error report.
original = pd.read_csv(DATA_PATH, dtype="string", keep_default_na=False)
df = original.copy()
original_rows = len(df)

# 1. Remove surrounding whitespace; mark empty cells as missing.
for column in df.columns:
    df[column] = df[column].str.strip()

df = df.replace("", pd.NA)

# 2. Standardise regions.
df["region"] = df["region"].str.lower()
valid_regions = ["north", "south", "east", "west"]

# 3. Convert dates.
df["order_date"] = pd.to_datetime(
    df["order_date"],
    format="%Y-%m-%d",
    errors="coerce",
)

# 4. Convert numbers and mark infinite values as missing.
for column in ["quantity", "unit_price"]:
    df[column] = pd.to_numeric(df[column], errors="coerce")
    df[column] = df[column].mask(
        df[column].isin([float("inf"), float("-inf")])
    )

# 5. Collect all error reasons for each row.
errors = pd.Series("", index=df.index, dtype="string")


def add_error(condition, reason):
    mask = condition.fillna(False)
    errors.loc[mask] = errors.loc[mask] + reason + "; "


for column in REQUIRED_COLUMNS:
    add_error(df[column].isna(), f"{column}: missing or invalid")

add_error(
    df["region"].notna() & ~df["region"].isin(valid_regions),
    "region: unknown region",
)
add_error(df["quantity"] <= 0, "quantity: must be positive")
add_error(df["quantity"] % 1 != 0, "quantity: must be an integer")
add_error(df["unit_price"] < 0, "unit_price: must be nonnegative")

# 6. Identify duplicate copies among valid, normalised records.
valid_rows = df.loc[errors.eq("")]
duplicate_indices = valid_rows.index[valid_rows.duplicated(keep="first")]
errors.loc[duplicate_indices] = "Duplicate row; "

# 7. Separate clean and erroneous records.
clean = df.loc[errors.eq("")].copy()
clean["quantity"] = clean["quantity"].astype(int)

# Use original values so invalid text is not lost through conversion.
rejected = original.loc[errors.ne("")].copy()
rejected["error_reason"] = errors.loc[errors.ne("")].str.rstrip("; ")

# 8. Save both outputs without overwriting the source.
clean.to_csv(
    CLEANED_DATA_PATH,
    index=False,
    date_format="%Y-%m-%d",
)
rejected.to_csv(ERROR_DATA_PATH, index=False)

print(f"Original rows: {original_rows}")
print(f"Clean rows:    {len(clean)}")
print(f"Rejected rows: {len(rejected)}")
print(f"Clean data:    {CLEANED_DATA_PATH}")
print(f"Error data:    {ERROR_DATA_PATH}")