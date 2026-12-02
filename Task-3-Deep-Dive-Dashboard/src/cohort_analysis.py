"""Customer Cohort & Retention Analysis utilities."""

from typing import Tuple

import pandas as pd


def compute_cohort_tables(
    df: pd.DataFrame,
) -> Tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    """
    Compute monthly acquisition cohorts, retention percentages, and cohort summary.

    Returns:
        cohort_counts: DataFrame indexed by Cohort_Month with Cohort_Index columns (active customers).
        cohort_retention: DataFrame indexed by Cohort_Month with retention % (0-100).
        cohort_summary: Per-cohort acquisition size, total revenue, and avg revenue per customer.
    """
    if df.empty:
        empty = pd.DataFrame()
        return empty, empty, empty

    work = df[["Customer_ID", "Order_Date", "Total_Sales"]].copy()
    work["Order_Date"] = pd.to_datetime(work["Order_Date"])
    work["Order_Period"] = work["Order_Date"].dt.to_period("M")

    first_purchase = (
        work.groupby("Customer_ID")["Order_Period"].min().rename("Cohort_Period")
    )
    work = work.join(first_purchase, on="Customer_ID")

    work["Cohort_Index"] = (
        (work["Order_Period"].dt.year - work["Cohort_Period"].dt.year) * 12
        + (work["Order_Period"].dt.month - work["Cohort_Period"].dt.month)
    )
    work["Cohort_Month"] = work["Cohort_Period"].astype(str)

    max_period = work["Order_Period"].max()
    cohort_counts = (
        work.groupby(["Cohort_Period", "Cohort_Index"])["Customer_ID"]
        .nunique()
        .unstack(fill_value=0)
        .sort_index()
    )

    # Mask future periods beyond max_period as NaN so unobserved months aren't shown as 0%
    for cohort_p in cohort_counts.index:
        for idx in cohort_counts.columns:
            if cohort_p + int(idx) > max_period:
                cohort_counts.loc[cohort_p, idx] = pd.NA

    cohort_counts.index = cohort_counts.index.astype(str)
    cohort_counts.index.name = "Cohort_Month"

    cohort_sizes = cohort_counts[0].replace(0, pd.NA)
    cohort_retention = cohort_counts.divide(cohort_sizes, axis=0).mul(100.0).round(2)

    cohort_summary = (
        work.groupby("Cohort_Month", as_index=False)
        .agg(
            Cohort_Customers=("Customer_ID", "nunique"),
            Total_Orders=("Customer_ID", "count"),
            Total_Revenue=("Total_Sales", "sum"),
        )
        .sort_values("Cohort_Month")
        .reset_index(drop=True)
    )
    cohort_summary["Avg_LTV_Gross"] = (
        cohort_summary["Total_Revenue"] / cohort_summary["Cohort_Customers"]
    ).round(2)
    cohort_summary["Repeat_Orders"] = (
        cohort_summary["Total_Orders"] - cohort_summary["Cohort_Customers"]
    )

    return cohort_counts, cohort_retention, cohort_summary
