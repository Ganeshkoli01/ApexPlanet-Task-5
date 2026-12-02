# Previous Tasks Summary (Tasks 1, 2, and 3 Review)

**Audit Date:** Day 1 of Task 4  
**Inspected Workspaces:**
- `D:\ApexPlanet-Task-1` (Data Immersion & Wrangling)
- `D:\ApexPlanet-Task-2` (Exploratory Data Analysis & Business Intelligence)
- `D:\ApexPlanet-Task-3` (Deep-Dive Analysis & Interactive Dashboarding)

*(All previous task files were inspected in read-only mode and left untouched. Reference datasets were copied into `data/raw/` inside `ApexPlanet-Task-4` for reproducible execution.)*

---

## 1. Cross-Task Dataset Reconciliation

Running `scripts/day01_review_previous_tasks.py` verified the exact structural and financial alignment across all three tasks:

| Dataset | Rows | Columns | Missing Cells | Exact Duplicates | Unique `Order_ID`s | Unique `Customer_ID`s | Total Revenue (₹) | Total Quantity |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Raw Excel (`Sales_Dataset`)** | 1,000 | 12 | 33 | 0 | 992 | 947 | 139,399,439.65 | 5,435 |
| **Task 1 (`day10_final_dataset.csv`)** | 1,000 | 18 | 0 | 0 | 992 | 947 | 139,399,439.65 | 5,435 |
| **Task 2 (`sales_dataset_cleaned.csv`)** | 1,000 | 23 | 0 | 0 | 992 | 947 | 139,399,439.65 | 5,435 |
| **Task 3 (`cleaned_dataset.csv`)** | 1,000 | 28 | 0 | 0 | 1,000 | 947 | 139,399,439.65 | 5,435 |

### Important Methodological Differences Identified & Reconciled
1. **Missing `City` Treatment (`13` raw rows):**
   - **Task 1 & Task 3** imputed missing `City` values as `"Unknown"` (preserving `City_Was_Missing` flags in Task 3), keeping `Patna` at `135` orders (`₹19.29M`) and `Gaya` at `117` orders (`₹14.38M`).
   - **Task 2** used historical customer backfilling plus mode imputation (`Patna`), which increased `Patna` to `147` orders (`₹20.39M`) and `Gaya` to `118` orders (`₹14.82M`).
   - **Task 4 Decision:** Use **Task 3's `"Unknown"` convention** as the primary standard so we do not artificially inflate `Patna` or `Gaya` in geographic statistical tests, while documenting Task 2's imputation difference transparently.
2. **Reused `Order_ID` (`ORD100050` appearing `9` times):**
   - **Task 1 & Task 2** documented the `9` colliding rows (Task 2 also added surrogate `Order_Key`).
   - **Task 3** cleanly resolved `Order_ID` to `ORD100050_1`–`ORD100050_9` while preserving `Original_Order_ID` and `Is_Reused_Order_ID`, yielding `1,000` distinct `Order_ID`s for accurate AOV and order-count calculations.
3. **Missing `Age` (`20` raw rows):**
   - **Task 1 & Task 3** imputed `Age` with the overall median (`41`), while **Task 2** used gender-conditioned medians (`Male`: 42, `Female`: 41). Both approaches produce nearly identical age distributions, and Task 3's `Age_Was_Missing` flag allows sensitivity checks excluding imputed rows during statistical testing.

---

## 2. Task-by-Task Detailed Inventory

### Task 1 — Data Immersion & Wrangling (`D:\ApexPlanet-Task-1`)
- **Primary Notebook:** `notebooks/Data_Immersion_Wrangling.ipynb`
- **Key Outputs:** `day5_cleaned_dataset.csv`, `day6_feature_engineered_dataset.csv`, `day10_final_dataset.csv`, plus 22 CSV/TXT audit reports (`data_dictionary.csv`, `cleaning_log.csv`, `day9_outlier_report.csv`, `day10_final_kpi_summary.csv`, etc.).
- **Core Achievement:** Established financial integrity (`Total_Sales == Quantity * Unit_Price` with `0` mismatches), documented `33` missing cells (`20` Age, `13` City), flagged `19` IQR sales outliers without deleting valid revenue, and noted that `January 2026` (`5` orders on `2026-01-01`) is a partial month.

