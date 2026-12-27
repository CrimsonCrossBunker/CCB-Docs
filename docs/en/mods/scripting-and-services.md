---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: mods.scripting-and-services
title: Scripting Gameplay Logic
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
translation_source_fingerprint: 7b98ab45f8a9a2ee621822c4807163d62e8a348df7b8d1bff9cacd717b736214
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

# Scripting Gameplay Logic

With items, monsters, and crafting recipes defined, your Mod has a complete catalog of physical assets. This chapter brings those assets to life during gameplay: consuming power cells, reading live character snapshots, restoring HP and stamina, applying timed buffs, granting or spawning items on map tiles, persisting state across save reloads, scheduling delayed or recurring turn timers, and opening choice menus that work seamlessly across multiplayer, replays, and headless tests.

Keep these reference dictionaries handy while coding: [Services Overview](../api/lua/v1/reference/services.md) · [State, Tasks & Presentation](../api/lua/v1/reference/state-tasks-presentation.md) · [Return Contracts & Pitfalls](../api/lua/v1/reference/services-contracts.md).

## Runtime Handler Architecture

In CCB, you almost never hand raw anonymous closures directly to items, spells, or timers. Instead, every callback follows a two-step **"register by stable ID, then reference by ID"** contract:

```lua
local ccb = require("ccb")

ccb.runtime.handler("my_mod_nano_use", function(context)
    if not context.character or not context.character:is_valid() then
        return 0
    end
    context:message("Nano-injector self-check nominal...", "info")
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
    - `id` (`string`, required): unique handler name inside your Mod, referenced by `:on_use`, `define_spell`'s `impact_handler`, `ccb.tasks.after`, `ccb.runtime.on`, and `ccb.runtime.hook`.
    - `callback` (`function`, required): function executed on dispatch. Its payload argument depends on the caller (`ItemUseContext` for item activation, `PlatformTaskPayload` for timers, or an event table).
    - `payload_version` (`integer`, optional): schema version for persisted timer payloads; pass `1` whenever `ccb.tasks` schedules this handler.
- **When `ccb.services.*` is available**: live world services work inside runtime callbacks once `world_ready` has fired. Note that pure evaluation callbacks (such as dialogue condition predicates or enchantment stat formulas) execute in a **read-only phase** where mutating world state is rejected; perform mutations inside action callbacks, `:on_use` handlers, events, or scheduled tasks.
- **Cross-Mod calls**: invoke named handlers provided by other active Mods safely via `ccb.runtime.call_number(id, ...)` (passes numbers and returns one finite number), `ccb.runtime.call_character(id, character_handle)`, or `ccb.runtime.call_creature(id, creature_handle)` — CCB rebinds handles across isolated Mod Lua VMs automatically.

## Handles and Result Contracts

Before mutating HP or inventories, get comfortable with the two foundational types returned across the platform: `GameHandle` and `CcbResult`.

### Live Handles and Validity

A `GameHandle` is a generation-bound token pointing to one **specific live instance** currently in the game world (the player avatar, an NPC, a monster, an individual item, a vehicle, a faction camp, or a computer terminal).

Why use generation-bound tokens instead of raw C++ pointers? Because monsters die, reality-bubble submaps unload as the player walks away, and items relocate or transform into new instances. Whenever an entity dies, unloads, or changes container identity, its `identity_generation` advances and every older handle becomes invalid immediately:

```lua
local function ensure_live_creature(handle)
    if not handle or not handle:is_valid() then
        return false
    end
    return handle.kind == "creature"
end
```

Three ironclad `GameHandle` rules:

- **Always check `handle:is_valid()` before use**: returns `true` only while the exact entity remains live and loaded. Calling `handle:status()` returns a `CcbResult` explaining why a stale or dead handle failed.
- **Inspect diagnostic tags when needed**: `handle.kind` reports the broad storage kind (`"creature"`, `"item"`, `"vehicle"`, `"vehicle_part"`, `"camp"`, `"computer"`), and `handle.subtype` reports `"avatar"`, `"npc"`, `"monster"`, etc.
- **Never cache handles across callbacks**: **never** store a `GameHandle` in a module-level `local` variable, global table, or `ccb.state`! Fetch fresh handles inside each callback (e.g. `ccb.services.handles.avatar()`), or pass the handle in the `actor` parameter of `ccb.tasks.after` so CCB persists its stable entity UID for you. Also remember that item-relocating calls (`activities.drop_item`, `pickup_item`, `ItemUseContext:transform`) **immediately retire** the input item handle.

### Checking Results and Typed IDs

To prevent passing a monster ID where an item ID is expected — or mixing up local bubble offsets with absolute world coordinates — CCB services take typed value constructors and return explicit `CcbResult` envelopes.

Four everyday value constructors:

```lua
local ccb = require("ccb")
local types = ccb.services.types

