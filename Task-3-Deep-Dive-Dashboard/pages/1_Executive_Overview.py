"""Page 1: Executive Overview."""

import streamlit as st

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
    plot_demographics,
    plot_monthly_revenue_orders,
)

raw_df, _, dark_mode = init_page(
    "Executive Overview",
    "Top-line revenue, order momentum, category mix, geography, and customer demographics",
)
filtered_df, dark_mode = render_sidebar_filters(raw_df)

if filtered_df.empty:
    st.warning("No matching data for the active filters. Reset filters in the sidebar.")
    st.stop()

kpis = compute_core_kpis(filtered_df)
render_kpi_cards(kpis)

monthly_df = compute_monthly_kpis(filtered_df)

c1, c2 = st.columns([1.35, 1.0])
with c1:
    st.plotly_chart(plot_monthly_revenue_orders(monthly_df, dark_mode), width="stretch")
with c2:
    st.plotly_chart(plot_category_performance(filtered_df, dark_mode), width="stretch")

c3, c4 = st.columns(2)
with c3:
    st.plotly_chart(plot_city_performance(filtered_df, dark_mode), width="stretch")
with c4:
    st.plotly_chart(plot_demographics(filtered_df, dark_mode), width="stretch")

st.divider()
render_csv_download(filtered_df, "executive_overview_filtered.csv", "Download Filtered Overview CSV")
