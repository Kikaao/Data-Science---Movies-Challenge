"""
ex5.py

Compare average order revenue between North and South:
Research question

The population mean revenue per order in North equals the population mean revenue per order in South?


Note
We compare average revenue per order, not total regional revenue. 
A region could have higher total revenue simply 
because it has more orders, even if both regions have the same average revenue per order

"""

import pandas as pd
from scipy import stats

df = pd.read_csv("data/sales_clean.csv")

# Calculate revenue per order.
df["revenue"] = df["quantity"] * df["unit_price"]

north = df.loc[df["region"] == "north", "revenue"].dropna()
south = df.loc[df["region"] == "south", "revenue"].dropna()

if len(north) < 2 or len(south) < 2:
    raise ValueError("Each region needs at least two observations.")

# H0: The population mean revenues are equal.
# H1: The population mean revenues are different.
# Welch's t-test does not assume equal population variances.
result = stats.ttest_ind(north, south, equal_var=False)

print(f"North mean revenue: €{north.mean():.2f}")
print(f"South mean revenue: €{south.mean():.2f}")
print(f"Difference:         €{north.mean() - south.mean():.2f}")
print(f"T-statistic:        {result.statistic:.3f}")
print(f"P-value:            {result.pvalue:.4f}")

if result.pvalue < 0.05:
    print("Evidence of a difference in population mean revenue.")
else:
    print("Insufficient evidence of a difference in population mean revenue.")