# Common script systems A: conditional modifiers, scripted diplomacy, occupation, tag aliases, tech sharing

Measured on 1.20.1.0 (Operation Postern), 2026-12-11, against the files named in each section below.

| System | Vanilla files | Entries counted |
|---|---|---|
| `common/triggered_modifiers.txt` | 1 (0 bytes) | 0 |
| `common/event_modifiers.txt` | 1 (0 bytes) | 0 |
| `common/scripted_diplomatic_actions/` | 1 | 0 active (1 commented template) |
| `common/resistance_activity/` | 1 | 20 |
| `common/resistance_compliance_modifiers/` | 2 | 9 |
| `common/country_tag_aliases/` | 1 | 21 |
| `common/technology_sharing/` | 11 | 90 groups |

## Triggered / event modifiers (`common/triggered_modifiers.txt`, `common/event_modifiers.txt`) — partial

Both files exist in 1.20.1.0 and are **0 bytes**: no entries, no comments, nothing to copy.
CLAIM(triggered-modifiers-txt-empty) CLAIM(event-modifiers-txt-empty)

There is no `documentation.md` for either file in `common/` or in the game's
`documentation/` folder, and a recursive search of `common/`, `events/` and
`history/` for `triggered_modifier` / `event_modifier` returns no hits.
CLAIM(triggered-event-modifiers-no-usage)

Consequences for a modder:

- **No grammar can be grounded from vanilla usage here** — do not present a
  remembered/wiki grammar for these two files as documented fact; it is
  unverifiable on this install.
- Defining modifiers themselves is a different system: see
  [ideas-and-modifiers.md](ideas-and-modifiers.md) (`common/modifier_definitions/`,
  ideas, dynamic modifiers). Filters/application effects for those live in the
  extracted effect/trigger documentation, not in these two files.
- If a mod ships non-empty versions, the burden of proof is an in-game test on
  the target patch, not this page.

## Scripted diplomatic actions (`common/scripted_diplomatic_actions/`)

One file, `scripted_diplomatic_actions.txt`, and the **entire file is a
commented template** (lines 2–105). Grammar below is that in-file template,
read verbatim — there is no active vanilla definition to infer required keys
from, and no separate `documentation.md` ships for this folder.
CLAIM(scripted-diplomatic-actions-template)

Minimal shape (uncomment the wrapper, fill the phases you need):

```txt
scripted_diplomatic_actions = {
	my_action = {                       # action_key: used in most localisations
		allowed = { always = yes }      # action is valid
		visible = { always = yes }      # shown on the GUI
		selectable = { always = yes }   # selectable on the GUI
		requires_acceptance = yes       # target must accept
		cost = 10                       # political_power cost, may be 0
		command_power = 10              # command_power cost, may be 0
		on_sent_effect = { }            # runs when the action is sent
		complete_effect = { }           # sent and accepted
		reject_effect = { }             # sent and rejected
		ai_acceptance = { condition = { base = 100 } }
		ai_desire = { base = -1 }
	}
}
```

Template keys, grouped (the template does not mark any single key mandatory —
no active vanilla entry exists to check against):

- **Gating (triggers):** `allowed`, `visible`, `selectable`, `can_be_sent`
  (disables the send button), `can_be_accepted` (disables accept).
- **Costs/display:** `cost`, `command_power`, `cost_string` (loc key for a
  custom cost), `show_acceptance_on_action_button`,
  `accept_title`/`accept_description`, `reject_title`/`reject_description`,
  `icon` (frame for the notification).
- **Phases (effects):** `on_sent_effect`, `complete_effect`, `reject_effect`,
  `reset_send_effect`, `reset_receive_effect`.
- **Popup text:** `send_description`, `receive_description` (used when no
  scripted GUI customization is attached).
- **AI:** `ai_acceptance` — list of `condition = { base = … }` entries deciding
  accept/reject; `ai_desire` — `base` plus `modifier = { <scope> triggers… add = N }`
  deciding whether the AI sends it at all.
  CLAIM(scripted-diplomatic-actions-phases)

Scopes, per the template header: `root` is the initiator/sender and `this` is
the target country; for effects/triggers/variables `root` is the sender and
`this` is the receiver. CLAIM(scripted-diplomatic-actions-scopes)

