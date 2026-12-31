# Day 12: Joins, grouping, CTEs

**Phase:** Phase 2: SQL and Statistics (Days 11–20)

- **Learn:** all join types, aggregates, subqueries, `WITH`.
- **Practice:** find the top 3 customers and customers with no orders.
- **Test:** (1) How to find rows with no match? (2) What is a CTE? (3) `COUNT(*)` vs `COUNT(col)`?
- **Answers:** (1) Left join, then `WHERE right.id IS NULL`. (2) A named temporary query. (3) The second skips NULLs.
- **Real use:** building training datasets from many tables.

---

[← Day 11: SQL for analysis](../day-11-sql-for-analysis/day-11-sql-for-analysis.md) · [Course Index](../../README.md) · [Day 13: Window functions →](../day-13-window-functions/day-13-window-functions.md)
