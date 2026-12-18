---
name: python-from-spec
description: Implement a Python function or small module from a written spec (a page of requirements, optionally a stub file or example calls) and deliver working code plus tests that pin every rule the spec states - empty input, boundaries, bad data, ordering and tie-breaks, time zones, rounding - with ambiguities reported instead of silently guessed. Use this whenever someone hands over a spec, requirements doc, ticket, docstring or stub and asks for the Python implementation, "fill in this stub", "make these examples work", or "code this up with tests", even if they do not say "spec". Standard library and Python 3.11 by default.
---

# Python from spec

The person handing you a spec has been burned before: AI-written code passes the happy path and then breaks on exactly the edge cases the spec spelled out. Your job is not "write a function that does roughly this"; it is "make every sentence of the spec true, prove it with tests, and say out loud where the spec does not decide something."

The method is a requirements ledger: turn the spec into numbered, atomic rules, write a test for each rule before the code, then trace every rule to a passing test. Most edge-case bugs are rules that were read once and never turned into a test.

## Defaults (unless the spec or the project says otherwise)

- Python 3.11, standard library only. No third-party packages, not even for tests.
- Tests use `unittest` so they run anywhere with `python3.11 -m unittest`. If the project already uses pytest, match it.
- Keep exactly the names, signatures, parameter order, return types and exception types the spec or stub gives. A stub is a contract: do not rename, reorder, add required parameters, or change a dataclass.
- Find the interpreter: `python3.11 --version`; fall back to `python3` and note the version in the report if it is not 3.11 (some behavior differs, e.g. `datetime.fromisoformat` only accepts `Z` from 3.11).

## Workflow

### 1. Read everything, then build the ledger

Read the whole spec, the stub and any examples before writing anything. Then run:

```bash
python3.11 <skill-dir>/scripts/extract_clauses.py SPEC_FILE > work/LEDGER.md
```

This numbers every sentence and bullet of the spec (`C1`, `C2`, ...) and tags the ones carrying edge-case trigger words (empty, at most, inclusive, round, sort, raise, zone, duplicate, ...). It is a draft so you do not skip a clause; edit it into the ledger. If the spec is pasted in chat rather than a file, save it to a file first.

Rewrite it into the ledger format:

```markdown
## Requirements
- R1 (C4): total given as float -> raise TypeError
- R2 (C4): total with more than two decimal places, e.g. "1.005" -> raise ValueError
- R3 (C9): output list is in the same order as the input weights
- R4 (EX1): split_bill("10.00", [1, 1, 1]) == [Decimal("3.34"), Decimal("3.33"), Decimal("3.33")]
...
## Ambiguities
- A1 (C4): negative totals are not mentioned. Chose: <behavior>. Why: <reason>. To change: <where>.
```

Rules for a good ledger:

- **Atomic.** One observable behavior per line. "Weights must be non-negative and at least one must be positive; otherwise raise ValueError" is three requirements (negative weight, all-zero weights, and the exception type).
- **Every example is a requirement**, copied verbatim (`EX1`, `EX2`). Examples are the one place the spec author shows you the answer.
- **Hand-trace every example through the rules before writing any code.** Write the intermediate values in the ledger (`EX3: page_window(page=0, size=10) -> C4 says pages are 1-based and out-of-range raises ValueError -> ValueError; spec shows [] -> CONTRADICTION`). This is the cheapest way to find the places where your reading of the prose is wrong or the spec contradicts itself, and it is much easier now than after the code is written and a test is mysteriously red.
- **Exact numbers and words.** Keep "at most", "more than", "up to and including", "rounded down", "the earlier one". Off-by-one bugs come from paraphrasing these.
- **Implied requirements count.** "Only iterate once" means a generator input must work. "Returns a list" means not a tuple or generator. "Exactly two decimal places" means `Decimal("3.30")`, not `Decimal("3.3")`.

### 2. Sweep for edge cases the spec implies

