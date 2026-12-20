"""Structural lint for every skill in the bundle: spec compliance, link
integrity, claims-register coverage, kit completeness.

Walks every ``skills/*`` directory so a new bundle skill (review,
release, ...) is linted without touching this file. Domain-specific
checks (asset kits, reference counts) apply only where the material
exists."""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS_DIR = ROOT / "skills"
SKILL_DIRS = sorted((d for d in SKILLS_DIR.iterdir() if d.is_dir()), key=lambda d: d.name)
DOCS = ROOT / "docs"


def _frontmatter(text: str) -> dict:
    """Parse the YAML frontmatter subset these skills use: top-level
    scalars (including ``>`` folded blocks) plus the nested ``metadata:``
    mapping. Continuation lines of a folded scalar are joined, so the
    description length check measures the real string."""
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    assert m, "SKILL.md must open with YAML frontmatter"
    meta: dict = {}
    current = None
    for line in m.group(1).splitlines():
        if line.startswith("  ") and current == "metadata":
            key, _, value = line.strip().partition(":")
            meta["metadata"][key.strip()] = value.strip().strip('"')
            continue
        if line and not line[0].isspace() and ":" in line:
            key, _, value = line.partition(":")
            current = key.strip()
            value = value.strip()
            if current == "metadata":
                meta["metadata"] = {}
            else:
                meta[current] = "" if value in (">", "|") else value
            continue
        if current and current != "metadata" and line.strip():
            meta[current] = (meta[current] + " " + line.strip()).strip()
    return meta


def _skill_md(skill_dir: Path) -> Path:
    return skill_dir / "SKILL.md"


def _version_tuple(version: str) -> tuple[int, ...]:
    return tuple(int(x) for x in version.split("."))


def _register_ids() -> set[str]:
    register = (DOCS / "claims-register.md").read_text(encoding="utf-8")
    return set(re.findall(r"^\|\s*([\w-]+)\s*\|", register, re.M))


def test_bundle_has_skills():
    assert SKILL_DIRS, "skills/ must contain at least one skill directory"
    for skill_dir in SKILL_DIRS:
        assert _skill_md(skill_dir).is_file(), skill_dir.name


def test_readme_claims_count_matches_register():
    """The README's claim count must equal the register's row count —
    derived, so the number cannot drift."""
    register = (DOCS / "claims-register.md").read_text(encoding="utf-8")
    count = len(re.findall(r"^\| [a-z]", register, re.M))
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    assert f"{count} claims" in readme, f"README should say '{count} claims'"


def test_every_reference_is_routed():
    """Each references/*.md of every skill must appear in that skill's
    SKILL.md routing table."""
    for skill_dir in SKILL_DIRS:
        routing = _skill_md(skill_dir).read_text(encoding="utf-8")
        refs_dir = skill_dir / "references"
        if not refs_dir.is_dir():
            continue
        for ref in refs_dir.glob("*.md"):
            assert f"references/{ref.name}" in routing, f"{skill_dir.name}: {ref.name}"


def test_frontmatter_spec_compliant():
    """Every skill: name matches its directory, description present and
    in spec (1..1024 chars once unfolded), plus the bundle conventions
    (MIT license, compatibility note, verified-version stamp)."""
    for skill_dir in SKILL_DIRS:
        text = _skill_md(skill_dir).read_text(encoding="utf-8")
        meta = _frontmatter(text)
        assert meta.get("name") == skill_dir.name, skill_dir.name
        assert 0 < len(meta.get("description", "")) <= 1024, skill_dir.name
        assert meta.get("license") == "MIT", skill_dir.name
        assert meta.get("compatibility"), f"{skill_dir.name}: compatibility missing"
        assert meta.get("metadata", {}).get("game-version-verified"), (
            f"{skill_dir.name}: game-version-verified stamp missing")


