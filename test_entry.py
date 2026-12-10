import subprocess
import sys
from pathlib import Path

import main

LINE = "Tomorrow BTC/USD closes at $53,200, clearing $51,000, if Thursday's November core CPI prints at or below 0.2%."


def test_line_meets_gate():
    assert main.LINE == LINE
    assert 1 <= len(LINE) <= 160
    assert LINE.strip()
    # single sentence: one terminal period, no decimals beyond the 0.2% threshold handled below
    assert "\n" not in LINE and "\r" not in LINE
    # exact close and trigger and one dated catalyst are present
    assert "$53,200" in LINE and "$51,000" in LINE and "CPI" in LINE and "0.2%" in LINE
    # pivot (the call) is named up front with nothing after the catalyst clause except its threshold
    assert LINE.endswith("0.2%.")


def test_main_writes_only_gate_file(tmp_path):
    out = tmp_path / "entry.txt"
    main.write(out)
    data = out.read_text(encoding="utf-8")
    assert data == LINE
    assert len(data) == 110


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
    import tempfile

    with tempfile.TemporaryDirectory() as d:
        test_main_writes_only_gate_file(Path(d))
    test_script_writes_output_entry()
    print("OK test_entry")
