from datetime import date
from decimal import Decimal


def build_invoice(period_start, period_end, segments, prices, tax_rate=Decimal("0"), credit=Decimal("0")):
    if period_end <= period_start:
        raise ValueError("bad period")
    if credit < 0:
        raise ValueError("negative credit")
    period_days = (period_end - period_start).days
    segs = sorted(segments, key=lambda s: s["start"])
    lines = []
    for i, seg in enumerate(segs):
        start = max(seg["start"], period_start)
        end = segs[i + 1]["start"] if i + 1 < len(segs) else period_end
        end = min(end, period_end)
        if start >= end:
            continue
        price = Decimal(prices[seg["plan"]])
        days = (end - start).days
        amount = (price * seg["quantity"] * days / period_days).quantize(Decimal("0.01"))
        lines.append({
            "plan": seg["plan"],
            "start": start,
            "end": end,
            "days": days,
            "quantity": seg["quantity"],
            "amount": amount,
        })
    subtotal = sum((l["amount"] for l in lines), Decimal("0.00"))
    tax = (subtotal * tax_rate).quantize(Decimal("0.01"))
    credit_applied = min(credit, subtotal + tax)
    total = subtotal + tax - credit_applied
    return {
        "lines": lines,
        "subtotal": subtotal,
        "credit_applied": credit_applied,
        "tax": tax,
        "total": total,
    }
