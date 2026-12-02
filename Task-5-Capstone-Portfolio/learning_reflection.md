# Learning Reflection — ApexPlanet Data Analytics Internship

**Author:** Ganesh Sanjay Koli  
**Program:** Data Analytics Internship, ApexPlanet Software Pvt. Ltd.  
**Academic Background:** B.Tech – Computer Science & Engineering, D. Y. Patil College of Engineering & Technology, Kolhapur (Expected 2027)

---

## 1. What I Learned

Completing all five tasks taught me that real-world data analytics is a connected chain rather than isolated scripts. Every decision made during **Task 1 (Data Wrangling)**—such as how missing cities are handled or whether colliding `Order_ID`s are dropped or preserved—directly impacts **Task 2 (SQL aggregations)**, **Task 3 (KPIs & Cohorts)**, and **Task 4 (Statistical Hypothesis Testing)**.

---

## 2. Technical Skills Developed

- **Data Wrangling & Quality Governance:** Learned how to audit raw spreadsheets for arithmetic accuracy (`Total_Sales == Quantity × Unit_Price`), detect key collisions (`ORD100050` appearing 9 times across distinct customers and dates), preserve missingness flags (`Age_Was_Missing`, `City_Was_Missing`), and flag IQR outliers without deleting legitimate sales.
- **Relational Modeling & SQL:** Learned to normalize flat transaction CSVs into a 3NF Star Schema (`dim_customers`, `dim_products`, `dim_date`, `fact_orders`), write CTEs, multi-table joins, `DENSE_RANK()`, `LAG()`, and sliding window frames (`ROWS BETWEEN 6 PRECEDING`), and reconcile SQL results 100% against Python Pandas.
- **Business Intelligence & Dashboarding:** Built modular analytics packages (`src/`), triangular monthly cohort retention matrices, RFM + K-Means segmentation (`Silhouette = 0.4336`), and a 7-page interactive Streamlit + Plotly dashboard with global filters and CSV export.
- **Statistical Validation & Storytelling:** Learned how to formulate null and alternative hypotheses, run normality (Shapiro-Wilk) and variance (Levene) checks, execute Welch's T-Tests, Chi-Square independence tests, 95% confidence intervals ($t$, Wilson, bootstrap), statistical power calculations, and A/B test sample-size planning.

---

## 3. Tools & Libraries Used

- **Core Data & Programming:** Python 3.12, Pandas, NumPy, OpenPyXL, Excel
- **SQL & Databases:** SQL, SQLite, MySQL concepts
- **Statistics & Clustering:** SciPy (`scipy.stats`), Statsmodels, Scikit-Learn
- **Visualization & BI:** Matplotlib, Seaborn, Plotly, Streamlit, Power BI
- **Presentation & Portfolio:** `python-pptx`, Jupyter Notebook, HTML5, CSS3, JavaScript, Git, GitHub

---

## 4. Challenges Faced & Problems Solved

1. **Key Collision (`ORD100050` across 9 orders):** Dropping duplicate `Order_ID`s would have erased real customer revenue. Resolving them into `ORD100050_1`–`ORD100050_9` with `Original_Order_ID` preserved `100%` of `₹139,399,439.65` revenue and fixed AOV (`₹139,399.44`).
2. **Cross-Task Methodological Drift:** Task 2 mode-imputed missing `City` values to `Patna` (`147` orders), while Tasks 1 and 3 labeled them `"Unknown"` (`Patna = 135` orders). During Task 4 and Task 5 reconciliation, I standardized on `"Unknown"` so geographic statistical tests remain unbiased, while transparently documenting the difference.
3. **Metric Restraint (Data Honesty):** Resisted fabricating unsupported KPIs like Conversion Rate or Profit Margin because web session and COGS columns do not exist in the source dataset.
4. **Right-Skewed Revenue Data:** Shapiro-Wilk (`p < 0.001`) showed `Total_Sales` is right-skewed (`+0.988`). By checking group sample sizes ($n \ge 105$), applying Welch's T-Test, and confirming with non-parametric Mann-Whitney U and 10,000-resample bootstrap CIs, conclusions stayed robust.

---

## 5. Business & Statistical Understanding Gained

- **Retention Over Acquisition:** Even with healthy AOV (`₹139,399.44`, significantly above `₹125K`, `p = 0.000071`) and steady acquisition (~78 customers/month), a `5.49%` repeat rate (`95% Wilson CI: [4.21%, 7.13%]`) caps customer lifetime value.
- **Separating Signal from Noise:** Testing intuition revealed that weekday/weekend, city-tier, category, and demographic per-order spend differences were not statistically significant (`p > 0.05`). That insight prevents wasted promotional discounts and focuses effort on **30-day second-order activation** and **win-back campaigns** for the `₹44.89M` `At-Risk / Dormant` pool.

---

## 6. How This Internship Improved My Data Analyst Skills

Before this internship, I viewed analytics mostly as writing code to produce charts. Working through Tasks 1–5 taught me to think like an analyst accountable to business stakeholders: document every assumption, reconcile numbers across tools, quantify uncertainty with confidence intervals, design controlled A/B tests, and present findings cleanly via dashboards, slides, and GitHub.

---

## 7. Future Learning Goals

1. Build end-to-end **Power BI (`.pbix`)** dashboards connected directly to MySQL/PostgreSQL warehouses with DAX measures.
2. Deepen **SQL query optimization** and window-function fluency on larger multi-million-row datasets.
3. Practice **live A/B experimentation & uplift modeling** using real funnel and cost (`COGS`) telemetry.
4. Strengthen **cloud analytics engineering** fundamentals (dbt, automated data-quality checks, and CI/CD for data pipelines).
