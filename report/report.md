# What the averages hide: budget, release month and audience ratings in 63,000 films

CCS3522 Data Science, Assessment 1: Movies challenge

Group members

- Argyris Papoutsogiannopoulos, CSY24079
- Stamatis Kaxiris, CSY23127
- Konstantinos Plassaras, CSY24080
- Yiota Kassi, CSY24121

## Summary

A producer has to decide how much to spend on a film and when to release it, and later has to read the reactions of the audience. We used a dataset of 63,000 films to ask one question about each step: whether cheap films are really a good bet, whether the best release month depends on the genre, and when audiences and the box office disagree.

Each answer changed when we looked behind the usual summary figure. Among films under \$5M with a recorded revenue, 66.5% took in more than their budget, but when the films without a recorded revenue are counted, the share can be anywhere between 24.3% and 87.7%. Release month matters for revenue in nine of twelve genres, and the best month depends on the genre. Ratings and return usually agree, but dramas are often loved without earning back their budget, and horror films are often hits in spite of low ratings.

## 1. Introduction

Film production is expensive and uncertain, and much of the advice about it rests on averages: low-budget films give the best return, summer is the best time for a release, good films make money. An average is easy to quote, but it can hide which films were counted, or groups that behave differently from the rest. This report looks at three such averages.

The questions follow the order of a producer's decisions.

1. Budget: are cheap films really a good bet, or do we only see the ones whose box office was recorded?
2. Release: do some genres do better in certain release months?
3. Reception: when do audiences and the box office disagree?

The first question answers a published recommendation. Lee and Lim (2018) compared 3,309 films, found the highest mean return on investment for budgets under \$20M, and advised studios to concentrate on smaller films. They had to leave out films without complete box-office figures. Lash and Zhao (2016) dropped 17% of the films in their period for the same reason and warned that this may introduce bias. We wanted to know how large the effect of the missing films can be.

Throughout the report, revenue is what cinemas took in, return on investment (ROI) is revenue divided by budget, and the rating is the average score given by users of a film website. None of these is profit, because cinemas keep part of the ticket price and marketing is not in the budget. We did not use the popularity column for conclusions, because it is a recent snapshot that favours new films.

## 2. Data and preparation

### 2.1 The dataset

The file `movies.csv` has one row for each of 63,000 released films and 15 columns, among them the release date, budget, revenue, rating, number of votes and genres. The identifiers match those of The Movie Database (TMDB), which describes itself as a community-built database (TMDB, no date). The figures were therefore probably entered by volunteers, and a gap may only mean that nobody entered the value.

The most important property of the data is how much of the money information is missing. A budget is known for 13,530 films and a revenue for 12,889, and only 8,705 films have both. The films with money data are also not typical: 82% are in English, against 59% of all films, and 84% were released between 1980 and 2019.

### 2.2 Cleaning decisions

Table 1 lists the decisions that affect the results. We flagged suspicious values and kept the original columns, so that each decision could be tested later.

**Table 1. Main cleaning decisions**

| Issue | Decision | Reason |
|---|---|---|
| Budget, revenue or runtime of 0 | Treated as missing, not filled in | Zero means that no figure is available. Filling about 80% of a column would invent most of the data. |
| Budget or revenue under \$1,000 (209 and 141 films) | Treated as missing | Likely entry errors. One film has a budget of \$11 and a revenue of \$17M. |
| Revenue exactly equal to budget (26 films) | Both treated as missing | One value was probably copied into the other. |
| Two date formats | Each format read separately | A single flexible reading swapped day and month in 72 films. |
| Films under 40 minutes or with unknown runtime | Left out of the analysis | Production decisions concern feature films. |
| Lists of genres and companies | One row per film and value | A film can have several genres, so genre groups overlap. |
| Ratings with few votes | At least 50 votes required | With few votes, a single vote moves the average. |
| Extreme but plausible values | Kept | Real hits are part of the subject. We use medians and logarithmic scales. |

Money from different years cannot be compared directly. We converted budgets and revenues to 2023 dollars with the annual average of the US consumer price index (CPI-U, all items, US city average; Bureau of Labor Statistics, 2026). The conversion matters: the median budget of the films with money data rises from \$3.0M in the 1960s to \$20.0M in the 2020s in the dollars of each year, but falls from \$30.5M to \$22.5M in 2023 dollars. ROI needs no conversion, because budget and revenue belong to the same year.

