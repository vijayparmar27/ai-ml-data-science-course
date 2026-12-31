# Day 78: Node.js integration

**Phase:** Phase 7: MLOps and Production (Days 77–84)

- **Practice:** call the Python service from TypeScript with timeout, retry and Zod validation. Add a queue for slow jobs.
- **Test:** (1) Why a separate Python service? (2) Why a queue? (3) What if the model service is down?
- **Answers:** (1) Separate libraries and scaling. (2) Long jobs should not hold requests. (3) Return a fallback or clear error.
- **Real use:** a common company architecture.

---

[← Day 77: Model serving](../day-77-model-serving/day-77-model-serving.md) · [Course Index](../../README.md) · [Day 79: Docker →](../day-79-docker/day-79-docker.md)
