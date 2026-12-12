---
name: hoi4-release
description: >
  Take a Hearts of Iron IV mod from "works locally" to a shippable
  release: descriptor pair correctness (descriptor.mod and .mod,
  supported_version for the 1.20+ line, replace_path risks), file
  layout and exclusions (dev scaffolding, extracted game data, local
  logs), versioning and changelog, save-compatibility expectations,
  a pre-release gate built on the bundle's validator/doctor/log
  tools, and post-release triage of user error.log deltas. Use when
  asked to prepare, package, version, or publish a release. Workshop
  upload mechanics that cannot be verified from the game files are
  labelled [unverified]. Not for writing or fixing mod code (use
  hoi4-modding) or for reviewing a candidate (use hoi4-review).
license: MIT
compatibility: >
  Works with the sibling hoi4-modding skill in this bundle (its
  references, folder map and tools are pointed at, never duplicated)
  and with hoi4-review's report as the pre-gate review record. Best
  with the extracted data set from scripts/extract.py (Python 3.10+);
  without it, the gate's name checks are marked [unverified].
metadata:
  game-version-verified: "1.20.2.0"
  verified-on: "2026-12-12"
---

# HOI4 Release Skill

Take a mod that **works locally** to a **shippable release
candidate**: correct descriptors, an honest file list, a version and
changelog entry, a pre-release gate with tool evidence, and a
post-release triage loop for user reports. This skill packages and
gates; it does not write or fix mod code (`hoi4-modding`) and does not
deep-review a candidate (`hoi4-review` — consume its report here).

> **Script surface re-verified against HOI4 1.20+ (currently 1.20.2.0)
> on 2026-12-12; claims-register rows not re-passed on 1.20.2.0** —
> the same stamp as the sibling `hoi4-modding` skill (extract counts,
> `version_diff` +0/-0 and census re-checked; register rows carry over
> from the last full pass). Re-derive current
> data instead of trusting any list here:
>
> ```bash
> python ../hoi4-modding/scripts/extract.py   # from this skill's directory
> ```

## Inputs required (stop and ask if missing)

- The mod folder plus its `.mod` sidecar, and the intended release
  line (e.g. `1.20.*` only, or any tested newer patch).
- The companion mods in the tested playset, if compatibility with
  them will be claimed — otherwise the release claims none.
- The mod repo's changelog (or "start one"), and the version bump for
  this release.
- A baseline `error.log` from before the release branch, if log
  triage is part of the gate (sibling
  [debugging-and-logs.md](../hoi4-modding/references/debugging-and-logs.md)).

## Descriptor correctness

A playable mod is a folder plus a `.mod` file next to it; a second
`descriptor.mod` inside the folder is required for Workshop uploads
CLAIM(descriptor-inside) (full pair walkthrough in sibling
[mod-structure.md](../hoi4-modding/references/mod-structure.md)):

- [ ] `<mod>.mod` sits next to the folder; `path` is relative to the
      user mod directory CLAIM(mod-path-relative). Workshop-hosted
      mods carry `remote_file_id` instead of a local `path` (same
      sibling reference).
- [ ] `descriptor.mod` inside the folder carries the same fields
      (name, tags, `supported_version`, `version`) — no `path`.
- [ ] `supported_version="1.20.*"` for the 1.20+ line (the value the
      sibling `new_mod.py` skeleton generates). A mismatch triggers
      the load-warning screen; the wildcard survives minor patches
      within the line (sibling mod-structure.md). State only lines
      actually tested — widening the claim without a gate run is a
      release defect.
- [ ] `version="…"` bumped for this release and identical in both
      descriptors (the field as shown in the sibling descriptor
      example).

**`replace_path` risks.** `replace_path = "common/…"` makes the game
skip vanilla content in that path entirely CLAIM(replace-path).
Default: none. If the release uses one, the release notes must name
the path and the reason, and warn that mods relying on the skipped
vanilla content break — `heuristic` compat consequence, stated in the
notes rather than discovered by users. Prefer additive filenames
CLAIM(additive-subfolders); inventory every same-path vanilla
replacement with `override_audit.py` and make the inventory match
the changelog.

