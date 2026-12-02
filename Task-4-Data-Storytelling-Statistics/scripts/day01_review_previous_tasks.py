"""
Day 1: Project Understanding & Previous Work Review
Inspects the raw Excel dataset and processed datasets from Task 1, Task 2, and Task 3
to verify consistency, schema evolution, cleaning differences, and core KPIs.
"""

from pathlib import Path
import sqlite3
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = BASE_DIR / "data" / "raw"
PROCESSED_DIR = BASE_DIR / "data" / "processed"
PROCESSED_DIR.mkdir(parents=True, exist_ok=True)


def inspect_dataframe(name: str, df: pd.DataFrame) -> dict:
    """Compute standardized summary diagnostics for a dataset."""
    total_sales_col = "Total_Sales" if "Total_Sales" in df.columns else None
    cust_col = "Customer_ID" if "Customer_ID" in df.columns else None
    order_col = "Order_ID" if "Order_ID" in df.columns else None
    qty_col = "Quantity" if "Quantity" in df.columns else None

    return {
        "Dataset": name,
        "Rows": len(df),
        "Columns": df.shape[1],
        "Missing_Cells": int(df.isna().sum().sum()),
        "Exact_Duplicates": int(df.duplicated().sum()),
        "Unique_Order_IDs": int(df[order_col].nunique()) if order_col else None,
        "Unique_Customers": int(df[cust_col].nunique()) if cust_col else None,
        "Total_Revenue": round(float(df[total_sales_col].sum()), 2) if total_sales_col else None,
        "Total_Quantity": int(df[qty_col].sum()) if qty_col else None,
    }


def main() -> None:
    raw_df = pd.read_excel(RAW_DIR / "ApexPlanet_DataAnalytics_Dataset.xlsx", sheet_name="Sales_Dataset")
    t1_df = pd.read_csv(RAW_DIR / "task1_day10_final_dataset.csv")
    t2_df = pd.read_csv(RAW_DIR / "task2_sales_dataset_cleaned.csv")
    t3_df = pd.read_csv(RAW_DIR / "task3_cleaned_dataset.csv")
    t3_seg = pd.read_csv(RAW_DIR / "task3_customer_segments.csv")
    t3_kpi = pd.read_csv(RAW_DIR / "task3_kpi_results.csv")
    t3_cohort = pd.read_csv(RAW_DIR / "task3_cohort_retention.csv")

    summary_rows = [
        inspect_dataframe("Raw Excel (Sales_Dataset)", raw_df),
        inspect_dataframe("Task 1 (day10_final_dataset)", t1_df),
        inspect_dataframe("Task 2 (sales_dataset_cleaned)", t2_df),
        inspect_dataframe("Task 3 (cleaned_dataset)", t3_df),
    ]
    summary_df = pd.DataFrame(summary_rows)
    summary_df.to_csv(PROCESSED_DIR / "day01_cross_task_audit.csv", index=False)

    print("=== CROSS-TASK DATASET AUDIT ===")
    print(summary_df.to_string(index=False))

    print("\n=== RAW MISSING VALUES BY COLUMN ===")
    missing_raw = raw_df.isna().sum()
    print(missing_raw[missing_raw > 0].to_string())

    print("\n=== REUSED ORDER_ID AUDIT IN RAW DATA ===")
    dup_orders = raw_df["Order_ID"].value_counts()
    print(dup_orders[dup_orders > 1].to_string())

    print("\n=== CITY DISTRIBUTION COMPARISON (TASK 1 vs TASK 2 vs TASK 3) ===")
    city_cmp = pd.DataFrame({
        "Raw": raw_df["City"].fillna("<MISSING>").value_counts(),
        "Task_1": t1_df["City"].value_counts(),
        "Task_2": t2_df["City"].value_counts(),
        "Task_3": t3_df["City"].value_counts(),
    }).fillna(0).astype(int)
    print(city_cmp.to_string())

    print("\n=== CATEGORY REVENUE & ORDER COUNT (TASK 3 CLEANED) ===")
    cat_summary = (
        t3_df.groupby("Category")
        .agg(
            Orders=("Order_ID", "nunique"),
            Units=("Quantity", "sum"),
            Revenue=("Total_Sales", "sum"),
            AOV=("Total_Sales", "mean"),
        )
        .sort_values("Revenue", ascending=False)
    )
    cat_summary["Revenue_Share_Pct"] = (cat_summary["Revenue"] / cat_summary["Revenue"].sum() * 100).round(2)
    print(cat_summary.to_string())

    print("\n=== TASK 2 SQLITE TABLES ===")
    conn = sqlite3.connect(RAW_DIR / "task2_apexplanet_bi.db")
    tables = pd.read_sql_query("SELECT name FROM sqlite_master WHERE type='table';", conn)
    for tbl in tables["name"]:
        cnt = pd.read_sql_query(f"SELECT COUNT(*) AS cnt FROM {tbl};", conn)["cnt"].iloc[0]
        print(f"- {tbl}: {cnt} rows")
    conn.close()

    print("\n=== TASK 3 KPI EXPORT ===")
    print(t3_kpi.to_string(index=False))

    print("\n=== TASK 3 RFM SEGMENTS SUMMARY ===")
    seg_summary = (
        t3_seg.groupby("Segment")
        .agg(
            Customers=("Customer_ID", "nunique"),
            Total_Revenue=("Monetary", "sum"),
            Avg_Monetary=("Monetary", "mean"),
            Avg_Recency=("Recency", "mean"),
            Avg_Frequency=("Frequency", "mean"),
        )
        .sort_values("Total_Revenue", ascending=False)
    )
    seg_summary["Revenue_Share_Pct"] = (seg_summary["Total_Revenue"] / seg_summary["Total_Revenue"].sum() * 100).round(2)
    print(seg_summary.to_string())

    print("\n=== TASK 3 COHORT RETENTION SHAPE ===")
    print(f"Cohort table shape: {t3_cohort.shape}")
    print(t3_cohort.head(5).to_string())


if __name__ == "__main__":
    main()
