# Day 16 — Stakeholder Video Presentation Script (7–10 Minutes) & GitHub Submission Guide

**Presentation File:** `presentation/Task_4_Final_Presentation.pptx` (18 Slides)  
**Target Duration:** ~8.5 to 9.5 minutes (speaking pace ~130–145 words/minute)

---

## Part 1: 7–10 Minute Stakeholder Video Script

### [0:00 – 1:00] Introduction (Slides 1–2)
> "Hello everyone, and welcome to my final presentation for **Task 4: Data Storytelling & Statistical Validation** of the **ApexPlanet Software Pvt. Ltd. Data Analytics Internship**.  
> Over the past three tasks, I worked end-to-end with a 1,000-order retail transaction dataset totaling **₹139.40 Million** in gross revenue—moving from raw data cleaning in Task 1, to a normalized 3NF SQLite warehouse and EDA in Task 2, to cohort retention, RFM segmentation, and an interactive 7-page Streamlit dashboard in Task 3.  
> In **Task 4**, my goal was to bring all of those findings together into a clear executive story and put every major business claim through **rigorous statistical validation**—using T-Tests, Chi-Square Tests of Independence, 95% Confidence Intervals, Power Analysis, and an A/B testing framework—so leadership knows which patterns are real signals and which are just random noise."

### [1:00 – 2:00] Business Problem (Slides 3–4)
> "To set the context, our business sells 6 core products across 5 categories—Electronics, Education, Grocery, Furniture, and Fashion—across 8 Indian cities. On the surface, the top line looks very healthy: **₹139.40 Million** across **1,000 orders**, with an impressive Average Order Value of **₹139,399**.  
> However, beneath that headline number, our audit uncovered four critical problems:  
> First, **severe customer retention leakage**: out of 947 unique customers, **94.51% bought only once**, leaving our repeat customer rate at just **5.49%**.  
> Second, **₹44.89 Million**—nearly **32.2% of all historical revenue**—sits inside **218 At-Risk / Dormant accounts** who haven't ordered in about 290 days.  
> Third, **category and regional imbalances**: Electronics generates 36.43% of sales while Fashion is at 14.23%; Tier-2 Patna leads national revenue at ₹19.29M while neighboring Gaya trails by ₹4.91M; and Q3 revenue dips sharply in August and September before rebounding in Q4.  
> Fourth, **data governance issues** at checkout—specifically a reused `Order_ID` (`ORD100050` appearing 9 times) and 13 orders missing a city."

### [2:00 – 3:00] Dataset and Methodology (Slides 5–7)
> "Before running a single statistical test, I reconciled all three previous tasks into one consistent baseline. In particular, I standardized missing cities as `'Unknown'` rather than guessing `Patna`, resolved `ORD100050` into 9 distinct IDs, verified that `Quantity × Unit_Price` equals `Total_Sales` with zero mismatches, and flagged 19 high-ticket IQR outliers rather than deleting valid revenue. That preserved **100% of our ₹139,399,439.65** revenue.  
> I also followed strict data honesty rules: because the dataset contains no web traffic or cost (`COGS`) columns, I explicitly excluded Conversion Rate and Profit Margin rather than fabricating them.  
> For methodology, a Shapiro-Wilk test confirmed `Total_Sales` is right-skewed (`p < 0.001`). Because every test group had at least 105 orders, the Central Limit Theorem supports **Welch's Two-Sample T-Tests**, which I paired with **Mann-Whitney U** robustness checks, **Chi-Square tests** (verifying 100% of expected counts ≥ 5), **10,000-resample bootstrap Confidence Intervals**, and **Statistical Power analysis**."

