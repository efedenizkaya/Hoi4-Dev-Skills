# Changelog

## 1.7.3 — Audit fixes, decision-placement rule, Windows CI & DX polish (2027-01-02)

- **Core validator & indexer (`validate.py`, `find.py`):**
  - Implemented `common/ideas/**/*.txt` indexing in `find.py` (enabling
    `find.py --kind idea`, duplicate-idea detection in `doctor.py`, and
    cross-mod idea collision detection in `compat.py`).
  - Allowed uppercase/mixed-case identifiers (`[A-Za-z0-9_]+`) in
    `_index_depth1_names()` and `_TOP_LEVEL_STMT_RE` so standard HOI4
    character tokens (e.g. `GER_...`, `USA_...`) are not dropped.
  - Added conservative `decision-outside-category` (`warning`) rule in
    `validate.py` and updated `examples/broken-cases.md` +
    `tests/fixtures/broken/decision-outside-category/expected.json`.
  - Masked comments/strings in `_check_descriptor()` (`replace_path`)
    and `_check_unused_event_loc()` (token-boundary matching instead of
    raw substring checks).
  - Preserved the first entry when duplicate focus IDs occur in
    `_collect_focuses()`.
- **Tooling & MCP fixes:**
  - Switched regression gating in `error_triage.py` and `playtest.py`
    from net class deltas to per-group positive deltas (preventing
    zero-net swaps from masking new regressions); added `--net-only` for
    legacy behavior.
  - Fixed `chain_map.py --namespace` crash when `from` is `None`.
  - Fixed `focus_map.py` iterative DFS cycle-detection iterator bug,
    preserved duplicate focus ID records, and computed SVG dimensions
    dynamically from focus grid bounds.
  - Fixed `balance_lab.py` `_latest_block()` so state `buildings` reads
    the base 1936 block instead of nested dated blocks (e.g. `1939.1.1`).
  - Added `event-after-death` check to `architect.py`.
  - Hardened `doctor.py` and `mcp-server/hoi4_mcp.py` path validation,
    `loc_sync.py` empty `--lang` rejection (exit 2), `stale_check.py`
    size cap / `JSONDecodeError` handling, and `run_evals.py` relative
    `mod_dir` resolution.
- **Docs, skills, installers & CI:**
  - Split `references/cosmetic-and-ui-systems.md` (399 lines) into
    `cosmetic-and-ui-systems.md` and `cosmetic-and-ui-systems-b.md`,
    updating routing in `SKILL.md`, `docs/coverage.md`, and
    `common-directory-index.md`.
  - Added `loc_report.py` to `skills/hoi4-modding/SKILL.md`, historical
    banner to `docs/design.md`, trust-boundary notes to
    `prompts/add-event-chain.md` and `prompts/create-focus-branch.md`,
    and updated stale `Unreleased` prose in `README.md` and
    `docs/claims-register.md`.
  - Appended static `extracted/1.20.2.1` `validate.py` check entries
    (2027-01-02; `--game-dir` not re-run, `native_game_tested: false`)
    to all 6 kit `verification.json` files.
  - Hardened `install.sh` and `install.ps1` (`[ordered]@{}`,
    `version`/`gameVersion` in `.hoi4-installer.json`,
    `installed (foreign)` detection, `--agent`/`-Agent` validation on
    list and uninstall); updated both installer smoke tests to check all
    5 skills dynamically.
  - Added GitHub-hosted `test-windows` job (`windows-latest`) and kit
    `verification.json` JSON validation to `.github/workflows/ci.yml`,
    expanded `test_versions_consistent` in `tests/test_scaffold.py`,
    added `stale_check.py` to PR template, `*.cmd text eol=crlf` to
    `.gitattributes`, and `*.zip` to `.gitignore`.

## 1.7.2 — HOI4 1.20.2.1 sync & audit fixes (2026-12-27)

- **HOI4 1.20.2.1 ("Operation Postern", checksum `cd8b`) script-surface
  sync:** holiday hotfix (2 MP fixes + 1 special-project facility crash).
  Re-extracted `extracted/1.20.2.1/` and counts-only
  `docs/data-summaries/1.20.2.1.json`: `version_diff 1.20.2.0 -> 1.20.2.1`
  reports **+0/-0** (554 effects, 601 triggers, 1132 modifiers; raw JSONs
  byte-identical), `common/` census 94/94 matching, `events/*.txt`
  129/129 declaring `add_namespace`. Updated version stamps (`SKILL.md`
  frontmatters, `metadata.json`, `README.md`, `docs/coverage.md`,
  `docs/tutorial.md`) without rewriting per-row claims-register stamps
  that were not individually re-checked.
- **Audit fixes (game paths, references, docs, MCP, evals, CI):**
  - Fixed stale vanilla paths in references and `docs/claims-register.md`
    (`common/faction_goals/` → `common/factions/goals/`,
    `common/land_doctrines/` → `common/doctrines/`, removed non-existent
    `common/ai_schemes/` and `gfx/flag_output/`,
    `common/country_colors/` → `common/countries/colors.txt`,
    `map/strategicregions_*.csv` → `map/strategicregions/`, updated
    `common/doctrines/` description).
  - Escaped 4 unescaped `|` characters in `docs/claims-register.md`
    table cells (`loc-icon-syntax`, `sprite-strips`, `abilities`,
    `script-constant-schema`), clarified `unverified` marker placement,
    and updated `CHANGELOG 1.7.0/1.7.1` cross-reference.
  - Synced `docs/coverage.md` tooling table (8 → 19 tools), updated
    `docs/INSTALLATION.md` for the 5-skill bundle, and aligned
    `CONTRIBUTING.md` with `docs/CONTRIBUTING.md` (structure tree,
    `ruff` + `stale_check.py`, `**unverified**` wording).
  - Added `balance_lab.py` to `skills/hoi4-modding/SKILL.md` routing,
    passed `game_dir`/`data_dir` through MCP `doctor()` and reused
    `stale_check` logic in `mcp-server/hoi4_mcp.py`, expanded
    `evals/task-evals.json` to all 6 kits, updated Cursor/Cline adapters
    and `prompts/review-mod-pr.md`, and cleared repo-root link debt so
    installed skills stand alone.
  - Hardened `install.ps1` missing/empty `skills/` exit-2 guard (with
    regression tests), added `CODE_OF_CONDUCT.md` and root
    `CONTRIBUTING.md`, added CI job timeouts, eval `--self-test` on
    Linux CI, stdlib JSON validation in `lint`, and refreshed `.github/`
    templates (`game-update.yml` placeholder `1.20.2.1`, PR checklist,
    dependabot comment).

## 1.7.1 — claims honesty fixes (1.20.2.0 stamps qualified) (2026-12-12)

- **Version stamps qualified** (all five SKILL.md files + README
  status line): the machine-readable `game-version-verified: "1.20.2.0"`
  lines are unchanged (`stale_check.py` parses them), but the prose
  now says what 1.20.2.0 actually re-verified (extract counts
  554/601/1132, `version_diff 1.20.1.0 -> 1.20.2.0` +0/-0, `common/`
  census) versus what carries over (claims-register rows, last full
  pass per-row 1.19.5.0/1.20.1.0 stamps — no full 1.20.2.0 row-by-row
  re-pass was done, per the 1.7.0 entry below).
- **Claims register header** rewritten: 350 rows, per-row
  versions/dates instead of a single "1.19.5.0 for all rows", and the
  carry-over stated explicitly. Seven rows (`unset-var-zero`,
  `on-actions-silent`, `state-uniqueness`, `map-csv-risk`,
  `template-rename-breaks-oob`, `map-warning-first`, `map-risk-tiers`)
  now carry `**unverified**` in Source — no source was invented. The
  five rows that had no marker anywhere gained one in their matching
  reference (`unknown-event-reference`, `unknown-idea-reference`,
  `unused-loc-key`, `periodic-effect-performance`,
  `missing-texture-file`).
