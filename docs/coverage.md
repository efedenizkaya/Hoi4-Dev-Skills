# Reference coverage map

Honest inventory: every system in the game's `common/` folder (93 vanilla
entries — 94 observed on the measuring install including the known
non-vanilla `msgrdk_achievements.json` leftover; re-census 2026-12-12,
game 1.20.2.1) and whether this skill covers it.
`covered` = a reference file grounds it; `partial` = mentioned inside
another reference; `uncovered` = not documented here yet. This map exists
so contributors can pick work and users can check before trusting.

## Covered

| System | Reference |
|---|---|
| `ai_strategy`, `ai_strategy_plans`, `ai_templates`, `ai_schemes` | [ai-strategy.md](../skills/hoi4-modding/references/ai-strategy.md) |
| `characters` | [characters.md](../skills/hoi4-modding/references/characters.md) |
| `country_tags`, `country_colors` | [map-states-and-history.md](../skills/hoi4-modding/references/map-states-and-history.md) |
| `decisions` | [decisions.md](../skills/hoi4-modding/references/decisions.md) |
| `dynamic_modifiers`, `ideas`, `idea_tags`, `modifier_definitions`, `modifiers` | [ideas-and-modifiers.md](../skills/hoi4-modding/references/ideas-and-modifiers.md) |
| `military_industrial_organization` | [mio.md](../skills/hoi4-modding/references/mio.md) |
| `national_focus` | [national-focus.md](../skills/hoi4-modding/references/national-focus.md) |
| `on_actions`, `scripted_effects`, `scripted_triggers` | [variables-and-scripting.md](../skills/hoi4-modding/references/variables-and-scripting.md) |
| `script_constants/`, `script_enums.txt` | [variables-and-scripting.md](../skills/hoi4-modding/references/variables-and-scripting.md) |
| `scripted_guis` | [scripted-gui.md](../skills/hoi4-modding/references/scripted-gui.md) |
| `scripted_localisation` | [localisation.md](../skills/hoi4-modding/references/localisation.md) |
| `technologies`, `technology_tags`, `land_doctrines` | [tech-tree.md](../skills/hoi4-modding/references/tech-tree.md) |
| `units` (sub_units + equipment, 298 files @1.20.2) | [units-and-equipment.md](../skills/hoi4-modding/references/units-and-equipment.md) |
| `bop` (Balance of Power) | [balance-of-power.md](../skills/hoi4-modding/references/balance-of-power.md) |
| `raids` | [raids.md](../skills/hoi4-modding/references/raids.md) |
| `operations` | [operations.md](../skills/hoi4-modding/references/operations.md) |
| `peace_conference` (37 files @1.20.2) | [peace-conference.md](../skills/hoi4-modding/references/peace-conference.md) |
| `game_rules`, `ideologies`, `buildings` | [small-systems.md](../skills/hoi4-modding/references/small-systems.md) |
| `bookmarks`, `names`, `difficulty_settings`, `map_modes` | [small-systems.md](../skills/hoi4-modding/references/small-systems.md) |
| `special_projects` (17 files @1.20.2) | [special-projects.md](../skills/hoi4-modding/references/special-projects.md) |
| `map/` (high-risk orientation) | [map-modding.md](../skills/hoi4-modding/references/map-modding.md) |
| `ai_focuses` (research-weight personas) | [ai-strategy.md](../skills/hoi4-modding/references/ai-strategy.md) |
| `.mod` descriptors, load order, overrides | [mod-structure.md](../skills/hoi4-modding/references/mod-structure.md) |
| debugging, `-debug`, logs | [debugging-and-logs.md](../skills/hoi4-modding/references/debugging-and-logs.md) |
| control flow, iteration, event targets | [control-flow.md](../skills/hoi4-modding/references/control-flow.md) |
| symptom-first triage | [symptoms.md](../skills/hoi4-modding/references/symptoms.md) |
| `scripted_diplomatic_actions/` | [common-script-systems-a.md](../skills/hoi4-modding/references/common-script-systems-a.md) |
| `resistance_activity/` | [common-script-systems-a.md](../skills/hoi4-modding/references/common-script-systems-a.md) |
| `resistance_compliance_modifiers/` | [common-script-systems-a.md](../skills/hoi4-modding/references/common-script-systems-a.md) |
| `country_tag_aliases/` | [common-script-systems-a.md](../skills/hoi4-modding/references/common-script-systems-a.md) |
| `technology_sharing/` | [common-script-systems-a.md](../skills/hoi4-modding/references/common-script-systems-a.md) |
| `scorers/` | [common-script-systems-b.md](../skills/hoi4-modding/references/common-script-systems-b.md) |
| `operation_phases/` | [common-script-systems-b.md](../skills/hoi4-modding/references/common-script-systems-b.md) |
| `operation_tokens/` | [common-script-systems-b.md](../skills/hoi4-modding/references/common-script-systems-b.md) |
| `strategic_locations/` | [common-script-systems-b.md](../skills/hoi4-modding/references/common-script-systems-b.md) |
| `scientist_traits/` | [common-script-systems-b.md](../skills/hoi4-modding/references/common-script-systems-b.md) |
| `acclimatation.txt` | [common-script-systems-b.md](../skills/hoi4-modding/references/common-script-systems-b.md) |
| `ai_areas/` | [common-ai-and-world.md](../skills/hoi4-modding/references/common-ai-and-world.md) |
| `ai_equipment/` | [common-ai-and-world.md](../skills/hoi4-modding/references/common-ai-and-world.md) |
| `ai_faction_theaters/` | [common-ai-and-world.md](../skills/hoi4-modding/references/common-ai-and-world.md) |
| `ai_navy/` | [common-ai-and-world.md](../skills/hoi4-modding/references/common-ai-and-world.md) |
| `ai_attitudes.txt` | [common-ai-and-world.md](../skills/hoi4-modding/references/common-ai-and-world.md) |
| `ai_personalities.txt` | [common-ai-and-world.md](../skills/hoi4-modding/references/common-ai-and-world.md) |
| `aces/` | [common-ai-and-world.md](../skills/hoi4-modding/references/common-ai-and-world.md) |
| `weather.txt` | [common-ai-and-world.md](../skills/hoi4-modding/references/common-ai-and-world.md) |
| `factions/` | [common-ai-and-world.md](../skills/hoi4-modding/references/common-ai-and-world.md) |
| `resources/` | [common-ai-and-world.md](../skills/hoi4-modding/references/common-ai-and-world.md) |
| `timed_activities/` | [common-ai-and-world.md](../skills/hoi4-modding/references/common-ai-and-world.md) |

