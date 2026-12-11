"""Data input: read CSV / JSON files into a pandas DataFrame."""
from pathlib import Path

import pandas as pd

REQUIRED_COLUMNS = ["incident_id", "date", "district", "crime_type",
                    "severity", "victim_age", "response_time_min",
                    "arrest_made"]


def load_data(path):
    """Load a dataset from a CSV or JSON file.

    Parameters
    ----------
    path : str or pathlib.Path
        Location of a ``.csv`` or ``.json`` file.

    Returns
    -------
    pandas.DataFrame
        The raw data.

    Raises
    ------
    FileNotFoundError
        If the file does not exist.
    ValueError
        If the extension is unsupported or the file is empty.
    """
    path = Path(path)
    if not path.exists():
        raise FileNotFoundError(f"Dataset not found: {path}")
    suffix = path.suffix.lower()
    if suffix == ".csv":
        df = pd.read_csv(path)
    elif suffix == ".json":
        df = pd.read_json(path)
    else:
        raise ValueError(f"Unsupported file type '{suffix}'. Use .csv or .json")
    if df.empty:
        raise ValueError("The dataset is empty.")
    return df


def validate_columns(df, required=REQUIRED_COLUMNS):
    """Check that all required columns exist.

    Parameters
    ----------
    df : pandas.DataFrame
    required : list of str

    Raises
    ------
    ValueError
        If any required column is missing.
    """
    missing = [c for c in required if c not in df.columns]
    if missing:
        raise ValueError(f"Missing required columns: {missing}")
