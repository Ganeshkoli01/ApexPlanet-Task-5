"""
Days 8, 9 & 10: Statistical Validation Engine (SciPy + Statsmodels)
- Day 8: One-Sample & Welch's Two-Sample T-Tests + Cohen's d + Mann-Whitney robustness
- Day 9: Chi-Square Tests of Independence + Expected Frequency Checks + Cramer's V
- Day 10: 95% Confidence Intervals (t-interval, Bootstrap, Wilson proportion CI) + Power Analysis
"""

from pathlib import Path
import numpy as np
import pandas as pd
from scipy import stats
import statsmodels.api as sm
from statsmodels.stats.weightstats import DescrStatsW, CompareMeans
from statsmodels.stats.proportion import proportion_confint
from statsmodels.stats.power import TTestIndPower
import matplotlib.pyplot as plt
import seaborn as sns

BASE_DIR = Path(__file__).resolve().parent.parent
PROCESSED_DIR = BASE_DIR / "data" / "processed"
VIZ_DIR = BASE_DIR / "visualizations"
PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
VIZ_DIR.mkdir(parents=True, exist_ok=True)

sns.set_theme(style="whitegrid")
plt.rcParams.update({"figure.dpi": 150, "savefig.dpi": 300, "axes.titlesize": 12, "axes.titleweight": "bold"})


def cohens_d(g1: pd.Series, g2: pd.Series) -> float:
    """Compute pooled-SD Cohen's d effect size."""
    n1, n2 = len(g1), len(g2)
    s1, s2 = g1.std(ddof=1), g2.std(ddof=1)
    pooled = np.sqrt(((n1 - 1) * s1**2 + (n2 - 1) * s2**2) / (n1 + n2 - 2))
    return float((g1.mean() - g2.mean()) / pooled)