## What ships, what stays out

Ship the folder-map contents (sibling mod-structure.md folder table,
including `thumbnail.png`) CLAIM(folder-map). Everything in the mod
directory that is **not** in that map needs an explicit keep-reason;
default exclusions:

| Exclude | Why |
|---|---|
| `extracted/<version>/` | game-derived data: extract locally on each machine, never commit or redistribute it (sibling core rule "Never commit game-derived data") |
| `logs/`, `baseline.log`, crash dumps | local run artifacts of your machine, useful for triage, not player content |
| `.git/`, editor backups/temp files | repository/editor scaffolding, not mod content |
| Dev scaffolding inside the mod dir (playtest definitions, broken-case fixtures, planning docs, architect `project.json`) | `heuristic` judgement call — list what you excluded; keep only what players need |
| Generated `zz_sync_l_<lang>.yml` translation stubs | regenerable via the sibling `loc_sync.py`; shipping them is an explicit decision, not a default |

Never ship another mod's files or Workshop content copied into this
mod (redistribution boundary: sibling
[agent-safety.md](../hoi4-modding/references/agent-safety.md) and the
repository README posture). Verify the final list with a directory
listing diffed against the folder map, and paste the shipped top-level
listing into the release notes.

## Versioning and changelog (for the mod)

- Bump the descriptor `version` (both files, in sync) following the
  mod repo's own scheme. Convention used by this bundle's own
  [CHANGELOG.md](../../CHANGELOG.md): new capability = minor bump,
  fixes = patch bump — a `heuristic` adopted here, not a game rule.
- One changelog entry per release: version, date, tested game line,
  added/changed/removed identifiers and files, whole-file replacements
  and any `replace_path`, known issues, and the save-compatibility
  note below. No game-derived data in the changelog (counts and your
  own ids only).
- The changelog version, both descriptor versions, and the release
  artifact name must agree before upload.

## Save-compatibility expectations

`[unverified]` — state expectations, never promises. New tags,
bookmarks, `history/` edits, and `map/` changes can invalidate
existing saves; additive content (new files, new ids) is the
`heuristic` safer default. The release notes must say which of those
categories this release touches, so users can decide whether to start
a new campaign; until a save/load cycle is observed in a game run,
either outcome is labelled `[unverified]`, not asserted.

## Pre-release gate (pass, or waive explicitly in the notes)

Run from the installed sibling skill (in a repository checkout,
substitute `tools/` for `../hoi4-modding/scripts/`):

```bash
python ../hoi4-modding/scripts/extract.py        # if the installed patch moved
python ../hoi4-modding/scripts/stale_check.py    # skill stamp vs installed game
python ../hoi4-modding/scripts/validate.py <mod_dir> --data extracted/<version>
python ../hoi4-modding/scripts/doctor.py --mod <mod_dir> --data extracted/<version>
python ../hoi4-modding/scripts/loc_report.py --mod <mod_dir>
python ../hoi4-modding/scripts/error_triage.py logs/error.log --against baseline.log
# as applicable: chain_map.py --show-undefined, focus_map.py,
# override_audit.py --mod <mod_dir> --game-dir <game>,
# compat.py --mod <a> --mod <b> for every claimed companion mod
```

- [ ] `validate.py` reports **no errors** against the current
      `extracted/<version>`; every warning is either fixed or listed
      in the notes as accepted (e.g. intentional `vanilla-event-override`
      — see `hoi4-review`). Gating warnings too
      (`--fail-on warning`) is a stricter repo policy: adopt it
      explicitly or not at all, and say which you ran.
- [ ] `doctor.py` health report reviewed; no silent degradation
      (doctor warns on stderr when a sub-report fails).
