"""
Test
2. Relationship between bill and tip	

Null hypothesis (H₀)	

The population linear correlation
 between total bill and 
tip is zero: ρ = 0.	

Alternative hypothesis (H₁)
The population linear correlation is 
nonzero: ρ ≠ 0.


For Test 2, we use Pearson’s correlation
coefficient, which measures the strength and direction of the 
linear relationship between two 
continuous variables. 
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
# TEST 2: Is total bill linearly associated with tip?
# H0: population correlation = 0
# H1: population correlation != 0
# --------------------------------------------------------
paired_data = tips[["total_bill", "tip"]].dropna()

r, p_value = stats.pearsonr(
    paired_data["total_bill"],
    paired_data["tip"],
)

print("\nTEST 2: Correlation between total bill and tip")
print(f"Number of observations: {len(paired_data)}")
print(f"Pearson correlation r: {r:.4f}")
print(f"p-value: {p_value:.6g}")
conclusion(p_value)