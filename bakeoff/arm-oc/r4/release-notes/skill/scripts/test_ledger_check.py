import subprocess
import sys
from pathlib import Path

from ledger_check import check, parse_ledger

SCRIPT = Path(__file__).with_name("ledger_check.py")

HEADER = (
    "| PR | Title | Shipped | User-facing | Impact | Affects | Decision | Note or reason | Evidence |\n"
    "|---|---|---|---|---|---|---|---|---|\n"
)

INPUT = """# Release prep: Widgetly 3.2.0
## Previous notes
- Fixed login loop (#88)
## Merged PRs
### #101 Add CSV export
Adds CSV export to reports.
### #102 Bump eslint
### #103 Change default page size
Default page size 50 -> 25.
### #104 Maybe internal thing
"""


def row(pr, shipped="YES", user="YES", impact="NONE", affects="all", decision="INCLUDE",
        note="Added CSV export", evidence="body: 'Adds CSV export to reports'"):
    return f"| {pr} | t | {shipped} | {user} | {impact} | {affects} | {decision} | {note} | {evidence} |\n"


def good_ledger():
    return HEADER + "".join([
        row("#101"),
        row("#102", user="NO", decision="EXCLUDE", note="dev dependency", evidence="title: 'Bump eslint'"),
        row("#103", impact="HEADS-UP", note="default page size 50 to 25. Action: set page_size=50 to keep old size", evidence="body: '50 -> 25'"),
        row("#104", shipped="UNCLEAR", user="UNCLEAR", decision="UNSURE", note="no description", evidence="empty body, no labels"),
    ])


GOOD_DELIVERABLE = """# Widgetly 3.2.0
## Heads up
- The default page size is now 25 (was 50).
## New
- Export reports as CSV.

---
## For the release manager (not for publication)
- #104: empty description; left out. Confirm whether it is customer-visible.
"""


def setup(tmp_path, ledger=None, deliverable=GOOD_DELIVERABLE, text=INPUT):
    (tmp_path / "input.md").write_text(text, encoding="utf-8")
    (tmp_path / "02-ledger.md").write_text(ledger if ledger is not None else good_ledger(), encoding="utf-8")
    (tmp_path / "deliverable.md").write_text(deliverable, encoding="utf-8")
    return tmp_path / "input.md", tmp_path / "02-ledger.md", tmp_path / "deliverable.md"


def fails(results):
    return [m for level, m in results if level == "FAIL"]


def warns(results):
    return [m for level, m in results if level == "WARN"]


def test_a_complete_consistent_run_passes(tmp_path):
    assert fails(check(*setup(tmp_path))) == []


def test_parse_ledger_skips_header_and_separator():
    rows = parse_ledger(good_ledger())
    assert [r["pr"] for r in rows] == ["#101", "#102", "#103", "#104"]


def test_a_pr_id_not_in_the_input_is_flagged_as_invented(tmp_path):
    ledger = good_ledger() + row("#999")
    assert any("#999" in m and "not found in the input" in m for m in fails(check(*setup(tmp_path, ledger))))


def test_an_invalid_decision_value_fails(tmp_path):
    ledger = good_ledger().replace("| INCLUDE | Added CSV", "| MAYBE | Added CSV")
    assert any("Decision" in m and "#101" in m for m in fails(check(*setup(tmp_path, ledger))))


def test_a_row_without_evidence_fails(tmp_path):
    ledger = HEADER + row("#101", evidence="") + good_ledger().split("\n", 3)[3]
    assert any("evidence" in m.lower() and "#101" in m for m in fails(check(*setup(tmp_path, ledger))))


def test_an_unshipped_change_cannot_be_included(tmp_path):
    ledger = good_ledger().replace(row("#101"), row("#101", shipped="NO"))
    assert any("#101" in m and "not shipped" in m for m in fails(check(*setup(tmp_path, ledger))))


def test_an_unsure_row_must_be_raised_in_the_release_manager_section(tmp_path):
    deliverable = GOOD_DELIVERABLE.replace("- #104: empty description; left out. Confirm whether it is customer-visible.\n", "- nothing\n")
    assert any("#104" in m and "release manager" in m for m in fails(check(*setup(tmp_path, deliverable=deliverable))))


def test_a_missing_release_manager_section_fails(tmp_path):
    deliverable = GOOD_DELIVERABLE.split("---")[0]
    assert any("For the release manager" in m for m in fails(check(*setup(tmp_path, deliverable=deliverable))))


def test_ids_in_the_input_missing_from_the_ledger_are_warned_not_failed(tmp_path):
    ledger = good_ledger().replace(row("#102", user="NO", decision="EXCLUDE", note="dev dependency", evidence="title: 'Bump eslint'"), "")
    results = check(*setup(tmp_path, ledger))
    assert any("#102" in m for m in warns(results))
    assert fails(results) == []


def test_an_empty_ledger_fails(tmp_path):
    assert any("no rows" in m for m in fails(check(*setup(tmp_path, HEADER))))


def test_jira_style_ids_are_accepted(tmp_path):
    text = INPUT + "### QS-4470 Forward-port fix\n"
    ledger = good_ledger() + row("QS-4470", user="NO", decision="EXCLUDE", note="already in 3.1.1", evidence="title: 'Forward-port'")
    assert fails(check(*setup(tmp_path, ledger, text=text))) == []


def test_cli_writes_a_report_and_exits_nonzero_on_failure(tmp_path):
    inp, led, dlv = setup(tmp_path, good_ledger() + row("#999"))
    out = tmp_path / "07-ledger-check.txt"
    proc = subprocess.run([sys.executable, str(SCRIPT), str(inp), str(led), str(dlv), "--out", str(out)],
                          capture_output=True, text=True)
    assert proc.returncode == 1
    assert "LEDGER: FAIL" in out.read_text(encoding="utf-8")


def test_cli_writes_pass_on_a_good_run(tmp_path):
    inp, led, dlv = setup(tmp_path)
    out = tmp_path / "07-ledger-check.txt"
    proc = subprocess.run([sys.executable, str(SCRIPT), str(inp), str(led), str(dlv), "--out", str(out)],
                          capture_output=True, text=True)
    assert proc.returncode == 0, proc.stdout
    assert "LEDGER: PASS" in out.read_text(encoding="utf-8")


def test_an_included_breaking_or_heads_up_row_must_state_the_customer_action(tmp_path):
    ledger = good_ledger().replace(". Action: set page_size=50 to keep old size", "")
    assert any("#103" in m and "Action:" in m for m in fails(check(*setup(tmp_path, ledger))))


def test_action_none_is_an_acceptable_explicit_answer(tmp_path):
    ledger = good_ledger().replace("Action: set page_size=50 to keep old size", "Action: none needed, input says existing pages keep size")
    assert fails(check(*setup(tmp_path, ledger))) == []
