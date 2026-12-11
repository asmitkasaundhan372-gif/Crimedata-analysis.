"""Matplotlib charts. Every function saves a PNG and returns its path."""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")  # headless backend: works without a display
import matplotlib.pyplot as plt

from . import analysis


def _save(fig, output_dir, name):
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    path = output_dir / name
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)
    return path


def plot_crime_types(df, output_dir):
    """Horizontal bar chart of incidents by crime type."""
    freq = analysis.frequency_distribution(df, "crime_type")["count"]
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.barh(freq.index[::-1], freq.values[::-1], color="#2a6f97")
    ax.set(title="Incidents by Crime Type", xlabel="Number of incidents")
    return _save(fig, output_dir, "crime_types.png")


def plot_monthly_trend(df, output_dir):
    """Line chart of incidents per month."""
    trend = analysis.monthly_trend(df)
    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax.plot(trend.index, trend.values, marker="o", color="#c1121f")
    ax.set(title="Monthly Crime Trend (2023)", xlabel="Month",
           ylabel="Incidents", xticks=range(1, 13))
    ax.grid(alpha=.3)
    return _save(fig, output_dir, "monthly_trend.png")


def plot_district_pie(df, output_dir):
    """Pie chart: share of incidents per district."""
    freq = analysis.frequency_distribution(df, "district")["count"]
    fig, ax = plt.subplots(figsize=(6, 6))
    ax.pie(freq.values, labels=freq.index, autopct="%1.1f%%", startangle=90)
    ax.set_title("Share of Incidents by District")
    return _save(fig, output_dir, "district_share.png")


def plot_response_time_hist(df, output_dir):
    """Histogram of police response time."""
    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax.hist(df["response_time_min"], bins=30, color="#6a994e",
            edgecolor="white")
    ax.axvline(df["response_time_min"].median(), color="black", ls="--",
               label="Median")
    ax.set(title="Distribution of Response Time",
           xlabel="Minutes", ylabel="Frequency")
    ax.legend()
    return _save(fig, output_dir, "response_time_hist.png")


def plot_arrest_rate(df, output_dir):
    """Bar chart of arrest rate (%) per crime type."""
    rate = analysis.arrest_rate_by(df, "crime_type")
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.bar(rate.index, rate.values, color="#bc6c25")
    ax.set(title="Arrest Rate by Crime Type", ylabel="Arrest rate (%)")
    plt.setp(ax.get_xticklabels(), rotation=35, ha="right")
    return _save(fig, output_dir, "arrest_rate.png")


def generate_all(df, output_dir):
    """Create all charts and return a list of file paths."""
    return [f(df, output_dir) for f in (
        plot_crime_types, plot_monthly_trend, plot_district_pie,
        plot_response_time_hist, plot_arrest_rate)]
