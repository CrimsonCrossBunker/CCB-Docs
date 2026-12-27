---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: mods.scripting-and-services
title: Character Stats, Skills & Actions
language: en
status: active
doc_type: tutorial
audiences:
- mod-author
- api-user
- new-contributor
owners:
- CCB maintainers
reviewers:
- Documentation reviewers
review_interval_days: 90
last_human_reviewer: Pending human review
source_paths:
- data/lua/types/ccb_platform_v1.d.lua
- data/mods/Lua_First_Example/runtime/nano_tonic.lua
- data/mods/Lua_First_Example/runtime/behaviour.lua
source_symbols:
- CcbResult
- GameHandle
- CcbPlatformServices
- CcbPlatformStateScope
- CcbPlatformTasks
- CcbPlatformPresentation
- CcbPlatformInteractionApi
source_queries: []
source_fingerprint: 017138b192ff1d1788061d87fd7da1cd0547da5d9af3a62a7120d8984c175970
authority: api-contract
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 70e654bd6c8cebbd4f68ba243b458fd6de87d9add3f5ae745bce11f578ee32ff
prerequisites:
- mods.content-data-lua
depends_on: []
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: CCB contributors; verified against Cataclysm-Cleanwater-Bomb source.
example_validation_ids: []
api_version: '1'
deprecated: false
deprecation_replacement: null
risk_group: mods
risk_level: high
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/mods/scripting-and-services/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/mods/scripting-and-services/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/mods/scripting-and-services/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/mods/scripting-and-services/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua
- path: data/mods/Lua_First_Example/runtime/nano_tonic.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/mods/Lua_First_Example/runtime/nano_tonic.lua
- path: data/mods/Lua_First_Example/runtime/behaviour.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/mods/Lua_First_Example/runtime/behaviour.lua
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28mods.scripting-and-services%29%3A+&body=Document+ID%3A+mods.scripting-and-services%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Character Stats, Skills & Actions

With static items, monsters, and recipes defined, your Mod has a complete catalog of physical assets. This chapter brings characters and runtime actions to life: registering safe named callbacks, validating live handles and result envelopes, reading and modifying character attributes, limb HP, and cash balances, training skills, proficiencies, and missing progression unlocks, scheduling everyday character activities like reading or item pickup, storing per-entity variables and persistent Mod state, and opening replay-safe choice menus.

For deeper dives into specialized character subsystems, continue to [Food, Medicine, Vitamins & Wounds](food-medicine-and-wounds.md) · [Effects, Mutations & Bionics](effects-mutations-and-bionics.md) · [Spells & Martial Arts](spells-and-martial-arts.md). Keep these API dictionaries handy while coding: [Services Overview](../api/lua/v1/reference/services.md) · [Characters & Stats Reference](../api/lua/v1/reference/services-characters.md) · [State, Tasks & Presentation](../api/lua/v1/reference/state-tasks-presentation.md) · [Return Contracts & Pitfalls](../api/lua/v1/reference/services-contracts.md).

## Runtime Handler Architecture

In CCB, you almost never hand raw anonymous closures directly to items, spells, or timers. Instead, every callback follows a two-step **"register by stable ID, then reference by ID"** contract:

```lua
local ccb = require("ccb")

-- Register "my_mod_nano_use" with payload schema version 1 for save-safe timer dispatch
ccb.runtime.handler("my_mod_nano_use", function(context)
    -- Verify the character handle is still live before reading or mutating state
    if not context.character or not context.character:is_valid() then
        return 0
    end
    context:message("Nano-injector self-check nominal...", "info")
    -- Item use handlers return charges consumed; 0 leaves current charges intact
    return 0
end, 1)
```

Why register callbacks by string ID?

1. **Save/load task recovery**: pending turn timers cannot serialize raw memory closures to JSON, so CCB saves `"my_mod_nano_use"` plus its payload version and reconnects it cleanly when the save reloads.
2. **Deterministic replays and co-op**: every callback boundary routes through deterministic named dispatch.
3. **Zero-restart hot reload**: reloading scripts in-game swaps the function behind `"my_mod_nano_use"` in place — existing items, spells, and hooks immediately run your updated code.
4. **Fault isolation**: if a handler throws a Lua runtime error, CCB logs the stack trace to `debug.log` and aborts only that single callback without crashing the session.

Core `ccb.runtime` registration and cross-Mod calls:

- `ccb.runtime.handler(id, callback, payload_version?)`:
    - `id` (`string`, required): unique handler name inside your Mod, referenced by `:on_use`, spell callbacks, `ccb.tasks.after`, `ccb.runtime.on`, and `ccb.runtime.hook`.
    - `callback` (`function`, required): function executed on dispatch. Its payload argument depends on the caller (`ItemUseContext` for item activation, `PlatformTaskPayload` for timers, or an event table).
    - `payload_version` (`integer`, optional): schema version for persisted timer payloads; pass `1` whenever `ccb.tasks` schedules this handler.
