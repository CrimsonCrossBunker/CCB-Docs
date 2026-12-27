---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: api.lua.platform-v1.overview
title: Script Quickstart
language: en
status: active
doc_type: tutorial
audiences:
- mod-author
- api-user
- new-contributor
owners:
- CCB Lua API maintainers
reviewers:
- Documentation reviewers
- Lua API reviewers
review_interval_days: 60
last_human_reviewer: LYHGLYTX
source_paths:
- data/lua/LUA_FIRST_PLATFORM.md
- data/lua/templates/minimal/main.lua
- data/lua/templates/complete/main.lua
- data/mods/Lua_First_Example/mod.lua
- data/mods/Lua_First_Example/main.lua
- tools/create_lua_mod.py
- tools/lua_api/mod_sdk.py
source_symbols:
- ModDefinition
- ccb.runtime.handler
- ccb.runtime.on
source_queries:
- require("ccb")
- world_ready
source_fingerprint: 8e682db0bd53619b60b8973691ed10b74281de42277b5cf57ed684292146bb75
authority: api-contract
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 9c78228ee3c0c9799eab0eb9eff38c0992ff41da3c7688d5b2a5d0a300887dd8
prerequisites: []
depends_on: []
redirect_from: []
supersedes:
- api.lua.v1.overview
license: CC-BY-SA-3.0
attribution: CCB contributors; see source paths and Git history.
example_validation_ids:
- lua-mod-load
api_version: '1'
deprecated: false
deprecation_replacement: null
risk_group: lua-api
risk_level: high
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/api/lua/v1/overview/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/overview/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/api/lua/v1/overview/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/overview/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: data/lua/LUA_FIRST_PLATFORM.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/LUA_FIRST_PLATFORM.md
- path: data/lua/templates/minimal/main.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/templates/minimal/main.lua
- path: data/lua/templates/complete/main.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/templates/complete/main.lua
- path: data/mods/Lua_First_Example/mod.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/mods/Lua_First_Example/mod.lua
- path: data/mods/Lua_First_Example/main.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/mods/Lua_First_Example/main.lua
- path: tools/create_lua_mod.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tools/create_lua_mod.py
- path: tools/lua_api/mod_sdk.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tools/lua_api/mod_sdk.py
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28api.lua.platform-v1.overview%29%3A+&body=Document+ID%3A+api.lua.platform-v1.overview%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Script Quickstart and Overview

*Cataclysm: Cleanwater Bomb* (CCB) uses **Lua Platform v1** as its sole supported scripting and content-extension contract. Every Mod accesses engine capabilities through `local ccb = require("ccb")`—no `modinfo.json` or `manifest.json` file is required, and legacy Lua v5, the global `game.*` table, and EOC (`effect_on_condition`) trees have been retired.

This page explains the **Platform v1 API surface from the top down**: Mod folder layout and module resolution, every field and default in `mod.lua`, all 10 top-level entries on `require("ccb")`, and a complete end-to-end walkthrough that builds a working consumable, an active tool, per-character save cooldowns, and a persistent delayed timer.

> Want a beginner-friendly guided tutorial first? Start with the [Modding Quickstart](../../../mods/quickstart.md) · Copy ready-made snippets from the [Quick Cheatsheet](cheatsheet.md) · Look up full signatures in the [Mod API Home](index.md) and [Game Events and Hooks Dictionary](hooks-reference.md).

---

## Mod Folder Layout

CCB discovers Mods directly from folders inside `mods/` without enforcing any nested `lua/` directory structure.

### Minimal and Layered Trees

The smallest working Mod is a folder with a single `main.lua` at its root; a pure data Mod that declares ordered static files or `world_options` in `mod.lua` can even omit `main.lua`. As a project grows, splitting static definitions under `content/` and live gameplay callbacks under `runtime/` keeps responsibilities clean:

```text
my_first_mod/
├── mod.lua                  # Optional: name, dependencies, world options, ordered data toggle
├── main.lua                 # Main entrypoint: handlers, builders, hooks, dynamic dialogue
├── content/                 # Recommended: ordered *.data.lua static definitions
│   └── items.data.lua
├── runtime/                 # Recommended: world-ready callbacks, state, and timers
│   └── beacon.lua
├── .luarc.json              # Optional: VS Code / LuaLS autocomplete settings (ignored at runtime)
└── .ccb-sdk/                # Optional: local API declaration snapshot (ignored at runtime)
```

### Module Search Rules