### [3:00 – 4:30] Important Business Insights (Slides 8–10)
> "Let's look at the key insights from our consolidated data:  
> First, **retention—not acquisition—is our bottleneck**. We acquire a steady ~78 new customers every month, yet Month-1 cohort retention drops to **0% to 2.6%**. Because 94.5% of buyers never return, Average Revenue Per Customer (`₹147,201`) sits only 5.6% above AOV (`₹139,399`).  
> Second, **56.68% of revenue sits in two actionable RFM pools**: `218` **At-Risk / Dormant** customers (`₹44.89M`, 32.20%) and `135` **Big-Ticket Recent** customers (`₹34.13M`, 24.48%, averaging ₹252.8K within the last 69 days).  
> Third, **Electronics wins on SKU count, not higher prices**. Electronics carries two SKUs—Laptop (`₹25.44M`) and Mobile (`₹25.34M`)—while Education (`Book`, `₹25.03M`) and the other categories carry only one SKU each.  
> Fourth, **regional and seasonal gaps**: Tier-2 **Patna** leads total revenue (`₹19.29M`), **Bengaluru** leads AOV (`₹153.88K`), **Pune** has high AOV (`₹146.6K`) on just 99 orders, and **Q4-2025** (`₹37.43M`) outperformed **Q3-2025** (`₹30.37M`) by **₹7.05M**, driven by a +36.18% October rebound and 98 December orders."

### [4:30 – 6:30] Hypothesis Testing & Statistical Results (Slides 11–15)
> "Now here is where Task 4 adds real analytical rigor: separating true business signals from random noise at **α = 0.05**.  
> First, our **One-Sample T-Test (`H-T6`)** proved that National AOV (`₹139,399`, 95% CI `[₹132,319, ₹146,480]`) significantly exceeds our ₹125,000 target (`t = 3.99, p = 0.000071`).  
> Second, our **Repeat Customer Rate** of **5.49%** has a 95% Wilson Confidence Interval of **`[4.21%, 7.13%]`**—meaning even the optimistic upper bound is less than half of a 15% retention benchmark.  
> Third, look at what turned out **NOT** to be statistically significant in our **5 Welch's T-Tests**:  
> - Repeat vs. One-Time order value (`+₹16.4K`, `p = 0.1960`)  
> - Q4 vs. Q3 per-order value (`+₹16.3K`, `p = 0.1075`)  
> - Weekday vs. Weekend AOV (`+₹8.7K`, `p = 0.2757`)  
> - Electronics vs. Non-Electronics AOV (`+₹6.3K`, `p = 0.4137`)  
> - Tier-1 Metro vs. Tier-2 AOV (`+₹8.2K`, `p = 0.3050`)  
> And across **5 Chi-Square Tests of Independence**—Gender × Category (`p = 0.0588`), City Tier × Category (`p = 0.6911`), Age Group × Category (`p = 0.8372`), Quarter × Sales Tier (`p = 0.5398`), and Loyalty × Sales Tier (`p = 0.5298`)—all Cramér's V values were below `0.10`.  
> What does this mean for the business? **Purchasing power and product mix are remarkably uniform across age, gender, city tier, and days of the week.** That is why Electronics leads purely due to having 2 SKUs, and why we should NOT waste money on weekend price cuts or demographic stereotyping. Also, our power analysis showed why small ₹8K–₹16K ticket differences had `p > 0.10`: with an order standard deviation of ₹114K, detecting small effects requires ~750+ orders per group, whereas our dataset has high power only for medium-to-large shifts.  
> Finally, because no genuine historical A/B test exists in the ledger, I designed a real-world **A/B experiment blueprint** anchored on our `5.49%` baseline: detecting a `+5 percentage point` lift requires **451 customers per arm (902 total)** at 80% power, demonstrated via a clearly labeled simulation (`z = 4.65, p < 0.001`)."