local cell_id  = types.id("item", "lua_first_cleanwater_cell")
local torso_id = types.id("body_part", "torso")
local buff_id  = types.id("effect", "happy")
local buff_dur = ccb.services.time.duration(30, "turn")
local tile_pos = ccb.services.coords.tripoint_abs_ms(120, 145, 0)
```

- `ccb.services.types.id(kind, value)`: builds a validated `GameId` (`"item"`, `"item_group"`, `"monster"`, `"effect"`, `"body_part"`, `"damage_type"`, `"mutation"`, `"bionic"`, `"spell"`, `"terrain"`, `"furniture"`, `"morale"`, `"vitamin"`, `"json_flag"`). Passing the wrong kind fails immediately at the argument boundary.
- `ccb.services.types.null`: explicit empty placeholder value (preserves empty slots inside saved arrays or tables where Lua `nil` would delete the key).
- `ccb.services.time.duration(value, unit)`: builds a `TimeDuration` (`"turn"` / `"turns"`, `"seconds"`, `"minutes"`, `"hours"`, `"days"`, alongside `duration_from_turns(n)`, `infinite_duration()`, and `time.now()`).
- `ccb.services.coords.tripoint_abs_ms(x, y, z)`: builds an absolute map-square `TripointCoord` (`tripoint_rel_ms` for relative offsets, `tripoint_abs_omt` for overmap terrain tiles).

Understanding the **three return-value patterns** in `ccb.services` (full breakdown in [Return Contracts & Pitfalls](../api/lua/v1/reference/services-contracts.md)):

1. **Entity reads and state mutations return `CcbResult`**: `{ ok = true, value = ... }` on success, or `{ ok = false, error = { code = "...", message = "..." } }` on rejection, **without throwing a Lua exception**. Branch gracefully on `if not res.ok then` for normal gameplay rejections (like missing ingredients), or wrap invariant steps in a small `unwrap` helper to fail fast with full diagnostics:

```lua
local function unwrap(res, label)
    if not res.ok then
        local code = res.error and res.error.code or "unknown"
        local msg = res.error and res.error.message or ""
        error(string.format("%s failed [%s]: %s", label, code, msg))
    end
    return res.value
end
```

2. **Nearby perception queries (`creatures.nearby`, `creatures.visible_monsters`)**: return a **bare page/summary table** (`page.items`, `page.total`) when the observer handle is valid, and return `{ ok = false, error = ... }` only when the observer handle or map is invalid. Guard them with `if page.ok == false then return end`.
3. **Pure value helpers and global snapshots (`time.snapshot()`, `turn()`, `random.int(a, b)`, `world.points_nearby(...)`)**: return plain values or tables directly with no `.ok` wrapper.

## Characters, HP, and Buffs

Let's combine player lookup, detached snapshots, colored log messages, healing, physiological needs, and status effects.

### Finding Players and Snapshots

Grab the active player via `handles.avatar()`, then read either a lightweight creature snapshot (`creatures.snapshot`, shared by players, NPCs, and monsters) or a full character snapshot (`character_snapshot`, including stats, encumbrance, and needs):

```lua
local ccb = require("ccb")

local avatar = ccb.services.handles.avatar()
if not avatar or not avatar:is_valid() then
    return
end

local c_snap = ccb.services.creatures.snapshot(avatar)
local full = ccb.services.character_snapshot(avatar)
if not c_snap.ok or not full.ok then
    return
end

