---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: mods.index
title: Mod Tutorials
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
translation_source_fingerprint: 9aaa4ca8b67cc29ed50e72af949fc67977b462ad5640a27fa7f6fb770d29175b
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

Want to add a custom gadget, a multi-pocket tactical vest, a branching NPC questline, or even a wilderness relay cabin or orbital module to *Cataclysm: Cleanwater Bomb* (CCB)? You do not need a C++ compiler, `modinfo.json`, or legacy JSON condition chains — a little Lua 5.4 and `require("ccb")` are enough to start building right away.

Modeled after the official Ren'Py documentation, every tutorial chapter **explains how the engine subsystem works first, walks through a short commented Lua snippet you can run immediately, and lists the key parameters, defaults, and failure boundaries**. Together, the **5 groups and 20 chapters** below cover every content builder and all 68 live `ccb.services.*` gameplay modules.

## Three Recommended Reading Tracks

You do not have to read all 20 chapters straight through before shipping a Mod. Pick the track that matches what you want to build today:

- **Zero-to-Working Mod in 30 Minutes**: [10-Minute Quickstart](quickstart.md) → [Mod Layout & Load Rules](layout-and-loading.md) → [Debug, Hot-Reload & Testing](debugging-and-testing.md). Create a clean Mod folder, print a new-game greeting, craft your first custom item, and reload scripts live without restarting CCB.
- **Content, Gear & Map Authors**: [10-Minute Quickstart](quickstart.md) → [Editing Vanilla & Localization](editing-vanilla-and-i18n.md) → [Items, Tools & Static Data](content-data-lua.md) → [Weapons, Guns & Ammo](weapons-guns-and-ammo.md) · [Armor & Multi-Pocket Gear](armor-and-pockets.md) · [Recipes, Disassembly & Building](recipes-and-construction.md) → [Monsters, Loot Tables & Hordes](monsters-loot-and-hordes.md) → [Local Map, Coords & Mapgen](local-map-and-mapgen.md) · [Overmap, Zones & Weather](overmap-zones-and-weather.md). Focus on `.data.lua` catalogs, gear balance, crafting recipes, loot pools, and custom buildings.
- **Deep Gameplay Scripting & UI Authors**: [10-Minute Quickstart](quickstart.md) → [Mod Layout & Load Rules](layout-and-loading.md) → [Character Stats, Skills & Actions](scripting-and-services.md) → [Effects, Mutations & Bionics](effects-mutations-and-bionics.md) · [Spells, Enchantments & Martial Arts](spells-and-martial-arts.md) → [NPCs, Followers, Factions & Camps](npcs-factions-and-camps.md) · [Dialogue Trees, Lore & Missions](dialogue-and-mapgen.md) → [Menus, Canvas UI & Sound](ui-canvas-and-media.md) → [Hooks, Save State & Co-op](native-hooks-and-events.md) → [Debug, Hot-Reload & Testing](debugging-and-testing.md). Master live services, Canvas UI panels, cross-Mod hooks, save migrations, and headless replay testing.

## All Twenty Chapters by Group

### Basics

| Tutorial chapter | What you will build | Companion reference |
| --- | --- | --- |
| [10-Minute Quickstart](quickstart.md) | Build a new-game greeting, a lucky clean-water charm with a persistent wish counter, and a turn-1 crafting recipe. | [Entrypoint & Core Types](../api/lua/v1/reference/entrypoint-and-core.md) · [Quick Cheatsheet](../api/lua/v1/cheatsheet.md) |
| [Mod Layout & Load Rules](layout-and-loading.md) | Organize a multi-file Mod directory, configure `mod.lua` dependencies and conflicts, and separate load-time registration from live callbacks. | [Entrypoint & Core Types](../api/lua/v1/reference/entrypoint-and-core.md) · [Runtime & Event Data](../api/lua/v1/reference/runtime-and-events.md) |
| [Editing Vanilla & Localization](editing-vanilla-and-i18n.md) | Patch vanilla items and creatures non-destructively via `copy_from` and `inheritance`, extract `.po` catalogs, and format localized strings at runtime. | [Content Builders](../api/lua/v1/reference/content.md) · [Time, UI & Utilities](../api/lua/v1/reference/services-utility.md) |

### Items, Gear & Crafting

