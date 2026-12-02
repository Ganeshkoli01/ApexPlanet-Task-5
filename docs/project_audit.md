# Project Audit — ApexPlanet Data Analytics Internship (Tasks 1–4)

**Prepared by:** Ganesh Sanjay Koli  
**Audit Date:** Day 1 (Task 5 — Capstone Integration & Portfolio Finalization)  
**Workspaces Audited:** `D:\ApexPlanet-Task-1`, `D:\ApexPlanet-Task-2`, `D:\ApexPlanet-Task-3`, `D:\ApexPlanet-Task-4`, `D:\ApexPlanet-Task-5`

---

## 1. Executive Audit Summary

All four previous internship tasks (`ApexPlanet-Task-1` through `ApexPlanet-Task-4`) are present locally on `D:\` and share a consistent underlying retail sales dataset (`1,000` orders, `947` unique `Customer_ID`s, `5,435` units sold, **`₹139,399,439.65`** gross revenue, `2025-01-01` to `2026-01-01`). Each folder also contains a local `.git` repository, while `D:\ApexPlanet-Task-5` is currently empty and ready to become the unified master portfolio workspace.

Across the four tasks, technical depth progresses logically from **data wrangling (Task 1)** → **SQL star schema & EDA (Task 2)** → **cohort retention, RFM/K-Means segmentation & 7-page Streamlit BI dashboard (Task 3)** → **statistical validation, A/B blueprint & 18-slide executive presentation (Task 4)**. However, several **documentation gaps, placeholder links, missing live screenshots, duplicate chart folders, and cross-task methodological differences** must be reconciled before publishing the master portfolio.

---

## 2. Task-by-Task Audit

### Task 1 — Data Immersion & Wrangling (`D:\ApexPlanet-Task-1`)
- **Existing Assets:**
  - `README.md` (39 lines — basic overview and run steps).
  - `data/raw/ApexPlanet_DataAnalytics_Dataset.xlsx` (`1,000` rows × `12` columns).
  - `data/processed/`: `day5_cleaned_dataset.csv`, `cleaned_sales_dataset.csv`, `day6_feature_engineered_dataset.csv`, `day10_final_dataset.csv` (`1,000` rows × `18` columns).
  - `notebooks/Data_Immersion_Wrangling.ipynb` (single end-to-end wrangling notebook).
  - `reports/`: 25 CSV/TXT audit artifacts (`data_dictionary.csv`, `cleaning_log.csv`, `column_profile.csv`, `day9_outlier_report.csv`, `day10_final_kpi_summary.csv`, `day10_project_summary.txt`, etc.).
  - Local `.git/` folder present.
- **Strengths:** Clean financial reconciliation (`Total_Sales == Quantity * Unit_Price`), conservative missing-data policy (`Unknown` city instead of guessing), explicit flagging of `ORD100050` collisions and January 2026 partial month.
- **Gaps & Issues:**
  - `scripts/` and `visualizations/` directories are **empty** (no standalone `.py` scripts or exported `.png` charts).
  - `README.md` instructs users to install from `requirements.txt`, which **does not exist**.
  - `README.md` lacks badges, KPI summary table, repository URL, and visual previews.
  - Missing `LICENSE` and `.gitignore`.

### Task 2 — Exploratory Data Analysis & Business Intelligence (`D:\ApexPlanet-Task-2`)
- **Existing Assets:**
  - `README.md` (158 lines — strong formatting with shields.io badges, KPI scorecard, 14-day folder tree, 7 SQL business questions table).
  - `data/`: `raw/sales_dataset_raw.csv`, `processed/` (`sales_dataset_cleaned.csv`, `customers.csv`, `products.csv`, `date_dimension.csv`, `orders.csv`), and `database/apexplanet_bi.db` (SQLite 3NF star schema).
  - `sql/`: `schema.sql`, `business_queries.sql` (Q1–Q7), and `query_results/` (7 CSV exports).
  - `src/`: 14 modular daily scripts (`day01_data_ingestion_audit.py` through `day14_final_report_assembly.py`).
  - `figures/`: 12 publication-grade 300-DPI PNG charts (`fig01`–`fig12`).
  - `dashboard/`: `static_dashboard_mockup.pptx` (6 slides) and `interactive_dashboard_mockup.html`.
  - `reports/`: `EDA_Report.md`, `SQL_Business_Queries_Report.md`, `LinkedIn_Video_Showcase_Script.md`, plus 11 daily CSV/MD outputs.
  - Local `.git/` folder present.
- **Strengths:** Complete 3NF SQLite relational database with foreign keys, verified SQL-vs-Pandas reconciliation, 12 high-resolution visuals, and HTML/PPTX mockups.
- **Gaps & Issues:**
  - Missing `requirements.txt`, `LICENSE`, and `.gitignore`.
  - Raw Excel file `ApexPlanet_DataAnalytics_Dataset (4).xlsx` sits at the root directory in addition to `data/raw/sales_dataset_raw.csv`.
  - `README.md` lists figure filenames as bullet text without embedded image previews (`![]()`).
  - `LinkedIn_Video_Showcase_Script.md` lists `Author: Data Analytics Intern / AI Pair Programmer` instead of Ganesh Sanjay Koli, and describes 4 RFM segments (`Champions & VIPs: 256`, `High-Value At-Risk: 223`) that differ from Task 3's 6-tier RFM taxonomy.
  - **Methodological divergence:** Backfilled/mode-imputed missing `City` (`13` rows) to `Patna`, changing Patna from `135` orders (`₹19.29M`) to `147` orders (`₹20.39M`); kept `Order_ID` at `992` unique values (with surrogate `Order_Key`); imputed `Age` via gender-conditioned medians (`42` Male / `41` Female).

### Task 3 — Deep-Dive Analysis & Interactive Dashboard (`D:\ApexPlanet-Task-3`)
- **Existing Assets:**
  - `README.md` (198 lines — comprehensive documentation with math formulas, cleaning log, KPIs, insights, recommendations, and preview images).
  - `app.py` + `config.py` + `.streamlit/config.toml` + 7 Streamlit pages (`pages/1_Executive_Overview.py` to `7_Data_Explorer.py`).
  - `src/`: 7 modular analytics/UI modules (`data_loader.py`, `data_cleaning.py`, `kpi_calculations.py`, `cohort_analysis.py`, `customer_segmentation.py`, `visualizations.py`, `dashboard_ui.py`).
  - `notebooks/`: 7 executed notebooks (`01_data_understanding.ipynb` to `07_deep_dive_analysis.ipynb`).
  - `data/processed/` (`cleaned_dataset.csv`, `data_quality_report.csv`) and `data/exports/` (`cohort_counts.csv`, `cohort_retention.csv`, `customer_segments.csv`, `kpi_results.csv`).
  - `docs/` (10 markdown docs) and `reports/` (`deep_dive_report.md`, `business_recommendations.md`, `linkedin_demo_script.md`).
  - `tests/test_analytics_and_dashboard.py`, `requirements.txt`, `.gitignore`.
  - Visuals across `visualizations/` (12 PNGs + 2 large interactive HTML files ~4.8 MB each), `segmentation_visualizations/` (3 PNGs), `advanced_visualizations/` (3 PNGs), and `assets/screenshots/` (3 generated preview PNGs).
  - Local `.git/` folder present.
- **Strengths:** Production-style modular architecture, 7-page interactive Streamlit + Plotly dashboard, strict data honesty (explicitly excluding unsupported COGS/Conversion metrics), RFM + K-Means (`Silhouette = 0.4336`), automated test suite.
- **Gaps & Issues:**
  - `README.md` contains placeholder `git clone <your-repo-url>` and lacks a `LICENSE` file.
  - `data/raw/` is empty while `ApexPlanet_DataAnalytics_Dataset (4).xlsx` sits at the repository root.
  - `assets/screenshots/` contains generated matplotlib/chart previews rather than live browser captures of the running Streamlit UI (`README.md` notes live captures require running `streamlit run app.py`).
  - Large HTML artifacts (`visualizations/03_product_revenue.html` ~4.84 MB, `visualizations/cohort_heatmap.html` ~4.85 MB) should not be duplicated into the master repository.

### Task 4 — Data Storytelling & Statistical Validation (`D:\ApexPlanet-Task-4`)
- **Existing Assets:**
  - `README.md` (164 lines — thorough statistical summary, T-Test & Chi-Square tables, CIs, recommendations, run instructions).
  - `PROGRESS_TRACKER.md` (16-day verified completion log), `requirements.txt`, `.gitignore`.
  - `app.py` (4-tab Streamlit storytelling & statistical validation viewer).
  - `notebooks/` (`01_previous_work_review.ipynb` to `09_ab_testing.ipynb`).
  - `scripts/`: 7 reproducible scripts (`day01_review_previous_tasks.py`, `day03_consolidate_analysis.py`, `data_validation.py`, `statistical_tests.py`, `day11_ab_testing.py`, `generate_presentation.py`, `verify_all_deliverables.py`).
  - `data/raw/` (reconciled snapshots from Tasks 1–3 + raw Excel) and `data/processed/` (19 CSVs including `t_test_results.csv`, `chi_square_results.csv`, `confidence_intervals.csv`, `power_analysis.csv`, `day11_ab_test_summary.csv`).
  - `reports/`: 20 markdown reports (`business_data_story.md`, `hypothesis_definitions.md`, `statistical_validation_report.md`, `final_project_report.md`, `linkedin_video_script.md`, etc.).
  - `presentation/Task_4_Final_Presentation.pptx` (18 slides, 16:9 corporate slate/cyan design).
  - `visualizations/` (8 300-DPI PNGs).
  - Local `.git/` folder present.
- **Strengths:** Highest analytical rigor across all tasks; reconciles Tasks 1–3 cleanly; tests 11 hypotheses (`H-T1`–`H-T6`, `H-C1`–`H-C5`) with assumption checks, 95% CIs, effect sizes, power diagnostics, and an honest A/B testing blueprint; includes an 18-slide corporate deck.
- **Gaps & Issues:**
  - `assets/screenshots/` is **empty** (`0` files); `README.md` has no embedded chart/slide/app screenshots.
  - `assets/charts/` contains **8 exact duplicate PNGs** already stored in `visualizations/`.
  - `README.md` uses placeholder `git clone <your-repo-url>` and lacks a `LICENSE` file.
  - `Task_4_Final_Presentation.pptx` (built by `scripts/generate_presentation.py`) uses generic footer branding (`ApexPlanet Software Pvt. Ltd. | Data Analytics Internship — Task 4`) without Ganesh Sanjay Koli's name/portfolio attribution on the title slide.

---

## 3. Cross-Task Inconsistencies Identified

| Dimension | Task 1 | Task 2 | Task 3 | Task 4 (Canonical Standard) | Master Portfolio Resolution |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Missing `City` (13 rows)** | `"Unknown"` | Mode/backfill (`Patna` → 147 orders, `₹20.39M`) | `"Unknown"` (`Patna` = 135 orders, `₹19.29M`) | `"Unknown"` (Task 3 standard) | Use `"Unknown"` as canonical baseline; transparently note Task 2's mode-imputation difference in documentation. |
| **Reused `Order_ID` (`ORD100050`, 9 rows)** | Flagged for review (`992` unique IDs) | Added `Order_Key` (`992` unique `Order_ID`s) | Suffixed `ORD100050_1`–`_9` (`1,000` unique IDs) | Adopted Task 3's `1,000` unique `Order_ID`s | Use `1,000` distinct orders (`AOV = ₹139,399.44`) as canonical KPI standard. |
| **Missing `Age` (20 rows)** | Overall median (`41`) | Gender median (`42` M / `41` F) | Overall median (`41`) + `Age_Was_Missing` flag | Overall median (`41`) + sensitivity flag | Standardize on `41` with missingness flag for statistical sensitivity checks. |
| **RFM Segmentation** | Not performed | 4 clusters (`Champions & VIPs`, etc.) | 6 RFM segments + 4-cluster K-Means (`Silhouette = 0.4336`) | Adopted Task 3's 6 RFM segments | Showcase Task 3's 6-tier RFM + K-Means segmentation as the portfolio standard. |
| **GitHub Repo Links** | Local `.git` only (URL not in docs) | Local `.git` only (URL not in docs) | Placeholder `<your-repo-url>` | Placeholder `<your-repo-url>` | Obtain actual remote URLs from user (or confirm before publishing) — never fabricate URLs. |
| **Attribution & Branding** | Minimal README, no author name | Video script says `AI Pair Programmer` | No author block in README | Generic `Data Analytics Intern` | Standardize attribution across Task 5 portfolio to **Ganesh Sanjay Koli**. |

---

## 4. GitHub Repository Discovery Status

- Local `.git` directories exist in `D:\ApexPlanet-Task-1`, `D:\ApexPlanet-Task-2`, `D:\ApexPlanet-Task-3`, and `D:\ApexPlanet-Task-4`.
- None of the existing markdown/README files contain live `https://github.com/...` URLs (Tasks 3 and 4 contain `<your-repo-url>` placeholders), and `.git/config` files outside `D:\ApexPlanet-Task-5` could not be inspected directly from the sandbox.
- **Action Required (Day 2 Input):** Confirm the exact remote GitHub repository URLs for Tasks 1–4 (or confirm whether they will be pushed to separate repos vs. linked inside `Ganesh-Koli-Data-Analyst-Internship-Portfolio`).
