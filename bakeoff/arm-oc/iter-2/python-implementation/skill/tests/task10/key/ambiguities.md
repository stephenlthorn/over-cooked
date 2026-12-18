# Task 10 ambiguities (not covered by hidden tests)

1. `freq` spelling variants.
   Spec phrase: "a `freq` that is not one of the three" (`"daily"`, `"weekly"`, `"monthly"`). Whether `"Daily"`, `" daily"` or `"DAILY"` count as one of the three is not said. Flag it; pick a stated default (exact match) and keep it easy to change.

2. Duplicates in `describe`.
   Spec phrase: "Times are written `HH:MM` ..., in ascending order and joined by `" and "`" and weekday names "in Monday-first order". For `times=[9:00, 9:00]` or `weekdays=(0, 0, 2)` the spec says duplicates do not matter for the nominal times, but does not say whether the description repeats them (`09:00 and 09:00`, `Mon,Mon,Wed`) or collapses them. Flag it.

3. Dates beyond the range of `datetime`.
   Spec phrase: none. An open-ended rule asked for `next_after` near 9999-12-31, or a window ending there, runs off the end of the calendar. Neither `None`, a `ScheduleError`, nor an `OverflowError` is specified. Flag it; do not loop forever or crash with an uncontrolled error silently.

4. `Rule.start` or `times` entries with a `fold` attribute set, and `until` landing in an overlap.
   Spec phrases: "`Rule.start` ... naive local wall-clock datetime" and "`until` itself is included. This comparison is made on the nominal local times". A naive `fold=1` start, or an `until` that falls in a repeated hour, is compared as plain wall-clock values in the spec, but whether `fold` should influence the comparison, or the monthly second-occurrence choice, is not stated.