## Partial (mentioned inside other references)

- `state_category`, `defines` (referenced where relevant)
- `equipment_groups` (referenced from MIO/units pages)
- `country_leader` (folded into characters.md)

The 17 systems below were part of the former 39-system gap census; each
batch marked them `partial` (orientation/reference text exists, but the
underlying grammar or consumer is empty, comment-only, or unproven in
vanilla — see the linked reference):

| System | Reference |
|---|---|
| `triggered_modifiers.txt` | [common-script-systems-a.md](../skills/hoi4-modding/references/common-script-systems-a.md) |
| `event_modifiers.txt` | [common-script-systems-a.md](../skills/hoi4-modding/references/common-script-systems-a.md) |
| `mtth/` | [common-script-systems-b.md](../skills/hoi4-modding/references/common-script-systems-b.md) |
| `frontend/` | [cosmetic-and-ui-systems.md](../skills/hoi4-modding/references/cosmetic-and-ui-systems.md) |
| `profile_backgrounds/` | [cosmetic-and-ui-systems.md](../skills/hoi4-modding/references/cosmetic-and-ui-systems.md) |
| `profile_pictures/` | [cosmetic-and-ui-systems.md](../skills/hoi4-modding/references/cosmetic-and-ui-systems.md) |
| `collections/` | [cosmetic-and-ui-systems.md](../skills/hoi4-modding/references/cosmetic-and-ui-systems.md) |
| `ribbons/` | [cosmetic-and-ui-systems.md](../skills/hoi4-modding/references/cosmetic-and-ui-systems.md) |
| `unit_medals/` | [cosmetic-and-ui-systems.md](../skills/hoi4-modding/references/cosmetic-and-ui-systems.md) |
| `focus_inlay_windows/` | [cosmetic-and-ui-systems.md](../skills/hoi4-modding/references/cosmetic-and-ui-systems.md) |
| `unit_tags/` | [cosmetic-and-ui-systems-b.md](../skills/hoi4-modding/references/cosmetic-and-ui-systems-b.md) |
| `generation/` | [cosmetic-and-ui-systems-b.md](../skills/hoi4-modding/references/cosmetic-and-ui-systems-b.md) |
| `region_colors.txt` | [cosmetic-and-ui-systems-b.md](../skills/hoi4-modding/references/cosmetic-and-ui-systems-b.md) |
| `graphicalculturetype.txt` | [cosmetic-and-ui-systems-b.md](../skills/hoi4-modding/references/cosmetic-and-ui-systems-b.md) |
| `alerts.txt` | [cosmetic-and-ui-systems-b.md](../skills/hoi4-modding/references/cosmetic-and-ui-systems-b.md) |
| `achievements.txt` | [cosmetic-and-ui-systems-b.md](../skills/hoi4-modding/references/cosmetic-and-ui-systems-b.md) |
| `synchronized_dynamic_tokens/` | [cosmetic-and-ui-systems-b.md](../skills/hoi4-modding/references/cosmetic-and-ui-systems-b.md) |

