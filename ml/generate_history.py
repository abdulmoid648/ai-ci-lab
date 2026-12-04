import numpy as np
import pandas as pd

rng = np.random.default_rng(42)
n = 600
df = pd.DataFrame({
    "files_changed": rng.integers(1, 40, n),
    "lines_changed": rng.integers(5, 1500, n),
    "deps_updated": rng.integers(0, 8, n),
    "test_duration_trend": np.round(rng.normal(0.05, 0.30, n), 3),
    "author_recent_commits": rng.integers(0, 30, n),
})

score = (
    0.045 * df["files_changed"]
    + 0.0018 * df["lines_changed"]
    + 0.28 * df["deps_updated"]
    + 3.5 * df["test_duration_trend"]
    - 0.12 * df["author_recent_commits"]
    - 2.2
    + rng.normal(0, 0.4, n)
)
probability = 1 / (1 + np.exp(-score))
df["failed"] = (rng.random(n) < probability).astype(int)
df.to_csv("ml/build_history.csv", index=False)

test_failure_rates = {
    "test_parse_orders": 0.0,
    "test_order_total": 0.0,
    "test_bad_line_raises": 0.35,
    "test_checkout_timeout": 0.45,
    "test_inventory_sync": 0.40,
}

rows = []
for test_name, fail_prob in test_failure_rates.items():
    for run in range(1, 21):
        result = "fail" if rng.random() < fail_prob else "pass"
        rows.append({"test": test_name, "run": run, "result": result})

pd.DataFrame(rows).to_csv("ml/test_runs.csv", index=False)
