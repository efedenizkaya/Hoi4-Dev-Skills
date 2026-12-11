"""Compatibility wrapper — the implementation lives in the installed
skill (skills/hoi4-modding/scripts/)."""

import importlib.util
import sys
from pathlib import Path

# The implementation's fallback imports (`from error_triage import ...`) resolve
# against its own directory — bootstrap it before exec_module so single-file
# runs, IDE runs and `import tools.playtest` work from anywhere.
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "skills" / "hoi4-modding" / "scripts"))

_impl = Path(__file__).resolve().parents[1] / "skills" / "hoi4-modding" / "scripts" / "playtest.py"
_spec = importlib.util.spec_from_file_location("_hoi4_dev_skills_playtest", _impl)
_mod = importlib.util.module_from_spec(_spec)
sys.modules[_spec.name] = _mod
_spec.loader.exec_module(_mod)
globals().update({k: v for k, v in vars(_mod).items() if not k.startswith("__")})

_impl_module = _mod

if __name__ == "__main__":
    raise SystemExit(_mod.main())
