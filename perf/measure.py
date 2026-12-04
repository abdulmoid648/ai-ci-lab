import json
import sys
import time

from app.orders import parse_orders

SAMPLE = [f"{i},item{i},{i % 5 + 1},{i * 0.5 + 1}" for i in range(5000)]

times_ms = []
for _ in range(200):
    start = time.perf_counter()
    parse_orders(SAMPLE)
    elapsed_ms = (time.perf_counter() - start) * 1000.0
    times_ms.append(elapsed_ms)

times_ms.sort()
p95_ms = round(times_ms[int(0.95 * len(times_ms)) - 1], 3)

output_path = sys.argv[1]
with open(output_path, "w", encoding="utf-8") as f:
    json.dump({"p95_ms": p95_ms}, f, indent=2)

print(f"Wrote {output_path}: p95_ms={p95_ms:.3f} ms")
