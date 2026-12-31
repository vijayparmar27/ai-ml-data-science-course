# Day 77: Model serving

**Phase:** Phase 7: MLOps and Production (Days 77–84)

- **Practice:**
```python
from contextlib import asynccontextmanager
import joblib, pandas as pd
from fastapi import FastAPI
from pydantic import BaseModel

models = {}

@asynccontextmanager
async def lifespan(app: FastAPI):
    models["churn"] = joblib.load("model.joblib")
    yield

app = FastAPI(lifespan=lifespan)

class Customer(BaseModel):
    tenure: int
    monthly_charges: float

@app.post("/predict")
def predict(c: Customer):
    df = pd.DataFrame([c.model_dump()])
    p = models["churn"].predict_proba(df)[0, 1]
    return {"churn_probability": float(p)}
```
- **Test:** (1) Why load at startup? (2) Why `def` and not `async def` here? (3) Batch or real-time for a nightly report?
- **Answers:** (1) Speed. (2) CPU work would block the event loop; FastAPI runs `def` in a thread pool. (3) Batch.
- **Real use:** this is how other services use your model. Train the model on the same column names.

---

[← Day 76: Project 5, RAG assistant](../../phase-06-nlp-llms-rag-agents/day-76-project-5-rag-assistant/day-76-project-5-rag-assistant.md) · [Course Index](../../README.md) · [Day 78: Node.js integration →](../day-78-node-js-integration/day-78-node-js-integration.md)