- [ ] Localisation coverage decided (`loc_report.py`); stubs only via
      `loc_sync.py` if shipping them was decided above.
- [ ] Event/focus content shipped: `chain_map.py` shows no dangling
      targets introduced by this release; `focus_map.py` shows no
      newly unreachable focuses.
- [ ] Descriptor pair, `supported_version`, version bump, shipped-file
      listing, and changelog all agree (sections above).
- [ ] **Clean-launch lane:** the user launched with `-debug` on the
      release playset and `error_triage.py --against baseline.log`
      shows no new mod-path error classes. A static-only pass is not
      a release gate for runtime content — label the evidence in the
      notes (`static-only` vs `game-verified`).

Record the exact commands and headline results in the release notes
or PR; "it validates" without output is not evidence.

## Workshop upload (`[unverified]` beyond the sourced subset)

Sourced from the game/repo references: `descriptor.mod` inside the
mod folder is required for Workshop uploads CLAIM(descriptor-inside),
and Workshop-hosted mods carry `remote_file_id` instead of a local
`path` (sibling mod-structure.md). **Everything else about upload
mechanics is `[unverified]` from this repository** — the launcher/
Steam upload UI steps, size or file-count limits, thumbnail
requirements beyond `thumbnail.png` existing in the folder map
CLAIM(folder-map), visibility/review flow, and update propagation.
Confirm those against the launcher/Steam UI on your machine at upload
time and record what you used; do not present remembered UI steps as
verified behaviour.

## Post-release triage (user reports)

1. Collect first: the reporter's full `error.log`, game version,
   playset and load order, and repro steps. A symptom without a log
   is `probable` at best (sibling finding labels).
2. Reproduce with **only this mod enabled** before blaming load order
   (sibling debugging-and-logs.md), then
   `error_triage.py <their.log> --against <your pre-release
   baseline.log>` — only deltas matter; class-level grouping points
   at the file to fix.
3. New-patch breakage reports: re-run `extract.py` +
   `version_diff.py` between extracted versions and re-validate
   (sibling [version-migration.md](../hoi4-modding/references/version-migration.md));
   the `supported_version` claim is re-earned per line, not inherited.
4. Fixes go through the `hoi4-modding` fix lane (on request) and a
   full re-run of the pre-release gate; bump the version and changelog
   — never silently re-upload changed files under the same version
   (`heuristic` release hygiene).

## Routing table

| Need | Read |
|---|---|
| Descriptor pair, folder map, `replace_path`, load order | [../hoi4-modding/references/mod-structure.md](../hoi4-modding/references/mod-structure.md) |
| Evidence lanes and the verification loop | [../hoi4-modding/SKILL.md](../hoi4-modding/SKILL.md) |
| Log triage, baseline/delta method, `-debug` runs | [../hoi4-modding/references/debugging-and-logs.md](../hoi4-modding/references/debugging-and-logs.md) |
| New patch landed after release | [../hoi4-modding/references/version-migration.md](../hoi4-modding/references/version-migration.md) |
| Reviewing a candidate before gating it | sibling skill: [../hoi4-review/SKILL.md](../hoi4-review/SKILL.md) |
| Trust boundaries for workshop/local content | [../hoi4-modding/references/agent-safety.md](../hoi4-modding/references/agent-safety.md) |
| Performance regressions reported after release | [../hoi4-modding/references/performance.md](../hoi4-modding/references/performance.md) |

## Known gaps (honesty)

- Workshop upload mechanics beyond `descriptor-inside` /
  `remote_file_id` are `[unverified]` (see that section) — this skill
  deliberately asserts no Steam UI behaviour.
- Save-compatibility outcomes are `[unverified]` until observed in a
  save/load cycle; the notes state exposure categories only.
- The gate is evidence at the tested version and playset only; a new
  patch reopens it (`stale_check.py` + `version_diff.py` path above).
- This skill does not fix code or deep-review diffs; those belong to
  `hoi4-modding` and `hoi4-review`.
