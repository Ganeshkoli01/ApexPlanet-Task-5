"""Central configuration for ApexPlanet Task 3 Analytics & Dashboard."""

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

# Source dataset (original file preserved untouched in project root)
RAW_DATA_FILE = BASE_DIR / "ApexPlanet_DataAnalytics_Dataset (4).xlsx"
RAW_SHEET_NAME = "Sales_Dataset"

# Directory paths
DATA_DIR = BASE_DIR / "data"
RAW_DIR = DATA_DIR / "raw"
PROCESSED_DIR = DATA_DIR / "processed"
EXPORTS_DIR = DATA_DIR / "exports"
NOTEBOOKS_DIR = BASE_DIR / "notebooks"
VISUALIZATIONS_DIR = BASE_DIR / "visualizations"
SEGMENTATION_VIZ_DIR = BASE_DIR / "segmentation_visualizations"
ADVANCED_VIZ_DIR = BASE_DIR / "advanced_visualizations"
DOCS_DIR = BASE_DIR / "docs"
REPORTS_DIR = BASE_DIR / "reports"
SCREENSHOTS_DIR = BASE_DIR / "assets" / "screenshots"

# Processed & exported file paths
QUALITY_REPORT_FILE = PROCESSED_DIR / "data_quality_report.csv"
CLEANED_DATA_FILE = PROCESSED_DIR / "cleaned_dataset.csv"
KPI_RESULTS_FILE = EXPORTS_DIR / "kpi_results.csv"
COHORT_RETENTION_FILE = EXPORTS_DIR / "cohort_retention.csv"
COHORT_COUNTS_FILE = EXPORTS_DIR / "cohort_counts.csv"
CUSTOMER_SEGMENTS_FILE = EXPORTS_DIR / "customer_segments.csv"

# Formatting & BI Theme Settings (Power BI-inspired palette)
CURRENCY_SYMBOL = "₹"
APP_TITLE = "ApexPlanet Retail Intelligence"
APP_SUBTITLE = "Task 3 • Deep-Dive Sales Analytics & Executive BI Suite"

PALETTE = {
    "primary": "#118DFF",       # Power BI Azure Blue
    "secondary": "#12239E",     # Deep Cobalt
    "accent": "#E66C37",        # Warm Coral
    "teal": "#00B294",          # Emerald Teal
    "gold": "#D9B300",          # Executive Gold
    "purple": "#744EC2",        # Analytics Purple
    "danger": "#D64550",        # Alert Crimson
    "neutral_dark": "#252423",  # Charcoal Text
    "neutral_mid": "#605E5C",   # Muted Slate
    "neutral_light": "#F3F2F1", # Canvas Light
    "card_bg": "#FFFFFF",
    "border": "#E1DFDD",
}

CATEGORY_COLORS = {
    "Electronics": "#118DFF",
    "Education": "#00B294",
    "Furniture": "#E66C37",
    "Fashion": "#744EC2",
    "Grocery": "#D9B300",
}

SEGMENT_COLORS = {
    "High-Value Champions": "#00B294",
    "Loyal / Repeat Buyers": "#118DFF",
    "Big-Ticket Recent": "#744EC2",
    "Promising / Regular": "#D9B300",
    "At-Risk / Dormant": "#E66C37",
    "Low-Spend Inactive": "#D64550",
}


def ensure_directories() -> None:
    """Create all project output directories if they do not exist."""
    for directory in [
        RAW_DIR,
        PROCESSED_DIR,
        EXPORTS_DIR,
        NOTEBOOKS_DIR,
        VISUALIZATIONS_DIR,
        SEGMENTATION_VIZ_DIR,
        ADVANCED_VIZ_DIR,
        DOCS_DIR,
        REPORTS_DIR,
        SCREENSHOTS_DIR,
    ]:
        directory.mkdir(parents=True, exist_ok=True)
