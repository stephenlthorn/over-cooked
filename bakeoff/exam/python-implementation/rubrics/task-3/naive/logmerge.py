from dataclasses import dataclass
from datetime import datetime

LEVELS = ["DEBUG", "INFO", "WARN", "ERROR"]


@dataclass
class Record:
    timestamp: datetime
    level: str
    source: str
    message: str
    stream: int | None = None
    line: int | None = None


@dataclass
class MergeResult:
    records: list
    rejected: list


def parse_line(line):
    parts = line.split(None, 3)
    if len(parts) < 3:
        raise ValueError("not enough fields")
    ts_text, level, src = parts[0], parts[1], parts[2]
    message = parts[3] if len(parts) > 3 else ""
    ts = datetime.fromisoformat(ts_text)
    if ts.tzinfo is None:
        raise ValueError("timestamp needs an offset")
    level = level.upper()
    if level == "WARNING":
        level = "WARN"
    if level not in LEVELS:
        raise ValueError(f"bad level {level}")
    if not (src.startswith("[") and src.endswith("]")) or len(src) < 3:
        raise ValueError("bad source")
    return Record(ts, level, src[1:-1], message)


def merge(streams, min_level="DEBUG"):
    threshold = LEVELS.index(min_level.upper())
    records = []
    rejected = []
    for si, lines in enumerate(streams):
        last = None
        for ln, line in enumerate(lines, 1):
            if not line.strip():
                continue
            if line[0] in " \t" and last is not None:
                last.message += "\n" + line.strip()
                continue
            try:
                rec = parse_line(line)
            except ValueError:
                rejected.append((si, ln))
                last = None
                continue
            rec.stream, rec.line = si, ln
            records.append(rec)
            last = rec
    seen = set()
    unique = []
    for r in records:
        key = (r.timestamp, r.level, r.source, r.message)
        if key in seen:
            continue
        seen.add(key)
        unique.append(r)
    unique = [r for r in unique if LEVELS.index(r.level) >= threshold]
    unique.sort(key=lambda r: (r.timestamp, r.stream, r.line))
    rejected.sort()
    return MergeResult(unique, rejected)
