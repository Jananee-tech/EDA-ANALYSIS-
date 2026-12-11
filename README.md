# Superstore Sales: Exploratory Data Analysis

An end-to-end exploratory data analysis of the Superstore sales workbook (10,194 order lines, Jan 2023 to Dec 2026, United States and Canada).
The analysis is organised around five EDA objectives, one notebook each.

## Objectives and where to find them

| # | Objective | Notebook |
|---|-----------|----------|
| 1 | Ask meaningful questions about the dataset before analysis | [`01_business_questions`](notebooks/01_business_questions.ipynb) |
| 2 | Explore the data structure, including variables and data types | [`02_data_structure`](notebooks/02_data_structure.ipynb) |
| 3 | Identify trends, patterns and anomalies | [`03_trends_patterns_anomalies`](notebooks/03_trends_patterns_anomalies.ipynb) |
| 4 | Test hypotheses and validate assumptions | [`04_hypothesis_testing`](notebooks/04_hypothesis_testing.ipynb) |
| 5 | Detect potential data issues or problems | [`05_data_quality_issues`](notebooks/05_data_quality_issues.ipynb) |

All notebooks are committed **with outputs**, so they render directly on GitHub.

## Key findings

* **Growth and seasonality:** sales grew from about 494k (2023) to about 746k (2026) at an overall margin of 12.6%. Q4 (Oct to Dec) carries roughly 38% of annual sales, with November the strongest month.
* **Discounting is the main profit leak:** margin falls from 29.6% on full-price lines to -77.4% above a 40% discount. Every one of the 725 lines discounted 70% or more loses money (617 are Binders). The correlation between discount and margin is strong (Spearman rho = -0.65) and the loss probability depends heavily on discount band (Cramér's V = 0.82).
* **Loss-making sub-categories:** Tables, Bookcases and Supplies lose money overall, while Technology and Office Supplies carry the profit.
* **Customer concentration:** the top 20% of customers generate 48% of sales; 159 of 804 customers (19.8%) have negative lifetime profit.
* **No meaningful difference** in profit by segment (p = 0.13) or in return rate by category (p = 0.66). Region and ship-mode/segment differences are statistically significant but have negligible effect sizes.
* **Shipping:** ship mode strongly determines days to ship (epsilon-squared = 0.60), as expected.
* **Data issues found:** 2 duplicate lines, 438 US postal codes that lost a leading zero, 32 Product IDs with more than one name, and mixed types in `Postal Code`. See the full log in [`reports/data_quality_report.csv`](reports/data_quality_report.csv).

Full numbers: [`reports/hypothesis_test_results.csv`](reports/hypothesis_test_results.csv) and the figures in [`reports/figures/`](reports/figures/).

## Repository structure

```
superstore-eda/
├── README.md
├── requirements.txt
├── .gitignore
├── data/
│   ├── raw/sample_superstore.xls        # original workbook (Orders, People, Returns), never edited
│   └── processed/orders_clean.csv       # cleaned and joined table (generated)
├── notebooks/                           # 01 to 05, one per EDA objective
├── src/superstore_eda/
│   ├── data.py                          # load, join, clean, feature engineering
│   ├── stats.py                         # Cramér's V, Kruskal effect size, normality summary
│   └── viz.py                           # plot style and figure saving
├── scripts/run_pipeline.py              # rebuilds the processed data from raw
├── reports/
│   ├── figures/                         # PNGs produced by the notebooks
│   ├── hypothesis_test_results.csv
│   ├── data_quality_report.csv
│   └── cleaning_log.json
└── docs/methodology.md                  # cleaning and statistical decisions
```

## How to run

```bash
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt

python scripts/run_pipeline.py        # optional: rebuild data/processed/orders_clean.csv
jupyter lab notebooks/                # run the notebooks in order 01 to 05
```

Notebooks add `src/` to the Python path themselves, so no package install is needed.

## Notes and assumptions

* The workbook does not state a currency; figures are reported in the file's own units.
* Orders are one product per line; `Profit Margin = Profit / Sales`.
* Orders with no entry on the `Returns` sheet are treated as not returned.
* Association is not causation: deep discounts are concentrated in certain products (for example Binders), so a follow-up model should control for sub-category.

## Dataset

Sample Superstore data (Tableau-style sample dataset). Check the licence terms of the source you downloaded it from before redistributing the raw file publicly.
