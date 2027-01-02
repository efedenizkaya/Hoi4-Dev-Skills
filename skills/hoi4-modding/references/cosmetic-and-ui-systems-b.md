# Cosmetic and UI systems (part B)

measured on 1.20.1.0 2026-12-11 — orientation entries, not deep documentation.
Split from [cosmetic-and-ui-systems.md](cosmetic-and-ui-systems.md) to keep
reference files under ~400 lines. Same loading rules and `[unverified]`
convention apply: new `.txt` filenames add CLAIM(additive-subfolders); a mod
file with the same relative path replaces vanilla wholesale
CLAIM(full-file-replace).

## `unit_tags/`

Sub-unit `categories` registry. `common/unit_tags` = 1 file (`00_categories.
txt`); wrapper `sub_unit_categories`; 49 `category_*` tokens. No shipped
`documentation.md`; grammar read from vanilla usage in `common/unit_tags/
00_categories.txt`. **Not** name tags. CLAIM(unit-tags-file-count)
CLAIM(unit-tags-shape)

```txt
sub_unit_categories = { category_front_line }
# in a sub_units entry: categories = { category_front_line category_all_infantry category_army }
```
**Shape:** plain list; no per-entry key=value; required `sub_unit_categories`.
**Consumer:** `sub_units` `categories`. CLAIM(unit-tags-consumer)
**Scope/loading:** `common/unit_tags/`; removing listed token breaks references;
adding token alone doesn't implement mechanic; which `category_*` are engine-
built-in vs mod-addable `[unverified]`; misspellings not proven checked.
CLAIM(unit-tags-shape)

## `generation/`

Advisor/idea auto-generation filters. `common/generation` = 1 file
(`generation.txt`); no shipped `documentation.md`; grammar read from vanilla
usage in `common/generation/generation.txt`. CLAIM(generation-file-count)

```txt
idea_generation = {
    high_command = { army = { } navy = { } air = { } }
    army_chief = { army = { } }
    navy_chief = { navy = { } }
    air_chief = { air = { } }
    political_advisor = { }
    theorist = { army = { military_theorist = { attack_skill_level < 1 } }
                 navy = { } air = { } }
}
```
**Shape:** `high_command` `army`/`navy`/`air`; `army_chief` `army`;
`navy_chief` `navy`; `air_chief` `air`; `political_advisor` leaf; `theorist`
`army`/`navy`/`air` keyed per advisor type (vanilla `military_theorist`,
`naval_theorist`, `air_warfare_theorist`, `mobile_warfare_expert`, ...).
Innermost keys hold trigger blocks. CLAIM(generation-shape)
**Conditions:** shipped vanilla blocks mostly empty (`### TODO`); `theorist`
examples use `attack_skill_level < 1`. `attack_skill_level`, `defense_skill_
level`, `logistics_skill_level`, `planning_skill_level` triggers exist in
`documentation/triggers_documentation.md`. CLAIM(generation-conditions)
**Purpose `[unverified]`:** no shipped `documentation.md`; shipped scan finds
`idea_generation` only in `common/generation/generation.txt`; consumer can't
be confirmed. **Scope/loading:** `common/generation/`; don't invent keys;
conditions may block generation *if* hidden consumer reads them.
CLAIM(generation-purpose-unverified)

## `region_colors.txt`

`common/region_colors.txt` = 1 file. No shipped `documentation.md`; grammar
read from vanilla usage in `common/region_colors.txt`. CLAIM(region-colors-file-count)

```txt
color = { 181  72  106 }
```
**Shape:** repeated `color = { R G B }`; no keys; integers `0..255`; `color`
+ 3 components. Vanilla has 200 entries. CLAIM(region-colors-shape)
CLAIM(region-colors-count) **Purpose `[unverified]`:** repo index calls it
strategic-region map colors; which index feeds which region can't be verified;
vanilla `map/strategicregions` ships 304 ids. CLAIM(region-colors-mapping-unverified)
**Scope/loading:** single file. **Traps:** per-country `color`, `country_tags`,
`country_colors`, `strategicregions`. CLAIM(region-colors-mapping-unverified)

## `graphicalculturetype.txt`

Graphical-culture tokens. `common/graphicalculturetype.txt` = 1 file; 16
vanilla tokens. No shipped `documentation.md`; grammar read from vanilla
usage in `common/graphicalculturetype.txt`. CLAIM(graphical-culture-file-count)

```txt
western_european_gfx
```
```txt
# common/countries/Germany.txt
graphical_culture = western_european_gfx
graphical_culture_2d = western_european_2d
```
**Shape:** plain token list; `*_gfx` + `*_2d`. **Consumer:** `common/
countries/*.txt` `graphical_culture`, `graphical_culture_2d`; vanilla
`Germany.txt`. CLAIM(graphical-culture-tokens) CLAIM(graphical-culture-consumer)
**Scope/loading:** single file; adding token doesn't add art; removing token
in use `[unverified]`; misspellings not proven checked; no per-country value
here. **Traps:** `_gfx` vs `_2d`; `graphical_culture` vs `graphical_
culture_2d`. CLAIM(graphical-culture-tokens)

