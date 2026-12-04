import pandas as pd

df = pd.read_csv("ml/test_runs.csv").sort_values(["test", "run"])

df["fail"] = (df["result"] == "fail").astype(int)


def calc_flip_rate(series):
    if len(series) <= 1:
        return 0.0
    flips = (series.diff().dropna() != 0).sum()
    return flips / (len(series) - 1)


rates = (
    df.groupby("test")["fail"]
    .apply(calc_flip_rate)
    .sort_values(ascending=False)
)

print("Flaky test ranking (flip rate):")
for test_name, rate in rates.items():
    print(f"  {test_name:25s} flip_rate={rate:.3f}")

quarantine = rates[rates >= 0.20].index.tolist()
with open("quarantine.txt", "w", encoding="utf-8") as f:
    for test_name in quarantine:
        f.write(f"{test_name}\n")

print(f"\nQuarantined {len(quarantine)} test(s) to quarantine.txt")