local pos = c_snap.value.position
local str = full.value.stats.strength
ccb.services.messages.add(
    string.format("Strength %d at (%d, %d, %d)", str, pos.x, pos.y, pos.z),
    "info"
)
```

Core lookup and message functions:

- `ccb.services.handles.avatar()` (aliased by `characters.avatar()` and `creatures.avatar()`): returns the active player `GameHandle` (or `nil`). Inside item `:on_use` or dialogue callbacks, prefer `context.character` so follower NPCs using your item work automatically!
- `ccb.services.creatures.snapshot(handle)`: returns `CcbResult` whose `value` (`CcbCreatureSnapshot`) provides `position` (`TripointCoord` in `abs_ms`, ready to pass straight into map and spawn calls), `kind` (`"avatar"` / `"npc"` / `"monster"`), `name`, `hp`, `hp_max`, `hp_percent`, `speed`, `moves`, `pain`, `perceived_pain`, `outside`, `underwater`, and `dead`.
- `ccb.services.character_snapshot(character)`: returns `CcbResult` whose `value` (`CcbCharacterSnapshot`) provides `stats` (`strength`, `dexterity`, `intelligence`, `perception` plus `*_base` and `*_bonus`), `stamina` / `stamina_max`, `hunger`, `thirst`, `sleepiness`, `focus`, `morale`, `radiation`, `bionic_power_kj`, `carrying` (`weight_grams`, `volume_ml`), and `body_parts`.
- `ccb.services.creatures.nearby(observer, options?)`: queries nearby creatures with `{ radius = 12, limit = 32, visible_only = true, kind = "monster", attitude = "hostile" }` (`limit` `1..256`). Check `if page.ok == false then return end` before iterating `page.items`.
- `ccb.services.message(text)` and `ccb.services.messages.add(text, severity?)`: prints to the message log with optional severity (`"neutral"`, `"good"`, `"warning"`, `"bad"`, `"info"`).

### Healing, Damage, and Needs

Use `characters` (or `creatures`) alongside `needs` to restore HP, deal armor-mitigated damage, or refresh stamina and hydration:

```lua
local ccb = require("ccb")
local types = ccb.services.types

-- Restore 12 HP across every body part on a Character
local healed = ccb.services.characters.heal_all(avatar, 12)
if not healed.ok then return end

-- Heal 15 HP on one body part (works on avatars, NPCs, and monsters)
ccb.services.creatures.heal(avatar, types.id("body_part", "torso"), 15)

-- Restore 250 stamina while reducing thirst by 40 and fatigue by 10
local needs_res = ccb.services.needs.modify(avatar, {
    stamina = 250,
    thirst = -40,
    sleepiness = -10,
})
```

HP, damage, and need APIs at a glance (full signatures in **[Characters & Stats](../api/lua/v1/reference/services-characters.md)** and **[Combat, Monsters & Spells](../api/lua/v1/reference/services-combat.md)**):

- **Inspecting and healing HP**:
    - `characters.hp(char, body_part_id)` / `characters.hp_max(char, body_part_id)`: current or max HP on a specific limb (`"head"`, `"torso"`, `"arm_l"`).
    - `characters.hp_group(char, group)`: sums current raw HP across `"ALL"`, `"ALL_MAJOR"` (head + torso), or `"ALL_MINOR"` (limbs).
    - `characters.heal_all(char, amount)` / `characters.hurt_all(char, amount)`: heals or damages every body part simultaneously.
    - `creatures.heal(target, body_part_id, amount)`: heals `1..10000` HP on one limb (affects aggregate HP on monsters) and reports `res.value.healed`.
- **Armor-mitigated combat damage**:
    - `creatures.damage(target, damage_type_id, amount, options?)`: applies typed damage (`"bash"`, `"cut"`, `"electric"`, `"heat"`) through native armor mitigation, supporting `{ body_part = ..., armor_penetration = 4, source = attacker_handle }`. Use `characters.set_hp` only when overriding raw HP integers without armor or max-HP clamping.
- **Physiological needs and morale (`ccb.services.needs.*`)**:
    - `needs.get(char)`: returns a detached snapshot of thirst, stamina, oxygen, and stored kilocalories.
    - `needs.modify(char, deltas)` (applies signed deltas) and `needs.set(char, values)` (assigns clamped target values): support `stamina` (positive restores stamina), `thirst` (**sign convention: `0` is quenched and higher numbers mean thirstier, so pass negative deltas to quench thirst!** `hunger` and `sleepiness` follow the same rule: lower is fuller/fresher), `sleep_deprivation`, `focus`, `radiation`, `painkiller`, `oxygen`, and `stimulant`.
    - `needs.add_morale(char, morale_type_id, bonus, options?)`: grants a timed morale modifier (`maximum_bonus`, `duration`, `decay_start`).

### Applying and Querying Effects

Poison, bleeding, adrenaline, and custom status effects declared with `ccb.content.EffectType` are all managed through `ccb.services.effects`:

```lua
local ccb = require("ccb")
local types = ccb.services.types
local stim_id = types.id("effect", "adrenaline")

