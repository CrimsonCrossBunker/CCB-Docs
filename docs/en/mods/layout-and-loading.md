---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: mods.layout-and-loading
title: Mod Layout & Load Rules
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
- data/lua/LUA_FIRST_PLATFORM.md
- data/lua/types/ccb_platform_v1.d.lua
- data/mods/Lua_First_Example/mod.lua
- data/mods/Lua_First_Example/main.lua
source_symbols:
- ModDefinition
- CcbModsApi
- CcbOptionsApi
- CcbRegistryApi
- CcbSafetyApi
source_queries: []
source_fingerprint: c0ee6b05cb96d0b81d8f0e863c8345d7b3264dd33890b8aa3f55211d58ebe6c7
authority: source-and-tests
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 4dd5701afd0fbfc101482094304f58a59a9bc16e62fe4be83899ade6310aa7e6
prerequisites:
- mods.quickstart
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
risk_level: normal
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/mods/layout-and-loading/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/mods/layout-and-loading/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/mods/layout-and-loading/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/mods/layout-and-loading/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: data/lua/LUA_FIRST_PLATFORM.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/LUA_FIRST_PLATFORM.md
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua
- path: data/mods/Lua_First_Example/mod.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/mods/Lua_First_Example/mod.lua
- path: data/mods/Lua_First_Example/main.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/mods/Lua_First_Example/main.lua
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28mods.layout-and-loading%29%3A+&body=Document+ID%3A+mods.layout-and-loading%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Mod Layout & Load Rules

In the [10-Minute Quickstart](quickstart.md), a two-file folder with `mod.lua` and `main.lua` was enough to ship a working charm. Once your Mod grows to dozens of items, layered runtime systems, optional cross-Mod patches, and localized string catalogs, understanding how the engine discovers files, orders dependencies, and rolls back broken registrations saves hours of guesswork.

This chapter walks through the complete CCB Lua Mod directory layout, metadata manifest fields, load-order and rollback guarantees, startup registration versus active-world execution, and all 8 utility and inspection service modules: `ccb.services.mods`, `ccb.services.options`, `ccb.services.gameplay`, `ccb.services.registry`, `ccb.services.types`, `ccb.services.enums`, `ccb.services.constants`, and `ccb.services.safety`.

## How CCB Isolates and Loads Mods

CCB embeds Lua Platform v1 as its sole scripting and content-extension runtime. At startup and world load, the Mod scanner inspects subfolders under both the bundled `data/mods/` directory and the user save directory's `mods/` folder. Any folder with a root-level `main.lua` or `mod.lua` is discovered as a native Platform Mod.

Four architectural guarantees govern every loaded Mod:

- **One isolated Lua 5.4 VM per Mod**: Each active Mod runs inside its own `lua_State` with separate globals, module caches, and ownership tokens. Every engine capability enters through `local ccb = require("ccb")`; there is no global `game` table and no legacy EOC runner.
- **Trusted player-selected code**: Enabled Mods run with the full Lua 5.4 standard library and local module searchers. Before evaluating external `mod.lua` metadata for the first time in a session, the Mod manager presents a session execution-risk notice.
- **Atomic content transactions and rollback**: All items, recipes, monsters, and worldgen rules staged during loading accumulate inside a candidate `content_transaction`. If any reference fails validation, a numeric unit overflows, or a Lua error fires, CCB rolls back the entire candidate in reverse registration order so half-built definitions never leak into the game.
- **Generation-checked handles**: Live entity references (`GameHandle`) check the owning Mod token, runtime generation, and world generation on every call. After world switches, entity removal, or script reloads, stale handles fail closed instead of dereferencing dangling C++ pointers.

## Folder Layout and Submodules

A minimal Mod only needs `main.lua` at its root (and a static-data or world-options Mod can even omit `main.lua` in favor of `mod.lua` plus data files). For medium and large projects, splitting metadata, ordered static data, entry wiring, live runtime logic, and compiled translation catalogs keeps every file focused:

```text
my_cleanwater_mod/
├── mod.lua                         -- Metadata manifest: ID, title, dependencies, data flags
├── main.lua                        -- Wiring entry: handlers, lifecycle hooks, fluent builders
├── data/                           -- Ordered static data folder (paired with data_path)
│   ├── 01_materials.data.lua       -- Base materials and custom flags loaded first
│   ├── 02_items.data.lua           -- Bulk define_item tools and armor loaded second
│   └── mod_interactions/           -- Optional companion-Mod compatibility data
│       └── aftershock_exoplanet/   -- Scanned only when that companion Mod is also active
│           └── 01_compat.data.lua
├── content/                        -- Fluent builder modules loaded via require from main.lua
│   └── recipes.lua
├── runtime/                        -- Live world callbacks, tasks, dialogue, and UI logic
│   ├── bootstrap.lua
│   └── radar.lua
└── lang/                           -- Compiled gettext catalogs for external user Mods
    └── mo/
        └── zh_CN/
            └── LC_MESSAGES/
                └── my_cleanwater_mod.mo
```

