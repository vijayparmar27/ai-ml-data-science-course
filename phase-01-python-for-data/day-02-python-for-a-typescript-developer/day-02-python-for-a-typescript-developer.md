# Day 2: Python for a TypeScript developer

**Phase:** Phase 1: Python for Data (Days 1–10)

- **Learn:** list and dict comprehensions, generators, decorators, type hints, dataclasses, Pydantic, context managers.
- **Practice:** read a large file with a generator and count words. Validate records with Pydantic.
- **Test:** (1) Python version of `arr.filter().map()`? (2) What does `yield` do? (3) Are type hints enforced at runtime?
- **Answers:** (1) `[f(x) for x in arr if cond(x)]`. (2) Returns values one at a time. (3) No. Pydantic validates, like Zod.
- **Real use:** generators process files too large for memory.

---

## Detailed Notes

### 1. TypeScript → Python Cheat Sheet

| TypeScript / Node.js | Python | Notes |
|---|---|---|
| `arr.filter(p).map(f)` | `[f(x) for x in arr if p(x)]` | List comprehension |
| `Object.fromEntries(...)` | `{k: v for k, v in pairs}` | Dict comprehension |
| `function* gen() { yield x }` | `def gen(): yield x` | Lazy generator (one item at a time) |
| HOF / `@decorator` (NestJS) | `@decorator` + `@functools.wraps` | Wraps a function to add behavior |
| `type` / `interface` | Type hints (`str`, `int \| None`) | Static only — **not** enforced at runtime |
| Plain data `class` / DTO | `@dataclass` | Auto `__init__`, `__repr__`, `__eq__` (no validation) |
| `zod` (`z.object(...)`) | `pydantic.BaseModel` | Parses, coerces, and validates at runtime |
| `try { ... } finally { close() }` | `with open(...) as f:` | Context manager (guaranteed cleanup) |

---

### 2. List & Dict Comprehensions

Compact, readable way to transform and filter collections.

```python
nums = [1, 2, 3, 4, 5, 6]

# List comprehension (filter + map)
evens_doubled = [n * 2 for n in nums if n % 2 == 0]
# -> [4, 8, 12]

# Dict comprehension
squares = {n: n * n for n in nums}
# -> {1: 1, 2: 4, 3: 9, 4: 16, 5: 25, 6: 36}

# Set comprehension (unique values)
remainders = {n % 3 for n in nums}
# -> {0, 1, 2}
```

> If a comprehension needs nested logic or is hard to read on one line, write a normal `for` loop.

---

### 3. Generators (`yield`)

Generators produce values **lazily** — one at a time — instead of building a whole list in RAM.

```python
from collections.abc import Iterator
from pathlib import Path

def iter_lines(path: Path) -> Iterator[str]:
    with path.open("r", encoding="utf-8") as file:
        for line in file:
            yield line.strip()  # pauses here; resumes on next iteration
```

- **List comprehension:** `[x * 2 for x in range(1_000_000)]` → allocates the whole list in memory.
- **Generator expression:** `(x * 2 for x in range(1_000_000))` → computes one item on demand.
- **Single-pass:** once you loop through a generator, it's exhausted (create it again to re-iterate).

---

### 4. Decorators (`@decorator`)