local has_res = ccb.services.effects.has(avatar, stim_id)
if has_res.ok and not has_res.value then
    ccb.services.effects.add(
        avatar,
        stim_id,
        ccb.services.time.duration(5, "minutes")
    )
end
```

Core `ccb.services.effects` methods and subtleties:

- `effects.add(creature, effect_id, duration, options?)`: applies an effect to any Character or monster. Optional `options` supports `body_part` (`GameId<body_part>`, omit for whole-body), `intensity`, `permanent`, and `force`. Even a `0` or negative duration applies immediately and expires on the next native effect tick.
- `effects.has(creature, effect_id, body_part?, min_intensity?)`: returns `CcbResult` with boolean `res.value`. Omitting `body_part` matches the effect on any body part; `min_intensity` requires at least that stack level.
- `effects.get(creature, effect_id, body_part?)`: reads a detached snapshot of remaining duration and intensity. **Important**: when the target lacks the effect, `get` returns `ok = false` with `error.code == "not_found"` — prefer `effects.has` for simple presence checks.
- `effects.adjust_intensity(creature, effect_id, delta, body_part?)`: increments or decrements active intensity stacks.
- `effects.remove(creature, effect_id, body_part?)`: removes the effect (omitting `body_part` clears every instance across all body parts; `res.value` reports whether anything was removed).
- `effects.list(creature, limit?)`: lists active effect snapshots on the creature.

## Inventory and World Spawning

Checking ingredients, consuming fuel cells, handing out quest rewards, and spawning loot on nearby floor tiles are everyday scripting staples.

### Giving and Consuming Items

Verify stock first, consume the required charges or count cleanly, and then deliver rewards:

```lua
local ccb = require("ccb")
local types = ccb.services.types
local cell_id = types.id("item", "lua_first_cleanwater_cell")
local core_id = types.id("item", "sample_filter_core")

local check = ccb.services.inventory.has_items(avatar, cell_id, 1, 0)
if not check.ok or not check.value then
    ccb.services.message("You need a purification capacitor cell.", "warning")
    return
end

local used = ccb.services.inventory.consume(avatar, cell_id, 1)
if used.ok then
    ccb.services.inventory.receive_item(avatar, core_id, 2)
end
```

Key `ccb.services.inventory` methods (see **[Items, Inventory & Trade](../api/lua/v1/reference/services-items.md)** for per-instance `items.*` mutations):

- **Querying carried gear**:
    - `inventory.has_type(char, item_id)`: `value = true` when carrying at least 1 instance or positive charge.
    - `inventory.has_items(char, item_id, count, charges)`: checks exact item count or charge requirements (pass `0` for the unused dimension).
    - `inventory.is_wearing(char, item_id)` and `inventory.wielded(char)`: checks worn clothing by exact type ID, or returns the currently wielded item's `GameHandle` (`nil` when unarmed).
    - `inventory.items_of_type(char, item_id)`: returns a dense `GameHandle[]` array across wielded, worn, and nested pockets.
- **Consuming items**:
    - `inventory.consume(char, item_id, count?, charges?)`: deducts items or charges quietly, returning `ok = false` without opening a native missing-item popup if stock is short.
    - `inventory.remove_type(char, item_id)`: strips all matching items across worn, wielded, and nested containers.
- **Granting items — `receive_item` vs `give`**:
    - `inventory.receive_item(char, item_id, quantity, options?)` (and `receive_group`): uses native `i_add_or_drop` delivery — if the character's pockets are full, excess items **drop safely at their feet** instead of failing! Also populates default ammo and accepts `options = { container = types.id("item", "bottle_plastic"), force_equip = false }`. **Prefer `receive_item` for rewards and crafted outputs.**
    - `inventory.give(char, item_id, quantity, options?)` (and `give_group`): inserts directly into carried inventory (`{ charges = 20, birthday = ... }`) and returns `ok = false` if insertion fails.

### Spawning Items on Tiles

To spawn items directly onto a loaded map square, grab an `abs_ms` `TripointCoord` (from a creature snapshot or `coords.tripoint_abs_ms`) and call `ccb.services.world.spawn_item`:

```lua
local ccb = require("ccb")
local types = ccb.services.types

