"""Page 2: Core Business KPI Analysis & Monthly Trajectories."""

import plotly.express as px
import streamlit as st

import config
from src.dashboard_ui import (
    init_page,
    render_csv_download,
    render_kpi_cards,
    render_sidebar_filters,
)
from src.kpi_calculations import (
    build_kpi_summary_table,
    compute_core_kpis,
    compute_monthly_kpis,
)
from src.visualizations import plot_aov_trend

raw_df, _, dark_mode = init_page(
    "Core Business KPIs",
    "Dataset-supported KPI formulas, dynamic values, and month-over-month performance",
)
filtered_df, dark_mode = render_sidebar_filters(raw_df)

if filtered_df.empty:
    st.warning("No matching data for the active filters.")
    st.stop()

kpis = compute_core_kpis(filtered_df)
render_kpi_cards(kpis)

kpi_table = build_kpi_summary_table(filtered_df)
monthly_df = compute_monthly_kpis(filtered_df)

st.subheader("KPI Definitions & Live Calculations")
st.dataframe(kpi_table, width="stretch", hide_index=True)

c1, c2 = st.columns(2)
with c1:
    st.plotly_chart(plot_aov_trend(monthly_df, dark_mode), width="stretch")
with c2:
    mom_df = monthly_df.dropna(subset=["MoM_Growth_Pct"]).copy()
    mom_df["Direction"] = mom_df["MoM_Growth_Pct"].apply(lambda x: "Positive" if x >= 0 else "Negative")
    fig_mom = px.bar(
        mom_df,
        x="Year_Month",
        y="MoM_Growth_Pct",
        color="Direction",
        color_discrete_map={"Positive": config.PALETTE["teal"], "Negative": config.PALETTE["danger"]},
        title="Month-over-Month (MoM) Revenue Growth (%)",
    )
    fig_mom.update_layout(
        template="plotly_dark" if dark_mode else "plotly_white",
        height=390,
        xaxis_title="Month",
        yaxis_title="MoM Growth (%)",
    )
    st.plotly_chart(fig_mom, width="stretch")

with st.expander("Excluded Metrics & Data Governance Notes"):
    st.info(
        "**Conversion Rate** and **Gross Profit Margin** are intentionally omitted because the source "
        "`Sales_Dataset` does not contain web session/traffic logs or unit cost (`COGS`) / discount fields."
    )

col_dl1, col_dl2 = st.columns(2)
with col_dl1:
    render_csv_download(kpi_table, "kpi_summary_live.csv", "Export KPI Definitions & Values (CSV)")
with col_dl2:
    render_csv_download(monthly_df, "monthly_kpi_trend.csv", "Export Monthly KPI Trend (CSV)")
