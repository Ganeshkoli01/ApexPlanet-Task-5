# ApexPlanet Task 4 — Project Overview

**Project Title:** Data Storytelling & Statistical Validation — ApexPlanet Task 4  
**Internship Program:** ApexPlanet Software Pvt. Ltd. — Data Analytics Internship  
**Timeline:** 16 Days (Day 1 to Day 16)  
**Primary Dataset:** `ApexPlanet_DataAnalytics_Dataset.xlsx` (Sheet: `Sales_Dataset`, 1,000 orders | Jan 1, 2025 – Jan 1, 2026)  
**Consolidated Reference Source:** `data/raw/task3_cleaned_dataset.csv` (`1,000` rows × `28` columns), reconciled against Task 1 (`day10_final_dataset.csv`) and Task 2 (`sales_dataset_cleaned.csv` & `apexplanet_bi.db`).

---

## 1. Executive Purpose of Task 4

Across **Tasks 1, 2, and 3**, we cleaned the retail sales ledger, modeled it in a 3NF SQLite warehouse, analyzed exploratory trends, engineered KPIs, constructed cohort retention matrices, segmented `947` customers with RFM and K-Means clustering, and built a 7-page interactive Streamlit BI dashboard.

**Task 4** elevates that analytical foundation from **descriptive reporting ("what happened")** to **executive storytelling and statistical validation ("what is statistically proven, why it matters, and what action to take")**.

Specifically, Task 4 synthesizes all validated insights into:
1. A clear, non-technical **business data story** tailored for decision-makers.
2. Formal **statistical hypothesis tests** (Two-Sample / Welch's T-Tests, Chi-Square Tests of Independence, Confidence Intervals, and Assumption Checks) using `SciPy` and `Statsmodels`.
3. A transparent **A/B Testing methodology** and clearly labeled demonstration (explicitly noting that the historical dataset contains no genuine randomized experiment).
4. **Prioritized business recommendations** separated into Immediate, Short-Term, and Long-Term actions.
5. An executive **15–18 slide PowerPoint presentation** (`presentation/Task_4_Final_Presentation.pptx`) and a **7–10 minute stakeholder walkthrough script**.

---

## 2. Dataset Snapshot (Verified from Source)

| Attribute | Verified Value | Source / Audit Note |
| :--- | :--- | :--- |
| **Raw Dimensions** | `1,000` rows × `12` columns | `Sales_Dataset` sheet |
| **Cleaned Dimensions (Task 3 Standard)** | `1,000` rows × `28` columns | `0` missing values, `0` exact duplicates |
| **Observation Window** | `2025-01-01` to `2026-01-01` | `995` orders in 2025; `5` orders on `2026-01-01` (partial month) |
| **Total Gross Revenue** | **₹139,399,439.65** (~₹139.40M) | 100% preserved across Tasks 1, 2, 3 |
| **Total Units Sold** | **5,435 units** | `Quantity` ranges from `1` to `10` |
| **Unique Customers** | **947** (`Customer_ID`) | `52` repeat buyers (`5.49%`), `895` one-time buyers (`94.51%`) |
| **Product Catalog** | `6` products across `5` categories | Electronics (`Laptop`, `Mobile`), Education (`Book`), Grocery (`Rice`), Furniture (`Chair`), Fashion (`Shoes`) |
| **Geographic Coverage** | `8` named cities + `13` `"Unknown"` rows | Patna, Kolkata, Mumbai, Hyderabad, Delhi, Bengaluru, Gaya, Pune |

---

## 3. How Previous Tasks Feed Into Task 4

| Previous Task | Core Contribution Reused in Task 4 | Role in Task 4 |
| :--- | :--- | :--- |
| **Task 1 — Data Immersion & Wrangling** | Data dictionary, missing-value & `ORD100050` collision audit, outlier flags, `Total_Sales == Quantity * Unit_Price` verification | Establishes data governance credibility and documents quality limitations honestly before statistical testing. |
| **Task 2 — EDA & Business Intelligence** | 3NF SQLite database (`apexplanet_bi.db`), 7 complex SQL queries (CLV tiers, city benchmarks, demographic breakdown, rolling velocity), initial ANOVA/Chi-Sq/t-test baselines | Supplies SQL-reconciled cohort/CLV metrics and initial statistical baselines to expand with formal assumptions, confidence intervals, and new business hypotheses. |
| **Task 3 — Deep-Dive & Interactive Dashboard** | Standardized `28`-column cleaned dataset, 5 validated KPIs, triangular cohort retention matrix, 6 RFM segments (K-Means Silhouette `0.4336`), non-parametric Kruskal-Wallis/Mann-Whitney findings | Serves as the primary analytical backbone for Day 3 consolidation, Day 4–5 business storytelling, and Day 6–12 statistical validation. |

---

## 4. Planned Task 4 Deliverables (16-Day Roadmap)

- **Days 1–5 (Synthesis & Storytelling):** Cross-task audit, business problem framing, consolidated analysis notebook, 8–12 structured insights, and stakeholder data narrative.
- **Days 6–12 (Statistical Validation):** Hypothesis definitions, data preparation & assumption checks, T-Tests, Chi-Square Tests, Confidence Intervals, A/B testing guide, and consolidated statistical validation report.
- **Days 13–16 (Recommendations, Deck & Packaging):** Prioritized recommendations, 15–18 slide PowerPoint presentation (`Task_4_Final_Presentation.pptx`), complete documentation (`README.md`, `requirements.txt`, `methodology.md`, `final_project_report.md`), and 7–10 minute LinkedIn presentation script.
