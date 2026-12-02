# Day 2 — Target Audience & Stakeholder Needs

**Project:** ApexPlanet Task 4 — Data Storytelling & Statistical Validation

---

## 1. Stakeholder Matrix

| Audience Group | Primary Questions They Care About | How Task 4 Serves Them | Preferred Deliverables |
| :--- | :--- | :--- | :--- |
| **Executive Leadership (CEO / Founder / VP Strategy)** | Where is revenue leaking, how big is the financial upside, and which 2–3 bets deserve budget now? | Leads with headline KPIs (`₹139.40M`, `5.49%` repeat rate, `₹44.89M` dormant pool), clear ROI ranges, and prioritized 30/60/90-day roadmap. | `Task_4_Final_Presentation.pptx`, `business_data_story.md`, `business_recommendations.md` |
| **Marketing & CRM / Retention Team** | Which customers should we target first, when do they churn, and how should we test promotions? | Provides RFM target cohorts (`Big-Ticket Recent`: `135`, `At-Risk / Dormant`: `218`), Month-1 retention drop-off evidence, and a ready-to-run A/B test design. | `validated_business_insights.md`, `ab_testing_report.md` |
| **Category, Merchandising & Regional Managers** | Is Electronics beating Fashion because of price or SKU count? Why does Patna beat Gaya, and are Q3 dips real? | Separates SKU-count volume effects from statistically uniform ticket sizes (`p > 0.05` across categories/cities) and validates Q3 vs. Q4 seasonal swings. | `consolidated_analysis.md`, `t_test_interpretation.md`, `chi_square_interpretation.md` |
| **Data & Engineering Teams / Technical Reviewers** | Are statistical assumptions checked, p-values accurately computed, and checkout data bugs documented? | Documents exact `ORD100050` & missing-field fixes, Shapiro-Wilk/Levene/expected-count diagnostics, CIs, and reproducible Jupyter notebooks/scripts. | `notebooks/01`–`09`, `statistical_validation_report.md`, `methodology.md` |

---

## 2. Communication Principles for Non-Technical Stakeholders
1. **Plain English First:** Explain every test (`t-test`, `chi-square`, `p-value`, `confidence interval`) in one clear business sentence before showing the test statistic.
2. **Insight Before Math:** State the business takeaway ("Per-order spend does not change by gender or city; order frequency drives growth") and then show the statistical proof.
3. **Visual Clarity:** Use clean, annotated charts and executive summary tables rather than dense raw printouts.
4. **Honesty About Uncertainty:** Clearly state what the data *proves*, what is *not statistically significant*, and where a future **controlled A/B test** is needed to confirm causation.
