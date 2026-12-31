# Day 28: Linear regression with scikit-learn

**Phase:** Phase 4: Machine Learning (Days 26–48)

- **Practice:** predict California house values.
```python
from sklearn.datasets import fetch_california_housing
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split

X, y = fetch_california_housing(return_X_y=True)
X_tr, X_te, y_tr, y_te = train_test_split(X, y, random_state=42)
model = LinearRegression().fit(X_tr, y_tr)
print(model.score(X_te, y_te))  # R²
```
- **Test:** (1) What does `fit` do? (2) What is a coefficient? (3) Main assumption?
- **Answers:** (1) Learns parameters. (2) Change in prediction per unit of a feature, others fixed. (3) Relation is linear in the parameters.
- **Real use:** demand and price estimation.

---

[← Day 27: Data splitting and leakage](../day-27-data-splitting-and-leakage/day-27-data-splitting-and-leakage.md) · [Course Index](../../README.md) · [Day 29: Regression metrics →](../day-29-regression-metrics/day-29-regression-metrics.md)
