"""Runs the install.sh smoke test (tests/test_install.sh) via pytest so the
whole suite stays the single test entry point. Requires bash (Git Bash on
Windows; standard on Linux/macOS CI)."""

import shutil
import subprocess
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]


@pytest.mark.skipif(shutil.which("bash") is None, reason="bash not available")
def test_install_sh_smoke():
    proc = subprocess.run(
        ["bash", str(ROOT / "tests" / "test_install.sh")],
        capture_output=True,
        text=True,
        cwd=ROOT,
        timeout=120,
    )
    assert proc.returncode == 0, f"{proc.stdout}\n{proc.stderr}"
    assert "install.sh smoke test OK" in proc.stdout


@pytest.mark.skipif(shutil.which("bash") is None, reason="bash not available")
def test_install_sh_rejects_escaping_symlink(tmp_path):
    """A skill tree containing a symlink is refused before copying:
    no dereferenced outside contents land in the destination."""
    import os

    repo = tmp_path / "repo"
    skill = repo / "skills" / "demo-skill"
    skill.mkdir(parents=True)
    (skill / "SKILL.md").write_text("demo", encoding="utf-8")
    outside = tmp_path / "outside.txt"
    outside.write_text("SECRET", encoding="utf-8")
    try:
        os.symlink(outside, skill / "link.md")
    except OSError:
        pytest.skip("symlink creation not permitted")
    shutil.copy2(ROOT / "install.sh", repo / "install.sh")
    dest = tmp_path / "dest"
    proc = subprocess.run(
        ["bash", str(repo / "install.sh"), "--dest", str(dest)],
        capture_output=True, text=True, timeout=60,
    )
    assert proc.returncode != 0
    assert "symlink" in (proc.stdout + proc.stderr)
    assert not (dest / "demo-skill").exists()