- **`missing-add-namespace` recount**: 128/128 -> 129/129 (counted in
  `<game>/events/*.txt` on the 1.20.2.0 install, 2026-12-12);
  `directory-index-counts` stamp aligned to 1.20.2.0 (2026-12-12).
- **Census wording clarified**: 93 vanilla `common/` entries, plus
  the known non-vanilla `msgrdk_achievements.json` leftover counted
  only as such (94 observed on the measuring install); coverage tags
  `@1.20.1` -> `@1.20.2` for the identical 298/37/17 counts.
- **Repo version 1.7.1** (metadata.json + pyproject.toml).

## 1.7.0 — bundle completion: hoi4-review + hoi4-release + whole-bundle CI package (2026-12-12)

The bundle gains the two remaining process skills, completing the
modder's loop (ideate → plan → build → review → release). Like 1.6.0
added skills as a minor bump, this is **1.7.0** (new capability,
backwards compatible), not a patch. `hoi4-modding` stays the domain
expert and is unchanged; the new skills point into its references and
tools instead of duplicating them.

- **NEW skill `skills/hoi4-review/`** — reviewing HOI4 mod code and
  mod PRs read-only. Reuses the domain skill's working agreement
  verbatim by reference (review ≠ modify authority boundary, finding
  labels `definite`/`probable`/`heuristic`/`intentional`, evidence
  lanes, response template, tool paths). Review checklist ordered by
  blast radius: descriptor/load order → scope flow →
  effect/trigger names vs `extracted/<version>` → loc keys/BOM/
  encoding → gfx references → focus/decision graph integrity →
  performance traps. Exact `validate.py` / `error_triage.py` /
  `doctor.py` candidate runs, actionable finding shape
  (file:line, classification, what breaks, the fix, evidence lane),
  and an explicit do-not-flag list (intentional vanilla overrides the
  validator downgrades to `vanilla-event-override`, vanilla-defined
  references, script whitespace, deliberate filename prefixes,
  unmeasured periodic hooks). Copy-ready report skeleton in
  `references/review-report.md`.
- **NEW skill `skills/hoi4-release/`** — taking a mod from "works
  locally" to a shippable release: descriptor pair correctness
  (`.mod` + inside-folder `descriptor.mod`, `supported_version="1.20.*"`
  for the 1.20+ line, `replace_path` risks), ship/exclude file list
  (dev scaffolding, `extracted/` game data, local logs stay out),
  versioning + changelog conventions, `[unverified]`
  save-compatibility expectations, a pre-release gate checklist on
  the existing tools (validate/doctor/loc_report/error_triage deltas,
  clean-launch lane labelled static-only vs game-verified), and
  post-release triage of user `error.log` deltas. Workshop upload
  mechanics beyond the sourced `descriptor-inside` / `remote_file_id`
  facts are labelled `[unverified]`, never asserted.
- **CI package job ships the whole bundle**: the manual `package` job
  now zips all of `skills/` (`hoi4-skills-bundle.zip`: `hoi4-modding`,
  `hoi4-ideation`, `hoi4-planning`, `hoi4-review`, `hoi4-release`)
  instead of only `hoi4-modding`; the lint job's frontmatter
  validation now loops every `skills/*/` directory. Installers needed
  no change (they already glob `skills/*/`), nor did the generalised
  skill tests.
- **Repo version 1.7.0** (metadata.json + pyproject.toml). The new
  skills carry the same verified stamp as the bundle
  (`game-version-verified: "1.20.2.0"`, 2026-12-12) — nothing claims a
  game version newer than what is verified. README bundle table and
  `metadata.json` `skills` array list all five skills.
- **1.20.2.0 re-verification** (the local install moved from 1.20.1.0
  during this work; `stale_check.py` caught it): extracted
  `extracted/1.20.2.0` (counts identical: 554 effects, 601 triggers,
  1132 modifiers; counts-only summary in
  `docs/data-summaries/1.20.2.0.json`), `version_diff
  1.20.1.0 -> 1.20.2.0` reports **+0/-0** script entries, and the
  `common/` census re-counts identically (94 entries, 298 `units/`
  files, 37 `peace_conference/` files, 17 `special_projects/` files).
  Bundle version stamps moved to 1.20.2.0 on that evidence (all five
  SKILL.md files, README status line, `metadata.json` `gameVersion`,
  `docs/coverage.md` and `common-directory-index.md` census stamps).
  Per the 1.2.1 precedent, claims-register rows carry over on the
  identical script surface; a full row-by-row re-pass tagged
  1.20.1.0 remains a follow-up. Historical measurement records (kit
  `verification.json` files, per-reference "measured on" lines) were
  deliberately not rewritten.
- Deliberately left `[unverified]`: Steam Workshop upload UI/limits/
  propagation mechanics and save-compatibility outcomes — neither is
  derivable from this repo's game files.

## 1.6.0 — skill bundle: hoi4-ideation + hoi4-planning (2026-12-11)

The repo stops being a single-skill repo and becomes a bundle: HOI4
modding stays the domain, and the process skills a modder needs join it.
The existing `hoi4-modding` skill is unchanged — it stays the domain
expert, and the new skills point into its references and tools instead
of duplicating them. Adding a skill afterwards (review, release) now
means landing a directory under `skills/`: the installers and the
generalised skill tests pick it up automatically.

- **NEW skill `skills/hoi4-ideation/`** — finding and sharpening mod
  ideas, grounded in the real game: `extracted/<version>/*.json`
  (effects/triggers/modifiers), the `common/` directory index, and the
  claims register. Per-slot variant techniques for systems that exist
  (focus trees, decisions, MIOs, special projects, Balance of Power,
  raids, intelligence operations, plus ideas/events/characters/AI),
  first-release scope triage, Workshop differentiation, and an ideation
  worksheet ending in 2–3 candidate concepts with effort/risk estimates.
  Honesty rule carried over: no gameplay claim without a source or an
  `[unverified]` label; effort/risk are `heuristic`.
- **NEW skill `skills/hoi4-planning/`** — turning a chosen concept into
  an implementation plan: mod file layout, milestone slicing where every
  milestone ends validatable, a verification plan per milestone tied to
  `validate.py`, `error_triage.py`, `playtest.py` and `architect.py`
  scenario memory, a risk list (scope flow, load order/overrides, loc
  BOM, save compatibility), and a checkbox plan template following
  `docs/CONTRIBUTING.md` plan conventions.
- **Bundle plumbing**: `install.sh`, `install.ps1` (and `install.cmd`
  via it) now install every directory under `skills/` instead of a
  hardcoded `hoi4-modding`; per-skill behaviour is unchanged (manifest
  `.hoi4-installer.json`, `-Agent`/`-Dest` and the POSIX flags,
  scoped uninstall, `--force` foreign-dir protection, dry-run, update,
  list). `metadata.json` gains a `skills` array (id + one-line purpose
  per skill), keeping the existing keys and spec link. README describes
  the bundle (what each skill is for and when it loads), keeping the
  verified-against-1.20+ status line and the game-data rules.
- **Tests generalised**: `tests/test_skill.py` now walks every
  `skills/*` directory (frontmatter validity, description present and
  in-spec, routing rows resolve, CLAIM ids resolve to the register,
  installer coverage of every skill directory). The PowerShell/bash
  installer smokes additionally assert the new skills install.
- **Repo version 1.6.0** (metadata.json + pyproject.toml). The new
  skills carry the same verified stamp as `hoi4-modding`
  (`game-version-verified: "1.20.1.0"`, 2026-12-11) — nothing claims a
  game version newer than what is verified. Deliberately left for the
  next session: review and release skills (the plumbing above is built
  to take them without further installer/test changes).

