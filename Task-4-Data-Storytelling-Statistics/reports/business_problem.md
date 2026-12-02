# Day 2 — Business Problem Identification

**Project:** ApexPlanet Task 4 — Data Storytelling & Statistical Validation  
**Domain:** E-Commerce / Multi-Category Retail Sales (B2C & Bulk Orders)  
**Observation Period:** January 1, 2025 – January 1, 2026 (`1,000` transactions | `₹139,399,439.65` gross revenue)

---

## 1. Business Domain Context

The analyzed organization operates as a multi-category retail business across **8 Indian urban and Tier-2 markets** (`Patna`, `Kolkata`, `Mumbai`, `Hyderabad`, `Delhi`, `Bengaluru`, `Gaya`, `Pune`), selling `6` core products spanning **5 categories**:
- **Electronics** (`Laptop`, `Mobile`)
- **Education** (`Book`)
- **Grocery** (`Rice`)
- **Furniture** (`Chair`)
- **Fashion** (`Shoes`)

Transactions represent high-ticket and multi-unit orders (`1` to `10` units per order, averaging `5.43` units/order and `₹139,399.44` per order), serving both male (`51.1%`) and female (`48.9%`) buyers aged `18` to `65`.

---

## 2. Core Business Problem Statement

Despite achieving **₹139.40 Million** in gross revenue and a high Average Order Value (**₹139,399.44**), the business faces a structural growth bottleneck: **heavy dependence on one-time customer acquisition paired with uneven category, regional, and seasonal performance — without statistical confirmation of which observed differences are real business signals versus random noise.**

Specifically, four interconnected business challenges threaten sustainable growth:

### Challenge 1: Severe Customer Retention Leakage (`94.51%` One-Time Buyers)
- Out of `947` unique customers, **895 (`94.51%`) placed only a single order**, while only **52 (`5.49%`)** returned for a repeat purchase.
- Consequently, Average Revenue Per Customer (**ARPC = ₹147,201.10**) sits only **5.6%** above AOV (**₹139,399.44**), meaning almost every rupee of revenue requires costly new-customer acquisition.
- Furthermore, **`218` At-Risk / Dormant customers** representing **₹44.89M (`32.20%` of total revenue)** have not purchased in ~`290` days on average.

### Challenge 2: Revenue Concentration & Single-SKU Category Dependence
- **Electronics** generates **36.43% (`₹50.78M`)** of total revenue, more than double **Fashion (`14.23%`, `₹19.84M`)** or **Furniture (`15.44%`, `₹21.52M`)**.
- However, Electronics carries `2` SKUs (`Laptop`, `Mobile`), while each of the other `4` categories relies on just `1` SKU. Decision-makers need to know whether Electronics orders truly carry higher ticket value or if category revenue gaps are purely volume-driven.

### Challenge 3: Geographic & Seasonal Volatility
- Tier-2 **Patna** leads all cities (`₹19.29M`, `135` orders), while neighboring **Gaya** lags by **₹4.91M** (`₹14.38M`, `117` orders), and **Pune** records high AOV (`₹146,597.74`) on low order volume (`99` orders).
- Monthly revenue drops sharply in Q3 (**August `₹9.45M`**, **September `₹9.18M`**) before rebounding **`+36.18%` in October** and peaking in **November AOV (`₹163,995.07`)** and **December volume (`98` orders)**.
- Weekday orders generate `72.48%` of revenue (`₹141,894` AOV) vs. weekends (`₹133,233` AOV). Leadership needs statistical validation before reallocating marketing budgets across cities, seasons, or days of the week.

### Challenge 4: Transaction Data Governance Gaps
- `13` orders (`~₹1.54M`) are missing `City` (`"Unknown"`), `20` orders lacked `Age`, and `ORD100050` collided across `9` unrelated transactions. Without schema enforcement at checkout, regional attribution and customer-level tracking risk silent distortion.

---

## 3. Decisions This Analysis Must Support

1. **Retention Investment:** Should the business fund a 30-day post-purchase trigger for `Big-Ticket Recent` buyers (`135` customers) and win-back campaigns for `At-Risk / Dormant` accounts (`218` customers)?
2. **Merchandising & Pricing Strategy:** Should marketing focus on **increasing order frequency / SKU breadth** or on **demographic / category price targeting**?
3. **Regional & Calendar Budget Allocation:** Are observed AOV and category-mix differences across **cities, quarters, and weekdays vs. weekends** statistically real enough to justify targeted regional or weekend promotions?
4. **Experimentation Roadmap:** How should the company design a controlled **A/B test** to measure retention lift before rolling out incentives company-wide?
5. **Checkout Data Engineering:** What minimum validation rules (`Order_ID`, `City`, `Age`) must engineering enforce immediately?
