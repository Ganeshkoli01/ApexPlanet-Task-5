# Task 3: Deep-Dive Analysis & Interactive BI Dashboard

**Internship Program:** ApexPlanet Software Pvt. Ltd. — Data Analytics Internship  
**Author:** Ganesh Sanjay Koli  
**Standalone Task 3 Repository:** `[Pending User Repo URL — add your GitHub URL here]`

---

## 1. Project Overview

Task 3 transforms the `1,000`-order retail transaction dataset (`₹139,399,439.65` gross revenue, `947` unique customers) into a modular analytics pipeline (`src/`), 7 executed Jupyter notebooks (`notebooks/`), and a **7-page Power BI–inspired interactive Streamlit & Plotly Business Intelligence dashboard** (`app.py` + `pages/`).

---

## 2. Core Verified KPIs

| KPI | Mathematical Formula | Verified Value |
| :--- | :--- | :---: |
| **Total Revenue** | $\sum \text{Total\_Sales}$ | **₹139,399,439.65** |
| **Average Order Value (AOV)** | $\text{Total Revenue} / \text{Count Distinct}(\text{Order\_ID})$ | **₹139,399.44** |
| **Repeat Customer Rate** | $(\text{Customers with } \ge 2 \text{ Orders} / \text{Unique Customers}) \times 100$ | **5.49%** (`52 / 947`) |
| **Average Revenue Per Customer (ARPC)** | $\text{Total Revenue} / \text{Count Distinct}(\text{Customer\_ID})$ | **₹147,201.10** |
| **Average Basket Size** | $\sum \text{Quantity} / \text{Count Distinct}(\text{Order\_ID})$ | **5.43 units/order** |

*(Conversion Rate and Profit Margin are excluded because web session and COGS columns are absent from the source schema.)*

---

## 3. Deep-Dive Highlights

- **Monthly Cohort Retention (`notebooks/05_cohort_analysis.ipynb`):** Triangular cohort matrix confirming `0%–4.49%` post-Month-0 retention and `94.51%` one-time buyers.
- **RFM + K-Means Segmentation (`notebooks/06_customer_segmentation.ipynb`):** Segmented `947` customers into 6 actionable RFM tiers validated via 4-cluster K-Means (`Silhouette = 0.4336`). Notably, `At-Risk / Dormant` (`218` customers) hold `₹44.89M` (`32.20%`) and `Big-Ticket Recent` (`135` customers) hold `₹34.13M` (`24.48%`).
- **Interactive Dashboard Pages (`pages/`):** Executive Overview, KPI Analysis, Business Performance, Cohort Analysis, Customer Segmentation, Deep-Dive Insights, and Data Explorer with CSV export.

---

## 4. Dashboard Previews

![Executive Overview Preview](../assets/screenshots/01_executive_overview_preview.png)
![Cohort Analysis Preview](../assets/screenshots/02_cohort_analysis_preview.png)
![RFM Segmentation Preview](../assets/screenshots/03_rfm_segmentation_preview.png)

---

## 5. How to Run the Dashboard Locally

```bash
pip install -r requirements.txt
streamlit run app.py
```

*(Note: `app.py` runs directly on `data/processed/cleaned_dataset.csv` and `data/exports/*.csv`. To re-run raw-file ingestion tests in `tests/test_analytics_and_dashboard.py`, place the source Excel file in this folder from the standalone Task 3 repo.)*
