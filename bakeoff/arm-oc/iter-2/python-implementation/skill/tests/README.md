# Test tasks (for re-measuring the skill, not for using it)

An agent doing a user's task with this skill must not read this folder: it holds answer keys.

- task6-task9: working set. task10: held-back task (used once, for the reported number).
- Each task: `spec.md` (+ stub) is what the implementer gets. `key/` holds the hidden unittest suite (spec-determined behavior only, weighted to spelled-out edge cases), the genuine ambiguities, and a reference implementation that passes the suite.
- Written by a separate subagent from the user's order alone, before the skill was designed; the designer did not open `key/`.

Re-measure:
1. Run the skill on each spec in a fresh agent; put each delivery in `<root>/taskN/`.
2. `python3.11 tests/run_hidden.py <root> task6 task7 task8 task9 task10` prints tests run and failures (rubric A1).
3. Two blind graders score each delivery with `references/rubric.md`, given the spec, `key/ambiguities.md` and the A1 number; average them. Mix in deliveries from the version you compare against under neutral labels and ask which the user would rather receive.
