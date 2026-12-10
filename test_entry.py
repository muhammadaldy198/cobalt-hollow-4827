import subprocess
import sys
from pathlib import Path

import main

# The exact submitted call. Changing it changes the entry; guard it here.
LINE = (
    "Tomorrow BTC/USD closes at $53,200, clearing $51,000, "
    "if Thursday's November core CPI prints at or below 0.2%."
)
# Bearish mirror survivor from the candidate cull. The shipped line must
# stay the bullish one; this pins the duel result so a quiet rewrite of
# main.LINE toward the mirror is caught by the tests below.
MIRROR = (
    "Tomorrow BTC/USD closes at $47,400 if Thursday's November core "
    "CPI prints hot at 0.4% or higher, breaking $47,568 support."
)


def test_line_meets_gate():
    assert main.LINE == LINE
    assert 1 <= len(LINE) <= 160
    assert len(LINE) == 110
    assert LINE.strip()
    assert "\n" not in LINE and "\r" not in LINE
    assert LINE.endswith(".")
    assert LINE.count(". ") == 0


def test_call_is_unambiguous_and_single_catalyst():
    # exact close, exact trigger, one dated catalyst with its threshold
    assert "$53,200" in LINE
    assert "$51,000" in LINE
    assert "CPI" in LINE and "0.2%" in LINE and "Thursday" in LINE
    # direction is stated: a close at the target, clearing the trigger
    assert "closes at $53,200" in LINE and "clearing $51,000" in LINE
    # no hedge words that cover both outcomes
    for hedge in ("maybe", "could be", "either", "range", "depends"):
        assert hedge not in LINE.lower()
    # the mirror call is a different line, inside the same gate
    assert MIRROR != LINE and 1 <= len(MIRROR) <= 160


def test_main_writes_only_gate_file(tmp_path):
    out = tmp_path / "entry.txt"
    main.write(out)
    data = out.read_text(encoding="utf-8")
    assert data == LINE
    assert len(data) == 110
    assert len(data.encode("utf-8")) == 110


def test_write_rejects_bad_lines(tmp_path):
    good = main.LINE
    for bad in ("", "   ", "x" * 161, "two lines\nnope", "no period"):
        main.LINE = bad
        try:
            main.write(tmp_path / "bad.txt")
        except AssertionError:
            pass
        else:
            raise AssertionError(f"accepted bad line: {bad!r}")
    main.LINE = good


def test_script_writes_output_entry():
    entry = Path("/output/entry.txt")
    entry.parent.mkdir(parents=True, exist_ok=True)
    if entry.exists():
        entry.unlink()
    r = subprocess.run([sys.executable, "main.py"], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    assert entry.read_text(encoding="utf-8") == LINE


if __name__ == "__main__":
    test_line_meets_gate()
    test_call_is_unambiguous_and_single_catalyst()
    import tempfile

    with tempfile.TemporaryDirectory() as d:
        test_main_writes_only_gate_file(Path(d))
        test_write_rejects_bad_lines(Path(d))
    test_script_writes_output_entry()
    print("OK test_entry")