Subfolder names like `content/` and `runtime/` are clean conventions rather than hardcoded loader requirements. If you generate `.luarc.json` and `.ccb-sdk/` with `tools/create_lua_mod.py`, they exist purely for editor autocomplete and are ignored at runtime.

### Ordered Data File Execution

Setting `ordered_data_files = true` in `mod.lua` instructs CCB to scan recursively for `*.data.lua` files under your Mod root (or under `data_path` when configured) and execute them inside a shared ordered-data Lua session during world data loading.

Execution order is strictly deterministic across operating systems:

1. **Breadth-first directory traversal and lexical basename slots**: Directories are traversed breadth-first in lexical order, and files are grouped into slots by their stem (filename without `.json` or `.data.lua`). Numbered prefixes such as `01_flags.data.lua`, `02_items.data.lua`, and `03_monsters.data.lua` guarantee exact intra-Mod execution order.
2. **JSON precedes Lua within the same basename slot**: Inside any shared basename slot, CCB loads the unnumbered `.json` file first, numbered `.data-part-000000` fragments next in numeric order, and the `.data.lua` file last. A `.data.lua` file can therefore safely `copy_from` an abstract template defined in a sibling JSON file.
3. **Companion `mod_interactions` folders run in interaction order**: Primary Mod data skips `mod_interactions/` subfolders on the first pass, then automatically loads `mod_interactions/<companion_mod_id>/*.data.lua` in native interaction order for every active companion Mod.

Here is a `mod.lua` manifest that scopes ordered `*.data.lua` scanning to `data/` so `runtime/` scripts are never scanned as static data files:

```lua
local ccb = require("ccb")

-- Return exactly one ModDefinition value enabling ordered *.data.lua scanning under data/
return ccb.ModDefinition {
    id = "my_cleanwater_mod",
    name = ccb.content.text("Cleanwater Tactical Expansion"),
    description = ccb.content.text("Demonstrates multi-file layout, ordered data, and inspection APIs."),
    version = "1.0.0",
    dependencies = { "ccb" },
    -- Restrict JSON and *.data.lua discovery to data/ while keeping require rooted at Mod root
    data_path = "data",
    -- Execute data/*.data.lua automatically in deterministic lexical slot order
    ordered_data_files = true,
}
```

### Loading Submodules with Require

Whenever `main.lua` or any helper file calls `require("runtime.radar")`, CCB's Mod-local package searcher runs before standard Lua searchers and resolves `runtime/radar.lua` or `runtime/radar/init.lua` relative to your **Mod root**. Even when `data_path` points to a subfolder like `"data"`, `entry` (`main.lua`) and `require(...)` always resolve from the Mod root directory.

A clean multi-file pattern exports plain tables of functions from submodules and keeps `main.lua` as a concise wiring hub:

```lua
local ccb = require("ccb")
-- Assert major Platform version 1 up front for clear diagnostics on future major upgrades
assert(ccb.platform_version == 1, "Requires CCB Lua Platform v1")

-- require always resolves from the Mod root folder (content/recipes.lua and runtime/radar.lua)
local recipes = require("content.recipes")
local radar = require("runtime.radar")

-- Register named callbacks; trailing integer 1 is the persisted task payload_version
ccb.runtime.handler("cleanwater_on_ready", radar.on_world_ready, 1)
ccb.runtime.handler("cleanwater_scan_area", radar.scan_surroundings, 1)

-- Subscribe to the world_ready lifecycle event and stage recipe builder drafts
ccb.runtime.on("world_ready", "cleanwater_on_ready")
recipes.register(ccb)
```

> **Watch out for Lua 5.4's two-value `require` return**: On first load, Lua 5.4's `require("my_meta")` returns **two** values (the module export and the resolved loader path). Because `mod.lua` requires **exactly one** `ccb.ModDefinition` return value, wrap any forwarded metadata module in parentheses — `return (require("my_meta"))` — to discard the second return value. `require("ccb")` itself is preloaded by the engine and always returns a single table.

## Metadata Manifest and Load Order

CCB evaluates `mod.lua` during Mod discovery before any world loads. Passing an options table to `ccb.ModDefinition` declares display strings, topological load dependencies, conflict guards, and world option overrides.

All supported `ccb.ModDefinition` (`ModDefinitionOptions`) fields, limits, and defaults:

