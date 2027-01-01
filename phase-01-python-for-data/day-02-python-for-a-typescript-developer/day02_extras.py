"""Day 2 extras: TS -> Python gotchas, everyday helpers, typing, Pydantic & asyncio.

Run:
    uv run python phase-01-python-for-data/day-02-python-for-a-typescript-developer/day02_extras.py
"""

from abc import ABC, abstractmethod
import asyncio
from collections import defaultdict, deque
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
import copy
from enum import StrEnum
from functools import lru_cache, partial
from itertools import chain, islice, product
import logging
import time
from typing import Literal, Protocol, TypedDict

from pydantic import BaseModel, ConfigDict, ValidationError, field_validator


# --- 1. Gotchas ---
def demo_gotchas() -> None:
    print("=== Gotchas ===")

    def bad_add(item: str, items: list[str] = []) -> list[str]:  # noqa: B006
        items.append(item)
        return items

    def good_add(item: str, items: list[str] | None = None) -> list[str]:
        result = [] if items is None else list(items)
        result.append(item)
        return result

    print("bad_add (reused list):", bad_add("a"), "->", bad_add("b"))
    print("good_add (safe):      ", good_add("a"), "->", good_add("b"))
    print("bool([]), bool({}), bool(''):", bool([]), bool({}), bool(""))
    print("5 / 2, 5 // 2, 2 ** 3:", 5 / 2, 5 // 2, 2**3)

    x = None
    print("x is None:", x is None)

    original = [[1, 2], [3, 4]]
    shallow = original.copy()
    deep = copy.deepcopy(original)
    original[0].append(99)
    print("after mutating original[0] -> shallow:", shallow, "| deep:", deep)


# --- 2. Iteration, slicing, collections & dunder methods ---
class TinyDataset:
    """Minimal example of the __len__ / __getitem__ pattern used by PyTorch Dataset."""

    def __init__(self, rows: list[int]) -> None:
        self._rows = rows

    def __len__(self) -> int:
        return len(self._rows)

    def __getitem__(self, index: int) -> int:
        return self._rows[index]


def demo_everyday_python() -> None:
    print("\n=== Everyday Python ===")
    names = ["alice", "bob", "cara"]
    scores = [92, 78, 95]

    print("enumerate:", list(enumerate(names)))
    print("zip:", list(zip(names, scores)))
    print("any>=95 / all>=70:", any(s >= 95 for s in scores), all(s >= 70 for s in scores))
    print("sorted desc:", sorted(zip(names, scores), key=lambda p: p[1], reverse=True))

    first, *rest = [10, 20, 30, 40]
    merged = {"a": 1} | {"b": 2}
    nums = [0, 1, 2, 3, 4, 5]
    print("unpacking:", first, rest, "| merged:", merged)
    print("slices [1:4], [-1], [::-1], [::2]:", nums[1:4], nums[-1], nums[::-1], nums[::2])

    grouped: defaultdict[str, list[int]] = defaultdict(list)
    for tag, val in [("a", 1), ("b", 2), ("a", 3)]:
        grouped[tag].append(val)
    queue: deque[str] = deque(["step1", "step2"])
    queue.append("step3")
    print("defaultdict:", dict(grouped), "| deque popleft:", queue.popleft())

    ds = TinyDataset([10, 20, 30])
    print("TinyDataset len/ds[1]:", len(ds), ds[1])


# --- 3. Typing (Protocol, Literal, TypedDict, 3.12 generics) & Pydantic extras ---
Split = Literal["train", "val", "test"]


class MetricRow(TypedDict):
    name: str
    value: float


class Scorer(Protocol):
    def score(self, text: str) -> float: ...


class LengthScorer:
    def score(self, text: str) -> float:
        return float(len(text))


def evaluate(scorer: Scorer, text: str) -> MetricRow:
    return {"name": "length", "value": scorer.score(text)}


def first_item[T](items: list[T]) -> T:
    return items[0]


class DatasetSplit(BaseModel):
    model_config = ConfigDict(strict=True)
    split: Split
    size: int

    @field_validator("size")
    @classmethod
    def must_be_positive(cls, value: int) -> int:
        if value <= 0:
            raise ValueError("size must be > 0")
        return value


def demo_typing_and_pydantic() -> None:
    print("\n=== Typing & Pydantic Extras ===")
    print("Protocol + TypedDict:", evaluate(LengthScorer(), "hello"))
    print("Generic first_item:", first_item(["train", "val", "test"]))

    valid = DatasetSplit(split="train", size=100)
    print("Strict valid:", valid)
    for bad in [{"split": "train", "size": "100"}, {"split": "prod", "size": 10}, {"split": "val", "size": 0}]:
        try:
            DatasetSplit.model_validate(bad)
        except ValidationError as exc:
            err = exc.errors()[0]
            print(f"Rejected {bad} -> {err['loc'][0]}: {err['msg']}")
    print("JSON schema keys:", list(DatasetSplit.model_json_schema()["properties"].keys()))


# --- 4. Asyncio (like Promise.all) ---
async def fetch_score(item: str) -> str:
    await asyncio.sleep(0.05)
    return f"{item}: ok"


async def demo_asyncio() -> None:
    print("\n=== Asyncio ===")
    results = await asyncio.gather(fetch_score("doc1"), fetch_score("doc2"), fetch_score("doc3"))
    print("asyncio.gather:", results)


# --- 5. OOP extras (@property, @classmethod, @staticmethod, super, ABC, Enum) ---
class ModelStage(StrEnum):
    DEV = "dev"
    STAGING = "staging"
    PROD = "prod"


class BaseModelRunner(ABC):
    def __init__(self, name: str, stage: ModelStage = ModelStage.DEV) -> None:
        self._name = name
        self._stage = stage

    @property
    def name(self) -> str:
        return self._name

    @abstractmethod
    def predict(self, x: float) -> float: ...


class LinearRunner(BaseModelRunner):
    def __init__(self, name: str, weight: float, stage: ModelStage = ModelStage.DEV) -> None:
        super().__init__(name, stage)
        self.weight = weight

    def predict(self, x: float) -> float:
        return self.weight * x

    @classmethod
    def from_config(cls, config: dict[str, str | float]) -> "LinearRunner":
        return cls(name=str(config["name"]), weight=float(config["weight"]))

    @staticmethod
    def is_valid_weight(weight: float) -> bool:
        return weight != 0.0


def demo_oop_extras() -> None:
    print("\n=== OOP Extras ===")
    runner = LinearRunner.from_config({"name": "price-v1", "weight": 2.5})
    print("runner.name:", runner.name, "| stage:", ModelStage.PROD)
    print("predict(4):", runner.predict(4), "| valid weight:", LinearRunner.is_valid_weight(2.5))


# --- 6. Exceptions (custom, try/except/else/finally, raise ... from err) ---
class ModelLoadError(Exception):
    """Custom exception raised when model config cannot be parsed."""


def parse_weight(raw: str) -> float:
    cleaned = False
    try:
        value = float(raw)
    except ValueError as err:
        raise ModelLoadError(f"Bad weight value: {raw!r}") from err
    else:
        return value
    finally:
        cleaned = True
        assert cleaned


def demo_exceptions() -> None:
    print("\n=== Exceptions ===")
    print("parse_weight('3.5'):", parse_weight("3.5"))
    try:
        parse_weight("oops")
    except ModelLoadError as exc:
        print("caught:", exc, "| cause:", type(exc.__cause__).__name__)


# --- 7. Stdlib gems (match/case, lru_cache, partial, itertools, logging) ---
def route_event(event: dict[str, object]) -> str:
    match event:
        case {"type": "predict", "model": model}:
            return f"run {model}"
        case {"type": "health"}:
            return "ok"
        case _:
            return "unknown"


@lru_cache(maxsize=128)
def fib(n: int) -> int:
    return n if n < 2 else fib(n - 1) + fib(n - 2)


def scale(factor: float, value: float) -> float:
    return factor * value


def demo_stdlib_gems() -> None:
    print("\n=== Stdlib Gems ===")
    print("match/case:", route_event({"type": "predict", "model": "v1"}), "|", route_event({"type": "other"}))
    print("lru_cache fib(30):", fib(30), "| cache_info:", fib.cache_info())
    double = partial(scale, 2.0)
    print("partial double(7):", double(7.0))
    print("islice:", list(islice(range(100), 5)))
    print("chain:", list(chain([1, 2], [3, 4])))
    print("product (grid search):", list(product([0.1, 0.01], [16, 32])))

    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(name)s: %(message)s")
    logger = logging.getLogger("day02_extras")
    logger.info("Training started for %s", "model-v1")


# --- 8. Parallelism (ThreadPoolExecutor for I/O, ProcessPoolExecutor for CPU) ---
def simulated_io(item_id: int) -> str:
    time.sleep(0.05)
    return f"fetched-{item_id}"


def cpu_square(n: int) -> int:
    # Must be top-level so ProcessPoolExecutor can pickle it on macOS/Windows.
    return n * n


def demo_parallelism() -> None:
    print("\n=== Parallelism ===")
    with ThreadPoolExecutor(max_workers=3) as pool:
        print("ThreadPoolExecutor:", list(pool.map(simulated_io, [1, 2, 3])))
    with ProcessPoolExecutor(max_workers=2) as pool:
        print("ProcessPoolExecutor:", list(pool.map(cpu_square, [1, 2, 3, 4])))
    # Debugging tip: drop `breakpoint()` anywhere to pause in pdb (n/s/c/p var/q).


def main() -> None:
    demo_gotchas()
    demo_everyday_python()
    demo_typing_and_pydantic()
    asyncio.run(demo_asyncio())
    demo_oop_extras()
    demo_exceptions()
    demo_stdlib_gems()
    demo_parallelism()


if __name__ == "__main__":
    main()
