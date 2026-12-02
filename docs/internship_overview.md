# Internship Overview — ApexPlanet Software Pvt. Ltd.

## 1. Candidate Profile

| Field | Details |
| :--- | :--- |
| **Name** | Ganesh Sanjay Koli |
| **Degree** | B.Tech – Computer Science and Engineering |
| **College** | D. Y. Patil College of Engineering & Technology, Kolhapur |
| **Expected Graduation** | 2027 |
| **Internship Organization** | ApexPlanet Software Pvt. Ltd. |
| **Role** | Data Analytics Intern |
| **Career Goal** | Data Analyst / Business Intelligence Analyst |

---

## 2. Core Technical Stack Demonstrated Across Internship

- **Programming & Data Manipulation:** Python, Pandas, NumPy
- **Databases & Querying:** SQL (SQLite 3NF Star Schema, CTEs, Window Functions, Joins), MySQL
- **Statistics & Machine Learning:** SciPy, Statsmodels, Scikit-Learn (T-Tests, Chi-Square, ANOVA, Kruskal-Wallis, Mann-Whitney U, 95% CIs, Power Analysis, K-Means Clustering)
- **Visualization & BI:** Matplotlib, Seaborn, Plotly, Streamlit, Power BI, Excel
- **Presentation & Reporting:** `python-pptx`, Jupyter Notebook, Markdown, HTML5/CSS3/JS
- **Version Control:** Git, GitHub

---

## 3. Unified Business Case & Dataset Spine

Tasks 1 through 4 form a **progressive, end-to-end analytics pipeline** built on a shared Indian multi-category retail sales ledger (`ApexPlanet_DataAnalytics_Dataset.xlsx`, sheet `Sales_Dataset`):
- **Scope:** `1,000` retail orders | `947` unique `Customer_ID`s | `5,435` total units sold | **`₹139,399,439.65`** (`₹139.40M`) gross revenue
- **Time Window:** `2025-01-01` to `2026-01-01` (`995` orders across FY 2025 + `5` partial-month orders on `2026-01-01`)
- **Product Hierarchy:** `5` Categories (`Electronics`, `Education`, `Grocery`, `Furniture`, `Fashion`) across `6` SKUs (`Laptop`, `Mobile`, `Book`, `Rice`, `Chair`, `Shoes`)
- **Geographic Coverage:** `8` Indian cities (`Patna`, `Kolkata`, `Mumbai`, `Hyderabad`, `Delhi`, `Bengaluru`, `Gaya`, `Pune`) plus `13` rows with missing city preserved honestly as `"Unknown"`

---

## 4. Five-Task Internship Progression

| Task | Title | Primary Focus | Key Verified Outputs |
| :---: | :--- | :--- | :--- |
| **Task 1** | **Data Immersion & Wrangling** | Ingestion, quality audit, missing-value & duplicate checks, date feature engineering, arithmetic validation | `Data_Immersion_Wrangling.ipynb`, `day10_final_dataset.csv` (`1,000 × 18`), 25 CSV/TXT audit reports (`0` arithmetic mismatches) |
| **Task 2** | **EDA & Business Intelligence** | 3NF Star Schema in SQLite, 7 SQL business queries, univariate/bivariate/multivariate EDA, static/HTML dashboard mockups | `apexplanet_bi.db`, `schema.sql`, `business_queries.sql` (Q1–Q7), 14 Python scripts, 12 300-DPI figures, 6-slide PPTX & HTML mockup |
| **Task 3** | **Deep-Dive Analysis & Interactive Dashboard** | Core KPI framework, monthly cohort retention, RFM + K-Means segmentation, 7-page Streamlit & Plotly BI dashboard | `app.py` + 7 pages, 7 modules in `src/`, 7 notebooks, `Silhouette = 0.4336`, automated test suite (`tests/test_analytics_and_dashboard.py`) |
| **Task 4** | **Data Storytelling & Statistical Validation** | Cross-task reconciliation, 11-part executive data story, 11 hypothesis tests (`6` T-Tests, `5` Chi-Square), 95% CIs, power & A/B blueprint | 9 notebooks, 7 scripts, 20 reports, `Task_4_Final_Presentation.pptx` (18 slides), Streamlit validation viewer |
| **Task 5** | **Capstone Integration & Portfolio Finalization** | Master GitHub repository, executive README, unified documentation, portfolio website (GitHub Pages), LinkedIn & video walkthrough | `Ganesh-Koli-Data-Analyst-Internship-Portfolio`, master `README.md`, Day 1–8 documentation, `index.html/style.css/script.js`, submission package |

---

## 5. Key Verified Analytical Conclusions

1. **Strong Top-Line & Ticket Size:** National AOV is **`₹139,399.44`** (`95% CI: [₹132,319.00, ₹146,479.88]`), significantly outperforming the `₹125,000` benchmark (`t = 3.9908, p = 0.000071`).
2. **Critical Retention Bottleneck:** Only **`5.49%`** of customers (`52 / 947`, `95% Wilson CI: [4.21%, 7.13%]`) placed repeat orders; `94.51%` bought once, keeping ARPC (`₹147,201.10`) only `5.6%` above AOV.
3. **High-Value Dormant & Recent Pools:** `At-Risk / Dormant` (`218` customers, `₹44.89M`, `32.20%`) and `Big-Ticket Recent` (`135` customers, `₹34.13M`, `24.48%`) together represent `56.68%` of historical revenue.
4. **SKU-Driven Category Mix:** `Electronics` leads at `36.43%` (`₹50.78M`) solely because it carries `2` SKUs (`Laptop`, `Mobile`), while per-order ticket size shows no statistically significant difference across categories, cities, gender, or weekend vs. weekday (`p > 0.05` across all 5 Welch T-Tests and 5 Chi-Square tests).
5. **Actionable Strategy:** Shift focus from broad demographic/weekend discounting to **30-day second-order activation (`Big-Ticket Recent`)**, **win-back campaigns (`At-Risk / Dormant`)**, **regional playbook replication (`Patna` → `Gaya` & `Pune`)**, and **checkout `Order_ID` / `City` validation**.
