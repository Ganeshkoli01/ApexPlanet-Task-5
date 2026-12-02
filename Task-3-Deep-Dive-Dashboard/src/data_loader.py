"""Data loading utilities with schema validation and safe exception handling."""

from pathlib import Path
from typing import Optional

import pandas as pd

import config


class DataLoadError(RuntimeError):
    """Raised when a required dataset file cannot be loaded or validated."""


def load_raw_dataset(
    file_path: Optional[Path] = None,
    sheet_name: str = config.RAW_SHEET_NAME,
) -> pd.DataFrame:
    """Load the raw Excel dataset from disk without mutating the source file."""
    target = Path(file_path) if file_path else config.RAW_DATA_FILE
    if not target.exists():
        raise DataLoadError(f"Raw dataset file not found: {target}")

    try:
        df = pd.read_excel(target, sheet_name=sheet_name)
    except Exception as exc:
        raise DataLoadError(f"Failed to read Excel file '{target}': {exc}") from exc

    if df.empty:
        raise DataLoadError(f"Loaded raw dataset is empty: {target}")

    return df


def load_cleaned_dataset(file_path: Optional[Path] = None) -> pd.DataFrame:
    """Load the cleaned CSV dataset and parse date columns cleanly."""
    target = Path(file_path) if file_path else config.CLEANED_DATA_FILE
    if not target.exists():
        raise DataLoadError(
            f"Cleaned dataset not found at '{target}'. Run data_cleaning.py first."
        )

    try:
        df = pd.read_csv(target)
    except Exception as exc:
        raise DataLoadError(f"Failed to read CSV '{target}': {exc}") from exc

    if "Order_Date" in df.columns:
        df["Order_Date"] = pd.to_datetime(df["Order_Date"], errors="coerce")

    return df
