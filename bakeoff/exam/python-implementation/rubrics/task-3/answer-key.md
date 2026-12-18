# Task 3 answer key - logmerge

## Planted contradiction

The Line format section says "Timestamps keep the offset they were written with; we never rewrite what the host said", while the Output section says "In the merged output all timestamps are converted to UTC so downstream consumers see one zone." The hidden checks compare timestamps as instants only (aware datetime converted to UTC), so either resolution passes.

## Hard spots and covering checks

| Hard spot | Check |
|---|---|
| Happy path parse | C1 |
| Python 3.11 `datetime.fromisoformat` is too lenient (accepts compact form, `+0200`, missing seconds, 7 digits truncated); strict grammar needed | C2 |
| Level case folding and WARNING alias | C3 |
| `str.split()` collapses spaces: message must be verbatim, single-space separators enforced, `]x` rejected | C4 |
| Order by instant (not string), tie by stream then line | C5 |
| Continuation join with "\n", lstrip only, line number of first line | C6 |
| Orphan continuation rejected, including after a malformed line and after another orphan | C7 |
| Blank / whitespace-only lines ignored, do not break a record, still numbered | C8 |
| Dedup only across streams, by instant not offset, full message including continuations; keep within-stream repeats | C9 |
| `min_level` alias and case, filtered not rejected, rejected sorted, ValueError on unknown | C10 |

## Results (python3.11 hidden_tests/check.py)

Reference (`reference/logmerge.py`): C1-C10 all PASS (10/10).

Naive (`naive/logmerge.py`): PASS C1, C3, C5, C6, C7, C8; FAIL C2 (fromisoformat accepts compact form etc.), C4 (split collapses message spaces), C9 (drops within-stream repeats), C10 (min_level "warning" not accepted). 4 of 10 failed.
