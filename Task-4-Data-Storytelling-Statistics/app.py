"""
ApexPlanet Task 4 — Interactive Storytelling & Statistical Validation Viewer
Run locally with: streamlit run app.py
"""

from pathlib import Path
import pandas as pd
import streamlit as st

BASE_DIR = Path(__file__).resolve().parent
PROCESSED_DIR = BASE_DIR / "data" / "processed"
VIZ_DIR = BASE_DIR / "visualizations"

st.set_page_config(page_title="ApexPlanet Task 4 — Statistical Validation", layout="wide")

st.title("ApexPlanet Task 4: Data Storytelling & Statistical Validation")
st.caption("Consolidating Tasks 1–3 (₹139.40M, 1,000 Orders, 947 Customers) with T-Tests, Chi-Square, 95% CIs & A/B Blueprint")

col1, col2, col3, col4, col5 = st.columns(5)
col1.metric("Total Revenue", "₹139.40M")
col2.metric("Average Order Value", "₹139,399", "p = 0.000071 vs ₹125K")
col3.metric("Repeat Customer Rate", "5.49%", "95% CI [4.21%, 7.13%]")
col4.metric("ARPC", "₹147,201")
col5.metric("Avg Basket Size", "5.43 units")

tab1, tab2, tab3, tab4 = st.tabs(["T-Tests (Day 8)", "Chi-Square (Day 9)", "Confidence Intervals & Power (Day 10)", "A/B Blueprint (Day 11)"])

with tab1:
    st.subheader("Welch's & One-Sample T-Test Results")
    st.dataframe(pd.read_csv(PROCESSED_DIR / "t_test_results.csv"), use_container_width=True)
    st.image(str(VIZ_DIR / "05_t_test_mean_differences_ci.png"), use_container_width=True)

with tab2:
    st.subheader("Chi-Square Tests of Independence")
    st.dataframe(pd.read_csv(PROCESSED_DIR / "chi_square_results.csv"), use_container_width=True)
    st.image(str(VIZ_DIR / "06_chi_square_contingency_heatmaps.png"), use_container_width=True)

with tab3:
    st.subheader("95% Confidence Intervals & Statistical Power")
    st.dataframe(pd.read_csv(PROCESSED_DIR / "confidence_intervals.csv"), use_container_width=True)
    st.dataframe(pd.read_csv(PROCESSED_DIR / "power_analysis.csv"), use_container_width=True)
    st.image(str(VIZ_DIR / "07_city_aov_confidence_intervals.png"), use_container_width=True)

with tab4:
    st.subheader("A/B Testing Sample-Size Plan & Clearly Labeled Simulated Demo")
    st.info("Note: Historical ledger contains no real A/B experiment. Baseline 5.49% requires 451 customers/arm for +5 pp MDE at 80% power.")
    st.dataframe(pd.read_csv(PROCESSED_DIR / "day11_ab_test_summary.csv"), use_container_width=True)
    st.image(str(VIZ_DIR / "08_simulated_ab_test_demo.png"), use_container_width=True)
