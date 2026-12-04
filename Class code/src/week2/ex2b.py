import numpy as np
import matplotlib.pyplot as plt
from scipy import stats

fig, axes = plt.subplots(2, 3, figsize=(15, 8))

# 1. NORMAL DISTRIBUTION
# Package weights: mean = 500 grams, standard deviation = 10 grams
x = np.linspace(460, 540, 500)

axes[0, 0].plot(x, stats.norm.pdf(x, loc=500, scale=10))
axes[0, 0].set_title("Normal: Package weight")
axes[0, 0].set_xlabel("Weight (grams)")
axes[0, 0].set_ylabel("Probability density")


# 2. STUDENT'S T-DISTRIBUTION
# Compare t with 5 degrees of freedom against standard normal
x = np.linspace(-5, 5, 500)

axes[0, 1].plot(x, stats.t.pdf(x, df=5), label="t: df = 5")
axes[0, 1].plot(
    x, stats.norm.pdf(x),
    linestyle="--", label="Standard normal"
)
axes[0, 1].set_title("Student's t vs Normal")
axes[0, 1].set_xlabel("Standardized value")
axes[0, 1].set_ylabel("Probability density")
axes[0, 1].legend()


# 3. UNIFORM DISTRIBUTION
# Discounts range from 5% to 20%
# scale = upper bound - lower bound
x = np.linspace(0, 25, 500)

axes[0, 2].plot(x, stats.uniform.pdf(x, loc=5, scale=15))
axes[0, 2].set_title("Uniform: Random discount")
axes[0, 2].set_xlabel("Discount (%)")
axes[0, 2].set_ylabel("Probability density")


# 4. BERNOULLI DISTRIBUTION
# One visitor has a 30% probability of purchasing
x = np.array([0, 1])

axes[1, 0].bar(x, stats.bernoulli.pmf(x, p=0.3))
axes[1, 0].set_title("Bernoulli: One visitor")
axes[1, 0].set_xticks([0, 1], ["No purchase", "Purchase"])
axes[1, 0].set_ylabel("Probability")


# 5. BINOMIAL DISTRIBUTION
# Number of buyers among 20 independent visitors
x = np.arange(0, 21)

axes[1, 1].bar(x, stats.binom.pmf(x, n=20, p=0.3))
axes[1, 1].set_title("Binomial: Buyers among 20 visitors")
axes[1, 1].set_xlabel("Number of buyers")
axes[1, 1].set_ylabel("Probability")


# 6. POISSON DISTRIBUTION
# Average of 5 orders per hour
x = np.arange(0, 16)

axes[1, 2].bar(x, stats.poisson.pmf(x, mu=5))
axes[1, 2].set_title("Poisson: Orders per hour")
axes[1, 2].set_xlabel("Number of orders")
axes[1, 2].set_ylabel("Probability")

for ax in axes.flat:
    ax.grid(alpha=0.2)

plt.tight_layout()
plt.show()