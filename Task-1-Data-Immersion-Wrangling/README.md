# Task 1: Data Immersion & Wrangling

**Internship Program:** ApexPlanet Software Pvt. Ltd. — Data Analytics Internship  
**Author:** Ganesh Sanjay Koli  
**Standalone Task 1 Repository:** `[Pending User Repo URL — add your GitHub URL here]`

---

## 1. Project Overview

Task 1 focuses on raw dataset immersion, data-quality auditing, cleaning, standardization, arithmetic validation, and date-based feature engineering on the ApexPlanet retail sales dataset (`1,000` transactions, `12` raw columns, `2025-01-01` to `2026-01-01`).

---

## 2. Verified Dataset Summary

| Metric | Verified Value |
| :--- | :---: |
| **Raw Rows × Columns** | `1,000 × 12` |
| **Final Feature-Engineered Dimensions** | `1,000 × 18` |
| **Total Gross Revenue** | `₹139,399,439.65` |
| **Total Units Sold** | `5,435` |
| **Unique Customers (`Customer_ID`)** | `947` |
| **Arithmetic Validation (`Total_Sales == Quantity × Unit_Price`)** | `0` mismatches |

---

## 3. Data Cleaning & Quality Decisions

- **Missing `Age` (`20` rows):** Imputed with overall median (`41`) without dropping valid transactions.
- **Missing `City` (`13` rows):** Labeled `"Unknown"` rather than guessing city names.
- **Reused `Order_ID` (`ORD100050`):** Documented `9` colliding rows for source verification instead of blindly dropping revenue.
- **Statistical Outliers (`19` high-ticket orders):** Flagged via IQR bounds in `reports/day9_outlier_report.csv` rather than removed.
- **Partial Month Flag:** Noted `January 2026` (`5` orders on `2026-01-01`) as a partial month in trend analysis.

---

## 4. Folder Contents

- `notebooks/Data_Immersion_Wrangling.ipynb` — Complete 10-day wrangling and validation notebook
- `scripts/summarize_task1.py` — Lightweight CLI summary script reading exported Task 1 reports
- `reports/` — 25 audit & KPI deliverables (`data_dictionary.csv`, `cleaning_log.csv`, `column_profile.csv`, `day9_outlier_report.csv`, `day10_final_kpi_summary.csv`, `day10_project_summary.txt`, etc.)
- `requirements.txt` — Python dependencies (`pandas`, `numpy`, `matplotlib`, `openpyxl`, `jupyter`)

> *Note: Raw Excel and intermediate CSV exports remain in the standalone Task 1 repository to keep the master portfolio lightweight.*

---

## 5. How to Run

```bash
pip install -r requirements.txt
python scripts/summarize_task1.py
# Or open notebooks/Data_Immersion_Wrangling.ipynb in Jupyter
```
