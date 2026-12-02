"""
Day 11: A/B Testing Methodology & Clearly Labeled Simulation Demonstration
NOTE: The historical ApexPlanet dataset contains NO real experimental treatment/control
assignment. Therefore, this script explicitly states that limitation and provides a
clearly labeled, reproducible simulation demonstrating how to statistically evaluate the
proposed 30-day second-order trigger campaign for Big-Ticket Recent / first-time buyers.
"""

from pathlib import Path
import numpy as np
import pandas as pd
from statsmodels.stats.proportion import proportions_ztest, proportion_confint
from statsmodels.stats.power import NormalIndPower
from statsmodels.stats.proportion import proportion_effectsize
import matplotlib.pyplot as plt
import seaborn as sns

BASE_DIR = Path(__file__).resolve().parent.parent
PROCESSED_DIR = BASE_DIR / "data" / "processed"
VIZ_DIR = BASE_DIR / "visualizations"
PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
VIZ_DIR.mkdir(parents=True, exist_ok=True)

sns.set_theme(style="whitegrid")


def main() -> None:
    # Baseline from actual observed data: 52 / 947 = 5.49% repeat customer rate
    baseline_rate = 52 / 947  # ~0.05491

    # Power / Sample Size Planning for a Future Live Experiment
    # Suppose we test a 30-day second-order incentive targeting a +5.0 percentage point lift (5.49% -> 10.49%)
    target_rate = baseline_rate + 0.05
    h_effect = proportion_effectsize(target_rate, baseline_rate)
    power_calc = NormalIndPower()
    req_n_per_arm = int(np.ceil(power_calc.solve_power(effect_size=h_effect, power=0.80, alpha=0.05, ratio=1.0)))

    print("=== A/B TEST SAMPLE SIZE PLANNING (USING REAL BASELINE 5.49%) ===")
    print(f"Observed Baseline Repeat Rate: {baseline_rate*100:.2f}% (52 / 947)")
    print(f"Target Treatment Repeat Rate (+5 pp MDE): {target_rate*100:.2f}%")
    print(f"Cohen's h Effect Size: {h_effect:.4f}")
    print(f"Required Sample Size per Arm (80% power, alpha=0.05): {req_n_per_arm} customers ({req_n_per_arm*2} total)")

    # Clearly Labeled Simulated Experiment Demonstration (n=500 per arm, seed=42)
    rng = np.random.default_rng(42)
    n_arm = 500
    control_outcomes = rng.binomial(1, baseline_rate, size=n_arm)
    treatment_outcomes = rng.binomial(1, 0.115, size=n_arm)  # Simulated 11.5% rate under 30-day voucher trigger

    sim_df = pd.DataFrame({
        "Simulated_Customer_ID": [f"SIM_{i+1:04d}" for i in range(n_arm * 2)],
        "Group": ["Control (No Trigger)"] * n_arm + ["Treatment (30-Day Voucher)"] * n_arm,
        "Converted_Repeat_Order": np.concatenate([control_outcomes, treatment_outcomes]),
        "Is_Simulated_Data": True,
    })
    sim_df.to_csv(PROCESSED_DIR / "day11_simulated_ab_test.csv", index=False)

    conv_c = int(control_outcomes.sum())
    conv_t = int(treatment_outcomes.sum())
    rate_c = conv_c / n_arm
    rate_t = conv_t / n_arm

    z_stat, p_val = proportions_ztest([conv_t, conv_c], [n_arm, n_arm])
    ci_c = proportion_confint(conv_c, n_arm, alpha=0.05, method="wilson")
    ci_t = proportion_confint(conv_t, n_arm, alpha=0.05, method="wilson")

    # 95% Wald CI for difference in proportions (p_t - p_c)
    diff = rate_t - rate_c
    se_diff = np.sqrt(rate_t * (1 - rate_t) / n_arm + rate_c * (1 - rate_c) / n_arm)
    diff_ci_low = diff - 1.96 * se_diff
    diff_ci_high = diff + 1.96 * se_diff

    results = pd.DataFrame([{
        "Label": "SIMULATED DEMONSTRATION (Not Historical Data)",
        "Control_n": n_arm,
        "Control_Conversions": conv_c,
        "Control_Rate_Pct": round(rate_c * 100, 2),
        "Control_95CI": f"[{ci_c[0]*100:.2f}%, {ci_c[1]*100:.2f}%]",
        "Treatment_n": n_arm,
        "Treatment_Conversions": conv_t,
        "Treatment_Rate_Pct": round(rate_t * 100, 2),
        "Treatment_95CI": f"[{ci_t[0]*100:.2f}%, {ci_t[1]*100:.2f}%]",
        "Lift_Pct_Points": round(diff * 100, 2),
        "Lift_95CI_PP": f"[{diff_ci_low*100:.2f} pp, {diff_ci_high*100:.2f} pp]",
        "Z_Statistic": round(float(z_stat), 4),
        "p_value": round(float(p_val), 6),
        "Significant_at_0.05": bool(p_val < 0.05),
    }])
    results.to_csv(PROCESSED_DIR / "day11_ab_test_summary.csv", index=False)

    print("\n=== SIMULATED A/B TEST RESULTS (CLEARLY LABELED SIMULATION) ===")
    print(results.to_string(index=False))

    # Plot simulated A/B comparison with 95% Wilson CIs
    fig, ax = plt.subplots(figsize=(7.5, 4.5))
    groups = ["Control\n(No Trigger)", "Treatment\n(30-Day Voucher)"]
    rates = [rate_c * 100, rate_t * 100]
    err_low = [rates[0] - ci_c[0] * 100, rates[1] - ci_t[0] * 100]
    err_high = [ci_c[1] * 100 - rates[0], ci_t[1] * 100 - rates[1]]
    bars = ax.bar(groups, rates, yerr=[err_low, err_high], capsize=6, color=["#64748b", "#0284c7"], width=0.5)
    for bar, r, conv in zip(bars, rates, [conv_c, conv_t]):
        ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 1.4,
                f"{r:.2f}%\n({conv}/{n_arm})", ha="center", fontweight="bold", fontsize=9.5)
    ax.set_ylim(0, 18)
    ax.set_ylabel("Repeat Purchase Conversion Rate (%)")
    ax.set_title(f"[SIMULATED DEMO] 30-Day Trigger A/B Test (z = {z_stat:.2f}, p = {p_val:.4f})")
    plt.tight_layout()
    plt.savefig(VIZ_DIR / "08_simulated_ab_test_demo.png")
    plt.close()


if __name__ == "__main__":
    main()
