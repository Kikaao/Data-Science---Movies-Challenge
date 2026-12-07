"""
Test	
1. Compare lunch and dinner tips
Null hypothesis (H₀)

The population mean tip is equal for 
lunch and dinner: μ_lunch = μ_dinner.	
Alternative hypothesis (H₁)

The population mean tip differs: 
μ_lunch ≠ μ_dinner.

For Test 1, we use Welch’s 
independent-samples t-test, 
which does not require equal variances.
"""

import seaborn as sns
from scipy import stats

# Download the example dataset (requires internet).
tips = sns.load_dataset("tips")
alpha = 0.05


def conclusion(p_value):
    if p_value < alpha:
        print("Reject H0: statistically significant evidence for H1.")
    else:
        print("Fail to reject H0: insufficient evidence for H1.")


# --------------------------------------------------------
# TEST 1: Does the mean tip differ between lunch and dinner?
# H0: mean_lunch = mean_dinner
# H1: mean_lunch != mean_dinner
# --------------------------------------------------------
lunch = tips.loc[tips["time"] == "Lunch", "tip"].dropna()
dinner = tips.loc[tips["time"] == "Dinner", "tip"].dropna()

t_stat, p_value = stats.ttest_ind(
    lunch,
    dinner,
    equal_var=False,       # Welch's t-test
    alternative="two-sided",
)

print("TEST 1: Lunch versus dinner tips")
print(f"Lunch:  n = {len(lunch)}, mean = ${lunch.mean():.2f}")
print(f"Dinner: n = {len(dinner)}, mean = ${dinner.mean():.2f}")
print(f"Mean difference (lunch - dinner): ${lunch.mean() - dinner.mean():.2f}")
print(f"t-statistic: {t_stat:.4f}")
print(f"p-value: {p_value:.6g}")
conclusion(p_value)

