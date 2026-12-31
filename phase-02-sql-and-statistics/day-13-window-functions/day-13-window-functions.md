# Day 13: Window functions

**Phase:** Phase 2: SQL and Statistics (Days 11–20)

- **Learn:** `ROW_NUMBER`, `RANK`, `LAG`, running totals, `PARTITION BY`.
- **Practice:** latest order per user; month-over-month growth.
- **Test:** (1) Window vs `GROUP BY`? (2) What does `LAG` do? (3) `RANK` vs `DENSE_RANK`?
- **Answers:** (1) Window keeps every row. (2) Reads the previous row. (3) `RANK` leaves gaps after ties.
- **Real use:** very common in data interviews.

---

[← Day 12: Joins, grouping, CTEs](../day-12-joins-grouping-ctes/day-12-joins-grouping-ctes.md) · [Course Index](../../README.md) · [Day 14: Descriptive statistics →](../day-14-descriptive-statistics/day-14-descriptive-statistics.md)
