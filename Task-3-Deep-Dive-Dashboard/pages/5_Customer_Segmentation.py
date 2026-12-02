"""Page 5: RFM Customer Segmentation & K-Means Profiles."""

import streamlit as st

from src.customer_segmentation import (
    compute_rfm_table,
    fit_rfm_kmeans,
    summarize_segments,
)
from src.dashboard_ui import (
    init_page,
    render_csv_download,
    render_kpi_cards,
    render_sidebar_filters,
)
from src.kpi_calculations import compute_core_kpis
from src.visualizations import plot_rfm_scatter, plot_segment_bars

raw_df, _, dark_mode = init_page(
    "Customer Segmentation (RFM)",
    "Recency, Frequency, Monetary scoring, segment economics, and K-Means clustering",
)
filtered_df, dark_mode = render_sidebar_filters(raw_df)

if filtered_df.empty:
    st.warning("No matching data for the active filters.")
    st.stop()

render_kpi_cards(compute_core_kpis(filtered_df))

rfm_df = compute_rfm_table(filtered_df)
rfm_clustered, km_meta = fit_rfm_kmeans(rfm_df, n_clusters=4)
seg_summary = summarize_segments(rfm_clustered)

c1, c2 = st.columns([1.2, 1.0])
with c1:
    st.plotly_chart(plot_segment_bars(seg_summary, dark_mode), width="stretch")
with c2:
    st.subheader("Segment Economics Summary")
    st.dataframe(seg_summary, width="stretch", hide_index=True)
    st.caption(
        f"4-Cluster K-Means Silhouette Score on filtered RFM data: **{km_meta['silhouette_score']}**"
    )

st.plotly_chart(plot_rfm_scatter(rfm_clustered, dark_mode), width="stretch")

st.subheader("Top Customers in Selected View")
top_n = st.slider("Number of Top Customers to Display", 10, 100, 20, 5)
st.dataframe(rfm_clustered.head(top_n), width="stretch", hide_index=True)

render_csv_download(rfm_clustered, "customer_rfm_segments_filtered.csv", "Export RFM Customer Table (CSV)")
