import json
import os
import sys

P95_THRESHOLD = float(os.environ.get("PERF_P95_THRESHOLD", "10"))
P99_THRESHOLD = float(os.environ.get("PERF_P99_THRESHOLD", "20"))
MEM_THRESHOLD = float(os.environ.get("PERF_MEM_THRESHOLD", "15"))

with open("perf/baseline.json", "r", encoding="utf-8") as f:
    baseline = json.load(f)

with open("perf/current.json", "r", encoding="utf-8") as f:
    current = json.load(f)

CHECKS = [
    ("p95_ms", "ms", P95_THRESHOLD),
    ("p99_ms", "ms", P99_THRESHOLD),
    ("peak_mem_kb", "KB", MEM_THRESHOLD),
]

failures = []
summary = []

for key, unit, limit_pct in CHECKS:
    base_val = baseline[key]
    curr_val = current[key]
    pct_change = ((curr_val - base_val) / base_val) * 100.0 if base_val > 0 else 0.0
    summary.append(
        f"{key}: {base_val:.3f} -> {curr_val:.3f} {unit} "
        f"({pct_change:+.1f}%, limit +{limit_pct:.1f}%)"
    )
    if curr_val > base_val * (1.0 + limit_pct / 100.0):
        failures.append(
            f"{key} regression: baseline={base_val:.3f} {unit}, "
            f"current={curr_val:.3f} {unit} "
            f"({pct_change:+.1f}%, limit +{limit_pct:.1f}%)"
        )

if failures:
    print("Performance gate FAILED:")
    for msg in failures:
        print(f"  - {msg}")
    sys.exit(1)

print("Performance OK:")
for line in summary:
    print(f"  - {line}")