local snap = ccb.services.creatures.snapshot(avatar)
if not snap.ok then return end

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

World item-spawning options and safety caps:

- `world.spawn_item(position, item_id, quantity, allow_overflow?, flags?)`:
    - `position` (`TripointCoord`): must be an `abs_ms` coordinate inside the currently loaded reality bubble.
    - `quantity` (`integer`): up to `1,000,000` for charge-counted items; **capped at `100` instances per call for non-charge items** so runaway loops cannot freeze map tiles.
    - `allow_overflow` (`boolean`, optional, default `false`): when `true`, excess items spill onto adjacent tiles if the target tile is full or sealed.
    - Returns `CcbResult` with `value.added`, `value.rejected`, and `value.items` (live `GameHandle` entries for each placed stack).
- `world.spawn_item_group(position, group_id, flags?)`: rolls and places loot from a registered `ItemGroup`.
- `world.spawn_item_in_container(position, contents_id, quantity, container_id, flags?)`: spawns an already-filled container (such as clean water inside a canteen) on the tile.

### Service Reference Volumes

`ccb.services` spans 68 specialized namespaces organized into 6 focused reference volumes:

| Reference volume | Included namespaces | Everyday tasks |
| --- | --- | --- |
| [Characters & Stats](../api/lua/v1/reference/services-characters.md) | `characters`, `needs`, `wounds`, `vitamins`, `addictions`, `morale`, `skills`, `proficiencies`, `mutations`, `bionics`, `activities`, `statistics` | Stats, limb HP, wounds, skill XP, mutations, CBM power, and active character tasks |
| [Combat, Monsters & Spells](../api/lua/v1/reference/services-combat.md) | `creatures`, `monsters`, `effects`, `spells`, `martial_arts`, `targeting`, `spawns`, `hordes` | Damage, buffs, spellcasting, martial-arts styles, map tile pickers, monster spawns, and hordes |
| [Items, Inventory & Trade](../api/lua/v1/reference/services-items.md) | `items`, `inventory`, `equipment`, `crafting`, `recipes`, `requirements`, `trade` | Inventory checks, per-item variables and faults, equipping gear, recipe unlocks, atomic NPC trade |
| [World, Map & Vehicles](../api/lua/v1/reference/services-world.md) | `world`, `map`, `mapgen`, `overmap`, `relocation`, `vehicles`, `weather`, `zones`, `coords` | Tile terrain/furniture/field edits, overmap search, teleportation, vehicles, weather, coordinates |
| [NPCs, Factions & Missions](../api/lua/v1/reference/services-npcs.md) | `npcs`, `factions`, `followers`, `camps`, `missions`, `interaction`, `snippets` | Spawning and commanding NPCs, faction reputation, mission lifecycle, hotkeyed choice menus |
| [Time, UI & Utilities](../api/lua/v1/reference/services-utility.md) | `time`, `units`, `random`, `variables`, `types`, `registry`, `mods`, `messages`, `sound` | Calendar math, deterministic RNG, read-only definition lookups, sound playback, translations |

## Saving Persistent State

Ordinary Lua `local` variables reset whenever the player quits or hot-reloads scripts. To persist quest stages, cooldown turns, or landmark coordinates inside save files, write to your Mod's two private `ccb.state` scopes:

- **`ccb.state.character`**: saved on the **active player character** (ideal for personal cooldowns, wish counters, and per-character progression).
- **`ccb.state.world`**: saved on the **world** (ideal for global quest flags, facility states, and discovered overmap anchors).

Every Mod gets its own isolated namespace — two Mods writing `"quest_stage"` never collide:

```lua
local ccb = require("ccb")

-- Read with fallback, then write updated value
local stage = ccb.state.world.get("purifier_quest_stage", 0)
ccb.state.world.set("purifier_quest_stage", stage + 1)

-- Coordinates and nested data tables serialize cleanly
ccb.state.world.set("beacon_anchor", {
    pos = ccb.services.coords.tripoint_abs_ms(120, 145, 0),
    tags = { "calibrated", "active" },
})

-- Pass nil to delete a key; pass types.null to keep an explicit empty slot
ccb.state.world.set("obsolete_flag", nil)
```

