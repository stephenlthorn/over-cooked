import re
from collections.abc import Mapping, Sequence
from dataclasses import dataclass
from datetime import date
from decimal import Context, Decimal, ROUND_HALF_UP, MAX_PREC, MAX_EMAX, MIN_EMIN
from fractions import Fraction
from typing import Any

_CTX = Context(prec=MAX_PREC, Emax=MAX_EMAX, Emin=MIN_EMIN)
_CENT = Decimal("0.01")


class RecordError(ValueError):
    def __init__(self, detail: str, row: int | None = None, column: str | None = None):
        if row is not None and column is not None:
            message = f"records: row {row}, column '{column}': {detail}"
        elif row is not None:
            message = f"records: row {row}: {detail}"
        elif column is not None:
            message = f"records: column '{column}': {detail}"
        else:
            message = f"records: {detail}"
        super().__init__(message)
        self.row = row
        self.column = column


@dataclass(frozen=True)
class Column:
    name: str
    kind: str = "str"
    required: bool = True
    default: Any = None


@dataclass(frozen=True)
class Summary:
    count: int
    missing: int
    total: Decimal
    minimum: Decimal | None
    maximum: Decimal | None
    mean: Decimal | None


def tokenize(text: str) -> list[list[str | None]]:
    if text.startswith("﻿"):
        text = text[1:]
    n = len(text)
    i = 0
    records: list[list[str | None]] = []

    def at_terminator(pos: int) -> int:
        if text.startswith("\r\n", pos):
            return 2
        if text.startswith("\n", pos):
            return 1
        return 0

    while i < n:
        skip = at_terminator(i)
        if skip:
            i += skip
            continue
        row = len(records)
        fields: list[str | None] = []
        while True:
            if i < n and text[i] == "'":
                i += 1
                buf = []
                while True:
                    if i >= n:
                        raise RecordError("unterminated quote", row)
                    c = text[i]
                    if c == "'":
                        if text.startswith("''", i):
                            buf.append("'")
                            i += 2
                            continue
                        i += 1
                        break
                    buf.append(c)
                    i += 1
                fields.append("".join(buf))
                if i >= n:
                    break
                if text[i] == ";":
                    i += 1
                    continue
                skip = at_terminator(i)
                if skip:
                    i += skip
                    break
                raise RecordError("unexpected text after closing quote", row)
            start = i
            while i < n and text[i] != ";" and not at_terminator(i):
                i += 1
            raw = text[start:i].strip(" \t")
            fields.append(raw if raw else None)
            if i >= n:
                break
            if text[i] == ";":
                i += 1
                continue
            i += at_terminator(i)
            break
        records.append(fields)
    return records


_INT = re.compile(r"[+-]?[0-9]+")
_DEC = re.compile(r"[+-]?(?:[0-9]+(?:\.[0-9]*)?|\.[0-9]+)")
_ISO = re.compile(r"([0-9]{4})-([0-9]{2})-([0-9]{2})")
_DMY = re.compile(r"([0-9]{2})\.([0-9]{2})\.([0-9]{4})")


def _convert(value: str, kind: str, row: int, column: str):
    if kind == "str":
        return value
    if kind == "int":
        if _INT.fullmatch(value):
            return int(value)
        raise RecordError("not a valid int", row, column)
    if kind == "decimal":
        if _DEC.fullmatch(value):
            return Decimal(value).quantize(_CENT, rounding=ROUND_HALF_UP, context=_CTX)
        raise RecordError("not a valid decimal", row, column)
    if kind == "bool":
        if value in ("true", "1"):
            return True
        if value in ("false", "0"):
            return False
        raise RecordError("not a valid bool", row, column)
    if kind == "date":
        m = _ISO.fullmatch(value)
        parts = None
        if m:
            parts = (int(m[1]), int(m[2]), int(m[3]))
        else:
            m = _DMY.fullmatch(value)
            if m:
                parts = (int(m[3]), int(m[2]), int(m[1]))
        if parts is not None:
            try:
                return date(*parts)
            except ValueError:
                pass
        raise RecordError("not a valid date", row, column)
    raise ValueError(f"unknown kind {kind!r}")


def load(text: str, columns: Sequence[Column]) -> list[dict[str, Any]]:
    records = tokenize(text)
    header = [(h or "") for h in (records[0] if records else [])]
    position: dict[str, int] = {}
    for col in columns:
        hits = [i for i, h in enumerate(header) if h == col.name]
        if len(hits) > 1:
            raise RecordError("duplicate header", 0, col.name)
        if hits:
            position[col.name] = hits[0]
        elif col.required:
            raise RecordError("missing from header", 0, col.name)
    out = []
    for row_no, rec in enumerate(records[1:], start=1):
        if len(rec) > len(header):
            raise RecordError("too many fields", row_no)
        item: dict[str, Any] = {}
        for col in columns:
            idx = position.get(col.name)
            value = rec[idx] if idx is not None and idx < len(rec) else None
            if value is None:
                if col.default is not None:
                    item[col.name] = col.default
                elif col.required:
                    raise RecordError("required value is missing", row_no, col.name)
                else:
                    item[col.name] = None
            else:
                item[col.name] = _convert(value, col.kind, row_no, col.name)
        out.append(item)
    return out


def dedupe(rows: Sequence[Mapping[str, Any]], key: Sequence[str], keep: str = "last") -> list[dict[str, Any]]:
    key = list(key)
    if not key:
        raise ValueError("key must not be empty")
    mode, col = None, None
    if keep in ("first", "last"):
        mode = keep
    elif isinstance(keep, str) and (keep.startswith("max:") or keep.startswith("min:")) and len(keep) > 4:
        mode, col = keep[:3], keep[4:]
    else:
        raise ValueError("bad keep")
    groups: dict[tuple, list[Mapping[str, Any]]] = {}
    for idx, row in enumerate(rows, start=1):
        for k in key:
            if k not in row:
                raise RecordError("key column missing", idx, k)
        if col is not None and col not in row:
            raise RecordError("column missing", idx, col)
        groups.setdefault(tuple(row[k] for k in key), []).append(row)
    result = []
    for members in groups.values():
        if mode == "first":
            winner = members[0]
        elif mode == "last":
            winner = members[-1]
        else:
            winner = None
            for m in members:
                v = m[col]
                if v is None:
                    continue
                if winner is None:
                    winner = m
                elif (mode == "max" and v > winner[col]) or (mode == "min" and v < winner[col]):
                    winner = m
            if winner is None:
                winner = members[0]
        result.append(dict(winner))
    return result


def summarize(rows: Sequence[Mapping[str, Any]], column: str) -> Summary:
    count = missing = 0
    total = Decimal(0)
    low = high = None
    for idx, row in enumerate(rows, start=1):
        v = row.get(column)
        if v is None:
            missing += 1
            continue
        if isinstance(v, bool) or not isinstance(v, (int, Decimal)):
            raise RecordError("value is not numeric", idx, column)
        d = Decimal(v)
        count += 1
        total = _CTX.add(total, d)
        low = d if low is None or d < low else low
        high = d if high is None or d > high else high
    mean = None
    if count:
        scaled = Fraction(total) * 100 / count
        magnitude = int(abs(scaled) + Fraction(1, 2))
        mean = Decimal(magnitude if scaled >= 0 else -magnitude).scaleb(-2)
        mean = mean.quantize(_CENT)
    return Summary(count, missing, total, low, high, mean)
