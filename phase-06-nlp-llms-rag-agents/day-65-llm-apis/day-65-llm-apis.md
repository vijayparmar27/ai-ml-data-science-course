# Day 65: LLM APIs

**Phase:** Phase 6: NLP, LLMs, RAG, Agents (Days 61–76)

- **Learn:** system and user messages, context window, temperature, streaming, retries, cost.
- **Practice:** call one LLM API from Python and TypeScript. Keep the model name in an environment variable.
- **Test:** (1) Lower temperature gives? (2) Does the API remember past calls by itself? (3) What to do on rate limit?
- **Answers:** (1) Less random output. (2) Basic chat calls usually do not; send history. (3) Retry with backoff.
- **Real use:** chat and writing features in products.

---

[← Day 64: Hugging Face](../day-64-hugging-face/day-64-hugging-face.md) · [Course Index](../../README.md) · [Day 66: Prompting →](../day-66-prompting/day-66-prompting.md)
