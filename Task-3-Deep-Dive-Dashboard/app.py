"""Main Streamlit entry point for ApexPlanet Task 3 Power BI-style Analytics Suite."""

import streamlit as st

import config
from src.dashboard_ui import (
    init_page,
    render_csv_download,
    render_kpi_cards,
    render_sidebar_filters,
)
from src.kpi_calculations import compute_core_kpis, compute_monthly_kpis
from src.visualizations import (
    plot_category_performance,
    plot_city_performance,
    plot_monthly_revenue_orders,
)

raw_df, _, dark_mode = init_page(
    config.APP_TITLE,
    f"{config.APP_SUBTITLE} • Home & Executive Snapshot",
)
filtered_df, dark_mode = render_sidebar_filters(raw_df)

if filtered_df.empty:
    st.warning("No records match your current filter selection. Click 'Reset All Filters' in the sidebar.")
    st.stop()

kpis = compute_core_kpis(filtered_df)
render_kpi_cards(kpis)

monthly_df = compute_monthly_kpis(filtered_df)

col1, col2 = st.columns([1.45, 1.0])
with col1:
    st.plotly_chart(
        plot_monthly_revenue_orders(monthly_df, dark_mode=dark_mode),
        width="stretch",
    )
with col2:
    st.plotly_chart(
        plot_category_performance(filtered_df, dark_mode=dark_mode),
        width="stretch",
    )

col3, col4 = st.columns([1.25, 1.0])
with col3:
    st.plotly_chart(
        plot_city_performance(filtered_df, dark_mode=dark_mode),
        width="stretch",
    )
with col4:
    st.markdown("### Executive Navigation Guide")
    st.markdown(
        """
        Use the left sidebar to switch across **7 specialized BI views** while keeping your filters synchronized:
        - **1 Executive Overview** — High-level revenue, category, geography & demographic pulse
        - **2 KPI Analysis** — Formal KPI definitions, formulas, monthly AOV & MoM growth
        - **3 Business Performance** — Product treemap, category drill-down & weekday trends
        - **4 Cohort Analysis** — Monthly acquisition cohorts & retention heatmap
        - **5 Customer Segmentation** — RFM scoring, Champions vs. At-Risk win-back targets
        - **6 Deep Dive Insights** — City × Category matrix, Pareto curve & recommendations
        - **7 Data Explorer** — Searchable filtered transactions & one-click CSV export
        """
    )
    render_csv_download(
        filtered_df,
        filename="apexplanet_filtered_sales.csv",
        label="Export Filtered Snapshot (CSV)",
    )