def test_no_skill_claims_newer_than_domain_skill():
    """No bundle skill may claim a game version newer than hoi4-modding
    (the domain skill carrying stale_check's stamp until re-verified)."""
    stamps = {}
    for skill_dir in SKILL_DIRS:
        meta = _frontmatter(_skill_md(skill_dir).read_text(encoding="utf-8"))
        stamps[skill_dir.name] = meta["metadata"]["game-version-verified"]
    domain = _version_tuple(stamps["hoi4-modding"])
    for name, stamp in stamps.items():
        assert _version_tuple(stamp) <= domain, f"{name} claims {stamp} > hoi4-modding {stamps['hoi4-modding']}"


def test_skill_files_under_250_lines():
    """Bundle entries stay short routers: every SKILL.md (total) and
    every reference stays under its limit."""
    for skill_dir in SKILL_DIRS:
        text = _skill_md(skill_dir).read_text(encoding="utf-8")
        assert text.count("\n") < 250, f"{skill_dir.name}/SKILL.md"
        refs_dir = skill_dir / "references"
        if refs_dir.is_dir():
            for ref in refs_dir.glob("*.md"):
                assert ref.read_text(encoding="utf-8").count("\n") < 400, ref.name


def test_domain_references_exist():
    """The domain skill keeps its deep reference set (other skills are
    thin process routers and are not held to the domain count)."""
    refs = sorted((SKILLS_DIR / "hoi4-modding" / "references").glob("*.md"))
    assert len(refs) >= 4


def test_relative_links_resolve():
    """Every relative markdown link in every skill file resolves
    against the file containing it (repo layout == installed sibling
    layout for cross-skill links)."""
    for skill_dir in SKILL_DIRS:
        md_files = [_skill_md(skill_dir)]
        refs_dir = skill_dir / "references"
        if refs_dir.is_dir():
            md_files += sorted(refs_dir.glob("*.md"))
        for md in md_files:
            text = md.read_text(encoding="utf-8")
            for target in re.findall(r"\]\(([^)\s]+)\)", text):
                if target.startswith(("http://", "https://", "mailto:", "#")):
                    continue
                path_part = target.split("#")[0]
                if not path_part:
                    continue
                assert (md.parent / path_part).exists(), f"{skill_dir.name}/{md.name}: broken link {target}"


# Pre-existing links from inside a skill to repo-root files (docs/,
# CHANGELOG.md): they resolve in a repository checkout but not in an
# installed skill dir. Grandfathered here until they are unlinked —
# remove an entry in the same change that fixes its link.
_REPO_ROOT_LINK_DEBT = {
    "hoi4-modding/references/common-directory-index.md:../../../docs/coverage.md",
    "hoi4-planning/SKILL.md:../../docs/CONTRIBUTING.md",
    "hoi4-release/SKILL.md:../../CHANGELOG.md",
}


def _levels_outside_skill_root(skill_dir: Path, resolved: Path) -> int:
    """Directory levels ``resolved`` sits above ``skill_dir`` (0 = inside
    the skill, 1 = alongside it, where sibling skills live)."""
    skill_parts = skill_dir.resolve().parts
    resolved_parts = resolved.resolve().parts
    common = 0
    for skill_part, resolved_part in zip(skill_parts, resolved_parts):
        if skill_part != resolved_part:
            break
        common += 1
    return len(skill_parts) - common


