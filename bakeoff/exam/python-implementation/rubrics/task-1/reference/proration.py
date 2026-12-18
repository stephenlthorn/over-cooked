from datetime import date
from decimal import Decimal, ROUND_HALF_UP

CENT = Decimal("0.01")
ZERO = Decimal("0.00")


def _money(value: Decimal) -> Decimal:
    return value.quantize(CENT, rounding=ROUND_HALF_UP)


def _validate(segments: list[dict], prices: dict[str, Decimal]) -> None:
    for seg in segments:
        plan = seg["plan"]
        if plan not in prices:
            raise ValueError(f"unknown plan: {plan}")
        qty = seg["quantity"]
        if isinstance(qty, bool) or not isinstance(qty, int) or qty <= 0:
            raise ValueError(f"invalid quantity {qty!r} for plan {plan}")


def _effective(segments: list[dict], period_start: date, period_end: date) -> list[tuple[date, dict]]:
    by_start: dict[date, dict] = {}
    for seg in segments:
        by_start[seg["start"]] = seg
    ordered = sorted(by_start.items(), key=lambda item: item[0])
    before = [item for item in ordered if item[0] <= period_start]
    inside = [item for item in ordered if period_start < item[0] < period_end]
    head = [(period_start, before[-1][1])] if before else []
    return head + inside


def _stretches(effective: list[tuple[date, dict]], period_end: date) -> list[dict]:
    raw = [
        {
            "plan": seg["plan"],
            "quantity": seg["quantity"],
            "start": start,
            "end": effective[i + 1][0] if i + 1 < len(effective) else period_end,
        }
        for i, (start, seg) in enumerate(effective)
    ]
    merged: list[dict] = []
    for item in raw:
        if merged and merged[-1]["plan"] == item["plan"] and merged[-1]["quantity"] == item["quantity"]:
            merged = merged[:-1] + [{**merged[-1], "end": item["end"]}]
        else:
            merged = merged + [item]
    return merged


def build_invoice(
    period_start: date,
    period_end: date,
    segments: list[dict],
    prices: dict[str, str],
    tax_rate: Decimal = Decimal("0"),
    credit: Decimal = Decimal("0"),
) -> dict:
    if period_end <= period_start:
        raise ValueError("period_end must be after period_start")
    credit = Decimal(credit)
    if credit < 0:
        raise ValueError("credit must not be negative")
    tax_rate = Decimal(tax_rate)
    price_table = {name: Decimal(str(value)) for name, value in prices.items()}
    _validate(segments, price_table)
    period_days = (period_end - period_start).days
    stretches = _stretches(_effective(segments, period_start, period_end), period_end)
    priced = [
        {
            "plan": s["plan"],
            "start": s["start"],
            "end": s["end"],
            "days": (s["end"] - s["start"]).days,
            "quantity": s["quantity"],
            "amount": _money(
                price_table[s["plan"]] * s["quantity"] * (s["end"] - s["start"]).days / period_days
            ),
        }
        for s in stretches
    ]
    lines = [line for line in priced if line["amount"] != 0]
    subtotal = _money(sum((line["amount"] for line in lines), ZERO))
    credit_applied = _money(min(credit, subtotal))
    taxable = subtotal - credit_applied
    tax = _money(taxable * tax_rate)
    return {
        "lines": lines,
        "subtotal": subtotal,
        "credit_applied": credit_applied,
        "tax": tax,
        "total": _money(taxable + tax),
    }