Every enabled Mod gets its own isolated Lua 5.4 state and `package.loaded` table. Calling `require(name)` resolves modules in the following order:

- **`require("ccb")`**: Reserved Platform root, always returning the Platform v1 table bound to the calling Mod's identity.
- **`require("ccb_hooks")` and `require("std.*")`**: Built-in pure-Lua Platform libraries, including the cross-Mod hook SDK plus `std.table`, `std.math`, `std.variables`, and `std.task_migrations`.
- **Mod-local modules**: Dotted names such as `require("runtime.beacon")` check `<mod_root>/runtime/beacon.lua` and `<mod_root>/runtime/beacon/init.lua` first, so two Mods can both have a `runtime.beacon` module without colliding.
- **Standard Lua 5.4 and native libraries**: Unmatched names fall back to standard `package.path` and `package.cpath` searchers (including `<mod_root>/?.so` on Linux/macOS or `?.dll` on Windows; authors own host OS and Lua ABI compatibility).

---

## Mod Metadata Options

Create an optional `mod.lua` at the Mod root whenever you want a localized display name, explicit dependency ordering, `*.data.lua` automatic scanning, or world option overrides.

`mod.lua` executes in a lightweight discovery state and must return **exactly one** `ccb.ModDefinition` value:

```lua
-- mod.lua
local ccb = require("ccb")

return ccb.ModDefinition {
    id = "my_first_mod",
    name = ccb.content.text("Recovery Beacon Example"),
    description = ccb.content.text("Demonstrates static cells, active tools, state, and timers."),
    version = "0.1.0",
    dependencies = { "ccb" },
    ordered_data_files = true,
}
```

> **Single-return rule when forwarding modules**: In Lua 5.4, the first `require("...")` call returns two values (the module and its loader path). If `mod.lua` forwards a `ModDefinition` from another file, wrap it in parentheses—`return (require("my_meta"))`—so the loader receives exactly one return value.

### Identity and Entry Paths