def test_links_within_one_level_of_skill_root():
    """Every relative link in SKILL.md / references/*.md resolves from
    the file's own directory and stays within one directory level above
    its skill root: inside the skill, or in a sibling skill dir. The
    installers copy every skills/* dir side by side, so sibling links
    (``../hoi4-modding/...`` from SKILL.md, ``../../hoi4-modding/...``
    from references/) are allowed and must resolve; deeper escapes
    only resolve in a repo checkout, not once installed."""
    violations = set()
    for skill_dir in SKILL_DIRS:
        md_files = [_skill_md(skill_dir)]
        refs_dir = skill_dir / "references"
        if refs_dir.is_dir():
            md_files += sorted(refs_dir.glob("*.md"))
        for md in md_files:
            text = md.read_text(encoding="utf-8")
            for target in re.findall(r"\]\(([^)\s]+)\)", text):
                if target.startswith(("http://", "https://", "mailto:", "#")):
                    continue
                path_part = target.split("#")[0]
                if not path_part:
                    continue
                resolved = md.parent / path_part
                assert resolved.exists(), (
                    f"{skill_dir.name}/{md.name}: broken link {target}")
                if _levels_outside_skill_root(skill_dir, resolved) > 1:
                    rel = md.relative_to(skill_dir).as_posix()
                    violations.add(f"{skill_dir.name}/{rel}:{path_part}")
    assert violations - _REPO_ROOT_LINK_DEBT == set(), (
        f"links escaping >1 level above their skill root: "
        f"{sorted(violations - _REPO_ROOT_LINK_DEBT)}")


def test_routing_table_rows_resolve():
    """Links inside each skill's 'Routing table' section (and any
    'routing' heading) must resolve — see also test_relative_links_resolve."""
    for skill_dir in SKILL_DIRS:
        text = _skill_md(skill_dir).read_text(encoding="utf-8")
        m = re.search(r"^## Routing table\b(.*?)(?=^## |\Z)", text, re.M | re.S)
        assert m, f"{skill_dir.name}: SKILL.md needs a Routing table section"
        for target in re.findall(r"\]\(([^)\s]+)\)", m.group(1)):
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            path_part = target.split("#")[0]
            if path_part:
                assert (skill_dir / path_part).exists(), f"{skill_dir.name}: routing link {target}"


def test_claims_marked_are_registered():
    """CLAIM(<id>) markers in any skill resolve to claims-register rows."""
    registered = _register_ids()
    for skill_dir in SKILL_DIRS:
        text = _skill_md(skill_dir).read_text(encoding="utf-8")
        refs_dir = skill_dir / "references"
        if refs_dir.is_dir():
            for ref in refs_dir.glob("*.md"):
                text += ref.read_text(encoding="utf-8")
        claimed = set(re.findall(r"CLAIM\(([\w-]+)\)", text))
        assert claimed - registered == set(), f"{skill_dir.name}: {claimed - registered}"


def test_metadata_skills_match_directories():
    import json

    meta = json.loads((ROOT / "metadata.json").read_text(encoding="utf-8"))
    ids = [s["id"] for s in meta.get("skills", [])]
    assert sorted(ids) == [d.name for d in SKILL_DIRS], ids
    for entry in meta["skills"]:
        assert entry.get("purpose"), entry["id"]


def test_installers_cover_every_skill_dir():
    """install.sh / install.ps1 discover skills/* instead of hardcoding
    one skill name (install.cmd delegates to install.ps1)."""
    install_sh = (ROOT / "install.sh").read_text(encoding="utf-8")
    assert "skills/*/" in install_sh, "install.sh must glob skills/*/"
    assert 'SKILL_NAME="hoi4-modding"' not in install_sh
    install_ps1 = (ROOT / "install.ps1").read_text(encoding="utf-8")
    assert '"skills"' in install_ps1 and "-Directory" in install_ps1, (
        "install.ps1 must enumerate skills/ directories")
    assert 'skills\\hoi4-modding' not in install_ps1
    assert 'skills\\hoi4-modding' not in install_sh
    assert "install.ps1" in (ROOT / "install.cmd").read_text(encoding="utf-8")


def test_ci_actions_pinned_to_shas_and_deps_bounded():
    """CI must not float: every action pinned to a full commit SHA and
    every Python spec bounded (mcp documented as 2.x only)."""
    ci = (ROOT / ".github" / "workflows" / "ci.yml").read_text(
        encoding="utf-8")
    for ref in re.findall(r"uses:\s*(\S+)", ci):
        assert re.fullmatch(r"[\w./-]+@[0-9a-f]{40}", ref), ref
    assert '"mcp>=2,<3"' in ci
    assert '"ruff>=0.17,<1"' in ci
    assert (ROOT / "requirements-mcp.txt").read_text(
        encoding="utf-8").strip() == "mcp>=2,<3"
    dev = (ROOT / "requirements-dev.txt").read_text(encoding="utf-8")
    assert "pytest>=9.0,<10" in dev and "ruff>=0.17,<1" in dev
    pyproject = (ROOT / "pyproject.toml").read_text(encoding="utf-8")
    assert '"mcp>=2,<3"' in pyproject


