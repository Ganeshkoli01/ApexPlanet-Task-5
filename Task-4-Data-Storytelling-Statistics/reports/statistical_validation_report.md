# Day 10 — Confidence Intervals & Statistical Validation Report

**Engine:** `Statsmodels (DescrStatsW, proportion_confint, TTestIndPower)` + `10,000`-resample Bootstrap  
**Exported Results:** `data/processed/confidence_intervals.csv`, `data/processed/power_analysis.csv`

---

## 1. 95% Confidence Intervals for Key Business Metrics

### A. Core KPIs & Loyalty Segments
| Metric / Segment | $n$ | Point Estimate | 95% $t$ / Wilson CI | 95% Bootstrap CI (10k) | Precision Interpretation |
| :--- | :-: | :---: | :---: | :---: | :--- |
| **National AOV (`Total_Sales`)** | 1,000 | **₹139,399.44** | [₹132,319.00, ₹146,479.88] | [₹132,423.00, ₹146,215.13] | Tight ±5.1% margin; entirely above ₹125K target |
| **Average Basket Size (`Quantity`)** | 1,000 | **5.43 units** | [5.26, 5.61] | [5.26, 5.61] | Very precise (±0.17 units) |
| **Repeat Customer Rate (%)** | 947 | **5.49%** | **[4.21%, 7.13%]** *(Wilson)* | — | Even upper bound (7.13%) is far below 15% benchmark |
| **One-Time Buyer AOV** | 895 | ₹137,682.28 | [₹130,271.45, ₹145,093.10] | [₹130,269.85, ₹145,135.84] | Overlaps heavily with Repeat Buyer CI |
| **Repeat Buyer AOV** | 105 | ₹154,036.21 | [₹130,240.52, ₹177,831.89] | [₹131,091.49, ₹177,458.83] | Wide ±₹23.8K interval due to smaller $n=105$ |

### B. Category & City 95% Confidence Intervals
- **Categories:**
  - `Electronics` ($n=354$): **₹143,442.32** (`[₹131,149, ₹155,735]`)
  - `Grocery` ($n=153$): **₹145,305.30** (`[₹126,950, ₹163,661]`)
  - `Education` ($n=178$): **₹140,627.47** (`[₹123,343, ₹157,912]`)
  - `Furniture` ($n=159$): **₹135,355.73** (`[₹117,962, ₹152,750]`)
  - `Fashion` ($n=156$): **₹127,153.18** (`[₹110,523, ₹143,783]`)
- **Cities (Selected Extremes):**
  - `Bengaluru` ($n=122$): **₹153,881.76** (`[₹131,112, ₹176,652]`)
  - `Pune` ($n=99$): **₹146,597.74** (`[₹123,742, ₹169,453]`)
  - `Patna` ($n=135$): **₹142,859.01** (`[₹124,117, ₹161,601]`)
  - `Gaya` ($n=117$): **₹122,913.33** (`[₹104,398, ₹141,429]`)

**Key Visual Insight:** Nearly all category and city 95% CIs overlap substantially (as shown in [07_city_aov_confidence_intervals.png](file:///d:/ApexPlanet-Task-4/visualizations/07_city_aov_confidence_intervals.png)), visually explaining why multi-group tests (`Kruskal-Wallis`, `ANOVA`, `Welch T-Tests`) yield $p > 0.05$.

---

## 2. Proper P-Value Interpretation & Statistical vs. Business Significance

1. **What a $p$-value IS NOT:** A $p$-value is **not** the probability that $H_0$ is true, nor is $1 - p$ the probability that $H_1$ is true.
2. **What a $p$-value IS:** The probability of observing a test statistic at least as extreme as ours *assuming $H_0$ is true* and sampling assumptions hold.
3. **Statistical vs. Business Significance:**
   - **High Statistical + High Business Significance:** Repeat Customer Rate (`5.49%`, 95% CI `[4.21%, 7.13%]`) vs. a 15% industry benchmark; and National AOV (`₹139.4K`, 95% CI `[₹132.3K, ₹146.5K]`) vs. `₹125K` target (`p = 0.000071`).
   - **Operationally Important Even When Per-Order AOV Difference Is Non-Significant:** In `H-T2`, Q4 generated **₹7.05M more total revenue** than Q3 (`₹37.43M` vs. `₹30.37M`). Even though per-order AOV difference (`p = 0.1075`) is not statistically significant at $\alpha = 0.05$, the combined volume + AOV dip in Q3 (`Aug–Sep`) is operationally real for cash-flow and inventory planning.
   - **Neither Statistically Nor Practically Significant:** Weekday vs. Weekend AOV (`p = 0.2757, d = 0.076`) and Gender/Age/City-Tier category mix (`p = 0.059–0.837, V < 0.10`) should **not** trigger expensive segment-specific pricing campaigns.

---

## 3. Type I Error, Type II Error, Sample Size & Bias Audit

| Concept | Meaning in This Project | Measured Reality (`power_analysis.csv`) |
| :--- | :--- | :--- |
| **Type I Error ($\alpha = 0.05$)** | Falsely claiming a difference exists (e.g., building a costly weekend-only promo when weekday/weekend AOVs are truly equal). | Controlled at `5%` per test; note that running `11` total tests increases family-wise false-positive risk unless interpreted conservatively. |
| **Type II Error ($\beta = 1 - \text{Power}$)** | Missing a real business difference because sample size is too small relative to high order-value variance (`SD ≈ ₹114K`). | For small effects (`d = 0.05–0.14`), achieved power across `H-T1`–`H-T5` was **`13.2%–36.3%`** ($\beta = 63.8\%–86.9\%$). Detecting $d = 0.14$ at `80%` power requires `~750` orders *per group*, whereas detecting a medium effect ($d = 0.30$) requires `176` per group (which `H-T2`–`H-T5` satisfy!). |
| **Selection / Measurement Bias** | Imputed values (`20` Age, `13` `"Unknown"` City), `9` reused `ORD100050` rows, and `5` partial-month `2026-01-01` rows. | Handled transparently by excluding `"Unknown"` in geographic tests (`n=987`), excluding `2026-01-01` in quarterly/monthly tests (`n=995`), and disambiguating `ORD100050`. |
| **Causation Caution** | All `1,000` records are observational. | Statistical associations (or lack thereof) do **not** prove causation; causal claims require randomized **A/B testing** (Day 11). |
