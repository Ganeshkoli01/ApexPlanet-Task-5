"""Reusable Plotly chart builders with Power BI-inspired executive styling."""

from typing import Optional

import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots

import config


def _apply_theme(fig: go.Figure, dark_mode: bool = False, height: int = 420) -> go.Figure:
    template = "plotly_dark" if dark_mode else "plotly_white"
    bg = "#1B1A19" if dark_mode else "#FFFFFF"
    grid = "#323130" if dark_mode else "#EDEBE9"
    font_color = "#F3F2F1" if dark_mode else "#252423"

    fig.update_layout(
        template=template,
        paper_bgcolor=bg,
        plot_bgcolor=bg,
        font=dict(family="Segoe UI, Inter, sans-serif", color=font_color, size=12),
        title_font=dict(size=15, color=font_color),
        height=height,
        margin=dict(l=40, r=25, t=55, b=40),
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
        hoverlabel=dict(bgcolor="#252423" if not dark_mode else "#323130", font_color="#FFFFFF"),
    )
    fig.update_xaxes(showgrid=False, linecolor=grid)
    fig.update_yaxes(gridcolor=grid, linecolor=grid)
    return fig


def plot_monthly_revenue_orders(
    monthly_df: pd.DataFrame, dark_mode: bool = False
) -> go.Figure:
    """Dual-axis bar + line chart of monthly revenue and order volume."""
    fig = make_subplots(specs=[[{"secondary_y": True}]])
    fig.add_trace(
        go.Bar(
            x=monthly_df["Year_Month"],
            y=monthly_df["Revenue"],
            name="Revenue (₹)",
            marker_color=config.PALETTE["primary"],
            hovertemplate="Month: %{x}<br>Revenue: ₹%{y:,.2f}<extra></extra>",
        ),
        secondary_y=False,
    )
    fig.add_trace(
        go.Scatter(
            x=monthly_df["Year_Month"],
            y=monthly_df["Orders"],
            name="Orders",
            mode="lines+markers",
            line=dict(color=config.PALETTE["accent"], width=3),
            marker=dict(size=7),
            hovertemplate="Month: %{x}<br>Orders: %{y}<extra></extra>",
        ),
        secondary_y=True,
    )
    fig.update_layout(title="Monthly Revenue (₹) & Order Volume Trend")
    fig.update_xaxes(title_text="Month")
    fig.update_yaxes(title_text="Gross Revenue (₹)", secondary_y=False)
    fig.update_yaxes(title_text="Order Count", secondary_y=True, showgrid=False)
    return _apply_theme(fig, dark_mode=dark_mode, height=420)


def plot_category_performance(df: pd.DataFrame, dark_mode: bool = False) -> go.Figure:
    """Horizontal bar chart of category revenue with order count labels."""
    cat_df = (
        df.groupby("Category", as_index=False)
        .agg(Revenue=("Total_Sales", "sum"), Orders=("Order_ID", "nunique"))
        .sort_values("Revenue", ascending=True)
    )
    fig = px.bar(
        cat_df,
        x="Revenue",
        y="Category",
        orientation="h",
        color="Category",
        color_discrete_map=config.CATEGORY_COLORS,
        text=cat_df.apply(lambda r: f"₹{r['Revenue']/1e6:.2f}M ({r['Orders']})", axis=1),
        title="Revenue & Order Count by Category",
    )
    fig.update_traces(textposition="outside", hovertemplate="%{y}<br>Revenue: ₹%{x:,.2f}<extra></extra>")
    fig.update_xaxes(title_text="Total Revenue (₹)", range=[0, cat_df["Revenue"].max() * 1.25])
    fig.update_yaxes(title_text="")
    fig.update_layout(showlegend=False)
    return _apply_theme(fig, dark_mode=dark_mode, height=400)