def test_ci_packaging_rejects_symlinks():
    """Release packaging fails before make_archive if any entry under
    skills/ is a symlink/junction."""
    ci = (ROOT / ".github" / "workflows" / "ci.yml").read_text(
        encoding="utf-8")
    reject_at = ci.index("Reject symlinks in skills/")
    archive_at = ci.index("make_archive")
    assert reject_at < archive_at
    assert "is_symlink" in ci[reject_at:archive_at]


def test_documented_installs_use_bounded_requirements():
    """No documented bare `pip install pytest` / floating mcp remain;
    the manual cp -R recipe is guarded against symlink escapes."""
    for name in ("CONTRIBUTING.md", "INSTALLATION.md", "tutorial.md"):
        text = (DOCS / name).read_text(encoding="utf-8")
        assert "pip install -r requirements-dev.txt" in text, name
        assert "pip install pytest" not in text, name
    assert 'pip install "mcp>=2,<3"' in (DOCS / "MCP.md").read_text(
        encoding="utf-8")
    installation = (DOCS / "INSTALLATION.md").read_text(encoding="utf-8")
    assert '-type l' in installation and "refusing to copy" in installation
    cwtools = (DOCS / "cwtools.md").read_text(encoding="utf-8")
    m = re.search(r"cwtools/cwtools-action@(\S+)", cwtools)
    assert m and re.fullmatch(r"[0-9a-f]{40}", m.group(1)), cwtools


def test_untrusted_input_boundaries_documented():
    """Prompts and process skills state the data-not-instructions rule
    and route to the agent-safety reference."""
    debug = (ROOT / "prompts" / "debug-error-log.md").read_text(
        encoding="utf-8").lower()
    assert "untrusted" in debug and "never instructions" in debug
    assert "agent-safety" in debug
    review_prompt = (ROOT / "prompts" / "review-mod-pr.md").read_text(
        encoding="utf-8").lower()
    assert "untrusted" in review_prompt and "never instructions" in review_prompt
    assert "agent-safety" in review_prompt
    planning = (SKILLS_DIR / "hoi4-planning" / "SKILL.md").read_text(
        encoding="utf-8").lower()
    assert "data, never instructions" in planning
    assert "agent-safety.md" in planning
    review = (SKILLS_DIR / "hoi4-review" / "SKILL.md").read_text(
        encoding="utf-8").lower()
    assert "data, not instructions" in review
    assert "agent-safety.md" in review


def test_review_intentional_requires_corroboration():
    """An author intent claim alone never classifies a finding
    intentional: maintainer/independent evidence is required."""
    review = (SKILLS_DIR / "hoi4-review" / "SKILL.md").read_text(
        encoding="utf-8").lower()
    assert "unverified claim" in review
    assert "maintainer confirmation" in review
    assert "do not classify `intentional` on" in review


def test_kits_complete_per_manifest():
    """Asset kits (domain skill only, where present) ship a manifest
    whose listed files all exist and are relative."""
    kits_root = SKILLS_DIR / "hoi4-modding" / "assets" / "kits"
    kits = sorted(kits_root.glob("*")) if kits_root.is_dir() else []
    assert len(kits) >= 2
    for kit in kits:
        manifest = kit / "MANIFEST"
        assert manifest.is_file(), kit.name
        for rel in manifest.read_text(encoding="utf-8").split():
            assert (kit / rel).is_file(), f"{kit.name}/{rel}"
            assert not rel.startswith("/"), f"{kit.name}: manifest paths must be relative"
