"""
heatmap

"""
import seaborn as sns
import matplotlib.pyplot as plt

# Load the example dataset (requires internet).
tips = sns.load_dataset("tips")

# Calculate Pearson correlations between numeric columns.
corr = tips.select_dtypes(include="number").corr()

# Plot the correlation matrix.
plt.figure(figsize=(8, 6))

# coolwarm, RdBu_r, BrBG, PiYG, PRGn, PuOr, RdGy, RdYlBu, RdYlGn, Spectral
# colorblind, 
cmap = sns.color_palette("Spectral", as_cmap=True)
sns.heatmap(corr, annot=True, cmap=cmap)

plt.title("Correlation Between Bill, Tip and Party Size")
plt.tight_layout()
plt.show() 