| Field | Type | Default and validation rules |
| --- | --- | --- |
| `id` | `string` | Stable 1–256-byte Mod ID (`#` is forbidden); defaults to the Mod's root folder name |
| `name` | `string \| LocalizedText` | Display title in the World Creation Mod picker (1–512 bytes); defaults to resolved `id` |
| `description` | `string \| LocalizedText` | Player-facing summary (up to 4,096 bytes); singular text only — plural text is rejected |
| `version` | `string` | Author-defined version string (1–128 bytes) shown in logs and diagnostics |
| `authors` | `string[]` | Dense `1..N` array of unique author names (holes or duplicate entries are rejected) |
| `maintainers` | `string[]` | Dense `1..N` array of maintainer names |
| `category` | `string` | Existing Mod-list category ID such as `"content"`, `"rebalance"`, `"items"`, `"misc_additions"`, or `"total_conversion"` |
| `dependencies` | `string[]` | Dense `1..N` array of up to 256 unique Mod IDs guaranteed to load before this Mod; typically `{ "ccb" }` |
| `conflicts` | `string[]` | Stable Mod IDs incompatible with this Mod; blocks enabling both in the same world |
| `core` | `boolean` | Defaults to `false`; `true` marks a core base game package (each world starts with one core Mod, `"ccb"`) |
| `obsolete` | `boolean` | Defaults to `false`; `true` hides the Mod from new-world creation while keeping existing saves playable |
| `entry` | `string` | Root-relative entry script path (up to 4,096 bytes), defaulting to `"main.lua"`; optional when declaring static data or world options |
| `data_path` | `string` | Root-relative subfolder restricting JSON and `*.data.lua` scanning; `entry` and `require` stay rooted at Mod root |
| `ordered_data_files` | `boolean` | Defaults to `false`; `true` loads `*.data.lua` in deterministic slot order alongside JSON and `mod_interactions/` |
| `load_with_data` | `boolean` | Defaults to `false`; `true` runs the static entry in native Mod and companion order during world data loading |
| `world_options` | `table<string, boolean\|number\|string>` | World or external option overrides applied after this Mod's data and before the next Mod |
| `interaction_world_options` | `table<string, table<string, boolean\|number\|string>>` | Per-companion option overrides keyed by active companion Mod ID, applied after each companion's interaction data |
| `loading_images` | `string[]` | Loading-screen image paths relative to the Mod directory tree |
| `disable_other_loading_screens` | `boolean` | Defaults to `false`; `true` replaces earlier loading screens with this Mod's `loading_images` |

### Dependency Resolution and Conflicts

When a player finalizes the Mod list in World Creation (or runs `ccb_headless --check-mods`), the loader resolves a deterministic `active_mod_order`:

- **Core Mod first**: The single `core = true` package (`"ccb"`, with legacy alias `"dda"` normalized to `"ccb"` in world queries) always occupies load slot `0`.
- **Dependencies precede dependents**: Declaring `dependencies = { "ccb", "mod_a" }` guarantees that `ccb` and `mod_a` finish staging their static data, `world_options`, and `main.lua` before your Mod runs — making `copy_from` inheritance and `ccb.content.replace` overrides across Mods deterministic.
- **Missing dependency and conflict rejection**: Missing dependencies, dependency cycles, or two active Mods naming each other in `conflicts` abort world setup early with an explicit diagnostic.
- **Retiring merged sub-Mods safely**: Setting `obsolete = true` keeps legacy worlds that already recorded your Mod ID loading cleanly without letting new worlds pick the retired package.

### Atomic Validation and Rollback

CCB never mutates native C++ registries half-way through a broken Lua script. Instead, every load pass runs inside an atomic `content_transaction`:

1. **Draft staging**: While `*.data.lua` and `main.lua` execute, `ccb.content.*` builders and `define_*` calls stage typed drafts and operation tags (`add`, `replace`, `edit`, `upsert`, `extend`) inside your Mod's candidate transaction.
2. **Reference resolution and finalization**: Once entry execution finishes, CCB resolves `copy_from` chains in dependency order, checks every referenced material, skill, ammo type, item group, and named `ccb.runtime.handler`, and computes derived caches plus static content fingerprints.
3. **Commit or reverse-order rollback**: Valid candidates commit atomically. Any Lua exception or validation failure invokes `discard()`, undoing every staged mutation across items, recipes, creatures, character systems, presentation, and worldgen in reverse order and retiring the failed candidate's owner token.

Static content fingerprints also gate live script hot-reloading. Triggering **Debug menu → Game → Reload Lua Mod scripts** compares the new static fingerprint against the loaded world: edits to callback functions inside `runtime/*.lua` swap in place without restarting, whereas edits to `ccb.content.*` builders or `*.data.lua` definitions reject the live swap and prompt for a full world reload.

## Startup Registration vs Active World

Keeping **startup content registration** separate from **active-world callbacks** prevents the most common beginner errors in CCB modding:

| Aspect | Startup Content Registration | Active World Execution |
| --- | --- | --- |
| **When it runs** | Top-level execution of `*.data.lua` and `main.lua` during data/world loading | Inside registered handlers after `world_ready` fires (events, item use, hooks, dialogue, tasks) |
| **World & avatar state** | No map, calendar, avatar, or save sidecar exists yet | Map, avatar, inventories, and save sidecars are live in memory |
| **Available APIs** | `ccb.content.*`, `ccb.content.is_mod_active`, `ccb.services.tileset.register`, `ccb.runtime.handler` / `on` / `hook`, `ccb.dialogue.*` | `ccb.services.*`, `ccb.state.world` / `character`, `ccb.tasks.*`, `ccb.presentation.*` |
| **Forbidden calls** | Calling `ccb.services.message`, `handles.avatar()`, or `ccb.state.*` at top level (fails closed immediately) | Calling `ccb.content.add` or `edit_*` after sealing (throws `content transaction is no longer building`) |

