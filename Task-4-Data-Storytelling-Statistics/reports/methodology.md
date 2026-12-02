# Day 15 — Analytical & Statistical Methodology

## 1. Cross-Task Data Integration
- **Source Ledger:** `ApexPlanet_DataAnalytics_Dataset.xlsx` (`Sales_Dataset`, `1,000` rows × `12` columns, `2025-01-01` to `2026-01-01`).
- **Standardization:** Reconciled Task 1 (`day10_final_dataset.csv`), Task 2 (`apexplanet_bi.db`), and Task 3 (`cleaned_dataset.csv`, `customer_segments.csv`, `cohort_retention.csv`).
- **Missingness & Key Governance:**
  - `20` missing `Age` records imputed with median (`41`, preserving `Age_Was_Missing`).
  - `13` missing `City` records retained as `"Unknown"` (preserving `City_Was_Missing`) rather than mode-imputing `Patna`, and excluded (`n = 987`) from geographic hypothesis tests (`H-T5`, `H-C2`).
  - `9` colliding `ORD100050` transactions disambiguated (`ORD100050_1`–`ORD100050_9`) while preserving `Original_Order_ID` and `Is_Reused_Order_ID`.
  - `5` partial-month orders on `2026-01-01` excluded (`n = 995`) from 2025 quarterly/monthly trend tests (`H-T2`, `H-C4`).

## 2. Assumption Checking & Test Selection
- **Normality & Variance:** Evaluated via `scipy.stats.shapiro` ($W = 0.9064, p = 2.79 \times 10^{-24}$) and `scipy.stats.levene` ($p \ge 0.24$ across all 5 two-sample comparisons). Because `Total_Sales` is right-skewed (`skew = +0.988`) with unequal group sizes ($n \ge 105$), **Welch's Two-Sample T-Test** (`equal_var=False`) was used alongside **Mann-Whitney U** non-parametric checks and **Cohen's $d$** effect sizes.
- **Chi-Square Independence:** Executed via `scipy.stats.chi2_contingency` with explicit checks that $\ge 80\%$ of cells have expected frequency $\ge 5$ and minimum expected count $\ge 1$ (achieved `100%` cells $\ge 5$ across all 5 tests), paired with **Cramér's $V$**.
- **Confidence Intervals & Power:** Computed parametric $t$-intervals (`statsmodels.stats.weightstats.DescrStatsW`), `10,000`-resample percentile bootstrap CIs (`seed = 42`), Wilson score 95% proportion CI (`proportion_confint`), and post-hoc/a-priori power (`TTestIndPower`, `NormalIndPower`).
- **Causal Discipline:** No causal claims are drawn from observational tests; causal inference is assigned to a controlled A/B experiment blueprint (`5.49%` baseline, `n ≥ 451`/arm for `+5 pp` MDE at `80%` power).
