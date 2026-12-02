"""Page 3: Business Performance, Product Drill-Down & Seasonality."""

import pandas as pd
import plotly.express as px
import streamlit as st

import config
from src.dashboard_ui import (
    init_page,
    render_csv_download,
    render_kpi_cards,
    render_sidebar_filters,
)
from src.kpi_calculations import compute_core_kpis
from src.visualizations import plot_category_performance, plot_product_treemap

raw_df, _, dark_mode = init_page(
    "Business Performance",
    "Category hierarchy, product drill-down, weekday demand patterns, and order-value tiers",
)
filtered_df, dark_mode = render_sidebar_filters(raw_df)

if filtered_df.empty:
    st.warning("No matching data for the active filters.")
    st.stop()

render_kpi_cards(compute_core_kpis(filtered_df))

c1, c2 = st.columns(2)
with c1:
    st.plotly_chart(plot_product_treemap(filtered_df, dark_mode), width="stretch")
with c2:
    st.plotly_chart(plot_category_performance(filtered_df, dark_mode), width="stretch")

# Drill-down by selected Category
st.subheader("Category -> Product Drill-Down")
avail_cats = sorted(filtered_df["Category"].unique().tolist())
drill_cat = st.selectbox("Select Category to Drill Into:", options=["All Categories"] + avail_cats)
drill_df = filtered_df if drill_cat == "All Categories" else filtered_df[filtered_df["Category"] == drill_cat]

prod_summary = (
    drill_df.groupby(["Category", "Product"], as_index=False)
    .agg(
        Orders=("Order_ID", "nunique"),
        Units_Sold=("Quantity", "sum"),
        Total_Revenue=("Total_Sales", "sum"),
        Avg_Order_Value=("Total_Sales", "mean"),
        Avg_Unit_Price=("Unit_Price", "mean"),
    )
    .sort_values("Total_Revenue", ascending=False)
)
prod_summary[["Total_Revenue", "Avg_Order_Value", "Avg_Unit_Price"]] = prod_summary[
    ["Total_Revenue", "Avg_Order_Value", "Avg_Unit_Price"]
].round(2)
st.dataframe(prod_summary, width="stretch", hide_index=True)

c3, c4 = st.columns(2)
with c3:
    dow_order = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    dow_df = (
        drill_df.groupby("Day_of_Week", as_index=False)
        .agg(Revenue=("Total_Sales", "sum"), Orders=("Order_ID", "nunique"))
    )
    dow_df["Day_of_Week"] = pd.Categorical(dow_df["Day_of_Week"], categories=dow_order, ordered=True)
    dow_df = dow_df.sort_values("Day_of_Week")
    fig_dow = px.bar(
        dow_df,
        x="Day_of_Week",
        y="Revenue",
        text="Orders",
        title=f"Day-of-Week Revenue ({drill_cat})",
        color_discrete_sequence=[config.PALETTE["purple"]],
    )
    fig_dow.update_traces(texttemplate="%{text} ord", textposition="outside")
    fig_dow.update_layout(template="plotly_dark" if dark_mode else "plotly_white", height=390)
    st.plotly_chart(fig_dow, width="stretch")

with c4:
    tier_df = (
        drill_df.groupby("Sales_Tier", as_index=False)
        .agg(Orders=("Order_ID", "nunique"), Revenue=("Total_Sales", "sum"))
    )
    fig_tier = px.pie(
        tier_df,
        names="Sales_Tier",
        values="Revenue",
        hole=0.45,
        title=f"Revenue Share by Order Value Tier ({drill_cat})",
        color_discrete_sequence=[
            config.PALETTE["primary"],
            config.PALETTE["teal"],
            config.PALETTE["accent"],
            config.PALETTE["gold"],
        ],
    )
    fig_tier.update_layout(template="plotly_dark" if dark_mode else "plotly_white", height=390)
    st.plotly_chart(fig_tier, width="stretch")

render_csv_download(prod_summary, "product_performance_drilldown.csv", "Export Product Drill-Down (CSV)")
