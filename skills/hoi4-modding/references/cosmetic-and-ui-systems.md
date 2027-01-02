# Cosmetic and UI systems

measured on 1.20.1.0 2026-12-11 — orientation entries, not deep documentation.
Cosmetic/UI-tier `common/` systems; every coverage row `partial`. Sprites,
textures, GFX pipeline: [gfx-and-assets.md](gfx-and-assets.md); general small
systems: [small-systems.md](small-systems.md); `common/medals` vs
`unit_medals`: [misc-systems.md](misc-systems.md). File counts are recursive
per `common/` entry; inner counts measured from vanilla. Loading (repo-level):
new `.txt` filenames add CLAIM(additive-subfolders); a mod file with the same
relative path replaces vanilla wholesale CLAIM(full-file-replace); per-key
merge behavior not re-verified. `[unverified]` in claims = read off shipped
vanilla/docs, not checked in-game.

## `frontend/`

Title-screen backgrounds. `common/frontend` = 1 file; vanilla
`frontend/backgrounds/base_backgrounds.txt` holds 27 keyed backgrounds. No
shipped `documentation.md`; grammar read from vanilla usage in
`common/frontend/backgrounds/base_backgrounds.txt`. CLAIM(frontend-file-count)

```txt
load_lar = { dlc_allowed = "La Resistance" }   # key = .dds stem; optional dlc_allowed
# optional locale = "simp_chinese"; optional gfx = <sprite-override>
```
Or vanilla `load_1 = { }`. **Keys:** key + artwork required; `dlc_allowed`,
`locale`, `gfx` optional. Key names match `gfx/loadingscreens/<key>.dds`.
CLAIM(frontend-key-matches-loadingscreen) CLAIM(frontend-optional-keys)
**GFX:** `GFX_<key>_small` icon sprite must exist (vanilla `GFX_load_1_small`).
CLAIM(frontend-small-icon-sprite) **Main sprite `[unverified]`:**
`interface/frontendmainviewbg.gfx` says `GFX_frontend_bg` is swapped by the
background manager; in-file comment says `gfx` defaults `GFX_frontend_bg_basic`;
shipped comments conflict. CLAIM(frontend-main-sprite)
**Scope/loading:** `.txt` under `common/frontend/`; vanilla nests under
`backgrounds/`. **Traps:** `_small` sprite; key/sprite mismatch; DLC name;
`locale` auto-pick; `gfx` value semantic. CLAIM(frontend-key-matches-loadingscreen)

## `profile_backgrounds/`

Career Profile backgrounds. `common/profile_backgrounds` = 1 file; no shipped
`documentation.md`; grammar read from vanilla usage in
`common/profile_backgrounds/00_profile_background.txt`. CLAIM(profile-backgrounds-file-count)

```txt
profile_backgrounds = {
    1 = { icon = GFX_profile_background_1_1 }   # icon required; tag optional
}
```
**Keys:** numeric; vanilla `1..21`. Required `icon`; optional `tag`. `icon`
= GFX sprite (`GFX_profile_background_*`; `interface/career_profile/
profile_backgrounds.gfx`). CLAIM(profile-backgrounds-shape)
CLAIM(profile-backgrounds-optional-tag) **Unlocks:** `# default`, `# starting
unlocked`, `# unlocked at N CP`, `tag` are comments in vanilla; no unlock key;
`tag` semantic `[unverified]`. CLAIM(profile-backgrounds-unlock-source)
**Scope/loading:** `common/profile_backgrounds/`. **Traps:** key collisions;
icon vs texture; expecting scriptable unlocks; sprite type.
CLAIM(profile-backgrounds-shape)

## `profile_pictures/`

Career Profile pictures. `common/profile_pictures` = 1 file; no shipped
`documentation.md`; grammar read from vanilla usage in
`common/profile_pictures/00_profile_picture.txt`. CLAIM(profile-pictures-file-count)

```txt
profile_pictures = {
    1 = { icon = GFX_profile_picture_goal_continuous_armor_production }
    # optional tag = GER in later vanilla entries
}
```
**Keys:** numeric; vanilla `1..109`. Required `icon`; optional `tag`. `icon`
= existing GFX sprite; vanilla reuses `GFX_profile_picture_*`, focus/event/
goal sprites; match sprite type (`interface/career_profile/profile_pictures.
gfx`, [gfx-and-assets.md](gfx-and-assets.md)). CLAIM(profile-pictures-shape)
CLAIM(profile-pictures-optional-tag) **Unlocks:** `# unlocked at N CP`, `#
unlocked by awards`, `# starting unlocked`, `# default` comments; no unlock
key. CLAIM(profile-pictures-unlock-source) **Scope/loading:**
`common/profile_pictures/`. **Traps:** `icon` existence; `tag` `[unverified]`;
numeric collisions; key order. CLAIM(profile-pictures-shape)

## `collections/`

