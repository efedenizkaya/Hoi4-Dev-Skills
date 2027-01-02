"""error_triage exit codes and clean-log deltas (from the owner audit)."""

from pathlib import Path

from tools.error_triage import main

FIX = Path(__file__).parent / "fixtures"


def test_positive_delta_exits_1(capsys):
    before = FIX / "error_before.log"
    after = FIX / "error_after.log"  # has +2 net new errors vs before
    rc = main([str(after), "--against", str(before)])
    assert rc == 1


def test_negative_delta_exits_0(capsys, tmp_path):
    baseline = FIX / "error_before.log"
    better = tmp_path / "better.log"
    lines = baseline.read_text(encoding="utf-8").splitlines(keepends=True)
    better.write_text(
        "".join(line for line in lines if "set_technology: Invalid tech" not in line),
        encoding="utf-8",
    )  # one invalid-tech fixed, everything else unchanged
    rc = main([str(better), "--against", str(baseline)])
    captured = capsys.readouterr()
    assert rc == 0
    assert "invalid-tech" in captured.out and "-1" in captured.out


def test_clean_current_log_with_dirty_baseline_shows_delta(capsys, tmp_path):
    clean = tmp_path / "clean.log"
    clean.write_text("", encoding="utf-8")
    dirty = FIX / "error_after.log"
    rc = main([str(clean), "--against", str(dirty)])
    captured = capsys.readouterr()
    assert rc == 0
    assert "invalid-scope" in captured.out  # classes shown as fixed


def test_missing_log_exits_2(capsys, tmp_path):
    rc = main([str(tmp_path / "nope.log")])
    assert rc == 2
    assert "log file not found" in capsys.readouterr().err


def test_missing_baseline_exits_2(capsys, tmp_path):
    rc = main([str(FIX / "error_before.log"), "--against",
               str(tmp_path / "nope.log")])
    assert rc == 2
    assert "baseline log not found" in capsys.readouterr().err
