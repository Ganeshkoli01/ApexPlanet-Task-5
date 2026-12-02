"""Core Business KPI definitions and calculations (strictly dataset-supported)."""

from typing import Dict

import pandas as pd


def compute_core_kpis(df: pd.DataFrame) -> Dict[str, float]:
    """Compute core business KPIs from a cleaned sales DataFrame."""
    if df.empty:
        return {
            "total_revenue": 0.0,
            "total_orders": 0,
            "total_units": 0,
            "unique_customers": 0,
            "repeat_customers": 0,
            "aov": 0.0,
            "repeat_customer_rate_pct": 0.0,
            "arpc": 0.0,
            "avg_units_per_order": 0.0,
        }

    order_col = "Order_ID" if "Order_ID" in df.columns else "Transaction_ID"
    total_revenue = float(df["Total_Sales"].sum())
    total_orders = int(df[order_col].nunique())
    total_units = int(df["Quantity"].sum())
    unique_customers = int(df["Customer_ID"].nunique())

    orders_per_cust = df.groupby("Customer_ID")[order_col].nunique()
    repeat_customers = int((orders_per_cust >= 2).sum())

    aov = total_revenue / total_orders if total_orders > 0 else 0.0
    repeat_rate = (repeat_customers / unique_customers * 100.0) if unique_customers > 0 else 0.0
    arpc = total_revenue / unique_customers if unique_customers > 0 else 0.0
    avg_units = total_units / total_orders if total_orders > 0 else 0.0

    return {
        "total_revenue": round(total_revenue, 2),
        "total_orders": total_orders,
        "total_units": total_units,
        "unique_customers": unique_customers,
        "repeat_customers": repeat_customers,
        "aov": round(aov, 2),
        "repeat_customer_rate_pct": round(repeat_rate, 2),
        "arpc": round(arpc, 2),
        "avg_units_per_order": round(avg_units, 2),
    }


def build_kpi_summary_table(df: pd.DataFrame) -> pd.DataFrame:
    """Return a structured KPI summary table with formulas and business definitions."""
    kpis = compute_core_kpis(df)
    rows = [
        {
            "KPI_Name": "Total Revenue",
            "Value": kpis["total_revenue"],
            "Formatted_Value": f"₹{kpis['total_revenue']:,.2f}",
            "Formula": "SUM(Total_Sales)",
            "Business_Definition": "Total gross sales value generated across all completed orders.",
        },
        {
            "KPI_Name": "Average Order Value (AOV)",
            "Value": kpis["aov"],
            "Formatted_Value": f"₹{kpis['aov']:,.2f}",
            "Formula": "SUM(Total_Sales) / COUNT_DISTINCT(Order_ID)",
            "Business_Definition": "Average revenue earned per unique order.",
        },
        {
            "KPI_Name": "Repeat Customer Rate (Retention Proxy)",
            "Value": kpis["repeat_customer_rate_pct"],
            "Formatted_Value": f"{kpis['repeat_customer_rate_pct']:.2f}%",
            "Formula": "(COUNT(Customer_ID with >= 2 orders) / COUNT_DISTINCT(Customer_ID)) * 100",
            "Business_Definition": "Share of unique customers who returned to place at least a second order.",
        },
        {
            "KPI_Name": "Average Revenue Per Customer (ARPC)",
            "Value": kpis["arpc"],
            "Formatted_Value": f"₹{kpis['arpc']:,.2f}",
            "Formula": "SUM(Total_Sales) / COUNT_DISTINCT(Customer_ID)",
            "Business_Definition": "Average cumulative gross revenue generated per unique customer.",
        },
        {
            "KPI_Name": "Average Basket Size (Units / Order)",
            "Value": kpis["avg_units_per_order"],
            "Formatted_Value": f"{kpis['avg_units_per_order']:.2f}",
            "Formula": "SUM(Quantity) / COUNT_DISTINCT(Order_ID)",
            "Business_Definition": "Average number of product units purchased in a single order.",
        },
    ]
    return pd.DataFrame(rows)


def compute_monthly_kpis(df: pd.DataFrame) -> pd.DataFrame:
    """Compute monthly revenue, orders, customers, AOV, and MoM revenue growth."""
    if df.empty:
        return pd.DataFrame(
            columns=["Year_Month", "Revenue", "Orders", "Customers", "Units", "AOV", "MoM_Growth_Pct"]
        )

    order_col = "Order_ID" if "Order_ID" in df.columns else "Transaction_ID"
    monthly = (
        df.groupby("Year_Month", as_index=False)
        .agg(
            Revenue=("Total_Sales", "sum"),
            Orders=(order_col, "nunique"),
            Customers=("Customer_ID", "nunique"),
            Units=("Quantity", "sum"),
        )
        .sort_values("Year_Month")
        .reset_index(drop=True)
    )
    monthly["AOV"] = (monthly["Revenue"] / monthly["Orders"]).round(2)
    monthly["MoM_Growth_Pct"] = (monthly["Revenue"].pct_change() * 100.0).round(2)
    return monthly
