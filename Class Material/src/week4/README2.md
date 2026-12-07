population = variables of various types
sample = collection of observations


# Statistical tests

Method	What it tests	Example
One-sample t-test	Whether a population mean equals a specified value	Is the mean tip different from $3?
Student’s independent t-test	Whether two independent groups have equal means, assuming equal variances	Do lunch and dinner have equal mean tips?
Paired t-test	Whether the mean difference between paired measurements is zero	Did spending change for the same customers before and after a promotion?
Mann–Whitney U test	Whether two independent groups have the same distribution; often interpreted through relative ordering	Do dinner tips tend to be larger than lunch tips?
Wilcoxon signed-rank test	Whether paired differences are centered at zero, assuming symmetry	Did customer tips change after a promotion?
Kruskal–Wallis test	Whether three or more independent groups have the same distribution	Do tip distributions differ across days?
Friedman test	Whether three or more related conditions differ in ranks	Do the same customers tip differently under three service conditions?
Fisher’s exact test	Association between categorical variables, especially with small counts in a 2×2 table	Is smoking status associated with lunch versus dinner?
Binomial test	Whether a population proportion equals a specified value	Is the proportion of dinner visits different from 70%?
Two-proportion z-test	Whether two independent population proportions are equal	Does the proportion of smokers differ between lunch and dinner?
McNemar’s test	Whether paired binary outcomes have equal marginal proportions	Did the same customers change their yes/no preference after an intervention?
Kendall’s tau	Rank association between two variables	Do larger parties tend to leave larger tips?
Linear regression tests	Whether predictor coefficients are zero	Is total bill associated with tip after accounting for party size?
Shapiro–Wilk test	Whether data are consistent with a normal distribution	Are model residuals normally distributed?
Levene’s test	Whether groups have equal variances	Is tip variability equal across days?
Kolmogorov–Smirnov two-sample test	Whether two independent samples come from the same continuous distribution	Do lunch and dinner tips differ in distribution?


Two important distinctions:
- Mann–Whitney and Kruskal–Wallis are not automatically tests of medians. That interpretation requires additional assumptions about distribution shapes.
- Paired tests require genuinely matched observations. The tips dataset does not identify repeated measurements of the same customers, so those examples would require another dataset.
For learning, a useful next sequence is one-sample t-test → paired t-test → Mann–Whitney → Kruskal–Wallis → Fisher’s exact test → linear regression.



# Discuss about reliability, validity, bias, independence, significance of the sample