To branch on optional companion Mods during startup registration, call `ccb.content.is_mod_active(mod_id)` at the top level of `main.lua`; once inside live callbacks, use `ccb.services.mods` and live services:

```lua
local ccb = require("ccb")

-- Startup registration: no world exists yet, so query selected Mods via content.is_mod_active
if ccb.content.is_mod_active("aftershock_exoplanet") then
    local cell = ccb.content.Item {
        id = "cleanwater_exo_cell",
        name = ccb.content.text("exoplanet cleanwater power cell"),
        symbol = "=",
    }
    -- Units: mass in grams (180 g), volume in milliliters (120 ml), price in cents (1500 = $15.00)
    cell:mass_grams(180):volume_ml(120):price_cents(1500)
    ccb.content.add(cell)
end
```

Once the world finishes generating or loading from disk, CCB invokes your `world_ready` callback where live handles and services become active:

```lua
local ccb = require("ccb")

-- Active-world callback: handles, character snapshots, and messages are available only after world_ready
ccb.runtime.handler("cleanwater_boot_check", function(event)
    -- Fetch a fresh handle inside each callback; never cache GameHandle in module globals
    local avatar = ccb.services.handles.avatar()
    if not avatar:is_valid() then
        return
    end
    -- character_snapshot returns a CcbResult envelope: verify res.ok before reading res.value
    local res = ccb.services.character_snapshot(avatar)
    if res.ok and event and event.new_game then
        ccb.services.message("Welcome " .. res.value.name .. ", cleanwater systems online.")
    end
end, 1)

ccb.runtime.on("world_ready", "cleanwater_boot_check")
```

Two habits keep every live callback rock-solid:

- **Resolve fresh handles and check `:is_valid()`**: Never store a `GameHandle` across turns in module upvalues, and never pass a live `GameHandle` into `ccb.state` or `ccb.tasks` payloads (the serializer rejects live handles by design).
- **Unwrap `CcbResult` with `if res.ok then`**: Mutations and handle-bound snapshots fail closed with `{ ok = false, error = { code = "...", message = "..." } }` when an entity dies or unloads; checking `res.ok` avoids indexing `nil` on `res.value`.

## Inspecting Active Mods and Options

Inside live gameplay callbacks, Mods frequently adapt their behavior to companion Mods, world load order, player-configured difficulty options, or local map conditions. Three utility modules cover these runtime environment checks.

### Checking World Mods and Load Order

`ccb.services.mods` inspects the current world's active Mod list, while `ccb.services.gameplay.mods` adds 0-based load-order index queries and automatically normalizes the legacy `"dda"` core alias to `"ccb"`:

```lua
local ccb = require("ccb")

-- Inspect the active world's Mod roster and compare 0-based load positions at runtime
ccb.runtime.handler("cleanwater_inspect_mods", function()
    -- active() returns a detached table with items (ordered ID array), total, and world_active
    local snapshot = ccb.services.mods.active()
    if not snapshot.world_active then
        return
    end
    -- load_order returns a 0-based index in active_mod_order (0 for core "ccb", -1 if inactive)
    local core_idx = ccb.services.gameplay.mods.load_order("ccb")
    local self_idx = ccb.services.gameplay.mods.load_order("my_cleanwater_mod")
    if ccb.services.mods.is_active("my_cleanwater_mod") and self_idx > core_idx then
        ccb.services.message(
            string.format("World runs %d Mods; our 0-based load slot is %d.", snapshot.total, self_idx)
        )
    end
end, 1)
```

Complete method reference across both Mod-query namespaces:

- `ccb.services.mods.is_active(id)`: returns `true` when `id` (1–256 non-control bytes) is active in the current world, or `false` when absent or no world is loaded.
- `ccb.services.mods.active()`: returns a detached snapshot table `{ items = string[], total = integer, world_active = boolean }` listing active Mod IDs in exact load order.
- `ccb.services.gameplay.mods.is_active_in_world(mod_id)`: checks whether the canonical Mod ID (`"dda"` treated as `"ccb"`) appears in the world's `active_mod_order`.
- `ccb.services.gameplay.mods.is_loaded(mod_id)`: returns `true` if `mod_id` either owns an active Lua Platform runtime state or appears in the world's active Mod order.
- `ccb.services.gameplay.mods.load_order(id)`: returns the **0-based integer index** of `id` (`"dda"` normalized to `"ccb"`) in `active_mod_order`, or `-1` when inactive or outside a loaded world. Compare two indices (`order_b > order_a`) to see which Mod loaded later.

### Reading Engine and Gameplay Options

