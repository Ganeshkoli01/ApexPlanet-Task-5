"""RFM Customer Segmentation and K-Means clustering utilities."""

from typing import Dict, Tuple

import numpy as np
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
from sklearn.preprocessing import StandardScaler


def _score_quantiles(series: pd.Series, ascending: bool = True, bins: int = 5) -> pd.Series:
    """Assign 1..bins scores safely even on small or tied distributions."""
    n = len(series)
    if n == 0:
        return pd.Series(dtype=int)
    if n < bins:
        ranks = series.rank(method="average", ascending=ascending)
        scaled = np.ceil(ranks / n * bins).clip(1, bins)
        return scaled.astype(int)

    labels = list(range(1, bins + 1)) if ascending else list(range(bins, 0, -1))
    ranked = series.rank(method="first")
    return pd.qcut(ranked, q=bins, labels=labels).astype(int)


def _assign_segment(row: pd.Series) -> str:
    freq = row["Frequency"]
    r = row["R_Score"]
    m = row["M_Score"]

    if freq >= 2 and m >= 4 and r >= 3:
        return "High-Value Champions"
    if freq >= 2:
        return "Loyal / Repeat Buyers"
    if r >= 4 and m >= 4:
        return "Big-Ticket Recent"
    if r >= 3 and m >= 2:
        return "Promising / Regular"
    if r <= 2 and m >= 3:
        return "At-Risk / Dormant"
    return "Low-Spend Inactive"


def compute_rfm_table(df: pd.DataFrame) -> pd.DataFrame:
    """Compute customer-level Recency, Frequency, Monetary metrics and segments."""
    if df.empty:
        return pd.DataFrame(
            columns=[
                "Customer_ID",
                "Recency",
                "Frequency",
                "Monetary",
                "Avg_Order_Value",
                "Primary_Category",
                "Primary_City",
                "R_Score",
                "F_Score",
                "M_Score",
                "RFM_Score",
                "RFM_Total",
                "Segment",
            ]
        )

    work = df.copy()
    work["Order_Date"] = pd.to_datetime(work["Order_Date"])
    snapshot_date = work["Order_Date"].max() + pd.Timedelta(days=1)
    order_col = "Order_ID" if "Order_ID" in work.columns else "Transaction_ID"

    rfm = (
        work.groupby("Customer_ID", as_index=False)
        .agg(
            Last_Order_Date=("Order_Date", "max"),
            First_Order_Date=("Order_Date", "min"),
            Frequency=(order_col, "nunique"),
            Monetary=("Total_Sales", "sum"),
            Total_Units=("Quantity", "sum"),
            Primary_Category=("Category", lambda x: x.mode().iloc[0]),
            Primary_City=("City", lambda x: x.mode().iloc[0]),
        )
    )
    rfm["Recency"] = (snapshot_date - rfm["Last_Order_Date"]).dt.days.astype(int)
    rfm["Monetary"] = rfm["Monetary"].round(2)
    rfm["Avg_Order_Value"] = (rfm["Monetary"] / rfm["Frequency"]).round(2)

    rfm["R_Score"] = _score_quantiles(rfm["Recency"], ascending=False, bins=5)
    rfm["F_Score"] = rfm["Frequency"].map(lambda f: 1 if f <= 1 else (4 if f == 2 else 5)).astype(int)
    rfm["M_Score"] = _score_quantiles(rfm["Monetary"], ascending=True, bins=5)

    rfm["RFM_Score"] = (
        rfm["R_Score"].astype(str)
        + rfm["F_Score"].astype(str)
        + rfm["M_Score"].astype(str)
    )
    rfm["RFM_Total"] = rfm["R_Score"] + rfm["F_Score"] + rfm["M_Score"]
    rfm["Segment"] = rfm.apply(_assign_segment, axis=1)

    return rfm.sort_values(["Monetary", "Frequency"], ascending=False).reset_index(drop=True)


def summarize_segments(rfm_df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate customer count, revenue share, and average RFM per segment."""
    if rfm_df.empty:
        return pd.DataFrame()

    total_rev = float(rfm_df["Monetary"].sum())
    total_cust = len(rfm_df)

    seg = (
        rfm_df.groupby("Segment", as_index=False)
        .agg(
            Customers=("Customer_ID", "count"),
            Total_Revenue=("Monetary", "sum"),
            Avg_Recency=("Recency", "mean"),
            Avg_Frequency=("Frequency", "mean"),
            Avg_Monetary=("Monetary", "mean"),
            Total_Orders=("Frequency", "sum"),
        )
        .sort_values("Total_Revenue", ascending=False)
        .reset_index(drop=True)
    )
    seg["Customer_Share_Pct"] = (seg["Customers"] / total_cust * 100.0).round(2)
    seg["Revenue_Share_Pct"] = (
        (seg["Total_Revenue"] / total_rev * 100.0).round(2) if total_rev > 0 else 0.0
    )
    seg["Avg_Recency"] = seg["Avg_Recency"].round(1)
    seg["Avg_Frequency"] = seg["Avg_Frequency"].round(2)
    seg["Avg_Monetary"] = seg["Avg_Monetary"].round(2)
    return seg


def fit_rfm_kmeans(
    rfm_df: pd.DataFrame, n_clusters: int = 4, random_state: int = 42
) -> Tuple[pd.DataFrame, Dict[str, float]]:
    """Apply K-Means clustering on standardized RFM features and return silhouette score."""
    if len(rfm_df) < n_clusters + 2:
        out = rfm_df.copy()
        out["KMeans_Cluster"] = 0
        return out, {"silhouette_score": 0.0, "inertia": 0.0}

    features = rfm_df[["Recency", "Frequency", "Monetary"]].copy()
    features["Monetary_Log"] = np.log1p(features["Monetary"])
    X = StandardScaler().fit_transform(features[["Recency", "Frequency", "Monetary_Log"]])

    model = KMeans(n_clusters=n_clusters, random_state=random_state, n_init=10)
    labels = model.fit_predict(X)
    sil = float(silhouette_score(X, labels))

    out = rfm_df.copy()
    out["KMeans_Cluster"] = labels
    return out, {"silhouette_score": round(sil, 4), "inertia": round(float(model.inertia_), 2)}
