"""Signature reference only. Define everything in throttle.py; do not import this file."""
from collections.abc import Iterable
from dataclasses import dataclass
from decimal import Decimal


class ThrottleError(ValueError):
    pass


class OutOfOrderError(ThrottleError):
    pass


@dataclass(frozen=True)
class Decision:
    allowed: bool
    retry_after: Decimal


class SlidingWindowLimiter:
    def __init__(self, limit: int, window: int | Decimal, *, max_keys: int | None = None) -> None:
        raise NotImplementedError

    def check(self, key: str, now: int | Decimal) -> Decision:
        raise NotImplementedError

    def peek(self, key: str, now: int | Decimal) -> Decision:
        raise NotImplementedError

    def remaining(self, key: str, now: int | Decimal) -> int:
        raise NotImplementedError

    def forget(self, key: str) -> bool:
        raise NotImplementedError

    def keys(self) -> tuple[str, ...]:
        raise NotImplementedError

    def __len__(self) -> int:
        raise NotImplementedError

    def __contains__(self, key: object) -> bool:
        raise NotImplementedError


def backoff_delay(retry: int, *, base_ms: int = 100, factor: int | Decimal = 2,
                  cap_ms: int | None = None, min_ms: int = 0) -> int:
    raise NotImplementedError


def backoff_schedule(retries: int, *, base_ms: int = 100, factor: int | Decimal = 2,
                     cap_ms: int | None = None, min_ms: int = 0) -> tuple[int, ...]:
    raise NotImplementedError


def retry_budget(delays: Iterable[int], budget_ms: int, *, clip: bool = False) -> tuple[int, ...]:
    raise NotImplementedError


def next_delay_ms(retry: int, decision: Decision | None = None, *, base_ms: int = 100,
                  factor: int | Decimal = 2, cap_ms: int | None = None, min_ms: int = 0) -> int:
    raise NotImplementedError