def plot_product_treemap(df: pd.DataFrame, dark_mode: bool = False) -> go.Figure:
    """Hierarchical Category -> Product treemap sized by revenue."""
    prod_df = df.groupby(["Category", "Product"], as_index=False).agg(
        Revenue=("Total_Sales", "sum"),
        Orders=("Order_ID", "nunique"),
        AOV=("Total_Sales", "mean"),
    )
    fig = px.treemap(
        prod_df,
        path=["Category", "Product"],
        values="Revenue",
        color="Category",
        color_discrete_map=config.CATEGORY_COLORS,
        custom_data=["Orders", "AOV"],
        title="Category -> Product Revenue Hierarchy",
    )
    fig.update_traces(
        hovertemplate="<b>%{label}</b><br>Revenue: ₹%{value:,.2f}<br>Orders: %{customdata[0]}<br>AOV: ₹%{customdata[1]:,.2f}<extra></extra>"
    )
    return _apply_theme(fig, dark_mode=dark_mode, height=420)


def plot_city_performance(df: pd.DataFrame, dark_mode: bool = False) -> go.Figure:
    """Grouped comparison of City Revenue colored by City Tier."""
    city_df = (
        df.groupby(["City", "City_Tier"], as_index=False)
        .agg(Revenue=("Total_Sales", "sum"), Orders=("Order_ID", "nunique"), AOV=("Total_Sales", "mean"))
        .sort_values("Revenue", ascending=False)
    )
    fig = px.bar(
        city_df,
        x="City",
        y="Revenue",
        color="City_Tier",
        custom_data=["Orders", "AOV"],
        title="City-Wise Gross Revenue by Market Tier",
        color_discrete_map={
            "Tier-1 Metro": config.PALETTE["primary"],
            "Tier-2": config.PALETTE["teal"],
            "Unknown": config.PALETTE["neutral_mid"],
        },
    )
    fig.update_traces(
        hovertemplate="<b>%{x}</b><br>Revenue: ₹%{y:,.2f}<br>Orders: %{customdata[0]}<br>AOV: ₹%{customdata[1]:,.2f}<extra></extra>"
    )
    fig.update_xaxes(title_text="City")
    fig.update_yaxes(title_text="Gross Revenue (₹)")
    return _apply_theme(fig, dark_mode=dark_mode, height=420)


def plot_demographics(df: pd.DataFrame, dark_mode: bool = False) -> go.Figure:
    """Age Group x Gender grouped revenue bar chart."""
    age_order = ["18-25", "26-35", "36-45", "46-55", "56-65"]
    demo = (
        df.groupby(["Age_Group", "Gender"], as_index=False)
        .agg(Revenue=("Total_Sales", "sum"), Orders=("Order_ID", "nunique"))
    )
    fig = px.bar(
        demo,
        x="Age_Group",
        y="Revenue",
        color="Gender",
        barmode="group",
        category_orders={"Age_Group": age_order},
        color_discrete_map={"Male": config.PALETTE["primary"], "Female": config.PALETTE["accent"]},
        custom_data=["Orders"],
        title="Revenue by Customer Age Group & Gender",
    )
    fig.update_traces(
        hovertemplate="Age: %{x}<br>Revenue: ₹%{y:,.2f}<br>Orders: %{customdata[0]}<extra></extra>"
    )
    fig.update_xaxes(title_text="Age Group")
    fig.update_yaxes(title_text="Revenue (₹)")
    return _apply_theme(fig, dark_mode=dark_mode, height=400)


def plot_aov_trend(monthly_df: pd.DataFrame, dark_mode: bool = False) -> go.Figure:
    """Monthly Average Order Value (AOV) & MoM growth line chart."""
    fig = px.line(
        monthly_df,
        x="Year_Month",
        y="AOV",
        markers=True,
        title="Monthly Average Order Value (AOV) Trajectory",
    )
    fig.update_traces(
        line=dict(color=config.PALETTE["teal"], width=3),
        marker=dict(size=8),
        hovertemplate="Month: %{x}<br>AOV: ₹%{y:,.2f}<extra></extra>",
    )
    fig.update_xaxes(title_text="Month")
    fig.update_yaxes(title_text="Average Order Value (₹)")
    return _apply_theme(fig, dark_mode=dark_mode, height=390)


