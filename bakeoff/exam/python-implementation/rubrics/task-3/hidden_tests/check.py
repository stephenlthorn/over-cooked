"""Hidden checker for task 3 (logmerge.parse_line / logmerge.merge).

Usage: python3 check.py <directory containing logmerge.py>
Prints one line per check (C1..C10) and exits 0.
Timestamps are compared as instants only (the spec's offset-preservation rule is not tested).
"""
import importlib.util
import os
import sys
import threading
from datetime import datetime, timezone

MODULE = "logmerge"
TIMEOUT = 10
UTC = timezone.utc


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


def u(y, mo, d, h=0, mi=0, s=0, us=0):
    return datetime(y, mo, d, h, mi, s, us, tzinfo=UTC)


def inst(ts):
    assert isinstance(ts, datetime) and ts.tzinfo is not None and ts.utcoffset() is not None, f"not aware: {ts!r}"
    return ts.astimezone(UTC)


def rows(result):
    return [(inst(r.timestamp), r.level, r.source, r.message, r.stream, r.line) for r in result.records]


def parsed(m, line):
    r = m.parse_line(line)
    return (inst(r.timestamp), r.level, r.source, r.message)


def rejects(m, line, label):
    try:
        m.parse_line(line)
    except ValueError:
        return
    except BaseException as e:  # noqa: BLE001
        raise AssertionError(f"{label}: expected ValueError, got {type(e).__name__}")
    raise AssertionError(f"{label}: expected ValueError for {line!r}, nothing raised")


def c1(m):
    r = m.parse_line("2026-04-02T10:15:30.120+02:00 INFO [api] user login ok")
    assert inst(r.timestamp) == u(2026, 4, 2, 8, 15, 30, 120000), f"timestamp {r.timestamp!r}"
    assert (r.level, r.source, r.message) == ("INFO", "api", "user login ok"), f"fields {r!r}"
    assert r.stream is None and r.line is None, "stream/line should be None from parse_line"


def c2(m):
    assert parsed(m, "2026-04-02T10:15:30Z INFO [a] x")[0] == u(2026, 4, 2, 10, 15, 30), "Z"
    assert parsed(m, "2026-04-02T10:15:30.5Z INFO [a] x")[0] == u(2026, 4, 2, 10, 15, 30, 500000), ".5 fraction"
    assert parsed(m, "2026-04-02T10:15:30.123456-04:00 INFO [a] x")[0] == u(2026, 4, 2, 14, 15, 30, 123456), "6 digits"
    assert parsed(m, "2026-04-02T10:15:30+05:30 INFO [a] x")[0] == u(2026, 4, 2, 4, 45, 30), "+05:30"
    for bad, label in [
        ("2026-04-02T10:15:30 INFO [a] x", "no zone"),
        ("20260402T101530Z INFO [a] x", "compact form"),
        ("2026-04-02T10:15:30+0200 INFO [a] x", "offset without colon"),
        ("2026-04-02T10:15Z INFO [a] x", "missing seconds"),
        ("2026-04-02T10:15:30.1234567Z INFO [a] x", "7 fraction digits"),
        ("2026-02-30T10:15:30Z INFO [a] x", "impossible date"),
    ]:
        rejects(m, bad, label)


def c3(m):
    assert parsed(m, "2026-04-02T10:15:30Z warning [a] x")[1] == "WARN", "warning -> WARN"
    assert parsed(m, "2026-04-02T10:15:30Z Error [a] x")[1] == "ERROR", "Error -> ERROR"
    assert parsed(m, "2026-04-02T10:15:30Z warn [a] x")[1] == "WARN", "warn -> WARN"
    rejects(m, "2026-04-02T10:15:30Z FATAL [a] x", "unknown level")
    rejects(m, "2026-04-02T10:15:30Z TRACE [a] x", "unknown level TRACE")


def c4(m):
    ts = "2026-04-02T10:15:30Z"
    assert parsed(m, f"{ts} INFO [api]   two  spaces ")[3] == "  two  spaces ", "message not verbatim"
    assert parsed(m, f"{ts} INFO [api]")[3] == "", "empty message"
    rejects(m, f"{ts} INFO [api]x", "no space after ]")
    rejects(m, f"{ts} INFO [] x", "empty source")
    rejects(m, f"{ts}  INFO [api] x", "double space before level")
    rejects(m, f"{ts} INFO [my api] x", "space in source")