## 1.5.0 — coverage expansion for the 39 former gaps + HOI4 1.20+ wording (2026-12-11)

- **Coverage complete for the 1.20.1.0 `common/` census: 0 uncovered
  systems left.** The 39 systems formerly listed as uncovered (19 script
  + 6 AI + 14 cosmetic, recounted from the `gap (script|AI|cos)` rows in
  `common-directory-index.md`) now all have reference text: 22 covered and
  17 partial (`triggered_modifiers.txt`, `event_modifiers.txt`, `mtth/`,
  and the 14 cosmetic/UI systems). This supersedes the earlier gap
  figures in the 1.3.x entries below, which described the pre-expansion
  state. Four new references: `common-script-systems-a.md` (triggered/
  event modifiers, scripted diplomatic actions, resistance activity and
  compliance modifiers, country tag aliases, technology sharing),
  `common-script-systems-b.md` (scorers, MTTH, operation phases/tokens,
  strategic locations, scientist traits, acclimatation),
  `common-ai-and-world.md` (ai_areas, ai_equipment, ai_faction_theaters,
  ai_navy, ai_attitudes, ai_personalities, aces, weather, factions,
  resources, timed_activities) and `cosmetic-and-ui-systems.md` (frontend,
  profile backgrounds/pictures, collections, ribbons, unit medals, focus
  inlay windows, unit_tags, generation, region colors, graphical culture,
  alerts, achievements, synchronized dynamic tokens).
  `docs/coverage.md` and `common-directory-index.md` updated to match
  (22 covered rows, 17 partial rows, Uncovered section now 0).
- **Claims register: 203 → 350 claims** (+147 rows: script systems A 29,
  B 31, AI/world 19, cosmetic/UI 68; no duplicate ids). The new claims are
  file-read against the 1.20.1.0 install (the vanilla file read is named
  in each row's Source); 89 of the 147 new rows carry
  `[unverified]` — they are leads read off shipped files/comments, not
  checked in-game. References: 31 → 35.
- **User-facing version wording is now HOI4 1.20+** (README status line,
  SKILL.md description/header, generated `supported_version="1.20.*"` in
  `new_mod.py` descriptors and the docs samples), instead of a single
  pinned patch. The exact stamp is unchanged where the tooling compares
  versions: SKILL.md frontmatter still reads
  `game-version-verified: "1.20.1.0"` and `verified-on: "2026-12-11"`, so
  `stale_check.py` still compares exact versions.
- Units file count corrected to 298 (files under `common/units`, recursive,
  1.20.1.0 install) everywhere it appears.
- Four unverified claims-register rows no longer claim a count-based
  re-verification; kits re-validated against 1.20.1.0; tutorial, MCP,
  README and SKILL.md command-path fixes. Details in the commit message.
- **Repo version bumped to 1.5.0** (metadata.json + pyproject.toml, kept
  in sync by the version-consistency test).

## 1.4.0 — HOI4 1.20.1.0 re-verification

`python tools/stale_check.py` caught the drift (the tool working as
designed): the skill was verified against 1.20.0.0, the install is
1.20.1.0. Recovery run per `references/version-migration.md`.

- **Extracted `extracted/1.20.1.0`** from the real install (game version
  from `launcher-settings.json`); counts-only summary committed as
  `docs/data-summaries/1.20.1.0.json` (554 effects, 601 triggers,
  1132 modifiers across 19 scopes).
- **`version_diff 1.20.0.0 -> 1.20.1.0` reports +0/-0**: no added or
  removed effects, triggers or modifiers, no changed scopes/targets/
  descriptions.
- **Census re-verified on the real install** (unchanged): 94
  `common/` entries, 298 `units/` files, 37 `peace_conference/`
  files, 17 `special_projects/` files; every per-entry file count in
  `common-directory-index.md` still matches.
- **Version stamps updated**: SKILL.md frontmatter
  (`game-version-verified: 1.20.1.0`, `verified-on: 2026-12-11`) plus
  its header stamp; README status line; metadata.json
  `gameVersion`; docs/coverage.md re-census stamp; common-directory-index.md
  stamp. The ten claims-register rows tagged 1.20.0.0 / dated
  2026-11-21 now cite 1.20.1.0 and are checked 2026-12-11 (their
  cited game files/docs re-checked: bookmarks, difficulty settings,
  scripted map modes, ace/operation name pools, script constants,
  script enums).
- Register 202 claims; 31 references (unchanged).
- **Repo version bumped to 1.4.0** (metadata.json + pyproject.toml,
  kept in sync by the version-consistency test).
- **Nothing functional changed** between 1.20.0.0 and 1.20.1.0: no
  effect, trigger or modifier added, removed or modified, and no
  `common/` entry, file or count changed.
- Gates at release: pytest 193 passed, 1 skipped; evals 3/3; ruff
  clean; skills-ref frontmatter valid; stale_check in sync (skill
  1.20.1.0, install 1.20.1.0). Installer smokes (bash + PowerShell)
  not run here (bash/pwsh unavailable on this machine).

## 1.3.1 — Competitive landscape pass: directory index + script constants

From a competitive landscape review of seven HOI4 agent-modding
projects. Ideas adopted are re-implemented in this repo's idiom; nothing
copied, no competitor content or data used. REJECTED with reasons:
wiki-export reference data (CC-BY-SA risk + goes stale — we derive from
the game install), committed tech/equipment lists (violates the
"never commit game-derived data" core rule), the platform-bridge skill
set (marketplace-dependent), specialist runtime agent fleets (already
resolved as a working agreement in 0.34.0), a second Rust MCP server
(our stdlib CLIs + read-only MCP cover that surface).

- **NEW reference `common-directory-index.md`** (idea from
  hoi4-modding-main's common-directory index, rebuilt from our own
  1.20.0.0 census): all 94 `common/` entries with measured file counts,
  a one-line orientation, and a coverage pointer per entry (reference or
  gap tier). Agents can now answer "what is `common/<x>`?" without
  guessing — and the index explicitly flags the non-vanilla
  `msgrdk_achievements.json` leftover as "never document from it".
- **Script constants + enums documented** (the #1 demand signal across
  competitor repos): variables-and-scripting.md gained a
  `common/script_constants/` + `common/script_enums.txt` section grounded
  in the game's own `documentation.md` — schema format (`key`/`any_key` +
  `data = int|fixed_point|complex`), the `constant:` access prefix, the
  reload-doesn't-propagate gotcha, and the enum-file grammar with the
  vanilla MIO equipment-stat warnings. Register 202 claims.
- Gap list: 41 → 39 systems (script_constants/script_enums covered;
  39 = rows tagged gap (script|AI|cos) in common-directory-index.md,
  19+6+14; those 39 are now covered/partial — see the 1.5.0 entry above).

## 1.3.0 — 1.20 coverage census, small-systems reference, CI trim

- **Coverage re-census on the real 1.20.0.0 install** (still 94
  `common/` systems): stale file counts corrected (units 296→298,
  peace_conference 35→37, special_projects 13→17) and coverage.md now
  carries a categorized 41-system gap list ranked by modder value
  (recounted as 39 after script_constants/script_enums were covered
  in 1.3.1; all 39 since covered/partial — see the 1.5.0 entry above)
  (script-facing / AI-internal / cosmetic tier) replacing the old
  four-row uncovered table. All reference code blocks re-validated
  against 1.20 data by the game-data tests (effect names + sprites).
- **small-systems.md extended** with the four remaining small systems,
  grounded in the vanilla files and the game's own
  `common/map_modes/documentation.md`: start bookmarks (four-part date,
  DLC-versioned per-country entries), difficulty settings (static
  modifier + multiplier), scripted map modes (layer types, color
  temp-variables), ace/operation name pools. Register 198 claims.