### [6:30 – 8:00] Business Recommendations (Slides 16–17)
> "Based on both the business insights and statistical evidence, I structured recommendations into three phases:  
> **Immediate (Days 1–30):** Launch an A/B-tested **30-day post-purchase cross-sell trigger** for our `135` Big-Ticket Recent buyers. Converting 20% at our conservative National AOV (`₹139.4K`) adds **~₹3.76M**. At the same time, fix checkout engineering by enforcing unique UUID `Order_ID`s and mandatory `City` fields.  
> **Short-Term (Days 31–60):** Deploy a targeted **win-back campaign** for the `218` At-Risk / Dormant accounts—reactivating just 10% recovers **~₹3.07M to ₹4.53M**—and launch a **VIP tier** to protect our `52` repeat buyers (`₹16.17M`). Reallocate promotional spend away from unvalidated weekday or demographic splits into RFM behavioral triggers.  
> **Long-Term (Days 61–90+):** Replicate Patna's playbook in Gaya (`-₹4.91M` gap) and scale Pune (`~₹6.1M` upside), pilot 2–3 complementary SKUs in Fashion and Furniture, run mid-year Q3 campaigns, and instrument `COGS` and web funnel events so future A/B tests track margin and conversion."

### [8:00 – 9:30] Conclusion & Final Message (Slide 18)
> "To wrap up: our customers already trust us with **₹139.4K baskets** across every city tier and age group. Our biggest growth lever isn't finding different demographics or discounting weekends—it is **converting one-time buyers into repeat customers**, expanding SKU breadth in lagging categories, and validating every campaign with controlled **A/B experiments**.  
> All notebooks, Python statistical scripts, reports, and this 18-slide PowerPoint deck are documented in my GitHub repository. Thank you for watching, and I welcome your questions and feedback!"

---

## Part 2: GitHub Upload Instructions

```bash
# 1. Initialize Git inside d:\ApexPlanet-Task-4 (if not already initialized)
cd d:\ApexPlanet-Task-4
git init

# 2. Verify clean status (data/raw, processed, notebooks, reports, presentation, scripts, visualizations)
git status

# 3. Stage and commit all Task 4 deliverables
git add .
git commit -m "Complete ApexPlanet Task 4: Data Storytelling & Statistical Validation (Days 1-16)"

# 4. Connect remote GitHub repository and push
git branch -M main
git remote add origin https://github.com/<your-username>/ApexPlanet-Task-4.git
git push -u origin main
```

---

## Part 3: LinkedIn Showcase Post Caption (Ready to Copy)

> Excited to share **Task 4 (Data Storytelling & Statistical Validation)** of my Data Analytics Internship at **ApexPlanet Software Pvt. Ltd.**! 🚀
>
> Building on Tasks 1–3 (Data Wrangling, 3NF SQL/EDA, and an Interactive Streamlit BI Dashboard) for a **₹139.40M (1,000-order)** retail dataset, I focused on separating real business signals from random noise using Python (`SciPy`, `Statsmodels`, `Pandas`, `Matplotlib`, `Seaborn`) and `python-pptx`:
>
> 📊 **Key Validated Findings:**
> - **Strong Basket Monetization:** National AOV (**₹139,399**, 95% CI `[₹132.3K, ₹146.5K]`) significantly beats our ₹125K benchmark ($t = 3.99, p = 0.000071$).
> - **Critical Retention Leak:** Repeat customer rate is just **5.49%** (`52 / 947`, 95% Wilson CI `[4.21%, 7.13%]`), leaving **₹44.89M (32.2%)** in dormant high-spend accounts.
> - **Signal vs. Noise:** 5 Welch's T-Tests and 5 Chi-Square tests ($p > 0.05$) proved that ticket value and category mix are uniform across Gender, Age, City Tier, and Weekday/Weekend—meaning **repeat frequency & SKU breadth** (not demographic price discrimination) drive growth.
> - **A/B Testing Blueprint:** Calculated required sample size (`451` customers/arm for `+5 pp` lift at 80% power) for a 30-day post-purchase trigger.
>
> Check out the full walkthrough video, 18-slide executive deck, and reproducible notebooks in my GitHub repo! 👇  
> #DataAnalytics #DataStorytelling #StatisticalValidation #HypothesisTesting #ABTesting #Python #ApexPlanet #PortfolioProject
