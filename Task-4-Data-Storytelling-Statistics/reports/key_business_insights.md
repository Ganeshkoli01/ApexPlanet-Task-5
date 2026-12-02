# Day 4 — Key Business Insights (10 Data-Backed Insights)

Every insight below is derived strictly from the verified `1,000`-order ledger (`₹139,399,439.65`) and consolidated RFM/cohort outputs (`notebooks/03_business_insights.ipynb`).

---

### Insight 1: Acute Retention Leakage Leaves 94.51% of Customers at One Order
1. **What happened?** Out of `947` unique customers, `895` (`94.51%`) placed only a single order during the year, while just `52` (`5.49%`) made repeat purchases.
2. **Why did it happen?** Cohort analysis shows Month-1 retention between `0.00%` and `2.63%` across all 2025 cohorts, reflecting the absence of automated post-purchase follow-ups, replenishment nudges, or loyalty incentives.
3. **What does the data show?** One-time buyers generated `₹123.23M` (`88.40%`), while the `52` repeat buyers generated `₹16.17M` (`11.60%`) across `105` orders. ARPC (`₹147,201.10`) sits only `5.6%` above AOV (`₹139,399.44`).
4. **What is the business impact?** Growth depends almost entirely on constant new customer acquisition (~`78` new buyers/month), leaving substantial lifetime value unrealized.
5. **What action should the business take?** Launch an automated 30-day post-purchase cross-category lifecycle journey targeting recent first-time buyers.

---

### Insight 2: ₹44.89M (32.20% of Revenue) Sits in Dormant High-Spend Accounts
1. **What happened?** The `At-Risk / Dormant` RFM segment (`218` customers) has gone an average of `290.1` days without a second purchase.
2. **Why did it happen?** High-spending early-2025 buyers purchased large baskets (`₹205,896.61` average spend) and then disengaged after their initial transaction.
3. **What does the data show?** `218` customers (`23.02%` of the customer base) account for **`₹44,885,460.60` (`32.20%`)** of historical company revenue — the largest single RFM revenue pool.
4. **What is the business impact?** Letting high-capacity buyers churn permanently forfeits millions in low-CAC repeat sales.
5. **What action should the business take?** Run a tiered win-back campaign (personalized reactivation voucher + festive bundle) targeting these `218` accounts; even a `10%` reactivation (`~22` buyers) recovers `~₹4.5M`.

---

### Insight 3: 135 "Big-Ticket Recent" Buyers Represent the Fastest Conversion Opportunity
1. **What happened?** A distinct cohort of `135` recently acquired/active customers (`14.26%` of base) already spent at very high ticket sizes (`₹252,814.04` average).
2. **Why did it happen?** They bought large-quantity or high-unit-price orders within the past `68.9` days on average (`Q4 2025` / late 2025).
3. **What does the data show?** `Big-Ticket Recent` customers contributed **`₹34,129,894.83` (`24.48%` of revenue)** in just one order each.
4. **What is the business impact?** Because recency is fresh, conversion probability is far higher than for 9-month-dormant buyers.
5. **What action should the business take?** Enroll this segment into an immediate **A/B-tested 30-day second-order trigger**; converting `20%` (`27` buyers) at national AOV (`₹139.4K`) adds `~₹3.76M` (or `~₹6.8M` at their own `₹252.8K` average).

---

### Insight 4: Repeat Buyers Spend ₹16,354 More Per Order Than One-Time Buyers (Needs Statistical Validation)
1. **What happened?** Orders placed by repeat customers average a higher ticket value than orders placed by single-purchase customers.
2. **Why did it happen?** Retained buyers may trust the platform more or purchase larger quantities/higher-tier items across multiple orders.
3. **What does the data show?** `Repeat Buyer` orders (`n = 105`) average **₹154,036.21** vs. `One-Time Buyer` orders (`n = 895`) at **₹137,682.28** (`+₹16,353.93` per order).
4. **What is the business impact?** Repeat customers boost revenue twice: once via extra orders (`2.02` avg frequency) and potentially via higher basket values.
5. **What action should the business take?** Validate via Welch's T-test on **Day 8** whether this `₹16.35K` gap is statistically significant before modeling ROI assumptions.

---

### Insight 5: Electronics Dominates Revenue (36.43%) Because of SKU Count, Not Ticket Size
1. **What happened?** `Electronics` generated `₹50.78M` (`36.43%`), more than double `Education` (`17.96%`) or `Fashion` (`14.23%`).
2. **Why did it happen?** `Electronics` is the **only category with 2 SKUs** (`Laptop` and `Mobile`), whereas every other category carries a single SKU (`Book`, `Rice`, `Chair`, `Shoes`).
3. **What does the data show?** `Laptop` (`₹25.44M`, `170` orders) and `Mobile` (`₹25.34M`, `184` orders) perform almost identically to `Book` (`₹25.03M`, `178` orders). Meanwhile, category AOVs range narrowly from `₹127.2K` (`Fashion`) to `₹145.3K` (`Grocery`).
4. **What is the business impact?** `Fashion` (`Shoes`, `14.23%`) and `Furniture` (`Chair`, `15.44%`) are structurally capped by single-product assortments rather than weak ticket sizes.
5. **What action should the business take?** Test `Electronics` vs. `Non-Electronics` AOV statistically (Day 8) and expand complementary SKUs in `Fashion` and `Furniture`.

---

