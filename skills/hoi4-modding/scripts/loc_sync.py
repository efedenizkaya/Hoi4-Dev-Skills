"""Generate translation stubs for localisation keys missing in a language.

For every key defined in `localisation/english/` but missing from a target
language folder, writes the key with the ENGLISH text into ONE generated
file per language: `zz_sync_l_<lang>.yml` (additive — the zz_ prefix sorts
last; see mod-structure load order). Existing translations anywhere in the
language folder are respected and never overwritten. The user then edits
the stubs in place.

This is the only loc tool that WRITES, and it writes only the single
generated file — user files are never modified.

Usage:
    python tools/loc_sync.py --mod <mod_dir> --lang german[,french,...]
                             [--dry-run]

Exit codes: 0 = ok, 2 = usage error.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

_LOC_KEY_TEXT_RE = re.compile(r"^\s*([A-Za-z][\w.\-]*):\d*\s*\"(.*)\"\s*$", re.M)
_LOC_KEY_RE = re.compile(r"^\s*([A-Za-z][\w.\-]*):\d*\s*\"", re.M)

MAX_FILE_BYTES = 64 * 1024 * 1024


def _contained(path: Path, root_r: Path) -> bool:
    try:
        resolved = path.resolve()
    except (OSError, RuntimeError):
        return False
    return resolved == root_r or root_r in resolved.parents


def _read_folder(folder: Path) -> tuple[dict[str, str], set[str]]:
    """english folder: key -> english text. Other folders: key -> None."""
    texts: dict[str, str] = {}
    keys: set[str] = set()
    if not folder.is_dir():
        return texts, keys
    folder_r = folder.resolve()
    for path in sorted(folder.glob("**/*.yml")):
        # never read through a link escaping the folder being synced
        if not _contained(path, folder_r):
            continue
        if path.stat().st_size > MAX_FILE_BYTES:
            raise ValueError(
                f"file too large (>{MAX_FILE_BYTES} bytes cap): {path}")
        raw = path.read_bytes()
        if not raw.startswith(b"\xef\xbb\xbf"):
            # BOM-less files are dead to the game: their keys do not count
            # as translated
            continue
        text = raw.decode("utf-8-sig", errors="replace")
        for m in _LOC_KEY_TEXT_RE.finditer(text):
            keys.add(m.group(1))
            texts.setdefault(m.group(1), m.group(2))
    return texts, keys


def sync_language(mod_dir: Path, lang: str) -> dict:
    loc = mod_dir / "localisation"
    en_texts, en_keys = _read_folder(loc / "english")
    _, have = _read_folder(loc / lang)
    missing = sorted(en_keys - have)

    target = loc / lang / f"zz_sync_l_{lang}.yml"
    # writes must stay inside the localisation tree: refuse a symlinked
    # language dir or stub that resolves outside it
    loc_r = loc.resolve()
    if not _contained(loc / lang, loc_r) or not _contained(target, loc_r):
        raise ValueError(
            f"localisation/{lang} (or its zz_sync stub) resolves outside "
            "the localisation tree — refusing to follow the link")
    existing_stub_text = target.read_text(encoding="utf-8-sig",
                                          errors="replace") if target.is_file() else ""
    existing_stub_keys = set(_LOC_KEY_RE.findall(existing_stub_text))

    to_add = [k for k in missing if k not in existing_stub_keys]
    return {
        "lang": lang,
        "english_keys": len(en_keys),
        "missing": missing,
        "to_add": to_add,
        "target": target,
        "en_texts": en_texts,
        "existing_stub_text": existing_stub_text,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Generate translation stubs")
    parser.add_argument("--mod", type=Path, required=True)
    parser.add_argument("--lang", required=True,
                        help="comma-separated language folders to sync")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args(argv)

    loc = args.mod / "localisation"
    if not (loc / "english").is_dir():
        print("error: no localisation/english baseline", file=sys.stderr)
        return 2
    loc_r = loc.resolve()
    if not _contained(loc / "english", loc_r):
        print("error: localisation/english resolves outside the "
              "localisation tree — refusing to follow the link",
              file=sys.stderr)
        return 2

    langs = [lang.strip() for lang in args.lang.split(",") if lang.strip()]
    if not langs:
        print("error: --lang must specify at least one language", file=sys.stderr)
        return 2
    for lang in langs:
        # a language is a folder NAME, never a path — validating here keeps
        # every write inside the mod's localisation tree
        if not re.fullmatch(r"[a-z_]+", lang):
            print(f"error: --lang entries must be lowercase language folder "
                  f"names (a-z, _), got '{lang}'", file=sys.stderr)
            return 2
    total_added = 0
    for lang in langs:
        if not (loc / lang).is_dir():
            print(f"error: language folder localisation/{lang} does not exist",
                  file=sys.stderr)
            return 2
        if not _contained(loc / lang, loc_r):
            print(f"error: localisation/{lang} resolves outside the "
                  "localisation tree — refusing to follow the link",
                  file=sys.stderr)
            return 2
        try:
            plan = sync_language(args.mod, lang)
        except (OSError, ValueError) as exc:
            print(f"error: {exc}", file=sys.stderr)
            return 2
        to_add = plan["to_add"]
        print(f"{lang}: {len(plan['missing'])} missing, {len(to_add)} to add "
              f"-> {plan['target'].name}")
        if args.dry_run or not to_add:
            continue
        header = f"l_{lang}:\n"
        body = "".join(
            f' {k}:0 "{plan["en_texts"].get(k, "")}"\n' for k in to_add
        )
        MARKER = "# Generated by hoi4-dev-skills loc_sync.py\n"
        if plan["existing_stub_text"]:
            if MARKER not in plan["existing_stub_text"]:
                print(f"  skip: {plan['target'].name} exists but was not "
                      "generated by loc_sync — choose a different name")
                continue
            target = plan["target"]
            target.write_bytes(
                plan["target"].read_bytes().rstrip() + b"\n"
                + body.encode("utf-8"))
        else:
            plan["target"].write_bytes(
                b"\xef\xbb\xbf" + MARKER.encode("utf-8") + header.encode("utf-8")
                + body.encode("utf-8"))
        total_added += len(to_add)

    print(f"\n{total_added} stub(s) written — translate them in place; "
          "re-running never overwrites your translations")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
