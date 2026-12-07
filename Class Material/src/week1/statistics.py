"""

"""

# write code to test the statistics functions 


import numpy as np
import matplotlib.pyplot as plt
from scipy import stats

# ============================================================
# 1. CREATE SYNTHETIC DATA
# ============================================================
# A fixed seed makes the example reproducible.
rng = np.random.default_rng(seed=42)

n = 30

# Each position represents the same participant across arrays.
study_hours = rng.uniform(2, 12, size=n)
before = rng.normal(loc=55, scale=8, size=n)

# Simulate improvement associated with study hours plus noise.
after = before + 2 + 1.2 * study_hours + rng.normal(0, 5, size=n)
improvement = after - before

print("First five participants")
for i in range(5):
    print(
        f"Participant {i + 1:2}: "
        f"hours={study_hours[i]:.1f}, "
        f"before={before[i]:.1f}, "
        f"after={after[i]:.1f}, "
        f"change={improvement[i]:+.1f}"
    )


# ============================================================
# 2. DESCRIPTIVE STATISTICS
# ============================================================
print("\nDESCRIPTIVE STATISTICS — FINAL SCORES")

print(f"Mean:                {np.mean(after):.2f}")
print(f"Median:              {np.median(after):.2f}")
print(f"Minimum:             {np.min(after):.2f}")
print(f"Maximum:             {np.max(after):.2f}")
print(f"Range:               {np.ptp(after):.2f}")

# ddof=1 uses the sample variance / standard deviation formula.
print(f"Sample variance:     {np.var(after, ddof=1):.2f}")
print(f"Sample std deviation:{np.std(after, ddof=1):.2f}")

q1, q3 = np.percentile(after, [25, 75])
print(f"First quartile:      {q1:.2f}")
print(f"Third quartile:      {q3:.2f}")
print(f"Interquartile range: {q3 - q1:.2f}")


# ============================================================
# 3. 95% CONFIDENCE INTERVAL FOR MEAN IMPROVEMENT
# ============================================================
mean_change = np.mean(improvement)
standard_error = stats.sem(improvement)

ci_low, ci_high = stats.t.interval(
    confidence=0.95,
    df=n - 1,
    loc=mean_change,
    scale=standard_error,
)

print("\nCONFIDENCE INTERVAL")
print(f"Mean improvement: {mean_change:.2f} points")
print(f"Standard error:   {standard_error:.2f}")
print(f"95% CI:           [{ci_low:.2f}, {ci_high:.2f}]")


# ============================================================
# 4. PAIRED T-TEST
# ============================================================
# Use a paired test because the SAME people were measured twice.
#
# H0: Population mean change = 0.
# H1: Population mean change != 0.
#
# Assumptions:
# - Participants are independent of one another.
# - Differences are approximately normal, especially for small
#   samples, with no severe outliers.

test = stats.ttest_rel(after, before)
alpha = 0.05

print("\nPAIRED T-TEST")
print(f"t statistic: {test.statistic:.3f}")
print(f"p-value:     {test.pvalue:.6g}")

if test.pvalue < alpha:
    print("Reject H0: evidence of a nonzero mean change.")
else:
    print("Do not reject H0: insufficient evidence of a mean change.")

# Paired effect size: mean change / SD of individual changes.
cohens_dz = mean_change / np.std(improvement, ddof=1)
print(f"Paired effect size, Cohen's dz: {cohens_dz:.3f}")


# ============================================================
# 5. PEARSON CORRELATION
# ============================================================
# Measures the strength and direction of a linear relationship.
# r is between -1 and +1.

correlation = stats.pearsonr(study_hours, improvement)

print("\nPEARSON CORRELATION")
print(f"r:       {correlation.statistic:.3f}")
print(f"p-value: {correlation.pvalue:.6g}")


# ============================================================
# 6. SIMPLE LINEAR REGRESSION
# ============================================================
# Model:
# improvement = intercept + slope * study_hours + error

model = stats.linregress(study_hours, improvement)

print("\nLINEAR REGRESSION")
print(
    f"Predicted improvement = {model.intercept:.2f} "
    f"+ {model.slope:.2f} × study_hours"
)
print(f"R-squared: {model.rvalue ** 2:.3f}")
print(f"Slope p-value: {model.pvalue:.6g}")
print(
    f"One additional study hour is associated with "
    f"{model.slope:.2f} additional improvement points."
)

example_hours = 8
prediction = model.intercept + model.slope * example_hours
print(
    f"Predicted mean improvement for {example_hours} hours: "
    f"{prediction:.2f} points"
)


# ============================================================
# 7. VISUALIZE THE DATA AND CHECK ASSUMPTIONS
# ============================================================
fig, axes = plt.subplots(2, 2, figsize=(12, 9))

# A. Distribution of improvement
axes[0, 0].hist(
    improvement, bins=8, color="steelblue", edgecolor="white"
)
axes[0, 0].axvline(
    mean_change, color="red", linestyle="--", label="Mean"
)
axes[0, 0].set_title("Distribution of score improvement")
axes[0, 0].set_xlabel("Improvement (points)")
axes[0, 0].set_ylabel("Participants")
axes[0, 0].legend()

# B. Paired before / after scores
for pre, post in zip(before, after):
    axes[0, 1].plot(
        [0, 1], [pre, post], marker="o", alpha=0.4, color="teal"
    )

axes[0, 1].set_xticks([0, 1], ["Before", "After"])
axes[0, 1].set_ylabel("Score")
axes[0, 1].set_title("Individual participant changes")

# C. Scatter plot and fitted regression line
x_line = np.linspace(study_hours.min(), study_hours.max(), 100)
y_line = model.intercept + model.slope * x_line

axes[1, 0].scatter(study_hours, improvement, color="steelblue")
axes[1, 0].plot(x_line, y_line, color="red", label="Fitted line")
axes[1, 0].set_xlabel("Study hours")
axes[1, 0].set_ylabel("Improvement (points)")
axes[1, 0].set_title("Study hours versus improvement")
axes[1, 0].legend()

# D. Normal Q-Q plot of the paired differences
# Points close to the line support approximate normality.
stats.probplot(improvement, dist="norm", plot=axes[1, 1])
axes[1, 1].set_title("Normal Q-Q plot of improvement")

plt.tight_layout()
plt.show()
