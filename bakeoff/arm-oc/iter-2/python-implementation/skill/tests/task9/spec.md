# Task 9: sliding-window limiter and retry delays

Put the code in `throttle.py` (Python 3.11, standard library only). A signature-only stub is in `throttle_stub.py`; it is a reference for names, not something to import: every helper type (`Decision`, the exceptions) must be defined in `throttle.py` itself. Expose exactly these names:

```python
class ThrottleError(ValueError): ...
class OutOfOrderError(ThrottleError): ...

@dataclass(frozen=True)
class Decision:
    allowed: bool
    retry_after: Decimal        # seconds

class SlidingWindowLimiter:
    def __init__(self, limit: int, window: int | Decimal, *, max_keys: int | None = None) -> None: ...
    def check(self, key: str, now: int | Decimal) -> Decision: ...
    def peek(self, key: str, now: int | Decimal) -> Decision: ...
    def remaining(self, key: str, now: int | Decimal) -> int: ...
    def forget(self, key: str) -> bool: ...
    def keys(self) -> tuple[str, ...]: ...
    def __len__(self) -> int: ...
    def __contains__(self, key: object) -> bool: ...

def backoff_delay(retry: int, *, base_ms: int = 100, factor: int | Decimal = 2,
                  cap_ms: int | None = None, min_ms: int = 0) -> int: ...
def backoff_schedule(retries: int, *, base_ms: int = 100, factor: int | Decimal = 2,
                     cap_ms: int | None = None, min_ms: int = 0) -> tuple[int, ...]: ...
def retry_budget(delays: Iterable[int], budget_ms: int, *, clip: bool = False) -> tuple[int, ...]: ...
def next_delay_ms(retry: int, decision: Decision | None = None, *, base_ms: int = 100,
                  factor: int | Decimal = 2, cap_ms: int | None = None, min_ms: int = 0) -> int: ...
```

## Errors

Every error this module raises for a bad argument is a `ThrottleError` (or the subclass named below), and its message starts with the exact text `throttle: `. That includes wrong types: a float where a number is needed is a `ThrottleError`, never a bare `TypeError`. A call that raises changes nothing: no key is created, no hit is recorded, no timestamp is remembered.

## The limiter

Times are seconds, given as an `int` or a finite `Decimal`; a `float`, a `str`, `None`, or a `Decimal` NaN or infinity is a `ThrottleError`. `window` follows the same type rule and must be greater than zero. `limit` must be an int of at least 1. Arithmetic is exact (use `Decimal`, never `float`).

A limiter keeps, per key, the times of its recorded hits. A hit made at time `t` counts at time `now` while `now < t + window`; at exactly `t + window` it no longer counts (it expires on the boundary, it does not survive it). `check(key, now)` counts the key's hits at `now`; if fewer than `limit` are counted the call is allowed and a hit is recorded at `now`, otherwise it is denied and nothing is recorded. It returns a `Decision`. For an allowed decision `retry_after` is `Decimal("0")`. For a denied one it is exactly the seconds from `now` until the oldest counted hit expires (`oldest + window - now`), as an unrounded `Decimal`; it is always greater than zero.

`peek(key, now)` returns the `Decision` that `check` would return, without recording anything or creating the key. `remaining(key, now)` is `limit` minus the hits counted at `now`, as an int, never negative; for a key never seen it is `limit`. `forget(key)` drops everything known about the key, including the timestamp described next, and returns `True` if the key was known and `False` otherwise. `keys()` returns the known keys as a tuple in the order they were first created (a later `check` of an existing key does not move it), `len(limiter)` is their count, and `key in limiter` is `False` for anything that is not a known key, including non-strings, without raising.

Timestamps for one key must not go backwards. The limiter remembers, per key, the latest `now` given to `check` (allowed or denied). If `check`, `peek` or `remaining` is called for that key with an earlier `now`, it raises `OutOfOrderError`; an equal `now` is fine. `peek` and `remaining` never move the remembered timestamp. Other keys are unaffected, since the ordering is per key. When a call would be both out of order and denied, the `OutOfOrderError` is what you get.

