---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: api.lua.v1.cheatsheet
title: Quick Cheatsheet
language: en
status: active
doc_type: reference
audiences:
- mod-author
- api-user
- experienced-contributor
owners:
- CCB Lua API maintainers
reviewers:
- Documentation reviewers
- Lua API reviewers
review_interval_days: 30
last_human_reviewer: LYHGLYTX
source_paths:
- data/lua/types/ccb_platform_v1.d.lua
- data/lua/types/ccb_hooks.d.lua
source_symbols:
- CcbPlatformV1
- PlatformCanvasContext
- CcbSpaceApi
source_queries:
- require("ccb_hooks")
source_fingerprint: 3a3e74c01b5a23fefc835f487f9928b20b93bca76f3cc6cc16a07ed3f3a356b4
authority: api-contract
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: ac6e744b2aacb30e87b60ec6b53cf34b55a5d2a68653b117e2b138ddf1cdd830
prerequisites:
- api.lua.v1.index
depends_on: []
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: CCB contributors; see source paths and Git history.
example_validation_ids: []
api_version: '1'
deprecated: false
deprecation_replacement: null
risk_group: lua-api
risk_level: high
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/api/lua/v1/cheatsheet/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/cheatsheet/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/api/lua/v1/cheatsheet/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/cheatsheet/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua
- path: data/lua/types/ccb_hooks.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_hooks.d.lua
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28api.lua.v1.cheatsheet%29%3A+&body=Document+ID%3A+api.lua.v1.cheatsheet%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Mod API Quick Cheatsheet

This page brings together the most frequently used Lua Platform v1 patterns, exact parameter defaults, return shapes, and common pitfalls in one place. Copy and adapt any snippet directly into your Mod, and follow the dictionary links at the end of each section whenever you need exhaustive signatures.

> Back to [Mod API Home](index.md) · [Script Quickstart and Overview](overview.md) · [Load Order and Saves](lifecycle-and-architecture.md) · [Game Events and Hooks Dictionary](hooks-reference.md) · [A–Z Class and Function Index](reference/class-index.md) · [Step-by-Step Tutorials](../../../mods/index.md)

<a id="entrypoint-and-mod-lua"></a>

## Entrypoint and Mod Metadata

CCB discovers Mods without JSON manifest files: drop a folder containing `main.lua` under `mods/` and the loader recognizes it automatically. Add an optional `mod.lua` at the root whenever you want a localized display name, explicit load-order dependencies, world option overrides, or ordered `*.data.lua` static files.

### Declaring Mod Metadata

`mod.lua` runs in a lightweight discovery state before world loading and must return **exactly one** `ccb.ModDefinition` value:

```lua
-- mod.lua: discovery metadata file; must return exactly one ModDefinition object
local ccb = require("ccb")

return ccb.ModDefinition {
    id = "my_mod", -- unique Mod ID (defaults to folder name if omitted)
    name = ccb.content.text("Cleanwater Sensor Pack"), -- singular deferred translation only
    description = ccb.content.text("Adds a pocket water sensor and patrol alerts."),
    version = "0.1.0",
    dependencies = { "ccb" }, -- load after core CCB data
    ordered_data_files = true, -- scan *.data.lua files in order (defaults to false)
}
```

- **`id`**: Stable 1–256 byte Mod ID without `#`; defaults to the Mod folder name when omitted.
- **`name` / `description`**: Accept plain strings or singular `ccb.content.text(source, context?)` deferred translations (plural markers are rejected here); `name` defaults to the resolved `id`.
- **`entry`**: Root-relative entry script path, defaulting to `"main.lua"`. Pure data Mods declaring static data files or `world_options` may omit `main.lua`.
- **`data_path` and `ordered_data_files`**: `ordered_data_files` defaults to `false`; setting `true` scans `*.data.lua` files under `data_path` (default `""`, the Mod root) in native Mod and companion load order.
- **`dependencies` / `conflicts`**: Dense 1-based string arrays (up to 256 IDs) controlling load order and incompatibility checks.
- **Single-return rule**: In Lua 5.4, the first `require("...")` call returns both the module value and its loader path. If `mod.lua` forwards another module, wrap it in parentheses as `return (require("meta"))` so exactly one value is returned.

### Main Script and Root Table