## `alerts.txt`

On-screen alerts. `common/alerts.txt` = 1 file; 55 vanilla. No shipped
`documentation.md`; grammar read from vanilla usage in `common/alerts.txt`
+ in-file comment. CLAIM(alerts-file-count)

```txt
alerts = { alert_select_focus = { category = LOW } }
```
**Shape:** `alerts = { id = { category = HIGH|MEDIUM|LOW } }`. `category`
only field in shipped vanilla. **Loc:** `<id>_instant`, `<id>_delayed`.
CLAIM(alerts-shape) CLAIM(alerts-loc) **Conditions `[unverified]`:** alert
triggering/checks are engine-side; only category shipped; `possible`/`happened`
comment in vanilla describes `achievements.txt`, not alerts; whether mods can
add new alerts can't be verified. CLAIM(alerts-conditions-not-in-file)
**Scope/loading:** single file; replacing removes vanilla. **Traps:** `case`;
loc keys; achievement grammar. CLAIM(alerts-shape)

## `achievements.txt`

Achievements. `common/achievements.txt` = 1 file; 297 vanilla. No shipped
`documentation.md`; grammar read from vanilla usage in `common/achievements.
txt` + in-file comments. CLAIM(achievements-file-count)

```txt
friend_in_need = {
    id = 3
    possible = { is_ironman = yes difficulty > 1 has_start_date < 1936.01.02
        has_any_custom_difficulty_setting = no game_rules_allow_achievements = yes }
    happened = { has_country_flag = achievement_has_joined_faction }
}
```
**Shape:** `token = { id possible happened }`, numeric `id`, optional `hidden`;
only top-level fields in shipped vanilla. `hidden = yes` on `vojtek_
commander`. CLAIM(achievements-shape) CLAIM(achievements-hidden)
**`possible`/`happened`:** `possible` filters achievements on game start;
`happened` checks unlock. `possible` triggers in vanilla incl `is_ironman`,
`difficulty`, `has_start_date`, `has_any_custom_difficulty_setting`, `game_
rules_allow_achievements`, `tag`, `original_tag`, `has_country_flag`; `happened`
uses ordinary triggers + vanilla achievement-specific checks. Scope not stated
in shipped in-file comments. CLAIM(achievements-possible-happened)
CLAIM(achievements-triggers) `game_rules_allow_achievements` returns true if
all active game-rule options allow achievements. CLAIM(achievements-triggers)
**External `[unverified]`:** no `name`/`description` key; no shipped in-game
loc key for `friend_in_need`; titles/success text + external Steam registration
can't be verified; `id` id space not proven. CLAIM(achievements-external-unverified)
**Scope/loading:** single file; replacing removes vanilla. **Traps:** `possible`
vs `happened`; `id` reuse; `is_ironman`; `game_rules_allow_achievements`;
achievements vs `ribbons`, `common/medals`, `unit_medals`. CLAIM(achievements-shape)

## `synchronized_dynamic_tokens/`

Synchronized dynamic-token names. `common/synchronized_dynamic_tokens` = 1
file (`tokens.txt`); no shipped `documentation.md`; grammar read from vanilla
usage in `common/synchronized_dynamic_tokens/tokens.txt`. CLAIM(synchronized-dynamic-tokens-file-count)

```txt
# one bare token per line; no key = value
aluminium
```
**Shape:** bare token per line; no wrapper/keys; no per-entry values. Vanilla
has 53 tokens incl `aluminium`, `GER_mefo_bills_mission`, `operation_*`,
`TUR_kemalist_army_officers_*`, `*_tank_chassis`, `support_equipment`.
CLAIM(synchronized-dynamic-tokens-shape) CLAIM(synchronized-dynamic-tokens-list)
**Purpose `[unverified]`:** no shipped `documentation.md` or docs references;
consumer syntax unproven. `documentation/dynamic_variables_documentation.md`
documents `days_mission_timeout@GER_mefo_bills_mission`; `GER_mefo_bills_
mission` listed here + used in `common/decisions/GER.txt`; registration point
not proven. CLAIM(synchronized-dynamic-tokens-purpose-unverified)
CLAIM(synchronized-dynamic-tokens-days-mission)
**Scope/loading:** `common/synchronized_dynamic_tokens/`; add lines, don't
rename referenced tokens; if replacing file, keep vanilla. **Traps:** key=
value; confusing with `synchronized` multiplayer checksums; can't infer scope.
CLAIM(synchronized-dynamic-tokens-shape)

## Cross-cutting traps

Cosmetic/UI; missing sprites render placeholders, missing texture files log;
verify visually + `error.log`. CLAIM(missing-sprite-silent) Unknown ids can
silently do nothing. File rules above. CLAIM(additive-subfolders) CLAIM(full-file-replace)
