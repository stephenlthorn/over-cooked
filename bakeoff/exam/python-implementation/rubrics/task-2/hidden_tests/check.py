"""Hidden checker for task 2 (recurrence.expand).

Usage: python3 check.py <directory containing recurrence.py>
Prints one line per check (C1..C10) and exits 0.
Results are compared as UTC instants, so the machine time zone does not matter.
"""
import importlib.util
import os
import sys
import threading
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo

MODULE = "recurrence"
TIMEOUT = 10
UTC = timezone.utc
NY = "America/New_York"
LA = "America/Los_Angeles"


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


def u(y, mo, d, h=0, mi=0):
    return datetime(y, mo, d, h, mi, tzinfo=UTC)


def fmt(xs):
    return ", ".join(x.strftime("%Y-%m-%dT%H:%MZ") for x in xs)


def instants(res):
    assert isinstance(res, list), f"expected list, got {type(res).__name__}"
    for x in res:
        assert isinstance(x, datetime) and x.tzinfo is not None and x.utcoffset() is not None, "naive datetime returned"
    return [x.astimezone(UTC) for x in res]


def same(m, rule, ws, we, want, label):
    got = instants(m.expand(rule, ws, we))
    assert got == want, f"{label}: got [{fmt(got)}] want [{fmt(want)}]"


def expect_value_error(fn, label):
    try:
        fn()
    except ValueError:
        return
    except BaseException as e:  # noqa: BLE001
        raise AssertionError(f"{label}: expected ValueError, got {type(e).__name__}")
    raise AssertionError(f"{label}: expected ValueError, nothing raised")


def c1(m):
    rule = {"tz": NY, "start": "2026-02-10T08:15", "freq": "daily", "count": 3}
    res = m.expand(rule, u(2026, 2, 1), u(2026, 3, 1))
    got = instants(res)
    want = [u(2026, 2, 10, 13, 15), u(2026, 2, 11, 13, 15), u(2026, 2, 12, 13, 15)]
    assert got == want, f"got [{fmt(got)}]"
    zone = ZoneInfo(NY)
    for x in res:
        assert x.utcoffset() == x.astimezone(zone).utcoffset(), "result not expressed in rule zone"


def c2(m):
    same(m, {"tz": NY, "start": "2026-03-06T09:30", "freq": "daily", "count": 4},
         u(2026, 3, 1), u(2026, 4, 1),
         [u(2026, 3, 6, 14, 30), u(2026, 3, 7, 14, 30), u(2026, 3, 8, 13, 30), u(2026, 3, 9, 13, 30)], "spring")
    same(m, {"tz": NY, "start": "2026-10-31T09:30", "freq": "daily", "count": 3},
         u(2026, 10, 1), u(2026, 12, 1),
         [u(2026, 10, 31, 13, 30), u(2026, 11, 1, 14, 30), u(2026, 11, 2, 14, 30)], "autumn")


def c3(m):
    same(m, {"tz": NY, "start": "2026-03-07T02:30", "freq": "daily", "count": 3},
         u(2026, 3, 1), u(2026, 4, 1),
         [u(2026, 3, 7, 7, 30), u(2026, 3, 8, 7, 0), u(2026, 3, 9, 6, 30)], "daily 02:30 over gap")
    same(m, {"tz": NY, "start": "2026-02-08T02:15", "freq": "monthly", "count": 2},
         u(2026, 1, 1), u(2026, 5, 1),
         [u(2026, 2, 8, 7, 15), u(2026, 3, 8, 7, 0)], "monthly 02:15 into gap")


def c4(m):
    same(m, {"tz": NY, "start": "2026-10-31T01:30", "freq": "daily", "count": 3},
         u(2026, 10, 1), u(2026, 12, 1),
         [u(2026, 10, 31, 5, 30), u(2026, 11, 1, 6, 30), u(2026, 11, 2, 6, 30)], "repeated 01:30")