- **CI: the 3.10 leg fixed** — `skills-ref==0.1.1` declares
  `requires-python >=3.11`, which broke pip resolution on 3.10; the test
  matrix never needed it, so it installs pytest/ruff/mcp only and
  frontmatter validation moved into the lint job. Matrix trimmed to
  3.10 + 3.12 (floor + most-deployed mid; 3.14 runs on the self-hosted
  leg) and packaging made manual (`workflow_dispatch`). Per-push CI:
  9 legs → 4.

## 1.2.1 — External audit fixes (round 7), CI resilience, --fail-on, 1.20 re-verification

From an independent audit of the packaged v1.2.0. One headline audit
finding (Y-1, "CI branch filter is `ain]`") was REJECTED with evidence:
`ci.yml` correctly reads `branches: [main]` and all coverage.md links
resolve — the audit ran against a corrupted copy. The real CI problem
was operational: the self-hosted runner was offline and all three jobs
sat queued for 24h before auto-cancel.

- **Re-verified against HOI4 1.20.0.0** (the skill's own stale_check
  caught the drift — tooling working as designed): data re-extracted on
  the real install; `version_diff 1.19.5.0 -> 1.20.0.0` reports **+6/-0**
  script entries — new effect `store_ref`, new triggers
  `any_war_participation`, `equipment_cost`, `has_volunteers`,
  `is_deployed`, `is_fighting_in_strategic_region`. Modifier surface
  unchanged (19 scopes, identical counts). Counts-only summary committed
  as `docs/data-summaries/1.20.0.0.json`; SKILL stamp + metadata
  gameVersion + README updated. Follow-up (version-migration step 3): a
  row-by-row claims re-pass tagged 1.19.5.0 — the +0/-0 removal surface
  means the majority carry over unchanged.
- **find.py --record** (P2): the default data dir is now the NEWEST
  `extracted/<version>/` (was hardcoded to the stale 1.19.4.1); missing
  JSON files report a friendly exit-2 error instead of a traceback. The
  reference-audit test got the same newest-version fix.
- **CI resilience** (P1): new GitHub-hosted `test-linux` job runs the
  suite on Python 3.10-3.14 (ubuntu-latest) — CI no longer dies when the
  self-hosted machine is off, and the 3.10 floor is actually tested now.
  New `lint` job runs ruff over all Python code.
- **MCP test guard** (P1): `importorskip("mcp")` skipped the wrong way —
  with mcp 1.x installed the 6 MCP tests ERRORed instead of skipping.
  Now skips on `mcp.server.mcpserver` (mcp>=2 only); docs/MCP.md states
  the compatibility boundary.
- **`validate.py --fail-on {error,warning,none}`** (feature): exit-code
  control so mods can gate CI on warnings too. Default unchanged.
- **Friendly input errors** (P2): corrupt architect project JSON, invalid
  born/died/timeline dates (month/day range-checked), missing
  error_triage log/baseline paths, and a broken launcher-settings.json in
  extract.py all print a one-line error and exit 2 — no raw tracebacks.
- **doctor.py**: a failing loc report no longer silently degrades to an
  empty one — it warns on stderr.
- **Security hardening** (P2): `loc_sync --lang` is validated as a
  lowercase folder name (`[a-z_]+`) — a traversal value like `../evil`
  could previously write outside the mod's localisation tree, breaking
  SECURITY.md's write-scope promise. `new_mod.py` refuses quotes/newlines
  in title/version (they corrupt the .mod descriptor); focus_map HTML
  escapes focus ids and costs (defense in depth).
- **Performance** (P2): validate.py's event-id clustering re-read and
  re-masked each events file once per event header (O(n x filesize));
  files are now masked once each.
- **Dead code / hygiene**: run_evals.py identical self-test/agent
  branches collapsed; balance_lab.py unused `_date_key` removed; MCP
  doctor tool no longer accepts an ignored `out` parameter; chain_map
  documents `"from": null` edges; shared mini_mod fixture no longer
  mutated in place by tests (xdist race); duplicated test setup removed.
- **Tooling**: ruff (>=0.17) joins pytest in the dev requirements;
  tomllib use replaced with a regex parse so the suite runs on 3.10.
- Gates at release: pytest 194/194, pyflakes clean, ruff clean, evals
  3/3, installer smokes (bash + PowerShell), skills-ref valid.

## 1.2.0 — Audit round 6, README_tr removed, tooling refresh

From an independent audit round plus a dependency refresh:

- **Vacuous tests fixed** (P1): two tautological assertions (`or True`)
  removed — the doctor clean-mod test now pins the real stdout contract
  (`verdict: no blocking errors`; doctor never prints "PASS"/"healthy")
  and the architect birth-contradiction test now asserts
  `[event-before-birth]` plus both dates from real stdout via capsys
  (it previously read the project file under a misleading name).
- **SECURITY.md write behavior**: the stale "won't modify outside the
  mod directory" claim replaced with an accurate per-tool write-scope
  section (loc_sync stubs, extract `--out`, new_mod `--dir` + refusal,
  report writers' explicit paths, MCP read-only). This is what the
  1.1.1 entry already claimed — that edit had never landed.
- **Pyflakes clean — now actually true**: 19 unused imports/vars in
  tests/ removed (the 1.1.1 claim covered tools/scripts only).
- **Register normalization**: three claim IDs dropped the non-standard
  " (tool rule)" suffix (which broke naive row counting); the duplicate
  `focus-offset` row merged into `focus-offset-semantics`.
  Register 192 claims.
- **README_tr.md removed** (owner decision): the English README is the
  only one; the derived claims-count test guards README.md only.
- **README tools table expanded**: all 17 tools listed (was 3).
- **Tooling refresh**: pytest floor raised to >=9.0 (tested 9.2.0);
  mcp 2.3.0, skills-ref 0.1.1 and GitHub Actions checkout/upload-artifact
  @v7 confirmed already-latest against PyPI/GitHub APIs. Python 3.14
  runtime unchanged; requires-python floor stays >=3.10 for users.
- Gates at release: pytest 177/177, pyflakes clean, evals 3/3,
  installer smokes (bash + PowerShell), skills-ref valid.

## 1.1.1 — External audit fixes (round 5)

From an independent audit of the packaged v1.1.0:

- **Installer manifest + scoped uninstall** (P1): foreign dirs are never
  wiped; `--uninstall --agent X` is scoped to X; `--force` overrides
  explicitly; missing-value guards on --home/--dest/--agent.
- **new_mod.py sidecar protection** (P1): refuses when the .mod sidecar
  already exists (it previously only checked the mod directory).
- **find.py real line numbers** (P2): character/scripted/decision records
  report actual file lines (previously 0 or wrapper-truncated).
- **version_diff changed records** (P2): same-name records with changed
  scopes/description now reported with field-level old/new diffs.
- **SECURITY.md**: accurate write-behavior breakdown by command category
  (replaces the overly broad "won't modify outside mod repo" claim).
- **compat test hermetic** (P2): uses the fake game fixture instead of
  the local install.
- **focus_map HTML XSS fix**: mod_dir.name and unreachable list are
  html.escape'd.
- **Pyflakes clean**: unused imports/vars/f-strings removed across all
  Python files.
- **docs/MCP.md**: path-scope note added.
- **Metadata gameVersion synced to 1.19.5.0.**

## 1.1.0 — Re-verified against 1.19.5.0 + audit fixes

- Game updated to 1.19.5.0 — stale_check caught it (the tool working as
  designed). Data re-extracted; version_diff reports identical script
  surface (+0/-0), so all 193 claims remain valid. SKILL stamp updated.
- Audit fixes: installer manifest ownership (foreign dirs never wiped;
  scoped `--uninstall --agent X`), new_mod sidecar overwrite refusal,
  find.py real line numbers, version_diff changed-record detection,
  SECURITY.md write-behavior breakdown, compat hermetic test, command
  path standardization, README_tr sync.
- Register 193 claims; 27 references; 14 tools + MCP.

## 0.35.0 — Balance Lab + Automated Playtester

- `scripts/balance_lab.py`: static per-country strength snapshot from
  history files (ownership, buildings, manpower) + starting ideas and
  capital per country — comparative JSON/markdown with the honesty note
  that it does not simulate gameplay.
- `scripts/playtest.py`: structured in-game test definitions. `run`
  prints pre-checks + the in-game checklist; `evaluate` grades the
  baseline/after error-log diff against each test's gates and writes a
  results file. The user launches the game; "game started" is never a
  pass.

## 0.34.0 — Mod Architect core (project memory + consistency checker)

From the owner's planning notes — the feasible core of the "Mod
Architect": a JSON project memory tracking the mod's scenario (countries
with relations, characters with birth dates, chronological timeline
entries, content registry with dependencies) plus a consistency checker
that detects events before a participant's birth, one-way alliances,
undefined participants and undefined content dependencies. The
multi-agent "AI team" roles are documented as a working agreement inside
the skill rather than a runtime system (agents orchestrate themselves).