Whether you are reading vanilla world settings like `"SEASON_LENGTH"` and `"MONSTER_SPEED"` or custom external options defined by a Mod, CCB exposes both the fast string reader `ccb.services.options` and the reflective `ccb.services.gameplay.options` API:

```lua
local ccb = require("ccb")

-- Read known built-in options directly and probe optional settings safely without throwing
ccb.runtime.handler("cleanwater_check_options", function()
    local gopts = ccb.services.gameplay.options
    -- options.get reads the serialized string of a guaranteed-registered 1..128-byte option
    local raw_season = ccb.services.options.get("SEASON_LENGTH")
    -- gameplay.options.get returns a full metadata snapshot, or nil if the option is unknown
    local snap = gopts.get("MONSTER_SPEED")
    if snap then
        -- get_number converts numeric and boolean (1/0) options directly to a Lua number
        local speed_pct = gopts.get_number("MONSTER_SPEED")
        ccb.services.message(
            string.format("Season length: %s days | %s: %d%%", raw_season, snap.name, speed_pct)
        )
    end
end, 1)
```

Choosing between `ccb.services.options` and `ccb.services.gameplay.options`:

- `ccb.services.options.get(name)`: lightweight serialized string lookup for a **known** option (`1..128` non-NUL bytes). Throws an invalid-argument error if `name` is not registered.
- `ccb.services.gameplay.options.has(id)`: returns `true` if `id` (`1..256` non-control bytes) exists in the option manager, `false` otherwise.
- `ccb.services.gameplay.options.value(id)`: safely returns the serialized option string, or `nil` when `id` is unknown (without triggering native unknown-option warnings).
- `ccb.services.gameplay.options.get(id)`: returns a detached `CcbGameplayOptionSnapshot` table (or `nil` if unknown) with 10 fields:
    - `id` (option key) and `type` (native type such as `"int"`, `"float"`, `"bool"`, `"string_select"`, or `"string_input"`).
    - `value` (raw serialized value), `display_value` (localized player-facing text), and `default_value` (native default description).
    - `name` (localized menu label), `description` (localized tooltip), and `page` (options page ID).
    - `hidden` (`boolean`) and `prerequisite_satisfied` (`boolean`).
- `ccb.services.gameplay.options.get_number(id)` and `get_string(id)`: pass straight through to the native numeric (`float`, including `int` and `bool` `1`/`0`) or string option slot, emitting native diagnostics and returning defaults if `id` is unknown or incompatible.

### Gameplay Environment and String Helpers

`ccb.services.gameplay` also groups fast reality-bubble map queries/edits under `.environment` and dense string-array equality checks under `.strings`. Every spatial call in `.environment` expects an **absolute map-square coordinate** (`TripointCoord` in the `abs_ms` frame):

```lua
local ccb = require("ccb")

-- Check night/outdoor conditions at the avatar's abs_ms tile and test a tag list for duplicates
ccb.runtime.handler("cleanwater_check_env", function()
    local env = ccb.services.gameplay.environment
    local avatar = ccb.services.handles.avatar()
    -- creatures.snapshot yields the avatar's position as an abs_ms TripointCoord
    local snap = ccb.services.creatures.snapshot(avatar)
    if not snap.ok then
        return
    end
    local pos = snap.value.position
    -- any_equal checks a dense 2..1024-string array for duplicate entries
    local has_dup = ccb.services.gameplay.strings.any_equal({ "rain", "fog", "rain" })
    if env.is_night() and env.is_outside(pos) and has_dup then
        ccb.services.message("Night outdoor patrol on terrain: " .. env.terrain_id(pos))
    end
end, 1)
```

Summary of `ccb.services.gameplay.strings` and `ccb.services.gameplay.environment`:

