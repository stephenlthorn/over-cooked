from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True)
class Record:
    timestamp: datetime
    level: str
    source: str
    message: str
    stream: int | None = None
    line: int | None = None


@dataclass(frozen=True)
class MergeResult:
    records: list[Record]
    rejected: list[tuple[int, int]]


def parse_line(line: str) -> Record:
    raise NotImplementedError


def merge(streams: list[list[str]], min_level: str = "DEBUG") -> MergeResult:
    raise NotImplementedError
