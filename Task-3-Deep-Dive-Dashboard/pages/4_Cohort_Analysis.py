"""Page 4: Customer Cohort & Retention Analysis."""

import plotly.express as px
import streamlit as st

import config
from src.cohort_analysis import compute_cohort_tables
from src.dashboard_ui import (
    init_page,
    render_csv_download,
    render_kpi_cards,
    render_sidebar_filters,
)
from src.kpi_calculations import compute_core_kpis
from src.visualizations import plot_cohort_heatmap

raw_df, _, dark_mode = init_page(
    "Cohort & Retention Analysis",
    "Monthly customer acquisition cohorts, retention heatmap, and cohort-level gross LTV",
)
filtered_df, dark_mode = render_sidebar_filters(raw_df)

if filtered_df.empty:
    st.warning("No matching data for the active filters.")
    st.stop()

render_kpi_cards(compute_core_kpis(filtered_df))

cohort_counts, cohort_retention, cohort_summary = compute_cohort_tables(filtered_df)

scale_max = st.slider(
    "Heatmap Color Ceiling (% Retention for Post-Month-0 Contrast)",
    min_value=5,
    max_value=100,
    value=10,
    step=5,
)

st.plotly_chart(
    plot_cohort_heatmap(cohort_retention, dark_mode=dark_mode, zmax=float(scale_max)),
    width="stretch",
)

c1, c2 = st.columns([1.15, 1.0])
with c1:
    fig_ltv = px.bar(
        cohort_summary,
        x="Cohort_Month",
        y="Avg_LTV_Gross",
        text="Cohort_Customers",
        title="Average Cumulative Gross Revenue per Customer by Acquisition Cohort",
        color_discrete_sequence=[config.PALETTE["teal"]],
    )
    fig_ltv.update_traces(texttemplate="%{text} cust", textposition="outside")
    fig_ltv.update_layout(
        template="plotly_dark" if dark_mode else "plotly_white",
        height=400,
        xaxis_title="Acquisition Cohort Month",
        yaxis_title="Avg Gross LTV (₹)",
    )
    st.plotly_chart(fig_ltv, width="stretch")

with c2:
    st.subheader("Cohort Acquisition & LTV Summary")
    st.dataframe(cohort_summary, width="stretch", hide_index=True)

st.info(
    "**Cohort Insight:** Post-Month-0 retention stays between **0% and 4.49%** across cohorts, confirming "
    "that the business operates largely on one-time acquisition. The March 2025 cohort's **4.49%** rebound in "
    "Month 9 (December 2025) highlights strong seasonal reactivation potential."
)

col_a, col_b = st.columns(2)
with col_a:
    render_csv_download(cohort_retention.reset_index(), "cohort_retention_matrix.csv", "Download Retention Matrix (CSV)")
with col_b:
    render_csv_download(cohort_summary, "cohort_summary.csv", "Download Cohort Summary (CSV)")
