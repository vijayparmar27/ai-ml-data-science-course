# Day 62: Embeddings

**Phase:** Phase 6: NLP, LLMs, RAG, Agents (Days 61–76)

- **Practice:** install `sentence-transformers`.
```python
from sentence_transformers import SentenceTransformer
m = SentenceTransformer("all-MiniLM-L6-v2")
v = m.encode(["reset password", "forgot my login", "pizza menu"],
             normalize_embeddings=True)
print(v @ v.T)
```
- **Test:** (1) What is an embedding? (2) Which two should be closest? (3) Can you mix vectors from two models?
- **Answers:** (1) A vector that carries meaning. (2) The first two. (3) No.
- **Real use:** semantic search and duplicate detection.

---

[← Day 61: Text basics](../day-61-text-basics/day-61-text-basics.md) · [Course Index](../../README.md) · [Day 63: Attention and transformers →](../day-63-attention-and-transformers/day-63-attention-and-transformers.md)
