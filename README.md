# Movies challenge (CCS3522 Data Science)

Group project, 70% of the module mark.
Team: Argyris Papoutsogiannopoulos (CSY24079), Stamatis Kaxiris (CSY23127), Konstantinos Plassaras (CSY24080), Yiota Kassi (CSY24121). Deadline: 20/1/27 (Week RA12).
Full handout: `docs/Coursework handout -2026-27.pdf`.

## What the project asks
Explore `movies.csv` (63,000 movies) and find insights that could help decisions in movie production.

**Part 1 - Analysis (notebook + report)**
- Pick **at least 2 research questions** (money, ratings, popularity, release timing, genres, companies).
- Inspect and clean the data, and justify the important cleaning choices.
- Descriptive statistics and visualisations.
- Analyse patterns, differences or relationships.
- Interpret the findings, state limitations, give practical recommendations.
- Include a **sensitivity check** (does the result survive a different cleaning choice?).
- Take care with missing values, zeros and multi-value columns (genres, companies...).
- Keep revenue, profit, ratings and popularity apart. No causal claims from associations.
- Deliver a Jupyter notebook that runs from start to finish, and a **2,000-4,000 word report** with figures and tables.

**Part 2 - Presentation**
- 10-15 minute recorded presentation for a non-specialist audience: method, findings with visuals, recommendations.

**Marking**
| Criterion | Weight |
|---|---|
| Data understanding, preparation, statistics | 30% |
| Code quality and reproducibility | 20% |
| Report: presentation of results | 15% |
| Presentation | 15% |
| Interpretation and recommendations | 10% |
| Report: structure, writing, referencing | 10% |

**Submit:** report -> Turnitin, notebook -> iLearn, presentation -> iLearn.

## What you need installed
- **uv** (https://docs.astral.sh/uv/), it installs Python 3.12 or newer for you if needed
- An editor: VS Code, or just Jupyter in the browser

## Setup (PowerShell, from the project folder)
```powershell
uv sync
uv run jupyter notebook
```
`uv sync` creates `.venv` and installs everything from `pyproject.toml`. Open a notebook from `notebooks/` and run it top to bottom.
To add a package: `uv add packagename` (tell the group first).

## Folders
- `data/raw/` - movies.csv, movies.xlsx, variable descriptions (never edit by hand)
- `data/external/` - third-party data. `cpi_u_annual.csv`: US consumer price index (CPI-U, all items, US city average), annual averages 1913-2023, Bureau of Labor Statistics series CUUR0000SA0, retrieved 6/12/2026 from the BLS public API (never edit by hand)
- `data/processed/` - cleaned data written by the notebooks (not committed, rebuild by running them)
- `docs/` - the handout
- `Class Material/` - code from the weeks of the course, our reference (see "Class Material as reference")
- `notebooks/` - one notebook per person, merged into `movies_challenge.ipynb`, the one we submit
- `report/` - report drafts; figures in `report/figures/`
- `presentation/` - slides and script

## Data notes (movies.csv, 63,000 rows, all status = Released)
- `budget` is 0 for ~78% of rows and `revenue` is 0 for ~80%: zero means **no recorded figure**, not a real zero (streaming releases such as "Enola Holmes" had no box office at all). Only ~8,700 rows have both.
  Those rows are mostly English-language, 1980-2019, bigger films, so results are not about all movies.
- Some budgets are clearly wrong (209 under $1,000, e.g. $11 with $17M revenue), giving absurd ROI. Use medians/log scale, and test with and without them (sensitivity check).
- Money is in each film's own year's dollars. Use `budget_real` and `revenue_real` (2023 dollars, adjusted with CPI-U) whenever you compare money across years. ROI needs no adjustment.
- `popularity` is a recent snapshot: 2023 films average ~86, others ~8-9. Very skewed, so use log. Don't compare across years naively.
- `vote_average` is unreliable with few votes (all rows have at least 14 votes). Set a minimum `vote_count` before ranking.
- `release_date` is `dd/mm/yyyy`, but 272 pre-1900 dates are `yyyy-mm-dd`: parse each format explicitly (`'%d/%m/%Y'`, then `'%Y-%m-%d'` for the rest), because `format='mixed', dayfirst=True` swaps day and month in 72 of the old dates. 27 are missing. 1 January is often a placeholder. 2023 is a partial year.
- `runtime`: 713 zeros, many shorts (<40 min), a few over 600 min. Decide a feature-length filter and say why.
- `genres`, `production_companies`, `production_countries`, `spoken_languages` hold comma-separated lists. Split and explode them (groups overlap). Companies have ~37,000 unique values, so use the top ones.
- Missing: genres 483, companies 6,130, countries 2,141, languages 954. Missingness is not random.
- Titles repeat for different films. Always use `id` as the key.
- Keep revenue, profit/ROI, rating and popularity as separate ideas. Associations are not causes.

## Class Material as reference
The folder `Class Material/` has the code from the weeks of the course. We follow the same way of working in our own notebooks: small numbered steps with short comments, the 8-step cleaning workflow (week 5), named tests with their assumptions checked (weeks 2 and 4), flagged rows kept in a separate file (week 3), and the story "what happened -> when and where -> why -> what should we do" (week 7). When you write code, look at the matching week first and copy its style. Don't edit the files in `Class Material/`.

## Teamwork
See `CONTRIBUTING.md` for the git workflow and `TASKS.md` for who does what.

## Using AI assistants

The module allows generative AI.

- Treat the assistant as a colleague whose work you review. Give it this file and the relevant context, then review its output like any pull request.
- Assistants follow the same rules as people. Everything in this file applies to them.
- Write prompts that stand on their own, so that another person could run them again: what you want, which files, which constraints, what "done" looks like.
- Do not commit assistant configuration files, agent instructions or generated prompt files. Keep them out of the repository with a global ignore file on your own machine.
- No AI attribution lines in commit messages or in code.
