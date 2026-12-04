"""
Discrete and continuous are types of numerical data. Ordinal data are
 categories with a meaningful order.
"""

import pandas as pd
import matplotlib.pyplot as plt

# ============================================================
# 1. CREATE THE DATASET
# ============================================================
df = pd.DataFrame({
    "participant": ["Alice", "Bob", "Carol", "David", "Eva"],
    "programming_language": ["Python", "Java", "Python", "C#", "Java"],
    "experience_level": [
        "Beginner", "Intermediate", "Advanced",
        "Beginner", "Intermediate",
    ],
    "projects_completed": [2, 5, 9, 1, 4],
    "study_hours": [3.5, 6.25, 8.0, 2.75, 5.5],
})

# Nominal categories: no natural order.
df["programming_language"] = df["programming_language"].astype("category")

# Ordinal categories: explicitly define their order.
experience_order = ["Beginner", "Intermediate", "Advanced"]

df["experience_level"] = df["experience_level"].astype(
    pd.CategoricalDtype(
        categories=experience_order,
        ordered=True,
    )
)

# Convert continuous measurements into ordered categories.
df["study_time_group"] = pd.cut(
    df["study_hours"],
    bins=[0, 4, 7, float("inf")],
    labels=["Short", "Medium", "Long"],
    include_lowest=True,
)

print("DATASET")
print(df.to_string(index=False))


# ============================================================
# 2. CATEGORICAL DATA — NOMINAL
# ============================================================
# Categories without a meaningful order.
language_counts = df["programming_language"].value_counts()

print("\nCATEGORICAL: programming_language")
print(language_counts)

print("\nPercentages:")
print(
    df["programming_language"]
    .value_counts(normalize=True)
    .mul(100)
    .round(1)
)

print("\nMost frequent language(s):")
print(df["programming_language"].mode().tolist())


# ============================================================
# 3. ORDINAL DATA
# ============================================================
# Ordered categories; distances between levels are not defined.
experience_counts = (
    df["experience_level"]
    .value_counts(sort=False)
    .reindex(experience_order)
)

print("\nORDINAL: experience_level")
print(experience_counts)

print("\nParticipants sorted by experience:")
print(
    df.sort_values("experience_level")[
        ["participant", "experience_level"]
    ].to_string(index=False)
)

print("\nParticipants at Intermediate level or higher:")
print(
    df.loc[
        df["experience_level"] >= "Intermediate",
        ["participant", "experience_level"],
    ].to_string(index=False)
)


# ============================================================
# 4. NUMERICAL DATA — DISCRETE
# ============================================================
# Counts take whole-number values.
projects = df["projects_completed"]

print("\nDISCRETE: projects_completed")
print(f"Total:   {projects.sum()}")
print(f"Mean:    {projects.mean():.2f}")
print(f"Minimum: {projects.min()}")
print(f"Maximum: {projects.max()}")

# Include unobserved counts so gaps remain visible in the chart.
project_counts = (
    projects.value_counts()
    .reindex(range(0, int(projects.max()) + 1), fill_value=0)
    .sort_index()
)


# ============================================================
# 5. NUMERICAL DATA — CONTINUOUS
# ============================================================
# Measurements can take fractional values.
hours = df["study_hours"]

print("\nCONTINUOUS: study_hours")
print(f"Mean:                      {hours.mean():.2f}")
print(f"Median:                    {hours.median():.2f}")
print(f"Sample standard deviation: {hours.std():.2f}")
print(f"Minimum:                   {hours.min():.2f}")
print(f"Maximum:                   {hours.max():.2f}")

print("\nContinuous measurements converted to ordinal categories:")
print(
    df[["participant", "study_hours", "study_time_group"]]
    .to_string(index=False)
)

print("\nNUMERICAL SUMMARY")
print(df[["projects_completed", "study_hours"]].describe().round(2))

print("\nSTORAGE TYPES")
print(df.dtypes)


# ============================================================
# 6. VISUALIZATIONS
# ============================================================
plt.style.use("ggplot")

fig, axes = plt.subplots(2, 3, figsize=(16, 10))
fig.suptitle(
    "Understanding Statistical Data Types",
    fontsize=20,
    fontweight="bold",
)


# ------------------------------------------------------------
# A. NOMINAL CATEGORICAL DATA — BAR CHART
# ------------------------------------------------------------
ax = axes[0, 0]

