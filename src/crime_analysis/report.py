"""Write a plain-text summary report."""
from pathlib import Path

from . import analysis


def build_report(raw_quality, df, output_dir):
    """Create ``summary_report.txt`` in ``output_dir`` and return its path."""
    out = Path(output_dir)
    out.mkdir(parents=True, exist_ok=True)
    stats = analysis.summary_statistics(
        df, ["severity", "victim_age", "response_time_min"])
    crimes = analysis.frequency_distribution(df, "crime_type")
    districts = analysis.frequency_distribution(df, "district")
    arrests = analysis.arrest_rate_by(df, "crime_type")
    lines = [
        "CRIME & PUBLIC SAFETY - SUMMARY REPORT",
        "=" * 50,
        f"Records after cleaning : {len(df)}",
        f"Duplicates removed     : {raw_quality['duplicates']}",
        f"Missing cells (raw)    : {sum(raw_quality['missing'].values())}",
        "",
        "Summary statistics", "-" * 50, stats.to_string(), "",
        "Crime type frequency", "-" * 50, crimes.to_string(), "",
        "District frequency", "-" * 50, districts.to_string(), "",
        "Arrest rate (%) by crime type", "-" * 50, arrests.to_string(), "",
        "Key findings",
        "-" * 50,
        f"* Most common crime: {crimes.index[0]} "
        f"({crimes['percent'].iloc[0]}%).",
        f"* Busiest district: {districts.index[0]}.",
        f"* Highest arrest rate: {arrests.index[0]} "
        f"({arrests.iloc[0]}%).",
        f"* Median response time: "
        f"{df['response_time_min'].median():.1f} minutes.",
    ]
    path = out / "summary_report.txt"
    path.write_text("\n".join(lines), encoding="utf-8")
    return path
