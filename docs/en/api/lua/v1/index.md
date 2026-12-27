---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: api.lua.v1.index
title: Mod API Overview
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
translation_source_fingerprint: f02e676f8293e72298579933250d3dca0f0e5b143dcbfbf42689e04d43f7fd8c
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

# Mod API Overview

Already know what you want to build with CCB **Lua Platform v1** and just need the right function name, arguments, or return value? Look it up right here. If you are making your first Mod or want structured lessons, start with the 5-group, 20-chapter [Mod Tutorials](../../../mods/index.md) curriculum.

> **Pick the fastest starting point:**
> 1. Learning step by step or building your first Mod: follow the 20-chapter [Mod Tutorials](../../../mods/index.md) hub and its recommended reading tracks.
> 2. Want a short working recipe: jump to the [How-To Guides](#companion-guides) below (5–15 lines per example).
> 3. Checking exact parameters or return values: browse the [API Reference by Topic](#dictionary-volumes) or [Game Events & Hooks](hooks-reference.md).
>
> Every Mod starts with `local ccb = require("ccb")` (**10** top-level fields: 7 core functional entries + 3 base/bridge fields). Skip old guides mentioning `game.*`, `modinfo.json`, or EOC (`effect_on_condition`) — those are retired and no longer used.

<a id="task-lookup-matrix"></a>

## What do you want to do? Jump right to it

| Goal | Main module / function | Reference | Dedicated tutorial chapter |
| --- | --- | --- | --- |
| Create a Mod, structure folders, patch vanilla & localize text | `ccb.ModDefinition`, `copy_from`, `services.translate` | [Entrypoint & Core Types](reference/entrypoint-and-core.md) · [Quick Cheatsheet](cheatsheet.md#entrypoint-and-mod-lua) | [10-Minute Quickstart](../../../mods/quickstart.md) · [Mod Layout & Load Rules](../../../mods/layout-and-loading.md) · [Editing Vanilla & Localization](../../../mods/editing-vanilla-and-i18n.md) |
| Add items, powered tools, category spawn rates & convert units | `ccb.content.define_item`, `services.item_categories`, `services.units` | [Content Builders](reference/content.md) · [Items, Inventory & Trade](reference/services-items.md) | [Items, Tools & Static Data](../../../mods/content-data-lua.md) |
| Build melee weapons, guns, ammo, layered armor & multi-pocket gear | `define_item`, `services.items`, `inventory`, `equipment` | [Content Builders](reference/content.md) · [Items, Inventory & Trade](reference/services-items.md#ccbitemsapi) | [Weapons, Guns & Ammo](../../../mods/weapons-guns-and-ammo.md) · [Armor & Multi-Pocket Gear](../../../mods/armor-and-pockets.md) |
| Author crafting recipes, disassembly tables & tile constructions | `ccb.content.Recipe`, `define_construction`, `services.crafting` | [Content Builders](reference/content.md) · [Items, Inventory & Trade](reference/services-items.md) | [Recipes, Disassembly & Building](../../../mods/recipes-and-construction.md) |
| Find the player, edit stats & skills, run timers & activities | `services.handles.avatar()`, `characters`, `skills`, `activities`, `ccb.tasks` | [Characters & Stats](reference/services-characters.md) · [Return Values & Pitfalls](reference/services-contracts.md) | [Character Stats, Skills & Actions](../../../mods/scripting-and-services.md) |
| Make rations & medicine, adjust needs, treat bleeding & wounds | `services.needs`, `vitamins`, `addictions`, `wounds` | [Characters & Stats](reference/services-characters.md) · [Items, Inventory & Trade](reference/services-items.md) | [Food, Medicine, Needs & Wounds](../../../mods/food-medicine-and-wounds.md) |
| Apply status effects, build mutation trees & install bionics | `services.effects`, `mutations`, `bionics` | [Characters & Stats](reference/services-characters.md) · [Combat, Monsters & Spells](reference/services-combat.md#ccbeffectsapi) | [Effects, Mutations & Bionics](../../../mods/effects-mutations-and-bionics.md) |
| Design scaling spells, impact callbacks, enchantments & martial arts | `define_spell`, `services.spells`, `martial_arts` | [Combat, Monsters & Spells](reference/services-combat.md) · [Content Builders](reference/content.md) | [Spells, Enchantments & Martial Arts](../../../mods/spells-and-martial-arts.md) |
| Define custom monsters, extend loot pools & steer overmap hordes | `define_monster`, `extend_item_group`, `services.monsters`, `hordes` | [Combat, Monsters & Spells](reference/services-combat.md) · [World, Maps & Vehicles](reference/services-world.md) | [Monsters, Loot Tables & Hordes](../../../mods/monsters-loot-and-hordes.md) |
| Convert coordinates, edit local map tiles & generate custom rooms | `services.coords`, `services.map`, `ScriptMapgenContext`, `MapgenPatch` | [World, Maps & Vehicles](reference/services-world.md) · [Content Builders](reference/content.md#scriptmapgencontext) | [Local Map, Coords & Mapgen](../../../mods/local-map-and-mapgen.md) |
| Place overmap specials, manage player zones & control live weather | `services.overmap`, `zones`, `weather` | [World, Maps & Vehicles](reference/services-world.md) · [Time, UI & Utilities](reference/services-utility.md) | [Overmap, Zones & Weather](../../../mods/overmap-zones-and-weather.md) |
| Build vehicles, compute orbital mechanics, radiation & atmosphere | `define_vehicle`, `services.vehicles`, `space`, `environment_models` | [World, Maps & Vehicles](reference/services-world.md#ccbspaceapi) | [Vehicles & Orbital Space](../../../mods/vehicles-and-space.md) |
| Spawn NPCs & merchants, command followers, manage factions & camps | `services.npcs`, `followers`, `factions`, `camps`, `trade` | [NPCs, Factions & Missions](reference/services-npcs.md) | [NPCs, Followers, Factions & Camps](../../../mods/npcs-factions-and-camps.md) |
| Write NPC dialogue trees, lore snippets & multi-stage missions | `define_dialogue_topic`, `ccb.dialogue`, `services.lore`, `missions` | [NPC Dialogue API](reference/dialogue.md) · [Dialogue Conditions & Actions](reference/declarative-dialogue.md) | [Dialogue Trees, Lore & Missions](../../../mods/dialogue-and-mapgen.md) |
| Open choice menus, draw Canvas UI panels, play sounds & tint sprites | `ccb.presentation.choose/canvas`, `services.sound`, `tileset` | [State, Tasks & UI](reference/state-tasks-presentation.md#platformcanvascontext) · [Time, UI & Utilities](reference/services-utility.md) | [Menus, Canvas UI & Sound](../../../mods/ui-canvas-and-media.md) |
| Subscribe to native events, share hooks, migrate saves & stay co-op safe | `ccb.runtime.on/hook`, `require("ccb_hooks")`, `ccb.state` | [Game Events & Hooks](hooks-reference.md) · [Runtime & Event Data](reference/runtime-and-events.md) | [Hooks, Save State & Co-op](../../../mods/native-hooks-and-events.md) |
| Debug console, live hot reload, editor autocomplete & headless tests | `create_lua_mod.py`, `mod_sdk.py`, `ccb_headless` | [Quick Cheatsheet](cheatsheet.md#cli-and-tooling) | [Debug, Hot-Reload & Testing](../../../mods/debugging-and-testing.md) |
| Search any class, function, or alias by letter | Full A–Z list | [A–Z Class & Function Index](reference/class-index.md) | [Mod Tutorials](../../../mods/index.md) |

<a id="dictionary-volumes"></a>

## API Reference by Topic

- **Core:** [Entrypoint & Core Types](reference/entrypoint-and-core.md) · [Gameplay Services Overview](reference/services.md) · [State, Tasks & UI](reference/state-tasks-presentation.md)
- **Gameplay Services (split by topic):** [Characters & Stats](reference/services-characters.md) · [Combat, Monsters & Spells](reference/services-combat.md) · [Items, Inventory & Trade](reference/services-items.md) · [World, Maps & Vehicles](reference/services-world.md) · [NPCs, Factions & Missions](reference/services-npcs.md) · [Time, UI & Utilities](reference/services-utility.md)
- **Content, Dialogue & Events:** [Content Builders](reference/content.md) · [NPC Dialogue API](reference/dialogue.md) · [Game Events & Hooks](hooks-reference.md) · [Runtime & Event Data](reference/runtime-and-events.md)
- **Full Lookup:** [A–Z Class & Function Index](reference/class-index.md)

<a id="hooks-and-events"></a>

## Quick Jumps

- **[Quick Cheatsheet](cheatsheet.md)** — Copy-paste snippets for creating a Mod, adding items, changing HP, showing menus, and hooking events.
- **[Game Events & Hooks](hooks-reference.md)** — Every engine event you can listen to, how `require("ccb_hooks")` works, and the built-in `std.*` helpers.
- **[A–Z Class & Function Index](reference/class-index.md)** — Not sure which volume a type lives in? Jump straight to its starting letter.

<a id="companion-guides"></a>

## Foundations & How-To Guides

- **Foundations:** [Script Quickstart](overview.md) · [Load Order & Saves](lifecycle-and-architecture.md)
- **Topic Details:** [Hooks & Std Modules](reference/native-hooks.md) · [Dialogue Conditions & Actions](reference/declarative-dialogue.md) · [Return Values & Pitfalls](reference/services-contracts.md)
- **How-To Guides:** [Items, Armor & Recipes](cookbook/items-and-recipes.md) · [Items, Spells & Effects](cookbook/active-items-buffs-and-tasks.md) · [Monsters, Loot & Mapgen](cookbook/monsters-and-mapgen.md) · [Dialogue & Missions](cookbook/dialogue-and-missions.md) · [Hooks, State & Co-op](cookbook/hooks-state-and-coop.md) · [Migrating from CDDA](cookbook/cdda-eoc-migration.md) · [Legacy Mod Migration](cookbook/native-hooks-migration.md)
