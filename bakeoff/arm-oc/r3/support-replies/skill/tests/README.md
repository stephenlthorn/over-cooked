# Re-measuring this skill

- `tasks/task-1.md` .. `task-4.md`: working set. `tasks/task-5.md`: the held-back task (used once, for the reported number). All five are invented, written by a separate agent from the user's order alone, before the skill was designed.
- `keys/`: answer keys for graders only. A run being measured must never see them.
- `baseline/SKILL-1x.md`: the faithful 1x version this skill was measured against.
- Rubric: `../references/rubric.md` (defect instances, sections A-H).

## Procedure
1. For each task, run the skill in a fresh agent that sees only the skill and the task file, with the request "Draft a reply I can send to this customer." Do the same with `baseline/SKILL-1x.md`.
2. Copy each pair of outputs to X/Y names in random order; keep the mapping out of the graders' reach.
3. Two independent graders, each given the task, its key, the rubric and both drafts, count defects for X and Y, mark send-as-is (yes / minor edit / no), and say which draft the user would rather send.
4. Average the two graders. Treat a difference smaller than the graders' disagreement as no difference.

## Script tests
`cd ../scripts && python3 -m pytest -q -p no:cacheprovider` (37 tests: the step gate, the domain checker, and the bundled example run).