- **When `ccb.services.*` is available**: live world services work inside runtime callbacks once `world_ready` has fired. Note that pure evaluation callbacks (such as dialogue condition predicates or enchantment stat formulas) execute in a **read-only phase** where mutating world state is rejected; perform mutations inside action callbacks, `:on_use` handlers, events, or scheduled tasks.
- **Cross-Mod calls**: invoke named handlers provided by other active Mods safely via `ccb.runtime.call_number(id, ...)` (passes numbers and returns one finite number), `ccb.runtime.call_character(id, character_handle)`, or `ccb.runtime.call_creature(id, creature_handle)` — CCB rebinds handles across isolated Mod Lua VMs automatically.

## Handles and Result Contracts

Before mutating attributes, skills, or inventories, get comfortable with the two foundational types returned across the platform: `GameHandle` and `CcbResult`.

### Live Handles and Validity

A `GameHandle` is a generation-bound token pointing to one **specific live instance** currently in the game world (the player avatar, an NPC, a monster, an individual item, a vehicle, a faction camp, or a computer terminal).

Why use generation-bound tokens instead of raw C++ pointers? Because monsters die, reality-bubble submaps unload as the player walks away, and items relocate or transform into new instances. Whenever an entity dies, unloads, or changes container identity, its `identity_generation` advances and every older handle becomes invalid immediately:

```lua
-- Confirm a handle still points to a live, loaded creature in the current world
local function ensure_live_creature(handle)
    if not handle or not handle:is_valid() then
        return false
    end
    -- "creature" covers avatars, NPCs, and monsters alike
    return handle.kind == "creature"
end
```

Three ironclad `GameHandle` rules:

- **Always check `handle:is_valid()` before use**: returns `true` only while the exact entity remains live and loaded. Calling `handle:status()` returns a `CcbResult` explaining why a stale or dead handle failed.
- **Inspect diagnostic tags when needed**: `handle.kind` reports the broad storage kind (`"creature"`, `"item"`, `"vehicle"`, `"vehicle_part"`, `"camp"`, `"computer"`), and `handle.subtype` reports `"avatar"`, `"npc"`, `"monster"`, etc.
- **Never cache handles across callbacks**: **never** store a `GameHandle` in a module-level `local` variable, global table, or `ccb.state`! Fetch fresh handles inside each callback (e.g. `ccb.services.handles.avatar()`), or pass the handle in the `actor` parameter of `ccb.tasks.after` so CCB persists its stable entity UID for you. Also remember that item-relocating calls (`activities.drop_item`, `pickup_item`, `ItemUseContext:transform`) **immediately retire** the input item handle.

### Checking Results and Typed IDs

To prevent passing a monster ID where an item ID is expected — or mixing up local bubble offsets with absolute world coordinates — CCB services take typed value constructors and return explicit `CcbResult` envelopes.

Everyday value constructors:

```lua
local ccb = require("ccb")
local types = ccb.services.types

-- Validated GameId constructors catch wrong definition kinds at the argument boundary
local cell_id  = types.id("item", "lua_first_cleanwater_cell")
local torso_id = types.id("body_part", "torso")
local buff_id  = types.id("effect", "happy")
-- Durations support turn/turns, seconds, minutes, hours, and days (here: 30 turns)
local buff_dur = ccb.services.time.duration(30, "turn")
-- Absolute map-square coordinate inside the loaded reality bubble (z = 0 is ground level)
local tile_pos = ccb.services.coords.tripoint_abs_ms(120, 145, 0)
```

- `ccb.services.types.id(kind, value)`: builds a validated `GameId` (`"item"`, `"item_group"`, `"monster"`, `"effect"`, `"body_part"`, `"damage_type"`, `"skill"`, `"proficiency"`, `"activity"`, `"mutation"`, `"bionic"`, `"spell"`, `"recipe"`, `"mission"`, `"terrain"`, `"furniture"`, `"morale"`, `"vitamin"`, `"json_flag"`).
- `ccb.services.types.null`: explicit empty placeholder value (preserves empty slots inside saved arrays or tables where Lua `nil` would delete the key).
- `ccb.services.time.duration(value, unit)`: builds a `TimeDuration` (`"turn"` / `"turns"`, `"seconds"`, `"minutes"`, `"hours"`, `"days"`, alongside `duration_from_turns(n)`, `infinite_duration()`, and `time.now()`).
- `ccb.services.coords.tripoint_abs_ms(x, y, z)`: builds an absolute map-square `TripointCoord` (`tripoint_rel_ms` for relative offsets, `tripoint_abs_omt` for overmap terrain tiles).

Understanding the **three return-value patterns** in `ccb.services` (full breakdown in [Return Contracts & Pitfalls](../api/lua/v1/reference/services-contracts.md)):

1. **Entity reads and state mutations return `CcbResult`**: `{ ok = true, value = ... }` on success, or `{ ok = false, error = { code = "...", message = "..." } }` on rejection, **without throwing a Lua exception**. Branch gracefully on `if not res.ok then` for normal gameplay rejections, or wrap invariant steps in a small `unwrap` helper to fail fast with full diagnostics:

