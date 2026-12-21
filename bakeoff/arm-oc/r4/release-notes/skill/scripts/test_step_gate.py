import json
import subprocess
import sys
from pathlib import Path

from step_gate import check, word_count

GATE = Path(__file__).with_name("step_gate.py")


def spec(**overrides):
    base = {
        "steps": [
            {"file": "01-facts.md", "min_chars": 20},
            {
                "file": "05-audit.md",
                "min_chars": 20,
                "must_match": [r"VERDICT:\s*(SHIP|FIX)"],
            },
        ],
        "deliverable": {
            "file": "08-deliverable.md",
            "max_words": 50,
            "must_contain": ["Notes before you send"],
            "must_not_match": [r"\[(TODO|placeholder|name)\]"],
        },
    }
    return {**base, **overrides}


def write(run_dir, files):
    for name, text in files.items():
        (run_dir / name).write_text(text, encoding="utf-8")


def good_files():
    return {
        "01-facts.md": "F1 the company has 12 staff, from the profile page.",
        "05-audit.md": "Checked every number against the input.\nVERDICT: SHIP",
        "08-deliverable.md": "Hi Dana,\n\nShort email body here.\n\nNotes before you send: none.",
    }


def fails(results):
    return [msg for level, msg in results if level == "FAIL"]


def test_a_complete_run_passes(tmp_path):
    write(tmp_path, good_files())
    assert fails(check(tmp_path, spec())) == []


def test_a_missing_step_file_names_the_skipped_step(tmp_path):
    files = {k: v for k, v in good_files().items() if k != "05-audit.md"}
    write(tmp_path, files)
    assert any("05-audit.md" in m and "skipped" in m for m in fails(check(tmp_path, spec())))


def test_a_stub_step_file_counts_as_skipped(tmp_path):
    write(tmp_path, {**good_files(), "01-facts.md": "tbd"})
    assert any("01-facts.md" in m for m in fails(check(tmp_path, spec())))


def test_a_step_without_its_required_marker_fails(tmp_path):
    write(tmp_path, {**good_files(), "05-audit.md": "Looked it over, all looks fine to me."})
    assert any("VERDICT" in m for m in fails(check(tmp_path, spec())))


def test_an_over_budget_deliverable_fails_with_the_count(tmp_path):
    long_body = "word " * 80 + "\nNotes before you send: none."
    write(tmp_path, {**good_files(), "08-deliverable.md": long_body})
    assert any("words" in m and "50" in m for m in fails(check(tmp_path, spec())))


def test_a_deliverable_missing_a_required_section_fails(tmp_path):
    write(tmp_path, {**good_files(), "08-deliverable.md": "Hi Dana, short body."})
    assert any("Notes before you send" in m for m in fails(check(tmp_path, spec())))


def test_a_placeholder_left_in_the_deliverable_fails(tmp_path):
    body = "Hi [name],\n\nBody.\n\nNotes before you send: none."
    write(tmp_path, {**good_files(), "08-deliverable.md": body})
    assert any("placeholder" in m.lower() or "[name]" in m for m in fails(check(tmp_path, spec())))


def test_the_deliverable_is_optional_in_the_spec(tmp_path):
    write(tmp_path, good_files())
    assert fails(check(tmp_path, {"steps": spec()["steps"]})) == []


def test_a_bad_pattern_in_the_spec_is_reported_not_crashed(tmp_path):
    write(tmp_path, good_files())
    broken = {"steps": [{"file": "01-facts.md", "must_match": ["(unclosed"]}]}
    assert any("pattern" in m for m in fails(check(tmp_path, broken)))


def test_word_count_ignores_markdown_symbols():
    assert word_count("## Heading\n\n- one two\n- three") == 4


def test_cli_exits_nonzero_and_prints_a_summary_on_failure(tmp_path):
    write(tmp_path, {"01-facts.md": "F1 the company has 12 staff, from the profile."})
    spec_path = tmp_path / "gate.json"
    spec_path.write_text(json.dumps(spec()), encoding="utf-8")
    proc = subprocess.run(
        [sys.executable, str(GATE), str(tmp_path), "--spec", str(spec_path)],
        capture_output=True,
        text=True,
    )
    assert proc.returncode == 1
    assert "SUMMARY:" in proc.stdout


def test_cli_exits_zero_on_a_complete_run(tmp_path):
    write(tmp_path, good_files())
    spec_path = tmp_path / "gate.json"
    spec_path.write_text(json.dumps(spec()), encoding="utf-8")
    proc = subprocess.run(
        [sys.executable, str(GATE), str(tmp_path), "--spec", str(spec_path)],
        capture_output=True,
        text=True,
    )
    assert proc.returncode == 0, proc.stdout


def test_cli_explains_a_malformed_spec_instead_of_crashing(tmp_path):
    write(tmp_path, good_files())
    spec_path = tmp_path / "gate.json"
    spec_path.write_text('{"steps": [{"file": "a.md", "must_match": ["\\s+"]}]}', encoding="utf-8")
    proc = subprocess.run(
        [sys.executable, str(GATE), str(tmp_path), "--spec", str(spec_path)],
        capture_output=True,
        text=True,
    )
    assert proc.returncode == 2
    assert "Traceback" not in proc.stderr
    assert "backslash" in (proc.stdout + proc.stderr).lower()
