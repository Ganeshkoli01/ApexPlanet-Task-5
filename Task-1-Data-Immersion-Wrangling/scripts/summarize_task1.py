"""Print a concise verified summary from Task 1 exported CSV/TXT reports."""

from pathlib import Path
import pandas as pd

REPORTS_DIR = Path(__file__).resolve().parent.parent / "reports"


def main() -> None:
    summary_txt = REPORTS_DIR / "day10_project_summary.txt"
    kpi_csv = REPORTS_DIR / "day10_final_kpi_summary.csv"
    cat_csv = REPORTS_DIR / "day10_final_category_revenue.csv"

    if summary_txt.exists():
        print(summary_txt.read_text(encoding="utf-8"))
        print()
    if kpi_csv.exists():
        print("=== Day 10 KPI Summary ===")
        print(pd.read_csv(kpi_csv).to_string(index=False))
        print()
    if cat_csv.exists():
        print("=== Day 10 Category Revenue ===")
        print(pd.read_csv(cat_csv).to_string(index=False))


if __name__ == "__main__":
    main()