```lua
-- Unwrap a mandatory CcbResult, raising a descriptive Lua error if res.ok is false
local function unwrap(res, label)
    if not res.ok then
        local code = res.error and res.error.code or "unknown"
        local msg = res.error and res.error.message or ""
        error(string.format("%s failed [%s]: %s", label, code, msg))
    end
    return res.value
end
```

2. **Nearby perception queries (`creatures.nearby`, `characters.nearby`, `creatures.visible_monsters`)**: return a **bare page/summary table** (`page.items`, `page.total`) when the observer handle is valid, and return `{ ok = false, error = ... }` only when the observer handle or map is invalid. Guard them with `if page.ok == false then return end`.
3. **Pure value helpers and global snapshots (`time.snapshot()`, `turn()`, `random.int(a, b)`, `world.points_nearby(...)`)**: return plain values or tables directly with no `.ok` wrapper.

## Character Stats and Snapshots

`ccb.services.characters` is the primary service for inspecting and mutating player avatars and NPCs, working hand-in-hand with `creatures`, `needs`, and `effects`.

### Finding Characters and Snapshots

Grab the active player via `characters.avatar()` (or `handles.avatar()`), then read either a lightweight creature snapshot (`creatures.snapshot`) or a full character snapshot (`characters.snapshot`, aliased as `ccb.services.character_snapshot`):

```lua
local ccb = require("ccb")

-- Fetch the active player handle and verify it is valid (prefer context.character in item callbacks)
local avatar = ccb.services.characters.avatar()
if not avatar or not avatar:is_valid() then
    return
end

-- Read both the creature position snapshot and full character stats/carrying capacity (g and ml)
local c_snap = ccb.services.creatures.snapshot(avatar)
local full = ccb.services.characters.snapshot(avatar)
if not c_snap.ok or not full.ok then
    return
end

local pos = c_snap.value.position
local str = full.value.stats.strength
local carry_g = full.value.carrying.weight_grams
ccb.services.messages.add(
    string.format("STR %d, carrying %d g at (%d, %d, %d)", str, carry_g, pos.x, pos.y, pos.z),
    "info"
)
```

Core lookup and snapshot functions:

- `characters.avatar()` (aliased by `handles.avatar()` and `creatures.avatar()`): returns the active player `GameHandle` (or `nil`). Inside item `:on_use` or dialogue callbacks, prefer `context.character` so follower NPCs work automatically!
- `characters.snapshot(character, body_part_limit?)`: returns `CcbResult` whose `value` (`CcbCharacterSnapshot`) provides `stats` (`strength`, `dexterity`, `intelligence`, `perception` plus `*_base` and `*_bonus`), `stamina` / `stamina_max`, `hunger`, `thirst`, `sleepiness`, `focus`, `morale`, `radiation`, `bionic_power_kj` (kJ), `carrying` (`weight_grams` in `g`, `volume_ml` in `ml`), and `body_parts`.
- `creatures.snapshot(handle)`: returns `CcbCreatureSnapshot` with `position` (`TripointCoord` in `abs_ms`), `kind`, `name`, `hp`, `hp_max`, `speed`, `moves`, `pain`, `outside`, `underwater`, and `dead`.
- `characters.nearby(observer, options?)` and `creatures.nearby(observer, options?)`: query nearby characters or all creatures with `{ radius = 12, limit = 32, visible_only = true, attitude = "hostile" }`. Check `if page.ok == false then return end` before iterating `page.items`.

### Modifying Attributes and Mutable State

To grant permanent base stat upgrades, apply temporary attribute bonuses, or atomically adjust moves, focus, stored kilocalories, and wallet cash, call `characters.modify_attributes`, `characters.set_attributes`, and `characters.adjust`:

```lua
local ccb = require("ccb")
local chars = ccb.services.characters

-- Permanently add +1 base INT and +2 bonus PER; returns before/after attribute snapshots
local attr_res = chars.modify_attributes(avatar, {
    intelligence_base = 1,
    perception_bonus = 2,
})
if not attr_res.ok then return end

-- Atomically adjust mutable state: cash is in cents (2500 = $25.00), negative thirst quenches
local adj_res = chars.adjust(avatar, {
    moves = 100,
    focus = 15,
    stamina = 300,
    thirst = -30,
    stored_kcal = 250,
    cash = 2500,
})
if adj_res.ok then
    ccb.services.message("Updated balance: " .. tostring(adj_res.value.after.cash) .. " cents")
end
```

Key `ccb.services.characters` methods at a glance:

