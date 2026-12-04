"""
# How to interpret the results

# Test	Statistical assumption / question	Interpretation
--------------------
1. Shapiro–Wilk	Is age normally distributed?	p < 0.05: evidence against normality
2. Levene	Are age variances equal across sexes?	p < 0.05: evidence of unequal variances
3. Pearson	Is there a linear association between age and fare?	r measures strength and direction; p tests zero correlation
4. Chi-square	Are sex and survival associated?	p < 0.05: evidence of association
  Expected frequencies	Is chi-square approximation appropriate?	Expected counts should generally be at least 5

"""




import seaborn as sns
from scipy import stats
import pandas as pd

# Load dataset
df = sns.load_dataset("titanic")


print(df.dtypes)

# 0. Descriptive statistics
print(df[["age", "fare"]].describe()) #univariate






# 1. Normality (Shapiro-Wilk test)
age = df["age"].dropna()
stat, p = stats.shapiro(age)
print("\nNormality (age):", p)
print("Normal" if p > 0.05 else "Not normal")





# 2. Homogeneity of variance (Levene's test)
male = df[df["sex"] == "male"]["age"].dropna()
female = df[df["sex"] == "female"]["age"].dropna()

stat, p = stats.levene(male, female)
print("\nEqual variances (age by sex):", p)
print("No evidence of unequal variances" if p > 0.05
      else "Evidence of unequal variances")





# 3. Correlation (Pearson)
data = df[["age", "fare"]].dropna()
r, p = stats.pearsonr(data["age"], data["fare"])

print("\nPearson correlation:", r)
 
print(f"No evidence of correlation p={p}" if p > 0.05
      else f"Evidence of correlation p={p}")


# 4. Independence of categorical variables (Chi-square)
table =pd.crosstab(
    df["sex"], df["survived"]
)


chi2, p, dof, expected = stats.chi2_contingency(table)

print("\nChi-square test:", p)
print("Significant association" if p < 0.05
      else "No significant association")


print(table)

#  Chi-square expected-frequency assumption
print("Minimum expected frequency:", expected.min())