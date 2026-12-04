import pandas as pd

# ------------------------------------------------------------
# 1. CREATE A DATASET
# ------------------------------------------------------------
df = pd.DataFrame({
    "participant": ["Alice", "Bob", "Carol", "David", "Eva"],

    # Categorical (nominal): categories without a natural order.
    "programming_language": ["Python", "Java", "Python", "C#", "Java"],

    # Ordinal: categories with a meaningful order.
    "experience_level": [
        "Beginner", "Intermediate", "Advanced",
        "Beginner", "Intermediate"
    ],

    # Numerical, discrete: counts with whole-number values.
    "projects_completed": [2, 5, 9, 1, 4],

    # Numerical, continuous: measurements, potentially fractional.
    "study_hours": [3.5, 6.25, 8.0, 2.75, 5.5],
})

# Explicitly define unordered categories.
df["programming_language"] = df["programming_language"].astype("category")

# Explicitly define ordered categories.
experience_type = pd.CategoricalDtype(
    categories=["Beginner", "Intermediate", "Advanced"],
    ordered=True,
)
df["experience_level"] = df["experience_level"].astype(experience_type)

print("DATASET")
print(df.to_string(index=False))


# ------------------------------------------------------------
# 2. CATEGORICAL DATA — NOMINAL
# ------------------------------------------------------------
# Examples: programming language, country, product category.
# Useful operations: counts, proportions, most frequent category.
# Calculating an average of category names is not meaningful.

print("\nCATEGORICAL: programming_language")

print("\nNumber of participants per language:")
print(df["programming_language"].value_counts())

print("\nPercentage per language:")
percentages = df["programming_language"].value_counts(normalize=True) * 100
print(percentages.round(1))

# There may be more than one mode.
print("\nMost frequent language(s):")
print(df["programming_language"].mode().tolist())


# ------------------------------------------------------------
# 3. ORDINAL DATA
# ------------------------------------------------------------
# Examples: beginner/intermediate/advanced, low/medium/high.
# Categories have an order, but gaps between them are not
# necessarily equal.

print("\nORDINAL: experience_level")

print("\nParticipants sorted by experience:")
print(
    df.sort_values("experience_level")[
        ["participant", "experience_level"]
    ].to_string(index=False)
)

print("\nCounts in the defined category order:")
print(df["experience_level"].value_counts(sort=False))

print("\nParticipants at Intermediate level or higher:")
print(
    df.loc[
        df["experience_level"] >= "Intermediate",
        ["participant", "experience_level"],
    ].to_string(index=False)
)

# Codes express ordering; they do not establish equal distances.
print("\nOrdinal codes: Beginner=0, Intermediate=1, Advanced=2")
print(df["experience_level"].cat.codes.tolist())


# ------------------------------------------------------------
# 4. NUMERICAL DATA — DISCRETE
# ------------------------------------------------------------
# Examples: number of projects, requests, errors, customers.
# Values represent counts: 0, 1, 2, 3, ...
# Individual counts are integers, but their average can be decimal.

print("\nDISCRETE: projects_completed")

projects = df["projects_completed"]

print(f"Total projects:   {projects.sum()}")
print(f"Average projects: {projects.mean():.2f}")
print(f"Minimum projects: {projects.min()}")
print(f"Maximum projects: {projects.max()}")

print("\nParticipants who completed at least 4 projects:")
print(
    df.loc[
        projects >= 4,
        ["participant", "projects_completed"],
    ].to_string(index=False)
)


# ------------------------------------------------------------
# 5. NUMERICAL DATA — CONTINUOUS
# ------------------------------------------------------------
# Examples: duration, temperature, distance, response time.
# Measurements can take fractional values.
# Computer storage and measurement precision limit recorded values.

print("\nCONTINUOUS: study_hours")

hours = df["study_hours"]

print(f"Mean hours:              {hours.mean():.2f}")
print(f"Median hours:            {hours.median():.2f}")
print(f"Sample standard deviation: {hours.std():.2f}")
print(f"Minimum hours:           {hours.min():.2f}")
print(f"Maximum hours:           {hours.max():.2f}")

# Convert continuous measurements into ordered intervals.
df["study_time_group"] = pd.cut(
    hours,
    bins=[0, 4, 7, float("inf")],
    labels=["Short", "Medium", "Long"],
    include_lowest=True,
)

print("\nContinuous measurements grouped into ordinal categories:")
print(
    df[["participant", "study_hours", "study_time_group"]]
    .to_string(index=False)
)


# ------------------------------------------------------------
# 6. NUMERICAL DATA — COMBINED SUMMARY
# ------------------------------------------------------------
print("\nSUMMARY OF BOTH NUMERICAL COLUMNS")
print(df[["projects_completed", "study_hours"]].describe().round(2))

print("\nPANDAS STORAGE TYPES")
print(df.dtypes)

# IMPORTANT:
# Statistical meaning is not determined by storage type alone.
#
# - A postal code stored as an integer is still a category.
# - A count stored as 3.0 is still discrete.
# - A duration rounded to 3 seconds is still a measurement
#   of a continuous quantity.