"""
ex3.py
violinplots
"""

import seaborn as sns
import matplotlib.pyplot as plt

# Load the example dataset (requires internet).
tips = sns.load_dataset("tips")

sns.set_theme(style="whitegrid")
plt.figure(figsize=(9, 6))

sns.violinplot(
    x="day",
    y="total_bill",
    data=tips,
    hue="day",
    palette="Set1",
    legend=False,
    inner="box",
    cut=0,
)


# sns.violinplot(x="day", 
# y="total_bill", data=tips, 
# palette="Set1", hue="sex", 
# split=True)


plt.title("Distribution of Total Bills by Day")
plt.xlabel("Day")
plt.ylabel("Total bill ($)")
plt.tight_layout()
plt.show()