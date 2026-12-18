import json
import math
import random

import pytest

from bakeoff import (
    assign_labels,
    defect_ratio,
    doneness,
    pack,
    score,
    tally_task,
)


def make_grades(a_fails, b_fails, preference="tie", total=12):
    def side(fails):
        return [
            {"id": i, "pass": i not in fails, "evidence": "x"}
            for i in range(1, total + 1)
        ]

    return {"A": side(a_fails), "B": side(b_fails), "preference": preference}


def test_assign_labels_maps_both_arms_to_distinct_labels():
    labels = assign_labels(random.Random(1))
    assert sorted(labels.keys()) == ["A", "B"]
    assert sorted(labels.values()) == ["oc", "sc"]


def test_assign_labels_varies_with_the_generator():
    seen = {assign_labels(random.Random(seed))["A"] for seed in range(40)}
    assert seen == {"oc", "sc"}


def test_tally_task_unblinds_defects_and_preference():
    grades = make_grades(a_fails={1, 2, 3}, b_fails={4}, preference="B")
    result = tally_task(grades, {"A": "sc", "B": "oc"})
    assert result == {
        "sc": {"defects": 3, "checks": 12},
        "oc": {"defects": 1, "checks": 12},
        "preferred": "oc",
    }


def test_tally_task_keeps_a_tie_as_a_tie():
    grades = make_grades(a_fails=set(), b_fails=set(), preference="tie")
    assert tally_task(grades, {"A": "oc", "B": "sc"})["preferred"] == "tie"


def test_tally_task_rejects_a_rubric_with_missing_criteria():
    grades = make_grades(a_fails=set(), b_fails=set())
    broken = {**grades, "A": grades["A"][:11]}
    with pytest.raises(ValueError):
        tally_task(broken, {"A": "sc", "B": "oc"})


def test_defect_ratio_divides_baseline_by_over_cooked():
    assert defect_ratio(sc_defects=40, oc_defects=4) == 10.0


def test_defect_ratio_is_infinite_when_over_cooked_has_no_defects():
    assert math.isinf(defect_ratio(sc_defects=12, oc_defects=0))


def test_defect_ratio_is_one_when_neither_arm_has_defects():
    assert defect_ratio(sc_defects=0, oc_defects=0) == 1.0


@pytest.mark.parametrize(
    "ratio,expected",
    [(0.8, "Raw"), (1.9, "Raw"), (2.0, "Cooked"), (9.99, "Cooked"), (10.0, "Over-cooked"), (math.inf, "Over-cooked")],
)
def test_doneness_follows_the_skill_thresholds(ratio, expected):
    assert doneness(ratio) == expected


def write_output(root, arm_path, domain, task, text):
    target = root / arm_path / domain / task
    target.mkdir(parents=True, exist_ok=True)
    (target / "output.md").write_text(text)


def test_pack_then_score_round_trips_through_blind_labels(tmp_path):
    base = tmp_path / "base"
    exam = tmp_path / "exam"
    for task in ("task-1", "task-2"):
        write_output(base, "runs/sc", "demo", task, "SC OUTPUT")
        write_output(base, "runs/oc/iter-1", "demo", task, "OC OUTPUT")

    key = pack(base=base, exam=exam, iteration="iter-1", domains=["demo"], tasks=["task-1", "task-2"], rng=random.Random(7))

    for task in ("task-1", "task-2"):
        folder = exam / "grading" / "iter-1" / "demo" / task
        labels = key["demo"][task]
        for label, arm in labels.items():
            expected = "SC OUTPUT" if arm == "sc" else "OC OUTPUT"
            assert (folder / f"{label}.md").read_text() == expected
        sc_label = next(label for label, arm in labels.items() if arm == "sc")
        oc_label = "B" if sc_label == "A" else "A"
        grades = make_grades(a_fails=set(), b_fails=set(), preference=oc_label)
        grades[sc_label] = make_grades({1, 2, 3, 4, 5}, set())["A"]
        (folder / "grades.json").write_text(json.dumps(grades))

    result = score(exam=exam, iteration="iter-1", domains=["demo"], tasks=["task-1", "task-2"])

    assert result["totals"]["sc"] == {"defects": 10, "checks": 24}
    assert result["totals"]["oc"] == {"defects": 0, "checks": 24}
    assert math.isinf(result["ratio"])
    assert result["preferences"] == {"oc": 2, "sc": 0, "tie": 0}
    assert result["domains"]["demo"]["sc"]["defects"] == 10
    assert result["doneness"] == "Over-cooked"


def test_pack_does_not_leak_the_arm_into_the_grading_folder(tmp_path):
    base = tmp_path / "base"
    exam = tmp_path / "exam"
    write_output(base, "runs/sc", "demo", "task-1", "one")
    write_output(base, "runs/oc/iter-1", "demo", "task-1", "two")

    pack(base=base, exam=exam, iteration="iter-1", domains=["demo"], tasks=["task-1"], rng=random.Random(3))

    names = sorted(p.name for p in (exam / "grading" / "iter-1" / "demo" / "task-1").iterdir())
    assert names == ["A.md", "B.md"]
    assert (exam / "keys" / "iter-1.json").exists()


def test_pack_keeps_keys_from_domains_packed_earlier(tmp_path):
    base = tmp_path / "base"
    exam = tmp_path / "exam"
    for domain in ("first", "second"):
        write_output(base, "runs/sc", domain, "task-1", "one")
        write_output(base, "runs/oc/iter-1", domain, "task-1", "two")

    pack(base=base, exam=exam, iteration="iter-1", domains=["first"], tasks=["task-1"], rng=random.Random(1))
    pack(base=base, exam=exam, iteration="iter-1", domains=["second"], tasks=["task-1"], rng=random.Random(2))

    stored = json.loads((exam / "keys" / "iter-1.json").read_text())
    assert sorted(stored.keys()) == ["first", "second"]
