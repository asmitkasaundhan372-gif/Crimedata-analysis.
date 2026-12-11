# Software Design Document – Crime & Public Safety Data Analysis System

## 1. Problem statement, objectives and scope
**Problem:** Police and analysts receive incident records that are messy (missing values, duplicates, inconsistent types) and need quick, repeatable summaries.
**Objectives:** (1) ingest a CSV/JSON dataset; (2) clean it; (3) compute statistics; (4) produce ≥3 charts; (5) write a summary report; (6) be tested and reproducible.
**In scope:** batch analysis of a single file, command-line use. **Out of scope:** real-time feeds, web UI, predictive modelling, personal identification.

## 2. Requirements
**Functional**
| ID | Requirement |
|----|-------------|
| F1 | Read CSV or JSON dataset |
| F2 | Validate required columns |
| F3 | Detect and fix missing values, duplicates, wrong types, invalid values |
| F4 | Compute mean, median, std, min, max, frequency distributions |
| F5 | Generate ≥3 Matplotlib charts |
| F6 | Save cleaned data, charts and report to an output directory |

**Non-functional**
| ID | Requirement |
|----|-------------|
| N1 | Reproducibility: fixed seed, pinned dependencies, documented setup |
| N2 | Maintainability: modular code, PEP 8, docstrings |
| N3 | Reliability: pytest tests, clear error handling |
| N4 | Performance: 1,000 records processed in under a few seconds |
| N5 | Portability: Windows/Linux/macOS, Python 3.9+ |
| N6 | Privacy: no personal identifiers |

## 3. SDLC stages applied
1. **Requirements** – wrote the requirements above and chose the dataset schema.
2. **Design** – split the system into five modules with single responsibilities; drew workflow diagram.
3. **Implementation** – coded modules on a `dev` branch with incremental commits.
4. **Testing** – 12 pytest tests (valid, missing, invalid inputs) plus a full-pipeline test.
5. **Deployment** – published on GitHub with README, requirements.txt and venv instructions so anyone can run it.

## 4. Architecture / data flow
```
 CSV/JSON ──► data_loader ──► preprocessing ──► analysis ──► visualization ──► output/
 (raw data)   (load+validate)  (clean)          (statistics)  (5 PNG charts)    ├ cleaned_data.csv
                                    │                │                          ├ *.png
                                    └────────────────┴──────────► report ──────► └ summary_report.txt
                     main.py orchestrates all steps;  tests/ verify each module
```

## 5. Technical specifications
- **Language:** Python 3.9+
- **Libraries:** NumPy, pandas, Matplotlib, pytest, Jupyter
- **Input:** CSV or JSON, ≥200 rows, ≥5 attributes (required: incident_id, date, district, crime_type, severity, victim_age, response_time_min, arrest_made)
- **Output:** cleaned CSV, five PNG charts, text report
- **Interface:** `python main.py --input FILE --output DIR`
