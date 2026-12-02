# Day 5 — Executive Business Data Story

**Title:** *From One-Time Transactions to Validated Growth: Unlocking ₹139.40M in Retail Value Through Data Storytelling & Statistical Rigor*  
**Prepared For:** Executive Leadership, Marketing, Merchandising & Operations Stakeholders  

---

## 1. Introduction
Over the past year (`January 1, 2025 – January 1, 2026`), our retail platform processed **1,000 orders** totaling **₹139.40 Million** (`₹139,399,439.65`) across **947 unique customers** and **5,435 product units**. On the surface, the top-line numbers look healthy: customers spend an average of **₹139,399 per order**, and tier-2 markets like **Patna** perform as strongly as major metros.

Yet beneath that strong top line lies a critical strategic question: **Are we building a compounding customer business, or are we running on an acquisition treadmill?** This data story brings together three earlier analytics phases—data cleaning, SQL/BI modeling, and deep-dive segmentation—and puts every major claim to a **formal statistical test** so leadership can invest with confidence.

---

## 2. Business Background
Our business sells **6 core products across 5 categories** (`Electronics`: Laptop & Mobile; `Education`: Book; `Grocery`: Rice; `Furniture`: Chair; `Fashion`: Shoes) across **8 Indian cities** (`Patna`, `Kolkata`, `Mumbai`, `Hyderabad`, `Delhi`, `Bengaluru`, `Gaya`, `Pune`). Customers order anywhere from `1` to `10` units per transaction (`5.43` units on average), spanning men (`51.1%`) and women (`48.9%`) aged `18` to `65`.

---

## 3. The Business Problem
Four challenges constrain long-term profitability and growth:
1. **Severe Retention Leakage:** `94.51%` of customers (`895` of `947`) buy once and never return (`5.49%` repeat rate).
2. **Dormant High-Spend Revenue:** `218` high-ticket customers representing **₹44.89M (`32.20%`)** of historical sales have gone silent for ~`290` days.
3. **Uneven Category & Regional Performance:** `Electronics` contributes `36.43%` of revenue while `Fashion` contributes `14.23%`; `Patna` (`₹19.29M`) beats `Gaya` (`₹14.38M`) by `₹4.91M`; and Q3 revenue dips sharply (`₹30.37M`) before surging in Q4 (`₹37.43M`).
4. **Decision Uncertainty:** Before spending marketing and engineering budgets, leadership needs to know which observed gaps are **statistically proven business patterns** and which are simply **random sample noise**.

---

## 4. Dataset Overview & Governance
Starting from the raw `Sales_Dataset` (`1,000` rows × `12` columns), we audited and preserved **100% of valid revenue (`₹139,399,439.65`)** across all tasks:
- Resolved a reused `Order_ID` bug (`ORD100050` appearing across `9` different orders) into distinct transaction IDs.
- Imputed `20` missing `Age` records (median `41`) and preserved `13` missing `City` orders as `"Unknown"` (`₹1.54M`) rather than guessing cities.
- Flagged `19` high-value orders (`> ₹438.7K`) as statistical outliers rather than deleting legitimate bulk purchases.
- Verified `Total_Sales = Quantity × Unit_Price` on all `1,000` rows with zero arithmetic errors.

---

