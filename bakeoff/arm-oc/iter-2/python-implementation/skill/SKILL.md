---
name: spec-to-python
description: Implement a Python 3.11 function or small module from a written spec (a page or two, sometimes with a stub file or example calls) and return working code plus unittest tests that cover every edge case the spec spells out, with a list of the places where the spec is ambiguous and what was chosen. Standard library only unless the spec says otherwise. Use whenever someone hands over a spec, docstring, ticket or README section and asks for a Python function, class or module to be written from it, or says "implement this spec", "write this function to spec", "code plus tests from this spec".
---

# Spec to Python

The usual failure is not the happy path. It is code that passes the obvious cases and breaks on rules the spec wrote down: the empty input, the inclusive end, the exception type, the tie-break, the DST gap, the half-up rounding stated once in the middle of a paragraph. The second failure is silent guessing where the spec does not decide. This process exists to stop both.

Adapted from the published AlphaCodium flow (Ridnik, Kredo, Friedman 2024: structured reflection, tests before fixes, test anchors), with the category-partition method (Ostrand and Balcer 1988) for turning spec text into test cases, AgentCoder's independent test designer (Huang et al. 2023), and decision pins for underspecified points (Mitsui 2026). Provenance and measurements: `references/recipe-card.md`.

Bundled: `scripts/check_delivery.py` (the gate), `references/hunt-list.md`, `references/rubric.md`. The `tests/` folder holds evaluation answer keys; do not read it while doing a task.

Work in a scratch folder, deliver into the folder the user names (or next to the stub). Use `python3.11`. Standard library only unless the spec names a package.

## The bar

Read this first; it is the acceptance gate for every run.

- **Target:** zero spec-stated behaviors wrong, zero ambiguities left unflagged, zero false ambiguity flags. Measured as defects per task against `references/rubric.md`. The plain test-anchored flow (the 1x) averaged 8 to 9.6 defects per task in blind grading, mostly untested spelled-out rules, missed ambiguities and settled points reported as ambiguities. This process measured 2.75 per task on the working set and 3 on a held-back task; most of what remains is missed ambiguities. The target is under 1.
- **Order checklist (must all pass):**
  1. Working code in the module file and with the exact signatures the spec names. Helper types live in the module, not imported from a stub.
  2. Tests delivered (`test_<module>.py`, `unittest`, runs with `python3.11 -m unittest`) and passing.
  3. Every edge case the spec spells out has a test that names the rule it checks.
  4. Standard library only unless the spec says otherwise; Python 3.11.
  5. The code does exactly what the spec says: nothing the spec rules out, nothing it did not ask for.
  6. Every ambiguity is reported to the user with the reading chosen and how to switch it. Nothing ambiguous is silently guessed.
- **Guard rails:** do not grow the deliverable with features, options or validation the spec did not ask for; do not pad the ambiguity list with points the spec settles.
- **End-of-run check:** `python3.11 scripts/check_delivery.py <delivery_dir> <module>` must print all PASS, and the audit (step 7) must have run. If either is missing, the run did not meet the bar; say so in the reply.

## Steps

### 1. Build the rule ledger (before any code)

Read the whole spec twice, including examples, notes, asides, the stub's docstrings and type hints. Write `LEDGER.md` in the delivery folder:

- One line per normative statement, numbered `R1, R2, ...`, each with the exact spec words in quotes (short) and its location ("Notes para 2", "example 3"). Split compound sentences: "returns an empty list for empty input and raises ValueError for negative n" is two rules.
- Rules hide in examples (an example output that implies an ordering or a rounding), in type hints (`-> tuple`, `Decimal`, aware `datetime`), in exception names and message prefixes, and in words like "only", "unless", "except", "at least", "up to", "between", "before", "after", "inclusive", "per", "each". Each of those words gets a rule.
- Where two rules could both apply to one input, record which wins and the spec words that say so. If the spec does not say, that is an ambiguity (step 2), not a rule.