### Insight 6: Quantity and Unit Price Drive Ticket Value Uniformly Across Demographics
1. **What happened?** Revenue is fairly balanced across `Male` (`51.98%`, `₹72.46M`) and `Female` (`48.02%`, `₹66.94M`) and across all five adult age brackets (`18–25` at `15.99%` up to `36–45` at `22.62%`).
2. **Why did it happen?** High-ticket purchases (`1` to `10` units, `₹145.78` to `₹49,997.53` unit price) occur across every demographic group rather than concentrating in one age/gender niche.
3. **What does the data show?** `Unit_Price` (`r = +0.704`) and `Quantity` (`r = +0.647`) strongly drive `Total_Sales`, while `Age` (`r = +0.0013`) and `Gender` (Mann-Whitney `p = 0.6496` in Task 3) show near-zero correlation with order spend.
4. **What is the business impact?** Demographic price discrimination or age-restricted premium campaigns are unnecessary; broad-reach volume and repeat strategies work across all age/gender groups.
5. **What action should the business take?** Focus segmentation on **RFM behavior** (`Recency`, `Frequency`, `Monetary`) and check Chi-Square category affinities rather than demographic pricing.

---

### Insight 7: Tier-2 Patna Leads National Revenue While Gaya Trails by ₹4.91M
1. **What happened?** Under the clean `"Unknown"` standard, `Patna` ranks #1 nationally (`₹19,285,966.89`, `135` orders), ahead of every metro including `Kolkata` (`₹18.88M`) and `Mumbai` (`₹18.76M`), whereas fellow Bihar city `Gaya` ranks last among named cities (`₹14,380,859.39`, `117` orders).
2. **Why did it happen?** `Patna` combines high order volume (`135`) with solid AOV (`₹142,859.01`), whereas `Gaya` records the lowest named-city AOV (`₹122,913.33`) and lower order volume (`117`).
3. **What does the data show?** A **₹4.91M (`25.4%`) revenue gap** separates `Patna` and `Gaya`, while `Bengaluru` leads the nation in AOV (**₹153,881.76** across `122` orders) and `Pune` shows high AOV (`₹146,597.74`) on the lowest order volume (`99` orders).
4. **What is the business impact?** Untapped demand exists in both high-AOV metros (`Pune`) and under-penetrated Tier-2 hubs (`Gaya`).
5. **What action should the business take?** Test Tier-1 vs. Tier-2 AOV and city-category independence statistically, then replicate `Patna`'s fulfillment/marketing playbook in `Gaya` and scale acquisition in `Pune`.

---

### Insight 8: Q3 Revenue Slump (Aug–Sep) Rebounds +36.18% Into Q4 Festive Peak
1. **What happened?** Monthly revenue fell to annual full-month lows in **August (`₹9.45M`, `75` orders)** and **September (`₹9.18M`, `79` orders, AOV `₹116,201`)**, before surging **`+36.18%` in October (`₹12.50M`)**, hitting peak AOV in **November (`₹163,995.07`)**, and peak order volume in **December (`98` orders)**.
2. **Why did it happen?** Post-mid-year demand softened in late Q3 (`Q3-2025`: `₹30.37M`, `21.79%` of revenue) prior to Q4 festive purchasing (`Q4-2025`: `₹37.43M`, `26.85%` of revenue).
3. **What does the data show?** `Q4-2025` generated **`₹7.05M` (+23.2%) more revenue** and `+₹16,349` higher AOV (`₹144,511` vs. `₹128,163`) than `Q3-2025`. Even the March 2025 cohort showed a `4.49%` festive reactivation spike in December (`Month 9`).
4. **What is the business impact?** Q3 represents a predictable seasonal soft spot that drags down annual run-rate, while Q4 proves customers respond strongly to festive campaigns.
5. **What action should the business take?** Validate Q3 vs. Q4 order values via T-test (Day 8) and launch targeted Q3 mid-year promotions to smooth the Aug–Sep trough.

---

### Insight 9: Weekdays Generate 72.47% of Revenue With Higher Observed AOV Than Weekends
1. **What happened?** `712` orders (`72.47%` of revenue, `₹101.03M`) occurred on weekdays (`Mon–Fri`) compared to `288` orders (`27.53%`, `₹38.37M`) on weekends (`Sat–Sun`).
2. **Why did it happen?** Proportionally, weekdays account for `5/7 = 71.43%` of calendar days (matching the `71.2%` order share closely), while weekday AOV (`₹141,893.71`) appears `₹8,660.65` higher than weekend AOV (`₹133,233.06`).
3. **What does the data show?** Order *volume* follows the calendar (`71.2%` vs. `71.4%`), so the real analytical question is whether the `₹8,661` AOV gap is statistically real or random noise.
4. **What is the business impact?** Avoiding unnecessary weekend discounting if the AOV gap is noise — or launching weekend bundle upsells if validated — saves marketing budget.
5. **What action should the business take?** Formally test Weekday vs. Weekend AOV on **Day 8** using Welch's T-test and 95% confidence intervals.

---

### Insight 10: Checkout Data Governance Defects Affect 22 Orders (₹3M+ Traceability Risk)
1. **What happened?** The raw ledger contained `9` distinct orders sharing duplicate `Order_ID = ORD100050`, `13` orders missing `City` (`₹1.54M`), and `20` orders missing `Age`.
2. **Why did it happen?** Lack of server-side uniqueness constraints on `Order_ID` and optional checkout fields for `City` and `Age`.
3. **What does the data show?** Without Task 3's disambiguation (`ORD100050_1`–`ORD100050_9`), naive `COUNT_DISTINCT(Order_ID)` undercounts orders (`992` vs. `1,000`), inflating AOV artificially; meanwhile, `13` `"Unknown"` city orders cannot be attributed to regional warehouses.
4. **What is the business impact?** Corrupted primary keys and missing geography silently distort BI dashboards, regional P&L, and CRM targeting.
5. **What action should the business take?** Enforce UUID/unique `Order_ID` constraints and mandatory `City` selection in the checkout pipeline immediately.