## 5. Analysis Methodology
Our four-stage analytical pipeline progressed systematically:
- **Stage 1 (Task 1 — Wrangling):** Schema audit, data dictionary, missingness/outlier flags, and arithmetic validation.
- **Stage 2 (Task 2 — SQL & EDA):** 3NF SQLite warehouse (`dim_customers`, `dim_products`, `dim_date`, `fact_orders`), 7 complex SQL queries, and univariate/bivariate distributions.
- **Stage 3 (Task 3 — Deep Dive & BI):** Core KPI standardization, triangular monthly cohort retention, RFM + K-Means segmentation (`Silhouette = 0.4336`), and a 7-page interactive BI dashboard.
- **Stage 4 (Task 4 — Statistical Validation):** Assumption checks (Shapiro-Wilk, Levene's, expected cell counts), **Welch's T-Tests**, **Chi-Square Tests of Independence**, **95% Confidence Intervals**, **Effect Sizes**, and an **A/B Testing design**.

---

## 6. Important KPIs at a Glance

| KPI | Observed Value | Strategic Meaning |
| :--- | :---: | :--- |
| **Total Gross Revenue** | **₹139,399,439.65** | Strong top-line scale across 1,000 orders |
| **Average Order Value (AOV)** | **₹139,399.44** | High-value multi-unit baskets (`5.43` units/order) |
| **Repeat Customer Rate** | **5.49%** (`52 / 947`) | **Primary bottleneck:** 94.5% one-time buyer drop-off |
| **ARPC (Gross LTV Proxy)** | **₹147,201.10** | Barely above AOV (`+5.6%`) due to low repeat rate |

---

## 7. Major Findings (What the Data Reveals)
1. **Retention, Not Acquisition, Is the Leak:** Customer acquisition remained steady (~`78` new buyers/month), yet Month-1 cohort retention sits between `0.00%` and `2.63%`. Most repeat orders happen sporadically `2–9` months later (such as the March 2025 cohort's `4.49%` festive spike in December).
2. **Two RFM Pools Hold 56.68% of Revenue:** `At-Risk / Dormant` (`218` customers, `₹44.89M`, `32.20%`) and `Big-Ticket Recent` (`135` customers, `₹34.13M`, `24.48%`) represent our highest-leverage win-back and second-order conversion targets.
3. **Electronics Wins on SKU Breadth:** `Laptop` (`₹25.44M`) and `Mobile` (`₹25.34M`) perform almost identically to single-SKU `Book` (`₹25.03M`). Electronics leads (`36.43%`) because it has `2` products instead of `1`.
4. **Tier-2 Strength & Metro AOV Pockets:** `Patna` (`₹19.29M`) leads national revenue, `Bengaluru` (`₹153.88K`) leads AOV, `Pune` has high AOV (`₹146.60K`) on low volume (`99` orders), and `Gaya` trails (`₹14.38M`).
5. **Q3 Dip vs. Q4 Surge:** Revenue dropped to `₹9.18M` in September before rebounding `+36.18%` in October, hitting peak AOV (`₹164.00K`) in November and peak volume (`98` orders) in December.

---

## 8. Statistical Validation (Separating Signal from Noise)
*(To be populated and cross-verified across Days 6–12)*
- **What Tasks 2 & 3 already confirmed:** Per-order ticket value does **not** differ significantly by `Category` (`Kruskal-Wallis p = 0.7345`), `City` (`p = 0.5479`), `Gender` (`Mann-Whitney p = 0.6496`), or `Age` (`Pearson p = 0.9674`).
- **What Task 4 formally tests on Days 8–10:**
  - *T-Tests & 95% CIs:* Does `Q4` vs. `Q3` order value differ significantly? Does `Repeat Buyer` vs. `One-Time Buyer` order value differ? Are `Weekday` vs. `Weekend`, `Tier-1` vs. `Tier-2`, and `Electronics` vs. `Non-Electronics` ticket gaps statistically real or random noise?
  - *Chi-Square Tests:* Is product category choice independent of `Gender`, `Age_Group`, `City_Tier`, and `Quarter`? Is `Repeat_Buyer` status associated with `City_Tier` or `Category`?
  - *Confidence Intervals:* Precision bounds (`95% CI`) around National AOV, Repeat Customer Rate (`5.49%`), and key segment averages.

---

## 9. Business Impact
- **If we lift the repeat rate from `5.49%` to `12%–15%`** via targeted lifecycle triggers for `Big-Ticket Recent` (`135` buyers) and win-back campaigns for `At-Risk / Dormant` (`218` buyers), the business unlocks an estimated **₹8M–₹12M+ in incremental revenue** without spending extra on top-of-funnel acquisition.
- **If we avoid false demographic/weekend assumptions** where statistical tests find `p > 0.05`, marketing preserves budget instead of chasing noise.

---

## 10. Recommendations Preview (Prioritized Roadmap)
1. **Immediate (Days 1–30):** Launch an **A/B-tested 30-day post-purchase trigger** for `Big-Ticket Recent` buyers (`135` accounts) and enforce **unique `Order_ID` + mandatory `City`** validation in checkout.
2. **Short-Term (Days 31–60):** Deploy **win-back incentives** for `At-Risk / Dormant` high spenders (`218` accounts, `₹44.89M` historical spend) and create a **VIP retention tier** for `High-Value Champions` (`36` accounts).
3. **Long-Term (Days 61–90):** Replicate `Patna`'s growth playbook in `Gaya`, scale high-AOV acquisition in `Pune`, launch Q3 mid-year promotions to flatten the Aug–Sep trough, and pilot complementary SKUs in `Fashion` and `Furniture`.

---

## 11. Conclusion
Our data tells a clear, optimistic story: **customers already trust us with high-value ₹139K baskets across every age, gender, and city tier.** The single biggest lever for sustainable growth is not changing who buys or discounting weekends—it is **turning single-purchase buyers into repeat customers** and validating every growth campaign with controlled **A/B experiments**.
