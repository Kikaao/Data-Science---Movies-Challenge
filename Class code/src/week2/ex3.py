"""
3. Inferential statistics: hypothesis test
Test whether the population’s average mark differs from 70.

stats.ttest_1samp() performs a one-sample t-test:
 it tests whether a population mean differs 
 from a specified value, using sample data.

 
 the null hypothesis is that the population mean equals
    the specified value (70 in this case).
the alternative hypothesis is that the population mean differs
    from the specified value.
"""

from scipy import stats

p_value_setting = 0.05
population_mean_hypethesis =70

marks = [65, 70, 72, 68, 75, 80, 69, 74, 71, 76]

# what is the p-value for the hypothesis test 
# that the population mean differs from 70?

t_statistic, p_value = stats.ttest_1samp(
            marks, popmean=population_mean_hypethesis)

print(f"P-value: {p_value:.4f}")

if p_value < p_value_setting:
    # assuming a significance level of 0.05, we reject the null hypothesis
    print(
        f"Evidence that the population mean differs from {population_mean_hypethesis}.")
else:
    # assuming a significance level of 0.05, we fail to reject the null hypothesis
    print(
        f"Not enough evidence that the population mean differs from {population_mean_hypethesis}.")