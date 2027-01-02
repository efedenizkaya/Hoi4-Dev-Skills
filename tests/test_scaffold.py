from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_scaffold_files_exist():
    for p in [
        "LICENSE",
        "README.md",
        "metadata.json",
        ".gitignore",
        "requirements-dev.txt",
        "tools/__init__.py",
        "tests/__init__.py",
    ]:
        assert (ROOT / p).is_file(), p


def test_metadata_fields():
    import json

    m = json.loads((ROOT / "metadata.json").read_text(encoding="utf-8"))
    assert m["name"] == "hoi4-dev-skills"
    assert m["license"] == "MIT"
    assert "gameVersion" in m


def test_gitignore_covers_generated_and_private():
    gi = (ROOT / ".gitignore").read_text(encoding="utf-8")
    for entry in ["extracted/", "__pycache__/", ".superpowers/", ".pytest_cache/"]:
        assert entry in gi, entry


def test_versions_consistent():
    import json
    import re

    meta = json.loads((ROOT / "metadata.json").read_text(encoding="utf-8"))
    pyproject_text = (ROOT / "pyproject.toml").read_text(encoding="utf-8")
    # regex parse instead of tomllib: the suite must also run on Python
    # 3.10 (requires-python floor), where tomllib does not exist
    m = re.search(r'^version = "([^"]+)"', pyproject_text, re.M)
    assert m, "pyproject.toml must declare a project version"
    assert m.group(1) == meta["version"]

    # CHANGELOG.md top release heading matches metadata.json["version"]
    changelog_text = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
    m_cl = re.search(r"^## (\d+\.\d+\.\d+)\b", changelog_text, re.M)
    assert m_cl, "CHANGELOG.md must declare a top release heading"
    assert m_cl.group(1) == meta["version"], (
        f"CHANGELOG.md top heading {m_cl.group(1)} != metadata.json version {meta['version']}"
    )

    # metadata.json["gameVersion"] matches game-version-verified in all skills/*/SKILL.md
    skill_files = sorted((ROOT / "skills").glob("*/SKILL.md"))
    assert len(skill_files) >= 5, f"expected >= 5 skills, found {len(skill_files)}"
    for skill_md in skill_files:
        text = skill_md.read_text(encoding="utf-8")
        m_gv = re.search(r'^\s*game-version-verified:\s*"([^"]+)"', text, re.M)
        assert m_gv, f"{skill_md.relative_to(ROOT)} missing game-version-verified"
        assert m_gv.group(1) == meta["gameVersion"], (
            f"{skill_md.relative_to(ROOT)} game-version-verified {m_gv.group(1)} "
            f"!= metadata.json gameVersion {meta['gameVersion']}"
        )

    # .github/ISSUE_TEMPLATE/game-update.yml placeholder matches metadata.json["gameVersion"]
    issue_tpl = (ROOT / ".github" / "ISSUE_TEMPLATE" / "game-update.yml").read_text(
        encoding="utf-8"
    )
    m_tpl = re.search(r'^\s*placeholder:\s*"([^"]+)"', issue_tpl, re.M)
    assert m_tpl, "game-update.yml missing version placeholder"
    assert m_tpl.group(1) == meta["gameVersion"], (
        f"game-update.yml placeholder {m_tpl.group(1)} != metadata.json gameVersion {meta['gameVersion']}"
    )
