"""
ex2
titanic dataset

boxplots

"""

import seaborn as sns
import matplotlib.pyplot as plt

# Load the Titanic dataset (requires internet).
titanic = sns.load_dataset("titanic")

plt.figure(figsize=(12, 7))

sns.boxplot(
    x="pclass",
    y="age",
    data=titanic,
    hue="pclass",
    palette="winter",
    legend=False,
)

plt.title("Passenger Age by Ticket Class")
plt.xlabel("Ticket class (1 = First, 2 = Second, 3 = Third)")
plt.ylabel("Age (years)")
plt.tight_layout()
plt.show()