Optional GUI customization: `send_scripted_gui` / `receive_scripted_gui` name a
scripted GUI used before sending / on receiving instead of the yes-no popup;
the GUI runs with `diplomatic_action` as its context (see
[scripted-gui.md](scripted-gui.md) and `common/scripted_guis/_documentation.md`).
CLAIM(scripted-diplomatic-actions-gui-context)

Traps:

- The vanilla file is 100% comments — forgetting to uncomment the outer
  `scripted_diplomatic_actions = { }` wrapper (and the action block) means the
  action silently does not exist.
- `requires_acceptance = yes` is the switch that routes through
  complete/reject; with acceptance off, do not expect the reject path.
- Built-in diplomacy buttons are not defined here (no
  `requires_acceptance`/`on_sent_effect` outside this commented file); this
  folder is for *new* scripted actions only, on this evidence.

## Resistance activity (`common/resistance_activity/`)

One file, `resistance_activity.txt`: a commented template (lines 1–26) followed
by **20 active `sabotage_*` entries**. Self-inflicted occupation damage rolled
per occupied state (see occupation laws in [misc-systems.md](misc-systems.md)).

Minimal vanilla-derived entry (`sabotage_air_base`, trimmed):

```txt
sabotage_air_base = {
	available = {
		non_damaged_building_level = { building = air_base level > 0 }
	}
	weight = { base = 1 }
	effect = { damage_building = { type = air_base damage = 0.25 } }
	alert_text = building_is_sabotaged   # loc key shown on the map alert
}
```

Grammar (template + all 20 entries): top-level `<action_type> = { … }` with
`available` (trigger block), `weight = { base = N modifier = { <triggers> add = X } }`
(repeatable `modifier` blocks), `effect`, and optional `alert_text`.
The template also lists `max_amount`, `duration` and `state_modifier` fields —
**no vanilla entry uses any of the three**, so their semantics are not
grounded here. CLAIM(resistance-activity-grammar)

Inventory: all 20 entries carry exactly `available`, `weight`, `effect` and
`alert_text`; entries are 13 building sabotages and 7 resource sabotages.
CLAIM(resistance-activity-vanilla-inventory)

Scope: the vanilla `available` blocks use STATE-scope triggers
(`non_damaged_building_level` and `has_resources_amount` are documented
STATE-scope in `documentation/triggers_documentation.md`), and `effect` uses
state effects such as `damage_building` — the activity is evaluated against a
state, not a country. CLAIM(resistance-activity-state-scope)

Targeting pattern worth copying: several entries bias `weight` with state
variables set elsewhere (e.g. targeted sabotage from agency operations):

```txt
weight = {
	base = 1
	modifier = {
		has_variable = targeted_sabotage_industry
		check_variable = { targeted_sabotage_industry > 0 }
		add = 4
	}
	modifier = { occupation_law = harsh_quotas_occupation add = -0.25 }
}
```

The matching `effect` consumes one charge
(`subtract_from_variable = { var = targeted_sabotage_industry value = 1 }`)
and roughly doubles the damage. Resource entries instead accumulate a negative
`<resource>` variable and add the `sabotaged_resources` dynamic modifier for a
temp-variable `days` duration. CLAIM(resistance-activity-targeted-weight)

## Resistance / compliance modifiers (`common/resistance_compliance_modifiers/`)

