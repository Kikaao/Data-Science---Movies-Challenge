"""
4. Descriptive statistics: covariance and correlation
Positive covariance: the variables tend to increase together.
Correlation: measures linear association from −1 to +1. 
Values close to +1 indicate a strong positive relationship.
"""
import numpy as np

hours = [1, 2, 3, 4, 5, 6]
marks = [52, 55, 61, 65, 68, 79]

covariance = np.cov(hours, marks)[0, 1]
correlation = np.corrcoef(hours, marks)[0, 1]

print(f"Sample covariance: {covariance:.2f}")
print(f"Correlation: {correlation:.2f}")



######

import matplotlib.pyplot as plt
plt.scatter(hours, marks)
plt.xlabel("Hours studied")
plt.ylabel("Exam mark")
plt.title("Hours studied vs. exam mark")
plt.show()