- **Attributes, state deltas, and identity**:
    - `characters.modify_attributes(char, deltas)` and `characters.set_attributes(char, values)`: add deltas or assign exact values on `strength_base`, `dexterity_base`, `intelligence_base`, `perception_base`, and their `*_bonus` counterparts (`value.before`, `value.after`).
    - `characters.adjust(char, adjustments)`: applies bounded integer deltas (`±1,000,000`) to `moves`, `pain`, `stamina`, `hunger`, `thirst`, `sleepiness`, `focus`, `radiation`, `painkiller`, `stored_kcal`, plus `cash` (**denominated in `cents`**, bounded to `±1,000,000,000`).
    - `characters.set_demographics(char, { age?, height_cm?, male? })`, `characters.get_gender(char)`, and `characters.set_gender(char, "male" | "female")`: inspect or update age (years), base height (`cm`), and gender.
    - `characters.has_profession(char, profession_id)`, `characters.has_flag(char, types.id("json_flag", "..."))`, `characters.kill_experience(char)` / `modify_kill_xp(char, delta)`: check professions/hobbies, trait flags, and kill XP.
- **Limb HP, armor, and combat damage**:
    - `characters.hp(char, body_part_id)`, `characters.hp_max(char, body_part_id)`, and `characters.hp_group(char, "ALL" | "ALL_MAJOR" | "ALL_MINOR")`: read single-limb or grouped HP totals.
    - `characters.heal(char, body_part_id, amount)` (`1..10000`), `characters.heal_all(char, amount)`, and `characters.hurt_all(char, amount)`: heal or damage limbs; `characters.set_hp(char, body_part_id, hp, native_fallback?)` assigns raw HP without clamping.
    - `characters.damage(char, damage_type_id, amount, options?)` (and `creatures.damage` when specifying an external `source` attacker): applies armor-mitigated typed damage; `characters.armor(char, damage_type_id, body_part_id)`, `characters.coverage(char, body_part_id)`, and `characters.limb_score(char, score_id)` inspect effective protection and limb scores.

### Physiological Needs and Effects

Pair `ccb.services.needs` and `ccb.services.effects` for everyday hydration, stamina, and timed status buffs (for full coverage of calories, vitamins, addictions, and wound treatment see **[Food, Medicine, Vitamins & Wounds](food-medicine-and-wounds.md)**; for custom `EffectType` builders, mutation trees, and CBM power see **[Effects, Mutations & Bionics](effects-mutations-and-bionics.md)**):

```lua
local ccb = require("ccb")
local types = ccb.services.types
local stim_id = types.id("effect", "adrenaline")

-- Reduce thirst by 40 and sleepiness by 10 (0 is quenched/rested, so pass negative deltas)
local needs_res = ccb.services.needs.modify(avatar, {
    stamina = 250,
    thirst = -40,
    sleepiness = -10,
})

-- Check presence with effects.has (res.ok validates the handle; res.value is the boolean)
local has_res = ccb.services.effects.has(avatar, stim_id)
if needs_res.ok and has_res.ok and not has_res.value then
    ccb.services.effects.add(
        avatar,
        stim_id,
        ccb.services.time.duration(5, "minutes")
    )
end
```

- **Need sign convention**: in `needs.modify` and `needs.set`, higher `stamina`, `focus`, and `oxygen` are better, whereas `0` is completely quenched/full/rested for `thirst`, `hunger`, `sleepiness`, and `radiation` — pass **negative** deltas to relieve them.
- **Prefer `effects.has` over `effects.get` for presence checks**: when an effect is absent, `effects.get` returns `ok = false` with `error.code == "not_found"`, whereas `effects.has(creature, effect_id, body_part?, min_intensity?)` cleanly returns `ok = true, value = false`.

## Skills, Proficiencies, and Progression

Long-term character growth in CCB spans **skill levels** (`ccb.services.skills`), **time-trained proficiencies** (`ccb.services.proficiencies`), and **random missing-unlock grants** (`ccb.services.progression`).

### Reading and Training Skills

Every skill tracks both a **practical level** (`practical`, subject to rust and modifiers) and a **theoretical level** (`knowledge`). Use `ccb.services.skills` to read effective levels, grant practice XP, or set exact skill states:

```lua
local ccb = require("ccb")
local skills = ccb.services.skills
local mech_id = ccb.services.types.id("skill", "mechanics")

-- skills.level accepts a raw skill ID string and returns effective skill level with modifiers
local lv_res = skills.level(avatar, "mechanics")
if lv_res.ok and lv_res.value < 3 then
    -- Raise both practical and theoretical mechanics level to 3 via native clamping rules
    skills.set_level(avatar, mech_id, 3)
else
    -- Otherwise grant practice progress capped at level 6 without multi-level jumps
    skills.practice(avatar, mech_id, 35, {
        cap = 6,
        practical = true,
        allow_multilevel = false,
    })
end
```

Core `ccb.services.skills` methods:

