"""Page 7: Interactive Data Explorer & Automated Export Center."""

from io import BytesIO

import pandas as pd
import streamlit as st

from src.dashboard_ui import (
    init_page,
    render_csv_download,
    render_kpi_cards,
    render_sidebar_filters,
)
from src.kpi_calculations import compute_core_kpis

raw_df, _, _ = init_page(
    "Data Explorer & Exports",
    "Search, inspect, and export filtered transaction records in CSV or Excel format",
)
filtered_df, _ = render_sidebar_filters(raw_df)

if filtered_df.empty:
    st.warning("No matching data for the active filters.")
    st.stop()

render_kpi_cards(compute_core_kpis(filtered_df))

col_s1, col_s2 = st.columns([1.2, 1.8])
with col_s1:
    search_query = st.text_input(
        "Search by Order_ID, Customer_ID, Product, or City",
        placeholder="e.g., ORD100050 or CUST5529 or Bengaluru",
    )
with col_s2:
    default_cols = [
        "Transaction_ID",
        "Order_ID",
        "Order_Date",
        "Customer_ID",
        "Age",
        "Gender",
        "City",
        "Product",
        "Category",
        "Quantity",
        "Unit_Price",
        "Total_Sales",
        "Customer_Segment",
    ]
    selected_cols = st.multiselect(
        "Columns to Display",
        options=filtered_df.columns.tolist(),
        default=[c for c in default_cols if c in filtered_df.columns],
    )

view_df = filtered_df.copy()
if search_query.strip():
    q = search_query.strip().lower()
    search_mask = (
        view_df["Order_ID"].astype(str).str.lower().str.contains(q, na=False)
        | view_df["Customer_ID"].astype(str).str.lower().str.contains(q, na=False)
        | view_df["Product"].astype(str).str.lower().str.contains(q, na=False)
        | view_df["City"].astype(str).str.lower().str.contains(q, na=False)
    )
    view_df = view_df[search_mask]

st.caption(f"Displaying **{len(view_df):,}** matching transactions")
display_cols = selected_cols if selected_cols else view_df.columns.tolist()
st.dataframe(view_df[display_cols], width="stretch", height=460, hide_index=True)

col_e1, col_e2 = st.columns(2)
with col_e1:
    render_csv_download(
        view_df[display_cols],
        "apexplanet_data_explorer_export.csv",
        "Download Filtered Table (CSV)",
    )
with col_e2:
    excel_buf = BytesIO()
    with pd.ExcelWriter(excel_buf, engine="openpyxl") as writer:
        view_df[display_cols].to_excel(writer, sheet_name="Filtered_Sales", index=False)
    st.download_button(
        label="Download Filtered Table (Excel .xlsx)",
        data=excel_buf.getvalue(),
        file_name="apexplanet_data_explorer_export.xlsx",
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
    )
