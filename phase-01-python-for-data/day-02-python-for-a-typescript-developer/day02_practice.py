"""Day 2 practice: Python essentials for a TypeScript developer.

Run:
    uv run python phase-01-python-for-data/day-02-python-for-a-typescript-developer/day02_practice.py
"""

from collections import Counter
from collections.abc import Iterator
from contextlib import contextmanager
from dataclasses import dataclass
import functools
from pathlib import Path
import re
import time
from typing import Any, Callable, TypeVar

from pydantic import BaseModel, Field, ValidationError

T = TypeVar("T")

COURSE_FILE = Path(__file__).resolve().parents[2] / "ai-ml-data-science-90-day-course.md"
WORD_RE = re.compile(r"[a-zA-Z0-9]+")


# 1. Decorator (like a higher-order function wrapper in TS/JS)
def timer(fn: Callable[..., T]) -> Callable[..., T]:
    @functools.wraps(fn)
    def wrapper(*args: Any, **kwargs: Any) -> T:
        start = time.perf_counter()
        result = fn(*args, **kwargs)
        elapsed_ms = (time.perf_counter() - start) * 1000
        print(f"[timer] {fn.__name__} took {elapsed_ms:.2f} ms")
        return result

    return wrapper


# 2. Custom context manager (like try { ... } finally { cleanup() })
@contextmanager
def section(title: str) -> Iterator[None]:
    print(f"\n=== {title} ===")
    try:
        yield
    finally:
        pass


# 3. Generator + context manager to stream a file word-by-word (O(1) line memory)
def iter_words(path: Path) -> Iterator[str]:
    with path.open("r", encoding="utf-8") as file:
        for line in file:
            for word in WORD_RE.findall(line.lower()):
                yield word


@timer
def count_words(path: Path) -> tuple[int, list[tuple[str, int]]]:
    counter = Counter(iter_words(path))
    return sum(counter.values()), counter.most_common(10)


# 4. Dataclass (no runtime validation) vs Pydantic BaseModel (like Zod)
@dataclass
class RawPoint:
    x: float
    y: float


class StudyLog(BaseModel):
    day: int = Field(ge=1, le=90)
    topic: str = Field(min_length=1)
    minutes: int = Field(gt=0)
    completed: bool = False


def validate_study_logs(raw_records: list[dict[str, Any]]) -> tuple[list[StudyLog], list[str]]:
    valid: list[StudyLog] = []
    errors: list[str] = []

    for index, record in enumerate(raw_records, start=1):
        try:
            valid.append(StudyLog.model_validate(record))
        except ValidationError as exc:
            first_error = exc.errors()[0]
            field = ".".join(str(part) for part in first_error["loc"])
            errors.append(f"record #{index} ({field}): {first_error['msg']}")

    return valid, errors


def main() -> None:
    # Comprehensions (Python version of .filter().map() and Object.fromEntries)
    with section("Comprehensions"):
        nums = [1, 2, 3, 4, 5, 6]
        evens_doubled = [n * 2 for n in nums if n % 2 == 0]
        squares = {n: n * n for n in nums}
        print("evens_doubled:", evens_doubled)
        print("squares:", squares)

    # Generator word count on the 90-day course file
    with section("Generator Word Count"):
        total_words, top_words = count_words(COURSE_FILE)
        print(f"File: {COURSE_FILE.name}")
        print(f"Total words: {total_words}")
        print("Top 10 words:", top_words)

    # Type hints and dataclass are NOT enforced at runtime
    with section("Dataclass vs Pydantic"):
        unchecked = RawPoint(x="not-a-float", y=2.0)  # type: ignore[arg-type]
        print("Dataclass accepted bad input at runtime:", unchecked)

        raw_records: list[dict[str, Any]] = [
            {"day": "1", "topic": "Setup", "minutes": "90", "completed": True},  # coerced!
            {"day": 2, "topic": "Python for TS devs", "minutes": 120, "completed": False},
            {"day": 0, "topic": "Invalid day", "minutes": 60},  # day < 1
            {"day": 3, "topic": "", "minutes": -15},  # empty topic & negative minutes
            {"day": "bad", "topic": "Bad type", "minutes": 30},  # non-numeric day
        ]
        valid, errors = validate_study_logs(raw_records)
        print(f"Valid ({len(valid)}):")
        for log in valid:
            print(" ", log.model_dump())
        print(f"Invalid ({len(errors)}):")
        for err in errors:
            print(" ", err)


if __name__ == "__main__":
    main()
