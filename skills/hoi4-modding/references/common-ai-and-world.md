# Common AI and World Systems
**measured on 1.20.1.0 2026-12-11**

Per-system reference for HOI4 `common/` folders that affect AI behaviour and world state. Dense and skimmable; no filler. Where vanilla ships no `documentation.md`, the grammar was read from vanilla usage in `<path>`.

---

## common/ai_areas/

**File count:** 1 `.txt` file

**What it is for:** Defines *strategic regions* and *continents* used by the AI for navigation, invasion planning, and theatre assignment. CLAIM(ai-areas-strategic-regions) Each region maps province IDs to named areas.

**Minimal working syntax:**
```txt
region_name = {
    strategic_regions = { 123 456 # province IDs }
    # or
    continents = { region_name }
}
```

**Vanilla example (excerpt):**
```txt
scandinavia = {
    strategic_regions = {
        11 # Southern Norway
        191 # Northern Norway
    }
}
```

**Required keys:** `strategic_regions` (land) or `continents` (high-level grouping).

**Optional keys:** None documented beyond the above.

**Scope/loading notes:** Loaded once at game start from `common/ai_areas/default.txt`. One file only; no subfolder support.

**Traps modders hit:** Adding a new region works, but province IDs must match the current map. Renaming an existing region may break AI navigation scripts that reference the name. CLAIM(ai-areas-regions-ids) Do not remove existing province assignments without also updating all AI scripts that depend on them.

---

## common/ai_equipment/

**File count:** 22 `.txt` files (ENG, FRA, GER, HUN, ITA, JAP, SOV, USA plus generic) + `_documentation.md`

**What it is for:** AI equipment design scripts. Each `<country>.txt` defines tank, tank destroyer, artillery, anti-air, flame, and modern variants with `target_variant` modules, `allowed_modules`, and `priority` modifiers. The AI uses these to decide what to produce and upgrade.

**Minimal working syntax (GER_tank.txt excerpt):**
```txt
GER_light_tanks = {
    category = land
    available_for = { GER }
    roles = { land_light_tank }
    priority = { factor = 1000 }
    great_war_tank_default = {
        history = yes
        target_variant = {
            match_value = 1000
            type = light_tank_chassis_0
            modules = {
                main_armament_slot = tank_heavy_machine_gun
                turret_type_slot = tank_light_one_man_tank_turret
            }
        }
        allowed_modules = { tank_heavy_machine_gun ... }
    }
}
```

**Required keys:** `category`, `available_for` (country tag), `roles`, `priority`.

**Optional keys:** `blocked_for`, `history`, `target_variant`, `allowed_modules`, per-design `enable` triggers, per-design `priority` modifiers.

**Scope/loading notes:** 22 country-specific files + 3 generic files (`generic_naval.txt`, `generic_planes.txt`, `generic_tank.txt`) loaded from `common/ai_equipment/`. Each country file is independent; the AI cycles through them by tag.

**Traps modders hit:** `target_variant` module slots must match the equipment category. CLAIM(ai-equipment-target-variant) Adding a new country file does not automatically make the AI use it — the country tag must also be referenced in `available_for`. Module names are strict; a typo silently produces no design. CLAIM(ai-equipment-allowed-modules) `priority` modifiers stack — unexpected `factor = 0` can suppress all design activity. CLAIM(ai-equipment-priority-stack)

---

## common/ai_faction_theaters/

**File count:** 1 `.txt` + `_documentation.md`

**What it is for:** Defines *theaters* (geopolitical regions) with `regions` (province lists), `cancel` conditions, and `ai_will_do` priority modifiers. Used by the faction AI to decide where to commit forces.

**Minimal working syntax (excerpt):**
```txt
western_europe = {
    name = theater_western_europe
    regions = {
        19 # Northern France
        5  # Benelux
    }
    ai_will_do = {
        base = 0
        modifier = { add = 1 original_tag = GER has_war_with = FRA }
    }
}
```

**Required keys:** `name`, `regions`.

**Optional keys:** `cancel` (trigger to dissolve the theater), `ai_will_do` (priority modifiers).

**Scope/loading notes:** Single file `common/ai_faction_theaters/ai_faction_theaters.txt`. Theaters are global; any country can reference them via `original_tag` or country-scope triggers.

**Traps modders hit:** `regions` lists province IDs — these are map-dependent and will break on map changes. CLAIM(ai-faction-theaters-region-ids) The `cancel` trigger is checked every AI tick; a missing or buggy trigger leaves the theater stuck. CLAIM(ai-faction-theaters-cancel-trigger) `ai_will_do` modifiers use `original_tag` (faction leader) or country-scope; mixing scopes causes silent no-ops.

---

## common/ai_navy/

**File count:** 8 fleet template files, 8 goal files per country, 8 taskforce template files + 1 generic + `_documentation.md`

(61 total `.txt` files across subdirectories)

**What it is for:** Goal-based naval AI. Replaces the old mission-priority system. The AI scores *goals* (high-level operations) and *objectives* (goal + target combinations) to decide navy deployment.

