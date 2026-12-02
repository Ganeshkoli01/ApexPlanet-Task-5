# Day 6 — Statistical Hypothesis Testing Plan

**Significance Threshold:** $\alpha = 0.05$ across all primary tests.

---

## 1. Test Selection Matrix

| ID | Variables | Test Method | Assumptions Checked | Robustness / Alternative |
| :--- | :--- | :--- | :--- | :--- |
| **H-T1** | `Customer_Type` vs. `Total_Sales` | Welch's Two-Sample T-Test | Group size ($n_1=105, n_2=895$), Shapiro-Wilk/Skewness, Levene's variance check | Mann-Whitney U + Bootstrap 95% CI |
| **H-T2** | `Quarter` (`Q4-2025` vs. `Q3-2025`) vs. `Total_Sales` | Welch's Two-Sample T-Test | Group size ($n_1=259, n_2=237$), Levene's test, exclude `Q1-2026` | Mann-Whitney U + Cohen's $d$ |
| **H-T3** | `Is_Weekend` vs. `Total_Sales` | Welch's Two-Sample T-Test | Group size ($n_1=712, n_2=288$), Levene's test | Mann-Whitney U + Cohen's $d$ |
| **H-T4** | `Is_Electronics` vs. `Total_Sales` | Welch's Two-Sample T-Test | Group size ($n_1=354, n_2=646$), Levene's test | Mann-Whitney U + Cohen's $d$ |
| **H-T5** | `City_Tier` (`Tier-1` vs. `Tier-2`) vs. `Total_Sales` | Welch's Two-Sample T-Test | Exclude `13` `"Unknown"` rows; $n_1=735, n_2=252$, Levene's test | Mann-Whitney U + Cohen's $d$ |
| **H-T6** | `Total_Sales` vs. `125,000` | One-Sample T-Test (`scipy` & `statsmodels`) | $n = 1,000$ (CLT holds strongly), skewness check | 95% t-CI & Bootstrap CI |
| **H-C1** | `Gender` × `Category` | Chi-Square Independence | Expected frequency $\ge 5$ in all cells (`100%` cells) | Cramér's $V$ effect size |
| **H-C2** | `City_Tier` × `Category` | Chi-Square Independence | Exclude `"Unknown"`; expected freq $\ge 5$ | Cramér's $V$ effect size |
| **H-C3** | `Age_Group` × `Category` | Chi-Square Independence | Expected freq $\ge 5$ in $\ge 80\%$ of cells (min $\ge 1$) | Cramér's $V$ + sensitivity check |
| **H-C4** | `Quarter_2025` × `Sales_Tier` | Chi-Square Independence | Exclude `Q1-2026` (`5` rows); expected freq $\ge 5$ | Cramér's $V$ effect size |
| **H-C5** | `Customer_Type` × `Sales_Tier` | Chi-Square Independence | Expected freq $\ge 5$; if violated, collapse or use Fisher/Monte Carlo | Cramér's $V$ + binary High-Ticket check |

---

## 2. Why Welch's T-Test Is Preferred Over Student's T-Test
- Several comparison groups have **unequal sample sizes** (e.g., `105` Repeat vs. `895` One-Time; `712` Weekday vs. `288` Weekend; `735` Tier-1 vs. `252` Tier-2).
- `Total_Sales` is right-skewed (`skewness = +0.988`), though sample sizes ($n \ge 105$ in every group) comfortably satisfy the **Central Limit Theorem (CLT)** for inference on means.
- **Welch's T-Test** (`scipy.stats.ttest_ind(..., equal_var=False)` and `statsmodels.stats.weightstats.CompareMeans.ttest_ind(usevar='unequal')`) does not assume equal population variances and provides reliable Type I error control. We also report **Mann-Whitney U** as a non-parametric check on medians/ranks and **Cohen's $d$** for practical effect size.

---

## 3. Execution Schedule
- **Day 7:** Validate data quality, outliers, sample sizes, normality, and variance homogeneity (`scripts/data_validation.py`, `notebooks/05_statistical_preparation.ipynb`).
- **Day 8:** Run all 6 T-Tests, compute means, SDs, $t$-statistics, $p$-values, 95% CIs, and effect sizes.
- **Day 9:** Run all 5 Chi-Square Tests, inspect observed vs. expected matrices, verify expected frequency $\ge 5$, and compute Cramér's $V$.
- **Day 10:** Compute 95% Confidence Intervals (AOV, Repeat Rate, City/Category AOVs), Type I/II error power analysis, and Statistical vs. Business Significance synthesis.
- **Day 11:** Document A/B Testing methodology and run a clearly labeled simulated experiment for the 30-day repeat trigger.
