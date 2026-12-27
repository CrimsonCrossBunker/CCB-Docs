---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: api.lua.platform-v1.overview
title: 'Lua Platform v1: Quickstart'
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
source_fingerprint: 57eda5a687705fc6e6e8e404869e1f9eb88665ee4f09b8ca4dc095f04f40a005
authority: api-contract
verified_commit: 3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
verified_at: '2026-12-07'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 9f06f540b926188e4c8d386bab431e979c469d0fe150db7ad411e1da1a9e512e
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
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
source_urls:
- path: data/lua/LUA_FIRST_PLATFORM.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/data/lua/LUA_FIRST_PLATFORM.md
- path: data/lua/templates/minimal/main.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/data/lua/templates/minimal/main.lua
- path: data/lua/templates/complete/main.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/data/lua/templates/complete/main.lua
- path: data/mods/Lua_First_Example/mod.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/data/mods/Lua_First_Example/mod.lua
- path: data/mods/Lua_First_Example/main.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/data/mods/Lua_First_Example/main.lua
- path: tools/create_lua_mod.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tools/create_lua_mod.py
- path: tools/lua_api/mod_sdk.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tools/lua_api/mod_sdk.py
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28api.lua.platform-v1.overview%29%3A+&body=Document+ID%3A+api.lua.platform-v1.overview%0ALanguage%3A+en%0AVerified+commit%3A+3f9787e8f742d65abf6a85a51a6e99ac7bec5f31%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Lua Platform v1: Zero to Running

CCB supports **Lua Platform v1** (`require("ccb")`) exclusively. Legacy Lua API v5, the global `game.*` table, capability manifests, `modinfo.json`, and EOC (`effect_on_condition`) have been removed—never author new Mods against those retired systems.

> Looking up exact signatures? Jump to the **[Mod API Dictionary](index.md)** · **[Cheatsheet](cheatsheet.md)** · **[Native Hooks & Events Dictionary](hooks-reference.md)**. Learning step by step? Start at the **[Modding Learning Roadmap](../../../mods/index.md)**.

---

## Minimal Mod

Create a folder containing a root `main.lua`:

```lua
local ccb = require("ccb")
assert(ccb.platform_version == 1,
    "Requires CCB Lua Platform v1; got " .. tostring(ccb.platform_version))

ccb.runtime.handler("welcome", function()
    ccb.services.message("My first CCB Lua Platform v1 Mod is running")
end, 1)

ccb.runtime.on("world_ready", "welcome")
```

An optional root `mod.lua` returns `ccb.ModDefinition` to declare explicit metadata, dependencies, or ordered data loading:

```lua
local ccb = require("ccb")

return ccb.ModDefinition {
    id = "my_first_mod",
    name = ccb.content.text("My First Mod"),
    version = "0.1.0",
    dependencies = { "dda" },
}
```

Resulting directory layout:

```text
my_first_mod/
├── main.lua
└── mod.lua        # optional
```

You do not need `modinfo.json`, `manifest.json`, or a `lua/` subdirectory. Subfolders such as `content/` and `runtime/` are purely author-chosen conventions imported with regular `require("content.xxx")`.

---

## Scaffolder & VS Code / LuaLS Autocomplete

Use the repository scaffolder to create a complete Mod directory with `.luarc.json` and `.ccb-sdk/ccb.lua` already wired up:

```sh
python3 tools/create_lua_mod.py /path/to/my_first_mod --template complete
```

To add the SDK snapshot to an existing Mod and run static LuaLS checks:

```sh
python3 tools/lua_api/mod_sdk.py init /path/to/my_first_mod \
  --declarations /path/to/ccb/data/lua/types/ccb_platform_v1.d.lua
python3 tools/lua_api/mod_sdk.py check /path/to/my_first_mod
```

`.luarc.json` and `.ccb-sdk/` are editor metadata only and are not required at runtime.

---

## Install & Verify

Place the folder inside `mods/` in your CCB user directory and verify loading:

```sh
mkdir -p /tmp/ccb-mod-check/config /tmp/ccb-mod-check/mods
# Copy my_first_mod into /tmp/ccb-mod-check/mods/
# validation: lua-mod-load
./cataclysm-tiles --userdir /tmp/ccb-mod-check/ --check-mods my_first_mod
```

Exit code `0` confirms discovery, static staging, and transactional content registration succeeded. You can also verify data loading and deterministic simulation turns with `ccb_headless`:

```sh
./ccb_headless --verify-only --datadir data --user-dir /tmp/ccb-mod-check/
./ccb_headless --seed 424242 --turns 20 --datadir data --user-dir /tmp/ccb-mod-check/
```

For save inspection without launching the game, run `python3 tools/lua_api/inspect_state.py` against `lua_platform_world.json` or character sidecar files.

---

## Next: Lifecycle, Cookbooks & 7-Volume API Reference

### Architecture & Practical Cookbooks

- [Two-Stage Lifecycle & Architecture](lifecycle-and-architecture.md): shared ordered `*.data.lua` static VM vs. per-Mod isolated runtime `lua_State`, trusted-code stdlib, generation-checked `GameHandle`, `ccb.state`, and `ccb.tasks`.
- [Items, Weapons, Armor, Multi-Pocket Containers, Recipes & Construction](cookbook/items-and-recipes.md)
- [Active Items, Buffs, Mutations, CBMs, Spells & Tasks](cookbook/active-items-buffs-and-tasks.md)
- [Monsters, Special Attacks, Item Groups, Mapgen & Scripted Spawning](cookbook/monsters-and-mapgen.md)
- [Typed NPC Dialogue Trees, Factions, Basecamps & Missions](cookbook/dialogue-and-missions.md)
- [Event Hooks, Interception, State Persistence & Co-op Ownership Rules](cookbook/hooks-state-and-coop.md)
- [CDDA JSON + EOC to CCB Lua Platform v1 Migration Cheat Sheet](cookbook/cdda-eoc-migration.md)

### 7-Volume Generated API Reference

1. [Entrypoint & Core Types](reference/entrypoint-and-core.md)
2. [Content Builders & Static Definitions (`ccb.content`)](reference/content.md)
3. [Runtime Handlers, Lifecycle Events & Hooks (`ccb.runtime`)](reference/runtime-and-events.md)
4. [Domain Services (`ccb.services`)](reference/services.md)
5. [Typed NPC Dialogue System (`ccb.dialogue`)](reference/dialogue.md)
6. [Persistent State, Tasks & Presentation (`ccb.state` / `ccb.tasks` / `ccb.presentation`)](reference/state-tasks-presentation.md)
7. [Complete Class & Function Index](reference/class-index.md)

### Authoritative Repository Contracts

- `data/lua/types/ccb_platform_v1.d.lua` — Complete LuaLS declarations (authoritative API truth)
- `data/lua/reference/ccb_platform_api_v1.json` — Machine-readable public API contract
- `data/lua/LUA_FIRST_PLATFORM.md` — Platform architecture and invariants
- `data/mods/Lua_First_Example/` — Bundled pure-Lua example Mod

---

## Version & Stability Rules

- Mods should assert `ccb.platform_version == 1`;
- Public Mod-facing APIs freeze at RC publication;
- Existing public APIs are never removed or break-renamed within a Stable release cycle;
- Breaking changes bump the major contract to Platform v2.
