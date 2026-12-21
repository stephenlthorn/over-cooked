# Re-measuring this skill

- `tasks/t1-t8/input.md`: test releases written by a separate agent from the user's order alone, before the skill was designed. t1-t4, t6, t7 = working set; t5, t8 = held back (used once, for the final number). t1-t5 were the first batch; t6-t8 were requested as harder after the first batch proved too easy.
- `keys/`: answer keys for graders only. A skill run must never see them.
- `baseline-1x-SKILL.md`: the faithful 1x (Kubernetes process, nothing added) that the multiple is measured against.
- `example-run/`: a worked example run folder (an invented release, not a test task) that passes `scripts/ledger_check.py` and `scripts/step_gate.py`; `scripts/test_example_run.py` keeps it that way.

To re-measure: run each version on a task in a fresh agent that sees only the skill and `input.md`; have two independent graders score each output blind with `../references/rubric.md` and the key; average them.
