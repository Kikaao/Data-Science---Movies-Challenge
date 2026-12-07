"""
ex1

null values exploration
"""

import seaborn as sns
import matplotlib.pyplot as plt

# Load the Titanic dataset (requires internet).
titanic = sns.load_dataset("titanic")

# Visualise missing values.
plt.figure(figsize=(12, 7))

sns.heatmap(
    titanic.isnull(),
    yticklabels=False,
    cbar=False,
    cmap="viridis",
)

plt.title("Missing Values in the Titanic Dataset")
plt.xlabel("Columns")
plt.ylabel("Passengers")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.show()

# Display the number of missing values per column.
print(titanic.isnull().sum())