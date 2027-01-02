"""Mod Doctor: one-shot health report combining the four audit tools.

Runs the validator, the identifier duplicate audit, the vanilla override
inventory and the localisation coverage report, writes a JSON report and
prints a verdict. The "Mod Doctor" concept from competitor review, built
entirely on this repo's tested tools.

Usage:
    python tools/doctor.py --mod <mod_dir> [--out report.json]
        [--game-dir <dir>] [--data <extracted_dir>] [--no-game]

Exit codes: 0 = healthy (no validator errors), 1 = findings, 2 = usage.
"""

from __future__ import annotations

import sys as _sys
from pathlib import Path as _Path

_sys.path.insert(0, str(_Path(__file__).resolve().parent))

import argparse
import json
import sys
from pathlib import Path

try:
    from .find import duplicates, index_mod
    from .loc_report import report as loc_report
    from .override_audit import audit_overrides
    from .validate import _sanitize_text, validate_mod
except ImportError:
    from find import duplicates, index_mod
    from loc_report import report as loc_report
    from override_audit import audit_overrides
    from validate import _sanitize_text, validate_mod


def _markdown(report: dict, mod_dir: Path) -> str:
    lines = ["# Mod Doctor report", "", f"mod: `{mod_dir}`",
             f"health score: {report['health_score']}/100", ""]
    bd = report["score_breakdown"]
    if any(bd.values()):
        lines.append("score breakdown (penalties): " +
                     ", ".join(f"{k} -{v}" for k, v in bd.items() if v) + "")
        lines.append("")
    v = report["validator"]
    lines.append(f"## Validator — {v['errors']} error(s), {v['warnings']} warning(s)")
    lines.append("")
    for f in v["findings"][:40]:
        loc = f"{f['file']}:{f['line']}" if f["line"] is not None else f["file"]
        lines.append(_sanitize_text(
            f"- `[{f['severity'].upper()}] {f['rule']}` {loc}: {f['message']}"))
    if v["warnings"] + v["errors"] > 40:
        lines.append(f"- … {v['errors'] + v['warnings'] - 40} more")
    if report["duplicate_ids"]:
        lines.append("")
        lines.append("## Duplicate identifiers")
        for d in report["duplicate_ids"]:
            lines.append(f"- [{d['kind']}] {d['id']}: {', '.join(d['definitions'])}")
    if report["vanilla_overrides"]:
        lines.append("")
        lines.append("## Vanilla overrides (refresh on patch)")
        for r in report["vanilla_overrides"]:
            lines.append(f"- {r['file']}")
    if report["loc_coverage"].get("languages"):
        lines.append("")
        lines.append("## Localisation coverage (vs english)")
        base = report["loc_coverage"]["english_keys"]
        for lang, data in sorted(report["loc_coverage"]["languages"].items()):
            lines.append(f"- {lang}: missing {data['missing_count']}/{base}")
    lines.append("")
    return "\n".join(lines)