Why: a model reading a long spec normalises it into the familiar version of the problem and drops the odd details (AlphaCodium's central finding). The ledger is the place where the odd details cannot be dropped, and it is what the tests and the audit are checked against.

### 2. Find the real ambiguities, and only those

For each parameter and each piece of state, list the categories of input and the choices within each (category-partition: size 0, 1, many; on, just inside, just outside each boundary; each kind of bad data). Then walk the Values, Ordering, Time and State rows of `references/hunt-list.md` against each parameter (whitespace and case in strings, leading zeros or short forms in parsed text, `bool` and negative and zero numbers, items that expire or drop out of an ordering, ties, naive datetimes, DST). For each choice, ask: does the ledger determine the output? If two readings both consistent with every line of the spec give different outputs for some concrete input, that is an ambiguity. Record it in `LEDGER.md` as `A1, A2, ...` with:

- the spec words that leave it open, and the two (or more) readings;
- a concrete separating input and what each reading returns for it;
- the reading you chose and why (closest to the spec's stated intent, then the least surprising, then the easiest to change);
- where in the code the choice lives (one named constant or one small function), so switching it is a one-line edit.

Make the walk visible: end `LEDGER.md` with a short table, one row per parameter (and per piece of state), one column per dimension that applies to it, each cell `R<n>` (settled), `A<n>` (ambiguous) or `-` (does not apply). A cell you cannot fill with an id is a question you have not answered yet. In testing, runs that only "thought about" these dimensions skipped exactly the ones below.

Commonly missed, and usually real when the spec is silent on them:

- **Look-alike types that pass a type check.** `datetime` is a subclass of `date`; `bool` is a subclass of `int`; an `int` or `float` arrives where `Decimal` is named; a `str` arrives where an iterable of strings is expected. The signature does not settle these, because the value does satisfy it.
- **Precision beyond the unit.** A money value with more decimals than cents, a duration with seconds where minutes are meant. Is it rejected, rounded, or kept?
- **Variant spellings in text.** Surrounding or inner whitespace, case, single-digit or zero-padded parts, alternative separators.
- **State after things drop out.** What ordering, count or lookup returns for items that expired, were removed or were rejected.

Do not list as ambiguities: things the spec settles anywhere (including in an example, a type hint or a stated exception), Python-level concerns the spec never touches (thread safety, performance, logging), or values the signature plainly rules out and nothing in the spec mentions (a `list` where a `Decimal` is named). Over-flagging buries the real questions: in one study, reviews aimed at a requirement listed about seven points each, of which under a fifth were the real decision. The test for every candidate is the same: two readings, both consistent with every line of the spec, that return different results for one concrete input you can write down.

### 3. Independent tests (fan out)

Spawn a fresh subagent as the test designer. Give it only the spec, the stub, and `LEDGER.md`, not your code or your plan. Ask it to write `test_<module>.py` with `unittest`: for every `R` id at least one test whose name or docstring cites the id, boundary tests on point and just off it on both sides, each error choice tested once on its own (not combined with other unusual inputs), every example from the spec as a test, and for every `A` id a test that pins the chosen reading on its separating input, named so it is obviously a decision (`test_A3_decision_...`). It computes every expected value by hand from the spec, showing the arithmetic in a comment where there is any (rounding, time arithmetic).

Why separate: tests written in the same conversation as the code inherit its misreadings; in AgentCoder's ablation, independently written tests were right far more often (88% against 61%) and covered more.

While it works, write the code (step 4). If subagents are unavailable, write the tests yourself before writing the code, from the ledger alone.

### 4. Write the code

- Match the module name, function names, parameter names, defaults, return types and exception classes in the spec exactly. Define any helper types in the module.
- Small named helpers, one per concern (parsing, validation, the core rule, formatting). Each rule that is easy to get wrong gets its own helper or line with the `R` id in a short comment.
- Use the hunt list (`references/hunt-list.md`) as you write, not after: it names the places where code that looks right is wrong (bool is an int, float to Decimal, ROUND_HALF_EVEN default, naive vs aware datetimes, DST gaps, `sorted` stability, mutating the caller's list, `strip()` removing more than spaces).
- Implement each `A` decision through its named constant or helper.

### 5. Run, anchored

Run the spec's examples first; they are anchors. Then the full suite, easiest failures first. When a test fails, before touching anything, re-read the ledger rule it cites and recompute the expected value from the spec text. Then fix whichever side is wrong: the code, or the test. Never change code just to make a test pass without naming the spec words that require the change, and never change an anchor. Every fix must keep every previously passing test passing.

### 6. Gate

Run `python3.11 scripts/check_delivery.py <delivery_dir> <module>` (path relative to this skill). It checks every ledger id has a test, stdlib-only imports and no stub import, the suite passes, and NOTES lists every ambiguity. Fix until all PASS.

### 7. Independent audit (not optional)

Spawn a fresh subagent that has not seen your reasoning. Give it the spec, the stub, and the delivery folder, and ask it to answer, citing spec lines for each:

1. Does the code do everything the spec asks? Walk the spec paragraph by paragraph, not the ledger, and for each normative sentence find the code that implements it and the test that checks it. Name any sentence that is missing from the ledger.
2. Are the expected values in the tests right? Recompute every rounding, date and boundary by hand.
3. Run five or more inputs of its own against the module for the rules most likely to be wrong (boundaries, ties, time zones, rounding, bad data, empty input) and compare with what the spec says.
4. Is anything in the code there that the spec did not ask for (extra validation, extra raising, extra fields)?
5. Is every ambiguity real (not settled somewhere in the spec), and is any real one missing?

Why: in testing, the reviews that found the most were fresh readers anchored on the request and the input, not on the builder's own rules; a builder checking against its own ledger approves the ledger's mistakes. Fix what it finds, re-run the gate, and record in one line per finding what changed.

If subagents are unavailable, do the audit yourself as a separate pass that starts from the spec text, not from the ledger.

### 8. Deliver

In the delivery folder:

- `<module>.py`
- `test_<module>.py`
- `LEDGER.md` (rules and ambiguities with ids)
- `NOTES.md`, written for the user:
  - how to run the tests (one line);
  - **Ambiguities**: one short entry per `A` id: the question, the reading chosen, the effect on a concrete input, and the one-line change to switch it. Put these first; they are the part the user must act on.
  - anything the audit changed, one line each.
  - Do not add a list of "design decisions" or "assumptions" that restates what the spec already says. If the spec decides it, it is in the ledger and the tests, not in the user's reading. A point that is neither settled by the spec nor a real ambiguity (two readings, different outputs) does not belong in NOTES.

Reply to the user with the file list, the ambiguity entries, and the gate result.
