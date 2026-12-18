# Hunt list

Places where spec-following Python code looks right and is wrong. Use while writing (step 4) and while auditing (step 7). Each entry: what to look for, how it shows up, what correct handling looks like. The last section lists over-reach: things not to add.

Only act on an entry when the spec says something about that area. The list tells you where to look, not what the spec wants.

## Reading the spec

| Look for | How it shows up | Correct handling |
|---|---|---|
| A rule stated once, mid-paragraph or in a note | Code implements the familiar version of the problem; the odd rule is missing | Every normative sentence is a ledger line with a test |
| A rule that only appears in an example | Example output implies an order, a format or a rounding the prose never states | Treat the example as a rule; cite it as "example N" |
| A rule that contradicts convention | "Round half up", "case-sensitive", "end is inclusive here" | The spec wins over convention; test the exact case where they differ |
| An exception to a general rule | "All X are Y, except when Z" implemented as all X are Y | Separate rule and test for the exception |
| Precedence between two rules | Input satisfies both; code applies whichever check comes first | Ledger records which wins and the words that say so; test the overlap |
| Two functions with different boundary conventions | One helper shared by both, so one is off by one | Each function's boundary has its own test on point |
| Type hints and return types | `tuple` returned as `list`, `Decimal` as `float`, aware as naive datetime, `None` vs empty | Return exactly the type named; test with `assertIsInstance` and equality |
| Exception class and message | `ValueError` where the spec named a subclass; message prefix missing | Define the subclass in the module; test class and the stated prefix |

## Values

| Look for | How it shows up | Correct handling |
|---|---|---|
| Empty input | Crash on `max([])`, `x[0]`, division by zero; or raising where spec says return a value | Do what the spec says for empty; test it |
| Single element, exactly-at-limit, one-past-limit | Off-by-one at `<` vs `<=` | Test on point, just inside, just outside |
| `bool` is an `int` | `isinstance(True, int)` is true, so `True` passes a numeric check | If the spec rejects non-numbers, exclude `bool` explicitly |
| Float to Decimal | `Decimal(0.1)` carries binary noise | Convert via `Decimal(str(x))`, or reject floats if the spec says so |
| Rounding mode | `round()` and `Decimal.quantize` default to half-even | Use `quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)` when the spec says half up; test a half case where the modes differ (`Decimal("0.125")` gives 0.12 half-even, 0.13 half-up; `2.675` gives 2.68 either way, so it proves nothing) |
| Where rounding happens | Rounding per line vs on the total gives different cents | Follow the spec's order; test an input where the two differ |
| Negative zero, negative amounts | `-0.00` printed; negative rounding direction differs | Test a negative half case if negatives are allowed |
| NaN, infinity | Comparisons silently false | Handle only if spec mentions numeric validity |
| Whitespace and case | `strip()` removes tabs and newlines too; `lower()` vs `casefold()`; unicode spaces | Strip exactly what the spec says; test a tab or non-ASCII case if relevant |
| Duplicates | Set conversion drops them or reorders | Keep or drop as spec says; test with duplicates |
| `None` | Treated as missing, as zero, or crashes | Follow spec; if spec is silent and signature allows `None`, that is an ambiguity |

## Ordering

| Look for | How it shows up | Correct handling |
|---|---|---|
| Ties | Order of equal keys depends on implementation | Python's `sorted` is stable; sort by the full key the spec gives, then by original index if the spec says input order |
| Descending with stable ties | `reverse=True` keeps stability but people negate keys incorrectly for strings | Sort by tie-break key first then main key, or use a key tuple with negated numbers |
| Dense vs standard competition ranking | 1,1,2 vs 1,1,3 | Test a three-way tie followed by another entry |
| Dict and set iteration | Output order differs from input order | Build outputs in the order the spec states |

## Time

| Look for | How it shows up | Correct handling |
|---|---|---|
| Naive vs aware datetimes | Comparing them raises `TypeError`; arithmetic in the wrong zone | Follow spec on which inputs are accepted; test a naive input if the spec rules it out |
| Wall-clock vs elapsed arithmetic across DST | `aware + timedelta(hours=24)` in zoneinfo is wall-clock arithmetic, not 24 elapsed hours | For elapsed time convert to UTC, add, convert back; for "same local time next day" add in local time. Test across a DST change |
| Subtracting aware datetimes in the same zone | Two `ZoneInfo` datetimes in one zone subtract as wall-clock time: noon to noon across spring-forward gives 1 day, though 23 hours elapsed | Convert both to UTC before subtracting when the spec means elapsed time |
| Nonexistent local times (spring gap) | zoneinfo silently accepts 02:30 on the gap day | Apply the spec's rule (shift forward, raise, etc.); test it |
| Ambiguous local times (fall overlap) | `fold=0` picked by default | Apply the spec's rule for `fold`; test both |
| Day boundaries in a zone | A UTC timestamp belongs to a different local date | Convert before taking `.date()` |
| Inclusive/exclusive end times | Event ending exactly at the boundary counted twice or not at all | Test exactly at the boundary |
| Weekday numbering | `weekday()` Monday=0, `isoweekday()` Monday=1 | Test a Sunday |

## State and mutation

| Look for | How it shows up | Correct handling |
|---|---|---|
| Mutating caller's input | Sorting a list in place; popping from a dict passed in | Copy first; test that the input is unchanged after the call |
| Mutable default arguments | State leaks between calls | Use `None` defaults |
| Returning internal state | Caller mutates returned list and corrupts the object | Return copies or tuples when the spec says so |
| Class state across calls | Counters or windows not reset as spec says | Test a sequence of calls, not just one |

## Over-reach: do not add

| Temptation | Why it is a defect |
|---|---|
| Extra validation that raises where the spec returns a value or says nothing | Changes results for inputs the spec covers; the user's tests will fail |
| Normalising inputs the spec says to keep (stripping, lowercasing, sorting) | Same |
| Extra output fields, options, logging, CLI, type coercion | The user asked for exactly what the spec says |
| Listing as "ambiguous" a point the spec settles anywhere | Noise the user has to read and dismiss; it buries the real questions |
| Third-party packages "because they are better" | The order is standard library only |
