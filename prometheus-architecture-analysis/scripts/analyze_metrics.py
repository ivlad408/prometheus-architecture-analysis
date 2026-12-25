import os
import numpy as np
import pandas as pd
from scipy import stats

INPUT_CSV = os.path.join("data", "prometheus_metrics.csv")
OUTPUT_CSV = os.path.join("results", "static_metrics_verified.csv")

df = pd.read_csv(INPUT_CSV)
df["instability_i"] = df.apply(
    lambda r: round(r["fan_out"] / (r["fan_in"] + r["fan_out"]), 3)
    if (r["fan_in"] + r["fan_out"]) > 0 else 0.0,
    axis=1,
)

def summarize_t(series, name):
    n = len(series)
    mean = series.mean()
    med = series.median()
    sd = series.std(ddof=1)
    t_crit = stats.t.ppf(0.975, df=n - 1)
    ci_half = t_crit * sd / np.sqrt(n)
    print(f"{name}: mean={mean:.3f}, median={med:.3f}, sd={sd:.3f}, "
          f"95% CI(t)=[{mean - ci_half:.3f}; {mean + ci_half:.3f}]")

print("=== STATIC & ANALYTICAL METRICS (n = 10 subsystems) ===")
print(f"Total files: {df['files'].sum()}")
print(f"Total LOC: {df['loc'].sum()}")
summarize_t(df["cyclomatic_avg"], "Cyclomatic Complexity (CC)")
summarize_t(df["coupling_cbo"], "Coupling (CBO)")
summarize_t(df["instability_i"], "Instability Index (I)")
summarize_t(df["test_coverage_pct"], "Test Coverage (%)")
summarize_t(df["memory_mb"], "Memory (MB, analytical estimate)")
summarize_t(df["cpu_pct"], "CPU (%, analytical estimate)")

os.makedirs(os.path.dirname(OUTPUT_CSV), exist_ok=True)
df.to_csv(OUTPUT_CSV, index=False)

perf = pd.read_csv(os.path.join("data", "performance_metrics.csv"))
print("\n=== SIMULATED LATENCY MODEL (n = 500) ===")
for col in ["scrape_latency_ms", "promql_latency_ms"]:
    s = perf[col]
    print(f"{col}: mean={s.mean():.2f} ms, median={s.median():.2f} ms, "
          f"sd={s.std(ddof=1):.2f} ms, p95={np.percentile(s, 95):.2f} ms")
