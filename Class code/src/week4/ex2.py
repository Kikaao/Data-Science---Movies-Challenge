"""
ex2.py
boxplots

"""

import seaborn as sns
import matplotlib.pyplot as plt
import plotly.express as px

# Load the bundled Gapminder dataset.
df1 = px.data.gapminder()

# Select two years to keep the chart readable.
df1 = df1[df1["year"].isin([1952, 2007])].copy()

# Treat year as a category.
df1["year"] = df1["year"].astype(str)

sns.set_theme(style="whitegrid")
plt.figure(figsize=(12, 6))

sns.boxplot(
    y="lifeExp",
    x="continent",
    data=df1,
    palette="colorblind",
    hue="year",
)

plt.title("Life Expectancy by Continent: 1952 vs 2007")
plt.xlabel("Continent")
plt.ylabel("Life expectancy (years)")
plt.legend(title="Year")
plt.tight_layout()
plt.show()