def run_t_tests(df: pd.DataFrame) -> pd.DataFrame:
    """Execute Day 8 T-Tests (H-T1 through H-T6)."""
    specs = [
        ("H-T1", "Repeat vs. One-Time Buyer Order Value", df, "Customer_Type", "Repeat Buyer", "One-Time Buyer"),
        ("H-T2", "Q4-2025 vs. Q3-2025 Order Value", df[df["Year"] == 2025], "Quarter", "Q4-2025", "Q3-2025"),
        ("H-T3", "Weekday vs. Weekend Order Value", df, "Day_Type", "Weekday", "Weekend"),
        ("H-T4", "Electronics vs. Non-Electronics Order Value", df, "Is_Electronics", "Electronics", "Non-Electronics"),
        ("H-T5", "Tier-1 Metro vs. Tier-2 City Order Value", df[df["City_Tier"] != "Unknown"], "City_Tier", "Tier-1 Metro", "Tier-2"),
    ]

    rows = []
    for tid, title, sub_df, col, g1_name, g2_name in specs:
        g1 = sub_df.loc[sub_df[col] == g1_name, "Total_Sales"]
        g2 = sub_df.loc[sub_df[col] == g2_name, "Total_Sales"]

        # SciPy Welch's t-test
        t_stat, p_val = stats.ttest_ind(g1, g2, equal_var=False)
        # Statsmodels verification & 95% CI for difference of means
        cm = CompareMeans(DescrStatsW(g1), DescrStatsW(g2))
        sm_t, sm_p, sm_df = cm.ttest_ind(usevar="unequal")
        ci_low, ci_high = cm.tconfint_diff(alpha=0.05, usevar="unequal")

        # Robustness: Mann-Whitney U
        u_stat, mw_p = stats.mannwhitneyu(g1, g2, alternative="two-sided")
        d_val = cohens_d(g1, g2)

        rows.append({
            "Test_ID": tid,
            "Title": title,
            "Test_Type": "Welch's Two-Sample T-Test",
            "Group_1": g1_name,
            "n1": int(len(g1)),
            "Mean_1": round(float(g1.mean()), 2),
            "SD_1": round(float(g1.std(ddof=1)), 2),
            "Group_2": g2_name,
            "n2": int(len(g2)),
            "Mean_2": round(float(g2.mean()), 2),
            "SD_2": round(float(g2.std(ddof=1)), 2),
            "Mean_Diff": round(float(g1.mean() - g2.mean()), 2),
            "CI_95_Low": round(float(ci_low), 2),
            "CI_95_High": round(float(ci_high), 2),
            "t_statistic": round(float(t_stat), 4),
            "df_welch": round(float(sm_df), 2),
            "p_value": round(float(p_val), 6),
            "Cohens_d": round(d_val, 4),
            "MannWhitney_p": round(float(mw_p), 6),
            "Significant_at_0.05": bool(p_val < 0.05),
            "Conclusion": "Reject H0" if p_val < 0.05 else "Fail to Reject H0",
        })

    # H-T6: One-sample T-Test vs ₹125,000 benchmark
    benchmark = 125000.0
    s = df["Total_Sales"]
    t1_stat, p1_val = stats.ttest_1samp(s, popmean=benchmark)
    ds = DescrStatsW(s)
    sm_t1, sm_p1, sm_df1 = ds.ttest_mean(value=benchmark)
    ci1_low, ci1_high = ds.tconfint_mean(alpha=0.05)

    rows.append({
        "Test_ID": "H-T6",
        "Title": "National AOV vs. ₹125,000 Executive Benchmark",
        "Test_Type": "One-Sample T-Test",
        "Group_1": "All Orders",
        "n1": int(len(s)),
        "Mean_1": round(float(s.mean()), 2),
        "SD_1": round(float(s.std(ddof=1)), 2),
        "Group_2": "Benchmark (125,000)",
        "n2": 0,
        "Mean_2": benchmark,
        "SD_2": 0.0,
        "Mean_Diff": round(float(s.mean() - benchmark), 2),
        "CI_95_Low": round(float(ci1_low - benchmark), 2),
        "CI_95_High": round(float(ci1_high - benchmark), 2),
        "t_statistic": round(float(t1_stat), 4),
        "df_welch": round(float(sm_df1), 2),
        "p_value": round(float(p1_val), 6),
        "Cohens_d": round(float((s.mean() - benchmark) / s.std(ddof=1)), 4),
        "MannWhitney_p": np.nan,
        "Significant_at_0.05": bool(p1_val < 0.05),
        "Conclusion": "Reject H0" if p1_val < 0.05 else "Fail to Reject H0",
    })

    t_df = pd.DataFrame(rows)
    t_df.to_csv(PROCESSED_DIR / "t_test_results.csv", index=False)

    # Visualization: T-Test Mean Differences with 95% CIs (Two-Sample Tests)
    two_sample = t_df[t_df["Test_ID"] != "H-T6"].copy()
    fig, ax = plt.subplots(figsize=(9.5, 4.8))
    y_pos = np.arange(len(two_sample))
    diffs = two_sample["Mean_Diff"] / 1e3
    err_low = (two_sample["Mean_Diff"] - two_sample["CI_95_Low"]) / 1e3
    err_high = (two_sample["CI_95_High"] - two_sample["Mean_Diff"]) / 1e3
    colors = ["#0284c7" if p < 0.05 else "#64748b" for p in two_sample["p_value"]]
    ax.axvline(0, color="#dc2626", linestyle="--", linewidth=1.3, label="Zero Difference (H0)")
    ax.errorbar(diffs, y_pos, xerr=[err_low, err_high], fmt="o", color="#0f172a", ecolor="#475569", elinewidth=2, capsize=5)
    for idx, (_, r) in enumerate(two_sample.iterrows()):
        ax.text(diffs.iloc[idx], idx + 0.18, f"Diff: ₹{diffs.iloc[idx]:.1f}K | p={r['p_value']:.4f}", ha="center", fontsize=8.5, fontweight="bold")
    ax.set_yticks(y_pos)
    ax.set_yticklabels([f"{r['Test_ID']}: {r['Group_1']} vs {r['Group_2']}" for _, r in two_sample.iterrows()])
    ax.set_xlabel("Difference in Mean Order Value (₹ Thousands, with 95% CI)")
    ax.set_title("Day 8 T-Test Results: 95% Confidence Intervals of Group Mean Differences")
    ax.legend(loc="lower right")
    plt.tight_layout()
    plt.savefig(VIZ_DIR / "05_t_test_mean_differences_ci.png")
    plt.close()

    return t_df


