import os
import subprocess
import sys

import joblib
import pandas as pd

FEATURES = ["files_changed", "lines_changed", "deps_updated"]

ACTIONS = {
    "LOW": "Fast path: core tests only",
    "MEDIUM": "Full test suite",
    "HIGH": "Full test suite and extra review",
}


def diff_features(base):
    out = subprocess.run(
        ["git", "diff", "--numstat", f"{base}...HEAD"],
        capture_output=True,
        text=True,
        check=True,
    ).stdout

    files_changed = 0
    lines_changed = 0
    deps_updated = 0

    for line in out.splitlines():
        if not line.strip():
            continue
        parts = line.split("\t")
        if len(parts) < 3:
            continue
        added_s, deleted_s, path = parts[0], parts[1], parts[2]
        files_changed += 1
        added = 0 if added_s == "-" else int(added_s)
        deleted = 0 if deleted_s == "-" else int(deleted_s)
        lines_changed += added + deleted
        if os.path.basename(path) == "requirements.txt":
            deps_updated += added

    return {
        "files_changed": files_changed,
        "lines_changed": lines_changed,
        "deps_updated": deps_updated,
    }


feats = diff_features(sys.argv[1] if len(sys.argv) > 1 else "origin/main")

model = joblib.load("ml/model.joblib")
X = pd.DataFrame([feats])[FEATURES]
prob = float(model.predict_proba(X)[0, 1])

if prob < 0.30:
    level = "LOW"
elif prob < 0.60:
    level = "MEDIUM"
else:
    level = "HIGH"

if hasattr(model, "coef_"):
    weights = model.coef_[0]
else:
    weights = model.feature_importances_

reasons = sorted(
    [(feat, float(weight * feats[feat])) for feat, weight in zip(FEATURES, weights)],
    key=lambda item: item[1],
    reverse=True,
)
top_reasons = reasons[:2]

print(f"Build risk: {level} ({prob:.2f})")
print("Top reasons:")
for feat, score in top_reasons:
    print(f"  - {feat}={feats[feat]} (contribution={score:.3f})")

comment_lines = [
    "## AI Build Risk Report",
    "",
    f"- **Build risk:** `{level}` ({prob:.2%})",
    f"- **Pipeline action:** {ACTIONS[level]}",
    "",
    "### Diff Signals",
    "",
    f"- `files_changed`: {feats['files_changed']}",
    f"- `lines_changed`: {feats['lines_changed']}",
    f"- `deps_updated`: {feats['deps_updated']}",
    "",
    "### Top 2 Risk Factors",
    "",
]
for feat, score in top_reasons:
    comment_lines.append(f"- `{feat}` = {feats[feat]} (score: {score:.3f})")

with open("risk_comment.md", "w", encoding="utf-8") as f:
    f.write("\n".join(comment_lines) + "\n")

with open("risk_level.txt", "w", encoding="utf-8") as f:
    f.write(f"{level}\n")

github_output = os.environ.get("GITHUB_OUTPUT")
if github_output:
    with open(github_output, "a", encoding="utf-8") as f:
        f.write(f"level={level}\n")
