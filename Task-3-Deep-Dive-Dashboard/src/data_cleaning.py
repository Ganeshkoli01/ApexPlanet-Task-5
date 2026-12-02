"""Data cleaning, validation, outlier detection, and feature engineering pipeline."""

from typing import Dict, Tuple

import numpy as np
import pandas as pd

import config
from src.data_loader import load_raw_dataset


TIER_1_CITIES = {"Mumbai", "Delhi", "Bengaluru", "Hyderabad", "Kolkata", "Pune"}
TIER_2_CITIES = {"Patna", "Gaya"}


def _assign_city_tier(city: str) -> str:
    if city in TIER_1_CITIES:
        return "Tier-1 Metro"
    if city in TIER_2_CITIES:
        return "Tier-2"
    return "Unknown"


def _assign_age_group(age: int) -> str:
    if age <= 25:
        return "18-25"
    if age <= 35:
        return "26-35"
    if age <= 45:
        return "36-45"
    if age <= 55:
        return "46-55"
    return "56-65"


def _assign_sales_tier(total_sales: float) -> str:
    if total_sales < 50_000:
        return "Low (<50K)"
    if total_sales < 150_000:
        return "Mid (50K-150K)"
    if total_sales < 300_000:
        return "High (150K-300K)"
    return "Premium (>300K)"