`defines` stays partial (blast-radius warning in
[misc-systems.md](../skills/hoi4-modding/references/misc-systems.md)).

## Uncovered (1.20.2.1 census: 0 systems)

The former 39 systems with no reference text — counted as the rows tagged
`gap (script)`, `gap (AI)` or `gap (cos)` in
[common-directory-index.md](../skills/hoi4-modding/references/common-directory-index.md)
(19 script + 6 AI + 14 cosmetic) — now all have reference text: 22 are
covered (see the Covered table) and 17 are partial (see above). No
`common/` system from the 1.20.2.1 census remains uncovered; 0 systems are
left. The index of every entry, covered or not, lives in
[common-directory-index.md](../skills/hoi4-modding/references/common-directory-index.md).

Not vanilla: one install in the wild carried `msgrdk_achievements.json` —
a third-party leftover. Never document from it; it is counted in the
observed 94 only as a known non-vanilla file, not in the 93 vanilla
entries.

Non-`common` surfaces are not part of this census and remain as before:
`map/` deep-editing has an orientation page
([map-modding.md](../skills/hoi4-modding/references/map-modding.md));
`gfx/` pipelines, `sound/`/`music/`, `tutorial/` remain out of scope.

## Tooling coverage

| Tool | Job |
|---|---|
| `tools/extract.py` | game docs → JSON |
| `tools/validate.py` | lint + silent-failure rules |
| `tools/error_triage.py` | log classify/diff |
| `tools/doctor.py` | one-shot health report + 0–100 score |
| `tools/find.py` | identifier index |
| `tools/chain_map.py` | event firing graph + dangling targets |
| `tools/focus_map.py` | focus graph analysis + HTML preview |
| `tools/override_audit.py` | vanilla shadow inventory |
| `tools/loc_report.py` | multi-language coverage |
| `tools/loc_sync.py` | translation stub generator (`zz_sync_l_<lang>.yml`) |
| `tools/stale_check.py` | verified vs installed game version check |
| `tools/version_diff.py` | patch migration diff |
| `tools/compat.py` | cross-mod conflict report |
| `tools/architect.py` | project memory + consistency checker |
| `tools/playtest.py` | structured in-game test definitions + log grading |
| `tools/balance_lab.py` | static per-country strength snapshot |
| `tools/new_mod.py` | mod skeleton generator |
| `tools/run_evals.py` | eval harness + kit `--self-test` |
| `tools/pdx_doc_parser.py` | parser for game `documentation/*.md` files |

Repository-checkout paths are shown (`tools/`); the installed skill ships
the same implementations under `skills/hoi4-modding/scripts/`.
