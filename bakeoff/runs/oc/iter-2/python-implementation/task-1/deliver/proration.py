from datetime import date
from decimal import ROUND_HALF_UP, Decimal

CENT = Decimal("0.01")
MIN_QUANTITY = 0  # A1: 0 is a pause; set to 1 to reject pauses


def _round_cents(value: Decimal) -> Decimal:
    return value.quantize(CENT, rounding=ROUND_HALF_UP)


def _validate_segment(segment: dict, prices: dict) -> None:
    plan = segment["plan"]
    if plan not in prices:
        raise ValueError(f"unknown plan: {plan!r}")
    quantity = segment["quantity"]
    if isinstance(quantity, bool) or not isinstance(quantity, int):
        raise ValueError(f"quantity must be an int, got {quantity!r}")
    if quantity < MIN_QUANTITY:
        raise ValueError(f"quantity must not be negative, got {quantity!r}")


def _resolve_same_day(segments: list) -> list:
    by_start = {}
    for segment in segments:
        by_start[segment["start"]] = segment
    return [by_start[start] for start in sorted(by_start)]


def _stretches(period_start: date, period_end: date, ordered: list) -> list:
    in_effect_at_start = [s for s in ordered if s["start"] <= period_start]
    later = [s for s in ordered if period_start < s["start"] < period_end]
    changes = ([(period_start, in_effect_at_start[-1])] if in_effect_at_start else []) + [
        (s["start"], s) for s in later
    ]
    ends = [start for start, _ in changes[1:]] + [period_end]
    return [
        {"plan": seg["plan"], "quantity": seg["quantity"], "start": start, "end": end}
        for (start, seg), end in zip(changes, ends)
    ]


def _merge_adjacent(stretches: list) -> list:
    merged = []
    for stretch in stretches:
        previous = merged[-1] if merged else None
        if (
            previous is not None
            and previous["plan"] == stretch["plan"]
            and previous["quantity"] == stretch["quantity"]
            and previous["end"] == stretch["start"]
        ):
            merged[-1] = {**previous, "end": stretch["end"]}
        else:
            merged.append(dict(stretch))
    return merged


def _line(stretch: dict, prices: dict, period_days: int) -> dict:
    days = (stretch["end"] - stretch["start"]).days
    price = Decimal(prices[stretch["plan"]])
    amount = _round_cents(price * stretch["quantity"] * days / period_days)
    return {
        "plan": stretch["plan"],
        "start": stretch["start"],
        "end": stretch["end"],
        "days": days,
        "quantity": stretch["quantity"],
        "amount": amount,
    }


def _applied_credit(credit: Decimal, subtotal: Decimal) -> Decimal:
    # A2: the cent-rounded credit feeds tax and total so the figures add up
    return _round_cents(min(credit, subtotal))


def build_invoice(
    period_start: date,
    period_end: date,
    segments: list[dict],
    prices: dict[str, str],
    tax_rate: Decimal = Decimal("0"),
    credit: Decimal = Decimal("0"),
) -> dict:
    if not period_end > period_start:
        raise ValueError("period_end must be after period_start")
    if credit < 0:
        raise ValueError("credit must not be negative")
    for segment in segments:
        _validate_segment(segment, prices)

    period_days = (period_end - period_start).days
    ordered = _resolve_same_day(segments)
    stretches = _merge_adjacent(_stretches(period_start, period_end, ordered))
    lines = [
        line
        for line in (_line(s, prices, period_days) for s in stretches)
        if line["amount"] != 0
    ]

    subtotal = _round_cents(sum((line["amount"] for line in lines), Decimal("0")))
    credit_applied = _applied_credit(credit, subtotal)
    tax = _round_cents((subtotal - credit_applied) * tax_rate)
    total = _round_cents(subtotal - credit_applied + tax)
    return {
        "lines": lines,
        "subtotal": subtotal,
        "credit_applied": credit_applied,
        "tax": tax,
        "total": total,
    }
