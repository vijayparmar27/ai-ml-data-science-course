# Day 2: Python for a TypeScript developer

**Phase:** Phase 1: Python for Data (Days 1–10)

- **Learn:** list and dict comprehensions, generators, decorators, type hints, dataclasses, Pydantic, context managers.
- **Practice:** read a large file with a generator and count words. Validate records with Pydantic.
- **Test:** (1) Python version of `arr.filter().map()`? (2) What does `yield` do? (3) Are type hints enforced at runtime?
- **Answers:** (1) `[f(x) for x in arr if cond(x)]`. (2) Returns values one at a time. (3) No. Pydantic validates, like Zod.
- **Real use:** generators process files too large for memory.

---

[← Day 1: Setup](../day-01-setup/day-01-setup.md) · [Course Index](../../README.md) · [Day 3: NumPy basics →](../day-03-numpy-basics/day-03-numpy-basics.md)