- `skills.level(char, raw_id_string)`: takes a raw string ID (such as `"mechanics"` or `"firstaid"`) and returns the character's effective numeric skill level.
- `skills.get(char, skill_game_id)`: takes `types.id("skill", "...")` and returns a `CcbSkillState` snapshot (`practical`, `practical_effective`, `practical_exercise_percent` in `0..99`, `practical_exercise_raw`, and `knowledge`).
- `skills.set_level(char, skill_game_id, level)`: assigns level through native `Character::set_skill_level`; for fine-grained control over separate practical/theory levels and exercise percentage, call `skills.set(char, skill_game_id, { practical = 3, knowledge = 4, exercise_percent = 50 })` (`knowledge` must be `>= practical`).
- `skills.practice(char, skill_game_id, amount, options?)`: awards skill practice with optional `{ cap?, practical?, allow_multilevel?, exercise_percent?, exercise_raw? }`.
- `skills.set_training(char, skill_game_id, enabled)`: toggles skill XP gain on or off; `skills.offered(teacher, student)` lists skills `teacher` can teach `student`; `skills.list(char, options?)` and `skills.definitions(options?)` paginate states and definitions.

### Granting and Advancing Proficiencies

Proficiencies (such as lockpicking, welding, or leatherworking) unlock by accumulating **practiced duration**. `ccb.services.proficiencies` lets you check mastery, add practiced `TimeDuration`, or grant a proficiency outright:

```lua
local ccb = require("ccb")
local profs = ccb.services.proficiencies
local lock_prof = ccb.services.types.id("proficiency", "prof_lockpicking")

-- has_id_text checks mastery by raw string ID; unknown IDs safely return false
local known = profs.has_id_text(avatar, "prof_lockpicking")
if known.ok and not known.value then
    -- Inspect current practiced TimeDuration and advance it by 30 minutes
    local st = profs.get(avatar, lock_prof)
    local add_time = ccb.services.time.duration(30, "minutes")
    if st.ok and st.value.practiced then
        profs.set_practiced_time(avatar, lock_prof, st.value.practiced + add_time)
    else
        -- Or grant immediately as a quest reward, bypassing prerequisite proficiencies
        profs.grant(avatar, lock_prof, { ignore_requirements = true })
    end
end
```

Core `ccb.services.proficiencies` methods:

- `proficiencies.has_id_text(char, id_text)`: fast boolean lookup by raw proficiency ID string.
- `proficiencies.get(char, prof_id)`: returns `practiced` and `remaining` as `TimeDuration` values; `proficiencies.definition(prof_id)` reports total `time_to_learn`.
- `proficiencies.grant(char, prof_id, { ignore_requirements? = boolean })` and `proficiencies.remove(char, prof_id)`: grant or strip a proficiency directly.
- `proficiencies.set_progress(char, prof_id, duration)` and `proficiencies.set_practiced_time(char, prof_id, duration)`: set practiced time (`set_practiced_time` removes the proficiency if negative, or learns it automatically once reaching threshold with prerequisites satisfied).
- `proficiencies.list(char, { include_known?, include_learning?, include_unstarted?, offset?, limit? })`: paginates proficiency progress on the character.

### Unlocking Random Missing Progression

Want a schematic cache or tome that picks one **not-yet-learned** recipe (or spell, mutation, or bionic) from a weighted pool — and cleanly reports if the player already knows them all? Call `ccb.services.progression.grant_random_missing`:

```lua
local ccb = require("ccb")
local types = ccb.services.types

-- Up to 64 same-kind GameIds; repeating an ID gives it extra selection weight
local pool = {
    types.id("recipe", "water_clean"),
    types.id("recipe", "water_clean"),
    types.id("recipe", "clean_water_tablet"),
}

-- Filters out already-memorized recipes, draws once from native RNG, and unlocks the winner
local res = ccb.services.progression.grant_random_missing(avatar, "recipe", pool)
if res.ok and res.value.granted then
    ccb.services.messages.add("Memorized new recipe: " .. res.value.name, "good")
elseif res.ok then
    ccb.services.message("You have already memorized every schematic in this manual.")
end
```

Rules for `progression.grant_random_missing(character, kind, ids)`:

- `kind` accepts `'mutation'`, `'spell'`, `'recipe'` (checks permanently learned recipes rather than recipes merely visible in nearby books), or `'bionic'`. (For dedicated spellcasting XP, mana, and martial-art style APIs, see **[Spells & Martial Arts](spells-and-martial-arts.md)**.)
- `ids` must be a dense `1..64` array of valid `GameId`s matching `kind`; duplicate rows contribute proportional weight.
- If every candidate is already owned, it returns `{ granted = false }` **without advancing RNG**; otherwise it consumes one shared native RNG draw, invokes the native unlock setter, and returns `{ granted = true, id = GameId, name = display_name }`.

## Everyday Character Activities

Multi-turn character tasks — reading a manual, resting, socializing, training, or picking up a stack of loot — run on CCB's native **activity queue**. Use `ccb.services.activities` to inspect active progress, schedule timed activities, or suspend and cancel ongoing work:

