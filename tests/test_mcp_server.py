"""MCP server tool functions (read-only wrappers over the CLIs).

The server module is imported via importlib from mcp-server/; tests call
the underlying tool functions directly — no MCP transport involved."""

import importlib.util
import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
SERVER = ROOT / "mcp-server" / "hoi4_mcp.py"

pytest.importorskip(
    "mcp.server.mcpserver",
    reason="optional mcp dependency not installed (or too old — the "
           "server requires mcp>=2; mcp 1.x has no mcp.server.mcpserver)")


def _load():
    spec = importlib.util.spec_from_file_location("_hoi4_mcp_test", SERVER)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = mod
    spec.loader.exec_module(mod)
    return mod


@pytest.fixture()
def srv():
    return _load()


MINI = Path(__file__).parent / "fixtures" / "mini_mod"
FAKE_GAME = Path(__file__).parent / "fixtures" / "fake_game"


def test_validate_tool_returns_findings(srv):
    data = json.loads(srv.validate_mod(str(MINI)))
    rules = {f["rule"] for f in data}
    assert "duplicate-event-id" in rules
    assert {"severity", "rule", "file", "message"} <= set(data[0])


def test_find_identifier_tool(srv):
    data = json.loads(srv.find_identifier("ger_test", str(MINI)))
    assert any(m["id"] == "ger_test.1" for m in data)


def test_doctor_tool_returns_report(srv):
    data = json.loads(srv.doctor(str(MINI)))
    assert "health_score" in data
    assert data["validator"]["errors"] >= 1


def test_doctor_tool_forwards_game_and_data_dirs(srv, monkeypatch, tmp_path):
    captured = {}

    def fake_build_report(mod_dir, game_dir=None, data_dir=None):
        captured["mod_dir"] = mod_dir
        captured["game_dir"] = game_dir
        captured["data_dir"] = data_dir
        return {"health_score": 100}

    monkeypatch.setattr(srv.doctor_impl, "build_report", fake_build_report)
    data = json.loads(srv.doctor(str(MINI), data_dir=str(tmp_path), game_dir=str(FAKE_GAME)))
    assert data == {"health_score": 100}
    assert captured["mod_dir"] == MINI
    assert captured["data_dir"] == tmp_path
    assert captured["game_dir"] == FAKE_GAME


def test_loc_coverage_tool(srv, tmp_path):
    loc = tmp_path / "localisation"
    (loc / "english").mkdir(parents=True)
    (loc / "english" / "a_l_english.yml").write_bytes(
        b"\xef\xbb\xbf" + b'l_english:\n only.key:0 "x"\n')
    (loc / "german").mkdir()
    (loc / "german" / "a_l_german.yml").write_bytes(
        b"\xef\xbb\xbf" + b'l_german:\n other.key:0 "y"\n')
    data = json.loads(srv.loc_coverage(str(tmp_path)))
    assert data["languages"]["german"]["missing_count"] == 1


def test_triage_tool_no_baseline(srv):
    log = Path(__file__).parent / "fixtures" / "error_before.log"
    data = json.loads(srv.triage_error_log(str(log)))
    assert data.get("invalid-database-object") == 3


def test_stale_verified_reads_skill(srv):
    import re as _re
    skill = (ROOT / "skills" / "hoi4-modding" / "SKILL.md").read_text(
        encoding="utf-8")
    stamp = _re.search(r'game-version-verified:\s*"?([\w.]+)"?', skill).group(1)
    assert srv._stale_verified() == stamp
    assert srv._stale_verified() == srv.stale_check_impl._verified_version()


def test_staleness_check_uses_stale_check_module(srv, monkeypatch, tmp_path):
    (tmp_path / "launcher-settings.json").write_text(
        json.dumps({"rawVersion": "9.9.9.9"}), encoding="utf-8")
    monkeypatch.setattr(srv, "find_game_dir", lambda: tmp_path)
    monkeypatch.setattr(srv.stale_check_impl, "_verified_version", lambda: "9.9.9.9")
    data = json.loads(srv.staleness_check())
    assert data == {"installed": "9.9.9.9", "skill_verified": "9.9.9.9", "stale": False}


def test_to_json_caps_oversize_results(srv):
    huge = srv._to_json(["x" * 1000] * 6000)
    assert len(huge) < 10000
    data = json.loads(huge)
    assert data["truncated"] is True
    assert "too large" in data["error"]


def test_validate_tool_returns_bounded_error_on_oversize(srv, tmp_path,
                                                         monkeypatch):
    monkeypatch.setattr(srv.validate_impl, "MAX_FILE_BYTES", 1024)
    (tmp_path / "events").mkdir()
    (tmp_path / "events" / "big.txt").write_text("x" * 5000, encoding="utf-8")
    data = json.loads(srv.validate_mod(str(tmp_path)))
    assert isinstance(data, dict)
    assert "too large" in data["error"]


def test_server_registers_tools(srv):
    import asyncio

    tools = asyncio.run(srv.mcp.list_tools())
    names = {t.name for t in tools}
    assert {"validate_mod", "doctor", "find_identifier", "event_chain_map",
            "loc_coverage", "vanilla_overrides", "triage_error_log",
            "staleness_check"} <= names


def test_missing_game_or_data_dir_returns_error(srv, tmp_path):
    missing = str(tmp_path / "does_not_exist")
    for raw in (
        srv.validate_mod(str(MINI), data_dir=missing),
        srv.validate_mod(str(MINI), game_dir=missing),
        srv.doctor(str(MINI), data_dir=missing),
        srv.doctor(str(MINI), game_dir=missing),
        srv.find_identifier("ger_test", str(MINI), game_dir=missing),
    ):
        data = json.loads(raw)
        assert isinstance(data, dict)
        assert "not found" in data["error"]
