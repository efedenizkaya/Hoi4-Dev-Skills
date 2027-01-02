import shutil
from pathlib import Path

from tools.validate import Finding, validate_mod

FIXTURES = Path(__file__).parent / "fixtures"
MINI_MOD = FIXTURES / "mini_mod"
FAKE_GAME = FIXTURES / "fake_game"


def _copy_mini(tmp_path: Path) -> Path:
    """mini_mod copy: tests that add files must not mutate the shared
    fixture in place (pytest-xdist race)."""
    dst = tmp_path / "mini_copy"
    shutil.copytree(MINI_MOD, dst)
    return dst


def _find(findings: list[Finding], rule: str) -> list[Finding]:
    return [f for f in findings if f.rule == rule]


def test_braces_in_comments_and_strings():
    """Braces in comments and quoted strings must not count as unbalanced."""
    findings = validate_mod(MINI_MOD)
    ideas = MINI_MOD / "common" / "ideas" / "quotes_in_strings.txt"
    hits = [f for f in findings if str(ideas.name) in f.file]
    assert hits == []


def test_unbalanced_braces_detected():
    findings = validate_mod(MINI_MOD)
    hits = _find(findings, "unbalanced-braces")
    assert len(hits) == 1
    assert hits[0].severity == "error"
    assert "broken_braces.txt" in hits[0].file


def test_duplicate_event_id_across_files():
    findings = validate_mod(MINI_MOD)
    hits = _find(findings, "duplicate-event-id")
    assert len(hits) == 1
    assert hits[0].message.startswith("ger_test.2")
    assert hits[0].severity == "error"


def test_missing_loc_key():
    findings = validate_mod(MINI_MOD)
    hits = _find(findings, "missing-loc-key")
    assert all("ger_test.2" not in f.message for f in hits)  # keys exist
    assert hits == []  # fixture events all have keys present


def test_missing_loc_key_detected(tmp_path):
    """A loc ref pointing nowhere is reported."""
    (tmp_path / "events").mkdir()
    (tmp_path / "events" / "ev.txt").write_text(
        'country_event = {\n\tid = mymod.1\n\ttitle = mymod.1.t\n\tdesc = mymod.1.d\n\n\toption = {\n\t\tname = mymod.1.a\n\t}\n}\n',
        encoding="utf-8",
    )
    (tmp_path / "localisation").mkdir()
    findings = validate_mod(tmp_path)
    hits = _find(findings, "missing-loc-key")
    assert {f.message.split(":")[0] for f in hits} == {
        "mymod.1.t",
        "mymod.1.d",
        "mymod.1.a",
    }
    assert all(f.severity == "error" for f in hits)


def test_loc_encoding_warning():
    findings = validate_mod(MINI_MOD)
    hits = _find(findings, "loc-file-encoding")
    assert len(hits) == 1
    assert "bad_l_english.yml" in hits[0].file
    assert hits[0].severity == "warning"


def test_clean_mod_no_findings():
    """The fixture yields exactly its three intentional findings, no more."""
    findings = validate_mod(MINI_MOD)
    assert sorted(f.rule for f in findings) == [
        "duplicate-event-id",
        "loc-file-encoding",
        "unbalanced-braces",
    ]


def test_vanilla_loc_suppressed_with_game_dir(tmp_path):
    """Loc keys defined by the base game must not be flagged when the game
    dir is known (mods commonly copy vanilla events)."""
    mod = _copy_mini(tmp_path)
    (mod / "events" / "zz_vanilla_copy.txt").write_text(
        "country_event = {\n"
        "\tid = ger_test.4\n"
        "\ttitle = vanilla.3.t\n"
        "\tdesc = vanilla.3.d\n"
        "\toption = { name = vanilla.3.a }\n"
        "}\n",
        encoding="utf-8",
    )
    without = validate_mod(mod)
    assert any("vanilla.3.t" in f.message for f in without)
    with_game = validate_mod(mod, game_dir=FAKE_GAME)
    assert not any("vanilla.3" in f.message for f in with_game)


