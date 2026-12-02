# Day 13 — Prioritized Business Recommendations

Every recommendation below is tied directly to verified dataset metrics, statistical validation results (`Days 8–12`), and realistic, conservatively modeled business impact (using National AOV `₹139,399.44` rather than inflated repeat AOV assumptions).

---

## 1. Immediate Actions (Days 1–30 | Priority: High)

### Rec 1.1: Launch an A/B-Tested 30-Day Second-Order Trigger
- **Identified Problem:** `94.51%` of customers (`895 / 947`) buy once; Month-1 cohort retention is `0.00%–2.63%`.
- **Supporting Data:** `Big-Ticket Recent` (`135` customers, `₹34.13M`, `68.9` days avg recency) & overall `5.49%` repeat rate (`95% CI [4.21%, 7.13%]`).
- **Statistical Evidence:** `H-T1` (`p = 0.1960`) shows repeat orders do not require a larger basket to be valuable—frequency alone drives ARPC above AOV (`₹147.2K` vs `₹139.4K`). Power analysis (`Day 11`) shows `451` customers/arm detects a `+5 pp` lift at 80% power.
- **Suggested Action:** Deploy an automated Day-30 email/WhatsApp cross-category nudge (e.g., `Electronics` → `Book` / `Shoes`) to recent buyers via a randomized 50/50 Control vs. Treatment rollout.
- **Expected Business Impact:** Converting `20%` of `Big-Ticket Recent` (`27` buyers) at conservative National AOV (`₹139.4K`) yields **~₹3.76M** in immediate incremental revenue.
- **Priority:** **P1 — Immediate**

### Rec 1.2: Enforce Checkout Primary-Key & City Data Validation
- **Identified Problem:** `ORD100050` collided across `9` orders; `13` orders (`₹1.54M`) lack `City`; `20` orders lack `Age`.
- **Supporting Data:** `data/processed/day01_cross_task_audit.csv` & `Is_Reused_Order_ID` / `City_Was_Missing` flags.
- **Suggested Action:** Enforce unique UUID `Order_ID` generation and mandatory `City` dropdown validation at checkout API level.
- **Expected Business Impact:** `100%` accurate order counting, AOV calculation, and regional warehouse attribution across `~₹3M+` of annual at-risk records.
- **Priority:** **P1 — Immediate**

---

## 2. Short-Term Improvements (Days 31–60 | Priority: High–Medium)

### Rec 2.1: Targeted Win-Back Campaign for `At-Risk / Dormant` High Spenders
- **Identified Problem:** `218` formerly high-spending customers (`₹205.9K` avg) have been inactive for `~290.1` days.
- **Supporting Data:** `32.20%` (`₹44,885,460.60`) of all historical revenue sits in this single dormant segment.
- **Statistical Evidence:** March 2025 cohort's `4.49%` festive reactivation in Month 9 (`December 2025`) proves dormant buyers respond to seasonal/promotional triggers.
- **Suggested Action:** Launch a two-step win-back sequence (personalized tiered voucher + free delivery) prioritizing the top half of dormant spenders, tracked with a small holdout group (`15%–20%`).
- **Expected Business Impact:** Reactivating `10%` (`~22` customers) at conservative National AOV (`₹139.4K`) recovers **~₹3.07M** (or `~₹4.53M` at their historical `₹205.9K` average).
- **Priority:** **P1 — Short-Term**

### Rec 2.2: VIP Retention Tier for `High-Value Champions` & `Loyal / Repeat Buyers`
- **Identified Problem:** Only `52` customers (`36` Champions + `16` Loyalists) account for all repeat purchases (`₹16.17M`, `11.60%` of revenue).
- **Supporting Data:** `High-Value Champions` average `₹351,171.82` cumulative spend and `2.03` orders (`78.1` days recency).
- **Suggested Action:** Create an invite-only VIP club with priority support, early festive access, and anniversary perks to lock in retention.
- **Expected Business Impact:** Protects **₹16.17M (`11.60%`)** of high-loyalty revenue against churn.
- **Priority:** **P2 — Short-Term**

