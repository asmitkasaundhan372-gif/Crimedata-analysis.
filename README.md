# Crime & Public Safety Data Analysis System

A reproducible Python application that loads a crime-incident dataset, cleans it, computes statistics, draws charts with Matplotlib and writes a summary report.

## Objectives
- Apply SDLC, modular programming, testing and version control to a data-science problem.
- Turn raw, messy incident records into clean data, charts and a readable report.

## Features
- CSV/JSON input with validation and clear error messages
- Cleaning: duplicates, missing values, invalid values, inconsistent types/text
- Statistics: mean, median, std, min, max, frequency tables, arrest rates, correlation
- 5 Matplotlib charts (bar, line, pie, histogram, bar)
- Saved outputs: `cleaned_data.csv`, PNG charts, `summary_report.txt`
- 12 pytest unit tests; Jupyter notebook walkthrough

## Project structure
```
crime_analysis/
├── main.py                  # CLI entry point
├── src/crime_analysis/      # data_loader, preprocessing, analysis, visualization, report
├── data/                    # generate_dataset.py, crime_data.csv
├── tests/test_app.py
├── notebooks/analysis.ipynb
├── docs/                    # design document, test results
├── requirements.txt
└── README.md
```

## Installation
Requires Python 3.9+.
```bash
git clone <your-repo-url>
cd crime_analysis
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## Running & reproducing results
```bash
python data/generate_dataset.py          # recreate the dataset (seed = 42)
python main.py --input data/crime_data.csv --output output
pytest -v                                # run tests
jupyter notebook notebooks/analysis.ipynb
```
Outputs appear in `output/`. Because the dataset uses a fixed random seed, results are identical on every run.

## Dataset
Simulated (not real). Columns: incident_id, date, hour, district, crime_type, severity (1-5), victim_age, victim_gender, weapon_used, response_time_min, arrest_made. Contains deliberate defects (missing values, duplicates, text in numeric column) to exercise preprocessing. To use real data, supply any CSV/JSON with the required columns.

## Data ethics
- **Privacy:** simulated records, no real persons. Real data must be anonymised (no names, addresses, exact victim details).
- **Licensing:** real datasets must be used under their licence and cited.
- **Responsible use:** crime statistics can reinforce bias against areas or groups; report with context and do not use for individual profiling.

## Limitation & future work
Simulated data show no real patterns, so conclusions are illustrative. Future: real open data, maps, interactive dashboard.