Mutation-verified: the birth-contradiction rule's test fails when the
rule is disabled.

## 0.33.0 — Compatibility Lab + texture file rule

- `scripts/compat.py` (Compatibility Lab): cross-mod conflict report —
  identifier collisions (events/focuses/ideas/decisions/characters/
  scripted), 2+-mod vanilla file shadows (playset fights), localisation
  key collisions. JSON + text output; vanilla-aware (base-game
  definitions are not cross-mod collisions).
- Validator rule `missing-texture-file`: texturefile entries in mod .gfx
  must exist in mod or game gfx (game-dir aware; a missing texture FILE
  logs in error.log, unlike a missing sprite name which is silent).
- Register 191 claims; tools 14 + compat.

## 0.32.0 — Focus Tree Studio core (version numbering corrected)

This batch was committed with the message "v0.30.0" in error — the
correct version is 0.32.0 (0.31.0 was the release-readiness audit).

- `scripts/focus_map.py`: focus graph analysis — unreachable focuses,
  prerequisite cycles, broken targets, critical path in points/days,
  offline HTML preview. Real mod: 1299 focuses, 14 unreachable, 609-day
  critical path.
- `examples/broken-cases.md`: broken/fixed teaching pairs for six
  failure classes.
- `control-flow.md`: Basic syntax section.
- AND vs OR prerequisite grammar documented (affects critical path).

## 0.31.0 — Release-readiness audit

Final pre-release audit: all gates green (129 tests + evals + skills-ref
+ installer smokes), version sources consistent (0.30.0), three missing
CHANGELOG entries restored (0.28.0-0.30.0 had silently failed to append —
CRLF replace anchors), README counters corrected against reality (30
references, 6 kits), 13 CLI entry points + bundled validate smoke-tested,
MCP server module load verified, privacy grep clean (no personal paths;
identity files only), largest tracked files are source/docs (no game
data). Release notes draft + owner checklist added:
docs/RELEASE_NOTES_v1.0.0-draft.md.

## 0.30.0 — Broken/fixed teaching pairs + basic syntax

From a competitor's file-level analysis (their broken-cases teaching
format adopted, content written from our own fixtures):

- `examples/broken-cases.md` upgraded from a table to BROKEN + FIXED
  snippet pairs for all six failure classes, each with the exact
  validator finding — the teaching material is now visible to the
  installed skill, not just repo readers.
- `control-flow.md` gained a Basic syntax section (comments, assignment,
  blocks, value types, @aliases, AND/OR/NOT semantics) — grounded in
  vanilla `germany.txt` aliases.
- Register 187 claims.

## 0.29.0 — Performance reference + GEMINI template (from a competitor zip analysis)

