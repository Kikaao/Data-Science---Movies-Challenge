"""
5. Inferential statistics: correlation test
Test whether the population Pearson correlation is zero.

null hypothesis: the population correlation is zero (no linear association).
alternative hypothesis: the population correlation is not zero (there is a linear association).
"""

from scipy import stats

p_value_setting = 0.05

hours = [1, 2, 3, 4, 5, 6]
marks = [52, 55, 61, 65, 68, 79]

correlation, p_value = stats.pearsonr(hours, marks)

print(f"Correlation: {correlation:.2f}")
print(f"P-value: {p_value:.6f}")

if p_value < p_value_setting:
    # assuming a significance level of 0.05, we reject the null hypothesis
    print("Evidence of a linear association in the population.")
else:
    # assuming a significance level of 0.05, we fail to reject the null hypothesis
    print("Not enough evidence of a linear association.")