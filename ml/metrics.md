# Build Failure Model Metrics Comparison

Comparison of `LogisticRegression` and `RandomForestClassifier` on the 75/25 stratified split (`random_state=42`, `n=600`) before and after adding `test_duration_trend` and `author_recent_commits`.

| Model | Feature Set | Precision | Recall | False Alarm Rate |
| --- | --- | ---: | ---: | ---: |
| Logistic Regression | Before (3 features) | 0.617 | 0.569 | 0.271 |
| Random Forest | Before (3 features) | 0.526 | 0.462 | 0.318 |
| Logistic Regression | After (5 features) | 0.723 | 0.712 | 0.214 |
| Random Forest | After (5 features) | 0.657 | 0.667 | 0.274 |

## Saved Model Choice

We saved `LogisticRegression` (`ml/model.joblib`) because after adding the two new features it outperformed `RandomForestClassifier` on every metric, achieving higher precision (0.723 vs. 0.657), higher recall (0.712 vs. 0.667), and a lower false alarm rate (0.214 vs. 0.274).