def test_vanilla_event_override_is_warning(tmp_path):
    """Redefining an existing vanilla event ID once is an intentional
    override — warning, not error. Defining it twice in the mod stays an
    error."""
    mod = _copy_mini(tmp_path)
    (mod / "events" / "zz_override.txt").write_text(
        "country_event = {\n"
        "\tid = ger_test.3\n"
        "\ttitle = vanilla.3.t\n"
        "\tdesc = vanilla.3.d\n"
        "\toption = { name = vanilla.3.a }\n"
        "}\n",
        encoding="utf-8",
    )
    findings = validate_mod(mod, game_dir=FAKE_GAME)
    hits = _find(findings, "vanilla-event-override")
    assert len(hits) == 1
    assert hits[0].severity == "warning"
    assert "ger_test.3" in hits[0].message
    # twice in the mod remains a hard error
    assert any(
        f.rule == "duplicate-event-id" and "ger_test.2" in f.message
        for f in findings
    )


def test_fail_on_default_ignores_warnings(capsys, tmp_path):
    """A warnings-only mod exits 0 by default (warnings don't fail CI)."""
    from tools.validate import main as cli_main

    mod = tmp_path / "warn_only"
    (mod / "localisation" / "english").mkdir(parents=True)
    (mod / "localisation" / "english" / "bad.yml").write_bytes(
        b'l_english:\n key:0 "x"\n')  # no BOM -> warning
    rc = cli_main([str(mod), "--no-game"])
    assert rc == 0


def test_fail_on_warning_fails_on_warnings(capsys, tmp_path):
    """--fail-on warning turns the same warnings-only mod into exit 1."""
    from tools.validate import main as cli_main

    mod = tmp_path / "warn_only"
    (mod / "localisation" / "english").mkdir(parents=True)
    (mod / "localisation" / "english" / "bad.yml").write_bytes(
        b'l_english:\n key:0 "x"\n')
    rc = cli_main([str(mod), "--no-game", "--fail-on", "warning"])
    assert rc == 1


def test_fail_on_none_always_exits_zero(capsys):
    from tools.validate import main as cli_main

    rc = cli_main([str(MINI_MOD), "--no-game", "--fail-on", "none"])
    assert rc == 0  # mini_mod has real errors; none-mode still exits 0


def test_paired_strings_produce_no_quote_finding(tmp_path):
    """Strings closed on later lines must not count as unbalanced quotes —
    masking has to blank BOTH quote chars of a string."""
    (tmp_path / "events").mkdir()
    (tmp_path / "events" / "strings.txt").write_text(
        'a = "first string"\n'
        'b = "second string"\n'
        'c = "string with # hash"\n',
        encoding="utf-8",
    )
    findings = validate_mod(tmp_path)
    assert not _find(findings, "unbalanced-quotes")


def test_escaped_quote_inside_string_is_literal(tmp_path):
    """`\"` inside a string must not close it (vanilla uses `\"...\"` inside
    quoted division strings). The brace inside the escaped region is string
    content — masking must say so, not just even-out the quote count."""
    (tmp_path / "events").mkdir()
    (tmp_path / "events" / "esc.txt").write_text(
        'create_unit = {\n'
        '\tdivision = "division_template = \\"Fi{rst\\" start_equipment_factor = 1.0"\n'
        '}\n',
        encoding="utf-8",
    )
    findings = validate_mod(tmp_path)
    assert _find(findings, "unbalanced-quotes") == []
    assert _find(findings, "unbalanced-braces") == []


def test_genuinely_odd_quotes_detected(tmp_path):
    (tmp_path / "events").mkdir()
    (tmp_path / "events" / "odd.txt").write_text(
        'a = "unclosed string\nb = 2\n',
        encoding="utf-8",
    )
    findings = validate_mod(tmp_path)
    hits = _find(findings, "unbalanced-quotes")
    assert len(hits) == 1
    assert hits[0].severity == "error"


def test_firing_effect_inside_option_is_not_a_definition(tmp_path):
    """`country_event = { id = x.y days = 2 }` inside an option fires an
    event; it must not register a definition (and must not collide with a
    real definition of the same id)."""
    (tmp_path / "events").mkdir()
    (tmp_path / "events" / "ev.txt").write_text(
        "country_event = {\n"
        "\tid = mymod.2\n"
        "\ttitle = mymod.2.t\n"
        "\toption = {\n"
        "\t\tname = mymod.2.a\n"
        "\t\tcountry_event = { id = mymod.2 days = 3 }\n"
        "\t}\n"
        "}\n",
        encoding="utf-8",
    )
    findings = validate_mod(tmp_path)
    assert _find(findings, "duplicate-event-id") == []


def test_nonexistent_mod_path_exits_2(capsys, tmp_path):
    """A mistyped mod path must never read as a clean bill of health."""
    from tools.validate import main

    rc = main([str(tmp_path / "does_not_exist")])
    captured = capsys.readouterr()
    assert rc == 2
    assert "not a mod directory" in captured.err


