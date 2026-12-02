# Day 6 — Business Hypothesis Definitions

**Significance Level ($\alpha$):** `0.05` (95% confidence standard)  
**Dataset:** `data/processed/statistical_test_dataset.csv` (`1,000` validated orders across `947` unique customers)  
**Statistical Principle:** Hypotheses are derived strictly from observed patterns in Tasks 1–3 and tested on actual columns. Rejecting $H_0$ indicates statistical significance, **not** automatic causation, and $p$-values never represent $P(H_0 \text{ is true})$.

---

## Part A: Numerical Mean Hypotheses (T-Tests — Day 8)

### Hypothesis T1 — Repeat Buyers vs. One-Time Buyers (Order Value)
- **Business Question:** Do orders placed by repeat customers (`Frequency >= 2`, `n = 105`) have a significantly different average order value (`Total_Sales`) than orders placed by one-time buyers (`n = 895`)?
- **Null Hypothesis ($H_0$):** $\mu_{\text{Repeat}} = \mu_{\text{One-Time}}$ (There is no difference in mean `Total_Sales` between Repeat Buyer orders and One-Time Buyer orders.)
- **Alternative Hypothesis ($H_1$):** $\mu_{\text{Repeat}} \neq \mu_{\text{One-Time}}$ (There is a statistically significant difference in mean `Total_Sales` between the two groups.)
- **Variables:** `Customer_Type` (grouping) vs. `Total_Sales` (numeric).

### Hypothesis T2 — Q4 Festive Season vs. Q3 Slump (Order Value)
- **Business Question:** Did average order value differ significantly between the `Q4-2025` festive season (`n = 259`) and the `Q3-2025` slump (`n = 237`)?
- **Null Hypothesis ($H_0$):** $\mu_{\text{Q4-2025}} = \mu_{\text{Q3-2025}}$.
- **Alternative Hypothesis ($H_1$):** $\mu_{\text{Q4-2025}} \neq \mu_{\text{Q3-2025}}$.
- **Variables:** `Quarter` (`Q4-2025` vs. `Q3-2025`) vs. `Total_Sales` (`2026-01-01` partial-month rows excluded).

### Hypothesis T3 — Weekday vs. Weekend (Order Value)
- **Business Question:** Is the observed ₹8,661 difference in mean order value between `Weekday` orders (`n = 712`) and `Weekend` orders (`n = 288`) statistically significant?
- **Null Hypothesis ($H_0$):** $\mu_{\text{Weekday}} = \mu_{\text{Weekend}}$.
- **Alternative Hypothesis ($H_1$):** $\mu_{\text{Weekday}} \neq \mu_{\text{Weekend}}$.
- **Variables:** `Is_Weekend` (`False` vs. `True`) vs. `Total_Sales`.

### Hypothesis T4 — Electronics vs. Non-Electronics (Order Value & Basket Size)
- **Business Question:** Does the top revenue category (`Electronics`, `n = 354`) generate higher per-order `Total_Sales` than `Non-Electronics` categories combined (`n = 646`)?
- **Null Hypothesis ($H_0$):** $\mu_{\text{Electronics}} = \mu_{\text{Non-Electronics}}$.
- **Alternative Hypothesis ($H_1$):** $\mu_{\text{Electronics}} \neq \mu_{\text{Non-Electronics}}$.
- **Variables:** `Is_Electronics` vs. `Total_Sales`.

### Hypothesis T5 — Tier-1 Metro vs. Tier-2 Cities (Order Value)
- **Business Question:** Do orders in `Tier-1 Metro` cities (`n = 735`) carry a significantly different mean order value than orders in `Tier-2` cities (`Patna` & `Gaya`, `n = 252`)?
- **Null Hypothesis ($H_0$):** $\mu_{\text{Tier-1}} = \mu_{\text{Tier-2}}$.
- **Alternative Hypothesis ($H_1$):** $\mu_{\text{Tier-1}} \neq \mu_{\text{Tier-2}}$.
- **Variables:** `City_Tier` (`Tier-1 Metro` vs. `Tier-2`, excluding `13` `"Unknown"` rows) vs. `Total_Sales`.

### Hypothesis T6 — One-Sample Benchmark Test (National AOV vs. ₹125,000 Target)
- **Business Question:** Does the company's observed Average Order Value significantly exceed Task 2's ₹125,000 benchmark?
- **Null Hypothesis ($H_0$):** $\mu_{\text{Total\_Sales}} = 125,000$.
- **Alternative Hypothesis ($H_1$):** $\mu_{\text{Total\_Sales}} \neq 125,000$.
- **Variables:** `Total_Sales` (`n = 1,000`) vs. benchmark `125,000`.

---

## Part B: Categorical Association Hypotheses (Chi-Square Tests — Day 9)

### Hypothesis C1 — Gender vs. Product Category
- **Business Question:** Is product category preference associated with customer gender (`Male` vs. `Female`)?
- **Null Hypothesis ($H_0$):** `Gender` and `Category` are statistically independent.
- **Alternative Hypothesis ($H_1$):** There is a statistically significant association between `Gender` and `Category`.

### Hypothesis C2 — City Tier vs. Product Category
- **Business Question:** Do `Tier-1 Metro` and `Tier-2` markets buy different mixes of product categories?
- **Null Hypothesis ($H_0$):** `City_Tier` (`Tier-1 Metro`, `Tier-2`) and `Category` are independent (excluding `13` `"Unknown"` rows).
- **Alternative Hypothesis ($H_1$):** `City_Tier` and `Category` are associated.

### Hypothesis C3 — Age Group vs. Product Category
- **Business Question:** Does product category choice vary significantly across the 5 adult age brackets (`18-25`, `26-35`, `36-45`, `46-55`, `56-65`)?
- **Null Hypothesis ($H_0$):** `Age_Group` and `Category` are statistically independent.
- **Alternative Hypothesis ($H_1$):** `Age_Group` and `Category` are associated.

### Hypothesis C4 — Quarter (2025) vs. Sales Tier
- **Business Question:** Does the mix of order value tiers (`Low (<50K)`, `Mid (50K-150K)`, `High (150K-300K)`, `Premium (>300K)`) change significantly across the four quarters of 2025?
- **Null Hypothesis ($H_0$):** `Quarter` (`Q1-2025` through `Q4-2025`) and `Sales_Tier` are statistically independent.
- **Alternative Hypothesis ($H_1$):** `Quarter` and `Sales_Tier` are associated.

### Hypothesis C5 — Customer Loyalty Type vs. Sales Tier
- **Business Question:** Is being a `Repeat Buyer` associated with placing higher-tier orders (`Sales_Tier`) compared to `One-Time Buyers`?
- **Null Hypothesis ($H_0$):** `Customer_Type` (`Repeat Buyer`, `One-Time Buyer`) and `Sales_Tier` are independent.
- **Alternative Hypothesis ($H_1$):** `Customer_Type` and `Sales_Tier` are associated.
