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
translation_source_fingerprint: a306a45b187dbd99ac0c6ef69bb98a71a9a3d0f01bfb55b177beb4976adc5127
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

# Lua Platform v1: 5-Minute API Overview

This page gives you an **API-first overview** of CCB modding: the minimal folder layout, how `require("ccb")` exposes its 10 top-level fields, and how scripts load. If you prefer a guided tutorial that builds a working item with effects, start with the **[Modding Quickstart](../../../mods/quickstart.md)**.

Older systems like Lua v5, the global `game.*` table, `modinfo.json`, and EOC (`effect_on_condition`) are gone, so you can skip guides that mention them.

> Looking up a specific function? Visit the **[Mod API Dictionary](index.md)** · **[Cheatsheet](cheatsheet.md)** · **[Game Events & Hooks Dictionary](hooks-reference.md)**. Learning step by step? Start at the **[Modding Learning Roadmap](../../../mods/index.md)**.

---

## Your smallest working Mod

Create a folder and drop in a single `main.lua`:

```lua
local ccb = require("ccb")
assert(ccb.platform_version == 1,
    "Requires CCB Lua Platform v1; got " .. tostring(ccb.platform_version))

ccb.runtime.handler("welcome", function()
    ccb.services.message("My first CCB Mod is running!")
end, 1)

ccb.runtime.on("world_ready", "welcome")
```

Here is what each line does:
- `require("ccb")` loads all the helpers the game gives your Mod;
- `assert(...)` checks that the game version matches;
- `ccb.runtime.handler(...)` gives your function the name `"welcome"`;
- `ccb.runtime.on("world_ready", "welcome")` tells the game to run `"welcome"` and post a message once the world is ready.

Add an optional `mod.lua` when you want to set a name, version, dependencies, or load `*.data.lua` static config files:

```lua
local ccb = require("ccb")

return ccb.ModDefinition {
    id = "my_first_mod",
    name = ccb.content.text("My First Mod"), -- translatable text
    version = "0.1.0",
    dependencies = { "dda" },
}
```

Your folder stays clean and simple:

```text
my_first_mod/
├── main.lua
└── mod.lua        # optional
```

No extra JSON descriptor file and no required `lua/` subfolder. As your Mod grows, organize your own folders like `content/` (static `*.data.lua` configs) and `runtime/` (dynamic behavior) and load them with ordinary `require("content.xxx")`.

---

## Scaffold a Mod & turn on VS Code autocomplete

The repository includes a helper script that builds a starter folder with `.luarc.json` and `.ccb-sdk/ccb.lua` already configured for VS Code / LuaLS:

```sh
python3 tools/create_lua_mod.py /path/to/my_first_mod --template complete
```

To add autocomplete files to an existing Mod and run a static check:

```sh
python3 tools/lua_api/mod_sdk.py init /path/to/my_first_mod \
  --declarations /path/to/ccb/data/lua/types/ccb_platform_v1.d.lua
python3 tools/lua_api/mod_sdk.py check /path/to/my_first_mod
```

`.luarc.json` and `.ccb-sdk/` are only for editor autocomplete and type hints — the game does not need them at runtime, so you can keep or omit them when sharing your Mod.

---

## Install it and test that it loads

Copy `my_first_mod` into `mods/` inside your CCB user directory, then run a quick check:

```sh
mkdir -p /tmp/ccb-mod-check/config /tmp/ccb-mod-check/mods
# Copy my_first_mod into /tmp/ccb-mod-check/mods/
# validation: lua-mod-load
./cataclysm-tiles --userdir /tmp/ccb-mod-check/ --check-mods my_first_mod
```

Exit code `0` means the game found your Mod and loaded all its content and scripts cleanly. You can also test loading and run 20 simulated turns without opening a window using `ccb_headless`:

```sh
./ccb_headless --verify-only --datadir data --user-dir /tmp/ccb-mod-check/
./ccb_headless --seed 424242 --turns 20 --datadir data --user-dir /tmp/ccb-mod-check/
```

To inspect saved Mod data offline without launching the game, run `python3 tools/lua_api/inspect_state.py` on `lua_platform_world.json` or character sidecar files.

---

## Where to go next

### Loading Flow & Cookbooks

- [Two-Stage Loading & Lifecycle](lifecycle-and-architecture.md): how `.data.lua` static configs and `main.lua` dynamic behavior run, plus plain explanations of `GameHandle` (temporary reference IDs), `ccb.state` (data that persists across saves), and `ccb.tasks` (turn timers).
- [Items, Weapons, Armor, Multi-Pocket Containers, Recipes & Construction](cookbook/items-and-recipes.md)
- [Active Items, Buffs, Mutations, CBMs, Spells & Timers](cookbook/active-items-buffs-and-tasks.md)
- [Monsters, Special Attacks, Item Groups, Mapgen & Spawning](cookbook/monsters-and-mapgen.md)
- [NPC Dialogue Trees, Factions, Basecamps & Missions](cookbook/dialogue-and-missions.md)
- [Game Event Hooks, Overrides, Saved Data & Co-op Rules](cookbook/hooks-state-and-coop.md)
- [Converting Old CDDA JSON + EOC to Lua](cookbook/cdda-eoc-migration.md)

### The 7 API Dictionary Volumes

1. [Entrypoint & Core Types](reference/entrypoint-and-core.md)
2. [Content Definitions & Builders (`ccb.content`)](reference/content.md)
3. [Runtime & Event Payloads (`ccb.runtime`)](reference/runtime-and-events.md)
4. [Domain Services (`ccb.services`)](reference/services.md)
5. [NPC Dialogue System (`ccb.dialogue`)](reference/dialogue.md)
6. [State, Tasks & Presentation (`ccb.state` / `ccb.tasks` / `ccb.presentation`)](reference/state-tasks-presentation.md)
7. [Complete Class, Function & A–Z Index](reference/class-index.md)

### Source Files in the Game Repository

- `data/lua/types/ccb_platform_v1.d.lua` — Complete LuaLS type definitions for every parameter and return value
- `data/lua/reference/ccb_platform_api_v1.json` — Machine-readable list of public APIs
- `data/lua/LUA_FIRST_PLATFORM.md` — Platform design notes
- `data/mods/Lua_First_Example/` — Bundled complete pure-Lua example Mod

---

## Version & Stability Promise

- Check `ccb.platform_version == 1` in your `main.lua`;
- Public Platform v1 APIs freeze once an RC release ships;
- Existing APIs are not removed or break-renamed during a Stable release cycle;
- Breaking changes only happen with a bump to Platform v2.
