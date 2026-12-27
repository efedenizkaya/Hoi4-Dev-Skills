"""Runs the install.ps1 smoke test via pytest (Windows / PowerShell)."""

import shutil
import subprocess
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]


@pytest.mark.skipif(shutil.which("powershell") is None, reason="powershell not available")
def test_install_ps1_smoke():
    proc = subprocess.run(
        [
            "powershell", "-NoProfile", "-ExecutionPolicy", "Bypass",
            "-File", str(ROOT / "tests" / "test_install.ps1"),
        ],
        capture_output=True,
        text=True,
        cwd=ROOT,
        timeout=180,
    )
    assert proc.returncode == 0, f"{proc.stdout}\n{proc.stderr}"
    assert "install.ps1 smoke test OK" in proc.stdout


@pytest.mark.skipif(shutil.which("powershell") is None, reason="powershell not available")
def test_install_ps1_rejects_escaping_junction(tmp_path):
    """A skill tree containing a junction/reparse point is refused
    before copying: nothing is installed."""
    repo = tmp_path / "repo"
    skill = repo / "skills" / "demo-skill"
    skill.mkdir(parents=True)
    (skill / "SKILL.md").write_text("demo", encoding="utf-8")
    outside = tmp_path / "outside"
    outside.mkdir()
    (outside / "secret.txt").write_text("SECRET", encoding="utf-8")
    link = skill / "link"
    created = subprocess.run(
        ["cmd", "/c", "mklink", "/J", str(link), str(outside)],
        capture_output=True, text=True, timeout=60,
    )
    if created.returncode != 0:
        pytest.skip("junction creation not permitted")
    shutil.copy2(ROOT / "install.ps1", repo / "install.ps1")
    dest = tmp_path / "dest"
    proc = subprocess.run(
        [
            "powershell", "-NoProfile", "-ExecutionPolicy", "Bypass",
            "-File", str(repo / "install.ps1"), "-Dest", str(dest),
        ],
        capture_output=True, text=True, timeout=120,
    )
    assert proc.returncode != 0
    assert "reparse point" in (proc.stdout + proc.stderr)
    assert not (dest / "demo-skill").exists()


@pytest.mark.skipif(shutil.which("powershell") is None, reason="powershell not available")
@pytest.mark.parametrize("create_empty_skills", [False, True], ids=["missing", "empty"])
def test_install_ps1_missing_or_empty_skills_exits_2(tmp_path, create_empty_skills):
    """Missing or empty skills/ exits 2 with a clear stderr message."""
    repo = tmp_path / "repo"
    repo.mkdir()
    if create_empty_skills:
        (repo / "skills").mkdir()
    shutil.copy2(ROOT / "install.ps1", repo / "install.ps1")
    proc = subprocess.run(
        [
            "powershell", "-NoProfile", "-ExecutionPolicy", "Bypass",
            "-File", str(repo / "install.ps1"), "-Mode", "list",
        ],
        capture_output=True, text=True, timeout=120,
    )
    assert proc.returncode == 2
    assert "no skill directories found under skills/" in proc.stderr
