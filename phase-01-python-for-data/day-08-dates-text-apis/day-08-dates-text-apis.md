# Day 8: Dates, text, APIs

**Phase:** Phase 1: Python for Data (Days 1–10)

- **Learn:** `to_datetime`, `.dt`, `.str`, `resample`, reading JSON from an API.
- **Practice:** fetch data from a public API, save it as Parquet (install `pyarrow`), make weekly totals.
- **Test:** (1) Why Parquet over CSV? (2) How to get the month? (3) What does `resample("W")` do?
- **Answers:** (1) Smaller, faster, keeps types. (2) `df["d"].dt.month`. (3) Groups time data by week.
- **Real use:** daily jobs that collect logs and sales data.

---

[← Day 7: Group, merge, pivot](../day-07-group-merge-pivot/day-07-group-merge-pivot.md) · [Course Index](../../README.md) · [Day 9: Visualization →](../day-09-visualization/day-09-visualization.md)
