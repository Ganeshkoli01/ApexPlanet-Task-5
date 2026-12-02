# Existing Business Findings (Synthesized from Tasks 1, 2 & 3)

All figures below are verified directly against `data/raw/task3_cleaned_dataset.csv`, `data/raw/task3_kpi_results.csv`, `data/raw/task3_customer_segments.csv`, and Task 1/2/3 reports.

---

## 1. Core Verified KPIs

| KPI | Verified Value | Scope & Interpretation |
| :--- | :---: | :--- |
| **Total Gross Revenue** | **₹139,399,439.65** | Across `1,000` completed orders (`2025-01-01` to `2026-01-01`). |
| **Average Order Value (AOV)** | **₹139,399.44** | High-ticket average basket; median order value is `₹108,594.02` (right-skewed, `+0.988`). |
| **Repeat Customer Rate** | **5.49%** (`52 / 947`) | **Critical finding:** `895` customers (`94.51%`) purchased only once. |
| **Average Revenue Per Customer (ARPC)** | **₹147,201.10** | Only `5.6%` above AOV due to the `5.49%` repeat rate. |
| **Average Basket Size** | **5.43 units / order** | `5,435` total units sold across `1,000` orders (`1` to `10` units/order). |

*(Metrics not supported by the source schema — Conversion Rate, Cart Abandonment, COGS/Profit Margin — are deliberately excluded.)*

---

## 2. Most Important Business Findings from Previous Tasks

### Finding 1: Severe Customer Retention Deficit (`94.51%` One-Time Buyers)
- Only **52 of 947 customers (`5.49%`)** placed a second or third order, generating `₹16.17M` (`11.60%` of revenue), while `895` one-time buyers accounted for `₹123.23M` (`88.40%`).
- Monthly cohort retention drops from `100%` in Month 0 to **`0.00%–2.63%`** in Month 1, with sporadic delayed repeat spikes (`4.49%` in Month 9 for the March 2025 cohort during December 2025).

### Finding 2: Nearly One-Third of Historical Revenue Sits in Dormant High-Spend Accounts
- Task 3's RFM + K-Means segmentation (`Silhouette = 0.4336`) revealed:
  - **At-Risk / Dormant (`218` customers, `23.02%`):** **`₹44,885,460.60` (`32.20%` of total revenue)**, average spend `₹205,896.61`, average recency `290.1` days.
  - **Promising / Regular (`283` customers, `29.88%`):** `₹36,383,634.73` (`26.10%`), avg spend `₹128,564.08`, recency `124.7` days.
  - **Big-Ticket Recent (`135` customers, `14.26%`):** `₹34,129,894.83` (`24.48%`), avg spend `₹252,814.04`, recency `68.9` days.
  - **High-Value Champions (`36` customers, `3.80%`):** `₹12,642,185.60` (`9.07%`), avg spend `₹351,171.82`, avg `2.03` orders.
  - **Low-Spend Inactive (`259` customers, `27.35%`):** `₹7,826,647.95` (`5.61%`), avg spend `₹30,218.72`.
  - **Loyal / Repeat Buyers (`16` customers, `1.69%`):** `₹3,531,615.94` (`2.53%`), avg spend `₹220,726.00`, `2.00` orders.

### Finding 3: Electronics Leads Revenue (`36.43%`) Due to SKU Breadth, Not Higher Ticket Price
- **Electronics:** `₹50,778,581.70` (`36.43%`, `354` orders, `1,978` units, AOV `₹143,442.32`) — powered by **2 SKUs** (`Laptop`: `₹25.44M`, `Mobile`: `₹25.34M`).
- **Education (`Book`):** `₹25,031,689.40` (`17.96%`, `178` orders, AOV `₹140,627.47`).
- **Grocery (`Rice`):** `₹22,231,711.28` (`15.95%`, `153` orders, AOV `₹145,305.30`).
- **Furniture (`Chair`):** `₹21,521,561.48` (`15.44%`, `159` orders, AOV `₹135,355.73`).
- **Fashion (`Shoes`):** `₹19,835,895.79` (`14.23%`, `156` orders, AOV `₹127,153.18`).
- Each individual product contributes `14.23%–18.25%` of revenue; Electronics dominates purely because it is the only category with two SKUs.

