
"""
ex6.py

Research question:
Is the average revenue per order greater than €500 in the North region?
- H₀: The population mean revenue per order in North is at most €500 
- H₁: The population mean revenue per order in North exceeds €500 
Statistical method: One-sided, one-sample t-test.

"""

import pandas as pd
from scipy import stats

# Load clean sales data.
df = pd.read_csv("data/sales_clean.csv")

# Calculate revenue per order.
df["revenue"] = df["quantity"] * df["unit_price"]

# Select orders from the North region.
north = df.loc[
    df["region"].str.strip().str.lower() == "north",
    "revenue",
].dropna()

if len(north) < 2:
    raise ValueError("At least two orders from North are required.")

if north.std() == 0:
    raise ValueError("The t-test requires nonzero sample variance.")

# Research question:
# Is average revenue per order in North greater than €500?
#
# H0: Population mean revenue <= €500
# H1: Population mean revenue > €500

threshold = 500
alpha = 0.05

result = stats.ttest_1samp(
    north,
    popmean=threshold,
    alternative="greater",
)

print(f"Number of orders:    {len(north)}")
print(f"Sample mean revenue: €{north.mean():.2f}")
print(f"Reference value:     €{threshold:.2f}")
print(f"T-statistic:         {result.statistic:.3f}")
print(f"P-value:             {result.pvalue:.6f}")

if result.pvalue < alpha:
    print("Reject H0.")
    print("There is evidence that mean revenue per order in North exceeds €500.")
else:
    print("Do not reject H0.")
    print("There is insufficient evidence that mean revenue exceeds €500.")