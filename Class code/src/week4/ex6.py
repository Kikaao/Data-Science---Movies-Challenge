"""
ex6.py

Diagonal: histograms showing each feature’s distribution.
Other panels: scatter plots comparing pairs of features.
Colours: identify the three Iris species.

"""

import seaborn as sns
import matplotlib.pyplot as plt

# Load the Iris dataset (requires internet).
iris = sns.load_dataset("iris")

# Compare all numerical features, coloured by species.
sns.pairplot(
    iris,
    hue="species",
    palette="Set1",
    diag_kind="hist",
)

plt.show()