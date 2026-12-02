# Day 8 — T-Test Analysis & Interpretation

**Engine:** `SciPy (scipy.stats)` & `Statsmodels (CompareMeans, DescrStatsW)`  
**Input Dataset:** `data/processed/statistical_test_dataset.csv` (`n = 1,000` orders)  
**Exported Results:** `data/processed/t_test_results.csv`  
**Significance Level:** $\alpha = 0.05$ (two-tailed)

---

## 1. Summary Table of Executed T-Tests

| Test ID | Comparison (`Group 1` vs `Group 2`) | $n_1$ / $n_2$ | Mean 1 (₹) | Mean 2 (₹) | Mean Diff (₹) | 95% CI of Diff (₹) | $t$ (Welch/1-samp) | $p$-value | Mann-Whitney $p$ | Cohen's $d$ | Result ($\alpha=0.05$) |
| :-: | :--- | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| **H-T1** | Repeat vs. One-Time Buyer | 105 / 895 | 154,036.21 | 137,682.28 | +16,353.93 | [-8,541.93, +41,249.79] | 1.3000 | 0.1960 | 0.2282 | 0.1434 | Fail to Reject $H_0$ |
| **H-T2** | Q4-2025 vs. Q3-2025 | 259 / 237 | 144,511.43 | 128,162.85 | +16,348.59 | [-3,570.19, +36,267.37] | 1.6126 | 0.1075 | 0.0723 | 0.1448 | Fail to Reject $H_0$ |
| **H-T3** | Weekday vs. Weekend | 712 / 288 | 141,893.71 | 133,233.06 | +8,660.65 | [-6,931.24, +24,252.54] | 1.0911 | 0.2757 | 0.2245 | 0.0759 | Fail to Reject $H_0$ |
| **H-T4** | Electronics vs. Non-Electronics | 354 / 646 | 143,442.32 | 137,183.99 | +6,258.33 | [-8,764.16, +21,280.82] | 0.8179 | 0.4137 | 0.5143 | 0.0548 | Fail to Reject $H_0$ |
| **H-T5** | Tier-1 Metro vs. Tier-2 City | 735 / 252 | 141,757.82 | 133,598.52 | +8,159.30 | [-7,454.38, +23,772.98] | 1.0269 | 0.3050 | 0.5630 | 0.0718 | Fail to Reject $H_0$ |
| **H-T6** | National AOV vs. ₹125K Target | 1,000 | 139,399.44 | 125,000.00 | +14,399.44 | [+7,319.00, +21,479.88] | 3.9908 | **0.000071** | — | 0.1262 | **Reject $H_0$** |

---

## 2. Detailed Interpretation (Business + Statistical)

1. **H-T6 (National AOV vs. ₹125,000 Target — Statistically Significant, $p = 0.000071$):**
   - **Interpretation:** Under $H_0: \mu = ₹125,000$, obtaining a sample mean of **₹139,399.44** ($SD = ₹114,100.05, n = 1,000$) has probability $p = 0.000071$. We reject $H_0$ and conclude the business genuinely outperforms its ₹125,000 AOV benchmark by `+₹7,319` to `+₹21,480` (95% CI).
   - **Business Meaning:** Pricing power and multi-unit basket size (`5.43` units/order) are fundamentally strong.

2. **H-T1 (Repeat vs. One-Time Buyer Order Value — Not Significant, $p = 0.1960$):**
   - **Interpretation:** Although Repeat Buyers averaged `+₹16,353.93` more per order (`₹154,036` vs. `₹137,682`), wide order-value dispersion ($SD \approx ₹113\text{K}–₹123\text{K}$) means the 95% CI (`[-₹8.5K, +₹41.2K]`) spans zero (`Mann-Whitney p = 0.2282`).
   - **Business Meaning:** Repeat customers drive growth **primarily by placing additional orders** (`2.02` orders/customer vs. `1.00`), not because every single repeat basket is guaranteed to be larger.

3. **H-T2 (Q4-2025 vs. Q3-2025 Order Value — Not Significant at $\alpha=0.05$, $p = 0.1075$):**
   - **Interpretation:** `Q4-2025` averaged `+₹16,348.59` higher AOV than `Q3-2025` (`p = 0.1075`, Mann-Whitney `p = 0.0723`). While suggestive of festive lift, per-order variance prevents rejecting $H_0$ at 95% confidence.
   - **Business Meaning:** Q4's `+₹7.05M` revenue advantage over Q3 (`₹37.43M` vs. `₹30.37M`) comes from **combined order volume (`259` vs. `237`) and modest AOV lift**, so Q3 campaigns should target **order count** as well as basket promotions.

4. **H-T3 (Weekday vs. Weekend — Not Significant, $p = 0.2757$):**
   - **Interpretation:** The `+₹8,660.65` weekday AOV difference is fully consistent with random variation (`p = 0.2757`, Cohen's $d = 0.076$).
   - **Business Meaning:** Weekdays generate `72.47%` of revenue simply because weekdays represent `5/7 = 71.43%` of days—not because customers spend more per order on weekdays. Do not over-index promotions on weekday vs. weekend splits.

5. **H-T4 (Electronics vs. Non-Electronics — Not Significant, $p = 0.4137$):**
   - **Interpretation:** `Electronics` AOV (`₹143,442`) vs. `Non-Electronics` (`₹137,184`) shows `p = 0.4137` (`d = 0.055`).
   - **Business Meaning:** Statistically confirms **Insight 5**: Electronics leads total revenue (`36.43%`) because it offers **2 SKUs (`Laptop`, `Mobile`)** rather than 1, NOT because Electronics orders cost more per transaction.

6. **H-T5 (Tier-1 Metro vs. Tier-2 Cities — Not Significant, $p = 0.3050$):**
   - **Interpretation:** Excluding `13` `"Unknown"` rows, `Tier-1` (`₹141,758`) vs. `Tier-2` (`₹133,599`) has `p = 0.3050` (`Mann-Whitney p = 0.5630`).
   - **Business Meaning:** Tier-2 buyers (`Patna`, `Gaya`) exhibit comparable per-order purchasing power to Tier-1 metros, validating expansion into Tier-2 cities.

---

## 3. Visual Evidence
- [05_t_test_mean_differences_ci.png](file:///d:/ApexPlanet-Task-4/visualizations/05_t_test_mean_differences_ci.png)
