# Installation

## What you get

- **The skills bundle** — every directory under `skills/` (`hoi4-modding`,
  `hoi4-ideation`, `hoi4-planning`, `hoi4-review`, `hoi4-release`):
  knowledge for your AI agent (Claude Code, Codex, Cursor, Gemini CLI,
  OpenCode, Copilot, ZCode…).
- **The tools** — `tools/`: the verification loop the skill instructs the
  agent to use (`extract.py`, `validate.py`, `error_triage.py`). They run
  from this repository checkout with Python 3.10+, no dependencies.

## Option A: install the skill (per machine)

Windows (PowerShell):

```powershell
git clone https://github.com/efedenizkaya/Hoi4-Dev-Skills.git
cd Hoi4-Dev-Skills
powershell -ExecutionPolicy Bypass -File install.ps1
```

Linux / macOS / Git Bash:

```bash
git clone https://github.com/efedenizkaya/Hoi4-Dev-Skills.git
cd Hoi4-Dev-Skills
./install.sh
```

The script copies every skill directory under `skills/` into every agent
skills directory it finds under your home dir (`.claude/skills`,
`.agents/skills`, `.codex/skills`, `.cursor/skills`, `.gemini/skills`,
`.config/opencode/skills`, `.copilot/skills`). Re-run it after `git pull`
to update. Target one agent with `--agent claude` (install.sh) or
`-Agent claude` (install.ps1), or anywhere with `--dest <dir>` (install.sh)
or `-Dest <dir>` (install.ps1).

Status tiers:

| Tier | Agents | Meaning |
|---|---|---|
| Verified | ZCode, Claude Code | installed and exercised daily by the maintainer |
| Best effort | Codex, Cursor, Gemini CLI, OpenCode, Copilot | spec-compliant install, not manually verified |

Platform notes (researched 2026-10-31):
- **Codex** also scans the industry-standard `~/.agents/skills` (the
  `zcode` entry installs there), but some Codex versions skip
  `~/.codex/skills` — if skills don't appear, symlink it to
  `~/.agents/skills`.
- **Copilot**: repo-level skills live in `.github/skills/` (copy the
  skill there per-project); `~/.copilot/skills` is the cross-project
  location this installer uses. Copilot also reads `.claude/skills` and
  `.agents/skills` natively.

## Option B: install into one project

Copy (or link) the skills bundle into the project so teammates get it via
git. First refuse symlink escapes — no shipped skill needs a symlink, and
`cp -R` must never dereference one into committed file contents:

```bash
test -z "$(find /path/to/Hoi4-Dev-Skills/skills -type l -print -quit)" \
  || { echo "error: symlink found in source skill tree — refusing to copy" >&2; exit 1; }
mkdir -p .agents/skills
cp -R /path/to/Hoi4-Dev-Skills/skills/* .agents/skills/
```

Commit it — the skills are data, not code that could diverge.

## Codex / one-line install

Codex (and any shell-capable agent) can install everything itself:

```bash
git clone https://github.com/efedenizkaya/Hoi4-Dev-Skills.git &&
  cd Hoi4-Dev-Skills && ./install.sh --agent codex
```

## Templates for your mod repository

`templates/` holds `mod-AGENTS.md`, `mod-CLAUDE.md` and `mod-GEMINI.md`
— copy the one matching your agent into your mod repository so the agent
that opens it knows the verification rules (validate after every change,
review ≠ modify, sourced claims).

## Set up the verification tools

The skill tells your agent to run the tools; make them reachable:

```bash
# from the repo checkout
python tools/extract.py        # reads YOUR game install, writes extracted/
python tools/validate.py <your_mod>     # quick check it works
```

If auto-detection of the Steam install fails, set `HOI4_GAME_DIR`. Details:
[setup-game-data.md](setup-game-data.md).

Nothing game-derived leaves your machine; `extracted/` is git-ignored.

## Verify the install

Ask your agent: *"What does the hoi4-modding skill say about mutually
exclusive focuses?"* — it should cite the reference and the claims
register, not answer purely from memory. Or run the repo test suite:

```bash
pip install -r requirements-dev.txt && python -m pytest
```
