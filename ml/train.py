import joblib
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import confusion_matrix, precision_score, recall_score
from sklearn.model_selection import train_test_split

FEATURES = [
    "files_changed",
    "lines_changed",
    "deps_updated",
    "test_duration_trend",
    "author_recent_commits",
]
df = pd.read_csv("ml/build_history.csv")

X = df[FEATURES]
y = df["failed"]
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, stratify=y, random_state=42
)

models = {
    "logreg": LogisticRegression(max_iter=5000),
    "forest": RandomForestClassifier(random_state=42),
}

metrics = {}
for name, model in models.items():
    model.fit(X_train, y_train)
    pred = model.predict(X_test)
    precision = precision_score(y_test, pred)
    recall = recall_score(y_test, pred)
    tn, fp, fn, tp = confusion_matrix(y_test, pred).ravel()
    false_alarm_rate = fp / (fp + tn)
    metrics[name] = (precision, recall, false_alarm_rate)
    print(
        f"{name:8s} | precision={precision:.3f} "
        f"| recall={recall:.3f} | false_alarm_rate={false_alarm_rate:.3f}"
    )

best_name = max(
    metrics,
    key=lambda n: (
        2 * metrics[n][0] * metrics[n][1] / (metrics[n][0] + metrics[n][1])
        if (metrics[n][0] + metrics[n][1]) > 0
        else 0.0
    ),
)
print(f"Selected model: {best_name}")
joblib.dump(models[best_name], "ml/model.joblib")