def test_event_id_after_nested_block_is_found(tmp_path):
    """`id =` may legally follow a nested block (e.g. immediate). The
    duplicate check must find it (regression: the old [^{}]*? regex could
    not cross braces)."""
    (tmp_path / "events").mkdir()
    (tmp_path / "events" / "a.txt").write_text(
        "country_event = {\n"
        "\timmediate = { set_country_flag = x }\n"
        "\tid = mymod.7\n"
        "}\n",
        encoding="utf-8",
    )
    (tmp_path / "events" / "b.txt").write_text(
        "country_event = {\n\tid = mymod.7\n}\n",
        encoding="utf-8",
    )
    findings = validate_mod(tmp_path)
    hits = _find(findings, "duplicate-event-id")
    assert len(hits) == 1
    assert "mymod.7" in hits[0].message


def test_nested_events_subdirectories_scanned(tmp_path):
    (tmp_path / "events" / "sub").mkdir(parents=True)
    (tmp_path / "events" / "sub" / "deep.txt").write_text(
        "country_event = {\n\tid = deep.1\n\toption = {\n\t\tname = deep.1.a\n\t}\n}\n",
        encoding="utf-8",
    )
    findings = validate_mod(tmp_path)
    hits = [f for f in findings if f.rule == "missing-loc-key"]
    assert len(hits) == 1
    assert "deep.1.a" in hits[0].message


def test_bad_data_dir_exits_2(capsys, tmp_path):
    """A mistyped --data path must not silently disable the name check."""
    from tools.validate import main

    rc = main([str(MINI_MOD), "--data", str(tmp_path / "nope")])
    captured = capsys.readouterr()
    assert rc == 2
    assert "--data" in captured.err


def test_bad_game_dir_warns_on_stderr(capsys, tmp_path):
    """An explicit --game-dir that is not an install must be called out."""
    from tools.validate import main

    rc = main([str(MINI_MOD), "--game-dir", str(tmp_path / "not_install")])
    captured = capsys.readouterr()
    assert rc == 1  # mini_mod still has real errors
    assert "--game-dir" in captured.err


def test_event_file_without_add_namespace_warns(tmp_path):
    """All 128 vanilla event files declare add_namespace; a mod file that
    does not is warned about (short form `add_namespace = NAME` counts)."""
    (tmp_path / "events").mkdir()
    (tmp_path / "events" / "declared.txt").write_text(
        'add_namespace = mymod\ncountry_event = {\n\tid = mymod.1\n}\n',
        encoding="utf-8",
    )
    (tmp_path / "events" / "undeclared.txt").write_text(
        'country_event = {\n\tid = other.1\n}\n',
        encoding="utf-8",
    )
    findings = validate_mod(tmp_path)
    hits = _find(findings, "missing-add-namespace")
    assert len(hits) == 1
    assert "undeclared.txt" in hits[0].file
    assert hits[0].severity == "warning"


def test_validate_json_output(capsys, tmp_path):
    """--json prints a machine-readable finding list, same exit code."""
    from tools.validate import main

    rc = main(["--json", str(MINI_MOD)])
    import json

    out = capsys.readouterr().out
    findings = json.loads(out)
    assert isinstance(findings, list)
    assert {"rule", "severity", "file", "message"} <= set(findings[0])
    assert rc == 1  # mini_mod has real errors


def test_exit_code_error(capsys):
    from tools.validate import main

    rc = main([str(MINI_MOD)])
    captured = capsys.readouterr()
    assert rc == 1
    assert "unbalanced-braces" in captured.out


def test_oversize_file_is_bounded_error(tmp_path, monkeypatch, capsys):
    """A file past the per-file cap fails with a bounded ValueError /
    CLI exit 2, not an unbounded whole-file read."""
    import pytest

    from tools import validate as validate_wrapper
    from tools.validate import main, validate_mod

    monkeypatch.setattr(
        validate_wrapper._impl_module, "MAX_FILE_BYTES", 1024)
    (tmp_path / "events").mkdir()
    (tmp_path / "events" / "big.txt").write_text("x" * 5000, encoding="utf-8")
    with pytest.raises(ValueError, match="too large"):
        validate_mod(tmp_path)
    rc = main([str(tmp_path), "--no-game"])
    assert rc == 2
    assert "too large" in capsys.readouterr().err


