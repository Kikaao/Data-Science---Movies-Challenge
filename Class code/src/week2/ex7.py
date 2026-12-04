"""
7. Normal distribution
Generate 1,000 simulated exam marks with a mean of 70 
and a standard deviation of 10.
"""

import numpy as np
import matplotlib.pyplot as plt

rng = np.random.default_rng(42)
marks = rng.normal(loc=70, scale=10, size=1000)

print(f"Mean: {np.mean(marks):.2f}")
print(f"Standard deviation: {np.std(marks):.2f}")

plt.hist(marks, bins=25, edgecolor="black")
plt.xlabel("Simulated mark")
plt.ylabel("Frequency")
plt.title("Normal Distribution")
plt.show()