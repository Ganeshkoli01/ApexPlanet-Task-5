# Day 15 — Final Project Report (ApexPlanet Task 4)

**Project:** Data Storytelling & Statistical Validation – ApexPlanet Task 4  
**Author:** Data Analytics Intern (ApexPlanet Software Pvt. Ltd.)  
**Dataset:** `1,000` Retail Orders | `947` Unique Customers | `₹139,399,439.65` Gross Revenue (`2025-01-01` – `2026-01-01`)

---

## 1. Executive Summary
Task 4 unifies the data wrangling (Task 1), SQL/BI modeling (Task 2), and cohort/RFM deep-dive analytics (Task 3) into a cohesive business narrative backed by **11 formal statistical tests**, **95% confidence intervals**, **statistical power diagnostics**, and a **18-slide executive presentation**.

The central conclusion is unmistakable: **our acquisition and basket pricing are already strong (AOV = ₹139,399.44, significantly above the ₹125,000 benchmark, $p = 0.000071$), whereas customer retention is critically low (5.49% repeat rate, 95% CI [4.21%, 7.13%]).** Simultaneously, statistical testing proved that observed differences in per-order value across weekdays/weekends, categories, city tiers, and demographics are within random variation ($p > 0.05$). This protects the business from wasting budget on demographic or weekend discounting and focuses execution on **repeat activation, dormant win-back, regional expansion (`Gaya` & `Pune`), and checkout data governance**.

---

## 2. Core Verified Results

### A. Verified KPIs
- **Total Revenue:** `₹139,399,439.65` (`5,435` units, `1,000` orders)
- **Average Order Value (AOV):** `₹139,399.44` (95% t-CI `[₹132,319.00, ₹146,479.88]`; 95% Bootstrap CI `[₹132,423.00, ₹146,215.13]`)
- **Repeat Customer Rate:** `5.49%` (`52 / 947`, 95% Wilson CI `[4.21%, 7.13%]`)
- **Average Revenue Per Customer (ARPC):** `₹147,201.10`
- **Average Basket Size:** `5.43 units/order` (95% CI `[5.26, 5.61]`)

### B. Statistical Validation Summary
- **Significant Result:** `H-T6` National AOV vs. ₹125,000 target ($t = 3.9908, p = 0.000071, d = 0.1262$).
- **Non-Significant Mean Comparisons (Welch's T-Tests):** `H-T1` Repeat vs. One-Time ($p = 0.1960$), `H-T2` Q4 vs. Q3 ($p = 0.1075$), `H-T3` Weekday vs. Weekend ($p = 0.2757$), `H-T4` Electronics vs. Non-Electronics ($p = 0.4137$), `H-T5` Tier-1 vs. Tier-2 ($p = 0.3050$).
- **Categorical Independence (Chi-Square Tests, 100% expected $\ge 5$):** `H-C1` Gender × Category ($p = 0.0588, V = 0.095$), `H-C2` City_Tier × Category ($p = 0.6911$), `H-C3` Age_Group × Category ($p = 0.8372$), `H-C4` Quarter_2025 × Sales_Tier ($p = 0.5398$), `H-C5` Customer_Type × Sales_Tier ($p = 0.5298$).
- **A/B Test Blueprint (`Day 11`):** No genuine A/B test exists in the historical data; detecting a `+5 pp` repeat lift from `5.49%` to `10.49%` (`80%` power, $\alpha=0.05$) requires `451` customers per arm (`902` total). A clearly labeled simulated demo (`n=500/arm`) illustrates evaluation (`z = 4.649, p = 0.000003`).

---

## 3. Priority Action Roadmap & Conservative Impact
1. **Immediate (Days 1–30):** Launch an A/B-tested 30-day post-purchase trigger for `Big-Ticket Recent` (`135` buyers, `~₹3.76M` at 20% conversion) + enforce unique `Order_ID` and mandatory `City` validation at checkout.
2. **Short-Term (Days 31–60):** Deploy win-back incentives for `218` `At-Risk / Dormant` accounts (`₹44.89M` pool; `~₹3.07M–₹4.53M` at 10% reactivation) + VIP retention program for `52` repeat buyers (`₹16.17M`).
3. **Long-Term (Days 61–90+):** Replicate `Patna`'s playbook in `Gaya` and scale `Pune` (`~₹6.1M` upside), add SKUs in `Fashion` & `Furniture`, run Q3 mid-year campaigns, and instrument `COGS` & web funnel events.

---

## 4. Complete Deliverable Index
- **Notebooks:** `notebooks/01` through `notebooks/09` (all executed with `0` errors)
- **Scripts:** `scripts/day01_review_previous_tasks.py`, `scripts/day03_consolidate_analysis.py`, `scripts/data_validation.py`, `scripts/statistical_tests.py`, `scripts/day11_ab_testing.py`, `scripts/generate_presentation.py`
- **Reports:** `reports/` (all daily markdown reports + `linkedin_video_script.md`)
- **Presentation:** `presentation/Task_4_Final_Presentation.pptx` (18 slides, 16:9)
- **Visualizations:** `visualizations/` & `assets/charts/` (8 high-DPI analytical charts)
