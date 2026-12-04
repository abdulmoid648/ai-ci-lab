import json
import sys

with open("perf/baseline.json", "r", encoding="utf-8") as f:
    baseline = json.load(f)["p95_ms"]

with open("perf/current.json", "r", encoding="utf-8") as f:
    current = json.load(f)["p95_ms"]

pct_change = ((current - baseline) / baseline) * 100.0 if baseline > 0 else 0.0

if current > baseline * 1.10:
    print(
        f"Performance regression detected! "
        f"baseline p95={baseline:.3f} ms, current p95={current:.3f} ms "
        f"({pct_change:+.1f}%, limit +10.0%)"
    )
    sys.exit(1)

print(
    f"Performance OK "
    f"(baseline p95={baseline:.3f} ms, current p95={current:.3f} ms, {pct_change:+.1f}%)"
)
