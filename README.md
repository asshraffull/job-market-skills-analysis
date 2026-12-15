# Job Market Skills Analysis

Analysis of 500 synthetic Malta job postings: most in-demand skills, average salary by role and by seniority level.

> **Data note:** the dataset in `data/` is **synthetic/sample data** generated for
> portfolio purposes. It does not describe any real business or person.

## Dataset

`data/job_postings.csv` — 500 synthetic postings with role, level, location, yearly salary, semicolon-separated skills and posted date. **Synthetic data** — salaries and demand are illustrative, not real market figures.

## Key insights (from `analysis/analyze.py`)

- Across 500 synthetic postings, the most requested skill is Excel (267 postings, 53%).
- Excel appears in 53% of postings — the single most transferable skill across roles.
- Highest average salary: Data Analyst at €33,879.00/year; lowest: Sales Assistant at €18,925.00/year.
- Senior roles average €33,350.00/year vs €22,623.00 for entry level.

## How to run

Open `index.html` in a browser — the dashboard is plain HTML/CSS/JS with canvas
charts and no external dependencies, so it works offline.

Run the analysis (Python 3, standard library only):

```sh
python3 analysis/analyze.py
```

It reads the CSV in `data/`, prints the headline numbers, and writes
`analysis/insights.md`. The dashboard shows the same computed values.

## Structure

- `index.html`, `style.css`, `script.js` — dashboard
- `data/` — synthetic CSV dataset
- `analysis/analyze.py` — analysis script (standard library only)

Author: MD Ashraful Islam Anik
