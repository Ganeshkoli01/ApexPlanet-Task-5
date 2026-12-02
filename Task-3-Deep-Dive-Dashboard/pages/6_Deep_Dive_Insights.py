"""Page 6: Deep-Dive Insights, Pareto Analysis & Strategic Recommendations."""

import numpy as np
import plotly.graph_objects as go
import streamlit as st

import config
from src.customer_segmentation import compute_rfm_table
from src.dashboard_ui import (
    init_page,
    render_csv_download,
    render_kpi_cards,
    render_sidebar_filters,
)
from src.kpi_calculations import compute_core_kpis
from src.visualizations import plot_city_category_heatmap

raw_df, _, dark_mode = init_page(
    "Deep-Dive Business Insights",
    "City x Category revenue matrix, Pareto concentration curve, and actionable growth levers",
)
filtered_df, dark_mode = render_sidebar_filters(raw_df)

if filtered_df.empty:
    st.warning("No matching data for the active filters.")
    st.stop()

render_kpi_cards(compute_core_kpis(filtered_df))

rfm_df = compute_rfm_table(filtered_df).sort_values("Monetary", ascending=False).reset_index(drop=True)
rfm_df["Cum_Customer_Pct"] = (np.arange(1, len(rfm_df) + 1) / len(rfm_df)) * 100.0
total_m = float(rfm_df["Monetary"].sum())
rfm_df["Cum_Revenue_Pct"] = (rfm_df["Monetary"].cumsum() / total_m) * 100.0 if total_m > 0 else 0.0

top_20_mask = rfm_df["Cum_Customer_Pct"] <= 20.0
top_20_share = (
    float(rfm_df.loc[top_20_mask, "Monetary"].sum() / total_m * 100.0)
    if total_m > 0 and top_20_mask.any()
    else 0.0
)

c1, c2 = st.columns(2)
with c1:
    st.plotly_chart(plot_city_category_heatmap(filtered_df, dark_mode), width="stretch")

with c2:
    fig_pareto = go.Figure()
    fig_pareto.add_trace(
        go.Scatter(
            x=rfm_df["Cum_Customer_Pct"],
            y=rfm_df["Cum_Revenue_Pct"],
            name="Actual Cumulative Revenue",
            mode="lines",
            line=dict(color=config.PALETTE["primary"], width=3),
            hovertemplate="Top %{x:.1f}% Customers -> %{y:.1f}% Revenue<extra></extra>",
        )
    )
    fig_pareto.add_trace(
        go.Scatter(
            x=[0, 100],
            y=[0, 100],
            name="Equality Line",
            mode="lines",
            line=dict(color=config.PALETTE["neutral_mid"], dash="dash"),
        )
    )
    fig_pareto.update_layout(
        title=f"Pareto Curve (Top 20% Customers = {top_20_share:.1f}% of Revenue)",
        template="plotly_dark" if dark_mode else "plotly_white",
        height=450,
        xaxis_title="Cumulative % of Customers",
        yaxis_title="Cumulative % of Revenue",
    )
    st.plotly_chart(fig_pareto, width="stretch")

st.subheader("Key Executive Findings & Recommendations")
col_r1, col_r2 = st.columns(2)
with col_r1:
    st.success(
        "**1. Retention Is the #1 Growth Multiplier:** Only ~5.49% of customers buy more than once. "
        "Targeting the **Big-Ticket Recent** cohort (₹252.8K avg spend, ~69 days recency) with a 30-day "
        "cross-category offer provides the fastest repeat-revenue lift."
    )
    st.info(
        "**2. Win Back At-Risk High Spenders:** `At-Risk / Dormant` customers account for **32.20%** of "
        "historical revenue (₹44.89M). Re-engaging 10% of them recovers ~₹4.5M."
    )
with col_r2:
    st.warning(
        "**3. Expand SKU Depth Beyond Electronics:** `Electronics` leads (36.43% of revenue) because it "
        "has 2 SKUs (`Laptop`, `Mobile`), while `Fashion` (`Shoes`) and `Furniture` (`Chair`) rely on single SKUs."
    )
    st.info(
        "**4. Replicate Tier-2 Patna Playbook in Gaya & Pune:** `Patna` leads all cities (₹19.29M), while "
        "`Gaya` (₹14.38M) and high-AOV `Pune` (₹146.6K AOV, 99 orders) show clear expansion headroom."
    )

render_csv_download(
    rfm_df[["Customer_ID", "Monetary", "Frequency", "Recency", "Segment", "Cum_Customer_Pct", "Cum_Revenue_Pct"]],
    "pareto_customer_concentration.csv",
    "Export Pareto Customer Table (CSV)",
)