def clean_sales_data(raw_df: pd.DataFrame) -> Tuple[pd.DataFrame, Dict]:
    """
    Clean and validate the raw Sales_Dataset DataFrame.

    Returns:
        cleaned_df: Validated, enriched DataFrame ready for EDA, KPI, RFM, and BI use.
        audit: Dictionary capturing before/after metrics and cleaning actions taken.
    """
    df = raw_df.copy()
    audit: Dict = {
        "raw_rows": int(len(df)),
        "raw_cols": int(df.shape[1]),
        "exact_duplicates_removed": 0,
        "missing_age_imputed": 0,
        "age_imputation_value": None,
        "missing_city_filled": 0,
        "reused_order_ids_resolved": 0,
        "invalid_dates_dropped": 0,
        "invalid_numeric_dropped": 0,
        "sales_recalculated_rows": 0,
        "iqr_lower_bound_sales": None,
        "iqr_upper_bound_sales": None,
        "sales_outliers_flagged": 0,
    }

    # 1. Remove exact row-level duplicates if present
    exact_dups = int(df.duplicated().sum())
    if exact_dups > 0:
        df = df.drop_duplicates().reset_index(drop=True)
    audit["exact_duplicates_removed"] = exact_dups

    # 2. Standardize string / categorical columns
    text_cols = [
        "Order_ID",
        "Customer_ID",
        "Customer_Name",
        "Gender",
        "City",
        "Product",
        "Category",
    ]
    for col in text_cols:
        if col in df.columns:
            mask = df[col].notna()
            df.loc[mask, col] = df.loc[mask, col].astype(str).str.strip()

    # Title-case key dimensions for consistency
    for col in ["Gender", "City", "Product", "Category"]:
        mask = df[col].notna()
        df.loc[mask, col] = df.loc[mask, col].str.title()

    # 3. Parse Order_Date cleanly
    df["Order_Date"] = pd.to_datetime(df["Order_Date"], errors="coerce")
    bad_dates = int(df["Order_Date"].isna().sum())
    if bad_dates > 0:
        df = df.dropna(subset=["Order_Date"]).reset_index(drop=True)
    audit["invalid_dates_dropped"] = bad_dates

    # 4. Handle missing Age & City while preserving audit flags
    age_missing_mask = df["Age"].isna()
    audit["missing_age_imputed"] = int(age_missing_mask.sum())
    median_age = int(round(float(df["Age"].median())))
    audit["age_imputation_value"] = median_age
    df["Age_Was_Missing"] = age_missing_mask
    df["Age"] = df["Age"].fillna(median_age).round().astype(int)

    city_missing_mask = df["City"].isna() | (df["City"] == "")
    audit["missing_city_filled"] = int(city_missing_mask.sum())
    df["City_Was_Missing"] = city_missing_mask
    df["City"] = df["City"].fillna("Unknown")

    # 5. Validate numeric bounds & Total_Sales consistency
    valid_num_mask = (
        df["Age"].between(1, 120)
        & (df["Quantity"] > 0)
        & (df["Unit_Price"] > 0)
        & (df["Total_Sales"] > 0)
    )
    invalid_num = int((~valid_num_mask).sum())
    if invalid_num > 0:
        df = df[valid_num_mask].reset_index(drop=True)
    audit["invalid_numeric_dropped"] = invalid_num

    expected_sales = (df["Quantity"] * df["Unit_Price"]).round(2)
    mismatch_mask = (df["Total_Sales"] - expected_sales).abs() > 0.01
    audit["sales_recalculated_rows"] = int(mismatch_mask.sum())
    if mismatch_mask.any():
        df.loc[mismatch_mask, "Total_Sales"] = expected_sales.loc[mismatch_mask]

    # 6. Resolve non-unique Order_IDs (e.g., ORD100050 reused across 9 distinct orders)
    df["Original_Order_ID"] = df["Order_ID"]
    dup_order_mask = df.duplicated(subset=["Order_ID"], keep=False)
    audit["reused_order_ids_resolved"] = int(dup_order_mask.sum())
    df["Is_Reused_Order_ID"] = dup_order_mask

    if dup_order_mask.any():
        occ = df.groupby("Order_ID").cumcount() + 1
        df.loc[dup_order_mask, "Order_ID"] = (
            df.loc[dup_order_mask, "Order_ID"] + "_" + occ.loc[dup_order_mask].astype(str)
        )

    df = df.sort_values(["Order_Date", "Order_ID"]).reset_index(drop=True)
    df["Transaction_ID"] = [f"TXN_{i:04d}" for i in range(1, len(df) + 1)]

    # 7. Outlier detection using IQR on Total_Sales (flag only; preserve valid orders)
    q1 = float(df["Total_Sales"].quantile(0.25))
    q3 = float(df["Total_Sales"].quantile(0.75))
    iqr = q3 - q1
    lower_bound = round(max(0.0, q1 - 1.5 * iqr), 2)
    upper_bound = round(q3 + 1.5 * iqr, 2)
    df["Is_Outlier_Sales"] = (df["Total_Sales"] < lower_bound) | (
        df["Total_Sales"] > upper_bound
    )
    audit["iqr_lower_bound_sales"] = lower_bound
    audit["iqr_upper_bound_sales"] = upper_bound
    audit["sales_outliers_flagged"] = int(df["Is_Outlier_Sales"].sum())

    # 8. Feature engineering for time, demographic, geographic, and sales analysis
    df["Year"] = df["Order_Date"].dt.year
    df["Month"] = df["Order_Date"].dt.month
    df["Month_Name"] = df["Order_Date"].dt.strftime("%b")
    df["Year_Month"] = df["Order_Date"].dt.strftime("%Y-%m")
    df["Quarter"] = "Q" + df["Order_Date"].dt.quarter.astype(str) + "-" + df["Year"].astype(str)
    df["Day_of_Week"] = df["Order_Date"].dt.day_name()
    df["Is_Weekend"] = df["Order_Date"].dt.dayofweek >= 5

    df["Age_Group"] = df["Age"].apply(_assign_age_group)
    df["City_Tier"] = df["City"].apply(_assign_city_tier)
    df["Sales_Tier"] = df["Total_Sales"].apply(_assign_sales_tier)

    # Validation checks
    assert df.isna().sum().sum() == 0, "Cleaned dataset still contains missing values!"
    assert df["Order_ID"].is_unique, "Cleaned Order_ID must be unique!"
    assert df["Transaction_ID"].is_unique, "Transaction_ID must be unique!"

    audit["clean_rows"] = int(len(df))
    audit["clean_cols"] = int(df.shape[1])
    audit["total_revenue_raw"] = round(float(raw_df["Total_Sales"].sum()), 2)
    audit["total_revenue_clean"] = round(float(df["Total_Sales"].sum()), 2)

    return df, audit


def run_cleaning_pipeline() -> Tuple[pd.DataFrame, Dict]:
    """Load raw data, execute cleaning pipeline, and save cleaned_dataset.csv."""
    config.ensure_directories()
    raw_df = load_raw_dataset()
    cleaned_df, audit = clean_sales_data(raw_df)
    cleaned_df.to_csv(config.CLEANED_DATA_FILE, index=False)
    return cleaned_df, audit


if __name__ == "__main__":
    df_clean, audit_summary = run_cleaning_pipeline()
    print("Cleaning pipeline completed successfully!")
    for k, v in audit_summary.items():
        print(f"  {k}: {v}")
    print(f"Saved cleaned dataset to: {config.CLEANED_DATA_FILE}")
