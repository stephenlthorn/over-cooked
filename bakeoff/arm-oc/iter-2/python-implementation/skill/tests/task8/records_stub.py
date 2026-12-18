from collections.abc import Mapping, Sequence
from dataclasses import dataclass
from decimal import Decimal
from typing import Any


class RecordError(ValueError):
    def __init__(self, detail: str, row: int | None = None, column: str | None = None):
        raise NotImplementedError


@dataclass(frozen=True)
class Column:
    name: str
    kind: str = "str"
    required: bool = True
    default: Any = None


@dataclass(frozen=True)
class Summary:
    count: int
    missing: int
    total: Decimal
    minimum: Decimal | None
    maximum: Decimal | None
    mean: Decimal | None


def tokenize(text: str) -> list[list[str | None]]:
    raise NotImplementedError


def load(text: str, columns: Sequence[Column]) -> list[dict[str, Any]]:
    raise NotImplementedError


def dedupe(rows: Sequence[Mapping[str, Any]], key: Sequence[str], keep: str = "last") -> list[dict[str, Any]]:
    raise NotImplementedError


def summarize(rows: Sequence[Mapping[str, Any]], column: str) -> Summary:
    raise NotImplementedError
