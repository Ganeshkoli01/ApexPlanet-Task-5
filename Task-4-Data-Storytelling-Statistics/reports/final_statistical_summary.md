# Day 12 — Final Statistical Summary

**Scope:** Integrates all statistical validation outputs across **Task 2**, **Task 3**, and **Task 4 (`Days 8–11`)** at $\alpha = 0.05$.

---

## 1. Unified Statistical Test Ledger

| Category | Test ID | Test & Variables | Statistic | $p$-value | Effect Size | Statistically Significant? | Business Takeaway |
| :--- | :-: | :--- | :-: | :-: | :-: | :-: | :--- |
| **Benchmark** | **H-T6** | 1-Sample T-Test: National AOV vs. ₹125K | $t = 3.9908$ | **0.000071** | $d = 0.1262$ | **YES** | AOV (`₹139.4K`, 95% CI `[₹132.3K, ₹146.5K]`) significantly exceeds benchmark. |
| **Loyalty** | **H-T1** | Welch T-Test: Repeat (`105`) vs. One-Time (`895`) AOV | $t = 1.3000$ | 0.1960 | $d = 0.1434$ | No | `+₹16.4K` gap is within random variance (`SD ≈ ₹114K`); repeat value comes from **order frequency**. |
| **Seasonality** | **H-T2** | Welch T-Test: Q4-2025 (`259`) vs. Q3-2025 (`237`) AOV | $t = 1.6126$ | 0.1075 | $d = 0.1448$ | No | Per-order AOV diff (`+₹16.3K`) is non-significant at 95%, though total Q4 revenue (`+₹7.05M`) is operationally vital. |
| **Calendar** | **H-T3** | Welch T-Test: Weekday (`712`) vs. Weekend (`288`) AOV | $t = 1.0911$ | 0.2757 | $d = 0.0759$ | No | Weekday vs. weekend AOV (`₹141.9K` vs. `₹133.2K`) is random variation. |
| **Category** | **H-T4** | Welch T-Test: Electronics (`354`) vs. Non-Elec (`646`) AOV | $t = 0.8179$ | 0.4137 | $d = 0.0548$ | No | Confirms Electronics leads (`36.43%`) due to **2 SKUs**, not higher order values. |
| **Geography** | **H-T5** | Welch T-Test: Tier-1 (`735`) vs. Tier-2 (`252`) AOV | $t = 1.0269$ | 0.3050 | $d = 0.0718$ | No | Tier-2 buyers spend at comparable per-order levels to Tier-1 metros. |
| **Independence** | **H-C1** | Chi-Square: `Gender` × `Category` | $\chi^2 = 9.0936$ | 0.0588 | $V = 0.0954$ | No | Borderline, very weak association; both genders buy all categories. |
| **Independence** | **H-C2** | Chi-Square: `City_Tier` × `Category` | $\chi^2 = 2.2436$ | 0.6911 | $V = 0.0477$ | No | Product category mix is uniform across Tier-1 and Tier-2 markets. |
| **Independence** | **H-C3** | Chi-Square: `Age_Group` × `Category` | $\chi^2 = 10.5361$ | 0.8372 | $V = 0.0513$ | No | Category choice is completely independent of adult age bracket. |
| **Independence** | **H-C4** | Chi-Square: `Quarter_2025` × `Sales_Tier` | $\chi^2 = 7.9443$ | 0.5398 | $V = 0.0516$ | No | Order-tier mix (`Low`/`Mid`/`High`/`Premium`) is stable across quarters. |
| **Independence** | **H-C5** | Chi-Square: `Customer_Type` × `Sales_Tier` | $\chi^2 = 2.2107$ | 0.5298 | $V = 0.0470$ | No | Repeat and one-time orders span all value tiers similarly. |

---

## 2. Reconciled Cross-Task Statistical Picture
- **Task 2 (`ANOVA p=0.5803`, `Chi-Sq Gender×Category p=0.0588`, `Welch Gender t p=0.4950`)** + **Task 3 (`Kruskal-Wallis Category p=0.7345`, `City p=0.5479`, `Mann-Whitney Gender p=0.6496`, `Pearson Age r=0.0013, p=0.9674`)** + **Task 4 (`11` formal tests + 95% CIs + Power Analysis)** all converge on **one unified conclusion**:
  1. **Per-order spend (`Total_Sales`) is remarkably democratic and invariant** across demographics, cities, categories, and days of the week (`p > 0.05` everywhere).
  2. **The true verified KPI strength and bottleneck** lie in **National AOV (`₹139,399`, `p = 0.000071` vs ₹125K target)** vs. **Repeat Customer Rate (`5.49%`, 95% CI `[4.21%, 7.13%]`)**.
  3. Growth strategy must pivot from demographic/price micro-targeting to **repeat-purchase activation, dormant account recovery, SKU expansion, and Q3/under-penetrated city volume growth**.
