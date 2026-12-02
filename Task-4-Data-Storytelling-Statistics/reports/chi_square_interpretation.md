# Day 9 — Chi-Square Test of Independence & Interpretation

**Engine:** `SciPy (scipy.stats.chi2_contingency)`  
**Exported Results:** `data/processed/chi_square_results.csv` + individual `H-C1`–`H-C5` observed/expected CSVs in `data/processed/`  
**Significance Level:** $\alpha = 0.05$

---

## 1. Summary Table of Chi-Square Tests

| Test ID | Categorical Pair (`Var 1` × `Var 2`) | $n$ | Shape | $\chi^2$ | DOF | $p$-value | Cramér's $V$ | Min Expected Freq | % Cells $\ge 5$ | Assumption Met? | Result ($\alpha=0.05$) |
| :-: | :--- | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| **H-C1** | `Gender` × `Category` | 1,000 | 2×5 | 9.0936 | 4 | 0.0588 | 0.0954 | 74.82 | 100.0% | **Yes** | Fail to Reject $H_0$ |
| **H-C2** | `City_Tier` × `Category` | 987 | 2×5 | 2.2436 | 4 | 0.6911 | 0.0477 | 38.81 | 100.0% | **Yes** | Fail to Reject $H_0$ |
| **H-C3** | `Age_Group` × `Category` | 1,000 | 5×5 | 10.5361 | 16 | 0.8372 | 0.0513 | 24.17 | 100.0% | **Yes** | Fail to Reject $H_0$ |
| **H-C4** | `Quarter_2025` × `Sales_Tier` | 995 | 4×4 | 7.9443 | 9 | 0.5398 | 0.0516 | 25.72 | 100.0% | **Yes** | Fail to Reject $H_0$ |
| **H-C5** | `Customer_Type` × `Sales_Tier` | 1,000 | 2×4 | 2.2107 | 3 | 0.5298 | 0.0470 | 11.45 | 100.0% | **Yes** | Fail to Reject $H_0$ |

---

## 2. Assumption Verification
For a Pearson Chi-Square Test of Independence to be valid:
1. Observations must be independent counts in mutually exclusive cells (satisfied at order level for H-C1–H-C4, and note for H-C5 that `105` Repeat Buyer orders come from `52` repeat customers, so customer-level clustering is modest at ~`2.02` orders/repeat customer).
2. At least `80%` of cells must have expected frequency $\ge 5$, and no cell $< 1$.
- **Result:** Across **all 5 tests**, `100.0%` of cells had expected frequency $\ge 5$ (minimum expected frequency ranged from `11.45` in `H-C5` to `74.82` in `H-C1`). No Fisher's exact fallback was required.

---

## 3. Detailed Business Interpretation

1. **H-C1 (`Gender` × `Category`: $\chi^2 = 9.0936, p = 0.0588$, Cramér's $V = 0.0954$):**
   - **Interpretation:** Reconciles directly with Task 2's finding (`p = 0.0588`). Just above the `0.05` threshold, with a very small effect size (`V = 0.095 < 0.10`), meaning male and female shoppers buy across all five categories in largely similar proportions.
   - **Action:** Avoid rigid gender-segregated merchandising; keep category promotions inclusive while monitoring subtle `Electronics`/`Education` skews in future larger samples.

2. **H-C2 (`City_Tier` × `Category`: $\chi^2 = 2.2436, p = 0.6911$, Cramér's $V = 0.0477$):**
   - **Interpretation:** `Tier-1 Metro` and `Tier-2` (`Patna`, `Gaya`) consumers buy the exact same product mix (`p = 0.6911`).
   - **Action:** Do not restrict `Electronics` or `Education` catalog assortment in Tier-2 markets; Tier-2 buyers want the full catalog.

3. **H-C3 (`Age_Group` × `Category`: $\chi^2 = 10.5361, p = 0.8372$, Cramér's $V = 0.0513$):**
   - **Interpretation:** Category choice is completely independent of customer age bracket (`18–25` through `56–65`).
   - **Action:** Cross-category bundles (`Laptop` + `Book`, `Mobile` + `Shoes`) can be marketed across all adult age cohorts.

4. **H-C4 (`Quarter_2025` × `Sales_Tier`: $\chi^2 = 7.9443, p = 0.5398$, Cramér's $V = 0.0516$):**
   - **Interpretation:** Excluding the `5` partial-month `Jan 2026` orders, the distribution of `Low`, `Mid`, `High`, and `Premium` orders does not shift significantly across quarters (`p = 0.5398`).

5. **H-C5 (`Customer_Type` × `Sales_Tier`: $\chi^2 = 2.2107, p = 0.5298$, Cramér's $V = 0.0470$):**
   - **Interpretation:** Repeat Buyers and One-Time Buyers fall across `Low`, `Mid`, `High`, and `Premium` order tiers in similar proportions (`p = 0.5298`), reinforcing `H-T1` (`p = 0.1960`).

---

## 4. Visual Evidence
- [06_chi_square_contingency_heatmaps.png](file:///d:/ApexPlanet-Task-4/visualizations/06_chi_square_contingency_heatmaps.png)
