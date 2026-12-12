# `common/` directory index

Navigational map of every entry in the game's `common/` folder — what it
holds and where this skill covers it. File counts measured on a real
**1.20.2.0** install (2026-12-12): each count is the files under that
`common/` entry, recursive (93 vanilla entries; 94 observed on the
measuring install including the known non-vanilla
`msgrdk_achievements.json` leftover, counted only as a known
non-vanilla file — see its row below). Expect drift per patch —
re-derive the counts by counting files under `<install>/common/`, and
the versioned script data with `scripts/extract.py`;
`scripts/stale_check.py` only tells you whether the skill's verified
version matches the install. CLAIM(directory-index-counts) Purposes here
are one-line orientation only — apart from that marked census count,
this index makes no independent claim; behavioral claims live in the
linked references and the claims register.

Coverage matches [docs/coverage.md](../../../docs/coverage.md): entries
formerly tagged `gap (script)`, `gap (AI)` or `gap (cos)` now point at
their references (`(partial)` where coverage is orientation-only). No
`common/` entry remains in a gap tier.

| Entry | Files | Holds | Covered by |
|---|---|---|---|
| `abilities/` | 6 | unit-leader ability definitions | characters.md |
| `acclimatation.txt` | 1 | weather-adaptation training tiers for units | common-script-systems-b.md |
| `aces/` | 1 | air ace definitions | common-ai-and-world.md |
| `achievements.txt` | 1 | Steam achievement triggers | cosmetic-and-ui-systems.md (partial) |
| `ai_areas/` | 1 | AI naval/area prioritization | common-ai-and-world.md |
| `ai_attitudes.txt` | 1 | how AI weighs attitudes between countries | common-ai-and-world.md |
| `ai_equipment/` | 23 | AI equipment production priorities | common-ai-and-world.md |
| `ai_faction_theaters/` | 2 | AI faction-level theater strategy | common-ai-and-world.md |
| `ai_focuses/` | 8 | AI research-weight personas | ai-strategy.md |
| `ai_navy/` | 26 | AI naval composition/doctrine logic | common-ai-and-world.md |
| `ai_personalities.txt` | 1 | AI personality weights for AI strategies | common-ai-and-world.md |
| `ai_strategy/` | 51 | country AI strategies (role, research, production) | ai-strategy.md |
| `ai_strategy_plans/` | 130 | concrete AI area plans feeding strategies | ai-strategy.md |
| `ai_templates/` | 16 | AI division-template construction rules | ai-strategy.md |
| `alerts.txt` | 1 | on-screen alert definitions | cosmetic-and-ui-systems.md (partial) |
| `autonomous_states/` | 21 | autonomy levels (puppet, dominion, ...) | misc-systems.md |
| `bookmarks/` | 2 | title-screen scenario cards | small-systems.md |
| `bop/` | 10 | Balance of Power definitions | balance-of-power.md |
| `buildings/` | 2 | building definitions + modifiers | small-systems.md |
| `characters/` | 233 | leaders, advisors, commanders, operatives | characters.md |
| `collections/` | 3 | profile item collections | cosmetic-and-ui-systems.md (partial) |
| `combat_tactics.txt` | 1 | combat tactic definitions and counters | misc-systems.md |
| `continuous_focus/` | 1 | repeatable continuous focus tree | national-focus.md |
| `countries/` | 442 | per-country colors, history hooks, cosmetics | map-states-and-history.md |
| `country_leader/` | 4 | legacy leader portraits/politics data | characters.md |
| `country_tag_aliases/` | 1 | alternate tags mapping to canonical tags | common-script-systems-a.md |
| `country_tags/` | 2 | canonical TAG list + colors | map-states-and-history.md |
| `decisions/` | 147 | decisions, missions and categories | decisions.md |
| `defines/` | 3 | engine-tuning Lua (NDefines) — blast radius | misc-systems.md (warning) |
| `difficulty_settings/` | 1 | custom-difficulty per-country toggles | small-systems.md |
| `doctrines/` | 27 | air/naval doctrine trees | tech-tree.md |
| `dynamic_modifiers/` | 12 | reusable named modifier stacks | ideas-and-modifiers.md |
| `equipment_groups/` | 2 | equipment archetypes grouping | mio.md, units-and-equipment.md |
| `event_modifiers.txt` | 1 | event-applied modifier templates | common-script-systems-a.md (partial) |
| `factions/` | 30 | faction definitions and rules | common-ai-and-world.md |
| `focus_inlay_windows/` | 7 | focus-tree inlay UI windows | cosmetic-and-ui-systems.md (partial) |
| `frontend/` | 1 | main-menu/front-end definitions | cosmetic-and-ui-systems.md (partial) |
| `game_rules/` | 1 | game-setup rule options | small-systems.md |
| `generation/` | 1 | name/asset generation rules | cosmetic-and-ui-systems.md (partial) |
| `graphicalculturetype.txt` | 1 | graphical culture typing | cosmetic-and-ui-systems.md (partial) |
| `idea_tags/` | 1 | idea slot categories and ledger | ideas-and-modifiers.md |
| `ideas/` | 214 | national spirits, laws, designers, advisors | ideas-and-modifiers.md |
| `ideologies/` | 1 | ideology families and sub-types | small-systems.md |
| `intelligence_agencies/` | 1 | agency definitions | operations.md |
| `intelligence_agency_upgrades/` | 2 | agency branch upgrades | operations.md |
| `map_modes/` | 1 | scripted map modes (+ game's own doc) | small-systems.md |
| `medals/` | 1 | country medal definitions | misc-systems.md |
| `military_industrial_organization/` | 63 | MIOs (design companies) | mio.md |
| `modifier_definitions/` | 2 | custom modifier type declarations | ideas-and-modifiers.md |
| `modifiers/` | 5 | static modifier stacks (incl. difficulty) | ideas-and-modifiers.md |
| `msgrdk_achievements.json` | 1 | NOT vanilla — third-party leftover in one install; never document from it (counted in the observed total only as a known non-vanilla file, not as a vanilla entry — see header) | — |
| `mtth/` | 1 | mean-time-to-happen blocks for ops/agency AI | common-script-systems-b.md (partial) |
| `names/` | 1 | ace + operation name pools | small-systems.md |
| `national_focus/` | 82 | national focus trees | national-focus.md |
| `occupation_laws/` | 1 | occupation policy definitions | misc-systems.md |
| `on_actions/` | 19 | lifecycle/global event hooks | variables-and-scripting.md |
| `operation_phases/` | 17 | agency operation phase logic | common-script-systems-b.md |
| `operation_tokens/` | 2 | operation token definitions | common-script-systems-b.md |
| `operations/` | 7 | intelligence operations | operations.md |
| `opinion_modifiers/` | 14 | diplomatic opinion modifiers | misc-systems.md |
| `peace_conference/` | 37 | peace conference costs and AI desires | peace-conference.md |
| `profile_backgrounds/` | 1 | profile UI backgrounds | cosmetic-and-ui-systems.md (partial) |
| `profile_pictures/` | 1 | profile UI pictures | cosmetic-and-ui-systems.md (partial) |
| `raids/` | 10 | raid definitions (air/naval/land strikes) | raids.md |
| `region_colors.txt` | 1 | strategic-region map colors | cosmetic-and-ui-systems.md (partial) |
| `resistance_activity/` | 1 | occupation resistance behavior | common-script-systems-a.md |
| `resistance_compliance_modifiers/` | 2 | compliance-tier modifiers | common-script-systems-a.md |
| `resources/` | 2 | strategic resource definitions | common-ai-and-world.md |
| `ribbons/` | 1 | profile ribbon rewards | cosmetic-and-ui-systems.md (partial) |
| `scientist_traits/` | 2 | special-project scientist traits | common-script-systems-b.md |
| `scorers/` | 4 | reusable AI scoring blocks | common-script-systems-b.md |
| `script_constants/` | 5 | reusable script constants (+ game's own doc) | variables-and-scripting.md |
| `script_enums.txt` | 1 | enum value lists usable in script params | variables-and-scripting.md |
| `scripted_diplomatic_actions/` | 1 | agent-triggered diplomatic actions | common-script-systems-a.md |
| `scripted_effects/` | 52 | reusable script effect blocks | variables-and-scripting.md |
| `scripted_guis/` | 21 | scripted UI front-ends | scripted-gui.md |
| `scripted_localisation/` | 43 | dynamic text generation | localisation.md |
| `scripted_triggers/` | 55 | reusable script trigger blocks | variables-and-scripting.md |
| `special_projects/` | 17 | research facilities and projects | special-projects.md |
| `state_category/` | 13 | state categories and their modifiers | map-states-and-history.md |
| `strategic_locations/` | 2 | naval strategic locations | common-script-systems-b.md |
| `synchronized_dynamic_tokens/` | 1 | synced dynamic text tokens | cosmetic-and-ui-systems.md (partial) |
| `technologies/` | 13 | land/air/naval technology trees | tech-tree.md |
| `technology_sharing/` | 11 | faction technology sharing rules | common-script-systems-a.md |
| `technology_tags/` | 1 | technology category tags | tech-tree.md |
| `terrain/` | 1 | terrain types and combat modifiers | map-modding.md (orientation) |
| `timed_activities/` | 1 | timed country activities | common-ai-and-world.md |
| `triggered_modifiers.txt` | 1 | condition-applied static modifiers | common-script-systems-a.md (partial) |
| `unit_leader/` | 13 | unit-leader traits and assignment rules | characters.md, units-and-equipment.md |
| `unit_medals/` | 1 | unit-level medals | cosmetic-and-ui-systems.md (partial) |
| `unit_tags/` | 1 | naval/unit name tags | cosmetic-and-ui-systems.md (partial) |
| `units/` | 298 | sub_units, equipment, templates | units-and-equipment.md |
| `wargoals/` | 1 | wargoal types and costs | misc-systems.md |
| `weather.txt` | 1 | weather system definitions | common-ai-and-world.md |

## Usage notes for agents

- When a mod file lands in a directory you do not recognize, look it up
  here first; if its coverage is `partial`, say so and check the actual
  vanilla files in the user's install instead of guessing from memory.
- File counts drift with every patch — the number is an orientation, not
  a contract. Re-derive them by counting files under `<install>/common/`
  (recursive, per entry); `scripts/extract.py` re-derives the versioned
  script data for your install, and `scripts/stale_check.py` tells you
  whether the skill's verified version matches the install.