| Function | Arguments and defaults | Behavior and return value |
| --- | --- | --- |
| `gameplay.strings.any_equal(values)` | `values`: dense array of `2..1024` strings | Returns `true` if at least two entries are identical |
| `gameplay.strings.all_equal(values)` | `values`: dense array of `1..1024` strings | Returns `true` if every entry matches the first (`true` for 1-element arrays) |
| `gameplay.environment.dimension()` | No arguments | Returns active dimension prefix ID (`""` in the primary default world) |
| `gameplay.environment.is_night()` | No arguments | Returns `true` at or below civil dawn; negate with `not` for daytime checks |
| `gameplay.environment.is_outside(pos)` | `pos`: `abs_ms` coordinate | Returns `true` when unroofed (out-of-bounds positions also return `true`, matching `map::is_outside`) |
| `gameplay.environment.is_indoor_tile(pos)` | `pos`: `abs_ms` coordinate | Returns `true` when inside active map bounds and under cover (out-of-bounds returns `false`) |
| `gameplay.environment.is_passable(pos)` | `pos`: `abs_ms` coordinate | Returns `true` when neither terrain nor furniture blocks movement |
| `gameplay.environment.is_divable(pos)` | `pos`: `abs_ms` coordinate | Returns `true` on swimmable deep-water tiles |
| `gameplay.environment.terrain_id(pos)` / `furniture_id(pos)` | `pos`: `abs_ms` coordinate | Returns terrain or furniture string ID (`"t_null"` out of bounds; `"f_null"` when empty or out of bounds) |
| `gameplay.environment.terrain_has_flag(pos, flag)` / `furniture_has_flag(pos, flag)` | `pos`: `abs_ms`, `flag`: flag ID | Tests terrain or furniture flags such as `"TRANSPARENT"` or `"SEALED"` |
| `gameplay.environment.field_exists(pos, field_id, alive_only?)` | `alive_only` defaults to `true` | Checks for a field like `"fd_fire"`; pass `false` to include decaying entries awaiting cleanup |
| `gameplay.environment.line_of_sight(from, to, range, with_fields?)` | `with_fields` defaults to `true` | Tests `map::sees` visibility within `range` tiles (negative `range` disables distance limit; `false` ignores smoke/fields) |
| `gameplay.environment.safe_mode_dangerous(direction)` | `"N"`/`"NE"`/`"E"`/`"SE"`/`"S"`/`"SW"`/`"W"`/`"NW"` | Returns `true` if the avatar's safe-mode tracker flags that compass direction as dangerous |
| `gameplay.environment.set_terrain(pos, id, radius?, square?, avoid_creatures?)` | `radius=1` (pass `0` for 1 tile), booleans `false` | Mutates loaded single-Z terrain in a circle or square; returns count of changed squares |
| `gameplay.environment.set_furniture(pos, id, radius?, square?, avoid_creatures?)` | Pass `"f_null"` to clear furniture | Places or clears furniture across loaded single-Z tiles; returns count of accepted `furn_set` squares |
| `gameplay.environment.set_trap_area(pos, trap_id, radius?, square?)` | Pass `"tr_null"` to clear traps | Places or clears traps across in-bounds loaded tiles; returns attempted `trap_set` count |
| `gameplay.environment.add_field_area(pos, field_id, options?)` | `radius=1`, `intensity=1`, `age=1 turn`, `square=false` | Places fields on one Z-level (also supports `outdoor_only`, `indoor_only`, `hit_player`); returns placed count |
| `gameplay.environment.marlossify(pos)` / `clear_saved_dimension(dim)` | Requires writable active callback | Applies native Marloss spread (advances shared RNG), or deletes an inactive dimension's saved folder |

## Types, Enums, and Content Registry

Passing raw untyped strings into gameplay logic risks hiding typos until a rare branch executes. CCB provides `ccb.services.types`, `ccb.services.enums`, and the read-only catalog inspector `ccb.services.registry` so scripts can validate IDs, reflect over enums, and search loaded definitions safely.

### Typed Game IDs and Explicit Null

Many live services (spawning items, adding effects, granting mutations) take a typed `GameId` constructed with `ccb.services.types.id(kind, value)`. Calling `:is_valid()` verifies immediately whether that ID exists in the active world's registries:

```lua
local ccb = require("ccb")

-- Construct a typed item GameId, verify it exists, and use types.null for explicit empty keys
ccb.runtime.handler("cleanwater_validate_ids", function()
    local types = ccb.services.types
    -- Constructing a GameId never throws on unknown names; :is_valid() checks the loaded registry
    local filter_id = types.id("item", "water_clean")
    if filter_id:is_valid() and not filter_id:is_null() then
        ccb.services.message("Verified definition: " .. filter_id.kind .. ":" .. filter_id.value)
    end

    -- types.null (NullValue) keeps a table/state key present, unlike nil which deletes the key
    local ctx = { target_note = types.null }
    if ctx.target_note == types.null then
        ccb.services.diagnostic("target_note key is present and explicitly empty")
    end
end, 1)
```

Key details on `ccb.services.types`, `GameId`, and `NullValue`:

- `ccb.services.types.id(kind, value)`: constructs a `GameId` for kinds such as `"item"`, `"monster"`, `"effect"`, `"mutation"`, `"bionic"`, `"skill"`, `"spell"`, `"recipe"`, `"body_part"`, or `"damage_type"`.
- `ccb.services.types.id_kinds()`: returns a sorted `1..N` array of every supported `GameId` kind name.
- `GameId` properties and methods: read-only `.kind` and `.value` strings, equality operator `==`, `:is_valid()` (`true` when registered in the current content database), and `:is_null()` (`true` for the native null sentinel ID).
- `ccb.services.types.null` (`NullValue`): assigning `nil` in Lua deletes a table key, whereas `ccb.services.types.null` preserves an explicit empty value across dialogue contexts, `ccb.services.variables`, task payloads, and `ccb.state` saves. Because every userdata value is truthy in Lua conditionals, **always compare explicitly with `val == ccb.services.types.null`** rather than `if not val`. `tostring(types.null)` evaluates to `""`.

### Inspecting and Building Native Enums

