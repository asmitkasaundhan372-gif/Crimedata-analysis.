"""Data preprocessing: missing values, duplicates and data types."""
import numpy as np
import pandas as pd

NUMERIC_COLUMNS = ["severity", "victim_age", "response_time_min", "hour"]
TEXT_COLUMNS = ["district", "crime_type", "victim_gender", "weapon_used"]


def report_quality(df):
    """Summarise data-quality problems.

    Returns
    -------
    dict
        Keys: ``missing`` (per-column counts), ``duplicates`` (int),
        ``dtypes`` (per-column type names).
    """
    return {
        "missing": df.isna().sum().to_dict(),
        "duplicates": int(df.duplicated().sum()),
        "dtypes": df.dtypes.astype(str).to_dict(),
    }


def remove_duplicates(df):
    """Drop fully duplicated rows and reset the index."""
    return df.drop_duplicates().reset_index(drop=True)


def fix_dtypes(df):
    """Convert columns to correct types; invalid entries become NaN.

    Numeric columns are coerced with ``pd.to_numeric`` (so "unknown" -> NaN),
    ``date`` is parsed to datetime, and text columns are stripped and
    title-cased to make categories consistent (e.g. "NORTH" -> "North").
    """
    df = df.copy()
    for col in NUMERIC_COLUMNS:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce")
    if "date" in df.columns:
        df["date"] = pd.to_datetime(df["date"], errors="coerce")
    for col in TEXT_COLUMNS:
        if col in df.columns:
            df[col] = df[col].astype("string").str.strip().str.title()
    return df


def handle_invalid_values(df):
    """Replace impossible values with NaN (severity outside 1-5, age outside
    0-110, negative response time)."""
    df = df.copy()
    if "severity" in df:
        df.loc[~df["severity"].between(1, 5), "severity"] = np.nan
    if "victim_age" in df:
        df.loc[~df["victim_age"].between(0, 110), "victim_age"] = np.nan
    if "response_time_min" in df:
        df.loc[df["response_time_min"] < 0, "response_time_min"] = np.nan
    return df


def handle_missing(df):
    """Impute missing values.

    * numeric columns  -> median (robust to outliers)
    * text columns     -> mode, or "Unknown" if no mode exists
    * rows with no date -> dropped (cannot be placed in time)
    """
    df = df.copy()
    if "date" in df:
        df = df.dropna(subset=["date"])
    for col in df.select_dtypes(include="number").columns:
        if df[col].isna().any():
            df[col] = df[col].fillna(df[col].median())
    for col in TEXT_COLUMNS:
        if col in df and df[col].isna().any():
            mode = df[col].mode(dropna=True)
            df[col] = df[col].fillna(mode.iloc[0] if len(mode) else "Unknown")
    return df.reset_index(drop=True)


def clean_data(df):
    """Run the full cleaning pipeline and return the cleaned DataFrame."""
    df = remove_duplicates(df)
    df = fix_dtypes(df)
    df = handle_invalid_values(df)
    df = handle_missing(df)
    if "severity" in df:
        df["severity"] = df["severity"].round().astype(int)
    if "victim_age" in df:
        df["victim_age"] = df["victim_age"].round().astype(int)
    return df