`main.lua` runs inside an isolated per-Mod Lua 5.4 VM. Every Platform capability is accessed through `require("ccb")`—there is no global `game` table:

```lua
-- main.lua: access every Platform API through require("ccb") (no global game table)
local ccb = require("ccb")
-- Guard against major platform version mismatches at bootstrap
assert(ccb.platform_version == 1, "Requires CCB Lua Platform v1")
```

- **Metadata and version**: `ccb.platform_version` (always integer `1`) and `ccb.ModDefinition` (used only in `mod.lua`).
- **Bootstrap registration entries**: `ccb.content` (static definitions and transactional builders), `ccb.runtime` (named callbacks, lifecycle listeners, and synchronous engine hooks), and `ccb.dialogue` (dynamic NPC topics and topic extensions).
- **Live gameplay entries after `world_ready`**: `ccb.services` (68 domain submodules plus 22 top-level shortcuts), `ccb.state` (`world` and `character` persistent stores), `ccb.tasks` (save-safe turn timers), and `ccb.presentation` (choice menus, prompts, audio, and mini canvas windows).
- **Internal bridge**: `ccb._hooks_native` (internal backing table for `require("ccb_hooks")`; always require `"ccb_hooks"` in Mod scripts).
- Full root declarations: [Entrypoint and Core Types](reference/entrypoint-and-core.md).

<a id="content-builders-and-data-lua"></a>

## Content Definitions and Builders

You can author game content through two complementary paths: call `ccb.content.define_*` inside `*.data.lua` during ordered static loading (which participates in native JSON inheritance and replays a FlatBuffer binary cache on unchanged startups), or construct fluent builders with `ccb.content.<Builder>` in `main.lua` and stage them transactionally via `ccb.content.add(...)`.

### Static Items and Monsters

Inside `*.data.lua`, call `define_*` directly—no `add(...)` call is needed:

```lua
-- content/items.data.lua: define_* registers immediately during static load (no add() call)
local ccb = require("ccb")

ccb.content.define_item {
    id = "my_sensor",
    category = "tools",
    -- Counted item names accept plural_text; descriptions require singular text()
    name = ccb.content.plural_text("pocket water sensor", "pocket water sensors"),
    description = ccb.content.text("Reads heavy-metal and radiation levels at a glance."),
    symbol = "?",
    color = "light_cyan",
    mass = "120 g", -- .data.lua tables use unit strings (grams "g", milliliters "ml")
    volume = "100 ml",
}
```

```lua
-- content/monsters.data.lua: register a static monster prototype
local ccb = require("ccb")

ccb.content.define_monster {
    id = "my_scout_bot",
    name = ccb.content.text("camp scout bot"),
    description = ccb.content.text("A four-wheeled sensor box circling the purifier."),
    symbol = "r", -- fallback ASCII glyph when no tileset sprite is mapped
    color = "light_blue",
}
```

- **Deferred translation**: Use `ccb.content.plural_text(singular, plural, context?)` for item names with distinct plural forms, and `ccb.content.text(text, context?)` for singular names and descriptions (`description` fields reject `plural_text`).
- **Conditional cross-Mod content**: Call `ccb.content.is_mod_active("other_mod")` inside `.data.lua` to gate compatibility definitions (doing so marks that file uncached so it re-evaluates dynamically on each load).

### Crafting Recipes and Builders

Builders staged in `main.lua` enter your Mod's candidate transaction and commit atomically once validation succeeds; any error rolls back the entire batch in reverse order:

```lua
-- main.lua: stage a crafting recipe builder and commit it atomically via add()
local ccb = require("ccb")

local recipe = ccb.content.Recipe {
    id = "my_sensor",
    result = "my_sensor",
    category = "CC_OTHER",
    subcategory = "CSC_OTHER_OTHER",
    skill = "fabrication",
    difficulty = 1,
    duration_moves = 500, -- 500 moves (~5 turns / 5 seconds at base speed 100)
    autolearn = true, -- defaults to true; set false explicitly for book-only recipes
}
-- Either 2 scrap metal OR 1 steel chunk satisfies this ingredient group
recipe:component_any { { id = "scrap", count = 2 }, { id = "steel_chunk", count = 1 } }
-- count = -1 requires a screwdriver nearby without consuming charges or the tool
recipe:tool_any { { id = "screwdriver", count = -1 } }
ccb.content.add(recipe)
```

