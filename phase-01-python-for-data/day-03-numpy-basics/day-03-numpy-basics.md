# Day 3: NumPy basics

**Phase:** Phase 1: Python for Data (Days 1–10)

- **Learn:** arrays, shape, dtype, indexing, slicing, vectorized operations.
- **Practice:** create a 100×3 array of random marks. Find the mean per column and the top 5 rows.
```python
import numpy as np
rng = np.random.default_rng(42)
marks = rng.integers(0, 101, size=(100, 3))
print(marks.mean(axis=0))
print(marks[marks.sum(axis=1).argsort()[-5:]])
```
- **Test:** (1) What is `axis=0`? (2) Why is NumPy faster than a loop? (3) Shape of 4 rows and 2 columns?
- **Answers:** (1) Calculate down the rows, one result per column. (2) Work runs in compiled code on typed memory. (3) `(4, 2)`.
- **Real use:** images, audio and embeddings are all arrays.

---

[← Day 2: Python for a TypeScript developer](../day-02-python-for-a-typescript-developer/day-02-python-for-a-typescript-developer.md) · [Course Index](../../README.md) · [Day 4: Broadcasting and reshaping →](../day-04-broadcasting-and-reshaping/day-04-broadcasting-and-reshaping.md)
