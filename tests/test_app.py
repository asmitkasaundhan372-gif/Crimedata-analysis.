"""Unit tests for the crime analysis application."""
import numpy as np
import pandas as pd
import pytest

from crime_analysis import analysis, data_loader, preprocessing


@pytest.fixture
def sample_df():
    """Small valid DataFrame."""
    return pd.DataFrame({
        "incident_id": [1, 2, 3, 4],
        "date": ["2023-01-05", "2023-02-10", "2023-02-11", "2023-03-01"],
        "district": ["North", "South", "North", "East"],
        "crime_type": ["Theft", "Assault", "Theft", "Fraud"],
        "severity": [1, 3, 5, 2],
        "victim_age": [20, 30, 40, 50],
        "response_time_min": [5.0, 10.0, 15.0, 20.0],
        "arrest_made": [0, 1, 0, 1],
    })


# ---- valid input ----
def test_load_valid_csv(tmp_path, sample_df):
    f = tmp_path / "ok.csv"
    sample_df.to_csv(f, index=False)
    df = data_loader.load_data(f)
    assert len(df) == 4
    data_loader.validate_columns(df)


def test_summary_statistics_values(sample_df):
    stats = analysis.summary_statistics(sample_df, ["victim_age"])
    assert stats.loc["victim_age", "mean"] == 35.0
    assert stats.loc["victim_age", "median"] == 35.0
    assert stats.loc["victim_age", "min"] == 20
    assert stats.loc["victim_age", "max"] == 50


def test_frequency_distribution_percent(sample_df):
    freq = analysis.frequency_distribution(sample_df, "crime_type")
    assert freq.loc["Theft", "count"] == 2
    assert freq["percent"].sum() == pytest.approx(100.0)


# ---- missing values ----
def test_missing_numeric_filled_with_median(sample_df):
    df = preprocessing.fix_dtypes(sample_df)
    df.loc[0, "victim_age"] = np.nan
    cleaned = preprocessing.handle_missing(df)
    assert cleaned["victim_age"].isna().sum() == 0
    assert cleaned.loc[0, "victim_age"] == 40  # median of 30, 40, 50


def test_missing_category_filled_with_mode(sample_df):
    df = preprocessing.fix_dtypes(sample_df)
    df.loc[1, "district"] = pd.NA
    cleaned = preprocessing.handle_missing(df)
    assert cleaned.loc[1, "district"] == "North"  # most frequent


# ---- invalid data ----
def test_invalid_text_in_numeric_column_becomes_nan(sample_df):
    sample_df["victim_age"] = sample_df["victim_age"].astype(object)
    sample_df.loc[0, "victim_age"] = "unknown"
    df = preprocessing.fix_dtypes(sample_df)
    assert pd.isna(df.loc[0, "victim_age"])


def test_invalid_severity_removed(sample_df):
    sample_df.loc[0, "severity"] = -1
    df = preprocessing.handle_invalid_values(sample_df)
    assert pd.isna(df.loc[0, "severity"])


def test_duplicates_removed(sample_df):
    dup = pd.concat([sample_df, sample_df.iloc[[0]]])
    assert len(preprocessing.remove_duplicates(dup)) == 4


def test_missing_file_raises():
    with pytest.raises(FileNotFoundError):
        data_loader.load_data("does_not_exist.csv")


def test_unsupported_extension_raises(tmp_path):
    f = tmp_path / "data.txt"
    f.write_text("x")
    with pytest.raises(ValueError):
        data_loader.load_data(f)


def test_missing_columns_detected():
    with pytest.raises(ValueError):
        data_loader.validate_columns(pd.DataFrame({"a": [1]}))


def test_full_pipeline_on_dirty_data():
    import sys
    sys.path.insert(0, "data")
    from generate_dataset import generate
    raw = generate()
    clean = preprocessing.clean_data(raw)
    assert clean.isna().sum().sum() == 0
    assert not clean.duplicated().any()
    assert clean["severity"].between(1, 5).all()
