# Day 11 — A/B Testing Methodology & Clearly Labeled Simulation

> [!IMPORTANT]
> **Data Honesty Disclosure:** The historical ApexPlanet dataset (`ApexPlanet_DataAnalytics_Dataset.xlsx`, `1,000` completed orders) contains **no experimental control/treatment assignment, campaign exposure flag, or impression/click logs**. Therefore, **no genuine historical A/B test exists in the dataset**, and we do not fabricate one. Below is (1) the rigorous A/B testing blueprint for the business and (2) a **clearly labeled simulated demonstration** (`scripts/day11_ab_testing.py`) anchored on our real `5.49%` baseline repeat rate.

---

## 1. Real-World A/B Experiment Blueprint (Proposed for Big-Ticket Recent / New Buyers)

- **Business Objective:** Test whether sending an automated **30-day post-purchase cross-category voucher** increases the second-order repeat purchase rate over the observed `5.49%` (`52 / 947`) baseline.
- **Target Population:** Newly acquired or `Big-Ticket Recent` first-time buyers (`135` high-value recent customers identified in RFM).
- **Randomization Unit:** `Customer_ID` (50/50 split stratified by `City_Tier` and `Category`).
- **Groups:**
  - **Control (A):** Standard transactional receipt only (no 30-day trigger).
  - **Treatment (B):** Automated Day-30 email/WhatsApp cross-category incentive (`e.g., 5%–7% bundle credit` on complementary category within 30 days).
- **Hypotheses ($\alpha = 0.05$, two-sided Two-Proportion $Z$-Test):**
  - $H_0: p_{\text{Treatment}} = p_{\text{Control}}$ (The 30-day trigger has no effect on repeat conversion.)
  - $H_1: p_{\text{Treatment}} \neq p_{\text{Control}}$ (The 30-day trigger changes repeat conversion.)
- **Sample Size Calculation (Grounded in Real `5.49%` Baseline):**
  - Baseline rate $p_0 = 52/947 = 5.49\%$.
  - Minimum Detectable Effect (MDE): `+5.0` percentage points (`5.49% → 10.49%`, Cohen's $h = 0.1866$).
  - At $\alpha = 0.05$ and `80%` statistical power (`statsmodels.stats.power.NormalIndPower`): **451 customers per arm (902 total)** are required.
- **Guardrail Metrics:** Average Order Value (`AOV` must not drop below `₹125K` floor), unsubscribe/opt-out rate, and margin impact once `COGS` data is integrated.

---

## 2. Clearly Labeled Simulated Demonstration (`n = 500` per arm)

To illustrate the exact Python/Statsmodels evaluation pipeline (`day11_simulated_ab_test.csv`, `day11_ab_test_summary.csv`), we simulated `1,000` randomized customers (`500` Control at `p=5.49%`, `500` Treatment at `p=11.5%`, `seed=42`):

| Metric | Control (Simulated) | Treatment (Simulated) | Difference / Test Output |
| :--- | :---: | :---: | :---: |
| **Sample Size ($n$)** | 500 | 500 | 1,000 total |
| **Repeat Conversions** | 22 | 63 | +41 incremental repeat buyers |
| **Conversion Rate** | **4.40%** | **12.60%** | **+8.20 percentage points** |
| **95% Wilson / Wald CI** | [2.92%, 6.57%] | [9.97%, 15.80%] | **Lift CI: [+4.78 pp, +11.62 pp]** |
| **Two-Proportion $Z$-Test** | — | — | **$z = 4.6490$, $p = 0.000003$** |

- **Simulated Conclusion:** Reject $H_0$ ($p = 0.000003 < 0.05$). In a real run yielding similar lift (`+8.2 pp`, lower CI bound `+4.78 pp`), leadership could scale the 30-day trigger with high confidence.

---

## 3. Visual Evidence
- [08_simulated_ab_test_demo.png](file:///d:/ApexPlanet-Task-4/visualizations/08_simulated_ab_test_demo.png)
