# Question 2 essay outline: Do some genres do better in certain release months?

Target: **800-900 words** for this section of the report.
This is an outline only. Write the prose in your own words.
Numbers come from `notebooks/kikaao_genre_month.ipynb` (draft code). Re-check them once Kostas's final version runs.
`[REF]` = a source still to be added. The referencing style is not decided yet.

| Part | Words |
|---|---|
| 2.1 Question and why it matters | ~90 |
| 2.2 Data and method | ~200 |
| 2.3 Findings (4 insights) | ~380 |
| 2.5 Recommendations | ~80 |
| 2.6 Limitations | ~70 |
| **Total** | **~890** |

---

## 2.1 Question and why it matters (~90 words)

**Key points**
- Release date is one of the few things a producer controls after the film is made.
- Question: is the release month linked to how well a film does, and is the pattern **different for different genres**?
- "Doing well" is measured in three separate ways, because the handout says to keep them apart:
  - revenue (box office, in 2023 dollars),
  - ROI (revenue / budget),
  - rating (vote average).
- Optional: one line on known seasonality in the film industry (summer blockbusters, holiday season) [REF].

After a movie is finished the last decision that the producer still controls is the release date. The film industry is known to release the biggest titles on the holiday season, but is the timing equally profitable in every type of the film. **Is the release month associated with how well a film performs, and does this pattern differ between genres?** The performance of each genres is measured in three ways: box office revenue (adjusted to 2023 dollars), ROI (return on investment), audience rating.

---

## 2.2 Data and method (~200 words)

**Key points: data**
- Feature films only (40 min or more), the same rule as in the cleaning section.
- Removed:
  - 1 January dates, because many are a placeholder for "only the year is known";
  - 2023, because it is not a full year.
- Revenue and ROI: the 8,500 films with a believable budget and revenue. Rating: the 26,415 films with 50 or more votes.
- Revenue uses the inflation-adjusted column (`revenue_real`), the same as question 1. ROI needs no adjustment.
- Genres are a list per film, so the data was split into one row per film and genre. A film can be in several genres, so the groups overlap.
- A genre is tested only if every month has 30 or more films. This leaves 12 genres for money and 18 for rating.

**Key points: method (from the class material)**
- Revenue and ROI are very skewed, so we use the log scale and report medians.
- For each genre and measure, compare the 12 months:
  1. Check the assumptions with Shapiro-Wilk (normality) and Levene (equal variances).
  2. Run one-way ANOVA, or Welch's ANOVA if the variances differ.
  3. Run Kruskal-Wallis as the non-parametric check. A result counts only if both tests agree.
- 42 tests at once means about 2 false positives by chance, so we use the Bonferroni correction (p < 0.0012) [REF for Bonferroni].
- Chi-square test of genre × month, to see *when* each genre is released.

**Answer this part gives:** the reader knows what "better" means and why we can trust a significant result.

**Figure/table:** none needed here. Optional: a small table of the three measures and their sample sizes.



The analysis took into consideration films that are 40 minutes or longer and films that were not released on the first of January, since it's the first of the year and it may have been autofilled. Revenue and ROI were analysed for 8,500 films with a realistic budget and revenue. Ratings were analysed for 26,500 movies with at least 50 votes. Since a film can belong to several genres, the data was split into one row per film and genre, so the genre groups overlap. A genre was tested only if every month contained at least 30 films, which left 12 genres for revenue and ROI and 18 for ratings.

Revenue and ROI were scattered, so the data were log transformed and summarised with medians. For each genre, the 12 months were compared using one-way or Welch's ANOVA. Kruskal-Wallis was used as a check. The Bonferroni correction was applied (p<0.0012) and the result was accepted only when both tests were meaningful. The Mann-Whitney U test was used to compare each month with the remainder of the year, and the effect size epsilon squared was used to show the differences.
---

## 2.3 Findings (~380 words, 4 insights)

### Insight 1: The month matters for money, and September is the weakest (~90 words)
- **Evidence:**
  - Median revenue by month: June $74M, July $71M, December $78M, against September $23M.
  - Median ROI: June 2.5 and July 2.3, against September 1.3.
  - September is the busiest month (929 films) but the weakest.
  - Overall ANOVA and Kruskal-Wallis: p < 0.001 for all three measures.
- **Answer:** yes, release month is linked to box-office results. Summer and December are the strong periods, and September is the weak one for almost every genre.
- **Figure:** `q2_overall_by_month.png` (boxplots by month).

Across all genres, films that were released in the holiday seasons, June, July, December earned the highest median revenue from $70M to $80M and as expected the highest median ROI from 2.2 to 2.5. On the other hand September was the weakest month with a median revenue of $23M and ROI of 1.3, while it had the most released movies.

### Insight 2: Genres have different good months (~130 words). This is the core answer
- **Evidence:**
  - Revenue differs by month in **9 of 12 genres**, and ROI in **6 of 12**, after Bonferroni with both tests agreeing.
  - **Summer genres:** Action, Adventure, Fantasy, Sci-Fi and Family peak in May-June, at 2-3× their usual revenue. Their best month is 6-8× their worst.
  - **December genres:** Drama (238% of its usual revenue) and Romance (204%) peak in December, not in the summer. Family is also strong in November (201%).
  - **Horror is the exception:** its ROI shows no month difference (p = 0.21), and its revenue result is not significant after the correction.
- **Answer:** yes, some genres do better in certain months. Blockbuster genres in the summer, Drama and Romance at Christmas, and Horror is not tied to a month.
- **Figure:** `q2_genre_month_heatmaps.png` (top two panels). This is the main figure of the section.