To inspect saved keys without knowing every key name up front, paginate with `keys(after_key?, limit?)` (`limit` `1..200`, default `20`):

```lua
local cursor = nil
repeat
    local page = ccb.state.world.keys(cursor, 50)
    for _, key in ipairs(page.items) do
        -- Restart pagination from nil if you mutate keys mid-scan
    end
    cursor = page.next_after
until not cursor
```

Allowed value types and verified storage quotas (`script_persistent_state.h` and `lua_platform_state.cpp`):

- **Allowed values**: booleans, 64-bit integers, finite floats (no `NaN` / `Inf`), UTF-8 strings, `ccb.services.types.null`, `tripoint_abs_ms` coordinates, dense `1..N` arrays, and string-keyed plain data tables.
- **Rejected values (fail closed without corrupting state)**: functions, **`GameHandle` tokens**, sparse arrays with `nil` holes (store `ccb.services.types.null` for empty array slots!), mixed integer/string key tables, metatables, and cyclic tables.
- **Verified quotas**: **1,024** top-level keys per scope (`character` / `world`), **256-byte** key names, **64 KiB** per string, **512** container nodes and **8** nesting levels per value, **512 KiB** total in-memory state per scope, and **1 MiB** JSON-encoded file size.

## Scheduling Turn Timers

Need a nano-tonic that restores stamina every 10 turns for 3 pulses — even if the player saves, quits to desktop, and reloads mid-duration? `ccb.tasks` provides a persistent turn-based scheduler tied to `"character"` or `"world"` saves.

First, register a named, versioned callback via `ccb.runtime.handler`:

```lua
local ccb = require("ccb")

ccb.runtime.handler("my_mod_tonic_pulse", function(task)
    if not task.actor or not task.actor:is_valid() then
        return
    end
    ccb.services.needs.modify(task.actor, { stamina = 120 })

    local left = (task.payload.remaining or 1) - 1
    if left > 0 then
        ccb.tasks.after(10, "my_mod_tonic_pulse",
            { remaining = left }, 1, "character", task.actor)
    else
        ccb.services.message("Nano-tonic recovery pulses complete.", "info")
    end
end, 1)
```

Second, enqueue the timer from an `:on_use` or event callback — **always pass live entities via `actor` (or `participants`), never inside `payload`**:

```lua
-- Fires once 10 turns later; returns integer task_id for get() or cancel()
local task_id = ccb.tasks.after(
    10,
    "my_mod_tonic_pulse",
    { remaining = 3 },
    1,
    "character",
    context.character
)
```

Complete `ccb.tasks` API, payload fields, and save-migration helpers:

- **Scheduling and queue inspection**:
    - `ccb.tasks.after(turns, handler_id, payload?, payload_version?, scope?, actor?, participants?)`: schedules a one-shot callback `turns` (>= 0) later and returns integer `task_id`.
    - `ccb.tasks.every(interval_turns, handler_id, payload?, payload_version?, scope?, actor?, participants?)`: schedules a recurring timer every `interval_turns` (> 0) until cancelled.
    - `scope`: `"character"` or `"world"`.
    - `actor` and `participants`: CCB persists stable Character IDs or Item/Monster/Vehicle UIDs across saves and rehydrates fresh `GameHandle`s when the task fires (`participants` accepts up to 4 named handles matching `[A-Za-z_][A-Za-z0-9_]{0,31}`). If a required non-character actor or participant is temporarily unloaded outside the reality bubble on the due turn, CCB automatically defers and retries after `3,600` turns without invoking your handler prematurely!
    - `ccb.tasks.cancel(task_id)`: cancels a pending task; inspect queued tasks with `ccb.tasks.get(task_id)`, `ccb.tasks.next(handler_id, scope?)`, and `ccb.tasks.list(handler_id?, scope?, limit?)`.
    - Actor-turn shortcuts: `ccb.tasks.after_character_turn(character, turns, handler_id, data?)` and deduplicated `ccb.tasks.ensure_avatar_turn(turns, handler_id)` run directly on that character's own turn pass.
