# Day 53: Data loaders and evaluation

**Phase:** Phase 5: Deep Learning (Days 49–60)

- **Learn:** `Dataset`, `DataLoader`, `model.eval()`, `torch.no_grad()`, saving `state_dict`.
- **Practice:** write a custom Dataset for a CSV.
- **Test:** (1) What does `eval()` change? (2) Why `no_grad`? (3) Why shuffle training data?
- **Answers:** (1) Dropout and batch norm behavior. (2) Saves memory and time. (3) Avoids order effects.
- **Real use:** serving code must use eval mode.

---

[← Day 52: Training loop](../day-52-training-loop/day-52-training-loop.md) · [Course Index](../../README.md) · [Day 54: Better training →](../day-54-better-training/day-54-better-training.md)
