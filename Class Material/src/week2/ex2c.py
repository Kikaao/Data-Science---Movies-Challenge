"""
Business question: “Does our promotional campaign increase 
average customer spending?”

Compare customers randomly assigned to two groups over the same period:
- Control: Customers who do not receive the promotion.
- Promotion: Customers who receive the promotion.
Include all assigned customers, recording €0 for those who do not purchase.

Hypotheses
- H₀: Average spending with the promotion is less than or equal to 
average spending without it.
- H₁: Average spending with the promotion is greater than average 
spending without it.
Statistical method: One-sided Welch’s independent-samples t-test, 
which allows the groups to have different variances.

stats.ttest_ind() performs a two-sample t-test:
- H₀: The two population means are equal.   
- H₁: The two population means are not equal.
the alternative hypothesis can be specified as "less" or "greater"   


"""

import numpy as np
import pandas as pd
from scipy import stats

# 1. Generate illustrative data
# Each row represents one customer during the campaign period.
rng = np.random.default_rng(42)
n = 100  # Customers per group

control = np.maximum(0, rng.normal(loc=100, scale=30, size=n))
promotion = np.maximum(0, rng.normal(loc=112, scale=30, size=n))

df = pd.DataFrame({
    "customer_id": range(1, 2 * n + 1),
    "group": ["Control"] * n + ["Promotion"] * n,
    "spending": np.concatenate([control, promotion])
})

# 2. Summarize customer spending
print("CUSTOMER SPENDING")
print(df.groupby("group")["spending"].agg(
    ["count", "mean", "std"]
).round(2))

control_spending = df.loc[df["group"] == "Control", "spending"]
promotion_spending = df.loc[df["group"] == "Promotion", "spending"]

# 3. Test whether promotion spending is higher
result = stats.ttest_ind(
    promotion_spending,
    control_spending,
    equal_var=False,        # Welch's t-test
    alternative="greater"   # H₁: promotion mean > control mean
)

# 4. Calculate the estimated business impact
difference = promotion_spending.mean() - control_spending.mean()
lift = difference / control_spending.mean() * 100

print(f"\nEstimated increase per customer: €{difference:.2f}")
print(f"Estimated percentage increase: {lift:.1f}%")
print(f"T-statistic: {result.statistic:.3f}")
print(f"P-value: {result.pvalue:.4f}")

# 5. Interpret the statistical evidence
alpha = 0.05

if result.pvalue < alpha:
    print("\nReject H₀.")
    print("There is evidence that the promotion increases average spending.")
else:
    print("\nDo not reject H₀.")
    print("There is insufficient evidence that the promotion increases spending.")