- **Adding, replacing, and cloning**: `ccb.content.add(def)` registers a new definition; `upsert_*` (such as `upsert_enchantment`) adds or replaces in load order; `edit_*` (such as `edit_item` or `edit_recipe`) clones an entry staged earlier by the **same** Mod.
- **Extending base-game groups**: To append loot entries to a base-game or earlier Mod's item group while preserving existing entries and ammo/magazine defaults, use `ccb.content.extend_item_group(group_def)`—never `edit_item_group`, which only clones your own Mod's staged definition. Targeted patches are also available via `patch_profession(id, opts)` and `extend_sidebar(id, children)`.
- Full builder catalog: [Content Definitions and Builders](reference/content.md) · [Tutorial: Items, Armor, and Recipes](../../../mods/content-data-lua.md).

<a id="services-quick-reference"></a>

## Player Handles and Services

`ccb.services` unlocks once the world finishes loading (`world_ready`). Live simulation entities—characters, monsters, items, vehicles, camps, and computers—are never exposed as raw C++ pointers; instead, you work with generation-checked `GameHandle` values:

```lua
local ccb = require("ccb")

-- Fetch the player character handle; always check :is_valid() on generation-checked handles
local avatar = ccb.services.handles.avatar()
if not avatar:is_valid() then return end

-- turn() returns the elapsed turn integer directly (1 turn = 1 second)
local turn = ccb.services.turn()
local msg = ccb.services.format(
    ccb.services.translate("Patrol active on turn %1$s."),
    { tostring(turn) }
)
-- message() posts to the in-game log; diagnostic() writes only to debug.log
ccb.services.message(msg)
ccb.services.diagnostic("my_mod: patrol check ran at turn " .. tostring(turn))
```

### Top-Level Service Shortcuts

- **Time and weather**: `ccb.services.turn()` returns the current turn integer; `time_snapshot()` returns turn, year, and season info; `weather_snapshot()` returns current weather ID, `temperature_c`, wind speed, and wind direction.
- **Messages and localization**: `message(text)` posts to the player message log; `diagnostic(text)` writes to `debug.log` without altering game state; `translate(text, context?)` and `translate_plural(s, p, count, context?)` look up active gettext catalogs; `format(template, args_array)` expands positional `%1$s` placeholders.
- **One-call snapshots**: `character_snapshot`, `inventory_snapshot`, `item_contents_snapshot`, `equipment_snapshot`, `effects_snapshot`, `bionics_snapshot`, `mutations_snapshot`, `skills_snapshot`, `missions_snapshot`, `activity_snapshot`, `movement_modes_snapshot`, `current_tile_snapshot`, and `nearby_creatures_snapshot` all return detached read-only `CcbResult` snapshots.

### Six Domain Service Volumes

The 68 submodules under `ccb.services` are organized into 6 focused reference volumes:

| Gameplay Area | Reference Volume | Key Submodules |
| --- | --- | --- |
| Body, stats, and progression | [Characters and Stats](reference/services-characters.md) | `handles`, `characters`, `needs`, `wounds`, `skills`, `proficiencies`, `mutations`, `bionics`, `morale`, `activities` |
| Creature queries, buffs, and magic | [Combat, Monsters, and Spells](reference/services-combat.md) | `creatures`, `monsters`, `effects`, `spells`, `martial_arts`, `targeting`, `spawns`, `hordes` |
| Item movement, gear, and crafting | [Items, Inventory, and Trade](reference/services-items.md) | `items`, `inventory`, `equipment`, `crafting`, `recipes`, `requirements`, `trade` |
| Coords, tiles, vehicles, and orbits | [World, Map, and Vehicles](reference/services-world.md) | `world`, `map`, `mapgen`, `overmap`, `relocation`, `vehicles`, `weather`, `zones`, `space`, `coords` |
| Companions, factions, and quests | [NPCs, Factions, and Missions](reference/services-npcs.md) | `npcs`, `factions`, `followers`, `camps`, `missions`, `interaction`, `lore`, `snippets` |
| Calendar, units, RNG, and variables | [Time, Prompts, and Utilities](reference/services-utility.md) | `time`, `units`, `random`, `types`, `enums`, `variables`, `registry`, `messages`, `sound` |