### 2.3 Do the cleaning rules change the results?

We repeated a simple summary of the money data under five sets of rules, for example with very small values kept or with short films included. The median ROI stayed between 1.88 and 1.90, and the share of films with revenue above budget between 66.9% and 67.5%. Only the mean ROI reacted: it rose from 6.3 to 656.5 when budgets under \$1,000 were kept. This is why we report medians and not means.

The cleaning rules are therefore not the weak point. All five versions, however, use only films with a known revenue. Question 1 examines what that choice does.

## 3. Methods

Money is heavily skewed, so we compared groups on a logarithmic scale and described them with medians. For two or more groups we checked normality with the Shapiro-Wilk test and equal variances with Levene's test, and then ran a one-way ANOVA, or Welch's ANOVA when the variances differed. Because normality was usually rejected, we also ran the Kruskal-Wallis test, which does not need it. Pairs of groups were compared with the Mann-Whitney test, categories with the chi-square test, and the direction of a relation with Spearman's correlation.

We ran many tests, and some would be significant by chance. We used the Bonferroni correction (NIST/SEMATECH, 2022a): with 42 tests, for example, a result counts only if p is below 0.05 / 42 = 0.0012. With thousands of films, even a trivial difference can be significant, so we also report effect sizes: epsilon-squared for Kruskal-Wallis and Cramér's V for tables, both from 0 (no relation) to 1 (Tomczak and Tomczak, 2014).

For missing revenues we used the options presented in the module: listwise deletion, subgroup imputation, and a sensitivity analysis with the worst outcome (CCS3522 Data Science, 2026). The analysis was done in Python with pandas (McKinney, 2010) and SciPy (Virtanen et al., 2020). The notebook runs from the raw file to every figure in this report and tests its own functions on small examples with known answers.

## 4. Question 1: Are cheap films really a good bet?

### 4.1 The usual answer

We studied 11,290 feature films from 1980 to 2022 with a usable budget. TV movies were left out, because they normally have no box office. We placed the films in five budget tiers in 2023 dollars.

The usual approach keeps only the 7,630 films that also have a revenue. On these films, cheap films look attractive (Table 2). The median film under \$5M took in 2.26 times its budget, more than the three middle tiers and about as much as films of \$120M and over (2.44). The difference between the lowest and the highest tier is not significant (Mann-Whitney, p = 0.784). The tiers do differ overall (Kruskal-Wallis, p < 0.001), but the budget tier accounts for only about 2% of the variation (epsilon-squared 0.022). Budget and ROI have almost no correlation (0.024), because ROI falls and then rises again as budgets grow.

**Table 2. Films by budget tier, 1980-2022**

| Budget (2023 dollars) | Films | With a recorded revenue | Median ROI, recorded films | Revenue above budget, recorded films | Worst to best outcome, all films |
|---|---|---|---|---|---|
| Under \$5M | 3,240 | 36.6% | 2.26 | 66.5% | 24.3% to 87.7% |
| \$5-20M | 3,252 | 64.9% | 1.36 | 57.8% | 37.5% to 72.6% |
| \$20-60M | 2,855 | 87.0% | 1.52 | 61.5% | 53.5% to 66.5% |
| \$60-120M | 1,201 | 93.8% | 1.76 | 69.5% | 65.2% to 71.4% |
| \$120M and over | 742 | 97.8% | 2.44 | 83.7% | 81.9% to 84.1% |

### 4.2 The films we do not see

