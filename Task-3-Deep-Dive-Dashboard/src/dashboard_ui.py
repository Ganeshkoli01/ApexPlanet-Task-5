"""Shared Power BI-inspired Streamlit UI components, caching, and global filters."""

from typing import Tuple

import pandas as pd
import streamlit as st

import config
from src.customer_segmentation import compute_rfm_table
from src.data_cleaning import run_cleaning_pipeline
from src.data_loader import load_cleaned_dataset


@st.cache_data(show_spinner="Loading & preparing retail dataset...")
def load_dashboard_data() -> Tuple[pd.DataFrame, pd.DataFrame]:
    """Automated loader: reads cleaned dataset (building it if missing) and joins RFM segments."""
    if not config.CLEANED_DATA_FILE.exists():
        df, _ = run_cleaning_pipeline()
    else:
        df = load_cleaned_dataset()

    df["Order_Date"] = pd.to_datetime(df["Order_Date"])
    rfm_df = compute_rfm_table(df)
    seg_map = rfm_df.set_index("Customer_ID")["Segment"].to_dict()
    df["Customer_Segment"] = df["Customer_ID"].map(seg_map).fillna("Promising / Regular")
    return df, rfm_df


def inject_powerbi_css(dark_mode: bool = False) -> None:
    """Apply clean Power BI-inspired styling with optional dark theme."""
    bg_app = "#111111" if dark_mode else "#F3F2F1"
    bg_card = "#1F1F1F" if dark_mode else "#FFFFFF"
    text_main = "#F3F2F1" if dark_mode else "#252423"
    text_muted = "#C8C6C4" if dark_mode else "#605E5C"
    border_col = "#323130" if dark_mode else "#E1DFDD"
    sidebar_bg = "#1B1A19" if dark_mode else "#FFFFFF"

    st.markdown(
        f"""
        <style>
        .stApp {{
            background-color: {bg_app};
            color: {text_main};
            font-family: 'Segoe UI', 'Inter', sans-serif;
        }}
        section[data-testid="stSidebar"] {{
            background-color: {sidebar_bg};
            border-right: 1px solid {border_col};
        }}
        .pbi-header {{
            background: linear-gradient(90deg, #12239E 0%, #118DFF 100%);
            padding: 1.05rem 1.4rem;
            border-radius: 10px;
            color: #FFFFFF;
            margin-bottom: 1.1rem;
            box-shadow: 0 2px 8px rgba(0, 0, 0, 0.12);
        }}
        .pbi-header h1 {{
            margin: 0;
            font-size: 1.55rem;
            font-weight: 700;
            letter-spacing: -0.01em;
            color: #FFFFFF;
        }}
        .pbi-header p {{
            margin: 0.25rem 0 0 0;
            font-size: 0.9rem;
            opacity: 0.92;
            color: #EAEAEA;
        }}
        .kpi-card {{
            background-color: {bg_card};
            border: 1px solid {border_col};
            border-top: 4px solid #118DFF;
            border-radius: 8px;
            padding: 0.9rem 1rem;
            box-shadow: 0 1px 4px rgba(0, 0, 0, 0.06);
            margin-bottom: 0.6rem;
        }}
        .kpi-card.teal {{ border-top-color: #00B294; }}
        .kpi-card.accent {{ border-top-color: #E66C37; }}
        .kpi-card.purple {{ border-top-color: #744EC2; }}
        .kpi-card.gold {{ border-top-color: #D9B300; }}
        .kpi-label {{
            font-size: 0.78rem;
            font-weight: 600;
            text-transform: uppercase;
            letter-spacing: 0.04em;
            color: {text_muted};
            margin-bottom: 0.3rem;
        }}
        .kpi-value {{
            font-size: 1.45rem;
            font-weight: 700;
            color: {text_main};
            line-height: 1.2;
        }}
        .kpi-sub {{
            font-size: 0.76rem;
            color: {text_muted};
            margin-top: 0.25rem;
        }}
        .section-box {{
            background-color: {bg_card};
            border: 1px solid {border_col};
            border-radius: 8px;
            padding: 1rem 1.2rem;
            margin-bottom: 1rem;
        }}
        </style>
        """,
        unsafe_allow_html=True,
    )


