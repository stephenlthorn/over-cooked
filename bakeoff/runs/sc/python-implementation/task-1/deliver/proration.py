import re
from datetime import date, datetime
from decimal import ROUND_HALF_UP, Decimal, localcontext

CENT = Decimal("0.01")
_PRICE_PATTERN = re.compile(r"[0-9]+(\.[0-9]+)?")


def _cents(value: Decimal) -> Decimal:
    return value.quantize(CENT, rounding=ROUND_HALF_UP)


def _is_plain_date(value) -> bool:
    return isinstance(value, date) and not isinstance(value, datetime)


def _parse_prices(prices: dict[str, str]) -> dict[str, Decimal]:
    parsed = {}
    for plan, text in prices.items():
        if not isinstance(text, str):
            raise TypeError(f"price for plan {plan!r} must be a decimal string, got {type(text).__name__}")
        if not _PRICE_PATTERN.fullmatch(text):
            raise ValueError(f"price for plan {plan!r} is not a non-negative decimal string: {text!r}")
        parsed[plan] = Decimal(text)
    return parsed


def _check_money_param(name: str, value) -> Decimal:
    if isinstance(value, bool) or not isinstance(value, (Decimal, int)):
        raise TypeError(f"{name} must be a Decimal, got {type(value).__name__}")
    value = Decimal(value)
    if not value.is_finite():
        raise ValueError(f"{name} must be finite, got {value}")
    if value < 0:
        raise ValueError(f"{name} must not be negative, got {value}")
    return value


def _validate_segment(segment, prices: dict[str, Decimal]) -> tuple[str, date, int]:
    if not isinstance(segment, dict):
        raise ValueError(f"segment must be a dict, got {segment!r}")
    missing = [key for key in ("plan", "start", "quantity") if key not in segment]
    if missing:
        raise ValueError(f"segment {segment!r} is missing {', '.join(missing)}")
    plan, start, quantity = segment["plan"], segment["start"], segment["quantity"]
    if not isinstance(plan, str):
        raise ValueError(f"segment plan must be a str, got {plan!r}")
    if plan not in prices:
        raise ValueError(f"unknown plan {plan!r}: not in prices")
    if not _is_plain_date(start):
        raise ValueError(f"segment start must be a date, got {start!r}")
    if type(quantity) is not int or quantity < 0:
        raise ValueError(f"segment quantity must be a non-negative int, got {quantity!r}")
    return plan, start, quantity


def _effective_segments(segments, period_start: date, period_end: date):
    by_start = {}
    for plan, start, quantity in segments:
        by_start[start] = (plan, quantity)
    ordered = sorted(by_start.items())
    in_effect_at_start = [item for item in ordered if item[0] <= period_start][-1:]
    inside = [item for item in ordered if period_start < item[0] < period_end]
    return [(max(start, period_start), plan, quantity) for start, (plan, quantity) in in_effect_at_start + inside]


def _stretches(effective, period_end: date):
    ends = [start for start, _, _ in effective[1:]] + [period_end]
    merged = []
    for (start, plan, quantity), end in zip(effective, ends):
        if merged and merged[-1][2] == plan and merged[-1][3] == quantity:
            merged[-1] = (merged[-1][0], end, plan, quantity)
        else:
            merged.append((start, end, plan, quantity))
    return merged


def build_invoice(
    period_start: date,
    period_end: date,
    segments: list[dict],
    prices: dict[str, str],
    tax_rate: Decimal = Decimal("0"),
    credit: Decimal = Decimal("0"),
) -> dict:
    if not _is_plain_date(period_start) or not _is_plain_date(period_end):
        raise TypeError("period_start and period_end must be dates")
    if period_end <= period_start:
        raise ValueError("period_end must be after period_start")
    period_days = (period_end - period_start).days
    price_of = _parse_prices(prices)
    tax_rate = _check_money_param("tax_rate", tax_rate)
    credit = _check_money_param("credit", credit)
    if credit.as_tuple().exponent < -2:
        raise ValueError(f"credit has more than two decimal places: {credit}")
    validated = [_validate_segment(segment, price_of) for segment in segments]

    lines = []
    with localcontext() as ctx:
        ctx.prec = 60
        for start, end, plan, quantity in _stretches(_effective_segments(validated, period_start, period_end), period_end):
            days = (end - start).days
            amount = _cents(price_of[plan] * quantity * days / period_days)
            if amount != 0:
                lines.append({"plan": plan, "start": start, "end": end, "days": days, "quantity": quantity, "amount": amount})

        subtotal = _cents(sum((line["amount"] for line in lines), Decimal(0)))
        credit_applied = _cents(min(credit, subtotal))
        tax = _cents((subtotal - credit_applied) * tax_rate)
        total = _cents(subtotal - credit_applied + tax)

    return {"lines": lines, "subtotal": subtotal, "credit_applied": credit_applied, "tax": tax, "total": total}
