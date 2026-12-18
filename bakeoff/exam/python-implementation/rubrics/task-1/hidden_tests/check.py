"""Hidden checker for task 1 (proration.build_invoice).

Usage: python3 check.py <directory containing proration.py>
Prints one line per check (C1..C10) and exits 0.
"""
import importlib.util
import os
import sys
import threading
from datetime import date
from decimal import Decimal

MODULE = "proration"
TIMEOUT = 10
D = Decimal


def load(directory):
    path = os.path.join(directory, MODULE + ".py")
    sys.path.insert(0, os.path.abspath(directory))
    spec = importlib.util.spec_from_file_location(MODULE, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[MODULE] = mod
    spec.loader.exec_module(mod)
    return mod


def run(fn, mod):
    box = {}

    def target():
        try:
            fn(mod)
            box["ok"] = True
        except AssertionError as e:
            box["err"] = str(e) or "assertion failed"
        except BaseException as e:  # noqa: BLE001
            box["err"] = f"{type(e).__name__}: {e}"

    t = threading.Thread(target=target, daemon=True)
    t.start()
    t.join(TIMEOUT)
    if t.is_alive():
        return "timeout"
    return None if box.get("ok") else box.get("err", "unknown failure")


def seg(plan, start, qty):
    return {"plan": plan, "start": start, "quantity": qty}


def summary(lines):
    return [(l["plan"], l["start"], l["end"], l["days"], l["quantity"], l["amount"]) for l in lines]


def expect_value_error(fn, must_contain=None, label=""):
    try:
        fn()
    except ValueError as e:
        if must_contain is not None:
            assert must_contain in str(e), f"{label}: ValueError message lacks {must_contain!r}"
        return
    except BaseException as e:  # noqa: BLE001
        raise AssertionError(f"{label}: expected ValueError, got {type(e).__name__}")
    raise AssertionError(f"{label}: expected ValueError, nothing raised")


APR_S, APR_E = date(2026, 4, 1), date(2026, 5, 1)


def c1(m):
    prices = {"team": "45.00", "pro": "90.00"}
    inv = m.build_invoice(date(2026, 6, 1), date(2026, 7, 1),
                          [seg("team", date(2026, 6, 1), 3), seg("pro", date(2026, 6, 21), 1)], prices)
    got = summary(inv["lines"])
    want = [("team", date(2026, 6, 1), date(2026, 6, 21), 20, 3, D("90.00")),
            ("pro", date(2026, 6, 21), date(2026, 7, 1), 10, 1, D("30.00"))]
    assert got == want, f"lines {got}"
    assert inv["subtotal"] == D("120.00") and inv["total"] == D("120.00"), "totals"
    assert inv["tax"] == 0 and inv["credit_applied"] == 0, "tax/credit"


def c2(m):
    prices = {"a": "10.05", "b": "10.05"}
    inv = m.build_invoice(APR_S, APR_E, [seg("a", APR_S, 1), seg("b", date(2026, 4, 16), 1)], prices)
    amounts = [l["amount"] for l in inv["lines"]]
    assert all(isinstance(a, Decimal) for a in amounts), "amounts not Decimal"
    assert amounts == [D("5.03"), D("5.03")], f"line amounts {amounts} (half-up per line)"
    assert isinstance(inv["subtotal"], Decimal) and inv["subtotal"] == D("10.06"), f"subtotal {inv['subtotal']}"
    assert inv["total"] == D("10.06"), "total"


def c3(m):
    prices = {"basic": "29.00", "plus": "58.00"}
    inv = m.build_invoice(date(2024, 2, 1), date(2024, 3, 1),
                          [seg("basic", date(2024, 2, 1), 1), seg("plus", date(2024, 2, 11), 1)], prices)
    got = summary(inv["lines"])
    want = [("basic", date(2024, 2, 1), date(2024, 2, 11), 10, 1, D("10.00")),
            ("plus", date(2024, 2, 11), date(2024, 3, 1), 19, 1, D("38.00"))]
    assert got == want, f"lines {got}"
    assert inv["subtotal"] == D("48.00"), "subtotal"


def c4(m):
    prices = {"team": "30.00", "pro": "60.00"}
    segs = [seg("pro", date(2026, 4, 16), 1), seg("team", APR_S, 2), seg("team", date(2026, 4, 16), 5)]
    inv = m.build_invoice(APR_S, APR_E, segs, prices)
    got = summary(inv["lines"])
    want = [("team", APR_S, date(2026, 4, 16), 15, 2, D("30.00")),
            ("team", date(2026, 4, 16), APR_E, 15, 5, D("75.00"))]
    assert got == want, f"lines {got}"
    segs2 = [seg("team", date(2026, 4, 16), 5), seg("team", APR_S, 2), seg("pro", date(2026, 4, 16), 1)]
    got2 = summary(m.build_invoice(APR_S, APR_E, segs2, prices)["lines"])
    want2 = [("team", APR_S, date(2026, 4, 16), 15, 2, D("30.00")),
             ("pro", date(2026, 4, 16), APR_E, 15, 1, D("30.00"))]
    assert got2 == want2, f"later duplicate start should win: {got2}"


def c5(m):
    prices = {"team": "30.00", "pro": "60.00"}
    segs = [seg("pro", date(2026, 3, 20), 1), seg("team", date(2026, 3, 1), 2), seg("team", APR_E, 9)]
    got = summary(m.build_invoice(APR_S, APR_E, segs, prices)["lines"])
    assert got == [("pro", APR_S, APR_E, 30, 1, D("60.00"))], f"pre-period/at-end case {got}"
    segs2 = [seg("pro", APR_S, 1), seg("team", date(2026, 3, 15), 2)]
    got2 = summary(m.build_invoice(APR_S, APR_E, segs2, prices)["lines"])
    assert got2 == [("pro", APR_S, APR_E, 30, 1, D("60.00"))], f"start-on-period-start case {got2}"
    segs3 = [seg("team", date(2026, 3, 15), 2), seg("pro", date(2026, 4, 30), 1)]
    got3 = summary(m.build_invoice(APR_S, APR_E, segs3, prices)["lines"])
    assert got3 == [("team", APR_S, date(2026, 4, 30), 29, 2, D("58.00")),
                    ("pro", date(2026, 4, 30), APR_E, 1, 1, D("2.00"))], f"last-day change {got3}"


def c6(m):
    prices = {"team": "30.00"}
    inv = m.build_invoice(APR_S, APR_E, [seg("team", date(2026, 4, 11), 1)], prices)
    got = summary(inv["lines"])
    assert got == [("team", date(2026, 4, 11), APR_E, 20, 1, D("20.00"))], f"lines {got}"
    empty = m.build_invoice(APR_S, APR_E, [], prices)
    assert empty["lines"] == [], "empty segments should give no lines"
    assert all(empty[k] == 0 for k in ("subtotal", "credit_applied", "tax", "total")), "empty totals"


def c7(m):
    prices = {"team": "10.05", "pro": "60.00"}
    inv = m.build_invoice(APR_S, APR_E, [seg("team", APR_S, 1), seg("team", date(2026, 4, 16), 1)], prices)
    got = summary(inv["lines"])
    assert got == [("team", APR_S, APR_E, 30, 1, D("10.05"))], f"no-op change not merged: {got}"
    segs = [seg("team", APR_S, 1), seg("pro", date(2026, 4, 11), 1), seg("team", date(2026, 4, 21), 1)]
    got2 = summary(m.build_invoice(APR_S, APR_E, segs, prices)["lines"])
    assert [g[0] for g in got2] == ["team", "pro", "team"], f"non-adjacent merged: {got2}"
    segs3 = [seg("team", APR_S, 2), seg("pro", date(2026, 4, 11), 1), seg("team", date(2026, 4, 11), 2)]
    got3 = summary(m.build_invoice(APR_S, APR_E, segs3, prices)["lines"])
    assert got3 == [("team", APR_S, APR_E, 30, 2, D("20.10"))], f"merge after same-day correction: {got3}"


def c8(m):
    prices = {"free": "0.00", "mini": "0.10", "team": "31.00"}
    s, e = date(2026, 5, 1), date(2026, 6, 1)
    segs = [seg("free", s, 1), seg("team", date(2026, 5, 11), 1), seg("mini", date(2026, 5, 31), 1)]
    inv = m.build_invoice(s, e, segs, prices)
    got = summary(inv["lines"])
    assert got == [("team", date(2026, 5, 11), date(2026, 5, 31), 20, 1, D("20.00"))], f"lines {got}"
    assert inv["subtotal"] == D("20.00") and inv["total"] == D("20.00"), "totals"


def c9(m):
    prices = {"team": "100.00"}
    inv = m.build_invoice(APR_S, APR_E, [seg("team", APR_S, 1)], prices,
                          tax_rate=D("0.0825"), credit=D("30.00"))
    assert inv["subtotal"] == D("100.00"), "subtotal"
    assert inv["credit_applied"] == D("30.00"), f"credit_applied {inv['credit_applied']}"
    assert inv["tax"] == D("5.78"), f"tax {inv['tax']} (credit before tax, half-up)"
    assert inv["total"] == D("75.78"), f"total {inv['total']}"
    inv2 = m.build_invoice(APR_S, APR_E, [seg("team", APR_S, 1)], prices,
                           tax_rate=D("0.0825"), credit=D("150.00"))
    assert inv2["credit_applied"] == D("100.00"), f"credit cap {inv2['credit_applied']}"
    assert inv2["tax"] == 0 and inv2["total"] == 0, f"over-credit tax/total {inv2['tax']} {inv2['total']}"


def c10(m):
    prices = {"team": "30.00"}
    expect_value_error(lambda: m.build_invoice(APR_S, APR_E, [seg("team", APR_S, 1),
                                                              seg("ghost-plan", date(2026, 6, 1), 1)], prices),
                       "ghost-plan", "unknown plan after period")
    expect_value_error(lambda: m.build_invoice(APR_S, APR_E, [seg("phantom-tier", APR_S, 1),
                                                              seg("team", APR_S, 1)], prices),
                       "phantom-tier", "unknown plan superseded same day")
    expect_value_error(lambda: m.build_invoice(APR_S, APR_S, [seg("team", APR_S, 1)], prices), None, "empty period")
    expect_value_error(lambda: m.build_invoice(APR_S, APR_E, [seg("team", APR_S, True)], prices), None, "bool qty")
    expect_value_error(lambda: m.build_invoice(APR_S, APR_E, [seg("team", APR_S, -2)], prices), None, "negative qty")
    expect_value_error(lambda: m.build_invoice(APR_S, APR_E, [seg("team", APR_S, 1)], prices,
                                               credit=D("-1.00")), None, "negative credit")


CHECKS = [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10]


def main():
    if len(sys.argv) != 2:
        print("usage: python3 check.py <dir>")
        return 0
    try:
        mod = load(sys.argv[1])
    except BaseException as e:  # noqa: BLE001
        reason = f"import failed: {type(e).__name__}: {e}".replace("\n", " ")[:150]
        for i in range(1, 11):
            print(f"C{i} FAIL {reason}")
        return 0
    for i, fn in enumerate(CHECKS, 1):
        err = run(fn, mod)
        if err is None:
            print(f"C{i} PASS")
        else:
            print(f"C{i} FAIL {err}".replace("\n", " ")[:200])
    return 0


if __name__ == "__main__":
    sys.exit(main())