| Tutorial chapter | What you will build | Companion reference |
| --- | --- | --- |
| [Items, Tools & Static Data](content-data-lua.md) | Batch-register spare parts, battery-powered tools, and item categories in `.data.lua`, and convert mass, volume, and energy units cleanly in Lua. | [Content Builders](../api/lua/v1/reference/content.md) · [Items, Inventory & Trade](../api/lua/v1/reference/services-items.md) |
| [Weapons, Guns & Ammo](weapons-guns-and-ammo.md) | Craft reach and technique melee weapons alongside ranged firearms with detachable magazines, fire modes, attachment slots, and custom ammo. | [Content Builders](../api/lua/v1/reference/content.md) · [Combat, Monsters & Spells](../api/lua/v1/reference/services-combat.md) |
| [Armor & Multi-Pocket Gear](armor-and-pockets.md) | Author body-part layered armor vests, rigid watertight canteens, quick-draw holsters, and dynamic-encumbrance tactical backpacks. | [Content Builders](../api/lua/v1/reference/content.md) · [Items, Inventory & Trade](../api/lua/v1/reference/services-items.md) |
| [Recipes, Disassembly & Building](recipes-and-construction.md) | Write crafting and salvage disassembly recipes with tool qualities, proficiencies, and recipe books, plus multi-stage terrain and furniture constructions. | [Content Builders](../api/lua/v1/reference/content.md) · [Items, Inventory & Trade](../api/lua/v1/reference/services-items.md) |

### Characters, Survival & Powers

| Tutorial chapter | What you will build | Companion reference |
| --- | --- | --- |
| [Character Stats, Skills & Actions](scripting-and-services.md) | Read and modify character attributes, skills, and morale, grant inventory gear safely, schedule turn timers, and manage character activities. | [Characters & Stats](../api/lua/v1/reference/services-characters.md) · [Return Values & Pitfalls](../api/lua/v1/reference/services-contracts.md) |
| [Food, Medicine, Needs & Wounds](food-medicine-and-wounds.md) | Create rations and medicines with calories, vitamins, spoilage, and addictions, adjust hunger/thirst/fatigue, and treat limb bleeding and wounds. | [Characters & Stats](../api/lua/v1/reference/services-characters.md) · [Items, Inventory & Trade](../api/lua/v1/reference/services-items.md) |
| [Effects, Mutations & Bionics](effects-mutations-and-bionics.md) | Apply timed buffs and debuffs, build mutation trees and active traits, and install power-drawing bionic implants measured in kilojoules. | [Characters & Stats](../api/lua/v1/reference/services-characters.md) · [Combat, Monsters & Spells](../api/lua/v1/reference/services-combat.md) |
| [Spells, Enchantments & Martial Arts](spells-and-martial-arts.md) | Design level-scaling area spells with per-tile impact callbacks, passive stat enchantments, and custom martial-arts styles with combo techniques. | [Combat, Monsters & Spells](../api/lua/v1/reference/services-combat.md) · [Content Builders](../api/lua/v1/reference/content.md) |

### World, Monsters, Vehicles & Space

| Tutorial chapter | What you will build | Companion reference |
| --- | --- | --- |
| [Monsters, Loot Tables & Hordes](monsters-loot-and-hordes.md) | Create custom monsters with scripted attacks and utility AI, extend vanilla loot groups cleanly, and spawn or steer overmap hordes. | [Combat, Monsters & Spells](../api/lua/v1/reference/services-combat.md) · [World, Maps & Vehicles](../api/lua/v1/reference/services-world.md) |
| [Local Map, Coords & Mapgen](local-map-and-mapgen.md) | Convert bubble and global coordinates safely, inspect or edit loaded map tiles, furniture, and gas fields, and generate scripted rooms. | [World, Maps & Vehicles](../api/lua/v1/reference/services-world.md) · [Content Builders](../api/lua/v1/reference/content.md) |
| [Overmap, Zones & Weather](overmap-zones-and-weather.md) | Register wilderness overmap specials, query and reveal overmap tiles, manage player sorting zones, and read or override live weather and temperature. | [World, Maps & Vehicles](../api/lua/v1/reference/services-world.md) · [Time, UI & Utilities](../api/lua/v1/reference/services-utility.md) |
| [Vehicles & Orbital Space](vehicles-and-space.md) | Assemble custom vehicle parts and chassis prototypes, inspect fuel and cargo at runtime, and compute orbital mechanics, radiation, and atmospheric models. | [World, Maps & Vehicles](../api/lua/v1/reference/services-world.md) · [Content Builders](../api/lua/v1/reference/content.md) |

### NPCs, UI & Engineering