When an API expects a `GameEnum` — or when you want to check whether a legacy C++ enum has migrated to a data-driven `GameId` — query `ccb.services.enums`:

```lua
local ccb = require("ccb")

-- Inspect enum migration metadata and construct a validated GameEnum value
ccb.runtime.handler("cleanwater_inspect_enums", function()
    local enums = ccb.services.enums
    -- describe reports whether a kind is 'native', migrated to 'dynamic_id', or 'not_applicable'
    local dmg_meta = enums.describe("DamageType")
    if dmg_meta.status == "dynamic_id" then
        ccb.services.diagnostic("DamageType migrated; use " .. dmg_meta.replacement .. " instead")
    end
    -- Check membership with has() before constructing a GameEnum via value()
    if enums.has("MsgType", "good") then
        local good_enum = enums.value("MsgType", "good")
        ccb.services.message(
            string.format("Enum %s.%s has ordinal %d", good_enum.kind, good_enum.name, good_enum.ordinal)
        )
    end
end, 1)
```

All 5 methods on `ccb.services.enums`:

- `enums.kinds()`: returns a `1..N` array of all tracked enum kind names (including `'native'`, `'dynamic_id'`, and retired `'not_applicable'` kinds).
- `enums.describe(kind)`: returns `{ kind, status, available, replacement, reason, count }`. When `status == "dynamic_id"`, `replacement` names the exact `GameId<...>` kind to use instead.
- `enums.has(kind, name)`: returns `true` when `kind` is available and contains `name` (`'not_applicable'` kinds safely return `false`; completely unknown `kind` names throw an argument error).
- `enums.value(kind, name)`: returns a `GameEnum` userdata with read-only `.kind`, `.name`, and 0-based `.ordinal`, supporting `==` comparisons.
- `enums.values(kind, offset?, limit?)`: returns a paged `1..N` array of `GameEnum` objects for an available enum kind; `offset` defaults to `0` (`0..1000000`) and `limit` defaults to `128` (`0..512`).

### Querying the Definition Registry

To build an in-game codex, search for skill books matching a keyword, or read static monster stats and default factions without spawning entities, query `ccb.services.registry` (raw string keys) or `ccb.services.registry.definitions` (typed `GameId` keys):

```lua
local ccb = require("ccb")

-- Search the item registry for up to 10 entries matching "water" with full detail snapshots
ccb.runtime.handler("cleanwater_search_registry", function()
    local reg = ccb.services.registry
    -- revision() increments monotonically whenever a language change refreshes localized names
    local rev = reg.revision()
    local page = reg.list("item", {
        query = "water",
        limit = 10,
        -- details = true expands full item/monster fields (and book_skill on skill-teaching books)
        details = true,
        order = "id",
    })
    ccb.services.message(
        string.format("Registry rev #%d: %d matching items (%d returned)", rev, page.total, page.returned)
    )
end, 1)
```

Capabilities of `ccb.services.registry` and `registry.definitions`:

- **10 enumerable catalog kinds** (`registry.kinds()`): `'bionic'`, `'body_part'`, `'furniture'`, `'item'`, `'json_flag'`, `'monster'`, `'mutation'`, `'recipe'`, `'skill'`, and `'terrain'`.
- `registry.get(kind, id)`: fetches a detached `CcbRegistryRawSnapshot` for `id` (`1..256` bytes) in one of the 10 kinds (including `kind`, `id`, localized `name`, and domain fields such as `weight_grams`, `volume_ml`, `flags`, `book_skill` on items or `hp`, `speed`, `difficulty`, `default_faction` on monsters), or `nil` if absent.
- `registry.list(kind, options?)`: paginated search over the 10 catalog kinds accepting `CcbRegistryQuery`:
    - `offset` (default `0`, `0..1000000`) and `limit` (default `64`, `0..256`).
    - `query` (optional case-insensitive substring up to `128` bytes matched against both `id` and localized `name`).
    - `details` (default `false` for lightweight `{ kind, id, name }` entries; `true` for full snapshots).
    - `order` (default `"id"` for lexical ID sort; `"native"` preserves underlying registry order).
    - Returns `{ kind, revision, offset, limit, total, returned, has_more, entries }`.
- `registry.monster_default_faction(id)`: reads a monster definition's default faction string directly from the native monster factory.
- `registry.revision()` / `registry.definitions.revision()`: returns the monotonic catalog revision integer. If your Mod caches localized names in Lua tables, invalidate your cache whenever `revision()` changes so mid-session UI language switches take effect cleanly.
- **Typed `registry.definitions` subtable**: accepts any `GameId` kind from `types.id_kinds()`, offering `kinds()`, `describe(kind)` (reporting `enumerable` and `detail_level`), `exists(game_id)`, `get(game_id)` (`detail_level = "snapshot"` for the 10 catalog kinds, `"identity"` for non-catalog kinds, or `nil` if invalid), and `list(kind, options?)` for the 10 enumerable kinds.

## Engine Constants and Safety State

