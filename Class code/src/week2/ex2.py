"""
2. Inferential statistics: confidence interval
Use a sample of students to estimate the average mark 
of the larger student population.


stats.t.interval() calculates a confidence interval 
using Student’s t-distribution.

The Student’s t-distribution is a probability distribution 
used to estimate a population mean when the population 
standard deviation is unknown.

It looks like the normal distribution: symmetric, 
bell-shaped, and centred at zero. 
However, it has heavier tails, meaning it gives more 
probability to values far from zero. 
This accounts for the extra uncertainty from estimating 
the population standard deviation using a sample.

"""

import numpy as np
from scipy import stats

marks = [65, 70, 72, 68, 75, 80, 69, 74, 71, 76]

mean = np.mean(marks)

# what are the lower and upper bounds of a 95% confidence 
# interval for the population mean?

lower, upper = stats.t.interval(
    confidence=0.95,
    df=len(marks) - 1,
    loc=mean,
    scale=stats.sem(marks)
)

print(f"Sample mean: {mean:.2f}")
print(f"95% confidence interval: {lower:.2f} to {upper:.2f}")