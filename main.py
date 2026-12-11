"""Command-line entry point.

Usage:
    python main.py --input data/crime_data.csv --output output
"""
import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent / "src"))

from crime_analysis import analysis, data_loader, preprocessing  # noqa: E402
from crime_analysis import report, visualization  # noqa: E402


def run(input_path, output_dir):
    """Run the whole pipeline: load -> clean -> analyse -> plot -> report."""
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    raw = data_loader.load_data(input_path)
    data_loader.validate_columns(raw)
    quality = preprocessing.report_quality(raw)
    print(f"Loaded {len(raw)} rows; duplicates={quality['duplicates']}")

    clean = preprocessing.clean_data(raw)
    clean.to_csv(output_dir / "cleaned_data.csv", index=False)
    print(f"Cleaned data: {len(clean)} rows saved")

    print(analysis.summary_statistics(
        clean, ["severity", "victim_age", "response_time_min"]))

    charts = visualization.generate_all(clean, output_dir)
    print(f"Saved {len(charts)} charts")

    path = report.build_report(quality, clean, output_dir)
    print(f"Report written to {path}")


def main():
    parser = argparse.ArgumentParser(description="Crime data analysis system")
    parser.add_argument("--input", default="data/crime_data.csv")
    parser.add_argument("--output", default="output")
    args = parser.parse_args()
    try:
        run(args.input, args.output)
    except (FileNotFoundError, ValueError) as err:
        print(f"Error: {err}")
        sys.exit(1)


if __name__ == "__main__":
    main()