**Minimal working syntax (goals_GER.txt excerpt):**
```txt
convoy_protection = {
    objective_type = convoy_protection
    available_for = { GER }
    min_priority = 3
    max_priority = 8
}
```

**Required keys:** `objective_type`, `min_priority`, `max_priority`.

**Optional keys:** `available_for`, `blocked_for`.

**Objective types:** `naval_invasion_support`, `naval_invasion_defense`, `mines_sweeping`, `coast_defense`, `convoy_protection`, `convoy_raiding`.

**Scope/loading notes:** 8 country-specific goal files + 1 generic file in `common/ai_navy/goals/`. Fleet templates in `fleet/`, taskforce templates in `taskforce/`. All loaded at game start.

**Traps modders hit:** `objective_type` must be one of the six listed types — misspelling causes the goal to be ignored. CLAIM(ai-navy-objective-type) `min_priority` must be `<= max_priority`; inverted values produce no scoring. CLAIM(ai-navy-priority-inversion) Goal importance (0-1) from objectives is multiplied into the goal's priority range; forgetting to set objective importance defaults to 0.5 but can be overridden per-objective.

---

## common/ai_attitudes.txt

**File count:** 1 file (19 lines)

**What it is for:** Defines the 16 attitude states the AI can adopt toward another nation. Each attitude sets flags war/peace behaviour (ally, guarantee, vassalize, etc.).

**Minimal working syntax:**
```txt
attitude_neutral = {
}
```

**All 16 vanilla attitudes** (key names only):
```
attitude_neutral, attitude_ally, attitude_befriend, attitude_protect,
attitude_threat, attitude_warn, attitude_ignore, attitude_ally,
attitude_vassalize, attitude_coalition, attitude_weaken, annex,
antagonize
```

**Required keys:** Essentially none — most attitudes have an empty block `{}`. Specific flags (`antagonize`, `annex`, `ally`, etc.) are set via separate AI decision scripts, not inside this file's blocks.

**Scope/loading notes:** Loaded from `common/ai_attitudes.txt`. Read by the AI attitude evaluator; each attitude key is a static identifier.

**Traps modders hit:** Adding a new attitude key does nothing by itself — the attitude must be referenced by AI decision logic elsewhere. CLAIM(ai-attitudes-new-key) Removing an existing key can break vanilla AI behaviour. The `ROOT` scope in attitude effects refers to the country whose attitude is being set; `FROM` refers to the target.

---

## common/ai_personalities.txt

**File count:** 1 file (11 lines)

**What it is for:** Defines AI *personalities* that weight attitude choices. Each personality gives a country a default set of attitude preferences.

**Minimal working syntax:**
```txt
ai_balanced = {
}
```

**Vanilla personalities (key names only):** `ai_balanced` is the only one in 1.20.1.0.

**Required keys:** None — personalities can be empty blocks; effects are applied via `ai_personality` in country files.

**Scope/loading notes:** Loaded from `common/ai_personalities.txt`. Personalities are referenced by `ai_personality` in country definition files (e.g., `common/countries/germany.txt`).

**Traps modders hit:** No personalities beyond `ai_balanced` ship by default. Adding a new personality key requires corresponding AI code to read it; otherwise it is silently ignored. CLAIM(ai-personalities-only-one) Personalities do not override `ai_attitudes` — they merely weight the existing attitude choices.

---

## common/aces/

**File count:** 1 `.txt` file

**What it is for:** Ace pilot definitions and modifier groups. Defines `modifiers` (fighter_good, bomber_genius, etc.) that affect air combat stats (attack, speed, agility) based on ace quality.

**Minimal working syntax (excerpt):**
```txt
modifiers = {
    fighter_good = {
        type = { fighter heavy_fighter interceptor }
        chance = 0.9
        effect = {
            air_attack_factor = 0.03
            air_maximum_speed_factor = 0.03
        }
    }
}
```

**Required keys:** `modifiers > {}` block.

**Optional keys per modifier:** `type` (fighter/bomber/scope), `chance` (0-1 roll chance), `effect` (air combat stat modifiers).

**Scope/loading notes:** Loaded from `common/aces/00_aces.txt`. Modifiers are referenced by air combat code and by AI scoring scripts.

**Traps modders hit:** `type` must match valid equipment tokens (`fighter`, `heavy_fighter`, `interceptor`, `strategic_bomber`, `cas`, `tactical_bomber`, `naval_bomber`). `chance` below 0 or above 1 defaults to 0. CLAIM(aces-chance-out-of-range) Modifier tags are not appended — reusing a tag in a MOD overwrites the vanilla entry, not appends to it. CLAIM(aces-modifier-tag-overwrite)

---

## common/weather.txt

**File count:** 1 file

**What it is for:** Defines terrain‑based weather modifiers, settings (temperature, mud, snow, arctic water), duration ranges, and weather effects (visual + entity spawn). Used by the map renderer and combat modifiers.