- `references/performance.md`: the profiler workflow (`imgui show
  profiler` — command verified in the game's own console documentation),
  the gamestate.hourly/daily/weekly cost hierarchy, mission-hourly cost,
  and the standard optimizations. Unverified profiler UI details are
  labeled, per the claims discipline. Cross-linked from decisions.md and
  the periodic-effect lint.
- `templates/mod-GEMINI.md`: mod-repo template parity for Gemini users.
- INSTALLATION.md: researched platform notes (Copilot repo-level
  `.github/skills/` + native `.claude/skills`/`.agents/skills` reading;
  Codex `.codex/skills` scanning caveat with the symlink workaround).
- Register 186 claims.

## 0.28.0 — Deepening pass 2 + loc_sync

- Six medium-depth references deepened with vanilla grounding: rule token
  census (fixed engine list), portrait system correction (sprites in
  interface/_leader_portraits.gfx, DDS in gfx/leaders/<TAG>/), entity
  system (gfx/entities/*.asset, resolution order), MIO policies,
  special-projects specialization + prototype rewards, mission decision
  grammar.
- `scripts/loc_sync.py`: generates `zz_sync_l_<lang>.yml` translation
  stubs for keys missing in a language — english text prefilled, existing
  translations anywhere in the language folder respected, user files
  never touched, re-runs idempotent. Pairs with loc_report. (Built from
  the real dogfood finding: 213 missing German keys.)
- Register 181 claims; tool count 14.

## 0.27.0 — Production-depth pass on the authoring references

Goal: an AI can write complete content in one pass. Every table below is
a vanilla census, not memory:

- `national-focus.md`: complete FOCUS_FILTER token census (generic vs
  DLC-specific; two vanilla typo tokens documented), shared_focus vs
  joint_focus (distinct keywords, vanilla file counts), offset = pixel
  nudges not grid, text_icon field, focus localisation contract (id IS
  the name key), and an end-to-end branch authoring checklist.
- `decisions.md`: mission grammar (activation + days_mission_timeout +
  timeout_effect + is_good) vs plain-decision grammar.
- `ai-strategy.md`: common/ai_focuses research-weight personas.
- Register 175 claims.

## 0.26.0 — GitHub settings, repo hygiene, platform research

Settings applied via gh CLI:
- Discussions enabled (the issue-template config links there — it was
  dead); delete-branch-on-merge enabled; `game-update` and
  `heuristic-finding` labels created (the issue form referenced a
  non-existent label).

New repo hygiene files:
- `.github/dependabot.yml` (github-actions + pip ecosystems, monthly).
- `.github/CODEOWNERS` (single-maintainer routing).
- `pyproject.toml` (project metadata + pytest config) with a version
  consistency test against metadata.json.

Research (2026-10-31) applied:
- Copilot's repo-level location is `.github/skills/` (personal is
  `~/.copilot/skills`, which we install); Copilot also reads
  `.claude/skills` and `.agents/skills` natively.
- Codex scans `.codex/skills` unreliably and the industry is
  standardizing on `~/.agents/skills` — documented in INSTALLATION.md
  and install.sh.

## 0.25.0 — Read-only MCP server (final roadmap item)

- `mcp-server/hoi4_mcp.py`: MCP server (mcp>=2) exposing 8 read-only
  tools over the tested CLI implementations — validate_mod, doctor,
  find_identifier, event_chain_map, loc_coverage, vanilla_overrides,
  triage_error_log, staleness_check. No mod writes, no game launch, no
  network.
- `docs/MCP.md`: client configuration and security boundaries.
- `requirements-mcp.txt`: optional dependency, kept out of the core
  tooling's zero-dependency stance. CI installs mcp so the server tests
  run there.
- doctor.py refactor: report assembly extracted to `build_report()` for
  MCP reuse.
- This completes the roadmap adopted across all four audit rounds.

## 0.24.0 — Distribution groundwork (no release yet)

- README: "First things to try" prompts, "Asset and legal posture"
  section (no game assets ever committed; extracted locally; competitor
  ideas re-implemented, never copied).
- `templates/mod-AGENTS.md` + `templates/mod-CLAUDE.md`: drop into your
  mod repository so any agent knows the verification rules.
- INSTALLATION.md: Codex one-line install.
- CI `package` job: every push produces a downloadable
  `hoi4-modding-skill` zip artifact (release-ready packaging without a
  release).

## 0.23.0 — Health score, chain map, dogfood lessons, Turkish README

- `doctor.py`: health score (0-100, weighted penalties: errors 8, warnings
  2, duplicate ids 10, overrides 4, loc gaps up to 20) and markdown
  report output (`--out report.md`).
- `scripts/chain_map.py`: event firing graph — which events fire which,
  with dangling-target detection. Real mod: 295 defined events, 34
  undefined targets surfaced.
- `docs/dogfood-lessons.md`: the real-mod failure census and the
  meta-lesson (the game forgives everything except parse errors —
  tooling is the only way to see silent no-ops). Unique content no
  competitor has.
- `README_tr.md`: Turkish README with language link.
- Register 168 claims; tool count 13.

## 0.20.0 — Professional hardening (roadmap items 1-5, 6, 7)

From the fourth audit (four-repo competitive comparison):

- **Installer v2**: `--list`, `--dry-run`, `--update`, `--uninstall` on
  both installers (bash + PowerShell), smoke-tested.
- **`scripts/stale_check.py`**: compares the installed game version
  against the skill's verified stamp; mismatch suggests the version_diff
  migration workflow (exit codes for CI/agents).
- **`references/agent-safety.md`**: workshop content is data not
  instructions, never execute mod content, destructive-operation
  approvals, game actions belong to the user.
- **`tests/test_skill_examples.py`**: automated audit of every reference
  code block — GFX tokens against the real game sprite inventory,
  effect-context statements against the extracted database. Immediately
  caught 4 wrong sprite names in our own references (fixed with real
  names: bop side icons, decision-category icon semantics,
  upgrade-frame base-name semantics, focus icon tier).
- **`scripts/doctor.py`**: one-shot mod health report (validator +
  duplicate ids + vanilla overrides + loc coverage).
- `scripts/find.py --record`: single-record lookup with the official
  description from the extracted database.
- `scripts/doctor.py` + `scripts/stale_check.py` shipped in the skill
  bundle; doctor run on the real mod: 80 errors, 6 duplicate ids, 11
  vanilla overrides, per-language loc gaps in one report.

## 0.19.1 — Loc mismatch fix + audit round 4

- `loc-language-mismatch` fixed: the language is the FIRST folder under
  `localisation/` (subfolders like `english/events/` are normal), files
  directly in `localisation/` are exempt, `replace/` stays excluded.
  False positives on the real mod: 800+ -> 0 (total warnings 942 -> 889).
- Three focus regressions RESTORED (lost in the v0.18.0 test rewrite):
  duplicate-focus-id, relative_position_id overlap exemption, vanilla
  prerequisite — now in test_focus_regressions.py.
- README references bullet: stale "14 references" -> 27 with a coverage
  pointer; ci.yml mangled comment cleaned; coverage.md Uncovered section
  updated (abilities, opinion modifiers, wargoals, occupation laws,
  medals, continuous focus, combat tactics, terrain, autonomous states,
  intelligence agencies now covered).
- Register honesty: the three tool-rule rows are marked "(tool rule)"
  (they live in validator code, not reference text); CHANGELOG of 0.18.0
  overstated "all rows marked" — corrected here rather than rewritten.
- trigger-evals.json now has a schema/consistency test (unique queries,
  both classes present).

## 0.19.0 — Skill content audit

Self-audit of skills/hoi4-modding (structure, contradictions, brace
balance, vanilla spot-checks):

- national-focus.md: stale "`y = 0` is the 1936 column" removed (x =
  column, y = row — neither is a year); stale "no focus kit shipped yet"
  replaced with a pointer to the (existing) focus-kit.
- ideas-and-modifiers.md: `use_list_view` moved to the right home — slot
  blocks live in `common/ideas/*.txt` themselves, not idea_tags (vanilla
  _economic.txt verified).
- Vanilla spot-checks on risky field names: days_re_enable (43 files),
  select_effect (15), noOfFrames (89) — all confirmed; use_list_view
  relocated as above.
- All reference code blocks brace-balanced; kits re-validated 0/0 with
  the real game dir.

## 0.18.0 — Audit-fix round 3

- Validator: `offset` blocks no longer corrupt focus grid positions
  (overlap detection was missing real collisions); conditional
  `desc = { text = ... }` loc refs now checked (512 vanilla uses);
  localisation hygiene rules added (`loc-language-mismatch`,
  `duplicate-loc-key`) — the real dogfood mod surfaced 833 genuine
  duplicate loc keys.
- `new_mod.py` moved into the installed skill bundle (last tool living
  outside it); repo-root wrapper added.
- Claims: all 158 rows are now marked in the skill text (0 unused);
  `[unverified]` tagging complete including alphabetical-load-order.
- Docs: README references count corrected (14 -> 27) and derived note for
  the tested Python version; SKILL.md Known gaps rewritten (points to
  docs/coverage.md); CI `pull_request` trigger REMOVED — the workflow
  runs on a self-hosted runner and foreign PR code must never execute on
  the maintainer's machine; dev deps pinned in CI
  (requirements-dev.txt + skills-ref==0.1.1).
- Register rows added for the three new tool rules.

## 0.17.0 — Deepest static kit verification + peace AI

- All three kits passed the deepest static verification possible without
  launching the game: statement names vs the extracted effects/triggers
  database, sprites vs the real interface+dlc gfx inventory, namespaces,
  focus rules, loc BOM — 0 errors, 0 warnings each. Recorded in every
  kit's verification.json (`static_verified_against: 1.19.4.1`).
- peace-conference.md completed with AI peace desires (`ai_peace/`):
  summed desires, percentage semantics, same pc_* trigger caveat.
- CI: `workflow_dispatch` added — a manual run is possible the moment the
  account's billing issue is resolved. (Note: the CI failures are purely
  billing — GitHub never starts the jobs.)

## 0.16.0 — Special projects, map orientation, abilities

- `references/special-projects.md`: grounded in the game's own
  `special_projects_documentation.md` (13 vanilla files); loc/icon
  fallback chain like MIOs, mandatory project types.
- `references/map-modding.md`: HIGH-RISK orientation for the `map/`
  folder — load-bearing files table, risk tiers, limited verification.
  Errors here crash at startup; the game is the only oracle.
- characters.md gained unit-leader abilities; operations.md gained
  agency upgrades (both vanilla-grounded).
- Coverage: every `common/` system plus the map/ folder now has at least
  an orientation entry. Register 153 claims; 25 references.

## 0.15.0 — Misc systems + eval harness v2

- `references/misc-systems.md`: the remaining single-file systems
  (opinion modifiers, wargoals, occupation laws, continuous focus, medals,
  intelligence agencies, combat tactics, terrain, autonomous states,
  defines-blast-radius). Reference count: 23.
- **Eval harness v2**: `scripts/run_evals.py` + `evals/task-evals.json` —
  each eval = task prompt + mod dir + validator gates (max_errors,
  forbidden_rules). `--self-test` proves the shipped kits satisfy their
  own gates (CI step added); agent mode grades agent output. Deterministic:
  vanilla awareness is opt-in via `--game-dir`.
- Coverage map: every single-file `common/` system is now covered; the
  only remaining uncovered item is `map_modes` (map-adjacent).
- Register 144 claims; 23 references.

## 0.14.0 — Peace conference + small systems

- `references/peace-conference.md`: the FROM/FROM.FROM/FROM.FROM.FROM
  scope contract, multiplied cost modifiers (game doc advises 0.4-3.0),
  pc_* live-conference triggers — grounded in the game's own
  `cost_modifiers/_documentation.md`.
- `references/small-systems.md`: game rules (self-documented format),
  ideologies (family vs sub-ideology), buildings (modifier scope split,
  enable_for_controllers).
- Coverage map: peace_conference, buildings, game_rules, ideologies move
  to covered. Remaining uncovered: intelligence_agencies, names,
  autonomous_states, opinion_modifiers, wargoals, occupation_laws,
  medals, continuous_focus, combat_tactics, terrain, map_modes,
  difficulty_settings, defines.
- Register 134 claims; 22 references.

## 0.13.0 — Core references deepened to production depth

Goal: an AI can write complete, correct code for the five core systems
from a single reference read. Every table below is a vanilla census, not
memory:

- `events.md`: complete event field table (frequency-ranked, 24 fields
  incl. hidden, fire_for_sender, timeout_days, months), conditional
  multi-desc syntax, complete option field set.
- `national-focus.md`: complete focus field table (29 fields with vanilla
  frequencies, incl. will_lead_to_war_with, allow_branch, dynamic,
  enable_automatic_bypass).
- `ideas-and-modifiers.md`: slot-level fields (designer/law slots, ledger,
  politics_tab), full idea body incl. `rule` grants and
  `targeted_modifier`; the "three keyword spaces" (modifiers vs rules vs
  effects) trap documented.
- `localisation.md`: scope-getter census (GetName 289, GetAdjective 241,
  GetLeader 200, GetNameDef 133...) and the two display traps.
- `gfx-and-assets.md`: complete SpriteType fields (noOfFrames icon strips
  + 11-field animation family + effectFile), the £-strip connection.
- Register 126 claims; all references stay under the 400-line limit.

## 0.12.0 — Three 1.14+ systems: BoP, raids, operations

- `references/balance-of-power.md`: bands, sides, static-modifier
  contracts, full effect/trigger surface (verified in extracted JSON).
- `references/raids.md`: category + type databases, icon fallback chain,
  entity resolution order — grounded in the game's own
  `common/raids/_documentation.md`.
- `references/operations.md`: operation fields and the FROM = target
  scope contract.
- Coverage map updated: three systems move to covered; remaining
  uncovered leaders are peace_conference (35 files) then buildings.
- Register 116 claims; 20 references.

## 0.11.0 — Census-driven: units reference + coverage map

- Census of all 94 `common/` systems vs reference coverage (the honest
  gap list, kept as a permanent document).
- `references/units-and-equipment.md`: the biggest uncovered system (296
  vanilla files) — sub_units / equipment types / templates layers,
  grounded in the game's own `units/equipment/_documentation.md` and
  vanilla infantry.txt.
- `docs/coverage.md`: the coverage map itself — contributors pick work
  from the ranked uncovered list (peace_conference, bop, raids next),
  users check before trusting.
- Register 105 claims; 18 references.

## 0.10.0 — Scripted GUI reference, loc coverage tool, focus kit

- `references/scripted-gui.md`: the largest content gap, grounded in the
  game's own `common/scripted_guis/_documentation.md` (context types,
  anchoring, effects/triggers/properties binding) plus a vanilla census.
- `scripts/loc_report.py`: per-language localisation coverage vs english —
  the game falls back silently, so missing translations are invisible.
  On the dogfood mod (5 languages): surfaced 213 missing German keys out
  of 2244. No competitor has this.
- `assets/kits/focus-kit/`: third kit (mutual exclusion + shared
  prerequisite), validator-clean — and the new sprite rule immediately
  caught a nonexistent sprite name in its first draft, then validated
  0/0 against the real game dir.
- SKILL routing updated for all three.

## 0.9.1 — Adopted patterns from a competing skill package (v1.8.0)

Ideas only — no CC BY-SA text or data copied, everything re-implemented in
this repo's tested-tool idiom:

- `scripts/override_audit.py`: inventories every mod file that exactly
  shadows a vanilla file (the full-file-replace breakage vector). Exit 1
  when overrides exist, so agents/CI notice. (Their audit script idea,
  now tested and stdlib.)
- `references/version-migration.md`: the ordered patch-recovery run —
  extract → `version_diff` → override audit → claims re-verification →
  mod validation — using only tools that ship with the skill. (Their
  migration workflow, grounded in our toolchain.)
- Kits now ship `verification.json`: machine-readable record of what was
  verified, by which tool, and an explicit `not_established` list (their
  honesty pattern; CONTRIBUTING now requires it for new kits).
- README documents why plain CLIs instead of an MCP server.

Deliberately NOT adopted: GUI-shader references (niche, deferred to the
scripted-GUI reference), runtime-test consent gating (our
proportionate-verification + never-simulate rules already cover it).

## 0.9.0 — Silent-failure rules

Three validator rules targeting behaviors the game ignores WITHOUT an
error (calibrated on vanilla + a real 19k-line mod; zero false positives):

- `unknown-modifier-name`: keys inside idea/dynamic-modifier/MIO modifier
  blocks checked against the extracted modifiers database, with template
  matching (`<Ideology>_drift` → `communism_drift`). Weight-grammar blocks
  (ai_will_do/ai_chance/mtth, tree country factors) are excluded.
- `unknown-sprite`: icon/picture/background GFX references must be declared
  in some mod or vanilla .gfx (interface + dlc scanned). Found 18 real
  dangling sprites in the dogfood mod.
- `unknown-on-action`: mod on_action hooks must exist in the vanilla hook
  list — a misspelled hook never fires, silently.
- Wrapper CLIs (`python tools/*.py`) now forward to the skill
  implementations correctly (regression: wrappers ran but never invoked
  main).
- `docs/cwtools.md`: CWTools documented as the complementary deep
  validator, with maintenance status (action stale since 2023-03) and an
  optional CI recipe.

## 0.8.0 — Competitive gap pass: searcher, migration, adapters

Gap analysis against three competing agent-skill packages — everything
adopted is re-implemented in this repo's idiom (tools with tests +
verification built in), nothing copied:

- `scripts/find.py`: identifier indexer — events, focuses, ideas,
  decisions, categories, scripted effects/triggers, characters, across
  mod + vanilla. `find <pattern>`, `--duplicates`, `--json`, exit codes.
  (Replaces six "searcher" skills and a competitor's identifier-tracing
  MCP tool with one tested CLI.)
- `scripts/version_diff.py`: patch migration — added/removed
  effects/triggers/modifiers between two extracted versions. Feeds the
  `game update` workflow.
- `tools/new_mod.py` now routed in the skill; `new_mod` listed alongside.
- `adapters/` (Cursor `.mdc`, Cline rules) + repo-root `AGENTS.md` and
  `CLAUDE.md`.
- `prompts/`: four task playbooks (event chain, focus branch, error-log
  debug, mod review) — each ends in a mandatory verification step.
- `evals/trigger-evals.json`: skill-trigger regression data.
- `SECURITY.md`: no network, no auto-download, no game assets, no
  prompt-injection acceptance.

## 0.7.0 — Third-audit pass: distribution, scaffolding, broken cases

From the third independent audit (three-project competitive review):

- **Tools now ship inside the skill** (`skills/hoi4-modding/scripts/`) —
  an installed skill can validate mods standalone. Repo-root `tools/`
  became thin compatibility wrappers (imports and CLI keep working).
- **`tools/new_mod.py` scaffold**: descriptor pair, folder tree, BOM'd
  localisation, an event file with `add_namespace` declared — output
  passes the validator out of the box (mutation-tested).
- **Broken-case regression suite** (`tests/fixtures/broken/`): five
  broken minis with expected validator output, plus one documented gap
  (decision placement is not caught yet) that fails loudly when a rule
  starts catching it.
- **`missing-add-namespace` validator rule** (vanilla census: 128/128
  event files declare it) and **`--json`** output for agent/CI reads.
- **SKILL.md working agreement**: first-use discovery, review-vs-modify
  authority boundary, finding classification (definite/probable/
  heuristic/intentional), proportionate verification, response template.
- New references: `symptoms.md` (symptom-first troubleshooting) and
  `control-flow.md` (if/limit, iteration families, random_list, event
  targets, loops) — grounded in the game's script docs and vanilla usage.
  LIOS/FIOS + alphabetical load order documented in mod-structure.md.
- Register honesty: `[unverified]` tags now appear in reference text at
  the 9 unverified claim sites (93 claims total).
- Audit items REJECTED with evidence: `common/static_modifiers/` folder
  does not exist (static modifiers live in `common/modifiers/`);
  `>=`/`<=` comparison operators are not used anywhere in vanilla
  common/ scripts (no rule added).

## 0.6.0 — Owner-audit fix pass

The owner ran an independent audit; every factual finding was re-verified
against the vanilla game files before acting. 11 of 12 P0 findings confirmed
and fixed; one REJECTED (HOI4 scripted effects have no `$ARG$` parameter
syntax — that is CK3/Stellaris; vanilla `common/scripted_effects/` contains
zero `$`).

Content corrections (all now vanilla-sourced in the claims register):
- Decision `cost` defaults to political power; command-power decisions use
  `custom_cost_trigger`/`custom_cost_text` (BEL.txt pattern).
- Focus `cost` is points (define `FOCUS_POINT_DAYS = 7` — one point is a
  week, not a day); tree selection uses `factor = 0` + per-tag modifiers.
- Loc icons are `£token` (never `@icon!`); dynamic values `$var$`;
  language folder is `simp_chinese`; scripted loc roots at `defined_text`.
- `change_variable` does not exist → `subtract_from_variable`; static
  modifiers live in `common/modifiers/` (modifier_definitions declares
  custom types); event files declare namespaces with `add_namespace`.
- Decision kit rewritten: decisions embedded in the category block
  (vanilla AFG.txt pattern); event kit declares `add_namespace`.

Tool fixes (audit P1):
- `duplicate-focus-id` rule added (the game silently keeps one copy).
- `focus-position-overlap` no longer fires for `relative_position_id`
  focuses (43 false positives removed on the real mod).
- Focus prerequisites are vanilla-aware when the game dir is provided.
- `error_triage --against` now exits 1 on net regressions (CI gate) and
  reports improvements on a clean current log instead of swallowing them;
  new classes: `parse-error`, `unknown-modifier`.
- Event duplicate-id scan is O(n) (was O(n²) per header) and covers
  `events/**` consistently with the statement-name check.

Honesty engineering (audit P2):
- Claims register marks `**unverified**` rows explicitly (11) with a
  reader-facing note; doubled CLAIM markers deduplicated.
- One rejected audit finding is documented here so it stays rejected.

## 0.5.2 — Portability and robustness

- `find_game_dir()` knows Linux (`~/.steam/steam`, `~/.local/share/Steam`)
  and macOS (`~/Library/Application Support/Steam`) library layouts, not
  just Windows — first existing candidate wins.
- Escaped quotes (`\"`) inside strings are string content, not closers —
  vanilla division strings contain nested `\"...\"`.
- `extract`/parser tolerate malformed bytes (`errors="replace"`) instead
  of aborting with a traceback.
- Statement scan uses a single running-depth pass (was O(body²) counting).
- CI: pip cache, concurrency group, read-only permissions.

## 0.5.1 — Audit fix pass

From the whole-project audit (fresh reviewer, 7 dimensions):

- `_EVENT_ID_RE` rewritten: header + balanced-body scan at depth 0, so
  `id =` after nested blocks is found and firing effects inside options
  stay excluded; `events/**` subdirectories now scanned for duplicates,
  loc refs and vanilla overrides.
- `--data` pointing nowhere exits 2 with a clear message; a bad explicit
  `--game-dir` warns on stderr instead of silently disabling checks.
- install.ps1 now smoke-tested (pytest + Windows CI leg); installer
  messages moved to stdout; idempotency pinned.
- Vacuous vanilla-focus test replaced with a real pin (fake_game focus
  tree; garbage ids still flagged).
- README claim count now derived from the register by a test (cannot
  drift); register 72 → 81 rows; 8 previously unmarked behavioral claims
  in references now carry CLAIM markers.
- national-focus.md no longer overstates validator focus-id coverage;
  garbled `text_icon` sentence fixed; SKILL.md claims-register link and
  tool-availability wording corrected for installed copies.

## 0.5.0 — Data-aware validation

- `validate.py --data <extracted_dir>`: statement names in effect contexts
  checked against the extracted effect/trigger databases (warnings-only,
  depth-1 scan to respect effect argument schemas).
- `has_completed_focus` targets checked against mod + vanilla focus trees
  (game-dir aware). Vanilla scripted effect names count as known.
- Calibration on a real 19k-line mod: naive scan 11,541 false positives →
  134 meaningful warnings after depth-1 + vanilla-name fixes; found real
  dangling scripted-effect calls.
- New guard: splice bug fixed where cut sub-blocks left stray braces that
  corrupted depth counting.

## 0.4.1 — Focus-tree rules, repo polish

- Validator v2 focus rules (grounded in the claims register):
  `missing-focus-prerequisite` (error), `unidirectional-mutual-exclusive`
  (warning — vanilla declares both sides), `focus-position-overlap`
  (warning). Focus line numbers verified against a real 9-file tree.
- GitHub: repo description + topics set; PR template with claim-
  verification table; `game update` issue form for patch-drift reports.
- Note: CI failures on 2026-10-30 were account billing (jobs never
  started), not test failures.

## 0.4.0 — Install, CI, tutorial

- `install.sh` / `install.ps1` / `install.cmd`: multi-agent skill install
  with detection, `--agent`, `--dest`, `--home` overrides; POSIX smoke
  test in the suite.
- CI: pytest on Linux + Windows, install smoke, skills-ref frontmatter
  validation.
- Docs: INSTALLATION.md, CONTRIBUTING.md (fork/PR + claim-grounding
  rules), docs/tutorial.md (zero → verified event).
- Validator: fixed false duplicate-event-id when a firing
  `country_event` effect appears inside an option (brace-depth check).

## 0.3.0 — Full reference coverage

- 10 new references: ideas & modifiers, decisions, characters, MIO,
  variables & scripting, localisation, gfx & assets, AI strategy, tech
  tree, map/states/history — all grounded in the game's own docs and
  vanilla files.
- Claims register: 22 → 71 sourced claims.
- New guard test: every reference must appear in the SKILL.md routing
  table.
- Validator: fixed quote-masking false positives (unbalanced-quotes);
  duplicate-event-id now reports the id line, not the block start.

## 0.2.0 — Skill core

- `skills/hoi4-modding/`: Agent-Skills-compliant router (core rules,
  evidence lanes, verification loop, routing table).
- 4 references (events, national-focus, mod-structure,
  debugging-and-logs), claims register seeded, event & decision kits.
- Validator gained base-game awareness (vanilla loc keys accepted,
  vanilla event re-definition downgraded to warning).

## 0.1.0 — Tools

- `tools/pdx_doc_parser.py`: parser for the game's machine-generated
  `documentation/*.md`.
- `tools/extract.py`: version-stamped JSON extraction from the local
  game install.
- `tools/validate.py`: static mod lint (braces/quotes, duplicate ids,
  missing loc keys).
- `tools/error_triage.py`: error.log parse, classify, diff.
- Dogfooded against HOI4 1.19.4.1 and a real hand-made mod.