Revenue differed by month in 9 of the 12 and ROI in 6 out of 12 genres. Action, Adventure, Science Fiction and Family peaked in May to June, with roughly 2.4 to 3.3 times their usual revenue and their best months made up for the worst since they earned around 6-8 times their worst. Drama and Romance follow a different pattern with the peak month being the December, that made 2.0 to 2.4 times their usual revenue. At the first glance Horror ROI seemed it had no difference between months. But if we take a closer look in October the Horror genre is the only one with an above average median revenue and it can be explained since it's Halloween.

### Insight 3: Part of the effect is *which* films come out when (~90 words)
- **Evidence:**
  - ROI gaps between the best and worst month (about 2×) are much smaller than the revenue gaps (4-8×).
  - Chi-square: genre and month are associated (p < 0.001; the smallest expected count is 25.9, so the test's assumption holds). Drama, Thriller, Mystery, Crime and History cluster in September-October, Horror in October, and the big genres in June-July.
- **Answer:** the summer and December revenue peaks partly reflect studios releasing their biggest-budget films then. The month is not the only cause, so the result is an association.
- **Figure:** `q2_release_share.png`. Optional, use it if there is space.

The months with the bigger revenue were also months with the biggest films, the median budget was $38M in December and $30M in June, compared with $19M in September. ROI differences between the worst and the best months were 2 times bigger and smaller than the revenue gap. Chi-square test showed that release month and genre are connected. But if we analyze Cramér's V, it can be spotted that the connection is weak and it can be explained since the studios decide when to release their biggest "hits".

### Insight 4: Ratings barely depend on the month (~70 words)
- **Evidence:**
  - The gaps are at most about 0.5 rating points.
  - Only 4 of 18 genres are significant (Comedy, Crime, Drama, Romance).
  - December is slightly higher for Drama and Crime (about +0.2), which could be awards season [REF].
  - With 200 or more votes, only 5 of 13 genres keep the same best month.
- **Answer:** there is no reliable month pattern for ratings. The month affects money, not how much audiences like a film.
- **Figure:** none, or the bottom panel of the heatmap figure.

The release month made little to no difference to the ratings: only 4 out of 18 genres showed a difference of at most 0.5 points, and the month explained only about 0.5% of the differences in ratings.

---

## 2.4 Sensitivity check (~70 words)

**Key points**
- The tests were repeated with:
  - 1 January dates kept,
  - 50 or more films per cell instead of 30,
  - nominal instead of inflation-adjusted revenue,
  - 200 or more votes for ratings.
- Money results do not change:
  - 9 genres stay significant;
  - the best month stays the same for every genre (10 of 12 with nominal revenue).
- The rating result is unstable, which supports Insight 4.

**Answer:** the money conclusions do not depend on our cleaning choices. The rating conclusion is weak on purpose.

**Table:** a small version of the sensitivity table (scenario, significant genres, same best month).

To make sure that the results didn't depend on the cleaning choices, the tests were repeated 4 times, each time with a different choice changed. Keeping the 1 January dates changed nothing. Requiring at minimum 50 films per month left the analysis with fewer genres overall, but every genre kept its best month. Using the revenue without the adjustment still kept 10 out of 12 genres with the same best month. The only change that could change the analysis is using at least 200 votes, where just 5 out of 13 kept their best month and it can confirm that there isn't a reliable rating pattern.

---

## 2.5 Recommendations (~80 words)

- A big Action, Adventure, Fantasy, Sci-Fi or Family film: aim for May-July, with December as the second choice.
- Drama and Romance: December is the strongest month.
- Avoid September if box-office revenue is the goal.
- Horror is less timing-sensitive, so it can use months the big films avoid (less competition).
- Don't pick the month to improve ratings.
- Phrase these as "the data supports…", not "will cause…".

For a studio planning the release of a movie, the analysis suggests 3 things. Action, Adventure, Science Fiction and Family films are best released in May or June. Drama and Romance do the best in December. September should be avoided for most genres. Horror has more balanced months, so Horror films can be released when bigger hits are waiting for the right time.

---

## 2.6 Limitations (~70 words)

- Association, not cause: release month is chosen by studios, and bigger films go to the best months (Insight 3).
- Money results only cover the 8,500 films with recorded budget and revenue, mostly English-language films from 1980-2019. They do not cover all films.
- Genres overlap, so the genre groups are not independent.
- Revenue is box office, not profit (marketing costs and cinema share are missing).
- Ratings are a snapshot from today, not from the release date.
- Not tested: whether the pattern changed over the decades.

The date that the film is released is not random, studios publish their biggest, most expensive films in the summer and December. So partly a good month is affected by the decision of the studios. The revenue and ROI only covers limited films since there is about 15% of the movies from 1980 to 2019. Finally, each film has only one release date, but often a film has many release dates in different countries.

---

## Figures for this section

| File | Where |
|---|---|
| `report/figures/q2_overall_by_month.png` | Insight 1 |
| `report/figures/q2_genre_month_heatmaps.png` | Insight 2 (main figure) |
| `report/figures/q2_release_share.png` | Insight 3 (optional) |
| `report/figures/q2_best_vs_worst.png` | optional, for the presentation |

## Sources still to find

- The dataset source (movies.csv, given on iLearn) [REF]
- Bonferroni correction [REF]
- Seasonality / release timing in the film industry [REF]
- scipy, pandas (software citation, if the team cites software) [REF]

## AI use to declare

The analysis code draft and this outline were made with help from an AI assistant (Claude). Add this to the team's AI-use statement.