def run_chi_square_tests(df: pd.DataFrame) -> pd.DataFrame:
    """Execute Day 9 Chi-Square Tests of Independence (H-C1 through H-C5)."""
    specs = [
        ("H-C1", "Gender vs. Product Category", df, "Gender", "Category"),
        ("H-C2", "City Tier vs. Product Category (Known)", df[df["City_Tier"] != "Unknown"], "City_Tier", "Category"),
        ("H-C3", "Age Group vs. Product Category", df, "Age_Group", "Category"),
        ("H-C4", "Quarter (2025) vs. Sales Tier", df[df["Year"] == 2025], "Quarter", "Sales_Tier"),
        ("H-C5", "Customer Loyalty Type vs. Sales Tier", df, "Customer_Type", "Sales_Tier"),
    ]

    rows = []
    for cid, title, sub_df, col_a, col_b in specs:
        ct = pd.crosstab(sub_df[col_a], sub_df[col_b])
        chi2, p_val, dof, expected = stats.chi2_contingency(ct)
        expected_df = pd.DataFrame(expected, index=ct.index, columns=ct.columns)

        n_total = int(ct.values.sum())
        min_expected = float(expected.min())
        pct_cells_ge_5 = float((expected >= 5).sum() / expected.size * 100)
        min_dim = min(ct.shape[0] - 1, ct.shape[1] - 1)
        cramers_v = float(np.sqrt(chi2 / (n_total * min_dim))) if min_dim > 0 else 0.0

        # Save observed and expected tables for full transparency
        ct.to_csv(PROCESSED_DIR / f"{cid}_observed_table.csv")
        expected_df.round(2).to_csv(PROCESSED_DIR / f"{cid}_expected_table.csv")

        rows.append({
            "Test_ID": cid,
            "Title": title,
            "Var_1": col_a,
            "Var_2": col_b,
            "Sample_Size": n_total,
            "Table_Shape": f"{ct.shape[0]}x{ct.shape[1]}",
            "Chi2_Statistic": round(float(chi2), 4),
            "DOF": int(dof),
            "p_value": round(float(p_val), 6),
            "Cramers_V": round(cramers_v, 4),
            "Min_Expected_Freq": round(min_expected, 2),
            "Pct_Cells_GE_5": round(pct_cells_ge_5, 1),
            "Assumption_Met": bool(min_expected >= 1.0 and pct_cells_ge_5 >= 80.0),
            "Significant_at_0.05": bool(p_val < 0.05),
            "Conclusion": "Reject H0 (Associated)" if p_val < 0.05 else "Fail to Reject H0 (Independent)",
        })

    chi_df = pd.DataFrame(rows)
    chi_df.to_csv(PROCESSED_DIR / "chi_square_results.csv", index=False)

    # Visualization: Chi-Square p-value summary & Gender x Category Heatmap
    fig, axes = plt.subplots(1, 2, figsize=(12, 4.8))

    ct_c1 = pd.crosstab(df["Gender"], df["Category"])
    sns.heatmap(ct_c1, annot=True, fmt="d", cmap="Blues", ax=axes[0], cbar=False)
    axes[0].set_title(f"H-C1: Gender vs. Category (p = {chi_df.loc[0, 'p_value']:.4f})")

    ct_c4 = pd.crosstab(df[df["Year"] == 2025]["Quarter"], df[df["Year"] == 2025]["Sales_Tier"])
    sns.heatmap(ct_c4, annot=True, fmt="d", cmap="YlGnBu", ax=axes[1], cbar=False)
    axes[1].set_title(f"H-C4: Quarter 2025 vs. Sales Tier (p = {chi_df.loc[3, 'p_value']:.4f})")

    plt.tight_layout()
    plt.savefig(VIZ_DIR / "06_chi_square_contingency_heatmaps.png")
    plt.close()

    return chi_df


