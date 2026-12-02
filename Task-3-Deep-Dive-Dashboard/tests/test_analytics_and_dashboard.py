"""End-to-end validation suite for data, KPI math, cohort/RFM logic, and Streamlit pages."""

import sys
from pathlib import Path

import pandas as pd
from streamlit.testing.v1 import AppTest

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

import config
from src.cohort_analysis import compute_cohort_tables
from src.customer_segmentation import compute_rfm_table, fit_rfm_kmeans, summarize_segments
from src.data_loader import load_cleaned_dataset, load_raw_dataset
from src.kpi_calculations import compute_core_kpis, compute_monthly_kpis


def test_data_integrity_and_kpis():
    raw = load_raw_dataset()
    clean = load_cleaned_dataset()

    assert len(raw) == 1000
    assert len(clean) == 1000
    assert int(clean.isna().sum().sum()) == 0
    assert clean["Order_ID"].is_unique
    assert clean["Transaction_ID"].is_unique

    # Cross-validate revenue & KPI calculations directly against raw source
    kpis = compute_core_kpis(clean)
    assert round(float(raw["Total_Sales"].sum()), 2) == kpis["total_revenue"]
    assert int(raw["Quantity"].sum()) == kpis["total_units"]
    assert int(raw["Customer_ID"].nunique()) == kpis["unique_customers"] == 947
    assert kpis["repeat_customers"] == 52
    assert kpis["repeat_customer_rate_pct"] == 5.49
    assert kpis["aov"] == round(kpis["total_revenue"] / 1000, 2)

    monthly = compute_monthly_kpis(clean)
    assert round(float(monthly["Revenue"].sum()), 2) == kpis["total_revenue"]
    print("[PASS] Data integrity and KPI cross-validation passed.")


def test_cohort_and_rfm():
    clean = load_cleaned_dataset()
    counts, retention, summary = compute_cohort_tables(clean)
    assert (retention[0] == 100.0).all()
    assert int(summary["Cohort_Customers"].sum()) == 947
    assert round(float(summary["Total_Revenue"].sum()), 2) == round(float(clean["Total_Sales"].sum()), 2)

    rfm = compute_rfm_table(clean)
    assert len(rfm) == 947
    assert round(float(rfm["Monetary"].sum()), 2) == round(float(clean["Total_Sales"].sum()), 2)

    seg_sum = summarize_segments(rfm)
    assert int(seg_sum["Customers"].sum()) == 947
    assert round(float(seg_sum["Revenue_Share_Pct"].sum()), 1) == 100.0

    rfm_k, meta = fit_rfm_kmeans(rfm, n_clusters=4)
    assert rfm_k["KMeans_Cluster"].nunique() == 4
    assert 0.0 < meta["silhouette_score"] < 1.0
    print("[PASS] Cohort and RFM segmentation checks passed.")


def test_empty_dataframe_guards():
    empty = pd.DataFrame(columns=["Order_ID", "Transaction_ID", "Order_Date", "Customer_ID", "Quantity", "Total_Sales", "Category", "City", "Year_Month"])
    kpis = compute_core_kpis(empty)
    assert kpis["total_revenue"] == 0.0
    assert kpis["total_orders"] == 0
    c, r, s = compute_cohort_tables(empty)
    assert c.empty and r.empty and s.empty
    rfm = compute_rfm_table(empty)
    assert rfm.empty
    print("[PASS] Empty DataFrame guards passed.")


def test_streamlit_app_and_pages():
    targets = [PROJECT_ROOT / "app.py"] + sorted((PROJECT_ROOT / "pages").glob("*.py"))
    for page_path in targets:
        at = AppTest.from_file(str(page_path), default_timeout=30)
        at.run()
        assert not at.exception, f"Exception in {page_path.name}: {at.exception}"
        print(f"[PASS] Streamlit rendered cleanly: {page_path.name}")

    # Test interactive sidebar filter + reset behavior on app.py
    at = AppTest.from_file(str(PROJECT_ROOT / "app.py"), default_timeout=30)
    at.run()
    cat_widget = [m for m in at.multiselect if m.label == "Category"][0]
    cat_widget.select("Electronics")
    at.run()
    assert not at.exception, f"Filter exception: {at.exception}"
    at.button[0].click()
    at.run()
    assert not at.exception, f"Reset button exception: {at.exception}"
    print("[PASS] Sidebar filter & reset button interaction passed.")


if __name__ == "__main__":
    test_data_integrity_and_kpis()
    test_cohort_and_rfm()
    test_empty_dataframe_guards()
    test_streamlit_app_and_pages()
    print("\nALL VALIDATION TESTS PASSED!")
