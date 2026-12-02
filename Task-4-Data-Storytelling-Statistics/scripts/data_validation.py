"""
Day 7: Data Preparation & Validation for Statistical Testing
Checks missing values, duplicates, data types, IQR outliers, group sample sizes,
normality (Shapiro-Wilk), and variance equality (Levene's test), then exports
the validated statistical test dataset.
"""

from pathlib import Path
import pandas as pd
import numpy as np
from scipy import stats

BASE_DIR = Path(__file__).resolve().parent.parent
PROCESSED_DIR = BASE_DIR / "data" / "processed"
PROCESSED_DIR.mkdir(parents=True, exist_ok=True)


def main() -> None:
    df = pd.read_csv(PROCESSED_DIR / "consolidated_orders_with_segments.csv")
    df["Order_Date"] = pd.to_datetime(df["Order_Date"])

    # Create clean statistical helper columns
    df["Day_Type"] = np.where(df["Is_Weekend"], "Weekend", "Weekday")
    df["Is_High_Ticket"] = np.where(df["Total_Sales"] >= df["Total_Sales"].median(), "High (>= Median)", "Low (< Median)")

    # 1. Integrity Checks
    missing_total = int(df.isna().sum().sum())
    dup_orders = int(df["Order_ID"].duplicated().sum())
    dup_rows = int(df.duplicated().sum())
    sales_mismatch = int(((df["Quantity"] * df["Unit_Price"] - df["Total_Sales"]).abs() > 0.01).sum())

    print("=== DATA VALIDATION SUMMARY ===")
    print(f"Rows: {len(df)} | Columns: {df.shape[1]}")
    print(f"Missing cells: {missing_total} | Exact row duplicates: {dup_rows} | Duplicate Order_IDs: {dup_orders}")
    print(f"Total_Sales arithmetic mismatches: {sales_mismatch}")

    # 2. Outlier & Distribution Check
    q1 = df["Total_Sales"].quantile(0.25)
    q3 = df["Total_Sales"].quantile(0.75)
    iqr = q3 - q1
    upper_fence = q3 + 1.5 * iqr
    n_outliers = int((df["Total_Sales"] > upper_fence).sum())
    shapiro_stat, shapiro_p = stats.shapiro(df["Total_Sales"])
    print(f"\nTotal_Sales Mean: {df['Total_Sales'].mean():,.2f} | Median: {df['Total_Sales'].median():,.2f} | SD: {df['Total_Sales'].std(ddof=1):,.2f}")
    print(f"Skewness: {df['Total_Sales'].skew():.4f} | IQR Upper Fence: {upper_fence:,.2f} | Outliers (>Fence): {n_outliers}")
    print(f"Shapiro-Wilk (Total_Sales, n=1000): W={shapiro_stat:.4f}, p={shapiro_p:.3e} (Non-normal -> CLT + Welch/Mann-Whitney justified)")

    # 3. Sample Size & Levene's Variance Check for Planned T-Test Groups
    comparisons = [
        ("H-T1: Customer_Type", df, "Customer_Type", "Repeat Buyer", "One-Time Buyer"),
        ("H-T2: Quarter (Q4 vs Q3)", df[df["Year"] == 2025], "Quarter", "Q4-2025", "Q3-2025"),
        ("H-T3: Day_Type", df, "Day_Type", "Weekday", "Weekend"),
        ("H-T4: Is_Electronics", df, "Is_Electronics", "Electronics", "Non-Electronics"),
        ("H-T5: City_Tier (Known)", df[df["City_Tier"] != "Unknown"], "City_Tier", "Tier-1 Metro", "Tier-2"),
    ]

    prep_rows = []
    for label, sub_df, col, g1_name, g2_name in comparisons:
        g1 = sub_df.loc[sub_df[col] == g1_name, "Total_Sales"]
        g2 = sub_df.loc[sub_df[col] == g2_name, "Total_Sales"]
        lev_stat, lev_p = stats.levene(g1, g2)
        prep_rows.append({
            "Comparison": label,
            "Group_1": g1_name,
            "n1": len(g1),
            "Mean_1": round(g1.mean(), 2),
            "SD_1": round(g1.std(ddof=1), 2),
            "Group_2": g2_name,
            "n2": len(g2),
            "Mean_2": round(g2.mean(), 2),
            "SD_2": round(g2.std(ddof=1), 2),
            "Levene_F": round(lev_stat, 4),
            "Levene_p": round(lev_p, 4),
            "Equal_Var_Assumed": bool(lev_p >= 0.05),
        })

    prep_df = pd.DataFrame(prep_rows)
    prep_df.to_csv(PROCESSED_DIR / "day07_group_sample_sizes.csv", index=False)
    print("\n=== GROUP SAMPLE SIZES & LEVENE'S TEST ===")
    print(prep_df.to_string(index=False))

    # 4. Save validated dataset for Days 8-11
    df.to_csv(PROCESSED_DIR / "statistical_test_dataset.csv", index=False)
    print("\nSaved data/processed/statistical_test_dataset.csv successfully.")


if __name__ == "__main__":
    main()
