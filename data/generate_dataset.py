"""Generate a reproducible, SIMULATED crime dataset (no real persons).

Run:  python data/generate_dataset.py
Output: data/crime_data.csv  (1000 records, 11 attributes)

Deliberate data-quality problems (missing values, duplicates, mixed types,
inconsistent text case) are injected so the preprocessing step has real work.
"""
from pathlib import Path

import numpy as np
import pandas as pd

SEED = 42
N_RECORDS = 1000

DISTRICTS = ["Central", "North", "South", "East", "West"]
CRIME_TYPES = ["Theft", "Burglary", "Assault", "Robbery", "Vandalism",
               "Fraud", "Vehicle Theft", "Drug Offence"]
WEAPONS = ["None", "Knife", "Firearm", "Blunt Object"]


def generate(n=N_RECORDS, seed=SEED):
    """Return a simulated crime-incident DataFrame."""
    rng = np.random.default_rng(seed)
    dates = pd.to_datetime("2023-01-01") + pd.to_timedelta(
        rng.integers(0, 365, n), unit="D")
    crime = rng.choice(CRIME_TYPES, n,
                       p=[.25, .12, .14, .08, .12, .10, .10, .09])
    severity = np.clip(rng.normal(2.8, 1.1, n).round(), 1, 5).astype(int)
    hour = np.clip(rng.normal(19, 6, n).round(), 0, 23).astype(int) % 24
    weapon = np.where(np.isin(crime, ["Assault", "Robbery"]),
                      rng.choice(WEAPONS, n, p=[.3, .3, .2, .2]), "None")
    df = pd.DataFrame({
        "incident_id": np.arange(1, n + 1),
        "date": dates.strftime("%Y-%m-%d"),
        "hour": hour,
        "district": rng.choice(DISTRICTS, n, p=[.28, .2, .2, .17, .15]),
        "crime_type": crime,
        "severity": severity,
        "victim_age": np.clip(rng.normal(34, 13, n).round(), 16, 85).astype(int),
        "victim_gender": rng.choice(["Male", "Female", "Other"], n,
                                    p=[.5, .47, .03]),
        "weapon_used": weapon,
        "response_time_min": np.round(rng.gamma(4, 4, n), 1),
        "arrest_made": rng.choice([0, 1], n, p=[.7, .3]),
    })

    # ---- inject data-quality issues ----
    df["victim_age"] = df["victim_age"].astype(object)
    for col, frac in [("victim_age", .05), ("response_time_min", .04),
                      ("victim_gender", .03)]:
        idx = rng.choice(n, int(n * frac), replace=False)
        df.loc[idx, col] = np.nan
    bad = rng.choice(n, 10, replace=False)
    df.loc[bad, "victim_age"] = "unknown"          # invalid text in numeric col
    df.loc[rng.choice(n, 25, replace=False), "district"] = \
        df["district"].str.upper()                  # inconsistent case
    df.loc[rng.choice(n, 15, replace=False), "severity"] = -1  # invalid value
    df = pd.concat([df, df.sample(20, random_state=seed)],
                   ignore_index=True)               # duplicate rows
    return df


if __name__ == "__main__":
    out = Path(__file__).parent / "crime_data.csv"
    generate().to_csv(out, index=False)
    print(f"Saved {out}")