```lua
local ccb = require("ccb")
local acts = ccb.services.activities

-- Inspect the character's current activity (progress in 0..1 plus suspended backlog)
local snap = acts.snapshot(avatar)
if not snap.ok then return end

if not snap.value.active then
    -- Schedule a 15-minute rest/wait activity; allow_auto_needs permits auto-eat/drink ticks
    local wait_act = ccb.services.types.id("activity", "ACT_WAIT")
    local dur = ccb.services.time.duration(15, "minutes")
    local started = acts.assign_timed(avatar, wait_act, dur, { allow_auto_needs = true })
    if started.ok and started.value.changed then
        ccb.services.message("Resting in place for 15 minutes...")
    end
end
```

`ccb.services.activities` methods and handle-retirement rules:

- **Inspecting, scheduling, and controlling activities**:
    - `activities.snapshot(char)`: returns `CcbPlatformCharacterActivitySnapshot` with `active`, `id` (`GameId<activity>?`), `verb`, `moves_total`, `moves_left`, `progress` (`0..1`), `interruptible`, `backlog_size`, and `backlog`.
    - `activities.assign_timed(char, activity_id, duration, { allow_auto_needs? })`: assigns a time-based activity (including custom activities declared via `ccb.content.ActivityType { id = "...", verb = ... }:on_turn(...):on_finish(...)`).
    - `activities.suspend(char)`, `activities.resume(char)`, `activities.cancel(char)`, and `activities.clear_backlog(char)`: pause, resume, cancel with native cleanup/backlog rules, or clear suspended activities.
    - `activities.offer_interruption(reason)` and `activities.offer_portal_storm_interruption(message)`: prompt the player to interrupt an ongoing activity when danger strikes.
- **Specialized activity workflows**:
    - Reading, training & social: `activities.read(char, book_handle, duration, ereader_handle?, continuous?, learner_handle?)`, `activities.start_training(teacher, trainees_table, subject_id, duration)`, `activities.socialize(char, partner, duration)`, `activities.target_practice(char)`, `activities.wait_for_npc(char, npc, duration)`.
    - Item pickup & drop: `activities.pickup_item(char, item_handle, qty, autopickup?)`, `activities.pickup_at(char, abs_ms_pos, options?)` (opens the native tile/vehicle pickup picker), and `activities.drop_item(char, item_handle, qty, rel_ms_offset, force_ground?)`. **Critical handle rule**: `pickup_item` and `drop_item` **immediately retire the input `item_handle`** before scheduling — never reuse that handle afterward!
    - Companion jobs: `activities.assign_npc_job(npc, job)` and `activities.revert_npc_job(npc)`.

## Entity Variables and Mod State

CCB offers two complementary persistence stores depending on whether data belongs to a **specific game entity** or to **your Mod's private namespace**:

1. **Mod-isolated state (`ccb.state.character` / `ccb.state.world`)**: isolated per Mod, supports nested plain tables and dense arrays, and never collides with other Mods.
2. **Native entity & global variables (`ccb.services.variables`)**: attaches persistent key-value slots directly onto an **individual item, monster, NPC, avatar, vehicle, or computer terminal** (or the shared native global store). In-place monster upgrades preserve `variables`, and declarative dialogue predicates or enchantments can read them directly!

### Per-Entity and Native Variables

Use `ccb.services.variables` inside writable callbacks to tag an individual character, item, monster, or vehicle with numbers, strings, or `abs_ms` coordinates:

```lua
local ccb = require("ccb")
local vars = ccb.services.variables

-- Attach a counter and an abs_ms anchor coordinate onto an actor (or item/monster/vehicle handle)
local home_pos = ccb.services.coords.tripoint_abs_ms(120, 145, 0)
vars.set(avatar, "purifier_charges_logged", 3)
vars.set(avatar, "purifier_home_pos", home_pos, { include_before = false })

-- strict = true returns a variable_type_mismatch error instead of coercing non-numbers to 0
local num_res = vars.get_number(avatar, "purifier_charges_logged", { strict = true })
local pos_res = vars.get_tripoint(avatar, "purifier_home_pos")
if num_res.ok and num_res.value.exists and pos_res.ok and pos_res.value.exists then
    local p = pos_res.value.value
    ccb.services.message(string.format("Logged %d charges at (%d,%d,%d)", num_res.value.value, p.x, p.y, p.z))
end
```

Key `ccb.services.variables` methods and subtleties:

- **Entity-scoped reads & writes (`owner` accepts a live creature, item, vehicle, or dialogue participant)**:
    - `variables.set(owner, key, value, { include_before? = true })`: stores booleans, IEEE doubles, strings, `tripoint_abs_ms` coordinates, `types.null`, or arrays. **Subtlety**: passing `nil` as `value` writes an explicit empty native slot (`exists = true`); call **`variables.remove(owner, key)`** to delete the key completely! Use `variables.set_string_notifying(character, key, str)` when observers need the native character-variable-changed event.
    - `variables.get(owner, key)`: returns `res.value.exists` and `res.value.value`. Prefer direct typed readers `variables.get_string(owner, key)`, `variables.get_number(owner, key, { strict? })`, and `variables.get_tripoint(owner, key)` to skip full Lua array conversion.
