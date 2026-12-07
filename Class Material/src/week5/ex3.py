"""
Cleaning is not the same as preprocessing for machine learning.

Data cleaning focuses on correctness, completeness, consistency, and validity. 
Machine-learning preprocessing additionally involves encoding categorical variables, scaling numerical features, 
and constructing model-specific features.
"""


import pandas as pd
import seaborn as sns

# 1. Load dataset
df = sns.load_dataset("titanic")

# 2. Initial inspection
print("Shape:", df.shape)
print("\nData types:")
print(df.dtypes)

print("\nMissing values:")
print(df.isna().sum())

print("\nDuplicate rows:", df.duplicated().sum())

# 3. Remove redundant and high-missing columns
df = df.drop(columns=[
    "deck", "embark_town", "alive",
    "class", "who", "adult_male", "alone"
])

# 4. Handle missing values, imputation
df["age"] = df["age"].fillna(df["age"].median())
df["embarked"] = df["embarked"].fillna(
    df["embarked"].mode()[0]
)

# 5. Standardize categorical values
df["sex"] = df["sex"].str.strip().str.lower()
df["embarked"] = df["embarked"].str.strip().str.upper()

# 6. Check invalid values
assert df["age"].between(0, 120).all()
assert (df["fare"] >= 0).all()
assert df["pclass"].isin([1, 2, 3]).all()
assert df["survived"].isin([0, 1]).all()
assert df["sex"].isin(["male", "female"]).all()
assert df["embarked"].isin(["S", "C", "Q"]).all()

# 7. Detect outliers using IQR
q1 = df["fare"].quantile(0.25)
q3 = df["fare"].quantile(0.75)
iqr = q3 - q1

lower = q1 - 1.5 * iqr
upper = q3 + 1.5 * iqr

outliers = df[
    (df["fare"] < lower) |
    (df["fare"] > upper)
]

print("\nFare outliers:", len(outliers))
# Keep plausible outliers; do not remove automatically.

# 8. Feature engineering
df["family_size"] = df["sibsp"] + df["parch"] + 1

# 9. Final validation
print("\nFinal shape:", df.shape)
print("\nRemaining missing values:")
print(df.isna().sum())

assert not df.isna().any().any()

# 10. Export cleaned dataset
df.to_csv("titanic_clean.csv", index=False)

print("\nCleaning completed.")
