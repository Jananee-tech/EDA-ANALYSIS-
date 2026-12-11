# Methodology

The project follows five EDA objectives, one notebook each:

| Objective | Notebook | Output |
|---|---|---|
| Ask meaningful questions | `01_business_questions.ipynb` | Question list, headline KPIs |
| Explore data structure | `02_data_structure.ipynb` | Dtypes, distributions, correlations, data dictionary |
| Identify trends, patterns, anomalies | `03_trends_patterns_anomalies.ipynb` | Time series, profitability, discount, customer, shipping, outlier analysis |
| Test hypotheses, validate assumptions | `04_hypothesis_testing.ipynb` | Normality/variance checks, 8 hypothesis tests with effect sizes |
| Detect data issues | `05_data_quality_issues.ipynb` | Prioritised issue log |

## Cleaning decisions (`src/superstore_eda/data.py`)
1. Joined `Orders` with `People` (regional manager) and `Returns` (returned flag; absent = not returned).
2. Removed 2 exact duplicate lines (all fields equal except `Row ID`).
3. Converted `Postal Code` to text and zero-padded US codes to 5 digits (438 codes had lost a leading zero).
4. Added features: order year/month, ship days, profit margin, loss flag, discount band.
5. Outliers were **kept** (they are real business events); robust statistics are used instead.

## Statistical choices
Sales and profit are heavily skewed and variances are unequal, so non-parametric tests are used
(Spearman, Mann-Whitney U, Kruskal-Wallis) plus chi-square for categorical association.
Effect sizes (rho, rank-biserial, epsilon-squared, Cramér's V) are reported because with ~10k rows
almost any difference is statistically significant.