Keys are `str`. They are compared exactly: `"A"`, `"a"` and `"a "` are three different keys, and the empty string is a valid key. A non-`str` key is a `ThrottleError` for every method that takes a key (except `__contains__`, above).

With `max_keys` set, the limiter tracks at most that many keys. When `check` is about to create a new key and the limiter already holds `max_keys` keys, it first drops every key that has no hits counted at that `now` (all of them, not only enough to make room); if it is still full it then evicts the single key whose latest `check` time is oldest, breaking a tie in favour of the key that was created first. An evicted or dropped key is forgotten completely, so if it comes back later it is a new key with no history and no remembered timestamp. This clean-up happens only in that situation: `check` of an existing key, `peek` and `remaining` never remove keys, so a key whose hits have all expired stays listed until a new key needs the room. Without `max_keys` nothing is ever evicted.

## Backoff

`backoff_delay(retry, ...)` is the wait before retry number `retry`, in whole milliseconds. Retries are numbered from 1; `retry` below 1 is a `ThrottleError`. The exact value is `base_ms * factor ** (retry - 1)`, computed exactly from `base_ms` and the exponent (each delay is never derived from the previous rounded delay), then rounded to an integer with ties going up (4.5 becomes 5, 0.5 becomes 1). `min_ms` is a floor and `cap_ms` a ceiling; `cap_ms=None` means no ceiling. The floor is applied first and the ceiling last, so if `min_ms` is larger than `cap_ms` every delay equals `cap_ms`. `base_ms`, `min_ms` and `cap_ms` are ints of at least 0 (`cap_ms=0` is allowed). `factor` is an int or `Decimal` of at least 1 (1 gives a constant delay); a float factor, or any other type, is a `ThrottleError`.

`backoff_schedule(retries, ...)` returns the delays for retries 1 to `retries` as a tuple of ints; `retries=0` gives `()`, a negative or non-int `retries` is a `ThrottleError`, and all the other arguments are validated even when `retries` is 0.

## Budget and combining

`retry_budget(delays, budget_ms, clip=False)` returns, as a tuple, the longest prefix of `delays` whose running total stays within `budget_ms` (a total equal to the budget fits). It stops at the first delay that does not fit even if later, smaller ones would. `delays` may be any iterable of ints of at least 0; every element is validated before anything is returned, including elements past the point where the prefix would stop. `budget_ms` is an int of at least 0. The input is not modified. With `clip=True` the first delay that does not fit is not dropped but replaced by what is left of the budget, and then the result ends.

`next_delay_ms(retry, decision, ...)` is the wait to use before a retry. It starts from `backoff_delay` with the same arguments. If `decision` is a denied `Decision`, the server-style wait `retry_after` is converted to milliseconds, rounded up to the next whole millisecond (waiting less would just be denied again), and the larger of the two numbers is returned. `decision` of `None` or an allowed `Decision` leaves the backoff delay unchanged. `decision` of any other type is a `ThrottleError`.

## Notes

`cap_ms` limits only the backoff part: a `retry_after` wait is never reduced by it. Rounding differs deliberately between the two conversions (half-up for backoff, always upward for `retry_after`). A `Decision` returned by a denied `peek` and one returned by a denied `check` at the same time are equal.

## Examples

```python
lim = SlidingWindowLimiter(2, 10)
lim.check("u", 0); lim.check("u", 3)
lim.check("u", 5)                  # Decision(False, Decimal("5"))
backoff_schedule(4)                # (100, 200, 400, 800)
retry_budget((300, 300, 300), 700, clip=True)   # (300, 300, 100)
retry_budget((300, 300), 600, clip=True)        # (300, 300)
retry_budget((500,), 200, clip=True)            # (200,)
```
