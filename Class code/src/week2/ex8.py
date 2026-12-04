"""
8. Sampling and the Central Limit Theorem
Take repeated samples from a skewed population. 
Their sample means form an approximately bell-shaped 
distribution.
"""

import numpy as np
import matplotlib.pyplot as plt

rng = np.random.default_rng(42)

population = rng.exponential(scale=10, size=10000)

sample_means = []

for _ in range(1000):
    sample = rng.choice(population, size=50, replace=True)
    sample_means.append(np.mean(sample))

print(f"Population mean: {np.mean(population):.2f}")
print(f"Average of sample means: {np.mean(sample_means):.2f}")

plt.figure(figsize=(10, 4))

plt.subplot(1, 2, 1)
plt.hist(population, bins=30, edgecolor="black")
plt.title("Original Population")
plt.xlabel("Value")
plt.ylabel("Frequency")

plt.subplot(1, 2, 2)
plt.hist(sample_means, bins=30, edgecolor="black")
plt.title("Means of Samples of Size 50")
plt.xlabel("Sample mean")
plt.ylabel("Frequency")

plt.tight_layout()
plt.show()

