# Common script systems B

Measured on 1.20.1.0, 2026-12-11. Seven `common/` systems not yet covered elsewhere: scorers, MTTH, operation phases, operation tokens, strategic locations, scientist traits, acclimatation. Every field list below comes from the real 1.20.1.0 install; where the game ships no `documentation.md` the grammar was read from vanilla usage and the file's own header comments, not from a game document — stated per section.

Cross-links: [operations.md](operations.md), [special-projects.md](special-projects.md), [mio.md](mio.md), [units-and-equipment.md](units-and-equipment.md), [common-directory-index.md](common-directory-index.md).

## `common/scorers/` — reusable AI target scorers (4 files @1.20.1.0)

All 4 files live under `common/scorers/country/`; each top-level key is a named country scorer consumed when code needs "best country" (agency missions, decryption, generic strategy). **No game-shipped `documentation.md`** — grammar below was read from vanilla usage in `common/scorers/country/ai_decryption_scorer.txt`, `generic_operation_target_scorer.txt`, `generic_platonic_scorers.txt`, `operative_mission_scorer.txt` and checked against the consumer entries in the game's own `documentation/effects_documentation.md`. CLAIM(scorers-layout)

Minimal, from `operative_mission_build_intel_network_scorer`:

```txt
my_target_scorer = {
	targets = {
		target_array = potential_and_current_enemies
		target_array = global.majors
		score = {
			base = 100
			modifier = { has_capitulated = yes factor = 0 }
			modifier = { has_war_with = FROM factor = 4.0 }
			modifier = { is_major = yes add = 100 }
		}
	}
}
```

CLAIM(scorers-anatomy)

**Keys.** `targets` is the only container a live scorer always has. Inside it: target selection via repeated `target_array = <array>` (`global.countries`, `global.majors`, `neighbors`, `potential_and_current_enemies`, `enemies_of_allies`, `faction_members`, `subjects`) and/or a literal `targets = { TAG, ... }` / `targets = { this }`. Vanilla `generic_platonic_scorers.txt` also sets `targets_dynamic = no` and `target_non_existing = no`; the commented example in `operative_mission_scorer.txt` shows optional `target_root_trigger` and `target_trigger`. `score` has a numeric `base` plus any number of `modifier = { ... }` blocks; each block holds ordinary triggers plus `factor =` (multiplier), `add =` (flat), or temp-variable math (`set_temp_variable`, `divide_temp_variable`, `clamp_temp_variable`, then `factor = temp_score`). CLAIM(scorers-modifiers)

**Scope/loading.** Country-scoped by folder. Vanilla comments state `THIS` = candidate target, `FROM` = the initiating country; `ROOT`/`PREV` and `global.*` arrays appear inside modifiers. CLAIM(scorers-scope)

**Consumed by** `get_highest_scored_country`, `get_highest_scored_country_temp`, `get_sorted_scored_countries`, `get_sorted_scored_countries_temp` (COUNTRY scope) and their trigger-side `_temp` twins, all taking `scorer = <id>`; defaults are `var = highest_scored_country`, `array = sorted_country_list`, `scores = country_list_scores`. CLAIM(scorers-consumers)

**Traps.** Scorer ids are global tokens with no namespace check — collisions are silent. `factor = 0` is how vanilla filters targets out (see the `has_capitulated`/`OR` branches); `add = -num_armies` is a real pattern, so scores can go negative. A scorer with an empty `targets = { }` yields nothing: the vanilla comment says the mission is then ignored (`quiet_network`, `boost_ideology`, `control_trade`, `diplomatic_pressure` are such stubs). CLAIM(scorers-empty-stub)

## `common/mtth/` — named MTTH blocks as variables (1 file @1.20.1.0)

`common/mtth/mtth_variables.txt` is the only file and is **entirely a commented template — zero live entries**. Its purpose, per its header comment, is to name an MTTH block that can then be read as a variable with `mtth:<entry_name>`; no game-shipped `documentation.md` exists, so the grammar below is read from that comment alone. CLAIM(mtth-template)

```txt
entry_name = {
	base = 50
	modifier = {
		tag = GER
		add = 50
	}
}
# use: set_variable = { a = mtth:entry_name }
```

CLAIM(mtth-syntax)

**Keys/scope.** The single commented example shows `base` and an optional `modifier` with a trigger (`tag = GER`) and `add`. Nothing else about required/optional keys or evaluation scope is established by the install — treat this as a syntax lead, not a documented contract. **Partial coverage:** no live vanilla usage and no game doc to check semantics against.

## `common/operation_phases/` — operation phase definitions (17 files @1.20.1.0)

16 `.txt` files plus the game-shipped `_documentation.md` — the doc is the authority here, and is the source for required vs optional below. A phase is one reusable step of an intelligence-agency operation (infiltration, exfiltration, sabotage, ...). CLAIM(op-phases-layout)