- Top-level shortcut signatures: [Services Overview](reference/services.md).

<a id="ccbresult-and-gamehandle"></a>

## Health, Effects, and Results

Calls under `ccb.services` use three distinct return shapes—knowing which one a method returns avoids nil-indexing bugs:

1. **Standard `CcbResult` envelope**: Most single-entity reads and mutations return `{ ok = boolean, value = ..., error = { code, message } }`. Always check `if res.ok then` before reading `res.value`.
2. **Bare page or summary table on success**: High-frequency queries such as `creatures.nearby` and `creatures.visible_monsters` return the **plain page/summary table directly** when valid (`page.ok` is `nil`), and only return `{ ok = false, error = ... }` when the handle or map fails—check `if page.ok == false then return end`.
3. **Direct typed values**: Value constructors and pure clock reads such as `turn()`, `types.id(kind, val)`, `time.duration(n, unit)`, and `coords.tripoint_abs_ms(x, y, z)` return the value directly and throw a Lua error on invalid type tags.

```lua
-- Read a character snapshot and heal every body part by 10 HP
local ccb = require("ccb")
local avatar = ccb.services.handles.avatar()
-- Guard against expired or unloaded entity handles before calling services
if not avatar:is_valid() then return end

-- Single-entity calls return a CcbResult envelope: verify .ok before reading .value
local snap = ccb.services.characters.snapshot(avatar)
if not snap.ok then return end

-- Restore 10 HP across all body parts (valid amount range: 1..10000)
local healed = ccb.services.characters.heal_all(avatar, 10)
if healed.ok then
    ccb.services.message(snap.value.name .. " recovered 10 HP across all limbs.")
end
```

```lua
-- Build a typed GameId (kind is "effect", never "effect_type") and a 30-turn TimeDuration
local eff_id = ccb.services.types.id("effect", "adrenaline")
local dur = ccb.services.time.duration(30, "turn")
-- intensity defaults to 0 (native stacking rules); set 1 explicitly for 1 stack
ccb.services.effects.add(avatar, eff_id, dur, { intensity = 1 })
```

```lua
-- Query visible hostile monsters within 12 map tiles
local page = ccb.services.creatures.nearby(avatar, {
    radius = 12, -- search radius in map squares
    kind = "monster",
    attitude = "hostile",
    visible_only = true,
    limit = 32,
})
-- Bare-page queries leave page.ok as nil on success and only set ok = false on error
if page.ok == false then return end
for _, entry in ipairs(page.items) do
    -- entry.handle is a live GameHandle for this callback; never cache handles across turns
end
```