For every input parameter and every rule, go through `references/edge-cases.md` (read it now; it is a checklist plus the Python-specific traps that cause most of these bugs: banker's rounding, `bool` being an `int`, naive vs aware datetimes, `ZoneInfoNotFoundError` not being a `ValueError`, `Decimal("NaN")` parsing, `\d` and `int()` accepting non-ASCII digits, and so on).

Each item on that list ends in exactly one of:

- the spec decides it -> it is already an `R` line (add it if you missed it);
- the spec does not decide it, and it plausibly matters -> an `A` line in the ambiguity log;
- irrelevant to this spec -> drop it silently.

Do not invent requirements. If the spec says nothing about whitespace around a string number, that is an ambiguity, not a rule you get to make up and present as the spec.

### 3. Decide each ambiguity, and make the decision cheap to reverse

No human is available to ask, so you must pick. Pick in this order of preference:

1. What the spec's examples imply.
2. What is consistent with the spec's other rules and its stated purpose (e.g. "floats cannot represent cents exactly" tells you the author cares about exactness, so reject rather than coerce lossy inputs).
3. The behavior that fails loudly over the one that silently changes or drops data - but only when the spec has not signalled leniency. Raising is easy to relax later; silent wrong output is not discoverable.
4. The standard library's own convention for the same situation.

Then: write a test that pins the chosen behavior and name it after the ambiguity (`test_A1_negative_total_raises`), so a reviewer can find and flip it in one place. Never hide a guess in the code only.

If the spec is internally contradictory (two rules, or a rule and an example, disagree), do not quietly satisfy one side. Resolve it like this, and report it prominently either way:

- If some coherent reading of the prose produces the example, adopt that reading (log it as an ambiguity: the prose alone did not force it).
- If no coherent reading does, the example is most likely a typo. Follow the prose, and do not special-case code to force that one output. Keep the example in the test file as a test that asserts what your code returns, named `test_CONTRADICTION_EX5_...`, with the spec's expected value quoted in the assertion message, so a reviewer sees it immediately.
- If two prose rules conflict, follow the more specific one.

### 4. Write the tests first

Create the test file before the implementation. Each test name or docstring carries its ledger ID (`test_R7_tie_goes_to_earlier_participant`). Cover:

- every `R` line, with the exact boundary values (the value at the limit, one step inside, one step outside);
- every `EX` line verbatim;
- every `A` line, pinning your choice;
- exception *type* (`assertRaises(ValueError)`), not just "it raises" - the spec named a type for a reason;
- output *type and shape* where the spec states it (list vs tuple, `date` vs `datetime`, `Decimal` exponent, frozen dataclass);
- at least one property-style check where an invariant exists ("shares always sum to total": loop over many inputs and assert it), because invariants catch cases you did not think to enumerate.

Run the tests against the stub (or an empty function) and confirm they fail. A test that passes before any code exists is testing nothing.

### 5. Implement

Write the plainest code that satisfies the ledger. Guidance that prevents the usual misses:

- Validate inputs up front, in the order the spec lists them, before doing work. Convert at the boundary (parse strings to `Decimal`, timestamps to aware `datetime`) and compute on clean types.
- Translate library exceptions into the exception the spec names (`ZoneInfoNotFoundError` -> `ValueError`, `decimal.InvalidOperation` -> `ValueError`), using `raise ... from err`.
- Materialize an iterable once (`items = list(iterable)`) when you need it twice.
- Do not mutate the caller's inputs.
- For tie-breaks and ordering, build an explicit sort key tuple that mirrors the spec's priority list, rather than relying on dict order or a two-pass sort you have to reason about.
- Money and decimal places: `Decimal` end to end, `quantize` with an explicit rounding mode that matches the spec's words.
- Keep module-level code free of side effects. stdlib only.

### 6. Verify

1. Run the full test suite: `python3.11 -m unittest -v` from the output directory. Everything passes.
2. Run the trace check: `python3.11 <skill-dir>/scripts/trace_check.py work/LEDGER.md path/to/test_file.py`. It lists any `R`/`EX`/`A` IDs with no test mentioning them. Fix gaps until it reports none (or justify each remaining one in the report).
3. Re-read the spec one sentence at a time against the code, not against your memory of it. Ask of each sentence: "what input would make my code violate this?" and try that input.
4. **Independent second reader.** Do this by default whenever you can spawn a subagent; skip it only for a spec with a handful of rules and no dates, money, ordering or parsing. Your own tests share your blind spots: if you misread "rounded down" or "exclusive", the test you wrote encodes the same misreading and passes. A reader who never saw your interpretation is the only cheap way to catch that, and it is exactly the failure the person asking for this work is worried about.

   Give a fresh subagent only the spec file, the stub (if any), the module and function name, and an output path. Do not give it your code, ledger or notes. Ask it to write black-box `unittest` tests for every rule, boundary and example the spec states, especially empty input, limits, invalid data, ordering and time zones, and to list anything it found ambiguous, saved to a separate file (e.g. `work/test_blackbox.py`). Ask for focused tests, roughly one to three per rule (typically 30 to 60 in total), not exhaustive permutations: the value is in an independent reading of each clause, not in volume, and a huge file costs time to write and triage. You can keep working while it runs. Then run its tests against your implementation. Each failure is one of:
   - your bug: fix it, and add a ledger-tagged test to your own suite;
   - its misreading: discard that test, but reread the clause once more to be sure;
   - a genuine ambiguity you missed: add an `A` line, decide, pin with a test, report.

   Also compare its list of ambiguities with yours. Keep the black-box file out of the deliverable; fold the useful tests into your own suite instead. Record in the notes how many black-box tests ran and what they found.

### 7. Deliver

Put in the output location:

- the module (`<name>.py`), or the filled-in stub file in place;
- the test file (`test_<name>.py`), runnable with `python3.11 -m unittest`;
- `IMPLEMENTATION_NOTES.md` using the template below.

Then give the same summary in your reply, leading with contradictions and ambiguities, because those are what the person needs to act on.

Rank the ambiguities. The person has limited attention, and ten defensive type-check decisions listed with equal weight will bury the one decision that changes results. Split them in the notes and the reply:

- **Decisions that change results for realistic inputs** (a boundary that could go either way, which duplicate wins, raise vs skip on bad data, rounding of negatives, how two rules interact). List each one individually, with the input that exposes it.
- **Defensive choices** for inputs the spec did not contemplate (wrong types, `None`, absurdly large values, validation order). Summarize these in one or two lines; the full table stays in the notes.

```markdown
# <name>: implementation notes

## How to run
python3.11 -m unittest -v test_<name>      # N tests, all passing

## Contradictions in the spec
(none, or each one: what conflicts, which side was followed, which test shows it)

## Decisions that change results
| ID | Spec says | Unclear | Input that exposes it | Chose | Pinned by test | To change |
| A1 | "..." | negative totals not covered | split_bill("-1.00", [1, 1]) | raise ValueError | test_A1_... | the guard in split_bill() |

## Defensive choices (inputs the spec did not contemplate)
| ID | Case | Chose | Pinned by test |

## Independent check
(how many black-box tests the second reader wrote, how many failed, and what each failure turned out to be; or why it was skipped)

## Requirement traceability
| ID | Requirement | Test(s) |
| R1 | float total -> TypeError | test_R1_float_total_rejected |
...

## Assumptions about the environment
Python version used, anything not covered by "stdlib only".
```

Keep the notes factual and short. Do not claim behavior that no test demonstrates.

## Scaling

- Tiny spec (a few rules, one function): the workflow still applies, but the ledger may be ten lines and the second reader is optional.
- Module with several functions: one ledger section per function, one test class per function, shared fixtures as plain module-level constants or factory functions.
- If the spec asks for something the stdlib cannot reasonably do, say so in the notes rather than pulling in a dependency.
