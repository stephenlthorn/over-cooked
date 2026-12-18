# recurrence: implementation notes

## How to run
python3.11 -m unittest -v test_recurrence      # 59 tests, all passing

## Contradictions in the spec
- **A1: weekly rule without `byweekday`.** The weekly section says "If `byweekday` is omitted, a weekly rule repeats on the weekday of `start`", and the rule table does not mark `byweekday` as required. But Validation lists "a missing or empty `byweekday` on a weekly rule" as a `ValueError`. I followed the weekly section and the table, which define the behavior explicitly. A *missing* `byweekday` defaults to the weekday of `start`, while an *empty* list raises `ValueError`. Pinned by `test_R12_A1_CONTRADICTION_omitted_byweekday_uses_start_weekday`. To make a missing value raise instead, change the first branch of `_weekdays()`.

## Decisions that change results
| ID | Spec says | Unclear | Input that exposes it | Chose | Pinned by test | To change |
|---|---|---|---|---|---|---|
| A2 | lists the rule keys | Unknown keys, e.g. a typo | `{"untill": "2026-02-01"}` | `ValueError`, because ignoring the typo would silently turn a bounded series into an unbounded one | test_A2_unknown_key_rejected | `_KEYS` check in `_validate()` |
| A4 | "unknown tz (including what zoneinfo itself would reject)" | `ZoneInfo("utc")` works on macOS but fails on Linux | `tz="utc"` | Only exact names from `zoneinfo.available_timezones()` are accepted, so behavior is the same on every machine | test_A4_tz_must_be_exact_iana_name | `_zone()` |
| A6 | `until` is inclusive | `until` earlier than start | `until="2026-01-04"`, start 01-05 | An empty series, not an error | test_A6_until_before_start_is_empty | `_occurrences()` |
| A7 | byweekday "any order" | Duplicate codes | `["MO", "MO"]` | Deduplicated: one occurrence per day, using one place in `count` | test_A7_duplicate_weekday_codes_deduplicated | `_weekdays()` |
| A12/A14 | gap -> first existing local time after the gap; `until` uses the scheduled date | A gap that skips a whole day | Pacific/Apia, daily 09:00, until 2011-12-30 | The 12-30 occurrence (that day did not exist) happens at 2011-12-31 00:00 and still counts as scheduled on 12-30 | test_A12_A14_whole_day_gap_until_uses_scheduled_date | `_to_instant()` / `_end_of_gap()` |
| A9 | an empty window returns [] | Whether validation still runs | invalid freq with an empty window | Validation runs first, so it raises | test_A9_invalid_rule_raises_even_for_empty_window | order in `expand()` |

Readings I treat as settled by the spec, with tests to show it:
- Monthly: skipped months do not use up a `count` place, because they have no occurrence.
- Weekly: in the first week, days before `start` are excluded by wall-clock time.
- A fold occurrence is returned with the post-transition offset (fold=1).
- Window comparisons are done in UTC, so a fold time in the rule's own zone is compared correctly. (Python compares two datetimes that share a tzinfo by wall-clock time and ignores fold.)

## Defensive choices (inputs the spec did not contemplate)
| ID | Case | Chose | Pinned by test |
|---|---|---|---|
| A3 | Missing `tz` / `start` / `freq` | `ValueError` | test_A3_missing_required_key |
| A5 | Date strings with seconds, Z/offset, spaces, single-digit fields, non-ASCII digits, or out-of-range values | `ValueError` | test_R27_A5_malformed_start, test_R27_malformed_until, test_R27_malformed_exdate |
| A8 | Optional key present with value `None` | `ValueError` | test_A8_none_values_rejected, test_R28_* |
| A10 | Window bound not a datetime; rule not a dict | `TypeError` | test_A10_non_datetime_window_and_rule |
| A11 | `exdates` not a list/tuple; an exdate that matches nothing | `ValueError`; ignored | test_A11_* |
| A13 | `freq` case (`"Daily"`) | case-sensitive, `ValueError` | test_A13_freq_case_sensitive |
| A7 | `byweekday` given as a bare string; lowercase codes | `ValueError` | test_A7_byweekday_bare_string_rejected, test_R30_unknown_weekday_code |

## Independent check
A separate subagent saw only the spec and wrote 93 black-box tests. All 93 pass against this implementation, with no failures to triage. It flagged the same `byweekday` contradiction and chose the same resolution. It also flagged `until` before `start` and strict string formats, and assumed the same behavior I chose for both.

## Requirement traceability
| ID | Requirement | Test(s) |
|---|---|---|
| R1 | keys, interval default 1, rule not mutated | test_R1_* |
| R2 | wall-clock time stable across offsets | test_R2_same_wall_clock_across_offset_change |
| R3 | daily interval | test_R3_interval |
| R4/R5/R6 | monthly day-of-month, skipped months, interval counted from skipped month | test_R4_R5_*, test_R5_*, test_R6_* |
| R7-R11 | weekly: Monday weeks, interval-th week, listed weekdays, first-week cut-off, start only if listed | test_R7_*, test_R11_* |
| R12 | omitted byweekday | test_R12_A1_CONTRADICTION_* |
| R13 | gap -> moment of jump (03:00 NY) | test_R13_* |
| R14 | fold -> second occurrence | test_R14_*, test_R22_fold_window_compared_by_instant_in_same_zone |
| R15 | count + until -> ValueError | test_R15_* |
| R16 | unbounded; only the window is generated (far-future window < 1 s) | test_R16_* |
| R17 | count over the whole series | test_R17_* |
| R18 | until inclusive by local date | test_R18_* |
| R19/R20 | exdates match the scheduled time; they still use up count | test_R19_*, test_R20_* |
| R21-R23 | window: naive -> ValueError, half-open, by instant, empty -> [] | test_R21_*, test_R22_*, test_R23_* |
| R24 | ascending list of aware datetimes in the rule zone | test_R24_* |
| R25-R31 | validation list | test_R25_* .. test_R31_* |
| R32 | independent of machine TZ | test_R32_independent_of_machine_zone |
| EX1 | spec example | test_EX1_daily_count_three |

## Assumptions about the environment
Python 3.11.x (/opt/homebrew/bin/python3.11), standard library only. Uses the system tz database through `zoneinfo`. `test_R32` changes `TZ` with `time.tzset()` (POSIX only) and restores it afterwards.