The third column of Table 2 shows the problem. Almost two of every three films under \$5M have no recorded revenue, against one in fifty in the highest tier (Cramér's V 0.48). The missing films are also different from the recorded ones. Under \$5M the recorded films have a median of 119 votes and the others 37, and their ratings are higher too (6.5 against 5.7). The revenues are clearly not missing completely at random. Deleting these films keeps the better-known part of the cheap films and drops the rest.

We cannot recover the missing revenues, but we can calculate the limits of what they could change (Figure 1). If every unrecorded film under \$5M failed to reach its budget, the success rate of the tier would be 24.3%. If every one succeeded, it would be 87.7%. A 95% confidence interval for the recorded films (Wilson method; NIST/SEMATECH, 2022b) is only five points wide, from 63.8% to 69.1%. It looks precise, but it covers sampling error only.

![Figure 1](figures/q1_success_range.png)

**Figure 1. Share of films with revenue above budget. The grey bar shows the limits set by the missing films.**

Subgroup imputation, which gives an unrecorded film the success rate of recorded films with a similar budget and number of votes, leads to 64.6%. This is close to the usual figure, but it assumes that the missing films behave like the recorded ones, and no test can confirm that.

### 4.3 What can still be said

Some comparisons hold whatever the missing films did, because the worst outcome of one tier is better than the best outcome of another. Films of \$120M and over exceed their budget more often than films in the three middle tiers. To reach even the worst figure of the top tier, 90.8% of the unrecorded films under \$5M would have to be successes, against 66.5% of the recorded ones. This makes it unlikely that cheap films do as well as the largest ones, though it does not rule it out.

Cheap films are ahead in one respect. At least 6.5% of them took in more than ten times their budget, against at most 3.4% of the top tier. They offer a better chance of a very large multiple, but the chance is small.

Reaching the budget is a low bar. Lee and Lim (2018) estimate, from figures in The Economist, that studios keep about 52.5% of the domestic and 42.5% of the foreign box office. This means that a film needs roughly 1.9 to 2.4 times its budget to recover its production cost, before marketing. Above 2.5 times the budget, the result for films under \$5M lies between 17.2% and 80.6%, and the comparison with every other tier stays open.

We repeated the analysis in six other ways: with nominal dollars, with older films, with TV movies, up to 2014 only, in English only, and with five equal groups per year. The large gap in the lowest tier appears every time. The advantage of the top tier depends on where that tier begins: when it is the most expensive fifth of each year, the required 90.8% falls to 71.4%, and the lead of cheap films at ten times the budget becomes a tie.

Our data therefore neither confirms nor rejects the advice to prefer low budgets. It shows that the advice depends on films we cannot see.

## 5. Question 2: Do some genres do better in certain release months?

### 5.1 Approach

We left out films dated 1 January, because this date is often a placeholder for an unknown day, and films from 2023, because that year is incomplete. Revenue and ROI were studied for 8,500 films and ratings for 26,415 films with at least 50 votes. A genre was tested only if every month had at least 30 films, which left 12 genres for money and 18 for ratings. A result counts only when ANOVA and Kruskal-Wallis both pass the Bonferroni threshold.

### 5.2 Findings

For all genres together, films released in June, July and December have the highest median revenue (\$74M, \$71M and \$78M) and the highest median ROI (2.5, 2.3 and 2.2). September is the weakest month, with a median revenue of \$23M and an ROI of 1.3, although it has the most releases (929 films).

This overall pattern hides large differences between genres (Table 3 and Figure 2).

**Table 3. Genres in which results differ by release month**

| Measure | Genres tested | Genres with a significant difference | Effect size (epsilon-squared) |
|---|---|---|---|
| Revenue | 12 | 9 | 0.028 to 0.082 |
| ROI | 12 | 6 | 0.015 to 0.044 |
| Rating | 18 | 4 | 0.002 to 0.031 |

Action, Adventure, Fantasy, Science Fiction and Family films have their best month in May or June, with a median revenue of 2.4 to 3.3 times the usual level of the genre. Drama and Romance have their highest revenue in December, at 2.4 and 2.0 times their usual level. Horror is the genre least tied to timing: neither its revenue nor its ROI differs significantly between months. It is the only genre above its usual revenue in October, the month of Halloween, but its highest months are July and August.

![Figure 2](figures/q2_genre_month_heatmaps.png)

**Figure 2. Median result of each genre by release month, compared with the genre's own median. For revenue and ROI, 100 is the usual level of the genre.**

A best month exists in every list of twelve, even by chance, so we also compared each month with the rest of the year inside each genre. September is significantly lower for revenue in six genres (Action, Adventure, Comedy, Drama, Romance and Thriller) and for ROI in three (Comedy, Drama and Romance). December is significantly higher for revenue in five genres, but for ROI only in Drama.

Ratings hardly change with the month. The gap between the best and the worst month is at most about half a point, only four of the 18 genres show a significant difference, and the month accounts for about 1% of the variation in those four.

### 5.3 Is it the month or the films?

Part of the pattern comes from which films are released when. The median budget is \$38M in December and \$30M in June, but only \$19M in September. Accordingly, the gap between the best and the worst month is smaller for ROI (1.9 to 2.9 times) than for revenue (2.6 to 7.8 times). Einav (2007) reached a similar conclusion with weekly US data: underlying demand is much less seasonal than sales, because the biggest films are released when demand is highest. Genres are also released unevenly over the year, although this association is small (Cramér's V 0.055).

The findings on money are stable. Keeping the 1 January dates changes nothing. When we require 50 films per month, fewer genres can be tested, but each of them keeps its best month. With nominal dollars the best month stays the same in 10 of the 12 genres. The rating results are not stable: with at least 200 votes, only 5 of 13 genres keep the same best month.

## 6. Question 3: When do audiences and the box office disagree?

### 6.1 Approach

We call a film loved when its rating is 7 or more, and disliked when it is below 6. These cut-offs separate roughly the highest and the lowest quarter of our films. A flop has an ROI below 1, and a hit has an ROI above 2.5, following the break-even reasoning in section 4.3. We used 6,589 feature films from 1980 to 2019 with money data and at least 50 votes. Later years were left out, because films released on streaming services during the closure of cinemas look like flops.

### 6.2 Ratings and money usually agree

Rating and ROI move in the same direction, but the relation is loose (Spearman 0.34). Of the loved films, 59.2% were hits and 17.8% were flops. Of the disliked films, 23.7% were hits and 48.6% were flops. The two sides disagree in 724 films, 11% of the total: 280 loved flops, such as *The Iron Giant*, and 444 disliked hits, such as *Fifty Shades of Grey*.

### 6.3 The genres behind the disagreement

The two kinds of disagreement come from different genres (Figure 3). Loved flops are mostly dramas: 213 of the 280. They make up 7.1% of all dramas, against 1.9% of the other films. History, War and Animation also have more than their share, but most History and War films are dramas as well, so these are not separate findings. Disliked hits are most common in Horror, at 18.2% of the genre against 5.1% of the other films, followed by Comedy (8.8% against 5.5%).

![Figure 3](figures/q3_disagreement_by_genre.png)

**Figure 3. Loved flops and disliked hits as a share of each genre's films, 1980-2019.**

A genre with many highly rated films will have more loved flops even if its films are no riskier. We therefore compared only films with the same kind of rating. For History, War and Comedy, most of the difference disappears: they stand out because of their ratings. In four genres the money result is also different:

- Loved dramas flopped more often than other loved films (20.7% against 12.3%), and disliked dramas were hits less often than other disliked films (13.2% against 27.5%).
- Disliked horror films were hits more often than other disliked films (37.4% against 20.1%).
- Disliked crime films were hits less often (14.1% against 25.3%).
- Loved action films flopped less often (9.8% against 19.8%), and disliked action films were hits less often (17.9% against 26.2%).

### 6.4 What else goes with a loved flop

Loved flops have far fewer votes than loved hits (medians 777 and 3,356), which partly reflects the size of the audience. Loved flops are also less often in English (62.1% against 76.0%) and had somewhat smaller budgets (\$19.2M against \$27.9M). The typical loved flop is a modest film that pleased a small audience. Disliked horror films are cheap, with a median budget of \$12.6M against \$33.9M for other disliked films, and a small budget is easier to multiply.

We repeated the analysis with other cut-offs, a stricter vote limit, other periods, without films that had almost no box office, and in English only. No result changed direction in any version. The most stable findings are the disliked hits in Horror and the general pattern of Drama. The higher flop rate among loved dramas is less certain: it is no longer significant with stricter cut-offs or without the years after 2014.

## 7. Recommendations

1. Ask how many films stand behind a success rate, and how many were left out. For films under \$5M, a statement to an investor should give the range from 24% to 88%, and not the single figure of 66%.
2. Treat a cheap film as a long shot with a small stake. Even among recorded films under \$5M, only 17.6% passed ten times their budget. A plan that depends on a big win should spread the money over several films.
3. Choose the release month by genre. The data supports May or June for large action, adventure, fantasy, science fiction and family films, and December for drama and romance. September is a weak choice for revenue in the six genres named in section 5.2.
4. Set the budget of a drama for the audience it can realistically reach. One loved drama in five took in less than its budget, so a good reception should not be counted on to close the gap.
5. Do not reject a cheap horror project only because a weak reception is expected, and do not choose a release month in the hope of better ratings.

These recommendations describe where past films did better and promise nothing about a new one.

## 8. Limitations

The main limitation is missing data. Besides the unrecorded revenues in question 1, there are 32,272 feature films from the same years without a usable budget. We cannot place them in any tier, and our ranges say nothing about them. Questions 2 and 3 use only films with both figures, so they inherit the same gap.

Revenue covers cinemas only. It leaves out streaming, television and home video, and a missing revenue is not the same as a failure. The adjustment to 2023 dollars uses US consumer prices, although revenue is worldwide.

Ratings come from the users of one website, who mostly chose to watch the films they rated. They were given after the release and partly many years later, so a producer cannot know them when deciding on a budget.

Films have several genres, so the results of different genres overlap and are not independent. Budget tiers and rating cut-offs are our own choices, which we tested against alternatives.

Finally, all results are associations. Studios choose the budget, the genre and the month together, and expect some films to sell better than others. Our data cannot separate the effect of one decision from the rest.

## 9. Conclusion

We asked three questions about film production and found the same lesson in each. The success rate of cheap films describes mainly the films whose revenue was recorded, and the missing ones could change it completely. The best release month of all films is not the best month of every genre. The general link between ratings and return hides genres in which a good film often loses money and a weak one often earns it.

For a producer, the practical message is to ask what a figure leaves out before using it. For further work, the most useful step would be to look up the missing revenues for a random sample of the 2,055 unrecorded films under \$5M. A few hundred verified figures would narrow the range in question 1 more than any statistical method applied to the present data.

## Use of generative AI

All four group members used Claude (Anthropic) to help with the analysis code, the report outline and text, and the presentation slides and script. The team then met online and checked the work together. We remain responsible for the accuracy of all content.

## References

Bureau of Labor Statistics (2026) *Consumer Price Index frequently asked questions*. Available at: https://www.bls.gov/cpi/questions-and-answers.htm (Accessed: 23 December 2026). Index values: series CUUR0000SA0, annual averages 1913-2023, retrieved 6 December 2026 from the BLS public data API.

CCS3522 Data Science (2026) *Missing data*. Lecture slides 03.01, Computer Science Department.

Einav, L. (2007) 'Seasonality in the U.S. motion picture industry', *RAND Journal of Economics*, 38(1), pp. 127-145.

Lash, M.T. and Zhao, K. (2016) 'Early predictions of movie success: the who, what, and when of profitability', *Journal of Management Information Systems*, 33(3), pp. 874-903. Read in the authors' version: https://arxiv.org/abs/1506.05382.

Lee, Y.H. and Lim, R.S.Y. (2018) 'At the movies: some stylized facts on investment returns and consumption patterns', *International Journal of Business and Economics*, 17(2), pp. 123-142. Available at: https://ijbe.fcu.edu.tw/past_issues/NO.17-2/pdf/vol_17-2-3.pdf (Accessed: 23 December 2026).

McKinney, W. (2010) 'Data structures for statistical computing in Python', *Proceedings of the 9th Python in Science Conference*, pp. 56-61. doi: 10.25080/Majora-92bf1922-00a.

NIST/SEMATECH (2022a) 'Bonferroni's method', *e-Handbook of Statistical Methods*, section 7.4.7.3. Available at: https://www.itl.nist.gov/div898/handbook/prc/section4/prc473.htm (Accessed: 23 December 2026).

NIST/SEMATECH (2022b) 'Confidence intervals', *e-Handbook of Statistical Methods*, section 7.2.4.1. Available at: https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm (Accessed: 23 December 2026).

TMDB (no date) *About TMDB*. Available at: https://www.themoviedb.org/about (Accessed: 23 December 2026).

Tomczak, M. and Tomczak, E. (2014) 'The need to report effect size estimates revisited. An overview of some recommended measures of effect size', *Trends in Sport Sciences*, 1(21), pp. 19-25.

Virtanen, P. et al. (2020) 'SciPy 1.0: fundamental algorithms for scientific computing in Python', *Nature Methods*, 17(3), pp. 261-272. doi: 10.1038/s41592-019-0686-2.
