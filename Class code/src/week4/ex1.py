"""
ex1
Histogramm plot


"""

import seaborn as sns
import matplotlib.pyplot as plt
from scipy.stats import norm
import numpy as np
import pandas as pd

# Load Seaborn's example dataset (requires internet).
print("1. Loading dataset")
tips = sns.load_dataset("tips")
print("2. Dataset loaded")


# save tips into csv file

tips.to_csv( "data/tips.csv", index=False)
# print("3. Dataset saved to data/tips.csv")
print("4. Dataset head:")
print(tips.head())


# Fit a normal distribution to the data.
mu, sigma = norm.fit(tips["total_bill"])

# Calculate the fitted normal probability density.
x = np.linspace(tips["total_bill"].min(), tips["total_bill"].max(), 300)
normal_density = norm.pdf(x, loc=mu, scale=sigma)



fig, axes = plt.subplots(1, 2, figsize=(12, 5))

# Approach 1: Specify the column name and DataFrame.
sns.histplot(
    x="total_bill",
    data=tips,
    kde=False,
    color="green",
    ax=axes[0],
)
axes[0].set_title("Using a column name and DataFrame")

# Approach 2: Pass the column directly.
sns.histplot(
    tips["total_bill"],
    kde=True, # Kernel Density Estimation 
    color="green",
    stat="count",
    ax=axes[1],
)
axes[1].set_title("Passing the column directly")



# Add the same normal curve to both plots.
for ax in axes:
    ax.plot(
        x,
        normal_density,
        color="red",
        linestyle="--",
        linewidth=2,
        label=f"Normal (mean={mu:.2f}, SD={sigma:.2f})",
    )
    ax.set_xlabel("Total bill ($)")
    ax.set_ylabel("Probability density")
    ax.legend()

plt.tight_layout()




for ax in axes:
    ax.set_xlabel("Total bill ($)")
    ax.set_ylabel("Number of observations")

plt.tight_layout()
plt.show()