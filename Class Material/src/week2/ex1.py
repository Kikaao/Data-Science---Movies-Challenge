"""
1. Descriptive statistics
Summarize the marks of five students.

"""

import numpy as np

marks = [60, 70, 70, 80, 90]

print("Mean:", np.mean(marks))
print("Median:", np.median(marks))
print("Minimum:", np.min(marks))
print("Maximum:", np.max(marks))
print("Range:", np.ptp(marks))
print("Standard deviation:", np.std(marks))