### Finding 4: Per-Order Ticket Size Is Uniform Across Demographics & Segments (Initial Tests)
- Task 2 & Task 3 tests found no statistically significant difference in per-order `Total_Sales` across Categories (`ANOVA p = 0.5803`, `Kruskal-Wallis p = 0.7345`), Cities (`Kruskal-Wallis p = 0.5479`), Gender (`Welch t p = 0.4950`, `Mann-Whitney p = 0.6496`), or Age (`Pearson r = 0.0013, p = 0.9674`).
- Revenue variation is driven by **order count and unit volume** (`Quantity` correlation with `Total_Sales`: `r = +0.647`; `Unit_Price` correlation: `r = +0.704`), not demographic price differences.

### Finding 5: Tier-2 Patna Outperforms Metros, While Gaya & Pune Show Regional Gaps
- Under the clean `"Unknown"` city standard (Task 1 & Task 3):
  - **Patna** leads all cities in revenue (`₹19.29M`, `135` orders), ahead of **Kolkata** (`₹18.88M`, `133` orders), **Bengaluru** (`₹18.77M`, `122` orders, highest AOV `₹153,881.76`), and **Mumbai** (`₹18.76M`, `131` orders).
  - **Gaya** (`₹14.38M`, `117` orders, lowest AOV `₹122,913.33`) lags Patna by `₹4.91M`.
  - **Pune** (`99` orders) has low order volume despite high AOV (`₹146,597.74`).
  - **Unknown City** accounts for `13` orders (`~₹1.54M`), highlighting a checkout governance gap.

### Finding 6: Seasonal Q3 Contraction vs. Q4 Festive Recovery & Weekday Volume
- Peak full-month revenue occurred in **March 2025 (`₹13.06M`)** and **June 2025 (`₹12.91M`)**; **September 2025 (`₹9.18M`)** was the lowest full month before a **`+36.18%` October rebound** (`₹12.50M`), peak AOV in **November (`₹163,995.07`)**, and peak order volume in **December (`98` orders)**.
- `January 2026` contains only `5` orders on `2026-01-01` (partial month) and must be excluded or flagged in monthly trend comparisons.
- **Weekdays** account for `72.48%` of revenue (`₹101.03M`, AOV `₹141,894`) vs. **Weekends** at `27.52%` (`₹38.37M`, AOV `₹133,233`).

---

## 3. Hypotheses & Statistical Questions to Validate Next in Task 4

1. **Weekday vs. Weekend Order Value & Basket Size:** Is the observed AOV gap (`₹141,894` weekday vs. `₹133,233` weekend) statistically significant, or within random variation?
2. **Repeat Buyers vs. One-Time Buyers:** Do repeat buyers differ significantly in single-order value, basket quantity, or unit price compared to one-time buyers?
3. **Electronics vs. Non-Electronics Order Value / Quantity:** Does Electronics differ in per-order value or unit quantity, or only in order frequency?
4. **Seasonal Q3 Slump vs. Q4 Festive Surge:** Is the Q3 vs. Q4 order value or monthly revenue difference statistically significant?
5. **Categorical Independence Tests (Chi-Square):** Are **City / City Tier**, **Gender / Age Group**, **Quarter / Weekend**, and **Sales Tier / Repeat Status** independent of **Product Category** or **High-Value Order Tiers**?
6. **95% Confidence Intervals:** Quantify precision around National AOV, Repeat Purchase Rate (`5.49%`), Category AOVs, and City AOVs (e.g., Bengaluru vs. Gaya).