**Minimal working syntax (excerpt):**
```txt
terrain_modifiers = {
    mud = {
        terrain = { type = "mountain" value = -0.3 }
        terrain = { type = "plains" value = 0.5 }
    }
    settings = {
        temperature = {
            temperature_variation = 2.0
            max_temperature_change = 6.0
        }
    }
}
```

**Required keys:** `terrain_modifiers` and `settings` are the two top-level blocks.

**Optional keys:** `weather_effects` (entity spawn), `chance_increase`, `performance` (provinces_per_update etc.).

**Scope/loading notes:** Single file `common/weather.txt` loaded at game start. Weather cycles dynamically per-province; the `settings` block configures the global RNG parameters.

**Traps modders hit:** `terrain` values are *additive chances* (not percentages). Mud values modify terrain‑type chances after the base terrain is determined. CLAIM(weather-terrain-additive) `temperature` values are in °C; negative = cold, positive = hot. The `temperature` block under `settings` controls the RNG range, not direct province temperatures. Confusing the two is a common modder error. CLAIM(weather-temperature-celsius)

---

## common/factions/

**File count:** 1 `_documentation.md` + 7 subdirectories: `goals/` (8 per‑country files), `icons/`, `member_upgrades/`, `rules/` (16 `.txt` + `groups/`), `templates/` (17 `.txt` files), `upgrades/`

**What it is for:** Faction system — countries can form factions (Allied/Axis/Comintern), manage faction goals, rules, member upgrades, and initiative spending.

**Minimal working syntax (factions/rules/joining_rules.txt excerpt):**
```txt
joining_rule = {
    # SCOPE = joining country
    trigger = { ... }
    modifier = { ... }
    ai_will_do = { factor = 100 }
}
```

**Minimal working syntax (faction_templates axis.txt):**
```txt
axis = {
    name = "Faction Axis"
    manifest = faction_goal_axis
    goals = { ... }
    default_rules = { ... }
}
```

**Required keys:** Varies by file type. For templates: `name`, `manifest`. For rules: `type`, `trigger`.

**Optional keys:** `available`, `visible`, `auto_complete`, `can_remove`, `peace_action_modifiers`, `ai_will_do`, `ratio_progress`, `progress_sections`.

**Scope/loading notes:** Faction templates in `common/factions/templates/`. Rules in `common/factions/rules/`. Loaded at game start; faction creation is driven by AI strategy or player action.

**Traps modders hit:** `manifest` must reference a valid `faction_goal_id` defined in `common/factions/goals/` (not in `common/factions/` directly). CLAIM(factions-manifest-reference) `available` and `visible` triggers use `ROOT` = faction leader scope. Joining rules that are too restrictive can prevent AI from forming factions entirely. CLAIM(factions-joining-rules-restrictive) `auto_complete = yes` on continuous goals progress based on ratio of completed/total collection size — mis‑specifying collections breaks progress.

---

## common/resources/

**File count:** 1 `.txt` + `_documentation.md`

**What it is for:** Defines the 7 strategic resources in HOI4: oil, aluminium, rubber, tungsten, steel, chromium, coal. Each has an `icon_frame`, `cic` (country icon colour), and `convoys` (convoy space per unit).

**Minimal working syntax:**
```txt
resources = {
    oil = { icon_frame = 1 cic = 0.125 convoys = 0.1 }
    aluminium = { icon_frame = 2 cic = 0.125 convoys = 0.1 }
    # ... etc
}
```

**Required keys:** None individually, but every resource entry should include `icon_frame`, `cic`, and `convoys` for consistency.

**Optional keys:** None beyond the three fields.

**Scope/loading notes:** Single file `common/resources/00_resources.txt`. Referenced by equipment definitions, trade logic, and UI code. All 7 resources are always present; removing one causes crashes or missing-icons in the ledger.

**Traps modders hit:** `convoys` values affect how many convoys a unit occupies in trade/transport. `cic` is the colour index used in the country ledger — changing it affects UI colours. `icon_frame` is a 1‑based index into the game's icon atlas; using a non‑existent frame produces a blank icon with no error. CLAIM(resources-icon-frame-blank)

---

## common/timed_activities/

**File count:** 1 `.txt` file

**What it is for:** Defines timed country activities that run on a schedule, currently only `stage_coup`. The `equipment_need` field links the activity to equipment production requirements.

**Minimal working syntax:**
```txt
stage_coup = {
    equipment_need = {
        infantry_equipment = 1000
    }
}
```

**Required keys:** `equipment_need` (equipment type + minimum count).

**Optional keys:** None documented.

**Scope/loading notes:** Single file `common/timed_activities/00_stage_coup.txt`. The activity system runs periodic checks; if `equipment_need` is not met, the activity may be postponed or canceled.

**Traps modders hit:** `equipment_need` is a *minimum requirement* — having exactly the stated amount may still trigger the activity if the check is `>=`. CLAIM(timed-activities-equipment-need) The activity only fires if the country is eligible (at war, has focus, etc.); the file alone does not guarantee the event. Currently only `stage_coup` exists; adding new activities requires corresponding Lua/C++ support.

---