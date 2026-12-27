# Contributing

## The one rule that makes this project valuable

**Every hard claim is grounded.** If you add or change a statement about
game behavior (a field name, a limit, a "this does X"), it carries a
`CLAIM(<id>)` marker in the reference and a row in
[claims-register.md](claims-register.md) citing a source:

- `game-doc` — a file in `<game>/documentation/` (best: machine-generated,
  version-stamped)
- `game-file` — a vanilla file you inspected (name the file)
- `log` — a line you observed in the game's own logs
- `tool` — this repo's tooling (tests count)

"Someone on a forum said so" is not a source. If a claim cannot be
grounded yet, mark the row honestly (`**unverified**` in `Source`, or
`[unverified]` in `Claim` for shipped-file leads) instead of dropping
the marker.

## Development setup

```bash
git clone https://github.com/efedenizkaya/Hoi4-Dev-Skills.git
cd Hoi4-Dev-Skills
pip install -r requirements-dev.txt
python -m pytest            # full suite; installs must stay green
python -m ruff check tools skills/hoi4-modding/scripts mcp-server tests
python tools/stale_check.py # check verified vs installed game version
```

Structure:

```
skills/                # 5 Agent Skills (hoi4-modding, ideation, planning, review, release)
tools/                 # 19 stdlib Python CLIs (extract, validate, doctor, error_triage, find, …)
mcp-server/            # optional read-only MCP server over the same tools
tests/                 # pytest; fixtures are synthetic, never game files
docs/                  # setup, claims register, coverage, tutorial, MCP
```

House rules:

- Tools: Python 3.10+ **stdlib only** at runtime; pytest is dev-only.
- Tests first for any code change (the suite is the review gate).
- Reference files stay under ~400 lines; SKILL.md under 500 (enforced).
- Nothing game-derived or user-identifying is ever committed
  (`extracted/` is git-ignored; use `%USERPROFILE%` in examples).
- One reference per domain; prefer editing the existing file over new
  files unless the domain is genuinely new.
- New asset kits must ship a `verification.json` (what was verified,
  with which tool, and an explicit `not_established` list).

## Fork and pull request flow

1. **Fork** the repo on GitHub, then:

   ```bash
   git clone https://github.com/<you>/Hoi4-Dev-Skills.git
   cd Hoi4-Dev-Skills
   git checkout -b my-change
   ```

2. Make the change with tests. For reference edits, update
   `docs/claims-register.md` rows for any claim you touched (re-verify
   against your own game install — `python tools/extract.py`).
3. Run the suite; every test green including the skill lint.
4. Push to your fork and open a **pull request** against `main`.
   Describe: what changed, which claims were (re)verified and against
   which game version.

CI runs on GitHub-hosted runners for every push and PR: the suite and
eval self-test on Linux (Python 3.10 + 3.12) plus ruff and skill
frontmatter validation. The Windows / real-game leg (PowerShell + POSIX
install smoke tests, real HOI4 install) is self-hosted and
`workflow_dispatch`-only — an explicit opt-in that never gates a PR.
A red CI means the PR waits.

## Reporting game-version drift

A new HOI4 patch invalidates the version stamp. Open an issue titled
`game update <version>` with:

```bash
python tools/extract.py --summary-out summary.json   # attach summary.json
python tools/validate.py <a_mod_you_have>            # paste the tail
```

The summary is counts-only (safe to share). Maintainers re-verify the
claims register rows marked with the old version.