`ccb.ModDefinition` validates an options table ([`ModDefinitionOptions`](reference/entrypoint-and-core.md#moddefinitionoptions)) with the following identity and path fields:

| Field | Type | Default | Meaning and Validation Rules |
| --- | --- | --- | --- |
| `id` | `string` | Folder name | Stable 1–256 byte Mod ID; must not contain `#` or NUL (`\0`). |
| `name` | `string \| LocalizedText` | Resolved `id` | Display title (1–512 bytes); supports singular `ccb.content.text(...)` deferred translation. |
| `version` | `string` | `""` | Author-defined version string (1–128 bytes when supplied). |
| `description` | `string \| LocalizedText` | `""` | Mod-manager description up to 4,096 bytes; singular text only (`plural_text` is rejected). |
| `entry` | `string` | `"main.lua"` | Root-relative entry script path (`<= 4096` bytes, confined within Mod root); optional when the Mod declares static data files or `world_options`. |
| `data_path` | `string` | `""` | Subdirectory (relative to Mod root) scanned for JSON and `*.data.lua` files; `entry` and `require` still resolve from the Mod root. |
| `ordered_data_files` | `boolean` | `false` | When `true`, runs `*.data.lua` static files under `data_path` and active companion folders in native Mod data order. |
| `load_with_data` | `boolean` | `false` | When `true`, runs the static `entry` at the Mod's native data-load position during world loading. |

### Dependencies and World Options

The remaining 11 fields govern load order, Mod-list presentation, loading screens, and external world option overrides:

| Field | Type | Default | Meaning and Validation Rules |
| --- | --- | --- | --- |
| `dependencies` | `string[]` | `{}` | Dense 1-based array of up to 256 unique Mod IDs loaded before this Mod. |
| `conflicts` | `string[]` | Unset | Dense 1-based array of up to 256 incompatible Mod IDs that cannot be enabled together. |
| `authors` | `string[]` | `{}` | Dense 1-based array of up to 256 unique author names. |
| `maintainers` | `string[]` | Unset | Dense 1-based array of up to 256 maintainer names. |
| `category` | `string` | `""` | Existing Mod-list category ID. |
| `core` | `boolean` | `false` | Marks a core Mod (a world selects one core package). |
| `obsolete` | `boolean` | `false` | Hides the Mod from new world creation while keeping existing saves loadable. |
| `loading_images` | `string[]` | Unset | Dense array of loading-screen image paths relative to the Mod tree. |
| `disable_other_loading_screens` | `boolean` | `false` | When `true`, displays only this Mod's `loading_images` in place of earlier loading screens. |
| `world_options` | `table<string, boolean\|number\|string>` | `{}` | World or external option overrides applied right after this Mod's data loads (32-bit `int`, finite `float`, `boolean`, or `string`). |
| `interaction_world_options` | `table<string, table<...>>` | `{}` | Option tables keyed by active companion Mod ID, applied right after each companion's interaction data loads. |

---

## Ten Top-Level Entries

Calling `local ccb = require("ccb")` returns [`CcbPlatformV1`](reference/entrypoint-and-core.md#ccbplatformv1), which exposes **10 top-level entries**. Grouping them by lifecycle phase makes it obvious what can run during startup versus inside a live world:

| Entry | Valid Phase | What It Does in Plain Language | Reference Volume |
| --- | --- | --- | --- |
| `ccb.platform_version` | Always readable | Integer API contract version, fixed at `1`; check it with `assert` at the top of `main.lua`. | [Entrypoint and Core Types](reference/entrypoint-and-core.md#ccbplatformv1) |
| `ccb.ModDefinition` | `mod.lua` discovery | Validates and constructs the metadata object returned by `mod.lua`. | [Entrypoint and Core Types](reference/entrypoint-and-core.md#moddefinition) |
| `ccb.content` | `.data.lua` and `main.lua` loading | Defines items, recipes, monsters, spells, mutations, terrain, and static dialogue via `define_*` helpers and transactional builders. | [Content Definitions and Builders](reference/content.md) |
| `ccb.runtime` | Registered in `main.lua`, fired at runtime | Registers named versioned handlers (`handler`), lifecycle listeners (`on`), 62 synchronous engine hooks (`hook`), character recurring policies, and task migrations. | [Runtime and Event Payloads](reference/runtime-and-events.md) |
| `ccb.dialogue` | Registered in `main.lua` | Builds dynamic Lua-driven NPC topics (`register_topic`) or appends replies onto existing native topics (`extend_topic`). | [NPC Dialogue System](reference/dialogue.md) |
| `ccb.services` | After `world_ready` | Live world operations across 22 top-level shortcuts and 68 domain submodules (characters, combat, items, map, vehicles, NPCs, time, and more). | [Services Overview](reference/services.md) |
| `ccb.state` | After `world_ready` | Save-backed key-value storage split into `ccb.state.world` (per-Mod world store) and `ccb.state.character` (per-character store). | [State, Tasks, and Presentation](reference/state-tasks-presentation.md#ccbplatformstate) |
| `ccb.tasks` | After `world_ready` | Turn timers that survive save/load (`after`, `every`, `cancel`, queries, and character/avatar turn queues). | [State, Tasks, and Presentation](reference/state-tasks-presentation.md#ccbplatformtasks) |
| `ccb.presentation` | Live callbacks after `world_ready` | Player prompts and UI: `choose`, `confirm`, `input_text`, `notice*`, Mod-local `play_sound`, and real-time `canvas` windows. | [State, Tasks, and Presentation](reference/state-tasks-presentation.md#ccbplatformpresentation) |
| `ccb._hooks_native` | Internal bridge | Low-level C++ hook backing table used by `ccb_hooks`; always call `require("ccb_hooks")` instead of accessing `_hooks_native` directly. | [Native Hooks SDK](reference/native-hooks.md) |

---

## End-to-End Walkthrough

Let's combine four small files into a complete gameplay loop: a static **purifier capacitor** (`my_filter_cell`), a craftable **portable recovery beacon** (`my_recovery_beacon`), a 60-turn per-character cooldown saved in `ccb.state.character`, and a 10-turn delayed stamina pulse scheduled via `ccb.tasks.after`.

### Declare Mod Metadata

Place `mod.lua` at the Mod root and enable `ordered_data_files = true` so `*.data.lua` files are loaded automatically:

```lua
-- my_first_mod/mod.lua
local ccb = require("ccb")

return ccb.ModDefinition {
    id = "my_first_mod",
    name = ccb.content.text("Portable Recovery Beacon"),
    version = "0.1.0",
    dependencies = { "ccb" },
    ordered_data_files = true,
}
```

### Define Static Consumables

Register the passive capacitor item in `content/items.data.lua` with `ccb.content.define_item`. Because this file stays purely declarative, CCB caches its FlatBuffer output and replays it directly on subsequent startups:

```lua
-- my_first_mod/content/items.data.lua
local ccb = require("ccb")

ccb.content.define_item {
    id = "my_filter_cell",
    category = "spare_parts",
    name = ccb.content.plural_text("purifier capacitor", "purifier capacitors"),
    description = ccb.content.text("A single-use capacitor cell that powers a recovery beacon."),
    symbol = "=",
    color = "light_cyan",
    mass = "80 g",
    volume = "50 ml",
}
```

- `define_item` accepts human-readable unit strings such as `"80 g"` and `"50 ml"`, while `plural_text` registers distinct singular and plural forms for translation catalogs.

### Write Cooldown and Timers

Create `runtime/beacon.lua` for live gameplay logic. Notice that **`ccb.services` and `ccb.state` are never called at file top level**—they run inside callbacks after `world_ready`:

```lua
-- my_first_mod/runtime/beacon.lua
local ccb = require("ccb")
local M = {}

function M.on_world_ready(payload)
    if payload and payload.new_game then
        ccb.services.message("Portable recovery beacon recipe unlocked!")
    end
end

function M.on_pulse_tick(task)
    if task.actor and task.actor:is_valid() then
        ccb.services.needs.modify(task.actor, { stamina = 80 })
        ccb.services.message("The beacon pulse restores a burst of stamina!")
    end
end
```

Append the item-activation handler `M.on_use_beacon` and return `M`:

```lua
-- continued in my_first_mod/runtime/beacon.lua
function M.on_use_beacon(context)
    local now = ccb.services.turn()
    if ccb.state.character.get("beacon_ready_turn", 0) > now then
        context:message("The recovery beacon is still cooling down.")
        return 0
    end
    local cell = ccb.services.types.id("item", "my_filter_cell")
    if not ccb.services.inventory.consume(context.character, cell, 1).ok then
        context:message("You need 1 purifier capacitor to trigger the beacon.")
        return 0
    end
    ccb.state.character.set("beacon_ready_turn", now + 60)
    ccb.tasks.after(10, "my_beacon_pulse", { bonus = 80 }, 1, "character", context.character)
    context:message("Capacitor consumed! Stamina pulse arriving in 10 turns.")
    return 0
end

return M
```

- **`context.character` and return value**: Item `:on_use` callbacks receive the acting `Character` handle on `context.character` plus `context:message(...)`; returning `0` tells the engine not to drain charges from the beacon tool itself.
- **Save and Co-op safety**: Storing `beacon_ready_turn` in `ccb.state.character` keeps each player's cooldown separate in Co-op, and passing `context.character` as the `actor` argument to `ccb.tasks.after` persists the character's permanent ID so saving and reloading mid-countdown still delivers the pulse on time.

### Wire Main Entrypoint

Finish with `main.lua` at the Mod root to register the named handlers, subscribe to `world_ready`, and stage the active beacon item and its crafting recipe:

```lua
-- my_first_mod/main.lua
local ccb = require("ccb")
assert(ccb.platform_version == 1, "Requires CCB Lua Platform v1")
local beacon = require("runtime.beacon")

ccb.runtime.handler("my_beacon_ready", beacon.on_world_ready, 1)
ccb.runtime.handler("my_use_beacon", beacon.on_use_beacon, 1)
ccb.runtime.handler("my_beacon_pulse", beacon.on_pulse_tick, 1)
ccb.runtime.on("world_ready", "my_beacon_ready")

local tool = ccb.content.Item {
    id = "my_recovery_beacon",
    name = ccb.content.text("portable recovery beacon"),
    description = ccb.content.text("Consumes a purifier capacitor to emit a stamina pulse."),
    symbol = "*",
}
tool:mass_grams(220)
tool:volume_ml(150)
tool:material("steel", 1)
tool:on_use("my_use_beacon", "Trigger recovery pulse")
ccb.content.add(tool)
```

Add the crafting recipe at the bottom of `main.lua`:

```lua
-- continued in my_first_mod/main.lua
local recipe = ccb.content.Recipe {
    id = "my_recovery_beacon",
    result = "my_recovery_beacon",
    category = "CC_OTHER",
    subcategory = "CSC_OTHER_OTHER",
    skill = "fabrication",
    difficulty = 1,
    duration_moves = 600,
    autolearn = true,
}
recipe:component_any { { id = "scrap", count = 2 }, { id = "steel_chunk", count = 1 } }
ccb.content.add(recipe)
```

- **Transactional cross-checks**: CCB validates handler references (such as `:on_use("my_use_beacon", ...)`) and item IDs (such as `result = "my_recovery_beacon"`) after `main.lua` finishes; any typo rolls back the Mod's staged content atomically with a clear error message.

---

## Tooling and Verification

### Scaffold and Autocomplete

Use `tools/create_lua_mod.py` to generate a ready-to-edit Mod directory with VS Code / LuaLS autocomplete files (`.luarc.json` and `.ccb-sdk/ccb.lua`) pre-configured (`--template` defaults to `minimal`, or pass `complete` for a multi-folder layout):

```sh
python3 tools/create_lua_mod.py /path/to/my_first_mod --template complete

# Add autocomplete metadata to an existing Mod and run LuaLS static diagnostics:
python3 tools/lua_api/mod_sdk.py init /path/to/my_first_mod \
  --declarations /path/to/ccb/data/lua/types/ccb_platform_v1.d.lua
python3 tools/lua_api/mod_sdk.py check /path/to/my_first_mod
```

### Headless Load and Simulation

Copy `my_first_mod` into `mods/` inside an isolated test user directory and run `--check-mods` to verify ordered data loading and candidate finalization:

```sh
mkdir -p /tmp/ccb-mod-check/config /tmp/ccb-mod-check/mods
# Copy my_first_mod into /tmp/ccb-mod-check/mods/
# validation: lua-mod-load
./cataclysm-tiles --userdir /tmp/ccb-mod-check/ --check-mods my_first_mod
```

Exit code `0` confirms your Mod was discovered and every definition validated cleanly. On headless machines or CI runners, use `ccb_headless` to verify registries and run deterministic turn simulations, or inspect saved state JSON offline:

```sh
./ccb_headless --verify-only --datadir data --user-dir /tmp/ccb-mod-check/
./ccb_headless --seed 424242 --turns 20 --datadir data --user-dir /tmp/ccb-mod-check/

# Inspect saved world or character state offline without launching the game:
python3 tools/lua_api/inspect_state.py /path/to/save/lua_platform_world.json
```

---

## Stability and Next Steps

Platform v1 carries an explicit stability promise: check `ccb.platform_version == 1` in `main.lua`; public v1 APIs freeze when an RC release ships; existing symbols are never removed or break-renamed within a Stable cycle; and incompatible contract changes require a major bump to `platform_version == 2`.

- **Core Architecture Guides**
  - [Load Order and Saves](lifecycle-and-architecture.md): full startup timeline, `GameHandle` four-part expiration checks, exact `ccb.state` quotas, and `ccb.tasks` migrations.
  - [Return Values and Pitfalls](reference/services-contracts.md): when to check `res.ok` versus `page.ok == false` versus direct return values.
- **Practical How-To Guides**
  - [Items, Armor, Pockets, and Recipes](cookbook/items-and-recipes.md) · [Active Items, Buffs, Mutations, Spells, and Timers](cookbook/active-items-buffs-and-tasks.md)
  - [Monsters, Attacks, Item Groups, and Mapgen](cookbook/monsters-and-mapgen.md) · [Dialogue Trees, Factions, Basecamps, and Missions](cookbook/dialogue-and-missions.md)
  - [Event Hooks, Saved State, and Co-op Rules](cookbook/hooks-state-and-coop.md) · [Migrating Legacy CDDA JSON and EOC to Lua](cookbook/cdda-eoc-migration.md)
- **API Reference Volumes**
  - Foundations and registration: [Entrypoint and Core Types](reference/entrypoint-and-core.md) · [Content Definitions and Builders](reference/content.md) · [Runtime and Event Payloads](reference/runtime-and-events.md) · [Native Hooks SDK](reference/native-hooks.md)
  - Dialogue and persistence: [NPC Dialogue System](reference/dialogue.md) · [Static Dialogue and Widgets](reference/declarative-dialogue.md) · [State, Tasks, and Presentation](reference/state-tasks-presentation.md)
  - Six gameplay service volumes: [Services Overview](reference/services.md) ([Characters and Stats](reference/services-characters.md) · [Combat, Monsters, and Spells](reference/services-combat.md) · [Items, Inventory, and Trade](reference/services-items.md) · [World, Map, and Vehicles](reference/services-world.md) · [NPCs, Factions, and Missions](reference/services-npcs.md) · [Time, Prompts, and Utilities](reference/services-utility.md))
  - Global lookup: [A–Z Class and Function Index](reference/class-index.md) · Bundled repository example `data/mods/Lua_First_Example/`
