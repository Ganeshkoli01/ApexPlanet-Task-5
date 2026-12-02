# Task 2: Exploratory Data Analysis (EDA) & Business Intelligence

**Internship Program:** ApexPlanet Software Pvt. Ltd. — Data Analytics Internship  
**Author:** Ganesh Sanjay Koli  
**Standalone Task 2 Repository:** `[Pending User Repo URL — add your GitHub URL here]`

---

## 1. Executive Overview

Task 2 transforms the `1,000`-order retail transaction dataset into a **3NF SQLite Star Schema** (`dim_customers`, `dim_products`, `dim_date`, `fact_orders`), executes **7 complex SQL business queries** (CTEs, joins, window functions), performs **univariate, bivariate, and multivariate EDA**, and delivers **12 publication-grade 300-DPI visualizations** alongside static (`.pptx`) and interactive (`.html`) dashboard mockups.

---

## 2. The 7 Business Questions Solved with SQL

| ID | Business Question | SQL Techniques Used | Key Takeaway |
| :---: | :--- | :--- | :--- |
| **Q1** | **Top Products in Last 6 Months (H2)** | `JOIN`, `DENSE_RANK()`, date filtering | Laptop (`₹13.01M`) & Book (`₹12.74M`) lead H2 revenue |
| **Q2** | **Monthly User Acquisition & Trend** | CTE, `MIN(date)`, `LAG()`, cumulative `SUM()` | Steady ~78 new customers/month; March peak at `89` |
| **Q3** | **Customer Lifetime Value (CLV) Tiers** | `CASE WHEN`, `JOIN`, revenue share % | Tier 1 & 2 (`38.4%` of buyers) drive `71.84%` of revenue |
| **Q4** | **City Sales & AOV vs. National Benchmark** | Multi-table joins, `AVG() OVER()` | Bengaluru leads AOV; Patna leads order volume |
| **Q5** | **Category Sales by Demographics** | 3-table join, `ROW_NUMBER() OVER(PARTITION BY)` | Broad multi-demographic reach across categories |
| **Q6** | **Customer Retention & Repeat Rates** | Subquery aggregation, `CASE WHEN` | `5.49%` repeat rate (`52 / 947`); `11.6%` of sales |
| **Q7** | **Daily Revenue Moving Average Momentum** | `ROWS BETWEEN 6 PRECEDING` / `29 PRECEDING` | Daily velocity ~`₹400K`; Q4 festive acceleration |

> **Methodological Reconciliation Note:** Task 2 backfilled/mode-imputed `13` missing `City` rows to `Patna` (`147` orders, `₹20.39M`). In Tasks 3 and 4 (the portfolio canonical standard), missing cities are preserved as `"Unknown"` (`Patna = 135` orders, `₹19.29M`) to prevent inflating regional counts during hypothesis testing.

---

## 3. Visual Highlights (Curated in `visualizations/`)

| Monthly Revenue & Volume Trajectory | Multivariate Correlation Heatmap |
| :---: | :---: |
| ![Monthly Trends](visualizations/fig05_temporal_monthly_trends.png) | ![Correlation Heatmap](visualizations/fig10_multivariate_correlation_heatmap.png) |

---

## 4. Curated Contents in This Portfolio Folder

- `sql/schema.sql` — 3NF Star Schema DDL with primary/foreign keys
- `sql/business_queries.sql` — All 7 documented business SQL queries
- `sql/query_results/` — Exported CSV results for Q1–Q7
- `visualizations/` — All 12 300-DPI EDA & RFM figures (`fig01`–`fig12`)
- `reports/` — `EDA_Report.md`, `SQL_Business_Queries_Report.md`, KPI framework & SQL catalog
- `notebooks/README.md` — Index mapping Task 2's 14 daily Python pipeline scripts (`src/day01`–`day14`) in the standalone repository