### Rec 2.3: Avoid Wasted Spend on Demographic Price Discrimination & Weekend-Only Cuts
- **Identified Problem:** Risk of misallocating marketing budget on unvalidated stereotypes (e.g., weekday vs. weekend discounts or age/gender-specific pricing).
- **Statistical Evidence:** `H-T3` (`p = 0.2757`), `H-T5` (`p = 0.3050`), `H-C1`–`H-C3` (`p = 0.0588–0.8372`), and Task 3 Kruskal-Wallis (`p = 0.548–0.735`) all confirm ticket size and category choice are uniform across demographics and day types.
- **Suggested Action:** Reallocate promo budget from day-of-week or demographic splits into **RFM behavioral triggers**.
- **Expected Business Impact:** Higher marketing ROI and preservation of `₹139.4K` AOV.
- **Priority:** **P2 — Short-Term**

---

## 3. Long-Term Strategies (Days 61–90+ | Priority: Medium)

### Rec 3.1: Replicate Patna's Volume Playbook in Gaya & Scale Pune Acquisition
- **Identified Problem:** `Gaya` (`₹14.38M`, AOV `₹122.9K`) trails neighboring `Patna` (`₹19.29M`, AOV `₹142.9K`) by `₹4.91M`, while `Pune` combines high AOV (`₹146.6K`) with the lowest order volume (`99` orders).
- **Statistical Evidence:** `H-T5` (`p = 0.3050`) and `H-C2` (`p = 0.6911`) confirm Tier-2 buyers purchase the same categories at comparable ticket sizes—the gap is **distribution and acquisition volume**, not demand ceiling.
- **Suggested Action:** Audit logistics/delivery SLAs in `Gaya` against `Patna` and run targeted regional awareness campaigns in `Pune` and `Gaya`.
- **Expected Business Impact:** Closing half the `Patna–Gaya` gap (`+₹2.45M`) and lifting `Pune` orders by `25%` (`+25` orders ≈ `+₹3.66M`) adds **~₹6.1M** in annual run-rate.
- **Priority:** **P2 — Long-Term**

### Rec 3.2: Expand SKU Breadth in `Fashion` & `Furniture` + Mid-Year Q3 Campaigns
- **Identified Problem:** `Fashion` (`14.23%`) and `Furniture` (`15.44%`) carry only `1` SKU each, while Q3 revenue drops to `₹30.37M` (`Aug ₹9.45M`, `Sep ₹9.18M`).
- **Statistical Evidence:** `H-T4` (`p = 0.4137`) confirms `Electronics` leads because of `2` SKUs (`Laptop`, `Mobile`), not higher per-order value; `H-T2` (`p = 0.1075`) shows Q3 lags Q4 in combined volume (`237` vs `259`) and seasonal momentum.
- **Suggested Action:** Pilot `2–3` complementary SKUs in `Fashion` (`Shoes` → Apparel/Accessories) and `Furniture` (`Chair` → Desks/Storage), paired with an August–September Mid-Year Bundle Event.
- **Expected Business Impact:** Diversifies category mix beyond `Electronics` (`36.43%`) and smooths Q3 cash flow.
- **Priority:** **P3 — Long-Term**

### Rec 3.3: Instrument Cost (`COGS`) & Web Funnel Telemetry
- **Identified Problem:** Current ledger lacks `COGS`, `Discount`, and `Session` logs, preventing Margin and Conversion Rate tracking.
- **Suggested Action:** Connect checkout discount/cost tables and web analytics events to the 3NF data warehouse (`apexplanet_bi.db`).
- **Expected Business Impact:** Enables profit-weighted A/B testing (`Gross Margin` guardrail) and true funnel optimization.
- **Priority:** **P3 — Long-Term**
