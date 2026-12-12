---
name: hoi4-ideation
description: >
  Find and sharpen Hearts of Iron IV mod ideas before any code is written:
  ground candidate concepts in the real game data on the player's machine
  (extracted effects/triggers/modifiers, the common/ directory index, and
  the claims register), use game systems that actually exist as slots
  (national focus trees, decisions, MIOs, special projects, Balance of
  Power, raids, intelligence operations), triage scope for a first
  release, differentiate from popular Workshop mods, and produce 2-3
  candidate concepts with effort and risk estimates in a worksheet. Use
  when the user asks what to build, wants mod ideas, is stuck choosing a
  country/system/theme, or has a vague concept to sharpen. Not for
  writing mod script or debugging code (use hoi4-modding), and not for
  turning a chosen concept into a milestone plan (use hoi4-planning).
license: MIT
compatibility: >
  Works with the sibling hoi4-modding skill in this bundle (its
  references and tools are pointed at, never duplicated). Best with the
  extracted data set from scripts/extract.py (Python 3.10+); without it,
  ideas are marked [unverified] against the installed game version.
metadata:
  game-version-verified: "1.20.2.0"
  verified-on: "2026-12-12"
---

# HOI4 Ideation Skill

Find a mod idea that (a) the game can actually express, (b) a first
release can actually carry, and (c) is not a copy of something the
Workshop already has. This skill ends with **2-3 candidate concepts**,
each with an effort/risk estimate — never with code. Implementation
belongs to `hoi4-modding`; turning the chosen concept into milestones
belongs to `hoi4-planning`.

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

## Honesty rule (always apply)

**No gameplay claim without a source or an `[unverified]` label.** Every
statement below about what a system does, which effects/triggers exist,
or what a Workshop mod contains is either (1) checked against the local
game data named under "Grounding inputs", (2) carried by a
`CLAIM(<id>)` marker that resolves in the claims register, or (3)
explicitly tagged `[unverified]`. Effort/risk numbers are labelled
`heuristic`. Do not invent effect names, system fields, or competitor
features to make an idea look feasible.

## Grounding inputs (read before ideating)

1. **Extracted per-version data** — `extracted/<version>/*.json`
   (effects, triggers, modifiers) produced by the sibling skill's
   `scripts/extract.py`. This is the authoritative name list for the
   installed patch; memory goes stale every patch. Check that a name an
   idea depends on exists (`scripts/find.py --record <name> --data
   extracted/<version>`), and say when you could not check.
2. **Directory index** — [../hoi4-modding/references/common-directory-index.md](../hoi4-modding/references/common-directory-index.md):
   every `common/` entry with its purpose in one line. Use it to pick
   slots that exist in the current game, not slots remembered from an
   older patch. CLAIM(directory-index-counts)
3. **Claims register** — `docs/claims-register.md` in a repository
   checkout (not bundled with an installed skill). Any hard claim about
   behavior must carry a register row or be labelled `[unverified]`.
4. **Sibling routing** — start from
   [../hoi4-modding/SKILL.md](../hoi4-modding/SKILL.md); its references
   are the domain expert material this skill points into.

## Slots that actually exist (ideation techniques)

Pick a slot first, theme second: the slot decides which effects,
triggers, localisation and AI work the idea will need. The techniques
below are prompts for generating variants; the sibling reference is
where feasibility is confirmed — do not assert system semantics from
this table alone.

| Slot | Ideation technique (vary one axis at a time) | Confirm feasibility in |
|---|---|---|
| National focus tree | New branch for a tag, alternate path, or shared tree: vary country, ideology entry point, or completion chain | [national-focus.md](../hoi4-modding/references/national-focus.md) |
| Decisions | Timed/one-shot actions, missions, category politics: vary cost, cooldown, or target scope | [decisions.md](../hoi4-modding/references/decisions.md) |
| MIOs (design companies) | New company, trait/policy angle, research-category niche: vary equipment type or research bonus theme | [mio.md](../hoi4-modding/references/mio.md) |
| Special projects | Project type + specialization/prototype angle: vary research facility, prerequisites, or reward type | [special-projects.md](../hoi4-modding/references/special-projects.md) |
| Balance of Power | Two-sided tug-of-war with bands and static modifiers: vary the sides, band thresholds, or trigger events | [balance-of-power.md](../hoi4-modding/references/balance-of-power.md) |
| Raids | Air/naval/land strike definitions: vary category, target type, or success conditions | [raids.md](../hoi4-modding/references/raids.md) |
| Intelligence operations | Agency operation phase chains: vary operation, token, or target country pool | [operations.md](../hoi4-modding/references/operations.md) |
| Ideas / national spirits | New spirit, law slot, or designer-style idea set: vary modifier theme or availability window | [ideas-and-modifiers.md](../hoi4-modding/references/ideas-and-modifiers.md) |
| Events | News/country/state/unit-leader event chains: vary trigger, options, or follow-up chain | [events.md](../hoi4-modding/references/events.md) |
| Characters and AI | Leaders/advisors/commanders, ai_strategy plans: vary role, ideology, or strategy weights | [characters.md](../hoi4-modding/references/characters.md), [ai-strategy.md](../hoi4-modding/references/ai-strategy.md) |

Deeper per-slot variant prompts:
[references/slot-playbook.md](references/slot-playbook.md).

