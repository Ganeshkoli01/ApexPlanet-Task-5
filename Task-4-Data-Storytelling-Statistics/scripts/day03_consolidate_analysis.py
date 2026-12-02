"""
Day 3: Consolidate Previous Data Analysis (Tasks 1, 2, and 3)
Generates consolidated metrics, trends, customer & category tables,
cohort summaries, RFM segment breakdowns, and core visualizations.
"""

from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = BASE_DIR / "data" / "raw"
PROCESSED_DIR = BASE_DIR / "data" / "processed"
VIZ_DIR = BASE_DIR / "visualizations"
PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
VIZ_DIR.mkdir(parents=True, exist_ok=True)

sns.set_theme(style="whitegrid", palette="deep")
plt.rcParams.update({"figure.dpi": 150, "savefig.dpi": 300, "axes.titlesize": 13, "axes.titleweight": "bold"})


def main() -> None:
    df = pd.read_csv(RAW_DIR / "task3_cleaned_dataset.csv")
    df["Order_Date"] = pd.to_datetime(df["Order_Date"])
    seg_df = pd.read_csv(RAW_DIR / "task3_customer_segments.csv")
    cohort_df = pd.read_csv(RAW_DIR / "task3_cohort_retention.csv")

    # Merge RFM segment onto order-level dataset via Customer_ID
    df_merged = df.merge(
        seg_df[["Customer_ID", "Recency", "Frequency", "Monetary", "Segment", "KMeans_Cluster"]],
        on="Customer_ID",
        how="left",
    )
    df_merged["Customer_Type"] = np.where(df_merged["Frequency"] >= 2, "Repeat Buyer", "One-Time Buyer")
    df_merged["Is_Electronics"] = np.where(df_merged["Category"] == "Electronics", "Electronics", "Non-Electronics")
    df_merged.to_csv(PROCESSED_DIR / "consolidated_orders_with_segments.csv", index=False)

    records = []

    def add_record(section: str, dimension: str, orders: int, customers: int, units: int, revenue: float, aov: float, share_pct: float) -> None:
        records.append({
            "Section": section,
            "Dimension": dimension,
            "Orders": int(orders),
            "Unique_Customers": int(customers),
            "Units": int(units),
            "Revenue": round(float(revenue), 2),
            "AOV": round(float(aov), 2),
            "Revenue_Share_Pct": round(float(share_pct), 2),
        })

    total_rev = float(df_merged["Total_Sales"].sum())

    # 1. Overall
    add_record("Overall", "All Orders", df_merged["Order_ID"].nunique(), df_merged["Customer_ID"].nunique(), df_merged["Quantity"].sum(), total_rev, df_merged["Total_Sales"].mean(), 100.0)

    # 2. By Category
    for cat, g in df_merged.groupby("Category"):
        add_record("Category", cat, g["Order_ID"].nunique(), g["Customer_ID"].nunique(), g["Quantity"].sum(), g["Total_Sales"].sum(), g["Total_Sales"].mean(), g["Total_Sales"].sum() / total_rev * 100)

    # 3. By Product
    for prod, g in df_merged.groupby("Product"):
        add_record("Product", prod, g["Order_ID"].nunique(), g["Customer_ID"].nunique(), g["Quantity"].sum(), g["Total_Sales"].sum(), g["Total_Sales"].mean(), g["Total_Sales"].sum() / total_rev * 100)

    # 4. By City
    for city, g in df_merged.groupby("City"):
        add_record("City", city, g["Order_ID"].nunique(), g["Customer_ID"].nunique(), g["Quantity"].sum(), g["Total_Sales"].sum(), g["Total_Sales"].mean(), g["Total_Sales"].sum() / total_rev * 100)

    # 5. By City Tier
    for tier, g in df_merged.groupby("City_Tier"):
        add_record("City_Tier", tier, g["Order_ID"].nunique(), g["Customer_ID"].nunique(), g["Quantity"].sum(), g["Total_Sales"].sum(), g["Total_Sales"].mean(), g["Total_Sales"].sum() / total_rev * 100)

    # 6. By Gender
    for gen, g in df_merged.groupby("Gender"):
        add_record("Gender", gen, g["Order_ID"].nunique(), g["Customer_ID"].nunique(), g["Quantity"].sum(), g["Total_Sales"].sum(), g["Total_Sales"].mean(), g["Total_Sales"].sum() / total_rev * 100)

    # 7. By Age Group
    for ag, g in df_merged.groupby("Age_Group"):
        add_record("Age_Group", ag, g["Order_ID"].nunique(), g["Customer_ID"].nunique(), g["Quantity"].sum(), g["Total_Sales"].sum(), g["Total_Sales"].mean(), g["Total_Sales"].sum() / total_rev * 100)

    # 8. By Quarter (2025)
    df_2025 = df_merged[df_merged["Year"] == 2025]
    for q, g in df_2025.groupby("Quarter"):
        add_record("Quarter_2025", str(q), g["Order_ID"].nunique(), g["Customer_ID"].nunique(), g["Quantity"].sum(), g["Total_Sales"].sum(), g["Total_Sales"].mean(), g["Total_Sales"].sum() / total_rev * 100)

    # 9. Weekday vs Weekend
    for wk, g in df_merged.groupby("Is_Weekend"):
        label = "Weekend" if bool(wk) else "Weekday"
        add_record("Day_Type", label, g["Order_ID"].nunique(), g["Customer_ID"].nunique(), g["Quantity"].sum(), g["Total_Sales"].sum(), g["Total_Sales"].mean(), g["Total_Sales"].sum() / total_rev * 100)

    # 10. Customer Loyalty Type
    for ctype, g in df_merged.groupby("Customer_Type"):
        add_record("Loyalty_Type", ctype, g["Order_ID"].nunique(), g["Customer_ID"].nunique(), g["Quantity"].sum(), g["Total_Sales"].sum(), g["Total_Sales"].mean(), g["Total_Sales"].sum() / total_rev * 100)

    # 11. RFM Segment
    for seg, g in df_merged.groupby("Segment"):
        add_record("RFM_Segment", seg, g["Order_ID"].nunique(), g["Customer_ID"].nunique(), g["Quantity"].sum(), g["Total_Sales"].sum(), g["Total_Sales"].mean(), g["Total_Sales"].sum() / total_rev * 100)

    # 12. Monthly (Year_Month)
    for ym, g in df_merged.groupby("Year_Month"):
        add_record("Year_Month", ym, g["Order_ID"].nunique(), g["Customer_ID"].nunique(), g["Quantity"].sum(), g["Total_Sales"].sum(), g["Total_Sales"].mean(), g["Total_Sales"].sum() / total_rev * 100)

    consolidated_df = pd.DataFrame(records)
    consolidated_df.to_csv(PROCESSED_DIR / "consolidated_findings.csv", index=False)

    print("=== CONSOLIDATED FINDINGS SUMMARY ===")
    for sec in ["Category", "City", "Quarter_2025", "Day_Type", "Loyalty_Type", "RFM_Segment"]:
        print(f"\n--- {sec} ---")
        sub = consolidated_df[consolidated_df["Section"] == sec].sort_values("Revenue", ascending=False)
        print(sub[["Dimension", "Orders", "Unique_Customers", "Revenue", "AOV", "Revenue_Share_Pct"]].to_string(index=False))

    # Print Monthly summary cleanly
    print("\n--- Monthly Revenue Trajectory ---")
    monthly = consolidated_df[consolidated_df["Section"] == "Year_Month"].sort_values("Dimension")
    print(monthly[["Dimension", "Orders", "Revenue", "AOV", "Revenue_Share_Pct"]].to_string(index=False))

    # Chart 1: Category Revenue & Order Volume
    cat_plot = consolidated_df[consolidated_df["Section"] == "Category"].sort_values("Revenue", ascending=True)
    fig, ax = plt.subplots(figsize=(9, 4.8))
    bars = ax.barh(cat_plot["Dimension"], cat_plot["Revenue"] / 1e6, color=["#94a3b8", "#64748b", "#38bdf8", "#0284c7", "#0f172a"])
    for bar, (_, row) in zip(bars, cat_plot.iterrows()):
        ax.text(bar.get_width() + 0.6, bar.get_y() + bar.get_height() / 2,
                f"₹{row['Revenue']/1e6:.2f}M ({row['Revenue_Share_Pct']:.1f}% | {row['Orders']} orders)",
                va="center", fontsize=9.5, fontweight="bold")
    ax.set_xlim(0, 66)
    ax.set_xlabel("Revenue (₹ Millions)")
    ax.set_title("Category Revenue Performance (Electronics Leads at 36.43% via 2 SKUs)")
    plt.tight_layout()
    plt.savefig(VIZ_DIR / "01_consolidated_category_revenue.png")
    plt.close()

    # Chart 2: Monthly Revenue Trend (2025 full months)
    m_2025 = monthly[monthly["Dimension"] != "2026-01"].copy()
    fig, ax1 = plt.subplots(figsize=(10.5, 4.8))
    ax1.plot(m_2025["Dimension"], m_2025["Revenue"] / 1e6, marker="o", linewidth=2.5, color="#0284c7", label="Revenue (₹M)")
    ax1.fill_between(m_2025["Dimension"], m_2025["Revenue"] / 1e6, alpha=0.12, color="#0284c7")
    ax1.set_ylabel("Revenue (₹ Millions)", color="#0284c7", fontweight="bold")
    ax1.set_ylim(7, 15)
    ax1.tick_params(axis="x", rotation=35)
    for idx, row in m_2025.iterrows():
        ax1.annotate(f"₹{row['Revenue']/1e6:.1f}M", (row["Dimension"], row["Revenue"] / 1e6 + 0.28), ha="center", fontsize=8.5)
    ax1.set_title("2025 Monthly Revenue Trajectory (Q3 Aug–Sep Trough vs. Q4 Festive Recovery)")
    plt.tight_layout()
    plt.savefig(VIZ_DIR / "02_monthly_revenue_trajectory.png")
    plt.close()

    # Chart 3: RFM Segment Distribution
    rfm_plot = consolidated_df[consolidated_df["Section"] == "RFM_Segment"].sort_values("Revenue", ascending=True)
    fig, ax = plt.subplots(figsize=(9.5, 5))
    colors = ["#94a3b8" if "Low" in d else "#0284c7" if "Big-Ticket" in d or "Champions" in d else "#dc2626" if "At-Risk" in d else "#64748b" for d in rfm_plot["Dimension"]]
    bars = ax.barh(rfm_plot["Dimension"], rfm_plot["Revenue"] / 1e6, color=colors)
    for bar, (_, row) in zip(bars, rfm_plot.iterrows()):
        ax.text(bar.get_width() + 0.5, bar.get_y() + bar.get_height() / 2,
                f"₹{row['Revenue']/1e6:.2f}M ({row['Revenue_Share_Pct']:.1f}% | {row['Unique_Customers']} cust)",
                va="center", fontsize=9)
    ax.set_xlim(0, 60)
    ax.set_xlabel("Historical Revenue (₹ Millions)")
    ax.set_title("RFM Customer Segments: 32.2% of Revenue Sits in At-Risk / Dormant Accounts")
    plt.tight_layout()
    plt.savefig(VIZ_DIR / "03_rfm_segment_revenue.png")
    plt.close()

    # Chart 4: City Revenue vs AOV
    city_plot = consolidated_df[(consolidated_df["Section"] == "City") & (consolidated_df["Dimension"] != "Unknown")].sort_values("Revenue", ascending=False)
    fig, ax = plt.subplots(figsize=(9.5, 4.8))
    bars = ax.bar(city_plot["Dimension"], city_plot["Revenue"] / 1e6, color="#0f766e")
    for bar, (_, row) in zip(bars, city_plot.iterrows()):
        ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 0.3,
                f"₹{row['Revenue']/1e6:.2f}M\nAOV ₹{row['AOV']/1e3:.0f}k",
                ha="center", va="bottom", fontsize=8.5)
    ax.set_ylim(0, 23)
    ax.set_ylabel("Total Revenue (₹ Millions)")
    ax.set_title("City Performance (Patna Leads Revenue ₹19.29M | Bengaluru Leads AOV ₹153.9K)")
    plt.tight_layout()
    plt.savefig(VIZ_DIR / "04_city_performance_consolidated.png")
    plt.close()

    print("\nSaved consolidated outputs and 4 charts successfully.")


if __name__ == "__main__":
    main()
