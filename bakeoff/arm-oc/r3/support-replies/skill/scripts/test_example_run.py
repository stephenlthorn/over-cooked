import json
import shutil
from pathlib import Path

from check_reply import run
from step_gate import check

HERE = Path(__file__).parent
EXAMPLE = HERE.parent / "references" / "example-run"
SPEC = json.loads((HERE / "gate.json").read_text(encoding="utf-8"))


def copy_example(tmp_path):
    target = tmp_path / "run"
    shutil.copytree(EXAMPLE, target)
    return target


def fails(results):
    return [msg for level, msg in results if level == "FAIL"]


def test_the_bundled_example_passes_the_checks_and_the_gate(tmp_path):
    target = copy_example(tmp_path)
    assert run(target, "2026-12-21") == 0
    assert fails(check(target, SPEC)) == []


def test_the_gate_catches_a_skipped_audit_on_the_example(tmp_path):
    target = copy_example(tmp_path)
    (target / "06-audit.md").unlink()
    assert any("06-audit.md" in m for m in fails(check(target, SPEC)))


def test_the_gate_catches_a_placeholder_sign_off_on_the_example(tmp_path):
    target = copy_example(tmp_path)
    reply = (target / "09-reply.md").read_text(encoding="utf-8").replace("Sam\n", "[Your name]\n")
    (target / "09-reply.md").write_text(reply, encoding="utf-8")
    assert fails(check(target, SPEC))


def test_the_checks_catch_a_mistyped_refund_in_the_example(tmp_path):
    target = copy_example(tmp_path)
    reply = (target / "09-reply.md").read_text(encoding="utf-8").replace("$103.68", "$96.00")
    reply = reply.replace("$96.00", "$103.86")
    (target / "09-reply.md").write_text(reply, encoding="utf-8")
    assert run(target, "2026-12-21") == 1


def test_a_note_that_starts_without_the_required_header_fails_the_gate(tmp_path):
    target = copy_example(tmp_path)
    (target / "08-note.md").write_text("All good, send it.", encoding="utf-8")
    assert any("08-note.md" in m for m in fails(check(target, SPEC)))
