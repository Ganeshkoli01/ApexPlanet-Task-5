# Executive Deep-Dive Analytics Report — ApexPlanet Task 3

**Prepared By:** Data Analytics Intern (ApexPlanet Software Pvt. Ltd.)  
**Dataset:** `ApexPlanet_DataAnalytics_Dataset (4).xlsx` (`Sales_Dataset`, 1,000 transactions, Jan 1, 2025 – Jan 1, 2026)  
**Total Gross Revenue:** ₹139,399,439.65 (~₹13.94 Crore) across 947 Unique Customers

---

## 1. Business Problem Statement
ApexPlanet's retail transaction ledger exhibits strong gross order values (mean AOV ₹139,399.44), yet suffers from acute customer retention leakage (**94.51% one-time buyers**, only **5.49% repeat customer rate**), uneven category concentration (**Electronics = 36.43% of revenue**), Q3 seasonal demand contraction (**August–September dip**), and regional performance disparities (**₹4.91M gap between Patna and Gaya**). This deep-dive analysis quantifies root causes, segments customers using RFM and K-Means, and delivers an interactive Power BI–style BI dashboard.

---

## 2. Data Quality & Preparation Methodology
- **Source Audit:** 1,000 rows × 12 columns, `0` exact row duplicates, `33` missing values (`20` `Age`, `13` `City`), `Order_Date` stored as string, and `ORD100050` reused across **9 distinct transactions**.
- **Remediation:** Preserved 100% of legitimate revenue (`₹139,399,439.65`) by generating unique `Transaction_ID` (`TXN_0001`–`TXN_1000`) and deduplicated `Order_ID` suffixes (`ORD100050_1`–`ORD100050_9`), imputing `Age` with median (`41`), filling missing `City` as `"Unknown"`, flagging `19` IQR-high-ticket outliers (`> ₹438,707.26`) without deletion, and adding 16 calendar/tier features (`28` columns total).

---

## 3. Core KPI Framework
| KPI | Formula | Observed Value |
| :--- | :--- | :---: |
| **Total Revenue** | `SUM(Total_Sales)` | **₹139,399,439.65** |
| **Average Order Value (AOV)** | `Total Revenue / COUNT_DISTINCT(Order_ID)` | **₹139,399.44** |
| **Repeat Customer Rate** | `(Customers with >= 2 Orders / Unique Customers) * 100` | **5.49%** (52 / 947) |
| **Average Revenue Per Customer (ARPC)** | `Total Revenue / Unique Customers` | **₹147,201.10** |
| **Average Basket Size** | `SUM(Quantity) / COUNT_DISTINCT(Order_ID)` | **5.43 units/order** |

*(Metrics requiring uncollected data — Conversion Rate and Gross Margin — were explicitly excluded.)*

---

## 4. Key Analytical Findings

### A. Category & Product Drivers
- **Electronics** generates **₹50,778,581.70 (36.43%)** via `Laptop` (`₹25.44M`, highest AOV `₹149,664.76`) and `Mobile` (`₹25.34M`, highest order volume `184`).
- **Education (`Book`)** ranks second (`₹25.03M`, 178 orders), followed by **Grocery (`Rice`)** (`₹22.23M`), **Furniture (`Chair`)** (`₹21.52M`), and **Fashion (`Shoes`)** (`₹19.84M`, lowest AOV `₹127,153.18`).
- **Statistical Test Insight:** Kruskal-Wallis tests across categories (`H = 2.0066, p = 0.7345`), cities (`H = 5.9301, p = 0.5479`), Mann-Whitney by gender (`p = 0.6496`), and Pearson correlation with age (`r = 0.0013, p = 0.9674`) confirm that **per-order ticket size is statistically uniform across segments**. Revenue disparities stem from **order volume & SKU breadth**, not demographic pricing differences.

### B. Seasonality & Geography
- **Monthly Peaks & Troughs:** Peak revenue in **March 2025 (`₹13.06M`)** and **June 2025 (`₹12.91M`)**; peak volume in **December 2025 (`98` orders)**; peak AOV in **November 2025 (`₹163,995.07`)**; deepest full-month trough in **September 2025 (`₹9.18M`)** followed by a **+36.18% October rebound**.
- **City Hierarchy:** Tier-2 **Patna** leads total revenue (**₹19.29M**, 135 orders), outpacing metros Kolkata (`₹18.88M`), Bengaluru (`₹18.77M`, highest AOV `₹153,881.76`), and Mumbai (`₹18.76M`), while **Gaya** trails at `₹14.38M` and **Pune** shows high AOV (`₹146.6K`) on low volume (`99` orders).

### C. Cohort Retention & RFM Segmentation
- **Cohort Retention:** Post-Month-0 retention ranges between `0.00%` and `4.49%` (March 2025 cohort's festive Month-9 spike). Most repeat orders occur 2–9 months post-acquisition rather than in Month 1.
- **RFM Segments (Validated by K-Means Silhouette = `0.4336`):**
  - **At-Risk / Dormant** (`218` customers, `23.02%`): **₹44.89M (`32.20%`)** historical revenue, ~290 days inactive.
  - **Promising / Regular** (`283` customers, `29.88%`): **₹36.38M (`26.10%`)**.
  - **Big-Ticket Recent** (`135` customers, `14.26%`): **₹34.13M (`24.48%`)**, ~69 days recency, ₹252.8K avg spend.
  - **High-Value Champions** (`36` customers, `3.80%`): **₹12.64M (`9.07%`)**, ₹351.2K avg LTV, `2.03` avg orders.
  - **Low-Spend Inactive** (`259` customers, `27.35%`): **₹7.83M (`5.61%`)**.
  - **Loyal / Repeat Buyers** (`16` customers, `1.69%`): **₹3.53M (`2.53%`)**.

---

## 5. Supporting Visual Evidence
- EDA Charts: [visualizations/](file:///d:/ApexPlanet-Task-3/visualizations)
- Cohort Heatmap: [cohort_heatmap.html](file:///d:/ApexPlanet-Task-3/visualizations/cohort_heatmap.html)
- RFM Visuals: [segmentation_visualizations/](file:///d:/ApexPlanet-Task-3/segmentation_visualizations)
- Advanced Visuals: [advanced_visualizations/](file:///d:/ApexPlanet-Task-3/advanced_visualizations)
