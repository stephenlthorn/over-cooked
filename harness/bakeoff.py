"""Blind packing and scoring for the over-cooked vs skill-creator bake-off.

pack:  copy each arm's output for a task into a grading folder as A.md / B.md
       in random order, and keep the label key outside that folder.
score: read the grader's grades.json files, unblind them with the key, and
       report defects per arm and the defect ratio.
"""

import argparse
import json
import math
import random
import shutil
from pathlib import Path

ARMS = ("sc", "oc")
LABELS = ("A", "B")
DOMAINS = ("pr-code-review", "contract-review", "data-analysis", "cold-email", "meeting-minutes")
TASKS = ("task-1", "task-2", "task-3")
CRITERIA_PER_TASK = 12


def assign_labels(rng):
    arms = list(ARMS)
    rng.shuffle(arms)
    return dict(zip(LABELS, arms))


def run_output(base, arm, iteration, domain, task):
    arm_root = Path(base) / "runs" / ("sc" if arm == "sc" else f"oc/{iteration}")
    return arm_root / domain / task / "output.md"


def pack(*, base, exam, iteration, domains, tasks, rng):
    key = {
        domain: {task: assign_labels(rng) for task in tasks}
        for domain in domains
    }
    for domain, by_task in key.items():
        for task, labels in by_task.items():
            folder = Path(exam) / "grading" / iteration / domain / task
            folder.mkdir(parents=True, exist_ok=True)
            for label, arm in labels.items():
                shutil.copyfile(run_output(base, arm, iteration, domain, task), folder / f"{label}.md")
    key_path = Path(exam) / "keys" / f"{iteration}.json"
    key_path.parent.mkdir(parents=True, exist_ok=True)
    earlier = json.loads(key_path.read_text()) if key_path.exists() else {}
    key_path.write_text(json.dumps({**earlier, **key}, indent=2))
    return key


def count_defects(criteria):
    if len(criteria) != CRITERIA_PER_TASK:
        raise ValueError(f"expected {CRITERIA_PER_TASK} criteria, got {len(criteria)}")
    return sum(1 for criterion in criteria if not criterion["pass"])


def tally_task(grades, labels):
    by_arm = {
        labels[label]: {"defects": count_defects(grades[label]), "checks": len(grades[label])}
        for label in LABELS
    }
    preference = grades.get("preference", "tie")
    return {**by_arm, "preferred": labels.get(preference, "tie")}


def defect_ratio(*, sc_defects, oc_defects):
    if oc_defects == 0:
        return 1.0 if sc_defects == 0 else math.inf
    return sc_defects / oc_defects


def doneness(ratio):
    if ratio >= 10:
        return "Over-cooked"
    if ratio >= 2:
        return "Cooked"
    return "Raw"


def sum_arm(results, arm):
    return {
        "defects": sum(result[arm]["defects"] for result in results),
        "checks": sum(result[arm]["checks"] for result in results),
    }


def score(*, exam, iteration, domains, tasks):
    key = json.loads((Path(exam) / "keys" / f"{iteration}.json").read_text())

    def task_result(domain, task):
        grades_path = Path(exam) / "grading" / iteration / domain / task / "grades.json"
        return tally_task(json.loads(grades_path.read_text()), key[domain][task])

    per_task = {domain: {task: task_result(domain, task) for task in tasks} for domain in domains}
    per_domain = {
        domain: {
            **{arm: sum_arm(list(by_task.values()), arm) for arm in ARMS},
            "ratio": defect_ratio(
                sc_defects=sum_arm(list(by_task.values()), "sc")["defects"],
                oc_defects=sum_arm(list(by_task.values()), "oc")["defects"],
            ),
        }
        for domain, by_task in per_task.items()
    }
    everything = [result for by_task in per_task.values() for result in by_task.values()]
    totals = {arm: sum_arm(everything, arm) for arm in ARMS}
    ratio = defect_ratio(sc_defects=totals["sc"]["defects"], oc_defects=totals["oc"]["defects"])
    preferences = {
        choice: sum(1 for result in everything if result["preferred"] == choice)
        for choice in ("oc", "sc", "tie")
    }
    return {
        "iteration": iteration,
        "tasks": per_task,
        "domains": per_domain,
        "totals": totals,
        "ratio": ratio,
        "preferences": preferences,
        "doneness": doneness(ratio),
    }


def show_ratio(ratio):
    return "no over-cooked defects" if math.isinf(ratio) else f"{ratio:.2f}x"


def render(result):
    rows = [
        f"| {domain} | {d['sc']['defects']}/{d['sc']['checks']} | {d['oc']['defects']}/{d['oc']['checks']} | {show_ratio(d['ratio'])} |"
        for domain, d in result["domains"].items()
    ]
    totals = result["totals"]
    prefs = result["preferences"]
    return "\n".join(
        [
            f"# Bake-off {result['iteration']}",
            "",
            "Defects are failed rubric criteria on held-out tasks, graded blind. Lower is better.",
            "",
            "| Domain | skill-creator defects | over-cooked defects | Ratio |",
            "|---|---|---|---|",
            *rows,
            f"| **Total** | **{totals['sc']['defects']}/{totals['sc']['checks']}** | **{totals['oc']['defects']}/{totals['oc']['checks']}** | **{show_ratio(result['ratio'])}** |",
            "",
            f"Blind pairwise preference: over-cooked {prefs['oc']}, skill-creator {prefs['sc']}, tie {prefs['tie']}.",
            "",
            f"Doneness: {result['doneness']}",
            "",
        ]
    )


def to_jsonable(result):
    return json.loads(json.dumps(result).replace("Infinity", '"inf"'))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("command", choices=["pack", "score"])
    parser.add_argument("--iter", required=True)
    parser.add_argument("--base", default=".")
    parser.add_argument("--exam", default="exam")
    parser.add_argument("--domains", nargs="*", default=list(DOMAINS))
    parser.add_argument("--tasks", nargs="*", default=list(TASKS))
    args = parser.parse_args()

    if args.command == "pack":
        pack(base=args.base, exam=args.exam, iteration=args.iter, domains=args.domains, tasks=args.tasks, rng=random.SystemRandom())
        print(f"packed {len(args.domains) * len(args.tasks)} tasks for {args.iter}")
        return

    result = score(exam=args.exam, iteration=args.iter, domains=args.domains, tasks=args.tasks)
    results_dir = Path(args.base) / "results"
    results_dir.mkdir(parents=True, exist_ok=True)
    (results_dir / f"{args.iter}.json").write_text(json.dumps(to_jsonable(result), indent=2))
    (results_dir / f"{args.iter}.md").write_text(render(result))
    print(render(result))


if __name__ == "__main__":
    main()
