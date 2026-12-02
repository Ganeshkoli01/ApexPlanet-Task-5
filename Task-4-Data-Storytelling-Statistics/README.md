# Task 4: Data Storytelling & Statistical Validation

**Internship Program:** ApexPlanet Software Pvt. Ltd. — Data Analytics Internship  
**Author:** Ganesh Sanjay Koli  
**Standalone Task 4 Repository:** `[Pending User Repo URL — add your GitHub URL here]`

---

## 1. Project Overview

Task 4 synthesizes Tasks 1–3 (`₹139.40M`, `1,000` orders, `947` customers) into an executive data story supported by **11 formal statistical hypothesis tests** (`6` T-Tests, `5` Chi-Square tests), **95% confidence intervals** ($t$, Wilson, and 10,000-resample bootstrap), **statistical power analysis**, an **A/B testing experimental blueprint**, and an **18-slide corporate PowerPoint deck** (`presentation/Task_4_Final_Presentation.pptx`).

---

## 2. Statistical Validation Summary ($\alpha = 0.05$)

### T-Test Results (`data/processed/t_test_results.csv`)
| ID | Comparison | $n_1 / n_2$ | Mean Diff (₹) | $t$ | $p$-value | Result |
| :-: | :--- | :-: | :-: | :-: | :-: | :-: |
| **H-T6** | National AOV vs. ₹125K Target (1-Sample) | 1,000 | +14,399.44 | 3.9908 | **0.000071** | **Reject $H_0$ (Significant)** |
| **H-T1** | Repeat vs. One-Time Order Value | 105 / 895 | +16,353.93 | 1.3000 | 0.1960 | Fail to Reject $H_0$ |
| **H-T2** | Q4-2025 vs. Q3-2025 Order Value | 259 / 237 | +16,348.59 | 1.6126 | 0.1075 | Fail to Reject $H_0$ |
| **H-T3** | Weekday vs. Weekend Order Value | 712 / 288 | +8,660.65 | 1.0911 | 0.2757 | Fail to Reject $H_0$ |
| **H-T4** | Electronics vs. Non-Electronics Order Value | 354 / 646 | +6,258.33 | 0.8179 | 0.4137 | Fail to Reject $H_0$ |
| **H-T5** | Tier-1 Metro vs. Tier-2 City Order Value | 735 / 252 | +8,159.30 | 1.0269 | 0.3050 | Fail to Reject $H_0$ |

### Chi-Square Independence Tests (`data/processed/chi_square_results.csv`)
- **H-C1 (`Gender × Category`):** $\chi^2 = 9.0936, p = 0.0588$ (Independent)
- **H-C2 (`City_Tier × Category`):** $\chi^2 = 2.2436, p = 0.6911$ (Independent)
- **H-C3 (`Age_Group × Category`):** $\chi^2 = 10.5361, p = 0.8372$ (Independent)
- **H-C4 (`Quarter_2025 × Sales_Tier`):** $\chi^2 = 7.9443, p = 0.5398$ (Independent)
- **H-C5 (`Customer_Type × Sales_Tier`):** $\chi^2 = 2.2107, p = 0.5298$ (Independent)

### 95% Confidence Intervals & A/B Blueprint
- **National AOV:** `₹139,399.44` | 95% $t$-CI: `[₹132,319.00, ₹146,479.88]` | Bootstrap CI: `[₹132,423.00, ₹146,215.13]`
- **Repeat Customer Rate:** `5.49%` | 95% Wilson CI: **`[4.21%, 7.13%]`**
- **A/B Test Plan:** Detecting a `+5 pp` lift (`5.49%` → `10.49%`) at `80%` power requires `451` customers per arm (`902` total).

---

## 3. Folder Contents & Visual Previews

- `presentation/Task_4_Final_Presentation.pptx` — 18-slide corporate deck
- `notebooks/` — 9 executed statistical & storytelling notebooks (`01`–`09`)
- `scripts/` — Reproducible validation, statistical testing, and presentation generation scripts
- `reports/` — 20 detailed markdown reports covering insights, data story, hypotheses, and recommendations
- `visualizations/` — 8 300-DPI statistical & executive charts
- `app.py` — 4-tab Streamlit validation viewer (`streamlit run app.py`)
