# Day 33: Preprocessing and pipelines

**Phase:** Phase 4: Machine Learning (Days 26–48)

- **Learn:** imputation, scaling, one-hot encoding, `Pipeline`, `ColumnTransformer`.
- **Practice:** build one pipeline for Titanic and save it with `joblib`.
- **Test:** (1) Why pipelines? (2) How to handle unknown categories? (3) Is it safe to load any joblib file?
- **Answers:** (1) Same steps in training and serving, less leakage. (2) `handle_unknown="ignore"`. (3) No. It can run code.
- **Real use:** the pipeline is what you deploy.

---

[← Day 32: Classification metrics](../day-32-classification-metrics/day-32-classification-metrics.md) · [Course Index](../../README.md) · [Day 34: Feature engineering →](../day-34-feature-engineering/day-34-feature-engineering.md)
