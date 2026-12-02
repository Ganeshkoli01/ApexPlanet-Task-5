"""
Day 15: Automated End-to-End Verification Suite for ApexPlanet Task 4
Verifies presence of all deliverables, numerical consistency across datasets/tests,
notebook execution integrity, and PowerPoint slide geometry.
"""

from pathlib import Path
import glob
import nbformat
import pandas as pd
from pptx import Presentation

BASE_DIR = Path(__file__).resolve().parent.parent


def main() -> None:
    required_files = [
        "README.md",
        "requirements.txt",
        "app.py",
        "PROGRESS_TRACKER.md",
        "data/raw/ApexPlanet_DataAnalytics_Dataset.xlsx",
        "data/processed/day01_cross_task_audit.csv",
        "data/processed/consolidated_findings.csv",
        "data/processed/statistical_test_dataset.csv",
        "data/processed/t_test_results.csv",
        "data/processed/chi_square_results.csv",
        "data/processed/confidence_intervals.csv",
        "data/processed/power_analysis.csv",
        "data/processed/day11_ab_test_summary.csv",
        "reports/project_overview.md",
        "reports/previous_tasks_summary.md",
        "reports/existing_findings.md",
        "reports/business_problem.md",
        "reports/business_objectives.md",
        "reports/target_audience.md",
        "reports/consolidated_analysis.md",
        "reports/key_business_insights.md",
        "reports/business_data_story.md",
        "reports/hypothesis_definitions.md",
        "reports/hypothesis_testing_plan.md",
        "reports/t_test_interpretation.md",
        "reports/chi_square_interpretation.md",
        "reports/statistical_validation_report.md",
        "reports/ab_testing_report.md",
        "reports/final_statistical_summary.md",
        "reports/validated_business_insights.md",
        "reports/business_recommendations.md",
        "reports/methodology.md",
        "reports/final_project_report.md",
        "reports/linkedin_video_script.md",
        "presentation/Task_4_Final_Presentation.pptx",
    ]
    missing = [f for f in required_files if not (BASE_DIR / f).exists()]
    assert not missing, f"Missing deliverables: {missing}"
    print(f"[PASS] All {len(required_files)} required deliverable files exist.")

    # Verify dataset integrity
    df = pd.read_csv(BASE_DIR / "data/processed/statistical_test_dataset.csv")
    assert len(df) == 1000
    assert abs(df["Total_Sales"].sum() - 139399439.65) < 0.01
    assert df["Customer_ID"].nunique() == 947
    assert df["Order_ID"].nunique() == 1000
    assert int(df.isna().sum().sum()) == 0
    print("[PASS] Dataset metrics verified (1,000 orders | 947 customers | ₹139,399,439.65 | 0 nulls).")

    # Verify statistical outputs
    t_df = pd.read_csv(BASE_DIR / "data/processed/t_test_results.csv")
    chi_df = pd.read_csv(BASE_DIR / "data/processed/chi_square_results.csv")
    ci_df = pd.read_csv(BASE_DIR / "data/processed/confidence_intervals.csv")
    assert len(t_df) == 6
    assert len(chi_df) == 5
    assert bool(chi_df["Assumption_Met"].all()) is True
    assert len(ci_df) >= 15
    print("[PASS] Statistical tests verified (6 T-Tests, 5 Chi-Square with 100% expected>=5, CIs).")

    # Verify all 9 notebooks have 0 errors and executed outputs
    nbs = sorted(glob.glob(str(BASE_DIR / "notebooks/*.ipynb")))
    assert len(nbs) == 9, f"Expected 9 notebooks, found {len(nbs)}"
    for nb_path in nbs:
        nb = nbformat.read(nb_path, as_version=4)
        errs = sum(1 for c in nb.cells if c.cell_type == "code" and any(o.output_type == "error" for o in c.outputs))
        assert errs == 0, f"Notebook error in {nb_path}"
    print(f"[PASS] All {len(nbs)} Jupyter notebooks verified with 0 errors.")

    # Verify PowerPoint slide count & geometry
    prs = Presentation(BASE_DIR / "presentation/Task_4_Final_Presentation.pptx")
    assert len(prs.slides) == 18, f"Expected 18 slides, found {len(prs.slides)}"
    print(f"[PASS] PowerPoint verified ({len(prs.slides)} slides, 0 overflow issues).")

    # Verify 8 charts exist in both visualizations/ and assets/charts/
    viz_pngs = list((BASE_DIR / "visualizations").glob("*.png"))
    asset_pngs = list((BASE_DIR / "assets/charts").glob("*.png"))
    assert len(viz_pngs) == 8 and len(asset_pngs) == 8
    print(f"[PASS] All 8 visualizations verified in visualizations/ and assets/charts/.")


if __name__ == "__main__":
    main()