- **Global store, direct copy, and scoped resolution**:
    - `variables.set_global(key, value, options?)`, `variables.get_global(key)` (plus `get_global_string` / `get_global_number` / `get_global_tripoint`), and `variables.remove_global(key)`: access the shared native global variable store.
    - `variables.copy(src_owner, src_key, dst_owner, dst_key)`: copies a variable directly in C++ without round-tripping through Lua (`nil` owner targets the global store).
    - `variables.resolve(context, actor, scope, key, participants?)` and `variables.set_resolved(...)`: resolve `'u' | 'npc' | 'global' | 'context' | 'var'` variable references dynamically.

### Private Persistent Mod State

For Mod-wide quest stages, cooldowns, and structured tables, write to `ccb.state.character` and `ccb.state.world`:

```lua
local ccb = require("ccb")

-- Read with fallback default 0 when absent, then advance quest stage
local stage = ccb.state.world.get("purifier_quest_stage", 0)
ccb.state.world.set("purifier_quest_stage", stage + 1)

-- Coordinates and nested string-keyed tables serialize cleanly into save files
ccb.state.world.set("beacon_anchor", {
    pos = ccb.services.coords.tripoint_abs_ms(120, 145, 0),
    tags = { "calibrated", "active" },
})

-- Passing nil deletes a key in ccb.state; pass types.null to keep an empty array slot
ccb.state.world.set("obsolete_flag", nil)
```

Paginate saved keys cleanly with `keys(after_key?, limit?)` (`limit` `1..200`, default `20`):

```lua
local cursor = nil
repeat
    -- Fetch up to 50 keys in lexicographical order; restart from nil if you mutate keys mid-scan
    local page = ccb.state.world.keys(cursor, 50)
    for _, key in ipairs(page.items) do
        local val = ccb.state.world.get(key)
        local _ = val
    end
    cursor = page.next_after
until not cursor
```

- **Allowed in `ccb.state`**: booleans, 64-bit integers, finite floats, UTF-8 strings, `ccb.services.types.null`, `tripoint_abs_ms` coordinates, dense `1..N` arrays, and string-keyed plain tables.
- **Rejected**: functions, **`GameHandle` tokens**, sparse arrays with `nil` holes, mixed-key tables, metatables, and cycles (quotas: **1,024** top-level keys, **256-byte** key names, **64 KiB** per string, **512** container nodes, **8** nesting levels, **512 KiB** per scope).

## Inventory and World Spawning

Verify stock first, consume charges or items quietly, and deliver rewards safely:

```lua
local ccb = require("ccb")
local types = ccb.services.types
local cell_id = types.id("item", "lua_first_cleanwater_cell")
local core_id = types.id("item", "sample_filter_core")

-- Check for at least 1 capacitor cell by item count (pass 0 for the unused charges dimension)
local check = ccb.services.inventory.has_items(avatar, cell_id, 1, 0)
if not check.ok or not check.value then
    ccb.services.message("You need a purification capacitor cell.", "warning")
    return
end

-- Deduct 1 cell quietly; receive_item drops excess at the character's feet if pockets are full
local used = ccb.services.inventory.consume(avatar, cell_id, 1)
if used.ok then
    ccb.services.inventory.receive_item(avatar, core_id, 2)
end
```

To spawn loot directly onto a loaded map square, pass an `abs_ms` coordinate into `ccb.services.world.spawn_item` (see **[Items, Inventory & Trade](../api/lua/v1/reference/services-items.md)** for per-item `items.*` mutations):

```lua
local ccb = require("ccb")
local types = ccb.services.types

-- Grab the character's loaded abs_ms tile coordinate from creatures.snapshot
local snap = ccb.services.creatures.snapshot(avatar)
if not snap.ok then return end

-- Non-charge items cap at 100 per call; true allows spilling onto adjacent tiles if full
local spawned = ccb.services.world.spawn_item(
    snap.value.position,
    types.id("item", "sample_nut_biscuit"),
    3,
    true
)
if spawned.ok then
    ccb.services.message("Spawned " .. spawned.value.added .. " nut biscuits nearby.")
end
```

## Timers and Replay-Safe Prompts

### Persistent Turn Timers

`ccb.tasks` schedules one-shot (`after`) or recurring (`every`) turn timers persisted inside `"character"` or `"world"` saves. Always pass live entities via `actor` (or `participants`), **never inside `payload`**:

