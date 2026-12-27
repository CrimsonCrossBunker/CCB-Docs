---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: mods.index
title: Modding Learning Roadmap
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
- data/mods/Lua_First_Example/README.md
- data/mods/Lua_First_Example/main.lua
source_symbols:
- require("ccb")
- ccb.ModDefinition
source_queries: []
source_fingerprint: ce9b0ad8b4de05dc1872fc4e1678abc682ea8a80b95d3d0da951368d83f33fcf
authority: docs-explanation
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 4ad87f9b697a163432b2192b7475a1138df0a223fc0c625d89a5ca024b445e97
prerequisites: []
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/mods/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/mods/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/mods/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/mods/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: data/lua/LUA_FIRST_PLATFORM.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/LUA_FIRST_PLATFORM.md
- path: data/mods/Lua_First_Example/README.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/mods/Lua_First_Example/README.md
- path: data/mods/Lua_First_Example/main.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/mods/Lua_First_Example/main.lua
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28mods.index%29%3A+&body=Document+ID%3A+mods.index%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Modding Learning Roadmap

Want to add a custom gadget, a new snack, an NPC conversation, or a hidden cabin to *Cataclysm: Cleanwater Bomb* (CCB)? You do not need C++ or giant JSON files — a little Lua is enough to start right away.

These tutorials borrow their rhythm from the official Ren'Py docs: **explain what something does in one or two plain sentences, show a focused 5–15 line example, then walk through every line and default in everyday English**. Each chapter teaches only what you need right now and finishes with something playable.

## What You Will Build in Each Chapter

| Chapter | What you will build | Companion dictionary |
| --- | --- | --- |
| **This page: Roadmap** | See how Tutorials, Cookbook recipes, and the API Dictionary fit together | [API Dictionary Portal](../api/lua/v1/index.md) · [Cheat Sheet](../api/lua/v1/cheatsheet.md) |
| [Chapter 1: Your First Mod in 10 Minutes](./quickstart.md) | Build a welcome message, a custom charm, and a click counter in 3 tiny steps, plus a crafting recipe | [Entrypoint & Core](../api/lua/v1/reference/entrypoint-and-core.md) · [Lifecycle & Internals](../api/lua/v1/lifecycle-and-architecture.md) |
| [Chapter 2: Bulk Content with `.data.lua`](./content-data-lua.md) | Add items, food, weapons, recipes, monsters, spells, traits, terrain, and vehicles one asset at a time | [Content Dictionary](../api/lua/v1/reference/content.md) |
| [Chapter 3: Effects, Healing & Choice Popups](./scripting-and-services.md) | Check results, give items, heal HP, add buffs, save counters, run timers, and open choice menus | [Services Dictionary](../api/lua/v1/reference/services.md) · [State, Tasks & Popups](../api/lua/v1/reference/state-tasks-presentation.md) |
| [Chapter 4: Hooking into Game Events](./native-hooks-and-events.md) | React to new games, crafting, and monster upgrades, and extend other Mods safely | [Hooks & Events Dictionary](../api/lua/v1/hooks-reference.md) · [Runtime & Events](../api/lua/v1/reference/runtime-and-events.md) |
| [Chapter 5: NPC Dialogue & Custom Rooms](./dialogue-and-mapgen.md) | Build a reward-giving NPC conversation tree and a metal relay cabin | [Dialogue Dictionary](../api/lua/v1/reference/dialogue.md) · [Declarative Dialogue Guide](../api/lua/v1/reference/declarative-dialogue.md) |
| [Chapter 6: Debug Console & Hot Reload](./debugging-and-testing.md) | Read real error messages, reload scripts live, and enable editor autocomplete | [Cheat Sheet: CLI & Tools](../api/lua/v1/cheatsheet.md#cli-and-tooling) · [Validation Quickstart](../validation/quickstart.md) |

## Four Small Things to Know Before Starting

1. **Start with `local ccb = require("ccb")`**: That one line gives you every game feature CCB exposes to Lua. Each Mod runs in its own isolated environment, so your variable names cannot collide with another Mod. When you want to share hooks with other Mods, add `require("ccb_hooks")`.
2. **One `main.lua` is enough**: CCB Lua Mods do not need `modinfo.json` or a special `lua/` subfolder. The smallest Mod is a folder with a `main.lua`. Add an optional `mod.lua` later when you want a display name, version, or load dependencies.
3. **Static definitions go in `.data.lua`; live behavior goes in `main.lua`**: Things that just sit there — items, food, weapons, monsters, terrain — belong in `.data.lua`. Things that happen — welcome messages, item effects, timers, menus — belong in `main.lua`. Mistakes are caught and reported cleanly instead of half-loading broken data.
4. **Check whether objects still exist and calls succeeded**: Characters, monsters, and items use temporary reference tokens (`GameHandle`). Call `is_valid()` before touching one, and never store one in a save file. Most calls that change the game return a result table with `ok`, so start with `if not res.ok then return end`.

## After the Tutorials: Cookbook vs. API Dictionary

Each section has a clear job so you never have to hunt through the wrong page:

- **Modding Tutorials (this track)**: Step-by-step path from zero to a working Mod — best when you are just starting out.
- **Cookbook (short task recipes)**: Once you finish Chapter 6, grab focused 10-line examples by topic:
  - [Items, Armor, Pockets, Recipes & Construction](../api/lua/v1/cookbook/items-and-recipes.md)
  - [Active Items, Buffs, Mutations, Bionics & Tasks](../api/lua/v1/cookbook/active-items-buffs-and-tasks.md)
  - [Monsters, AI & Mapgen](../api/lua/v1/cookbook/monsters-and-mapgen.md)
  - [Dialogue Trees & Missions](../api/lua/v1/cookbook/dialogue-and-missions.md)
  - [Hooks, Saved State & Co-op Safety](../api/lua/v1/cookbook/hooks-state-and-coop.md)
  - [Translating Legacy Patterns to Lua](../api/lua/v1/cookbook/cdda-eoc-migration.md) · [Moving Legacy Events to Native Hooks](../api/lua/v1/cookbook/native-hooks-migration.md)
- **Mod API Dictionary ([api/lua/v1/](../api/lua/v1/index.md))**: Auto-generated from CCB's type declarations, covering every function, parameter, default value, and return type. Open it whenever you forget an option name.

## Complete Examples to Copy From

- Tiny example: `examples/complete-lua-mod/` (just `mod.lua` + `main.lua`).
- Tutorial companion example: `examples/lua-tutorial-mod/` (`mod.lua`, `.data.lua`, custom item and recipe, saved counter, delayed task, and choice menu).
- Full showcase in CCB source: `data/mods/Lua_First_Example/`.

Ready to build? Open your editor and jump straight to **[Chapter 1: Build Your First Mod in 10 Minutes](./quickstart.md)**!