def plot_cohort_heatmap(
    cohort_retention: pd.DataFrame,
    dark_mode: bool = False,
    zmax: Optional[float] = 10.0,
) -> go.Figure:
    """Interactive Plotly heatmap of monthly customer retention %."""
    z_vals = cohort_retention.astype(float).values
    text_vals = [["" if np.isnan(v) else f"{v:.1f}%" for v in row] for row in z_vals]
    fig = go.Figure(
        data=go.Heatmap(
            z=z_vals,
            x=[f"M+{c}" for c in cohort_retention.columns],
            y=cohort_retention.index.tolist(),
            colorscale="Blues",
            zmin=0,
            zmax=zmax,
            text=text_vals,
            texttemplate="%{text}",
            hovertemplate="Cohort: %{y}<br>Horizon: %{x}<br>Retention: %{z:.2f}%<extra></extra>",
        )
    )
    fig.update_layout(
        title="Customer Cohort Retention Matrix (%) — Post-Acquisition Focus",
        yaxis=dict(autorange="reversed", title="Acquisition Month"),
        xaxis=dict(title="Months Since First Purchase"),
    )
    return _apply_theme(fig, dark_mode=dark_mode, height=500)


def plot_segment_bars(seg_summary: pd.DataFrame, dark_mode: bool = False) -> go.Figure:
    """Compare customer share % vs. revenue share % across RFM segments."""
    melted = seg_summary.melt(
        id_vars=["Segment"],
        value_vars=["Customer_Share_Pct", "Revenue_Share_Pct"],
        var_name="Metric",
        value_name="Share_Pct",
    )
    melted["Metric"] = melted["Metric"].replace(
        {"Customer_Share_Pct": "Customer Share (%)", "Revenue_Share_Pct": "Revenue Share (%)"}
    )
    fig = px.bar(
        melted,
        x="Segment",
        y="Share_Pct",
        color="Metric",
        barmode="group",
        color_discrete_map={
            "Customer Share (%)": config.PALETTE["primary"],
            "Revenue Share (%)": config.PALETTE["teal"],
        },
        title="RFM Segments: Customer Base Share vs. Revenue Contribution (%)",
    )
    fig.update_xaxes(title_text="")
    fig.update_yaxes(title_text="Percentage (%)")
    return _apply_theme(fig, dark_mode=dark_mode, height=430)


def plot_rfm_scatter(rfm_df: pd.DataFrame, dark_mode: bool = False) -> go.Figure:
    """Interactive Recency vs. Monetary scatter colored by RFM segment."""
    fig = px.scatter(
        rfm_df,
        x="Recency",
        y="Monetary",
        color="Segment",
        size="Frequency",
        color_discrete_map=config.SEGMENT_COLORS,
        hover_data=["Customer_ID", "Frequency", "RFM_Score", "Primary_Category", "Primary_City"],
        title="Customer RFM Positioning: Recency (Days) vs. Monetary Value (₹)",
    )
    fig.update_xaxes(title_text="Recency (Days Since Last Order)")
    fig.update_yaxes(title_text="Total Customer Spend (₹)")
    return _apply_theme(fig, dark_mode=dark_mode, height=450)


def plot_city_category_heatmap(df: pd.DataFrame, dark_mode: bool = False) -> go.Figure:
    """City x Category revenue heatmap (₹ Millions)."""
    pivot = (
        df.pivot_table(
            index="City",
            columns="Category",
            values="Total_Sales",
            aggfunc="sum",
            fill_value=0.0,
        )
        / 1e6
    )
    fig = px.imshow(
        pivot.round(2),
        text_auto=".2f",
        color_continuous_scale="Blues",
        aspect="auto",
        title="City x Category Revenue Heatmap (₹ Millions)",
    )
    fig.update_xaxes(title_text="Category")
    fig.update_yaxes(title_text="City")
    return _apply_theme(fig, dark_mode=dark_mode, height=450)