### Task 2 — Exploratory Data Analysis & Business Intelligence (`D:\ApexPlanet-Task-2`)
- **Primary Scripts & Database:** 14 daily scripts (`src/day01_...py` to `src/day14_...py`), `data/database/apexplanet_bi.db` (3NF Star Schema: `dim_customers`, `dim_products`, `dim_date`, `fact_orders`), `sql/business_queries.sql` (7 queries Q1–Q7), 12 figures (`figures/`), `dashboard/static_dashboard_mockup.pptx`, `dashboard/interactive_dashboard_mockup.html`, and `reports/EDA_Report.md`.
- **Core Achievement:** Built SQL-validated customer CLV tiers, monthly acquisition trends (~78 new customers/month), city AOV benchmarks vs. national average, and initial statistical tests (One-Way ANOVA Category vs. Total_Sales `F=0.7171, p=0.5803`; Chi-Square Gender vs. Category `χ²=9.0936, p=0.0588`; Welch's t-test Gender vs. Total_Sales `t=0.6826, p=0.4950`).

### Task 3 — Deep-Dive Analysis & Interactive Dashboard (`D:\ApexPlanet-Task-3`)
- **Primary Modules, Notebooks & App:** `app.py` + 7 Streamlit pages (`pages/1_...` to `7_...`), modular `src/` Python package, 7 executed notebooks (`01`–`07`), `tests/test_analytics_and_dashboard.py`, exports (`kpi_results.csv`, `cohort_counts.csv`, `cohort_retention.csv`, `customer_segments.csv`), and charts across `visualizations/`, `segmentation_visualizations/`, and `advanced_visualizations/`.
- **Core Achievement:** Formalized 5 dataset-supported KPIs (explicitly excluding Conversion Rate and Profit Margin due to missing traffic/COGS columns), built a triangular monthly cohort retention matrix, segmented `947` customers into 6 RFM segments validated by K-Means (`Silhouette = 0.4336`), and ran non-parametric tests (Kruskal-Wallis Category vs. Sales `p=0.7345`, City vs. Sales `p=0.5479`; Mann-Whitney Gender vs. Sales `p=0.6496`; Pearson Age vs. Sales `p=0.9674`).

---

## 3. Gaps Identified & How Task 4 Bridges Them

| Area | What Exists in Tasks 1–3 | What Task 4 Will Add |
| :--- | :--- | :--- |
| **Statistical Rigor** | Task 2 ran 3 basic tests; Task 3 ran 4 non-parametric tests — mostly showing *no difference* in AOV across demographics/categories. | Full hypothesis framework testing **actionable business drivers** (e.g., Weekend vs. Weekday performance, Electronics vs. Single-SKU categories, Q4 Festive vs. Q3 Slump, Repeat vs. One-Time customer spend, City Tier vs. Category/Order Tier), complete with **normality/variance assumption checks, 95% confidence intervals, effect sizes, Type I/II error analysis, and statistical vs. business significance**. |
| **A/B Testing** | Not covered in Tasks 1–3 (no experimental treatment column exists). | Transparent explanation of why no genuine A/B test exists in the historical ledger + rigorous **A/B testing methodology & clearly labeled simulation** aligned with the 30-day repeat-purchase trigger recommendation. |
| **Executive Storytelling** | Technical EDA reports, Streamlit dashboard, and a 6-slide Task 2 mockup. | A unified **11-part Business Data Story** (`business_data_story.md`), **15–18 slide corporate PowerPoint deck** (`Task_4_Final_Presentation.pptx`), and a **7–10 minute stakeholder video script**. |
