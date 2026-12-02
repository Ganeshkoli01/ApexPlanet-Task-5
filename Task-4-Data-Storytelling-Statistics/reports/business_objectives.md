# Day 2 — Business Objectives

**Project:** ApexPlanet Task 4 — Data Storytelling & Statistical Validation

---

## 1. Primary Business Objective

Synthesize all descriptive, relational, cohort, and segmentation findings from **Tasks 1, 2, and 3** into a **statistically validated, decision-ready business narrative** that separates genuine behavioral signals from random variation and guides high-ROI retention, merchandising, and regional growth actions.

---

## 2. Specific Analytical & Statistical Objectives

| # | Objective | Success Criterion |
| :-: | :--- | :--- |
| **1** | **Consolidate Multi-Task Intelligence** | Reconcile Task 1 cleaning, Task 2 SQL/EDA, and Task 3 KPI/cohort/RFM results into one consistent analytical baseline (`₹139.40M` revenue, `1,000` orders, `947` customers). |
| **2** | **Distill Actionable Business Insights** | Document `8–12` structured insights explaining *what happened, why it happened, what the data shows, business impact, and recommended action*. |
| **3** | **Build an Executive Data Story** | Translate technical metrics into an 11-section stakeholder narrative readable by non-technical executives. |
| **4** | **Validate Key Claims Statistically** | Formulate testable hypotheses (`H0` / `H1`) grounded in real columns; run assumption checks, **T-Tests**, **Chi-Square Tests of Independence**, and **95% Confidence Intervals** using `scipy.stats` and `statsmodels`. |
| **5** | **Prevent False Conclusions** | Explicitly distinguish **statistical significance** from **business significance**, check sample-size/power limits, avoid causal claims from observational data, and explain A/B testing honestly (without fabricating experiment records). |
| **6** | **Deliver Executive Presentation & Roadmap** | Prioritize Immediate, Short-Term, and Long-Term recommendations and present them in a 15–18 slide PowerPoint deck plus a 7–10 minute stakeholder walkthrough script. |

---

## 3. Scope Boundaries (Data Honesty Policy)
- **Included:** Order revenue (`Total_Sales`), order counts, unit quantities, unit prices, customer demographics (`Age`, `Gender`), geography (`City`), product/category mix, temporal patterns, RFM/cohort retention.
- **Excluded (Unsupported by Source Schema):** Conversion rate (no session/clickstream data), gross/net profit margin (no `COGS` or discount columns), and causal attribution of historical trends.