Named or anonymous scopeable-object collections. `common/collections` = 3
files: `_documentation.md`, `collections.txt`, `generic_collections.txt`.
Ships `_documentation.md`, **not** `documentation.md`; generated
`documentation/script_collection_input.md`, `documentation/script_collection_
operator.md`. 74 named vanilla collections. CLAIM(collections-file-count)

```txt
faction_members = { input = game:scope operators = { faction_members } }
# name optional; top-level key; no `collections` wrapper
```
```txt
collection_size = { input = collection:faction_members value > 3 }
```
**Shape:** `input` required; `operators`, `name` optional in vanilla; `name`
= optional loc key. `operators` includes `limit = { ... }`, `faction_members`,
`owned_states`, `controlled_states`, `country_and_all_subjects`, `is_core_of`,
`is_not_core_of`; `limit` condition gets `SCOPE=element`, `PREV`, `ROOT=
PREV.ROOT`, `FROM=PREV.FROM`, like `every_*`. CLAIM(collections-input-operators)
CLAIM(collections-scope-contract) **Inputs/refs:** `collection:NAME`, `game:
scope`, `game:all_countries`, `game:all_states`, `game:all_possible_
countries`, `game:all_majors`, `game:empty`, `country:faction_members`,
`constant:NAME`, `collection:` chains, anonymous blocks. CLAIM(collections-reference-prefixes)
**Consumers:** `collection_size`, `any_collection_element`, `all_collection_
elements`, `count_in_collection`, `collection_contains`, `has_resources_in_
collection`; `every_collection_element`. CLAIM(collections-consumers)
**Doc conflicts `[unverified]`:** `_documentation` shows top-level `limit`;
vanilla + generated use `operators`. Generated `limit` says `trigger`, vanilla
uses `limit`. `collection_size` comparisons are inclusive (`value > X` =
`value >= X`); supported operators `<`, `>`, `=`. CLAIM(collections-doc-conflicts)
**Scope/loading:** `.txt` in `common/collections/`. **Traps:** operator order;
country/state `limit`; correct `game:scope`; `constant:` support; `[unverified]`
key merge. CLAIM(collections-reference-prefixes)

## `ribbons/`

Career Profile ribbons. `common/ribbons` = 1 file (`00_ribbons.txt`); 36
vanilla ribbons. No shipped `documentation.md`; grammar read from vanilla
usage in `common/ribbons/00_ribbons.txt`. CLAIM(ribbons-file-count)

```txt
ribbons = { going_through_not_around = {
    name = "CAREER_PROFILE_GOING_THROUGH_NOT_AROUND"
    description = "CAREER_PROFILE_GOING_THROUGH_NOT_AROUND_DESCRIPTION"
    quote_text = "CAREER_PROFILE_BACKUP_QUOTE_05"
    frames = { 1 1 1 1 }
    colors = { {63.0 96.0 57.0 1.0} {48.0 51.0 60.0 1.0}
               {255.0 227.0 143.0 1.0} {211.0 181.0 128.0 0.0} }
    happened = { career_profile_check_value = { forts_with_max_defense_defeated > 0 } }
    # debug = { forts_with_max_defense_defeated }
} }
```
**Required in shipped vanilla:** `name`, `description`, `quote_text`, `frames`,
`colors`, `happened`; `name`/`description`/`quote_text` loc keys. Optional
`debug` (17/36); `debug` lists tracked stat keys. No formal engine doc;
"required" = set on all vanilla. CLAIM(ribbons-shape) CLAIM(ribbons-debug)
**Frames/colors:** 4 frame numbers per sprite layer; 4 `{R G B A}` rows;
vanilla floats `0..255`, alpha `0`/`1`. Vanilla comments name layer order:
base, rivet, middle rivet, star/leaf/chrysanthemum. CLAIM(ribbons-frames-colors)
**`happened`:** `career_profile_check_value`, `career_profile_set_temp_
variable`, `add_to_temp_variable`, `check_variable`, `career_profile_check_
ratio`, `career_profile_has_player_flag`, `career_profile_check_playthrough_
value`, `OR`, `AND`, `has_*`; `career_profile_set_temp_variable`; scope not
stated in shipped. CLAIM(ribbons-happened) **Scope/loading:** `ribbons`
wrapper. **Traps:** renderer binding `[unverified]`; `common/medals`
(bronze/silver/gold) vs `common/unit_medals` vs `ribbons`. CLAIM(ribbons-shape)

## `unit_medals/`

Per-unit military medals. `common/unit_medals` = 1 file (`00_default.txt`);
108 vanilla medals. No shipped `documentation.md`; grammar read from vanilla
usage in `common/unit_medals/00_default.txt`. CLAIM(unit-medals-file-count)

