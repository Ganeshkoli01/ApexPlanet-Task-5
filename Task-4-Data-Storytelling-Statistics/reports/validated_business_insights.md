# Day 12 — Validated Business Insights

This report links each major business insight from **Day 4** to its **formal statistical evidence** (`Days 8–10`), clearly separating **statistically validated signals** from **non-significant noise**.

---

## 1. Statistically Validated Insights (High Confidence)

| # | Insight | Data Evidence | Statistical Proof | Strategic Implication |
| :-: | :--- | :--- | :--- | :--- |
| **V1** | **Strong Basket Monetization Above Benchmark** | National AOV = `₹139,399.44` (`5.43` units/order) | One-Sample T-Test vs. ₹125K: $t = 3.9908, p = 0.000071$; 95% CI `[₹132,319, ₹146,480]` | Acquisition and basket pricing are healthy; no broad discounting needed. |
| **V2** | **Critical Retention Deficit Across the Base** | Only `52 / 947` customers repeat (`94.51%` single-order buyers); ARPC (`₹147.2K`) ≈ AOV (`₹139.4K`) | Repeat Rate = **5.49%**, 95% Wilson CI **`[4.21%, 7.13%]`** (entirely below 15% benchmark) | Retention is the #1 verified lever for compounding revenue. |
| **V3** | **Electronics Leads Due to 2-SKU Volume, Not Higher Ticket Price** | `Electronics` = `36.43%` (`₹50.78M`), `2` SKUs (`Laptop`, `Mobile`) vs. `1` SKU in all other categories | Welch T-Test `H-T4` (`p = 0.4137, d = 0.055`) + Task 3 Kruskal-Wallis (`p = 0.7345`) | Expanding SKU depth in `Fashion` (`14.23%`) & `Furniture` (`15.44%`) unlocks growth. |
| **V4** | **Universal Purchasing Power Across Demographics & City Tiers** | `Tier-1` AOV `₹141.8K` vs. `Tier-2` `₹133.6K`; Male `₹141.8K` vs. Female `₹136.9K`; `Age r = 0.0013` | `H-T5` (`p = 0.3050`), `H-C1`–`H-C3` (`p = 0.0588–0.8372`), Task 2/3 tests (`p > 0.49`) | Target behavioral **RFM segments**, not age/gender/city-tier price tiers. |

---

## 2. Operationally Important Patterns (Require Controlled Testing / Volume Focus)

| # | Insight | Observed Pattern | Statistical Nuance (`p > 0.05`) | Proper Interpretation |
| :-: | :--- | :--- | :--- | :--- |
| **O1** | **Dormant & Recent High-Spend RFM Pools (`56.68%` of Revenue)** | `At-Risk / Dormant` (`218` cust, `₹44.89M`) & `Big-Ticket Recent` (`135` cust, `₹34.13M`) | Segmentation validated by K-Means (`Silhouette = 0.4336`); observational | Highest-ROI CRM targets; test activation lift via **A/B testing** (`n ≥ 451/arm` for full-base tests). |
| **O2** | **Q3 Revenue Trough (`₹30.37M`) vs. Q4 Peak (`₹37.43M`)** | `+₹7.05M` Q4 revenue lead (`259` vs. `237` orders; `+36.18%` Oct rebound) | Per-order AOV diff (`+₹16.3K`) has `p = 0.1075` (`H-T2`), Power = `36.3%` | Seasonal dip is driven by combined order volume + AOV; schedule Q3 promos to boost order count. |
| **O3** | **Repeat Buyer Order Value (`₹154.0K` vs. `₹137.7K`)** | `+₹16,354` higher AOV on repeat orders (`n=105`) | `H-T1` `p = 0.1960` (`d = 0.143`, Power = `28.4%`); `H-C5` `p = 0.5298` | Do not assume repeat orders automatically carry higher AOV; model repeat ROI conservatively at national AOV (`₹139.4K`). |

---

## 3. Hypotheses Rejected as Actionable Signals (Do Not Over-Invest)

- **Weekday vs. Weekend AOV (`H-T3`, `p = 0.2757`, `d = 0.076`):** `72.47%` weekday revenue matches `5/7 = 71.43%` calendar days; do not run weekend-only price-cut campaigns thinking weekend shoppers spend less.
- **Demographic Category Stereotyping (`H-C1` `p = 0.0588`, `H-C3` `p = 0.8372`):** Category preference is statistically independent of age and weakly/non-significantly related to gender.
