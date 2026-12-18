from collections.abc import Iterable
from dataclasses import dataclass
from decimal import Decimal, ROUND_CEILING
from fractions import Fraction


class ThrottleError(ValueError):
    def __init__(self, message: str) -> None:
        super().__init__("throttle: " + message)


class OutOfOrderError(ThrottleError):
    pass


@dataclass(frozen=True)
class Decision:
    allowed: bool
    retry_after: Decimal


def _is_int(value) -> bool:
    return isinstance(value, int) and not isinstance(value, bool)


def _number(value, name: str) -> Decimal:
    if _is_int(value):
        return Decimal(value)
    if isinstance(value, Decimal) and value.is_finite():
        return value
    raise ThrottleError(f"{name} must be an int or a finite Decimal")


def _key(key) -> str:
    if not isinstance(key, str):
        raise ThrottleError("key must be a str")
    return key


def _int_at_least(value, minimum: int, name: str) -> int:
    if not _is_int(value) or value < minimum:
        raise ThrottleError(f"{name} must be an int >= {minimum}")
    return value


class SlidingWindowLimiter:
    def __init__(self, limit, window, *, max_keys=None) -> None:
        self._limit = _int_at_least(limit, 1, "limit")
        self._window = _number(window, "window")
        if self._window <= 0:
            raise ThrottleError("window must be greater than zero")
        self._max_keys = max_keys
        self._state: dict[str, list] = {}

    def _counted(self, hits, now):
        return [t for t in hits if now < t + self._window]

    def _guard(self, key, now):
        key = _key(key)
        now = _number(now, "now")
        state = self._state.get(key)
        if state is not None and now < state[1]:
            raise OutOfOrderError("timestamp is earlier than the last check for this key")
        return key, now, state

    def _decide(self, state, now) -> Decision:
        counted = self._counted(state[0], now) if state else []
        if len(counted) < self._limit:
            return Decision(True, Decimal(0))
        return Decision(False, counted[0] + self._window - now)

    def check(self, key, now) -> Decision:
        key, now, state = self._guard(key, now)
        if state is None:
            if self._max_keys is not None and len(self._state) >= self._max_keys:
                for other in [k for k, s in self._state.items() if not self._counted(s[0], now)]:
                    del self._state[other]
                if len(self._state) >= self._max_keys:
                    victim = min(self._state, key=lambda k: self._state[k][1])
                    del self._state[victim]
            state = [[], now]
            self._state[key] = state
        decision = self._decide(state, now)
        state[1] = now
        if decision.allowed:
            state[0].append(now)
        return decision

    def peek(self, key, now) -> Decision:
        _, now, state = self._guard(key, now)
        return self._decide(state, now)

    def remaining(self, key, now) -> int:
        _, now, state = self._guard(key, now)
        if state is None:
            return self._limit
        return self._limit - len(self._counted(state[0], now))

    def forget(self, key) -> bool:
        return self._state.pop(_key(key), None) is not None

    def keys(self) -> tuple[str, ...]:
        return tuple(self._state)

    def __len__(self) -> int:
        return len(self._state)

    def __contains__(self, key: object) -> bool:
        return isinstance(key, str) and key in self._state


def _validate_backoff(base_ms, factor, cap_ms, min_ms):
    _int_at_least(base_ms, 0, "base_ms")
    _int_at_least(min_ms, 0, "min_ms")
    if cap_ms is not None:
        _int_at_least(cap_ms, 0, "cap_ms")
    if not (_is_int(factor) or (isinstance(factor, Decimal) and factor.is_finite())) or factor < 1:
        raise ThrottleError("factor must be an int or Decimal >= 1")


def backoff_delay(retry, *, base_ms=100, factor=2, cap_ms=None, min_ms=0) -> int:
    _int_at_least(retry, 1, "retry")
    _validate_backoff(base_ms, factor, cap_ms, min_ms)
    exact = Fraction(base_ms) * Fraction(factor) ** (retry - 1)
    rounded = (2 * exact.numerator + exact.denominator) // (2 * exact.denominator)
    delay = max(rounded, min_ms)
    if cap_ms is not None:
        delay = min(delay, cap_ms)
    return delay


def backoff_schedule(retries, *, base_ms=100, factor=2, cap_ms=None, min_ms=0) -> tuple[int, ...]:
    _int_at_least(retries, 0, "retries")
    _validate_backoff(base_ms, factor, cap_ms, min_ms)
    return tuple(
        backoff_delay(n, base_ms=base_ms, factor=factor, cap_ms=cap_ms, min_ms=min_ms)
        for n in range(1, retries + 1)
    )


def retry_budget(delays: Iterable[int], budget_ms, *, clip: bool = False) -> tuple[int, ...]:
    items = list(delays)
    for d in items:
        _int_at_least(d, 0, "delay")
    _int_at_least(budget_ms, 0, "budget_ms")
    out: list[int] = []
    spent = 0
    for d in items:
        if spent + d <= budget_ms:
            out.append(d)
            spent += d
            continue
        if clip and budget_ms - spent > 0:
            out.append(budget_ms - spent)
        break
    return tuple(out)


def next_delay_ms(retry, decision=None, *, base_ms=100, factor=2, cap_ms=None, min_ms=0) -> int:
    delay = backoff_delay(retry, base_ms=base_ms, factor=factor, cap_ms=cap_ms, min_ms=min_ms)
    if decision is None:
        return delay
    if not isinstance(decision, Decision):
        raise ThrottleError("decision must be a Decision or None")
    if decision.allowed:
        return delay
    wait_ms = int((decision.retry_after * 1000).to_integral_value(rounding=ROUND_CEILING))
    return max(delay, wait_ms)
