"""
ex5

The shaded area represents a 95% confidence 
interval for the estimated regression line.
"""

import seaborn as sns
import matplotlib.pyplot as plt

# Load the Iris dataset (requires internet).
iris = sns.load_dataset("iris")

# Scatter plot with a fitted linear regression line.
sns.lmplot(
    x="petal_width",
    y="petal_length",
    data=iris,
    height=6,
    aspect=2,
)

plt.title("Petal Length vs Petal Width")
plt.xlabel("Petal width (cm)")
plt.ylabel("Petal length (cm)")
plt.show()