def test_symlinked_file_escaping_mod_is_skipped(tmp_path):
    """Symlinks resolving outside the mod root are never read."""
    import os

    import pytest

    outside = tmp_path.parent / f"outside_{tmp_path.name}.txt"
    outside.write_text("country_event = {\n", encoding="utf-8")  # unbalanced
    try:
        (tmp_path / "events").mkdir()
        try:
            os.symlink(outside, tmp_path / "events" / "evil.txt")
        except OSError:
            pytest.skip("symlink creation not permitted")
        findings = validate_mod(tmp_path)
        assert not [f for f in findings if f.file.endswith("evil.txt")]
    finally:
        outside.unlink(missing_ok=True)


def test_text_output_sanitizes_control_characters(tmp_path, capsys):
    """Control bytes in mod strings cannot forge lines or drive
    terminal escapes in default text mode."""
    from tools.validate import main

    (tmp_path / "descriptor.mod").write_text(
        'replace_path="esc\x1b[31mFORGED\nsecond line"\n', encoding="utf-8")
    rc = main([str(tmp_path), "--no-game"])
    out = capsys.readouterr().out
    assert rc == 0  # warning only
    assert "replace-path-used" in out
    assert "FORGED" in out
    assert "\x1b" not in out
    assert out.count("replace-path-used") == 1


def test_brace_match_agrees_with_extract_block():
    """The shared one-pass brace index must match the per-block scanner,
    including unclosed blocks (match falls back to EOF)."""
    from tools.validate import _brace_match, _extract_block

    text = "a = { b = { c = 1 } d = { e = 2 } } f = { unclosed"
    match = _brace_match(text)
    for open_brace, close in match.items():
        assert text[open_brace] == "{" and text[close] == "}"
        assert _extract_block(text, open_brace) == close
        assert _extract_block(text, open_brace, match) == close
    unclosed = text.rindex("{")
    assert unclosed not in match
    assert _extract_block(text, unclosed, match) == len(text)


def test_unused_event_loc_ignores_comments_and_uses_token_boundaries(tmp_path):
    (tmp_path / "events").mkdir()
    (tmp_path / "events" / "ev.txt").write_text(
        "add_namespace = ns\n"
        "# ns.1\n"
        "country_event = {\n"
        "\tid = ns.10\n"
        "\ttitle = ns.1.t\n"
        "}\n",
        encoding="utf-8",
    )
    loc = tmp_path / "localisation" / "english"
    loc.mkdir(parents=True)
    (loc / "ns_l_english.yml").write_bytes(
        b"\xef\xbb\xbf"
        + b'l_english:\n'
        + b' ns.1:0 "Unused bare key"\n'
        + b' ns.1.t:0 "Used title"\n'
        + b' ns.10:0 "Used id"\n'
    )
    findings = validate_mod(tmp_path)
    unused = [f.message.split(":")[0] for f in _find(findings, "unused-loc-key")]
    assert unused == ["ns.1"]


def test_descriptor_commented_replace_path_ignored(tmp_path):
    (tmp_path / "descriptor.mod").write_text(
        '# replace_path="events"\n'
        'name="foo replace_path=\\"bar\\""\n'
        'replace_path="history/states"\n',
        encoding="utf-8",
    )
    findings = validate_mod(tmp_path)
    hits = _find(findings, "replace-path-used")
    assert len(hits) == 1
    assert "history/states" in hits[0].message
    assert hits[0].line == 3


def test_decision_outside_category_warns_conservatively(tmp_path):
    dec = tmp_path / "common" / "decisions"
    cat = dec / "categories"
    cat.mkdir(parents=True)
    (cat / "cats.txt").write_text(
        "my_cat = {\n\ticon = generic_political_actions\n\tvisible = { always = yes }\n}\n",
        encoding="utf-8",
    )
    (dec / "valid.txt").write_text(
        "my_cat = {\n"
        "\tmy_decision = {\n"
        "\t\ticon = generic_industry\n"
        "\t\tvisible = { always = yes }\n"
        "\t\tcost = 25\n"
        "\t}\n"
        "}\n",
        encoding="utf-8",
    )
    (dec / "stray.txt").write_text(
        "stray_decision = {\n"
        "\ticon = generic_industry\n"
        "\tvisible = { always = yes }\n"
        "}\n",
        encoding="utf-8",
    )
    findings = validate_mod(tmp_path)
    hits = _find(findings, "decision-outside-category")
    assert len(hits) == 1
    assert hits[0].severity == "warning"
    assert "stray.txt" in hits[0].file
    assert "stray_decision" in hits[0].message