```txt
@cost = 30
unit_medals = { iron_cross_second_class = {
    available = { should_have_german_medals_trigger = yes }
    frame = 1
    icon = "GFX_medal_icon_ger"
    cost = @cost
    unit_modifiers = { army_org_factor = 0.1 }
    ship_modifiers = { navy_org_factor = 0.1 }
    officer_xp = 100
} }
```
**Required per shipped vanilla:** `available`, `frame`, `icon`, `cost`,
`officer_xp`, `unit_modifiers`, `ship_modifiers`; vanilla fills `unit_
modifiers` 108/108, `ship_modifiers` 102/108; 6 unit-only. Formal required/
optional per key not shipped; `@cost` file-scoped alias. CLAIM(unit-medals-shape)
**Modifier split:** if only `unit_modifiers` or `ship_modifiers` is filled,
medal can't be awarded to the other type. `leader_modifiers` (shipped comment)
applies unit modifiers to all units under them, "similarly to traits."
CLAIM(unit-medals-modifier-split) **Modifier list `[unverified]`:** shipped
comment lists a non-exhaustive in-file set (`army_morale`, `army_org`, `recon_
factor`, `max_dig_in`, `army_attack_factor`, `army_defence_factor`, ...); check
`documentation/modifiers_documentation.md`. CLAIM(unit-medals-modifier-list)
**Icon/frame:** `icon` = frame-strip sprite; `frame` picks frame; `interface/
medals.gfx` `GFX_medal_icon_ger` `noOfFrames=4`, `GFX_medal_icon_chl`
`noOfFrames=12`. CLAIM(unit-medals-icon-frames) **Loc:** `<id>`, `<id>_desc`
(e.g. `ROM_military_virtue_medal`, `ROM_military_virtue_medal_desc`).
CLAIM(unit-medals-loc) **Other hooks `[unverified]`:** shipped comment
`one_time_effect will NOT be run when awarded to a ship`; no active vanilla
`one_time_effect`; conflicting spelling `leader_modifiers` vs commented
`leader_modifier`. CLAIM(unit-medals-extra-hooks)
**Separation:** `common/medals` Career Profile vs `common/unit_medals` per-
unit. CLAIM(unit-medals-separation) **Scope/loading:** `unit_medals` wrapper;
`available` scope not stated `[unverified]`; `should_have_*_medals_trigger`
in `common/scripted_triggers/unit_medals_scripted_triggers.txt`. **Traps:**
frame off-by-one; `noOfFrames`; invalid modifier names not proven checked.
CLAIM(unit-medals-shape)

## `focus_inlay_windows/`

National-focus inlay components. `common/focus_inlay_windows` = 7 files:
shipped `documentation.md` + 6 vanilla inlays. Shipped `documentation.md`.
CLAIM(focus-inlay-windows-file-count)

```txt
my_inlay = {
    window_name = my_inlay_ui_window             # required .gui name
    internal = yes                               # optional; default no
    visible = { has_government = fascism }       # optional; false short-circuits
    scripted_images = { my_icon = { GFX_my_a = { has_war = yes } GFX_my_b = yes } }
    scripted_buttons = { my_button = {
        available = { has_political_power > 10 }   # optional
        click_effect = { add_political_power = -10 }  # country scope
    } }
    scripted_progressbars = { my_bar = { progress = my_progress_var } }
}
```
```txt
inlay_window = { id = my_inlay position = { x = 0 y = 0 }
    # override_position = { x = 0 y = 0 trigger = { ... } }   # vanilla
}
```
**Keys:** `window_name`. Optional `internal`, `visible`, `scripted_images`,
`scripted_buttons`, `scripted_progressbars`. Buttons `click_effect`, optional
`available`. `scripted_images`: `icon_name = { GFX_x = trigger_or_yes; ... }`;
**first matching**; `yes` last default. CLAIM(focus-inlay-windows-shape)
CLAIM(focus-inlay-windows-scripted-images) CLAIM(focus-inlay-windows-buttons)
**Binding:** `window_name` = `.gui` window; `scripted_images` icon = sub-
component of window/button; `scripted_buttons` name can share `scripted_
images`; progressbar needs `progressbartype`; `progress = variable`. CLAIM(focus-inlay-windows-progressbars)
**Include:** `id`, `position`; `position` syntax/scale like continuous focus;
any number per tree; `id` matches key. CLAIM(focus-inlay-windows-include)
**Scope:** triggers + `scripted_images` + `click_effect` = country scope;
`scripted_images` triggers use country scope of focus tree. CLAIM(focus-inlay-windows-scope)
**Vanilla:** `ger_inner_circle`, `cze_industry`. **Traps:** `.gui` names;
component vs sprite; `internal`. [scripted-gui.md](scripted-gui.md). CLAIM(focus-inlay-windows-shape)

---

Remaining systems (`unit_tags/`, `generation/`, `region_colors.txt`,
`graphicalculturetype.txt`, `alerts.txt`, `achievements.txt`,
`synchronized_dynamic_tokens/`, and cross-cutting traps) continue in
[cosmetic-and-ui-systems-b.md](cosmetic-and-ui-systems-b.md).
