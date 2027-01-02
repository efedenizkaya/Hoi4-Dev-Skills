from pathlib import Path

from tools.error_triage import classify, diff, main, parse_log

FIXTURES = Path(__file__).parent / "fixtures"
BEFORE = FIXTURES / "error_before.log"
AFTER = FIXTURES / "error_after.log"


def test_parse_line_format():
    errors = parse_log(BEFORE)
    assert len(errors) == 8
    first = errors[0]
    assert first.time == "18:53:57"
    assert first.date == "1936.01.01.12"
    assert first.source == "database_scoped_variables.cpp:267"
    assert first.message.startswith("invalid database object")


def test_classification_buckets():
    errors = parse_log(BEFORE)
    buckets = classify(errors)
    assert len(buckets["invalid-database-object"]) == 3
    assert len(buckets["invalid-tech"]) == 1
    assert len(buckets["invalid-scope"]) == 2
    assert len(buckets["loc-error"]) == 1
    assert len(buckets["other"]) == 1


def test_diff_groups_repeats():
    """Identical repeated errors count as one class; only real changes move
    the delta. Digit-only differences (line numbers) must not split groups."""
    before = parse_log(BEFORE)
    after = parse_log(AFTER)
    delta = diff(before, after)
    # the three invalid-database-object errors persist unchanged -> 0
    assert delta["invalid-database-object"] == 0
    # one extra "Invalid tech" line was added
    assert delta["invalid-tech"] == 1
    # one extra set_character_flag error (same message, different line)
    assert delta["invalid-scope"] == 1
    # the loc error was fixed
    assert delta["loc-error"] == -1
    # recruit_character error persists
    assert delta["other"] == 0


def test_diff_distinguishes_digit_variant_messages():
    """Fixing loc key 1006 while introducing 1007 must be visible per-group:
    only file:line-number churn may be normalized away, never digits inside
    the message body."""
    from tools.error_triage import LogError, diff_groups

    before = [LogError("10:00:00", "1936.1.1", "x.cpp:1",
                       "Some localisation key is missing somewhere: wtt_germany.1006.a")]
    after = [LogError("10:00:00", "1936.1.1", "x.cpp:1",
                      "Some localisation key is missing somewhere: wtt_germany.1007.a")]
    delta = diff_groups(before, after)
    assert delta[("loc-error",
                  "Some localisation key is missing somewhere: wtt_germany.1006.a")] == -1
    assert delta[("loc-error",
                  "Some localisation key is missing somewhere: wtt_germany.1007.a")] == 1


def test_file_line_churn_still_groups_together():
    from tools.error_triage import LogError, diff_groups

    a = LogError("10:00:00", "1936.1.1", "x.cpp:1",
                 "history/countries/FIN.txt:393: set_character_flag: Invalid Scope")
    b = LogError("10:00:01", "1936.1.1", "x.cpp:1",
                 "history/countries/FIN.txt:400: set_character_flag: Invalid Scope")
    assert diff_groups([a], [b]) == {}  # identical group, net zero


def test_cli_runs_on_fixture(capsys):
    rc = main([str(AFTER), "--against", str(BEFORE)])
    out = capsys.readouterr().out
    assert rc == 1  # the diff contains net new errors -> CI gate fails
    assert "invalid-tech" in out
    assert "+1" in out
    assert "loc-error" in out and "-1" in out


def test_cli_output_strips_control_characters(tmp_path, capsys):
    """ANSI/control bytes in log messages never reach the terminal."""
    log = tmp_path / "crafted.log"
    log.write_text(
        "[10:00:00][x.cpp:1]: set_technology: Invalid tech \x1b[31mRED\x07\n",
        encoding="utf-8")
    rc = main([str(log)])
    out = capsys.readouterr().out
    assert rc == 0
    assert "invalid-tech" in out
    assert "\x1b" not in out
    assert "\x07" not in out


def test_oversize_log_is_bounded_error(tmp_path, monkeypatch, capsys):
    import pytest

    from tools import error_triage as triage_wrapper
    from tools.error_triage import parse_log

    monkeypatch.setattr(triage_wrapper._impl_module, "MAX_LOG_BYTES", 16)
    log = tmp_path / "big.log"
    log.write_text("[10:00:00][x.cpp:1]: invalid database object x\n",
                   encoding="utf-8")
    with pytest.raises(ValueError, match="too large"):
        parse_log(log)
    rc = main([str(log)])
    assert rc == 2
    assert "too large" in capsys.readouterr().err


def test_group_level_regression_gate_catches_zero_net_class(tmp_path):
    """Fixing one loc error while introducing a different loc error has net
    class delta 0 — default gate must still exit 1, --net-only exits 0."""
    before = tmp_path / "before.log"
    after = tmp_path / "after.log"
    before.write_text(
        "[10:00:00][x.cpp:1]: localisation key missing: mod.old.a\n",
        encoding="utf-8",
    )
    after.write_text(
        "[10:00:00][x.cpp:1]: localisation key missing: mod.new.a\n",
        encoding="utf-8",
    )
    assert main([str(after), "--against", str(before)]) == 1
    assert main([str(after), "--against", str(before), "--net-only"]) == 0
