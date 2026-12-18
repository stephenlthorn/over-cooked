from dataclasses import dataclass
from datetime import date, timedelta
from decimal import Decimal
from fractions import Fraction
import math

_PREFIX = "billing: "
_CENT = Decimal("0.01")


class BillingError(ValueError):
    def __init__(self, message: str = ""):
        super().__init__(_PREFIX + message)


class PeriodError(BillingError):
    pass


class CreditError(BillingError):
    pass


@dataclass(frozen=True)
class Charge:
    description: str
    amount: Decimal


@dataclass(frozen=True)
class Credit:
    id: str
    amount: Decimal
    expires: date | None


@dataclass(frozen=True)
class Settlement:
    charges_total: Decimal
    credits_used: tuple
    amount_due: Decimal
    remaining: tuple


def _cents(value, rounding="half_up") -> Decimal:
    q = Fraction(value) * 100
    if rounding == "half_up":
        n = math.floor(abs(q) + Fraction(1, 2))
    else:
        n = math.floor(abs(q))
    if q < 0:
        n = -n
    return (Decimal(n) / 100).quantize(_CENT)


def _check_period(start, end):
    if end <= start:
        raise PeriodError("period_end must be after period_start")


def prorate(amount, period_start, period_end, use_from, use_to):
    if not isinstance(amount, Decimal):
        raise TypeError("amount must be a Decimal")
    _check_period(period_start, period_end)
    if use_to < use_from:
        raise PeriodError("use_to is before use_from")
    total_days = (period_end - period_start).days
    first = max(use_from, period_start)
    last = min(use_to, period_end - timedelta(days=1))
    used = max(0, (last - first).days + 1)
    return _cents(Fraction(amount) * used / total_days)


def refund_unused(amount, period_start, period_end, cancelled_on):
    if not isinstance(amount, Decimal):
        raise TypeError("amount must be a Decimal")
    _check_period(period_start, period_end)
    if amount <= 0:
        raise BillingError("amount must be positive")
    total_days = (period_end - period_start).days
    unused = min(total_days, max(0, (period_end - cancelled_on).days - 1))
    refund = _cents(Fraction(amount) * unused / total_days, "down")
    if unused != total_days and refund < Decimal("0.50"):
        return Decimal("0.00")
    return refund


def apply_credits(charges, credits, on):
    seen = set()
    for c in credits:
        if c.amount <= 0:
            raise CreditError("credit amount must be positive")
        if c.id in seen:
            raise CreditError(f"duplicate credit id {c.id!r}")
        seen.add(c.id)
    total = sum((_cents(ch.amount) for ch in charges), Decimal("0.00"))
    usable = [(i, c) for i, c in enumerate(credits) if c.expires is None or c.expires >= on]
    due = total
    used = []
    left = {}
    order = sorted(usable, key=lambda ic: (ic[1].expires is None, ic[1].expires or date.min, ic[0]))
    for i, c in order:
        take = min(c.amount, due) if due > 0 else Decimal("0.00")
        if take > 0:
            used.append((c.id, take.quantize(_CENT)))
            due -= take
        left[i] = c.amount - take
    remaining = tuple(
        Credit(c.id, left[i], c.expires) for i, c in usable if left[i] > 0
    )
    return Settlement(total, tuple(used), due.quantize(_CENT), remaining)


def split_evenly(total, parts):
    if parts < 1:
        raise BillingError("parts must be at least 1")
    if total != total.quantize(_CENT):
        raise BillingError("total has more than two decimal places")
    cents = int(total * 100)
    base, extra = divmod(abs(cents), parts)
    sign = -1 if cents < 0 else 1
    return tuple(
        (Decimal(sign * (base + (1 if i < extra else 0))) / 100).quantize(_CENT)
        for i in range(parts)
    )


def tax(charges, rate, mode="per_line"):
    if not isinstance(rate, Decimal):
        raise TypeError("rate must be a Decimal")
    if mode not in ("per_line", "per_total"):
        raise BillingError("unknown mode")
    if rate < 0:
        raise BillingError("rate must not be negative")
    rounded = [_cents(c.amount) for c in charges]
    if mode == "per_line":
        return sum((_cents(Fraction(a) * Fraction(rate)) for a in rounded), Decimal("0.00"))
    return _cents(Fraction(sum(rounded, Decimal("0.00"))) * Fraction(rate))
