# Hoi4-Dev-Skills

[![CI](https://github.com/efedenizkaya/Hoi4-Dev-Skills/actions/workflows/ci.yml/badge.svg)](https://github.com/efedenizkaya/Hoi4-Dev-Skills/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

> **Status: usable.** Skill + tools: script surface re-verified against
> HOI4 **1.20+** (currently 1.20.2.1 — holiday hotfix `cd8b`: extract
> counts 554/601/1132, `version_diff 1.20.2.0 -> 1.20.2.1` +0/-0,
> `common/` census 94/94; see CHANGELOG Unreleased / 1.7.0 / 1.7.1);
> claims-register rows carry over from the last full pass
> (1.19.5.0/1.20.1.0 per-row stamps), not a full 1.20.2.1 re-pass.
> See the [changelog](CHANGELOG.md).

Verified, game-derived **bundle of Agent Skills** and tooling for
AI-assisted **Hearts of Iron IV** modding: a domain skill that writes
and debugs mod code, plus process skills covering the whole modder's
workflow — finding the idea, planning the build, reviewing the result,
and releasing it. Makes AI coding assistants (Claude Code,
Codex, Cursor, Gemini CLI, OpenCode, ZCode, …) write mod code that the
game itself accepts — checked against the game's own error logs and the
official documentation shipped inside the game install.

## How it is different

- **Engine-derived, not wiki-scraped.** Reference data is extracted from
  the game's own version-stamped documentation files on the player's
  machine — always current for the installed patch. Nothing
  game-derived is committed to this repo.
- **Verification built in.** A static mod validator, an `error.log`
  triage tool, and a documented "launch with `-debug`, diff the errors"
  loop. The skill refuses to claim a mod works without evidence.
- **Honest claims.** Every hard claim in the skill is tied to a source
  (game docs, game file, or observed log) in
  [docs/claims-register.md](docs/claims-register.md) — 350 claims and
  counting.
- **MIT.** Free to fork, embed and build on (unlike CC-licensed
  alternatives).
- **Battle-tested on a real mod.** See the failure census in
  [docs/dogfood-lessons.md](docs/dogfood-lessons.md) — 833 duplicate
  loc keys, 34 dangling event targets and 18 phantom sprites found in
  one actively-played hand-made mod.

## Quick start

```bash
git clone https://github.com/efedenizkaya/Hoi4-Dev-Skills.git
cd Hoi4-Dev-Skills
./install.sh                                   # or install.ps1 on Windows
python tools/extract.py                        # reads YOUR game install
python tools/validate.py <mod_dir>             # static mod lint
python tools/error_triage.py logs/error.log --against baseline.log
```

Full walkthrough: [docs/tutorial.md](docs/tutorial.md) — from zero to a
verified event in ~15 minutes.

### First things to try

Paste any of these to an agent with the skill installed:

- *"I want to make an HOI4 mod but have no idea what — give me 2–3
  concepts I could actually ship first."*
- *"Turn this concept into a milestone plan with verification steps."*
- *"Review my mod at `<path>` — findings by blast radius, don't fix anything."*
- *"Prepare this mod for release: descriptor check, ship/exclude list, pre-release gate."*
- *"Run the doctor on my mod at `<path>` and give me the top 5 findings."*
- *"Add a decision that gives 5% stability for 50 political power to my
  mod at `<path>` — then prove it validates."*
- *"Where is `GER_four_year_plan` defined, and what references it?"*
- *"My event shows raw text like `myevent.1.t` — find out why."*
- *"We just got patch 1.20 — diff the extracted data and tell me what
  broke."*

## The bundle

This repo is a bundle: every directory under `skills/` is an
[Agent Skills](https://agentskills.io)-compliant skill, and the
installers (`install.sh`, `install.ps1`, `install.cmd`) install **all**
of them (per-skill manifest `.hoi4-installer.json`, uninstall/update/list
behaviour unchanged). The list of skills is also machine-readable in
[metadata.json](metadata.json) (`skills` array). New skills join the
bundle by landing a directory under `skills/` — no installer or test
changes needed.

| Skill | Loads when | What it does |
|---|---|
| `skills/hoi4-modding/` | any task involving HOI4 mod code — events, focus trees, decisions, ideas, MIOs, tech, localisation, debugging | The domain expert. Router (`SKILL.md`): core rules (scope flow, encoding, verification), evidence lanes (lint → log triage → game run), and a routing table to **35 references** (loaded on demand): every `common/` system from AI strategy and characters through peace conferences, special projects, performance profiling and map orientation — full map in [docs/coverage.md](docs/coverage.md), directory-level index in [references/common-directory-index.md](skills/hoi4-modding/references/common-directory-index.md). Plus **6 asset kits**: copy-paste event, decision, focus, ideas, characters and scripted GUI file sets that pass the validator out of the box. |
| `skills/hoi4-ideation/` | "what should I build?", a vague concept to sharpen, choosing a country/system/theme | Finds and sharpens mod ideas grounded in the real game: extracted effects/triggers/modifiers, the directory index and the claims register; per-slot variant techniques (focus trees, decisions, MIOs, special projects, BoP, raids, operations), first-release scope triage, Workshop differentiation, and a worksheet ending in 2–3 candidate concepts with effort/risk estimates. No gameplay claim without a source or `[unverified]`. |
| `skills/hoi4-planning/` | a concept is chosen and the user asks how to build it, in what order, or what to verify when | Turns the concept into an implementation plan: mod file layout, milestone slicing (each milestone independently validatable), a verification plan per milestone tied to `validate.py` / `error_triage.py` / `playtest.py` / `architect.py`, a risk list (scope flow, load order/overrides, loc BOM, save compatibility), and a checkbox plan template following [docs/CONTRIBUTING.md](docs/CONTRIBUTING.md). |
| `skills/hoi4-review/` | asked to review, audit, or doctor a mod or a mod PR/diff before merge or release | Read-only review ordered by blast radius (descriptor/load order → scope flow → effect/trigger names vs `extracted/<version>` → loc keys/BOM → gfx references → focus/decision graph integrity → performance traps), reusing the domain skill's finding labels (`definite`/`probable`/`heuristic`/`intentional`), evidence lanes and response discipline instead of restating them. Runs `validate.py`/`error_triage.py`/`doctor.py` on the candidate and ends in a copy-ready findings report (file:line, what breaks, the fix); intentional vanilla overrides the validator downgrades are recorded as accepted, not flagged. |
| `skills/hoi4-release/` | a mod works locally and the user asks to package, version, gate, or publish it | Takes the mod to a shippable release: descriptor pair correctness (`descriptor.mod` + `.mod`, `supported_version="1.20.*"` for the 1.20+ line, `replace_path` risks), ship/exclude file list (dev scaffolding, extracted game data, local logs stay out), versioning + changelog, `[unverified]` save-compatibility expectations, a pre-release gate built on the existing tools, and post-release triage of user `error.log` deltas. Workshop upload mechanics that cannot be verified from the repo are labelled `[unverified]`, never asserted. |

The process skills point into `hoi4-modding`'s references and tools
instead of duplicating them, so system facts stay in one place. The
bundle is the full loop: ideate → plan → build (domain skill) → review
→ release.

- **Claims register**: every hard claim sourced and version-stamped.

Install details and agent support tiers:
[docs/INSTALLATION.md](docs/INSTALLATION.md).

## The tools

| Tool | Job |
|---|---|
| `tools/extract.py` | game's machine-generated docs → version-stamped JSON (`extracted/<version>/`, git-ignored) |
| `tools/validate.py` | static lint: braces/quotes, duplicate event ids, missing loc keys, focus-tree rules (prerequisites, bidirectional exclusivity, grid overlap), vanilla override awareness, and — with `--data` — effect/trigger name checks against the extracted database |
| `tools/error_triage.py` | parse, classify and diff `error.log` between two runs — only deltas matter |
| `tools/doctor.py` | one-shot health report: validator + duplicate ids + vanilla overrides + loc coverage, 0–100 score |
| `tools/find.py` | identifier index — where an id is defined and referenced (mod or vanilla, with line numbers) |
| `tools/chain_map.py` | which events fire which — chain graph + dangling targets |
| `tools/focus_map.py` | focus tree analysis — unreachable, cycles, critical path, HTML preview |
| `tools/override_audit.py` | files that shadow vanilla files verbatim (patch-breakage risk) |
| `tools/loc_report.py` | per-language translation coverage vs english |
| `tools/loc_sync.py` | generates `zz_sync_l_<lang>.yml` translation stubs; never touches user files |
| `tools/stale_check.py` | is the skill's verified game version still the installed one? |
| `tools/version_diff.py` | patch migration diff — added/removed effects, triggers, modifiers |
| `tools/compat.py` | cross-mod conflict report (id collisions, shared vanilla shadows, loc fights) |
| `tools/architect.py` | project memory (scenario, characters, timeline) + consistency checker |
| `tools/playtest.py` | structured in-game test definitions; you launch the game, the tool grades the error-log diff |
| `tools/balance_lab.py` | static per-country strength snapshot from history files |
| `tools/new_mod.py` | mod skeleton generator — output passes the validator out of the box |
| `tools/run_evals.py` | eval harness — grade mod directories against eval definitions (`--self-test` proves the shipped kits satisfy their gates) |
| `tools/pdx_doc_parser.py` | parser for the game's machine-generated `documentation/*.md` files (used by `extract.py`) |

Python 3.10+, stdlib only — default CI runs entirely on GitHub-hosted
runners via `.github/workflows/ci.yml`: pytest + eval self-test on
Python 3.10 + 3.12 and ruff + skill frontmatter checks on 3.14, on
every push and PR. The maintainer's self-hosted Windows runner
(Python 3.14, real HOI4 install, PowerShell smoke tests) is an **opt-in
leg**, triggered manually with `workflow_dispatch` only — it is never
required for a push or PR to go green. Details:
[docs/setup-game-data.md](docs/setup-game-data.md).

An optional read-only MCP server over these same tools now exists —
see [docs/MCP.md](docs/MCP.md). The CLIs remain the primary interface
(zero setup, every agent).

## Asset and legal posture

- This repository contains **only** original text, tested Python tooling
  and synthetic fixtures. No HOI4 game files, DLC assets, workshop mods,
  wiki text or CC BY-SA content from other projects is committed — ever.
- Reference data is extracted **on the user's own machine** from their
  own game install (`extracted/`, git-ignored). Nothing game-derived
  leaves that machine through this project.
- The only game-derived data in the repo is counts-only metadata
  (`docs/data-summaries/*.json`: version + how many effects/triggers
  exist) — facts about numbers, not content.
- Ideas adopted from competitor projects are re-implemented from scratch
  in this repo's idiom; no text, code or data is copied.
- Steam Workshop content found on disk is used only as local read-only
  reference during development and never redistributed.

## Contributing

Forks and PRs welcome — the core rule is simple: **every claim about game
behavior must be grounded** in the game's own docs, files, or logs. See
[docs/CONTRIBUTING.md](docs/CONTRIBUTING.md).

## License

[MIT](LICENSE)
