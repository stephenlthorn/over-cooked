import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).parent
EXAMPLE = HERE.parent / "tests" / "example-run"


def run(*args):
    return subprocess.run([sys.executable, *map(str, args)], capture_output=True, text=True)


def test_the_worked_example_passes_the_ledger_check(tmp_path):
    out = tmp_path / "check.txt"
    proc = run(HERE / "ledger_check.py", EXAMPLE / "input.md", EXAMPLE / "02-ledger.md", EXAMPLE / "deliverable.md", "--out", out)
    assert proc.returncode == 0, proc.stdout
    assert "WARN" not in proc.stdout


def test_the_worked_example_passes_the_gate():
    proc = run(HERE / "step_gate.py", EXAMPLE, "--spec", HERE / "gate.json")
    assert proc.returncode == 0, proc.stdout