bars = ax.bar(
    language_counts.index.astype(str),
    language_counts.values,
    color=["#3498db", "#2ecc71", "#9b59b6"],
)

ax.bar_label(bars, padding=3)
ax.set_title("Nominal: Programming language")
ax.set_xlabel("Language — no natural order")
ax.set_ylabel("Number of participants")
ax.set_ylim(0, language_counts.max() + 1)
ax.yaxis.get_major_locator().set_params(integer=True)


# ------------------------------------------------------------
# B. ORDINAL DATA — ORDERED BAR CHART
# ------------------------------------------------------------
ax = axes[0, 1]

bars = ax.bar(
    experience_order,
    experience_counts.values,
    color=["#aed6f1", "#5dade2", "#21618c"],
)

ax.bar_label(bars, padding=3)
ax.set_title("Ordinal: Experience level")
ax.set_xlabel("Levels shown in their meaningful order")
ax.set_ylabel("Number of participants")
ax.set_ylim(0, experience_counts.max() + 1)
ax.yaxis.get_major_locator().set_params(integer=True)


# ------------------------------------------------------------
# C. DISCRETE NUMERICAL DATA — FREQUENCY BAR CHART
# ------------------------------------------------------------
ax = axes[0, 2]

ax.bar(
    project_counts.index,
    project_counts.values,
    color="#16a085",
    width=0.7,
)

ax.set_title("Discrete: Projects completed")
ax.set_xlabel("Projects — whole-number counts")
ax.set_ylabel("Number of participants")
ax.set_xticks(project_counts.index)
ax.set_ylim(0, project_counts.max() + 1)
ax.yaxis.get_major_locator().set_params(integer=True)


# ------------------------------------------------------------
# D. CONTINUOUS NUMERICAL DATA — HISTOGRAM
# ------------------------------------------------------------
# A histogram groups measurements into numerical intervals.
ax = axes[1, 0]

ax.hist(
    hours,
    bins=[2, 4, 6, 8, 10],
    color="#f39c12",
    edgecolor="white",
)

ax.axvline(
    hours.mean(),
    color="#c0392b",
    linestyle="--",
    linewidth=2,
    label=f"Mean: {hours.mean():.2f} h",
)

ax.set_title("Continuous: Study hours distribution")
ax.set_xlabel("Study hours")
ax.set_ylabel("Number of participants")
ax.set_xticks([2, 4, 6, 8, 10])
ax.yaxis.get_major_locator().set_params(integer=True)
ax.legend()


# ------------------------------------------------------------
# E. CONTINUOUS NUMERICAL DATA — BOX PLOT
# ------------------------------------------------------------
# The box shows the middle 50% of observations.
# The line inside the box marks the median.
# Points beyond the whiskers are potential outliers.
ax = axes[1, 1]

ax.boxplot(
    hours,
    patch_artist=True,
    boxprops={"facecolor": "#d2b4de"},
    medianprops={"color": "#8e44ad", "linewidth": 2},
)

# Overlay individual observations.
ax.scatter(
    [1] * len(hours),
    hours,
    color="#6c3483",
    s=45,
    zorder=3,
)

ax.set_title("Continuous: Spread of study hours")
ax.set_xticks([1], ["Study hours"])
ax.set_ylabel("Hours")


# ------------------------------------------------------------
# F. TWO NUMERICAL VARIABLES — SCATTER PLOT
# ------------------------------------------------------------
ax = axes[1, 2]

ax.scatter(
    df["study_hours"],
    df["projects_completed"],
    color="#2980b9",
    s=85,
)

for row in df.itertuples(index=False):
    ax.annotate(
        row.participant,
        (row.study_hours, row.projects_completed),
        xytext=(5, 5),
        textcoords="offset points",
        fontsize=9,
    )

ax.set_title("Continuous versus discrete")
ax.set_xlabel("Study hours — continuous")
ax.set_ylabel("Projects completed — discrete")
ax.yaxis.get_major_locator().set_params(integer=True)
ax.margins(x=0.2, y=0.2)

plt.tight_layout(rect=[0, 0, 1, 0.95])

# Optional: save the figure before showing it.
# plt.savefig("data_types_visualizations.png", dpi=150, bbox_inches="tight")

plt.show()