---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: api.lua.v1.index
title: Mod API Dictionary Overview (Lua Platform v1)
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
- data/lua/reference/ccb_platform_api_v1.json
- data/lua/types/ccb_platform_v1.d.lua
- data/lua/types/ccb_hooks.d.lua
source_symbols:
- CcbPlatformV1
- CcbHooksSdk
source_queries:
- platform_version
source_fingerprint: 00828eb164942a075987e937beda4be95fa7ebf37b8bbc4d14cc6d9af907d5fb
authority: api-contract
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: e1abde1ad058aec131455cf6775523887198de41b88f6918fdd07e3bb7c8a509
prerequisites: []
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/api/lua/v1/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/api/lua/v1/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: data/lua/reference/ccb_platform_api_v1.json
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/reference/ccb_platform_api_v1.json
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua
- path: data/lua/types/ccb_hooks.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_hooks.d.lua
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28api.lua.v1.index%29%3A+&body=Document+ID%3A+api.lua.v1.index%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Mod API Dictionary

Already know what you want to build with CCB **Lua Platform v1** and just need the right function name, arguments, or return value? Look it up right here. If you are making your very first Mod, start with the [step-by-step tutorials](../../../mods/index.md) instead.

> **Pick the fastest starting point:**
> 1. Building your first Mod: follow the [step-by-step tutorials](../../../mods/index.md).
> 2. Want a short working recipe: jump to the [Cookbooks](#companion-guides) below (5–15 lines per example).
> 3. Checking exact parameters or return values: browse the [7 Dictionary Volumes](#dictionary-volumes) or [Game Events & Hooks Dictionary](hooks-reference.md).
>
> Every Mod starts with `local ccb = require("ccb")` (**10** top-level fields: 7 core functional entries + 3 base/bridge fields). Skip old guides mentioning `game.*`, `modinfo.json`, or EOC (`effect_on_condition`) — those are no longer used.

<a id="task-lookup-matrix"></a>

## What do you want to do? Jump right to it

| Goal | Main module / function | Dictionary (exact signatures) | Tutorial (walkthrough) |
| --- | --- | --- | --- |
| Create a new Mod (`mod.lua` + `main.lua`) | `ccb.ModDefinition`, `require("ccb")` | [Entrypoint & Core Types](reference/entrypoint-and-core.md) · [Cheatsheet](cheatsheet.md#entrypoint-and-mod-lua) | [10-Minute Quickstart](../../../mods/quickstart.md) |
| Add items, recipes, monsters, spells, or vehicles | `ccb.content.define_*`, `ccb.content.Recipe`, `edit_*` | [Content (`ccb.content`)](reference/content.md) · [Cheatsheet](cheatsheet.md#content-builders-and-data-lua) | [Items, Recipes & Monsters](../../../mods/content-data-lua.md) |
| Find the player, show a message, check the turn | `ccb.services.handles.avatar()`, `message()`, `turn()` | [Domain Services (`ccb.services`)](reference/services.md) · [Cheatsheet](cheatsheet.md#services-quick-reference) | [Scripting & Services](../../../mods/scripting-and-services.md) |
| Change HP, heal, hurt, add buffs, or handle wounds | `services.characters`, `effects`, `needs`, `wounds` | [Domain Services (`ccb.services`)](reference/services.md#ccbeffectsapi) · [Return Value Guide](reference/services-contracts.md) | [Scripting & Services](../../../mods/scripting-and-services.md) |
| Spawn items, check inventory, equip or move gear | `services.world.spawn_item`, `inventory`, `items`, `equipment` | [Domain Services (`ccb.services`)](reference/services.md#ccbitemsapi) · [Cheatsheet](cheatsheet.md#give-items-and-inventory) | [Scripting & Services](../../../mods/scripting-and-services.md) |
| Save data across saves and schedule turn timers | `ccb.state.world/character`, `ccb.tasks.after/every` | [State, Tasks & UI](reference/state-tasks-presentation.md) · [Cheatsheet](cheatsheet.md#state-and-tasks) | [Scripting & Services](../../../mods/scripting-and-services.md) |
| Pop up a choice menu, text prompt, or mini window | `ccb.presentation.choose`, `input_text`, `canvas` | [State, Tasks & UI](reference/state-tasks-presentation.md#platformcanvascontext) · [Cheatsheet](cheatsheet.md#presentation-and-canvas) | [Scripting & Services](../../../mods/scripting-and-services.md) |
| Listen to game events or let Mods extend each other | `ccb.runtime.on/hook`, `require("ccb_hooks")` | [Game Events & Hooks Dictionary](hooks-reference.md) · [Runtime & Events](reference/runtime-and-events.md) | [Events & Hooks Tutorial](../../../mods/native-hooks-and-events.md) |
| Write NPC dialogue trees, replies, and rewards | `ccb.content.define_dialogue_topic`, `ccb.dialogue` | [NPC Dialogue System](reference/dialogue.md) · [Cheatsheet](cheatsheet.md#dialogue) | [Dialogue & Map Generation](../../../mods/dialogue-and-mapgen.md) |
| Edit or generate maps, buildings, and areas | `ScriptMapgenContext`, `MapgenPatch`, `services.mapgen` | [Content (`ScriptMapgenContext`)](reference/content.md#scriptmapgencontext) | [Dialogue & Map Generation](../../../mods/dialogue-and-mapgen.md) |
| Compute orbits, Moon position, radiation, or atmosphere | `services.space`, `services.environment_models` | [Domain Services (`space`)](reference/services.md#ccbspaceapi) | [Scripting & Services](../../../mods/scripting-and-services.md) |
| Debug errors, hot reload, editor autocomplete, and tests | `create_lua_mod.py`, `mod_sdk.py`, `ccb_headless` | [Cheatsheet (CLI)](cheatsheet.md#cli-and-tooling) | [Debugging & Testing](../../../mods/debugging-and-testing.md) |
| Search any class, function, or alias by letter | Full A–Z list | [A–Z Class & Function Index](reference/class-index.md) | [Modding Learning Roadmap](../../../mods/index.md) |

<a id="dictionary-volumes"></a>

## The 7 Dictionary Volumes

1. **[Entrypoint & Core Types](reference/entrypoint-and-core.md)** — `require("ccb")`, `ModDefinition`, operation results (`CcbResult`), temporary object handles (`GameHandle`), coordinates, time, units, and all C++ built-in entrypoints.
2. **[Content Definitions & Builders (`ccb.content`)](reference/content.md)** — Create, edit, or supplement items, recipes, monsters, spells, vehicles, and mapgen patches in `.data.lua` static config files and `main.lua`.
3. **[Runtime & Event Payloads (`ccb.runtime`)](reference/runtime-and-events.md)** — Register handlers, subscribe to lifecycle events, hook engine events, and inspect the fields passed into each event.
4. **[Domain Services (`ccb.services`)](reference/services.md)** — Everyday gameplay helpers: characters, monsters, inventory, effects, wounds, world, overmap, weather, NPCs, space models, coordinates, time, and translations.
5. **[NPC Dialogue System (`ccb.dialogue`)](reference/dialogue.md)** — Register or extend NPC dialogue topics in code, plus the built-in checks and actions for static dialogue files.
6. **[State, Tasks & Presentation](reference/state-tasks-presentation.md)** — `ccb.state` (data that persists across saves), `ccb.tasks` (turn timers), and `ccb.presentation` (in-game menus, prompts, and canvas windows).
7. **[Complete Class, Function & A–Z Index](reference/class-index.md)** — A–Z jump tables for every class, function, and type alias, plus fields for all helper option tables.

<a id="hooks-and-events"></a>

## Quick Jumps

- **[Mod API Cheatsheet](cheatsheet.md)** — Copy-paste snippets for creating a Mod, adding items, changing HP, showing menus, and hooking events.
- **[Game Events & Hooks Dictionary](hooks-reference.md)** — Every engine event you can listen to, how `require("ccb_hooks")` works, and the built-in `std.*` helpers.
- **[A–Z Class & Function Index](reference/class-index.md)** — Not sure which volume a type lives in? Jump straight to its starting letter.

<a id="companion-guides"></a>

## Deep Guides & Cookbooks

- **Foundations:** [Lua Platform v1: Zero to Running](overview.md) · [Two-Stage Loading & Lifecycle](lifecycle-and-architecture.md)
- **Topic Details:** [Game Event Hooks Deep Dive](reference/native-hooks.md) · [Static Dialogue & Widgets](reference/declarative-dialogue.md) · [`ccb.services` Return Values & Pitfalls Guide](reference/services-contracts.md)
- **Cookbooks (copy-and-adapt recipes):** [Items & Recipes](cookbook/items-and-recipes.md) · [Active Items, Buffs & Timers](cookbook/active-items-buffs-and-tasks.md) · [Monsters & Mapgen](cookbook/monsters-and-mapgen.md) · [Dialogue & Missions](cookbook/dialogue-and-missions.md) · [Hooks, Saved Data & Co-op](cookbook/hooks-state-and-coop.md) · [Converting Old JSON + EOC to Lua](cookbook/cdda-eoc-migration.md) · [Migrating Old Hook Code](cookbook/native-hooks-migration.md)