```lua
local ccb = require("ccb")

-- Register version-1 timer handler; CCB rehydrates task.actor as a fresh GameHandle on firing
ccb.runtime.handler("my_mod_tonic_pulse", function(task)
    if not task.actor or not task.actor:is_valid() then
        return
    end
    ccb.services.needs.modify(task.actor, { stamina = 120 })

    local left = (task.payload.remaining or 1) - 1
    if left > 0 then
        -- Schedule the next pulse 10 turns later on the character save scope
        ccb.tasks.after(10, "my_mod_tonic_pulse",
            { remaining = left }, 1, "character", task.actor)
    else
        ccb.services.message("Nano-tonic recovery pulses complete.", "info")
    end
end, 1)

-- Enqueue the first pulse 10 turns in the future; returns integer task_id for cancel()
local function start_tonic_pulses(character)
    return ccb.tasks.after(
        10,
        "my_mod_tonic_pulse",
        { remaining = 3 },
        1,
        "character",
        character
    )
end
```

### Non-Blocking Menus and Text Input

Every prompt in `ccb.presentation` and `ccb.services.interaction` uses CCB's replayable `ChoiceSpec` protocol — working interactively in GUI sessions while replaying deterministically in multiplayer, `--replay-play`, and `ccb_headless`:

```lua
local ccb = require("ccb")

-- Show an informational notice and ask for confirmation before opening a choice list
ccb.presentation.notice("Purifier terminal self-test complete.")

if ccb.presentation.confirm("Spend 1 capacitor cell to run a deep scan?") then
    -- entries must be a dense 1..N array; pressing Esc returns nil
    local mode = ccb.presentation.choose("Select scan mode:", {
        { id = "fast", label = "Quick Sweep", description = "Scans current room with minimal turn cost" },
        { id = "deep", label = "Deep Resonance", description = "Locates water lines in adjacent sectors", enabled = true },
        { id = "overclock", label = "Overclocked Pulse", description = "Requires high-voltage coil", enabled = false },
    })
    if mode == "fast" then
        ccb.services.message("Quick sweep initiated.", "good")
    elseif mode == "deep" then
        ccb.services.message("Deep resonance scan initiated.", "good")
    end
end
```

For player text entry, call `ccb.presentation.input_text` (use `ccb.services.interaction.input_number` for integers, `ccb.services.interaction.choose` for custom hotkeys, `ccb.services.targeting.*` for map-square cursors, and **[Menus, 2D Canvas & Audio](ui-canvas-and-media.md)** for custom 2D panels):

```lua
-- max_length caps Unicode characters (1..32768); returns nil if the player cancels with Esc
local label = ccb.presentation.input_text("Name this purifier beacon:", {
    initial = "East Sector Beacon 1",
    description = "Leave blank or press Esc to keep the default label.",
    max_length = 64,
})
if label and label ~= "" then
    ccb.state.world.set("beacon_name", label)
end
```

### Service Reference Volumes

`ccb.services` spans 68 specialized namespaces organized into 6 focused reference volumes:

| Reference volume | Included namespaces | Everyday tasks |
| --- | --- | --- |
| [Characters & Stats](../api/lua/v1/reference/services-characters.md) | `characters`, `needs`, `wounds`, `vitamins`, `addictions`, `morale`, `skills`, `proficiencies`, `progression`, `mutations`, `bionics`, `activities`, `statistics` | Attributes, limb HP, wounds, skill XP, proficiencies, missing-unlock grants, mutations, CBM power, and activities |
| [Combat, Monsters & Spells](../api/lua/v1/reference/services-combat.md) | `creatures`, `monsters`, `effects`, `spells`, `martial_arts`, `targeting`, `spawns`, `hordes` | Damage, buffs, spellcasting, martial-arts styles, map tile pickers, monster spawns, and hordes |
| [Items, Inventory & Trade](../api/lua/v1/reference/services-items.md) | `items`, `inventory`, `equipment`, `crafting`, `recipes`, `requirements`, `trade` | Inventory checks, per-item variables and faults, equipping gear, recipe unlocks, atomic NPC trade |
| [World, Map & Vehicles](../api/lua/v1/reference/services-world.md) | `world`, `map`, `mapgen`, `overmap`, `relocation`, `vehicles`, `weather`, `zones`, `coords` | Tile terrain/furniture/field edits, overmap search, teleportation, vehicles, weather, coordinates |
| [NPCs, Factions & Missions](../api/lua/v1/reference/services-npcs.md) | `npcs`, `factions`, `followers`, `camps`, `missions`, `lore`, `snippets`, `interaction` | Spawning and commanding NPCs, faction reputation, mission lifecycle, lore journal, and text snippets |
| [Time, UI & Utilities](../api/lua/v1/reference/services-utility.md) | `time`, `units`, `random`, `variables`, `serde`, `native_events`, `types`, `registry`, `messages`, `sound` | Calendar math, deterministic RNG, entity variables, serialization, native event emission, and audio |

With character stats, skills, proficiencies, activities, and entity variables under your belt, explore deeper survival and ability chapters in **[Food, Medicine, Vitamins & Wounds](food-medicine-and-wounds.md)**, **[Effects, Mutations & Bionics](effects-mutations-and-bionics.md)**, and **[Spells & Martial Arts](spells-and-martial-arts.md)**, or continue to **[Hooks, Save State & Co-op](native-hooks-and-events.md)** to wire your logic into every engine event.