A decorator takes a function and returns a wrapped function (same pattern as FastAPI's `@app.get(...)` or higher-order functions in JS/TS).

```python
import functools
import time

def timer(fn):
    @functools.wraps(fn)  # preserves fn.__name__ and docstring
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = fn(*args, **kwargs)
        print(f"{fn.__name__}: {(time.perf_counter() - start) * 1000:.2f} ms")
        return result
    return wrapper

@timer
def slow_sum(n: int) -> int:
    return sum(range(n))
```

`@timer` above `def slow_sum` is shorthand for `slow_sum = timer(slow_sum)`.

---

### 5. Type Hints (Static Only)

Just like TypeScript strips types at compile time, Python **ignores type hints at runtime**.

```python
def greet(name: str, age: int | None = None) -> str:
    return f"Hi {name}" if age is None else f"Hi {name}, {age}"

greet(123)  # Runs with NO error in plain Python!
```

Check types before runtime with tools like `mypy` or `pyright` (and your editor's Pylance/Pyright diagnostics).

---

### 6. Dataclasses vs Pydantic

#### `@dataclass` (built-in, lightweight, NO runtime validation)

```python
from dataclasses import dataclass

@dataclass
class RawPoint:
    x: float
    y: float

p = RawPoint(x="bad", y=2.0)  # Accepted at runtime!
```

#### Pydantic `BaseModel` (runtime validation, like Zod)

Install once per project: `uv add pydantic`

```python
from pydantic import BaseModel, Field, ValidationError

class StudyLog(BaseModel):
    day: int = Field(ge=1, le=90)
    topic: str = Field(min_length=1)
    minutes: int = Field(gt=0)
    completed: bool = False

log = StudyLog.model_validate({"day": "1", "topic": "Setup", "minutes": "90"})
# Coerces "1" -> 1, "90" -> 90, completed defaults to False

log.model_dump()       # -> Python dict
log.model_dump_json()  # -> JSON string
```

When input fails validation, Pydantic raises `ValidationError` with exact field locations and messages (`exc.errors()`).

**Rule of thumb:**
- External/untrusted data (API requests, JSON/CSV rows, LLM structured outputs) → **Pydantic**
- Internal trusted structs inside your own Python code → **`@dataclass`**

---

### 7. Context Managers (`with`)

Guarantees setup and cleanup (closing files, DB connections, locks) even if an exception occurs.

```python
with open("notes.txt", encoding="utf-8") as file:
    text = file.read()
# file is automatically closed here
```

Write your own with `@contextmanager`:

```python
from contextlib import contextmanager

@contextmanager
def section(title: str):
    print(f"=== {title} ===")
    try:
        yield  # body of the `with` block runs here
    finally:
        print(f"=== end {title} ===")
```

---

### 8. Gotchas That Bite TypeScript Developers

```python
# 1. Mutable default arguments — Python reuses the SAME list across calls!
def bad_add(item: str, items: list[str] = []) -> list[str]:  # DON'T
    items.append(item)
    return items

def good_add(item: str, items: list[str] | None = None) -> list[str]:  # DO
    result = [] if items is None else list(items)
    result.append(item)
    return result

# 2. Truthiness — [], {}, "", 0 are ALL falsy (unlike JS where [] and {} are truthy)
if not []:
    print("empty list is falsy in Python")

# 3. `is` (identity) vs `==` (value equality) — always use `is None`
x = None
if x is None:
    print("use `is None`, not `== None`")

# 4. Division & power
5 / 2    # 2.5 (float division)
5 // 2   # 2   (floor/integer division)
2 ** 3   # 8   (exponent)

# 5. Aliasing vs shallow copy vs deep copy
import copy
a = [[1, 2], [3, 4]]
alias = a                   # same object!
shallow = a.copy()          # new outer list, SAME inner lists
deep = copy.deepcopy(a)     # completely independent copy
```

---

### 9. Everyday Python for ML Code

```python
# Iteration helpers
names = ["alice", "bob", "cara"]
scores = [92, 78, 95]

for i, name in enumerate(names):           # index + value
    print(i, name)

for name, score in zip(names, scores):     # pair lists together
    print(name, score)

any(s >= 95 for s in scores)               # True  (like .some())
all(s >= 70 for s in scores)               # True  (like .every())
sorted(zip(names, scores), key=lambda p: p[1], reverse=True)

# Unpacking & dict merge (like JS destructuring & spread)
first, *rest = [10, 20, 30, 40]            # first=10, rest=[20, 30, 40]
a, b = 1, 2
a, b = b, a                                # swap without temp var
merged = {"a": 1} | {"b": 2}               # like { ...d1, ...d2 }

# Slicing (preview for Day 3 NumPy!)
nums = [0, 1, 2, 3, 4, 5]
nums[1:4]     # [1, 2, 3]  (end index is exclusive)
nums[-1]      # 5          (last element)
nums[::-1]    # [5, 4, 3, 2, 1, 0]  (reverse)
nums[::2]     # [0, 2, 4]  (every 2nd element)
```

- **`collections`:** `Counter` (frequency counts), `defaultdict(list)` (auto-creates missing keys), `deque` (fast O(1) queue/stack at both ends).
- **Dunder (magic) methods:** `__len__`, `__getitem__`, `__repr__` — e.g., PyTorch `Dataset` implements `__len__` and `__getitem__`.
- **`if __name__ == "__main__":`** — ensures script code runs only when executed directly, not when imported by another module or test.

---

### 10. Typing & Pydantic Extras

```python
from typing import Literal, Protocol, TypedDict
from pydantic import BaseModel, ConfigDict, field_validator

# Literal = TypeScript string union type
Split = Literal["train", "val", "test"]

# TypedDict = types a plain dict shape (no class/runtime overhead)
class MetricRow(TypedDict):
    name: str
    value: float

# Protocol = structural typing (like TS `interface` duck typing)
class Scorer(Protocol):
    def score(self, text: str) -> float: ...

# Python 3.12+ inline generic syntax (replaces manual TypeVar boilerplate)
def first_item[T](items: list[T]) -> T:
    return items[0]

# Pydantic extras: strict mode, custom validator, JSON Schema (great for LLM outputs!)
class DatasetSplit(BaseModel):
    model_config = ConfigDict(strict=True)  # disables coercion like "10" -> 10
    split: Split
    size: int

    @field_validator("size")
    @classmethod
    def must_be_positive(cls, value: int) -> int:
        if value <= 0:
            raise ValueError("size must be > 0")
        return value

schema = DatasetSplit.model_json_schema()   # JSON Schema dict
```

---

### 11. Concurrency (`asyncio`) & Tooling

```python
import asyncio

async def fetch_score(item: str) -> str:
    await asyncio.sleep(0.05)  # simulates non-blocking network/LLM API call
    return f"{item}: ok"

async def run_batch() -> list[str]:
    # Like Promise.all([...]) in Node.js
    return await asyncio.gather(fetch_score("doc1"), fetch_score("doc2"))
```

- Use `asyncio` for **I/O-bound** work (parallel HTTP/LLM calls, FastAPI endpoints).
- For **CPU-bound** ML math, Python's event loop still blocks — use vectorized NumPy/PyTorch (C/Rust/CUDA under the hood) or separate worker processes.
- **Everyday tooling equivalents:**
  - `ruff` ≈ ESLint + Prettier
  - `pyright` / `mypy` ≈ `tsc --noEmit`
  - `pytest` ≈ Jest / Vitest

---

### 12. OOP Extras

```python
from abc import ABC, abstractmethod
from enum import StrEnum

# Enum (like TypeScript string enum / union)
class ModelStage(StrEnum):
    DEV = "dev"
    STAGING = "staging"
    PROD = "prod"

# ABC = abstract base class (like TS `abstract class`)
class BaseModelRunner(ABC):
    def __init__(self, name: str, stage: ModelStage = ModelStage.DEV) -> None:
        self._name = name
        self._stage = stage

    @property  # getter (access as runner.name, no parentheses)
    def name(self) -> str:
        return self._name

    @abstractmethod  # subclasses MUST implement this
    def predict(self, x: float) -> float: ...

class LinearRunner(BaseModelRunner):
    def __init__(self, name: str, weight: float, stage: ModelStage = ModelStage.DEV) -> None:
        super().__init__(name, stage)  # call parent __init__
        self.weight = weight

    def predict(self, x: float) -> float:
        return self.weight * x

    @classmethod  # alternative constructor (receives `cls`)
    def from_config(cls, config: dict[str, object]) -> "LinearRunner":
        return cls(name=str(config["name"]), weight=float(config["weight"]))

    @staticmethod  # pure helper attached to class (no self/cls)
    def is_valid_weight(w: float) -> bool:
        return w != 0.0
```

---

### 13. Exceptions

```python
class ModelLoadError(Exception):
    """Custom domain exception (name ends with Error)."""

def load_weight(raw: str) -> float:
    try:
        value = float(raw)
    except ValueError as err:
        # `raise ... from err` keeps the original traceback attached
        raise ModelLoadError(f"Bad weight value: {raw!r}") from err
    else:
        # runs ONLY when `try` succeeded with no exception
        return value
    finally:
        # ALWAYS runs (exception or not) — cleanup
        pass
```

> Always catch specific exception types (e.g., `ValueError`, `FileNotFoundError`), never bare `except:`.

---

### 14. Stdlib Gems

```python
from functools import lru_cache, partial
from itertools import chain, islice, product
import logging

# 1. match / case — structural pattern matching (Python 3.10+)
def route_event(event: dict[str, object]) -> str:
    match event:
        case {"type": "predict", "model": model}:
            return f"run {model}"
        case {"type": "health"}:
            return "ok"
        case _:
            return "unknown"

# 2. functools.lru_cache (memoization) & partial (pre-filled args)
@lru_cache(maxsize=128)
def fib(n: int) -> int:
    return n if n < 2 else fib(n - 1) + fib(n - 2)

def scale(factor: float, value: float) -> float:
    return factor * value

double = partial(scale, 2.0)  # double(7.0) -> 14.0

# 3. itertools — lazy iteration helpers
list(islice(range(100), 5))          # [0, 1, 2, 3, 4] (slice any generator!)
list(chain([1, 2], [3, 4]))          # [1, 2, 3, 4] (flatten one level)
list(product([0.1, 0.01], [16, 32])) # grid search pairs: (lr, batch_size)

# 4. logging — replaces print() in production code
logging.basicConfig(level=logging.INFO, format="%(levelname)s %(name)s: %(message)s")
logger = logging.getLogger(__name__)
logger.info("Training started for %s", "model-v1")  # lazy formatting with %s
```

---

### 15. Imports & Debugging

- **Package marker (`__init__.py`):** tells Python a directory is a package (see [`src/ai_ml_learn/__init__.py`](../../src/ai_ml_learn/__init__.py)). Can re-export key symbols.
- **Absolute imports** (preferred — clear and refactor-safe):
  ```python
  from ai_ml_learn.features import clean_text
  ```
- **Relative imports** (inside the same package only):
  ```python
  from .features import clean_text     # same folder
  from ..utils import load_config    # parent folder
  ```
  *(Relative imports fail if you run a submodule directly with `python file.py`; run with `uv run python -m ai_ml_learn.submodule` instead.)*
- **Built-in debugger (`breakpoint()`):** drops into `pdb` right at that line (like JS `debugger;`):
  - `n` (next line), `s` (step in), `c` (continue), `p var` (print variable), `q` (quit).
  - Never commit leftover `breakpoint()` calls!

---

### 16. Parallelism (`concurrent.futures`)

| Workload | Executor | Why |
|---|---|---|
| **I/O-bound** (HTTP/LLM APIs, disk reads) | `ThreadPoolExecutor` (or `asyncio`) | Releases the GIL while waiting on I/O |
| **CPU-bound** (heavy pure-Python loops) | `ProcessPoolExecutor` | Separate processes bypass the GIL across CPU cores |

```python
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor

def square(n: int) -> int:  # top-level function (required for macOS/Windows spawn!)
    return n * n

with ThreadPoolExecutor(max_workers=3) as pool:
    io_results = list(pool.map(fetch_id, [1, 2, 3]))

with ProcessPoolExecutor(max_workers=2) as pool:
    cpu_results = list(pool.map(square, [1, 2, 3, 4]))
```

> Always guard `ProcessPoolExecutor` with `if __name__ == "__main__":` so spawned child processes don't re-run your script endlessly.

---

### 17. Practice Scripts in This Folder

1. [`day02_practice.py`](./day02_practice.py) — comprehensions, `@timer` decorator, `@contextmanager`, generator word count on `ai-ml-data-science-90-day-course.md`, and `@dataclass` vs Pydantic validation:
   ```bash
   uv run python phase-01-python-for-data/day-02-python-for-a-typescript-developer/day02_practice.py
   ```
2. [`day02_extras.py`](./day02_extras.py) — gotchas, iteration/slicing helpers, `collections`, dunder methods, `Protocol`/`Literal`/`TypedDict`/3.12 generics, strict Pydantic + JSON Schema, `asyncio.gather`, OOP extras, exceptions, stdlib gems, and `concurrent.futures`:
   ```bash
   uv run python phase-01-python-for-data/day-02-python-for-a-typescript-developer/day02_extras.py
   ```

---

[← Day 1: Setup](../day-01-setup/day-01-setup.md) · [Course Index](../../README.md) · [Day 3: NumPy basics →](../day-03-numpy-basics/day-03-numpy-basics.md)