def bootstrap_mean_ci(series: pd.Series, n_boot: int = 10000, seed: int = 42) -> tuple[float, float]:
    """Compute 95% percentile bootstrap confidence interval for the mean."""
    rng = np.random.default_rng(seed)
    vals = series.to_numpy(dtype=float)
    n = len(vals)
    boot_means = np.empty(n_boot, dtype=float)
    for i in range(n_boot):
        sample = rng.choice(vals, size=n, replace=True)
        boot_means[i] = sample.mean()
    return float(np.percentile(boot_means, 2.5)), float(np.percentile(boot_means, 97.5))


def run_confidence_intervals_and_power(df: pd.DataFrame, t_df: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Execute Day 10 Confidence Intervals and Power Analysis."""
    ci_rows = []

    def add_mean_ci(group_type: str, label: str, s: pd.Series) -> None:
        ds = DescrStatsW(s)
        t_low, t_high = ds.tconfint_mean(alpha=0.05)
        b_low, b_high = bootstrap_mean_ci(s)
        ci_rows.append({
            "Group_Type": group_type,
            "Segment": label,
            "n": int(len(s)),
            "Estimate": round(float(s.mean()), 2),
            "SD": round(float(s.std(ddof=1)), 2),
            "SE": round(float(s.std(ddof=1) / np.sqrt(len(s))), 2),
            "t_CI_95_Low": round(float(t_low), 2),
            "t_CI_95_High": round(float(t_high), 2),
            "Boot_CI_95_Low": round(float(b_low), 2),
            "Boot_CI_95_High": round(float(b_high), 2),
        })

    add_mean_ci("Overall", "National AOV (Total_Sales)", df["Total_Sales"])
    add_mean_ci("Overall", "Average Basket Size (Quantity)", df["Quantity"])
    for cat, g in df.groupby("Category"):
        add_mean_ci("Category", cat, g["Total_Sales"])
    for city, g in df[df["City"] != "Unknown"].groupby("City"):
        add_mean_ci("City", city, g["Total_Sales"])
    for ctype, g in df.groupby("Customer_Type"):
        add_mean_ci("Loyalty_Type", ctype, g["Total_Sales"])

    # Repeat Customer Rate (Wilson 95% proportion CI)
    cust_orders = df.groupby("Customer_ID")["Order_ID"].nunique()
    n_cust = int(len(cust_orders))
    n_repeat = int((cust_orders >= 2).sum())
    prop = n_repeat / n_cust
    w_low, w_high = proportion_confint(n_repeat, n_cust, alpha=0.05, method="wilson")
    ci_rows.append({
        "Group_Type": "Proportion",
        "Segment": "Repeat Customer Rate (%)",
        "n": n_cust,
        "Estimate": round(prop * 100, 2),
        "SD": np.nan,
        "SE": round(float(np.sqrt(prop * (1 - prop) / n_cust) * 100), 2),
        "t_CI_95_Low": round(float(w_low * 100), 2),
        "t_CI_95_High": round(float(w_high * 100), 2),
        "Boot_CI_95_Low": np.nan,
        "Boot_CI_95_High": np.nan,
    })

    ci_df = pd.DataFrame(ci_rows)
    ci_df.to_csv(PROCESSED_DIR / "confidence_intervals.csv", index=False)

    # Power analysis for the 5 two-sample T-tests (achieved power + n needed for 80% power)
    power_tool = TTestIndPower()
    power_rows = []
    for _, r in t_df[t_df["Test_ID"] != "H-T6"].iterrows():
        d_abs = max(abs(float(r["Cohens_d"])), 0.001)
        ratio = r["n2"] / r["n1"]
        achieved_pow = float(power_tool.solve_power(effect_size=d_abs, nobs1=r["n1"], alpha=0.05, ratio=ratio, alternative="two-sided"))
        req_n_per_group = float(power_tool.solve_power(effect_size=d_abs, power=0.80, alpha=0.05, ratio=1.0, alternative="two-sided"))
        req_n_for_medium_d = float(power_tool.solve_power(effect_size=0.30, power=0.80, alpha=0.05, ratio=1.0, alternative="two-sided"))
        power_rows.append({
            "Test_ID": r["Test_ID"],
            "Comparison": r["Title"],
            "n1": int(r["n1"]),
            "n2": int(r["n2"]),
            "Observed_Cohens_d": round(float(r["Cohens_d"]), 4),
            "Achieved_Power": round(achieved_pow, 4),
            "Type_II_Beta": round(1 - achieved_pow, 4),
            "Req_n_Per_Group_80pct_Obs_d": int(np.ceil(req_n_per_group)),
            "Req_n_Per_Group_80pct_d030": int(np.ceil(req_n_for_medium_d)),
        })

    power_df = pd.DataFrame(power_rows)
    power_df.to_csv(PROCESSED_DIR / "power_analysis.csv", index=False)

    # Visualization: City AOV with 95% Confidence Intervals
    city_ci = ci_df[ci_df["Group_Type"] == "City"].sort_values("Estimate", ascending=True)
    fig, ax = plt.subplots(figsize=(9.5, 5))
    y_pos = np.arange(len(city_ci))
    means = city_ci["Estimate"] / 1e3
    err_l = (city_ci["Estimate"] - city_ci["t_CI_95_Low"]) / 1e3
    err_h = (city_ci["t_CI_95_High"] - city_ci["Estimate"]) / 1e3
    nat_aov = df["Total_Sales"].mean() / 1e3
    ax.axvline(nat_aov, color="#dc2626", linestyle="--", linewidth=1.3, label=f"National AOV (₹{nat_aov:.1f}K)")
    ax.errorbar(means, y_pos, xerr=[err_l, err_h], fmt="o", color="#0284c7", ecolor="#64748b", elinewidth=2, capsize=4)
    for idx, (_, r) in enumerate(city_ci.iterrows()):
        ax.text(means.iloc[idx], idx + 0.2, f"₹{means.iloc[idx]:.1f}K [₹{r['t_CI_95_Low']/1e3:.0f}K–₹{r['t_CI_95_High']/1e3:.0f}K]", ha="center", fontsize=8)
    ax.set_yticks(y_pos)
    ax.set_yticklabels(city_ci["Segment"])
    ax.set_xlabel("Average Order Value (₹ Thousands, 95% CI)")
    ax.set_title("Day 10 Confidence Intervals: City AOV Precision Ranges (Overlapping CIs Explain p > 0.05)")
    ax.legend(loc="lower right")
    plt.tight_layout()
    plt.savefig(VIZ_DIR / "07_city_aov_confidence_intervals.png")
    plt.close()

    return ci_df, power_df


def main() -> None:
    df = pd.read_csv(PROCESSED_DIR / "statistical_test_dataset.csv")

    t_df = run_t_tests(df)
    print("=== DAY 8: T-TEST RESULTS ===")
    print(t_df[["Test_ID", "n1", "Mean_1", "n2", "Mean_2", "Mean_Diff", "t_statistic", "p_value", "Cohens_d", "Conclusion"]].to_string(index=False))

    chi_df = run_chi_square_tests(df)
    print("\n=== DAY 9: CHI-SQUARE RESULTS ===")
    print(chi_df[["Test_ID", "Var_1", "Var_2", "Sample_Size", "Chi2_Statistic", "DOF", "p_value", "Cramers_V", "Min_Expected_Freq", "Assumption_Met", "Conclusion"]].to_string(index=False))

    ci_df, power_df = run_confidence_intervals_and_power(df, t_df)
    print("\n=== DAY 10: KEY CONFIDENCE INTERVALS ===")
    print(ci_df[ci_df["Group_Type"].isin(["Overall", "Category", "Loyalty_Type", "Proportion"])].to_string(index=False))
    print("\n=== DAY 10: POWER ANALYSIS ===")
    print(power_df.to_string(index=False))


if __name__ == "__main__":
    main()
