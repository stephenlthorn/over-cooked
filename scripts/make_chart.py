import json, pathlib
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

root = pathlib.Path(__file__).resolve().parent.parent
data = json.loads((root / "results" / "results.json").read_text())

SC, OC = "#257de0", "#f47230"
TEXT, MUTED, GRID = "#191919", "#666666", "#e6e6e6"
names = {
    "cold-email": "Cold email",
    "pr-code-review": "PR review",
    "data-analysis": "Data analysis",
    "meeting-minutes": "Meeting minutes",
    "contract-review": "Contract review",
    "python-implementation": "Python from spec",
}
order = list(names)

def series(rnd):
    doms = data[rnd]["domains"]
    rows = []
    for d in order:
        if d not in doms:
            rows.append((names[d], None, None))
            continue
        v = doms[d]
        src = v if rnd == "round1" else v["grader_1"]
        rows.append((names[d], src["skill_creator"], src["over_cooked"]))
    return rows

plt.rcParams.update({"font.family": "Helvetica", "font.size": 11})
fig, axes = plt.subplots(1, 2, figsize=(12, 5.2), sharey=True, dpi=200)
titles = {
    "round1": "Round 1 (over-cooked v2)\nskill-creator 19, over-cooked 18 defects",
    "round2": "Round 2 (over-cooked v3/v4, two blind graders agree)\nskill-creator 19, over-cooked 9 defects",
}
for ax, rnd in zip(axes, ["round1", "round2"]):
    rows = series(rnd)
    ys = range(len(rows))
    h = 0.36
    for i, (label, sc, oc) in enumerate(rows):
        if sc is None:
            ax.text(0.2, i, "not run", va="center", color=MUTED, fontsize=10)
            continue
        ax.barh(i - h / 2 - 0.01, sc, height=h, color=SC, edgecolor="white", linewidth=2)
        ax.barh(i + h / 2 + 0.01, oc, height=h, color=OC, edgecolor="white", linewidth=2)
        ax.text(sc + 0.15, i - h / 2, str(sc), va="center", color=TEXT, fontsize=10)
        ax.text(oc + 0.15, i + h / 2, str(oc), va="center", color=TEXT, fontsize=10)
    ax.set_yticks(list(ys))
    ax.set_yticklabels([r[0] for r in rows], color=TEXT)
    ax.set_xlim(0, 9.5)
    ax.set_xlabel("Defects out of 36 checks (fewer is better)", color=MUTED)
    ax.set_title(titles[rnd], loc="left", color=TEXT, fontsize=12)
    ax.grid(axis="x", color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)
    for s in ["top", "right", "left"]:
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color(GRID)
    ax.tick_params(colors=MUTED, length=0)

axes[0].invert_yaxis()
handles = [plt.Rectangle((0, 0), 1, 1, color=SC), plt.Rectangle((0, 0), 1, 1, color=OC)]
fig.legend(handles, ["skill-creator (baseline)", "over-cooked"], loc="upper right", frameon=False, ncol=2)
fig.text(0.01, 0.01, "Each domain: 3 hidden tasks x 12 binary criteria, written by an examiner that never saw either skill. Outputs shuffled A/B before blind grading.", color=MUTED, fontsize=9)
fig.tight_layout(rect=(0, 0.04, 1, 0.93))
out = root / "assets" / "results.png"
fig.savefig(out, facecolor="white")
print(out)
