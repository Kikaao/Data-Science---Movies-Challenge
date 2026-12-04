"""
6. Simple linear regression
Fit a line to estimate marks from hours studied.

R-squared describes the proportion of variation in marks 
explained by the fitted line.

For the correlation test, assume independent student pairs 
sampled from an approximately bivariate normal population. 
These tiny datasets are for demonstration; correlation does 
not establish causation.

"""

from scipy import stats
import numpy as np

hours = [1, 2, 3, 4, 5, 6]
marks = [52, 55, 61, 65, 68, 79]

result = stats.linregress(hours, marks)

print(f"Mark = {result.intercept:.2f} + {result.slope:.2f} × hours")
print(f"R-squared: {result.rvalue ** 2:.2f}")

predicted_mark = result.intercept + result.slope * 4
print(f"Estimated mark for 4 hours: {predicted_mark:.2f}")


#################
 
import matplotlib.pyplot as plt
 

hours = np.array(hours) 
predicted_marks = result.intercept + result.slope * hours

# Plot observations and fitted line
plt.scatter(hours, marks, color="blue", label="Actual marks")
plt.plot(
    hours,
    predicted_marks,
    color="red",
    label=f"Mark = {result.intercept:.2f} + {result.slope:.2f} × hours"
)

plt.xlabel("Hours studied")
plt.ylabel("Exam mark")
plt.title(f"Simple Linear Regression (R² = {result.rvalue**2:.3f})")
plt.legend()
plt.grid(alpha=0.3)
plt.show()