The final two inspection services — `ccb.services.constants` and `ccb.services.safety` — expose core thermal/lighting thresholds and directional safe-mode threat counts without magic numbers.

### Body Temperature and Lighting Constants

Call `ccb.services.constants.snapshot()` inside any readable live-world callback to fetch baseline physiological and ambient-light thresholds:

```lua
local ccb = require("ccb")

-- Compare current weather against native body-temperature thresholds in degrees Celsius
ccb.runtime.handler("cleanwater_check_constants", function()
    local consts = ccb.services.constants.snapshot()
    -- body_temperature fields are pre-converted to Celsius floats by the engine
    local temp = consts.body_temperature
    local weather = ccb.services.weather_snapshot()
    if weather.temperature_c < temp.cold_c then
        ccb.services.message(
            string.format("Ambient %.1f C is below cold threshold %.1f C (lit threshold: %.1f)",
                weather.temperature_c, temp.cold_c, consts.lighting.ambient_lit)
        )
    end
end, 1)
```

Fields returned by `constants.snapshot()`:

- `body_temperature`: detached table of Celsius floats `cold_c` (`BODYTEMP_COLD`), `normal_c` (`BODYTEMP_NORM`), and `hot_c` (`BODYTEMP_HOT`).
- `lighting`: detached table containing `ambient_lit` (`LIGHT_AMBIENT_LIT`), ready to compare directly against tile light levels.

### Safe Mode and Directional Threat Snapshot

For tactical HUD widgets, proximity alarms, or automated interruption prompts, `ccb.services.safety.snapshot()` captures the player avatar's safe-mode state plus visible hostile counts across all 8 compass octants and local close quarters (requires an active game with a live primary avatar):

```lua
local ccb = require("ccb")

-- Inspect the avatar's 9-sector threat summary and warn about dangerous sectors
ccb.runtime.handler("cleanwater_tactical_alert", function()
    local safety = ccb.services.safety.snapshot()
    -- Exit quietly when no dangerous creatures are nearby and no new threats entered sight
    if not safety.dangerous_in_proximity and not safety.newly_seen then
        return
    end
    -- directions always holds 9 entries: 8 compass directions followed by "local"
    for _, dir in ipairs(safety.directions) do
        if dir.dangerous and dir.monsters > 0 then
            ccb.services.message(
                string.format("Alert [safe mode: %s]: %d dangerous monster(s) to the %s!",
                    safety.mode, dir.monsters, dir.id)
            )
        end
    end
end, 1)
```

Fields returned by `safety.snapshot()`:

- `mode` (`string`): current safe-mode state — `"off"`, `"on"`, or `"triggered"` (movement halted by a spotted threat).
- `triggered` (`boolean`): `true` when safe mode has tripped (`mode == "triggered"`).
- `dangerous_in_proximity` (`boolean`): `true` when at least one dangerous hostile creature is within proximity range.
- `newly_seen` (`boolean`): `true` when a threat newly entered the avatar's sight.
- `directions` (dense 9-element array): ordered `"north"`, `"northeast"`, `"east"`, `"southeast"`, `"south"`, `"southwest"`, `"west"`, `"northwest"`, and `"local"`. Each entry contains:
    - `id` (`string` sector name).
    - `monsters` (total visible monsters in that sector) and `monster_groups` (distinct visible monster type groups).
    - `npcs` (visible NPC count in that sector).
    - `dangerous` (`boolean`, whether that sector currently flags safe-mode danger).

## Related Tutorials and API Reference

With project structure, atomic load transactions, and runtime inspection services under your belt, continue to the next topics:

- **Inheriting, patching vanilla data, and localization**: read [Editing Vanilla & Localization](editing-vanilla-and-i18n.md) for `copy_from`, `edit_*`, `upsert_*`, `replace`, `retire_recipe`, and the end-to-end gettext PO/MO workflow.
- **Authoring bulk items and crafting systems**: read [Items, Tools & Data Files](content-data-lua.md) and [Recipes, Disassembly & Construction](recipes-and-construction.md).
- **Live character services and debugging tools**: read [Characters, Skills & Activities](scripting-and-services.md) and [Debugging, Console & Testing](debugging-and-testing.md).
- **API Dictionary Volumes**:
    - [Entrypoint & Core Types](../api/lua/v1/reference/entrypoint-and-core.md) (`ModDefinition`, `GameId`, `GameEnum`, `GameHandle`, `NullValue`)
    - [Content Builders](../api/lua/v1/reference/content.md) (`ccb.content` builders, `.data.lua` definers, and transaction registrars)
    - [Runtime & Events](../api/lua/v1/reference/runtime-and-events.md) (`ccb.runtime` handlers, lifecycle events, and hooks)
    - [Time, Presentation & Utilities](../api/lua/v1/reference/services-utility.md) (function-by-function cards for all 8 utility modules covered here)
    - [Service Contracts & Pitfalls](../api/lua/v1/reference/services-contracts.md) (`CcbResult` error codes and read/write phase rules)

