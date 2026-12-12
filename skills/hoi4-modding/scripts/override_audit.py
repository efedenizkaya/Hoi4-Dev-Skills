"""Inventory the mod's full-file vanilla overrides.

A mod file with the same relative path as a vanilla file REPLACES it
entirely — the classic source of "my mod breaks after a patch" (the patch
changes the vanilla file, the stale mod copy wins). This tool lists every
exact shadow, so the maintainer can decide which ones must be refreshed or
made additive.

Usage:
    python tools/override_audit.py --mod <mod_dir> --game-dir <game_dir> [--json]

Exit codes: 0 = no exact overrides, 1 = overrides found, 2 = usage error.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

MAX_FILES_PER_SCAN = 50000
_CONTENT_SUFFIXES = (".txt", ".yml", ".yaml", ".gfx", ".gui")


def _files_under(root: Path) -> list[Path]:
    """Content files under `root`, skipping entries whose resolved path
    escapes the resolved root (symlinks/junctions out of the tree).
    The count cap applies to content files only."""
    root_r = Path(root).resolve()
    out: list[Path] = []
    for path in sorted(Path(root).glob("**/*")):
        if not path.is_file() or path.suffix not in _CONTENT_SUFFIXES:
            continue
        try:
            resolved = path.resolve()
        except (OSError, RuntimeError):
            continue
        if resolved != root_r and root_r not in resolved.parents:
            continue
        out.append(path)
        if len(out) > MAX_FILES_PER_SCAN:
            raise ValueError(
                f"too many files under {root} (> {MAX_FILES_PER_SCAN} cap)")
    return out


def _vanilla_files(game_dir: Path) -> set[str]:
    """Relative paths of vanilla content files (script + loc + interface)."""
    out: set[str] = set()
    for top in ("common", "events", "history", "interface", "localisation"):
        root = game_dir / top
        if not root.is_dir():
            continue
        for path in _files_under(root):
            out.add(path.relative_to(game_dir).as_posix())
    return out


def audit_overrides(mod_dir: Path, game_dir: Path) -> list[dict]:
    """Report every mod file that exactly shadows a vanilla file."""
    vanilla = _vanilla_files(game_dir)
    report: list[dict] = []
    for path in _files_under(mod_dir):
        rel = path.relative_to(mod_dir).as_posix()
        if rel in vanilla:
            report.append({"kind": "exact-replace", "file": rel})
    return report


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Inventory vanilla file overrides")
    parser.add_argument("--mod", type=Path, required=True)
    parser.add_argument("--game-dir", type=Path, required=True)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    for label, d in (("--mod", args.mod), ("--game-dir", args.game_dir)):
        if not d.is_dir():
            print(f"error: {label} {d} is not a directory", file=sys.stderr)
            return 2

    try:
        report = audit_overrides(args.mod, args.game_dir)
    except (OSError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    if args.json:
        print(json.dumps(report, indent=1))
    else:
        for r in report:
            print(f"[{r['kind']}] {r['file']}")
        print(
            f"\n{len(report)} exact vanilla override(s) — each one must be "
            "refreshed whenever the patch changes the vanilla file"
        )
    return 1 if report else 0


if __name__ == "__main__":
    raise SystemExit(main())
