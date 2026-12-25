"""Reproducible descriptive analysis of the repository's supplied CSV datasets.

Run from any working directory:
    python scripts/analyze_metrics.py
The input paths are resolved relative to this file, not the current directory.
"""

from pathlib import Path
import numpy as np
import pandas as pd
from scipy import stats

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = PROJECT_ROOT / "data"
RESULTS_DIR = PROJECT_ROOT / "results"
STATIC_INPUT = DATA_DIR / "prometheus_metrics.csv"
PERFORMANCE_INPUT = DATA_DIR / "performance_metrics.csv"
STATIC_OUTPUT = RESULTS_DIR / "static_metrics_calculated.csv"

STATIC_COLUMNS = {
    "subsystem", "files", "loc", "cyclomatic_avg", "coupling_cbo",
    "fan_in", "fan_out", "test_coverage_pct", "memory_mb", "cpu_pct",
}
PERFORMANCE_COLUMNS = {"op_id", "scrape_latency_ms", "promql_latency_ms"}


def load_csv(path: Path, required: set[str]) -> pd.DataFrame:
    if not path.is_file():
        raise FileNotFoundError(f"Required input file not found: {path}")
    frame = pd.read_csv(path)
    missing = required.difference(frame.columns)
    if missing:
        raise ValueError(f"{path.name}: missing columns: {', '.join(sorted(missing))}")
    if frame.empty:
        raise ValueError(f"{path.name}: dataset is empty")
    numeric = frame.select_dtypes(include=[np.number])
    if numeric.isna().any().any() or not np.isfinite(numeric.to_numpy()).all():
        raise ValueError(f"{path.name}: numeric columns contain NaN or infinite values")
    return frame


def describe(series: pd.Series, label: str) -> None:
    values = pd.to_numeric(series, errors="raise").dropna()
    n = len(values)
    mean = values.mean()
    median = values.median()
    sd = values.std(ddof=1) if n > 1 else float("nan")
    print(f"{label}: n={n}, mean={mean:.3f}, median={median:.3f}, sd={sd:.3f}")
    if n > 1:
        half_width = stats.t.ppf(0.975, df=n - 1) * sd / np.sqrt(n)
        print(f"  nominal 95% t interval for the mean: "
              f"[{mean - half_width:.3f}; {mean + half_width:.3f}]")
        print("  Caution: this interval is descriptive only; the selected subsystems "
              "are not demonstrated to be a random sample.")


def main() -> None:
    static = load_csv(STATIC_INPUT, STATIC_COLUMNS)
    static["instability_i"] = np.divide(
        static["fan_out"],
        static["fan_in"] + static["fan_out"],
        out=np.zeros(len(static), dtype=float),
        where=(static["fan_in"] + static["fan_out"]).to_numpy() != 0,
    ).round(3)

    print("=== SUPPLIED ARCHITECTURAL PROFILE ===")
    print("Interpretation: supplied analytical estimates; not independently "
          "verified source-code measurements.")
    print(f"Subsystems: {len(static)}")
    print(f"Total files (as supplied): {static['files'].sum():,.0f}")
    print(f"Total LOC (as supplied): {static['loc'].sum():,.0f}")
    describe(static["cyclomatic_avg"], "Average cyclomatic complexity")
    describe(static["coupling_cbo"], "Coupling (CBO)")
    describe(static["instability_i"], "Instability index I")
    describe(static["test_coverage_pct"], "Test coverage (%)")
    describe(static["memory_mb"], "Memory estimate (MB)")
    describe(static["cpu_pct"], "CPU estimate (%)")

    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    static.to_csv(STATIC_OUTPUT, index=False)
    print(f"Calculated CSV written to: {STATIC_OUTPUT.relative_to(PROJECT_ROOT)}")

    performance = load_csv(PERFORMANCE_INPUT, PERFORMANCE_COLUMNS)
    print("\\n=== SYNTHETIC PERFORMANCE DATASET ===")
    print(f"Rows: {len(performance)}")
    print("These values are simulated and must not be described as live Prometheus "
          "benchmark measurements.")
    for column in ("scrape_latency_ms", "promql_latency_ms"):
        values = performance[column]
        print(f"{column}: mean={values.mean():.2f} ms, "
              f"median={values.median():.2f} ms, "
              f"sd={values.std(ddof=1):.2f} ms, "
              f"p95={np.percentile(values, 95):.2f} ms")


if __name__ == "__main__":
    main()
