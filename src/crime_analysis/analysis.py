"""Statistical analysis of the cleaned crime data."""
import numpy as np
import pandas as pd


def summary_statistics(df, columns=None):
    """Mean, median, std, min and max for numeric columns.

    Parameters
    ----------
    df : pandas.DataFrame
    columns : list of str, optional
        Numeric columns to summarise. Defaults to all numeric columns.

    Returns
    -------
    pandas.DataFrame
        One row per column, one column per statistic.
    """
    cols = columns or df.select_dtypes(include="number").columns.tolist()
    if not cols:
        raise ValueError("No numeric columns to summarise.")
    data = df[cols]
    return pd.DataFrame({
        "mean": data.mean(),
        "median": data.median(),
        "std": data.std(),
        "min": data.min(),
        "max": data.max(),
    }).round(2)


def frequency_distribution(df, column):
    """Counts and percentages of each category in ``column``."""
    if column not in df.columns:
        raise KeyError(f"Column '{column}' not found.")
    counts = df[column].value_counts()
    return pd.DataFrame({
        "count": counts,
        "percent": (counts / counts.sum() * 100).round(2),
    })


def arrest_rate_by(df, column):
    """Percentage of incidents leading to arrest, grouped by ``column``."""
    return (df.groupby(column)["arrest_made"].mean() * 100).round(2) \
             .sort_values(ascending=False)


def monthly_trend(df):
    """Number of incidents per calendar month (Series indexed 1-12)."""
    return df.groupby(df["date"].dt.month).size()


def correlation_matrix(df):
    """Pearson correlation between numeric columns (NumPy based)."""
    cols = ["severity", "victim_age", "response_time_min", "hour",
            "arrest_made"]
    cols = [c for c in cols if c in df.columns]
    return pd.DataFrame(np.corrcoef(df[cols].to_numpy(dtype=float).T),
                        index=cols, columns=cols).round(2)