def build_report(
    mod_dir: Path,
    game_dir: Path | None = None,
    data_dir: Path | None = None,
) -> dict:
    """Run every audit and assemble the report dict (used by main() and
    the MCP server)."""
    findings = validate_mod(mod_dir, data_dir=data_dir, game_dir=game_dir)
    errors = [f for f in findings if f.severity == "error"]
    warnings = [f for f in findings if f.severity == "warning"]

    index = index_mod(mod_dir)
    dup_ids = duplicates(index)
    overrides = audit_overrides(mod_dir, game_dir) if game_dir else []
    try:
        loc = loc_report(mod_dir)
    except OSError as exc:
        print(f"warning: localisation coverage skipped: {exc}", file=sys.stderr)
        loc = {"english_keys": 0, "languages": {}}

    report = {
        "validator": {
            "errors": len(errors),
            "warnings": len(warnings),
            "findings": [
                {"severity": f.severity, "rule": f.rule, "file": f.file,
                 "line": f.line, "message": f.message}
                for f in findings
            ],
        },
        "duplicate_ids": [
            {"kind": d["kind"], "id": d["id"], "definitions": d["definitions"]}
            for d in dup_ids
        ],
        "vanilla_overrides": overrides,
        "loc_coverage": loc,
    }

    # health score: 100 minus weighted penalties, floored at 0 — part of
    # the report itself so the MCP server keeps its "0-100 health score"
    # docstring promise, not just the CLI
    n_errors = report["validator"]["errors"]
    n_warnings = report["validator"]["warnings"]
    n_dups = len(report["duplicate_ids"])
    n_overrides = len(report["vanilla_overrides"])
    err_pen = min(n_errors * 8, 60)
    warn_pen = min(n_warnings * 2, 30)
    dup_pen = min(n_dups * 10, 40)
    ovr_pen = min(n_overrides * 4, 30)
    loc_pen = 0
    for lang, data in loc.get("languages", {}).items():
        if loc.get("english_keys"):
            ratio = data["missing_count"] / loc["english_keys"]
            loc_pen += 10 if ratio > 0.5 else (5 if ratio > 0.25 else 0)
    loc_pen = min(loc_pen, 20)
    score = max(0, 100 - err_pen - warn_pen - dup_pen - ovr_pen - loc_pen)
    report["health_score"] = score
    report["score_breakdown"] = {
        "errors": err_pen, "warnings": warn_pen, "duplicates": dup_pen,
        "overrides": ovr_pen, "loc": loc_pen,
    }
    return report


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Mod health report")
    parser.add_argument("--mod", type=Path, required=True)
    parser.add_argument("--out", type=Path, default=None,
                        help="write report (JSON, or Markdown when path ends in .md)")
    parser.add_argument("--game-dir", type=Path, default=None)
    parser.add_argument("--data", type=Path, default=None)
    parser.add_argument("--no-game", action="store_true")
    args = parser.parse_args(argv)

    if not args.mod.is_dir():
        print(f"error: {args.mod} is not a mod directory", file=sys.stderr)
        return 2
    if not args.no_game and args.game_dir is not None:
        if not args.game_dir.is_dir() or not (args.game_dir / "launcher-settings.json").is_file():
            print(f"error: --game-dir {args.game_dir} does not contain launcher-settings.json",
                  file=sys.stderr)
            return 2
    if args.data is not None:
        if not args.data.is_dir() or not (args.data / "effects.json").is_file():
            print(f"error: --data {args.data} does not contain effects.json",
                  file=sys.stderr)
            return 2
    if args.out is not None and not args.out.parent.is_dir():
        print(f"error: output directory does not exist: {args.out.parent}",
              file=sys.stderr)
        return 2
    game_dir = None if args.no_game else (args.game_dir or _auto_game())
    data_dir = args.data

    try:
        report = build_report(args.mod, game_dir=game_dir, data_dir=data_dir)
    except (OSError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    score = report["health_score"]

    n_errors = report["validator"]["errors"]
    n_warnings = report["validator"]["warnings"]
    n_dups = len(report["duplicate_ids"])
    n_overrides = len(report["vanilla_overrides"])
    loc = report["loc_coverage"]

    if args.out:
        if args.out.suffix == ".md":
            args.out.write_text(_markdown(report, args.mod), encoding="utf-8")
        else:
            args.out.write_text(json.dumps(report, indent=1, ensure_ascii=False),
                                encoding="utf-8")

    print(f"Mod Doctor — {args.mod}")
    print(f"  health score: {score}/100")
    print(f"  validator : {n_errors} error(s), {n_warnings} warning(s)")
    print(f"  duplicate ids: {n_dups}")
    if game_dir:
        print(f"  vanilla overrides: {n_overrides} file(s)")
    if loc.get("languages"):
        for lang, data in loc["languages"].items():
            print(f"  loc {lang:14s} missing {data['missing_count']}/{loc['english_keys']}")
    if args.out:
        print(f"  report: {args.out}")

    verdict = ("no blocking errors" if n_errors == 0 and n_dups == 0
               else "findings need attention")
    print(f"  verdict: {verdict}")
    return 0 if n_errors == 0 and n_dups == 0 else 1


def _auto_game() -> Path | None:
    try:
        from .extract import find_game_dir
    except ImportError:
        from extract import find_game_dir
    return find_game_dir()


if __name__ == "__main__":
    raise SystemExit(main())
