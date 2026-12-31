# Day 52: Training loop

**Phase:** Phase 5: Deep Learning (Days 49–60)

- **Practice:** train on Fashion-MNIST (install `torchvision`).
```python
for xb, yb in loader:
    optimizer.zero_grad()
    loss = loss_fn(model(xb), yb)
    loss.backward()
    optimizer.step()
```
- **Test:** (1) Why `zero_grad`? (2) Order after loss? (3) What input does `CrossEntropyLoss` expect?
- **Answers:** (1) Gradients add up. (2) `backward`, then `step`. (3) Raw logits.
- **Real use:** the core of all model training.

---

[← Day 51: PyTorch tensors](../day-51-pytorch-tensors/day-51-pytorch-tensors.md) · [Course Index](../../README.md) · [Day 53: Data loaders and evaluation →](../day-53-data-loaders-and-evaluation/day-53-data-loaders-and-evaluation.md)