def c5(m):
    rule = {"tz": NY, "start": "2026-01-05T09:00", "freq": "daily", "count": 5}
    same(m, rule, u(2026, 1, 8, 14, 0), u(2026, 1, 9, 14, 0), [u(2026, 1, 8, 14, 0)], "half-open window")
    plus1 = timezone(timedelta(hours=1))
    same(m, rule, datetime(2026, 1, 8, 15, 0, tzinfo=plus1), datetime(2026, 1, 9, 15, 0, tzinfo=plus1),
         [u(2026, 1, 8, 14, 0)], "window in another zone")
    same(m, {"tz": NY, "start": "2026-01-05T09:00", "freq": "daily", "count": 3},
         u(2026, 1, 7), u(2026, 2, 1), [u(2026, 1, 7, 14, 0)], "count counts from start")
    same(m, {"tz": NY, "start": "2026-01-05T09:00", "freq": "daily"},
         u(2026, 1, 20), u(2026, 1, 23),
         [u(2026, 1, 20, 14, 0), u(2026, 1, 21, 14, 0), u(2026, 1, 22, 14, 0)], "unbounded series")


def c6(m):
    same(m, {"tz": NY, "start": "2026-01-05T09:00", "freq": "daily", "count": 3,
             "exdates": ["2026-01-06T09:00"]},
         u(2026, 1, 1), u(2026, 2, 1), [u(2026, 1, 5, 14, 0), u(2026, 1, 7, 14, 0)], "exdate uses up count")
    same(m, {"tz": NY, "start": "2026-01-05T09:00", "freq": "daily", "count": 2,
             "exdates": ["2026-01-06T10:00"]},
         u(2026, 1, 1), u(2026, 2, 1), [u(2026, 1, 5, 14, 0), u(2026, 1, 6, 14, 0)], "non-matching exdate")


def c7(m):
    same(m, {"tz": LA, "start": "2026-01-05T20:00", "freq": "daily", "until": "2026-01-07"},
         u(2026, 1, 1), u(2026, 2, 1),
         [u(2026, 1, 6, 4, 0), u(2026, 1, 7, 4, 0), u(2026, 1, 8, 4, 0)], "until inclusive local date")


def c8(m):
    same(m, {"tz": NY, "start": "2026-01-31T10:00", "freq": "monthly", "count": 4},
         u(2026, 1, 1), u(2027, 1, 1),
         [u(2026, 1, 31, 15, 0), u(2026, 3, 31, 14, 0), u(2026, 5, 31, 14, 0), u(2026, 7, 31, 14, 0)], "31st monthly")
    same(m, {"tz": NY, "start": "2026-08-31T10:00", "freq": "monthly", "interval": 2, "count": 4},
         u(2026, 1, 1), u(2028, 1, 1),
         [u(2026, 8, 31, 14, 0), u(2026, 10, 31, 14, 0), u(2026, 12, 31, 15, 0), u(2027, 8, 31, 14, 0)],
         "31st every 2 months")


def c9(m):
    same(m, {"tz": NY, "start": "2026-01-07T10:00", "freq": "weekly", "interval": 2,
             "byweekday": ["FR", "MO", "WE"], "count": 5},
         u(2026, 1, 1), u(2026, 3, 1),
         [u(2026, 1, 7, 15, 0), u(2026, 1, 9, 15, 0), u(2026, 1, 19, 15, 0), u(2026, 1, 21, 15, 0),
          u(2026, 1, 23, 15, 0)], "biweekly from Wednesday")
    same(m, {"tz": NY, "start": "2026-01-06T10:00", "freq": "weekly", "byweekday": ["WE", "MO"], "count": 3},
         u(2026, 1, 1), u(2026, 3, 1),
         [u(2026, 1, 7, 15, 0), u(2026, 1, 12, 15, 0), u(2026, 1, 14, 15, 0)], "start weekday not listed")


def c10(m):
    good = {"tz": NY, "start": "2026-01-05T09:00", "freq": "daily", "count": 3}
    ws, we = u(2026, 1, 1), u(2026, 2, 1)
    expect_value_error(lambda: m.expand(good, datetime(2026, 1, 1), we), "naive window_start")
    expect_value_error(lambda: m.expand({**good, "tz": "Mars/Olympus_Mons"}, ws, we), "unknown tz")
    expect_value_error(lambda: m.expand({**good, "until": "2026-01-10"}, ws, we), "count and until")
    expect_value_error(lambda: m.expand({**good, "interval": 0}, ws, we), "interval 0")
    expect_value_error(lambda: m.expand({**good, "interval": True}, ws, we), "interval True")
    expect_value_error(lambda: m.expand({**good, "byweekday": ["MO"]}, ws, we), "byweekday on daily")
    got = m.expand(good, we, we)
    assert got == [], f"empty window should give [], got {got!r}"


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