| Tutorial chapter | What you will build | Companion reference |
| --- | --- | --- |
| [NPCs, Followers, Factions & Camps](npcs-factions-and-camps.md) | Spawn custom NPC classes and shopkeepers, recruit and command followers, and manage faction diplomacy and survivor base camps. | [NPCs, Factions & Missions](../api/lua/v1/reference/services-npcs.md) · [Items, Inventory & Trade](../api/lua/v1/reference/services-items.md) |
| [Dialogue Trees, Lore & Missions](dialogue-and-mapgen.md) | Build branching NPC dialogue trees with skill checks and rewards, inject lore snippets, and wire multi-step missions with map targets. | [NPC Dialogue API](../api/lua/v1/reference/dialogue.md) · [Dialogue Conditions & Actions](../api/lua/v1/reference/declarative-dialogue.md) |
| [Menus, Canvas UI & Sound](ui-canvas-and-media.md) | Open replay-safe choice menus and text prompts, draw custom Canvas UI panels, and trigger directional sound effects, item tints, and sprite lookups. | [State, Tasks & UI](../api/lua/v1/reference/state-tasks-presentation.md) · [Time, UI & Utilities](../api/lua/v1/reference/services-utility.md) |
| [Hooks, Save State & Co-op](native-hooks-and-events.md) | Subscribe to native gameplay events, expose cross-Mod hook chains via `ccb_hooks`, migrate saved state across versions, and keep scripts co-op deterministic. | [Game Events & Hooks](../api/lua/v1/hooks-reference.md) · [Hooks & Std Modules](../api/lua/v1/reference/native-hooks.md) |
| [Debug, Hot-Reload & Testing](debugging-and-testing.md) | Configure editor autocomplete, the in-game Lua console, and zero-restart hot reload, plus automated `ccb_headless` verification and replay tests. | [Quick Cheatsheet](../api/lua/v1/cheatsheet.md) · [Gameplay Services Overview](../api/lua/v1/reference/services.md) |

## Four Core Rules Before You Start

1. **Start with `local ccb = require("ccb")`**: That single import unlocks every content builder and live service in CCB. Each Mod runs inside its own isolated Lua 5.4 state, so globals and helper modules never clash with other active Mods. Add `require("ccb_hooks")` whenever you want cross-Mod hook chains.
2. **One `main.lua` is already a complete Mod**: CCB discovers any Mod folder containing `main.lua` (plus an optional `mod.lua` for metadata and dependencies). Legacy `modinfo.json`, `game.*` globals, and EOC chains are retired and unnecessary.
3. **Put static catalogs in `.data.lua` and live logic in `main.lua`**: Enable `ordered_data_files = true` in `mod.lua` to compile items, guns, armor, monsters, and tiles straight into CCB's binary data cache; register event callbacks, item use actions, turn timers, and choice menus in `main.lua`. Invalid fields fail closed at load time instead of half-loading broken entries.
4. **Check `handle:is_valid()` and `res.ok`**: Live characters, monsters, and item instances are referenced through generation-safe `GameHandle` tokens — verify `:is_valid()` before using one, and never persist handles in save tables. Most mutating service calls return a `CcbResult`, so guard them with `if not res.ok then return end`.

## How Tutorials, How-To Guides, and the API Reference Fit Together

- **Mod Tutorials**: This 20-chapter curriculum, designed to teach underlying engine rules while guiding you through complete playable features.
- **How-To Guides**: Short, focused task snippets and legacy migration notes collected under [Mod API Overview](../api/lua/v1/index.md#companion-guides).
- **Mod API Reference**: Generated and verified against CCB's `.d.lua` contracts, covering [Gameplay Services Overview](../api/lua/v1/reference/services.md), [Content Builders](../api/lua/v1/reference/content.md), [Game Events & Hooks](../api/lua/v1/hooks-reference.md), and the [A–Z Class & Function Index](../api/lua/v1/reference/class-index.md). Press `/` anytime to search any symbol or parameter.

## Complete Example Projects to Copy From

- **Minimal two-file Mod**: `examples/complete-lua-mod/` in the docs repository (`mod.lua` + `main.lua`).
- **Layered tutorial Mod**: `examples/lua-tutorial-mod/` (`mod.lua`, `*.data.lua`, custom item and recipe, saved counter, delayed task, and choice menu).
- **Full engine showcase Mod**: `data/mods/Lua_First_Example/` in the CCB source repository.

Ready to build? Open your editor and jump straight to **[10-Minute Quickstart](quickstart.md)**!