## Workflow

1. **State the constraint set.** Country/tag or region, theme/franchise
   (if any), single-player vs AI-driven, historical vs alt-history,
   single release vs ongoing project. these bounds are the user's —
   ask once, do not assume.
2. **Check the data exists.** Run/confirm `extract.py`; note the
   version under `extracted/<version>/`. If it is missing, offer to run
   it and mark every feasibility statement `[unverified]` until then.
3. **Generate variants per slot.** For each plausible slot, produce
   2-4 variants by varying exactly one axis (country, entry condition,
   scope, cost, target). Keep variants that name a real system; drop
   any variant whose core mechanic needs an effect/trigger/modifier
   that is absent from the extracted JSON.
4. **Differentiate.** Compare each surviving variant against the
   popular Workshop mods the user (or a locally installed mod they
   point at) knows: same slot + same theme = crowded, same slot +
   different theme/mechanic = defensible. Verify a local mod with the
   sibling `scripts/compat.py` / `scripts/find.py` instead of guessing
   its contents. Never claim "no mod does X" from memory — label it
   `[unverified]` or scope it to "among the mods checked".
5. **Scope-triage for a first release.** Apply the triage below; cut
   ideas down to the smallest slice that is playable end to end.
6. **Fill the worksheet.** Output 2-3 candidate concepts in the
   worksheet format below, with effort/risk estimates. Hand the chosen
   one to `hoi4-planning`; do not start writing mod files here.

## Scope triage (what a first release can carry)

Estimate effort by the drivers you can count, not by enthusiasm:

| Driver | Cheap end | Expensive end |
|---|---|---|
| Files touched | 1-2 new additive files in `common/` | whole-file vanilla replacements, `map/` edits |
| Localisation keys | tens | hundreds (every event/focus/idea needs keys) |
| Art | reuse vanilla sprites | custom portraits, icons, `.gui` layouts |
| AI behaviour | none (player-only) | `ai_strategy`, plans, BoP AI weights |
| History/state edits | none | new tags, states, bookmarks |
| Runtime-only behaviour | plain effects | scripted GUI, operations phases, special projects |

`heuristic` rules of thumb: one slot + one country + no new art is a
first-release-sized idea; two slots or custom art pushes the cut line
into release 1.1. An idea that needs a whole-file replacement of a
vanilla file carries patch-breakage risk — prefer additive filenames
(see sibling [mod-structure.md](../hoi4-modding/references/mod-structure.md)).

## Ideation worksheet (ends in 2-3 candidates)

Copy this block per candidate concept; the final table is the deliverable.

```text
Concept <n>: <one-line pitch>
  Slot(s): <focus tree | decisions | MIO | ...>   Tag/region: <...>
  Player fantasy: <what the player does differently, one sentence>
  Core loop: <trigger -> choice -> effect -> follow-up>
  Names checked: <effect/trigger/modifier names verified in
                  extracted/<version>/*.json, or [unverified]>
  Differentiation: <closest known Workshop mod(s) and the difference,
                    or [unverified] + what was actually checked>
  First-release slice: <the smallest playable version>
  Cut list: <explicitly deferred to later releases>
  Effort (heuristic): S/M/L + main driver (loc? art? AI?)
  Risk: <scope creep | patch breakage | override | loc load |
         save compatibility> + mitigation
```

| # | Concept | Slot | Effort | Risk | Why it survives triage |
|---|---|---|---|---|---|
| 1 | … | … | S/M/L | … | … |
| 2 | … | … | S/M/L | … | … |
| 3 | … | … | S/M/L | … | … |

Score each candidate S/M/L for effort and name the single biggest risk;
a candidate with no named risk is a candidate whose risks were not
looked for. Recommend one, with the reason, and stop — planning is the
next skill's job.

## Routing table

| Need | Read |
|---|---|
| Variant prompts per slot (focuses, decisions, MIOs, special projects, BoP, raids, operations, ideas/events, characters/AI) | [references/slot-playbook.md](references/slot-playbook.md) |
| What `common/<x>` holds; does this system exist in 1.20+ | [../hoi4-modding/references/common-directory-index.md](../hoi4-modding/references/common-directory-index.md) |
| Whether an effect/trigger/modifier name exists in the installed patch | `../hoi4-modding/scripts/find.py --record <name> --data extracted/<version>` (after `../hoi4-modding/scripts/extract.py`) |
| System semantics before promising them in a concept | the sibling reference named in the slot table above |
| Writing the actual mod files | sibling skill: [../hoi4-modding/SKILL.md](../hoi4-modding/SKILL.md) |
| Turning the chosen concept into milestones | sibling skill: [../hoi4-planning/SKILL.md](../hoi4-planning/SKILL.md) |

## Known gaps (honesty)

- This skill holds no embedded effect/trigger/modifier lists; without
  running `extract.py` every feasibility claim is `[unverified]`.
- Workshop differentiation is only as good as the mods actually checked
  locally or named by the user; "not done anywhere" is never claimed.
- Effort/risk estimates are `heuristic`, derived from file/loc/art
  drivers — they are not measured against a completed mod.
- Theme/franchise ideas involving IP, real-world politics, or
  historical persons: this skill checks game feasibility only, not
  rights or taste; say so when relevant.
