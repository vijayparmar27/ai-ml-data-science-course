# Day 20: Project 2 and phase test

**Phase:** Phase 2: SQL and Statistics (Days 11–20)

- **Practice:** use SQL + Python on a sales database. Report 3 findings with intervals or tests.
- **Test:** (1) Write a query for second highest salary. (2) Mean or median for income? (3) Does p = 0.03 mean 97% chance you are right?
- **Answers:** (1) `SELECT MAX(s) FROM e WHERE s < (SELECT MAX(s) FROM e);` (2) Median. (3) No.
- **Real use:** a typical take-home interview task.

---

[← Day 19: Correlation and causation](../day-19-correlation-and-causation/day-19-correlation-and-causation.md) · [Course Index](../../README.md) · [Day 21: Vectors →](../../phase-03-math-for-ml/day-21-vectors/day-21-vectors.md)
