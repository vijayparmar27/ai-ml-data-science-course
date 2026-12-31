# Day 24: Gradient descent

**Phase:** Phase 3: Math for ML (Days 21–25)

- **Learn:** loss, learning rate, epochs, batches, local minima.
- **Practice:** minimize (w−5)².
```python
w, lr = 0.0, 0.1
for _ in range(100):
    w -= lr * 2 * (w - 5)
print(w)  # close to 5
```
- **Test:** (1) Learning rate too high? (2) Too low? (3) Why subtract the gradient?
- **Answers:** (1) Loss can jump or grow. (2) Very slow. (3) We want loss to go down.
- **Real use:** this trains linear models and large neural networks.

---

[← Day 23: Derivatives](../day-23-derivatives/day-23-derivatives.md) · [Course Index](../../README.md) · [Day 25: Linear regression from scratch →](../day-25-linear-regression-from-scratch/day-25-linear-regression-from-scratch.md)