- **Fields on `task` (`PlatformTaskPayload`)**: `task.id`, `task.due_turn`, `task.overdue_turns`, `task.recurring`, `task.interval_turns`, `task.owner` (`"character"` / `"world"`), `task.actor` (`GameHandle?`), `task.participants` (`table<string, GameHandle>`), `task.payload`, and `task.payload_version`.
- **Migrating saved tasks across Mod releases**: when you change `payload` fields and bump your handler version from `1` to `2`, register `ccb.runtime.migrate_task_payload("my_mod_tonic_pulse", 1, 2, function(old_payload) ... return new_payload end)` in `main.lua` so queued timers in older saves upgrade seamlessly. To retire a removed handler silently without warning popups, call `ccb.runtime.migrate_task_handler(mod_id, "old_handler", nil)`.

## Menus, Prompts, and Canvas

Traditional blocking UI loops freeze the simulation thread — hanging co-op sessions, deterministic replays (`--replay-play`), and windowless `ccb_headless` runs. Every prompt in `ccb.presentation` and `ccb.services.interaction` is backed by CCB's replayable `ChoiceSpec` protocol, presenting native menus interactively while replaying deterministically in automated or multiplayer runs.

Notices, yes/no confirmations, and single-choice menus take just a few lines:

```lua
local ccb = require("ccb")

ccb.presentation.notice("Purifier terminal self-test complete.")

if ccb.presentation.confirm("Spend 1 capacitor cell to run a deep scan?") then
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

For short player text entry, call `ccb.presentation.input_text`:

```lua
local label = ccb.presentation.input_text("Name this purifier beacon:", {
    initial = "East Sector Beacon 1",
    description = "Leave blank or press Esc to keep the default label.",
    max_length = 64,
})
if label and label ~= "" then
    ccb.state.world.set("beacon_name", label)
end
```

Choosing the right UI or targeting surface (full signatures in **[State, Tasks & Presentation](../api/lua/v1/reference/state-tasks-presentation.md)**):

- **Everyday prompts (`ccb.presentation.*`)**:
    - `notice(message)` (plus `notice_any_key`, `notice_large`, `notice_top`): displays an informational popup.
    - `confirm(question)`: returns `true` when confirmed or `false` when cancelled.
    - `choose(prompt, entries)`: `entries` must be a dense `1..N` array of `{ id, label, description?, enabled?, position? }` (`enabled` defaults to `true`; `position` highlights a loaded `abs_ms` map square when supplied on every entry). Returns the selected `id` string, or `nil` if cancelled.
    - `input_text(prompt, options?)`: supports `initial`, `description`, `width` (`0..240`), `max_length` (`1..32768` Unicode characters), and `only_digits` (`boolean`); returns `nil` on cancel.
    - `play_sound(file, volume?)`: plays an audio asset relative to your Mod folder (`volume` `0..128`, default `100`).
- **Custom hotkeys, number prompts, and map-tile targeting**:
    - `ccb.services.interaction.choose(entries, options?)`: adds single-byte `hotkey` bindings, `allow_cancel`, `highlight_disabled`, and `show_descriptions`, returning `{ accepted, cancelled, index, id }`; pair with `interaction.input_number(description, default_value)` for integer prompts.
    - `ccb.services.targeting.*`: lets the player pick a tile directly on the map (`choose_adjacent(msg)`, `choose_visible_map_square(msg, range)`, `choose_area(msg)`, or `choose_overmap_point(msg)`), returning a `TripointCoord` or `nil` on cancel.
- **Custom 2D interactive panels (`ccb.presentation.canvas`)**: open rich mini-panels or custom gauges via `ccb.presentation.canvas(options, function(ctx) ... end)`. Logical resolution defaults to `960×720` (`1..2048` px, `15..120` FPS default `60`, up to `4,096` `rect` / `text` / `sprite` / `button` primitives per frame plus `key_pressed` and `mouse` state) without advancing game turns, returning `false` cleanly when running headless without a window.

You now know how to inspect and mutate live game state inside any callback! Next, let's explore **all the moments CCB can invoke your code automatically** — from melee hits and crafting completions to monster upgrades and bionic surgery checks — in **[Chapter 4: Hooking into Game Events](./native-hooks-and-events.md)**.