Minimal, from `_documentation.md`:

```txt
phase_test = {
	name = "Run Forest Run"
	desc = "Moles are like cheetahs..."
	icon = "GFX_news_event_hitler_handshake"
	picture = "GFX_news_event_hitler_handshake"
	outcome = "Our operatives outran our enemies."
}
```

**Required** (everything above the doc's `OPTIONAL BELOW HERE` divider): a unique `<id>` plus `name`, `desc`, `icon`, `picture`, `outcome`. CLAIM(op-phases-required)

**Optional (documented):** `map_icon` (falls back to `icon`), `outcome_extra` (shown when a risky event happened; falls back to `outcome`), `requirements` (trigger; checked weekly; a failing phase is invalid and pre-seeded operations are re-seeded with new phases), `return_on_complete` (default `no`, refunds phase equipment), `equipment` (scaled by the operation's multiplier; `civilian_factories` is specially handled as allocation over time). CLAIM(op-phases-optional)

**Scope:** the doc marks `requirements` as COUNTRY with `ROOT` and `FROM`; vanilla uses `ROOT` = origin, `FROM` = target. CLAIM(op-phases-scope)

**Vanilla-only keys** (not in `_documentation.md`, read from `lar_exfiltration.txt`, `lar_infiltration.txt`, `lar_targeted_sabotage.txt`, `lar_fake_intel.txt`): `risk_extra` (7 files) for the bad-outcome text, `support_equipment = 500`, `infantry_equipment = 1000`, `transport_plane_equipment = 1`, and `civilian_factories = { amount = 3 days = 30 }`. CLAIM(op-phases-vanilla-keys)

**Wiring:** operations pick phases with an MTTH-style weight block in `common/operations/*.txt`: `phases = { infiltration_border = { base = 25 } infiltration_paradrop = { base = 25 modifier = { ... factor = 0 } } }`. CLAIM(op-phases-wiring)

**Traps.** The doc calls the risky-outcome key `outcome_extra` while every vanilla file uses `risk_extra` — verify which one your patch actually reads before relying on it. CLAIM(op-phases-risk-key-mismatch) `name`/`desc`/`outcome` are scripted-localization (doc marker `[[scripted localization]]`): older `00_operation_phases.txt` uses literal quoted strings, newer `lar_*.txt` uses loc keys — match the style of your operation. An empty `equipment = { }` is normal, not an error.

## `common/operation_tokens/` — non-stackable tokens between countries (2 files @1.20.1.0)

`00_OperationTokens.txt` plus game-shipped `_documentation.md`. A token is acquired against another country and represents infiltration/access; **only one token of a given kind can exist per country pair and tokens do not stack**. CLAIM(op-tokens-layout)

Minimal, from `00_OperationTokens.txt`:

```txt
token_army = {
	name = OPERATION_TOKEN_INFILTRATED_ARMY
	desc = OPERATION_TOKEN_INFILTRATED_ARMY_DESC
	icon = GFX_infiltrate_army_bg
	intel_source = army
	intel_gain = 10
}
```

**Required** (doc: "every token needs"): unique `<id>`, `name`, `desc`, `icon`. **Optional:** any number of `targeted_modifier = <id>` lines — applied to the origin↔target relation while the origin holds the token, removed when the token is consumed; and one `intel_source` / `intel_gain` pair. CLAIM(op-tokens-keys)

`intel_source` accepts `navy`, `army`, `civilian`, `airforce`; **only one source and one gain per token** (the doc explicitly rejects multiple). CLAIM(op-tokens-intel)

**Scope/loading:** tokens are created/read/removed with the COUNTRY-scope `add_operation_token`, `remove_operation_token` and `has_operation_token`, all taking `tag = <country>` and `token = <id>`. CLAIM(op-tokens-effects)

**Traps.** Vanilla adds `text_icon` (not mentioned in the doc). The doc's example uses `intel_gain = 1.0` but every vanilla token uses `10` / `5` — the value scale is not documented; copy a vanilla token rather than guessing. CLAIM(op-tokens-vanilla-extra) `targeted_modifier` ids must exist as targeted modifiers, and `name`/`desc` are loc keys. See [operations.md](operations.md) for the operations that grant them.

## `common/strategic_locations/` — province building level modifiers (2 files @1.20.1.0)

`strategic_locations.txt` plus the game-shipped `documentation.md`. A named location is a list of province-building max-level deltas; positive values raise the max level in a province, negative ones lower it. CLAIM(strat-loc-purpose)

```txt
natural_harbor = {
	naval_base = 2
}
defensive_chokepoint = {
	bunker = 2
}
```

(from `strategic_locations.txt`; the doc's own example also shows `naval_base = -2`.) CLAIM(strat-loc-syntax)

**Keys:** a unique `<id>` and a flat list of `building_key = <integer>` pairs — no other keys are documented. Values change *max level*, not current construction.

**Scope/loading:** applied from STATE scope with `strategic_location = { <id> = <province_id> }`; multiple locations allowed in one block. CLAIM(strat-loc-effect) Naming is inconsistent across the game's own text: the folder doc calls the effect `strategic_location_building`, its example uses `strategic_location`, and `documentation/effects_documentation.md` files the entries under `strategic_province_location` / `strategic_state_location` while again showing `strategic_location = { ... }` in the example. CLAIM(strat-loc-naming)

**Traps:** the id is a token, the number after it is a province id — do not pass a state id. Defining a location does nothing until an effect applies it. This is a small, low-surface system; do not expect more than building deltas here.

## `common/scientist_traits/` — special-project scientist traits (2 files @1.20.1.0)

`00_traits.txt` plus game-shipped `_documentation.md`. Traits belong to the `scientist` character role and **only apply to Special Projects**, so only SP-applicable modifiers should be used. CLAIM(sci-traits-layout)

```txt
my_scientist_trait_token = {
	name = name_loc_key
	icon = GFX_my_icon
	modifier = { special_project_prototype_speed_factor = 0.5 }
	specialization = { specialization_land }
	available = { has_dlc = "No Step Back" ROOT = { has_tech = tech_engineers } }
}
```

**All keys are optional** per the doc: `name` (falls back to loc key `<trait_id>`), `icon` (falls back to `GFX_<trait_id>`), `modifier` (a modifier block; vanilla uses `special_project_speed_factor`, `scientist_xp_gain_factor`, `sp_tag_*_speed_factor`), `specialization` (limits the trait to that specialization; absent = all), `available` (gates recruitable scientists; COUNTRY scope with `FROM`, `ROOT`, `PREV`). CLAIM(sci-traits-keys)

**Wiring:** vanilla assigns them in `common/characters/<TAG>.txt` as `scientist = { traits = { scientist_trait_nuclear_specialist } skills = { specialization_nuclear = 2 } }`; `add_scientist_trait = <id>` adds one in CHARACTER scope. CLAIM(sci-traits-wiring)

**Traps:** ordinary country/state modifier keys silently do nothing here — stick to SP/scientist modifier names. Missing `name`/`icon` means the fallback loc key / GFX key must exist or the UI shows a raw token. `available` is documented for *recruitable* scientists, so do not rely on it to hide a trait added directly. See [special-projects.md](special-projects.md) and [characters.md](characters.md) for the consumers.

## `common/acclimatation.txt` — unit weather adaptation (single file)

One file, **no `documentation.md`**: the grammar below was read from vanilla usage and the extensive header comments in `common/acclimatation.txt`, not from a game document. CLAIM(acclim-file)

```txt
cold_climate = {
	gain_when = { weather_blizzard = 0.2 weather_snow = 0.1 }
	weather_modifiers_reduction_factor = 0.5
	change_camo_when = { snow }
}
```

**Keys** (all four used by `cold_climate`; `hot_climate` adds `forbid_camo_when`): a climate `<id>`; `gain_when` maps static-modifier names (e.g. `weather_blizzard`, `weather_snow`, `weather_extreme_hot` — real entries in `common/modifiers/00_static_modifiers.txt`) to a growth speed; `weather_modifiers_reduction_factor` is the fraction of weather penalty removed at 100% acclimatization; `change_camo_when` lists `snow` or scriptable terrain names (space-separated); `forbid_camo_when` lists keywords that block the camo swap. CLAIM(acclim-syntax)

**Traps.** The header is explicit: `gain_when` values are **percent 0.0–100.0, not 0.0–1.0** — `0.05` means 0.05%, not 5%. Multiple active conditions sum, then the total is multiplied by `ACCLIMATIZATION_SPEED_GAIN` (`common/defines/00_defines.lua` = 0.15; related: `ACCLIMATIZATION_IN_COMBAT_SPEED_FACTOR` = 3, `ACCLIMATIZATION_LOSS_SPEED_FACTOR` = 2.0). CLAIM(acclim-percent) Camo appears at `ACCLIMATIZATION_CAMO_SHOW_AT` (`common/defines/00_graphics.lua` = 0.5); either add `<name>_<keyword>.dds` textures beside the originals (normal/spec optional) or add a suffixed entity entry in `gfx/entities/*.asset`. CLAIM(acclim-camo) Adding new climate types is allowed by the header comment, but keep the referenced static modifiers and loc/asset keys in sync. See [units-and-equipment.md](units-and-equipment.md) for the unit/equipment side.