Two files: `resistance_modifiers.txt` (commented template at the top, lines
2–57) and `compliance_modifiers.txt` ("check resistance_modifiers.txt for
example"). **9 active entries**: 4 resistance (`resistance_25/50/75/90`) and 5
compliance (`compliance_15/25/40/60/80`). Pairs with occupation laws in
[misc-systems.md](misc-systems.md): laws drive resistance/compliance growth;
these entries are the threshold rewards/penalties that switch on as the values
climb. CLAIM(resistance-compliance-vanilla-inventory)

Minimal (vanilla `resistance_25`, trimmed):

```txt
resistance_25 = {                     # name is also used for loc
	type = state_resistance_modifier
	icon = "GFX_occupation_resistance_modifier_strip:1"
	small_icon = "GFX_occupation_resistance_modifier_small_strip:1"
	threshold = 25                      # %-age at which it enables
	margin = 2                          # hysteresis: disables below threshold-margin
	state_modifier = { resistance_garrison_penetration_chance = 0.5 }
}
```

Keys: in all 9 vanilla entries — `type`, `icon`, `small_icon`, `threshold`,
`margin`, `state_modifier`. Optional (template and/or single-entry use):
`tooltip` (loc key), `visible`, `enabled`, `on_enable`, `on_disable`,
`is_dynamic`, plus `alert_level`/`alert_margin` (only `resistance_90`).
CLAIM(resistance-compliance-grammar)

`type` values from the template comment: `state_resistance_modifier`,
`core_resistance_modifier`, `state_compliance_modifier`,
`core_compliance_modifier`. Active vanilla uses only the first, second and
fourth — there is no active `state_compliance_modifier` example.
CLAIM(resistance-compliance-types)

Traps specific to this folder:

- **Icon key mismatch:** the template comment says `icon_small =`, but all 9
  active entries use **`small_icon =`**. Copy the active entries, not the
  comment. CLAIM(resistance-compliance-icon-key)
- The template comment also spells one type `core_compliancemodifier` (missing
  underscore); active entries spell it `core_compliance_modifier`.
- `enabled = { … }` false blocks activation even past threshold (and disables
  a live entry); `visible = { … }` false hides it without disabling.
  `compliance_80` uses both, plus an `on_enable` that fires a hidden event.
- Threshold semantics per template: enables at `threshold`, disables when the
  current value falls below `threshold - margin` (vanilla margin is 2
  everywhere). CLAIM(resistance-compliance-threshold-margin)

Scopes, per the template comment: for *state* modifiers the scope is the
state, FROM/ROOT is the occupier and FROM's FROM is the occupied country; for
*core* modifiers scope/ROOT is the occupier and FROM is the occupied country.
CLAIM(resistance-compliance-scopes)

Dynamic entries: `is_dynamic = yes` keeps a `state_*` modifier off states by
default; it is then added/removed manually with
`add_state_resistance_compliance_modifier = { modifier = <id> state = <id> }` /
`remove_state_resistance_compliance_modifier` (COUNTRY/STATE-documented effects
in `documentation/effects_documentation.md`; both effects state they only work
on `is_dynamic = yes` entries). No vanilla entry sets `is_dynamic`, so treat
the pattern as template+effects-doc grounded only.
CLAIM(resistance-compliance-dynamic)

## Country tag aliases (`common/country_tag_aliases/`)

One file, `tag_aliases.txt`: a commented contract (lines 2–46) plus **21 active
aliases**. An alias is a fake 3-letter "tag" that resolves to a real country at
script-evaluation time, so scripts can refer to e.g. "a nationalist Spain"
without knowing which tag currently holds it. See
[map-states-and-history.md](map-states-and-history.md) for real `country_tags`.
CLAIM(country-tag-alias-grammar)

Three resolution modes (pick one style per alias):

**1. Pick by trigger over a candidate pool** (most vanilla aliases) —
`SPA`: any country with `original_tag = SPR` that also has the nationalist flag:

```txt
SPA = {
	original_tag = SPR
	OR = { has_country_flag = SPR_nationalist_spain_flag
	       has_country_flag = scw_no_lar_nationalists }
}
```

**2. Scored pick** — `original_tag` pool plus `country_score`; highest score
wins (`SOU`, `FGR`):

```txt
SOU = {
	original_tag = SOV
	country_score = {
		base = 1
		modifier = { add = 5 AND = { has_cosmetic_tag = stalinist_soviet_union exists = yes } }
	}
}
```

**3. Direct mapping** — the alias *is* a variable/event target, no search:

```txt
SB1 = { variable = SWI.SWI_country_to_appease_1 }
MOT = { variable = generic_operation_target }
```

Rules from the in-file contract:

- Alias name must be 3 letters and different from any other tag; once defined
  it is usable anywhere a country tag is.
- Direct mapping uses exactly one of `variable =`, `global_event_target =`,
  `event_target =`; if any is present, no trigger/score check happens.
  CLAIM(country-tag-alias-direct-mapping)
- Candidate pool (any combination): `original_tag = <TAG>`,
  `targets = { TAG TAG … }`, `target_array = <array>`. If none is defined the
  game checks **all existing countries** — the file itself warns this is
  highly discouraged for performance.
  CLAIM(country-tag-alias-candidate-pool)
- While checking, current scope is the candidate country and `PREV` is the
  scope using the alias (so `is_in_faction_with = PREV` style tests work).
- Default pick is the first existing match passing the triggers. With
  `country_score`, the highest score **> 0** wins (`base` plus per-`modifier`
  `add` gated by triggers). `fallback = <TAG>` is used unchecked when nothing
  matches. CLAIM(country-tag-alias-score-fallback)
- Trailing trigger blocks at alias level (e.g. `has_country_flag = …`, `OR = { … }`)
  are the acceptance test for pool candidates.

Inventory of the 21: 16 are `original_tag`-based (SPA–SPD, VIC, BUZ, BUF,
SOS–SOP, SOU, RSI, RDS, FNO, FGR) of which 2 add `country_score` (SOU, FGR);
the other 5 are direct `variable` mappings (SB1–SB4, MOT).
CLAIM(country-tag-alias-vanilla-inventory)

Traps: alias colliding with a real 3-letter tag; omitting the candidate pool
(all-countries scan); putting triggers on a direct-mapping alias and expecting
them to filter (they are skipped); expecting a scored alias to resolve to a
0-score country.

## Technology sharing (`common/technology_sharing/`)

**11 files, 90 `technology_sharing_group` blocks.** A group is a named
research-sharing club: members get a per-country research bonus for shared
tech categories. Pairs with [tech-tree.md](tech-tree.md) (techs and
`technology_tags` categories). CLAIM(technology-sharing-vanilla-inventory)

Minimal vanilla-derived group (trimmed `commonwealth_research` and
`tizard_mission` patterns):

```txt
technology_sharing_group = {
	id = my_research_group        # group token used everywhere below
	name = my_research_group_name # loc keys
	desc = my_research_group_desc
	picture = GFX_technology_sharing_default
	research_sharing_per_country_bonus = 0.1
	categories = { electronics radar_tech }   # optional: restrict shared techs
	available = { is_in_faction_with = ENG }  # trigger block, country scope
}
```

Required-in-practice vs optional, counted over all 90 groups: `id`, `name`,
`desc`, `picture` and `research_sharing_per_country_bonus` appear in **all
90**; `available` in 89; `categories` in 30; `is_faction_sharing` in exactly
1 (`continuous_tech_share`, the generic any-faction group). Bonus values in
vanilla: 0.05 (×12), 0.1 (×49), 0.15 (×18), 0.2 (×10), 0.20 (×1).
CLAIM(technology-sharing-grammar)

Semantics and traps:

- `categories = { … }` lists `technology_tags` category tokens; with no
  `categories` block the group is not category-restricted (e.g.
  `commonwealth_research` has none, `tizard_mission` restricts to
  `electronics radar_tech`). CLAIM(technology-sharing-categories)
- `available` blocks are ordinary country triggers testing the candidate
  country (`is_in_faction_with = ENG`, `original_tag = TUR`,
  `overlord = { … }`, `tag = var:…`…). Two vanilla groups have
  `available = { always = yes }` (Baltic/TAOG one-liners) — membership there is
  granted purely by effect, so "available" does not mean auto-join.
- Join/leave/bonus are **effects, not fields**: country-scope
  `add_to_tech_sharing_group = <id>`, `remove_from_tech_sharing_group = <id>`,
  and `modify_tech_sharing_bonus = { id = <id> bonus = 0.2 }`
  (`documentation/effects_documentation.md`). CLAIM(technology-sharing-effects)
- Membership test: vanilla scripts use **`is_in_tech_sharing_group = <id>`**
  (e.g. `common/continuous_focus/generic.txt`, `events/WUW_Belgium.txt`).
  Note the documentation trap: `triggers_documentation.md` headings the same
  trigger `is_in_tech_sharing_group` but its example line spells it
  `is_in_technology_sharing_group` — copy the vanilla-script spelling.
  CLAIM(technology-sharing-trigger-name)
- `name`/`desc` are loc keys, `picture` a `GFX_` sprite token — a missing loc
  key shows the key, not an error worth chasing here.
- Group `id` reuse across files: ids are global tokens; colliding ids in a mod
  shadow vanilla groups rather than merging them.
- `is_faction_sharing = yes` appears in exactly one vanilla group
  (`continuous_tech_share`, gated on `is_in_faction = yes`) — the faction-wide
  variant of the same block. CLAIM(technology-sharing-faction-flag)