def c5(m):
    s0 = ["2026-04-02T10:00:00+02:00 INFO [a] s0-first",
          "2026-04-02T09:00:00Z INFO [a] s0-second"]
    s1 = ["2026-04-02T08:30:00Z INFO [b] s1-mid",
          "2026-04-02T04:00:00-04:00 INFO [b] s1-tie",
          "2026-04-02T08:00:00Z DEBUG [b] s1-tie-later-line"]
    got = [(r[3], r[4], r[5]) for r in rows(m.merge([s0, s1]))]
    want = [("s0-first", 0, 1), ("s1-tie", 1, 2), ("s1-tie-later-line", 1, 3),
            ("s1-mid", 1, 1), ("s0-second", 0, 2)]
    assert got == want, f"order {got}"


def c6(m):
    s = ["2026-04-02T10:00:00Z ERROR [w] boom",
         "  at frame1",
         "\tat frame2",
         "2026-04-02T10:00:01Z INFO [w] next"]
    res = m.merge([s])
    got = rows(res)
    assert len(got) == 2, f"records {got}"
    assert got[0][3] == "boom\nat frame1\nat frame2" and got[0][5] == 1, f"first {got[0]}"
    assert got[1][3] == "next" and got[1][5] == 4, f"second {got[1]}"
    assert list(res.rejected) == [], f"rejected {res.rejected}"


def c7(m):
    s = ["  orphan at start",
         "this is not a record",
         "   continuation of the garbage",
         "\tand another",
         "2026-04-02T10:00:00Z INFO [a] ok",
         "  ok-cont"]
    res = m.merge([s])
    assert [tuple(x) for x in res.rejected] == [(0, 1), (0, 2), (0, 3), (0, 4)], f"rejected {res.rejected}"
    got = rows(res)
    assert [(g[3], g[5]) for g in got] == [("ok\nok-cont", 5)], f"records {got}"


def c8(m):
    s = ["",
         "2026-04-02T10:00:00Z INFO [a] msg",
         "",
         " \t ",
         "  cont",
         "2026-04-02T10:00:05Z INFO [a] two"]
    res = m.merge([s])
    got = rows(res)
    assert [(g[3], g[5]) for g in got] == [("msg\ncont", 2), ("two", 6)], f"records {got}"
    assert list(res.rejected) == [], f"blank lines rejected: {res.rejected}"


def c9(m):
    s0 = ["2026-04-02T10:00:00+02:00 INFO [a] same",
          "2026-04-02T10:00:00+02:00 INFO [a] same",
          "2026-04-02T09:00:00Z ERROR [a] boom",
          "  trace"]
    s1 = ["2026-04-02T08:00:00Z INFO [a] same",
          "2026-04-02T08:00:00Z WARN [a] same",
          "2026-04-02T09:00:00Z ERROR [a] boom",
          "2026-04-02T09:30:00Z INFO [c] y"]
    s2 = ["2026-04-02T11:30:00+02:00 INFO [c] y"]
    got = [(g[1], g[3], g[4], g[5]) for g in rows(m.merge([s0, s1, s2]))]
    want = [("INFO", "same", 0, 1), ("INFO", "same", 0, 2), ("WARN", "same", 1, 2),
            ("ERROR", "boom\ntrace", 0, 3), ("ERROR", "boom", 1, 3), ("INFO", "y", 1, 4)]
    assert got == want, f"dedup {got}"


def c10(m):
    s0 = ["2026-04-02T10:00:00Z DEBUG [a] d",
          "2026-04-02T10:00:01Z INFO [a] i",
          "broken",
          "2026-04-02T10:00:02Z WARN [a] w",
          "2026-04-02T10:00:03Z ERROR [a] e"]
    s1 = ["also broken", "2026-04-02T10:00:04Z warning [b] w2"]
    for name in ("warning", "Warn"):
        res = m.merge([s0, s1], min_level=name)
        got = [(g[1], g[3]) for g in rows(res)]
        assert got == [("WARN", "w"), ("ERROR", "e"), ("WARN", "w2")], f"min_level={name}: {got}"
        assert [tuple(x) for x in res.rejected] == [(0, 3), (1, 1)], f"rejected {res.rejected}"
    try:
        m.merge([s0], min_level="TRACE")
    except ValueError:
        pass
    except BaseException as e:  # noqa: BLE001
        raise AssertionError(f"unknown min_level: expected ValueError, got {type(e).__name__}")
    else:
        raise AssertionError("unknown min_level: nothing raised")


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
