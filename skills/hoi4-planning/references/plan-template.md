# Plan template — HOI4 mod

Copy this file into the mod's repository (e.g. `docs/PLAN.md`) and fill
every section. Conventions follow the bundle's planning skill and
`docs/CONTRIBUTING.md`: checkboxes stay verifiable, every hard claim is
grounded or marked `[unverified]`, tools are named with exact CLIs, and
nothing game-derived is committed.

---

# Plan: <mod title>

- Game version checked against: `extracted/<version>/` (run date:
  <YYYY-MM-DD>)
- Concept source: <ideation worksheet / user decision>
- Namespace / id prefix: `<prefix>`

## Concept (one paragraph)

<What the player experiences that is new; the slot(s) used; the
tag/region. No implementation detail yet.>

## First-release slice

<The smallest playable version: one slice, one end-to-end loop.>

## Cut list (explicitly later)

- [ ] <Deferred idea 1> — reason: <size / risk / art>
- [ ] <Deferred idea 2> — reason: <…>

## File layout

| Path | Contents | New / extends vanilla |
|---|---|---|
| `<mod>.mod`, `descriptor.mod` | name, tags, `supported_version="1.20.*"` | new |
| `common/national_focus/<file>.txt` | … | new additive file |
| `common/ideas/<file>.txt` | … | new additive file |
| `events/<file>.txt` | … (`add_namespace` declared) | new |
| `localisation/english/<file>.yml` | keys for every new id, UTF-8 BOM | new |
| … | … | … |

Layout rules: additive filenames only unless a whole-file replacement
is deliberate (then list it under Risks and plan an `override_audit`
run); one localisation file per system, created in the same milestone
as the ids it covers; languages in scope: english [+ …].

## Scenario memory (architect.py)

- [ ] `architect.py init --name "<mod>" --project project.json`
- [ ] Countries/characters/timeline/content/relations added as the
      scenario firms up
- [ ] `architect.py check --project project.json` clean at each
      milestone gate from M1 on

## Milestones

### M0 — Skeleton

- Goal: runnable empty mod.
- Files: descriptor pair, folder layout, BOM loc stub (or
  `new_mod.py` output).
- [ ] Create skeleton
- [ ] Exit: `validate.py <mod_dir>` reports no errors

### M1 — <smallest playable slice>

- Goal: <one-line playable loop>.
- Files: <…>
- Identifiers added: <event/focus/idea ids, loc keys>
- Scope notes: <entry scope of each effect block: ROOT/FROM/THIS/PREV>
- [ ] Content written, localisation keys in the same change
- [ ] Exit: `validate.py <mod_dir> --data extracted/<version>` clean
- [ ] Exit: `architect.py check` clean (if scenario memory started)
- [ ] Baseline `error.log` saved before the first test launch

### M2 — <next system, one per milestone>

- Goal: <…>
- Files / identifiers: <…>
- Runtime behaviour to prove: <chain fires, BoP moves, AI uses it>
- [ ] Content written
- [ ] Exit: `validate.py …` clean
- [ ] Playtest definitions written (`playtest.py`); user launches with
      `-debug`; `playtest.py evaluate` grades baseline vs. after logs
- [ ] `error_triage.py --against baseline.log` shows no new errors

### M3 — <last system / polish>

- Goal: <…>; must be removable without breaking M1–M2.
- [ ] Content written
- [ ] Exit: `validate.py …` clean; `doctor.py` health report reviewed
- [ ] Localisation coverage checked (`loc_report.py`); stubs only via
      `loc_sync.py` (`zz_sync_l_<lang>.yml`)

## Verification commands (exact CLIs)

```bash
python tools/validate.py <mod_dir> --data extracted/<version>
python tools/error_triage.py logs/error.log --against baseline.log
python tools/architect.py check --project project.json
python tools/playtest.py evaluate --tests playtests.json \
    --baseline baseline.log --after logs/error.log
python tools/doctor.py <mod_dir>
# as applicable per milestone: focus_map.py, chain_map.py,
# compat.py, override_audit.py, loc_report.py, find.py --duplicates
```

(In an installed-skill layout, substitute `../hoi4-modding/scripts/`
for `tools/`.)

## Risks

| Risk | Specifics for this mod | Mitigation / where verified |
|---|---|---|
| Scope flow | <blocks whose entry scope is not the obvious one> | named in M1 scope notes; lane-1 + playtest |
| Load order / overrides | <any whole-file replacement or `replace_path`> | additive-first; `override_audit.py` before release |
| Localisation BOM | <languages/files> | BOM from creation; `loc-file-encoding` rule in validate |
| Save compatibility `[unverified]` | <new tags/history/bookmarks, if any> | additive content preferred; first playtest watches for it |
| Scope creep | <tempting additions> | cut list above; new ideas become new milestones |
| Patch drift | checked against `extracted/<version>` | new patch: `version_diff.py` + re-validate |
| ID collisions | prefix `<prefix>` | `find.py --duplicates` vs. vanilla + companion mods |

## Definition of done (per release)

- [ ] Every milestone exit criterion met with evidence (name the lane:
      static-only vs. game-verified)
- [ ] No `[unverified]` claim left standing without an owner/date
- [ ] Cut list reviewed: what actually ships in this release?
