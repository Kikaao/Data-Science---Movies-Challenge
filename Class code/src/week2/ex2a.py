"""
compare t-distribution to normal distribution

"""

import numpy as np
import matplotlib.pyplot as plt
from scipy import stats

x = np.linspace(-5, 5, 1000)

# Standard normal distribution
plt.plot(
    x, stats.norm.pdf(x),
    color="black", linestyle="--", linewidth=2,
    label="Standard normal"
)

# Student's t-distributions
for df in [2, 5, 30]:
    plt.plot(x, stats.t.pdf(x, df), label=f"t-distribution (df={df})")

plt.title("Student's t-distribution vs Standard Normal")
plt.xlabel("Value")
plt.ylabel("Probability density")
plt.legend()
plt.grid(alpha=0.3)
plt.tight_layout()
plt.show()

