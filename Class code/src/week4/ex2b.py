"""
ex2b.py
boxplots

Explain boxplots and outliers

"""

import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np

data = [-10, 2, 3, 4, 5, 6, 7, 8, 9, 50]

tips = sns.load_dataset("tips")
data = tips["total_bill"]

 
plt.boxplot(data)
plt.ylabel("Values")
plt.title("Boxplot of Data")
plt.show()

# when a measurement is an outlier?
# An outlier is a data point that is significantly different from the rest of the data. In a boxplot, outliers are typically represented as individual points outside the "whiskers" of the box.

q3=np.quantile(data, 0.75)  # Third quartile (Q3)
q1= np.quantile(data, 0.25)  # First quartile (Q1)
iqr = q3 - q1  # Interquartile range (IQR)
lower_bound = q1 - 1.5 * iqr
upper_bound = q3 + 1.5 * iqr

print(f"Q1: {q1}, Q3: {q3}, IQR: {iqr}")
print(f"Lower bound: {lower_bound}, Upper bound: {upper_bound}")