def init_page(page_title: str, subtitle: str) -> Tuple[pd.DataFrame, pd.DataFrame, bool]:
    """Initialize Streamlit page config, CSS theme, data, and header banner."""
    st.set_page_config(
        page_title=f"{page_title} | {config.APP_TITLE}",
        page_icon="📊",
        layout="wide",
        initial_sidebar_state="expanded",
    )

    if "dark_mode" not in st.session_state:
        st.session_state["dark_mode"] = False

    df, rfm_df = load_dashboard_data()
    dark_mode = bool(st.session_state["dark_mode"])
    inject_powerbi_css(dark_mode=dark_mode)

    st.markdown(
        f"""
        <div class="pbi-header">
            <h1>{page_title}</h1>
            <p>{subtitle}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    return df, rfm_df, dark_mode


def _reset_filters(df: pd.DataFrame) -> None:
    st.session_state["flt_dates"] = (
        df["Order_Date"].min().date(),
        df["Order_Date"].max().date(),
    )
    st.session_state["flt_categories"] = sorted(df["Category"].unique().tolist())
    st.session_state["flt_products"] = sorted(df["Product"].unique().tolist())
    st.session_state["flt_cities"] = sorted(df["City"].unique().tolist())
    st.session_state["flt_segments"] = sorted(df["Customer_Segment"].unique().tolist())
    st.session_state["flt_genders"] = sorted(df["Gender"].unique().tolist())


def render_sidebar_filters(df: pd.DataFrame) -> Tuple[pd.DataFrame, bool]:
    """Render global Power BI-style sidebar filters and return filtered DataFrame."""
    min_date = df["Order_Date"].min().date()
    max_date = df["Order_Date"].max().date()

    all_cats = sorted(df["Category"].unique().tolist())
    all_prods = sorted(df["Product"].unique().tolist())
    all_cities = sorted(df["City"].unique().tolist())
    all_segs = sorted(df["Customer_Segment"].unique().tolist())
    all_genders = sorted(df["Gender"].unique().tolist())

    defaults = {
        "flt_dates": (min_date, max_date),
        "flt_categories": all_cats,
        "flt_products": all_prods,
        "flt_cities": all_cities,
        "flt_segments": all_segs,
        "flt_genders": all_genders,
    }
    for key, val in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = val

    with st.sidebar:
        st.markdown("### Power BI Controls")
        st.toggle("Dark Theme", key="dark_mode")
        st.button(
            "Reset All Filters",
            on_click=_reset_filters,
            args=(df,),
            width="stretch",
        )
        st.divider()

        date_range = st.date_input(
            "Order Date Range",
            min_value=min_date,
            max_value=max_date,
            key="flt_dates",
        )
        sel_cats = st.multiselect("Category", options=all_cats, key="flt_categories")
        sel_prods = st.multiselect("Product", options=all_prods, key="flt_products")
        sel_cities = st.multiselect("City", options=all_cities, key="flt_cities")
        sel_segs = st.multiselect("Customer Segment (RFM)", options=all_segs, key="flt_segments")
        sel_genders = st.multiselect("Gender", options=all_genders, key="flt_genders")

    # Handle incomplete date selection safely while user picks a range
    if isinstance(date_range, (list, tuple)) and len(date_range) == 2:
        start_d, end_d = pd.Timestamp(date_range[0]), pd.Timestamp(date_range[1])
    else:
        start_d = pd.Timestamp(date_range[0] if isinstance(date_range, (list, tuple)) else date_range)
        end_d = start_d

    mask = (
        df["Order_Date"].between(start_d, end_d)
        & df["Category"].isin(sel_cats)
        & df["Product"].isin(sel_prods)
        & df["City"].isin(sel_cities)
        & df["Customer_Segment"].isin(sel_segs)
        & df["Gender"].isin(sel_genders)
    )
    filtered = df[mask].copy()

    with st.sidebar:
        st.caption(f"Showing **{len(filtered):,}** of **{len(df):,}** orders")

    return filtered, bool(st.session_state["dark_mode"])


def render_kpi_cards(kpis: dict) -> None:
    """Render 5 Power BI-styled KPI cards across the top of a page."""
    cols = st.columns(5)
    cards = [
        ("Total Revenue", f"₹{kpis['total_revenue']:,.0f}", f"{kpis['total_orders']:,} completed orders", ""),
        ("Avg Order Value (AOV)", f"₹{kpis['aov']:,.0f}", f"{kpis['avg_units_per_order']:.2f} units / order", "teal"),
        ("Unique Customers", f"{kpis['unique_customers']:,}", f"{kpis['repeat_customers']} repeat buyers", "purple"),
        ("Repeat Customer Rate", f"{kpis['repeat_customer_rate_pct']:.2f}%", "Orders >= 2 per Customer_ID", "accent"),
        ("Rev Per Customer (ARPC)", f"₹{kpis['arpc']:,.0f}", f"{kpis['total_units']:,} total units sold", "gold"),
    ]
    for col, (label, val, sub, cls) in zip(cols, cards):
        with col:
            st.markdown(
                f"""
                <div class="kpi-card {cls}">
                    <div class="kpi-label">{label}</div>
                    <div class="kpi-value">{val}</div>
                    <div class="kpi-sub">{sub}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )


def render_csv_download(df: pd.DataFrame, filename: str, label: str = "Download Filtered CSV") -> None:
    """Render a clean CSV download button."""
    csv_bytes = df.to_csv(index=False).encode("utf-8")
    st.download_button(
        label=label,
        data=csv_bytes,
        file_name=filename,
        mime="text/csv",
    )
