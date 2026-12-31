# Day 51: PyTorch tensors

**Phase:** Phase 5: Deep Learning (Days 49–60)

- **Learn:** tensors, GPU device, autograd. Use Google Colab for a GPU.
```python
import torch
x = torch.tensor(3.0, requires_grad=True)
(x ** 2).backward()
print(x.grad)  # tensor(6.)
```
- **Practice:** repeat Day 24 with autograd.
- **Test:** (1) What is autograd? (2) How to check for GPU? (3) Tensor vs NumPy array?
- **Answers:** (1) Automatic gradients. (2) `torch.cuda.is_available()`. (3) Tensors also run on GPU and track gradients.
- **Real use:** PyTorch is widely used in industry and research.

---

[← Day 50: Backpropagation](../day-50-backpropagation/day-50-backpropagation.md) · [Course Index](../../README.md) · [Day 52: Training loop →](../day-52-training-loop/day-52-training-loop.md)