- **Exact `types.id(kind, value)` kind names**: Use `"item"` (never `"itype"`), `"effect"` (never `"effect_type"`), `"body_part"`, `"damage_type"`, `"monster"`, `"mutation"`, `"bionic"`, or `"spell"`. When probing an optional ID that might not be loaded, use `require("std.variables").safe_id(kind, name)` to get `nil` instead of an error.
- **`effects.add` options (`CcbEffectAddOptions`)**: `body_part` (`GameId<body_part>`, optional), `intensity` (integer, defaults to `0` for native default/stacking behavior), `permanent` (defaults to `false`), and `force` (bypasses native immunity checks, defaults to `false`).
- **Common health and need calls**: `characters.heal(ch, bp_id, amount)` (`1..10000`), `characters.set_hp(ch, bp_id, hp, native_fallback?)`, `characters.damage(ch, dmg_type_id, amount, opts?)`, and `needs.modify(ch, { stamina = 100 })`.
- Details: [Characters and Stats](reference/services-characters.md#ccbcharactersapi) · [Combat, Monsters, and Spells](reference/services-combat.md#ccbeffectsapi) · [Return Values and Pitfalls](reference/services-contracts.md).

<a id="give-items-and-inventory"></a>

## Items, Inventory, and Gear

Choose the item API that matches where the item lives or should land:

```lua
-- 1) Deliver an item to a character (drops at feet if pockets are full) and consume fuel
local ccb = require("ccb")
local avatar = ccb.services.handles.avatar()
if not avatar:is_valid() then return end -- verify handle validity before inventory calls

local sensor_id = ccb.services.types.id("item", "my_sensor")
local got = ccb.services.inventory.receive_item(avatar, sensor_id, 1)
if got.ok then -- check CcbResult.ok before reading the delivered item snapshot
    ccb.services.message("Received: " .. got.value.name)
end

-- Consume 1 matching item quietly (returns ok = false without partial removal or popups)
local cell_id = ccb.services.types.id("item", "battery")
local used = ccb.services.inventory.consume(avatar, cell_id, 1)
```

```lua
-- 2) Spawn an item onto the map tile and inspect wielded / worn equipment
local snap = ccb.services.creatures.snapshot(avatar)
if snap.ok then
    -- 4th arg allow_overflow = true spills onto adjacent tiles when full (default false)
    ccb.services.world.spawn_item(snap.value.position, sensor_id, 1, true)
end

-- wielded.value is nil when unarmed; is_wearing checks exact worn gear (not pocket contents)
local wielded = ccb.services.inventory.wielded(avatar)
local pack_id = ccb.services.types.id("item", "backpack")
local has_pack = ccb.services.inventory.is_wearing(avatar, pack_id)
if wielded.ok and wielded.value == nil and has_pack.ok and has_pack.value then
    ccb.services.message("Hands are empty and a backpack is worn.")
end
```

- **`inventory.receive_item` vs `inventory.give`**: `receive_item(ch, item_id, qty, { force_equip = false, container = ... })` uses native `i_add_or_drop` (preserving default ammo, using `qty` as charges for charge-counted items, and dropping overflow at the character's feet); `give(ch, item_id, qty, { charges = ..., birthday = ... })` customizes charges or item birthday. Group variants are `receive_group` and `give_group`.
- **`world.spawn_item` caps**: `quantity` accepts `1..1,000,000` for charge-counted items and up to `100` instances per call for non-charge items; `allow_overflow` defaults to `false`.
- **`inventory.wielded` and `is_wearing`**: `wielded(ch)` returns a `CcbResult` whose `value` is `nil` when unarmed; `is_wearing(ch, item_id)` checks exact worn `item_id` membership only (ignoring held items and pocket contents).
- **Exact-handle transfers and equipping**: Move a specific `item_handle` across ground tiles, container pockets, vehicle cargo, and character slots with `ccb.services.items.transfer(item_handle, src_holder, dst_holder, qty?)`. Equip or stow items atomically with `ccb.services.equipment.wield / wear / unequip / stow_current_weapon` (preflighted so failed capacity checks leave existing gear untouched).
- Details: [Items, Inventory, and Trade](reference/services-items.md#ccbplatforminventoryapi) · [World, Map, and Vehicles](reference/services-world.md#ccbworldapi).

<a id="state-and-tasks"></a>

## Saved State and Timers

Plain Lua variables reset whenever the player quits, reloads a save, or hot-reloads scripts. Store persistent data in `ccb.state` and schedule save-safe delayed callbacks through `ccb.tasks`:

```lua
local ccb = require("ccb")

-- World-scoped state (per-Mod namespace) and character-scoped state (per-player in Co-op)
local runs = ccb.state.world.get("patrol_runs", 0)
ccb.state.world.set("patrol_runs", runs + 1)
ccb.state.character.set("met_guide", true)

-- Assign nil to delete a key; pass ccb.services.types.null to keep an explicit empty key
ccb.state.character.set("temp_marker", nil)
local keys_page = ccb.state.character.keys(nil, 50) -- default limit 20, range 1..200
```

```lua
-- Register the named handler during main.lua bootstrap (3rd arg 1 is payload_version)
ccb.runtime.handler("my_pulse_tick", function(task)
    -- Re-check task.actor:is_valid() when the timer fires turns or reloads later
    if task.actor and task.actor:is_valid() then
        ccb.services.needs.modify(task.actor, { stamina = 100 })
    end
end, 1)

-- Inside any live callback after world_ready, schedule a 10-turn character-scoped timer
local avatar = ccb.services.handles.avatar()
if avatar:is_valid() then
    local task_id = ccb.tasks.after(10, "my_pulse_tick", { step = 1 }, 1, "character", avatar)
    -- Cancel any time before individual dispatch begins:
    ccb.tasks.cancel(task_id)
end
```

- **`ccb.state` allowed types and quotas**: Accepts numbers, booleans, strings (`<= 64 KiB`), `TripointCoord` (`tripoint_abs_ms`), `ccb.services.types.null`, and dense 1-based arrays (up to `512` nodes and `8` nesting levels). Up to `1,024` keys per scope (`1..256` byte keys). **Never pass `GameHandle`, functions, or sparse tables with holes.**
- **`ccb.tasks.after` and `every` parameters**: `(turns_or_interval, handler_id, payload?, payload_version?, scope?, actor?, participants?)`. `payload_version` defaults to `1`; `scope` defaults to `"world"` (`"character"` or `"world"`). Live `actor` and up to `4` named `participants` are persisted by permanent native UID and resolved back into fresh `GameHandle` values on dispatch; if a required entity sits in an unloaded map chunk, the task automatically retries after `3,600` turns. Maximum `1,024` pending tasks per Mod.
- **Turn-queue helpers**: Use `ccb.tasks.after_character_turn(ch, turns, handler_id, data?)` or deduplicated `ccb.tasks.ensure_avatar_turn(turns, handler_id)` when work should fire right on a character's own turn pass.
- Details: [State, Tasks, and Presentation](reference/state-tasks-presentation.md#ccbplatformstate) · [Load Order and Saves](lifecycle-and-architecture.md).

<a id="presentation-and-canvas"></a>

## Menus, Prompts, and Canvas

`ccb.presentation` covers replay-safe modal menus, text inputs, confirmations, Mod-local sound playback, and real-time ImGui mini windows (`canvas`):

```lua
local ccb = require("ccb")

-- Modal single-choice menu: enabled defaults to true; returns nil if the player cancels
local choice = ccb.presentation.choose("Found a sealed water valve. Action?", {
    { id = "open", label = "Open valve", description = "Releases stored clean water" },
    { id = "leave", label = "Leave sealed", enabled = true },
})
-- Chain a yes/no confirm prompt and a 32-character text input box
if choice == "open" and ccb.presentation.confirm("Open the valve right now?") then
    local tag = ccb.presentation.input_text("Inspection note", { initial = "OK", max_length = 32 })
    ccb.presentation.notice("Saved note: " .. tostring(tag or ""))
end
```

```lua
-- Open a 320x200 logical-pixel window (RGBA color channels MUST be 0.0..1.0 floats, never 255!)
ccb.presentation.canvas({ title = "Water Scope", width = 320, height = 200, fps = 60 }, function(ctx)
    -- ctx is borrowed per frame only; close the canvas loop when Escape is pressed
    if ctx:key_pressed("escape") then ctx:close() return end
    local m = ctx:mouse()
    ctx:rect(0, 0, 320, 200, 0.06, 0.08, 0.11, 1.0) -- dark slate backdrop
    ctx:text(12, 14, string.format("mouse: %d, %d (%d ms)", m.x, m.y, ctx.elapsed_ms), 1.0, 1.0, 1.0, 1.0)
    if ctx:button("btn_close", "Close", 12, 48, 96, 28, false) then
        ctx:close()
    end
end)
```

- **Standard prompt rules**: `choose` requires a dense array of choices with unique `id` strings (`1..96` bytes); `enabled` defaults to `true`, and cancelling returns `nil`. Optional `position` (`tripoint_abs_ms`) map markers must be supplied for **every** entry or none. `input_text` supports `initial`, `description`, `width` (`0..240`, default `0`), `max_length` (`1..32768`), and `only_digits`. Additional helpers include `notice_any_key`, `notice_large`, `notice_top`, and `play_sound(rel_path, volume?)` (`volume` `0..128`, default `100`, confined to the owning Mod directory).
- **`canvas` defaults and critical pitfalls**:
  - `PlatformCanvasOptions` defaults: `width = 960`, `height = 720` (`1..2048` logical pixels, scaled uniformly to fit the display), `fps = 60` (`15..120`), `allow_quit = true` (when `false`, your callback must draw its own close control), and optional Mod-relative `music` (restored automatically on exit).
  - **Normalized `0..1` color floats**: `ctx:rect(x, y, w, h, r, g, b, a)` and `ctx:text(x, y, str, r, g, b, a)` require **`0.0` to `1.0` RGBA floats**—passing `255` raises an out-of-range error!
  - **Frame bounds**: Maximum `4,096` primitives per frame; canvases do not advance game turns, cannot nest, invalidate `ctx` as soon as the frame callback returns, and return `false` without invoking `draw` when running headless.
- For interactive map-tile or direction picking, use `ccb.services.targeting.choose_map_square / choose_adjacent / choose_direction` in [Combat, Monsters, and Spells](reference/services-combat.md#ccbtargetingapi) and [State, Tasks, and Presentation](reference/state-tasks-presentation.md#platformcanvascontext).

<a id="native-hooks-and-std"></a>

## Events, Hooks, and Helpers

CCB separates engine notifications from cross-Mod extension points: subscribe to native lifecycle and synchronous engine hooks via `ccb.runtime.on` / `ccb.runtime.hook`, and publish extensible Mod-to-Mod hooks via `require("ccb_hooks")`.

```lua
local ccb = require("ccb")

-- 1) Subscribe to lifecycle events (payload.new_game is true only on initial world creation)
ccb.runtime.handler("on_ready_greet", function(payload)
    if payload and payload.new_game then
        ccb.services.message("New world initialized!")
    end
end, 1)
ccb.runtime.on("world_ready", "on_ready_greet")

-- 2) Subscribe to synchronous gameplay hooks (higher priority runs first; default 0)
ccb.runtime.handler("after_craft", function(payload)
    ccb.services.diagnostic("Craft result hook fired")
end, 1)
ccb.runtime.hook("on_craft_result", "after_craft", { priority = 10 })
```

```lua
-- 3) Define an extensible cross-Mod hook (ID prefix must match your defining Mod)
local ccb = require("ccb")
local hooks = require("ccb_hooks")

hooks.define {
    id = "my_mod:purifier.activate",
    kind = "action", -- "action" | "query" | "event"
    params = { actor = "character?" },
    run = function(p)
        ccb.services.message("Purifier module activated!")
    end,
}

hooks.wrap("my_mod:purifier.activate", function(next_fn, p)
    return next_fn(p) -- run custom code before or after the underlying provider
end)
-- After hooks_frozen / world_ready, invoke or schedule it across Mods:
-- hooks.call("my_mod:purifier.activate", { actor = avatar }, { optional = true })
```

- **`ccb.runtime.on` lifecycle events**: `hooks_frozen`, `character_ready` (`payload.actors.character` and `payload.new_character`), `world_ready` (`payload.new_game`), `character_conditions_changed`, `before_save`, `after_save`, `avatar_death` (delivers copied `character_id` and `position` with no live handle), `shutdown`, plus `game:*` stream events such as `game:character_gains_effect` and cancellable `game:befor_installs_cbm`.
- **`ccb_hooks` phase boundary**: `hooks.define`, `override`, `wrap`, and `on` are only valid during Mod loading (before `hooks_frozen`); `hooks.call`, `query`, `emit`, `schedule`, and `provider_info` unlock after `hooks_frozen`. Note that an `action` hook's optional `when` predicate is evaluated by `hooks.query` for pure precondition previews and **never** short-circuits `hooks.call`.
- **Bundled `std.*` helpers**: `require("std.table")` (copy, merge, `contains`, `is_empty`), `require("std.math")` (`clamp`, `round_half_away`, 2D Chebyshev `rl_dist`, `time_until_named`), `require("std.variables")` (`safe_id`, typed global/actor variable & tripoint helpers), and `require("std.task_migrations")` (save-load task rewrites and silent retirement).
- Browse all 62 engine hook payloads in [Game Events and Hooks Dictionary](hooks-reference.md) · [Runtime and Event Payloads](reference/runtime-and-events.md) · [Native Hooks SDK](reference/native-hooks.md).

<a id="dialogue"></a>

## Static and Dynamic Dialogue

Author fixed conversation trees with declarative conditions in `*.data.lua` via `ccb.content.define_dialogue_topic`. Switch to `ccb.dialogue` in `main.lua` whenever lines or replies compute arbitrary Lua expressions, run custom callbacks, or inject replies into existing base-game NPC topics:

```lua
-- content/dialogue.data.lua: declarative static dialogue using deferred text() translations
local ccb = require("ccb")

ccb.content.define_dialogue_topic {
    id = "TALK_MY_GUIDE",
    line = ccb.content.text("Purifier pressure looks steady today. Need a briefing?"),
    replies = {
        { text = ccb.content.text("Check local water sources"), success = { topic = "TALK_MY_GUIDE_WATER" } },
        -- TALK_DONE is the built-in topic ID that ends the conversation
        { text = ccb.content.text("See you later"), success = { topic = "TALK_DONE" } },
    },
}
```

```lua
-- main.lua: register dynamic Lua lines and replies at bootstrap (replace_built_in_responses defaults to true)
local ccb = require("ccb")

ccb.dialogue.register_topic {
    id = "TALK_MY_GUIDE_WATER",
    dynamic_line = function(ctx)
        -- Translate template fragments dynamically inside callbacks
        return ccb.services.format(
            ccb.services.translate("It is turn %1$s and the filter core is clean."),
            { tostring(ccb.services.turn()) }
        )
    end,
    responses = {
        -- Attach text_translation = {} so static reply text uses gettext; on_action is writable
        { text = "Take spare sensor", text_translation = {}, topic = "TALK_DONE",
          on_action = function(ctx)
              ctx:grant_item_to_speaker(ccb.services.types.id("item", "my_sensor"))
          end },
    },
}
```

- **`register_topic` vs `extend_topic`**: Both must run during `main.lua` bootstrap (before `world_ready`) and cannot share a topic `id` with low-level `ccb.runtime.dialogue_topic`. `register_topic` sets `replace_built_in_responses = true` by default; to append replies onto an existing NPC topic without wiping native responses, call `ccb.dialogue.extend_topic { id = "...", insert_before_standard_exits = true, responses = { ... } }`.
- **Translation and `PlatformDialogueContext` rules**: Static strings in `ccb.dialogue` stay literal unless you attach `dynamic_line_translation = {}` or `text_translation = {}` (with optional `{ context = "..." }`); inside callback functions, translate individual fragments with `ccb.services.translate`. The `ctx` object expires when the callback returns, and mutating helpers (`start_trade()`, `grant_item_to_speaker(...)`, `succeed_selected_mission()`) are restricted to writable `on_action` / `on_enter` stages.
- Details: [NPC Dialogue System](reference/dialogue.md) · [Static Dialogue and Widgets](reference/declarative-dialogue.md) · [NPCs, Factions, and Missions](reference/services-npcs.md).

<a id="cli-and-tooling"></a>

## Scaffolding and Headless Testing

You can scaffold projects, run static LuaLS type diagnostics, and simulate deterministic turns from the terminal without opening a game window:

```sh
# 1. Scaffold a new Mod with VS Code / LuaLS autocomplete (--template minimal or complete)
python3 tools/create_lua_mod.py /path/to/my_mod --template complete

# 2. Add .luarc.json + .ccb-sdk declarations to an existing Mod and run static checks
python3 tools/lua_api/mod_sdk.py init /path/to/my_mod \
  --declarations /path/to/ccb/data/lua/types/ccb_platform_v1.d.lua
python3 tools/lua_api/mod_sdk.py check /path/to/my_mod

# 3. Verify loading, simulate 20 headless turns, and dump all registered hooks as JSON
./ccb_headless --verify-only --datadir data --user-dir /tmp/ccb-check/
./ccb_headless --seed 424242 --turns 20 --datadir data --user-dir /tmp/ccb-check/
./ccb_headless --list-hooks --json
```

- **Editor SDK files**: `.luarc.json` and `.ccb-sdk/` (created by `create_lua_mod.py` unless `--no-editor` is passed, or via `mod_sdk.py init`) exist purely for IDE autocomplete and are ignored by the game runtime. After updating CCB, run `mod_sdk.py compare /path/to/my_mod --declarations ...` to inspect declaration changes.
- **Offline save inspection and live reload**: Inspect saved `lua_platform_world.json` or character state files offline with `python3 tools/lua_api/inspect_state.py`. In-game, use **Debug Menu → Game → Reload Lua Mod scripts** to hot-swap `main.lua` callbacks whenever static content fingerprints are unchanged, or open **Debug Menu → Console → Lua** to evaluate live snippets inside any loaded Mod's state.
- Full workflow: [Debugging, Testing, and Troubleshooting](../../../mods/debugging-and-testing.md).
