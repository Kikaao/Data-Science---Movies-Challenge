Data visualisations

Histogramm plot
boxplot
violinplot
heatmap


# Statistical methods
- Compare means of two independent groups: Welch’s t-test.
- Compare means of three or more independent groups: ANOVA.
- Examine a monotonic relationship between numerical variables: Spearman’s correlation. It is useful here because party size is a discrete count.
- Pearson measures a linear relationship; Spearman measures a monotonic relationship using ranks.
- Examine association between categorical variables: Chi-square test.


# Statistical hypotheses you can test using the tips dataset:
1. Difference in Mean Tips Between Smokers and Non-Smokers
2. Difference in Mean Tips Between Male and Female Bill Payers
3. Difference in Mean Tips Across Days of the Week
4. Difference in Mean Total Bills Between Lunch and Dinner
5. Relationship Between Party Size and Tip Amount
6. Relationship Between Party Size and Total Bill
7. Difference in Mean Tip Percentage Between Lunch and Dinner
8. Difference in Mean Tip Percentage Between Smokers and Non-Smokers
9. Association Between Smoking Status and Meal Time
10. Association Between Day of the Week and Party Size







For the ten hypotheses above, use these statistical methods:
#	Hypothesis topic	Statistical method
1	Mean tips: smokers vs non-smokers	Welch’s independent-samples t-test
2	Mean tips: male vs female bill payers	Welch’s independent-samples t-test
3	Mean tips across days of the week	One-way ANOVA, or Welch’s ANOVA if variances differ
4	Mean total bills: lunch vs dinner	Welch’s independent-samples t-test
5	Relationship between party size and tip amount	Spearman’s rank correlation
6	Relationship between party size and total bill	Spearman’s rank correlation
7	Mean tip percentage: lunch vs dinner	Welch’s independent-samples t-test
8	Mean tip percentage: smokers vs non-smokers	Welch’s independent-samples t-test
9	Association between smoking status and meal time	Chi-square test of independence; Fisher’s exact test if expected counts are small
10	Association between day of the week and party size	Chi-square test of independence, treating party size as categorical; use a permutation or Monte Carlo approach if expected counts are sparse

