---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: api.lua.v1.reference.services
title: Domain Services (ccb.services)
language: en
status: active
doc_type: generated-api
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
source_symbols:
- CcbPlatformV1
- ModDefinition
source_queries: []
source_fingerprint: 319bc9dc97be7e8e8782cebe3c1fbfb2a47a80571a14c49d66fe0f2ddc92a81f
authority: api-contract
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: true
generated_by: scripts/generate_lua_platform_v1_reference.py
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 98e575cb41147b0c0de408f623e7642ad79735121d74908eab4cf4b219be7b4e
prerequisites:
- api.lua.v1.index
depends_on: []
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: Generated from CCB Lua Platform v1 contracts; CCB contributors retain source attribution.
example_validation_ids: []
api_version: '1'
deprecated: false
deprecation_replacement: null
risk_group: lua-api
risk_level: high
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/api/lua/v1/reference/services/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/reference/services/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/api/lua/v1/reference/services/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/reference/services/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: data/lua/reference/ccb_platform_api_v1.json
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/reference/ccb_platform_api_v1.json
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28api.lua.v1.reference.services%29%3A+&body=Document+ID%3A+api.lua.v1.reference.services%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Domain Services (ccb.services)

Your day-to-day gameplay toolbox: 68 `ccb.services.*` sub-modules organized by job (HP, inventory, buffs, spawning, weather, orbits, and more), plus 22 top-level shortcut functions.

[Mod API Dictionary](../index.md) · [Cheatsheet](../cheatsheet.md) · [Game Events & Hooks](../hooks-reference.md) · [Overview](../overview.md) · [A–Z Index](class-index.md) · Tutorials: [Scripting & Domain Services](../../../../mods/scripting-and-services.md)

<!-- ccb-lua-api-v1-summary: total_classes=1494 total_functions=2098 volume_classes=505 volume_functions=929 -->
**Volumes:** [Entrypoint and Core Types](entrypoint-and-core.md) · [Content Definitions and Builders (ccb.content)](content.md) · [Runtime and Event Payloads (ccb.runtime)](runtime-and-events.md) · **Domain Services (ccb.services)** · [NPC Dialogue System (ccb.dialogue)](dialogue.md) · [State, Tasks, and Presentation](state-tasks-presentation.md) · [Complete Class, Function & A–Z Index](class-index.md)

> **Quick tip:** Most action calls return a `CcbResult` with `ok = true/false`. A few queries like `nearby` / `visible_monsters` return a plain list table when they succeed, and `{ ok = false, error = ... }` only when something goes wrong. See the [Return Value Guide](services-contracts.md).

## At a Glance

| Area | Sub-modules (functions) |
| --- | --- |
| Characters, Creatures & Survival | [<code>handles</code>](entrypoint-and-core.md#ccbhandlesapi) (1), [<code>characters</code>](#ccbcharactersapi) (60), [<code>creatures</code>](#ccbcreaturesapi) (17), [<code>monsters</code>](#ccbmonstersapi) (13), [<code>effects</code>](#ccbeffectsapi) (9), [<code>needs</code>](#ccbneedsapi) (32), [<code>wounds</code>](#ccbplatformwoundsapi) (11), [<code>vitamins</code>](#ccbvitaminsapi) (7), [<code>addictions</code>](#ccbaddictionsapi) (8), [<code>morale</code>](#ccbplatformmoraleapi) (2), [<code>mutations</code>](#ccbmutationsapi) (23), [<code>bionics</code>](#ccbplatformbionicsapi) (14), [<code>skills</code>](#ccbskillsapi) (10), [<code>proficiencies</code>](#ccbproficienciesapi) (12), [<code>activities</code>](#ccbplatformactivitiesapi) (20), [<code>progression</code>](#ccbplatformprogressionapi) (1), [<code>achievements</code>](#ccbplatformachievementsapi) (1), [<code>statistics</code>](#ccbstatisticsapi) (10) |
| Combat, Magic & Martial Arts | [<code>spells</code>](#ccbspellsapi) (31), [<code>martial_arts</code>](#ccbplatformmartialartsapi) (15), [<code>targeting</code>](#ccbtargetingapi) (10) |
| Items, Inventory & Crafting | [<code>inventory</code>](#ccbplatforminventoryapi) (2), [<code>items</code>](#ccbitemsapi) (29), [<code>item_categories</code>](#ccbitemcategoriesapi) (3), [<code>equipment</code>](#ccbequipmentapi) (4), [<code>crafting</code>](#ccbcraftingapi) (1), [<code>recipes</code>](#ccbplatformrecipesapi) (11), [<code>requirements</code>](#ccbrequirementsapi) (4), [<code>trade</code>](#ccbtradeapi) (7) |
| World, Overmap, Vehicles & Spawns | [<code>world</code>](#ccbworldapi) (25), [<code>map</code>](#ccbmapapi) (4), [<code>mapgen</code>](#ccbmapgenapi) (10), [<code>overmap</code>](#ccbovermapapi) (20), [<code>relocation</code>](#ccbrelocationapi) (12), [<code>vehicles</code>](#ccbvehiclesapi) (22), [<code>spawns</code>](#ccbspawnsapi) (9), [<code>hordes</code>](#ccbhordesapi) (17), [<code>weather</code>](#ccbweatherapi) (21), [<code>zones</code>](#ccbzonesapi) (12), [<code>camps</code>](#ccbcampsapi) (10), [<code>gameplay</code>](#ccbplatformgameplayapi) (0) |
| NPCs, Factions, Missions & Narrative | [<code>npcs</code>](#ccbnpcsapi) (55), [<code>factions</code>](#ccbfactionsapi) (15), [<code>followers</code>](#ccbfollowersapi) (3), [<code>missions</code>](#ccbmissionsapi) (21), [<code>interaction</code>](#ccbplatforminteractionapi) (4), [<code>lore</code>](#ccbplatformloreapi) (3), [<code>snippets</code>](#ccbplatformsnippetsapi) (9) |
| Space, Environment Models, Time & Math | [<code>space</code>](#ccbspaceapi) (9), [<code>environment_models</code>](#ccbenvironmentmodelsapi) (3), [<code>time</code>](#ccbtimeapi) (13), [<code>coords</code>](#ccbcoordsapi) (45), [<code>units</code>](#ccbunitsapi) (3), [<code>random</code>](#ccbplatformrandomapi) (10), [<code>constants</code>](#ccbconstantsapi) (1) |
| Platform, Registry, UI & Localization | [<code>registry</code>](#ccbregistryapi) (5), [<code>types</code>](#ccbtypesapi) (2), [<code>enums</code>](#ccbenumsapi) (5), [<code>serde</code>](#ccbserdeapi) (3), [<code>options</code>](#ccboptionsapi) (1), [<code>mods</code>](#ccbmodsapi) (2), [<code>safety</code>](#ccbsafetyapi) (1), [<code>native_events</code>](runtime-and-events.md#ccbplatformnativeeventsapi) (1), [<code>messages</code>](#ccbplatformmessagesapi) (4), [<code>text</code>](#ccbplatformtextapi) (1), [<code>sound</code>](#ccbplatformsoundapi) (6), [<code>tileset</code>](#ccbplatformtilesetapi) (2), [<code>variables</code>](#ccbvariablesapi) (19) |

## All `ccb.services` Sub-modules (68)

| Service | What it does | Functions | Type |
| --- | --- | --- | --- |
| <code>ccb.services.lore</code> | Track and query lore snippets the player knows | 3 | [<code>CcbPlatformLoreApi</code>](#ccbplatformloreapi) |
| <code>ccb.services.native_events</code> | Emit a native game event notification | 1 | [<code>CcbPlatformNativeEventsApi</code>](runtime-and-events.md#ccbplatformnativeeventsapi) |
| <code>ccb.services.snippets</code> | Look up, pick, and expand text snippets | 9 | [<code>CcbPlatformSnippetsApi</code>](#ccbplatformsnippetsapi) |
| <code>ccb.services.text</code> | Expand dynamic text for speakers, items, and context | 1 | [<code>CcbPlatformTextApi</code>](#ccbplatformtextapi) |
| <code>ccb.services.tileset</code> | Query limits or register custom tileset entries | 2 | [<code>CcbPlatformTilesetApi</code>](#ccbplatformtilesetapi) |
| <code>ccb.services.achievements</code> | Mark an achievement as completed | 1 | [<code>CcbPlatformAchievementsApi</code>](#ccbplatformachievementsapi) |
| <code>ccb.services.activities</code> | Queue actions like pickup, drop, read, or NPC jobs | 20 | [<code>CcbPlatformActivitiesApi</code>](#ccbplatformactivitiesapi) |
| <code>ccb.services.addictions</code> | Inspect and update character addictions and definitions | 8 | [<code>CcbAddictionsApi</code>](#ccbaddictionsapi) |
| <code>ccb.services.bionics</code> | List, install, remove, and toggle bionics (CBMs) | 14 | [<code>CcbPlatformBionicsApi</code>](#ccbplatformbionicsapi) |
| <code>ccb.services.camps</code> | Create and manage player basecamps, workers, and boards | 10 | [<code>CcbCampsApi</code>](#ccbcampsapi) |
| <code>ccb.services.characters</code> | Read and change character HP, damage, healing, and stats | 60 | [<code>CcbCharactersApi</code>](#ccbcharactersapi) |
| <code>ccb.services.constants</code> | Read a snapshot of game constants | 1 | [<code>CcbConstantsApi</code>](#ccbconstantsapi) |
| <code>ccb.services.coords</code> | Create and convert map points, lines, boxes, and areas | 45 | [<code>CcbCoordsApi</code>](#ccbcoordsapi) |
| <code>ccb.services.crafting</code> | Start crafting a given recipe for a character | 1 | [<code>CcbCraftingApi</code>](#ccbcraftingapi) |
| <code>ccb.services.creatures</code> | Find nearby creatures, check flags, and heal or hurt them | 17 | [<code>CcbCreaturesApi</code>](#ccbcreaturesapi) |
| <code>ccb.services.effects</code> | Add, query, adjust, and remove buffs and status effects | 9 | [<code>CcbEffectsApi</code>](#ccbeffectsapi) |
| <code>ccb.services.enums</code> | Inspect game enum types, allowed values, and notes | 5 | [<code>CcbEnumsApi</code>](#ccbenumsapi) |
| <code>ccb.services.factions</code> | Query and edit factions, members, reputation, and ties | 15 | [<code>CcbFactionsApi</code>](#ccbfactionsapi) |
| <code>ccb.services.followers</code> | List, add, or remove companion followers | 3 | [<code>CcbFollowersApi</code>](#ccbfollowersapi) |
| <code>ccb.services.handles</code> | Get the player's temporary handle (`GameHandle`) | 1 | [<code>CcbHandlesApi</code>](entrypoint-and-core.md#ccbhandlesapi) |
| <code>ccb.services.interaction</code> | Show confirm dialogs, menus, and text or number prompts | 4 | [<code>CcbPlatformInteractionApi</code>](#ccbplatforminteractionapi) |
| <code>ccb.services.hordes</code> | Query, spawn, and alert overmap hordes | 17 | [<code>CcbHordesApi</code>](#ccbhordesapi) |
| <code>ccb.services.inventory</code> | Check what a character is wielding or wearing | 2 | [<code>CcbPlatformInventoryApi</code>](#ccbplatforminventoryapi) |
| <code>ccb.services.items</code> | List, transfer, inspect, update, and activate items | 29 | [<code>CcbItemsApi</code>](#ccbitemsapi) |
| <code>ccb.services.item_categories</code> | Read or adjust spawn rates for item categories | 3 | [<code>CcbItemCategoriesApi</code>](#ccbitemcategoriesapi) |
| <code>ccb.services.martial_arts</code> | Browse, switch, and trigger martial arts and techniques | 15 | [<code>CcbPlatformMartialArtsApi</code>](#ccbplatformmartialartsapi) |
| <code>ccb.services.messages</code> | Post log messages and inspect recent message history | 4 | [<code>CcbPlatformMessagesApi</code>](#ccbplatformmessagesapi) |
| <code>ccb.services.missions</code> | Browse, reserve, assign, and update missions | 21 | [<code>CcbMissionsApi</code>](#ccbmissionsapi) |
| <code>ccb.services.mods</code> | Check which Mods are active in the current save | 2 | [<code>CcbModsApi</code>](#ccbmodsapi) |
| <code>ccb.services.morale</code> | Add or remove morale modifiers on a character | 2 | [<code>CcbPlatformMoraleApi</code>](#ccbplatformmoraleapi) |
| <code>ccb.services.mapgen</code> | Define, apply, or schedule map generation patches | 10 | [<code>CcbMapgenApi</code>](#ccbmapgenapi) |
| <code>ccb.services.map</code> | Inspect and edit local map tiles and traps | 4 | [<code>CcbMapApi</code>](#ccbmapapi) |
| <code>ccb.services.mutations</code> | Inspect and update character mutations and traits | 23 | [<code>CcbMutationsApi</code>](#ccbmutationsapi) |
| <code>ccb.services.needs</code> | Read and change hunger, thirst, calories, pain, and morale | 32 | [<code>CcbNeedsApi</code>](#ccbneedsapi) |
| <code>ccb.services.npcs</code> | Manage NPCs, orders, medical care, training, and dialogue | 55 | [<code>CcbNpcsApi</code>](#ccbnpcsapi) |
| <code>ccb.services.options</code> | Read current game option values | 1 | [<code>CcbOptionsApi</code>](#ccboptionsapi) |
| <code>ccb.services.overmap</code> | Search overmap tiles, nearest cities, and edit overmap data | 20 | [<code>CcbOvermapApi</code>](#ccbovermapapi) |
| <code>ccb.services.proficiencies</code> | Browse, grant, remove, or train character proficiencies | 12 | [<code>CcbProficienciesApi</code>](#ccbproficienciesapi) |
| <code>ccb.services.progression</code> | Grant a random missing progression unlock | 1 | [<code>CcbPlatformProgressionApi</code>](#ccbplatformprogressionapi) |
| <code>ccb.services.random</code> | Roll deterministic random numbers, chances, and samples | 10 | [<code>CcbPlatformRandomApi</code>](#ccbplatformrandomapi) |
| <code>ccb.services.recipes</code> | Browse recipes and teach or forget them for a character | 11 | [<code>CcbPlatformRecipesApi</code>](#ccbplatformrecipesapi) |
| <code>ccb.services.relocation</code> | Teleport characters or items and travel across maps | 12 | [<code>CcbRelocationApi</code>](#ccbrelocationapi) |
| <code>ccb.services.requirements</code> | Inspect crafting and construction requirement lists | 4 | [<code>CcbRequirementsApi</code>](#ccbrequirementsapi) |
| <code>ccb.services.registry</code> | Look up registered game content definitions and counts | 5 | [<code>CcbRegistryApi</code>](#ccbregistryapi) |
| <code>ccb.services.safety</code> | Read safety limits and state snapshots | 1 | [<code>CcbSafetyApi</code>](#ccbsafetyapi) |
| <code>ccb.services.serde</code> | Encode and decode simple Lua data for storage | 3 | [<code>CcbSerdeApi</code>](#ccbserdeapi) |
| <code>ccb.services.skills</code> | Read or change skill levels and grant practice | 10 | [<code>CcbSkillsApi</code>](#ccbskillsapi) |
| <code>ccb.services.sound</code> | Play sound effects, ambient audio, or world noises | 6 | [<code>CcbPlatformSoundApi</code>](#ccbplatformsoundapi) |
| <code>ccb.services.space</code> | Compute orbits, Moon position, transfers, radiation, and sight | 9 | [<code>CcbSpaceApi</code>](#ccbspaceapi) |
| <code>ccb.services.monsters</code> | Find nearby monsters, change HP, cast spells, or set attitude | 13 | [<code>CcbMonstersApi</code>](#ccbmonstersapi) |
| <code>ccb.services.spawns</code> | Spawn monsters, hallucinations, or NPCs from groups | 9 | [<code>CcbSpawnsApi</code>](#ccbspawnsapi) |
| <code>ccb.services.spells</code> | Browse, learn, level up, and cast spells | 31 | [<code>CcbSpellsApi</code>](#ccbspellsapi) |
| <code>ccb.services.statistics</code> | Inspect game stats, event logs, and scores | 10 | [<code>CcbStatisticsApi</code>](#ccbstatisticsapi) |
| <code>ccb.services.targeting</code> | Ask the player to pick a tile, direction, or area on the map | 10 | [<code>CcbTargetingApi</code>](#ccbtargetingapi) |
| <code>ccb.services.time</code> | Create durations, read the clock, and advance game time | 13 | [<code>CcbTimeApi</code>](#ccbtimeapi) |
| <code>ccb.services.trade</code> | Open trades, quote prices, and commit exchanges | 7 | [<code>CcbTradeApi</code>](#ccbtradeapi) |
| <code>ccb.services.types</code> | Build typed IDs for items, monsters, effects, and more | 2 | [<code>CcbTypesApi</code>](#ccbtypesapi) |
| <code>ccb.services.units</code> | Create and list weight, volume, and other game units | 3 | [<code>CcbUnitsApi</code>](#ccbunitsapi) |
| <code>ccb.services.variables</code> | Read and write global, character, or dialogue variables | 19 | [<code>CcbVariablesApi</code>](#ccbvariablesapi) |
| <code>ccb.services.vehicles</code> | Inspect vehicle parts and fuel, change speed, or toggle parts | 22 | [<code>CcbVehiclesApi</code>](#ccbvehiclesapi) |
| <code>ccb.services.vitamins</code> | Read and change character vitamin levels and definitions | 7 | [<code>CcbVitaminsApi</code>](#ccbvitaminsapi) |
| <code>ccb.services.environment_models</code> | Query ionosphere, troposphere, and low-Earth-orbit models | 3 | [<code>CcbEnvironmentModelsApi</code>](#ccbenvironmentmodelsapi) |
| <code>ccb.services.weather</code> | Check weather and forecasts, or override temp and wind | 21 | [<code>CcbWeatherApi</code>](#ccbweatherapi) |
| <code>ccb.services.wounds</code> | Inspect, add, or remove wounds and save thermal snapshots | 11 | [<code>CcbPlatformWoundsApi</code>](#ccbplatformwoundsapi) |
| <code>ccb.services.world</code> | Spawn items, check line of sight, light, fields, and objects | 25 | [<code>CcbWorldApi</code>](#ccbworldapi) |
| <code>ccb.services.zones</code> | Create, move, toggle, or delete map zones | 12 | [<code>CcbZonesApi</code>](#ccbzonesapi) |
| <code>ccb.services.gameplay</code> | Shortcuts for string, Mod, environment, and option queries | 0 | [<code>CcbPlatformGameplayApi</code>](#ccbplatformgameplayapi) |
| <code>ccb.services.equipment</code> | Wield, wear, unequip, or stow gear on a character | 4 | [<code>CcbEquipmentApi</code>](#ccbequipmentapi) |

## Top-level `ccb.services` shortcuts (22)

<code>ccb.services.activity_snapshot</code>, <code>ccb.services.bionics_snapshot</code>, <code>ccb.services.character_snapshot</code>, <code>ccb.services.current_tile_snapshot</code>, <code>ccb.services.diagnostic</code>, <code>ccb.services.effects_snapshot</code>, <code>ccb.services.equipment_snapshot</code>, <code>ccb.services.format</code>, <code>ccb.services.inventory_snapshot</code>, <code>ccb.services.item_contents_snapshot</code>, <code>ccb.services.message</code>, <code>ccb.services.missions_snapshot</code>, <code>ccb.services.movement_modes_snapshot</code>, <code>ccb.services.mutations_snapshot</code>, <code>ccb.services.nearby_creatures_snapshot</code>, <code>ccb.services.skills_snapshot</code>, <code>ccb.services.time_snapshot</code>, <code>ccb.services.translate</code>, <code>ccb.services.translate_plural</code>, <code>ccb.services.turn</code>, <code>ccb.services.turn_native_int</code>, <code>ccb.services.weather_snapshot</code>

## Types & Functions

### CcbPlatformServices

<!-- ccb-lua-class:CcbPlatformServices -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:16427</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16427)

Data structure for ccb platform services.

**Fields (68):**

| Field | Type | Description |
| --- | --- | --- |
| <code>lore</code> | <code>CcbPlatformLoreApi</code> | Configuration field for lore. |
| <code>native_events</code> | <code>CcbPlatformNativeEventsApi</code> | Configuration field for native events. |
| <code>snippets</code> | <code>CcbPlatformSnippetsApi</code> | Configuration field for snippets. |
| <code>text</code> | <code>CcbPlatformTextApi</code> | Configuration field for text. |
| <code>tileset</code> | <code>CcbPlatformTilesetApi</code> | Configuration field for tileset. |
| <code>achievements</code> | <code>CcbPlatformAchievementsApi</code> | Configuration field for achievements. |
| <code>activities</code> | <code>CcbPlatformActivitiesApi</code> | Configuration field for activities. |
| <code>addictions</code> | <code>CcbAddictionsApi</code> | Configuration field for addictions. |
| <code>bionics</code> | <code>CcbPlatformBionicsApi</code> | Configuration field for bionics. |
| <code>camps</code> | <code>CcbCampsApi</code> | Configuration field for camps. |
| <code>characters</code> | <code>CcbCharactersApi</code> | Configuration field for characters. |
| <code>constants</code> | <code>CcbConstantsApi</code> | Configuration field for constants. |
| <code>coords</code> | <code>CcbCoordsApi</code> | Configuration field for coords. |
| <code>crafting</code> | <code>CcbCraftingApi</code> | Configuration field for crafting. |
| <code>creatures</code> | <code>CcbCreaturesApi</code> | Configuration field for creatures. |
| <code>effects</code> | <code>CcbEffectsApi</code> | Configuration field for effects. |
| <code>enums</code> | <code>CcbEnumsApi</code> | Configuration field for enums. |
| <code>factions</code> | <code>CcbFactionsApi</code> | Configuration field for factions. |
| <code>followers</code> | <code>CcbFollowersApi</code> | Configuration field for followers. |
| <code>handles</code> | <code>CcbHandlesApi</code> | Handles are bound to the exact Platform Mod runtime owner as well as its runtime/world generations. |
| <code>interaction</code> | <code>CcbPlatformInteractionApi</code> | Configuration field for interaction. |
| <code>hordes</code> | <code>CcbHordesApi</code> | Configuration field for hordes. |
| <code>inventory</code> | <code>CcbPlatformInventoryApi</code> | Configuration field for inventory. |
| <code>items</code> | <code>CcbItemsApi</code> | Configuration field for items. |
| <code>item_categories</code> | <code>CcbItemCategoriesApi</code> | Runtime item-category spawn-rate service; distinct from content.ItemCategoryDefinition. |
| <code>martial_arts</code> | <code>CcbPlatformMartialArtsApi</code> | Configuration field for martial arts. |
| <code>messages</code> | <code>CcbPlatformMessagesApi</code> | Configuration field for messages. |
| <code>missions</code> | <code>CcbMissionsApi</code> | Configuration field for missions. |
| <code>mods</code> | <code>CcbModsApi</code> | Configuration field for mods. |
| <code>morale</code> | <code>CcbPlatformMoraleApi</code> | Configuration field for morale. |
| <code>mapgen</code> | <code>CcbMapgenApi</code> | Configuration field for mapgen. |
| <code>map</code> | <code>CcbMapApi</code> | Token-gated loaded map tile snapshots and edits. |
| <code>mutations</code> | <code>CcbMutationsApi</code> | Configuration field for mutations. |
| <code>needs</code> | <code>CcbNeedsApi</code> | Configuration field for needs. |
| <code>npcs</code> | <code>CcbNpcsApi</code> | Configuration field for npcs. |
| <code>options</code> | <code>CcbOptionsApi</code> | Configuration field for options. |
| <code>overmap</code> | <code>CcbOvermapApi</code> | Configuration field for overmap. |
| <code>proficiencies</code> | <code>CcbProficienciesApi</code> | Configuration field for proficiencies. |
| <code>progression</code> | <code>CcbPlatformProgressionApi</code> | Configuration field for progression. |
| <code>random</code> | <code>CcbPlatformRandomApi</code> | Configuration field for random. |
| <code>recipes</code> | <code>CcbPlatformRecipesApi</code> | Configuration field for recipes. |
| <code>relocation</code> | <code>CcbRelocationApi</code> | Configuration field for relocation. |
| <code>requirements</code> | <code>CcbRequirementsApi</code> | Configuration field for requirements. |
| <code>registry</code> | <code>CcbRegistryApi</code> | Read-only native definition registry. |
| <code>safety</code> | <code>CcbSafetyApi</code> | Configuration field for safety. |
| <code>serde</code> | <code>CcbSerdeApi</code> | Configuration field for serde. |
| <code>skills</code> | <code>CcbSkillsApi</code> | Configuration field for skills. |
| <code>sound</code> | <code>CcbPlatformSoundApi</code> | Configuration field for sound. |
| <code>space</code> | <code>CcbSpaceApi</code> | Configuration field for space. |
| <code>monsters</code> | <code>CcbMonstersApi</code> | Configuration field for monsters. |
| <code>spawns</code> | <code>CcbSpawnsApi</code> | Configuration field for spawns. |
| <code>spells</code> | <code>CcbSpellsApi</code> | Configuration field for spells. |
| <code>statistics</code> | <code>CcbStatisticsApi</code> | Configuration field for statistics. |
| <code>targeting</code> | <code>CcbTargetingApi</code> | Configuration field for targeting. |
| <code>time</code> | <code>CcbTimeApi</code> | Configuration field for time. |
| <code>trade</code> | <code>CcbTradeApi</code> | Configuration field for trade. |
| <code>types</code> | <code>CcbTypesApi</code> | Configuration field for types. |
| <code>units</code> | <code>CcbUnitsApi</code> | Configuration field for units. |
| <code>variables</code> | <code>CcbVariablesApi</code> | Configuration field for variables. |
| <code>vehicles</code> | <code>CcbVehiclesApi</code> | Configuration field for vehicles. |
| <code>vitamins</code> | <code>CcbVitaminsApi</code> | Configuration field for vitamins. |
| <code>environment_models</code> | <code>CcbEnvironmentModelsApi</code> | Configuration field for environment models. |
| <code>weather</code> | <code>CcbWeatherApi</code> | Configuration field for weather. |
| <code>wounds</code> | <code>CcbPlatformWoundsApi</code> | Configuration field for wounds. |
| <code>world</code> | <code>CcbWorldApi</code> | Configuration field for world. |
| <code>zones</code> | <code>CcbZonesApi</code> | Configuration field for zones. |
| <code>gameplay</code> | <code>CcbPlatformGameplayApi</code> | Configuration field for gameplay. |
| <code>equipment</code> | <code>CcbEquipmentApi</code> | Configuration field for equipment. |

**Functions & Methods (22):**

<!-- ccb-lua-function:CcbPlatformServices.activity_snapshot -->
#### `ccb.services.activity_snapshot(character, limit)` {#ccbplatformservices-activity_snapshot}

Perform the activity snapshot operation on `CcbPlatformServices`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character handle.
    - `limit` (`integer`, optional): Value for limit.
- **Returns**
    - `CcbResult`: result `value` is a detached bounded activity snapshot.

<!-- ccb-lua-function:CcbPlatformServices.bionics_snapshot -->
#### `ccb.services.bionics_snapshot(character, limit)` {#ccbplatformservices-bionics_snapshot}

Perform the bionics snapshot operation on `CcbPlatformServices`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character handle.
    - `limit` (`integer`, optional): Value for limit.
- **Returns**
    - `CcbResult`: result `value` is a detached bounded bionic list.

<!-- ccb-lua-function:CcbPlatformServices.character_snapshot -->
#### `ccb.services.character_snapshot(character)` {#ccbplatformservices-character_snapshot}

Perform the character snapshot operation on `CcbPlatformServices`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character handle; no implicit avatar is selected.
- **Returns**
    - `CcbResult`: result `value` is a detached CcbCharacterSnapshot.

<!-- ccb-lua-function:CcbPlatformServices.current_tile_snapshot -->
#### `ccb.services.current_tile_snapshot(character, field_limit)` {#ccbplatformservices-current_tile_snapshot}

Perform the current tile snapshot operation on `CcbPlatformServices`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character handle.
    - `field_limit` (`integer`, optional): Value for field limit.
- **Returns**
    - `CcbResult`: result `value` is a detached bounded tile snapshot.

<!-- ccb-lua-function:CcbPlatformServices.diagnostic -->
#### `ccb.services.diagnostic(text)` {#ccbplatformservices-diagnostic}

Report an explicit developer diagnostic through the native debug-message facility. Requires an active world callback; does not evaluate an expression or change gameplay state.

- **Parameters**
    - `text` (`string`, **required**): Diagnostic text, with no additional byte limit.
- **Returns**
    - Nothing (side-effect only)

<!-- ccb-lua-function:CcbPlatformServices.effects_snapshot -->
#### `ccb.services.effects_snapshot(character, limit)` {#ccbplatformservices-effects_snapshot}

Perform the effects snapshot operation on `CcbPlatformServices`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character handle.
    - `limit` (`integer`, optional): Value for limit.
- **Returns**
    - `CcbResult`: result `value` is a detached bounded effect list.

<!-- ccb-lua-function:CcbPlatformServices.equipment_snapshot -->
#### `ccb.services.equipment_snapshot(character, limit)` {#ccbplatformservices-equipment_snapshot}

Perform the equipment snapshot operation on `CcbPlatformServices`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character handle.
    - `limit` (`integer`, optional): Value for limit.
- **Returns**
    - `CcbResult`: result `value` is a detached bounded equipment snapshot.

<!-- ccb-lua-function:CcbPlatformServices.format -->
#### `ccb.services.format(text, arguments)` {#ccbplatformservices-format}

Format text with the game's native printf syntax, including positional %1$s arguments. Available after world_ready. Pass translated text from translate/translate_plural when needed. Arguments are a dense array; NUL text/strings, unsupported values and format mismatches raise errors.

- **Parameters**
    - `text` (`string`, **required**): Native printf format string.
    - `arguments` (`(string|number|boolean)[]`, **required**): Dense ordered arguments; use an empty array for no arguments.
- **Returns**
    - `string`

<!-- ccb-lua-function:CcbPlatformServices.inventory_snapshot -->
#### `ccb.services.inventory_snapshot(character, limit)` {#ccbplatformservices-inventory_snapshot}

Perform the inventory snapshot operation on `CcbPlatformServices`.

- **Parameters**
    - `limit` (`integer`, optional): Value for limit.
    - `character` (`GameHandle`, **required**): Exact live Character handle.
    - `limit` (`integer`, optional): Value for limit.
- **Returns**
    - `CcbResult`: result `value` is a detached CcbBoundedItemList.

<!-- ccb-lua-function:CcbPlatformServices.item_contents_snapshot -->
#### `ccb.services.item_contents_snapshot(character, item_handle, offset, limit)` {#ccbplatformservices-item_contents_snapshot}

Perform the item contents snapshot operation on `CcbPlatformServices`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character handle owning the searched inventory.
    - `item_handle` (`GameHandle`, **required**): Exact item handle owned by `character`; no UID search is performed.
    - `offset` (`integer`, optional): Non-negative bounded page offset.
    - `limit` (`integer`, optional): Positive bounded page size.
- **Returns**
    - `CcbResult`: result `value` is a detached bounded contents snapshot.

<!-- ccb-lua-function:CcbPlatformServices.message -->
#### `ccb.services.message(text)` {#ccbplatformservices-message}

Perform the message operation on `CcbPlatformServices`.

- **Parameters**
    - `text` (**required**): Value for text.
- **Returns**
    - Nothing (side-effect only)
- **Example** (Post a message to the log)

  ```lua
  local ccb = require("ccb")
  ccb.services.message("欢迎回来！现在是第 " .. tostring(ccb.services.turn()) .. " 回合。")
  ```

<!-- ccb-lua-function:CcbPlatformServices.missions_snapshot -->
#### `ccb.services.missions_snapshot(character, limit)` {#ccbplatformservices-missions_snapshot}

Perform the missions snapshot operation on `CcbPlatformServices`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character handle.
    - `limit` (`integer`, optional): Value for limit.
- **Returns**
    - `CcbResult`: result `value` is a detached bounded mission list.

<!-- ccb-lua-function:CcbPlatformServices.movement_modes_snapshot -->
#### `ccb.services.movement_modes_snapshot(character)` {#ccbplatformservices-movement_modes_snapshot}

Perform the movement modes snapshot operation on `CcbPlatformServices`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character handle.
- **Returns**
    - `CcbResult`: result `value` is a detached CcbMovementModesSnapshot.

<!-- ccb-lua-function:CcbPlatformServices.mutations_snapshot -->
#### `ccb.services.mutations_snapshot(character, limit)` {#ccbplatformservices-mutations_snapshot}

Perform the mutations snapshot operation on `CcbPlatformServices`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character handle.
    - `limit` (`integer`, optional): Value for limit.
- **Returns**
    - `CcbResult`: result `value` is a detached bounded mutation list.

<!-- ccb-lua-function:CcbPlatformServices.nearby_creatures_snapshot -->
#### `ccb.services.nearby_creatures_snapshot(character, radius, limit)` {#ccbplatformservices-nearby_creatures_snapshot}

Perform the nearby creatures snapshot operation on `CcbPlatformServices`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character handle used as the observer.
    - `radius` (`integer`, optional): Value for radius.
    - `limit` (`integer`, optional): Value for limit.
- **Returns**
    - `CcbResult`: result `value` is a detached bounded creature list.

<!-- ccb-lua-function:CcbPlatformServices.skills_snapshot -->
#### `ccb.services.skills_snapshot(character, limit)` {#ccbplatformservices-skills_snapshot}

Perform the skills snapshot operation on `CcbPlatformServices`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character handle.
    - `limit` (`integer`, optional): Value for limit.
- **Returns**
    - `CcbResult`: result `value` is a detached bounded skill list.

<!-- ccb-lua-function:CcbPlatformServices.time_snapshot -->
#### `ccb.services.time_snapshot()` {#ccbplatformservices-time_snapshot}

Perform the time snapshot operation on `CcbPlatformServices`.

- **Parameters**
    - None
- **Returns**
    - `CcbTimeSnapshot`

<!-- ccb-lua-function:CcbPlatformServices.translate -->
#### `ccb.services.translate(text, context)` {#ccbplatformservices-translate}

Translate runtime text using the current game language. Available after world_ready. Uses native translation-object semantics: empty text stays empty without a catalog lookup. Text and context accept embedded NUL and have no imposed byte limit. Context lookup uses C-string prefixes; without context, disabled localization preserves all source bytes. Missing translations return the native source text (or its C-string prefix). The lookup runs when called, so dialogue callbacks can compose separately translated fragments.

- **Parameters**
    - `text` (`string`, **required**): Literal source text for extraction.
    - `context` (`string`, optional): Literal disambiguation context.
- **Returns**
    - `string`
- **Example** (Translate text with context)

  ```lua
  local ccb = require("ccb")
  local text = ccb.services.translate("Charge complete")
  ```

<!-- ccb-lua-function:CcbPlatformServices.translate_plural -->
#### `ccb.services.translate_plural(singular, plural, count, context)` {#ccbplatformservices-translate_plural}

Translate runtime plural text using the native catalog's plural rules. Without a translation, count 1 selects singular; other counts select plural. Available after world_ready. Text/context must not contain NUL.

- **Parameters**
    - `singular` (`string`, **required**): Literal singular source text.
    - `plural` (`string`, **required**): Literal plural source text.
    - `count` (`integer`, **required**): Nonnegative and representable by the target's native size_t.
    - `context` (`string`, optional): Literal disambiguation context.
- **Returns**
    - `string`

<!-- ccb-lua-function:CcbPlatformServices.turn -->
#### `ccb.services.turn()` {#ccbplatformservices-turn}

Perform the turn operation on `CcbPlatformServices`.

- **Parameters**
    - None
- **Returns**
    - `integer`
- **Example** (Read the current turn number)

  ```lua
  local ccb = require("ccb")
  local now = ccb.services.turn()
  ```

<!-- ccb-lua-function:CcbPlatformServices.turn_native_int -->
#### `ccb.services.turn_native_int()` {#ccbplatformservices-turn_native_int}

Return the current turn using the native int conversion used by legacy effects.

- **Parameters**
    - None
- **Returns**
    - `integer`

<!-- ccb-lua-function:CcbPlatformServices.weather_snapshot -->
#### `ccb.services.weather_snapshot()` {#ccbplatformservices-weather_snapshot}

Perform the weather snapshot operation on `CcbPlatformServices`.

- **Parameters**
    - None
- **Returns**
    - `CcbWeatherSnapshot`

### CampBlueprintNeeds

<!-- ccb-lua-class:CampBlueprintNeeds -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:2039</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2039)

Data structure for camp blueprint needs.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>duration_moves?</code> | <code>integer</code> | Explicit build duration added to the root recipe duration. |
| <code>skills?</code> | <code>table&lt;string, integer&gt;</code> | Explicit skill levels merged with the root requirements. |
| <code>components?</code> | <code>RecipeComponentAlternative[][]</code> | Ordered groups of interchangeable components. |
| <code>tools?</code> | <code>RecipeToolAlternative[][]</code> | Ordered groups of interchangeable tools. |
| <code>qualities?</code> | <code>RequirementQualityAlternative[][]</code> | Ordered groups of interchangeable tool qualities. |

### CampBlueprintOptions

<!-- ccb-lua-class:CampBlueprintOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:2046</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2046)

Data structure for camp blueprint options.

**Fields (9):**

| Field | Type | Description |
| --- | --- | --- |
| <code>update</code> | <code>string</code> | Native update-mapgen ID applied by camp construction. |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | Name of the upgrade. |
| <code>resources?</code> | <code>string[]</code> | Item IDs available after completion. |
| <code>provides?</code> | <code>CampBlueprintToken[]</code> | Capabilities added by the upgrade. |
| <code>requires?</code> | <code>CampBlueprintToken[]</code> | Capabilities required before starting the upgrade. |
| <code>excludes?</code> | <code>CampBlueprintToken[]</code> | Capabilities that prevent this upgrade. |
| <code>parameter_labels?</code> | <code>table&lt;string, table&lt;string, string&#124;LocalizedText&gt;&gt;</code> | Labels by mapgen parameter and parameter value. |
| <code>needs?</code> | <code>CampBlueprintNeeds</code> | Explicit build requirements. Omit to allow native calculation. |
| <code>check_needs?</code> | <code>boolean</code> | Use native mapgen requirement calculation or validation; defaults to true. |

### CampBlueprintToken

<!-- ccb-lua-class:CampBlueprintToken -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:2035</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2035)

Data structure for camp blueprint token.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Native camp capability or upgrade ID. |
| <code>amount?</code> | <code>integer</code> | Positive contribution or required amount; defaults to one. |

### CampExpansionToken

<!-- ccb-lua-class:CampExpansionToken -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14138</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14138)

Data structure for camp expansion token.

**Fields (8):**

| Field | Type | Description |
| --- | --- | --- |
| <code>expansion_id</code> | <code>integer</code> | Stable Platform expansion identity; never reused. |
| <code>identity_generation</code> | <code>integer</code> | Retired when the expansion is removed, replaced, or its camp owner changes. |
| <code>runtime_generation</code> | <code>integer</code> | Runtime generation bound at issuance. |
| <code>world_generation</code> | <code>integer</code> | World generation bound at issuance. |
| <code>camp_stable_id</code> | <code>integer</code> | Stable owning camp identity. |
| <code>camp_identity_generation</code> | <code>integer</code> | Owning camp generation bound at issuance. |
| <code>owner_faction</code> | <code>string</code> | Stable faction id snapshot; owner changes stale the token. |
| <code>is_valid</code> | <code>fun(self: CampExpansionToken): boolean</code> | False after expansion/camp/owner/runtime/world retirement. |

### CampMigrationOptions

<!-- ccb-lua-class:CampMigrationOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:8093</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L8093)

Data structure for camp migration options.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>terrain</code> | <code>string</code> | Legacy overmap terrain that should have a camp. |
| <code>name</code> | <code>string&#124;LocalizedText</code> | Camp name without a context or plural. |
| <code>faction</code> | <code>string</code> | Owner of the migrated camp. |

### CampTaskToken

<!-- ccb-lua-class:CampTaskToken -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14273</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14273)

Data structure for camp task token.

**Fields (11):**

| Field | Type | Description |
| --- | --- | --- |
| <code>task_id</code> | <code>integer</code> | Stable persisted Platform task id. |
| <code>identity_generation</code> | <code>integer</code> | Task generation; terminal transitions retire the previous token. |
| <code>runtime_generation</code> | <code>integer</code> | Lua runtime generation bound to this token. |
| <code>world_generation</code> | <code>integer</code> | World generation bound to this token. |
| <code>camp_stable_id</code> | <code>integer</code> | Persisted camp identity bound to this token. |
| <code>camp_identity_generation</code> | <code>integer</code> | Camp identity generation bound to this token. |
| <code>manager_stable_id</code> | <code>integer</code> | Explicit manager Character identity. |
| <code>worker_stable_id</code> | <code>integer</code> | Explicit worker NPC identity. |
| <code>manager_identity_generation</code> | <code>integer</code> | Persisted manager identity generation, or zero for the avatar. |
| <code>worker_identity_generation</code> | <code>integer</code> | Persisted worker identity generation. |
| <code>is_valid</code> | <code>fun(self: CampTaskToken): boolean</code> | False after runtime/world/camp/actor/task retirement. |

### CcbAchievementQueryOptions

<!-- ccb-lua-class:CcbAchievementQueryOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:18708</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18708)

Data structure for ccb achievement query options.

**Fields (7):**

| Field | Type | Description |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | Non-negative page offset. |
| <code>limit?</code> | <code>integer</code> | Bounded page limit. |
| <code>query?</code> | <code>string</code> | Optional substring filter. |
| <code>conduct?</code> | <code>boolean</code> | Filter conduct achievements. |
| <code>manually_given?</code> | <code>boolean</code> | Filter manually-given achievements. |
| <code>completion?</code> | <code>string</code> | Filter completion status. |
| <code>valid?</code> | <code>boolean</code> | Filter valid achievements. |

### CcbAchievementsApi

<!-- ccb-lua-class:CcbAchievementsApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:18717</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18717)

Data structure for ccb achievements api.

**Functions & Methods (7):**

<!-- ccb-lua-function:CcbAchievementsApi.definition -->
#### `CcbAchievementsApi.definition(id)` {#ccbachievementsapi-definition}

Perform the definition operation on `CcbAchievementsApi`.

- **Parameters**
    - `id` (`GameId`, **required**): GameId&lt;achievement&gt;.
- **Returns**
    - `table`: Detached achievement definition snapshot.

<!-- ccb-lua-function:CcbAchievementsApi.definitions -->
#### `CcbAchievementsApi.definitions(options)` {#ccbachievementsapi-definitions}

Perform the definitions operation on `CcbAchievementsApi`.

- **Parameters**
    - `options` (`CcbAchievementQueryOptions`, optional): Value for options.
- **Returns**
    - `table`: Detached bounded page of achievement definitions.

<!-- ccb-lua-function:CcbAchievementsApi.get -->
#### `CcbAchievementsApi.get(id)` {#ccbachievementsapi-get}

Perform the get operation on `CcbAchievementsApi`.

- **Parameters**
    - `id` (`GameId`, **required**): GameId&lt;achievement&gt;.
- **Returns**
    - `CcbResult`: result `value` is a detached live achievement state snapshot.

<!-- ccb-lua-function:CcbAchievementsApi.list -->
#### `CcbAchievementsApi.list(options)` {#ccbachievementsapi-list}

Perform the list operation on `CcbAchievementsApi`.

- **Parameters**
    - `options` (`CcbAchievementQueryOptions`, optional): Value for options.
- **Returns**
    - `CcbResult`: result `value` is a bounded page of live achievement state snapshots.

<!-- ccb-lua-function:CcbAchievementsApi.report -->
#### `CcbAchievementsApi.report(id, completion)` {#ccbachievementsapi-report}

Perform the report operation on `CcbAchievementsApi`.

- **Parameters**
    - `id` (`GameId`, **required**): GameId&lt;achievement&gt;.
    - `completion` (`string`, **required**): Completion status reported for a manual achievement.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbAchievementsApi.reset -->
#### `CcbAchievementsApi.reset(id)` {#ccbachievementsapi-reset}

Perform the reset operation on `CcbAchievementsApi`.

- **Parameters**
    - `id` (`GameId`, **required**): GameId&lt;achievement&gt;.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbAchievementsApi.set_enabled -->
#### `CcbAchievementsApi.set_enabled(enabled)` {#ccbachievementsapi-set_enabled}

Perform the set enabled operation on `CcbAchievementsApi`.

- **Parameters**
    - `enabled` (`boolean`, **required**): Enable or disable achievement tracking.
- **Returns**
    - `CcbResult`

### CcbAddictionQueryOptions

<!-- ccb-lua-class:CcbAddictionQueryOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:16220</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16220)

Data structure for ccb addiction query options.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | Non-negative page offset. |
| <code>limit?</code> | <code>integer</code> | Bounded page limit. |
| <code>query?</code> | <code>string</code> | Optional substring filter. |

### CcbAddictionSetAdjustments

<!-- ccb-lua-class:CcbAddictionSetAdjustments -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:16225</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16225)

Data structure for ccb addiction set adjustments.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>intensity?</code> | <code>integer</code> | Target addiction intensity. |
| <code>sated?</code> | <code>integer</code> | Target sated duration/ticks. |

### CcbAddictionsApi

<!-- ccb-lua-class:CcbAddictionsApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:16229</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16229)

Data structure for ccb addictions api.

**Functions & Methods (8):**

<!-- ccb-lua-function:CcbAddictionsApi.definition -->
#### `CcbAddictionsApi.definition(id)` {#ccbaddictionsapi-definition}

Perform the definition operation on `CcbAddictionsApi`.

- **Parameters**
    - `id` (`GameId`, **required**): GameId&lt;addiction&gt;.
- **Returns**
    - `table`: Detached addiction definition snapshot.

<!-- ccb-lua-function:CcbAddictionsApi.definitions -->
#### `CcbAddictionsApi.definitions(options)` {#ccbaddictionsapi-definitions}

Perform the definitions operation on `CcbAddictionsApi`.

- **Parameters**
    - `options` (`CcbAddictionQueryOptions`, optional): Value for options.
- **Returns**
    - `table`: Detached bounded page of registered addiction definitions.

<!-- ccb-lua-function:CcbAddictionsApi.expose -->
#### `CcbAddictionsApi.expose(character, id, strength)` {#ccbaddictionsapi-expose}

Perform the expose operation on `CcbAddictionsApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character handle.
    - `id` (`GameId`, **required**): GameId&lt;addiction&gt;.
    - `strength` (`integer`, **required**): Exposure strength.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbAddictionsApi.get -->
#### `CcbAddictionsApi.get(character, id)` {#ccbaddictionsapi-get}

Perform the get operation on `CcbAddictionsApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character handle.
    - `id` (`GameId`, **required**): GameId&lt;addiction&gt;.
- **Returns**
    - `CcbResult`: result `value` is a detached addiction state snapshot.

<!-- ccb-lua-function:CcbAddictionsApi.list -->
#### `CcbAddictionsApi.list(character, options)` {#ccbaddictionsapi-list}

Perform the list operation on `CcbAddictionsApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character handle.
    - `options` (`CcbAddictionQueryOptions`, optional): Value for options.
- **Returns**
    - `CcbResult`: result `value` is a bounded page of active addiction snapshots.

<!-- ccb-lua-function:CcbAddictionsApi.remove -->
#### `CcbAddictionsApi.remove(character, id)` {#ccbaddictionsapi-remove}

Perform the remove operation on `CcbAddictionsApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character handle.
    - `id` (`GameId`, **required**): GameId&lt;addiction&gt;.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbAddictionsApi.run_effect -->
#### `CcbAddictionsApi.run_effect(character, id)` {#ccbaddictionsapi-run_effect}

Perform the run effect operation on `CcbAddictionsApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character handle.
    - `id` (`GameId`, **required**): GameId&lt;addiction&gt;.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbAddictionsApi.set -->
#### `CcbAddictionsApi.set(character, id, adjustments)` {#ccbaddictionsapi-set}

Perform the set operation on `CcbAddictionsApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character handle.
    - `id` (`GameId`, **required**): GameId&lt;addiction&gt;.
    - `adjustments` (`CcbAddictionSetAdjustments`, **required**): Value for adjustments.
- **Returns**
    - `CcbResult`

### CcbAvatarTeleportOptions

<!-- ccb-lua-class:CcbAvatarTeleportOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15347</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15347)

Data structure for ccb avatar teleport options.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>force?</code> | <code>boolean</code> | Native `force` policy: select a nearby passable tile for solid destinations and allow telefrag damage. |
| <code>force_safe?</code> | <code>boolean</code> | Native `force_safe` policy: select nearby passable/unoccupied destinations instead of telefragging. |

### CcbAvatarTeleportResult

<!-- ccb-lua-class:CcbAvatarTeleportResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15359</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15359) · **Inherits:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

Data structure for ccb avatar teleport result.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>value?</code> | <code>CcbAvatarTeleportValue</code> | Present when the request was well-formed and the exact Avatar handle resolved. |
| <code>error?</code> | <code>CcbPlatformResultError</code> | Present for unsupported/invalid handles; malformed options or non-absolute coordinates raise a Lua error. |

### CcbAvatarTeleportValue

<!-- ccb-lua-class:CcbAvatarTeleportValue -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15351</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15351)

Data structure for ccb avatar teleport value.

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>accepted</code> | <code>boolean</code> | Native `teleport_to_point` return value; false means the teleport was not accepted, though native prechecks can still unboard the Avatar. |
| <code>changed</code> | <code>boolean</code> | True when native accepted the operation or the Avatar position/vehicle-boarded state changed; force fallback can end at the source square. |
| <code>scope</code> | <code>&#x27;avatar&#x27;</code> | Configuration field for scope. |
| <code>handle</code> | <code>GameHandle</code> | Current exact Avatar handle after the attempt. |
| <code>position</code> | <code>TripointCoord</code> | Current absolute map-square position after the attempt. |
| <code>overmap_terrain</code> | <code>TripointCoord</code> | Absolute overmap-terrain position derived from the current map-square position. |

### CcbBionicConfigureOptions

<!-- ccb-lua-class:CcbBionicConfigureOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:19674</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19674)

Data structure for ccb bionic configure options.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>auto_shutdown?</code> | <code>boolean</code> | Whether the bionic shuts down automatically at low power. |
| <code>safe_fuel_threshold?</code> | <code>number</code> | Safe fuel threshold percentage. |
| <code>show_sprite?</code> | <code>boolean</code> | Whether to render the bionic sprite. |

### CcbBionicDefinition

<!-- ccb-lua-class:CcbBionicDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:19048</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19048)

Bionic definition field shape confirmed by current migration sources. Other snapshot fields are not declared here until their Lua contract is audited.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>name</code> | <code>string</code> | Localized display name. |

### CcbBionicDefinitionQueryOptions

<!-- ccb-lua-class:CcbBionicDefinitionQueryOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:19669</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19669)

Data structure for ccb bionic definition query options.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | Non-negative page offset. |
| <code>limit?</code> | <code>integer</code> | Bounded page limit. |
| <code>query?</code> | <code>string</code> | Optional substring filter. |

### CcbBionicsApi

<!-- ccb-lua-class:CcbBionicsApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:19051</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19051)

Data structure for ccb bionics api.

**Functions & Methods (5):**

<!-- ccb-lua-function:CcbBionicsApi.definition -->
#### `CcbBionicsApi.definition(bionic)` {#ccbbionicsapi-definition}

Perform the definition operation on `CcbBionicsApi`.

- **Parameters**
    - `bionic` (`GameId`, **required**): GameId&lt;bionic&gt;.
- **Returns**
    - `CcbBionicDefinition`: detached definition snapshot.

<!-- ccb-lua-function:CcbBionicsApi.grant -->
#### `CcbBionicsApi.grant(character, bionic)` {#ccbbionicsapi-grant}

Grant directly through native Character rules, including storage capacity and duplicates.

- **Parameters**
    - `character` (`GameHandle`, **required**): Value for character.
    - `bionic` (`GameId`, **required**): GameId&lt;bionic&gt;.
- **Returns**
    - `CcbResult`: result `value` contains changed, uid and count.

<!-- ccb-lua-function:CcbBionicsApi.has -->
#### `CcbBionicsApi.has(character, bionic)` {#ccbbionicsapi-has}

Query one concrete bionic type; ANY is not a bionic GameId.

- **Parameters**
    - `character` (`GameHandle`, **required**): Value for character.
    - `bionic` (`GameId`, **required**): GameId&lt;bionic&gt;.
- **Returns**
    - `CcbResult`: result `value` is boolean.

<!-- ccb-lua-function:CcbBionicsApi.remove_type -->
#### `CcbBionicsApi.remove_type(character, bionic)` {#ccbbionicsapi-remove_type}

Remove the first matching native instance; absent types are harmless.

- **Parameters**
    - `character` (`GameHandle`, **required**): Value for character.
    - `bionic` (`GameId`, **required**): GameId&lt;bionic&gt;.
- **Returns**
    - `CcbResult`: result `value` contains changed and count.

<!-- ccb-lua-function:CcbBionicsApi.summary -->
#### `CcbBionicsApi.summary(character)` {#ccbbionicsapi-summary}

Inspect native installed count, stored power, maximum power and capacity independently.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact avatar or NPC handle.
- **Returns**
    - `CcbResult`: result `value` contains installed_count, power, maximum_power and has_capacity.

### CcbBodyPartIdResult

<!-- ccb-lua-class:CcbBodyPartIdResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14578</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14578) · **Inherits:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

by the same generation-safe native layer used by `ccb.services.characters`.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>value</code> | <code>GameId&#124;nil</code> | Anatomy-weighted selected body part; present on success. |

### CcbBodyPartsResult

<!-- ccb-lua-class:CcbBodyPartsResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14581</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14581) · **Inherits:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

Data structure for ccb body parts result.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>value</code> | <code>GameId[]&#124;nil</code> | Complete body-part IDs in native anatomy order; present on success. |

### CcbBoundedItemList

<!-- ccb-lua-class:CcbBoundedItemList -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:20480</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20480)

Data structure for ccb bounded item list.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>items</code> | <code>table</code> | Mapping table for items. |
| <code>total</code> | <code>integer</code> | Numeric value for total. |
| <code>returned</code> | <code>integer</code> | Numeric value for returned. |
| <code>limit</code> | <code>integer</code> | Numeric value for limit. |
| <code>truncated</code> | <code>boolean</code> | Boolean flag for truncated. |

### CcbCampCreateOptions

<!-- ccb-lua-class:CcbCampCreateOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14517</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14517)

Data structure for ccb camp create options.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>type</code> | <code>string</code> | Valid Platform camp type used to initialize the camp's base domain. |

### CcbCampExpansionDirection

<!-- ccb-lua-class:CcbCampExpansionDirection -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14402</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14402)

Data structure for ccb camp expansion direction.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>x</code> | <code>integer</code> | Relative OMT x direction in -1..1. |
| <code>y</code> | <code>integer</code> | Relative OMT y direction in -1..1. |

### CcbCampExpansionPage

<!-- ccb-lua-class:CcbCampExpansionPage -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14423</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14423)

Data structure for ccb camp expansion page.

**Fields (8):**

| Field | Type | Description |
| --- | --- | --- |
| <code>camp</code> | <code>GameHandle</code> | Exact owning camp handle. |
| <code>items</code> | <code>CcbCampExpansionSnapshot[]</code> | Bounded expansion snapshots ordered by stable id. |
| <code>total</code> | <code>integer</code> | Total current expansions for this exact camp. |
| <code>offset</code> | <code>integer</code> | Explicit page offset. |
| <code>limit</code> | <code>integer</code> | Effective bounded page limit. |
| <code>returned</code> | <code>integer</code> | Number of snapshots in this page. |
| <code>complete</code> | <code>boolean</code> | True only when all expansions were returned. |
| <code>truncated</code> | <code>boolean</code> | True when the explicit page limit capped the result. |

### CcbCampExpansionPageOptions

<!-- ccb-lua-class:CcbCampExpansionPageOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14419</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14419)

Data structure for ccb camp expansion page options.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | Explicit page offset, from 0 through 1000000. |
| <code>limit?</code> | <code>integer</code> | Maximum returned expansions, from 0 through 256. |

### CcbCampExpansionSnapshot

<!-- ccb-lua-class:CcbCampExpansionSnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14406</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14406)

Data structure for ccb camp expansion snapshot.

**Fields (11):**

| Field | Type | Description |
| --- | --- | --- |
| <code>token</code> | <code>CampExpansionToken</code> | Exact expansion token. |
| <code>expansion_id</code> | <code>integer</code> | Stable expansion identity. |
| <code>identity_generation</code> | <code>integer</code> | Current expansion generation. |
| <code>camp</code> | <code>GameHandle</code> | Exact owning camp handle. |
| <code>camp_stable_id</code> | <code>integer</code> | Stable owning camp identity. |
| <code>direction</code> | <code>CcbCampExpansionDirection</code> | Detached relative direction. |
| <code>position</code> | <code>TripointCoord</code> | Absolute OMT position. |
| <code>type</code> | <code>string</code> | Stable Platform expansion type. |
| <code>name</code> | <code>string</code> | Detached expansion name. |
| <code>owner?</code> | <code>GameId</code> | Faction owner snapshot. |
| <code>work_in_progress</code> | <code>boolean</code> | True when legacy/native expansion work occupies this identity. |

### CcbCampExpansionsApi

<!-- ccb-lua-class:CcbCampExpansionsApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14433</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14433)

Data structure for ccb camp expansions api.

**Functions & Methods (4):**

<!-- ccb-lua-function:CcbCampExpansionsApi.create -->
#### `CcbCampExpansionsApi.create(camp, manager, position, type, name)` {#ccbcampexpansionsapi-create}

Perform the create operation on `CcbCampExpansionsApi`.

- **Parameters**
    - `camp` (`GameHandle`, **required**): Exact live camp handle.
    - `manager` (`GameHandle`, **required**): Exact live avatar or NPC Character authorized for the camp.
    - `position` (`TripointCoord`, **required**): Explicit absolute OMT expansion position in the camp domain.
    - `type` (`string`, **required**): Valid Platform camp expansion type.
    - `name` (`string`, **required**): Bounded detached expansion name.
- **Returns**
    - `CcbResult`: result `value` is a CcbCampExpansionSnapshot with a stable token.

<!-- ccb-lua-function:CcbCampExpansionsApi.get -->
#### `CcbCampExpansionsApi.get(camp, manager, token)` {#ccbcampexpansionsapi-get}

Perform the get operation on `CcbCampExpansionsApi`.

- **Parameters**
    - `camp` (`GameHandle`, **required**): Exact live camp handle.
    - `manager` (`GameHandle`, **required**): Exact live avatar or NPC Character authorized for the camp.
    - `token` (`CampExpansionToken`, **required**): Exact token for this camp and owner generation.
- **Returns**
    - `CcbResult`: result `value` is a detached CcbCampExpansionSnapshot.

<!-- ccb-lua-function:CcbCampExpansionsApi.list -->
#### `CcbCampExpansionsApi.list(camp, manager, options)` {#ccbcampexpansionsapi-list}

Perform the list operation on `CcbCampExpansionsApi`.

- **Parameters**
    - `camp` (`GameHandle`, **required**): Exact live camp handle.
    - `manager` (`GameHandle`, **required**): Exact live avatar or NPC Character authorized for the camp.
    - `options` (`CcbCampExpansionPageOptions`, optional): Value for options.
- **Returns**
    - `CcbResult`: result `value` is a bounded CcbCampExpansionPage.

<!-- ccb-lua-function:CcbCampExpansionsApi.remove -->
#### `CcbCampExpansionsApi.remove(camp, manager, token)` {#ccbcampexpansionsapi-remove}

Perform the remove operation on `CcbCampExpansionsApi`.

- **Parameters**
    - `camp` (`GameHandle`, **required**): Exact live camp handle.
    - `manager` (`GameHandle`, **required**): Exact live avatar or NPC Character authorized for the camp.
    - `token` (`CampExpansionToken`, **required**): Exact token for this camp and owner generation.
- **Returns**
    - `CcbResult`: result `value` contains the retired expansion identity.

### CcbCampFoodApi

<!-- ccb-lua-class:CcbCampFoodApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14123</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14123)

Data structure for ccb camp food api.

**Functions & Methods (2):**

<!-- ccb-lua-function:CcbCampFoodApi.add -->
#### `CcbCampFoodApi.add(camp, manager, kcal)` {#ccbcampfoodapi-add}

Perform the add operation on `CcbCampFoodApi`.

- **Parameters**
    - `camp` (`GameHandle`, **required**): Exact live camp handle.
    - `manager` (`GameHandle`, **required**): Exact live avatar or NPC Character authorized for the camp.
    - `kcal` (`integer`, **required**): Positive bounded calorie quantity.
- **Returns**
    - `CcbResult`: result `value` is a CcbCampFoodMutation.

<!-- ccb-lua-function:CcbCampFoodApi.consume -->
#### `CcbCampFoodApi.consume(camp, manager, kcal)` {#ccbcampfoodapi-consume}

Perform the consume operation on `CcbCampFoodApi`.

- **Parameters**
    - `camp` (`GameHandle`, **required**): Exact live camp handle.
    - `manager` (`GameHandle`, **required**): Exact live avatar or NPC Character authorized for the camp.
    - `kcal` (`integer`, **required**): Positive bounded calorie quantity.
- **Returns**
    - `CcbResult`: result `value` is a CcbCampFoodMutation.

### CcbCampFoodMutation

<!-- ccb-lua-class:CcbCampFoodMutation -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14114</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14114)

Data structure for ccb camp food mutation.

**Fields (7):**

| Field | Type | Description |
| --- | --- | --- |
| <code>camp</code> | <code>GameHandle</code> | Exact camp handle used for the mutation. |
| <code>before_kcal</code> | <code>integer</code> | Food supply before the operation. |
| <code>after_kcal</code> | <code>integer</code> | Food supply after the operation. |
| <code>amount_kcal</code> | <code>integer</code> | Applied bounded quantity. |
| <code>added</code> | <code>boolean</code> | True for an add operation. |
| <code>consumed</code> | <code>boolean</code> | True for a consume operation. |
| <code>changed</code> | <code>boolean</code> | Whether the native calorie value changed. |

### CcbCampFoodSnapshot

<!-- ccb-lua-class:CcbCampFoodSnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14069</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14069)

Data structure for ccb camp food snapshot.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>kcal</code> | <code>integer</code> | Current owner-faction food supply in kilocalories. |
| <code>consumes_food</code> | <code>boolean</code> | Whether the owner has a finite consumable food supply. |

### CcbCampInventoryApi

<!-- ccb-lua-class:CcbCampInventoryApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14476</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14476)

Data structure for ccb camp inventory api.

**Functions & Methods (1):**

<!-- ccb-lua-function:CcbCampInventoryApi.storage_tiles -->
#### `CcbCampInventoryApi.storage_tiles(camp, manager, options)` {#ccbcampinventoryapi-storage_tiles}

Perform the storage tiles operation on `CcbCampInventoryApi`.

- **Parameters**
    - `camp` (`GameHandle`, **required**): Exact live camp handle.
    - `manager` (`GameHandle`, **required**): Exact live avatar or NPC Character authorized for the camp.
    - `options` (`table<string, integer>`, optional): Bounded `offset` and `limit`.
- **Returns**
    - `CcbResult`: result `value` is a CcbCampStorageTilePage; call services.items.page for live items.

### CcbCampListOptions

<!-- ccb-lua-class:CcbCampListOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14485</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14485)

Data structure for ccb camp list options.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>radius_omt?</code> | <code>integer</code> | Explicit query radius around the supplied absolute OMT center, from 0 through 360. |
| <code>limit?</code> | <code>integer</code> | Maximum returned snapshots, from 0 through 256. |

### CcbCampListPage

<!-- ccb-lua-class:CcbCampListPage -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14501</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14501)

Data structure for ccb camp list page.

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>items</code> | <code>CcbCampSnapshot[]</code> | Bounded explicit-center query results. |
| <code>center</code> | <code>TripointCoord</code> | Absolute overmap-terrain query center. |
| <code>radius_omt</code> | <code>integer</code> | Effective query radius. |
| <code>returned</code> | <code>integer</code> | Number of snapshots in this page. |
| <code>limit</code> | <code>integer</code> | Effective page limit. |
| <code>complete</code> | <code>boolean</code> | True only when the explicit query was not capped by limit. |

### CcbCampRecipeEscrowItemSnapshot

<!-- ccb-lua-class:CcbCampRecipeEscrowItemSnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14249</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14249)

Data structure for ccb camp recipe escrow item snapshot.

**Fields (8):**

| Field | Type | Description |
| --- | --- | --- |
| <code>uid</code> | <code>integer</code> | Stable Item UID; display-only and never a lookup key. |
| <code>identity_generation</code> | <code>integer</code> | Item identity generation captured at staging. |
| <code>charges</code> | <code>integer</code> | Exact detached charge count. |
| <code>tool</code> | <code>boolean</code> | Whether this value is retained as a non-consumable tool. |
| <code>valid</code> | <code>boolean</code> | Whether the serialized detached value passed snapshot decoding. |
| <code>item?</code> | <code>table&lt;string, any&gt;</code> | Bounded detached Item snapshot when valid. |
| <code>error?</code> | <code>string</code> | Diagnostic when the detached value is invalid. |
| <code>source_holder</code> | <code>CcbCampRecipeHolderSnapshot</code> | Original explicit holder identity. |

### CcbCampRecipeEscrowPage

<!-- ccb-lua-class:CcbCampRecipeEscrowPage -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14259</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14259)

Data structure for ccb camp recipe escrow page.

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>items</code> | <code>CcbCampRecipeEscrowItemSnapshot[]</code> | Dense bounded detached recipe/upgrade escrow values. |
| <code>total</code> | <code>integer</code> | Number of values in the task-owned escrow. |
| <code>returned</code> | <code>integer</code> | Number of values returned in this page. |
| <code>limit</code> | <code>integer</code> | Fixed bounded escrow page limit. |
| <code>complete</code> | <code>boolean</code> | Always true for the bounded task escrow snapshot. |
| <code>truncated</code> | <code>boolean</code> | Always false when the escrow bound is respected. |

### CcbCampRecipeHolder

<!-- ccb-lua-class:CcbCampRecipeHolder -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14163</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14163)

Data structure for ccb camp recipe holder.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>kind</code> | <code>&#x27;character&#x27;</code> | Exact holder kind accepted by recipe_work and upgrade_work. |
| <code>character</code> | <code>GameHandle</code> | Exact avatar or NPC Character handle owning the slot. |
| <code>slot</code> | <code>&#x27;inventory&#x27;&#124;&#x27;worn&#x27;&#124;&#x27;wielded&#x27;</code> | Explicit Character slot; no current-item fallback. |

### CcbCampRecipeHolderSnapshot

<!-- ccb-lua-class:CcbCampRecipeHolderSnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14243</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14243)

Data structure for ccb camp recipe holder snapshot.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>kind</code> | <code>&#x27;character&#x27;</code> | Configuration field for kind. |
| <code>character_id</code> | <code>integer</code> | Stable Character id recorded in the task descriptor. |
| <code>identity_generation</code> | <code>integer</code> | Character identity generation recorded at binding time. |
| <code>slot</code> | <code>&#x27;inventory&#x27;&#124;&#x27;worn&#x27;&#124;&#x27;wielded&#x27;</code> | Configuration field for slot. |

### CcbCampRecipeItemRequest

<!-- ccb-lua-class:CcbCampRecipeItemRequest -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14237</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14237)

Data structure for ccb camp recipe item request.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>item</code> | <code>GameHandle</code> | Exact generation-safe Item handle to escrow. |
| <code>source_holder</code> | <code>CcbCampRecipeHolder</code> | Exact holder containing `item` at start. |
| <code>quantity</code> | <code>integer</code> | Exact whole-item or charge quantity. |
| <code>tool</code> | <code>boolean</code> | True only for a complete owning tool Item; tools remain escrowed until claim. |

### CcbCampRecipeWorkDescriptor

<!-- ccb-lua-class:CcbCampRecipeWorkDescriptor -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14168</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14168)

Data structure for ccb camp recipe work descriptor.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>recipe_id</code> | <code>GameId</code> | GameId&lt;recipe&gt; concrete craftable recipe. |
| <code>batch</code> | <code>integer</code> | Positive bounded recipe batch. |
| <code>duration_turns</code> | <code>integer</code> | Positive bounded duration matching the authoritative recipe. |
| <code>source_holders</code> | <code>CcbCampRecipeHolder[]</code> | Dense explicit source-holder descriptors. |
| <code>destination_holder</code> | <code>CcbCampRecipeHolder</code> | Explicit Character inventory holder for outputs. |

### CcbCampRecipeWorkSnapshot

<!-- ccb-lua-class:CcbCampRecipeWorkSnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14205</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14205)

Data structure for ccb camp recipe work snapshot.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>recipe_id</code> | <code>GameId</code> | GameId&lt;recipe&gt; recorded concrete recipe id. |
| <code>batch</code> | <code>integer</code> | Persisted recipe batch. |
| <code>duration_turns</code> | <code>integer</code> | Persisted authoritative duration. |
| <code>source_holders</code> | <code>CcbCampRecipeHolderSnapshot[]</code> | Detached source-holder identities. |
| <code>destination_holder</code> | <code>CcbCampRecipeHolderSnapshot</code> | Detached output-holder identity. |

### CcbCampResourceChange

<!-- ccb-lua-class:CcbCampResourceChange -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14065</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14065)

Data structure for ccb camp resource change.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>GameId</code> | GameId&lt;item&gt; Existing camp resource fake id; vector indexes are not accepted. |
| <code>delta</code> | <code>integer</code> | Positive adds and negative consumes; the whole batch is preflighted. |

### CcbCampResourceEntry

<!-- ccb-lua-class:CcbCampResourceEntry -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14059</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14059)

Data structure for ccb camp resource entry.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>GameId</code> | GameId&lt;item&gt; fake resource id; it is unique within this camp. |
| <code>ammo_id?</code> | <code>GameId</code> | GameId&lt;item&gt; Native charge id when the resource has one. |
| <code>available</code> | <code>integer</code> | Current available native charges. |
| <code>consumed</code> | <code>integer</code> | Native consumption bookkeeping value. |

### CcbCampResourcePage

<!-- ccb-lua-class:CcbCampResourcePage -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14073</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14073)

Data structure for ccb camp resource page.

**Fields (9):**

| Field | Type | Description |
| --- | --- | --- |
| <code>camp</code> | <code>GameHandle</code> | Exact camp handle used for the snapshot. |
| <code>resources</code> | <code>CcbCampResourceEntry[]</code> | Semantically unique camp resources. |
| <code>food</code> | <code>CcbCampFoodSnapshot</code> | Real food supply of the camp owner faction. |
| <code>total</code> | <code>integer</code> | Number of unique resource keys. |
| <code>offset</code> | <code>integer</code> | Explicit resource-page offset. |
| <code>limit</code> | <code>integer</code> | Effective bounded page limit. |
| <code>returned</code> | <code>integer</code> | Number of entries in this page. |
| <code>complete</code> | <code>boolean</code> | True when the unique resource list was exhausted. |
| <code>truncated</code> | <code>boolean</code> | True when the page limit capped the list. |

### CcbCampResourceWorkChange

<!-- ccb-lua-class:CcbCampResourceWorkChange -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14152</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14152)

Data structure for ccb camp resource work change.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>GameId</code> | GameId&lt;item&gt; Existing camp resource fake id. |
| <code>amount</code> | <code>integer</code> | Positive bounded amount; duplicate keys are rejected. |

### CcbCampResourceWorkDescriptor

<!-- ccb-lua-class:CcbCampResourceWorkDescriptor -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14156</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14156)

Data structure for ccb camp resource work descriptor.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>resource_inputs?</code> | <code>CcbCampResourceWorkChange[]</code> | Explicit resource inputs reserved at start. |
| <code>resource_outputs?</code> | <code>CcbCampResourceWorkChange[]</code> | Explicit resource outputs applied at completion. |
| <code>food_input_kcal?</code> | <code>integer</code> | Optional owner-faction food input reserved at start. |
| <code>food_output_kcal?</code> | <code>integer</code> | Optional owner-faction food output applied at completion. |
| <code>duration_turns</code> | <code>integer</code> | Positive bounded task duration; persisted with the task. |

### CcbCampResourcesApi

<!-- ccb-lua-class:CcbCampResourcesApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14085</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14085)

Data structure for ccb camp resources api.

**Functions & Methods (4):**

<!-- ccb-lua-function:CcbCampResourcesApi.add -->
#### `CcbCampResourcesApi.add(camp, manager, resource_id, amount)` {#ccbcampresourcesapi-add}

Perform the add operation on `CcbCampResourcesApi`.

- **Parameters**
    - `camp` (`GameHandle`, **required**): Exact live camp handle.
    - `manager` (`GameHandle`, **required**): Exact live avatar or NPC Character authorized for the camp.
    - `resource_id` (`GameId`, **required**): GameId&lt;item&gt; existing camp resource fake id.
    - `amount` (`integer`, **required**): Positive bounded native quantity.
- **Returns**
    - `CcbResult`: result

<!-- ccb-lua-function:CcbCampResourcesApi.adjust -->
#### `CcbCampResourcesApi.adjust(camp, manager, changes)` {#ccbcampresourcesapi-adjust}

Perform the adjust operation on `CcbCampResourcesApi`.

- **Parameters**
    - `camp` (`GameHandle`, **required**): Exact live camp handle.
    - `manager` (`GameHandle`, **required**): Exact live avatar or NPC Character authorized for the camp.
    - `changes` (`CcbCampResourceChange[]`, **required**): Dense typed resource changes; all are checked before commit.
- **Returns**
    - `CcbResult`: result

<!-- ccb-lua-function:CcbCampResourcesApi.consume -->
#### `CcbCampResourcesApi.consume(camp, manager, resource_id, amount)` {#ccbcampresourcesapi-consume}

Perform the consume operation on `CcbCampResourcesApi`.

- **Parameters**
    - `camp` (`GameHandle`, **required**): Exact live camp handle.
    - `manager` (`GameHandle`, **required**): Exact live avatar or NPC Character authorized for the camp.
    - `resource_id` (`GameId`, **required**): GameId&lt;item&gt; existing camp resource fake id.
    - `amount` (`integer`, **required**): Positive bounded native quantity.
- **Returns**
    - `CcbResult`: result

<!-- ccb-lua-function:CcbCampResourcesApi.snapshot -->
#### `CcbCampResourcesApi.snapshot(camp, manager, options)` {#ccbcampresourcesapi-snapshot}

Perform the snapshot operation on `CcbCampResourcesApi`.

- **Parameters**
    - `camp` (`GameHandle`, **required**): Exact live camp handle.
    - `manager` (`GameHandle`, **required**): Exact live avatar or NPC Character authorized for the camp.
    - `options` (`table<string, integer>`, optional): Bounded `offset` and `limit`.
- **Returns**
    - `CcbResult`: result `value` is a CcbCampResourcePage.

### CcbCampSnapshot

<!-- ccb-lua-class:CcbCampSnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14489</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14489)

Data structure for ccb camp snapshot.

**Fields (10):**

| Field | Type | Description |
| --- | --- | --- |
| <code>handle</code> | <code>GameHandle</code> | Exact generation-safe camp handle. Position is a detached snapshot, never an identity lookup key. |
| <code>stable_id</code> | <code>integer</code> | Persisted stable camp identity. |
| <code>identity_generation</code> | <code>integer</code> | Camp identity generation for this handle. |
| <code>name</code> | <code>string</code> | Detached camp name. |
| <code>board_name</code> | <code>string</code> | Detached bulletin-board name. |
| <code>valid</code> | <code>boolean</code> | False when the native camp is not usable. |
| <code>position</code> | <code>TripointCoord</code> | Absolute overmap-terrain position snapshot. |
| <code>board_position</code> | <code>TripointCoord</code> | Absolute map-square board position snapshot. |
| <code>owner?</code> | <code>GameId</code> | Camp owner faction, when present. |
| <code>assigned_worker_count</code> | <code>integer</code> | Current exact worker count snapshot. |

### CcbCampStorageTile

<!-- ccb-lua-class:CcbCampStorageTile -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14462</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14462)

Data structure for ccb camp storage tile.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>holder</code> | <code>CcbItemHolder</code> | Explicit `map_tile` holder for services.items.page/transfer. |

### CcbCampStorageTilePage

<!-- ccb-lua-class:CcbCampStorageTilePage -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14465</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14465)

Data structure for ccb camp storage tile page.

**Fields (9):**

| Field | Type | Description |
| --- | --- | --- |
| <code>camp</code> | <code>GameHandle</code> | Exact camp handle used for the query. |
| <code>items</code> | <code>CcbCampStorageTile[]</code> | Bounded, sorted storage holders. |
| <code>total</code> | <code>integer</code> | Number of stored camp storage tiles. |
| <code>offset</code> | <code>integer</code> | Explicit page offset. |
| <code>limit</code> | <code>integer</code> | Effective bounded page limit. |
| <code>returned</code> | <code>integer</code> | Number of holders in this page. |
| <code>complete</code> | <code>boolean</code> | True when all stored holders were returned. |
| <code>truncated</code> | <code>boolean</code> | True when the page limit capped the holders. |
| <code>page_api</code> | <code>string</code> | Always `services.items.page` for exact item traversal. |

### CcbCampTaskPage

<!-- ccb-lua-class:CcbCampTaskPage -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14311</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14311)

Data structure for ccb camp task page.

**Fields (10):**

| Field | Type | Description |
| --- | --- | --- |
| <code>camp</code> | <code>GameHandle</code> | Exact camp handle used for the query. |
| <code>manager</code> | <code>GameHandle</code> | Exact manager handle used for the query. |
| <code>worker</code> | <code>GameHandle</code> | Exact worker handle used for the query. |
| <code>tasks</code> | <code>CcbCampTaskSnapshot[]</code> | Bounded records for the exact worker. |
| <code>total</code> | <code>integer</code> | Number of matching persisted task records. |
| <code>offset</code> | <code>integer</code> | Explicit task-page offset. |
| <code>limit</code> | <code>integer</code> | Effective bounded page limit. |
| <code>returned</code> | <code>integer</code> | Number of records in this page. |
| <code>complete</code> | <code>boolean</code> | True when all matching records were returned. |
| <code>truncated</code> | <code>boolean</code> | True when the page limit capped the records. |

### CcbCampTaskReservation

<!-- ccb-lua-class:CcbCampTaskReservation -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14267</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14267)

Data structure for ccb camp task reservation.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>resources</code> | <code>CcbCampResourceWorkChange[]</code> | Detached resource input liability currently held by the task. |
| <code>food_kcal</code> | <code>integer</code> | Detached owner-faction food liability currently held by the task. |
| <code>active</code> | <code>boolean</code> | True only while a reservation is held by a running task. |
| <code>discarded</code> | <code>boolean</code> | True when a terminal lifecycle boundary could not safely refund the liability. |

### CcbCampTaskSnapshot

<!-- ccb-lua-class:CcbCampTaskSnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14286</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14286)

Data structure for ccb camp task snapshot.

**Fields (23):**

| Field | Type | Description |
| --- | --- | --- |
| <code>task_id</code> | <code>integer</code> | Stable persisted Platform task id. |
| <code>identity_generation</code> | <code>integer</code> | Current task generation. |
| <code>camp</code> | <code>GameHandle</code> | Exact camp handle. |
| <code>owner?</code> | <code>GameId</code> | GameId&lt;faction&gt; owner recorded at task creation. |
| <code>manager</code> | <code>GameHandle</code> | Exact manager handle recorded by the task. |
| <code>worker</code> | <code>GameHandle</code> | Exact worker NPC handle recorded by the task. |
| <code>kind</code> | <code>CcbCampTaskKind</code> | Registered Platform task kind. |
| <code>parameter_schema</code> | <code>string</code> | Internal schema tag; no raw JSON or legacy object is accepted. |
| <code>resource_work?</code> | <code>CcbCampResourceWorkDescriptor</code> | Typed descriptor for the resource_work kind. |
| <code>recipe_work?</code> | <code>CcbCampRecipeWorkSnapshot</code> | Detached descriptor snapshot for the recipe_work kind. |
| <code>upgrade_work?</code> | <code>CcbCampUpgradeWorkSnapshot</code> | Detached descriptor snapshot for the upgrade_work kind. |
| <code>recipe_escrow?</code> | <code>CcbCampRecipeEscrowPage</code> | Detached task-owned recipe/upgrade Item escrow; present while running, refund_pending, or completed_unclaimed; no ItemHandle is exposed here. |
| <code>recipe_commit_marker</code> | <code>integer</code> | Non-zero after one committed authoritative settlement; zero before settlement/refund. |
| <code>upgrade_commit_marker</code> | <code>integer</code> | Non-zero after one committed upgrade mapgen/metadata settlement; zero before settlement/refund. |
| <code>upgrade_applying_marker</code> | <code>integer</code> | Non-zero only while an upgrade mapgen transaction is in flight; unknown recovery states are never replayed. |
| <code>recipe_recovery_required</code> | <code>boolean</code> | True only for an isolated recipe/upgrade save record requiring explicit refund recovery. |
| <code>reservation</code> | <code>CcbCampTaskReservation</code> | Detached task-owned reservation ledger. |
| <code>state</code> | <code>CcbCampTaskState</code> | `refund_pending` and `completed_unclaimed` retain escrow for explicit resolve/claim/retry. |
| <code>started_at</code> | <code>TimePoint</code> | before_time_starts while pending. |
| <code>due_at</code> | <code>TimePoint</code> | before_time_starts while pending. |
| <code>finished_at?</code> | <code>TimePoint</code> | Present for completed/cancelled records. |
| <code>reservation_active</code> | <code>boolean</code> | True only while the exact worker is reserved. |
| <code>token?</code> | <code>CampTaskToken</code> | Present for pending/running/recoverable escrow records; retired after claim. |

### CcbCampTasksApi

<!-- ccb-lua-class:CcbCampTasksApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14323</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14323)

Data structure for ccb camp tasks api.

**Functions & Methods (10):**

<!-- ccb-lua-function:CcbCampTasksApi.cancel -->
#### `CcbCampTasksApi.cancel(camp, manager, worker, token)` {#ccbcamptasksapi-cancel}

Perform the cancel operation on `CcbCampTasksApi`.

- **Parameters**
    - `camp` (`GameHandle`, **required**): Exact live camp handle.
    - `manager` (`GameHandle`, **required**): Exact live avatar or NPC Character authorized for the camp.
    - `worker` (`GameHandle`, **required**): Exact live NPC worker handle.
    - `token` (`CampTaskToken`, **required**): Exact active task token.
- **Returns**
    - `CcbResult`: result `value` is a cancelled or `refund_pending` CcbCampTaskSnapshot; recipe/upgrade escrow is never silently dropped.

<!-- ccb-lua-function:CcbCampTasksApi.claim -->
#### `CcbCampTasksApi.claim(camp, manager, worker, token, destination_holder)` {#ccbcamptasksapi-claim}

Perform the claim operation on `CcbCampTasksApi`.

- **Parameters**
    - `camp` (`GameHandle`, **required**): Exact live camp handle.
    - `manager` (`GameHandle`, **required**): Exact live avatar or NPC Character authorized for the camp.
    - `worker` (`GameHandle`, **required**): Exact worker identity carried by the token; recoverable escrow may use a stale unloaded handle.
    - `token` (`CampTaskToken`, **required**): Exact refund_pending or completed_unclaimed token.
    - `destination_holder` (`CcbCampRecipeHolder`, **required**): Explicit Character destination for recipe/upgrade escrow; all values must fit atomically.
- **Returns**
    - `CcbResult`: result `value` is a retired CcbCampTaskSnapshot after successful claim.

<!-- ccb-lua-function:CcbCampTasksApi.complete -->
#### `CcbCampTasksApi.complete(camp, manager, worker, token)` {#ccbcamptasksapi-complete}

Perform the complete operation on `CcbCampTasksApi`.

- **Parameters**
    - `camp` (`GameHandle`, **required**): Exact live camp handle.
    - `manager` (`GameHandle`, **required**): Exact live avatar or NPC Character authorized for the camp.
    - `worker` (`GameHandle`, **required**): Exact live NPC worker handle.
    - `token` (`CampTaskToken`, **required**): Exact due running task token.
- **Returns**
    - `CcbResult`: result `value` is a `completed_unclaimed` CcbCampTaskSnapshot for recipe_work or upgrade_work when escrow remains, or a completed snapshot otherwise.

<!-- ccb-lua-function:CcbCampTasksApi.create -->
#### `CcbCampTasksApi.create(camp, manager, worker, kind, descriptor)` {#ccbcamptasksapi-create}

Perform the create operation on `CcbCampTasksApi`.

- **Parameters**
    - `camp` (`GameHandle`, **required**): Exact live camp handle.
    - `manager` (`GameHandle`, **required**): Exact live avatar or NPC Character authorized for the camp.
    - `worker` (`GameHandle`, **required**): Exact live NPC worker handle; no selected/current worker is used.
    - `kind` (`CcbCampTaskKind`, **required**): Registered task kind; unsupported kinds fail closed.
    - `descriptor` (`CcbCampResourceWorkDescriptor|CcbCampRecipeWorkDescriptor|CcbCampUpgradeWorkDescriptor`, optional): Required for typed task kinds; forbidden for `worker_reservation`.
- **Returns**
    - `CcbResult`: result `value` is a pending CcbCampTaskSnapshot with a CampTaskToken.

<!-- ccb-lua-function:CcbCampTasksApi.get -->
#### `CcbCampTasksApi.get(camp, manager, worker, token)` {#ccbcamptasksapi-get}

Perform the get operation on `CcbCampTasksApi`.

- **Parameters**
    - `camp` (`GameHandle`, **required**): Exact live camp handle.
    - `manager` (`GameHandle`, **required**): Exact live avatar or NPC Character authorized for the camp.
    - `worker` (`GameHandle`, **required**): Exact live NPC worker handle.
    - `token` (`CampTaskToken`, **required**): Exact task token bound to all three handles.
- **Returns**
    - `CcbResult`: result `value` is a CcbCampTaskSnapshot.

<!-- ccb-lua-function:CcbCampTasksApi.page -->
#### `CcbCampTasksApi.page(camp, manager, worker, options)` {#ccbcamptasksapi-page}

Perform the page operation on `CcbCampTasksApi`.

- **Parameters**
    - `camp` (`GameHandle`, **required**): Exact live camp handle.
    - `manager` (`GameHandle`, **required**): Exact live avatar or NPC Character authorized for the camp.
    - `worker` (`GameHandle`, **required**): Exact live NPC worker handle.
    - `options` (`table<string, integer>`, optional): Bounded `offset` and `limit`.
- **Returns**
    - `CcbResult`: result `value` is a CcbCampTaskPage.

<!-- ccb-lua-function:CcbCampTasksApi.recall -->
#### `CcbCampTasksApi.recall(camp, manager, worker, token)` {#ccbcamptasksapi-recall}

Perform the recall operation on `CcbCampTasksApi`.

- **Parameters**
    - `camp` (`GameHandle`, **required**): Exact live camp handle.
    - `manager` (`GameHandle`, **required**): Exact live avatar or NPC Character authorized for the camp.
    - `worker` (`GameHandle`, **required**): Exact live NPC worker handle.
    - `token` (`CampTaskToken`, **required**): Exact active task token.
- **Returns**
    - `CcbResult`: result `value` is a cancelled or `refund_pending` CcbCampTaskSnapshot; recipe/upgrade escrow is never silently dropped.

<!-- ccb-lua-function:CcbCampTasksApi.resolve -->
#### `CcbCampTasksApi.resolve(camp, manager, worker, token, destination_holder)` {#ccbcamptasksapi-resolve}

Perform the resolve operation on `CcbCampTasksApi`.

- **Parameters**
    - `camp` (`GameHandle`, **required**): Exact live camp handle.
    - `manager` (`GameHandle`, **required**): Exact live avatar or NPC Character authorized for the camp.
    - `worker` (`GameHandle`, **required**): Exact live NPC worker handle.
    - `token` (`CampTaskToken`, **required**): Exact task token bound to all three handles.
    - `destination_holder` (`CcbCampRecipeHolder`, optional): Explicit Character destination for recipe/upgrade `refund_pending` or `completed_unclaimed` escrow; omitted means detached read only.
- **Returns**
    - `CcbResult`: result `value` is a CcbCampTaskSnapshot.

<!-- ccb-lua-function:CcbCampTasksApi.retry -->
#### `CcbCampTasksApi.retry(camp, manager, worker, token, destination_holder)` {#ccbcamptasksapi-retry}

Perform the retry operation on `CcbCampTasksApi`.

- **Parameters**
    - `camp` (`GameHandle`, **required**): Exact live camp handle.
    - `manager` (`GameHandle`, **required**): Exact live avatar or NPC Character authorized for the camp.
    - `worker` (`GameHandle`, **required**): Exact worker identity carried by the token; recoverable escrow may use a stale unloaded handle.
    - `token` (`CampTaskToken`, **required**): Exact retryable refund_pending or completed_unclaimed token.
    - `destination_holder` (`CcbCampRecipeHolder`, **required**): Explicit fallback holder for recipe/upgrade escrow; failure keeps escrow and token intact.
- **Returns**
    - `CcbResult`: result `value` is a retired CcbCampTaskSnapshot after successful retry.

<!-- ccb-lua-function:CcbCampTasksApi.start -->
#### `CcbCampTasksApi.start(camp, manager, worker, token, requests_or_duration, duration_turns)` {#ccbcamptasksapi-start}

Perform the start operation on `CcbCampTasksApi`.

- **Parameters**
    - `camp` (`GameHandle`, **required**): Exact live camp handle.
    - `manager` (`GameHandle`, **required**): Exact live avatar or NPC Character authorized for the camp.
    - `worker` (`GameHandle`, **required**): Exact live NPC worker handle.
    - `token` (`CampTaskToken`, **required**): Exact pending task token.
    - `requests_or_duration` (`CcbCampRecipeItemRequest[]|integer`, optional): Typed recipe/upgrade Item requests, or the existing duration integer for worker/resource tasks.
    - `duration_turns` (`integer`, optional): Optional second duration; recipe/upgrade/resource descriptors must match it exactly.
- **Returns**
    - `CcbResult`: result `value` is a running CcbCampTaskSnapshot with task-owned escrow for recipe_work or upgrade_work.

### CcbCampUpgradeCoreTarget

<!-- ccb-lua-class:CcbCampUpgradeCoreTarget -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14181</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14181)

Data structure for ccb camp upgrade core target.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>kind</code> | <code>&#x27;camp_core&#x27;</code> | Exact camp-core target discriminator. |
| <code>generation</code> | <code>integer</code> | Exact camp-core upgrade generation captured before start. |
| <code>position</code> | <code>TripointCoord</code> | Exact absolute overmap-terrain target position. |
| <code>terrain</code> | <code>string</code> | Exact currently authoritative target terrain. |
| <code>mapgen_args</code> | <code>CcbCampUpgradeMapgenArguments</code> | Authoritative blueprint mapgen arguments. |

### CcbCampUpgradeCoreTargetSnapshot

<!-- ccb-lua-class:CcbCampUpgradeCoreTargetSnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14212</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14212)

Data structure for ccb camp upgrade core target snapshot.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>kind</code> | <code>&#x27;camp_core&#x27;</code> | Configuration field for kind. |
| <code>generation</code> | <code>integer</code> | Exact camp-core generation recorded in the task. |
| <code>position</code> | <code>TripointCoord</code> | Exact absolute overmap-terrain target position. |
| <code>terrain</code> | <code>string</code> | Exact expected pre-upgrade terrain. |
| <code>mapgen_args</code> | <code>CcbCampUpgradeMapgenArguments</code> | Detached authoritative blueprint arguments. |

### CcbCampUpgradeExpansionTarget

<!-- ccb-lua-class:CcbCampUpgradeExpansionTarget -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14188</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14188)

Data structure for ccb camp upgrade expansion target.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>kind</code> | <code>&#x27;expansion&#x27;</code> | Exact expansion target discriminator. |
| <code>expansion</code> | <code>CampExpansionToken</code> | Exact expansion token; no current/nearest lookup is performed. |
| <code>position</code> | <code>TripointCoord</code> | Exact absolute overmap-terrain target position. |
| <code>terrain</code> | <code>string</code> | Exact currently authoritative target terrain. |
| <code>mapgen_args</code> | <code>CcbCampUpgradeMapgenArguments</code> | Authoritative blueprint mapgen arguments. |

### CcbCampUpgradeExpansionTargetSnapshot

<!-- ccb-lua-class:CcbCampUpgradeExpansionTargetSnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14219</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14219)

Data structure for ccb camp upgrade expansion target snapshot.

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>kind</code> | <code>&#x27;expansion&#x27;</code> | Configuration field for kind. |
| <code>expansion_id</code> | <code>integer</code> | Stable expansion identity recorded in the task. |
| <code>expansion_generation</code> | <code>integer</code> | Expansion identity generation recorded in the task. |
| <code>position</code> | <code>TripointCoord</code> | Exact absolute overmap-terrain target position. |
| <code>terrain</code> | <code>string</code> | Exact expected pre-upgrade terrain. |
| <code>mapgen_args</code> | <code>CcbCampUpgradeMapgenArguments</code> | Detached authoritative blueprint arguments. |

### CcbCampUpgradeMapgenArgument

<!-- ccb-lua-class:CcbCampUpgradeMapgenArgument -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14175</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14175)

Data structure for ccb camp upgrade mapgen argument.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>type</code> | <code>&#x27;int&#x27;&#124;&#x27;bool&#x27;&#124;&#x27;string&#x27;</code> | Detached primitive mapgen argument type. |
| <code>value</code> | <code>integer&#124;boolean&#124;string</code> | Detached primitive mapgen argument value. |

### CcbCampUpgradeWorkDescriptor

<!-- ccb-lua-class:CcbCampUpgradeWorkDescriptor -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14197</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14197)

Data structure for ccb camp upgrade work descriptor.

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>upgrade_id</code> | <code>GameId</code> | GameId&lt;recipe&gt; concrete blueprint result recipe. |
| <code>blueprint_id</code> | <code>string</code> | Exact update-mapgen blueprint id matching the recipe. |
| <code>target</code> | <code>CcbCampUpgradeTarget</code> | Exact camp-core or ExpansionToken target. |
| <code>duration_turns</code> | <code>integer</code> | Positive bounded duration matching the authoritative blueprint requirement. |
| <code>source_holders</code> | <code>CcbCampRecipeHolder[]</code> | Dense explicit source-holder descriptors. |
| <code>destination_holder</code> | <code>CcbCampRecipeHolder</code> | Explicit Character inventory destination for retained/refunded values. |

### CcbCampUpgradeWorkSnapshot

<!-- ccb-lua-class:CcbCampUpgradeWorkSnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14229</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14229)

Data structure for ccb camp upgrade work snapshot.

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>upgrade_id</code> | <code>GameId</code> | GameId&lt;recipe&gt; recorded blueprint result recipe. |
| <code>blueprint_id</code> | <code>string</code> | Recorded update-mapgen blueprint id. |
| <code>target</code> | <code>CcbCampUpgradeTargetSnapshot</code> | Detached exact target identity. |
| <code>duration_turns</code> | <code>integer</code> | Persisted authoritative duration. |
| <code>source_holders</code> | <code>CcbCampRecipeHolderSnapshot[]</code> | Detached source-holder identities. |
| <code>destination_holder</code> | <code>CcbCampRecipeHolderSnapshot</code> | Detached refund/output-holder identity. |

### CcbCampsApi

<!-- ccb-lua-class:CcbCampsApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14509</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14509)

Data structure for ccb camps api.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>resources</code> | <code>CcbCampResourcesApi</code> | Configuration field for resources. |
| <code>food</code> | <code>CcbCampFoodApi</code> | Configuration field for food. |
| <code>inventory</code> | <code>CcbCampInventoryApi</code> | Configuration field for inventory. |
| <code>tasks</code> | <code>CcbCampTasksApi</code> | Configuration field for tasks. |
| <code>expansions</code> | <code>CcbCampExpansionsApi</code> | Configuration field for expansions. |

**Functions & Methods (10):**

<!-- ccb-lua-function:CcbCampsApi.assign_worker -->
#### `CcbCampsApi.assign_worker(camp, manager, worker)` {#ccbcampsapi-assign_worker}

Perform the assign worker operation on `CcbCampsApi`.

- **Parameters**
    - `camp` (`GameHandle`, **required**): Exact live camp handle.
    - `manager` (`GameHandle`, **required**): Exact live avatar or NPC Character authorized for the camp.
    - `worker` (`GameHandle`, **required**): Exact live NPC worker handle.
- **Returns**
    - `CcbResult`: result `value` contains current camp/worker handles and assignment state.

<!-- ccb-lua-function:CcbCampsApi.create -->
#### `CcbCampsApi.create(owner_faction, manager, omt_position, name, options)` {#ccbcampsapi-create}

Perform the create operation on `CcbCampsApi`.

- **Parameters**
    - `owner_faction` (`GameId`, **required**): Explicit faction owner; no player/avatar owner is inferred.
    - `manager` (`GameHandle`, **required**): Exact live avatar or NPC Character belonging to owner_faction.
    - `omt_position` (`TripointCoord`, **required**): Explicit absolute OMT position.
    - `name` (`string`, **required**): Bounded camp name.
    - `options` (`CcbCampCreateOptions`, **required**): Explicit camp type options.
- **Returns**
    - `CcbResult`: result `value` is a detached CcbCampSnapshot with a new camp handle.

<!-- ccb-lua-function:CcbCampsApi.get -->
#### `CcbCampsApi.get(camp, manager)` {#ccbcampsapi-get}

Perform the get operation on `CcbCampsApi`.

- **Parameters**
    - `camp` (`GameHandle`, **required**): Exact live camp handle.
    - `manager` (`GameHandle`, **required**): Exact live avatar or NPC Character authorized for the camp.
- **Returns**
    - `CcbResult`: result `value` is a detached CcbCampSnapshot.

<!-- ccb-lua-function:CcbCampsApi.has_player_owned_camp -->
#### `CcbCampsApi.has_player_owned_camp()` {#ccbcampsapi-has_player_owned_camp}

Perform the has player owned camp operation on `CcbCampsApi`.

- **Parameters**
    - None
- **Returns**
    - `CcbResult`: result `value` is a boolean from the native global player camp-list and current-faction ownership query.

<!-- ccb-lua-function:CcbCampsApi.list -->
#### `CcbCampsApi.list(center, options)` {#ccbcampsapi-list}

Perform the list operation on `CcbCampsApi`.

- **Parameters**
    - `center` (`TripointCoord`, **required**): Explicit absolute overmap-terrain query center; never inferred from the avatar.
    - `options` (`CcbCampListOptions`, optional): Value for options.
- **Returns**
    - `CcbResult`: result `value` is a bounded CcbCampListPage.

<!-- ccb-lua-function:CcbCampsApi.recall_worker -->
#### `CcbCampsApi.recall_worker(camp, manager, worker)` {#ccbcampsapi-recall_worker}

Perform the recall worker operation on `CcbCampsApi`.

- **Parameters**
    - `camp` (`GameHandle`, **required**): Exact live camp handle.
    - `manager` (`GameHandle`, **required**): Exact live avatar or NPC Character authorized for the camp.
    - `worker` (`GameHandle`, **required**): Exact live NPC worker handle.
- **Returns**
    - `CcbResult`: result `value` contains current camp/worker handles and assignment state.

<!-- ccb-lua-function:CcbCampsApi.remove -->
#### `CcbCampsApi.remove(camp, manager)` {#ccbcampsapi-remove}

Perform the remove operation on `CcbCampsApi`.

- **Parameters**
    - `camp` (`GameHandle`, **required**): Exact live camp handle.
    - `manager` (`GameHandle`, **required**): Exact live avatar or NPC Character authorized for the camp.
- **Returns**
    - `CcbResult`: result `value` contains the retired camp handle and stable id.

<!-- ccb-lua-function:CcbCampsApi.rename -->
#### `CcbCampsApi.rename(camp, manager, name)` {#ccbcampsapi-rename}

Perform the rename operation on `CcbCampsApi`.

- **Parameters**
    - `camp` (`GameHandle`, **required**): Exact live camp handle.
    - `manager` (`GameHandle`, **required**): Exact live avatar or NPC Character authorized for the camp.
    - `name` (`string`, **required**): New bounded camp name.
- **Returns**
    - `CcbResult`: result `value` contains the current camp handle and before/after names.

<!-- ccb-lua-function:CcbCampsApi.set_board_position -->
#### `CcbCampsApi.set_board_position(camp, manager, position)` {#ccbcampsapi-set_board_position}

Perform the set board position operation on `CcbCampsApi`.

- **Parameters**
    - `camp` (`GameHandle`, **required**): Exact live camp handle.
    - `manager` (`GameHandle`, **required**): Exact live avatar or NPC Character authorized for the camp.
    - `position` (`TripointCoord`, **required**): Explicit absolute map-square board position inside this camp.
- **Returns**
    - `CcbResult`: result `value` contains the current camp handle and before/after positions.

<!-- ccb-lua-function:CcbCampsApi.set_owner -->
#### `CcbCampsApi.set_owner(camp, manager, owner)` {#ccbcampsapi-set_owner}

Perform the set owner operation on `CcbCampsApi`.

- **Parameters**
    - `camp` (`GameHandle`, **required**): Exact live camp handle.
    - `manager` (`GameHandle`, **required**): Exact live avatar or NPC Character authorized for the camp.
    - `owner` (`GameId`, **required**): Faction owner.
- **Returns**
    - `CcbResult`: result `value` contains the current camp handle and before/after owner.

### CcbCharacterActivityStateSnapshot

<!-- ccb-lua-class:CcbCharacterActivityStateSnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:20354</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20354)

Data structure for ccb character activity state snapshot.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>active</code> | <code>boolean</code> | Whether the current native player_activity is non-null. |
| <code>id?</code> | <code>GameId</code> | GameId&lt;activity&gt; for the current activity, when present. |
| <code>level_index</code> | <code>integer</code> | Native Character activity level index. |

### CcbCharacterAdjustmentResult

<!-- ccb-lua-class:CcbCharacterAdjustmentResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14648</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14648) · **Inherits:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

Data structure for ccb character adjustment result.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>value?</code> | <code>CcbCharacterAdjustmentValue</code> | Present on success. |

### CcbCharacterAdjustmentValue

<!-- ccb-lua-class:CcbCharacterAdjustmentValue -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14644</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14644)

Data structure for ccb character adjustment value.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>before</code> | <code>CcbCharacterMutableState</code> | State before changes. |
| <code>after</code> | <code>CcbCharacterMutableState</code> | State after changes. |

### CcbCharacterAdjustments

<!-- ccb-lua-class:CcbCharacterAdjustments -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14631</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14631)

Only the listed fields are accepted; each supplied integer must be within [-1000000, 1000000] (except `cash`, which accepts [-1000000000, 1000000000]).

**Fields (11):**

| Field | Type | Description |
| --- | --- | --- |
| <code>moves?</code> | <code>integer</code> | Move delta. |
| <code>pain?</code> | <code>integer</code> | Pain delta. |
| <code>stamina?</code> | <code>integer</code> | Stamina delta. |
| <code>hunger?</code> | <code>integer</code> | Hunger delta. |
| <code>thirst?</code> | <code>integer</code> | Thirst delta. |
| <code>sleepiness?</code> | <code>integer</code> | Sleepiness delta. |
| <code>focus?</code> | <code>integer</code> | Focus delta. |
| <code>radiation?</code> | <code>integer</code> | Radiation delta. |
| <code>painkiller?</code> | <code>integer</code> | Painkiller delta. |
| <code>stored_kcal?</code> | <code>integer</code> | Stored-calorie delta. |
| <code>cash?</code> | <code>integer</code> | Cash delta in cents (bounded to ±1000000000). |

### CcbCharacterAttackOptions

<!-- ccb-lua-class:CcbCharacterAttackOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14921</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14921)

Data structure for ccb character attack options.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>allow_special?</code> | <code>boolean</code> | Allow special attack triggers. |
| <code>allow_unarmed?</code> | <code>boolean</code> | Allow unarmed attack fallback. |
| <code>forced_movecost?</code> | <code>integer</code> | Override native move cost for the attack. |

### CcbCharacterAttributeMutation

<!-- ccb-lua-class:CcbCharacterAttributeMutation -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14961</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14961)

Data structure for ccb character attribute mutation.

**Fields (8):**

| Field | Type | Description |
| --- | --- | --- |
| <code>strength_base?</code> | <code>integer</code> | Base strength value or delta. |
| <code>dexterity_base?</code> | <code>integer</code> | Base dexterity value or delta. |
| <code>intelligence_base?</code> | <code>integer</code> | Base intelligence value or delta. |
| <code>perception_base?</code> | <code>integer</code> | Base perception value or delta. |
| <code>strength_bonus?</code> | <code>integer</code> | Bonus strength value or delta. |
| <code>dexterity_bonus?</code> | <code>integer</code> | Bonus dexterity value or delta. |
| <code>intelligence_bonus?</code> | <code>integer</code> | Bonus intelligence value or delta. |
| <code>perception_bonus?</code> | <code>integer</code> | Bonus perception value or delta. |

### CcbCharacterAttributesSnapshot

<!-- ccb-lua-class:CcbCharacterAttributesSnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:20454</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20454)

Data structure for ccb character attributes snapshot.

**Fields (12):**

| Field | Type | Description |
| --- | --- | --- |
| <code>strength</code> | <code>integer</code> | Current native strength. |
| <code>dexterity</code> | <code>integer</code> | Current native dexterity. |
| <code>perception</code> | <code>integer</code> | Current native perception. |
| <code>intelligence</code> | <code>integer</code> | Current native intelligence; matches Character::get_int()/talker int_cur(). |
| <code>strength_base</code> | <code>integer</code> | Native base strength. |
| <code>dexterity_base</code> | <code>integer</code> | Native base dexterity. |
| <code>perception_base</code> | <code>integer</code> | Native base perception. |
| <code>intelligence_base</code> | <code>integer</code> | Native base intelligence. |
| <code>strength_bonus</code> | <code>integer</code> | Native strength bonus. |
| <code>dexterity_bonus</code> | <code>integer</code> | Native dexterity bonus. |
| <code>perception_bonus</code> | <code>integer</code> | Native perception bonus. |
| <code>intelligence_bonus</code> | <code>integer</code> | Native intelligence bonus. |

### CcbCharacterBodyPartChoiceOptions

<!-- ccb-lua-class:CcbCharacterBodyPartChoiceOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14951</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14951)

Data structure for ccb character body part choice options.

**Fields (8):**

| Field | Type | Description |
| --- | --- | --- |
| <code>title?</code> | <code>string</code> | Prompt title. |
| <code>source?</code> | <code>string</code> | Selection source mode. |
| <code>body_part?</code> | <code>GameId</code> | Explicit pre-selected GameId&lt;body_part&gt;. |
| <code>wounded?</code> | <code>boolean</code> | Restrict to wounded body parts. |
| <code>types?</code> | <code>string[]</code> | Allowed body-part type names. |
| <code>exclude_types?</code> | <code>string[]</code> | Excluded body-part type names. |
| <code>flags?</code> | <code>string[]</code> | Required body-part flags. |
| <code>exclude_flags?</code> | <code>string[]</code> | Excluded body-part flags. |

### CcbCharacterBodyPartPickOptions

<!-- ccb-lua-class:CcbCharacterBodyPartPickOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14754</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14754)

Data structure for ccb character body part pick options.

**Fields (7):**

| Field | Type | Description |
| --- | --- | --- |
| <code>wounded?</code> | <code>boolean</code> | If set, only select parts whose wound state matches this value. |
| <code>types?</code> | <code>string[]</code> | Keep parts matching at least one native body-part type. |
| <code>exclude_types?</code> | <code>string[]</code> | Exclude parts matching any native body-part type. |
| <code>flags?</code> | <code>string[]</code> | Require every listed JSON character flag. |
| <code>exclude_flags?</code> | <code>string[]</code> | Exclude parts with any listed JSON character flag. |
| <code>title?</code> | <code>string</code> | Accepted but ignored by the non-interactive picker. |
| <code>allow_cancel?</code> | <code>boolean</code> | Accepted but ignored by the non-interactive picker. |

### CcbCharacterCarryingSnapshot

<!-- ccb-lua-class:CcbCharacterCarryingSnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:20400</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20400)

Data structure for ccb character carrying snapshot.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>weight_grams</code> | <code>integer</code> | Numeric value for weight grams. |
| <code>weight_capacity_grams</code> | <code>integer</code> | Numeric value for weight capacity grams. |
| <code>free_weight_capacity_grams</code> | <code>integer</code> | Numeric value for free weight capacity grams. |
| <code>volume_ml</code> | <code>integer</code> | Numeric value for volume ml. |

### CcbCharacterCastSpellOptions

<!-- ccb-lua-class:CcbCharacterCastSpellOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15087</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15087)

Data structure for ccb character cast spell options.

**Fields (7):**

| Field | Type | Description |
| --- | --- | --- |
| <code>hit_self?</code> | <code>boolean</code> | Build the native fake spell with the self-hit policy. |
| <code>min_level?</code> | <code>integer</code> | Native minimum spell level. Defaults to zero. |
| <code>max_level?</code> | <code>integer</code> | Native level cap. Use -1 for no cap. |
| <code>message?</code> | <code>string</code> | Message shown for the player caster after casting. |
| <code>npc_message?</code> | <code>string</code> | Message shown for an NPC caster after casting. |
| <code>target?</code> | <code>TripointCoord</code> | Explicit native target for a noninteractive cast. |
| <code>targeted?</code> | <code>boolean</code> | Run native targeting. Cannot be combined with an explicit target. |

### CcbCharacterCombatSnapshot

<!-- ccb-lua-class:CcbCharacterCombatSnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:20362</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20362)

Data structure for ccb character combat snapshot.

**Fields (13):**

| Field | Type | Description |
| --- | --- | --- |
| <code>dodge</code> | <code>number</code> | Effective native dodge, including current bonuses and penalties. |
| <code>dodge_base</code> | <code>number</code> | Base native dodge. |
| <code>hit</code> | <code>number</code> | Effective native hit modifier. |
| <code>hit_base</code> | <code>number</code> | Base native hit modifier. |
| <code>melee</code> | <code>number</code> | Effective melee skill/modifier. |
| <code>blocks_left</code> | <code>integer</code> | Remaining blocks this turn. |
| <code>dodges_left</code> | <code>integer</code> | Remaining dodges this turn. |
| <code>working_arms</code> | <code>integer</code> | Working arm count. |
| <code>working_legs</code> | <code>integer</code> | Working leg count. |
| <code>attack_speed</code> | <code>integer</code> | Move cost for attacking with current weapon. |
| <code>artifact_resonance</code> | <code>number</code> | Raw native cached artifact-resonance modifier; truncate toward zero for the Character's integer resonance. |
| <code>ugliness</code> | <code>integer</code> | Effective ugliness score. |
| <code>vision_range</code> | <code>integer</code> | Unimpaired sight range. |

### CcbCharacterCountNearbyOptions

<!-- ccb-lua-class:CcbCharacterCountNearbyOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14946</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14946)

Data structure for ccb character count nearby options.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>radius?</code> | <code>integer</code> | Native search radius in map squares. |
| <code>attitude?</code> | <code>&#x27;any&#x27;&#124;&#x27;hostile&#x27;&#124;&#x27;friendly&#x27;&#124;&#x27;allies&#x27;&#124;&#x27;enemies&#x27;</code> | Relative attitude filter. |
| <code>allow_hallucinations?</code> | <code>boolean</code> | Include hallucination characters. |

### CcbCharacterDamageOptions

<!-- ccb-lua-class:CcbCharacterDamageOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14656</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14656)

Data structure for ccb character damage options.

**Fields (8):**

| Field | Type | Description |
| --- | --- | --- |
| <code>body_part?</code> | <code>GameId</code> | GameId&lt;body_part&gt;; omitted selects through native hit rules. |
| <code>armor_penetration?</code> | <code>number</code> | -1000000..1000000; defaults to 0. |
| <code>armor_penetration_multiplier?</code> | <code>number</code> | -1000..1000; defaults to 1. |
| <code>damage_multiplier?</code> | <code>number</code> | -1000..1000; defaults to 1. |
| <code>min_hit?</code> | <code>integer</code> | -1..1000000; defaults to -1. |
| <code>max_hit?</code> | <code>integer</code> | -1..1000000; defaults to -1, otherwise at least min_hit. |
| <code>hit_roll?</code> | <code>integer</code> | -1000000..1000000; defaults to 0. |
| <code>can_attack_high?</code> | <code>boolean</code> | Defaults to true. |

### CcbCharacterDemographicsUpdate

<!-- ccb-lua-class:CcbCharacterDemographicsUpdate -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14806</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14806)

Data structure for ccb character demographics update.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>age?</code> | <code>integer</code> | Effective age in years, 0 through 10000. |
| <code>height_cm?</code> | <code>integer</code> | Base height in centimeters, 1 through 10000. |
| <code>male?</code> | <code>boolean</code> | Native Character gender flag. |

### CcbCharacterDieOptions

<!-- ccb-lua-class:CcbCharacterDieOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15102</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15102)

Data structure for ccb character die options.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>remove_corpse?</code> | <code>boolean</code> | Native NPC corpse policy; not applied to the Avatar. |
| <code>suppress_message?</code> | <code>boolean</code> | Native NPC quiet-death policy; not applied to the Avatar. |
| <code>final_effect?</code> | <code>GameId</code> | Registered GameId&lt;effect&gt; applied for one permanent turn after the native death attempt, even if death prevention saves the Character. The retained native Character is used; other APIs still reject dead handles. |

### CcbCharacterEnvironmentSnapshot

<!-- ccb-lua-class:CcbCharacterEnvironmentSnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:20468</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20468)

Data structure for ccb character environment snapshot.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>outside</code> | <code>boolean</code> | Native is_creature_outside result, including its surface-z check. |
| <code>safe_space</code> | <code>boolean</code> | Native overmap safe-state combined with NPC danger-cache safety. |
| <code>climate_control_heat</code> | <code>integer</code> | Effective heating climate control strength. |
| <code>climate_control_chill</code> | <code>integer</code> | Effective cooling climate control strength. |

### CcbCharacterExplosionOptions

<!-- ccb-lua-class:CcbCharacterExplosionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14933</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14933)

Data structure for ccb character explosion options.

**Fields (11):**

| Field | Type | Description |
| --- | --- | --- |
| <code>power?</code> | <code>number</code> | Explosion power. |
| <code>distance_factor?</code> | <code>number</code> | Distance falloff factor. |
| <code>max_noise?</code> | <code>integer</code> | Maximum noise generated by the explosion. |
| <code>fire?</code> | <code>boolean</code> | Whether the explosion creates fire. |
| <code>flashbang?</code> | <code>boolean</code> | Trigger flashbang effect instead of standard blast. |
| <code>flashbang_radius?</code> | <code>integer</code> | Flashbang radius. |
| <code>flashbang_avatar_is_immune?</code> | <code>boolean</code> | Whether the avatar is immune to the flashbang. |
| <code>emp_blast?</code> | <code>boolean</code> | Trigger EMP blast. |
| <code>scrambler_blast?</code> | <code>boolean</code> | Trigger scrambler blast. |
| <code>shrapnel?</code> | <code>table&lt;string, any&gt;</code> | Optional shrapnel parameters. |
| <code>target?</code> | <code>TripointCoord</code> | Explicit absolute map-square explosion origin. |

### CcbCharacterGenderResult

<!-- ccb-lua-class:CcbCharacterGenderResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14858</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14858) · **Inherits:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

Data structure for ccb character gender result.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>value?</code> | <code>CcbCharacterGender</code> | Configuration field for value. |

### CcbCharacterKnockbackOptions

<!-- ccb-lua-class:CcbCharacterKnockbackOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14926</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14926)

Data structure for ccb character knockback options.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>force?</code> | <code>integer</code> | Knockback distance/force. |
| <code>stun?</code> | <code>integer</code> | Stun duration applied to knocked-back target. |
| <code>dam_mult?</code> | <code>integer</code> | Damage multiplier applied on collision. |
| <code>target?</code> | <code>TripointCoord</code> | Explicit absolute map-square target tile; defaults to creature position. |
| <code>direction?</code> | <code>TripointCoord</code> | Explicit absolute map-square source direction tile; defaults to creature position (random direction if equal to target). |

### CcbCharacterMovementSnapshot

<!-- ccb-lua-class:CcbCharacterMovementSnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:20336</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20336)

Data structure for ccb character movement snapshot.

**Fields (9):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Active movement mode id. |
| <code>name</code> | <code>string</code> | Localized active movement mode name. |
| <code>speed</code> | <code>integer</code> | Current effective speed. |
| <code>speed_base</code> | <code>integer</code> | Base speed. |
| <code>speed_bonus</code> | <code>integer</code> | Speed bonus. |
| <code>mounted</code> | <code>boolean</code> | Boolean flag for mounted. |
| <code>driving</code> | <code>boolean</code> | Native absolute-position vehicle query converted to the Character's map square; true only when that vehicle is moving and the Character controls it. |
| <code>in_vehicle</code> | <code>boolean</code> | Boolean flag for in vehicle. |
| <code>controlling_vehicle</code> | <code>boolean</code> | Native bubble-position vehicle query; true when the Character controls the vehicle at its map square, whether or not it is moving. |

### CcbCharacterMutableState

<!-- ccb-lua-class:CcbCharacterMutableState -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14616</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14616)

Data structure for ccb character mutable state.

**Fields (11):**

| Field | Type | Description |
| --- | --- | --- |
| <code>moves</code> | <code>integer</code> | Current moves. |
| <code>pain</code> | <code>integer</code> | Current pain. |
| <code>stamina</code> | <code>integer</code> | Current stamina. |
| <code>hunger</code> | <code>integer</code> | Current hunger. |
| <code>thirst</code> | <code>integer</code> | Current thirst. |
| <code>sleepiness</code> | <code>integer</code> | Current sleepiness. |
| <code>focus</code> | <code>integer</code> | Current focus. |
| <code>radiation</code> | <code>integer</code> | Current radiation. |
| <code>painkiller</code> | <code>integer</code> | Current painkiller level. |
| <code>stored_kcal</code> | <code>integer</code> | Current stored calories. |
| <code>cash</code> | <code>integer</code> | Current cash in cents. |

### CcbCharacterNearbyOptions

<!-- ccb-lua-class:CcbCharacterNearbyOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:425</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L425)

Data structure for ccb character nearby options.

**Fields (9):**

| Field | Type | Description |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | Non-negative page offset; defaults to 0. |
| <code>limit?</code> | <code>integer</code> | Maximum entries returned (1..256). |
| <code>radius?</code> | <code>integer</code> | Search radius in map squares. |
| <code>visible_only?</code> | <code>boolean</code> | Restrict to creatures visible to the observer. |
| <code>include_avatar?</code> | <code>boolean</code> | Include the avatar in results. |
| <code>include_hallucinations?</code> | <code>boolean</code> | Include hallucination creatures. |
| <code>kind?</code> | <code>&#x27;any&#x27;&#124;&#x27;character&#x27;&#124;&#x27;avatar&#x27;&#124;&#x27;npc&#x27;&#124;&#x27;monster&#x27;</code> | Creature kind filter. |
| <code>attitude?</code> | <code>&#x27;any&#x27;&#124;&#x27;hostile&#x27;</code> | Attitude filter relative to observer. |
| <code>origin?</code> | <code>TripointCoord</code> | Explicit absolute map-square search origin; defaults to observer position. |

### CcbCharacterNearbyPage

<!-- ccb-lua-class:CcbCharacterNearbyPage -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14905</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14905)

Data structure for ccb character nearby page.

**Fields (14):**

| Field | Type | Description |
| --- | --- | --- |
| <code>items</code> | <code>table[]</code> | Dense bounded array of nearby character entries (`handle`, `snapshot`, etc.). |
| <code>total</code> | <code>integer</code> | Total matching characters before pagination. |
| <code>returned</code> | <code>integer</code> | Number of entries returned in `items`. |
| <code>offset</code> | <code>integer</code> | Requested pagination offset. |
| <code>radius</code> | <code>integer</code> | Effective search radius. |
| <code>limit</code> | <code>integer</code> | Effective page size limit. |
| <code>kind</code> | <code>string</code> | Applied creature kind filter. |
| <code>attitude</code> | <code>string</code> | Applied attitude filter. |
| <code>origin</code> | <code>TripointCoord</code> | Absolute map-square search origin. |
| <code>visible_only</code> | <code>boolean</code> | Whether results were filtered by observer vision. |
| <code>include_avatar</code> | <code>boolean</code> | Whether the avatar was eligible. |
| <code>include_hallucinations</code> | <code>boolean</code> | Whether hallucinations were eligible. |
| <code>has_more</code> | <code>boolean</code> | Whether more matches remain beyond this page. |
| <code>truncated</code> | <code>boolean</code> | Whether the full match set exceeded this page. |

### CcbCharacterNeedsSnapshot

<!-- ccb-lua-class:CcbCharacterNeedsSnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:20377</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20377)

Data structure for ccb character needs snapshot.

**Fields (21):**

| Field | Type | Description |
| --- | --- | --- |
| <code>stamina</code> | <code>integer</code> | Numeric value for stamina. |
| <code>stamina_max</code> | <code>integer</code> | Numeric value for stamina max. |
| <code>hunger</code> | <code>integer</code> | Numeric value for hunger. |
| <code>thirst</code> | <code>integer</code> | Numeric value for thirst. |
| <code>sleepiness</code> | <code>integer</code> | Numeric value for sleepiness. |
| <code>sleep_deprivation</code> | <code>integer</code> | Numeric value for sleep deprivation. |
| <code>instant_thirst</code> | <code>integer</code> | Numeric value for instant thirst. |
| <code>oxygen</code> | <code>integer</code> | Numeric value for oxygen. |
| <code>oxygen_max</code> | <code>integer</code> | Numeric value for oxygen max. |
| <code>stimulant</code> | <code>integer</code> | Numeric value for stimulant. |
| <code>stored_kcal</code> | <code>integer</code> | Numeric value for stored kcal. |
| <code>healthy_kcal</code> | <code>integer</code> | Numeric value for healthy kcal. |
| <code>kcal_percent</code> | <code>number</code> | Numeric value for kcal percent. |
| <code>focus</code> | <code>integer</code> | Numeric value for focus. |
| <code>effective_focus</code> | <code>integer</code> | Numeric value for effective focus. |
| <code>morale</code> | <code>integer</code> | Numeric value for morale. |
| <code>radiation</code> | <code>integer</code> | Numeric value for radiation. |
| <code>painkiller</code> | <code>integer</code> | Numeric value for painkiller. |
| <code>lifestyle</code> | <code>integer</code> | Numeric value for lifestyle. |
| <code>daily_health</code> | <code>integer</code> | Numeric value for daily health. |
| <code>health_tally</code> | <code>integer</code> | Numeric value for health tally. |

### CcbCharacterNpcStateSnapshot

<!-- ccb-lua-class:CcbCharacterNpcStateSnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:20347</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20347)

Data structure for ccb character npc state snapshot.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>present</code> | <code>boolean</code> | Whether the Character is an NPC. |
| <code>enemy?</code> | <code>boolean</code> | Present for NPCs. |
| <code>following?</code> | <code>boolean</code> | Present for NPCs; native FOLLOW or WAIT attitude. |
| <code>player_ally?</code> | <code>boolean</code> | Present for NPCs. |
| <code>marked_for_death?</code> | <code>boolean</code> | Present for NPCs. |

### CcbCharacterSensesSnapshot

<!-- ccb-lua-class:CcbCharacterSensesSnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:20324</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20324)

Data structure for ccb character senses snapshot.

**Fields (10):**

| Field | Type | Description |
| --- | --- | --- |
| <code>blind</code> | <code>boolean</code> | Boolean flag for blind. |
| <code>deaf</code> | <code>boolean</code> | Boolean flag for deaf. |
| <code>invisible</code> | <code>boolean</code> | Boolean flag for invisible. |
| <code>quiet</code> | <code>boolean</code> | Boolean flag for quiet. |
| <code>stealthy</code> | <code>boolean</code> | Boolean flag for stealthy. |
| <code>can_see</code> | <code>boolean</code> | Native Character visibility state: not blind and either awake or flagged SEESLEEP. |
| <code>has_watch</code> | <code>boolean</code> | Boolean flag for has watch. |
| <code>has_alarm_clock</code> | <code>boolean</code> | Boolean flag for has alarm clock. |
| <code>fine_detail_vision_modifier</code> | <code>number</code> | Numeric value for fine detail vision modifier. |
| <code>fine_detail_vision_legacy</code> | <code>integer</code> | Native fine-detail vision modifier rounded up for activity visibility checks. |

### CcbCharacterSetGenderResult

<!-- ccb-lua-class:CcbCharacterSetGenderResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14865</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14865) · **Inherits:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

Data structure for ccb character set gender result.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>value?</code> | <code>CcbCharacterSetGenderValue</code> | Configuration field for value. |

### CcbCharacterSetGenderValue

<!-- ccb-lua-class:CcbCharacterSetGenderValue -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14861</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14861)

Data structure for ccb character set gender value.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>gender</code> | <code>CcbCharacterGender</code> | Gender after synchronous observers finish. |
| <code>changed</code> | <code>boolean</code> | Whether the requested write changed the previous value. |

### CcbCharacterSnapshot

<!-- ccb-lua-class:CcbCharacterSnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:20406</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20406)

Data structure for ccb character snapshot.

**Fields (46):**

| Field | Type | Description |
| --- | --- | --- |
| <code>creature?</code> | <code>CcbCreatureSnapshot</code> | Present in `services.characters.snapshot`. |
| <code>id?</code> | <code>integer</code> | Native character_id; present in `services.characters.snapshot`. |
| <code>avatar?</code> | <code>boolean</code> | Present in `services.characters.snapshot`. |
| <code>npc?</code> | <code>boolean</code> | Present in `services.characters.snapshot`. |
| <code>male?</code> | <code>boolean</code> | Present in `services.characters.snapshot`. |
| <code>cash?</code> | <code>integer</code> | Present in `services.characters.snapshot`. |
| <code>faction_id?</code> | <code>string</code> | Present in `services.characters.snapshot`. |
| <code>demographics?</code> | <code>table&lt;string, any&gt;</code> | Present in `services.characters.snapshot`. |
| <code>progression?</code> | <code>{ kill_xp: integer }</code> | Present in `services.characters.snapshot`. |
| <code>needs?</code> | <code>CcbCharacterNeedsSnapshot</code> | Present in `services.characters.snapshot`. |
| <code>carrying?</code> | <code>CcbCharacterCarryingSnapshot</code> | Present in `services.characters.snapshot`. |
| <code>temperature?</code> | <code>table&lt;string, any&gt;</code> | Present in `services.characters.snapshot`. |
| <code>body_parts?</code> | <code>table[]</code> | Present in `services.characters.snapshot`. |
| <code>combat</code> | <code>CcbCharacterCombatSnapshot</code> | Configuration field for combat. |
| <code>name</code> | <code>string</code> | String or ID for name. |
| <code>x</code> | <code>integer</code> | Numeric value for x. |
| <code>y</code> | <code>integer</code> | Numeric value for y. |
| <code>z</code> | <code>integer</code> | Numeric value for z. |
| <code>moves</code> | <code>integer</code> | Numeric value for moves. |
| <code>stamina</code> | <code>integer</code> | Numeric value for stamina. |
| <code>stamina_max</code> | <code>integer</code> | Numeric value for stamina max. |
| <code>pain</code> | <code>integer</code> | Numeric value for pain. |
| <code>focus</code> | <code>integer</code> | Numeric value for focus. |
| <code>speed</code> | <code>integer</code> | Numeric value for speed. |
| <code>hunger</code> | <code>integer</code> | Numeric value for hunger. |
| <code>thirst</code> | <code>integer</code> | Numeric value for thirst. |
| <code>sleepiness</code> | <code>integer</code> | Numeric value for sleepiness. |
| <code>morale?</code> | <code>integer</code> | Present in quick world character snapshot. |
| <code>stored_kcal?</code> | <code>integer</code> | Present in quick world character snapshot. |
| <code>healthy_kcal?</code> | <code>integer</code> | Present in quick world character snapshot. |
| <code>kcal_percent?</code> | <code>number</code> | Present in quick world character snapshot. |
| <code>radiation?</code> | <code>integer</code> | Present in quick world character snapshot. |
| <code>bionic_power_kj?</code> | <code>number</code> | Present in quick world character snapshot. |
| <code>bionic_power_max_kj?</code> | <code>number</code> | Present in quick world character snapshot. |
| <code>movement_mode_id?</code> | <code>string</code> | Present in quick world character snapshot. |
| <code>movement_mode_name?</code> | <code>string</code> | Present in quick world character snapshot. |
| <code>desired_movement_mode_id?</code> | <code>string</code> | Present in quick world character snapshot. |
| <code>desired_movement_mode_name?</code> | <code>string</code> | Present in quick world character snapshot. |
| <code>movement_mode_pending?</code> | <code>boolean</code> | Present in quick world character snapshot. |
| <code>stats</code> | <code>CcbCharacterAttributesSnapshot</code> | Configuration field for stats. |
| <code>senses</code> | <code>CcbCharacterSensesSnapshot</code> | Configuration field for senses. |
| <code>environment</code> | <code>CcbCharacterEnvironmentSnapshot</code> | Configuration field for environment. |
| <code>movement</code> | <code>CcbCharacterMovementSnapshot</code> | Configuration field for movement. |
| <code>npc_state</code> | <code>CcbCharacterNpcStateSnapshot</code> | Configuration field for npc state. |
| <code>activity</code> | <code>CcbCharacterActivityStateSnapshot</code> | Configuration field for activity. |
| <code>travel</code> | <code>CcbCharacterTravelSnapshot</code> | Configuration field for travel. |

### CcbCharacterTeleportOptions

<!-- ccb-lua-class:CcbCharacterTeleportOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15375</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15375) · **Inherits:** [<code>CcbAvatarTeleportOptions</code>](#ccbavatarteleportoptions)

Data structure for ccb character teleport options.

### CcbCharacterTeleportResult

<!-- ccb-lua-class:CcbCharacterTeleportResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15385</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15385) · **Inherits:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

Data structure for ccb character teleport result.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>value?</code> | <code>CcbCharacterTeleportValue</code> | Present when the exact Character resolved and the request was well-formed. |
| <code>error?</code> | <code>CcbPlatformResultError</code> | Present for unsupported, stale or invalid handles; malformed options or coordinates raise errors. |

### CcbCharacterTeleportValue

<!-- ccb-lua-class:CcbCharacterTeleportValue -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15377</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15377)

Data structure for ccb character teleport value.

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>accepted</code> | <code>boolean</code> | Native teleport_to_point return value; a rejected attempt may still unboard the Character. |
| <code>changed</code> | <code>boolean</code> | True when native accepted the operation or position/boarded state changed. |
| <code>scope</code> | <code>&#x27;avatar&#x27;&#124;&#x27;npc&#x27;</code> | Configuration field for scope. |
| <code>handle</code> | <code>GameHandle</code> | Exact Character handle after the attempt. |
| <code>position</code> | <code>TripointCoord</code> | Current absolute map-square position. |
| <code>overmap_terrain</code> | <code>TripointCoord</code> | Current absolute overmap-terrain position. |

### CcbCharacterTrainingOffers

<!-- ccb-lua-class:CcbCharacterTrainingOffers -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14602</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14602)

Data structure for ccb character training offers.

**Fields (9):**

| Field | Type | Description |
| --- | --- | --- |
| <code>skills</code> | <code>GameId[]</code> | Up to 256 offered skill IDs in native order. |
| <code>proficiencies</code> | <code>GameId[]</code> | Up to 256 offered proficiency IDs in native order. |
| <code>styles</code> | <code>GameId[]</code> | Up to 256 offered martial-art style IDs in native order. |
| <code>spells</code> | <code>GameId[]</code> | Up to 256 offered spell IDs in native order. |
| <code>skill_count</code> | <code>integer</code> | Complete number of offered skills. |
| <code>proficiency_count</code> | <code>integer</code> | Complete number of offered proficiencies. |
| <code>style_count</code> | <code>integer</code> | Complete number of offered styles. |
| <code>spell_count</code> | <code>integer</code> | Complete number of offered spells; remains exact when the returned list is truncated. |
| <code>truncated</code> | <code>boolean</code> | True if any returned list exceeded its 256-entry cap. |

### CcbCharacterTrainingOffersResult

<!-- ccb-lua-class:CcbCharacterTrainingOffersResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14613</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14613) · **Inherits:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

Data structure for ccb character training offers result.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>value?</code> | <code>CcbCharacterTrainingOffers</code> | Present on success. |

### CcbCharacterTravelSnapshot

<!-- ccb-lua-class:CcbCharacterTravelSnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:20359</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20359)

Data structure for ccb character travel snapshot.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>has_path</code> | <code>boolean</code> | Whether the native overmap travel path is non-empty. |

### CcbCharactersApi

<!-- ccb-lua-class:CcbCharactersApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14653</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14653)

Data structure for ccb characters api.

**Functions & Methods (60):**

<!-- ccb-lua-function:CcbCharactersApi.add_faction_trust -->
#### `CcbCharactersApi.add_faction_trust(character, amount)` {#ccbcharactersapi-add_faction_trust}

Add an integer trust delta to the exact Character's faction.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character handle with a faction.
    - `amount` (`integer`, **required**): Integer delta in -1000000..1000000.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbCharactersApi.add_memorial -->
#### `CcbCharactersApi.add_memorial(character, male, female)` {#ccbcharactersapi-add_memorial}

Perform the add memorial operation on `CcbCharactersApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character.
    - `male` (`string`, **required**): Translated text for a male avatar.
    - `female` (`string`, **required**): Translated text for a female avatar.
- **Returns**
    - `CcbResult`: result value is false for a non-avatar Character.

<!-- ccb-lua-function:CcbCharactersApi.add_msg_if_player -->
#### `CcbCharactersApi.add_msg_if_player(character, translated_format, argument)` {#ccbcharactersapi-add_msg_if_player}

Send one string argument through the exact Character's native player-only message hook. The format string must already be translated and follows native add_msg_if_player(format, argument) semantics. NPC hooks are no-ops; messages are not broadcast through the global messages service.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character handle.
    - `translated_format` (`string`, **required**): Already translated format string, at most 8192 UTF-8 bytes.
    - `argument` (`string`, **required**): Single string formatting argument, at most 8192 UTF-8 bytes.
- **Returns**
    - `CcbResult`: result value is true when the exact Character accepted the native call.

<!-- ccb-lua-function:CcbCharactersApi.add_wet -->
#### `CcbCharactersApi.add_wet(character, amount)` {#ccbcharactersapi-add_wet}

Apply native wetness rules, including rain protection and periodic checks.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character handle; monsters are rejected.
    - `amount` (`integer`, **required**): Native int amount after dbl_or_var truncation; service range is -1000000..1000000.
- **Returns**
    - `CcbResult`: result `value` is true when the native wetness routine ran.

<!-- ccb-lua-function:CcbCharactersApi.adjust -->
#### `CcbCharactersApi.adjust(character, adjustments)` {#ccbcharactersapi-adjust}

Apply bounded integer deltas to an exact live Character.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character handle.
    - `adjustments` (`CcbCharacterAdjustments`, **required**): Value for adjustments.
- **Returns**
    - `CcbCharacterAdjustmentResult`: result

<!-- ccb-lua-function:CcbCharactersApi.armor -->
#### `CcbCharactersApi.armor(character, damage_type, body_part)` {#ccbcharactersapi-armor}

Perform the armor operation on `CcbCharactersApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character handle.
    - `damage_type` (`GameId`, **required**): GameId&lt;damage_type&gt;.
    - `body_part` (`GameId`, **required**): GameId&lt;body_part&gt;.
- **Returns**
    - `CcbResult`: result `value` is the native armor protection value.

<!-- ccb-lua-function:CcbCharactersApi.attack -->
#### `CcbCharactersApi.attack(attacker, target, technique, options)` {#ccbcharactersapi-attack}

Perform the attack operation on `CcbCharactersApi`.

- **Parameters**
    - `attacker` (`GameHandle`, **required**): Character handle performing the attack.
    - `target` (`GameHandle`, **required**): Any live Creature handle to attack.
    - `technique` (`string`, **required**): Literal martial-art technique id; empty means no forced technique.
    - `options` (`CcbCharacterAttackOptions`, optional): Value for options.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbCharactersApi.avatar -->
#### `CcbCharactersApi.avatar()` {#ccbcharactersapi-avatar}

Return the actual game avatar, independently of dialogue participants.

- **Parameters**
    - None
- **Returns**
    - `GameHandle`: player Generation-checked player handle.

<!-- ccb-lua-function:CcbCharactersApi.body_parts -->
#### `CcbCharactersApi.body_parts(character)` {#ccbcharactersapi-body_parts}

Return a detached complete list without sorting or truncation; the unqualified part is not included.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character handle.
- **Returns**
    - `CcbBodyPartsResult`

<!-- ccb-lua-function:CcbCharactersApi.by_id -->
#### `CcbCharactersApi.by_id(id)` {#ccbcharactersapi-by_id}

Perform the by id operation on `CcbCharactersApi`.

- **Parameters**
    - `id` (`integer`, **required**): Stable native character_id integer.
- **Returns**
    - `CcbResult`: result `value` is the matching live Character GameHandle.

<!-- ccb-lua-function:CcbCharactersApi.can_see_location -->
#### `CcbCharactersApi.can_see_location(observer, position)` {#ccbcharactersapi-can_see_location}

Perform the can see location operation on `CcbCharactersApi`.

- **Parameters**
    - `observer` (`GameHandle`, **required**): Exact live Character observer handle.
    - `position` (`TripointCoord`, **required**): Absolute map-square position to check visibility for.
- **Returns**
    - `CcbResult`: result `value` is boolean.

<!-- ccb-lua-function:CcbCharactersApi.cast_spell -->
#### `CcbCharactersApi.cast_spell(character, spell, options)` {#ccbcharactersapi-cast_spell}

Perform the cast spell operation on `CcbCharactersApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Character caster.
    - `spell` (`GameId`, **required**): GameId&lt;spell&gt; to construct as a native fake spell.
    - `options` (`CcbCharacterCastSpellOptions`, optional): Value for options.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbCharactersApi.choose_body_part -->
#### `CcbCharactersApi.choose_body_part(character, options)` {#ccbcharactersapi-choose_body_part}

Perform the choose body part operation on `CcbCharactersApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character handle.
    - `options` (`CcbCharacterBodyPartChoiceOptions`, optional): Value for options.
- **Returns**
    - `CcbResult`: result `value` contains the chosen body-part GameId or cancellation state.

<!-- ccb-lua-function:CcbCharactersApi.choose_technique -->
#### `CcbCharactersApi.choose_technique(attacker, target, options)` {#ccbcharactersapi-choose_technique}

Select through native combat rules in an active write callback; does not execute the attack.

- **Parameters**
    - `attacker` (`GameHandle`, **required**): Exact live Character.
    - `target` (`GameHandle`, **required**): Exact live Creature.
    - `options` (`CcbTechniqueChoiceOptions`, optional): Value for options.
- **Returns**
    - `CcbTechniqueChoiceResult`

<!-- ccb-lua-function:CcbCharactersApi.consumption_count -->
#### `CcbCharactersApi.consumption_count(character, item, window)` {#ccbcharactersapi-consumption_count}

Count recorded consumption events in the native history window. Item matching includes eats_like aliases.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character.
    - `item` (`GameId`, optional): GameId&lt;item&gt;. Omit to count all items.
    - `window` (`TimeDuration`, optional): Defaults to 48 hours.
- **Returns**
    - `CcbResult`: result value is the number of matching events.

<!-- ccb-lua-function:CcbCharactersApi.count_nearby -->
#### `CcbCharactersApi.count_nearby(origin, observer, options)` {#ccbcharactersapi-count_nearby}

Perform the count nearby operation on `CcbCharactersApi`.

- **Parameters**
    - `origin` (`TripointCoord`, **required**): Absolute map-square center.
    - `observer` (`GameHandle`, optional): Optional observer Character handle for attitude filtering.
    - `options` (`CcbCharacterCountNearbyOptions`, optional): Value for options.
- **Returns**
    - `CcbResult`: result `value` is the integer count of matching nearby characters.

<!-- ccb-lua-function:CcbCharactersApi.coverage -->
#### `CcbCharactersApi.coverage(character, body_part)` {#ccbcharactersapi-coverage}

Perform the coverage operation on `CcbCharactersApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character handle.
    - `body_part` (`GameId`, **required**): GameId&lt;body_part&gt;.
- **Returns**
    - `CcbResult`: result `value` is the native armor coverage percentage.

<!-- ccb-lua-function:CcbCharactersApi.damage -->
#### `CcbCharactersApi.damage(character, damage_type, amount, options)` {#ccbcharactersapi-damage}

Perform the damage operation on `CcbCharactersApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character; native damage source is the Character itself.
    - `damage_type` (`GameId`, **required**): GameId&lt;damage_type&gt;
    - `amount` (`number`, **required**): Finite -1000000..1000000.
    - `options` (`CcbCharacterDamageOptions`, optional): Value for options.
- **Returns**
    - `CcbDamageResult`

<!-- ccb-lua-function:CcbCharactersApi.die -->
#### `CcbCharactersApi.die(character, options)` {#ccbcharactersapi-die}

Perform the die operation on `CcbCharactersApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Character to kill through native death rules.
    - `options` (`CcbCharacterDieOptions`, optional): Value for options.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbCharactersApi.drop_weapon -->
#### `CcbCharactersApi.drop_weapon(character)` {#ccbcharactersapi-drop_weapon}

Immediately drop this exact avatar's wielded item with the native deliberate-drop behavior.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact avatar Character handle.
- **Returns**
    - `CcbResult`: result `value.dropped` is true when a physical wielded item was present.

<!-- ccb-lua-function:CcbCharactersApi.emit -->
#### `CcbCharactersApi.emit(character, emission, chance)` {#ccbcharactersapi-emit}

Perform the emit operation on `CcbCharactersApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Character whose tile receives the emission.
    - `emission` (`string`, **required**): Valid native emission id.
    - `chance` (`number`, optional): Finite multiplier from 0 through 1000; defaults to 1.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbCharactersApi.enchantment_value -->
#### `CcbCharactersApi.enchantment_value(character, key, base)` {#ccbcharactersapi-enchantment_value}

Read the current native enchantment cache's custom value for this character.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character.
    - `key` (`string`, **required**): Nonempty native custom value key, at most 256 bytes.
    - `base` (`number`, optional): Value before the native modifier is applied. Defaults to zero.
- **Returns**
    - `CcbResult`: result `value` is the modified number.

<!-- ccb-lua-function:CcbCharactersApi.explosion -->
#### `CcbCharactersApi.explosion(character, options)` {#ccbcharactersapi-explosion}

Perform the explosion operation on `CcbCharactersApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Character supplying the explosion source and default position.
    - `options` (`CcbCharacterExplosionOptions`, optional): Value for options.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbCharactersApi.get_gender -->
#### `CcbCharactersApi.get_gender(character)` {#ccbcharactersapi-get_gender}

Read the exact live Character's gender.

- **Parameters**
    - `character` (`GameHandle`, **required**): Value for character.
- **Returns**
    - `CcbCharacterGenderResult`

<!-- ccb-lua-function:CcbCharactersApi.has_flag -->
#### `CcbCharactersApi.has_flag(character, flag)` {#ccbcharactersapi-has_flag}

Perform the has flag operation on `CcbCharactersApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character handle.
    - `flag` (`GameId`, **required**): GameId&lt;json_flag&gt;. MUTATION_THRESHOLD checks the native threshold state.
- **Returns**
    - `CcbResult`: result `value` is the native flag membership.

<!-- ccb-lua-function:CcbCharactersApi.has_part_temp -->
#### `CcbCharactersApi.has_part_temp(character, body_part, minimum)` {#ccbcharactersapi-has_part_temp}

Perform the has part temp operation on `CcbCharactersApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character handle.
    - `body_part` (`GameId`, **required**): GameId&lt;body_part&gt;.
    - `minimum` (`number`, **required**): Minimum temperature threshold.
- **Returns**
    - `CcbResult`: result `value` is boolean.

<!-- ccb-lua-function:CcbCharactersApi.has_profession -->
#### `CcbCharactersApi.has_profession(character, profession_id)` {#ccbcharactersapi-has_profession}

Tests the Character's profession or a matching hobby.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character handle.
    - `profession_id` (`string`, **required**): Native profession id.
- **Returns**
    - `CcbResult`: result `value` is boolean.

<!-- ccb-lua-function:CcbCharactersApi.heal -->
#### `CcbCharactersApi.heal(character, body_part, amount)` {#ccbcharactersapi-heal}

Perform the heal operation on `CcbCharactersApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character.
    - `body_part` (`GameId`, **required**): GameId&lt;body_part&gt; present on the Character.
    - `amount` (`integer`, **required**): 1..10000.
- **Returns**
    - `CcbHealingResult`

<!-- ccb-lua-function:CcbCharactersApi.heal_all -->
#### `CcbCharactersApi.heal_all(character, amount)` {#ccbcharactersapi-heal_all}

Perform the heal all operation on `CcbCharactersApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character.
    - `amount` (`integer`, **required**): Native healing amount applied to all body parts.
- **Returns**
    - `CcbResult`
- **Example** (Heal all body parts by 10 HP)

  ```lua
  local ccb = require("ccb")
  local avatar = ccb.services.handles.avatar()
  if not avatar:is_valid() then return end
  local res = ccb.services.characters.heal_all(avatar, 10)
  if res.ok then ccb.services.message("感觉精神多了！") end
  ```

<!-- ccb-lua-function:CcbCharactersApi.hp -->
#### `CcbCharactersApi.hp(character, body_part)` {#ccbcharactersapi-hp}

Perform the hp operation on `CcbCharactersApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character.
    - `body_part` (`GameId`, **required**): Registered GameId&lt;body_part&gt;; current anatomy membership is not required.
- **Returns**
    - `CcbResult`: result value is the native current HP, including the native null-body-part result when this Character lacks the registered part.

<!-- ccb-lua-function:CcbCharactersApi.hp_group -->
#### `CcbCharactersApi.hp_group(character, group)` {#ccbcharactersapi-hp_group}

Read the native raw HP sum for all, major or minor body parts.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character.
    - `group` (`'ALL'|'ALL_MAJOR'|'ALL_MINOR'`, **required**): Value for group.
- **Returns**
    - `CcbResult`: result `value` is the integer HP sum.

<!-- ccb-lua-function:CcbCharactersApi.hp_max -->
#### `CcbCharactersApi.hp_max(character, body_part)` {#ccbcharactersapi-hp_max}

Perform the hp max operation on `CcbCharactersApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character.
    - `body_part` (`GameId`, **required**): Registered GameId&lt;body_part&gt;; current anatomy membership is not required.
- **Returns**
    - `CcbResult`: result value is the native maximum HP for the requested part.

<!-- ccb-lua-function:CcbCharactersApi.hurt_all -->
#### `CcbCharactersApi.hurt_all(character, amount)` {#ccbcharactersapi-hurt_all}

Perform the hurt all operation on `CcbCharactersApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character.
    - `amount` (`integer`, **required**): Native damage amount applied to all body parts without an attacker.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbCharactersApi.intimidation -->
#### `CcbCharactersApi.intimidation(character)` {#ccbcharactersapi-intimidation}

Read native intimidation, including weapons, stimulants, drunkenness and enchantment modifiers.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character; no implicit dialogue participant.
- **Returns**
    - `CcbResult`: result `value` is the current integer score; unavailable/stale handles return an error.

<!-- ccb-lua-function:CcbCharactersApi.is_alive -->
#### `CcbCharactersApi.is_alive(character)` {#ccbcharactersapi-is_alive}

Perform the is alive operation on `CcbCharactersApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character handle.
- **Returns**
    - `CcbResult`: result `value` is boolean.

<!-- ccb-lua-function:CcbCharactersApi.is_in_vehicle -->
#### `CcbCharactersApi.is_in_vehicle(character)` {#ccbcharactersapi-is_in_vehicle}

Query vehicle occupancy at the Character's current map square, matching the native vehicle-at-position lookup. This may differ from snapshot movement.in_vehicle, which is a cached passenger flag.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character handle.
- **Returns**
    - `CcbResult`: result `value` is true when a vehicle occupies character.pos_bub().

<!-- ccb-lua-function:CcbCharactersApi.is_safe -->
#### `CcbCharactersApi.is_safe(character)` {#ccbcharactersapi-is_safe}

Perform the is safe operation on `CcbCharactersApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character handle.
- **Returns**
    - `CcbResult`: result `value` is the NPC danger-cache safety result; non-NPC Characters return true.

<!-- ccb-lua-function:CcbCharactersApi.is_underwater -->
#### `CcbCharactersApi.is_underwater(character)` {#ccbcharactersapi-is_underwater}

Perform the is underwater operation on `CcbCharactersApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character handle.
- **Returns**
    - `CcbResult`: result `value` is boolean.

<!-- ccb-lua-function:CcbCharactersApi.kill_experience -->
#### `CcbCharactersApi.kill_experience(character)` {#ccbcharactersapi-kill_experience}

Perform the kill experience operation on `CcbCharactersApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character.
- **Returns**
    - `CcbResult`: result value is the Character's native signed kill-experience counter.

<!-- ccb-lua-function:CcbCharactersApi.knockback -->
#### `CcbCharactersApi.knockback(creature, options)` {#ccbcharactersapi-knockback}

Perform the knockback operation on `CcbCharactersApi`.

- **Parameters**
    - `creature` (`GameHandle`, **required**): Exact live Creature handle (Character or monster) to knock back.
    - `options` (`CcbCharacterKnockbackOptions`, optional): Value for options.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbCharactersApi.limb_score -->
#### `CcbCharactersApi.limb_score(character, score, body_part_type)` {#ccbcharactersapi-limb_score}

Perform the limb score operation on `CcbCharactersApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character handle.
    - `score` (`GameId`, **required**): GameId&lt;limb_score&gt;.
    - `body_part_type` (`string`, optional): Optional body-part type filter.
- **Returns**
    - `CcbResult`: result `value` is the effective limb score number.

<!-- ccb-lua-function:CcbCharactersApi.modify_attributes -->
#### `CcbCharactersApi.modify_attributes(character, deltas)` {#ccbcharactersapi-modify_attributes}

Perform the modify attributes operation on `CcbCharactersApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character handle.
    - `deltas` (`CcbCharacterAttributeMutation`, **required**): Value for deltas.
- **Returns**
    - `CcbResult`: result `value` contains before and after attribute snapshots.

<!-- ccb-lua-function:CcbCharactersApi.modify_kill_xp -->
#### `CcbCharactersApi.modify_kill_xp(character, delta)` {#ccbcharactersapi-modify_kill_xp}

Perform the modify kill xp operation on `CcbCharactersApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character handle.
    - `delta` (`integer`, **required**): Signed kill XP delta.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbCharactersApi.nearby -->
#### `CcbCharactersApi.nearby(observer, options)` {#ccbcharactersapi-nearby}

Perform the nearby operation on `CcbCharactersApi`.

- **Parameters**
    - `observer` (`GameHandle`, **required**): Exact live Character observer handle.
    - `options` (`CcbCharacterNearbyOptions`, optional): Value for options.
- **Returns**
    - `CcbCharacterNearbyPage|CcbResult`: page Returns a bare CcbCharacterNearbyPage on valid handle, or a CcbResult error envelope (`ok = false`) on invalid handle.

<!-- ccb-lua-function:CcbCharactersApi.open_topic -->
#### `CcbCharactersApi.open_topic(character, topic)` {#ccbcharactersapi-open_topic}

Open a native topic-only conversation for the exact Avatar. NPC Characters keep the native no-op behavior. No dialogue participant or Avatar fallback is inferred for a stale or invalid handle.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character.
    - `topic` (`string`, **required**): Nonempty native dialogue-topic id, with no extra byte limit.
- **Returns**
    - `CcbResult`: result value is true when the topic conversation opened, false for a non-Avatar Character.

<!-- ccb-lua-function:CcbCharactersApi.pick_body_part -->
#### `CcbCharactersApi.pick_body_part(character, options)` {#ccbcharactersapi-pick_body_part}

Select a uniform random main body part without opening a UI; an empty candidate set returns `no_match`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character handle.
    - `options` (`CcbCharacterBodyPartPickOptions`, optional): Value for options.
- **Returns**
    - `CcbResult`: result `value` contains accepted, cancelled, body_part, candidates, interactive and optional wounded.

<!-- ccb-lua-function:CcbCharactersApi.prevent_death -->
#### `CcbCharactersApi.prevent_death(character)` {#ccbcharactersapi-prevent_death}

Perform the prevent death operation on `CcbCharactersApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Character whose vital parts should be restored through the virtual hook.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbCharactersApi.random_body_part -->
#### `CcbCharactersApi.random_body_part(character, main_parts_only)` {#ccbcharactersapi-random_body_part}

Select using the character anatomy weights. Unlike pick_body_part, this is not uniform over parts.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character handle.
    - `main_parts_only` (`boolean`, optional): Map the weighted selection to its main part; defaults to false.
- **Returns**
    - `CcbBodyPartIdResult`

<!-- ccb-lua-function:CcbCharactersApi.ranged_attack -->
#### `CcbCharactersApi.ranged_attack(attacker, target)` {#ccbcharactersapi-ranged_attack}

Perform the ranged attack operation on `CcbCharactersApi`.

- **Parameters**
    - `attacker` (`GameHandle`, **required**): Character handle with the wielded firearm.
    - `target` (`GameHandle`, **required**): Any live Creature handle at which to fire.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbCharactersApi.recalculate_enchantments -->
#### `CcbCharactersApi.recalculate_enchantments(character)` {#ccbcharactersapi-recalculate_enchantments}

Perform the recalculate enchantments operation on `CcbCharactersApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Character whose native enchantment cache should be rebuilt.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbCharactersApi.set_attributes -->
#### `CcbCharactersApi.set_attributes(character, values)` {#ccbcharactersapi-set_attributes}

Perform the set attributes operation on `CcbCharactersApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character handle.
    - `values` (`CcbCharacterAttributeMutation`, **required**): Value for values.
- **Returns**
    - `CcbResult`: result `value` contains before and after attribute snapshots.

<!-- ccb-lua-function:CcbCharactersApi.set_demographics -->
#### `CcbCharactersApi.set_demographics(character, updates)` {#ccbcharactersapi-set_demographics}

Update age, base height or the saved gender flag of an exact Character.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character handle.
    - `updates` (`CcbCharacterDemographicsUpdate`, **required**): At least one field is required.
- **Returns**
    - `CcbResult`: result `value.before` and `value.after` contain demographic snapshots.

<!-- ccb-lua-function:CcbCharactersApi.set_faction_relationship -->
#### `CcbCharactersApi.set_faction_relationship(source, target, relationship, enabled)` {#ccbcharactersapi-set_faction_relationship}

Perform the set faction relationship operation on `CcbCharactersApi`.

- **Parameters**
    - `source` (`GameHandle`, **required**): Exact live source Character handle.
    - `target` (`GameHandle`, **required**): Exact live target Character handle.
    - `relationship` (`string`, **required**): Native faction relationship rule id.
    - `enabled` (`boolean`, **required**): Value for enabled.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbCharactersApi.set_gender -->
#### `CcbCharactersApi.set_gender(character, gender)` {#ccbcharactersapi-set_gender}

Set the exact live Character's gender and notify on changes only. Returns a handle error if an observer removes or invalidates the Character.

- **Parameters**
    - `character` (`GameHandle`, **required**): Value for character.
    - `gender` (`CcbCharacterGender`, **required**): Only 'male' and 'female' are accepted.
- **Returns**
    - `CcbCharacterSetGenderResult`

<!-- ccb-lua-function:CcbCharactersApi.set_hp -->
#### `CcbCharactersApi.set_hp(character, body_part, hp, native_fallback)` {#ccbcharactersapi-set_hp}

Assign raw HP directly without healing, affliction removal or a maximum-HP clamp.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character.
    - `body_part` (`GameId`, **required**): Registered GameId&lt;body_part&gt;; must be present unless native_fallback is true.
    - `hp` (`integer`, **required**): Native signed-int HP value.
    - `native_fallback` (`boolean`, optional): Use the native best-match anatomy lookup, including equivalent or secondary parts.
- **Returns**
    - `CcbResult`: result value contains body_part, before, after, maximum and changed.

<!-- ccb-lua-function:CcbCharactersApi.set_hp_group -->
#### `CcbCharactersApi.set_hp_group(character, group, hp)` {#ccbcharactersapi-set_hp_group}

Set each selected body's raw HP to the same value; this does not clamp to maximum HP or add a healing delta.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character.
    - `group` (`'ALL'|'ALL_MAJOR'|'ALL_MINOR'`, **required**): Value for group.
    - `hp` (`integer`, **required**): Native signed-int raw HP value.
- **Returns**
    - `CcbResult`: result `value` includes group, value_per_part, parts, before and after.

<!-- ccb-lua-function:CcbCharactersApi.set_kill_xp -->
#### `CcbCharactersApi.set_kill_xp(character, value)` {#ccbcharactersapi-set_kill_xp}

Perform the set kill xp operation on `CcbCharactersApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character handle.
    - `value` (`integer`, **required**): Target kill XP value.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbCharactersApi.set_movement_mode -->
#### `CcbCharactersApi.set_movement_mode(character, mode)` {#ccbcharactersapi-set_movement_mode}

Perform the set movement mode operation on `CcbCharactersApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character handle.
    - `mode` (`GameId`, **required**): GameId&lt;movement_mode&gt;.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbCharactersApi.snapshot -->
#### `CcbCharactersApi.snapshot(character, body_part_limit)` {#ccbcharactersapi-snapshot}

Perform the snapshot operation on `CcbCharactersApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character handle; subtype and lifecycle are checked before access.
    - `body_part_limit` (`integer`, optional): Value for body part limit.
- **Returns**
    - `CcbResult`: result `value` is a detached CcbCharacterSnapshot.
- **Example** (Safely read a character snapshot)

  ```lua
  local ccb = require("ccb")
  local avatar = ccb.services.handles.avatar()
  if not avatar:is_valid() then return end
  local snap = ccb.services.characters.snapshot(avatar)
  if snap.ok then
      ccb.services.message("角色：" .. tostring(snap.value.name))
  end
  ```

<!-- ccb-lua-function:CcbCharactersApi.training_offers -->
#### `CcbCharactersApi.training_offers(trainer, student)` {#ccbcharactersapi-training_offers}

Query native offers between two exact Character handles; counts are complete even if lists are truncated.

- **Parameters**
    - `trainer` (`GameHandle`, **required**): Exact live trainer Character handle.
    - `student` (`GameHandle`, **required**): Exact live student Character handle.
- **Returns**
    - `CcbCharacterTrainingOffersResult`

### CcbColorGradingMask

<!-- ccb-lua-class:CcbColorGradingMask -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:17402</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17402)

Data structure for ccb color grading mask.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>color?</code> | <code>string&#124;integer[]</code> | Opaque hex/named RGB color or dense three-channel RGB array (0..255); random selectors and console color names are rejected. Reads return hex. |
| <code>intensity?</code> | <code>number</code> | Finite 0..1 blend with the vehicle-paint recoloring result; defaults to 1. |
| <code>opacity?</code> | <code>number</code> | Finite 0..1 multiplier of the source sprite alpha; defaults to 1. |

### CcbConstantsApi

<!-- ccb-lua-class:CcbConstantsApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:16272</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16272)

Data structure for ccb constants api.

**Functions & Methods (1):**

<!-- ccb-lua-function:CcbConstantsApi.snapshot -->
#### `CcbConstantsApi.snapshot()` {#ccbconstantsapi-snapshot}

Perform the snapshot operation on `CcbConstantsApi`.

- **Parameters**
    - None
- **Returns**
    - `table`: Detached engine constants snapshot (map sizes, z-levels, coordinate scales, timing).

### CcbCoordsApi

<!-- ccb-lua-class:CcbCoordsApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:71</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L71)

Data structure for ccb coords api.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>max_range_points</code> | <code>integer</code> | Maximum number of points returned by line, rectangle, or box ranges. |

**Functions & Methods (45):**

<!-- ccb-lua-function:CcbCoordsApi.box -->
#### `CcbCoordsApi.box(from, to, max_points)` {#ccbcoordsapi-box}

Perform the box operation on `CcbCoordsApi`.

- **Parameters**
    - `from` (`TripointCoord`, **required**): Inclusive box corner.
    - `to` (`TripointCoord`, **required**): Inclusive opposite corner in the same frame.
    - `max_points` (`integer`, **required**): Positive cap bounded by max_range_points.
- **Returns**
    - `TripointCoord[]`

<!-- ccb-lua-function:CcbCoordsApi.kinds -->
#### `CcbCoordsApi.kinds()` {#ccbcoordsapi-kinds}

Perform the kinds operation on `CcbCoordsApi`.

- **Parameters**
    - None
- **Returns**
    - `string[]`: Supported named coordinate frame tags.

<!-- ccb-lua-function:CcbCoordsApi.line -->
#### `CcbCoordsApi.line(from, to, max_points)` {#ccbcoordsapi-line}

Perform the line operation on `CcbCoordsApi`.

- **Parameters**
    - `from` (`PointCoord|TripointCoord`, **required**): Inclusive line start.
    - `to` (`PointCoord|TripointCoord`, **required**): Inclusive line end in the same frame.
    - `max_points` (`integer`, **required**): Positive cap bounded by max_range_points.
- **Returns**
    - `(PointCoord|TripointCoord)[]`

<!-- ccb-lua-function:CcbCoordsApi.point -->
#### `CcbCoordsApi.point(origin, scale, x, y)` {#ccbcoordsapi-point}

Perform the point operation on `CcbCoordsApi`.

- **Parameters**
    - `origin` (`string`, **required**): Coordinate origin tag (e.g. 'abs', 'rel', 'bub', 'om', 'omt', 'sm').
    - `scale` (`string`, **required**): Coordinate scale tag (e.g. 'ms', 'sm', 'omt', 'om', 'seg').
    - `x` (`integer`, **required**): Value for x.
    - `y` (`integer`, **required**): Value for y.
- **Returns**
    - `PointCoord`

<!-- ccb-lua-function:CcbCoordsApi.point_abs_ms -->
#### `CcbCoordsApi.point_abs_ms(x, y)` {#ccbcoordsapi-point_abs_ms}

Perform the point abs ms operation on `CcbCoordsApi`.

- **Parameters**
    - `x` (`integer`, **required**): Value for x.
    - `y` (`integer`, **required**): Value for y.
- **Returns**
    - `PointCoord`

<!-- ccb-lua-function:CcbCoordsApi.point_abs_om -->
#### `CcbCoordsApi.point_abs_om(x, y)` {#ccbcoordsapi-point_abs_om}

Perform the point abs om operation on `CcbCoordsApi`.

- **Parameters**
    - `x` (`integer`, **required**): Value for x.
    - `y` (`integer`, **required**): Value for y.
- **Returns**
    - `PointCoord`

<!-- ccb-lua-function:CcbCoordsApi.point_abs_omt -->
#### `CcbCoordsApi.point_abs_omt(x, y)` {#ccbcoordsapi-point_abs_omt}

Perform the point abs omt operation on `CcbCoordsApi`.

- **Parameters**
    - `x` (`integer`, **required**): Value for x.
    - `y` (`integer`, **required**): Value for y.
- **Returns**
    - `PointCoord`

<!-- ccb-lua-function:CcbCoordsApi.point_abs_seg -->
#### `CcbCoordsApi.point_abs_seg(x, y)` {#ccbcoordsapi-point_abs_seg}

Perform the point abs seg operation on `CcbCoordsApi`.

- **Parameters**
    - `x` (`integer`, **required**): Value for x.
    - `y` (`integer`, **required**): Value for y.
- **Returns**
    - `PointCoord`

<!-- ccb-lua-function:CcbCoordsApi.point_abs_sm -->
#### `CcbCoordsApi.point_abs_sm(x, y)` {#ccbcoordsapi-point_abs_sm}

Perform the point abs sm operation on `CcbCoordsApi`.

- **Parameters**
    - `x` (`integer`, **required**): Value for x.
    - `y` (`integer`, **required**): Value for y.
- **Returns**
    - `PointCoord`

<!-- ccb-lua-function:CcbCoordsApi.point_bub_ms -->
#### `CcbCoordsApi.point_bub_ms(x, y)` {#ccbcoordsapi-point_bub_ms}

Perform the point bub ms operation on `CcbCoordsApi`.

- **Parameters**
    - `x` (`integer`, **required**): Value for x.
    - `y` (`integer`, **required**): Value for y.
- **Returns**
    - `PointCoord`

<!-- ccb-lua-function:CcbCoordsApi.point_bub_sm -->
#### `CcbCoordsApi.point_bub_sm(x, y)` {#ccbcoordsapi-point_bub_sm}

Perform the point bub sm operation on `CcbCoordsApi`.

- **Parameters**
    - `x` (`integer`, **required**): Value for x.
    - `y` (`integer`, **required**): Value for y.
- **Returns**
    - `PointCoord`

<!-- ccb-lua-function:CcbCoordsApi.point_om_ms -->
#### `CcbCoordsApi.point_om_ms(x, y)` {#ccbcoordsapi-point_om_ms}

Perform the point om ms operation on `CcbCoordsApi`.

- **Parameters**
    - `x` (`integer`, **required**): Value for x.
    - `y` (`integer`, **required**): Value for y.
- **Returns**
    - `PointCoord`

<!-- ccb-lua-function:CcbCoordsApi.point_om_omt -->
#### `CcbCoordsApi.point_om_omt(x, y)` {#ccbcoordsapi-point_om_omt}

Perform the point om omt operation on `CcbCoordsApi`.

- **Parameters**
    - `x` (`integer`, **required**): Value for x.
    - `y` (`integer`, **required**): Value for y.
- **Returns**
    - `PointCoord`

<!-- ccb-lua-function:CcbCoordsApi.point_om_sm -->
#### `CcbCoordsApi.point_om_sm(x, y)` {#ccbcoordsapi-point_om_sm}

Perform the point om sm operation on `CcbCoordsApi`.

- **Parameters**
    - `x` (`integer`, **required**): Value for x.
    - `y` (`integer`, **required**): Value for y.
- **Returns**
    - `PointCoord`

<!-- ccb-lua-function:CcbCoordsApi.point_omt_ms -->
#### `CcbCoordsApi.point_omt_ms(x, y)` {#ccbcoordsapi-point_omt_ms}

Perform the point omt ms operation on `CcbCoordsApi`.

- **Parameters**
    - `x` (`integer`, **required**): Value for x.
    - `y` (`integer`, **required**): Value for y.
- **Returns**
    - `PointCoord`

<!-- ccb-lua-function:CcbCoordsApi.point_omt_sm -->
#### `CcbCoordsApi.point_omt_sm(x, y)` {#ccbcoordsapi-point_omt_sm}

Perform the point omt sm operation on `CcbCoordsApi`.

- **Parameters**
    - `x` (`integer`, **required**): Value for x.
    - `y` (`integer`, **required**): Value for y.
- **Returns**
    - `PointCoord`

<!-- ccb-lua-function:CcbCoordsApi.point_rel_ms -->
#### `CcbCoordsApi.point_rel_ms(x, y)` {#ccbcoordsapi-point_rel_ms}

Perform the point rel ms operation on `CcbCoordsApi`.

- **Parameters**
    - `x` (`integer`, **required**): Value for x.
    - `y` (`integer`, **required**): Value for y.
- **Returns**
    - `PointCoord`

<!-- ccb-lua-function:CcbCoordsApi.point_rel_om -->
#### `CcbCoordsApi.point_rel_om(x, y)` {#ccbcoordsapi-point_rel_om}

Perform the point rel om operation on `CcbCoordsApi`.

- **Parameters**
    - `x` (`integer`, **required**): Value for x.
    - `y` (`integer`, **required**): Value for y.
- **Returns**
    - `PointCoord`

<!-- ccb-lua-function:CcbCoordsApi.point_rel_omt -->
#### `CcbCoordsApi.point_rel_omt(x, y)` {#ccbcoordsapi-point_rel_omt}

Perform the point rel omt operation on `CcbCoordsApi`.

- **Parameters**
    - `x` (`integer`, **required**): Value for x.
    - `y` (`integer`, **required**): Value for y.
- **Returns**
    - `PointCoord`

<!-- ccb-lua-function:CcbCoordsApi.point_rel_seg -->
#### `CcbCoordsApi.point_rel_seg(x, y)` {#ccbcoordsapi-point_rel_seg}

Perform the point rel seg operation on `CcbCoordsApi`.

- **Parameters**
    - `x` (`integer`, **required**): Value for x.
    - `y` (`integer`, **required**): Value for y.
- **Returns**
    - `PointCoord`

<!-- ccb-lua-function:CcbCoordsApi.point_rel_sm -->
#### `CcbCoordsApi.point_rel_sm(x, y)` {#ccbcoordsapi-point_rel_sm}

Perform the point rel sm operation on `CcbCoordsApi`.

- **Parameters**
    - `x` (`integer`, **required**): Value for x.
    - `y` (`integer`, **required**): Value for y.
- **Returns**
    - `PointCoord`

<!-- ccb-lua-function:CcbCoordsApi.point_sm_ms -->
#### `CcbCoordsApi.point_sm_ms(x, y)` {#ccbcoordsapi-point_sm_ms}

Perform the point sm ms operation on `CcbCoordsApi`.

- **Parameters**
    - `x` (`integer`, **required**): Value for x.
    - `y` (`integer`, **required**): Value for y.
- **Returns**
    - `PointCoord`

<!-- ccb-lua-function:CcbCoordsApi.project_combine -->
#### `CcbCoordsApi.project_combine(coarse, remainder)` {#ccbcoordsapi-project_combine}

Perform the project combine operation on `CcbCoordsApi`.

- **Parameters**
    - `coarse` (`PointCoord|TripointCoord`, **required**): Coarse coordinate.
    - `remainder` (`PointCoord|TripointCoord`, **required**): Fine remainder coordinate matching the coarse scale.
- **Returns**
    - `PointCoord|TripointCoord`: Combined fine coordinate.

<!-- ccb-lua-function:CcbCoordsApi.project_remain -->
#### `CcbCoordsApi.project_remain(value, scale)` {#ccbcoordsapi-project_remain}

Perform the project remain operation on `CcbCoordsApi`.

- **Parameters**
    - `value` (`PointCoord|TripointCoord`, **required**): Value for value.
    - `scale` (`string`, **required**): Target coarse coordinate scale.
- **Returns**
    - `PointCoord|TripointCoord`: Remainder coordinate within the target scale.

<!-- ccb-lua-function:CcbCoordsApi.project_to -->
#### `CcbCoordsApi.project_to(value, scale)` {#ccbcoordsapi-project_to}

Perform the project to operation on `CcbCoordsApi`.

- **Parameters**
    - `value` (`PointCoord|TripointCoord`, **required**): Value for value.
    - `scale` (`string`, **required**): Target coordinate scale.
- **Returns**
    - `PointCoord|TripointCoord`

<!-- ccb-lua-function:CcbCoordsApi.rectangle -->
#### `CcbCoordsApi.rectangle(from, to, max_points)` {#ccbcoordsapi-rectangle}

Perform the rectangle operation on `CcbCoordsApi`.

- **Parameters**
    - `from` (`PointCoord`, **required**): Inclusive rectangle corner.
    - `to` (`PointCoord`, **required**): Inclusive opposite corner in the same frame.
    - `max_points` (`integer`, **required**): Positive cap bounded by max_range_points.
- **Returns**
    - `PointCoord[]`

<!-- ccb-lua-function:CcbCoordsApi.tripoint -->
#### `CcbCoordsApi.tripoint(origin, scale, x, y, z)` {#ccbcoordsapi-tripoint}

Perform the tripoint operation on `CcbCoordsApi`.

- **Parameters**
    - `origin` (`string`, **required**): Coordinate origin tag.
    - `scale` (`string`, **required**): Coordinate scale tag.
    - `x` (`integer`, **required**): Value for x.
    - `y` (`integer`, **required**): Value for y.
    - `z` (`integer`, **required**): Value for z.
- **Returns**
    - `TripointCoord`

<!-- ccb-lua-function:CcbCoordsApi.tripoint_abs_ms -->
#### `CcbCoordsApi.tripoint_abs_ms(x, y, z)` {#ccbcoordsapi-tripoint_abs_ms}

Perform the tripoint abs ms operation on `CcbCoordsApi`.

- **Parameters**
    - `x` (`integer`, **required**): Value for x.
    - `y` (`integer`, **required**): Value for y.
    - `z` (`integer`, **required**): Value for z.
- **Returns**
    - `TripointCoord`: Absolute map-square coordinate.

<!-- ccb-lua-function:CcbCoordsApi.tripoint_abs_om -->
#### `CcbCoordsApi.tripoint_abs_om(x, y, z)` {#ccbcoordsapi-tripoint_abs_om}

Perform the tripoint abs om operation on `CcbCoordsApi`.

- **Parameters**
    - `x` (`integer`, **required**): Value for x.
    - `y` (`integer`, **required**): Value for y.
    - `z` (`integer`, **required**): Value for z.
- **Returns**
    - `TripointCoord`

<!-- ccb-lua-function:CcbCoordsApi.tripoint_abs_omt -->
#### `CcbCoordsApi.tripoint_abs_omt(x, y, z)` {#ccbcoordsapi-tripoint_abs_omt}

Perform the tripoint abs omt operation on `CcbCoordsApi`.

- **Parameters**
    - `x` (`integer`, **required**): Value for x.
    - `y` (`integer`, **required**): Value for y.
    - `z` (`integer`, **required**): Value for z.
- **Returns**
    - `TripointCoord`: Absolute overmap-terrain coordinate.

<!-- ccb-lua-function:CcbCoordsApi.tripoint_abs_seg -->
#### `CcbCoordsApi.tripoint_abs_seg(x, y, z)` {#ccbcoordsapi-tripoint_abs_seg}

Perform the tripoint abs seg operation on `CcbCoordsApi`.

- **Parameters**
    - `x` (`integer`, **required**): Value for x.
    - `y` (`integer`, **required**): Value for y.
    - `z` (`integer`, **required**): Value for z.
- **Returns**
    - `TripointCoord`

<!-- ccb-lua-function:CcbCoordsApi.tripoint_abs_sm -->
#### `CcbCoordsApi.tripoint_abs_sm(x, y, z)` {#ccbcoordsapi-tripoint_abs_sm}

Perform the tripoint abs sm operation on `CcbCoordsApi`.

- **Parameters**
    - `x` (`integer`, **required**): Value for x.
    - `y` (`integer`, **required**): Value for y.
    - `z` (`integer`, **required**): Value for z.
- **Returns**
    - `TripointCoord`

<!-- ccb-lua-function:CcbCoordsApi.tripoint_bub_ms -->
#### `CcbCoordsApi.tripoint_bub_ms(x, y, z)` {#ccbcoordsapi-tripoint_bub_ms}

Perform the tripoint bub ms operation on `CcbCoordsApi`.

- **Parameters**
    - `x` (`integer`, **required**): Value for x.
    - `y` (`integer`, **required**): Value for y.
    - `z` (`integer`, **required**): Value for z.
- **Returns**
    - `TripointCoord`

<!-- ccb-lua-function:CcbCoordsApi.tripoint_bub_sm -->
#### `CcbCoordsApi.tripoint_bub_sm(x, y, z)` {#ccbcoordsapi-tripoint_bub_sm}

Perform the tripoint bub sm operation on `CcbCoordsApi`.

- **Parameters**
    - `x` (`integer`, **required**): Value for x.
    - `y` (`integer`, **required**): Value for y.
    - `z` (`integer`, **required**): Value for z.
- **Returns**
    - `TripointCoord`

<!-- ccb-lua-function:CcbCoordsApi.tripoint_om_ms -->
#### `CcbCoordsApi.tripoint_om_ms(x, y, z)` {#ccbcoordsapi-tripoint_om_ms}

Perform the tripoint om ms operation on `CcbCoordsApi`.

- **Parameters**
    - `x` (`integer`, **required**): Value for x.
    - `y` (`integer`, **required**): Value for y.
    - `z` (`integer`, **required**): Value for z.
- **Returns**
    - `TripointCoord`

<!-- ccb-lua-function:CcbCoordsApi.tripoint_om_omt -->
#### `CcbCoordsApi.tripoint_om_omt(x, y, z)` {#ccbcoordsapi-tripoint_om_omt}

Perform the tripoint om omt operation on `CcbCoordsApi`.

- **Parameters**
    - `x` (`integer`, **required**): Value for x.
    - `y` (`integer`, **required**): Value for y.
    - `z` (`integer`, **required**): Value for z.
- **Returns**
    - `TripointCoord`

<!-- ccb-lua-function:CcbCoordsApi.tripoint_om_sm -->
#### `CcbCoordsApi.tripoint_om_sm(x, y, z)` {#ccbcoordsapi-tripoint_om_sm}

Perform the tripoint om sm operation on `CcbCoordsApi`.

- **Parameters**
    - `x` (`integer`, **required**): Value for x.
    - `y` (`integer`, **required**): Value for y.
    - `z` (`integer`, **required**): Value for z.
- **Returns**
    - `TripointCoord`

<!-- ccb-lua-function:CcbCoordsApi.tripoint_omt_ms -->
#### `CcbCoordsApi.tripoint_omt_ms(x, y, z)` {#ccbcoordsapi-tripoint_omt_ms}

Perform the tripoint omt ms operation on `CcbCoordsApi`.

- **Parameters**
    - `x` (`integer`, **required**): Value for x.
    - `y` (`integer`, **required**): Value for y.
    - `z` (`integer`, **required**): Value for z.
- **Returns**
    - `TripointCoord`

<!-- ccb-lua-function:CcbCoordsApi.tripoint_omt_sm -->
#### `CcbCoordsApi.tripoint_omt_sm(x, y, z)` {#ccbcoordsapi-tripoint_omt_sm}

Perform the tripoint omt sm operation on `CcbCoordsApi`.

- **Parameters**
    - `x` (`integer`, **required**): Value for x.
    - `y` (`integer`, **required**): Value for y.
    - `z` (`integer`, **required**): Value for z.
- **Returns**
    - `TripointCoord`

<!-- ccb-lua-function:CcbCoordsApi.tripoint_rel_ms -->
#### `CcbCoordsApi.tripoint_rel_ms(x, y, z)` {#ccbcoordsapi-tripoint_rel_ms}

Perform the tripoint rel ms operation on `CcbCoordsApi`.

- **Parameters**
    - `x` (`integer`, **required**): Value for x.
    - `y` (`integer`, **required**): Value for y.
    - `z` (`integer`, **required**): Value for z.
- **Returns**
    - `TripointCoord`: Relative map-square offset.

<!-- ccb-lua-function:CcbCoordsApi.tripoint_rel_om -->
#### `CcbCoordsApi.tripoint_rel_om(x, y, z)` {#ccbcoordsapi-tripoint_rel_om}

Perform the tripoint rel om operation on `CcbCoordsApi`.

- **Parameters**
    - `x` (`integer`, **required**): Value for x.
    - `y` (`integer`, **required**): Value for y.
    - `z` (`integer`, **required**): Value for z.
- **Returns**
    - `TripointCoord`

<!-- ccb-lua-function:CcbCoordsApi.tripoint_rel_omt -->
#### `CcbCoordsApi.tripoint_rel_omt(x, y, z)` {#ccbcoordsapi-tripoint_rel_omt}

Perform the tripoint rel omt operation on `CcbCoordsApi`.

- **Parameters**
    - `x` (`integer`, **required**): Value for x.
    - `y` (`integer`, **required**): Value for y.
    - `z` (`integer`, **required**): Value for z.
- **Returns**
    - `TripointCoord`: Relative overmap-terrain offset.

<!-- ccb-lua-function:CcbCoordsApi.tripoint_rel_seg -->
#### `CcbCoordsApi.tripoint_rel_seg(x, y, z)` {#ccbcoordsapi-tripoint_rel_seg}

Perform the tripoint rel seg operation on `CcbCoordsApi`.

- **Parameters**
    - `x` (`integer`, **required**): Value for x.
    - `y` (`integer`, **required**): Value for y.
    - `z` (`integer`, **required**): Value for z.
- **Returns**
    - `TripointCoord`

<!-- ccb-lua-function:CcbCoordsApi.tripoint_rel_sm -->
#### `CcbCoordsApi.tripoint_rel_sm(x, y, z)` {#ccbcoordsapi-tripoint_rel_sm}

Perform the tripoint rel sm operation on `CcbCoordsApi`.

- **Parameters**
    - `x` (`integer`, **required**): Value for x.
    - `y` (`integer`, **required**): Value for y.
    - `z` (`integer`, **required**): Value for z.
- **Returns**
    - `TripointCoord`

<!-- ccb-lua-function:CcbCoordsApi.tripoint_sm_ms -->
#### `CcbCoordsApi.tripoint_sm_ms(x, y, z)` {#ccbcoordsapi-tripoint_sm_ms}

Perform the tripoint sm ms operation on `CcbCoordsApi`.

- **Parameters**
    - `x` (`integer`, **required**): Value for x.
    - `y` (`integer`, **required**): Value for y.
    - `z` (`integer`, **required**): Value for z.
- **Returns**
    - `TripointCoord`

### CcbCraftingApi

<!-- ccb-lua-class:CcbCraftingApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:19796</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19796)

Data structure for ccb crafting api.

**Functions & Methods (1):**

<!-- ccb-lua-function:CcbCraftingApi.start -->
#### `CcbCraftingApi.start(character, recipe, batch, continue_while_possible)` {#ccbcraftingapi-start}

Perform the start operation on `CcbCraftingApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact avatar; NPC crafting uses activities.assign_npc_job.
    - `recipe` (`GameId`, **required**): GameId&lt;recipe&gt; currently available to the avatar.
    - `batch` (`integer`, optional): 1..1000; defaults to 1.
    - `continue_while_possible` (`boolean`, optional): Defaults to false.
- **Returns**
    - `CcbCraftingStartResult`: result Native component selection may open prompts or be cancelled; the value reports the resulting activity.

### CcbCraftingStartResult

<!-- ccb-lua-class:CcbCraftingStartResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:19793</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19793) · **Inherits:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

Data structure for ccb crafting start result.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>value?</code> | <code>CcbCraftingStartValue</code> | Configuration field for value. |

### CcbCraftingStartValue

<!-- ccb-lua-class:CcbCraftingStartValue -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:19786</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19786)

Data structure for ccb crafting start value.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>recipe</code> | <code>GameId</code> | GameId&lt;recipe&gt; |
| <code>batch</code> | <code>integer</code> | Numeric value for batch. |
| <code>continue_while_possible</code> | <code>boolean</code> | Boolean flag for continue while possible. |
| <code>craft_activity_active</code> | <code>boolean</code> | Boolean flag for craft activity active. |
| <code>activity?</code> | <code>GameId</code> | GameId&lt;activity&gt; |

### CcbCreatureDamageOptions

<!-- ccb-lua-class:CcbCreatureDamageOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14666</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14666) · **Inherits:** [<code>CcbCharacterDamageOptions</code>](#ccbcharacterdamageoptions)

Data structure for ccb creature damage options.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>source?</code> | <code>GameHandle</code> | Exact Creature source; omitted means no source. |

### CcbCreatureNearbyOptions

<!-- ccb-lua-class:CcbCreatureNearbyOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:489</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L489)

Data structure for ccb creature nearby options.

**Fields (9):**

| Field | Type | Description |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | Non-negative page offset; defaults to 0. |
| <code>limit?</code> | <code>integer</code> | Maximum entries returned (1..256). |
| <code>radius?</code> | <code>integer</code> | Search radius in map squares. |
| <code>visible_only?</code> | <code>boolean</code> | Restrict to creatures visible to the observer. |
| <code>include_avatar?</code> | <code>boolean</code> | Include the avatar in results. |
| <code>include_hallucinations?</code> | <code>boolean</code> | Include hallucination creatures. |
| <code>kind?</code> | <code>&#x27;any&#x27;&#124;&#x27;character&#x27;&#124;&#x27;avatar&#x27;&#124;&#x27;npc&#x27;&#124;&#x27;monster&#x27;</code> | Creature kind filter. |
| <code>attitude?</code> | <code>&#x27;any&#x27;&#124;&#x27;hostile&#x27;</code> | Attitude filter relative to observer. |
| <code>origin?</code> | <code>TripointCoord</code> | Explicit absolute map-square search origin; defaults to observer position. |

### CcbCreatureNearbyPage

<!-- ccb-lua-class:CcbCreatureNearbyPage -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:20526</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20526)

Data structure for ccb creature nearby page.

**Fields (14):**

| Field | Type | Description |
| --- | --- | --- |
| <code>items</code> | <code>table[]</code> | Dense bounded array of nearby creature entries (`handle`, `snapshot`, etc.). |
| <code>total</code> | <code>integer</code> | Total matching creatures before pagination. |
| <code>returned</code> | <code>integer</code> | Number of entries returned in `items`. |
| <code>offset</code> | <code>integer</code> | Requested pagination offset. |
| <code>radius</code> | <code>integer</code> | Effective search radius. |
| <code>limit</code> | <code>integer</code> | Effective page size limit. |
| <code>kind</code> | <code>string</code> | Applied creature kind filter. |
| <code>attitude</code> | <code>string</code> | Applied attitude filter. |
| <code>origin</code> | <code>TripointCoord</code> | Absolute map-square search origin. |
| <code>visible_only</code> | <code>boolean</code> | Whether results were filtered by observer vision. |
| <code>include_avatar</code> | <code>boolean</code> | Whether the avatar was eligible. |
| <code>include_hallucinations</code> | <code>boolean</code> | Whether hallucinations were eligible. |
| <code>has_more</code> | <code>boolean</code> | Whether more matches remain beyond this page. |
| <code>truncated</code> | <code>boolean</code> | Whether the full match set exceeded this page. |

### CcbCreatureSnapshot

<!-- ccb-lua-class:CcbCreatureSnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:20487</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20487)

Data structure for ccb creature snapshot.

**Fields (37):**

| Field | Type | Description |
| --- | --- | --- |
| <code>color_grading_mask?</code> | <code>CcbColorGradingMask</code> | Detached effective type or instance mask. |
| <code>kind</code> | <code>&#x27;avatar&#x27;&#124;&#x27;npc&#x27;&#124;&#x27;monster&#x27;&#124;&#x27;creature&#x27;</code> | Configuration field for kind. |
| <code>size</code> | <code>&#x27;tiny&#x27;&#124;&#x27;small&#x27;&#124;&#x27;medium&#x27;&#124;&#x27;large&#x27;&#124;&#x27;huge&#x27;&#124;&#x27;unknown&#x27;</code> | Configuration field for size. |
| <code>name</code> | <code>string</code> | String or ID for name. |
| <code>display_name</code> | <code>string</code> | String or ID for display name. |
| <code>position</code> | <code>TripointCoord</code> | 3D map coordinate for position. |
| <code>outside</code> | <code>boolean</code> | Native is_creature_outside result, including its surface-z check. |
| <code>visible?</code> | <code>boolean</code> | Present only when a separate observer was supplied. |
| <code>distance?</code> | <code>integer</code> | Present only when a separate observer was supplied. |
| <code>attitude?</code> | <code>string</code> | Present only when a separate observer was supplied. |
| <code>dead</code> | <code>boolean</code> | Boolean flag for dead. |
| <code>hallucination</code> | <code>boolean</code> | Boolean flag for hallucination. |
| <code>hp</code> | <code>integer</code> | Numeric value for hp. |
| <code>hp_max</code> | <code>integer</code> | Numeric value for hp max. |
| <code>hp_percent</code> | <code>integer</code> | Numeric value for hp percent. |
| <code>moves</code> | <code>integer</code> | Numeric value for moves. |
| <code>pain</code> | <code>integer</code> | Numeric value for pain. |
| <code>perceived_pain</code> | <code>integer</code> | Native perceived pain after applicable pain relief. |
| <code>speed</code> | <code>integer</code> | Numeric value for speed. |
| <code>power_rating</code> | <code>number</code> | Numeric value for power rating. |
| <code>speed_rating</code> | <code>number</code> | Numeric value for speed rating. |
| <code>ranged_target_size</code> | <code>number</code> | Numeric value for ranged target size. |
| <code>underwater</code> | <code>boolean</code> | Boolean flag for underwater. |
| <code>on_ground</code> | <code>boolean</code> | Boolean flag for on ground. |
| <code>digging</code> | <code>boolean</code> | Boolean flag for digging. |
| <code>warm</code> | <code>boolean</code> | Boolean flag for warm. |
| <code>has_weapon</code> | <code>boolean</code> | Boolean flag for has weapon. |
| <code>effect_count</code> | <code>integer</code> | Numeric value for effect count. |
| <code>type_id</code> | <code>string</code> | Monster type id for monsters; empty string for characters. |
| <code>friendly?</code> | <code>boolean</code> | Whether the creature is friendly (monsters and non-hostile characters). |
| <code>friendly_value?</code> | <code>integer</code> | Raw monster friendliness counter; present for monsters. |
| <code>anger?</code> | <code>integer</code> | Raw monster anger value; present for monsters. |
| <code>morale?</code> | <code>integer</code> | Raw monster morale value; present for monsters. |
| <code>difficulty?</code> | <code>number</code> | Monster difficulty rating; present for monsters. |
| <code>grab_strength?</code> | <code>integer</code> | Monster grab strength; present for monsters. |
| <code>size_index?</code> | <code>integer</code> | Numeric monster size index; present for monsters. |
| <code>vision_range?</code> | <code>integer</code> | Monster sight range; present for monsters. |

### CcbCreatureTeleportResult

<!-- ccb-lua-class:CcbCreatureTeleportResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15411</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15411) · **Inherits:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

Data structure for ccb creature teleport result.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>value?</code> | <code>CcbCreatureTeleportValue</code> | Configuration field for value. |
| <code>error?</code> | <code>CcbPlatformResultError</code> | Configuration field for error. |

### CcbCreatureTeleportValue

<!-- ccb-lua-class:CcbCreatureTeleportValue -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15403</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15403)

Data structure for ccb creature teleport value.

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>accepted</code> | <code>boolean</code> | Native teleport result. |
| <code>changed</code> | <code>boolean</code> | Whether the operation was accepted or changed position or boarding. |
| <code>scope</code> | <code>&#x27;avatar&#x27;&#124;&#x27;npc&#x27;&#124;&#x27;monster&#x27;&#124;&#x27;creature&#x27;</code> | Configuration field for scope. |
| <code>handle</code> | <code>GameHandle</code> | Exact Creature handle after the attempt. |
| <code>position</code> | <code>TripointCoord</code> | Current absolute map-square position after the attempt. |
| <code>overmap_terrain</code> | <code>TripointCoord</code> | Absolute overmap terrain derived from the new position. |

### CcbCreaturesApi

<!-- ccb-lua-class:CcbCreaturesApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:20542</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20542)

Data structure for ccb creatures api.

**Functions & Methods (17):**

<!-- ccb-lua-function:CcbCreaturesApi.at -->
#### `CcbCreaturesApi.at(position, allow_hallucination)` {#ccbcreaturesapi-at}

Perform the at operation on `CcbCreaturesApi`.

- **Parameters**
    - `position` (`TripointCoord`, **required**): Absolute map-square position.
    - `allow_hallucination` (`boolean`, optional): Include hallucinations. Defaults to true.
- **Returns**
    - `CcbResult`: result `value` is the live creature handle at the given position.

<!-- ccb-lua-function:CcbCreaturesApi.avatar -->
#### `CcbCreaturesApi.avatar()` {#ccbcreaturesapi-avatar}

Perform the avatar operation on `CcbCreaturesApi`.

- **Parameters**
    - None
- **Returns**
    - `GameHandle`: Exact handle for the active avatar.

<!-- ccb-lua-function:CcbCreaturesApi.can_see -->
#### `CcbCreaturesApi.can_see(observer, target)` {#ccbcreaturesapi-can_see}

Perform the can see operation on `CcbCreaturesApi`.

- **Parameters**
    - `observer` (`GameHandle`, **required**): Exact live Creature observer handle.
    - `target` (`GameHandle`, **required**): Exact live Creature target handle.
- **Returns**
    - `CcbResult`: result `value` is boolean, using Creature::sees.

<!-- ccb-lua-function:CcbCreaturesApi.damage -->
#### `CcbCreaturesApi.damage(target, damage_type, amount, options)` {#ccbcreaturesapi-damage}

Perform the damage operation on `CcbCreaturesApi`.

- **Parameters**
    - `target` (`GameHandle`, **required**): Exact live avatar, NPC or monster.
    - `damage_type` (`GameId`, **required**): GameId&lt;damage_type&gt;
    - `amount` (`number`, **required**): Finite -1000000..1000000.
    - `options` (`CcbCreatureDamageOptions`, optional): Value for options.
- **Returns**
    - `CcbDamageResult`: result Uses native damage and virtual HP; monsters have aggregate HP.

<!-- ccb-lua-function:CcbCreaturesApi.get_color_grading_mask -->
#### `CcbCreaturesApi.get_color_grading_mask(handle)` {#ccbcreaturesapi-get_color_grading_mask}

Perform the get color grading mask operation on `CcbCreaturesApi`.

- **Parameters**
    - `handle` (`GameHandle`, **required**): Exact live avatar, NPC or monster.
- **Returns**
    - `CcbResult`: result `value` is the effective CcbColorGradingMask or nil.

<!-- ccb-lua-function:CcbCreaturesApi.has_body_type -->
#### `CcbCreaturesApi.has_body_type(creature, body_type)` {#ccbcreaturesapi-has_body_type}

Perform the has body type operation on `CcbCreaturesApi`.

- **Parameters**
    - `creature` (`GameHandle`, **required**): Exact live Creature handle.
    - `body_type` (`string`, **required**): Native body type, such as human or blob.
- **Returns**
    - `CcbResult`: result `value` is the native body type match.

<!-- ccb-lua-function:CcbCreaturesApi.has_flag -->
#### `CcbCreaturesApi.has_flag(creature, flag)` {#ccbcreaturesapi-has_flag}

Perform the has flag operation on `CcbCreaturesApi`.

- **Parameters**
    - `creature` (`GameHandle`, **required**): Exact live Creature handle.
    - `flag` (`GameId`, **required**): GameId&lt;json_flag&#124;monster_flag&gt;. Monster flags apply to monsters only.
- **Returns**
    - `CcbResult`: result `value` is the native flag membership.

<!-- ccb-lua-function:CcbCreaturesApi.has_flag_text -->
#### `CcbCreaturesApi.has_flag_text(creature, flag)` {#ccbcreaturesapi-has_flag_text}

Query the native flag text without requiring a definition in one flag registry. Character and Monster virtual flag routing, including Monster effect flags and unknown ids, is preserved.

- **Parameters**
    - `creature` (`GameHandle`, **required**): Exact live Creature handle.
    - `flag` (`string`, **required**): Raw native flag id.
- **Returns**
    - `CcbResult`: result value is the native flag membership.

<!-- ccb-lua-function:CcbCreaturesApi.has_line_of_sight -->
#### `CcbCreaturesApi.has_line_of_sight(observer, target)` {#ccbcreaturesapi-has_line_of_sight}

Perform the has line of sight operation on `CcbCreaturesApi`.

- **Parameters**
    - `observer` (`GameHandle`, **required**): Exact live Creature observer handle.
    - `target` (`GameHandle`, **required**): Exact live Creature target handle.
- **Returns**
    - `CcbResult`: result `value` is boolean from coordinate-only map::sees at MAX_VIEW_DISTANCE.

<!-- ccb-lua-function:CcbCreaturesApi.has_species -->
#### `CcbCreaturesApi.has_species(creature, species)` {#ccbcreaturesapi-has_species}

Perform the has species operation on `CcbCreaturesApi`.

- **Parameters**
    - `creature` (`GameHandle`, **required**): Exact live Creature handle.
    - `species` (`GameId`, **required**): GameId&lt;species&gt;.
- **Returns**
    - `CcbResult`: result `value` is the native species membership.

<!-- ccb-lua-function:CcbCreaturesApi.heal -->
#### `CcbCreaturesApi.heal(target, body_part, amount)` {#ccbcreaturesapi-heal}

Perform the heal operation on `CcbCreaturesApi`.

- **Parameters**
    - `target` (`GameHandle`, **required**): Exact live avatar, NPC or monster.
    - `body_part` (`GameId`, **required**): GameId&lt;body_part&gt; present on the target.
    - `amount` (`integer`, **required**): 1..10000.
- **Returns**
    - `CcbHealingResult`: result Uses native healing; monster healing affects aggregate HP.

<!-- ccb-lua-function:CcbCreaturesApi.nearby -->
#### `CcbCreaturesApi.nearby(observer, options)` {#ccbcreaturesapi-nearby}

Perform the nearby operation on `CcbCreaturesApi`.

- **Parameters**
    - `observer` (`GameHandle`, **required**): Exact live Character observer handle.
    - `options` (`CcbCreatureNearbyOptions`, optional): Query limits and filters; results contain generation-safe handles and detached values.
- **Returns**
    - `CcbCreatureNearbyPage|CcbResult`: page Returns a bare CcbCreatureNearbyPage on valid handle, or a CcbResult error envelope (`ok = false`) on invalid handle or unavailable map.
- **Example** (Find nearby monsters within 12 tiles)

  ```lua
  local ccb = require("ccb")
  local avatar = ccb.services.handles.avatar()
  if not avatar:is_valid() then return end
  local page = ccb.services.creatures.nearby(avatar, { radius = 12, kind = "monster" })
  if page.ok == false then return end
  for _, entry in ipairs(page.items) do
      -- entry.handle 是该生物的临时引用编号
  end
  ```

<!-- ccb-lua-function:CcbCreaturesApi.player_can_see -->
#### `CcbCreaturesApi.player_can_see(target)` {#ccbcreaturesapi-player_can_see}

Perform the player can see operation on `CcbCreaturesApi`.

- **Parameters**
    - `target` (`GameHandle`, **required**): Exact live Creature target handle.
- **Returns**
    - `CcbResult`: result `value` is boolean from the active player view; this can differ from an avatar Creature's own vision.

<!-- ccb-lua-function:CcbCreaturesApi.set_color_grading_mask -->
#### `CcbCreaturesApi.set_color_grading_mask(handle, mask)` {#ccbcreaturesapi-set_color_grading_mask}

Perform the set color grading mask operation on `CcbCreaturesApi`.

- **Parameters**
    - `handle` (`GameHandle`, **required**): Exact live avatar, NPC or monster.
    - `mask` (`CcbColorGradingMask`, optional): Nil restores the type default; an empty table installs an identity override.
- **Returns**
    - `CcbResult`: result `value` is the effective CcbColorGradingMask or nil after the saved instance update.

<!-- ccb-lua-function:CcbCreaturesApi.snapshot -->
#### `CcbCreaturesApi.snapshot(handle)` {#ccbcreaturesapi-snapshot}

Perform the snapshot operation on `CcbCreaturesApi`.

- **Parameters**
    - `handle` (`GameHandle`, **required**): Exact live Creature handle.
- **Returns**
    - `CcbResult`: result `value` is a detached CcbCreatureSnapshot; stale or dead handles fail closed.

<!-- ccb-lua-function:CcbCreaturesApi.visible_monsters -->
#### `CcbCreaturesApi.visible_monsters(observer, direction)` {#ccbcreaturesapi-visible_monsters}

Perform the visible monsters operation on `CcbCreaturesApi`.

- **Parameters**
    - `observer` (`GameHandle`, **required**): Exact live avatar handle; NPC/monster/other Character handles fail closed.
    - `direction` (`string`, **required**): One of N/NE/E/SE/S/SW/W/NW/L.
- **Returns**
    - `CcbVisibleMonsterSummary|CcbResult`: summary Returns a bare CcbVisibleMonsterSummary on valid avatar handle, or a CcbResult error envelope (`ok = false`) on invalid/non-avatar handle.

<!-- ccb-lua-function:CcbCreaturesApi.volume_ml -->
#### `CcbCreaturesApi.volume_ml(creature)` {#ccbcreaturesapi-volume_ml}

Use total volume, including carried and wielded items for Characters.

- **Parameters**
    - `creature` (`GameHandle`, **required**): Exact live Creature handle.
- **Returns**
    - `CcbResult`: result `value` is native volume in milliliters.

### CcbDamageResult

<!-- ccb-lua-class:CcbDamageResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14680</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14680) · **Inherits:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

Data structure for ccb damage result.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>value?</code> | <code>CcbDamageValue</code> | Configuration field for value. |

### CcbDamageValue

<!-- ccb-lua-class:CcbDamageValue -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14669</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14669)

Data structure for ccb damage value.

**Fields (9):**

| Field | Type | Description |
| --- | --- | --- |
| <code>damage_type</code> | <code>GameId</code> | GameId&lt;damage_type&gt; |
| <code>body_part</code> | <code>GameId</code> | GameId&lt;body_part&gt; |
| <code>requested</code> | <code>number</code> | Numeric value for requested. |
| <code>before</code> | <code>integer</code> | Numeric value for before. |
| <code>after</code> | <code>integer</code> | Numeric value for after. |
| <code>dealt</code> | <code>integer</code> | Numeric value for dealt. |
| <code>total_dealt</code> | <code>integer</code> | Numeric value for total dealt. |
| <code>changed</code> | <code>boolean</code> | Boolean flag for changed. |
| <code>source?</code> | <code>GameHandle</code> | Present only for an explicit creatures.damage source. |

### CcbEffectAddOptions

<!-- ccb-lua-class:CcbEffectAddOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:18921</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18921)

Data structure for ccb effect add options.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>body_part?</code> | <code>GameId</code> | Registered GameId&lt;body_part&gt;; native effects may refer to parts outside the current anatomy. |
| <code>permanent?</code> | <code>boolean</code> | Defaults to false. |
| <code>intensity?</code> | <code>integer</code> | Native signed int range (-2147483648 through |
| <code>force?</code> | <code>boolean</code> | 2147483647); defaults to zero. Nonpositive values use native default/stacking rules, not a signed delta. Bypass native immunity checks; defaults to false. |

### CcbEffectRelatedIdPage

<!-- ccb-lua-class:CcbEffectRelatedIdPage -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:19300</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19300)

Data structure for ccb effect related id page.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>items</code> | <code>GameId[]</code> | Detached related IDs. |
| <code>total</code> | <code>integer</code> | Numeric value for total. |
| <code>returned</code> | <code>integer</code> | Numeric value for returned. |
| <code>truncated</code> | <code>boolean</code> | Boolean flag for truncated. |

### CcbEffectRemovePainDeltaOptions

<!-- ccb-lua-class:CcbEffectRemovePainDeltaOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:19405</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19405)

Data structure for ccb effect remove pain delta options.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>body_part?</code> | <code>GameId&#124;string</code> | Optional GameId&lt;body_part&gt; or `"ALL"`. |
| <code>exact_base?</code> | <code>boolean</code> | When true, adjust base pain directly instead of perceived pain delta. |

### CcbEffectResistanceIds

<!-- ccb-lua-class:CcbEffectResistanceIds -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:19306</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19306)

Data structure for ccb effect resistance ids.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>mutations</code> | <code>CcbEffectRelatedIdPage</code> | Configuration field for mutations. |
| <code>effects</code> | <code>CcbEffectRelatedIdPage</code> | Configuration field for effects. |

### CcbEffectSnapshot

<!-- ccb-lua-class:CcbEffectSnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:19310</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19310)

Data structure for ccb effect snapshot.

**Fields (23):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>GameId</code> | GameId&lt;effect&gt;. |
| <code>name</code> | <code>string</code> | String or ID for name. |
| <code>description</code> | <code>string</code> | String or ID for description. |
| <code>short_description</code> | <code>string</code> | String or ID for short description. |
| <code>mod_source</code> | <code>string</code> | String or ID for mod source. |
| <code>uses_body_part_description</code> | <code>boolean</code> | Boolean flag for uses body part description. |
| <code>duration</code> | <code>TimeDuration</code> | Configuration field for duration. |
| <code>maximum_duration</code> | <code>TimeDuration</code> | Configuration field for maximum duration. |
| <code>start_time</code> | <code>TimePoint</code> | Configuration field for start time. |
| <code>intensity</code> | <code>integer</code> | Numeric value for intensity. |
| <code>maximum_intensity</code> | <code>integer</code> | Numeric value for maximum intensity. |
| <code>maximum_effective_intensity</code> | <code>integer</code> | Numeric value for maximum effective intensity. |
| <code>effective_intensity</code> | <code>integer</code> | Numeric value for effective intensity. |
| <code>permanent</code> | <code>boolean</code> | Boolean flag for permanent. |
| <code>impairs_movement</code> | <code>boolean</code> | Boolean flag for impairs movement. |
| <code>harmful_cough</code> | <code>boolean</code> | Boolean flag for harmful cough. |
| <code>duration_add_percent</code> | <code>integer</code> | Numeric value for duration add percent. |
| <code>intensity_add</code> | <code>integer</code> | Numeric value for intensity add. |
| <code>intensity_duration</code> | <code>TimeDuration</code> | Configuration field for intensity duration. |
| <code>body_part?</code> | <code>GameId</code> | GameId&lt;body_part&gt;; absent for an unqualified effect. |
| <code>resisted_by</code> | <code>CcbEffectResistanceIds</code> | Configuration field for resisted by. |
| <code>blocks_effects</code> | <code>CcbEffectRelatedIdPage</code> | Configuration field for blocks effects. |
| <code>removes_effects</code> | <code>CcbEffectRelatedIdPage</code> | Configuration field for removes effects. |

### CcbEffectSnapshotResult

<!-- ccb-lua-class:CcbEffectSnapshotResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:19342</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19342) · **Inherits:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

Data structure for ccb effect snapshot result.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>value?</code> | <code>CcbEffectSnapshot</code> | Configuration field for value. |

### CcbEffectUpdateOptions

<!-- ccb-lua-class:CcbEffectUpdateOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:19335</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19335)

Data structure for ccb effect update options.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>body_part?</code> | <code>GameId</code> | Optional GameId&lt;body_part&gt;. |
| <code>duration?</code> | <code>TimeDuration</code> | Target or updated duration. |
| <code>intensity?</code> | <code>integer</code> | Target intensity. |
| <code>permanent?</code> | <code>boolean</code> | Whether the effect is permanent. |
| <code>force?</code> | <code>boolean</code> | Apply even when resisted. |

### CcbEffectsApi

<!-- ccb-lua-class:CcbEffectsApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:19345</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19345)

Data structure for ccb effects api.

**Functions & Methods (9):**

<!-- ccb-lua-function:CcbEffectsApi.add -->
#### `CcbEffectsApi.add(creature, effect, duration, options)` {#ccbeffectsapi-add}

Apply an effect through native Creature rules. Nonpositive duration is preserved; it still applies immediately and expires when native effect processing runs. (-2147483648 through 2147483647); effect definition applies its own maximum duration.

- **Parameters**
    - `creature` (`GameHandle`, **required**): Exact live Creature handle; Character or monster.
    - `effect` (`GameId`, **required**): Value for effect.
    - `duration` (`TimeDuration`, **required**): Native signed int turn range
    - `options` (`CcbEffectAddOptions`, optional): Value for options.
- **Returns**
    - `CcbResult`
- **Example** (Add a 30-turn status effect to the avatar)

  ```lua
  local ccb = require("ccb")
  local avatar = ccb.services.handles.avatar()
  if not avatar:is_valid() then return end
  local eff = ccb.services.types.id("effect_type", "my_boost")
  local dur = ccb.services.time.duration_from_turns(30)
  ccb.services.effects.add(avatar, eff, dur, { intensity = 1 })
  ```

<!-- ccb-lua-function:CcbEffectsApi.adjust_intensity -->
#### `CcbEffectsApi.adjust_intensity(creature, effect, delta, body_part)` {#ccbeffectsapi-adjust_intensity}

Perform the adjust intensity operation on `CcbEffectsApi`.

- **Parameters**
    - `creature` (`GameHandle`, **required**): Exact live Creature handle; Character or monster.
    - `effect` (`GameId`, **required**): GameId&lt;effect&gt;.
    - `delta` (`integer`, **required**): Signed intensity delta.
    - `body_part` (`GameId`, optional): Optional GameId&lt;body_part&gt;.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbEffectsApi.exact_intensity -->
#### `CcbEffectsApi.exact_intensity(creature, effect, body_part)` {#ccbeffectsapi-exact_intensity}

Inspect the effect for one exact body part. Omit the part for whole-body effects.

- **Parameters**
    - `creature` (`GameHandle`, **required**): Exact live Creature handle.
    - `effect` (`GameId`, **required**): GameId&lt;effect&gt;. Unknown effect IDs count as absent.
    - `body_part` (`GameId`, optional): GameId&lt;body_part&gt;.
- **Returns**
    - `CcbResult`: result `value` is native intensity or nil if absent.

<!-- ccb-lua-function:CcbEffectsApi.get -->
#### `CcbEffectsApi.get(creature, effect, body_part)` {#ccbeffectsapi-get}

Read a detached effect snapshot. Absence returns not_found; other failures must not be treated as absence.

- **Parameters**
    - `creature` (`GameHandle`, **required**): Exact live Creature handle; Character or monster.
    - `effect` (`GameId`, **required**): GameId&lt;effect&gt;.
    - `body_part` (`GameId`, optional): Registered part ID; current anatomy membership is not required. Omit for native unqualified lookup.
- **Returns**
    - `CcbEffectSnapshotResult`

<!-- ccb-lua-function:CcbEffectsApi.has -->
#### `CcbEffectsApi.has(creature, effect, body_part, intensity)` {#ccbeffectsapi-has}

Inspect one effect on the explicit Creature; compose any-of queries with Lua `or`.

- **Parameters**
    - `creature` (`GameHandle`, **required**): Exact live Creature handle; Character or monster.
    - `effect` (`GameId`, **required**): Value for effect.
    - `body_part` (`GameId`, optional): Registered part ID; current anatomy membership is not required. Omit to use native bp_null lookup, which matches effects on any body part.
    - `intensity` (`number`, optional): Finite minimum intensity from -1000000 through 1000000.
- **Returns**
    - `CcbResult`: result `value` is boolean.

<!-- ccb-lua-function:CcbEffectsApi.list -->
#### `CcbEffectsApi.list(creature, limit)` {#ccbeffectsapi-list}

Perform the list operation on `CcbEffectsApi`.

- **Parameters**
    - `creature` (`GameHandle`, **required**): Exact live Creature handle; Character or monster.
    - `limit` (`integer`, optional): Maximum number of active effect snapshots returned.
- **Returns**
    - `CcbResult`: result `value` is a bounded page of detached CcbEffectSnapshot entries.

<!-- ccb-lua-function:CcbEffectsApi.remove -->
#### `CcbEffectsApi.remove(creature, effect, body_part)` {#ccbeffectsapi-remove}

Remove an effect by native body-part semantics; bp_null removes all instances.

- **Parameters**
    - `creature` (`GameHandle`, **required**): Exact live Creature handle; Character or monster.
    - `effect` (`GameId`, **required**): Value for effect.
    - `body_part` (`GameId`, optional): Registered part ID; need not match current anatomy. Omit to use native bp_null, which removes all instances.
- **Returns**
    - `CcbResult`: result `value` is whether any instance was removed.

<!-- ccb-lua-function:CcbEffectsApi.remove_with_pain_delta -->
#### `CcbEffectsApi.remove_with_pain_delta(character, effect, delta, options)` {#ccbeffectsapi-remove_with_pain_delta}

Remove an effect and apply a coupled pain delta inside one pain reaction scope.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character handle.
    - `effect` (`GameId`, **required**): GameId&lt;effect&gt;.
    - `delta` (`integer`, **required**): Signed pain delta to apply.
    - `options` (`CcbEffectRemovePainDeltaOptions`, optional): Value for options.
- **Returns**
    - `CcbResult`: result `value` is boolean.

<!-- ccb-lua-function:CcbEffectsApi.update -->
#### `CcbEffectsApi.update(creature, effect, options)` {#ccbeffectsapi-update}

Perform the update operation on `CcbEffectsApi`.

- **Parameters**
    - `creature` (`GameHandle`, **required**): Exact live Creature handle; Character or monster.
    - `effect` (`GameId`, **required**): GameId&lt;effect&gt;.
    - `options` (`CcbEffectUpdateOptions`, **required**): Value for options.
- **Returns**
    - `CcbResult`

### CcbEnumsApi

<!-- ccb-lua-class:CcbEnumsApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:16278</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16278)

Data structure for ccb enums api.

**Functions & Methods (5):**

<!-- ccb-lua-function:CcbEnumsApi.describe -->
#### `CcbEnumsApi.describe(kind)` {#ccbenumsapi-describe}

Perform the describe operation on `CcbEnumsApi`.

- **Parameters**
    - `kind` (`string`, **required**): Native enum kind name.
- **Returns**
    - `table`: Detached descriptor for the enum kind.

<!-- ccb-lua-function:CcbEnumsApi.has -->
#### `CcbEnumsApi.has(kind, name)` {#ccbenumsapi-has}

Perform the has operation on `CcbEnumsApi`.

- **Parameters**
    - `kind` (`string`, **required**): Native enum kind name.
    - `name` (`string`, **required**): Enum value name to test.
- **Returns**
    - `boolean`

<!-- ccb-lua-function:CcbEnumsApi.kinds -->
#### `CcbEnumsApi.kinds()` {#ccbenumsapi-kinds}

Perform the kinds operation on `CcbEnumsApi`.

- **Parameters**
    - None
- **Returns**
    - `string[]`: Supported native enum kind names.

<!-- ccb-lua-function:CcbEnumsApi.value -->
#### `CcbEnumsApi.value(kind, name)` {#ccbenumsapi-value}

Perform the value operation on `CcbEnumsApi`.

- **Parameters**
    - `kind` (`string`, **required**): Native enum kind name.
    - `name` (`string`, **required**): Enum value name.
- **Returns**
    - `GameEnum`

<!-- ccb-lua-function:CcbEnumsApi.values -->
#### `CcbEnumsApi.values(kind, offset, limit)` {#ccbenumsapi-values}

Perform the values operation on `CcbEnumsApi`.

- **Parameters**
    - `kind` (`string`, **required**): Native enum kind name.
    - `offset` (`integer`, optional): Non-negative page offset.
    - `limit` (`integer`, optional): Bounded page limit.
- **Returns**
    - `table`: Detached bounded page of enum value names.

### CcbEnvironmentModelVector

<!-- ccb-lua-class:CcbEnvironmentModelVector -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:22201</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L22201)

Data structure for ccb environment model vector.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>x</code> | <code>number</code> | X component. |
| <code>y</code> | <code>number</code> | Y component. |
| <code>z</code> | <code>number</code> | Z component. |

### CcbEnvironmentModelsApi

<!-- ccb-lua-class:CcbEnvironmentModelsApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:22212</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L22212)

Data structure for ccb environment models api.

**Functions & Methods (3):**

<!-- ccb-lua-function:CcbEnvironmentModelsApi.ionosphere -->
#### `CcbEnvironmentModelsApi.ionosphere(altitude_km, solar_elevation_deg)` {#ccbenvironmentmodelsapi-ionosphere}

Gameplay approximation using D/E/F Chapman profiles; no space-weather inputs.

- **Parameters**
    - `altitude_km` (`number`, **required**): Altitude from 60 to 1000 km.
    - `solar_elevation_deg` (`number`, **required**): Sun elevation above local horizon, from -90 to 90 degrees.
- **Returns**
    - `CcbIonosphereSample`

<!-- ccb-lua-function:CcbEnvironmentModelsApi.near_earth_orbit -->
#### `CcbEnvironmentModelsApi.near_earth_orbit(elements, elapsed_s)` {#ccbenvironmentmodelsapi-near_earth_orbit}

Two-body propagation in an Earth-centered inertial frame with +Z north and +X at zero ascending-node longitude. No drag, precession or Earth rotation.

- **Parameters**
    - `elements` (`CcbNearEarthOrbitElements`, **required**): Orbital elements at elapsed_s = 0.
    - `elapsed_s` (`number`, **required**): Finite time offset from the supplied epoch in seconds, positive or negative.
- **Returns**
    - `CcbNearEarthOrbitState`

<!-- ccb-lua-function:CcbEnvironmentModelsApi.troposphere -->
#### `CcbEnvironmentModelsApi.troposphere(altitude_m, reference)` {#ccbenvironmentmodelsapi-troposphere}

Dry hydrostatic column with a fixed lapse rate; no humidity or weather effects.

- **Parameters**
    - `altitude_m` (`number`, **required**): Altitude above mean sea level, from -500 to 11000 m.
    - `reference` (`CcbTroposphereReference`, optional): Defaults to 0 m, 288.15 K and 101325 Pa.
- **Returns**
    - `CcbTroposphereSample`

### CcbEquipmentApi

<!-- ccb-lua-class:CcbEquipmentApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:17855</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17855)

Data structure for ccb equipment api.

**Functions & Methods (4):**

<!-- ccb-lua-function:CcbEquipmentApi.stow_current_weapon -->
#### `CcbEquipmentApi.stow_current_weapon(actor)` {#ccbequipmentapi-stow_current_weapon}

Perform the stow current weapon operation on `CcbEquipmentApi`.

- **Parameters**
    - `actor` (`GameHandle`, **required**): Exact live avatar, Character, or NPC actor handle; never inferred.
- **Returns**
    - `CcbEquipmentStowResult`: result Mirrors native branch order and does not preflight with inventory.weapon_state.can_stow. Native i_add does not report whether the physical Item was stored; invoked only means that native code ran.

<!-- ccb-lua-function:CcbEquipmentApi.unequip -->
#### `CcbEquipmentApi.unequip(actor, item, destination_holder)` {#ccbequipmentapi-unequip}

Perform the unequip operation on `CcbEquipmentApi`.

- **Parameters**
    - `actor` (`GameHandle`, **required**): Exact live avatar, Character, or NPC actor handle; never inferred.
    - `item` (`GameHandle`, **required**): Exact currently wielded or worn Item handle owned by `actor`.
    - `destination_holder` (`CcbItemHolder`, **required**): Explicit Character inventory holder for the unequipped Item; capacity is preflighted atomically.
- **Returns**
    - `CcbEquipmentResult`: result `value` is published only after the complete unequip transaction commits; `error` preserves equipment/destination on rejection.

<!-- ccb-lua-function:CcbEquipmentApi.wear -->
#### `CcbEquipmentApi.wear(actor, item, source_holder, displaced_destination)` {#ccbequipmentapi-wear}

Perform the wear operation on `CcbEquipmentApi`.

- **Parameters**
    - `actor` (`GameHandle`, **required**): Exact live avatar, Character, or NPC actor handle; never inferred.
    - `item` (`GameHandle`, **required**): Exact live Item handle; never selected by type or current-item state.
    - `source_holder` (`CcbItemHolder`, **required**): Exact holder containing `item`; Character slot must be inventory, worn, or wielded.
    - `displaced_destination` (`CcbItemHolder`, **required**): Explicit Character inventory holder for displaced Items; capacity is preflighted atomically.
- **Returns**
    - `CcbEquipmentResult`: result `value` is published only after the complete wear transaction commits; `error` preserves source/equipment/destination on rejection.

<!-- ccb-lua-function:CcbEquipmentApi.wield -->
#### `CcbEquipmentApi.wield(actor, item, source_holder, displaced_destination)` {#ccbequipmentapi-wield}

Perform the wield operation on `CcbEquipmentApi`.

- **Parameters**
    - `actor` (`GameHandle`, **required**): Exact live avatar, Character, or NPC actor handle; never inferred.
    - `item` (`GameHandle`, **required**): Exact live Item handle; never selected by type or current-item state.
    - `source_holder` (`CcbItemHolder`, **required**): Exact holder containing `item`; Character slot must be inventory, worn, or wielded.
    - `displaced_destination` (`CcbItemHolder`, **required**): Explicit Character inventory holder for displaced Items; capacity is preflighted atomically.
- **Returns**
    - `CcbEquipmentResult`: result `value` is published only after the complete wield transaction commits; `error` preserves source/equipment/destination on rejection.

### CcbEquipmentDisplacedItem

<!-- ccb-lua-class:CcbEquipmentDisplacedItem -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:17822</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17822)

Data structure for ccb equipment displaced item.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>source_uid</code> | <code>integer</code> | Display-only UID of the displaced source Item. |
| <code>source_handle_stale</code> | <code>boolean</code> | Always true after a committed displacement. |
| <code>handle</code> | <code>GameHandle</code> | New exact handle after displacement into the destination holder. |
| <code>item</code> | <code>table&lt;string, any&gt;</code> | Detached bounded snapshot of the displaced Item. |

### CcbEquipmentError

<!-- ccb-lua-class:CcbEquipmentError -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:17819</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17819) · **Inherits:** [<code>CcbPlatformResultError</code>](entrypoint-and-core.md#ccbplatformresulterror)

Data structure for ccb equipment error.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>code</code> | <code>CcbEquipmentErrorCode</code> | Stable preflight, operation, or rollback rejection. |

### CcbEquipmentResult

<!-- ccb-lua-class:CcbEquipmentResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:17842</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17842) · **Inherits:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

Data structure for ccb equipment result.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>value?</code> | <code>CcbEquipmentValue</code> | Present only after the atomic equipment transaction commits. |
| <code>error?</code> | <code>CcbEquipmentError</code> | Present when preflight, operation, or rollback rejects the request. |

### CcbEquipmentStowResult

<!-- ccb-lua-class:CcbEquipmentStowResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:17851</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17851) · **Inherits:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

Data structure for ccb equipment stow result.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>value?</code> | <code>CcbEquipmentStowValue</code> | Present when the native operation was invoked. |
| <code>error?</code> | <code>CcbEquipmentError</code> | Present when the exact actor handle is rejected. |

### CcbEquipmentStowValue

<!-- ccb-lua-class:CcbEquipmentStowValue -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:17846</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17846)

Data structure for ccb equipment stow value.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>invoked</code> | <code>true</code> | True when the native stow branch was invoked; i_add may discard the physical Item when no pocket accepts it. |
| <code>path</code> | <code>CcbEquipmentStowPath</code> | 'weapon_bionic' deactivates the selected weapon bionic; 'remove_weapon_i_add' force-runs the native physical-item path. |
| <code>bionic_deactivated?</code> | <code>boolean</code> | Native deactivate_bionic result; false does not fall through to inventory stowing. |

### CcbEquipmentValue

<!-- ccb-lua-class:CcbEquipmentValue -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:17828</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17828)

Data structure for ccb equipment value.

**Fields (12):**

| Field | Type | Description |
| --- | --- | --- |
| <code>accepted</code> | <code>true</code> | True only after the complete equipment transaction commits. |
| <code>changed</code> | <code>boolean</code> | Always true for a committed equipment operation. |
| <code>operation</code> | <code>CcbEquipmentOperation</code> | Configuration field for operation. |
| <code>source_uid</code> | <code>integer</code> | Display-only UID of the requested source Item. |
| <code>source_handle_stale</code> | <code>boolean</code> | Always true after a committed operation. |
| <code>old_handle_stale</code> | <code>boolean</code> | Alias for source_handle_stale. |
| <code>source_holder</code> | <code>CcbItemHolder</code> | Exact source holder proven during preflight. |
| <code>destination_holder</code> | <code>CcbItemHolder</code> | Explicit Character inventory destination. |
| <code>handle</code> | <code>GameHandle</code> | New exact handle for the equipped or unequipped Item. |
| <code>item</code> | <code>table&lt;string, any&gt;</code> | Detached bounded snapshot of the resulting Item. |
| <code>displaced</code> | <code>CcbEquipmentDisplacedItem[]</code> | Dense displaced-item results; empty when no Item was displaced. |
| <code>displaced_count</code> | <code>integer</code> | Number of displaced Items returned. |

### CcbFactionPage

<!-- ccb-lua-class:CcbFactionPage -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:17008</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17008)

Data structure for ccb faction page.

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>items</code> | <code>CcbFactionSnapshot[]</code> | Array list for items. |
| <code>offset</code> | <code>integer</code> | Numeric value for offset. |
| <code>limit</code> | <code>integer</code> | Numeric value for limit. |
| <code>total</code> | <code>integer</code> | Numeric value for total. |
| <code>returned</code> | <code>integer</code> | Numeric value for returned. |
| <code>has_more</code> | <code>boolean</code> | Boolean flag for has more. |

### CcbFactionPolicy

<!-- ccb-lua-class:CcbFactionPolicy -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:16988</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16988)

Data structure for ccb faction policy.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>consumes_food</code> | <code>boolean</code> | Boolean flag for consumes food. |
| <code>lone_wolf</code> | <code>boolean</code> | Boolean flag for lone wolf. |
| <code>limited_area_claim</code> | <code>boolean</code> | Boolean flag for limited area claim. |
| <code>stealing</code> | <code>&#x27;ask&#x27;&#124;&#x27;always&#x27;&#124;&#x27;never&#x27;</code> | Configuration field for stealing. |

### CcbFactionPolicyOptions

<!-- ccb-lua-class:CcbFactionPolicyOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:465</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L465)

Data structure for ccb faction policy options.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>consumes_food?</code> | <code>boolean</code> | Boolean flag for consumes food. |
| <code>stealing?</code> | <code>boolean</code> | Boolean flag for stealing. |

### CcbFactionQueryOptions

<!-- ccb-lua-class:CcbFactionQueryOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:460</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L460)

Data structure for ccb faction query options.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | Numeric value for offset. |
| <code>limit?</code> | <code>integer</code> | Numeric value for limit. |
| <code>query?</code> | <code>string</code> | String or ID for query. |

### CcbFactionRelationshipOptions

<!-- ccb-lua-class:CcbFactionRelationshipOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:469</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L469)

Data structure for ccb faction relationship options.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>kill_on_sight?</code> | <code>boolean</code> | Boolean flag for kill on sight. |
| <code>watch_your_back?</code> | <code>boolean</code> | Boolean flag for watch your back. |
| <code>share_my_stuff?</code> | <code>boolean</code> | Boolean flag for share my stuff. |
| <code>guard_your_stuff?</code> | <code>boolean</code> | Boolean flag for guard your stuff. |
| <code>lets_you_in?</code> | <code>boolean</code> | Boolean flag for lets you in. |

### CcbFactionReputation

<!-- ccb-lua-class:CcbFactionReputation -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:16973</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16973)

Data structure for ccb faction reputation.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>likes</code> | <code>integer</code> | Numeric value for likes. |
| <code>respects</code> | <code>integer</code> | Numeric value for respects. |
| <code>trusts</code> | <code>integer</code> | Numeric value for trusts. |
| <code>ranking</code> | <code>string</code> | String or ID for ranking. |
| <code>respect</code> | <code>string</code> | String or ID for respect. |

### CcbFactionResources

<!-- ccb-lua-class:CcbFactionResources -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:16980</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16980)

Data structure for ccb faction resources.

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>size</code> | <code>integer</code> | Numeric value for size. |
| <code>power</code> | <code>integer</code> | Numeric value for power. |
| <code>wealth</code> | <code>integer</code> | Numeric value for wealth. |
| <code>food_kcal</code> | <code>integer</code> | Numeric value for food kcal. |
| <code>wealth_description</code> | <code>string</code> | String or ID for wealth description. |
| <code>combat_ability</code> | <code>string</code> | String or ID for combat ability. |

### CcbFactionSnapshot

<!-- ccb-lua-class:CcbFactionSnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:16994</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16994)

Data structure for ccb faction snapshot.

**Fields (12):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>GameId</code> | GameId&lt;faction&gt; |
| <code>name</code> | <code>string</code> | String or ID for name. |
| <code>description</code> | <code>string</code> | String or ID for description. |
| <code>summary</code> | <code>string</code> | String or ID for summary. |
| <code>known_by_player</code> | <code>boolean</code> | Boolean flag for known by player. |
| <code>reputation</code> | <code>CcbFactionReputation</code> | Configuration field for reputation. |
| <code>resources</code> | <code>CcbFactionResources</code> | Configuration field for resources. |
| <code>policy</code> | <code>CcbFactionPolicy</code> | Configuration field for policy. |
| <code>currency?</code> | <code>GameId</code> | GameId&lt;item&gt; |
| <code>monster_faction?</code> | <code>GameId</code> | GameId&lt;monster_faction&gt; |
| <code>members</code> | <code>integer</code> | Numeric value for members. |
| <code>relationship_targets</code> | <code>integer</code> | Numeric value for relationship targets. |

### CcbFactionsApi

<!-- ccb-lua-class:CcbFactionsApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:17201</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17201)

Data structure for ccb factions api.

**Functions & Methods (15):**

<!-- ccb-lua-function:CcbFactionsApi.food -->
#### `CcbFactionsApi.food(id, options)` {#ccbfactionsapi-food}

Perform the food operation on `CcbFactionsApi`.

- **Parameters**
    - `id` (`GameId`, **required**): GameId&lt;faction&gt;
    - `options` (`CcbFactionQueryOptions`, optional): Bounded `offset` and `limit`.
- **Returns**
    - `CcbResult`: result `value` contains food and vitamin snapshots.

<!-- ccb-lua-function:CcbFactionsApi.for_character -->
#### `CcbFactionsApi.for_character(character)` {#ccbfactionsapi-for_character}

Perform the for character operation on `CcbFactionsApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character handle; no global player fallback.
- **Returns**
    - `CcbResult`: result `value` is the Character's faction snapshot.

<!-- ccb-lua-function:CcbFactionsApi.get -->
#### `CcbFactionsApi.get(id)` {#ccbfactionsapi-get}

Perform the get operation on `CcbFactionsApi`.

- **Parameters**
    - `id` (`GameId`, **required**): GameId&lt;faction&gt;
- **Returns**
    - `CcbResult`: result `value` is a CcbFactionSnapshot.

<!-- ccb-lua-function:CcbFactionsApi.list -->
#### `CcbFactionsApi.list(options)` {#ccbfactionsapi-list}

Perform the list operation on `CcbFactionsApi`.

- **Parameters**
    - `options` (`CcbFactionQueryOptions`, optional): `offset`, `limit`, and bounded text `query`.
- **Returns**
    - `CcbResult`: result `value` is a CcbFactionPage.

<!-- ccb-lua-function:CcbFactionsApi.members -->
#### `CcbFactionsApi.members(id, options)` {#ccbfactionsapi-members}

Perform the members operation on `CcbFactionsApi`.

- **Parameters**
    - `id` (`GameId`, **required**): GameId&lt;faction&gt;
    - `options` (`CcbFactionQueryOptions`, optional): Bounded `offset` and `limit`.
- **Returns**
    - `CcbResult`: result `value` is a bounded member page.

<!-- ccb-lua-function:CcbFactionsApi.modify_food -->
#### `CcbFactionsApi.modify_food(id, kcal)` {#ccbfactionsapi-modify_food}

Perform the modify food operation on `CcbFactionsApi`.

- **Parameters**
    - `id` (`GameId`, **required**): GameId&lt;faction&gt;
    - `kcal` (`integer`, **required**): Bounded food delta.
- **Returns**
    - `CcbResult`: result

<!-- ccb-lua-function:CcbFactionsApi.modify_reputation -->
#### `CcbFactionsApi.modify_reputation(id, deltas)` {#ccbfactionsapi-modify_reputation}

Perform the modify reputation operation on `CcbFactionsApi`.

- **Parameters**
    - `id` (`GameId`, **required**): GameId&lt;faction&gt;
    - `deltas` (`table<string, integer>`, **required**): Typed `likes`, `respects`, and/or `trusts` deltas.
- **Returns**
    - `CcbResult`: result

<!-- ccb-lua-function:CcbFactionsApi.modify_resources -->
#### `CcbFactionsApi.modify_resources(id, deltas)` {#ccbfactionsapi-modify_resources}

Perform the modify resources operation on `CcbFactionsApi`.

- **Parameters**
    - `id` (`GameId`, **required**): GameId&lt;faction&gt;
    - `deltas` (`table<string, integer>`, **required**): Typed `size`, `power`, and/or `wealth` deltas.
- **Returns**
    - `CcbResult`: result

<!-- ccb-lua-function:CcbFactionsApi.relationship -->
#### `CcbFactionsApi.relationship(id, target)` {#ccbfactionsapi-relationship}

Perform the relationship operation on `CcbFactionsApi`.

- **Parameters**
    - `id` (`GameId`, **required**): GameId&lt;faction&gt;
    - `target` (`GameId`, **required**): GameId&lt;faction&gt;
- **Returns**
    - `CcbResult`: result `value` is the typed relationship snapshot.

<!-- ccb-lua-function:CcbFactionsApi.relationships -->
#### `CcbFactionsApi.relationships(id, options)` {#ccbfactionsapi-relationships}

Perform the relationships operation on `CcbFactionsApi`.

- **Parameters**
    - `id` (`GameId`, **required**): GameId&lt;faction&gt;
    - `options` (`CcbFactionQueryOptions`, optional): Bounded `offset` and `limit`.
- **Returns**
    - `CcbResult`: result `value` is a bounded relationship page.

<!-- ccb-lua-function:CcbFactionsApi.rename -->
#### `CcbFactionsApi.rename(id, name)` {#ccbfactionsapi-rename}

Perform the rename operation on `CcbFactionsApi`.

- **Parameters**
    - `id` (`GameId`, **required**): GameId&lt;faction&gt;
    - `name` (`string`, **required**): Non-empty bounded faction name.
- **Returns**
    - `CcbResult`: result

<!-- ccb-lua-function:CcbFactionsApi.set_known -->
#### `CcbFactionsApi.set_known(id, known)` {#ccbfactionsapi-set_known}

Perform the set known operation on `CcbFactionsApi`.

- **Parameters**
    - `id` (`GameId`, **required**): GameId&lt;faction&gt;
    - `known` (`boolean`, **required**): Value for known.
- **Returns**
    - `CcbResult`: result

<!-- ccb-lua-function:CcbFactionsApi.set_policy -->
#### `CcbFactionsApi.set_policy(id, options)` {#ccbfactionsapi-set_policy}

Perform the set policy operation on `CcbFactionsApi`.

- **Parameters**
    - `id` (`GameId`, **required**): GameId&lt;faction&gt;
    - `options` (`CcbFactionPolicyOptions`, **required**): Typed `consumes_food` and/or `stealing` values.
- **Returns**
    - `CcbResult`: result

<!-- ccb-lua-function:CcbFactionsApi.set_relationship -->
#### `CcbFactionsApi.set_relationship(id, target, options)` {#ccbfactionsapi-set_relationship}

Perform the set relationship operation on `CcbFactionsApi`.

- **Parameters**
    - `id` (`GameId`, **required**): GameId&lt;faction&gt;
    - `target` (`GameId`, **required**): GameId&lt;faction&gt;
    - `options` (`CcbFactionRelationshipOptions`, **required**): Typed relationship flags.
- **Returns**
    - `CcbResult`: result

<!-- ccb-lua-function:CcbFactionsApi.set_reputation -->
#### `CcbFactionsApi.set_reputation(id, values)` {#ccbfactionsapi-set_reputation}

Sets the supplied reputation fields to absolute values and preserves omitted fields.

- **Parameters**
    - `id` (`GameId`, **required**): GameId&lt;faction&gt;
    - `values` (`table<string, integer>`, **required**): Typed `likes`, `respects`, and/or `trusts` values.
- **Returns**
    - `CcbResult`: result

### CcbFakeSpellOptions

<!-- ccb-lua-class:CcbFakeSpellOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:7350</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7350)

Data structure for ccb fake spell options.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id?</code> | <code>string</code> | String or ID for id. |
| <code>spell?</code> | <code>string</code> | String or ID for spell. |
| <code>trigger_message?</code> | <code>string&#124;LocalizedText</code> | Translatable text for trigger message. |
| <code>npc_trigger_message?</code> | <code>string&#124;LocalizedText</code> | Translatable text for npc trigger message. |
| <code>[string]</code> | <code>any</code> | Additional extension key/value entries. |

### CcbFollowersApi

<!-- ccb-lua-class:CcbFollowersApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:16304</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16304)

Data structure for ccb followers api.

**Functions & Methods (3):**

<!-- ccb-lua-function:CcbFollowersApi.add -->
#### `CcbFollowersApi.add(npc)` {#ccbfollowersapi-add}

Perform the add operation on `CcbFollowersApi`.

- **Parameters**
    - `npc` (`GameHandle`, **required**): Exact live NPC handle to add to the follower roster.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbFollowersApi.list -->
#### `CcbFollowersApi.list()` {#ccbfollowersapi-list}

Perform the list operation on `CcbFollowersApi`.

- **Parameters**
    - None
- **Returns**
    - `CcbResult`: result `value` is a detached list of persistent follower NPC snapshots/handles.

<!-- ccb-lua-function:CcbFollowersApi.remove -->
#### `CcbFollowersApi.remove(npc)` {#ccbfollowersapi-remove}

Perform the remove operation on `CcbFollowersApi`.

- **Parameters**
    - `npc` (`GameHandle`, **required**): Exact live NPC handle to remove from the follower roster.
- **Returns**
    - `CcbResult`

### CcbGameplayOptionSnapshot

<!-- ccb-lua-class:CcbGameplayOptionSnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:7618</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7618)

Data structure for ccb gameplay option snapshot.

**Fields (10):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |
| <code>type</code> | <code>string</code> | Native option type, such as string_select, string_input, bool, int, or float. |
| <code>value</code> | <code>string</code> | Native serialized value; not the localized display text. |
| <code>display_value</code> | <code>string</code> | Localized value shown to players. |
| <code>default_value</code> | <code>string</code> | Native default description. |
| <code>name</code> | <code>string</code> | Localized menu text. |
| <code>description</code> | <code>string</code> | Localized tooltip. |
| <code>page</code> | <code>string</code> | Native options page. |
| <code>hidden</code> | <code>boolean</code> | Boolean flag for hidden. |
| <code>prerequisite_satisfied</code> | <code>boolean</code> | Boolean flag for prerequisite satisfied. |

### CcbHallucinationSpawnOptions

<!-- ccb-lua-class:CcbHallucinationSpawnOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:20905</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20905)

Data structure for ccb hallucination spawn options.

**Fields (7):**

| Field | Type | Description |
| --- | --- | --- |
| <code>monster?</code> | <code>GameId</code> | Optional explicit GameId&lt;monster&gt; to hallucinate. |
| <code>min_radius?</code> | <code>integer</code> | Minimum placement radius (0..60). |
| <code>max_radius?</code> | <code>integer</code> | Maximum placement radius (0..60). |
| <code>outdoor_only?</code> | <code>boolean</code> | Restrict placement to outdoor tiles. |
| <code>indoor_only?</code> | <code>boolean</code> | Restrict placement to indoor tiles. |
| <code>open_air_allowed?</code> | <code>boolean</code> | Permit open-air placement. |
| <code>lifespan?</code> | <code>TimeDuration&#124;{minimum:TimeDuration,maximum:TimeDuration}</code> | Optional hallucination lifespan. |

### CcbHealingResult

<!-- ccb-lua-class:CcbHealingResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14691</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14691) · **Inherits:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

Data structure for ccb healing result.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>value?</code> | <code>CcbHealingValue</code> | Configuration field for value. |

### CcbHealingValue

<!-- ccb-lua-class:CcbHealingValue -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14683</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14683)

Data structure for ccb healing value.

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>body_part</code> | <code>GameId</code> | GameId&lt;body_part&gt; |
| <code>requested</code> | <code>integer</code> | Numeric value for requested. |
| <code>before</code> | <code>integer</code> | Numeric value for before. |
| <code>after</code> | <code>integer</code> | Numeric value for after. |
| <code>maximum</code> | <code>integer</code> | Numeric value for maximum. |
| <code>healed</code> | <code>integer</code> | Numeric value for healed. |

### CcbHealthDeltas

<!-- ccb-lua-class:CcbHealthDeltas -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:17166</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17166)

Data structure for ccb health deltas.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>lifestyle?</code> | <code>integer</code> | Native lifestyle delta within -200..200. |
| <code>daily_health?</code> | <code>integer</code> | Daily health delta within -200..200; requires daily_health_cap. |
| <code>daily_health_cap?</code> | <code>integer</code> | Native daily health cap within -200..200; requires daily_health. |
| <code>health_tally?</code> | <code>integer</code> | Native health tally delta within -1000000..1000000. |

### CcbHordeAlertResult

<!-- ccb-lua-class:CcbHordeAlertResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:16041</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16041)

Data structure for ccb horde alert result.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>status</code> | <code>&quot;committed&quot;</code> | Status of the single-entity commit. |
| <code>before</code> | <code>CcbHordeEntitySnapshot</code> | Detached pre-commit snapshot. |
| <code>after</code> | <code>CcbHordeEntitySnapshot</code> | Detached post-commit snapshot; the token remains valid. |

### CcbHordeDefinition

<!-- ccb-lua-class:CcbHordeDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:16113</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16113)

Data structure for ccb horde definition.

**Fields (9):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>GameId</code> | GameId&lt;monster_group&gt; Horde definition identity. |
| <code>default_monster</code> | <code>GameId&#124;nil</code> | GameId&lt;monster&gt;, if any. |
| <code>is_animal</code> | <code>boolean</code> | Whether the definition is for animals. |
| <code>replace_monster_group</code> | <code>boolean</code> | Whether the definition replaces another group. |
| <code>new_monster_group</code> | <code>GameId&#124;nil</code> | Replacement monster-group identity, if any. |
| <code>replacement_time</code> | <code>TimeDuration</code> | Replacement time. |
| <code>safe</code> | <code>boolean</code> | Whether the definition is safe. |
| <code>frequency_total</code> | <code>integer</code> | Total entry frequency. |
| <code>entries</code> | <code>CcbHordeDefinitionEntryPage</code> | Definition entries page. |

### CcbHordeDefinitionEntry

<!-- ccb-lua-class:CcbHordeDefinitionEntry -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:16084</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16084)

Data structure for ccb horde definition entry.

**Fields (11):**

| Field | Type | Description |
| --- | --- | --- |
| <code>kind</code> | <code>&quot;group&quot;&#124;&quot;monster&quot;</code> | Entry kind. |
| <code>id</code> | <code>GameId</code> | Monster or monster-group identity. |
| <code>frequency</code> | <code>integer</code> | Entry frequency. |
| <code>cost_multiplier</code> | <code>number</code> | Entry cost multiplier. |
| <code>pack_minimum</code> | <code>integer</code> | Minimum pack size. |
| <code>pack_maximum</code> | <code>integer</code> | Maximum pack size. |
| <code>starts</code> | <code>TimeDuration</code> | Entry start delay. |
| <code>ends</code> | <code>TimeDuration</code> | Entry end delay. |
| <code>lasts_forever</code> | <code>boolean</code> | Whether the entry lasts forever. |
| <code>event</code> | <code>string</code> | Holiday event name. |
| <code>conditions</code> | <code>CcbHordeStringPage</code> | Entry conditions. |

### CcbHordeDefinitionEntryPage

<!-- ccb-lua-class:CcbHordeDefinitionEntryPage -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:16097</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16097)

Data structure for ccb horde definition entry page.

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>items</code> | <code>CcbHordeDefinitionEntry[]</code> | Detached horde definition entries. |
| <code>total</code> | <code>integer</code> | Numeric value for total. |
| <code>offset</code> | <code>integer</code> | Numeric value for offset. |
| <code>limit</code> | <code>integer</code> | Numeric value for limit. |
| <code>returned</code> | <code>integer</code> | Numeric value for returned. |
| <code>has_more</code> | <code>boolean</code> | Boolean flag for has more. |

### CcbHordeDefinitionPage

<!-- ccb-lua-class:CcbHordeDefinitionPage -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:16105</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16105)

Data structure for ccb horde definition page.

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>items</code> | <code>CcbHordeDefinitionSummary[]</code> | Detached horde definitions. |
| <code>offset</code> | <code>integer</code> | Numeric value for offset. |
| <code>limit</code> | <code>integer</code> | Numeric value for limit. |
| <code>total</code> | <code>integer</code> | Numeric value for total. |
| <code>returned</code> | <code>integer</code> | Numeric value for returned. |
| <code>has_more</code> | <code>boolean</code> | Boolean flag for has more. |

### CcbHordeDefinitionSummary

<!-- ccb-lua-class:CcbHordeDefinitionSummary -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:16070</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16070)

Data structure for ccb horde definition summary.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>GameId</code> | GameId&lt;monster_group&gt; Horde definition identity. |
| <code>default_monster</code> | <code>GameId&#124;nil</code> | GameId&lt;monster&gt;, if any. |
| <code>entries</code> | <code>integer</code> | Number of entries in the definition. |
| <code>is_animal</code> | <code>boolean</code> | Whether the definition is for animals. |
| <code>safe</code> | <code>boolean</code> | Whether the definition is safe. |

### CcbHordeEntityCreateResult

<!-- ccb-lua-class:CcbHordeEntityCreateResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:16046</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16046) · **Inherits:** [<code>CcbHordeEntitySnapshot</code>](#ccbhordeentitysnapshot)

Data structure for ccb horde entity create result.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>status</code> | <code>&quot;committed&quot;</code> | Status of the single-entity creation commit. |

### CcbHordeEntityPage

<!-- ccb-lua-class:CcbHordeEntityPage -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15972</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15972)

Data structure for ccb horde entity page.

**Fields (11):**

| Field | Type | Description |
| --- | --- | --- |
| <code>items</code> | <code>CcbHordeEntitySnapshot[]</code> | Detached entity snapshots. |
| <code>total</code> | <code>integer</code> | Numeric value for total. |
| <code>offset</code> | <code>integer</code> | Numeric value for offset. |
| <code>limit</code> | <code>integer</code> | Numeric value for limit. |
| <code>returned</code> | <code>integer</code> | Numeric value for returned. |
| <code>has_more</code> | <code>boolean</code> | Boolean flag for has more. |
| <code>radius</code> | <code>integer</code> | Effective query radius. |
| <code>radius_z</code> | <code>integer</code> | Effective vertical query radius. |
| <code>existing_overmaps</code> | <code>integer</code> | Number of existing overmaps inspected. |
| <code>existing_only</code> | <code>boolean</code> | Always true for this bounded API. |
| <code>flavors</code> | <code>integer</code> | Effective native flavor mask. |

### CcbHordeEntityQueryOptions

<!-- ccb-lua-class:CcbHordeEntityQueryOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15927</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15927) · **Inherits:** [<code>CcbHordePageOptions</code>](#ccbhordepageoptions)

Data structure for ccb horde entity query options.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>radius?</code> | <code>integer</code> | Absolute OMT query radius from 0 through CcbHordeLimits.maximum_radius. |
| <code>radius_z?</code> | <code>integer</code> | Absolute vertical query radius from 0 through CcbHordeLimits.maximum_radius_z. |
| <code>flavors?</code> | <code>string[]</code> | Dense one-based flavor names. |
| <code>monster?</code> | <code>GameId</code> | GameId&lt;monster&gt; filter. |

### CcbHordeEntityRemoveResult

<!-- ccb-lua-class:CcbHordeEntityRemoveResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:16057</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16057) · **Inherits:** [<code>CcbHordeEntitySnapshot</code>](#ccbhordeentitysnapshot)

Data structure for ccb horde entity remove result.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>status</code> | <code>&quot;committed&quot;</code> | Status of the single removal commit. |
| <code>removed</code> | <code>boolean</code> | Always true when returned as a successful value; the token is stale afterward. |

### CcbHordeEntitySnapshot

<!-- ccb-lua-class:CcbHordeEntitySnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15958</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15958)

Data structure for ccb horde entity snapshot.

**Fields (12):**

| Field | Type | Description |
| --- | --- | --- |
| <code>token</code> | <code>HordeEntityToken</code> | Generation-bound identity token. |
| <code>position</code> | <code>TripointCoord</code> | Absolute map-square position. |
| <code>overmap_position</code> | <code>TripointCoord</code> | Absolute OMT position. |
| <code>monster</code> | <code>GameId</code> | GameId&lt;monster&gt; identity. |
| <code>name</code> | <code>string</code> | Detached monster name. |
| <code>flavor</code> | <code>&quot;active&quot;&#124;&quot;idle&quot;&#124;&quot;dormant&quot;&#124;&quot;immobile&quot;</code> | Native horde-map flavor. |
| <code>active</code> | <code>boolean</code> | Whether tracking is active. |
| <code>heavy</code> | <code>boolean</code> | Whether detailed monster state is retained. |
| <code>destination</code> | <code>TripointCoord</code> | Absolute map-square destination. |
| <code>tracking_intensity</code> | <code>integer</code> | Native tracking intensity. |
| <code>moves</code> | <code>integer</code> | Native movement counter. |
| <code>last_processed</code> | <code>TimePoint</code> | Native last-processed turn. |

### CcbHordeLegacyGroupCreateResult

<!-- ccb-lua-class:CcbHordeLegacyGroupCreateResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:16054</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16054) · **Inherits:** [<code>CcbHordeLegacyGroupSnapshot</code>](#ccbhordelegacygroupsnapshot)

Data structure for ccb horde legacy group create result.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>status</code> | <code>&quot;committed&quot;</code> | Status of the single-group creation commit. |

### CcbHordeLegacyGroupOptions

<!-- ccb-lua-class:CcbHordeLegacyGroupOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15938</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15938)

Data structure for ccb horde legacy group options.

**Fields (9):**

| Field | Type | Description |
| --- | --- | --- |
| <code>group</code> | <code>GameId</code> | GameId&lt;monster_group&gt; to instantiate. |
| <code>position</code> | <code>TripointCoord</code> | Absolute submap insertion position. |
| <code>population?</code> | <code>integer</code> | Population from 0 through CcbHordeLimits.maximum_legacy_population. |
| <code>interest?</code> | <code>integer</code> | Interest from 15 through 100. |
| <code>dying?</code> | <code>boolean</code> | Whether native decay is enabled. |
| <code>horde?</code> | <code>boolean</code> | Whether this is a horde group. |
| <code>behavior?</code> | <code>&quot;none&quot;&#124;&quot;city&quot;&#124;&quot;roam&quot;&#124;&quot;nemesis&quot;</code> | Native horde behavior. |
| <code>target?</code> | <code>TripointCoord</code> | Absolute submap target on the group's z-level. |
| <code>nemesis_target?</code> | <code>TripointCoord</code> | Absolute submap nemesis target on the group's z-level. |

### CcbHordeLegacyGroupPage

<!-- ccb-lua-class:CcbHordeLegacyGroupPage -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:16015</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16015)

Data structure for ccb horde legacy group page.

**Fields (11):**

| Field | Type | Description |
| --- | --- | --- |
| <code>items</code> | <code>CcbHordeLegacyGroupSnapshot[]</code> | Detached legacy-group snapshots. |
| <code>offset</code> | <code>integer</code> | Numeric value for offset. |
| <code>limit</code> | <code>integer</code> | Numeric value for limit. |
| <code>total</code> | <code>integer</code> | Numeric value for total. |
| <code>returned</code> | <code>integer</code> | Numeric value for returned. |
| <code>has_more</code> | <code>boolean</code> | Boolean flag for has more. |
| <code>radius</code> | <code>integer</code> | Effective query radius. |
| <code>radius_z</code> | <code>integer</code> | Effective vertical query radius. |
| <code>horde_only</code> | <code>boolean</code> | Effective horde-only filter. |
| <code>existing_overmaps</code> | <code>integer</code> | Number of existing overmaps inspected. |
| <code>existing_only</code> | <code>boolean</code> | Always true for this bounded API. |

### CcbHordeLegacyGroupRemoveResult

<!-- ccb-lua-class:CcbHordeLegacyGroupRemoveResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:16066</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16066) · **Inherits:** [<code>CcbHordeLegacyGroupSnapshot</code>](#ccbhordelegacygroupsnapshot)

Data structure for ccb horde legacy group remove result.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>status</code> | <code>&quot;committed&quot;</code> | Status of the single removal commit. |
| <code>removed</code> | <code>boolean</code> | Always true when returned as a successful value; the token is stale afterward. |

### CcbHordeLegacyGroupSnapshot

<!-- ccb-lua-class:CcbHordeLegacyGroupSnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15997</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15997)

Data structure for ccb horde legacy group snapshot.

**Fields (16):**

| Field | Type | Description |
| --- | --- | --- |
| <code>token</code> | <code>LegacyHordeToken</code> | Generation-bound identity token. |
| <code>group</code> | <code>GameId</code> | GameId&lt;monster_group&gt; identity. |
| <code>position</code> | <code>TripointCoord</code> | Absolute submap position. |
| <code>overmap_position</code> | <code>TripointCoord</code> | Absolute OMT position. |
| <code>target</code> | <code>TripointCoord</code> | Absolute submap target. |
| <code>nemesis_target</code> | <code>TripointCoord</code> | Absolute submap target. |
| <code>population</code> | <code>integer</code> | Native population when no individual monsters are tracked. |
| <code>tracked_monsters</code> | <code>integer</code> | Number of individually tracked monsters. |
| <code>interest</code> | <code>integer</code> | Native interest. |
| <code>dying</code> | <code>boolean</code> | Native decay flag. |
| <code>horde</code> | <code>boolean</code> | Native horde flag. |
| <code>behavior</code> | <code>&quot;none&quot;&#124;&quot;city&quot;&#124;&quot;roam&quot;&#124;&quot;nemesis&quot;</code> | Native behavior. |
| <code>empty</code> | <code>boolean</code> | Whether the group is empty. |
| <code>safe</code> | <code>boolean</code> | Native safety classification. |
| <code>average_speed</code> | <code>number</code> | Native average speed. |
| <code>monsters</code> | <code>CcbHordeLegacyMonsterPage</code> | Bounded tracked-monster page. |

### CcbHordeLegacyGroupUpdateOptions

<!-- ccb-lua-class:CcbHordeLegacyGroupUpdateOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15949</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15949)

Data structure for ccb horde legacy group update options.

**Fields (7):**

| Field | Type | Description |
| --- | --- | --- |
| <code>population?</code> | <code>integer</code> | Population from 0 through CcbHordeLimits.maximum_legacy_population. |
| <code>interest?</code> | <code>integer</code> | Interest from 15 through 100. |
| <code>dying?</code> | <code>boolean</code> | Whether native decay is enabled. |
| <code>horde?</code> | <code>boolean</code> | Whether this is a horde group. |
| <code>behavior?</code> | <code>&quot;none&quot;&#124;&quot;city&quot;&#124;&quot;roam&quot;&#124;&quot;nemesis&quot;</code> | Native horde behavior. |
| <code>target?</code> | <code>TripointCoord</code> | Absolute submap target on the group's z-level. |
| <code>nemesis_target?</code> | <code>TripointCoord</code> | Absolute submap target on the group's z-level. |

### CcbHordeLegacyGroupUpdateResult

<!-- ccb-lua-class:CcbHordeLegacyGroupUpdateResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:16049</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16049)

Data structure for ccb horde legacy group update result.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>status</code> | <code>&quot;committed&quot;</code> | Status of the single-group commit. |
| <code>before</code> | <code>CcbHordeLegacyGroupSnapshot</code> | Detached pre-commit snapshot. |
| <code>after</code> | <code>CcbHordeLegacyGroupSnapshot</code> | Detached post-commit snapshot; the token remains valid. |

### CcbHordeLegacyMonsterPage

<!-- ccb-lua-class:CcbHordeLegacyMonsterPage -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15990</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15990)

Data structure for ccb horde legacy monster page.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>items</code> | <code>CcbHordeLegacyMonsterSnapshot[]</code> | Detached tracked-monster snapshots. |
| <code>total</code> | <code>integer</code> | Total tracked monsters. |
| <code>limit</code> | <code>integer</code> | Fixed native safety limit. |
| <code>returned</code> | <code>integer</code> | Numeric value for returned. |
| <code>truncated</code> | <code>boolean</code> | True when the tracked-monster list exceeded the limit. |

### CcbHordeLegacyMonsterSnapshot

<!-- ccb-lua-class:CcbHordeLegacyMonsterSnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15985</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15985)

Data structure for ccb horde legacy monster snapshot.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>GameId</code> | GameId&lt;monster&gt; identity. |
| <code>name</code> | <code>string</code> | Detached monster name. |
| <code>position</code> | <code>TripointCoord</code> | Absolute map-square position. |

### CcbHordeLegacyQueryOptions

<!-- ccb-lua-class:CcbHordeLegacyQueryOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15933</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15933) · **Inherits:** [<code>CcbHordePageOptions</code>](#ccbhordepageoptions)

Data structure for ccb horde legacy query options.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>radius?</code> | <code>integer</code> | Absolute OMT query radius from 0 through CcbHordeLimits.maximum_radius. |
| <code>radius_z?</code> | <code>integer</code> | Absolute vertical query radius from 0 through CcbHordeLimits.maximum_radius_z. |
| <code>horde_only?</code> | <code>boolean</code> | Restrict results to legacy groups marked as hordes. |

### CcbHordeLimits

<!-- ccb-lua-class:CcbHordeLimits -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15890</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15890)

Data structure for ccb horde limits.

**Fields (9):**

| Field | Type | Description |
| --- | --- | --- |
| <code>maximum_radius</code> | <code>integer</code> | Maximum supported horde query radius. |
| <code>maximum_radius_z</code> | <code>integer</code> | Maximum supported vertical horde query radius. |
| <code>maximum_limit</code> | <code>integer</code> | Maximum number of horde results per query. |
| <code>maximum_offset</code> | <code>integer</code> | Maximum horde query offset. |
| <code>maximum_tracking_intensity</code> | <code>integer</code> | Maximum supported horde tracking intensity. |
| <code>maximum_signal_power</code> | <code>integer</code> | Maximum supported broadcast signal power. |
| <code>maximum_legacy_population</code> | <code>integer</code> | Maximum supported legacy horde population. |
| <code>flavors</code> | <code>string[]</code> | Supported horde flavors. |
| <code>existing_only</code> | <code>boolean</code> | Whether live horde entities/groups are restricted to existing overmaps. |

### CcbHordeMonsterPage

<!-- ccb-lua-class:CcbHordeMonsterPage -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:16124</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16124)

Data structure for ccb horde monster page.

**Fields (8):**

| Field | Type | Description |
| --- | --- | --- |
| <code>items</code> | <code>GameId[]</code> | GameId&lt;monster&gt; identities. |
| <code>group</code> | <code>GameId</code> | GameId&lt;monster_group&gt; Horde definition identity. |
| <code>recursive</code> | <code>boolean</code> | Whether recursively referenced groups were included. |
| <code>offset</code> | <code>integer</code> | Numeric value for offset. |
| <code>limit</code> | <code>integer</code> | Numeric value for limit. |
| <code>total</code> | <code>integer</code> | Numeric value for total. |
| <code>returned</code> | <code>integer</code> | Numeric value for returned. |
| <code>has_more</code> | <code>boolean</code> | Boolean flag for has more. |

### CcbHordeMonsterQuery

<!-- ccb-lua-class:CcbHordeMonsterQuery -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:16149</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16149) · **Inherits:** [<code>CcbHordePageOptions</code>](#ccbhordepageoptions)

Data structure for ccb horde monster query.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>order?</code> | <code>&quot;id&quot;&#124;&quot;native&quot;</code> | Default id sorts and deduplicates; native retains original order and duplicate occurrences. |

### CcbHordePageOptions

<!-- ccb-lua-class:CcbHordePageOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15923</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15923)

Data structure for ccb horde page options.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | Non-negative bounded page offset. |
| <code>limit?</code> | <code>integer</code> | Page size, capped by CcbHordeLimits.maximum_limit. |

### CcbHordeSignalResult

<!-- ccb-lua-class:CcbHordeSignalResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:16061</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16061)

Data structure for ccb horde signal result.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>status</code> | <code>&quot;broadcast&quot;</code> | Status of the completed signal broadcast. |
| <code>center</code> | <code>TripointCoord</code> | Absolute map-square origin after native submap normalization. |
| <code>signal_power</code> | <code>integer</code> | Broadcast signal power. |

### CcbHordeStringPage

<!-- ccb-lua-class:CcbHordeStringPage -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:16077</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16077)

Data structure for ccb horde string page.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>items</code> | <code>string[]</code> | Detached strings. |
| <code>total</code> | <code>integer</code> | Numeric value for total. |
| <code>limit</code> | <code>integer</code> | Numeric value for limit. |
| <code>returned</code> | <code>integer</code> | Numeric value for returned. |
| <code>truncated</code> | <code>boolean</code> | Boolean flag for truncated. |

### CcbHordeSummary

<!-- ccb-lua-class:CcbHordeSummary -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:16028</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16028)

Data structure for ccb horde summary.

**Fields (11):**

| Field | Type | Description |
| --- | --- | --- |
| <code>position</code> | <code>TripointCoord</code> | Absolute OMT query center. |
| <code>entities</code> | <code>integer</code> | Number of horde entities. |
| <code>active</code> | <code>integer</code> | Active entity count. |
| <code>idle</code> | <code>integer</code> | Idle entity count. |
| <code>dormant</code> | <code>integer</code> | Dormant entity count. |
| <code>immobile</code> | <code>integer</code> | Immobile entity count. |
| <code>legacy_hordes</code> | <code>integer</code> | Number of legacy horde groups. |
| <code>legacy_population</code> | <code>integer</code> | Estimated legacy population. |
| <code>estimated_size</code> | <code>integer</code> | Combined bounded estimate. |
| <code>has_horde</code> | <code>boolean</code> | Whether any matching horde exists. |
| <code>existing_only</code> | <code>boolean</code> | Always true for this bounded API. |

### CcbHordesApi

<!-- ccb-lua-class:CcbHordesApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:16134</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16134)

Data structure for ccb hordes api.

**Functions & Methods (17):**

<!-- ccb-lua-function:CcbHordesApi.alert_entity -->
#### `CcbHordesApi.alert_entity(token, destination, intensity)` {#ccbhordesapi-alert_entity}

Perform the alert entity operation on `CcbHordesApi`.

- **Parameters**
    - `token` (`HordeEntityToken`, **required**): Exact generation-bound entity token.
    - `destination` (`TripointCoord`, **required**): Absolute map-square destination.
    - `intensity` (`integer`, **required**): Tracking intensity from 0 through CcbHordeLimits.maximum_tracking_intensity.
- **Returns**
    - `CcbResult`: result `value` is a CcbHordeAlertResult; the token remains valid after commit.

<!-- ccb-lua-function:CcbHordesApi.broadcast_signal -->
#### `CcbHordesApi.broadcast_signal(center, signal_power)` {#ccbhordesapi-broadcast_signal}

Perform the broadcast signal operation on `CcbHordesApi`.

- **Parameters**
    - `center` (`TripointCoord`, **required**): Absolute map-square signal source; native behavior normalizes through absolute submap coordinates.
    - `signal_power` (`integer`, **required**): Signal power from 0 through CcbHordeLimits.maximum_signal_power.
- **Returns**
    - `CcbResult`: result `value` is a CcbHordeSignalResult.

<!-- ccb-lua-function:CcbHordesApi.contains -->
#### `CcbHordesApi.contains(group, monster)` {#ccbhordesapi-contains}

Perform the contains operation on `CcbHordesApi`.

- **Parameters**
    - `group` (`GameId`, **required**): GameId&lt;monster_group&gt; Horde definition identity.
    - `monster` (`GameId`, **required**): GameId&lt;monster&gt; Monster identity.
- **Returns**
    - `boolean`

<!-- ccb-lua-function:CcbHordesApi.definition -->
#### `CcbHordesApi.definition(id, options)` {#ccbhordesapi-definition}

Perform the definition operation on `CcbHordesApi`.

- **Parameters**
    - `id` (`GameId`, **required**): GameId&lt;monster_group&gt; Horde definition identity.
    - `options` (`CcbHordePageOptions`, optional): Value for options.
- **Returns**
    - `CcbHordeDefinition`

<!-- ccb-lua-function:CcbHordesApi.definitions -->
#### `CcbHordesApi.definitions(options)` {#ccbhordesapi-definitions}

Perform the definitions operation on `CcbHordesApi`.

- **Parameters**
    - `options` (`CcbHordePageOptions`, optional): Value for options.
- **Returns**
    - `CcbHordeDefinitionPage`

<!-- ccb-lua-function:CcbHordesApi.entities -->
#### `CcbHordesApi.entities(center, options)` {#ccbhordesapi-entities}

Perform the entities operation on `CcbHordesApi`.

- **Parameters**
    - `center` (`TripointCoord`, **required**): Absolute OMT query center.
    - `options` (`CcbHordeEntityQueryOptions`, optional): Value for options.
- **Returns**
    - `CcbHordeEntityPage`

<!-- ccb-lua-function:CcbHordesApi.entity -->
#### `CcbHordesApi.entity(token)` {#ccbhordesapi-entity}

Perform the entity operation on `CcbHordesApi`.

- **Parameters**
    - `token` (`HordeEntityToken`, **required**): Exact generation-bound entity token.
- **Returns**
    - `CcbResult`: result `value` is a CcbHordeEntitySnapshot.

<!-- ccb-lua-function:CcbHordesApi.legacy_group -->
#### `CcbHordesApi.legacy_group(token)` {#ccbhordesapi-legacy_group}

Perform the legacy group operation on `CcbHordesApi`.

- **Parameters**
    - `token` (`LegacyHordeToken`, **required**): Exact generation-bound legacy-group token.
- **Returns**
    - `CcbResult`: result `value` is a CcbHordeLegacyGroupSnapshot.

<!-- ccb-lua-function:CcbHordesApi.legacy_groups -->
#### `CcbHordesApi.legacy_groups(center, options)` {#ccbhordesapi-legacy_groups}

Perform the legacy groups operation on `CcbHordesApi`.

- **Parameters**
    - `center` (`TripointCoord`, **required**): Absolute OMT query center.
    - `options` (`CcbHordeLegacyQueryOptions`, optional): Value for options.
- **Returns**
    - `CcbHordeLegacyGroupPage`

<!-- ccb-lua-function:CcbHordesApi.limits -->
#### `CcbHordesApi.limits()` {#ccbhordesapi-limits}

Perform the limits operation on `CcbHordesApi`.

- **Parameters**
    - None
- **Returns**
    - `CcbHordeLimits`

<!-- ccb-lua-function:CcbHordesApi.monsters -->
#### `CcbHordesApi.monsters(id, recursive, options)` {#ccbhordesapi-monsters}

Perform the monsters operation on `CcbHordesApi`.

- **Parameters**
    - `id` (`GameId`, **required**): GameId&lt;monster_group&gt; Horde definition identity.
    - `recursive` (`boolean`, optional): Include recursively referenced groups.
    - `options` (`CcbHordeMonsterQuery`, optional): Value for options.
- **Returns**
    - `CcbHordeMonsterPage`

<!-- ccb-lua-function:CcbHordesApi.remove_entity -->
#### `CcbHordesApi.remove_entity(token)` {#ccbhordesapi-remove_entity}

Perform the remove entity operation on `CcbHordesApi`.

- **Parameters**
    - `token` (`HordeEntityToken`, **required**): Exact generation-bound entity token.
- **Returns**
    - `CcbResult`: result `value` is a CcbHordeEntityRemoveResult; the token is stale after commit.

<!-- ccb-lua-function:CcbHordesApi.remove_legacy_group -->
#### `CcbHordesApi.remove_legacy_group(token)` {#ccbhordesapi-remove_legacy_group}

Perform the remove legacy group operation on `CcbHordesApi`.

- **Parameters**
    - `token` (`LegacyHordeToken`, **required**): Exact generation-bound legacy-group token.
- **Returns**
    - `CcbResult`: result `value` is a CcbHordeLegacyGroupRemoveResult; the token is stale after commit.

<!-- ccb-lua-function:CcbHordesApi.spawn_entity -->
#### `CcbHordesApi.spawn_entity(position, monster)` {#ccbhordesapi-spawn_entity}

Perform the spawn entity operation on `CcbHordesApi`.

- **Parameters**
    - `position` (`TripointCoord`, **required**): Absolute map-square insertion position.
    - `monster` (`GameId`, **required**): GameId&lt;monster&gt; to create.
- **Returns**
    - `CcbResult`: result `value` is a CcbHordeEntityCreateResult; the returned token is valid.

<!-- ccb-lua-function:CcbHordesApi.spawn_legacy_group -->
#### `CcbHordesApi.spawn_legacy_group(options)` {#ccbhordesapi-spawn_legacy_group}

Perform the spawn legacy group operation on `CcbHordesApi`.

- **Parameters**
    - `options` (`CcbHordeLegacyGroupOptions`, **required**): Value for options.
- **Returns**
    - `CcbResult`: result `value` is a CcbHordeLegacyGroupCreateResult; the returned token is valid.

<!-- ccb-lua-function:CcbHordesApi.summary -->
#### `CcbHordesApi.summary(position)` {#ccbhordesapi-summary}

Perform the summary operation on `CcbHordesApi`.

- **Parameters**
    - `position` (`TripointCoord`, **required**): Absolute OMT query center.
- **Returns**
    - `CcbHordeSummary`

<!-- ccb-lua-function:CcbHordesApi.update_legacy_group -->
#### `CcbHordesApi.update_legacy_group(token, options)` {#ccbhordesapi-update_legacy_group}

Perform the update legacy group operation on `CcbHordesApi`.

- **Parameters**
    - `token` (`LegacyHordeToken`, **required**): Exact generation-bound legacy-group token.
    - `options` (`CcbHordeLegacyGroupUpdateOptions`, **required**): Value for options.
- **Returns**
    - `CcbResult`: result `value` is a CcbHordeLegacyGroupUpdateResult; the token remains valid after commit.

### CcbInventoryApi

<!-- ccb-lua-class:CcbInventoryApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:17547</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17547)

Data structure for ccb inventory api.

**Functions & Methods (34):**

<!-- ccb-lua-function:CcbInventoryApi.carried_items -->
#### `CcbInventoryApi.carried_items(character)` {#ccbinventoryapi-carried_items}

Return the Character's complete native inventory selection in traversal order. Includes the physical wielded item, worn items, and their nested contents.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character.
- **Returns**
    - `CcbResult`: result `value` is a dense array of exact item handles.

<!-- ccb-lua-function:CcbInventoryApi.category_count -->
#### `CcbInventoryApi.category_count(character, category)` {#ccbinventoryapi-category_count}

Perform the category count operation on `CcbInventoryApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character handle.
    - `category` (`GameId`, **required**): GameId&lt;item_category&gt;
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbInventoryApi.choose -->
#### `CcbInventoryApi.choose(character, candidates, title)` {#ccbinventoryapi-choose}

Perform the choose operation on `CcbInventoryApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character handle.
    - `candidates` (`GameHandle[]`, **required**): Exact item handles belonging to character.
    - `title` (`string`, optional): Value for title.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbInventoryApi.choose_many -->
#### `CcbInventoryApi.choose_many(character, candidates, title)` {#ccbinventoryapi-choose_many}

Perform the choose many operation on `CcbInventoryApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character handle.
    - `candidates` (`GameHandle[]`, **required**): Exact item handles belonging to character.
    - `title` (`string`, optional): Value for title.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbInventoryApi.choose_many_map -->
#### `CcbInventoryApi.choose_many_map(character, candidates, options)` {#ccbinventoryapi-choose_many_map}

Perform the choose many map operation on `CcbInventoryApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character handle.
    - `candidates` (`GameHandle[]`, **required**): Exact map item handles.
    - `options` (`CcbInventoryChoiceOptions`, optional): Value for options.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbInventoryApi.choose_map -->
#### `CcbInventoryApi.choose_map(character, candidates, options)` {#ccbinventoryapi-choose_map}

Perform the choose map operation on `CcbInventoryApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character handle.
    - `candidates` (`GameHandle[]`, **required**): Exact map item handles.
    - `options` (`CcbInventoryChoiceOptions`, optional): Value for options.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbInventoryApi.consume -->
#### `CcbInventoryApi.consume(character, item_type, count, charges)` {#ccbinventoryapi-consume}

Perform the consume operation on `CcbInventoryApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character handle.
    - `item_type` (`GameId`, **required**): GameId&lt;item&gt;
    - `count` (`integer`, optional): Value for count.
    - `charges` (`integer`, optional): Value for charges.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbInventoryApi.consume_by_type -->
#### `CcbInventoryApi.consume_by_type(character, item_type, count, charges)` {#ccbinventoryapi-consume_by_type}

Uses the native Character search, including tool charges. Unknown IDs follow the native undefined-item and missing-popup path. Insufficient charges can still fall through to the amount branch; an unmatched request opens the native missing-item popup.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character handle.
    - `item_type` (`GameId`, **required**): GameId&lt;item&gt; whose type is consumed.
    - `count` (`integer`, **required**): Native signed-int item count; negative and zero values retain native behavior.
    - `charges` (`integer`, **required**): Native signed-int charge count; matching charges may come from tools.
- **Returns**
    - `CcbResult`: result `value` is a CcbInventoryConsumeByTypeResult.

<!-- ccb-lua-function:CcbInventoryApi.consume_dialogue_sum -->
#### `CcbInventoryApi.consume_dialogue_sum(alpha, beta, participant, entries)` {#ccbinventoryapi-consume_dialogue_sum}

Apply native u_consume_item_sum/npc_consume_item_sum inventory mutations to the selected Character. Scans owned recursive inventory, nearby map items, and loaded vehicle cargo as one unordered candidate set. Rows are processed in order with shared fractional coverage. Whole-item removal spills contents; charge stacks may be decremented in place. Mutation is incremental and has no rollback. Accepts an empty array or up to 128 dense rows with finite positive amounts <= 1000000000. Unknown item IDs are native no-match values. When the requested alpha/beta participant is absent, use the other provided participant, matching mutable dialogue::actor fallback. Native debug logging for the missing-beta fallback is not reproduced.

- **Parameters**
    - `alpha` (`GameHandle|nil`, **required**): Exact live dialogue alpha Character, when proven by the caller.
    - `beta` (`GameHandle|nil`, **required**): Exact live dialogue beta Character, when proven by the caller.
    - `participant` (`CcbInventoryDialogueParticipant`, **required**): Native role requested by the effect.
    - `entries` (`CcbInventoryConsumeSumEntry[]`, **required**): Ordered dense weighted item rows.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbInventoryApi.consume_sum -->
#### `CcbInventoryApi.consume_sum(character, entries)` {#ccbinventoryapi-consume_sum}

Perform the consume sum operation on `CcbInventoryApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character handle.
    - `entries` (`table`, **required**): Value for entries.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbInventoryApi.contains -->
#### `CcbInventoryApi.contains(character, item)` {#ccbinventoryapi-contains}

Query ownership of this exact item instance, including nested, worn and wielded items.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character.
    - `item` (`GameHandle`, **required**): Exact live Item; stale identities return the normal handle error.
- **Returns**
    - `CcbResult`: result value is the native Character::has_item result.

<!-- ccb-lua-function:CcbInventoryApi.give -->
#### `CcbInventoryApi.give(character, item_type, quantity, options)` {#ccbinventoryapi-give}

Perform the give operation on `CcbInventoryApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character handle.
    - `item_type` (`GameId`, **required**): GameId&lt;item&gt;
    - `quantity` (`integer`, **required**): Value for quantity.
    - `options` (`CcbInventoryGiveOptions`, optional): Value for options.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbInventoryApi.give_group -->
#### `CcbInventoryApi.give_group(character, group, options)` {#ccbinventoryapi-give_group}

Perform the give group operation on `CcbInventoryApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character handle.
    - `group` (`GameId`, **required**): GameId&lt;item_group&gt;
    - `options` (`CcbInventoryGiveOptions`, optional): Value for options.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbInventoryApi.hand_in -->
#### `CcbInventoryApi.hand_in(character, recipient, item_type, count, charges)` {#ccbinventoryapi-hand_in}

Perform the hand in operation on `CcbInventoryApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character handle.
    - `recipient` (`GameHandle`, **required**): Exact live Character handle.
    - `item_type` (`GameId`, **required**): GameId&lt;item&gt;
    - `count` (`integer`, optional): Value for count.
    - `charges` (`integer`, optional): Value for charges.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbInventoryApi.has_item_flag -->
#### `CcbInventoryApi.has_item_flag(character, flag)` {#ccbinventoryapi-has_item_flag}

Perform the has item flag operation on `CcbInventoryApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character handle.
    - `flag` (`GameId`, **required**): GameId&lt;json_flag&gt;
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbInventoryApi.has_item_type_flag -->
#### `CcbInventoryApi.has_item_type_flag(character, flag)` {#ccbinventoryapi-has_item_type_flag}

Test item type flags as native u_has_item_with_flag/npc_has_item_with_flag conditions do. This checks flags declared on item types, not per-instance flags. An unknown but well-formed flag ID keeps the native cache behavior.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character handle.
    - `flag` (`GameId`, **required**): GameId&lt;json_flag&gt;
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbInventoryApi.has_items -->
#### `CcbInventoryApi.has_items(character, item_type, count, charges)` {#ccbinventoryapi-has_items}

Perform the has items operation on `CcbInventoryApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character handle.
    - `item_type` (`GameId`, **required**): Valid GameId&lt;item&gt; queried with native u_has_items/npc_has_items count and charge rules.
    - `count` (`integer`, **required**): Non-negative requested item count, at most 1000000000.
    - `charges` (`integer`, **required**): Non-negative requested charge count, at most 1000000000.
- **Returns**
    - `CcbResult`: boolean native-style item requirement result.

<!-- ccb-lua-function:CcbInventoryApi.has_items_sum -->
#### `CcbInventoryApi.has_items_sum(character, entries)` {#ccbinventoryapi-has_items_sum}

Perform the has items sum operation on `CcbInventoryApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character handle; counts its crafting inventory and all cargo of loaded vehicles owned by its faction.
    - `entries` (`CcbInventorySumEntry[]`, **required**): Dense array of 1..128 weighted item entries.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbInventoryApi.has_software -->
#### `CcbInventoryApi.has_software(character, software, minimum_charges, device)` {#ccbinventoryapi-has_software}

Perform the has software operation on `CcbInventoryApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character handle.
    - `software` (`GameId`, **required**): GameId&lt;item&gt;
    - `minimum_charges` (`integer`, optional): Value for minimum charges.
    - `device` (`GameId`, optional): GameId&lt;item&gt;
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbInventoryApi.has_stolen_from -->
#### `CcbInventoryApi.has_stolen_from(holder, owner)` {#ccbinventoryapi-has_stolen_from}

Search the holder's native inventory dump and test each item with `item:is_old_owner(owner, true)`, matching the legacy stolen-item condition. An item with no old-owner faction therefore matches, as it does natively.

- **Parameters**
    - `holder` (`GameHandle`, **required**): Exact live Character whose inventory is searched.
    - `owner` (`GameHandle`, **required**): Exact live Character compared with each item's old owner.
- **Returns**
    - `CcbResult`: result `value` is a boolean.

<!-- ccb-lua-function:CcbInventoryApi.has_type -->
#### `CcbInventoryApi.has_type(character, item_type)` {#ccbinventoryapi-has_type}

Check for a carried instance or a positive native charge count of this item type.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character handle.
    - `item_type` (`GameId`, **required**): GameId&lt;item&gt;.
- **Returns**
    - `CcbResult`: result value is true when the Character has the item type.

<!-- ccb-lua-function:CcbInventoryApi.has_worn_flag -->
#### `CcbInventoryApi.has_worn_flag(character, flag, body_part)` {#ccbinventoryapi-has_worn_flag}

Perform the has worn flag operation on `CcbInventoryApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character handle.
    - `flag` (`GameId`, **required**): GameId&lt;json_flag&gt;
    - `body_part` (`GameId`, optional): GameId&lt;body_part&gt;
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbInventoryApi.is_wearing -->
#### `CcbInventoryApi.is_wearing(character, item_type)` {#ccbinventoryapi-is_wearing}

Perform the is wearing operation on `CcbInventoryApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character handle.
    - `item_type` (`GameId`, **required**): GameId&lt;item&gt;
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbInventoryApi.item_radiation -->
#### `CcbInventoryApi.item_radiation(character, flag, aggregate)` {#ccbinventoryapi-item_radiation}

Perform the item radiation operation on `CcbInventoryApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character handle.
    - `flag` (`GameId`, **required**): GameId&lt;json_flag&gt;
    - `aggregate` (`'first'|'last'|'min'|'max'|'sum'|'average'`, optional): Value for aggregate.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbInventoryApi.items_of_type -->
#### `CcbInventoryApi.items_of_type(character, item_type, shuffle)` {#ccbinventoryapi-items_of_type}

Capture all exact matches in native carried-item order, including wielded, worn and nested items.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character.
    - `item_type` (`GameId`, **required**): GameId&lt;item&gt;.
    - `shuffle` (`boolean`, optional): Shuffle the matches with the native shared game RNG inside a writable callback.
- **Returns**
    - `CcbResult`: result value is a dense array of live item handles.

<!-- ccb-lua-function:CcbInventoryApi.items_with_flag -->
#### `CcbInventoryApi.items_with_flag(character, flag)` {#ccbinventoryapi-items_with_flag}

Capture all carried items with the effective native flag, in native traversal order.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character.
    - `flag` (`GameId`, **required**): GameId&lt;json_flag&gt;.
- **Returns**
    - `CcbResult`: result value is a dense array of live item handles.

<!-- ccb-lua-function:CcbInventoryApi.receive_group -->
#### `CcbInventoryApi.receive_group(character, group, options)` {#ccbinventoryapi-receive_group}

Perform the receive group operation on `CcbInventoryApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character.
    - `group` (`GameId`, **required**): GameId&lt;item_group&gt;.
    - `options` (`CcbInventoryReceiptOptions`, optional): Value for options.
- **Returns**
    - `CcbResult`: result value contains id, attempted_instances and accepted_instances. Uses native group generation and drop fallback.

<!-- ccb-lua-function:CcbInventoryApi.receive_item -->
#### `CcbInventoryApi.receive_item(character, item_type, quantity, options)` {#ccbinventoryapi-receive_item}

Deliver native-default items through native i_add_or_drop, including drop fallback. Preserves default ammunition and PRESERVE_SPAWN_LOC; charge-counted items use quantity as their charges.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character.
    - `item_type` (`GameId`, **required**): GameId&lt;item&gt;.
    - `quantity` (`integer`, **required**): Native signed-int quantity, including zero and negative values.
    - `options` (`CcbInventoryReceiptOptions`, optional): Value for options.
- **Returns**
    - `CcbResult`: result value contains id, name, attempted_instances and accepted_instances. Name is the native display text of the prepared item or container.

<!-- ccb-lua-function:CcbInventoryApi.remove_type -->
#### `CcbInventoryApi.remove_type(character, item_type)` {#ccbinventoryapi-remove_type}

Removes matching items from inventory, worn equipment, wielded item, and nested contents.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character handle.
    - `item_type` (`GameId`, **required**): GameId&lt;item&gt;
- **Returns**
    - `CcbResult`: result `value` contains the item id and matching-item removal count.

<!-- ccb-lua-function:CcbInventoryApi.resources -->
#### `CcbInventoryApi.resources(character, item_type, quantity)` {#ccbinventoryapi-resources}

Perform the resources operation on `CcbInventoryApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character handle.
    - `item_type` (`GameId`, **required**): GameId&lt;item&gt;
    - `quantity` (`integer`, **required**): Value for quantity.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbInventoryApi.transfer_by_type -->
#### `CcbInventoryApi.transfer_by_type(character, recipient, item_type, count)` {#ccbinventoryapi-transfer_by_type}

Perform the transfer by type operation on `CcbInventoryApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character inventory source.
    - `recipient` (`GameHandle`, **required**): Exact live Character recipient; transferred fragments receive this Character's faction as owner.
    - `item_type` (`GameId`, **required**): GameId&lt;item&gt;
    - `count` (`integer`, **required**): Positive quantity within 1..1000000000; charge-counted items transfer matching charges first, then native item-count fallback.
- **Returns**
    - `CcbResult`: result `value` is a CcbInventoryTransferByTypeResult. An insufficient-stock request is a successful service call with `matched = false` and no inventory mutation.

<!-- ccb-lua-function:CcbInventoryApi.weapon_state -->
#### `CcbInventoryApi.weapon_state(character)` {#ccbinventoryapi-weapon_state}

Read native weapon state without changing equipment. `can_stow` is false when the Character has no selected wielded weapon.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character handle.
- **Returns**
    - `CcbResult`: result `value` is a detached CcbInventoryWeaponState.

<!-- ccb-lua-function:CcbInventoryApi.wielded_matches -->
#### `CcbInventoryApi.wielded_matches(character, criterion)` {#ccbinventoryapi-wielded_matches}

Perform the wielded matches operation on `CcbInventoryApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character handle.
    - `criterion` (`GameId`, **required**): A json_flag, weapon_category, skill, ammunition, or material. Material matches a positive native material portion.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbInventoryApi.worn_items -->
#### `CcbInventoryApi.worn_items(character)` {#ccbinventoryapi-worn_items}

Capture all directly worn items in native carried-item order.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character.
- **Returns**
    - `CcbResult`: result value is a dense array of live item handles.

### CcbInventoryChoiceOptions

<!-- ccb-lua-class:CcbInventoryChoiceOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:476</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L476)

Data structure for ccb inventory choice options.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>title?</code> | <code>string</code> | String or ID for title. |
| <code>allow_cancel?</code> | <code>boolean</code> | Boolean flag for allow cancel. |

### CcbInventoryConsumeByTypeResult

<!-- ccb-lua-class:CcbInventoryConsumeByTypeResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:17734</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17734)

Data structure for ccb inventory consume by type result.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>GameId</code> | GameId&lt;item&gt; that was requested. |
| <code>count</code> | <code>integer</code> | Effective native item count after count-by-charges conversion. |
| <code>charges</code> | <code>integer</code> | Effective native charge count after count-by-charges conversion. |
| <code>matched</code> | <code>boolean</code> | Whether the native amount-or-charge branch matched; zero-count requests can match without changing items. |

### CcbInventoryConsumeSumEntry

<!-- ccb-lua-class:CcbInventoryConsumeSumEntry -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:17550</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17550)

Data structure for ccb inventory consume sum entry.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>item</code> | <code>GameId</code> | GameId&lt;item&gt; Static item type ID. Unknown IDs are accepted and match no items, as in native itype_id lookup. |
| <code>amount</code> | <code>number</code> | Finite positive value no greater than 1000000000. |

### CcbInventoryGiveOptions

<!-- ccb-lua-class:CcbInventoryGiveOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:480</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L480)

Data structure for ccb inventory give options.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>birthday?</code> | <code>TimePoint</code> | Configuration field for birthday. |
| <code>charges?</code> | <code>integer</code> | Numeric value for charges. |

### CcbInventoryReceiptOptions

<!-- ccb-lua-class:CcbInventoryReceiptOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:17710</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17710)

Data structure for ccb inventory receipt options.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>force_equip?</code> | <code>boolean</code> | Use native wear/wield/inventory fallback; defaults to false. This native dispatch has no success return and counts as an accepted attempt after dispatch. |
| <code>container?</code> | <code>GameId</code> | For receive_item, create one container of this item type and attempt to fill it with the requested charges before delivery. |

### CcbInventorySumEntry

<!-- ccb-lua-class:CcbInventorySumEntry -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:17639</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17639)

Data structure for ccb inventory sum entry.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>item</code> | <code>GameId</code> | GameId&lt;item&gt; queried by native item type id. |
| <code>amount</code> | <code>number</code> | Finite desired quantity in (0, 1000000000]. |

### CcbInventoryTransferByTypeResult

<!-- ccb-lua-class:CcbInventoryTransferByTypeResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:17758</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17758)

Data structure for ccb inventory transfer by type result.

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>GameId</code> | GameId&lt;item&gt; whose type was transferred. |
| <code>count</code> | <code>integer</code> | Native positive item count, interpreted as charges for charge-counted types when enough charges are available. |
| <code>matched</code> | <code>boolean</code> | Whether the native charge-first/amount-fallback inventory search found enough stock. |
| <code>kind</code> | <code>&quot;charges&quot;&#124;&quot;items&quot;&#124;&quot;none&quot;</code> | Which native inventory branch supplied the transferred fragments. |
| <code>fragments</code> | <code>integer</code> | Number of item fragments returned by the native inventory operation. |
| <code>notice</code> | <code>string</code> | Native success or missing-item popup text. |

### CcbInventoryWeaponState

<!-- ccb-lua-class:CcbInventoryWeaponState -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:17563</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17563)

Data structure for ccb inventory weapon state.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>armed</code> | <code>boolean</code> | True when the Character has a wielded item selected for attacks. |
| <code>can_stow</code> | <code>boolean</code> | Native stow result, including weapon-bionic deactivation and current storage capacity. |
| <code>can_drop</code> | <code>boolean</code> | Whether the armed Character's wielded item can be dropped. |
| <code>id?</code> | <code>GameId</code> | The native NO_UNWIELD flag prevents dropping; an unarmed Character returns false. Wielded item type id, when an item is wielded. |
| <code>uid?</code> | <code>integer</code> | Wielded item UID, when an item is wielded. |

### CcbIonosphereSample

<!-- ccb-lua-class:CcbIonosphereSample -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:22175</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L22175)

Data structure for ccb ionosphere sample.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>d_electrons_m3</code> | <code>number</code> | D-region electron density in electrons per cubic meter. |
| <code>e_electrons_m3</code> | <code>number</code> | E-region electron density in electrons per cubic meter. |
| <code>f_electrons_m3</code> | <code>number</code> | F-region electron density in electrons per cubic meter. |
| <code>total_electrons_m3</code> | <code>number</code> | Sum of all three regions. |
| <code>plasma_frequency_hz</code> | <code>number</code> | Local electron plasma frequency in Hz, not a link prediction. |

### CcbItemActivationOptions

<!-- ccb-lua-class:CcbItemActivationOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:17327</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17327)

Data structure for ccb item activation options.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>target</code> | <code>TripointCoord</code> | Required explicit absolute map-square target; no current-tile fallback. |

### CcbItemActivationResult

<!-- ccb-lua-class:CcbItemActivationResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:17330</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17330)

Data structure for ccb item activation result.

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>accepted</code> | <code>boolean</code> | Boolean flag for accepted. |
| <code>destroyed</code> | <code>boolean</code> | Boolean flag for destroyed. |
| <code>stale</code> | <code>boolean</code> | True when the input handle no longer resolves. |
| <code>method</code> | <code>string</code> | String or ID for method. |
| <code>item?</code> | <code>table&lt;string, any&gt;</code> | Detached item snapshot when still live. |
| <code>handle?</code> | <code>GameHandle</code> | Replacement/current handle when still live. |

### CcbItemActivityResult

<!-- ccb-lua-class:CcbItemActivityResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:17338</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17338)

Data structure for ccb item activity result.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>quantity</code> | <code>integer</code> | Numeric value for quantity. |
| <code>item_uid</code> | <code>integer</code> | Display-only UID; never used to resolve a handle. |
| <code>input_handle_retired</code> | <code>boolean</code> | The scheduled operation retires the input handle before it runs. |
| <code>activity</code> | <code>table&lt;string, any&gt;</code> | Detached activity snapshot. |

### CcbItemCategoriesApi

<!-- ccb-lua-class:CcbItemCategoriesApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:17386</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17386)

Data structure for ccb item categories api.

**Functions & Methods (3):**

<!-- ccb-lua-function:CcbItemCategoriesApi.set_spawn_rate -->
#### `CcbItemCategoriesApi.set_spawn_rate(id, rate)` {#ccbitemcategoriesapi-set_spawn_rate}

Perform the set spawn rate operation on `CcbItemCategoriesApi`.

- **Parameters**
    - `id` (`GameId`, **required**): GameId&lt;item_category&gt; Existing native item category.
    - `rate` (`number`, **required**): Finite multiplier in the inclusive range 0..1000000.
- **Returns**
    - `CcbResult`: result `value` is a CcbItemCategorySpawnRateResult.

<!-- ccb-lua-function:CcbItemCategoriesApi.set_spawn_rates -->
#### `CcbItemCategoriesApi.set_spawn_rates(updates)` {#ccbitemcategoriesapi-set_spawn_rates}

Perform the set spawn rates operation on `CcbItemCategoriesApi`.

- **Parameters**
    - `updates` (`CcbItemCategorySpawnRateOptions[]`, **required**): Dense one-based array of at most 256 unique category updates; all entries are validated before the commit.
- **Returns**
    - `CcbResult`: result `value` is a CcbItemCategorySpawnRateBatchResult.

<!-- ccb-lua-function:CcbItemCategoriesApi.spawn_rate -->
#### `CcbItemCategoriesApi.spawn_rate(id)` {#ccbitemcategoriesapi-spawn_rate}

Perform the spawn rate operation on `CcbItemCategoriesApi`.

- **Parameters**
    - `id` (`GameId`, **required**): GameId&lt;item_category&gt; Existing native item category.
- **Returns**
    - `CcbResult`: result `value` is the current runtime spawn-rate number.

### CcbItemCategorySpawnRateBatchResult

<!-- ccb-lua-class:CcbItemCategorySpawnRateBatchResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:17382</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17382)

Data structure for ccb item category spawn rate batch result.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>items</code> | <code>CcbItemCategorySpawnRateResult[]</code> | Results in submitted order. |
| <code>count</code> | <code>integer</code> | Number of committed unique category updates. |

### CcbItemCategorySpawnRateOptions

<!-- ccb-lua-class:CcbItemCategorySpawnRateOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:17372</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17372)

Data structure for ccb item category spawn rate options.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>GameId</code> | GameId&lt;item_category&gt; Existing native item category. |
| <code>spawn_rate</code> | <code>number</code> | Finite multiplier in the inclusive range 0..1000000. |

### CcbItemCategorySpawnRateResult

<!-- ccb-lua-class:CcbItemCategorySpawnRateResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:17376</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17376)

Data structure for ccb item category spawn rate result.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>GameId</code> | GameId&lt;item_category&gt; Category whose runtime rate was changed. |
| <code>before</code> | <code>number</code> | Runtime spawn rate before the commit. |
| <code>after</code> | <code>number</code> | Runtime spawn rate after the commit. |
| <code>changed</code> | <code>boolean</code> | Whether the runtime spawn rate changed. |

### CcbItemFaultOptions

<!-- ccb-lua-class:CcbItemFaultOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:17365</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17365)

Data structure for ccb item fault options.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>force?</code> | <code>boolean</code> | Boolean flag for force. |
| <code>message?</code> | <code>boolean</code> | Boolean flag for message. |
| <code>holder?</code> | <code>GameHandle</code> | Exact Character handle owning the item; never inferred. |

### CcbItemHolder

<!-- ccb-lua-class:CcbItemHolder -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:17273</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17273)

Data structure for ccb item holder.

**Fields (8):**

| Field | Type | Description |
| --- | --- | --- |
| <code>kind</code> | <code>&#x27;character&#x27;&#124;&#x27;map_tile&#x27;&#124;&#x27;container_pocket&#x27;&#124;&#x27;vehicle_cargo&#x27;</code> | Typed native holder kind; no item_location or string path is accepted. |
| <code>character?</code> | <code>GameHandle</code> | Exact Character owner when kind is character. |
| <code>slot?</code> | <code>&#x27;inventory&#x27;&#124;&#x27;worn&#x27;&#124;&#x27;wielded&#x27;</code> | Explicit Character position when kind is character. |
| <code>tile?</code> | <code>MapTileToken</code> | Exact token when kind is map_tile; bare/local/OMT coordinates are rejected. |
| <code>container?</code> | <code>GameHandle</code> | Exact container Item handle when kind is container_pocket. |
| <code>pocket_index?</code> | <code>integer</code> | Zero-based native pocket index when kind is container_pocket. |
| <code>vehicle?</code> | <code>GameHandle</code> | Exact Vehicle handle when kind is vehicle_cargo. |
| <code>part?</code> | <code>GameHandle</code> | Exact stable VehiclePart handle owned by `vehicle`; no part-index lookup is accepted. |

### CcbItemPageContinuation

<!-- ccb-lua-class:CcbItemPageContinuation -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:17264</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17264)

Data structure for ccb item page continuation.

**Fields (7):**

| Field | Type | Description |
| --- | --- | --- |
| <code>continuation_id</code> | <code>integer</code> | Opaque single-use cursor id; do not construct or reuse after consumption. |
| <code>holder</code> | <code>CcbItemHolder</code> | Root holder bound to this cursor. |
| <code>page_size</code> | <code>integer</code> | Bound page size. |
| <code>max_depth</code> | <code>integer</code> | Bound nested-container depth. |
| <code>recursive</code> | <code>boolean</code> | Whether nested contents are traversed. |
| <code>same_runtime_world_holder</code> | <code>boolean</code> | True; runtime, world, holder, options, and holder mutation must remain unchanged. |
| <code>reason</code> | <code>&#x27;page&#x27;&#124;&#x27;node_budget&#x27;</code> | Configuration field for reason. |

### CcbItemPageEntry

<!-- ccb-lua-class:CcbItemPageEntry -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:17283</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17283)

Data structure for ccb item page entry.

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>handle</code> | <code>GameHandle</code> | Exact generation-safe Item handle. |
| <code>snapshot</code> | <code>table&lt;string, any&gt;</code> | Detached bounded Item snapshot; no borrowed pointer. |
| <code>holder</code> | <code>CcbItemHolder</code> | Exact holder of this Item at query time. |
| <code>depth</code> | <code>integer</code> | Zero for a direct holder item. |
| <code>uid</code> | <code>integer</code> | Display-only UID; never used to resume a cursor. |
| <code>parent_uid?</code> | <code>integer</code> | Display-only immediate parent UID. |

### CcbItemPageResult

<!-- ccb-lua-class:CcbItemPageResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:17291</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17291)

Data structure for ccb item page result.

**Fields (11):**

| Field | Type | Description |
| --- | --- | --- |
| <code>items</code> | <code>CcbItemPageEntry[]</code> | Dense bounded page. |
| <code>holder</code> | <code>CcbItemHolder</code> | Explicit query root holder. |
| <code>page_size</code> | <code>integer</code> | Requested bounded page size. |
| <code>returned</code> | <code>integer</code> | Number of entries in this page. |
| <code>complete</code> | <code>boolean</code> | True only when traversal reached its natural end under the query bounds. |
| <code>truncated</code> | <code>boolean</code> | True when a page, node budget, max depth, cycle, repetition, or invalid pocket stopped traversal. |
| <code>stop_reason</code> | <code>&#x27;empty&#x27;&#124;&#x27;complete&#x27;&#124;&#x27;page&#x27;&#124;&#x27;node_budget&#x27;&#124;&#x27;max_depth&#x27;&#124;&#x27;cycle&#x27;&#124;&#x27;repeated_item&#x27;&#124;&#x27;invalid_pocket&#x27;&#124;&#x27;stale_cursor&#x27;</code> | Configuration field for stop reason. |
| <code>max_depth</code> | <code>integer</code> | Explicit maximum nested depth. |
| <code>recursive</code> | <code>boolean</code> | Whether nested contents were traversed. |
| <code>continuation?</code> | <code>CcbItemPageContinuation</code> | Single-use continuation when traversal can safely resume. |
| <code>next?</code> | <code>CcbItemPageContinuation</code> | Alias of continuation for callers that use next cursors. |

### CcbItemRelocationValue

<!-- ccb-lua-class:CcbItemRelocationValue -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15434</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15434)

Data structure for ccb item relocation value.

**Fields (9):**

| Field | Type | Description |
| --- | --- | --- |
| <code>accepted</code> | <code>boolean</code> | Whether the destination accepted the copied item. |
| <code>changed</code> | <code>boolean</code> | Whether the source was moved or removed. |
| <code>source_removed</code> | <code>boolean</code> | Whether the original item was removed. |
| <code>before</code> | <code>TripointCoord</code> | Original absolute map-square position. |
| <code>requested</code> | <code>TripointCoord</code> | Requested absolute map-square destination. |
| <code>after?</code> | <code>TripointCoord</code> | Destination on acceptance; original position for a rejected item_at move, absent for a consumed rejected teleport. |
| <code>handle?</code> | <code>GameHandle</code> | Fresh destination identity when still in the active map; absent for remote placement or a consumed identity. |
| <code>remote?</code> | <code>boolean</code> | Whether acceptance used a detached destination map. |
| <code>reason?</code> | <code>string</code> | Native rejection reason. |

### CcbItemTransferResult

<!-- ccb-lua-class:CcbItemTransferResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:17354</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17354)

Data structure for ccb item transfer result.

**Fields (9):**

| Field | Type | Description |
| --- | --- | --- |
| <code>accepted</code> | <code>boolean</code> | True only after destination insertion and exact source removal/charge mutation commit. |
| <code>changed</code> | <code>boolean</code> | Boolean flag for changed. |
| <code>quantity</code> | <code>integer</code> | Exact transferred quantity or charge count. |
| <code>source_handle_stale</code> | <code>boolean</code> | True for a full transfer; partial charge transfers retain the source handle. |
| <code>old_handle_stale</code> | <code>boolean</code> | Alias for source_handle_stale; the source handle is never silently re-resolved. |
| <code>handle</code> | <code>GameHandle</code> | Exact generation-safe handle for the destination identity. |
| <code>source_holder</code> | <code>CcbItemHolder</code> | Holder proven before the transfer. |
| <code>holder</code> | <code>CcbItemHolder</code> | Current typed destination holder. |
| <code>item</code> | <code>table&lt;string, any&gt;</code> | Detached bounded snapshot of the destination item. |

### CcbItemTransformOptions

<!-- ccb-lua-class:CcbItemTransformOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:17315</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17315)

Data structure for ccb item transform options.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>carrier?</code> | <code>GameHandle</code> | Exact Character handle; if present the item must be owned by it. |
| <code>active?</code> | <code>boolean</code> | Boolean flag for active. |
| <code>browsed?</code> | <code>boolean</code> | Boolean flag for browsed. |

### CcbItemTransformResult

<!-- ccb-lua-class:CcbItemTransformResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:17320</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17320)

Data structure for ccb item transform result.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>before</code> | <code>table&lt;string, any&gt;</code> | Detached state before conversion. |
| <code>after</code> | <code>table&lt;string, any&gt;</code> | Detached state after conversion. |
| <code>changed</code> | <code>boolean</code> | Boolean flag for changed. |
| <code>old_handle_stale</code> | <code>boolean</code> | Always true; the input handle is retired. |
| <code>handle</code> | <code>GameHandle</code> | New generation-safe handle for the replacement identity. |

### CcbItemUpdateOptions

<!-- ccb-lua-class:CcbItemUpdateOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:17304</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17304)

Data structure for ccb item update options.

**Fields (9):**

| Field | Type | Description |
| --- | --- | --- |
| <code>charges?</code> | <code>integer</code> | Numeric value for charges. |
| <code>damage?</code> | <code>integer</code> | Numeric value for damage. |
| <code>degradation?</code> | <code>integer</code> | Numeric value for degradation. |
| <code>burnt?</code> | <code>integer</code> | Numeric value for burnt. |
| <code>favorite?</code> | <code>boolean</code> | Boolean flag for favorite. |
| <code>active?</code> | <code>boolean</code> | Boolean flag for active. |
| <code>browsed?</code> | <code>boolean</code> | Boolean flag for browsed. |
| <code>relative_rot?</code> | <code>number</code> | Numeric value for relative rot. |
| <code>rot?</code> | <code>TimeDuration</code> | Configuration field for rot. |

### CcbItemsApi

<!-- ccb-lua-class:CcbItemsApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:17407</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17407)

Data structure for ccb items api.

**Functions & Methods (29):**

<!-- ccb-lua-function:CcbItemsApi.activate -->
#### `CcbItemsApi.activate(item_handle, character_handle, method, options)` {#ccbitemsapi-activate}

Perform the activate operation on `CcbItemsApi`.

- **Parameters**
    - `item_handle` (`GameHandle`, **required**): Exact live item handle.
    - `character_handle` (`GameHandle`, **required**): Exact live Character holder.
    - `method` (`string`, **required**): Value for method.
    - `options` (`CcbItemActivationOptions`, **required**): Required explicit target; no current-tile fallback.
- **Returns**
    - `CcbResult`: result `value` is a CcbItemActivationResult.

<!-- ccb-lua-function:CcbItemsApi.ammo_sufficient -->
#### `CcbItemsApi.ammo_sufficient(item_handle, character, method, quantity)` {#ccbitemsapi-ammo_sufficient}

Perform the ammo sufficient operation on `CcbItemsApi`.

- **Parameters**
    - `item_handle` (`GameHandle`, **required**): Exact live item handle.
    - `character` (`GameHandle`, **required**): Exact live Character holder; no avatar fallback.
    - `method` (`string`, optional): Value for method.
    - `quantity` (`integer`, optional): Value for quantity.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbItemsApi.clear_old_owner -->
#### `CcbItemsApi.clear_old_owner(item_handle)` {#ccbitemsapi-clear_old_owner}

Perform the clear old owner operation on `CcbItemsApi`.

- **Parameters**
    - `item_handle` (`GameHandle`, **required**): Exact live item handle.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbItemsApi.clear_owner -->
#### `CcbItemsApi.clear_owner(item_handle, remember_previous)` {#ccbitemsapi-clear_owner}

Perform the clear owner operation on `CcbItemsApi`.

- **Parameters**
    - `item_handle` (`GameHandle`, **required**): Exact live item handle.
    - `remember_previous` (`boolean`, optional): Value for remember previous.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbItemsApi.erase_var -->
#### `CcbItemsApi.erase_var(handle, key)` {#ccbitemsapi-erase_var}

Perform the erase var operation on `CcbItemsApi`.

- **Parameters**
    - `handle` (`GameHandle`, **required**): Exact live item handle.
    - `key` (`string`, **required**): Value for key.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbItemsApi.food_fun -->
#### `CcbItemsApi.food_fun(id)` {#ccbitemsapi-food_fun}

Perform the food fun operation on `CcbItemsApi`.

- **Parameters**
    - `id` (`GameId`, **required**): GameId&lt;item&gt;
- **Returns**
    - `integer`

<!-- ccb-lua-function:CcbItemsApi.get_color_grading_mask -->
#### `CcbItemsApi.get_color_grading_mask(handle)` {#ccbitemsapi-get_color_grading_mask}

Perform the get color grading mask operation on `CcbItemsApi`.

- **Parameters**
    - `handle` (`GameHandle`, **required**): Exact live item handle.
- **Returns**
    - `CcbResult`: result `value` is the effective CcbColorGradingMask or nil.

<!-- ccb-lua-function:CcbItemsApi.get_var -->
#### `CcbItemsApi.get_var(handle, key)` {#ccbitemsapi-get_var}

Perform the get var operation on `CcbItemsApi`.

- **Parameters**
    - `handle` (`GameHandle`, **required**): Exact live item handle.
    - `key` (`string`, **required**): Value for key.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbItemsApi.gun_damage -->
#### `CcbItemsApi.gun_damage(handle, damage_type, with_ammo)` {#ccbitemsapi-gun_damage}

Perform the gun damage operation on `CcbItemsApi`.

- **Parameters**
    - `handle` (`GameHandle`, **required**): Exact live item handle.
    - `damage_type` (`GameId`, optional): GameId&lt;damage_type&gt;
    - `with_ammo` (`boolean`, optional): Value for with ammo.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbItemsApi.has_ammo -->
#### `CcbItemsApi.has_ammo(item_handle, character)` {#ccbitemsapi-has_ammo}

Perform the has ammo operation on `CcbItemsApi`.

- **Parameters**
    - `item_handle` (`GameHandle`, **required**): Exact live item talker handle; may be outside the Character's inventory.
    - `character` (`GameHandle`, **required**): Exact live alpha Character; queried as the carrier for native has_ammo semantics.
- **Returns**
    - `CcbResult`: boolean matching the native has_ammo condition.

<!-- ccb-lua-function:CcbItemsApi.has_flag -->
#### `CcbItemsApi.has_flag(handle, flag)` {#ccbitemsapi-has_flag}

Perform the has flag operation on `CcbItemsApi`.

- **Parameters**
    - `handle` (`GameHandle`, **required**): Exact live item handle.
    - `flag` (`GameId`, **required**): GameId&lt;json_flag&gt;
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbItemsApi.has_technique -->
#### `CcbItemsApi.has_technique(handle, technique)` {#ccbitemsapi-has_technique}

Perform the has technique operation on `CcbItemsApi`.

- **Parameters**
    - `handle` (`GameHandle`, **required**): Exact live item handle.
    - `technique` (`GameId`, **required**): GameId&lt;martial_art_technique&gt;
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbItemsApi.melee_damage -->
#### `CcbItemsApi.melee_damage(handle, damage_type)` {#ccbitemsapi-melee_damage}

Perform the melee damage operation on `CcbItemsApi`.

- **Parameters**
    - `handle` (`GameHandle`, **required**): Exact live item handle.
    - `damage_type` (`GameId`, optional): GameId&lt;damage_type&gt;
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbItemsApi.modify_battery_charges -->
#### `CcbItemsApi.modify_battery_charges(handle, delta)` {#ccbitemsapi-modify_battery_charges}

Change battery ammunition on an exact item, clamped between zero and its native battery capacity.

- **Parameters**
    - `handle` (`GameHandle`, **required**): Exact live item.
    - `delta` (`integer`, **required**): Signed native integer change.
- **Returns**
    - `CcbResult`: result value contains before and after charge counts.

<!-- ccb-lua-function:CcbItemsApi.on_map -->
#### `CcbItemsApi.on_map(center, minimum, maximum)` {#ccbitemsapi-on_map}

Capture all top-level loaded map items in native map::points_in_radius and map-stack order. Search is a same-z square clipped to the active map; the minimum exclusion uses native game distance. Nested contents are part of their container item, not separate returned handles. No snapshot or page limit applies.

- **Parameters**
    - `center` (`TripointCoord`, **required**): Explicit absolute map-square search center.
    - `minimum` (`integer`, **required**): Non-negative native signed-int minimum game distance.
    - `maximum` (`integer`, **required**): Non-negative native signed-int square radius.
- **Returns**
    - `CcbResult`: result value is a dense GameHandle array captured before caller mutations.

<!-- ccb-lua-function:CcbItemsApi.page -->
#### `CcbItemsApi.page(holder, options, continuation)` {#ccbitemsapi-page}

Perform the page operation on `CcbItemsApi`.

- **Parameters**
    - `holder` (`CcbItemHolder`, **required**): Explicit Character, map-tile, container-pocket, or vehicle-cargo root.
    - `options` (`table<string, integer|boolean>`, optional): `page_size` defaults to 64 (max 256); `max_depth` defaults to 8 (max 64); `recursive` defaults to true.
    - `continuation` (`CcbItemPageContinuation`, optional): Single-use cursor returned by the prior page; holder/options must match exactly.
- **Returns**
    - `CcbResult`: result `value` is a CcbItemPageResult; no total is claimed unless `complete` is true.

<!-- ccb-lua-function:CcbItemsApi.possible_from_group -->
#### `CcbItemsApi.possible_from_group(group, options)` {#ccbitemsapi-possible_from_group}

Perform the possible from group operation on `CcbItemsApi`.

- **Parameters**
    - `group` (`GameId`, **required**): GameId&lt;item_group&gt;
    - `options` (`{order?: "id"|"native"}`, optional): Default ID sorting; native preserves current item-group enumeration order.
- **Returns**
    - `table`

<!-- ccb-lua-function:CcbItemsApi.quality -->
#### `CcbItemsApi.quality(handle, quality, strict)` {#ccbitemsapi-quality}

Perform the quality operation on `CcbItemsApi`.

- **Parameters**
    - `handle` (`GameHandle`, **required**): Exact live item handle.
    - `quality` (`GameId`, **required**): GameId&lt;quality&gt;
    - `strict` (`boolean`, optional): Value for strict.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbItemsApi.set_color_grading_mask -->
#### `CcbItemsApi.set_color_grading_mask(handle, mask)` {#ccbitemsapi-set_color_grading_mask}

Perform the set color grading mask operation on `CcbItemsApi`.

- **Parameters**
    - `handle` (`GameHandle`, **required**): Exact live item handle.
    - `mask` (`CcbColorGradingMask`, optional): Nil restores the type default; an empty table installs an identity override.
- **Returns**
    - `CcbResult`: result `value` is the effective CcbColorGradingMask or nil after the saved instance update.

<!-- ccb-lua-function:CcbItemsApi.set_fault -->
#### `CcbItemsApi.set_fault(handle, fault, options)` {#ccbitemsapi-set_fault}

Perform the set fault operation on `CcbItemsApi`.

- **Parameters**
    - `handle` (`GameHandle`, **required**): Exact live item handle.
    - `fault` (`GameId`, **required**): GameId&lt;fault&gt;
    - `options` (`CcbItemFaultOptions`, optional): Value for options.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbItemsApi.set_flag -->
#### `CcbItemsApi.set_flag(handle, flag, enabled)` {#ccbitemsapi-set_flag}

Perform the set flag operation on `CcbItemsApi`.

- **Parameters**
    - `handle` (`GameHandle`, **required**): Exact live item handle.
    - `flag` (`GameId`, **required**): GameId&lt;json_flag&gt;
    - `enabled` (`boolean`, **required**): Value for enabled.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbItemsApi.set_owner -->
#### `CcbItemsApi.set_owner(item_handle, owner, remember_previous)` {#ccbitemsapi-set_owner}

Perform the set owner operation on `CcbItemsApi`.

- **Parameters**
    - `item_handle` (`GameHandle`, **required**): Exact live item handle.
    - `owner` (`GameHandle`, **required**): Exact Character owner.
    - `remember_previous` (`boolean`, optional): Value for remember previous.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbItemsApi.set_random_fault -->
#### `CcbItemsApi.set_random_fault(handle, fault_type, options)` {#ccbitemsapi-set_random_fault}

Perform the set random fault operation on `CcbItemsApi`.

- **Parameters**
    - `handle` (`GameHandle`, **required**): Exact live item handle.
    - `fault_type` (`string`, **required**): Value for fault type.
    - `options` (`CcbItemFaultOptions`, optional): Value for options.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbItemsApi.set_technique -->
#### `CcbItemsApi.set_technique(handle, technique, enabled)` {#ccbitemsapi-set_technique}

Perform the set technique operation on `CcbItemsApi`.

- **Parameters**
    - `handle` (`GameHandle`, **required**): Exact live item handle.
    - `technique` (`GameId`, **required**): GameId&lt;martial_art_technique&gt;
    - `enabled` (`boolean`, **required**): Value for enabled.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbItemsApi.set_var -->
#### `CcbItemsApi.set_var(handle, key, value)` {#ccbitemsapi-set_var}

Perform the set var operation on `CcbItemsApi`.

- **Parameters**
    - `handle` (`GameHandle`, **required**): Exact live item handle.
    - `key` (`string`, **required**): Value for key.
    - `value` (`string|number|TripointCoord`, **required**): Value for value.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbItemsApi.snapshot -->
#### `CcbItemsApi.snapshot(handle, relation_limit)` {#ccbitemsapi-snapshot}

Perform the snapshot operation on `CcbItemsApi`.

- **Parameters**
    - `handle` (`GameHandle`, **required**): Exact live item handle.
    - `relation_limit` (`integer`, optional): Value for relation limit.
- **Returns**
    - `CcbResult`: result `value` is a detached bounded item snapshot, including optional effective `color_grading_mask` (CcbColorGradingMask).

<!-- ccb-lua-function:CcbItemsApi.transfer -->
#### `CcbItemsApi.transfer(item_handle, source_holder, destination_holder, quantity)` {#ccbitemsapi-transfer}

Perform the transfer operation on `CcbItemsApi`.

- **Parameters**
    - `item_handle` (`GameHandle`, **required**): Exact live source Item handle; no same-id lookup.
    - `source_holder` (`CcbItemHolder`, **required**): Exact current holder descriptor for the source.
    - `destination_holder` (`CcbItemHolder`, **required**): Explicit destination holder descriptor.
    - `quantity` (`integer`, optional): Whole item count or bounded charge count; defaults to the complete source item. Partial transfer of a container stack with contents returns unsupported_transfer.
- **Returns**
    - `CcbResult`: result `value` is a CcbItemTransferResult; destination rejection leaves the source unchanged.

<!-- ccb-lua-function:CcbItemsApi.transform -->
#### `CcbItemsApi.transform(handle, target, options)` {#ccbitemsapi-transform}

Perform the transform operation on `CcbItemsApi`.

- **Parameters**
    - `handle` (`GameHandle`, **required**): Exact live item handle.
    - `target` (`GameId`, **required**): GameId&lt;item&gt;
    - `options` (`CcbItemTransformOptions`, optional): Value for options.
- **Returns**
    - `CcbResult`: result `value` is a CcbItemTransformResult; the old handle is always retired.

<!-- ccb-lua-function:CcbItemsApi.update -->
#### `CcbItemsApi.update(handle, updates)` {#ccbitemsapi-update}

Perform the update operation on `CcbItemsApi`.

- **Parameters**
    - `handle` (`GameHandle`, **required**): Exact live item handle.
    - `updates` (`CcbItemUpdateOptions`, **required**): Value for updates.
- **Returns**
    - `CcbResult`

### CcbMapApi

<!-- ccb-lua-class:CcbMapApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:561</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L561)

Data structure for ccb map api.

**Functions & Methods (4):**

<!-- ccb-lua-function:CcbMapApi.edit -->
#### `CcbMapApi.edit(tile, expected_revision, changes)` {#ccbmapapi-edit}

Perform the edit operation on `CcbMapApi`.

- **Parameters**
    - `tile` (`MapTileToken`, **required**): Exact token for a currently loaded map tile.
    - `expected_revision` (`integer`, **required**): Platform map revision captured by a prior snapshot.
    - `changes` (`CcbMapTileChanges`, **required**): Bounded tile-state changes; emit/event state is not accepted.
- **Returns**
    - `CcbResult`: result `value` is the committed CcbMapTileSnapshot.

<!-- ccb-lua-function:CcbMapApi.snapshot -->
#### `CcbMapApi.snapshot(tile, options)` {#ccbmapapi-snapshot}

Perform the snapshot operation on `CcbMapApi`.

- **Parameters**
    - `tile` (`MapTileToken`, **required**): Exact token for a currently loaded map tile.
    - `options` (`CcbMapSnapshotOptions`, optional): Bounded detached snapshot limits.
- **Returns**
    - `CcbResult`: result `value` is a CcbMapTileSnapshot.

<!-- ccb-lua-function:CcbMapApi.tile -->
#### `CcbMapApi.tile(position)` {#ccbmapapi-tile}

Perform the tile operation on `CcbMapApi`.

- **Parameters**
    - `position` (`TripointCoord`, **required**): Explicit absolute map-square coordinate; local/OMT/raw tables are rejected.
- **Returns**
    - `CcbResult`: result `value` is a generation-bound MapTileToken.

<!-- ccb-lua-function:CcbMapApi.trap_set -->
#### `CcbMapApi.trap_set(tile, expected_revision, trap)` {#ccbmapapi-trap_set}

Calls the native setter even when the same trap id is already present; built-in terrain traps keep native no-op behavior.

- **Parameters**
    - `tile` (`MapTileToken`, **required**): Exact token for a currently loaded map tile.
    - `expected_revision` (`integer`, **required**): Map revision captured by a prior snapshot.
    - `trap` (`GameId`, **required**): GameId&lt;trap&gt; Native trap id to apply through `map::trap_set`.
- **Returns**
    - `CcbResult`: result `value` is the resulting CcbMapTileSnapshot.

### CcbMapColorGradingMask

<!-- ccb-lua-class:CcbMapColorGradingMask -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:4618</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4618)

Data structure for ccb map color grading mask.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>color?</code> | <code>string&#124;integer[]</code> | Opaque hex/named RGB color or dense three-channel RGB array (0..255); random selectors and console color names are rejected. |
| <code>intensity?</code> | <code>number</code> | Finite 0..1 recoloring strength; defaults to 1. Terrain and furniture do not support sprite opacity changes. |

### CcbMapSnapshotOptions

<!-- ccb-lua-class:CcbMapSnapshotOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:557</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L557)

Data structure for ccb map snapshot options.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>field_limit?</code> | <code>integer</code> | Maximum detached fields returned, from 0 through 128. |
| <code>signage_limit?</code> | <code>integer</code> | Maximum signage bytes returned, from 0 through 4096. |

### CcbMapTileChanges

<!-- ccb-lua-class:CcbMapTileChanges -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:547</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L547)

Data structure for ccb map tile changes.

**Fields (8):**

| Field | Type | Description |
| --- | --- | --- |
| <code>terrain?</code> | <code>GameId</code> | GameId&lt;terrain&gt; replacement. |
| <code>furniture?</code> | <code>GameId&#124;table&lt;string, boolean&#124;GameId&gt;</code> | Replacement or `{ clear = true }`. |
| <code>furniture_clear?</code> | <code>boolean</code> | Clear furniture when true. |
| <code>trap?</code> | <code>GameId&#124;table&lt;string, boolean&#124;GameId&gt;</code> | Replacement or `{ clear = true }`. |
| <code>trap_clear?</code> | <code>boolean</code> | Clear trap when true. |
| <code>field?</code> | <code>CcbMapTileFieldChange&#124;CcbMapTileFieldChange[]</code> | One field change or a dense array. |
| <code>fields?</code> | <code>CcbMapTileFieldChange&#124;CcbMapTileFieldChange[]</code> | Dense field changes. |
| <code>remove_field?</code> | <code>GameId&#124;GameId[]</code> | One field id or a dense array of field ids. |

### CcbMapTileFieldChange

<!-- ccb-lua-class:CcbMapTileFieldChange -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:540</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L540)

Data structure for ccb map tile field change.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>GameId</code> | GameId&lt;field&gt;. |
| <code>intensity?</code> | <code>integer</code> | Bounded native field intensity. |
| <code>age?</code> | <code>TimeDuration</code> | Bounded field age. |
| <code>hit_player?</code> | <code>boolean</code> | Unsupported by services.map.edit; retained only for explicit rejection diagnostics. |
| <code>remove?</code> | <code>boolean</code> | Remove this field instead of adding/updating it. |

### CcbMapTileSnapshot

<!-- ccb-lua-class:CcbMapTileSnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:524</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L524)

Data structure for ccb map tile snapshot.

**Fields (14):**

| Field | Type | Description |
| --- | --- | --- |
| <code>position</code> | <code>TripointCoord</code> | Explicit absolute map-square position. |
| <code>terrain</code> | <code>GameId</code> | GameId&lt;terrain&gt; at the tile. |
| <code>terrain_name</code> | <code>string</code> | Detached terrain name. |
| <code>furniture?</code> | <code>GameId</code> | GameId&lt;furniture&gt;, absent when the tile has no furniture. |
| <code>furniture_name?</code> | <code>string</code> | Detached furniture name. |
| <code>trap?</code> | <code>GameId</code> | GameId&lt;trap&gt;, absent when the tile has no trap. |
| <code>trap_name?</code> | <code>string</code> | Detached trap name. |
| <code>trap_benign?</code> | <code>boolean</code> | Whether the detached trap is benign. |
| <code>fields</code> | <code>table&lt;string, any&gt;</code> | Bounded detached field page. |
| <code>signage</code> | <code>string</code> | Bounded detached signage text. |
| <code>signage_truncated</code> | <code>boolean</code> | True when signage exceeded the requested bound. |
| <code>vehicle_part</code> | <code>table&lt;string, any&gt;</code> | Detached vehicle-part snapshot; `present` is false when absent. |
| <code>item_count</code> | <code>integer</code> | Number of items currently on the tile. |
| <code>revision</code> | <code>integer</code> | Platform map mutation revision for compare-and-swap edits. |

### CcbMapgenApi

<!-- ccb-lua-class:CcbMapgenApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14010</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14010)

Data structure for ccb mapgen api.

**Functions & Methods (10):**

<!-- ccb-lua-function:CcbMapgenApi.apply -->
#### `CcbMapgenApi.apply(target, update, options)` {#ccbmapgenapi-apply}

Perform the apply operation on `CcbMapgenApi`.

- **Parameters**
    - `target` (`OvermapTileToken`, **required**): Exact target absolute OMT token.
    - `update` (`MapgenUpdateToken`, **required**): Exact value-only update-mapgen token.
    - `options` (`CcbMapgenApplyOptions`, optional): Optional strict transactional mapgen options.
- **Returns**
    - `CcbMapgenTransactionResult`: result `ok=true` only when `value.state` is `'committed'`; `rejected`, `rolled_back`, and `rollback_failed` are reported in `error`.

<!-- ccb-lua-function:CcbMapgenApi.define -->
#### `CcbMapgenApi.define(descriptor)` {#ccbmapgenapi-define}

Perform the define operation on `CcbMapgenApi`.

- **Parameters**
    - `descriptor` (`table`, **required**): Value for descriptor.
- **Returns**
    - `any`

<!-- ccb-lua-function:CcbMapgenApi.limits -->
#### `CcbMapgenApi.limits()` {#ccbmapgenapi-limits}

Perform the limits operation on `CcbMapgenApi`.

- **Parameters**
    - None
- **Returns**
    - `any`

<!-- ccb-lua-function:CcbMapgenApi.on_generate -->
#### `CcbMapgenApi.on_generate(handler_id, options)` {#ccbmapgenapi-on_generate}

Register a primary OMT generator invoked before native missing-mapgen fallback.

- **Parameters**
    - `handler_id` (`string`, **required**): Registered Platform handler receiving `{ context = ScriptMapgenContext }`.
    - `options` (`CcbPlatformMapgenRegistrationOptions`, optional): Value for options.
- **Returns**
    - Nothing (side-effect only)

<!-- ccb-lua-function:CcbMapgenApi.on_postprocess -->
#### `CcbMapgenApi.on_postprocess(handler_id, options)` {#ccbmapgenapi-on_postprocess}

Register a generator invoked after the primary native or Platform mapgen finishes.

- **Parameters**
    - `handler_id` (`string`, **required**): Registered Platform handler receiving `{ context = ScriptMapgenContext }`.
    - `options` (`CcbPlatformMapgenRegistrationOptions`, optional): Value for options.
- **Returns**
    - Nothing (side-effect only)

<!-- ccb-lua-function:CcbMapgenApi.patch -->
#### `CcbMapgenApi.patch()` {#ccbmapgenapi-patch}

Create an OMT-local map patch for immediate application after world_ready.

- **Parameters**
    - None
- **Returns**
    - `MapgenPatch`

<!-- ccb-lua-function:CcbMapgenApi.register_palette -->
#### `CcbMapgenApi.register_palette(descriptor)` {#ccbmapgenapi-register_palette}

Perform the register palette operation on `CcbMapgenApi`.

- **Parameters**
    - `descriptor` (`table`, **required**): Value for descriptor.
- **Returns**
    - `any`

<!-- ccb-lua-function:CcbMapgenApi.run_update -->
#### `CcbMapgenApi.run_update(target, update, options)` {#ccbmapgenapi-run_update}

Run one registered update or Lua patch through the native immediate mapgen path at an explicit OMT. Unlike `apply`, this operation does not use transactional preflight or rollback; external NPC, vehicle, and zone effects may be published even when the native runner reports failure. The native result is reported in `value`, while token/argument errors use the CcbResult error.

- **Parameters**
    - `target` (`OvermapTileToken`, **required**): Exact target absolute OMT token.
    - `update` (`MapgenUpdateToken|MapgenPatch`, **required**): Registered update or Lua-authored map patch.
    - `options` (`CcbMapgenRunOptions`, optional): Native immediate-update options.
- **Returns**
    - `CcbResult`: result `value` is the native runner's success boolean.

<!-- ccb-lua-function:CcbMapgenApi.schedule_update -->
#### `CcbMapgenApi.schedule_update(target, update, delay, key)` {#ccbmapgenapi-schedule_update}

Queue one registered update through the native UPDATE_MAPGEN timed-event path. The delay must be positive. Native processing occurs one second after the requested delay, matching the EOC update_mapgen delayed branch. The selected mission is nil when the event runs. The optional key identifies the event.

- **Parameters**
    - `target` (`OvermapTileToken`, **required**): Exact target absolute OMT token.
    - `update` (`MapgenUpdateToken`, **required**): Exact value-only update-mapgen token.
    - `delay` (`TimeDuration`, **required**): Positive delay from the current game turn.
    - `key` (`string`, optional): Native timed-event key.
- **Returns**
    - `CcbResult`: result `value` is the scheduled TimePoint.

<!-- ccb-lua-function:CcbMapgenApi.update_token -->
#### `CcbMapgenApi.update_token(id)` {#ccbmapgenapi-update_token}

Perform the update token operation on `CcbMapgenApi`.

- **Parameters**
    - `id` (`GameId`, **required**): GameId&lt;update_mapgen&gt; Existing registered update-mapgen definition.
- **Returns**
    - `CcbResult`: result `value` is a value-only MapgenUpdateToken.

### CcbMapgenApplyOptions

<!-- ccb-lua-class:CcbMapgenApplyOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:13892</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13892)

Data structure for ccb mapgen apply options.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>cancel_on_collision?</code> | <code>true</code> | Transforms are intentionally unavailable and fail closed until external NPC, zone, and vehicle state can participate in the transaction. Omitted or `{}` uses transactional collision cancellation; when supplied, this must be true. |

### CcbMapgenRunOptions

<!-- ccb-lua-class:CcbMapgenRunOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14003</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14003)

Data structure for ccb mapgen run options.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>mission?</code> | <code>MissionToken</code> | Exact active mission used by mission-target mapgen placements. |
| <code>mission_source?</code> | <code>GameHandle</code> | Use this Character's current dialogue mission for placements. Mutually exclusive with mission. |
| <code>cancel_on_collision?</code> | <code>boolean</code> | Native collision cancellation, enabled by default. |

### CcbMapgenTransactionError

<!-- ccb-lua-class:CcbMapgenTransactionError -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:13880</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13880) · **Inherits:** [<code>CcbPlatformResultError</code>](entrypoint-and-core.md#ccbplatformresulterror)

Data structure for ccb mapgen transaction error.

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>state</code> | <code>&#x27;rejected&#x27;&#124;&#x27;rolled_back&#x27;&#124;&#x27;rollback_failed&#x27;</code> | Native terminal transaction failure state. |
| <code>code</code> | <code>string</code> | Stable native transaction failure code. |
| <code>message</code> | <code>string</code> | Native transaction diagnostic for the failed transaction. |
| <code>footprint?</code> | <code>MapgenTransactionFootprint</code> | Exact footprint when native preflight established one; omitted when no valid footprint exists. |
| <code>target</code> | <code>OvermapTileToken</code> | Exact target token supplied to the transaction. |
| <code>update</code> | <code>MapgenUpdateToken</code> | Exact update token supplied to the transaction. |

### CcbMapgenTransactionResult

<!-- ccb-lua-class:CcbMapgenTransactionResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:13888</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13888) · **Inherits:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

Data structure for ccb mapgen transaction result.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>value?</code> | <code>MapgenTransactionResult</code> | Present only when the transaction commits with `state = 'committed'`. |
| <code>error?</code> | <code>CcbMapgenTransactionError</code> | Present for rejected, rolled-back, or rollback-failed transactions. |

### CcbMartialArtQueryOptions

<!-- ccb-lua-class:CcbMartialArtQueryOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:19963</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19963)

Data structure for ccb martial art query options.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | Non-negative page offset. |
| <code>limit?</code> | <code>integer</code> | Bounded page limit. |
| <code>query?</code> | <code>string</code> | Optional substring filter. |

### CcbMartialArtStateQueryOptions

<!-- ccb-lua-class:CcbMartialArtStateQueryOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:19968</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19968)

Data structure for ccb martial art state query options.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | Non-negative page offset. |
| <code>limit?</code> | <code>integer</code> | Bounded page limit. |
| <code>teachable_only?</code> | <code>boolean</code> | Restrict to teachable styles. |

### CcbMartialArtsApi

<!-- ccb-lua-class:CcbMartialArtsApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:19955</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19955)

Data structure for ccb martial arts api.

**Functions & Methods (1):**

<!-- ccb-lua-function:CcbMartialArtsApi.current -->
#### `CcbMartialArtsApi.current(character)` {#ccbmartialartsapi-current}

Read the selected native style, including the force-unarmed rule used by weapon predicates.

- **Parameters**
    - `character` (`GameHandle`, **required**): Character handle.
- **Returns**
    - `CcbResult`: result `value.force_unarmed` is the selected style's native value.

### CcbMissionActiveOptions

<!-- ccb-lua-class:CcbMissionActiveOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:456</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L456)

Data structure for ccb mission active options.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | Starting index from 0 through 1000000. |
| <code>limit?</code> | <code>integer</code> | Page size from 1 through 256. |

### CcbMissionActivePage

<!-- ccb-lua-class:CcbMissionActivePage -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:16865</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16865)

Data structure for ccb mission active page.

**Fields (7):**

| Field | Type | Description |
| --- | --- | --- |
| <code>items</code> | <code>CcbMissionSnapshot[]</code> | Active missions in the owner's native active-vector order. |
| <code>total</code> | <code>integer</code> | Total active missions for this owner before pagination. |
| <code>offset</code> | <code>integer</code> | Starting native-vector index, bounded to 1000000. |
| <code>limit</code> | <code>integer</code> | Page size, bounded to 256. |
| <code>returned</code> | <code>integer</code> | Number of snapshots in this page. |
| <code>has_more</code> | <code>boolean</code> | Whether a later native-vector page exists; callers must continue while true to inspect every mission. |
| <code>owner</code> | <code>GameHandle</code> | Exact Character owner used for the query. |

### CcbMissionMutation

<!-- ccb-lua-class:CcbMissionMutation -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:16874</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16874)

Data structure for ccb mission mutation.

**Fields (9):**

| Field | Type | Description |
| --- | --- | --- |
| <code>before?</code> | <code>CcbMissionSnapshot</code> | Configuration field for before. |
| <code>after?</code> | <code>CcbMissionSnapshot</code> | Configuration field for after. |
| <code>cancelled?</code> | <code>CcbMissionSnapshot</code> | Configuration field for cancelled. |
| <code>abandoned?</code> | <code>CcbMissionSnapshot</code> | Configuration field for abandoned. |
| <code>removed?</code> | <code>boolean</code> | Boolean flag for removed. |
| <code>cleared?</code> | <code>boolean</code> | Boolean flag for cleared. |
| <code>changed?</code> | <code>boolean</code> | Boolean flag for changed. |
| <code>step?</code> | <code>integer</code> | Numeric value for step. |
| <code>forced?</code> | <code>boolean</code> | Boolean flag for forced. |

### CcbMissionPage

<!-- ccb-lua-class:CcbMissionPage -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:16855</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16855)

Data structure for ccb mission page.

**Fields (8):**

| Field | Type | Description |
| --- | --- | --- |
| <code>items</code> | <code>CcbMissionSnapshot[]</code> | Missions assigned to the explicit owner. |
| <code>total</code> | <code>integer</code> | Numeric value for total. |
| <code>offset</code> | <code>integer</code> | Numeric value for offset. |
| <code>limit</code> | <code>integer</code> | Numeric value for limit. |
| <code>returned</code> | <code>integer</code> | Numeric value for returned. |
| <code>has_more</code> | <code>boolean</code> | Boolean flag for has more. |
| <code>owner</code> | <code>GameHandle</code> | Exact avatar owner used for the query. |
| <code>status</code> | <code>&#x27;all&#x27;&#124;&#x27;reserved&#x27;&#124;&#x27;active&#x27;&#124;&#x27;success&#x27;&#124;&#x27;failure&#x27;</code> | Configuration field for status. |

### CcbMissionQueryOptions

<!-- ccb-lua-class:CcbMissionQueryOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:451</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L451)

Data structure for ccb mission query options.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | Numeric value for offset. |
| <code>limit?</code> | <code>integer</code> | Numeric value for limit. |
| <code>status?</code> | <code>string</code> | String or ID for status. |

### CcbMissionSnapshot

<!-- ccb-lua-class:CcbMissionSnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:16832</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16832)

Data structure for ccb mission snapshot.

**Fields (21):**

| Field | Type | Description |
| --- | --- | --- |
| <code>token</code> | <code>MissionToken</code> | Exact mission-instance token. |
| <code>uid</code> | <code>integer</code> | Display-only native mission uid. |
| <code>id</code> | <code>GameId</code> | GameId&lt;mission&gt; definition id. |
| <code>name</code> | <code>string</code> | String or ID for name. |
| <code>description</code> | <code>string</code> | String or ID for description. |
| <code>status</code> | <code>&#x27;reserved&#x27;&#124;&#x27;active&#x27;&#124;&#x27;success&#x27;&#124;&#x27;failure&#x27;</code> | Configuration field for status. |
| <code>assigned</code> | <code>boolean</code> | Boolean flag for assigned. |
| <code>in_progress</code> | <code>boolean</code> | Boolean flag for in progress. |
| <code>failed</code> | <code>boolean</code> | Boolean flag for failed. |
| <code>selected</code> | <code>boolean</code> | True only relative to the explicit owner supplied to the query. |
| <code>has_deadline</code> | <code>boolean</code> | Boolean flag for has deadline. |
| <code>deadline?</code> | <code>TimePoint</code> | Configuration field for deadline. |
| <code>has_target</code> | <code>boolean</code> | Boolean flag for has target. |
| <code>target?</code> | <code>TripointCoord</code> | 3D map coordinate for target. |
| <code>follow_up?</code> | <code>GameId</code> | GameId&lt;mission&gt; |
| <code>value</code> | <code>integer</code> | Numeric value for value. |
| <code>item?</code> | <code>GameId</code> | GameId&lt;item&gt; |
| <code>npc_id?</code> | <code>integer</code> | Numeric value for npc id. |
| <code>assigned_player_id?</code> | <code>integer</code> | Numeric value for assigned player id. |
| <code>likely_rewards</code> | <code>table</code> | Mapping table for likely rewards. |
| <code>has_generic_rewards</code> | <code>boolean</code> | Boolean flag for has generic rewards. |

### CcbMissionsApi

<!-- ccb-lua-class:CcbMissionsApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:16885</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16885)

Data structure for ccb missions api.

**Functions & Methods (21):**

<!-- ccb-lua-function:CcbMissionsApi.abandon -->
#### `CcbMissionsApi.abandon(owner, token)` {#ccbmissionsapi-abandon}

Perform the abandon operation on `CcbMissionsApi`.

- **Parameters**
    - `owner` (`GameHandle`, **required**): Exact avatar owner.
    - `token` (`MissionToken`, **required**): Exact mission-instance token.
- **Returns**
    - `CcbResult`: result `value` is a CcbMissionMutation.

<!-- ccb-lua-function:CcbMissionsApi.active -->
#### `CcbMissionsApi.active(owner, options)` {#ccbmissionsapi-active}

Perform the active operation on `CcbMissionsApi`.

- **Parameters**
    - `owner` (`GameHandle`, **required**): Exact live Character owner; results preserve native active-vector order.
    - `options` (`CcbMissionActiveOptions`, optional): `offset` and `limit`; continue through `has_more` to inspect every instance.
- **Returns**
    - `CcbMissionActivePage`

<!-- ccb-lua-function:CcbMissionsApi.assign -->
#### `CcbMissionsApi.assign(owner, token)` {#ccbmissionsapi-assign}

Perform the assign operation on `CcbMissionsApi`.

- **Parameters**
    - `owner` (`GameHandle`, **required**): Exact live Avatar or NPC owner.
    - `token` (`MissionToken`, **required**): Exact mission-instance token.
- **Returns**
    - `CcbResult`: result `value` is a CcbMissionSnapshot.

<!-- ccb-lua-function:CcbMissionsApi.cancel -->
#### `CcbMissionsApi.cancel(token)` {#ccbmissionsapi-cancel}

Perform the cancel operation on `CcbMissionsApi`.

- **Parameters**
    - `token` (`MissionToken`, **required**): Exact unassigned mission-instance token.
- **Returns**
    - `CcbResult`: result `value` is a CcbMissionMutation.

<!-- ccb-lua-function:CcbMissionsApi.complete -->
#### `CcbMissionsApi.complete(owner, token, force)` {#ccbmissionsapi-complete}

Perform the complete operation on `CcbMissionsApi`.

- **Parameters**
    - `owner` (`GameHandle`, **required**): Exact avatar owner.
    - `token` (`MissionToken`, **required**): Exact mission-instance token.
    - `force` (`boolean`, optional): Explicit completion override.
- **Returns**
    - `CcbResult`: result `value` is a CcbMissionMutation.

<!-- ccb-lua-function:CcbMissionsApi.definition -->
#### `CcbMissionsApi.definition(id)` {#ccbmissionsapi-definition}

Perform the definition operation on `CcbMissionsApi`.

- **Parameters**
    - `id` (`GameId`, **required**): GameId&lt;mission&gt;
- **Returns**
    - `table`: Detached mission definition.

<!-- ccb-lua-function:CcbMissionsApi.definitions -->
#### `CcbMissionsApi.definitions(options)` {#ccbmissionsapi-definitions}

Perform the definitions operation on `CcbMissionsApi`.

- **Parameters**
    - `options` (`CcbMissionQueryOptions`, optional): `offset`, `limit`, and `status`; definitions are detached and bounded.
- **Returns**
    - `table`

<!-- ccb-lua-function:CcbMissionsApi.fail -->
#### `CcbMissionsApi.fail(owner, token)` {#ccbmissionsapi-fail}

Perform the fail operation on `CcbMissionsApi`.

- **Parameters**
    - `owner` (`GameHandle`, **required**): Exact avatar owner.
    - `token` (`MissionToken`, **required**): Exact mission-instance token.
- **Returns**
    - `CcbResult`: result `value` is a CcbMissionMutation.

<!-- ccb-lua-function:CcbMissionsApi.finish -->
#### `CcbMissionsApi.finish(owner, token)` {#ccbmissionsapi-finish}

Perform the finish operation on `CcbMissionsApi`.

- **Parameters**
    - `owner` (`GameHandle`, **required**): Exact live Character owner.
    - `token` (`MissionToken`, **required**): Exact active mission instance.
- **Returns**
    - `CcbResult`: result `value` is a CcbMissionMutation; wraps up without querying goal completion, like native finish_mission success.

<!-- ccb-lua-function:CcbMissionsApi.get -->
#### `CcbMissionsApi.get(token)` {#ccbmissionsapi-get}

Perform the get operation on `CcbMissionsApi`.

- **Parameters**
    - `token` (`MissionToken`, **required**): Exact mission-instance token.
- **Returns**
    - `CcbResult`: result `value` is a CcbMissionSnapshot.

<!-- ccb-lua-function:CcbMissionsApi.has_active -->
#### `CcbMissionsApi.has_active(owner, id)` {#ccbmissionsapi-has_active}

Perform the has active operation on `CcbMissionsApi`.

- **Parameters**
    - `owner` (`GameHandle`, **required**): Exact live Avatar or NPC owner.
    - `id` (`GameId`, **required**): GameId&lt;mission&gt;
- **Returns**
    - `CcbResult`: result `value` is boolean.

<!-- ccb-lua-function:CcbMissionsApi.is_complete -->
#### `CcbMissionsApi.is_complete(owner, token, npc_id)` {#ccbmissionsapi-is_complete}

Perform the is complete operation on `CcbMissionsApi`.

- **Parameters**
    - `owner` (`GameHandle`, **required**): Exact avatar owner.
    - `token` (`MissionToken`, **required**): Exact mission-instance token.
    - `npc_id` (`integer`, optional): Explicit mission-giver id used by the native goal check.
- **Returns**
    - `CcbResult`: result `value` is boolean.

<!-- ccb-lua-function:CcbMissionsApi.list -->
#### `CcbMissionsApi.list(owner, options)` {#ccbmissionsapi-list}

Perform the list operation on `CcbMissionsApi`.

- **Parameters**
    - `owner` (`GameHandle`, **required**): Exact avatar owner; no ambient avatar is selected.
    - `options` (`CcbMissionQueryOptions`, optional): `offset`, `limit`, and `status`.
- **Returns**
    - `CcbMissionPage`

<!-- ccb-lua-function:CcbMissionsApi.random_definition -->
#### `CcbMissionsApi.random_definition(origin, position)` {#ccbmissionsapi-random_definition}

Perform the random definition operation on `CcbMissionsApi`.

- **Parameters**
    - `origin` (`GameEnum`, **required**): GameEnum&lt;MissionOrigin&gt;
    - `position` (`TripointCoord`, **required**): Absolute overmap-terrain position.
- **Returns**
    - `CcbResult`: result `value` is GameId&lt;mission&gt;.

<!-- ccb-lua-function:CcbMissionsApi.reserve -->
#### `CcbMissionsApi.reserve(id, npc_id)` {#ccbmissionsapi-reserve}

Perform the reserve operation on `CcbMissionsApi`.

- **Parameters**
    - `id` (`GameId`, **required**): GameId&lt;mission&gt;
    - `npc_id` (`integer`, optional): Mission giver id, or nil when there is no giver.
- **Returns**
    - `CcbResult`: result `value` is a reserved CcbMissionSnapshot.

<!-- ccb-lua-function:CcbMissionsApi.reserve_random -->
#### `CcbMissionsApi.reserve_random(origin, position, npc_id)` {#ccbmissionsapi-reserve_random}

Perform the reserve random operation on `CcbMissionsApi`.

- **Parameters**
    - `origin` (`GameEnum`, **required**): GameEnum&lt;MissionOrigin&gt;
    - `position` (`TripointCoord`, **required**): Absolute overmap-terrain position.
    - `npc_id` (`integer`, optional): Mission giver id, or nil when there is no giver.
- **Returns**
    - `CcbResult`: result `value` is a reserved CcbMissionSnapshot.

<!-- ccb-lua-function:CcbMissionsApi.select -->
#### `CcbMissionsApi.select(owner, token)` {#ccbmissionsapi-select}

Perform the select operation on `CcbMissionsApi`.

- **Parameters**
    - `owner` (`GameHandle`, **required**): Exact avatar owner.
    - `token` (`MissionToken`, **required**): Exact mission-instance token.
- **Returns**
    - `CcbResult`: result `value` is a CcbMissionSnapshot.

<!-- ccb-lua-function:CcbMissionsApi.selected -->
#### `CcbMissionsApi.selected(owner)` {#ccbmissionsapi-selected}

Perform the selected operation on `CcbMissionsApi`.

- **Parameters**
    - `owner` (`GameHandle`, **required**): Exact avatar owner; no ambient current mission is selected.
- **Returns**
    - `CcbResult`: result `value` is the owner's selected mission snapshot.

<!-- ccb-lua-function:CcbMissionsApi.set_deadline -->
#### `CcbMissionsApi.set_deadline(token, deadline)` {#ccbmissionsapi-set_deadline}

Perform the set deadline operation on `CcbMissionsApi`.

- **Parameters**
    - `token` (`MissionToken`, **required**): Exact mission-instance token.
    - `deadline` (`TimePoint`, optional): Value for deadline.
- **Returns**
    - `CcbResult`: result `value` is a CcbMissionMutation.

<!-- ccb-lua-function:CcbMissionsApi.set_target -->
#### `CcbMissionsApi.set_target(owner, token, position)` {#ccbmissionsapi-set_target}

Perform the set target operation on `CcbMissionsApi`.

- **Parameters**
    - `owner` (`GameHandle`, **required**): Exact Character holding the active mission.
    - `token` (`MissionToken`, **required**): Exact mission-instance token.
    - `position` (`TripointCoord`, **required**): Absolute overmap-terrain target.
- **Returns**
    - `CcbResult`: result `value` is the assigned target position.

<!-- ccb-lua-function:CcbMissionsApi.step_complete -->
#### `CcbMissionsApi.step_complete(owner, token, step)` {#ccbmissionsapi-step_complete}

Perform the step complete operation on `CcbMissionsApi`.

- **Parameters**
    - `owner` (`GameHandle`, **required**): Exact avatar owner.
    - `token` (`MissionToken`, **required**): Exact mission-instance token.
    - `step` (`integer`, **required**): Bounded native step.
- **Returns**
    - `CcbResult`: result `value` is a CcbMissionMutation.

### CcbModsApi

<!-- ccb-lua-class:CcbModsApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:16318</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16318)

Data structure for ccb mods api.

**Functions & Methods (2):**

<!-- ccb-lua-function:CcbModsApi.active -->
#### `CcbModsApi.active()` {#ccbmodsapi-active}

Perform the active operation on `CcbModsApi`.

- **Parameters**
    - None
- **Returns**
    - `string[]`: Active mod identifiers in load order.

<!-- ccb-lua-function:CcbModsApi.is_active -->
#### `CcbModsApi.is_active(id)` {#ccbmodsapi-is_active}

Perform the is active operation on `CcbModsApi`.

- **Parameters**
    - `id` (`string`, **required**): Mod identifier.
- **Returns**
    - `boolean`

### CcbMonsterDeathOptions

<!-- ccb-lua-class:CcbMonsterDeathOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:21040</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L21040)

Data structure for ccb monster death options.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>remove_corpse?</code> | <code>boolean</code> | Native death_drops policy; true disables native death drops. Omission preserves the Monster's existing policy. |
| <code>suppress_message?</code> | <code>boolean</code> | Native quiet_death policy. Omission preserves the existing policy. |

### CcbMonsterDispositionOptions

<!-- ccb-lua-class:CcbMonsterDispositionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:21061</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L21061)

Data structure for ccb monster disposition options.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>anger?</code> | <code>integer</code> | Native anger value. |
| <code>morale?</code> | <code>integer</code> | Native morale value. |
| <code>friendly?</code> | <code>integer</code> | Native friendliness counter; zero is unfriendly, negative is permanent. |

### CcbMonsterPopulationOptions

<!-- ccb-lua-class:CcbMonsterPopulationOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:20951</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20951)

Data structure for ccb monster population options.

**Fields (10):**

| Field | Type | Description |
| --- | --- | --- |
| <code>count?</code> | <code>integer&#124;fun():integer</code> | Real-monster attempts, 0..2147483647; defaults to one. A synchronous provider runs once after native prototype construction, before placement, and is never retained. |
| <code>hallucinations?</code> | <code>integer</code> | Hallucination attempts, 0..2147483647; defaults to zero. These run before real-monster attempts. |
| <code>min_radius?</code> | <code>integer</code> | Native placement radius, 0..60; defaults to one. |
| <code>max_radius?</code> | <code>integer</code> | Native placement radius, 0..60; defaults to ten and cannot be below min_radius. |
| <code>outdoor_only?</code> | <code>boolean</code> | Restrict native placement to outdoor tiles. |
| <code>indoor_only?</code> | <code>boolean</code> | Restrict native placement to indoor tiles; mutually exclusive with outdoor_only. |
| <code>open_air_allowed?</code> | <code>boolean</code> | Permit native open-air placement. |
| <code>friendly?</code> | <code>boolean</code> | Set permanent friendliness on successful spawns. |
| <code>temporary_drop_items?</code> | <code>boolean</code> | Allow temporary real monsters to leave native items/corpses; defaults to false. |
| <code>lifespan?</code> | <code>TimeDuration&#124;{minimum:TimeDuration,maximum:TimeDuration}</code> | A constant or inclusive native integer range within 0 turns..10000 days. A range draws after each accepted placement, before hallucination creation or after real-monster creation; equal endpoints still draw. Zero uses the native non-temporary/default-hallucination policy. Positive real-monster lifetimes set native summon time and drop policy. |

### CcbMonsterSpawnOptions

<!-- ccb-lua-class:CcbMonsterSpawnOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:20889</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20889)

Data structure for ccb monster spawn options.

**Fields (14):**

| Field | Type | Description |
| --- | --- | --- |
| <code>min_radius?</code> | <code>integer</code> | Minimum placement radius (0..60). |
| <code>max_radius?</code> | <code>integer</code> | Maximum placement radius (0..60). |
| <code>outdoor_only?</code> | <code>boolean</code> | Restrict placement to outdoor tiles. |
| <code>indoor_only?</code> | <code>boolean</code> | Restrict placement to indoor tiles. |
| <code>open_air_allowed?</code> | <code>boolean</code> | Permit open-air placement. |
| <code>upgrade?</code> | <code>boolean</code> | Apply native monster upgrade after placement. |
| <code>friendly?</code> | <code>boolean</code> | Set permanent friendliness on spawn. |
| <code>pet?</code> | <code>boolean</code> | Mark the spawned monster as a player pet. |
| <code>pacified?</code> | <code>boolean</code> | Mark the spawned monster as pacified. |
| <code>hallucination?</code> | <code>boolean</code> | Spawn as a hallucination. |
| <code>temporary_drop_items?</code> | <code>boolean</code> | Allow temporary spawned monsters to drop items/corpses. |
| <code>name?</code> | <code>string</code> | Optional custom name for the monster. |
| <code>summoner?</code> | <code>GameHandle</code> | Optional summoner Creature handle. |
| <code>lifespan?</code> | <code>TimeDuration&#124;{minimum:TimeDuration,maximum:TimeDuration}</code> | Optional summon/hallucination lifespan. |

### CcbMonstersApi

<!-- ccb-lua-class:CcbMonstersApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:20997</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20997)

Data structure for ccb monsters api.

**Functions & Methods (13):**

<!-- ccb-lua-function:CcbMonstersApi.cast_spell -->
#### `CcbMonstersApi.cast_spell(monster, spell, options)` {#ccbmonstersapi-cast_spell}

Cast a native fake spell from a live monster. With no target, use the caster's tile.

- **Parameters**
    - `monster` (`GameHandle`, **required**): Exact live Monster.
    - `spell` (`GameId`, **required**): GameId&lt;spell&gt;.
    - `options` (`CcbCharacterCastSpellOptions`, optional): Value for options.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbMonstersApi.count_groups_nearby -->
#### `CcbMonstersApi.count_groups_nearby(origin, groups, options)` {#ccbmonstersapi-count_groups_nearby}

Perform the count groups nearby operation on `CcbMonstersApi`.

- **Parameters**
    - `origin` (`TripointCoord`, **required**): Absolute map-square center.
    - `groups` (`GameId|GameId[]`, **required**): Single GameId&lt;monster_group&gt; or dense array of monster group IDs.
    - `options` (`CcbNearbyMonsterCountOptions`, optional): Value for options.
- **Returns**
    - `CcbResult`: result `value` is the matching monster count.

<!-- ccb-lua-function:CcbMonstersApi.count_nearby -->
#### `CcbMonstersApi.count_nearby(origin, ids, options)` {#ccbmonstersapi-count_nearby}

Count the complete native creature selection without pagination. Nil/empty IDs match every monster type.

- **Parameters**
    - `origin` (`TripointCoord`, **required**): Absolute map-square center.
    - `ids` (`GameId[]`, optional): Dense array of at most 256 registered GameId&lt;monster&gt; values.
    - `options` (`CcbNearbyMonsterCountOptions`, optional): Value for options.
- **Returns**
    - `CcbResult`: result value is the native selected count.

<!-- ccb-lua-function:CcbMonstersApi.count_species_nearby -->
#### `CcbMonstersApi.count_species_nearby(origin, species, options)` {#ccbmonstersapi-count_species_nearby}

Perform the count species nearby operation on `CcbMonstersApi`.

- **Parameters**
    - `origin` (`TripointCoord`, **required**): Absolute map-square center.
    - `species` (`GameId|GameId[]`, **required**): Single GameId&lt;species&gt; or dense array of species IDs.
    - `options` (`CcbNearbyMonsterCountOptions`, optional): Value for options.
- **Returns**
    - `CcbResult`: result `value` is the matching monster count.

<!-- ccb-lua-function:CcbMonstersApi.die -->
#### `CcbMonstersApi.die(monster, options)` {#ccbmonstersapi-die}

Enter native Monster death, including its native death callbacks and events. Storage is retained until the detached result is produced, even if a death callback removes it from the scene.

- **Parameters**
    - `monster` (`GameHandle`, **required**): Exact live Monster belonging to the active native scene.
    - `options` (`CcbMonsterDeathOptions`, optional): Value for options.
- **Returns**
    - `CcbResult`: result value contains dead, changed and the explicitly requested flags; no removed Monster handle is fabricated.

<!-- ccb-lua-function:CcbMonstersApi.modify_disposition -->
#### `CcbMonstersApi.modify_disposition(monster, deltas)` {#ccbmonstersapi-modify_disposition}

Perform the modify disposition operation on `CcbMonstersApi`.

- **Parameters**
    - `monster` (`GameHandle`, **required**): Exact live monster.
    - `deltas` (`CcbMonsterDispositionOptions`, **required**): Signed anger, morale, and friendly deltas.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbMonstersApi.nearby -->
#### `CcbMonstersApi.nearby(origin, radius, ids)` {#ccbmonstersapi-nearby}

Return live monsters on the origin's z-level in native tracker order.

- **Parameters**
    - `origin` (`TripointCoord`, **required**): Absolute map-square center.
    - `radius` (`integer`, **required**): Native game distance in 0..1000.
    - `ids` (`GameId[]`, optional): Dense array of at most 256 registered GameId&lt;monster&gt; values. Nil or empty matches all.
- **Returns**
    - `CcbNearbyMonstersResult`: result

<!-- ccb-lua-function:CcbMonstersApi.seeing_position -->
#### `CcbMonstersApi.seeing_position(position, radius)` {#ccbmonstersapi-seeing_position}

Return same-z monsters that can see the tile, in native creature iteration order.

- **Parameters**
    - `position` (`TripointCoord`, **required**): Absolute map-square position.
    - `radius` (`integer`, **required**): Native distance, 0 through 1000.
- **Returns**
    - `GameHandle[]`: monsters

<!-- ccb-lua-function:CcbMonstersApi.set_disposition -->
#### `CcbMonstersApi.set_disposition(monster, values)` {#ccbmonstersapi-set_disposition}

Perform the set disposition operation on `CcbMonstersApi`.

- **Parameters**
    - `monster` (`GameHandle`, **required**): Exact live monster.
    - `values` (`CcbMonsterDispositionOptions`, **required**): Value for values.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbMonstersApi.set_friendly -->
#### `CcbMonstersApi.set_friendly(monster, friendly)` {#ccbmonstersapi-set_friendly}

Perform the set friendly operation on `CcbMonstersApi`.

- **Parameters**
    - `monster` (`GameHandle`, **required**): Exact live monster.
    - `friendly` (`boolean`, **required**): True sets permanent friendliness (-1); false sets 0.
- **Returns**
    - `CcbResult`: result

<!-- ccb-lua-function:CcbMonstersApi.set_hp -->
#### `CcbMonstersApi.set_hp(monster, hp)` {#ccbmonstersapi-set_hp}

Assign raw aggregate monster HP through the native setter, without clamping or running healing effects.

- **Parameters**
    - `monster` (`GameHandle`, **required**): Exact live Monster.
    - `hp` (`integer`, **required**): Native signed integer.
- **Returns**
    - `CcbResult`: result The assigned HP.

<!-- ccb-lua-function:CcbMonstersApi.set_summon -->
#### `CcbMonstersApi.set_summon(monster, lifespan, summoner, temporary_drop_items)` {#ccbmonstersapi-set_summon}

Perform the set summon operation on `CcbMonstersApi`.

- **Parameters**
    - `monster` (`GameHandle`, **required**): Exact live monster.
    - `lifespan` (`TimeDuration`, **required**): Summon lifespan duration.
    - `summoner` (`GameHandle`, optional): Optional summoner Creature handle.
    - `temporary_drop_items` (`boolean`, optional): Whether the temporary summon drops items/corpse on death.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbMonstersApi.type_has_flag -->
#### `CcbMonstersApi.type_has_flag(monster_type, flag)` {#ccbmonstersapi-type_has_flag}

Read a flag from the registered monster type, including after the individual monster's death.

- **Parameters**
    - `monster_type` (`GameId`, **required**): GameId&lt;monster&gt;.
    - `flag` (`GameId`, **required**): GameId&lt;monster_flag&gt;.
- **Returns**
    - `boolean`

### CcbMoraleAddOptions

<!-- ccb-lua-class:CcbMoraleAddOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:18929</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18929)

Data structure for ccb morale add options.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>duration?</code> | <code>TimeDuration</code> | Nonnegative; defaults to one hour. |
| <code>decay_start?</code> | <code>TimeDuration</code> | Nonnegative; defaults to thirty minutes. |
| <code>capped?</code> | <code>boolean</code> | Defaults to false; uses native stacking rules. |

### CcbMoraleApi

<!-- ccb-lua-class:CcbMoraleApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:19028</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19028)

Data structure for ccb morale api.

**Functions & Methods (2):**

<!-- ccb-lua-function:CcbMoraleApi.add -->
#### `CcbMoraleApi.add(character, morale, bonus, max_bonus, options)` {#ccbmoraleapi-add}

Add morale to the explicit Character, preserving native caps, stacking and decay.

- **Parameters**
    - `character` (`GameHandle`, **required**): Value for character.
    - `morale` (`GameId`, **required**): GameId&lt;morale&gt;.
    - `bonus` (`integer`, **required**): Native signed 32-bit amount.
    - `max_bonus` (`integer`, **required**): Native signed 32-bit cap.
    - `options` (`CcbMoraleAddOptions`, optional): Value for options.
- **Returns**
    - `CcbResult`: result `value` contains before, after and changed.

<!-- ccb-lua-function:CcbMoraleApi.remove -->
#### `CcbMoraleApi.remove(character, morale)` {#ccbmoraleapi-remove}

Remove one morale type. Repeated removal has no further effect.

- **Parameters**
    - `character` (`GameHandle`, **required**): Value for character.
    - `morale` (`GameId`, **required**): GameId&lt;morale&gt;.
- **Returns**
    - `CcbResult`: result `value` contains before, after and changed.

### CcbMovementModesSnapshot

<!-- ccb-lua-class:CcbMovementModesSnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:20474</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20474)

Data structure for ccb movement modes snapshot.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>items</code> | <code>table</code> | Mapping table for items. |
| <code>count</code> | <code>integer</code> | Numeric value for count. |
| <code>current_id</code> | <code>string</code> | String or ID for current id. |
| <code>desired_id</code> | <code>string</code> | String or ID for desired id. |

### CcbMutationAttackOptions

<!-- ccb-lua-class:CcbMutationAttackOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:7459</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7459)

Data structure for ccb mutation attack options.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>player_message?</code> | <code>string&#124;LocalizedText</code> | Translatable text for player message. |
| <code>attack_text_u?</code> | <code>string&#124;LocalizedText</code> | Translatable text for attack text u. |
| <code>npc_message?</code> | <code>string&#124;LocalizedText</code> | Translatable text for npc message. |
| <code>attack_text_npc?</code> | <code>string&#124;LocalizedText</code> | Translatable text for attack text npc. |
| <code>[string]</code> | <code>any</code> | Additional extension key/value entries. |

### CcbMutationComfortOptions

<!-- ccb-lua-class:CcbMutationComfortOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:7474</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7474)

Data structure for ccb mutation comfort options.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>try_message?</code> | <code>string&#124;LocalizedText</code> | Translatable text for try message. |
| <code>hint_message?</code> | <code>string&#124;LocalizedText</code> | Translatable text for hint message. |
| <code>sleep_message?</code> | <code>string&#124;LocalizedText</code> | Translatable text for sleep message. |
| <code>[string]</code> | <code>any</code> | Additional extension key/value entries. |

### CcbMutationDefinitionQuery

<!-- ccb-lua-class:CcbMutationDefinitionQuery -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:19521</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19521)

Data structure for ccb mutation definition query.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | Numeric value for offset. |
| <code>limit?</code> | <code>integer</code> | Numeric value for limit. |
| <code>order?</code> | <code>&quot;id&quot;&#124;&quot;native&quot;</code> | Default id; native preserves the loaded mutation registry order. |

### CcbMutationReflexCondition

<!-- ccb-lua-class:CcbMutationReflexCondition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:7466</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7466)

Data structure for ccb mutation reflex condition.

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>handler?</code> | <code>string</code> | Named boolean reflex handler evaluated for this condition. |
| <code>message_on?</code> | <code>string&#124;LocalizedText</code> | Translatable text for message on. |
| <code>msg_on?</code> | <code>string&#124;LocalizedText</code> | Translatable text for msg on. |
| <code>message_off?</code> | <code>string&#124;LocalizedText</code> | Translatable text for message off. |
| <code>msg_off?</code> | <code>string&#124;LocalizedText</code> | Translatable text for msg off. |
| <code>[string]</code> | <code>any</code> | Additional extension key/value entries. |

### CcbMutationReflexOptions

<!-- ccb-lua-class:CcbMutationReflexOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:7480</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7480)

Data structure for ccb mutation reflex options.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>conditions</code> | <code>CcbMutationReflexCondition[]</code> | Array list for conditions. |

### CcbMutationStateQueryOptions

<!-- ccb-lua-class:CcbMutationStateQueryOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:19493</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19493)

Data structure for ccb mutation state query options.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | Non-negative page offset. |
| <code>limit?</code> | <code>integer</code> | Bounded page limit. |
| <code>query?</code> | <code>string</code> | Optional substring filter. |

### CcbMutationTransformOptions

<!-- ccb-lua-class:CcbMutationTransformOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:7453</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7453)

Data structure for ccb mutation transform options.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>target</code> | <code>string</code> | String or ID for target. |
| <code>message?</code> | <code>string&#124;LocalizedText</code> | Translatable text for message. |
| <code>msg_transform?</code> | <code>string&#124;LocalizedText</code> | Translatable text for msg transform. |
| <code>[string]</code> | <code>any</code> | Additional extension key/value entries. |

### CcbMutationTypeRemoval

<!-- ccb-lua-class:CcbMutationTypeRemoval -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:18916</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18916)

Data structure for ccb mutation type removal.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>type</code> | <code>string</code> | Requested mutation type (a mutation's `types` membership, not its category). |
| <code>removed</code> | <code>GameId[]</code> | Detached GameId&lt;mutation&gt; array; ordering is unspecified. |
| <code>removed_count</code> | <code>integer</code> | Number of removed mutations; zero when nothing matches. |

### CcbMutationVariantOptions

<!-- ccb-lua-class:CcbMutationVariantOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:7447</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7447)

Data structure for ccb mutation variant options.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |
| <code>name</code> | <code>string&#124;LocalizedText</code> | Translatable text for name. |
| <code>description</code> | <code>string&#124;LocalizedText</code> | Translatable text for description. |
| <code>[string]</code> | <code>any</code> | Additional extension key/value entries. |

### CcbMutationsApi

<!-- ccb-lua-class:CcbMutationsApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:19498</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19498)

Data structure for ccb mutations api.

**Functions & Methods (23):**

<!-- ccb-lua-function:CcbMutationsApi.category_count -->
#### `CcbMutationsApi.category_count(character, category, count_type, owned_only)` {#ccbmutationsapi-category_count}

Count native mutation-category entries. With owned_only, count the Character's held mutations.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact avatar or NPC handle.
    - `category` (`GameId`, **required**): GameId&lt;mutation_category&gt;.
    - `count_type` (`"POSITIVE"|"NEGATIVE"|"ALL"`, optional): Defaults to ALL.
    - `owned_only` (`boolean`, optional): Count currently held mutations rather than all entries in the category; defaults to false.
- **Returns**
    - `CcbResult`: result `value` is the native mutation count.

<!-- ccb-lua-function:CcbMutationsApi.definition -->
#### `CcbMutationsApi.definition(id)` {#ccbmutationsapi-definition}

Perform the definition operation on `CcbMutationsApi`.

- **Parameters**
    - `id` (`GameId`, **required**): GameId&lt;mutation&gt;.
- **Returns**
    - `table`: Detached mutation definition snapshot.

<!-- ccb-lua-function:CcbMutationsApi.definitions -->
#### `CcbMutationsApi.definitions(options)` {#ccbmutationsapi-definitions}

Read detached mutation definitions in pages, optionally preserving native registry order.

- **Parameters**
    - `options` (`CcbMutationDefinitionQuery`, optional): Value for options.
- **Returns**
    - `table`: page Contains items, total, offset, limit, returned and has_more; each item has a mutation GameId in id.

<!-- ccb-lua-function:CcbMutationsApi.erase -->
#### `CcbMutationsApi.erase(character, mutation)` {#ccbmutationsapi-erase}

Clear native mutation state, retaining base-trait bookkeeping and adding no loss event. An absent mutation is accepted; native unset hooks and cache updates still run as applicable.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact avatar or NPC handle; runtime-callback write only.
    - `mutation` (`GameId`, **required**): GameId&lt;mutation&gt;.
- **Returns**
    - `CcbResult`: result `value` contains existed, present and base_trait.

<!-- ccb-lua-function:CcbMutationsApi.get -->
#### `CcbMutationsApi.get(character, id)` {#ccbmutationsapi-get}

Perform the get operation on `CcbMutationsApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact avatar or NPC handle.
    - `id` (`GameId`, **required**): GameId&lt;mutation&gt;.
- **Returns**
    - `CcbResult`: result `value` is a detached mutation state snapshot.

<!-- ccb-lua-function:CcbMutationsApi.grant -->
#### `CcbMutationsApi.grant(character, mutation, variant)` {#ccbmutationsapi-grant}

Grant a new permanent mutation without clearing other mutations sharing its types. An existing mutation returns already_present; success emits gains_mutation.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact avatar or NPC handle; runtime-callback write only.
    - `mutation` (`GameId`, **required**): GameId&lt;mutation&gt;.
    - `variant` (`string`, optional): Optional known variant id.
- **Returns**
    - `CcbResult`: result `value` is a detached mutation state snapshot.

<!-- ccb-lua-function:CcbMutationsApi.has -->
#### `CcbMutationsApi.has(character, mutation)` {#ccbmutationsapi-has}

Read whether the explicit Character has a mutation; compose multiple queries with Lua `or`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact avatar or NPC handle.
    - `mutation` (`GameId`, **required**): GameId&lt;mutation&gt;.
- **Returns**
    - `CcbResult`: result `value` is boolean.

<!-- ccb-lua-function:CcbMutationsApi.has_id_text -->
#### `CcbMutationsApi.has_id_text(character, id_text)` {#ccbmutationsapi-has_id_text}

Read a Character's mutation cache by the exact native ID text used by native `has_trait` and `has_any_trait` predicates. Unknown text returns false like Character::has_trait. Long and control-containing text is passed through unchanged.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact avatar or NPC handle.
    - `id_text` (`string`, **required**): Raw native mutation ID text; no GameId length or character validation is applied.
- **Returns**
    - `CcbResult`: result `value` is boolean.

<!-- ccb-lua-function:CcbMutationsApi.invoke_activation -->
#### `CcbMutationsApi.invoke_activation(character, mutation, active)` {#ccbmutationsapi-invoke_activation}

Invoke the native activation/deactivation action, including repeat costs, transforms and callbacks. Does not require a permanent or activatable trait. The native action may create cached mutation state.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact avatar or NPC handle; runtime-callback write only.
    - `mutation` (`GameId`, **required**): GameId&lt;mutation&gt;.
    - `active` (`boolean`, **required**): true invokes activation; false invokes deactivation.
- **Returns**
    - `CcbResult`: result `value` contains resulting present and active flags.

<!-- ccb-lua-function:CcbMutationsApi.is_purifiable -->
#### `CcbMutationsApi.is_purifiable(character, mutation)` {#ccbmutationsapi-is_purifiable}

Read the explicit Character's current purifiability, including intrinsic overrides. This is not the static mutation definition's purifiable flag.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact avatar or NPC handle.
    - `mutation` (`GameId`, **required**): GameId&lt;mutation&gt;.
- **Returns**
    - `CcbResult`: result `value` is boolean; stale handles return an error envelope.

<!-- ccb-lua-function:CcbMutationsApi.is_purifiable_id_text -->
#### `CcbMutationsApi.is_purifiable_id_text(character, id_text)` {#ccbmutationsapi-is_purifiable_id_text}

Read purifiability with the exact native ID text used by EOC conditions. Unknown text returns false; long and control-containing text passes through unchanged. This includes the definition flag and the Character's intrinsic override.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact avatar or NPC handle.
    - `id_text` (`string`, **required**): Raw native mutation ID text, without GameId validation.
- **Returns**
    - `CcbResult`: result `value` is boolean; stale handles return an error envelope.

<!-- ccb-lua-function:CcbMutationsApi.is_visible_to -->
#### `CcbMutationsApi.is_visible_to(observed, observer, mutation)` {#ccbmutationsapi-is_visible_to}

Check a mutation's visibility to the explicit observer, including the native visibility threshold.

- **Parameters**
    - `observed` (`GameHandle`, **required**): Character whose mutation is inspected.
    - `observer` (`GameHandle`, **required**): Character performing the observation.
    - `mutation` (`GameId`, **required**): GameId&lt;mutation&gt;.
- **Returns**
    - `CcbResult`: result `value` is boolean.

<!-- ccb-lua-function:CcbMutationsApi.list -->
#### `CcbMutationsApi.list(character, options)` {#ccbmutationsapi-list}

Perform the list operation on `CcbMutationsApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact avatar or NPC handle.
    - `options` (`CcbMutationStateQueryOptions`, optional): Value for options.
- **Returns**
    - `CcbResult`: result `value` is a bounded page of active mutation state snapshots.

<!-- ccb-lua-function:CcbMutationsApi.mutate -->
#### `CcbMutationsApi.mutate(character, true_random_chance, use_vitamins)` {#ccbmutationsapi-mutate}

Invoke native random mutation selection for the explicit Character.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact avatar or NPC handle; runtime-callback write only.
    - `true_random_chance` (`integer`, optional): Non-negative chance from 0 through 1000000; defaults to 0.
    - `use_vitamins` (`boolean`, optional): Defaults to true.
- **Returns**
    - `CcbResult`: result `value` contains changed, before_count and after_count.

<!-- ccb-lua-function:CcbMutationsApi.mutate_category -->
#### `CcbMutationsApi.mutate_category(character, category, use_vitamins, true_random)` {#ccbmutationsapi-mutate_category}

Invoke native category mutation selection for the explicit Character.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact avatar or NPC handle; runtime-callback write only.
    - `category` (`GameId`, optional): GameId&lt;mutation_category&gt;; nil selects any category.
    - `use_vitamins` (`boolean`, optional): Defaults to true.
    - `true_random` (`boolean`, optional): Defaults to false.
- **Returns**
    - `CcbResult`: result `value` contains changed, before_count and after_count.

<!-- ccb-lua-function:CcbMutationsApi.mutate_towards -->
#### `CcbMutationsApi.mutate_towards(character, mutation, category, use_vitamins)` {#ccbmutationsapi-mutate_towards}

Mutate the explicit Character toward a permanent mutation using native rules.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact avatar or NPC handle; runtime-callback write only.
    - `mutation` (`GameId`, **required**): Valid GameId&lt;mutation&gt;.
    - `category` (`GameId`, optional): Optional GameId&lt;mutation_category&gt;; nil uses native default category selection.
    - `use_vitamins` (`boolean`, optional): Defaults to true.
- **Returns**
    - `CcbResult`: result `value` contains changed, before_count, after_count and accepted.

<!-- ccb-lua-function:CcbMutationsApi.remove -->
#### `CcbMutationsApi.remove(character, mutation)` {#ccbmutationsapi-remove}

Remove a permanent mutation and synchronize base-trait bookkeeping and native events. An absent permanent mutation returns not_permanent. This is not legacy unset_mutation semantics.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact avatar or NPC handle; runtime-callback write only.
    - `mutation` (`GameId`, **required**): GameId&lt;mutation&gt;.
- **Returns**
    - `CcbResult`: result `value` contains the removed snapshot and remaining present flag.

<!-- ccb-lua-function:CcbMutationsApi.remove_category -->
#### `CcbMutationsApi.remove_category(character, category)` {#ccbmutationsapi-remove_category}

Remove all mutations of a category using native unset semantics, without purifier downgrades.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact avatar or NPC handle; runtime-callback write only.
    - `category` (`GameId`, **required**): Valid GameId&lt;mutation_category&gt;.
- **Returns**
    - `CcbResult`: result `value` contains category, removed GameId&lt;mutation&gt;[] and removed_count.

<!-- ccb-lua-function:CcbMutationsApi.remove_type -->
#### `CcbMutationsApi.remove_type(character, mutation_type)` {#ccbmutationsapi-remove_type}

Remove all mutations of a type from the explicit avatar or NPC; runtime-callback write only. Uses native unset semantics, without purifier downgrades or restoring prerequisites. Unknown types succeed with an empty result. Invalid types raise invalid_argument; expired, wrong-kind or stale handles return the normal GameHandle error envelope.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact Character handle.
    - `mutation_type` (`string`, **required**): Nonempty, NUL-free mutation type, at most 256 bytes.
- **Returns**
    - `CcbResult`: result `value` is CcbMutationTypeRemoval.

<!-- ccb-lua-function:CcbMutationsApi.replace -->
#### `CcbMutationsApi.replace(character, mutation, variant)` {#ccbmutationsapi-replace}

Replace other mutations sharing any type, then apply the requested mutation using native set semantics. Keeps base-trait bookkeeping and adds no gain/loss events; native hooks still apply.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact avatar or NPC handle; runtime-callback write only.
    - `mutation` (`GameId`, **required**): GameId&lt;mutation&gt;.
    - `variant` (`string`, optional): Native variant selection; unknown or omitted variants use native fallback.
- **Returns**
    - `CcbResult`: result `value` contains present and variant.

<!-- ccb-lua-function:CcbMutationsApi.set_active -->
#### `CcbMutationsApi.set_active(character, mutation, active, retrigger)` {#ccbmutationsapi-set_active}

Request an activatable permanent mutation's state, skipping an already-satisfied state. Not-permanent or non-activatable mutations return errors; accepted indicates the resulting state.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact avatar or NPC handle; runtime-callback write only.
    - `mutation` (`GameId`, **required**): GameId&lt;mutation&gt;.
    - `active` (`boolean`, **required**): Value for active.
    - `retrigger` (`boolean`, optional): Invoke activation/deactivation again even if already in the requested state; defaults to false. Repeated calls may consume resources or run callbacks.
- **Returns**
    - `CcbResult`: result `value` contains before, after, requested, accepted and present.

<!-- ccb-lua-function:CcbMutationsApi.set_purifiable -->
#### `CcbMutationsApi.set_purifiable(character, mutation, purifiable)` {#ccbmutationsapi-set_purifiable}

Set a present mutation's intrinsic purifiability override; runtime-callback write only. Absent mutations are unchanged. The definition's own non-purifiable flag still applies.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact avatar or NPC handle.
    - `mutation` (`GameId`, **required**): GameId&lt;mutation&gt;.
    - `purifiable` (`boolean`, **required**): Value for purifiable.
- **Returns**
    - `CcbResult`: result `value` contains present, before, after and changed booleans.

<!-- ccb-lua-function:CcbMutationsApi.set_variant -->
#### `CcbMutationsApi.set_variant(character, id, variant)` {#ccbmutationsapi-set_variant}

Perform the set variant operation on `CcbMutationsApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact avatar or NPC handle.
    - `id` (`GameId`, **required**): GameId&lt;mutation&gt;.
    - `variant` (`string`, **required**): Variant identifier for the mutation.
- **Returns**
    - `CcbResult`

### CcbNearEarthOrbitElements

<!-- ccb-lua-class:CcbNearEarthOrbitElements -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:22193</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L22193)

Data structure for ccb near earth orbit elements.

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>perigee_altitude_km</code> | <code>number</code> | Perigee above the 6371 km reference sphere, at least 160 km. |
| <code>apogee_altitude_km</code> | <code>number</code> | Apogee at or above perigee, at most 2000 km. |
| <code>inclination_deg</code> | <code>number</code> | Inclination from 0 to 180 degrees. |
| <code>ascending_node_deg</code> | <code>number</code> | Longitude of ascending node from 0 to 360 degrees. |
| <code>argument_of_perigee_deg</code> | <code>number</code> | Argument of perigee from 0 to 360 degrees. |
| <code>mean_anomaly_deg</code> | <code>number</code> | Mean anomaly at elapsed_s = 0, from 0 to 360 degrees. |

### CcbNearEarthOrbitState

<!-- ccb-lua-class:CcbNearEarthOrbitState -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:22206</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L22206)

Data structure for ccb near earth orbit state.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>position_km</code> | <code>CcbEnvironmentModelVector</code> | Earth-centered inertial position in km. |
| <code>velocity_km_s</code> | <code>CcbEnvironmentModelVector</code> | Earth-centered inertial velocity in km/s. |
| <code>altitude_km</code> | <code>number</code> | Radial altitude above the 6371 km reference sphere. |
| <code>period_s</code> | <code>number</code> | Orbital period in seconds. |

### CcbNearbyMonsterCountOptions

<!-- ccb-lua-class:CcbNearbyMonsterCountOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:21029</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L21029)

Data structure for ccb nearby monster count options.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>radius?</code> | <code>integer</code> | Native game distance in 0..1000; defaults to 1000. |
| <code>attitude?</code> | <code>&#x27;hostile&#x27;&#124;&#x27;friendly&#x27;&#124;&#x27;both&#x27;</code> | Native monster attitude relative to the active player; defaults to hostile. |

### CcbNearbyMonstersResult

<!-- ccb-lua-class:CcbNearbyMonstersResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:21000</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L21000) · **Inherits:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

Data structure for ccb nearby monsters result.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>value?</code> | <code>GameHandle[]</code> | Array list for value. |

### CcbNeedsApi

<!-- ccb-lua-class:CcbNeedsApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:17034</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17034)

Data structure for ccb needs api.

**Functions & Methods (32):**

<!-- ccb-lua-function:CcbNeedsApi.add_morale -->
#### `CcbNeedsApi.add_morale(character, type, bonus, options)` {#ccbneedsapi-add_morale}

Perform the add morale operation on `CcbNeedsApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character.
    - `type` (`GameId`, **required**): GameId&lt;morale&gt;.
    - `bonus` (`integer`, **required**): Morale bonus magnitude.
    - `options` (`CcbNeedsMoraleOptions`, optional): Value for options.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbNeedsApi.clear_morale -->
#### `CcbNeedsApi.clear_morale(character)` {#ccbneedsapi-clear_morale}

Perform the clear morale operation on `CcbNeedsApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbNeedsApi.daily_calories -->
#### `CcbNeedsApi.daily_calories(character, day, kind)` {#ccbneedsapi-daily_calories}

Perform the daily calories operation on `CcbNeedsApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character.
    - `day` (`integer`, optional): Optional day offset.
    - `kind` (`string`, optional): Optional calorie bucket selector.
- **Returns**
    - `CcbResult`: result `value` is the daily calorie snapshot.

<!-- ccb-lua-function:CcbNeedsApi.fall_asleep -->
#### `CcbNeedsApi.fall_asleep(character, duration)` {#ccbneedsapi-fall_asleep}

Perform the fall asleep operation on `CcbNeedsApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character.
    - `duration` (`TimeDuration`, **required**): Native requested sleep duration.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbNeedsApi.fill_stomach -->
#### `CcbNeedsApi.fill_stomach(character, capacity_fraction, calories_per_ml)` {#ccbneedsapi-fill_stomach}

Perform the fill stomach operation on `CcbNeedsApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character.
    - `capacity_fraction` (`number`, **required**): Target fraction of native stomach capacity.
    - `calories_per_ml` (`number`, **required**): Kilocalories added per additional milliliter.
- **Returns**
    - `CcbResult`: result value is the added volume in milliliters, or zero when already full enough.

<!-- ccb-lua-function:CcbNeedsApi.get -->
#### `CcbNeedsApi.get(character)` {#ccbneedsapi-get}

Perform the get operation on `CcbNeedsApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character.
- **Returns**
    - `CcbResult`: result value is the detached native needs snapshot, including thirst, stamina/stamina_max, oxygen/oxygen_max and stored_kcal.

<!-- ccb-lua-function:CcbNeedsApi.get_base_pain -->
#### `CcbNeedsApi.get_base_pain(creature)` {#ccbneedsapi-get_base_pain}

Read raw base pain (`Creature::get_pain()`) excluding wound pain.

- **Parameters**
    - `creature` (`GameHandle`, **required**): Exact live Creature handle (Character or monster).
- **Returns**
    - `CcbResult`: result `value` is integer base pain.

<!-- ccb-lua-function:CcbNeedsApi.get_gut_calories -->
#### `CcbNeedsApi.get_gut_calories(character)` {#ccbneedsapi-get_gut_calories}

Perform the get gut calories operation on `CcbNeedsApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character.
- **Returns**
    - `CcbResult`: result `value` is current stomach/gut kilocalories.

<!-- ccb-lua-function:CcbNeedsApi.get_gut_vitamin -->
#### `CcbNeedsApi.get_gut_vitamin(character, id)` {#ccbneedsapi-get_gut_vitamin}

Perform the get gut vitamin operation on `CcbNeedsApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character.
    - `id` (`GameId`, **required**): GameId&lt;vitamin&gt;.
- **Returns**
    - `CcbResult`: result `value` is stomach/gut vitamin amount.

<!-- ccb-lua-function:CcbNeedsApi.get_vitamin -->
#### `CcbNeedsApi.get_vitamin(character, id)` {#ccbneedsapi-get_vitamin}

Perform the get vitamin operation on `CcbNeedsApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character handle.
    - `id` (`GameId`, **required**): GameId&lt;vitamin&gt;.
- **Returns**
    - `CcbResult`: result `value` is the current vitamin amount.

<!-- ccb-lua-function:CcbNeedsApi.modify -->
#### `CcbNeedsApi.modify(character, deltas)` {#ccbneedsapi-modify}

Perform the modify operation on `CcbNeedsApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character.
    - `deltas` (`CcbNeedsSetOptions`, **required**): Signed need deltas to apply.
- **Returns**
    - `CcbResult`: result `value` contains before and after needs snapshots.

<!-- ccb-lua-function:CcbNeedsApi.modify_base_pain -->
#### `CcbNeedsApi.modify_base_pain(creature, delta)` {#ccbneedsapi-modify_base_pain}

Adjust raw base pain directly, clamping at zero.

- **Parameters**
    - `creature` (`GameHandle`, **required**): Exact live Creature handle (Character or monster).
    - `delta` (`integer`, **required**): Signed change to base pain.
- **Returns**
    - `CcbResult`: result `value` is the updated base pain.

<!-- ccb-lua-function:CcbNeedsApi.modify_calories -->
#### `CcbNeedsApi.modify_calories(character, delta, ignore_weariness)` {#ccbneedsapi-modify_calories}

Adjust stored calories through native calorie accounting.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character handle.
    - `delta` (`integer`, **required**): Signed kilocalorie change whose multiplication by 1000 fits the native signed-int calorie unit.
    - `ignore_weariness` (`boolean`, optional): Skip the weariness adjustment when true.
- **Returns**
    - `CcbResult`: result `value` contains before and after needs snapshots and the applied delta.

<!-- ccb-lua-function:CcbNeedsApi.modify_gut_calories -->
#### `CcbNeedsApi.modify_gut_calories(character, delta)` {#ccbneedsapi-modify_gut_calories}

Perform the modify gut calories operation on `CcbNeedsApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character.
    - `delta` (`integer`, **required**): Signed stomach/gut kilocalories delta.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbNeedsApi.modify_gut_vitamin -->
#### `CcbNeedsApi.modify_gut_vitamin(character, id, delta)` {#ccbneedsapi-modify_gut_vitamin}

Perform the modify gut vitamin operation on `CcbNeedsApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character.
    - `id` (`GameId`, **required**): GameId&lt;vitamin&gt;.
    - `delta` (`integer`, **required**): Signed stomach/gut vitamin delta.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbNeedsApi.modify_health -->
#### `CcbNeedsApi.modify_health(character, deltas)` {#ccbneedsapi-modify_health}

Apply the supplied health adjustments through native Character setters.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character handle.
    - `deltas` (`CcbHealthDeltas`, **required**): At least one adjustment must be supplied.
- **Returns**
    - `CcbResult`: result `value` contains before and after health snapshots.

<!-- ccb-lua-function:CcbNeedsApi.modify_pain -->
#### `CcbNeedsApi.modify_pain(character, delta)` {#ccbneedsapi-modify_pain}

Apply a signed pain change through native Character rules, including pain resistance.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character.
    - `delta` (`integer`, **required**): Native signed-int pain change.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbNeedsApi.modify_raw_pain -->
#### `CcbNeedsApi.modify_raw_pain(character, delta)` {#ccbneedsapi-modify_raw_pain}

Adjust raw pain through the native setter, ignoring pain resistance.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character handle.
    - `delta` (`integer`, **required**): Signed change to raw pain.
- **Returns**
    - `CcbResult`: result `value` is the updated raw pain.

<!-- ccb-lua-function:CcbNeedsApi.modify_sleep -->
#### `CcbNeedsApi.modify_sleep(character, adjustments)` {#ccbneedsapi-modify_sleep}

Perform the modify sleep operation on `CcbNeedsApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character.
    - `adjustments` (`CcbNeedsSleepAdjustments`, **required**): Value for adjustments.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbNeedsApi.modify_vitamin -->
#### `CcbNeedsApi.modify_vitamin(character, id, delta)` {#ccbneedsapi-modify_vitamin}

Adjust one Character's vitamin level through native clamping and daily tracking.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character handle.
    - `id` (`GameId`, **required**): GameId&lt;vitamin&gt;.
    - `delta` (`integer`, **required**): Value for delta.
- **Returns**
    - `CcbResult`: result `value` contains before and after vitamin levels.

<!-- ccb-lua-function:CcbNeedsApi.morale -->
#### `CcbNeedsApi.morale(character, type)` {#ccbneedsapi-morale}

Perform the morale operation on `CcbNeedsApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character.
    - `type` (`GameId`, optional): Optional GameId&lt;morale&gt;; omitted returns aggregate morale state.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbNeedsApi.relieve_pain -->
#### `CcbNeedsApi.relieve_pain(character, amount, thermal_relief, duration)` {#ccbneedsapi-relieve_pain}

Relieve character pain using a budget that lowers base pain first and spills remainder into a thermal pain relief effect.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character handle.
    - `amount` (`integer`, **required**): Non-negative pain relief budget.
    - `thermal_relief` (`GameId`, **required**): GameId&lt;effect&gt; of the thermal pain relief effect.
    - `duration` (`TimeDuration`, **required**): Duration for any applied thermal pain relief effect.
- **Returns**
    - `CcbResult`: result `value` is boolean.

<!-- ccb-lua-function:CcbNeedsApi.remove_morale -->
#### `CcbNeedsApi.remove_morale(character, type)` {#ccbneedsapi-remove_morale}

Perform the remove morale operation on `CcbNeedsApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character.
    - `type` (`GameId`, **required**): GameId&lt;morale&gt;.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbNeedsApi.reset_sleep -->
#### `CcbNeedsApi.reset_sleep(character, scope)` {#ccbneedsapi-reset_sleep}

Perform the reset sleep operation on `CcbNeedsApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character.
    - `scope` (`string`, **required**): Sleep counter scope to reset ('daily', 'continuous', or 'all').
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbNeedsApi.set -->
#### `CcbNeedsApi.set(character, values)` {#ccbneedsapi-set}

Assign the supplied fields through their native setters. At least one field is required; native clamps still apply.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character.
    - `values` (`CcbNeedsSetOptions`, **required**): Value for values.
- **Returns**
    - `CcbResult`: result value contains before and after needs snapshots.

<!-- ccb-lua-function:CcbNeedsApi.set_base_pain -->
#### `CcbNeedsApi.set_base_pain(creature, amount)` {#ccbneedsapi-set_base_pain}

Assign raw base pain directly via native `Creature::set_pain()`.

- **Parameters**
    - `creature` (`GameHandle`, **required**): Exact live Creature handle (Character or monster).
    - `amount` (`integer`, **required**): Target non-negative base pain.
- **Returns**
    - `CcbResult`: result `value` is the updated base pain.

<!-- ccb-lua-function:CcbNeedsApi.set_calories -->
#### `CcbNeedsApi.set_calories(character, kcal)` {#ccbneedsapi-set_calories}

Perform the set calories operation on `CcbNeedsApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character.
    - `kcal` (`integer`, **required**): Target stored kilocalories.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbNeedsApi.set_gut_calories -->
#### `CcbNeedsApi.set_gut_calories(character, kcal)` {#ccbneedsapi-set_gut_calories}

Perform the set gut calories operation on `CcbNeedsApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character.
    - `kcal` (`integer`, **required**): Target stomach/gut kilocalories.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbNeedsApi.set_gut_vitamin -->
#### `CcbNeedsApi.set_gut_vitamin(character, id, amount)` {#ccbneedsapi-set_gut_vitamin}

Perform the set gut vitamin operation on `CcbNeedsApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character.
    - `id` (`GameId`, **required**): GameId&lt;vitamin&gt;.
    - `amount` (`integer`, **required**): Target stomach/gut vitamin amount.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbNeedsApi.set_health -->
#### `CcbNeedsApi.set_health(character, adjustments)` {#ccbneedsapi-set_health}

Perform the set health operation on `CcbNeedsApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character.
    - `adjustments` (`CcbNeedsHealthAdjustments`, **required**): Value for adjustments.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbNeedsApi.set_vitamin -->
#### `CcbNeedsApi.set_vitamin(character, id, amount)` {#ccbneedsapi-set_vitamin}

Perform the set vitamin operation on `CcbNeedsApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character handle.
    - `id` (`GameId`, **required**): GameId&lt;vitamin&gt;.
    - `amount` (`integer`, **required**): Requested vitamin level before native clamping.
- **Returns**
    - `CcbResult`: result `value` contains before and after vitamin levels.

<!-- ccb-lua-function:CcbNeedsApi.vomit -->
#### `CcbNeedsApi.vomit(character)` {#ccbneedsapi-vomit}

Perform the vomit operation on `CcbNeedsApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character.
- **Returns**
    - `CcbResult`

### CcbNeedsHealthAdjustments

<!-- ccb-lua-class:CcbNeedsHealthAdjustments -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:17028</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17028)

Data structure for ccb needs health adjustments.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>lifestyle?</code> | <code>integer</code> | Target lifestyle value. |
| <code>daily_health?</code> | <code>integer</code> | Target daily health value. |
| <code>daily_health_cap?</code> | <code>integer</code> | Target daily health cap. |
| <code>health_tally?</code> | <code>integer</code> | Target health tally. |

### CcbNeedsMoraleOptions

<!-- ccb-lua-class:CcbNeedsMoraleOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:17018</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17018)

Data structure for ccb needs morale options.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>maximum_bonus?</code> | <code>integer</code> | Maximum stacked bonus. |
| <code>duration?</code> | <code>TimeDuration</code> | Effect duration. |
| <code>decay_start?</code> | <code>TimeDuration</code> | Duration before decay starts. |
| <code>capped?</code> | <code>boolean</code> | Whether bonus stacking is capped. |

### CcbNeedsSetOptions

<!-- ccb-lua-class:CcbNeedsSetOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:17124</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17124)

Data structure for ccb needs set options.

**Fields (10):**

| Field | Type | Description |
| --- | --- | --- |
| <code>hunger?</code> | <code>integer</code> | Native signed-int hunger request. |
| <code>thirst?</code> | <code>integer</code> | Native signed-int thirst request. |
| <code>sleepiness?</code> | <code>integer</code> | Native signed-int sleepiness request. |
| <code>sleep_deprivation?</code> | <code>integer</code> | Native signed-int sleep-deprivation request. |
| <code>stamina?</code> | <code>integer</code> | Native signed-int stamina request. |
| <code>focus?</code> | <code>integer</code> | Effective focus request within -1000000..1000000; preserves the current fractional focus pool. |
| <code>radiation?</code> | <code>integer</code> | Native signed-int radiation request. |
| <code>painkiller?</code> | <code>integer</code> | Native signed-int painkiller request. |
| <code>oxygen?</code> | <code>integer</code> | Native signed-int oxygen request; clamped to zero through the Character's current maximum. |
| <code>stimulant?</code> | <code>integer</code> | Native signed-int stimulant request. |

### CcbNeedsSleepAdjustments

<!-- ccb-lua-class:CcbNeedsSleepAdjustments -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:17024</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17024)

Data structure for ccb needs sleep adjustments.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>daily?</code> | <code>TimeDuration</code> | Daily sleep delta. |
| <code>continuous?</code> | <code>TimeDuration</code> | Continuous sleep delta. |

### CcbNpcAiRulesSnapshot

<!-- ccb-lua-class:CcbNpcAiRulesSnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:17890</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17890)

Data structure for ccb npc ai rules snapshot.

**Fields (8):**

| Field | Type | Description |
| --- | --- | --- |
| <code>aim</code> | <code>string</code> | Current native aim policy name. |
| <code>engagement</code> | <code>string</code> | Current native engagement policy name. |
| <code>cbm_recharge</code> | <code>string</code> | Current native CBM recharge policy name. |
| <code>cbm_reserve</code> | <code>string</code> | Current native CBM reserve policy name. |
| <code>allies</code> | <code>string[]</code> | Effective enabled native ally rules in native catalog order. |
| <code>base_allies</code> | <code>string[]</code> | Base enabled native ally rules, before overrides. |
| <code>overrides</code> | <code>table&lt;string, boolean&gt;</code> | Values for ally rules with an enabled override. |
| <code>pickup_whitelist</code> | <code>boolean</code> | Whether the native pickup whitelist is nonempty. |

### CcbNpcClassPage

<!-- ccb-lua-class:CcbNpcClassPage -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:18204</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18204)

Data structure for ccb npc class page.

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>items</code> | <code>CcbNpcClassSnapshot[]</code> | Array list for items. |
| <code>offset</code> | <code>integer</code> | Numeric value for offset. |
| <code>limit</code> | <code>integer</code> | Numeric value for limit. |
| <code>total</code> | <code>integer</code> | Numeric value for total. |
| <code>returned</code> | <code>integer</code> | Numeric value for returned. |
| <code>has_more</code> | <code>boolean</code> | Boolean flag for has more. |

### CcbNpcClassSnapshot

<!-- ccb-lua-class:CcbNpcClassSnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:18199</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18199)

Data structure for ccb npc class snapshot.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>GameId</code> | GameId&lt;npc_class&gt; |
| <code>name</code> | <code>string</code> | String or ID for name. |
| <code>job_description</code> | <code>string</code> | String or ID for job description. |

### CcbNpcControlMenuResult

<!-- ccb-lua-class:CcbNpcControlMenuResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:18212</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18212)

Data structure for ccb npc control menu result.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>changed</code> | <code>boolean</code> | Whether avatar control transferred to another character. |
| <code>speaker_id_before</code> | <code>integer</code> | Active avatar character id before the menu opened. |
| <code>speaker_id_after</code> | <code>integer</code> | Active avatar character id after the menu closed. |
| <code>handles_invalidated</code> | <code>boolean</code> | Whether live handles were invalidated due to control transfer. |

### CcbNpcGroomingApi

<!-- ccb-lua-class:CcbNpcGroomingApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:18124</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18124)

Data structure for ccb npc grooming api.

**Functions & Methods (2):**

<!-- ccb-lua-function:CcbNpcGroomingApi.open_style -->
#### `CcbNpcGroomingApi.open_style(provider, client, area)` {#ccbnpcgroomingapi-open_style}

Perform the open style operation on `CcbNpcGroomingApi`.

- **Parameters**
    - `provider` (`GameHandle`, **required**): Exact NPC provider handle.
    - `client` (`GameHandle`, **required**): Exact active avatar handle; required, no fallback.
    - `area` (`'hair'|'beard'`, **required**): Value for area.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbNpcGroomingApi.provide -->
#### `CcbNpcGroomingApi.provide(provider, client, service)` {#ccbnpcgroomingapi-provide}

Perform the provide operation on `CcbNpcGroomingApi`.

- **Parameters**
    - `provider` (`GameHandle`, **required**): Exact NPC provider handle.
    - `client` (`GameHandle`, **required**): Exact active avatar handle; required, no fallback.
    - `service` (`'haircut'|'shave'`, **required**): Value for service.
- **Returns**
    - `CcbResult`

### CcbNpcMedicalApi

<!-- ccb-lua-class:CcbNpcMedicalApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:18106</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18106)

Data structure for ccb npc medical api.

**Functions & Methods (3):**

<!-- ccb-lua-function:CcbNpcMedicalApi.open_bionic_service -->
#### `CcbNpcMedicalApi.open_bionic_service(provider, operation, patient)` {#ccbnpcmedicalapi-open_bionic_service}

Perform the open bionic service operation on `CcbNpcMedicalApi`.

- **Parameters**
    - `provider` (`GameHandle`, **required**): Exact NPC provider handle.
    - `operation` (`'install'|'remove'`, **required**): Value for operation.
    - `patient` (`GameHandle`, **required**): Exact Character handle, including the provider; no ally restriction or implicit avatar fallback.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbNpcMedicalApi.provide_aid -->
#### `CcbNpcMedicalApi.provide_aid(provider, patient, level, include_allies)` {#ccbnpcmedicalapi-provide_aid}

Perform the provide aid operation on `CcbNpcMedicalApi`.

- **Parameters**
    - `provider` (`GameHandle`, **required**): Exact NPC provider handle.
    - `patient` (`GameHandle`, **required**): Exact active avatar handle; required, no avatar fallback.
    - `level` (`'basic'|'advanced'`, optional): Value for level.
    - `include_allies` (`boolean`, optional): Value for include allies.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbNpcMedicalApi.repair_bionic_limbs -->
#### `CcbNpcMedicalApi.repair_bionic_limbs(provider, patient)` {#ccbnpcmedicalapi-repair_bionic_limbs}

Perform the repair bionic limbs operation on `CcbNpcMedicalApi`.

- **Parameters**
    - `provider` (`GameHandle`, **required**): Exact NPC provider handle.
    - `patient` (`GameHandle`, **required**): Exact active avatar handle; required, no fallback.
- **Returns**
    - `CcbResult`

### CcbNpcMissionActionResult

<!-- ccb-lua-class:CcbNpcMissionActionResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:18033</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18033)

Data structure for ccb npc mission action result.

**Fields (8):**

| Field | Type | Description |
| --- | --- | --- |
| <code>action</code> | <code>&#x27;assign&#x27;&#124;&#x27;success&#x27;&#124;&#x27;failure&#x27;&#124;&#x27;clear&#x27;&#124;&#x27;reward&#x27;</code> | Native action performed. |
| <code>owner</code> | <code>GameHandle</code> | Exact avatar owner used for the action. |
| <code>forced</code> | <code>boolean</code> | True only for an explicit incomplete-goal success override. |
| <code>owed_delta</code> | <code>integer</code> | Change to the provider's owed balance. |
| <code>before</code> | <code>CcbNpcMissionsState</code> | Provider mission state before the action. |
| <code>after</code> | <code>CcbNpcMissionsState</code> | Provider mission state after the action. |
| <code>provider_before</code> | <code>CcbNpcProviderState</code> | Provider state before the action. |
| <code>provider_after</code> | <code>CcbNpcProviderState</code> | Provider state after the action. |

### CcbNpcMissionAssignmentResult

<!-- ccb-lua-class:CcbNpcMissionAssignmentResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:18027</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18027)

Data structure for ccb npc mission assignment result.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>mission</code> | <code>CcbNpcMissionSnapshot</code> | Newly assigned mission. |
| <code>owner</code> | <code>GameHandle</code> | Exact avatar owner used for assignment. |
| <code>before</code> | <code>CcbNpcMissionsState</code> | State before assignment. |
| <code>after</code> | <code>CcbNpcMissionsState</code> | State after assignment. |

### CcbNpcMissionOfferResult

<!-- ccb-lua-class:CcbNpcMissionOfferResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:18022</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18022)

Data structure for ccb npc mission offer result.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>mission</code> | <code>CcbNpcMissionSnapshot</code> | Newly offered mission. |
| <code>before</code> | <code>CcbNpcMissionsState</code> | State before offering the mission. |
| <code>after</code> | <code>CcbNpcMissionsState</code> | State after offering the mission. |

### CcbNpcMissionPage

<!-- ccb-lua-class:CcbNpcMissionPage -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:17976</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17976)

Data structure for ccb npc mission page.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>items</code> | <code>CcbNpcMissionSnapshot[]</code> | Dense live mission snapshots in native order. |
| <code>total</code> | <code>integer</code> | Number of live entries belonging to the provider. |
| <code>returned</code> | <code>integer</code> | Number of live entries returned in `items`. |
| <code>truncated</code> | <code>boolean</code> | True when the bounded result omitted source entries. |

### CcbNpcMissionSnapshot

<!-- ccb-lua-class:CcbNpcMissionSnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:17963</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17963)

Data structure for ccb npc mission snapshot.

**Fields (11):**

| Field | Type | Description |
| --- | --- | --- |
| <code>token</code> | <code>MissionToken</code> | Exact mission-instance token bound to this runtime and world. |
| <code>uid</code> | <code>integer</code> | Display-only native mission instance id. |
| <code>id</code> | <code>GameId</code> | GameId&lt;mission&gt; definition id. |
| <code>name</code> | <code>string</code> | Native mission name. |
| <code>status</code> | <code>CcbNpcMissionStatus</code> | Native mission lifecycle status. |
| <code>assigned</code> | <code>boolean</code> | True when the mission is assigned to an avatar. |
| <code>in_progress</code> | <code>boolean</code> | True while the mission is active. |
| <code>failed</code> | <code>boolean</code> | True after native mission failure. |
| <code>has_generic_rewards</code> | <code>boolean</code> | Whether the mission has generic NPC rewards. |
| <code>generic_reward_claimed</code> | <code>boolean</code> | Whether Platform has committed this generic reward. |
| <code>follow_up?</code> | <code>GameId</code> | GameId&lt;mission&gt; follow-up definition, when present. |

### CcbNpcMissionsApi

<!-- ccb-lua-class:CcbNpcMissionsApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:18043</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18043)

Data structure for ccb npc missions api.

**Functions & Methods (15):**

<!-- ccb-lua-function:CcbNpcMissionsApi.add_assigned -->
#### `CcbNpcMissionsApi.add_assigned(provider, owner, mission)` {#ccbnpcmissionsapi-add_assigned}

Perform the add assigned operation on `CcbNpcMissionsApi`.

- **Parameters**
    - `provider` (`GameHandle`, **required**): Exact live NPC provider handle.
    - `owner` (`GameHandle`, **required**): Exact avatar owner handle; no ambient avatar is selected.
    - `mission` (`GameId`, **required**): GameId&lt;mission&gt; definition to reserve and assign.
- **Returns**
    - `CcbResult`: result `value` is a CcbNpcMissionAssignmentResult.

<!-- ccb-lua-function:CcbNpcMissionsApi.assign_selected -->
#### `CcbNpcMissionsApi.assign_selected(provider, owner)` {#ccbnpcmissionsapi-assign_selected}

Perform the assign selected operation on `CcbNpcMissionsApi`.

- **Parameters**
    - `provider` (`GameHandle`, **required**): Exact live NPC provider handle.
    - `owner` (`GameHandle`, **required**): Exact live avatar or active remotely controlled dialogue participant.
- **Returns**
    - `CcbResult`: result `value` is a CcbNpcMissionActionResult.

<!-- ccb-lua-function:CcbNpcMissionsApi.assigned_for_owner -->
#### `CcbNpcMissionsApi.assigned_for_owner(provider, owner)` {#ccbnpcmissionsapi-assigned_for_owner}

Perform the assigned for owner operation on `CcbNpcMissionsApi`.

- **Parameters**
    - `provider` (`GameHandle`, **required**): Exact live NPC provider handle.
    - `owner` (`GameHandle`, **required**): Exact live avatar or active remotely controlled dialogue participant.
- **Returns**
    - `CcbResult`: result `value` is the owner's assigned CcbNpcMissionPage, matching native dialogue mission ownership.

<!-- ccb-lua-function:CcbNpcMissionsApi.available_count -->
#### `CcbNpcMissionsApi.available_count(provider)` {#ccbnpcmissionsapi-available_count}

Perform the available count operation on `CcbNpcMissionsApi`.

- **Parameters**
    - `provider` (`GameHandle`, **required**): Exact live NPC provider handle.
- **Returns**
    - `CcbResult`: result `value` counts live, unassigned missions offered by this NPC, matching native dialogue filtering.

<!-- ccb-lua-function:CcbNpcMissionsApi.claim_selected_reward -->
#### `CcbNpcMissionsApi.claim_selected_reward(provider, owner)` {#ccbnpcmissionsapi-claim_selected_reward}

Perform the claim selected reward operation on `CcbNpcMissionsApi`.

- **Parameters**
    - `provider` (`GameHandle`, **required**): Exact live NPC provider handle.
    - `owner` (`GameHandle`, **required**): Exact live avatar or active remotely controlled dialogue participant.
- **Returns**
    - `CcbResult`: result `value` is a CcbNpcMissionActionResult; `error.code` is `no_generic_reward`, `already_claimed`, `not_successful`, or `reward_overflow` when claim preflight rejects.

<!-- ccb-lua-function:CcbNpcMissionsApi.clear_selected -->
#### `CcbNpcMissionsApi.clear_selected(provider, owner)` {#ccbnpcmissionsapi-clear_selected}

Perform the clear selected operation on `CcbNpcMissionsApi`.

- **Parameters**
    - `provider` (`GameHandle`, **required**): Exact live NPC provider handle.
    - `owner` (`GameHandle`, **required**): Exact live avatar or active remotely controlled dialogue participant.
- **Returns**
    - `CcbResult`: result `value` is a CcbNpcMissionActionResult.

<!-- ccb-lua-function:CcbNpcMissionsApi.fail_selected -->
#### `CcbNpcMissionsApi.fail_selected(provider, owner)` {#ccbnpcmissionsapi-fail_selected}

Perform the fail selected operation on `CcbNpcMissionsApi`.

- **Parameters**
    - `provider` (`GameHandle`, **required**): Exact live NPC provider handle.
    - `owner` (`GameHandle`, **required**): Exact live avatar or active remotely controlled dialogue participant.
- **Returns**
    - `CcbResult`: result `value` is a CcbNpcMissionActionResult.

<!-- ccb-lua-function:CcbNpcMissionsApi.offer -->
#### `CcbNpcMissionsApi.offer(provider, mission)` {#ccbnpcmissionsapi-offer}

Perform the offer operation on `CcbNpcMissionsApi`.

- **Parameters**
    - `provider` (`GameHandle`, **required**): Exact live NPC provider handle.
    - `mission` (`GameId`, **required**): GameId&lt;mission&gt; definition to reserve and offer.
- **Returns**
    - `CcbResult`: result `value` is a CcbNpcMissionOfferResult.

<!-- ccb-lua-function:CcbNpcMissionsApi.open_selected_reward_trade -->
#### `CcbNpcMissionsApi.open_selected_reward_trade(provider, owner)` {#ccbnpcmissionsapi-open_selected_reward_trade}

Perform the open selected reward trade operation on `CcbNpcMissionsApi`.

- **Parameters**
    - `provider` (`GameHandle`, **required**): Exact live NPC provider handle used as native dialogue beta.
    - `owner` (`GameHandle`, **required**): Exact active avatar or active remotely controlled dialogue participant.
- **Returns**
    - `CcbResult`: result `value` is true when the native reward trade opens or is queued for the current dialogue. The reward is credited once. A standalone local call with a missing selection retains the native diagnostic path.

<!-- ccb-lua-function:CcbNpcMissionsApi.select -->
#### `CcbNpcMissionsApi.select(provider, token)` {#ccbnpcmissionsapi-select}

Perform the select operation on `CcbNpcMissionsApi`.

- **Parameters**
    - `provider` (`GameHandle`, **required**): Exact live NPC provider handle.
    - `token` (`MissionToken`, **required**): Exact mission-instance token offered or assigned by this provider.
- **Returns**
    - `CcbResult`: result `value` is a CcbNpcMissionsStateResult.

<!-- ccb-lua-function:CcbNpcMissionsApi.selected_condition -->
#### `CcbNpcMissionsApi.selected_condition(provider, owner, predicate)` {#ccbnpcmissionsapi-selected_condition}

Perform the selected condition operation on `CcbNpcMissionsApi`.

- **Parameters**
    - `provider` (`GameHandle`, **required**): Exact live NPC provider handle.
    - `owner` (`GameHandle`, **required**): Exact live avatar or active remotely controlled dialogue participant for native mission goal checks.
    - `predicate` (`CcbNpcSelectedMissionPredicate`, **required**): Native selected-mission predicate to evaluate.
- **Returns**
    - `CcbResult`: result `value` is boolean; missing or stale selections return false. Live selected pointers are evaluated even if they are not in this provider's mission collections.

<!-- ccb-lua-function:CcbNpcMissionsApi.selected_has_generic_rewards -->
#### `CcbNpcMissionsApi.selected_has_generic_rewards(provider)` {#ccbnpcmissionsapi-selected_has_generic_rewards}

Perform the selected has generic rewards operation on `CcbNpcMissionsApi`.

- **Parameters**
    - `provider` (`GameHandle`, **required**): Exact live NPC provider handle.
- **Returns**
    - `CcbResult`: result Boolean matches the native condition; an empty selection returns true, stale nonempty selection errors, and native debugmsg logging is omitted.

<!-- ccb-lua-function:CcbNpcMissionsApi.selected_has_goal -->
#### `CcbNpcMissionsApi.selected_has_goal(provider, goal)` {#ccbnpcmissionsapi-selected_has_goal}

Perform the selected has goal operation on `CcbNpcMissionsApi`.

- **Parameters**
    - `provider` (`GameHandle`, **required**): Exact live NPC provider handle.
    - `goal` (`CcbNpcMissionGoal`, **required**): Native mission goal enum name.
- **Returns**
    - `CcbResult`: result `value` is boolean; a missing or stale selection returns false.

<!-- ccb-lua-function:CcbNpcMissionsApi.state -->
#### `CcbNpcMissionsApi.state(provider)` {#ccbnpcmissionsapi-state}

Perform the state operation on `CcbNpcMissionsApi`.

- **Parameters**
    - `provider` (`GameHandle`, **required**): Exact live NPC provider handle; no ambient provider is selected.
- **Returns**
    - `CcbResult`: result `value` is a CcbNpcMissionsState.

<!-- ccb-lua-function:CcbNpcMissionsApi.succeed_selected -->
#### `CcbNpcMissionsApi.succeed_selected(provider, owner, force)` {#ccbnpcmissionsapi-succeed_selected}

Perform the succeed selected operation on `CcbNpcMissionsApi`.

- **Parameters**
    - `provider` (`GameHandle`, **required**): Exact live NPC provider handle.
    - `owner` (`GameHandle`, **required**): Exact live avatar or active remotely controlled dialogue participant.
    - `force` (`boolean`, optional): Explicit incomplete-goal success override.
- **Returns**
    - `CcbResult`: result `value` is a CcbNpcMissionActionResult.

### CcbNpcMissionsState

<!-- ccb-lua-class:CcbNpcMissionsState -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:17982</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17982)

Data structure for ccb npc missions state.

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>provider_id</code> | <code>integer</code> | Exact NPC provider id. |
| <code>available</code> | <code>CcbNpcMissionPage</code> | Missions currently offered by the provider. |
| <code>assigned</code> | <code>CcbNpcMissionPage</code> | All missions assigned through this provider. |
| <code>selected?</code> | <code>CcbNpcMissionSnapshot</code> | Provider-selected mission, when live; selection is provider-scoped and is not owner-filtered. |
| <code>selected_stale?</code> | <code>boolean</code> | True when the provider's selected mission is no longer live. |
| <code>selected_invalid?</code> | <code>boolean</code> | True when a live selected mission is not uniquely owned by this provider. |

### CcbNpcMissionsStateResult

<!-- ccb-lua-class:CcbNpcMissionsStateResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:18018</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18018)

Data structure for ccb npc missions state result.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>before</code> | <code>CcbNpcMissionsState</code> | State before selecting a mission. |
| <code>after</code> | <code>CcbNpcMissionsState</code> | State after selecting a mission. |

### CcbNpcOpinion

<!-- ccb-lua-class:CcbNpcOpinion -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:17882</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17882)

Data structure for ccb npc opinion.

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>trust</code> | <code>integer</code> | Numeric value for trust. |
| <code>fear</code> | <code>integer</code> | Numeric value for fear. |
| <code>value</code> | <code>integer</code> | Numeric value for value. |
| <code>anger</code> | <code>integer</code> | Numeric value for anger. |
| <code>owed</code> | <code>integer</code> | Numeric value for owed. |
| <code>sold</code> | <code>integer</code> | Numeric value for sold. |

### CcbNpcOrdersApi

<!-- ccb-lua-class:CcbNpcOrdersApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:18183</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18183)

Data structure for ccb npc orders api.

**Functions & Methods (4):**

<!-- ccb-lua-function:CcbNpcOrdersApi.choose_combat_style -->
#### `CcbNpcOrdersApi.choose_combat_style(handle)` {#ccbnpcordersapi-choose_combat_style}

Perform the choose combat style operation on `CcbNpcOrdersApi`.

- **Parameters**
    - `handle` (`GameHandle`, **required**): Exact NPC handle.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbNpcOrdersApi.open_character_sheet -->
#### `CcbNpcOrdersApi.open_character_sheet(handle)` {#ccbnpcordersapi-open_character_sheet}

Perform the open character sheet operation on `CcbNpcOrdersApi`.

- **Parameters**
    - `handle` (`GameHandle`, **required**): Exact NPC handle.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbNpcOrdersApi.open_pickup_rules -->
#### `CcbNpcOrdersApi.open_pickup_rules(handle)` {#ccbnpcordersapi-open_pickup_rules}

Perform the open pickup rules operation on `CcbNpcOrdersApi`.

- **Parameters**
    - `handle` (`GameHandle`, **required**): Exact NPC handle; ally membership is not required.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbNpcOrdersApi.run -->
#### `CcbNpcOrdersApi.run(handle, order)` {#ccbnpcordersapi-run}

Perform the run operation on `CcbNpcOrdersApi`.

- **Parameters**
    - `handle` (`GameHandle`, **required**): Exact NPC handle.
    - `order` (`'dismount'|'drop_carried_items'|'drop_weapon'|'wake'|'clear_temporary_rules'|'lead_to_safety'`, **required**): Value for order.
- **Returns**
    - `CcbResult`

### CcbNpcProviderState

<!-- ccb-lua-class:CcbNpcProviderState -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:17990</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17990)

Data structure for ccb npc provider state.

**Fields (17):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>integer</code> | Native provider character id. |
| <code>name</code> | <code>string</code> | Provider name. |
| <code>avatar</code> | <code>boolean</code> | Always false for an NPC provider. |
| <code>hp</code> | <code>integer</code> | Current summed main-body-part hit points. |
| <code>maximum_hp</code> | <code>integer</code> | Maximum summed main-body-part hit points. |
| <code>bionics</code> | <code>integer</code> | Number of bionics. |
| <code>mutations</code> | <code>integer</code> | Number of mutations. |
| <code>mounted</code> | <code>boolean</code> | Whether the provider is mounted. |
| <code>bleeding</code> | <code>boolean</code> | Whether the provider has the bleeding effect. |
| <code>bitten</code> | <code>boolean</code> | Whether the provider has the bite effect. |
| <code>infected</code> | <code>boolean</code> | Whether the provider has the infected effect. |
| <code>inventory_stacks</code> | <code>integer</code> | Number of inventory stacks. |
| <code>activity?</code> | <code>GameId</code> | GameId&lt;activity&gt; for the current activity, when present. |
| <code>owed</code> | <code>integer</code> | Provider debt/reward balance owed to the avatar. |
| <code>attitude</code> | <code>integer</code> | Native NPC attitude enum value. |
| <code>busy_turns</code> | <code>integer</code> | Remaining `currently_busy` duration in turns. |
| <code>current_activity</code> | <code>string</code> | Native current-activity description. |

### CcbNpcQueryOptions

<!-- ccb-lua-class:CcbNpcQueryOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:484</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L484)

Data structure for ccb npc query options.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | Numeric value for offset. |
| <code>limit?</code> | <code>integer</code> | Numeric value for limit. |
| <code>query?</code> | <code>string</code> | String or ID for query. |

### CcbNpcRefusalResult

<!-- ccb-lua-class:CcbNpcRefusalResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:18011</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18011)

Data structure for ccb npc refusal result.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>request</code> | <code>CcbNpcRefusalRequest</code> | Request recorded for this NPC. |
| <code>effect</code> | <code>GameId</code> | Native refusal effect applied. |
| <code>duration</code> | <code>TimeDuration</code> | Native duration in hours: follow/lead/training 6, equipment 1, personal_info 3. |
| <code>already_active</code> | <code>boolean</code> | Whether the refusal effect was active before the call. |
| <code>active</code> | <code>boolean</code> | Whether the refusal effect is active after the call. |

### CcbNpcSelectedMissionSnapshot

<!-- ccb-lua-class:CcbNpcSelectedMissionSnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:17931</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17931)

Data structure for ccb npc selected mission snapshot.

**Fields (7):**

| Field | Type | Description |
| --- | --- | --- |
| <code>token</code> | <code>MissionToken</code> | Configuration field for token. |
| <code>uid</code> | <code>integer</code> | Numeric value for uid. |
| <code>id</code> | <code>GameId</code> | GameId&lt;mission&gt; |
| <code>assigned</code> | <code>boolean</code> | Boolean flag for assigned. |
| <code>in_progress</code> | <code>boolean</code> | Boolean flag for in progress. |
| <code>failed</code> | <code>boolean</code> | Boolean flag for failed. |
| <code>has_generic_rewards</code> | <code>boolean</code> | Boolean flag for has generic rewards. |

### CcbNpcSnapshot

<!-- ccb-lua-class:CcbNpcSnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:17900</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17900)

Data structure for ccb npc snapshot.

**Fields (23):**

| Field | Type | Description |
| --- | --- | --- |
| <code>handle</code> | <code>GameHandle</code> | Exact live NPC handle. |
| <code>id</code> | <code>integer</code> | Native character identity; display-only. |
| <code>unique_id</code> | <code>string</code> | Stable unique NPC identity when present. |
| <code>assigned_missions_value</code> | <code>integer</code> | Native sum over every assigned mission, including finished entries until removed from the assigned list; not a paginated subtotal. |
| <code>name</code> | <code>string</code> | String or ID for name. |
| <code>display_name</code> | <code>string</code> | String or ID for display name. |
| <code>position</code> | <code>TripointCoord</code> | 3D map coordinate for position. |
| <code>class</code> | <code>GameId</code> | GameId&lt;npc_class&gt; |
| <code>template</code> | <code>GameId&#124;nil</code> | GameId&lt;npc_template&gt; when present. |
| <code>faction</code> | <code>GameId&#124;nil</code> | GameId&lt;faction&gt; when present. |
| <code>attitude</code> | <code>GameId</code> | Typed game ID for attitude. |
| <code>attitude_name</code> | <code>string</code> | String or ID for attitude name. |
| <code>has_assigned_camp</code> | <code>boolean</code> | Boolean flag for has assigned camp. |
| <code>dead</code> | <code>boolean</code> | Boolean flag for dead. |
| <code>enemy</code> | <code>boolean</code> | Native NPC enemy state (KILL or FLEE attitude). |
| <code>friendly</code> | <code>boolean</code> | Native is_friendly result against the global avatar. |
| <code>following</code> | <code>boolean</code> | Native FOLLOW or WAIT attitude. |
| <code>leader</code> | <code>boolean</code> | Native LEAD attitude. |
| <code>player_ally</code> | <code>boolean</code> | Boolean flag for player ally. |
| <code>first_topic</code> | <code>string</code> | String or ID for first topic. |
| <code>opinion</code> | <code>CcbNpcOpinion</code> | Stored opinion; no avatar lookup is performed. |
| <code>ai_rules</code> | <code>CcbNpcAiRulesSnapshot</code> | Configuration field for ai rules. |
| <code>dialogue_missions</code> | <code>CcbNpcDialogueMissions</code> | Configuration field for dialogue missions. |

### CcbNpcSpawnOptions

<!-- ccb-lua-class:CcbNpcSpawnOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:20979</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20979)

Data structure for ccb npc spawn options.

**Fields (9):**

| Field | Type | Description |
| --- | --- | --- |
| <code>min_radius?</code> | <code>integer</code> | Native placement radius, 0..60; defaults to zero. |
| <code>max_radius?</code> | <code>integer</code> | Native placement radius, 0..60; defaults to zero and cannot be below min_radius. |
| <code>outdoor_only?</code> | <code>boolean</code> | Restrict native placement to outdoor tiles. |
| <code>indoor_only?</code> | <code>boolean</code> | Restrict native placement to indoor tiles; mutually exclusive with outdoor_only. |
| <code>open_air_allowed?</code> | <code>boolean</code> | Permit native open-air placement. |
| <code>hallucination?</code> | <code>boolean</code> | Add the native HALLUCINATION trait and clear unique_id. |
| <code>unique_id?</code> | <code>string</code> | Optional unique NPC ID, at most 256 bytes and without embedded NUL. |
| <code>traits?</code> | <code>GameId[]</code> | Dense GameId&lt;mutation&gt; array, at most 128 entries. |
| <code>lifespan?</code> | <code>TimeDuration&#124;{minimum:TimeDuration,maximum:TimeDuration}</code> | A positive constant up to 10000 days, or an inclusive native integer range within 0 turns..10000 days. Range endpoints must be ordered. A range draws only after a valid placement is found, before native NPC creation; equal endpoints still draw. A zero draw uses the native default lifetime. |

### CcbNpcTrainingApi

<!-- ccb-lua-class:CcbNpcTrainingApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:18150</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18150)

Data structure for ccb npc training api.

**Functions & Methods (3):**

<!-- ccb-lua-function:CcbNpcTrainingApi.offerings -->
#### `CcbNpcTrainingApi.offerings(teacher, student)` {#ccbnpctrainingapi-offerings}

Perform the offerings operation on `CcbNpcTrainingApi`.

- **Parameters**
    - `teacher` (`GameHandle`, **required**): Exact Character/NPC teacher handle.
    - `student` (`GameHandle`, **required**): Exact Character student handle.
- **Returns**
    - `CcbResult`: result `value` is a detached CcbNpcTrainingOfferings snapshot.

<!-- ccb-lua-function:CcbNpcTrainingApi.start -->
#### `CcbNpcTrainingApi.start(teacher, students, subject)` {#ccbnpctrainingapi-start}

Perform the start operation on `CcbNpcTrainingApi`.

- **Parameters**
    - `teacher` (`GameHandle`, **required**): Exact Character/NPC teacher handle.
    - `students` (`GameHandle[]`, **required**): Exact student handles.
    - `subject` (`GameId`, **required**): GameId&lt;skill&#124;proficiency&#124;martial_art&#124;spell&gt;
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbNpcTrainingApi.start_selected -->
#### `CcbNpcTrainingApi.start_selected(provider, student, mode)` {#ccbnpctrainingapi-start_selected}

Perform the start selected operation on `CcbNpcTrainingApi`.

- **Parameters**
    - `provider` (`GameHandle`, **required**): Exact NPC provider handle.
    - `student` (`GameHandle`, **required**): Exact active avatar or active remotely controlled dialogue participant. In npc mode this participant teaches the NPC.
    - `mode` (`'player'|'seminar'|'npc'`, **required**): Uses the NPC's selected course. Seminar mode lets the initiating player choose eligible nearby followers and themselves.
- **Returns**
    - `CcbResult`: Activity flags describe current state. A remote seminar can queue participant selection and a paid course can queue payment before training starts.

### CcbNpcTrainingOfferings

<!-- ccb-lua-class:CcbNpcTrainingOfferings -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:18137</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18137)

Data structure for ccb npc training offerings.

**Fields (11):**

| Field | Type | Description |
| --- | --- | --- |
| <code>teacher</code> | <code>GameHandle</code> | Exact teacher Character. |
| <code>student</code> | <code>GameHandle</code> | Exact student Character. |
| <code>skills</code> | <code>GameId[]</code> | Complete skill offers in native order. |
| <code>proficiencies</code> | <code>GameId[]</code> | Complete proficiency offers in native order. |
| <code>styles</code> | <code>GameId[]</code> | Complete teachable martial-art style offers in native order. |
| <code>spells</code> | <code>GameId[]</code> | Complete teachable spell offers in native order. |
| <code>skill_count</code> | <code>integer</code> | Number of offered skills. |
| <code>proficiency_count</code> | <code>integer</code> | Number of offered proficiencies. |
| <code>style_count</code> | <code>integer</code> | Number of offered teachable martial-art styles. |
| <code>spell_count</code> | <code>integer</code> | Number of offered teachable spells. |
| <code>has_any</code> | <code>boolean</code> | Whether any of the four offer lists is non-empty. |

### CcbNpcsApi

<!-- ccb-lua-class:CcbNpcsApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:18218</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18218)

Data structure for ccb npcs api.

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>orders</code> | <code>CcbNpcOrdersApi</code> | Configuration field for orders. |
| <code>medical</code> | <code>CcbNpcMedicalApi</code> | Configuration field for medical. |
| <code>grooming</code> | <code>CcbNpcGroomingApi</code> | Configuration field for grooming. |
| <code>training</code> | <code>CcbNpcTrainingApi</code> | Configuration field for training. |
| <code>missions</code> | <code>CcbNpcMissionsApi</code> | Configuration field for missions. |
| <code>dialogue</code> | <code>CcbNpcDialogueActionsApi</code> | Configuration field for dialogue. |

**Functions & Methods (55):**

<!-- ccb-lua-function:CcbNpcsApi.add_debt -->
#### `CcbNpcsApi.add_debt(handle, amount)` {#ccbnpcsapi-add_debt}

Perform the add debt operation on `CcbNpcsApi`.

- **Parameters**
    - `handle` (`GameHandle`, **required**): Exact NPC handle.
    - `amount` (`integer`, **required**): Value for amount.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbNpcsApi.add_faction_rep -->
#### `CcbNpcsApi.add_faction_rep(handle, amount)` {#ccbnpcsapi-add_faction_rep}

Perform the add faction rep operation on `CcbNpcsApi`.

- **Parameters**
    - `handle` (`GameHandle`, **required**): Exact NPC handle.
    - `amount` (`integer`, **required**): Value for amount.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbNpcsApi.ai_rule_catalog -->
#### `CcbNpcsApi.ai_rule_catalog()` {#ccbnpcsapi-ai_rule_catalog}

Perform the ai rule catalog operation on `CcbNpcsApi`.

- **Parameters**
    - None
- **Returns**
    - `table`

<!-- ccb-lua-function:CcbNpcsApi.ai_rules -->
#### `CcbNpcsApi.ai_rules(handle)` {#ccbnpcsapi-ai_rules}

Perform the ai rules operation on `CcbNpcsApi`.

- **Parameters**
    - `handle` (`GameHandle`, **required**): Exact NPC handle.
- **Returns**
    - `CcbResult`: result `value` is a CcbNpcAiRulesSnapshot.

<!-- ccb-lua-function:CcbNpcsApi.become_hostile -->
#### `CcbNpcsApi.become_hostile(handle)` {#ccbnpcsapi-become_hostile}

Perform the become hostile operation on `CcbNpcsApi`.

- **Parameters**
    - `handle` (`GameHandle`, **required**): Exact NPC handle.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbNpcsApi.class -->
#### `CcbNpcsApi.class(id)` {#ccbnpcsapi-class}

Perform the class operation on `CcbNpcsApi`.

- **Parameters**
    - `id` (`GameId`, **required**): GameId&lt;npc_class&gt;
- **Returns**
    - `CcbNpcClassSnapshot`: snapshot Bare detached NPC-class definition snapshot.

<!-- ccb-lua-function:CcbNpcsApi.classes -->
#### `CcbNpcsApi.classes(options)` {#ccbnpcsapi-classes}

Perform the classes operation on `CcbNpcsApi`.

- **Parameters**
    - `options` (`CcbNpcQueryOptions`, optional): Value for options.
- **Returns**
    - `CcbNpcClassPage`: page Bare bounded NPC-class page.

<!-- ccb-lua-function:CcbNpcsApi.clear_stolen_item_claim -->
#### `CcbNpcsApi.clear_stolen_item_claim(handle)` {#ccbnpcsapi-clear_stolen_item_claim}

Perform the clear stolen item claim operation on `CcbNpcsApi`.

- **Parameters**
    - `handle` (`GameHandle`, **required**): Exact NPC handle.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbNpcsApi.companion_state -->
#### `CcbNpcsApi.companion_state(handle)` {#ccbnpcsapi-companion_state}

Perform the companion state operation on `CcbNpcsApi`.

- **Parameters**
    - `handle` (`GameHandle`, **required**): Exact NPC handle.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbNpcsApi.copy_ai_rules -->
#### `CcbNpcsApi.copy_ai_rules(target, source)` {#ccbnpcsapi-copy_ai_rules}

Copies AI rules only; does not re-equip or advance the NPC. Self-copy is a no-op.

- **Parameters**
    - `target` (`GameHandle`, **required**): Exact target NPC handle.
    - `source` (`GameHandle`, **required**): Exact source NPC handle.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbNpcsApi.count_allies -->
#### `CcbNpcsApi.count_allies(global)` {#ccbnpcsapi-count_allies}

Perform the count allies operation on `CcbNpcsApi`.

- **Parameters**
    - `global` (`boolean`, optional): Value for global.
- **Returns**
    - `integer`

<!-- ccb-lua-function:CcbNpcsApi.destinations -->
#### `CcbNpcsApi.destinations(handle)` {#ccbnpcsapi-destinations}

Perform the destinations operation on `CcbNpcsApi`.

- **Parameters**
    - `handle` (`GameHandle`, **required**): Exact NPC handle.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbNpcsApi.drop_stolen_items -->
#### `CcbNpcsApi.drop_stolen_items(handle)` {#ccbnpcsapi-drop_stolen_items}

Perform the drop stolen items operation on `CcbNpcsApi`.

- **Parameters**
    - `handle` (`GameHandle`, **required**): Exact dialogue beta NPC whose faction owns the stolen items.
- **Returns**
    - `CcbResult`: result Value.dropped reports whether any matching items were returned; matching items are recursively removed from the active avatar's inventory and placed at their current tile by the native operation.

<!-- ccb-lua-function:CcbNpcsApi.drop_weapon -->
#### `CcbNpcsApi.drop_weapon(handle)` {#ccbnpcsapi-drop_weapon}

Run the native talk-effect drop on this NPC; hallucinations are ignored and even an unarmed call passes its null weapon to the map-drop path.

- **Parameters**
    - `handle` (`GameHandle`, **required**): Exact NPC handle.
- **Returns**
    - `CcbResult`: result `value.dropped` is true only when a physical wielded item was dropped.

<!-- ccb-lua-function:CcbNpcsApi.find_unique -->
#### `CcbNpcsApi.find_unique(unique_id)` {#ccbnpcsapi-find_unique}

Perform the find unique operation on `CcbNpcsApi`.

- **Parameters**
    - `unique_id` (`string`, **required**): Explicit stable unique NPC id; no nearby/first lookup.
- **Returns**
    - `CcbResult`: result `value` is a detached CcbNpcSnapshot.

<!-- ccb-lua-function:CcbNpcsApi.follow -->
#### `CcbNpcsApi.follow(follower, leader)` {#ccbnpcsapi-follow}

Recruit an NPC through the native follower operation, including roster, faction, goals and cash transfer.

- **Parameters**
    - `follower` (`GameHandle`, **required**): Exact live NPC.
    - `leader` (`GameHandle`, **required**): Exact live Character leading the NPC.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbNpcsApi.follow_temporarily -->
#### `CcbNpcsApi.follow_temporarily(handle)` {#ccbnpcsapi-follow_temporarily}

Clear prior mission, destination and guard goals without joining the player faction.

- **Parameters**
    - `handle` (`GameHandle`, **required**): Exact NPC handle.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbNpcsApi.get -->
#### `CcbNpcsApi.get(handle)` {#ccbnpcsapi-get}

Perform the get operation on `CcbNpcsApi`.

- **Parameters**
    - `handle` (`GameHandle`, **required**): Exact live NPC handle.
- **Returns**
    - `CcbResult`: result `value` is a detached CcbNpcSnapshot.

<!-- ccb-lua-function:CcbNpcsApi.has_follower_nearby -->
#### `CcbNpcsApi.has_follower_nearby(origin, class, radius)` {#ccbnpcsapi-has_follower_nearby}

Perform the has follower nearby operation on `CcbNpcsApi`.

- **Parameters**
    - `origin` (`GameHandle`, **required**): Exact observer/Character/Creature handle.
    - `class` (`GameId`, **required**): GameId&lt;npc_class&gt;
    - `radius` (`integer`, optional): Value for radius.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbNpcsApi.has_role_nearby -->
#### `CcbNpcsApi.has_role_nearby(origin, role, radius)` {#ccbnpcsapi-has_role_nearby}

Perform the has role nearby operation on `CcbNpcsApi`.

- **Parameters**
    - `origin` (`GameHandle`, **required**): Exact observer/Character/Creature handle.
    - `role` (`string`, **required**): Role ID of at most 256 bytes; embedded NUL is rejected.
    - `radius` (`integer`, optional): Same-z rl_dist radius; defaults to 48 and must be within 0..1000.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbNpcsApi.join_player -->
#### `CcbNpcsApi.join_player(handle, avatar)` {#ccbnpcsapi-join_player}

Join the player faction, transfer cash and clear previous mission, destination and guard goals.

- **Parameters**
    - `handle` (`GameHandle`, **required**): Exact NPC handle.
    - `avatar` (`GameHandle`, **required**): Exact avatar owner handle; required, no global-player fallback.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbNpcsApi.lead_to -->
#### `CcbNpcsApi.lead_to(handle, goal)` {#ccbnpcsapi-lead_to}

Perform the lead to operation on `CcbNpcsApi`.

- **Parameters**
    - `handle` (`GameHandle`, **required**): Exact NPC handle.
    - `goal` (`TripointCoord`, **required**): Value for goal.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbNpcsApi.leave_player -->
#### `CcbNpcsApi.leave_player(handle, avatar)` {#ccbnpcsapi-leave_player}

Perform the leave player operation on `CcbNpcsApi`.

- **Parameters**
    - `handle` (`GameHandle`, **required**): Exact NPC handle.
    - `avatar` (`GameHandle`, **required**): Exact avatar owner handle; required, no global-player fallback.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbNpcsApi.list -->
#### `CcbNpcsApi.list(options)` {#ccbnpcsapi-list}

Perform the list operation on `CcbNpcsApi`.

- **Parameters**
    - `options` (`CcbNpcQueryOptions`, optional): Value for options.
- **Returns**
    - `CcbResult`: result `value` is a bounded list of exact NPC snapshots.

<!-- ccb-lua-function:CcbNpcsApi.loaded -->
#### `CcbNpcsApi.loaded()` {#ccbnpcsapi-loaded}

Complete loaded NPC snapshot in native scene iteration order, without ID sorting, visibility or allegiance filters. Capture once before moving NPCs; later position changes do not change the copied selection.

- **Parameters**
    - None
- **Returns**
    - `CcbResult`: result `value` is a dense CcbNpcSnapshot[] with exact generation-bound handles.

<!-- ccb-lua-function:CcbNpcsApi.make_neutral -->
#### `CcbNpcsApi.make_neutral(handle)` {#ccbnpcsapi-make_neutral}

Perform the make neutral operation on `CcbNpcsApi`.

- **Parameters**
    - `handle` (`GameHandle`, **required**): Exact NPC handle.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbNpcsApi.make_thankful -->
#### `CcbNpcsApi.make_thankful(handle)` {#ccbnpcsapi-make_thankful}

Perform the make thankful operation on `CcbNpcsApi`.

- **Parameters**
    - `handle` (`GameHandle`, **required**): Exact NPC handle.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbNpcsApi.modify_opinion -->
#### `CcbNpcsApi.modify_opinion(handle, deltas)` {#ccbnpcsapi-modify_opinion}

Perform the modify opinion operation on `CcbNpcsApi`.

- **Parameters**
    - `handle` (`GameHandle`, **required**): Exact NPC handle.
    - `deltas` (`CcbNpcOpinion`, **required**): Value for deltas.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbNpcsApi.offer_item -->
#### `CcbNpcsApi.offer_item(recipient, giver, item, use_item)` {#ccbnpcsapi-offer_item}

Perform the offer item operation on `CcbNpcsApi`.

- **Parameters**
    - `recipient` (`GameHandle`, **required**): Exact NPC recipient handle.
    - `giver` (`GameHandle`, **required**): Exact Character giver handle; no avatar fallback.
    - `item` (`GameHandle`, **required**): Exact item owned by giver.
    - `use_item` (`boolean`, optional): Value for use item.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbNpcsApi.open_companion_missions -->
#### `CcbNpcsApi.open_companion_missions(handle, role)` {#ccbnpcsapi-open_companion_missions}

Perform the open companion missions operation on `CcbNpcsApi`.

- **Parameters**
    - `handle` (`GameHandle`, **required**): Exact NPC handle.
    - `role` (`string`, optional): Value for role.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbNpcsApi.open_control_menu -->
#### `CcbNpcsApi.open_control_menu(avatar)` {#ccbnpcsapi-open_control_menu}

Perform the open control menu operation on `CcbNpcsApi`.

- **Parameters**
    - `avatar` (`GameHandle`, optional): Optional exact avatar handle; when omitted, falls back to the primary active avatar.
- **Returns**
    - `CcbResult`: result `value` is a CcbNpcControlMenuResult.

<!-- ccb-lua-function:CcbNpcsApi.open_dialogue -->
#### `CcbNpcsApi.open_dialogue(target, speaker, topic)` {#ccbnpcsapi-open_dialogue}

Perform the open dialogue operation on `CcbNpcsApi`.

- **Parameters**
    - `target` (`GameHandle|CcbDialogueParticipant`, **required**): Exact NPC, talkative monster, or computer interlocutor (`GameHandle` or computer dialogue participant table).
    - `speaker` (`GameHandle`, **required**): Exact avatar speaker; no global-avatar fallback.
    - `topic` (`string`, optional): Optional registered topic id; when omitted, opens the target's default chat topics.
- **Returns**
    - `CcbResult`: result `value` is a detached CcbNpcDialogueResult after synchronous UI teardown; it never carries a persistent or live dialogue session token.

<!-- ccb-lua-function:CcbNpcsApi.open_rules -->
#### `CcbNpcsApi.open_rules(handle)` {#ccbnpcsapi-open_rules}

Perform the open rules operation on `CcbNpcsApi`.

- **Parameters**
    - `handle` (`GameHandle`, **required**): Exact NPC handle; ally membership is not required.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbNpcsApi.plan_travel -->
#### `CcbNpcsApi.plan_travel(handle, goal)` {#ccbnpcsapi-plan_travel}

Perform the plan travel operation on `CcbNpcsApi`.

- **Parameters**
    - `handle` (`GameHandle`, **required**): Exact NPC handle.
    - `goal` (`TripointCoord`, **required**): Value for goal.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbNpcsApi.record_refusal -->
#### `CcbNpcsApi.record_refusal(handle, request)` {#ccbnpcsapi-record_refusal}

Perform the record refusal operation on `CcbNpcsApi`.

- **Parameters**
    - `handle` (`GameHandle`, **required**): Exact NPC handle.
    - `request` (`CcbNpcRefusalRequest`, **required**): Exact legacy refusal category; applies the same native effect and duration as its talk effect.
- **Returns**
    - `CcbResult`: result `value` is a CcbNpcRefusalResult; unsupported request strings are rejected.

<!-- ccb-lua-function:CcbNpcsApi.rename -->
#### `CcbNpcsApi.rename(handle, name)` {#ccbnpcsapi-rename}

Perform the rename operation on `CcbNpcsApi`.

- **Parameters**
    - `handle` (`GameHandle`, **required**): Exact NPC handle.
    - `name` (`string`, **required**): Value for name.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbNpcsApi.request_talk -->
#### `CcbNpcsApi.request_talk(handle)` {#ccbnpcsapi-request_talk}

Perform the request talk operation on `CcbNpcsApi`.

- **Parameters**
    - `handle` (`GameHandle`, **required**): Exact NPC.
- **Returns**
    - `CcbResult`: result Value.changed is false when already talking. Otherwise sets talk attitude and emits the native notification only when the NPC sees the avatar.

<!-- ccb-lua-function:CcbNpcsApi.set_ai_policy -->
#### `CcbNpcsApi.set_ai_policy(handle, family, rule)` {#ccbnpcsapi-set_ai_policy}

Perform the set ai policy operation on `CcbNpcsApi`.

- **Parameters**
    - `handle` (`GameHandle`, **required**): Exact NPC handle.
    - `family` (`'aim'|'engagement'|'cbm_recharge'|'cbm_reserve'`, **required**): Value for family.
    - `rule` (`string`, **required**): Native rule id from the selected family's ai_rule_catalog() entry.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbNpcsApi.set_ally_override -->
#### `CcbNpcsApi.set_ally_override(handle, rule, state)` {#ccbnpcsapi-set_ally_override}

Perform the set ally override operation on `CcbNpcsApi`.

- **Parameters**
    - `handle` (`GameHandle`, **required**): Exact NPC handle.
    - `rule` (`string`, **required**): Value for rule.
    - `state` (`'inherit'|'allow'|'deny'`, **required**): Value for state.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbNpcsApi.set_ally_rule -->
#### `CcbNpcsApi.set_ally_rule(handle, rule, enabled)` {#ccbnpcsapi-set_ally_rule}

Perform the set ally rule operation on `CcbNpcsApi`.

- **Parameters**
    - `handle` (`GameHandle`, **required**): Exact NPC handle.
    - `rule` (`string`, **required**): Native ally rule id from ai_rule_catalog().allies.
    - `enabled` (`boolean`, optional): When omitted, toggle according to the effective rule (including overrides); before/after report the base flag.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbNpcsApi.set_attitude -->
#### `CcbNpcsApi.set_attitude(handle, attitude)` {#ccbnpcsapi-set_attitude}

Perform the set attitude operation on `CcbNpcsApi`.

- **Parameters**
    - `handle` (`GameHandle`, **required**): Exact NPC handle.
    - `attitude` (`string`, **required**): Value for attitude.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbNpcsApi.set_class -->
#### `CcbNpcsApi.set_class(handle, class)` {#ccbnpcsapi-set_class}

Perform the set class operation on `CcbNpcsApi`.

- **Parameters**
    - `handle` (`GameHandle`, **required**): Exact NPC handle.
    - `class` (`GameId`, **required**): GameId&lt;npc_class&gt;
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbNpcsApi.set_companion_role -->
#### `CcbNpcsApi.set_companion_role(handle, role)` {#ccbnpcsapi-set_companion_role}

Perform the set companion role operation on `CcbNpcsApi`.

- **Parameters**
    - `handle` (`GameHandle`, **required**): Exact NPC handle.
    - `role` (`string`, **required**): Value for role.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbNpcsApi.set_faction -->
#### `CcbNpcsApi.set_faction(handle, faction)` {#ccbnpcsapi-set_faction}

Perform the set faction operation on `CcbNpcsApi`.

- **Parameters**
    - `handle` (`GameHandle`, **required**): Exact NPC handle.
    - `faction` (`GameId`, **required**): GameId&lt;faction&gt;
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbNpcsApi.set_first_topic -->
#### `CcbNpcsApi.set_first_topic(handle, topic)` {#ccbnpcsapi-set_first_topic}

Perform the set first topic operation on `CcbNpcsApi`.

- **Parameters**
    - `handle` (`GameHandle`, **required**): Exact NPC handle.
    - `topic` (`string`, **required**): Explicit topic id.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbNpcsApi.set_goal -->
#### `CcbNpcsApi.set_goal(handle, goal)` {#ccbnpcsapi-set_goal}

Perform the set goal operation on `CcbNpcsApi`.

- **Parameters**
    - `handle` (`GameHandle`, **required**): Exact NPC handle.
    - `goal` (`TripointCoord`, **required**): Value for goal.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbNpcsApi.set_guard_position -->
#### `CcbNpcsApi.set_guard_position(handle, position)` {#ccbnpcsapi-set_guard_position}

Perform the set guard position operation on `CcbNpcsApi`.

- **Parameters**
    - `handle` (`GameHandle`, **required**): Exact NPC handle.
    - `position` (`TripointCoord`, **required**): Value for position.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbNpcsApi.set_guarding -->
#### `CcbNpcsApi.set_guarding(handle, enabled)` {#ccbnpcsapi-set_guarding}

Perform the set guarding operation on `CcbNpcsApi`.

- **Parameters**
    - `handle` (`GameHandle`, **required**): Exact NPC handle.
    - `enabled` (`boolean`, **required**): Value for enabled.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbNpcsApi.set_radio_representative -->
#### `CcbNpcsApi.set_radio_representative(handle, avatar, enabled)` {#ccbnpcsapi-set_radio_representative}

Perform the set radio representative operation on `CcbNpcsApi`.

- **Parameters**
    - `handle` (`GameHandle`, **required**): Exact NPC handle.
    - `avatar` (`GameHandle`, **required**): Exact avatar owner handle; required, no global-player fallback.
    - `enabled` (`boolean`, **required**): Value for enabled.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbNpcsApi.start_fleeing -->
#### `CcbNpcsApi.start_fleeing(handle)` {#ccbnpcsapi-start_fleeing}

Perform the start fleeing operation on `CcbNpcsApi`.

- **Parameters**
    - `handle` (`GameHandle`, **required**): Exact NPC handle.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbNpcsApi.start_mugging -->
#### `CcbNpcsApi.start_mugging(handle)` {#ccbnpcsapi-start_mugging}

Perform the start mugging operation on `CcbNpcsApi`.

- **Parameters**
    - `handle` (`GameHandle`, **required**): Exact NPC handle.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbNpcsApi.stop_temporary_following -->
#### `CcbNpcsApi.stop_temporary_following(handle)` {#ccbnpcsapi-stop_temporary_following}

Perform the stop temporary following operation on `CcbNpcsApi`.

- **Parameters**
    - `handle` (`GameHandle`, **required**): Exact NPC handle.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbNpcsApi.take_control -->
#### `CcbNpcsApi.take_control(handle, avatar)` {#ccbnpcsapi-take_control}

Perform the take control operation on `CcbNpcsApi`.

- **Parameters**
    - `handle` (`GameHandle`, **required**): Exact allied NPC handle.
    - `avatar` (`GameHandle`, **required**): Exact avatar owner handle; required, no global-player fallback.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbNpcsApi.visible_allies -->
#### `CcbNpcsApi.visible_allies()` {#ccbnpcsapi-visible_allies}

Loaded scene NPCs allied to the player and visible to the active player view. Preserves native scene iteration order; a complete snapshot, not the persistent follower roster.

- **Parameters**
    - None
- **Returns**
    - `CcbResult`: result `value` is a dense CcbNpcSnapshot[] with exact live handles.

<!-- ccb-lua-function:CcbNpcsApi.warn_player_departure -->
#### `CcbNpcsApi.warn_player_departure(handle)` {#ccbnpcsapi-warn_player_departure}

Perform the warn player departure operation on `CcbNpcsApi`.

- **Parameters**
    - `handle` (`GameHandle`, **required**): Exact NPC handle.
- **Returns**
    - `CcbResult`

### CcbOfferedSkills

<!-- ccb-lua-class:CcbOfferedSkills -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:18934</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18934)

Data structure for ccb offered skills.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>items</code> | <code>GameId[]</code> | Detached skill ids, at most 256 entries. |
| <code>total</code> | <code>integer</code> | Number of teachable skills before truncation. |
| <code>returned</code> | <code>integer</code> | Number of returned ids. |
| <code>truncated</code> | <code>boolean</code> | Whether additional ids were omitted. |

### CcbOptionsApi

<!-- ccb-lua-class:CcbOptionsApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:16328</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16328)

Data structure for ccb options api.

**Functions & Methods (1):**

<!-- ccb-lua-function:CcbOptionsApi.get -->
#### `CcbOptionsApi.get(name)` {#ccboptionsapi-get}

Perform the get operation on `CcbOptionsApi`.

- **Parameters**
    - `name` (`string`, **required**): Native option key name.
- **Returns**
    - `string`: Serialized native option value.

### CcbOvermapApi

<!-- ccb-lua-class:CcbOvermapApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:924</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L924)

Data structure for ccb overmap api.

**Functions & Methods (20):**

<!-- ccb-lua-function:CcbOvermapApi.closest -->
#### `CcbOvermapApi.closest(origin, options)` {#ccbovermapapi-closest}

Perform the closest operation on `CcbOvermapApi`.

- **Parameters**
    - `origin` (`TripointCoord`, **required**): Explicit absolute overmap-terrain (`abs_omt`) search origin.
    - `options` (`CcbOvermapSearchOptions`, optional): Value for options.
- **Returns**
    - `CcbResult`: result `value` is the closest matching overmap tile snapshot or nil.

<!-- ccb-lua-function:CcbOvermapApi.closest_city -->
#### `CcbOvermapApi.closest_city(origin, known)` {#ccbovermapapi-closest_city}

Perform the closest city operation on `CcbOvermapApi`.

- **Parameters**
    - `origin` (`TripointCoord`, **required**): Explicit absolute overmap-terrain (`abs_omt`) search origin.
    - `known` (`boolean`, optional): Restrict to seen/known cities; defaults to false.
- **Returns**
    - `CcbResult`: result `value` is the closest city snapshot or nil.

<!-- ccb-lua-function:CcbOvermapApi.edit -->
#### `CcbOvermapApi.edit(token, expected_revision, changes)` {#ccbovermapapi-edit}

Perform the edit operation on `CcbOvermapApi`.

- **Parameters**
    - `token` (`OvermapTileToken`, **required**): Exact token for the requested overmap tile.
    - `expected_revision` (`integer`, **required**): Tile revision captured by a prior snapshot.
    - `changes` (`CcbOvermapTileChanges`, **required**): Bounded overmap-tile changes.
- **Returns**
    - `CcbResult`: result `value` is a CcbOvermapEditResult.

<!-- ccb-lua-function:CcbOvermapApi.find_target -->
#### `CcbOvermapApi.find_target(origin, selector, options)` {#ccbovermapapi-find_target}

Perform the find target operation on `CcbOvermapApi`.

- **Parameters**
    - `origin` (`TripointCoord`, **required**): Explicit absolute overmap-terrain (`abs_omt`) search origin.
    - `selector` (`CcbOvermapTargetSelector|string|GameId`, **required**): Static terrain selector; string and GameId forms default to native match type `type`.
    - `options` (`CcbOvermapTargetOptions`, optional): Value for options.
- **Returns**
    - `TripointCoord|nil`: Selected absolute OMT with `offset` applied. A miss uses the origin by default, or nil if fallback_to_origin is false. The retry may generate overmaps and needs an active runtime callback.

<!-- ccb-lua-function:CcbOvermapApi.is_camp -->
#### `CcbOvermapApi.is_camp(position, include_legacy_terrain)` {#ccbovermapapi-is_camp}

Perform the is camp operation on `CcbOvermapApi`.

- **Parameters**
    - `position` (`TripointCoord`, **required**): Explicit absolute overmap-terrain (`abs_omt`) coordinate.
    - `include_legacy_terrain` (`boolean`, optional): Also treat legacy camp terrain ids as camps.
- **Returns**
    - `boolean`

<!-- ccb-lua-function:CcbOvermapApi.is_camp_start -->
#### `CcbOvermapApi.is_camp_start(position)` {#ccbovermapapi-is_camp_start}

Perform the is camp start operation on `CcbOvermapApi`.

- **Parameters**
    - `position` (`TripointCoord`, **required**): Explicit absolute overmap-terrain (`abs_omt`) coordinate.
- **Returns**
    - `boolean`

<!-- ccb-lua-function:CcbOvermapApi.is_in_city -->
#### `CcbOvermapApi.is_in_city(position)` {#ccbovermapapi-is_in_city}

Perform the is in city operation on `CcbOvermapApi`.

- **Parameters**
    - `position` (`TripointCoord`, **required**): Explicit absolute overmap-terrain (`abs_omt`) coordinate.
- **Returns**
    - `boolean`

<!-- ccb-lua-function:CcbOvermapApi.is_safe -->
#### `CcbOvermapApi.is_safe(position)` {#ccbovermapapi-is_safe}

Perform the is safe operation on `CcbOvermapApi`.

- **Parameters**
    - `position` (`TripointCoord`, **required**): Explicit absolute overmap-terrain (`abs_omt`) coordinate.
- **Returns**
    - `boolean`: True when every monster group at this overmap tile is safe.

<!-- ccb-lua-function:CcbOvermapApi.limits -->
#### `CcbOvermapApi.limits()` {#ccbovermapapi-limits}

Perform the limits operation on `CcbOvermapApi`.

- **Parameters**
    - None
- **Returns**
    - `table`: Overmap query and mutation radius/page limits.

<!-- ccb-lua-function:CcbOvermapApi.matches -->
#### `CcbOvermapApi.matches(position, selector, match)` {#ccbovermapapi-matches}

Perform the matches operation on `CcbOvermapApi`.

- **Parameters**
    - `position` (`TripointCoord`, **required**): Explicit absolute overmap-terrain (`abs_omt`) coordinate.
    - `selector` (`CcbOvermapTargetSelector|string|GameId`, **required**): Terrain id/text selector.
    - `match` (`GameEnum`, optional): GameEnum&lt;OtMatchType&gt;.
- **Returns**
    - `boolean`

<!-- ccb-lua-function:CcbOvermapApi.matches_location -->
#### `CcbOvermapApi.matches_location(position, location_id)` {#ccbovermapapi-matches_location}

Perform the matches location operation on `CcbOvermapApi`.

- **Parameters**
    - `position` (`TripointCoord`, **required**): Explicit absolute overmap-terrain position.
    - `location_id` (`string`, **required**): Native location text (1..256 UTF-8 bytes, without control characters), `FACTION_CAMP_ANY`, or `FACTION_CAMP_START`; this query may lazily load or create/populate its overmap.
- **Returns**
    - `boolean`: Exact-tile location match used by native at-location conditions.

<!-- ccb-lua-function:CcbOvermapApi.matches_location_near -->
#### `CcbOvermapApi.matches_location_near(origin, location_id, radius)` {#ccbovermapapi-matches_location_near}

Perform the matches location near operation on `CcbOvermapApi`.

- **Parameters**
    - `origin` (`TripointCoord`, **required**): Explicit absolute overmap-terrain origin.
    - `location_id` (`string`, **required**): Native location text (1..256 UTF-8 bytes, without control characters), `FACTION_CAMP_ANY`, or `FACTION_CAMP_START`.
    - `radius` (`integer`, **required**): Nonnegative square radius from 0 through 30.
- **Returns**
    - `boolean`: Native `u_near_om_location` / `npc_near_om_location` result, preserving candidate order and origin mapgen-argument lookups.

<!-- ccb-lua-function:CcbOvermapApi.matches_terrain -->
#### `CcbOvermapApi.matches_terrain(position, terrain_id)` {#ccbovermapapi-matches_terrain}

Perform the matches terrain operation on `CcbOvermapApi`.

- **Parameters**
    - `position` (`TripointCoord`, **required**): Explicit absolute overmap-terrain position.
    - `terrain_id` (`string`, **required**): Native terrain text (1..256 UTF-8 bytes, without control characters) compared with `oter_no_dir_or_connections`; this query may lazily load or create/populate its overmap.
- **Returns**
    - `boolean`: True when the normalized native terrain id equals `terrain_id`.

<!-- ccb-lua-function:CcbOvermapApi.random -->
#### `CcbOvermapApi.random(origin, options)` {#ccbovermapapi-random}

Perform the random operation on `CcbOvermapApi`.

- **Parameters**
    - `origin` (`TripointCoord`, **required**): Explicit absolute overmap-terrain (`abs_omt`) search origin.
    - `options` (`CcbOvermapSearchOptions`, optional): Value for options.
- **Returns**
    - `CcbResult`: result `value` is a randomly chosen matching overmap tile snapshot or nil.

<!-- ccb-lua-function:CcbOvermapApi.reveal -->
#### `CcbOvermapApi.reveal(center, radius)` {#ccbovermapapi-reveal}

Perform the reveal operation on `CcbOvermapApi`.

- **Parameters**
    - `center` (`TripointCoord`, **required**): Explicit absolute overmap-terrain center.
    - `radius` (`integer`, **required**): Nonnegative square reveal radius from 0 through 30.
- **Returns**
    - `CcbResult`: result `value` is a CcbOvermapRevealResult.

<!-- ccb-lua-function:CcbOvermapApi.reveal_native -->
#### `CcbOvermapApi.reveal_native(center, radius)` {#ccbovermapapi-reveal_native}

Perform the reveal native operation on `CcbOvermapApi`.

- **Parameters**
    - `center` (`TripointCoord`, **required**): Explicit absolute overmap-terrain center.
    - `radius` (`integer`, **required**): Nonnegative native reveal radius, bounded to 0..36. Uses native CIRCLEDIST-aware geometry and may lazily create missing overmaps.
- **Returns**
    - `boolean`: True when native overmap_buffer.reveal changes at least one tile's vision level.

<!-- ccb-lua-function:CcbOvermapApi.reveal_route -->
#### `CcbOvermapApi.reveal_route(start_abs_omt, end_abs_omt, radius, road_only)` {#ccbovermapapi-reveal_route}

Perform the reveal route operation on `CcbOvermapApi`.

- **Parameters**
    - `start_abs_omt` (`TripointCoord`, **required**): Explicit absolute overmap-terrain route start; local, map-square, and raw coordinates are rejected.
    - `end_abs_omt` (`TripointCoord`, **required**): Explicit absolute overmap-terrain route destination; native routing uses its x/y and stays on the start z-level.
    - `radius` (`integer`, **required**): Per-path-node radius passed to native reveal (CIRCLEDIST-aware), bounded to 0..30.
    - `road_only` (`boolean`, **required**): When true, reject terrain outside the connection guessed at the start; when false, penalize off-connection terrain and reject rivers.
- **Returns**
    - `boolean`: True when native route search found a path, even if its tiles were already fully revealed; false when the source has no connection or no route was found. Search may lazily load or generate overmap terrain.

<!-- ccb-lua-function:CcbOvermapApi.search -->
#### `CcbOvermapApi.search(origin, options)` {#ccbovermapapi-search}

Perform the search operation on `CcbOvermapApi`.

- **Parameters**
    - `origin` (`TripointCoord`, **required**): Explicit absolute overmap-terrain (`abs_omt`) search origin.
    - `options` (`CcbOvermapSearchOptions`, optional): Value for options.
- **Returns**
    - `table`: Detached bounded page of matching overmap tile snapshots.

<!-- ccb-lua-function:CcbOvermapApi.snapshot -->
#### `CcbOvermapApi.snapshot(token)` {#ccbovermapapi-snapshot}

Perform the snapshot operation on `CcbOvermapApi`.

- **Parameters**
    - `token` (`OvermapTileToken`, **required**): Exact token for the requested overmap tile.
- **Returns**
    - `CcbResult`: result `value` is a CcbOvermapTileSnapshot.

<!-- ccb-lua-function:CcbOvermapApi.tile_token -->
#### `CcbOvermapApi.tile_token(position)` {#ccbovermapapi-tile_token}

Perform the tile token operation on `CcbOvermapApi`.

- **Parameters**
    - `position` (`TripointCoord`, **required**): Explicit absolute overmap-terrain (`abs_omt`) coordinate; local/map-square/raw tables are rejected.
- **Returns**
    - `CcbResult`: result `value` is a generation-bound OvermapTileToken.

### CcbOvermapEditResult

<!-- ccb-lua-class:CcbOvermapEditResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:903</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L903)

Data structure for ccb overmap edit result.

**Fields (7):**

| Field | Type | Description |
| --- | --- | --- |
| <code>accepted</code> | <code>boolean</code> | True when the edit was accepted. |
| <code>changed</code> | <code>boolean</code> | Whether the edit changed native overmap state. |
| <code>position</code> | <code>TripointCoord</code> | Explicit absolute overmap-terrain (`abs_omt`) position. |
| <code>epoch</code> | <code>integer</code> | Current overmap mutation epoch after the edit. |
| <code>previous_revision</code> | <code>integer</code> | Tile revision before the edit. |
| <code>revision</code> | <code>integer</code> | Tile revision after the edit. |
| <code>snapshot</code> | <code>CcbOvermapTileSnapshot</code> | Committed detached tile snapshot. |

### CcbOvermapNoteClearChange

<!-- ccb-lua-class:CcbOvermapNoteClearChange -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:887</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L887)

Data structure for ccb overmap note clear change.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>clear</code> | <code>true</code> | Clear the note; `clear` must be exactly true and is mutually exclusive with `value`. |

### CcbOvermapNoteDangerChange

<!-- ccb-lua-class:CcbOvermapNoteDangerChange -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:892</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L892)

Data structure for ccb overmap note danger change.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>dangerous</code> | <code>boolean</code> | Whether the note is dangerous. |
| <code>radius</code> | <code>integer</code> | Note-danger radius in the native 0..100 range. |

### CcbOvermapNoteValueChange

<!-- ccb-lua-class:CcbOvermapNoteValueChange -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:884</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L884)

Data structure for ccb overmap note value change.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>value</code> | <code>string</code> | Note value; this shape is mutually exclusive with `clear`. |

### CcbOvermapRevealResult

<!-- ccb-lua-class:CcbOvermapRevealResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:1004</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L1004)

Data structure for ccb overmap reveal result.

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>scanned</code> | <code>integer</code> | Number of positions inspected inside the square radius. |
| <code>existing</code> | <code>integer</code> | Number of existing overmap tiles found. |
| <code>changed</code> | <code>integer</code> | Number of tiles whose vision level changed. |
| <code>radius</code> | <code>integer</code> | Accepted radius in the native 0..30 range. |
| <code>vision</code> | <code>GameEnum</code> | GameEnum&lt;OmVisionLevel&gt; set on existing tiles. |
| <code>existing_only</code> | <code>boolean</code> | True; missing overmap tiles are not generated. |

### CcbOvermapSearchOptions

<!-- ccb-lua-class:CcbOvermapSearchOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:912</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L912)

Data structure for ccb overmap search options.

**Fields (10):**

| Field | Type | Description |
| --- | --- | --- |
| <code>types?</code> | <code>(CcbOvermapTargetSelector&#124;string&#124;GameId)[]</code> | Terrain selectors to match. |
| <code>exclude_types?</code> | <code>(CcbOvermapTargetSelector&#124;string&#124;GameId)[]</code> | Terrain selectors to exclude. |
| <code>special?</code> | <code>string</code> | Overmap special id selector. |
| <code>minimum_radius?</code> | <code>integer</code> | Minimum OMT radius from origin. |
| <code>radius?</code> | <code>integer</code> | Maximum OMT radius from origin. |
| <code>radius_z?</code> | <code>integer</code> | Maximum vertical z-level radius. |
| <code>seen?</code> | <code>boolean</code> | Filter by overmap seen state. |
| <code>explored?</code> | <code>boolean</code> | Filter by overmap explored state. |
| <code>offset?</code> | <code>integer</code> | Non-negative page offset. |
| <code>limit?</code> | <code>integer</code> | Bounded page limit. |

### CcbOvermapTargetOptions

<!-- ccb-lua-class:CcbOvermapTargetOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:987</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L987)

Data structure for ccb overmap target options.

**Fields (9):**

| Field | Type | Description |
| --- | --- | --- |
| <code>special?</code> | <code>GameId</code> | Restrict matches to a registered GameId&lt;overmap_special&gt;; an already placed globally unique special uses the native global lookup. |
| <code>create_special?</code> | <code>boolean</code> | Attempt native special placement when a search misses; defaults to false and requires special. Each attempt requires an active writable runtime callback; successful placement is followed by a closest-match search. |
| <code>random?</code> | <code>boolean</code> | Use native random selection instead of closest selection; defaults to false. |
| <code>unseen_only?</code> | <code>boolean</code> | Exclude locations already seen on the overmap. Defaults to false. |
| <code>fallback_to_origin?</code> | <code>boolean</code> | Use the search origin on a miss. When false, a miss returns nil before applying an offset. Defaults to true. |
| <code>search_range?</code> | <code>number</code> | Raw native search range; defaults to three OMAPX. Values truncate toward zero. Zero uses the native mode-specific default. |
| <code>min_distance?</code> | <code>number</code> | Native minimum distance; defaults to zero. Values truncate toward zero. |
| <code>z?</code> | <code>number</code> | Replace the search origin z before searching; native matching still considers every legal overmap z level. Values truncate toward zero. |
| <code>offset?</code> | <code>TripointCoord</code> | Relative overmap-terrain offset applied after selection, including when no match returns the origin. |

### CcbOvermapTargetSelector

<!-- ccb-lua-class:CcbOvermapTargetSelector -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:983</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L983)

Data structure for ccb overmap target selector.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>terrain</code> | <code>string&#124;GameId</code> | Static overmap terrain text or GameId&lt;overmap_terrain&gt;; the empty string skips searching. |
| <code>match?</code> | <code>GameEnum</code> | GameEnum&lt;OtMatchType&gt;; defaults to the native mission target match type, `type`. |

### CcbOvermapTileChanges

<!-- ccb-lua-class:CcbOvermapTileChanges -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:896</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L896)

Data structure for ccb overmap tile changes.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>set_terrain?</code> | <code>GameId</code> | GameId&lt;overmap_terrain&gt; replacement. |
| <code>set_seen?</code> | <code>GameEnum</code> | GameEnum&lt;OmVisionLevel&gt; replacement. |
| <code>set_explored?</code> | <code>boolean</code> | Replacement explored state. |
| <code>set_note?</code> | <code>CcbOvermapNoteChange</code> | Exactly `{ value = string }` or `{ clear = true }`. |
| <code>set_note_danger?</code> | <code>CcbOvermapNoteDangerChange</code> | Exactly `{ dangerous = boolean, radius = integer }`. |

### CcbOvermapTileSnapshot

<!-- ccb-lua-class:CcbOvermapTileSnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:858</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L858)

Data structure for ccb overmap tile snapshot.

**Fields (24):**

| Field | Type | Description |
| --- | --- | --- |
| <code>position</code> | <code>TripointCoord</code> | Explicit absolute overmap-terrain (`abs_omt`) position. |
| <code>exists</code> | <code>boolean</code> | Whether the overmap tile currently exists in the loaded buffer. |
| <code>epoch</code> | <code>integer</code> | Current overmap mutation epoch. |
| <code>revision</code> | <code>integer</code> | Compare-and-swap revision for this overmap tile. |
| <code>terrain?</code> | <code>GameId</code> | GameId&lt;overmap_terrain&gt; at the tile; present when exists is true. |
| <code>terrain_type?</code> | <code>string</code> | Native overmap-terrain type id; present when exists is true. |
| <code>name?</code> | <code>string</code> | Full native terrain name; present when exists is true. |
| <code>visible_name?</code> | <code>string</code> | Terrain name at the tile's current vision level; present when exists is true. |
| <code>mapgen_id?</code> | <code>string</code> | Native mapgen id; present when exists is true. |
| <code>rotation?</code> | <code>integer</code> | Native terrain rotation; present when exists is true. |
| <code>linear?</code> | <code>boolean</code> | Whether the terrain is linear; present when exists is true. |
| <code>rotatable?</code> | <code>boolean</code> | Whether the terrain is rotatable; present when exists is true. |
| <code>vision?</code> | <code>GameEnum</code> | GameEnum&lt;OmVisionLevel&gt;; present when exists is true. |
| <code>seen?</code> | <code>boolean</code> | Whether the tile has been seen; present when exists is true. |
| <code>explored?</code> | <code>boolean</code> | Whether the tile has been explored; present when exists is true. |
| <code>note?</code> | <code>string</code> | Bounded note text, or nil when no note exists. |
| <code>note_truncated?</code> | <code>boolean</code> | Whether the returned note exceeded the native bound. |
| <code>note_dangerous?</code> | <code>boolean</code> | Whether the tile note is marked dangerous. |
| <code>note_danger_radius?</code> | <code>integer</code> | Native note-danger radius, or -1 when not dangerous. |
| <code>generated?</code> | <code>boolean</code> | Whether the OMT has been map-generated; present when exists is true. |
| <code>has_extra?</code> | <code>boolean</code> | Whether the tile has an overmap extra; present when exists is true. |
| <code>extra?</code> | <code>string</code> | Overmap extra id, or nil when no extra exists. |
| <code>has_camp?</code> | <code>boolean</code> | Whether a camp exists at this position; present when exists is true. |
| <code>has_vehicle?</code> | <code>boolean</code> | Whether a vehicle exists at this position; present when exists is true. |

### CcbPickupAtOptions

<!-- ccb-lua-class:CcbPickupAtOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:17344</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17344)

Data structure for ccb pickup at options.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>extra_moves_per_item?</code> | <code>integer</code> | Native pickup extra-moves integer; negative values are passed through. |
| <code>max_volume_ml?</code> | <code>number</code> | Truncated toward zero to the native integer milliliter volume; values outside the native int range are rejected, and negative values are passed through. |
| <code>max_mass_g?</code> | <code>number</code> | Converted to integer milligrams by truncation toward zero; values outside native mass range are rejected, and negative values are passed through. This is the manual API's numeric limit, not a claim that legacy EOC max_mass migrates equivalently. |

### CcbPickupAtResult

<!-- ccb-lua-class:CcbPickupAtResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:17349</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17349)

Data structure for ccb pickup at result.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>scheduled</code> | <code>boolean</code> | True when the native picker returned at least one selection and the character received one pickup activity. |
| <code>selected_count</code> | <code>integer</code> | Number of selected drop locations returned by the native picker. |
| <code>activity</code> | <code>table&lt;string, any&gt;</code> | Detached activity snapshot after selection; unchanged when scheduled is false. |

### CcbPlatformAchievementsApi

<!-- ccb-lua-class:CcbPlatformAchievementsApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:18749</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18749) · **Inherits:** [<code>CcbAchievementsApi</code>](#ccbachievementsapi)

Data structure for ccb platform achievements api.

**Functions & Methods (1):**

<!-- ccb-lua-function:CcbPlatformAchievementsApi.complete -->
#### `CcbPlatformAchievementsApi.complete(id)` {#ccbplatformachievementsapi-complete}

Complete any currently tracked pending achievement, matching native gameplay awards.

- **Parameters**
    - `id` (`GameId`, **required**): GameId&lt;achievement&gt;
- **Returns**
    - `CcbResult`: result `value` is true only when this call changed the completion state.

### CcbPlatformActivitiesApi

<!-- ccb-lua-class:CcbPlatformActivitiesApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:16497</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16497)

Data structure for ccb platform activities api.

**Functions & Methods (20):**

<!-- ccb-lua-function:CcbPlatformActivitiesApi.assign_npc_job -->
#### `CcbPlatformActivitiesApi.assign_npc_job(handle, job)` {#ccbplatformactivitiesapi-assign_npc_job}

Perform the assign npc job operation on `CcbPlatformActivitiesApi`.

- **Parameters**
    - `handle` (`GameHandle`, **required**): Value for handle.
    - `job` (`string`, **required**): Native NPC job. find_mount returns no_match when no mount is available and restores the NPC if it was performing a player activity.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbPlatformActivitiesApi.assign_timed -->
#### `CcbPlatformActivitiesApi.assign_timed(character, id, duration, options)` {#ccbplatformactivitiesapi-assign_timed}

Assign a plain time-based activity through native Character assignment rules. Native actors/handlers, EOC policies, multi-activity workflows, and speed/neither budgets require dedicated services.

- **Parameters**
    - `character` (`GameHandle`, **required**): Character handle.
    - `id` (`GameId`, **required**): GameId&lt;activity&gt;
    - `duration` (`TimeDuration`, **required**): Positive duration whose move budget fits the native integer range.
    - `options` (`CcbTimedActivityOptions`, optional): Authorizes automatic-needs handling when the activity opts into it.
- **Returns**
    - `CcbResult`: result `value` is a CcbPlatformActivityMutation.

<!-- ccb-lua-function:CcbPlatformActivitiesApi.cancel -->
#### `CcbPlatformActivitiesApi.cancel(character)` {#ccbplatformactivitiesapi-cancel}

Cancel the current activity through native cleanup, backlog, and resumption rules.

- **Parameters**
    - `character` (`GameHandle`, **required**): Character handle.
- **Returns**
    - `CcbResult`: result `value` is a CcbPlatformActivityCancellation.

<!-- ccb-lua-function:CcbPlatformActivitiesApi.clear_backlog -->
#### `CcbPlatformActivitiesApi.clear_backlog(character_handle)` {#ccbplatformactivitiesapi-clear_backlog}

Perform the clear backlog operation on `CcbPlatformActivitiesApi`.

- **Parameters**
    - `character_handle` (`GameHandle`, **required**): Value for character handle.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbPlatformActivitiesApi.dismount -->
#### `CcbPlatformActivitiesApi.dismount(npc_handle)` {#ccbplatformactivitiesapi-dismount}

Perform the dismount operation on `CcbPlatformActivitiesApi`.

- **Parameters**
    - `npc_handle` (`GameHandle`, **required**): Value for npc handle.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbPlatformActivitiesApi.drop_item -->
#### `CcbPlatformActivitiesApi.drop_item(character_handle, item_handle, quantity, placement, force_ground)` {#ccbplatformactivitiesapi-drop_item}

Perform the drop item operation on `CcbPlatformActivitiesApi`.

- **Parameters**
    - `character_handle` (`GameHandle`, **required**): Value for character handle.
    - `item_handle` (`GameHandle`, **required**): Value for item handle.
    - `quantity` (`integer`, **required**): Value for quantity.
    - `placement` (`TripointCoord`, **required**): Required explicit relative map-square placement.
    - `force_ground` (`boolean`, optional): Value for force ground.
- **Returns**
    - `CcbResult`: result `value` is a CcbItemActivityResult; the input handle is retired before scheduling.

<!-- ccb-lua-function:CcbPlatformActivitiesApi.drop_nonfavorite_items -->
#### `CcbPlatformActivitiesApi.drop_nonfavorite_items(npc_handle)` {#ccbplatformactivitiesapi-drop_nonfavorite_items}

Perform the drop nonfavorite items operation on `CcbPlatformActivitiesApi`.

- **Parameters**
    - `npc_handle` (`GameHandle`, **required**): Value for npc handle.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbPlatformActivitiesApi.offer_interruption -->
#### `CcbPlatformActivitiesApi.offer_interruption(reason)` {#ccbplatformactivitiesapi-offer_interruption}

Perform the offer interruption operation on `CcbPlatformActivitiesApi`.

- **Parameters**
    - `reason` (`string`, **required**): Value for reason.
- **Returns**
    - `any`

<!-- ccb-lua-function:CcbPlatformActivitiesApi.offer_portal_storm_interruption -->
#### `CcbPlatformActivitiesApi.offer_portal_storm_interruption(message)` {#ccbplatformactivitiesapi-offer_portal_storm_interruption}

Perform the offer portal storm interruption operation on `CcbPlatformActivitiesApi`.

- **Parameters**
    - `message` (`string`, **required**): Value for message.
- **Returns**
    - `any`

<!-- ccb-lua-function:CcbPlatformActivitiesApi.pickup_at -->
#### `CcbPlatformActivitiesApi.pickup_at(character_handle, target, options)` {#ccbplatformactivitiesapi-pickup_at}

Perform the pickup at operation on `CcbPlatformActivitiesApi`.

- **Parameters**
    - `character_handle` (`GameHandle`, **required**): Exact avatar or NPC whose activity receives the selected batch.
    - `target` (`TripointCoord`, **required**): Absolute map-square target passed to the native pickup selector.
    - `options` (`CcbPickupAtOptions`, optional): Value for options.
- **Returns**
    - `CcbResult`: result `value` is a CcbPickupAtResult. Requires a write phase and active callback; the native picker presents map and vehicle items at the target, then schedules one pickup activity with the selected quantities. Options constrain the picker only; the activity receives the same default pick_info as native f_pickup_items. An empty or cancelled selection leaves the character activity unchanged.

<!-- ccb-lua-function:CcbPlatformActivitiesApi.pickup_item -->
#### `CcbPlatformActivitiesApi.pickup_item(character_handle, item_handle, quantity, autopickup)` {#ccbplatformactivitiesapi-pickup_item}

Perform the pickup item operation on `CcbPlatformActivitiesApi`.

- **Parameters**
    - `character_handle` (`GameHandle`, **required**): Value for character handle.
    - `item_handle` (`GameHandle`, **required**): Value for item handle.
    - `quantity` (`integer`, **required**): Value for quantity.
    - `autopickup` (`boolean`, optional): Value for autopickup.
- **Returns**
    - `CcbResult`: result `value` is a CcbItemActivityResult; the input handle is retired before scheduling.

<!-- ccb-lua-function:CcbPlatformActivitiesApi.read -->
#### `CcbPlatformActivitiesApi.read(character_handle, book_handle, duration, ereader_handle, continuous, learner_handle)` {#ccbplatformactivitiesapi-read}

Perform the read operation on `CcbPlatformActivitiesApi`.

- **Parameters**
    - `character_handle` (`GameHandle`, **required**): Value for character handle.
    - `book_handle` (`GameHandle`, **required**): Value for book handle.
    - `duration` (`TimeDuration`, **required**): Value for duration.
    - `ereader_handle` (`GameHandle`, optional): Value for ereader handle.
    - `continuous` (`boolean`, optional): Value for continuous.
    - `learner_handle` (`GameHandle`, optional): Value for learner handle.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbPlatformActivitiesApi.resume -->
#### `CcbPlatformActivitiesApi.resume(character_handle)` {#ccbplatformactivitiesapi-resume}

Perform the resume operation on `CcbPlatformActivitiesApi`.

- **Parameters**
    - `character_handle` (`GameHandle`, **required**): Value for character handle.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbPlatformActivitiesApi.revert_npc_job -->
#### `CcbPlatformActivitiesApi.revert_npc_job(handle)` {#ccbplatformactivitiesapi-revert_npc_job}

Perform the revert npc job operation on `CcbPlatformActivitiesApi`.

- **Parameters**
    - `handle` (`GameHandle`, **required**): Exact NPC.
- **Returns**
    - `CcbResult`: result Always restores native mission/attitude and clears activity, backlog and destination. value.restored is true; legacy value.changed indicates a previously active job only.

<!-- ccb-lua-function:CcbPlatformActivitiesApi.snapshot -->
#### `CcbPlatformActivitiesApi.snapshot(character)` {#ccbplatformactivitiesapi-snapshot}

Read a detached snapshot of one Character's current native activity.

- **Parameters**
    - `character` (`GameHandle`, **required**): Character handle.
- **Returns**
    - `CcbResult`: result `value` is a CcbPlatformCharacterActivitySnapshot.

<!-- ccb-lua-function:CcbPlatformActivitiesApi.socialize -->
#### `CcbPlatformActivitiesApi.socialize(character_handle, partner_handle, duration)` {#ccbplatformactivitiesapi-socialize}

Perform the socialize operation on `CcbPlatformActivitiesApi`.

- **Parameters**
    - `character_handle` (`GameHandle`, **required**): Value for character handle.
    - `partner_handle` (`GameHandle`, **required**): Value for partner handle.
    - `duration` (`TimeDuration`, **required**): Value for duration.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbPlatformActivitiesApi.start_training -->
#### `CcbPlatformActivitiesApi.start_training(teacher_handle, trainee_handles, subject_id, duration)` {#ccbplatformactivitiesapi-start_training}

Perform the start training operation on `CcbPlatformActivitiesApi`.

- **Parameters**
    - `teacher_handle` (`GameHandle`, **required**): Value for teacher handle.
    - `trainee_handles` (`table`, **required**): Value for trainee handles.
    - `subject_id` (`GameId`, **required**): Value for subject id.
    - `duration` (`TimeDuration`, **required**): Value for duration.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbPlatformActivitiesApi.suspend -->
#### `CcbPlatformActivitiesApi.suspend(character_handle)` {#ccbplatformactivitiesapi-suspend}

Perform the suspend operation on `CcbPlatformActivitiesApi`.

- **Parameters**
    - `character_handle` (`GameHandle`, **required**): Value for character handle.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbPlatformActivitiesApi.target_practice -->
#### `CcbPlatformActivitiesApi.target_practice(character_handle)` {#ccbplatformactivitiesapi-target_practice}

Perform the target practice operation on `CcbPlatformActivitiesApi`.

- **Parameters**
    - `character_handle` (`GameHandle`, **required**): Value for character handle.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbPlatformActivitiesApi.wait_for_npc -->
#### `CcbPlatformActivitiesApi.wait_for_npc(character_handle, npc_handle, duration)` {#ccbplatformactivitiesapi-wait_for_npc}

Perform the wait for npc operation on `CcbPlatformActivitiesApi`.

- **Parameters**
    - `character_handle` (`GameHandle`, **required**): Value for character handle.
    - `npc_handle` (`GameHandle`, **required**): Value for npc handle.
    - `duration` (`TimeDuration`, **required**): Value for duration.
- **Returns**
    - `CcbResult`

### CcbPlatformActivityCancellation

<!-- ccb-lua-class:CcbPlatformActivityCancellation -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:18779</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18779) · **Inherits:** [<code>CcbPlatformActivityMutation</code>](#ccbplatformactivitymutation)

Data structure for ccb platform activity cancellation.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>activity</code> | <code>CcbPlatformCharacterActivitySnapshot</code> | Resulting current activity and backlog. |

### CcbPlatformActivityMutation

<!-- ccb-lua-class:CcbPlatformActivityMutation -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:18775</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18775)

Data structure for ccb platform activity mutation.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>changed</code> | <code>boolean</code> | Boolean flag for changed. |
| <code>activity</code> | <code>CcbPlatformActivitySnapshot</code> | Resulting current activity. |

### CcbPlatformActivitySnapshot

<!-- ccb-lua-class:CcbPlatformActivitySnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:18757</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18757)

Data structure for ccb platform activity snapshot.

**Fields (11):**

| Field | Type | Description |
| --- | --- | --- |
| <code>active</code> | <code>boolean</code> | Boolean flag for active. |
| <code>id?</code> | <code>GameId</code> | GameId&lt;activity&gt;; nil when no activity is active. |
| <code>verb</code> | <code>string</code> | Player-facing progressive verb, or an empty string when inactive. |
| <code>moves_total</code> | <code>integer</code> | Native total move budget. |
| <code>moves_left</code> | <code>integer</code> | Native remaining move budget. |
| <code>interruptible</code> | <code>boolean</code> | Boolean flag for interruptible. |
| <code>interruptible_with_keyboard</code> | <code>boolean</code> | Boolean flag for interruptible with keyboard. |
| <code>auto_resume</code> | <code>boolean</code> | Boolean flag for auto resume. |
| <code>rooted</code> | <code>boolean</code> | Boolean flag for rooted. |
| <code>resumable</code> | <code>boolean</code> | Boolean flag for resumable. |
| <code>progress</code> | <code>number</code> | Clamped progress from zero through one when the move budget permits it. |

### CcbPlatformBeforInstallsCbmActors

<!-- ccb-lua-class:CcbPlatformBeforInstallsCbmActors -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:12627</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L12627)

Data structure for ccb platform befor installs cbm actors.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>character</code> | <code>GameHandle</code> | Patient Character. |
| <code>installer</code> | <code>GameHandle</code> | Installer Character; may be the same as the patient. |

### CcbPlatformBeforInstallsCbmData

<!-- ccb-lua-class:CcbPlatformBeforInstallsCbmData -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:12621</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L12621)

Data structure for ccb platform befor installs cbm data.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>character</code> | <code>integer</code> | Patient character id. |
| <code>installer</code> | <code>integer</code> | Installer character id. |
| <code>bionic</code> | <code>string</code> | Bionic id being considered for installation. |
| <code>autodoc</code> | <code>boolean</code> | Whether this is an autodoc installation. |

### CcbPlatformBeforInstallsCbmEvent

<!-- ccb-lua-class:CcbPlatformBeforInstallsCbmEvent -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:12631</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L12631) · **Inherits:** [<code>CcbPlatformNativeEvent</code>](runtime-and-events.md#ccbplatformnativeevent)

Data structure for ccb platform befor installs cbm event.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>type</code> | <code>&#x27;befor_installs_cbm&#x27;</code> | Lua-only synchronous installation permission request. |
| <code>data</code> | <code>CcbPlatformBeforInstallsCbmData</code> | Configuration field for data. |
| <code>actors</code> | <code>CcbPlatformBeforInstallsCbmActors</code> | Configuration field for actors. |

### CcbPlatformBionicSummary

<!-- ccb-lua-class:CcbPlatformBionicSummary -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:19735</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19735)

Data structure for ccb platform bionic summary.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>installed_count</code> | <code>integer</code> | Number of installed bionic instances; power-storage capacity may exist without an instance. |
| <code>power</code> | <code>UnitValue</code> | Current bionic energy. |
| <code>maximum_power</code> | <code>UnitValue</code> | Maximum bionic energy. |
| <code>has_capacity</code> | <code>boolean</code> | Whether maximum bionic energy is greater than zero. |

### CcbPlatformBionicsApi

<!-- ccb-lua-class:CcbPlatformBionicsApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:19679</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19679) · **Inherits:** [<code>CcbBionicsApi</code>](#ccbbionicsapi)

Data structure for ccb platform bionics api.

**Functions & Methods (14):**

<!-- ccb-lua-function:CcbPlatformBionicsApi.activate -->
#### `CcbPlatformBionicsApi.activate(character, uid)` {#ccbplatformbionicsapi-activate}

Perform the activate operation on `CcbPlatformBionicsApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Character handle.
    - `uid` (`integer`, **required**): Installed bionic instance UID.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbPlatformBionicsApi.configure -->
#### `CcbPlatformBionicsApi.configure(character, uid, options)` {#ccbplatformbionicsapi-configure}

Perform the configure operation on `CcbPlatformBionicsApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Character handle.
    - `uid` (`integer`, **required**): Installed bionic instance UID.
    - `options` (`CcbBionicConfigureOptions`, **required**): Value for options.
- **Returns**
    - `CcbResult`: result `value` contains before and after bionic instance snapshots.

<!-- ccb-lua-function:CcbPlatformBionicsApi.deactivate -->
#### `CcbPlatformBionicsApi.deactivate(character, uid)` {#ccbplatformbionicsapi-deactivate}

Perform the deactivate operation on `CcbPlatformBionicsApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Character handle.
    - `uid` (`integer`, **required**): Installed bionic instance UID.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbPlatformBionicsApi.definitions -->
#### `CcbPlatformBionicsApi.definitions(options)` {#ccbplatformbionicsapi-definitions}

Perform the definitions operation on `CcbPlatformBionicsApi`.

- **Parameters**
    - `options` (`CcbBionicDefinitionQueryOptions`, optional): Value for options.
- **Returns**
    - `table`: Detached bounded page of registered bionic definitions.

<!-- ccb-lua-function:CcbPlatformBionicsApi.get -->
#### `CcbPlatformBionicsApi.get(character, uid)` {#ccbplatformbionicsapi-get}

Perform the get operation on `CcbPlatformBionicsApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Character handle.
    - `uid` (`integer`, **required**): Installed bionic instance UID.
- **Returns**
    - `CcbResult`: result `value` is a detached bionic instance snapshot.

<!-- ccb-lua-function:CcbPlatformBionicsApi.grant -->
#### `CcbPlatformBionicsApi.grant(character, id)` {#ccbplatformbionicsapi-grant}

Grant a bionic through native gameplay rules without an inspection-list limit.

- **Parameters**
    - `character` (`GameHandle`, **required**): Character handle.
    - `id` (`GameId`, **required**): GameId&lt;bionic&gt;
- **Returns**
    - `CcbResult`: result `value.changed` reports whether the character gained instances.

<!-- ccb-lua-function:CcbPlatformBionicsApi.install -->
#### `CcbPlatformBionicsApi.install(character, id)` {#ccbplatformbionicsapi-install}

Perform the install operation on `CcbPlatformBionicsApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Character handle.
    - `id` (`GameId`, **required**): GameId&lt;bionic&gt;.
- **Returns**
    - `CcbResult`: result `value` contains the installed bionic snapshot and uid.

<!-- ccb-lua-function:CcbPlatformBionicsApi.list -->
#### `CcbPlatformBionicsApi.list(character, limit)` {#ccbplatformbionicsapi-list}

Perform the list operation on `CcbPlatformBionicsApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Character handle.
    - `limit` (`integer`, optional): Maximum number of installed bionic snapshots returned.
- **Returns**
    - `CcbResult`: result `value` is a bounded page of installed bionic instance snapshots.

<!-- ccb-lua-function:CcbPlatformBionicsApi.quote_limb_repairs -->
#### `CcbPlatformBionicsApi.quote_limb_repairs(character)` {#ccbplatformbionicsapi-quote_limb_repairs}

Perform the quote limb repairs operation on `CcbPlatformBionicsApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Character handle.
- **Returns**
    - `CcbResult`: result `value` is a quote of bionic limb repair costs and targets.

<!-- ccb-lua-function:CcbPlatformBionicsApi.remove -->
#### `CcbPlatformBionicsApi.remove(character, uid)` {#ccbplatformbionicsapi-remove}

Perform the remove operation on `CcbPlatformBionicsApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Character handle.
    - `uid` (`integer`, **required**): Installed bionic instance UID.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbPlatformBionicsApi.remove_type -->
#### `CcbPlatformBionicsApi.remove_type(character, id)` {#ccbplatformbionicsapi-remove_type}

Remove the first matching bionic instance through native gameplay rules.

- **Parameters**
    - `character` (`GameHandle`, **required**): Character handle.
    - `id` (`GameId`, **required**): GameId&lt;bionic&gt;
- **Returns**
    - `CcbResult`: result `value.changed` reports whether an instance was removed.

<!-- ccb-lua-function:CcbPlatformBionicsApi.repair_limbs -->
#### `CcbPlatformBionicsApi.repair_limbs(character)` {#ccbplatformbionicsapi-repair_limbs}

Perform the repair limbs operation on `CcbPlatformBionicsApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Character handle.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbPlatformBionicsApi.set_power -->
#### `CcbPlatformBionicsApi.set_power(character, power)` {#ccbplatformbionicsapi-set_power}

Perform the set power operation on `CcbPlatformBionicsApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Character handle.
    - `power` (`UnitValue`, **required**): Target stored bionic energy (`energy` UnitValue).
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbPlatformBionicsApi.summary -->
#### `CcbPlatformBionicsApi.summary(character)` {#ccbplatformbionicsapi-summary}

Read composable installed-count and power-capacity facts without a paginated instance scan.

- **Parameters**
    - `character` (`GameHandle`, **required**): Character handle.
- **Returns**
    - `CcbResult`: result `value` is a CcbPlatformBionicSummary.

### CcbPlatformCharacterActivitySnapshot

<!-- ccb-lua-class:CcbPlatformCharacterActivitySnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:18770</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18770) · **Inherits:** [<code>CcbPlatformActivitySnapshot</code>](#ccbplatformactivitysnapshot)

Data structure for ccb platform character activity snapshot.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>backlog_size</code> | <code>integer</code> | Total number of suspended native activities. |
| <code>backlog</code> | <code>CcbPlatformActivitySnapshot[]</code> | Detached snapshots of the first 128 suspended activities, in native order. |
| <code>backlog_truncated</code> | <code>boolean</code> | True when backlog_size exceeds the returned backlog length. |

### CcbPlatformCharacterGenderChangedActors

<!-- ccb-lua-class:CcbPlatformCharacterGenderChangedActors -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:12641</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L12641)

Data structure for ccb platform character gender changed actors.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>character</code> | <code>GameHandle</code> | Character whose gender changed. |

### CcbPlatformCharacterGenderChangedData

<!-- ccb-lua-class:CcbPlatformCharacterGenderChangedData -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:12636</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L12636)

Data structure for ccb platform character gender changed data.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>character</code> | <code>integer</code> | Character id. |
| <code>old_male</code> | <code>boolean</code> | Gender before the change. |
| <code>new_male</code> | <code>boolean</code> | Gender after the change. |

### CcbPlatformCharacterGenderChangedEvent

<!-- ccb-lua-class:CcbPlatformCharacterGenderChangedEvent -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:12644</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L12644) · **Inherits:** [<code>CcbPlatformNativeEvent</code>](runtime-and-events.md#ccbplatformnativeevent)

Data structure for ccb platform character gender changed event.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>type</code> | <code>&#x27;character_gender_changed&#x27;</code> | Configuration field for type. |
| <code>data</code> | <code>CcbPlatformCharacterGenderChangedData</code> | Configuration field for data. |
| <code>actors</code> | <code>CcbPlatformCharacterGenderChangedActors</code> | Configuration field for actors. |

### CcbPlatformEnvironmentQueries

<!-- ccb-lua-class:CcbPlatformEnvironmentQueries -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:7612</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7612)

Data structure for ccb platform environment queries.

**Functions & Methods (19):**

<!-- ccb-lua-function:CcbPlatformEnvironmentQueries.add_field_area -->
#### `CcbPlatformEnvironmentQueries.add_field_area(position, field_id, options)` {#ccbplatformenvironmentqueries-add_field_area}

Placement uses only the active map's existing submaps and does not load maps or z-levels. Radius is capped at 32767 for bounded integer distance; larger legacy radii remain TODO.

- **Parameters**
    - `position` (`TripointCoord`, **required**): Absolute map-square center; native field placement considers exactly this z-level.
    - `field_id` (`string`, **required**): Field type id; unknown ids return 0 without placement.
    - `options` (`CcbPlatformFieldAreaOptions`, optional): Value for options.
- **Returns**
    - `integer`: accepted_squares Number of current-map squares whose native map::add_field call succeeded.

<!-- ccb-lua-function:CcbPlatformEnvironmentQueries.clear_saved_dimension -->
#### `CcbPlatformEnvironmentQueries.clear_saved_dimension(dimension)` {#ccbplatformenvironmentqueries-clear_saved_dimension}

Perform the clear saved dimension operation on `CcbPlatformEnvironmentQueries`.

- **Parameters**
    - `dimension` (`string`, **required**): Value for dimension.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbPlatformEnvironmentQueries.dimension -->
#### `CcbPlatformEnvironmentQueries.dimension()` {#ccbplatformenvironmentqueries-dimension}

Perform the dimension operation on `CcbPlatformEnvironmentQueries`.

- **Parameters**
    - None
- **Returns**
    - `string`: dimension_id Stable id of the currently active dimension.

<!-- ccb-lua-function:CcbPlatformEnvironmentQueries.field_exists -->
#### `CcbPlatformEnvironmentQueries.field_exists(position, field_id, alive_only)` {#ccbplatformenvironmentqueries-field_exists}

Perform the field exists operation on `CcbPlatformEnvironmentQueries`.

- **Parameters**
    - `position` (`TripointCoord`, **required**): Absolute map-square coordinate.
    - `field_id` (`string`, **required**): Bounded non-empty field type id.
    - `alive_only` (`boolean`, optional): Defaults to true. Pass false to also inspect entries awaiting field cleanup.
- **Returns**
    - `boolean`

<!-- ccb-lua-function:CcbPlatformEnvironmentQueries.furniture_has_flag -->
#### `CcbPlatformEnvironmentQueries.furniture_has_flag(position, flag)` {#ccbplatformenvironmentqueries-furniture_has_flag}

positions return false.

- **Parameters**
    - `position` (`TripointCoord`, **required**): Absolute map-square coordinate inside the active map.
    - `flag` (`string`, **required**): Bounded non-empty furniture flag id; unknown ids and out-of-bounds
- **Returns**
    - `boolean`

<!-- ccb-lua-function:CcbPlatformEnvironmentQueries.furniture_id -->
#### `CcbPlatformEnvironmentQueries.furniture_id(position)` {#ccbplatformenvironmentqueries-furniture_id}

(mirrors the legacy map_furniture_id handler, so out-of-bounds resolves to the null furniture id).

- **Parameters**
    - `position` (`TripointCoord`, **required**): Absolute map-square coordinate; no inbounds gate
- **Returns**
    - `string`

<!-- ccb-lua-function:CcbPlatformEnvironmentQueries.is_divable -->
#### `CcbPlatformEnvironmentQueries.is_divable(position)` {#ccbplatformenvironmentqueries-is_divable}

Check for swimmable deep water using the native map's terrain and furniture flags.

- **Parameters**
    - `position` (`TripointCoord`, **required**): Absolute map-square coordinate.
- **Returns**
    - `boolean`

<!-- ccb-lua-function:CcbPlatformEnvironmentQueries.is_indoor_tile -->
#### `CcbPlatformEnvironmentQueries.is_indoor_tile(position)` {#ccbplatformenvironmentqueries-is_indoor_tile}

returns false (mirroring the legacy map_is_outside handler).

- **Parameters**
    - `position` (`TripointCoord`, **required**): Absolute map-square coordinate; out-of-bounds
- **Returns**
    - `boolean`: True when the tile is indoors or under cover.

<!-- ccb-lua-function:CcbPlatformEnvironmentQueries.is_night -->
#### `CcbPlatformEnvironmentQueries.is_night()` {#ccbplatformenvironmentqueries-is_night}

the legacy EOC "is_day" state); ordinary Lua code may negate it directly.

- **Parameters**
    - None
- **Returns**
    - `boolean`: is_night True while the sun is at or below civil dawn (i.e. it is not

<!-- ccb-lua-function:CcbPlatformEnvironmentQueries.is_outside -->
#### `CcbPlatformEnvironmentQueries.is_outside(position)` {#ccbplatformenvironmentqueries-is_outside}

Perform the is outside operation on `CcbPlatformEnvironmentQueries`.

- **Parameters**
    - `position` (`TripointCoord`, **required**): Absolute map-square coordinate; out-of-bounds positions return true, matching map::is_outside.
- **Returns**
    - `boolean`

<!-- ccb-lua-function:CcbPlatformEnvironmentQueries.is_passable -->
#### `CcbPlatformEnvironmentQueries.is_passable(position)` {#ccbplatformenvironmentqueries-is_passable}

Perform the is passable operation on `CcbPlatformEnvironmentQueries`.

- **Parameters**
    - `position` (`TripointCoord`, **required**): Absolute map-square coordinate.
- **Returns**
    - `boolean`: Native map passability, including furniture.

<!-- ccb-lua-function:CcbPlatformEnvironmentQueries.line_of_sight -->
#### `CcbPlatformEnvironmentQueries.line_of_sight(from, to, range, with_fields)` {#ccbplatformenvironmentqueries-line_of_sight}

Perform the line of sight operation on `CcbPlatformEnvironmentQueries`.

- **Parameters**
    - `from` (`TripointCoord`, **required**): Absolute map-square coordinate; the source may be outside the active map.
    - `to` (`TripointCoord`, **required**): Absolute map-square coordinate; map::sees returns false when the target is outside the active map.
    - `range` (`number`, **required**): Finite value whose truncation toward zero fits native int. A negative native range disables the distance limit.
    - `with_fields` (`boolean`, optional): Defaults to true; false ignores fields when checking transparency.
- **Returns**
    - `boolean`: visible

<!-- ccb-lua-function:CcbPlatformEnvironmentQueries.marlossify -->
#### `CcbPlatformEnvironmentQueries.marlossify(position)` {#ccbplatformenvironmentqueries-marlossify}

Apply native Marloss fungal spread at this tile, including its game RNG draws.

- **Parameters**
    - `position` (`TripointCoord`, **required**): Absolute map-square coordinate.
- **Returns**
    - Nothing (side-effect only)

<!-- ccb-lua-function:CcbPlatformEnvironmentQueries.safe_mode_dangerous -->
#### `CcbPlatformEnvironmentQueries.safe_mode_dangerous(direction)` {#ccbplatformenvironmentqueries-safe_mode_dangerous}

direction dangerous (mirrors the legacy u_safe_mode_trigger handler).

- **Parameters**
    - `direction` (`string`, **required**): One of N/NE/E/SE/S/SW/W/NW (cardinal direction).
- **Returns**
    - `boolean`: Whether the avatar's safe-mode visibility marks that

<!-- ccb-lua-function:CcbPlatformEnvironmentQueries.set_furniture -->
#### `CcbPlatformEnvironmentQueries.set_furniture(position, furniture_id, radius, square, avoid_creatures)` {#ccbplatformenvironmentqueries-set_furniture}

Only squares on the requested z-level are considered. Without z-level support, native map setters resolve legal non-current z writes against the active map storage. The call does not load maps or generate map data.

- **Parameters**
    - `position` (`TripointCoord`, **required**): Absolute map-square center with z inside native map bounds; out-of-bounds z returns 0. set_furniture never infers a position from an EOC alpha/beta talker.
    - `furniture_id` (`string`, **required**): Registered furniture id; use f_null to clear furniture.
    - `radius` (`number`, optional): Defaults to 1. Finite value truncated toward zero; the result must be in 0..32767 map squares. The native EOC parser has no explicit upper bound, but larger circles can overflow its integer distance calculation.
    - `square` (`boolean`, optional): Defaults to false; false uses the native circle rule trig_dist < radius + 0.5, true uses a square.
    - `avoid_creatures` (`boolean`, optional): Defaults to false; true skips squares containing a creature, matching map::furn_set.
- **Returns**
    - `integer`: accepted_squares Number of current-map squares whose furn_set call succeeded, including unchanged furniture.

<!-- ccb-lua-function:CcbPlatformEnvironmentQueries.set_terrain -->
#### `CcbPlatformEnvironmentQueries.set_terrain(position, terrain_id, radius, square, avoid_creatures)` {#ccbplatformenvironmentqueries-set_terrain}

Only squares on the requested z-level are considered. Without z-level support, native map setters resolve legal non-current z writes against the active map storage. The call does not load maps or generate map data.

- **Parameters**
    - `position` (`TripointCoord`, **required**): Absolute map-square center with z inside native map bounds; out-of-bounds z returns 0. set_terrain never infers a position from an EOC alpha/beta talker.
    - `terrain_id` (`string`, **required**): Registered terrain id.
    - `radius` (`number`, optional): Defaults to 1. Finite value truncated toward zero; the result must be in 0..32767 map squares. Larger radii can overflow native integer distance calculations.
    - `square` (`boolean`, optional): Defaults to false; false uses the native circle rule trig_dist < radius + 0.5, true uses a square.
    - `avoid_creatures` (`boolean`, optional): Defaults to false; true skips squares containing a creature, matching map::ter_set.
- **Returns**
    - `integer`: changed_squares Number of current-map squares whose terrain changed.

<!-- ccb-lua-function:CcbPlatformEnvironmentQueries.set_trap_area -->
#### `CcbPlatformEnvironmentQueries.set_trap_area(position, trap_id, radius, square)` {#ccbplatformenvironmentqueries-set_trap_area}

The call uses only active-map coordinates and never loads maps or submaps. It preserves the requested z-level and native setter behavior; out-of-map XY candidates are skipped because map::trap_set silently ignores them. The string is not length-limited or NUL-filtered.

- **Parameters**
    - `position` (`TripointCoord`, **required**): Absolute map-square center; out-of-bounds z returns 0.
    - `trap_id` (`string`, **required**): Native trap-id string. tr_null clears a placed trap; unknown byte strings retain native invalid-ID diagnostics and null-id fallback.
    - `radius` (`number`, optional): Defaults to 1 and truncates toward zero like the native double-to-int conversion. The truncated value must fit a native int and center +/- radius must remain within native iterator arithmetic. Circle mode supports -46340..46340 because native trig_dist squares int coordinate differences; square mode may use larger native-safe radii.
    - `square` (`boolean`, optional): Defaults to false; false uses native trig_dist < radius + 0.5, true uses a square. Negative radii visit no squares in either mode.
- **Returns**
    - `integer`: attempted_squares Number of in-map map::trap_set calls, including same-id resets and attempts refused by built-in terrain traps.

<!-- ccb-lua-function:CcbPlatformEnvironmentQueries.terrain_has_flag -->
#### `CcbPlatformEnvironmentQueries.terrain_has_flag(position, flag)` {#ccbplatformenvironmentqueries-terrain_has_flag}

Perform the terrain has flag operation on `CcbPlatformEnvironmentQueries`.

- **Parameters**
    - `position` (`TripointCoord`, **required**): Absolute map-square coordinate.
    - `flag` (`string`, **required**): Bounded non-empty terrain flag id.
- **Returns**
    - `boolean`

<!-- ccb-lua-function:CcbPlatformEnvironmentQueries.terrain_id -->
#### `CcbPlatformEnvironmentQueries.terrain_id(position)` {#ccbplatformenvironmentqueries-terrain_id}

(mirrors the legacy map_terrain_id handler, so out-of-bounds resolves to the null terrain id).

- **Parameters**
    - `position` (`TripointCoord`, **required**): Absolute map-square coordinate; no inbounds gate
- **Returns**
    - `string`

### CcbPlatformFieldAreaOptions

<!-- ccb-lua-class:CcbPlatformFieldAreaOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:20275</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20275)

Data structure for ccb platform field area options.

**Fields (7):**

| Field | Type | Description |
| --- | --- | --- |
| <code>radius?</code> | <code>number</code> | Defaults to 1; finite input truncated toward zero to 0..32767 map squares. |
| <code>intensity?</code> | <code>number</code> | Defaults to 1; finite input truncated toward zero to a native int and clamped by the field type. |
| <code>age?</code> | <code>TimeDuration</code> | Defaults to one turn; native field lifetime passed to map::add_field. |
| <code>square?</code> | <code>boolean</code> | Defaults to false; false uses native trig_dist < radius + 0.5 circle, true uses a square. |
| <code>outdoor_only?</code> | <code>boolean</code> | Defaults to false; only tiles map::is_outside reports outdoors are visited. |
| <code>indoor_only?</code> | <code>boolean</code> | Defaults to false; only tiles map::is_outside reports indoors are visited. |
| <code>hit_player?</code> | <code>boolean</code> | Defaults to true; preserves map::add_field's player contact behavior. |

### CcbPlatformGameplayApi

<!-- ccb-lua-class:CcbPlatformGameplayApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:20317</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20317)

Data structure for ccb platform gameplay api.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>strings</code> | <code>CcbPlatformStringPredicates</code> | Configuration field for strings. |
| <code>mods</code> | <code>CcbPlatformModQueries</code> | Configuration field for mods. |
| <code>environment</code> | <code>CcbPlatformEnvironmentQueries</code> | Configuration field for environment. |
| <code>options</code> | <code>CcbPlatformGameplayOptionsApi</code> | Configuration field for options. |

### CcbPlatformGameplayOptionsApi

<!-- ccb-lua-class:CcbPlatformGameplayOptionsApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:7631</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7631)

Data structure for ccb platform gameplay options api.

**Functions & Methods (5):**

<!-- ccb-lua-function:CcbPlatformGameplayOptionsApi.get -->
#### `CcbPlatformGameplayOptionsApi.get(id)` {#ccbplatformgameplayoptionsapi-get}

Perform the get operation on `CcbPlatformGameplayOptionsApi`.

- **Parameters**
    - `id` (`string`, **required**): Existing or unknown bounded native option name.
- **Returns**
    - `CcbGameplayOptionSnapshot?`: Nil when the option is unknown.

<!-- ccb-lua-function:CcbPlatformGameplayOptionsApi.get_number -->
#### `CcbPlatformGameplayOptionsApi.get_number(id)` {#ccbplatformgameplayoptionsapi-get_number}

Perform the get number operation on `CcbPlatformGameplayOptionsApi`.

- **Parameters**
    - `id` (`string`, **required**): Raw native option name.
- **Returns**
    - `number`: Native numeric value, including integer and boolean conversions. Unknown or incompatible options use native diagnostics and defaults.

<!-- ccb-lua-function:CcbPlatformGameplayOptionsApi.get_string -->
#### `CcbPlatformGameplayOptionsApi.get_string(id)` {#ccbplatformgameplayoptionsapi-get_string}

Perform the get string operation on `CcbPlatformGameplayOptionsApi`.

- **Parameters**
    - `id` (`string`, **required**): Raw native option name passed through without validation.
- **Returns**
    - `string`: Native string slot; unknown names and non-string types retain native diagnostics.

<!-- ccb-lua-function:CcbPlatformGameplayOptionsApi.has -->
#### `CcbPlatformGameplayOptionsApi.has(id)` {#ccbplatformgameplayoptionsapi-has}

Perform the has operation on `CcbPlatformGameplayOptionsApi`.

- **Parameters**
    - `id` (`string`, **required**): Value for id.
- **Returns**
    - `boolean`

<!-- ccb-lua-function:CcbPlatformGameplayOptionsApi.value -->
#### `CcbPlatformGameplayOptionsApi.value(id)` {#ccbplatformgameplayoptionsapi-value}

Perform the value operation on `CcbPlatformGameplayOptionsApi`.

- **Parameters**
    - `id` (`string`, **required**): Value for id.
- **Returns**
    - `string?`: Native serialized value, or nil for an unknown option.

### CcbPlatformInteractionApi

<!-- ccb-lua-class:CcbPlatformInteractionApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:13464</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13464)

Data structure for ccb platform interaction api.

**Functions & Methods (4):**

<!-- ccb-lua-function:CcbPlatformInteractionApi.choose -->
#### `CcbPlatformInteractionApi.choose(entries, options)` {#ccbplatforminteractionapi-choose}

In headless engine tests, required menus select the first enabled entry and optional menus cancel.

- **Parameters**
    - `entries` (`CcbPlatformInteractionChoice[]`, **required**): Nonempty dense array, limited only by native int row indices.
    - `options` (`CcbPlatformInteractionChoiceOptions`, optional): Value for options.
- **Returns**
    - `CcbPlatformInteractionChoiceResult`

<!-- ccb-lua-function:CcbPlatformInteractionApi.confirm -->
#### `CcbPlatformInteractionApi.confirm(message)` {#ccbplatforminteractionapi-confirm}

Perform the confirm operation on `CcbPlatformInteractionApi`.

- **Parameters**
    - `message` (`string`, **required**): Value for message.
- **Returns**
    - `boolean`: confirmed

<!-- ccb-lua-function:CcbPlatformInteractionApi.input_number -->
#### `CcbPlatformInteractionApi.input_number(description, default_value)` {#ccbplatforminteractionapi-input_number}

Perform the input number operation on `CcbPlatformInteractionApi`.

- **Parameters**
    - `description` (`string`, **required**): Value for description.
    - `default_value` (`integer`, **required**): Value for default value.
- **Returns**
    - `PlatformInteractionNumberInputResult`: result

<!-- ccb-lua-function:CcbPlatformInteractionApi.input_text -->
#### `CcbPlatformInteractionApi.input_text(title, options)` {#ccbplatforminteractionapi-input_text}

Requires an active writable callback. Providers run synchronously in label/help/identifier order and are not retained. Input length uses the native popup default, without an additional Platform quota.

- **Parameters**
    - `title` (`string|fun():string`, **required**): Raw label or a provider evaluated once after popup construction. Empty, long and embedded-NUL strings pass through to native UI without an extra limit.
    - `options` (`PlatformInteractionTextInputOptions`, optional): Value for options.
- **Returns**
    - `PlatformInteractionTextInputResult`: result

### CcbPlatformInteractionChoice

<!-- ccb-lua-class:CcbPlatformInteractionChoice -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:13467</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13467)

Data structure for ccb platform interaction choice.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Unique Lua result ID; empty, long and embedded-NUL strings are allowed. |
| <code>label</code> | <code>string</code> | Native menu text; empty, long and embedded-NUL strings are preserved. |
| <code>description?</code> | <code>string</code> | Native menu description; no additional byte-length limit. |
| <code>enabled?</code> | <code>boolean</code> | Boolean flag for enabled. |
| <code>hotkey?</code> | <code>string</code> | Exactly one native char byte. Omission uses native automatic assignment; space and NUL disable the hotkey. Other bytes retain native key-mode behavior. |

### CcbPlatformInteractionChoiceOptions

<!-- ccb-lua-class:CcbPlatformInteractionChoiceOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:13474</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13474)

Data structure for ccb platform interaction choice options.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>title?</code> | <code>string</code> | Defaults to 'Select an option.'; supplied empty, long and embedded-NUL text is preserved. |
| <code>allow_cancel?</code> | <code>boolean</code> | Boolean flag for allow cancel. |
| <code>highlight_disabled?</code> | <code>boolean</code> | Boolean flag for highlight disabled. |
| <code>show_descriptions?</code> | <code>boolean</code> | Explicitly show or hide the native description pane, even when every description is empty. Defaults to whether any description is nonempty. |

### CcbPlatformInteractionChoiceResult

<!-- ccb-lua-class:CcbPlatformInteractionChoiceResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:13480</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13480)

Data structure for ccb platform interaction choice result.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>accepted</code> | <code>boolean</code> | Boolean flag for accepted. |
| <code>cancelled</code> | <code>boolean</code> | Boolean flag for cancelled. |
| <code>index?</code> | <code>integer</code> | One-based selected index. |
| <code>id?</code> | <code>string</code> | Selected entry id. |

### CcbPlatformInventoryApi

<!-- ccb-lua-class:CcbPlatformInventoryApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:18689</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18689) · **Inherits:** [<code>CcbInventoryApi</code>](#ccbinventoryapi)

Data structure for ccb platform inventory api.

**Functions & Methods (2):**

<!-- ccb-lua-function:CcbPlatformInventoryApi.is_wearing -->
#### `CcbPlatformInventoryApi.is_wearing(character, item)` {#ccbplatforminventoryapi-is_wearing}

Test whether the Character wears an item whose exact `itype_id` equals the requested item id. Only `outfit::worn` membership is matched: the wielded item, json flags, categories, charges, and contained items are never considered, and an unknown or empty item id yields false instead of an error.

- **Parameters**
    - `character` (`GameHandle`, **required**): Character handle.
    - `item` (`GameId`, **required**): GameId&lt;item&gt;
- **Returns**
    - `CcbResult`: result `value` is true only when a worn item has the exact requested type id.

<!-- ccb-lua-function:CcbPlatformInventoryApi.wielded -->
#### `CcbPlatformInventoryApi.wielded(character)` {#ccbplatforminventoryapi-wielded}

Return the Character's singular physical wielded item without scanning a page. A force-unarmed martial-art style does not hide a physically wielded item; compose that policy separately through `martial_arts.current`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Character handle.
- **Returns**
    - `CcbResult`: result `value` is a live item GameHandle or nil when no item is wielded.

### CcbPlatformLoreApi

<!-- ccb-lua-class:CcbPlatformLoreApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:7648</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7648)

Data structure for ccb platform lore api.

**Functions & Methods (3):**

<!-- ccb-lua-function:CcbPlatformLoreApi.known_snippets -->
#### `CcbPlatformLoreApi.known_snippets()` {#ccbplatformloreapi-known_snippets}

Perform the known snippets operation on `CcbPlatformLoreApi`.

- **Parameters**
    - None
- **Returns**
    - `any`

<!-- ccb-lua-function:CcbPlatformLoreApi.knows_snippet -->
#### `CcbPlatformLoreApi.knows_snippet(id)` {#ccbplatformloreapi-knows_snippet}

Perform the knows snippet operation on `CcbPlatformLoreApi`.

- **Parameters**
    - `id` (`string`, **required**): Value for id.
- **Returns**
    - `any`

<!-- ccb-lua-function:CcbPlatformLoreApi.remember_snippet -->
#### `CcbPlatformLoreApi.remember_snippet(id)` {#ccbplatformloreapi-remember_snippet}

Perform the remember snippet operation on `CcbPlatformLoreApi`.

- **Parameters**
    - `id` (`string`, **required**): Existing identified snippet ID or the native "null" sentinel.
- **Returns**
    - `boolean`: True if the avatar had not recorded the ID.

### CcbPlatformMapgenRegistrationOptions

<!-- ccb-lua-class:CcbPlatformMapgenRegistrationOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:13851</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13851)

Data structure for ccb platform mapgen registration options.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>terrain_ids?</code> | <code>string[]</code> | Concrete directional overmap-terrain ids to match. |
| <code>z_min?</code> | <code>integer</code> | Minimum generated z level. |
| <code>z_max?</code> | <code>integer</code> | Maximum generated z level. |

### CcbPlatformMartialArtsApi

<!-- ccb-lua-class:CcbPlatformMartialArtsApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:19973</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19973) · **Inherits:** [<code>CcbMartialArtsApi</code>](#ccbmartialartsapi)

Data structure for ccb platform martial arts api.

**Functions & Methods (15):**

<!-- ccb-lua-function:CcbPlatformMartialArtsApi.definition -->
#### `CcbPlatformMartialArtsApi.definition(id)` {#ccbplatformmartialartsapi-definition}

Perform the definition operation on `CcbPlatformMartialArtsApi`.

- **Parameters**
    - `id` (`GameId`, **required**): GameId&lt;martial_art&gt;.
- **Returns**
    - `table`: Detached martial-art definition snapshot.

<!-- ccb-lua-function:CcbPlatformMartialArtsApi.definitions -->
#### `CcbPlatformMartialArtsApi.definitions(options)` {#ccbplatformmartialartsapi-definitions}

Perform the definitions operation on `CcbPlatformMartialArtsApi`.

- **Parameters**
    - `options` (`CcbMartialArtQueryOptions`, optional): Value for options.
- **Returns**
    - `table`: Detached bounded page of registered martial-art definitions.

<!-- ccb-lua-function:CcbPlatformMartialArtsApi.forget -->
#### `CcbPlatformMartialArtsApi.forget(character, id)` {#ccbplatformmartialartsapi-forget}

Forget one martial-art style through the character's native style collection. Uses the native effect's typed-id matching semantics; registry presence is not checked.

- **Parameters**
    - `character` (`GameHandle`, **required**): Character handle.
    - `id` (`GameId`, **required**): GameId&lt;martial_art&gt;
- **Returns**
    - `CcbResult`: result `value.changed` reports whether known state changed; `value.known` is the resulting state.

<!-- ccb-lua-function:CcbPlatformMartialArtsApi.get -->
#### `CcbPlatformMartialArtsApi.get(character, id)` {#ccbplatformmartialartsapi-get}

Perform the get operation on `CcbPlatformMartialArtsApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Character handle.
    - `id` (`GameId`, **required**): GameId&lt;martial_art&gt;.
- **Returns**
    - `CcbResult`: result `value` is a detached martial-art state snapshot.

<!-- ccb-lua-function:CcbPlatformMartialArtsApi.learn -->
#### `CcbPlatformMartialArtsApi.learn(character, id)` {#ccbplatformmartialartsapi-learn}

Learn one martial-art style without coupling the mutation to presentation. Uses the native effect's typed-id storage semantics; registry presence is not checked.

- **Parameters**
    - `character` (`GameHandle`, **required**): Character handle.
    - `id` (`GameId`, **required**): GameId&lt;martial_art&gt;
- **Returns**
    - `CcbResult`: result `value.changed` reports whether known state changed; `value.known` is the resulting state.

<!-- ccb-lua-function:CcbPlatformMartialArtsApi.list -->
#### `CcbPlatformMartialArtsApi.list(character, options)` {#ccbplatformmartialartsapi-list}

Perform the list operation on `CcbPlatformMartialArtsApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Character handle.
    - `options` (`CcbMartialArtStateQueryOptions`, optional): Value for options.
- **Returns**
    - `CcbResult`: result `value` is a bounded page of known martial-art state snapshots.

<!-- ccb-lua-function:CcbPlatformMartialArtsApi.remove -->
#### `CcbPlatformMartialArtsApi.remove(character, id)` {#ccbplatformmartialartsapi-remove}

Perform the remove operation on `CcbPlatformMartialArtsApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Character handle.
    - `id` (`GameId`, **required**): GameId&lt;martial_art&gt;.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbPlatformMartialArtsApi.select -->
#### `CcbPlatformMartialArtsApi.select(character, id)` {#ccbplatformmartialartsapi-select}

Perform the select operation on `CcbPlatformMartialArtsApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Character handle.
    - `id` (`GameId`, **required**): GameId&lt;martial_art&gt;.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbPlatformMartialArtsApi.set_hands_free -->
#### `CcbPlatformMartialArtsApi.set_hands_free(character, keep_hands_free)` {#ccbplatformmartialartsapi-set_hands_free}

Perform the set hands free operation on `CcbPlatformMartialArtsApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Character handle.
    - `keep_hands_free` (`boolean`, **required**): Whether to keep hands free for unarmed styles.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbPlatformMartialArtsApi.technique_definition -->
#### `CcbPlatformMartialArtsApi.technique_definition(id)` {#ccbplatformmartialartsapi-technique_definition}

Read a detached native technique definition, including short and complete descriptions.

- **Parameters**
    - `id` (`GameId`, **required**): GameId&lt;martial_art_technique&gt;.
- **Returns**
    - `CcbTechniqueDefinitionSnapshot`

<!-- ccb-lua-function:CcbPlatformMartialArtsApi.technique_definitions -->
#### `CcbPlatformMartialArtsApi.technique_definitions(options)` {#ccbplatformmartialartsapi-technique_definitions}

Perform the technique definitions operation on `CcbPlatformMartialArtsApi`.

- **Parameters**
    - `options` (`CcbMartialArtQueryOptions`, optional): Value for options.
- **Returns**
    - `table`: Detached bounded page of registered martial-art technique definitions.

<!-- ccb-lua-function:CcbPlatformMartialArtsApi.technique_description -->
#### `CcbPlatformMartialArtsApi.technique_description(id)` {#ccbplatformmartialartsapi-technique_description}

Read the native authored short description, translated at each call. Unknown IDs retain the native factory diagnostic and fallback definition.

- **Parameters**
    - `id` (`string`, **required**): Raw technique ID; empty, NUL-containing and long IDs are not prevalidated.
- **Returns**
    - `string`: description Localized authored short text, without generated rule text.

<!-- ccb-lua-function:CcbPlatformMartialArtsApi.technique_name -->
#### `CcbPlatformMartialArtsApi.technique_name(id)` {#ccbplatformmartialartsapi-technique_name}

Read the native technique name, translated at each call. Unknown IDs retain the native factory diagnostic and fallback definition.

- **Parameters**
    - `id` (`string`, **required**): Raw technique ID; empty, NUL-containing and long IDs are not prevalidated.
- **Returns**
    - `string`: name Localized authored name.

<!-- ccb-lua-function:CcbPlatformMartialArtsApi.technique_state -->
#### `CcbPlatformMartialArtsApi.technique_state(character, id)` {#ccbplatformmartialartsapi-technique_state}

Read detached character-specific availability without invoking a cooldown-duration handler.

- **Parameters**
    - `character` (`GameHandle`, **required**): Value for character.
    - `id` (`GameId`, **required**): GameId&lt;martial_art_technique&gt;.
- **Returns**
    - `CcbResult`: result `value` is CcbTechniqueState.

<!-- ccb-lua-function:CcbPlatformMartialArtsApi.trigger -->
#### `CcbPlatformMartialArtsApi.trigger(character, trigger)` {#ccbplatformmartialartsapi-trigger}

Perform the trigger operation on `CcbPlatformMartialArtsApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Character handle.
    - `trigger` (`string`, **required**): Native martial-art trigger name (e.g. 'onmove', 'onpause', 'onhit').
- **Returns**
    - `CcbResult`

### CcbPlatformMessagesApi

<!-- ccb-lua-class:CcbPlatformMessagesApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:7668</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7668)

Data structure for ccb platform messages api.

**Functions & Methods (4):**

<!-- ccb-lua-function:CcbPlatformMessagesApi.add -->
#### `CcbPlatformMessagesApi.add(message, type)` {#ccbplatformmessagesapi-add}

Perform the add operation on `CcbPlatformMessagesApi`.

- **Parameters**
    - `message` (`string`, **required**): Value for message.
    - `type` (`CcbPlatformMessageType`, optional): One of the native message severity names; defaults to neutral.
- **Returns**
    - `boolean`

<!-- ccb-lua-function:CcbPlatformMessagesApi.add_from_outdoors -->
#### `CcbPlatformMessagesApi.add_from_outdoors(message, type)` {#ccbplatformmessagesapi-add_from_outdoors}

Perform the add from outdoors operation on `CcbPlatformMessagesApi`.

- **Parameters**
    - `message` (`string`, **required**): Value for message.
    - `type` (`CcbPlatformMessageType`, optional): Value for type.
- **Returns**
    - `any`

<!-- ccb-lua-function:CcbPlatformMessagesApi.add_if_audible -->
#### `CcbPlatformMessagesApi.add_if_audible(message, type)` {#ccbplatformmessagesapi-add_if_audible}

Perform the add if audible operation on `CcbPlatformMessagesApi`.

- **Parameters**
    - `message` (`string`, **required**): Value for message.
    - `type` (`CcbPlatformMessageType`, optional): Value for type.
- **Returns**
    - `any`

<!-- ccb-lua-function:CcbPlatformMessagesApi.recent -->
#### `CcbPlatformMessagesApi.recent(limit)` {#ccbplatformmessagesapi-recent}

Perform the recent operation on `CcbPlatformMessagesApi`.

- **Parameters**
    - `limit` (`integer`, optional): Maximum recent message entries to return.
- **Returns**
    - `table`: Detached recent message history entries.

### CcbPlatformModQueries

<!-- ccb-lua-class:CcbPlatformModQueries -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:16581</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16581)

Data structure for ccb platform mod queries.

**Functions & Methods (3):**

<!-- ccb-lua-function:CcbPlatformModQueries.is_active_in_world -->
#### `CcbPlatformModQueries.is_active_in_world(mod_id)` {#ccbplatformmodqueries-is_active_in_world}

Perform the is active in world operation on `CcbPlatformModQueries`.

- **Parameters**
    - `mod_id` (`string`, **required**): Bounded non-empty native Mod id; `dda` is treated as the `ccb` core alias.
- **Returns**
    - `boolean`: True only when the canonical ID appears in the world's active Mod order.

<!-- ccb-lua-function:CcbPlatformModQueries.is_loaded -->
#### `CcbPlatformModQueries.is_loaded(mod_id)` {#ccbplatformmodqueries-is_loaded}

Perform the is loaded operation on `CcbPlatformModQueries`.

- **Parameters**
    - `mod_id` (`string`, **required**): Value for mod id.
- **Returns**
    - `boolean`: loaded Includes active Lua-first Platform Mods and the world's active Mod order.

<!-- ccb-lua-function:CcbPlatformModQueries.load_order -->
#### `CcbPlatformModQueries.load_order(id)` {#ccbplatformmodqueries-load_order}

Perform the load order operation on `CcbPlatformModQueries`.

- **Parameters**
    - `id` (`string`, **required**): Value for id.
- **Returns**
    - `any`

### CcbPlatformMoraleApi

<!-- ccb-lua-class:CcbPlatformMoraleApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:20075</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20075)

Data structure for ccb platform morale api.

**Functions & Methods (2):**

<!-- ccb-lua-function:CcbPlatformMoraleApi.add -->
#### `CcbPlatformMoraleApi.add(character, id, bonus, max_bonus, options)` {#ccbplatformmoraleapi-add}

Add or combine one typed morale instance through native stacking rules.

- **Parameters**
    - `character` (`GameHandle`, **required**): Character handle.
    - `id` (`GameId`, **required**): GameId&lt;morale&gt;
    - `bonus` (`integer`, **required**): Value for bonus.
    - `max_bonus` (`integer`, **required**): Value for max bonus.
    - `options` (`CcbPlatformMoraleOptions`, optional): Value for options.
- **Returns**
    - `CcbResult`: result `value.before` and `value.after` are the matching net bonuses.

<!-- ccb-lua-function:CcbPlatformMoraleApi.remove -->
#### `CcbPlatformMoraleApi.remove(character, id)` {#ccbplatformmoraleapi-remove}

Remove all item-specific variants of one morale type.

- **Parameters**
    - `character` (`GameHandle`, **required**): Character handle.
    - `id` (`GameId`, **required**): GameId&lt;morale&gt;
- **Returns**
    - `CcbResult`: result `value.before` and `value.after` are the matching net bonuses; `value.changed` reports whether they differ.

### CcbPlatformMoraleOptions

<!-- ccb-lua-class:CcbPlatformMoraleOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:20070</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20070)

Data structure for ccb platform morale options.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>duration?</code> | <code>TimeDuration</code> | Non-negative; defaults to one hour. |
| <code>decay_start?</code> | <code>TimeDuration</code> | Non-negative; defaults to thirty minutes. |
| <code>capped?</code> | <code>boolean</code> | Defaults to false. |

### CcbPlatformProgressionApi

<!-- ccb-lua-class:CcbPlatformProgressionApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:20111</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20111)

Data structure for ccb platform progression api.

**Functions & Methods (1):**

<!-- ccb-lua-function:CcbPlatformProgressionApi.grant_random_missing -->
#### `CcbPlatformProgressionApi.grant_random_missing(character, kind, ids)` {#ccbplatformprogressionapi-grant_random_missing}

Select one missing progression entry with the native global game RNG and invoke its native setter. Filtering follows native talker has_* checks; for recipes this means learned recipes, not recipes merely available from books/groups. The input must be a dense ordered list of 1..64 valid GameIds of the requested kind, each at most 256 UTF-8 bytes. Duplicate IDs remain separate weighted rows. If every candidate is already present, returns granted=false without drawing. Otherwise consumes exactly one native rng(0, n-1) draw, including when only one missing row remains.

- **Parameters**
    - `character` (`GameHandle`, **required**): Live Character handle.
    - `kind` (`CcbProgressionKind`, **required**): Value for kind.
    - `ids` (`GameId[]`, **required**): Dense ordered list of same-kind typed IDs; duplicate rows contribute duplicate weight.
- **Returns**
    - `CcbResult`: result `value` is a CcbProgressionGrantMissingResult; `id` and `name` are set when `granted` is true.

### CcbPlatformRandomApi

<!-- ccb-lua-class:CcbPlatformRandomApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:20101</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20101) · **Inherits:** [<code>CcbRandomApi</code>](#ccbrandomapi)

Data structure for ccb platform random api.

**Functions & Methods (10):**

<!-- ccb-lua-function:CcbPlatformRandomApi.chance -->
#### `CcbPlatformRandomApi.chance(numerator, denominator)` {#ccbplatformrandomapi-chance}

Perform the chance operation on `CcbPlatformRandomApi`.

- **Parameters**
    - `numerator` (`integer`, **required**): Value for numerator.
    - `denominator` (`integer`, **required**): Positive denominator up to 1000000000.
- **Returns**
    - `boolean`

<!-- ccb-lua-function:CcbPlatformRandomApi.contested -->
#### `CcbPlatformRandomApi.contested(check, difficulty, die_size)` {#ccbplatformrandomapi-contested}

Roll on this Mod's isolated deterministic stream; unlike native_int, this does not advance the shared game RNG.

- **Parameters**
    - `check` (`number`, **required**): Finite check value.
    - `difficulty` (`number`, **required**): Finite difficulty value.
    - `die_size` (`integer`, optional): Inclusive upper bound in 1..1000000000; defaults to 10.
- **Returns**
    - `boolean`: success True when `random(1, die_size) + check > difficulty`.

<!-- ccb-lua-function:CcbPlatformRandomApi.int -->
#### `CcbPlatformRandomApi.int(minimum, maximum)` {#ccbplatformrandomapi-int}

Perform the int operation on `CcbPlatformRandomApi`.

- **Parameters**
    - `minimum` (`integer`, **required**): Inclusive lower bound in native signed integer range -2147483648..2147483647.
    - `maximum` (`integer`, **required**): Inclusive upper bound in native signed integer range -2147483648..2147483647.
- **Returns**
    - `integer`

<!-- ccb-lua-function:CcbPlatformRandomApi.native_float -->
#### `CcbPlatformRandomApi.native_float(minimum, maximum)` {#ccbplatformrandomapi-native_float}

Draw through native rng_float during a runtime or save-reconstruction enchantment callback. Reversed bounds are swapped. Equal finite bounds still consume a native draw. A NaN or infinite bound emits a native diagnostic and returns zero without drawing.

- **Parameters**
    - `minimum` (`number`, **required**): Native floating-point range endpoint.
    - `maximum` (`number`, **required**): Native floating-point range endpoint.
- **Returns**
    - `number`

<!-- ccb-lua-function:CcbPlatformRandomApi.native_int -->
#### `CcbPlatformRandomApi.native_int(minimum, maximum)` {#ccbplatformrandomapi-native_int}

Draw through the native global game RNG during a runtime or save-reconstruction enchantment callback.

- **Parameters**
    - `minimum` (`integer`, **required**): Inclusive lower bound in native signed integer range -2147483648..2147483647.
    - `maximum` (`integer`, **required**): Inclusive upper bound in native signed integer range -2147483648..2147483647.
- **Returns**
    - `integer`

<!-- ccb-lua-function:CcbPlatformRandomApi.native_probability -->
#### `CcbPlatformRandomApi.native_probability(numerator, denominator)` {#ccbplatformrandomapi-native_probability}

Draw through native x_in_y using the shared game RNG, including in save-reconstruction enchantment callbacks. Always consumes one native floating-point draw and compares it to numerator / denominator.

- **Parameters**
    - `numerator` (`number`, **required**): Native operand, passed through without clamping.
    - `denominator` (`number`, **required**): Native operand, passed through without clamping.
- **Returns**
    - `boolean`

<!-- ccb-lua-function:CcbPlatformRandomApi.one_in -->
#### `CcbPlatformRandomApi.one_in(denominator)` {#ccbplatformrandomapi-one_in}

Perform the one in operation on `CcbPlatformRandomApi`.

- **Parameters**
    - `denominator` (`number`, **required**): Truncated toward zero into -2147483648..2147483647; values at or below one always succeed.
- **Returns**
    - `boolean`

<!-- ccb-lua-function:CcbPlatformRandomApi.probability -->
#### `CcbPlatformRandomApi.probability(numerator, denominator)` {#ccbplatformrandomapi-probability}

Perform the probability operation on `CcbPlatformRandomApi`.

- **Parameters**
    - `numerator` (`number`, **required**): Value for numerator.
    - `denominator` (`number`, **required**): Positive finite denominator with `0 <= numerator <= denominator`.
- **Returns**
    - `boolean`

<!-- ccb-lua-function:CcbPlatformRandomApi.sample_integers -->
#### `CcbPlatformRandomApi.sample_integers(minimum, maximum, count, with_replacement)` {#ccbplatformrandomapi-sample_integers}

Perform the sample integers operation on `CcbPlatformRandomApi`.

- **Parameters**
    - `minimum` (`integer`, **required**): Inclusive lower bound.
    - `maximum` (`integer`, **required**): Inclusive upper bound.
    - `count` (`integer`, **required**): Number of results from 0 through 1024.
    - `with_replacement` (`boolean`, optional): Defaults to false.
- **Returns**
    - `integer[]`: values Dense sampled values; unique unless replacement was requested.

<!-- ccb-lua-function:CcbPlatformRandomApi.weighted_index -->
#### `CcbPlatformRandomApi.weighted_index(weights)` {#ccbplatformrandomapi-weighted_index}

Pick an original 1-based row using native weighted_int_list semantics and the shared game RNG. Rows with nonpositive weights are ignored. Dense rows are limited only by the native Lua integer index range, and the positive total must not exceed 2147483647. A zero-total list returns nil after one global RNG draw; a single positive row also consumes one draw.

- **Parameters**
    - `weights` (`integer[]`, **required**): Dense ordered array of native signed integers.
- **Returns**
    - `integer|nil`: index Original 1-based row selected, or nil when no row has positive weight.

### CcbPlatformRecipeCategoryForget

<!-- ccb-lua-class:CcbPlatformRecipeCategoryForget -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:19880</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19880)

Data structure for ccb platform recipe category forget.

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>changed</code> | <code>boolean</code> | Whether at least one learned recipe was forgotten. |
| <code>forgotten_count</code> | <code>integer</code> | Number of learned recipes removed. |
| <code>known_before</code> | <code>integer</code> | Learned-recipe count before removal. |
| <code>known_after</code> | <code>integer</code> | Learned-recipe count after removal. |
| <code>category</code> | <code>GameId</code> | GameId&lt;crafting_category&gt; used for selection. |
| <code>subcategory?</code> | <code>string</code> | Optional native subcategory selector. |

### CcbPlatformRecipesApi

<!-- ccb-lua-class:CcbPlatformRecipesApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:19812</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19812) · **Inherits:** [<code>CcbRecipesApi</code>](#ccbrecipesapi)

Data structure for ccb platform recipes api.

**Functions & Methods (11):**

<!-- ccb-lua-function:CcbPlatformRecipesApi.all -->
#### `CcbPlatformRecipesApi.all(character, options)` {#ccbplatformrecipesapi-all}

Perform the all operation on `CcbPlatformRecipesApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character used for inventory/skill availability.
    - `options` (`CcbRecipeQueryOptions`, optional): Value for options.
- **Returns**
    - `CcbResult`: result `value` is a CcbRecipePage.

<!-- ccb-lua-function:CcbPlatformRecipesApi.by_flag -->
#### `CcbPlatformRecipesApi.by_flag(flag, character, options)` {#ccbplatformrecipesapi-by_flag}

Perform the by flag operation on `CcbPlatformRecipesApi`.

- **Parameters**
    - `flag` (`string`, **required**): Bounded native recipe flag.
    - `character` (`GameHandle`, **required**): Exact live Character used for availability.
    - `options` (`CcbRecipeQueryOptions`, optional): Value for options.
- **Returns**
    - `CcbResult`: result `value` is a CcbRecipePage.

<!-- ccb-lua-function:CcbPlatformRecipesApi.by_skill -->
#### `CcbPlatformRecipesApi.by_skill(skill, character, options)` {#ccbplatformrecipesapi-by_skill}

Perform the by skill operation on `CcbPlatformRecipesApi`.

- **Parameters**
    - `skill` (`GameId`, **required**): GameId&lt;skill&gt;
    - `character` (`GameHandle`, **required**): Exact live Character used for availability.
    - `options` (`CcbRecipeQueryOptions`, optional): Value for options.
- **Returns**
    - `CcbResult`: result `value` is a CcbRecipePage.

<!-- ccb-lua-function:CcbPlatformRecipesApi.forget -->
#### `CcbPlatformRecipesApi.forget(character, id)` {#ccbplatformrecipesapi-forget}

Forget one learned recipe through native character rules.

- **Parameters**
    - `character` (`GameHandle`, **required**): Character handle.
    - `id` (`GameId`, **required**): GameId&lt;recipe&gt;
- **Returns**
    - `CcbResult`: result `value.changed` reports whether learned state changed; `value.known` is the resulting state.

<!-- ccb-lua-function:CcbPlatformRecipesApi.forget_category -->
#### `CcbPlatformRecipesApi.forget_category(character, category, subcategory)` {#ccbplatformrecipesapi-forget_category}

Forget every learned recipe in one category, optionally narrowed to a subcategory. This does not enumerate or mutate recipes available only from books, helpers, or other temporary sources. Native CSC_ALL/FAVORITE/RECENT/HIDDEN selectors retain their engine selection rules.

- **Parameters**
    - `character` (`GameHandle`, **required**): Character handle.
    - `category` (`GameId`, **required**): GameId&lt;crafting_category&gt;
    - `subcategory` (`string`, optional): Native subcategory id; omitted or empty selects the whole category.
- **Returns**
    - `CcbResult`: result `value` is a CcbPlatformRecipeCategoryForget.

<!-- ccb-lua-function:CcbPlatformRecipesApi.get -->
#### `CcbPlatformRecipesApi.get(character, id, batch)` {#ccbplatformrecipesapi-get}

Perform the get operation on `CcbPlatformRecipesApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character used for availability.
    - `id` (`GameId`, **required**): GameId&lt;recipe&gt;
    - `batch` (`integer`, optional): Value for batch.
- **Returns**
    - `CcbResult`: result `value` is a detached recipe snapshot.

<!-- ccb-lua-function:CcbPlatformRecipesApi.has_flag -->
#### `CcbPlatformRecipesApi.has_flag(id, flag)` {#ccbplatformrecipesapi-has_flag}

Perform the has flag operation on `CcbPlatformRecipesApi`.

- **Parameters**
    - `id` (`GameId`, **required**): GameId&lt;recipe&gt;
    - `flag` (`string`, **required**): Value for flag.
- **Returns**
    - `boolean`

<!-- ccb-lua-function:CcbPlatformRecipesApi.knows -->
#### `CcbPlatformRecipesApi.knows(character, id)` {#ccbplatformrecipesapi-knows}

Query learned knowledge rather than temporary book/helper availability.

- **Parameters**
    - `character` (`GameHandle`, **required**): Character handle.
    - `id` (`GameId`, **required**): GameId&lt;recipe&gt;
- **Returns**
    - `CcbResult`: result `value` is true only when the Character knows this recipe.

<!-- ccb-lua-function:CcbPlatformRecipesApi.learn -->
#### `CcbPlatformRecipesApi.learn(character, id)` {#ccbplatformrecipesapi-learn}

Teach a recipe through native character rules, including `never_learn` policy.

- **Parameters**
    - `character` (`GameHandle`, **required**): Character handle.
    - `id` (`GameId`, **required**): GameId&lt;recipe&gt;
- **Returns**
    - `CcbResult`: result `value.changed` reports whether learned state changed; `value.known` is the resulting state.

<!-- ccb-lua-function:CcbPlatformRecipesApi.limits -->
#### `CcbPlatformRecipesApi.limits()` {#ccbplatformrecipesapi-limits}

Perform the limits operation on `CcbPlatformRecipesApi`.

- **Parameters**
    - None
- **Returns**
    - `table`: Bounded recipe query limits.

<!-- ccb-lua-function:CcbPlatformRecipesApi.list -->
#### `CcbPlatformRecipesApi.list(character, options)` {#ccbplatformrecipesapi-list}

All recipe availability queries require an exact Character handle; no avatar fallback.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character used for inventory/skill availability.
    - `options` (`CcbRecipeQueryOptions`, optional): Value for options.
- **Returns**
    - `CcbResult`: result `value` is a CcbRecipePage.

### CcbPlatformSnippetsApi

<!-- ccb-lua-class:CcbPlatformSnippetsApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:7752</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7752)

Data structure for ccb platform snippets api.

**Functions & Methods (9):**

<!-- ccb-lua-function:CcbPlatformSnippetsApi.expand -->
#### `CcbPlatformSnippetsApi.expand(text)` {#ccbplatformsnippetsapi-expand}

Perform the expand operation on `CcbPlatformSnippetsApi`.

- **Parameters**
    - `text` (`string`, **required**): Value for text.
- **Returns**
    - `any`

<!-- ccb-lua-function:CcbPlatformSnippetsApi.get -->
#### `CcbPlatformSnippetsApi.get(id)` {#ccbplatformsnippetsapi-get}

Perform the get operation on `CcbPlatformSnippetsApi`.

- **Parameters**
    - `id` (`string`, **required**): Value for id.
- **Returns**
    - `any`

<!-- ccb-lua-function:CcbPlatformSnippetsApi.has -->
#### `CcbPlatformSnippetsApi.has(id)` {#ccbplatformsnippetsapi-has}

Perform the has operation on `CcbPlatformSnippetsApi`.

- **Parameters**
    - `id` (`string`, **required**): Value for id.
- **Returns**
    - `any`

<!-- ccb-lua-function:CcbPlatformSnippetsApi.has_category -->
#### `CcbPlatformSnippetsApi.has_category(category)` {#ccbplatformsnippetsapi-has_category}

Perform the has category operation on `CcbPlatformSnippetsApi`.

- **Parameters**
    - `category` (`string`, **required**): Value for category.
- **Returns**
    - `any`

<!-- ccb-lua-function:CcbPlatformSnippetsApi.native_expand -->
#### `CcbPlatformSnippetsApi.native_expand(text)` {#ccbplatformsnippetsapi-native_expand}

Recursively expand native snippet tags with the shared native RNG during a live runtime callback.

- **Parameters**
    - `text` (`string`, **required**): Input text. Dialogue tags are left for the appropriate context to expand.
- **Returns**
    - `string`

<!-- ccb-lua-function:CcbPlatformSnippetsApi.native_random -->
#### `CcbPlatformSnippetsApi.native_random(category)` {#ccbplatformsnippetsapi-native_random}

Select and recursively expand a category with the game's shared native RNG. Available only in live runtime callbacks. Dialogue tags are left for text.expand_for.

- **Parameters**
    - `category` (`string`, **required**): Native category id, without extra byte limits.
- **Returns**
    - `string|nil`: Localized expanded text; nil for a missing or empty category.

<!-- ccb-lua-function:CcbPlatformSnippetsApi.native_random_id -->
#### `CcbPlatformSnippetsApi.native_random_id(category)` {#ccbplatformsnippetsapi-native_random_id}

Select an identified snippet using the shared native RNG during a live runtime callback.

- **Parameters**
    - `category` (`string`, **required**): Native snippet category.
- **Returns**
    - `string`: Identified snippet ID, or the native "null" sentinel when none can be selected.

<!-- ccb-lua-function:CcbPlatformSnippetsApi.random -->
#### `CcbPlatformSnippetsApi.random(category)` {#ccbplatformsnippetsapi-random}

Perform the random operation on `CcbPlatformSnippetsApi`.

- **Parameters**
    - `category` (`string`, **required**): Value for category.
- **Returns**
    - `any`

<!-- ccb-lua-function:CcbPlatformSnippetsApi.random_named -->
#### `CcbPlatformSnippetsApi.random_named(category)` {#ccbplatformsnippetsapi-random_named}

Perform the random named operation on `CcbPlatformSnippetsApi`.

- **Parameters**
    - `category` (`string`, **required**): Value for category.
- **Returns**
    - `any`

### CcbPlatformSoundApi

<!-- ccb-lua-class:CcbPlatformSoundApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:7712</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7712)

Data structure for ccb platform sound api.

**Functions & Methods (6):**

<!-- ccb-lua-function:CcbPlatformSoundApi.channels -->
#### `CcbPlatformSoundApi.channels()` {#ccbplatformsoundapi-channels}

Perform the channels operation on `CcbPlatformSoundApi`.

- **Parameters**
    - None
- **Returns**
    - `string[]`: Supported ambient sound channel names.

<!-- ccb-lua-function:CcbPlatformSoundApi.emit -->
#### `CcbPlatformSoundApi.emit(position, volume, category, description, ambient, id, variant)` {#ccbplatformsoundapi-emit}

Talker tags are not interpolated by this service.

- **Parameters**
    - `position` (`TripointCoord`, **required**): Loaded absolute map-square position.
    - `volume` (`integer`, **required**): Native gameplay sound volume, 0..1000.
    - `category` (`CcbPlatformSoundCategory`, **required**): Native gameplay sound category.
    - `description` (`string`, **required**): Already localized caption; non-NUL and at most 4096 bytes.
    - `ambient` (`boolean`, optional): Whether the sound is ambient; defaults to false.
    - `id` (`string`, optional): Optional native sound-effect id, 1..128 bytes.
    - `variant` (`string`, optional): Optional native variant id, 1..128 bytes.
- **Returns**
    - Nothing (side-effect only)

<!-- ccb-lua-function:CcbPlatformSoundApi.play -->
#### `CcbPlatformSoundApi.play(id, variant, volume, options)` {#ccbplatformsoundapi-play}

Perform the play operation on `CcbPlatformSoundApi`.

- **Parameters**
    - `id` (`string`, **required**): Native sound-effect id, 1..128 bytes.
    - `variant` (`string`, **required**): Native variant id, 1..128 bytes.
    - `volume` (`integer`, **required**): Playback volume, 0..128.
    - `options` (`CcbSoundPlayOptions`, optional): Value for options.
- **Returns**
    - Nothing (side-effect only)

<!-- ccb-lua-function:CcbPlatformSoundApi.play_ambient -->
#### `CcbPlatformSoundApi.play_ambient(id, variant, volume, options)` {#ccbplatformsoundapi-play_ambient}

Perform the play ambient operation on `CcbPlatformSoundApi`.

- **Parameters**
    - `id` (`string`, **required**): Native ambient sound-effect id, 1..128 bytes.
    - `variant` (`string`, **required**): Native variant id, 1..128 bytes.
    - `volume` (`integer`, **required**): Playback volume, 0..128.
    - `options` (`CcbSoundAmbientOptions`, optional): Value for options.
- **Returns**
    - Nothing (side-effect only)

<!-- ccb-lua-function:CcbPlatformSoundApi.play_from_outdoors -->
#### `CcbPlatformSoundApi.play_from_outdoors(id, variant, volume)` {#ccbplatformsoundapi-play_from_outdoors}

Below-surface playback uses the Platform positive-depth probability gate. The audio-only random direction uses this Platform runtime's RNG and does not preserve the native RNG sequence.

- **Parameters**
    - `id` (`string`, **required**): Native sound-effect id, 1..128 bytes.
    - `variant` (`string`, **required**): Native variant id, 1..128 bytes.
    - `volume` (`integer`, optional): Playback volume, 0..128; omission uses 80.
- **Returns**
    - `boolean`: Whether playback passed the service gates; this does not confirm backend audio output.

<!-- ccb-lua-function:CcbPlatformSoundApi.play_if_audible -->
#### `CcbPlatformSoundApi.play_if_audible(id, variant, volume, native_direction)` {#ccbplatformsoundapi-play_if_audible}

Perform the play if audible operation on `CcbPlatformSoundApi`.

- **Parameters**
    - `id` (`string`, **required**): Native sound-effect id, 1..128 bytes.
    - `variant` (`string`, **required**): Native variant id, 1..128 bytes.
    - `volume` (`integer`, optional): Playback volume, 0..128; omission uses 80.
    - `native_direction` (`boolean`, optional): Draw the playback direction from the shared native RNG when true. Defaults to the Mod's RNG.
- **Returns**
    - `boolean`: Whether playback passed the player's hearing gate; this does not confirm backend audio output.

### CcbPlatformStringPredicates

<!-- ccb-lua-class:CcbPlatformStringPredicates -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:20187</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20187)

Data structure for ccb platform string predicates.

**Functions & Methods (2):**

<!-- ccb-lua-function:CcbPlatformStringPredicates.all_equal -->
#### `CcbPlatformStringPredicates.all_equal(values)` {#ccbplatformstringpredicates-all_equal}

Perform the all equal operation on `CcbPlatformStringPredicates`.

- **Parameters**
    - `values` (`string[]`, **required**): At least one string.
- **Returns**
    - `boolean`: all_match

<!-- ccb-lua-function:CcbPlatformStringPredicates.any_equal -->
#### `CcbPlatformStringPredicates.any_equal(values)` {#ccbplatformstringpredicates-any_equal}

Perform the any equal operation on `CcbPlatformStringPredicates`.

- **Parameters**
    - `values` (`string[]`, **required**): At least two strings.
- **Returns**
    - `boolean`: duplicate_found

### CcbPlatformTextApi

<!-- ccb-lua-class:CcbPlatformTextApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:7787</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7787)

Data structure for ccb platform text api.

**Functions & Methods (1):**

<!-- ccb-lua-function:CcbPlatformTextApi.expand_for -->
#### `CcbPlatformTextApi.expand_for(text, speaker_handle, interlocutor_handle, item_id, context, fallback_to_avatar)` {#ccbplatformtextapi-expand_for}

Perform the expand for operation on `CcbPlatformTextApi`.

- **Parameters**
    - `text` (`string`, **required**): Raw native text to expand through snippet and dialogue tags; empty, long and embedded-NUL strings are preserved without an extra byte limit.
    - `speaker_handle` (`GameHandle`, optional): Exact native dialogue alpha/speaker; nil requires fallback_to_avatar=true.
    - `interlocutor_handle` (`GameHandle`, optional): Exact native dialogue beta/interlocutor; nil means no beta.
    - `item_id` (`string`, optional): Raw native item ID for item tags; omitted or empty means the native null ID. Registration and diagnostics remain with the native parser.
    - `context` (`table<string,any>`, optional): Copied dialogue variables: raw string keys; strings, numbers, booleans as native 1/0, NullValue, absolute map-square TripointCoord, and dense arrays. Arrays may share children but cannot contain cycles. No extra text/tree byte, node or depth quota is imposed; input is not mutated.
    - `fallback_to_avatar` (`boolean`, optional): Default false; true expands tags for missing participants through the current avatar while keeping them absent in the copied dialogue. Present invalid handles still fail and are never replaced by the avatar.
- **Returns**
    - `CcbResult`: result `value` is expanded text; snippets and dialogue tags use the native text parser once with the shared native RNG.

### CcbPlatformTilesetApi

<!-- ccb-lua-class:CcbPlatformTilesetApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:7797</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7797)

Data structure for ccb platform tileset api.

**Functions & Methods (2):**

<!-- ccb-lua-function:CcbPlatformTilesetApi.limits -->
#### `CcbPlatformTilesetApi.limits()` {#ccbplatformtilesetapi-limits}

Perform the limits operation on `CcbPlatformTilesetApi`.

- **Parameters**
    - None
- **Returns**
    - `any`

<!-- ccb-lua-function:CcbPlatformTilesetApi.register -->
#### `CcbPlatformTilesetApi.register(descriptor)` {#ccbplatformtilesetapi-register}

Tiles and subtiles in `descriptor` accept optional `subtile_scale? boolean` alongside `rotates`, `multitile`, `animated`, `height_3d`, `fg`, `bg`, `additional_tiles`.

- **Parameters**
    - `descriptor` (`table`, **required**): Value for descriptor.
- **Returns**
    - `any`

### CcbPlatformWoundMutation

<!-- ccb-lua-class:CcbPlatformWoundMutation -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:18812</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18812)

Data structure for ccb platform wound mutation.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>changed</code> | <code>boolean</code> | Whether the exact body-part wound sequence changed. |
| <code>before</code> | <code>CcbPlatformWoundSnapshot[]</code> | Detached native-order snapshot before mutation. |
| <code>after</code> | <code>CcbPlatformWoundSnapshot[]</code> | Detached native-order snapshot after mutation. |

### CcbPlatformWoundSnapshot

<!-- ccb-lua-class:CcbPlatformWoundSnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:18804</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18804)

Data structure for ccb platform wound snapshot.

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>GameId</code> | GameId&lt;wound&gt; |
| <code>base_pain</code> | <code>integer</code> | Pain rolled when this wound instance was created. |
| <code>current_pain</code> | <code>integer</code> | Current pain after native healing attenuation. |
| <code>healing_time</code> | <code>TimeDuration</code> | Total native healing duration. |
| <code>healing_progress</code> | <code>TimeDuration</code> | Accumulated native healing progress. |
| <code>healing_fraction</code> | <code>number</code> | Native healing fraction from zero through one. |

### CcbPlatformWoundsApi

<!-- ccb-lua-class:CcbPlatformWoundsApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:18817</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18817)

Data structure for ccb platform wounds api.

**Functions & Methods (11):**

<!-- ccb-lua-function:CcbPlatformWoundsApi.add -->
#### `CcbPlatformWoundsApi.add(character, body_part, wound)` {#ccbplatformwoundsapi-add}

Add or worsen one typed wound on an exact body part; runtime-callback write only. The Wound per-part limit is authoritative; reaching it returns `changed = false`. The explicit body part is authoritative: direct add bypasses the Wound's natural damage-selection body-part eligibility. A changed add immediately resynchronizes the Character's perceived-pain derived state. Wrong GameId kinds or unknown ids raise invalid_argument before mutation.

- **Parameters**
    - `character` (`GameHandle`, **required**): Character handle.
    - `body_part` (`GameId`, **required**): GameId&lt;body_part&gt;
    - `wound` (`GameId`, **required**): GameId&lt;wound&gt;
- **Returns**
    - `CcbResult`: result `value` is a CcbPlatformWoundMutation with detached native-order before/after arrays.

<!-- ccb-lua-function:CcbPlatformWoundsApi.add_unbounded -->
#### `CcbPlatformWoundsApi.add_unbounded(character, body_part, wound)` {#ccbplatformwoundsapi-add_unbounded}

Apply the native direct wound operation to the native next-best body part; runtime-callback write only. This intentionally bypasses Wound per-part limits and does not call Character::apply_wound, so it does not trigger that method's perceived-pain resynchronization. Wrong GameId kinds or unknown ids raise invalid_argument before mutation.

- **Parameters**
    - `character` (`GameHandle`, **required**): Character handle.
    - `body_part` (`GameId`, **required**): GameId&lt;body_part&gt;; native next-best body-part fallback is used.
    - `wound` (`GameId`, **required**): GameId&lt;wound&gt;
- **Returns**
    - `CcbResult`: result `value` is a CcbPlatformWoundMutation with detached native-order before/after arrays.

<!-- ccb-lua-function:CcbPlatformWoundsApi.count -->
#### `CcbPlatformWoundsApi.count(character, wound, body_part)` {#ccbplatformwoundsapi-count}

Count instances of one wound type across the whole body or on a single exact body part.

- **Parameters**
    - `character` (`GameHandle`, **required**): Character handle.
    - `wound` (`GameId`, **required**): GameId&lt;wound&gt;.
    - `body_part` (`GameId`, optional): Optional GameId&lt;body_part&gt; to restrict counting to one part.
- **Returns**
    - `CcbResult`: result `value` is the integer count.

<!-- ccb-lua-function:CcbPlatformWoundsApi.record_last_damage -->
#### `CcbPlatformWoundsApi.record_last_damage(character, body_part, amount, pain)` {#ccbplatformwoundsapi-record_last_damage}

Record a scripted damage event for subsequent last-damage reversal.

- **Parameters**
    - `character` (`GameHandle`, **required**): Character handle.
    - `body_part` (`GameId`, **required**): GameId&lt;body_part&gt;.
    - `amount` (`integer`, **required**): Damage amount.
    - `pain` (`integer`, optional): Pain added (defaults to 0).
- **Returns**
    - `CcbResult`: result `value` is the resolved recipient body-part ID string.

<!-- ccb-lua-function:CcbPlatformWoundsApi.remove -->
#### `CcbPlatformWoundsApi.remove(character, body_part, wound)` {#ccbplatformwoundsapi-remove}

Remove every instance of one wound type from an exact body part; runtime-callback write only. A changed removal immediately resynchronizes the Character's perceived-pain derived state. Wrong GameId kinds or unknown ids raise invalid_argument before mutation.

- **Parameters**
    - `character` (`GameHandle`, **required**): Character handle.
    - `body_part` (`GameId`, **required**): GameId&lt;body_part&gt;
    - `wound` (`GameId`, **required**): GameId&lt;wound&gt;
- **Returns**
    - `CcbResult`: result `value` has detached native-order before/after arrays; absent instances produce `changed = false`.

<!-- ccb-lua-function:CcbPlatformWoundsApi.remove_all_direct -->
#### `CcbPlatformWoundsApi.remove_all_direct(character, body_part, wound)` {#ccbplatformwoundsapi-remove_all_direct}

Remove every matching wound directly from the native next-best body part; runtime-callback write only. This intentionally does not call Character::on_stat_change or resynchronize perceived pain. Wrong GameId kinds or unknown ids raise invalid_argument before mutation.

- **Parameters**
    - `character` (`GameHandle`, **required**): Character handle.
    - `body_part` (`GameId`, **required**): GameId&lt;body_part&gt;; native next-best body-part fallback is used.
    - `wound` (`GameId`, **required**): GameId&lt;wound&gt;
- **Returns**
    - `CcbResult`: result `value` has detached native-order before/after arrays.

<!-- ccb-lua-function:CcbPlatformWoundsApi.remove_all_parts -->
#### `CcbPlatformWoundsApi.remove_all_parts(character, wound, body_part)` {#ccbplatformwoundsapi-remove_all_parts}

Remove all instances of one wound type from all body parts or a specific body part; resynchronizes perceived pain for thermal wounds.

- **Parameters**
    - `character` (`GameHandle`, **required**): Character handle.
    - `wound` (`GameId`, **required**): GameId&lt;wound&gt;.
    - `body_part` (`GameId`, optional): Optional GameId&lt;body_part&gt;; omit to remove from all body parts.
- **Returns**
    - `CcbResult`: result `value` is boolean indicating whether any wound was removed.

<!-- ccb-lua-function:CcbPlatformWoundsApi.restore_thermal_snapshot -->
#### `CcbPlatformWoundsApi.restore_thermal_snapshot(character, slot, options)` {#ccbplatformwoundsapi-restore_thermal_snapshot}

Restore the character's thermal wound state from a named rewind slot.

- **Parameters**
    - `character` (`GameHandle`, **required**): Character handle.
    - `slot` (`string`, **required**): Named snapshot slot identifier.
    - `options` (`CcbThermalSnapshotRestoreOptions`, optional): Value for options.
- **Returns**
    - `CcbResult`: result `value` contains `restored` and `has_hp_baseline` booleans.

<!-- ccb-lua-function:CcbPlatformWoundsApi.revert_last_damage -->
#### `CcbPlatformWoundsApi.revert_last_damage(character, revert)` {#ccbplatformwoundsapi-revert_last_damage}

Consume and revert (or discard when `revert` is false) the character's recorded last damage.

- **Parameters**
    - `character` (`GameHandle`, **required**): Character handle.
    - `revert` (`boolean`, **required**): True to revert and return details; false to forget the record.
- **Returns**
    - `CcbResult`: result `value` contains `recorded`, `amount`, `pain`, `body_part`, and `burn_reverted`.

<!-- ccb-lua-function:CcbPlatformWoundsApi.save_thermal_snapshot -->
#### `CcbPlatformWoundsApi.save_thermal_snapshot(character, slot, include_hp)` {#ccbplatformwoundsapi-save_thermal_snapshot}

Save the character's current thermal wound state (and optionally HP baseline) into a named rewind slot.

- **Parameters**
    - `character` (`GameHandle`, **required**): Character handle.
    - `slot` (`string`, **required**): Named snapshot slot identifier.
    - `include_hp` (`boolean`, optional): Whether to capture limb HP baseline alongside thermal wound state.
- **Returns**
    - `CcbResult`: result `value` is boolean.

<!-- ccb-lua-function:CcbPlatformWoundsApi.snapshot -->
#### `CcbPlatformWoundsApi.snapshot(character, body_part)` {#ccbplatformwoundsapi-snapshot}

Read one Character's wounds on an exact current-anatomy body part. No nearest-part or other body-part fallback is performed. Wrong GameId kinds or unknown ids raise invalid_argument; handle, target, and missing-part failures use the returned CcbResult error.

- **Parameters**
    - `character` (`GameHandle`, **required**): Character handle.
    - `body_part` (`GameId`, **required**): GameId&lt;body_part&gt;
- **Returns**
    - `CcbResult`: result `value` is a dense native-order CcbPlatformWoundSnapshot array.

### CcbProficienciesApi

<!-- ccb-lua-class:CcbProficienciesApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:19432</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19432)

Data structure for ccb proficiencies api.

**Functions & Methods (12):**

<!-- ccb-lua-function:CcbProficienciesApi.categories -->
#### `CcbProficienciesApi.categories(options)` {#ccbproficienciesapi-categories}

Perform the categories operation on `CcbProficienciesApi`.

- **Parameters**
    - `options` (`CcbProficiencyQueryOptions`, optional): Value for options.
- **Returns**
    - `table`: Detached bounded page of proficiency category definitions.

<!-- ccb-lua-function:CcbProficienciesApi.category -->
#### `CcbProficienciesApi.category(id)` {#ccbproficienciesapi-category}

Perform the category operation on `CcbProficienciesApi`.

- **Parameters**
    - `id` (`GameId`, **required**): GameId&lt;proficiency_category&gt;.
- **Returns**
    - `table`: Detached proficiency category snapshot.

<!-- ccb-lua-function:CcbProficienciesApi.definition -->
#### `CcbProficienciesApi.definition(id)` {#ccbproficienciesapi-definition}

Perform the definition operation on `CcbProficienciesApi`.

- **Parameters**
    - `id` (`GameId`, **required**): GameId&lt;proficiency&gt;.
- **Returns**
    - `table`: Definition snapshot with time_to_learn as TimeDuration.

<!-- ccb-lua-function:CcbProficienciesApi.definitions -->
#### `CcbProficienciesApi.definitions(options)` {#ccbproficienciesapi-definitions}

Perform the definitions operation on `CcbProficienciesApi`.

- **Parameters**
    - `options` (`CcbProficiencyQueryOptions`, optional): Value for options.
- **Returns**
    - `table`: Detached bounded page of registered proficiency definitions.

<!-- ccb-lua-function:CcbProficienciesApi.get -->
#### `CcbProficienciesApi.get(character, id)` {#ccbproficienciesapi-get}

Perform the get operation on `CcbProficienciesApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character.
    - `id` (`GameId`, **required**): GameId&lt;proficiency&gt;.
- **Returns**
    - `CcbResult`: result The state snapshot in value includes practiced and remaining as TimeDuration.

<!-- ccb-lua-function:CcbProficienciesApi.grant -->
#### `CcbProficienciesApi.grant(character, id, options)` {#ccbproficienciesapi-grant}

Perform the grant operation on `CcbProficienciesApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character.
    - `id` (`GameId`, **required**): GameId&lt;proficiency&gt;.
    - `options` (`CcbProficiencyGrantOptions`, optional): Value for options.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbProficienciesApi.has_id_text -->
#### `CcbProficienciesApi.has_id_text(character, id_text)` {#ccbproficienciesapi-has_id_text}

Read whether an exact Character knows a proficiency using native ID-text lookup. Unknown IDs return false, matching Character::has_proficiency; no registry lookup is required.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character handle.
    - `id_text` (`string`, **required**): Raw native proficiency ID text without GameId validation.
- **Returns**
    - `CcbResult`: result `value` is boolean.

<!-- ccb-lua-function:CcbProficienciesApi.list -->
#### `CcbProficienciesApi.list(character, options)` {#ccbproficienciesapi-list}

Perform the list operation on `CcbProficienciesApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character.
    - `options` (`CcbProficiencyStateOptions`, optional): Value for options.
- **Returns**
    - `CcbResult`: result `value` is a bounded page of proficiency state snapshots.

<!-- ccb-lua-function:CcbProficienciesApi.practice -->
#### `CcbProficienciesApi.practice(character, id, amount)` {#ccbproficienciesapi-practice}

Practice a proficiency with native prerequisites, focus and learning rules.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character.
    - `id` (`GameId`, **required**): GameId&lt;proficiency&gt;.
    - `amount` (`TimeDuration`, **required**): Positive practice duration.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbProficienciesApi.remove -->
#### `CcbProficienciesApi.remove(character, id)` {#ccbproficienciesapi-remove}

Perform the remove operation on `CcbProficienciesApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character.
    - `id` (`GameId`, **required**): GameId&lt;proficiency&gt;.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbProficienciesApi.set_practiced_time -->
#### `CcbProficienciesApi.set_practiced_time(character, id, progress)` {#ccbproficienciesapi-set_practiced_time}

Write the native practiced time directly. A negative time removes the proficiency. At or beyond the learning threshold, the engine clears partial progress and tries to learn it with native prerequisites.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character.
    - `id` (`GameId`, **required**): GameId&lt;proficiency&gt;.
    - `progress` (`TimeDuration`, **required**): Native signed turn range.
- **Returns**
    - `CcbResult`: result The before and after proficiency snapshots are in value.

<!-- ccb-lua-function:CcbProficienciesApi.set_progress -->
#### `CcbProficienciesApi.set_progress(character, id, progress)` {#ccbproficienciesapi-set_progress}

Perform the set progress operation on `CcbProficienciesApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character.
    - `id` (`GameId`, **required**): GameId&lt;proficiency&gt;.
    - `progress` (`TimeDuration`, **required**): Target practiced duration.
- **Returns**
    - `CcbResult`

### CcbProficiencyGrantOptions

<!-- ccb-lua-class:CcbProficiencyGrantOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:19429</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19429)

Data structure for ccb proficiency grant options.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>ignore_requirements?</code> | <code>boolean</code> | Grant without checking prerequisites. |

### CcbProficiencyQueryOptions

<!-- ccb-lua-class:CcbProficiencyQueryOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:19417</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19417)

Data structure for ccb proficiency query options.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | Non-negative page offset. |
| <code>limit?</code> | <code>integer</code> | Bounded page limit. |
| <code>query?</code> | <code>string</code> | Optional substring filter. |

### CcbProficiencyStateOptions

<!-- ccb-lua-class:CcbProficiencyStateOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:19422</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19422)

Data structure for ccb proficiency state options.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | Non-negative page offset. |
| <code>limit?</code> | <code>integer</code> | Bounded page limit. |
| <code>include_known?</code> | <code>boolean</code> | Include known proficiencies. |
| <code>include_learning?</code> | <code>boolean</code> | Include partially practiced proficiencies. |
| <code>include_unstarted?</code> | <code>boolean</code> | Include unstarted proficiencies. |

### CcbProgressionGrantMissingResult

<!-- ccb-lua-class:CcbProgressionGrantMissingResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:20106</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20106)

Data structure for ccb progression grant missing result.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>granted</code> | <code>boolean</code> | True when one missing candidate was selected and its native setter was invoked. |
| <code>id?</code> | <code>GameId</code> | Selected typed id; present only when granted is true. |
| <code>name?</code> | <code>string</code> | Native display name for the selected candidate; present only when granted is true. |

### CcbRandomApi

<!-- ccb-lua-class:CcbRandomApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:20093</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20093)

Data structure for ccb random api.

**Functions & Methods (1):**

<!-- ccb-lua-function:CcbRandomApi.real -->
#### `CcbRandomApi.real(minimum, maximum)` {#ccbrandomapi-real}

Perform the real operation on `CcbRandomApi`.

- **Parameters**
    - `minimum` (`number`, **required**): Inclusive lower bound.
    - `maximum` (`number`, **required**): Inclusive upper bound.
- **Returns**
    - `number`: Random real number drawn from `[minimum, maximum]`.

### CcbRecipePage

<!-- ccb-lua-class:CcbRecipePage -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:19769</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19769)

Data structure for ccb recipe page.

**Fields (7):**

| Field | Type | Description |
| --- | --- | --- |
| <code>items</code> | <code>table</code> | Mapping table for items. |
| <code>total</code> | <code>integer</code> | Numeric value for total. |
| <code>offset</code> | <code>integer</code> | Numeric value for offset. |
| <code>limit</code> | <code>integer</code> | Numeric value for limit. |
| <code>returned</code> | <code>integer</code> | Numeric value for returned. |
| <code>has_more</code> | <code>boolean</code> | Boolean flag for has more. |
| <code>batch</code> | <code>integer</code> | Numeric value for batch. |

### CcbRecipeQueryOptions

<!-- ccb-lua-class:CcbRecipeQueryOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:19758</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19758)

Data structure for ccb recipe query options.

**Fields (9):**

| Field | Type | Description |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | Non-negative bounded page offset. |
| <code>limit?</code> | <code>integer</code> | Positive bounded page size. |
| <code>batch?</code> | <code>integer</code> | Positive native crafting batch. |
| <code>include_obsolete?</code> | <code>boolean</code> | Boolean flag for include obsolete. |
| <code>known?</code> | <code>boolean</code> | Boolean flag for known. |
| <code>craftable?</code> | <code>boolean</code> | Boolean flag for craftable. |
| <code>skill?</code> | <code>GameId</code> | GameId&lt;skill&gt; |
| <code>result?</code> | <code>GameId</code> | GameId&lt;item&gt; |
| <code>flag?</code> | <code>string</code> | String or ID for flag. |

### CcbRecipesApi

<!-- ccb-lua-class:CcbRecipesApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:19783</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19783)

Data structure for ccb recipes api.

### CcbRegistryApi

<!-- ccb-lua-class:CcbRegistryApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:20863</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20863)

Data structure for ccb registry api.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>definitions</code> | <code>CcbRegistryDefinitionsApi</code> | Configuration field for definitions. |

**Functions & Methods (5):**

<!-- ccb-lua-function:CcbRegistryApi.get -->
#### `CcbRegistryApi.get(kind, id)` {#ccbregistryapi-get}

Perform the get operation on `CcbRegistryApi`.

- **Parameters**
    - `kind` (`string`, **required**): Value for kind.
    - `id` (`string`, **required**): Value for id.
- **Returns**
    - `CcbRegistryRawSnapshot?`: snapshot

<!-- ccb-lua-function:CcbRegistryApi.kinds -->
#### `CcbRegistryApi.kinds()` {#ccbregistryapi-kinds}

Perform the kinds operation on `CcbRegistryApi`.

- **Parameters**
    - None
- **Returns**
    - `string[]`: Supported raw registry kind names.

<!-- ccb-lua-function:CcbRegistryApi.list -->
#### `CcbRegistryApi.list(kind, options)` {#ccbregistryapi-list}

Perform the list operation on `CcbRegistryApi`.

- **Parameters**
    - `kind` (`string`, **required**): Value for kind.
    - `options` (`CcbRegistryQuery`, optional): Value for options.
- **Returns**
    - `table`: page Item entries include `book_skill` when `details` is true and the book teaches a skill.

<!-- ccb-lua-function:CcbRegistryApi.monster_default_faction -->
#### `CcbRegistryApi.monster_default_faction(id)` {#ccbregistryapi-monster_default_faction}

Read the native monster definition's default faction as raw text. Unknown IDs retain the native factory diagnostic and fallback definition.

- **Parameters**
    - `id` (`string`, **required**): Raw monster ID, including empty, NUL-containing and long names; no snapshot ID validation.
- **Returns**
    - `string`: faction Native default faction ID text.

<!-- ccb-lua-function:CcbRegistryApi.revision -->
#### `CcbRegistryApi.revision()` {#ccbregistryapi-revision}

Perform the revision operation on `CcbRegistryApi`.

- **Parameters**
    - None
- **Returns**
    - `integer`: Monotonic registry revision counter.

### CcbRegistryDefinitionsApi

<!-- ccb-lua-class:CcbRegistryDefinitionsApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:20837</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20837)

Data structure for ccb registry definitions api.

**Functions & Methods (6):**

<!-- ccb-lua-function:CcbRegistryDefinitionsApi.describe -->
#### `CcbRegistryDefinitionsApi.describe(kind)` {#ccbregistrydefinitionsapi-describe}

Perform the describe operation on `CcbRegistryDefinitionsApi`.

- **Parameters**
    - `kind` (`string`, **required**): Supported typed GameId definition kind.
- **Returns**
    - `table`: Detached descriptor for the definition kind.

<!-- ccb-lua-function:CcbRegistryDefinitionsApi.exists -->
#### `CcbRegistryDefinitionsApi.exists(id)` {#ccbregistrydefinitionsapi-exists}

Perform the exists operation on `CcbRegistryDefinitionsApi`.

- **Parameters**
    - `id` (`GameId`, **required**): Value for id.
- **Returns**
    - `boolean`

<!-- ccb-lua-function:CcbRegistryDefinitionsApi.get -->
#### `CcbRegistryDefinitionsApi.get(id)` {#ccbregistrydefinitionsapi-get}

Perform the get operation on `CcbRegistryDefinitionsApi`.

- **Parameters**
    - `id` (`GameId`, **required**): Value for id.
- **Returns**
    - `CcbRegistryTypedSnapshot?`: snapshot

<!-- ccb-lua-function:CcbRegistryDefinitionsApi.kinds -->
#### `CcbRegistryDefinitionsApi.kinds()` {#ccbregistrydefinitionsapi-kinds}

Perform the kinds operation on `CcbRegistryDefinitionsApi`.

- **Parameters**
    - None
- **Returns**
    - `string[]`: Supported typed GameId definition kinds.

<!-- ccb-lua-function:CcbRegistryDefinitionsApi.list -->
#### `CcbRegistryDefinitionsApi.list(kind, options)` {#ccbregistrydefinitionsapi-list}

Perform the list operation on `CcbRegistryDefinitionsApi`.

- **Parameters**
    - `kind` (`string`, **required**): Value for kind.
    - `options` (`CcbRegistryQuery`, optional): Value for options.
- **Returns**
    - `table`: page Item entries include `book_skill` when `details` is true and the book teaches a skill.

<!-- ccb-lua-function:CcbRegistryDefinitionsApi.revision -->
#### `CcbRegistryDefinitionsApi.revision()` {#ccbregistrydefinitionsapi-revision}

Perform the revision operation on `CcbRegistryDefinitionsApi`.

- **Parameters**
    - None
- **Returns**
    - `integer`: Monotonic registry revision counter.

### CcbRegistryQuery

<!-- ccb-lua-class:CcbRegistryQuery -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:20816</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20816)

Data structure for ccb registry query.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | Numeric value for offset. |
| <code>limit?</code> | <code>integer</code> | Numeric value for limit. |
| <code>query?</code> | <code>string</code> | String or ID for query. |
| <code>details?</code> | <code>boolean</code> | Boolean flag for details. |
| <code>order?</code> | <code>&quot;id&quot;&#124;&quot;native&quot;</code> | Default id; native retains registry enumeration order before filtering and pagination. |

### CcbRegistryRawSnapshot

<!-- ccb-lua-class:CcbRegistryRawSnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:20828</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20828) · **Inherits:** [<code>CcbRegistrySnapshot</code>](#ccbregistrysnapshot)

Data structure for ccb registry raw snapshot.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |

### CcbRegistrySnapshot

<!-- ccb-lua-class:CcbRegistrySnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:20823</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20823)

Data structure for ccb registry snapshot.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>kind</code> | <code>string</code> | String or ID for kind. |
| <code>name?</code> | <code>string</code> | String or ID for name. |
| <code>book_skill?</code> | <code>string</code> | Raw skill ID, present only for books that teach a skill. |

### CcbRegistryTypedSnapshot

<!-- ccb-lua-class:CcbRegistryTypedSnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:20831</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20831) · **Inherits:** [<code>CcbRegistrySnapshot</code>](#ccbregistrysnapshot)

Data structure for ccb registry typed snapshot.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>GameId</code> | Typed game ID for id. |
| <code>value</code> | <code>string</code> | String or ID for value. |
| <code>valid</code> | <code>true</code> | Configuration field for valid. |
| <code>detail_level</code> | <code>&quot;snapshot&quot;&#124;&quot;identity&quot;</code> | Configuration field for detail level. |

### CcbRelocationApi

<!-- ccb-lua-class:CcbRelocationApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15364</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15364)

Data structure for ccb relocation api.

**Functions & Methods (12):**

<!-- ccb-lua-function:CcbRelocationApi.clear_dimension -->
#### `CcbRelocationApi.clear_dimension(dimension)` {#ccbrelocationapi-clear_dimension}

Perform the clear dimension operation on `CcbRelocationApi`.

- **Parameters**
    - `dimension` (`string`, **required**): Dimension identifier whose saved data should be cleared.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbRelocationApi.item_at -->
#### `CcbRelocationApi.item_at(item, position)` {#ccbrelocationapi-item_at}

Move one top-level loaded map item, including contents and linked-item offsets. Preserves separate stacks and retains the source if placement is rejected.

- **Parameters**
    - `item` (`GameHandle`, **required**): Exact live top-level map Item handle.
    - `position` (`TripointCoord`, **required**): Explicit absolute map-square destination; distant destinations load a temporary map.
- **Returns**
    - `CcbResult`: result value is CcbItemRelocationValue.

<!-- ccb-lua-function:CcbRelocationApi.local_at -->
#### `CcbRelocationApi.local_at(position)` {#ccbrelocationapi-local_at}

Perform the local at operation on `CcbRelocationApi`.

- **Parameters**
    - `position` (`TripointCoord`, **required**): Absolute map-square position to recenter local reality bubble at.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbRelocationApi.move -->
#### `CcbRelocationApi.move(entity, target, options)` {#ccbrelocationapi-move}

Perform the move operation on `CcbRelocationApi`.

- **Parameters**
    - `entity` (`GameHandle`, **required**): Exact live Monster, Avatar, NPC, or Vehicle GameHandle; generic Character and other unsupported subtypes return `unsupported`.
    - `target` (`MapTileToken`, **required**): Exact token for the target map square; raw coordinates and implicit/fallback target lookup are unsupported.
    - `options` (`CcbRelocationMoveOptions`, optional): Optional strict-only policy; omitted means strict mode. No force or fallback policy is supported.
- **Returns**
    - `CcbRelocationMoveResult`: result `value` is a CcbRelocationMoveValue; failures return the typed error envelope.

<!-- ccb-lua-function:CcbRelocationApi.set_position -->
#### `CcbRelocationApi.set_position(creature, position)` {#ccbrelocationapi-set_position}

Set a live Creature's absolute map-square position directly via native `setpos`.

- **Parameters**
    - `creature` (`GameHandle`, **required**): Exact live Creature handle.
    - `position` (`TripointCoord`, **required**): Absolute map-square destination.
- **Returns**
    - `CcbResult`: result `value` is the updated TripointCoord position.

<!-- ccb-lua-function:CcbRelocationApi.teleport_avatar -->
#### `CcbRelocationApi.teleport_avatar(avatar, position, options)` {#ccbrelocationapi-teleport_avatar}

Perform the teleport avatar operation on `CcbRelocationApi`.

- **Parameters**
    - `avatar` (`GameHandle`, **required**): Exact live Avatar handle; NPCs, Monsters, generic Characters, Vehicles, Items, and Zones are unsupported.
    - `position` (`TripointCoord`, **required**): Absolute map-square target; local, relative, and overmap coordinates are rejected.
    - `options` (`CcbAvatarTeleportOptions`, optional): Optional native `force`/`force_safe` policy; omitted means both false.
- **Returns**
    - `CcbAvatarTeleportResult`: result Uses native `teleport_to_point` with safe=true, no teleglow, and no internal messages. It may load/recenter the active map; requires an active Platform write callback.

<!-- ccb-lua-function:CcbRelocationApi.teleport_character -->
#### `CcbRelocationApi.teleport_character(character, position, options)` {#ccbrelocationapi-teleport_character}

Use native safe teleport rules for the exact Avatar or NPC, including force policies and linked-item translation on acceptance. Native target loading/recentering rules are retained. No teleglow or internal success/failure messages are added.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Avatar or NPC; other subtypes return unsupported.
    - `position` (`TripointCoord`, **required**): Absolute map-square destination within native map-load coordinate bounds.
    - `options` (`CcbCharacterTeleportOptions`, optional): Value for options.
- **Returns**
    - `CcbCharacterTeleportResult`

<!-- ccb-lua-function:CcbRelocationApi.teleport_creature -->
#### `CcbRelocationApi.teleport_creature(creature, position, options)` {#ccbrelocationapi-teleport_creature}

Use the native teleport policy for a live Creature, including monsters.

- **Parameters**
    - `creature` (`GameHandle`, **required**): Exact live Creature handle.
    - `position` (`TripointCoord`, **required**): Absolute map-square destination.
    - `options` (`CcbAvatarTeleportOptions`, optional): Value for options.
- **Returns**
    - `CcbCreatureTeleportResult`: result

<!-- ccb-lua-function:CcbRelocationApi.teleport_deceased_avatar -->
#### `CcbRelocationApi.teleport_deceased_avatar(position, options)` {#ccbrelocationapi-teleport_deceased_avatar}

Move the deceased avatar during the final avatar_death callback before native death camera and corpse placement. Does not grant a live handle or change death state.

- **Parameters**
    - `position` (`TripointCoord`, **required**): Absolute map-square destination.
    - `options` (`CcbAvatarTeleportOptions`, optional): Value for options.
- **Returns**
    - `boolean`: accepted Native teleport result.

<!-- ccb-lua-function:CcbRelocationApi.teleport_item -->
#### `CcbRelocationApi.teleport_item(item, position)` {#ccbrelocationapi-teleport_item}

Teleport one top-level loaded map item through native add_item_or_charges semantics. Merges charge stacks and always removes the source after the placement attempt, including native destination rejection. Contents and linked-item offsets move together. A remote result does not fabricate a live destination handle.

- **Parameters**
    - `item` (`GameHandle`, **required**): Exact live top-level map Item handle.
    - `position` (`TripointCoord`, **required**): Explicit absolute map-square destination.
- **Returns**
    - `CcbResult`: result value is CcbItemRelocationValue; inspect accepted and source_removed separately.

<!-- ccb-lua-function:CcbRelocationApi.travel_to_dimension -->
#### `CcbRelocationApi.travel_to_dimension(dimension, options)` {#ccbrelocationapi-travel_to_dimension}

Perform the travel to dimension operation on `CcbRelocationApi`.

- **Parameters**
    - `dimension` (`string`, **required**): Registered dimension id.
    - `options` (`CcbRelocationDimensionTravelOptions`, optional): Optional Avatar-centered NPC/item/vehicle selection options.
- **Returns**
    - `CcbRelocationDimensionTravelResult`: result Requires an active map and a write callback; malformed options raise a Lua error. This operation may load/save worlds and change the active dimension.

<!-- ccb-lua-function:CcbRelocationApi.travel_to_omt -->
#### `CcbRelocationApi.travel_to_omt(avatar, target, options)` {#ccbrelocationapi-travel_to_omt}

Perform the travel to omt operation on `CcbRelocationApi`.

- **Parameters**
    - `avatar` (`GameHandle`, **required**): Exact live Avatar handle; generic Character and other GameHandle subtypes are unsupported.
    - `target` (`OvermapTileToken`, **required**): Exact absolute OMT target token; the operation is expected to shift/load the active map as needed.
    - `options` (`CcbRelocationMoveOptions`, optional): Optional strict-only policy; omitted means strict mode. No force or fallback policy is supported.
- **Returns**
    - `CcbRelocationMoveResult`: result `value` is a CcbRelocationMoveValue; failures return the typed error envelope.

### CcbRelocationDimensionTravelOptions

<!-- ccb-lua-class:CcbRelocationDimensionTravelOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15327</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15327)

Data structure for ccb relocation dimension travel options.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>npc_travel_radius?</code> | <code>integer</code> | Radius from the Avatar for NPC selection, in 0..60; 0 selects none. |
| <code>npc_travel_filter?</code> | <code>&#x27;all&#x27;&#124;&#x27;follower&#x27;&#124;&#x27;enemy&#x27;&#124;&#x27;none&#x27;</code> | NPC selection predicate; default is `all`. |
| <code>item_travel_radius?</code> | <code>integer</code> | Radius from the Avatar for item selection, in -1..60; -1 disables item travel. |
| <code>take_vehicle?</code> | <code>boolean</code> | Include the vehicle at the Avatar's current tile; absence returns `no_vehicle`. |

### CcbRelocationDimensionTravelResult

<!-- ccb-lua-class:CcbRelocationDimensionTravelResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15343</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15343) · **Inherits:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

Data structure for ccb relocation dimension travel result.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>value?</code> | <code>CcbRelocationDimensionTravelValue</code> | Present for valid dimensions, including already-there no-ops. |
| <code>error?</code> | <code>CcbPlatformResultError</code> | Present when the dimension id is invalid or a requested vehicle is missing; malformed options raise a Lua error. |

### CcbRelocationDimensionTravelValue

<!-- ccb-lua-class:CcbRelocationDimensionTravelValue -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15333</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15333)

Data structure for ccb relocation dimension travel value.

**Fields (8):**

| Field | Type | Description |
| --- | --- | --- |
| <code>accepted</code> | <code>boolean</code> | Native game transition result. |
| <code>changed</code> | <code>boolean</code> | True when the active dimension changed. |
| <code>before</code> | <code>string</code> | Previous active dimension id. |
| <code>after</code> | <code>string</code> | Current active dimension id. |
| <code>npc_travellers?</code> | <code>integer</code> | Number of NPC handles selected for travel; absent when already in the requested dimension. |
| <code>items?</code> | <code>integer</code> | Number of item handles selected for travel; absent when already in the requested dimension. |
| <code>vehicle?</code> | <code>boolean</code> | Whether a vehicle was selected for travel; absent when already in the requested dimension. |
| <code>reason?</code> | <code>string</code> | Present as `already_there` when the requested dimension is already active. |

### CcbRelocationMoveOptions

<!-- ccb-lua-class:CcbRelocationMoveOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15313</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15313)

Data structure for ccb relocation move options.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>strict?</code> | <code>true</code> | Strict mode; when supplied it must be `true`. This is the only accepted option; force and fallback policies are unsupported. |

### CcbRelocationMoveResult

<!-- ccb-lua-class:CcbRelocationMoveResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15323</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15323) · **Inherits:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

Data structure for ccb relocation move result.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>value?</code> | <code>CcbRelocationMoveValue</code> | Present only when the typed relocation succeeds. |
| <code>error?</code> | <code>CcbPlatformResultError</code> | Present when the exact handle, target token, or strict relocation precondition is rejected. |

### CcbRelocationMoveValue

<!-- ccb-lua-class:CcbRelocationMoveValue -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15316</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15316)

Data structure for ccb relocation move value.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>changed</code> | <code>boolean</code> | True after a committed move; false for a same-tile no-op. |
| <code>scope</code> | <code>&#x27;monster&#x27;&#124;&#x27;avatar&#x27;&#124;&#x27;npc&#x27;&#124;&#x27;vehicle&#x27;</code> | Current result scope; only exact Monster, Avatar, NPC, or Vehicle subtypes are supported. |
| <code>handle</code> | <code>GameHandle</code> | Current exact Monster, Avatar, NPC, or Vehicle handle after the no-op or committed move. VehiclePart handles and their identity remain valid across this move. |
| <code>position</code> | <code>TripointCoord</code> | Current absolute map-square position. |
| <code>overmap_terrain</code> | <code>TripointCoord</code> | Absolute overmap-terrain position derived from the current map-square position. |

### CcbRequirementQueryOptions

<!-- ccb-lua-class:CcbRequirementQueryOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:19778</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19778)

Data structure for ccb requirement query options.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | Non-negative bounded page offset. |
| <code>limit?</code> | <code>integer</code> | Positive bounded page size. |
| <code>batch?</code> | <code>integer</code> | Positive native crafting batch. |

### CcbRequirementsApi

<!-- ccb-lua-class:CcbRequirementsApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:19806</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19806)

Data structure for ccb requirements api.

**Functions & Methods (4):**

<!-- ccb-lua-function:CcbRequirementsApi.for_recipe -->
#### `CcbRequirementsApi.for_recipe(character, id, batch)` {#ccbrequirementsapi-for_recipe}

Perform the for recipe operation on `CcbRequirementsApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character used for inventory/skill availability.
    - `id` (`GameId`, **required**): GameId&lt;recipe&gt;
    - `batch` (`integer`, optional): Value for batch.
- **Returns**
    - `CcbResult`: result `value` is a detached requirement snapshot.

<!-- ccb-lua-function:CcbRequirementsApi.get -->
#### `CcbRequirementsApi.get(character, id, batch)` {#ccbrequirementsapi-get}

Perform the get operation on `CcbRequirementsApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character used for inventory/skill availability.
    - `id` (`string`, **required**): Value for id.
    - `batch` (`integer`, optional): Value for batch.
- **Returns**
    - `CcbResult`: result `value` is a detached requirement snapshot or nil.

<!-- ccb-lua-function:CcbRequirementsApi.limits -->
#### `CcbRequirementsApi.limits()` {#ccbrequirementsapi-limits}

Perform the limits operation on `CcbRequirementsApi`.

- **Parameters**
    - None
- **Returns**
    - `table`: Bounded requirement query limits.

<!-- ccb-lua-function:CcbRequirementsApi.list -->
#### `CcbRequirementsApi.list(character, options)` {#ccbrequirementsapi-list}

Perform the list operation on `CcbRequirementsApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character used for inventory/skill availability.
    - `options` (`CcbRequirementQueryOptions`, optional): Value for options.
- **Returns**
    - `CcbResult`: result `value` is a bounded requirement page.

### CcbSafetyApi

<!-- ccb-lua-class:CcbSafetyApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:16335</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16335)

Data structure for ccb safety api.

**Functions & Methods (1):**

<!-- ccb-lua-function:CcbSafetyApi.snapshot -->
#### `CcbSafetyApi.snapshot()` {#ccbsafetyapi-snapshot}

Perform the snapshot operation on `CcbSafetyApi`.

- **Parameters**
    - None
- **Returns**
    - `table`: Detached safe-mode and danger-state snapshot.

### CcbSellingOffer

<!-- ccb-lua-class:CcbSellingOffer -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:18659</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18659)

Data structure for ccb selling offer.

**Fields (7):**

| Field | Type | Description |
| --- | --- | --- |
| <code>source_holder</code> | <code>CcbTradeQuoteHolder</code> | Exact source including container and pocket for nested Items; usable as quote line source_holder. |
| <code>item</code> | <code>GameHandle</code> | Exact live offered Item. |
| <code>item_name</code> | <code>string</code> | Complete native tname at query time, for translated offer messages. |
| <code>quantity</code> | <code>integer</code> | Whole Item quantity for exact transfers: all charges for charge-counted Items, otherwise one. Native offer count/charges fields below describe pricing, not the transfer quantity. |
| <code>price</code> | <code>number</code> | Native NPC selling-offer valuation; not a locked settlement quote. |
| <code>count</code> | <code>integer</code> | Native offer count. |
| <code>charges</code> | <code>integer</code> | Native offer charges. |

### CcbSerdeApi

<!-- ccb-lua-class:CcbSerdeApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:16341</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16341)

Data structure for ccb serde api.

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>format</code> | <code>string</code> | Serialization format identifier (`'ccb_lua_value'`). |
| <code>version</code> | <code>integer</code> | Serialization format version. |
| <code>max_bytes</code> | <code>integer</code> | Maximum serialized document size in bytes. |
| <code>max_depth</code> | <code>integer</code> | Maximum table nesting depth. |
| <code>max_nodes</code> | <code>integer</code> | Maximum total serialized value nodes. |
| <code>max_table_entries</code> | <code>integer</code> | Maximum entries in one serialized table. |

**Functions & Methods (3):**

<!-- ccb-lua-function:CcbSerdeApi.decode -->
#### `CcbSerdeApi.decode(input)` {#ccbserdeapi-decode}

Perform the decode operation on `CcbSerdeApi`.

- **Parameters**
    - `input` (`string`, **required**): Serialized document produced by `services.serde.encode`.
- **Returns**
    - `CcbLuaValue`: Decoded Lua/Platform value.

<!-- ccb-lua-function:CcbSerdeApi.encode -->
#### `CcbSerdeApi.encode(value)` {#ccbserdeapi-encode}

Perform the encode operation on `CcbSerdeApi`.

- **Parameters**
    - `value` (`CcbLuaValue`, **required**): Detached Lua/Platform value to serialize.
- **Returns**
    - `string`: Deterministic serialized representation.

<!-- ccb-lua-function:CcbSerdeApi.types -->
#### `CcbSerdeApi.types()` {#ccbserdeapi-types}

Perform the types operation on `CcbSerdeApi`.

- **Parameters**
    - None
- **Returns**
    - `string[]`: Supported serializable Platform value type names.

### CcbSkillPracticeOptions

<!-- ccb-lua-class:CcbSkillPracticeOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:18960</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18960)

Data structure for ccb skill practice options.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>cap?</code> | <code>integer</code> | Optional skill level cap for practice. |
| <code>practical?</code> | <code>boolean</code> | Whether to train practical level. |
| <code>allow_multilevel?</code> | <code>boolean</code> | Allow multiple level-ups in one call. |
| <code>exercise_percent?</code> | <code>integer</code> | Explicit exercise percentage. |
| <code>exercise_raw?</code> | <code>integer</code> | Explicit raw exercise points. |

### CcbSkillQueryOptions

<!-- ccb-lua-class:CcbSkillQueryOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:18953</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18953)

Data structure for ccb skill query options.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | Non-negative page offset. |
| <code>limit?</code> | <code>integer</code> | Bounded page limit. |
| <code>query?</code> | <code>string</code> | Optional substring filter. |
| <code>include_obsolete?</code> | <code>boolean</code> | Include obsolete skills. |
| <code>include_contextual?</code> | <code>boolean</code> | Include contextual skills. |

### CcbSkillSetOptions

<!-- ccb-lua-class:CcbSkillSetOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:18947</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18947)

Data structure for ccb skill set options.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>practical?</code> | <code>integer</code> | Requested practical level in 0..10. |
| <code>knowledge?</code> | <code>integer</code> | Requested theoretical level in 0..10, at least the practical level. |
| <code>exercise_percent?</code> | <code>integer</code> | Practical exercise percent in 0..99. Mutually exclusive with exercise_raw. |
| <code>exercise_raw?</code> | <code>integer</code> | Native signed-int practical exercise points. Applies native level rollover without training or focus modifiers. |

### CcbSkillState

<!-- ccb-lua-class:CcbSkillState -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:18940</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18940)

Data structure for ccb skill state.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>practical</code> | <code>integer</code> | Native practical skill level. |
| <code>practical_effective</code> | <code>integer</code> | Effective level including native modifiers. |
| <code>practical_exercise_percent</code> | <code>integer</code> | Practical exercise as a percentage. |
| <code>practical_exercise_raw</code> | <code>integer</code> | Native practical exercise points. |
| <code>knowledge</code> | <code>integer</code> | Native theoretical skill level. |

### CcbSkillsApi

<!-- ccb-lua-class:CcbSkillsApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:18967</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18967)

Data structure for ccb skills api.

**Functions & Methods (10):**

<!-- ccb-lua-function:CcbSkillsApi.definition -->
#### `CcbSkillsApi.definition(id)` {#ccbskillsapi-definition}

Perform the definition operation on `CcbSkillsApi`.

- **Parameters**
    - `id` (`GameId`, **required**): GameId&lt;skill&gt;.
- **Returns**
    - `table`: Detached skill definition snapshot.

<!-- ccb-lua-function:CcbSkillsApi.definitions -->
#### `CcbSkillsApi.definitions(options)` {#ccbskillsapi-definitions}

Perform the definitions operation on `CcbSkillsApi`.

- **Parameters**
    - `options` (`CcbSkillQueryOptions`, optional): Value for options.
- **Returns**
    - `table`: Detached bounded page of registered skill definitions.

<!-- ccb-lua-function:CcbSkillsApi.get -->
#### `CcbSkillsApi.get(character, id)` {#ccbskillsapi-get}

Perform the get operation on `CcbSkillsApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character.
    - `id` (`GameId`, **required**): GameId&lt;skill&gt;.
- **Returns**
    - `CcbResult`: result value is a detached CcbSkillState.

<!-- ccb-lua-function:CcbSkillsApi.level -->
#### `CcbSkillsApi.level(character, id)` {#ccbskillsapi-level}

Return the Character's effective skill level for an exact live Character handle. The raw ID is passed to the native getter without registry validation or an extra byte limit; unregistered IDs retain native zero-base-level and modifier behavior.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character handle; never inferred from the avatar.
    - `id` (`string`, **required**): Raw skill ID text; empty, embedded NUL and long strings follow native ID lookup.
- **Returns**
    - `CcbResult`: result `value` is the effective numeric level from Character:get_skill_level.

<!-- ccb-lua-function:CcbSkillsApi.list -->
#### `CcbSkillsApi.list(character, options)` {#ccbskillsapi-list}

Perform the list operation on `CcbSkillsApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character.
    - `options` (`CcbSkillQueryOptions`, optional): Value for options.
- **Returns**
    - `CcbResult`: result `value` is a bounded page of detached CcbSkillState entries.

<!-- ccb-lua-function:CcbSkillsApi.offered -->
#### `CcbSkillsApi.offered(teacher, student)` {#ccbskillsapi-offered}

Skills the teacher can teach this student, using the student's knowledge level.

- **Parameters**
    - `teacher` (`GameHandle`, **required**): Character handle.
    - `student` (`GameHandle`, **required**): Character handle; never inferred from the avatar.
- **Returns**
    - `CcbResult`: result `value` is CcbOfferedSkills; stale handles return an error.

<!-- ccb-lua-function:CcbSkillsApi.practice -->
#### `CcbSkillsApi.practice(character, id, amount, options)` {#ccbskillsapi-practice}

Perform the practice operation on `CcbSkillsApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character.
    - `id` (`GameId`, **required**): GameId&lt;skill&gt;.
    - `amount` (`integer`, **required**): Practice amount.
    - `options` (`CcbSkillPracticeOptions`, optional): Value for options.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbSkillsApi.set -->
#### `CcbSkillsApi.set(character, id, adjustments)` {#ccbskillsapi-set}

Perform the set operation on `CcbSkillsApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character.
    - `id` (`GameId`, **required**): GameId&lt;skill&gt;.
    - `adjustments` (`CcbSkillSetOptions`, **required**): Value for adjustments.
- **Returns**
    - `CcbResult`: result value contains before and after CcbSkillState snapshots.

<!-- ccb-lua-function:CcbSkillsApi.set_level -->
#### `CcbSkillsApi.set_level(character, id, level)` {#ccbskillsapi-set_level}

Assign through native Character::set_skill_level, including its practical/theory bookkeeping and native clamping.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character.
    - `id` (`GameId`, **required**): GameId&lt;skill&gt;.
    - `level` (`integer`, **required**): Native signed-int level; no additional Platform level cap.
- **Returns**
    - `CcbResult`: result value is the resulting effective skill level.

<!-- ccb-lua-function:CcbSkillsApi.set_training -->
#### `CcbSkillsApi.set_training(character, id, training)` {#ccbskillsapi-set_training}

Perform the set training operation on `CcbSkillsApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character.
    - `id` (`GameId`, **required**): GameId&lt;skill&gt;.
    - `training` (`boolean`, **required**): Whether skill training is enabled.
- **Returns**
    - `CcbResult`

### CcbSoundAmbientOptions

<!-- ccb-lua-class:CcbSoundAmbientOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:7706</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7706)

Data structure for ccb sound ambient options.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>channel?</code> | <code>string</code> | Ambient channel id from `services.sound.channels()`. |
| <code>fade_in_ms?</code> | <code>integer</code> | Fade-in duration in milliseconds. |
| <code>pitch?</code> | <code>number</code> | Playback pitch multiplier. |
| <code>loops?</code> | <code>integer</code> | Loop count. |

### CcbSoundPlayOptions

<!-- ccb-lua-class:CcbSoundPlayOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:7701</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7701)

Data structure for ccb sound play options.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>angle_degrees?</code> | <code>number</code> | Optional playback angle in degrees. |
| <code>pitch_min?</code> | <code>number</code> | Minimum random pitch multiplier. |
| <code>pitch_max?</code> | <code>number</code> | Maximum random pitch multiplier. |

### CcbSpaceApi

<!-- ccb-lua-class:CcbSpaceApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:22312</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L22312)

Data structure for ccb space api.

**Functions & Methods (9):**

<!-- ccb-lua-function:CcbSpaceApi.line_of_sight -->
#### `CcbSpaceApi.line_of_sight(from, to)` {#ccbspaceapi-line_of_sight}

Test a simultaneous line segment against Earth and Moon.

- **Parameters**
    - `from` (`CcbSpaceState`, **required**): Value for from.
    - `to` (`CcbSpaceState`, **required**): Value for to.
- **Returns**
    - `CcbSpaceSightline`

<!-- ccb-lua-function:CcbSpaceApi.moon_ephemeris -->
#### `CcbSpaceApi.moon_ephemeris(time_s)` {#ccbspaceapi-moon_ephemeris}

Return the geocentric Moon state from a fixed, offline gameplay ephemeris.

- **Parameters**
    - `time_s` (`number`, **required**): Value for time s.
- **Returns**
    - `CcbSpaceState`

<!-- ccb-lua-function:CcbSpaceApi.next_pass -->
#### `CcbSpaceApi.next_pass(elements, site, begin_s, end_s, minimum_elevation_deg)` {#ccbspaceapi-next_pass}

Find the first sampled above-mask window. Very short grazing passes can be missed; long searches may require smaller intervals.

- **Parameters**
    - `elements` (`CcbSpaceOrbit`, **required**): Value for elements.
    - `site` (`CcbSpaceObserver`, **required**): Value for site.
    - `begin_s` (`number`, **required**): Value for begin s.
    - `end_s` (`number`, **required**): Value for end s.
    - `minimum_elevation_deg` (`number`, optional): 0 inclusive through 90 exclusive. Defaults to zero.
- **Returns**
    - `CcbSpacePass?`

<!-- ccb-lua-function:CcbSpaceApi.observe -->
#### `CcbSpaceApi.observe(target, site, minimum_elevation_deg)` {#ccbspaceapi-observe}

Compute topocentric geometry at a rotating spherical Earth station.

- **Parameters**
    - `target` (`CcbSpaceState`, **required**): Value for target.
    - `site` (`CcbSpaceObserver`, **required**): Value for site.
    - `minimum_elevation_deg` (`number`, optional): 0 inclusive through 90 exclusive. Defaults to zero.
- **Returns**
    - `CcbSpaceObservation`

<!-- ccb-lua-function:CcbSpaceApi.plan_lunar_transfer -->
#### `CcbSpaceApi.plan_lunar_transfer(departure_s, earth_parking_altitude_km, lunar_parking_altitude_km)` {#ccbspaceapi-plan_lunar_transfer}

Plan a coplanar, Hohmann-like coast to lunar influence and estimate capture cost.

- **Parameters**
    - `departure_s` (`number`, **required**): Value for departure s.
    - `earth_parking_altitude_km` (`number`, **required**): 160 through 100000.
    - `lunar_parking_altitude_km` (`number`, **required**): 20 through 20000.
- **Returns**
    - `CcbSpaceLunarTransfer`

<!-- ccb-lua-function:CcbSpaceApi.propagate -->
#### `CcbSpaceApi.propagate(elements, time_s)` {#ccbspaceapi-propagate}

Propagate a bound two-body orbit about Earth or Moon, without perturbations.

- **Parameters**
    - `elements` (`CcbSpaceOrbit`, **required**): Value for elements.
    - `time_s` (`number`, **required**): Value for time s.
- **Returns**
    - `CcbSpaceOrbitalState`

<!-- ccb-lua-function:CcbSpaceApi.radiation -->
#### `CcbSpaceApi.radiation(target, options)` {#ccbspaceapi-radiation}

Estimate gameplay ionizing radiation. The tunable dose rates are not suitable for real exposure assessment.

- **Parameters**
    - `target` (`CcbSpaceState`, **required**): Value for target.
    - `options` (`CcbSpaceRadiationOptions`, optional): Value for options.
- **Returns**
    - `CcbSpaceRadiationSample`

<!-- ccb-lua-function:CcbSpaceApi.recenter -->
#### `CcbSpaceApi.recenter(target, center)` {#ccbspaceapi-recenter}

Translate the origin of both position and velocity without rotating the axes.

- **Parameters**
    - `target` (`CcbSpaceState`, **required**): Value for target.
    - `center` (`CcbSpaceBody`, **required**): Value for center.
- **Returns**
    - `CcbSpaceState`

<!-- ccb-lua-function:CcbSpaceApi.sunlit -->
#### `CcbSpaceApi.sunlit(target, direction_to_sun)` {#ccbspaceapi-sunlit}

Test simplified Earth and Moon shadows using a caller-supplied inertial direction toward the Sun. No penumbra.

- **Parameters**
    - `target` (`CcbSpaceState`, **required**): Value for target.
    - `direction_to_sun` (`CcbSpaceVector`, **required**): Value for direction to sun.
- **Returns**
    - `boolean`

### CcbSpaceLunarTransfer

<!-- ccb-lua-class:CcbSpaceLunarTransfer -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:22289</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L22289)

Data structure for ccb space lunar transfer.

**Fields (9):**

| Field | Type | Description |
| --- | --- | --- |
| <code>earth_leg</code> | <code>CcbSpaceOrbit</code> | Valid as a transfer trajectory only from departure_s to lunar_entry_s. |
| <code>departure_s</code> | <code>number</code> | Numeric value for departure s. |
| <code>lunar_entry_s</code> | <code>number</code> | Time of entry into the simplified lunar sphere of influence. |
| <code>lunar_encounter_s</code> | <code>number</code> | Nominal Moon center intercept used for targeting; not a flight endpoint. |
| <code>departure_delta_v_km_s</code> | <code>number</code> | From the required circular, coplanar parking state. |
| <code>capture_delta_v_km_s</code> | <code>number</code> | Estimated tangential circularization cost, not a solved lunar approach. |
| <code>total_delta_v_km_s</code> | <code>number</code> | Sum of modeled burns; excludes phasing and plane changes. |
| <code>required_parking_state</code> | <code>CcbSpaceState</code> | Configuration field for required parking state. |
| <code>lunar_entry</code> | <code>CcbSpaceState</code> | Moon-centered position and velocity at the end of the modeled trajectory. |

### CcbSpaceObservation

<!-- ccb-lua-class:CcbSpaceObservation -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:22267</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L22267)

Data structure for ccb space observation.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>azimuth_deg</code> | <code>number</code> | Clockwise from north. Indeterminate at zenith or nadir. |
| <code>elevation_deg</code> | <code>number</code> | Above the local horizontal. |
| <code>distance_km</code> | <code>number</code> | Numeric value for distance km. |
| <code>range_rate_km_s</code> | <code>number</code> | Positive when the distance is increasing. |
| <code>visible</code> | <code>boolean</code> | Above the requested geometric elevation mask; not radio reception. |

### CcbSpaceObserver

<!-- ccb-lua-class:CcbSpaceObserver -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:22262</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L22262)

Data structure for ccb space observer.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>latitude_deg</code> | <code>number</code> | Spherical Earth latitude (-90 through 90). |
| <code>longitude_deg</code> | <code>number</code> | East-positive longitude (-180 through 180). |
| <code>altitude_km?</code> | <code>number</code> | 0 through 100 km above the spherical model. Defaults to zero. |

### CcbSpaceOrbit

<!-- ccb-lua-class:CcbSpaceOrbit -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:22240</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L22240)

Data structure for ccb space orbit.

**Fields (8):**

| Field | Type | Description |
| --- | --- | --- |
| <code>center</code> | <code>CcbSpaceBody</code> | Configuration field for center. |
| <code>periapsis_altitude_km</code> | <code>number</code> | Altitude above the spherical reference body. Must be positive. |
| <code>apoapsis_altitude_km</code> | <code>number</code> | Radius limited to 450000 km from Earth or 66100 km from Moon. |
| <code>inclination_deg?</code> | <code>number</code> | 0 through 180. Defaults to zero. |
| <code>ascending_node_deg?</code> | <code>number</code> | 0 through 360. Defaults to zero. |
| <code>argument_of_periapsis_deg?</code> | <code>number</code> | 0 through 360. Defaults to zero. |
| <code>mean_anomaly_deg?</code> | <code>number</code> | 0 through 360. Defaults to zero. |
| <code>epoch_s?</code> | <code>number</code> | Shared simulation seconds. Defaults to zero. |

### CcbSpaceOrbitalState

<!-- ccb-lua-class:CcbSpaceOrbitalState -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:22258</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L22258) · **Inherits:** [<code>CcbSpaceState</code>](#ccbspacestate)

Data structure for ccb space orbital state.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>altitude_km</code> | <code>number</code> | Numeric value for altitude km. |
| <code>period_s</code> | <code>number</code> | Numeric value for period s. |

### CcbSpacePass

<!-- ccb-lua-class:CcbSpacePass -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:22274</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L22274)

Data structure for ccb space pass.

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>rise_s</code> | <code>number</code> | Numeric value for rise s. |
| <code>peak_s</code> | <code>number</code> | Numeric value for peak s. |
| <code>set_s</code> | <code>number</code> | Numeric value for set s. |
| <code>peak_elevation_deg</code> | <code>number</code> | Numeric value for peak elevation deg. |
| <code>clipped_at_start</code> | <code>boolean</code> | Pass is already underway at the start of the query. |
| <code>clipped_at_end</code> | <code>boolean</code> | Pass is still underway at the end of the query. |

### CcbSpaceRadiationOptions

<!-- ccb-lua-class:CcbSpaceRadiationOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:22300</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L22300)

Data structure for ccb space radiation options.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>shield_g_cm2?</code> | <code>number</code> | Effective areal density, 0 through 10000. Defaults to zero. |
| <code>solar_event_strength?</code> | <code>number</code> | Game intensity scale, 0 through 100. Defaults to zero. |
| <code>duration_s?</code> | <code>number</code> | Exposure at the sampled point, 0 through 1e9 seconds. Defaults to zero. |

### CcbSpaceRadiationSample

<!-- ccb-lua-class:CcbSpaceRadiationSample -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:22305</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L22305)

Data structure for ccb space radiation sample.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>galactic_msv_h</code> | <code>number</code> | Numeric value for galactic msv h. |
| <code>trapped_msv_h</code> | <code>number</code> | Numeric value for trapped msv h. |
| <code>solar_msv_h</code> | <code>number</code> | Numeric value for solar msv h. |
| <code>total_msv_h</code> | <code>number</code> | Numeric value for total msv h. |
| <code>dose_msv</code> | <code>number</code> | Sample rate times duration. No along-track integration. |

### CcbSpaceSightline

<!-- ccb-lua-class:CcbSpaceSightline -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:22282</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L22282)

Data structure for ccb space sightline.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>earth_blocked</code> | <code>boolean</code> | Boolean flag for earth blocked. |
| <code>moon_blocked</code> | <code>boolean</code> | Boolean flag for moon blocked. |
| <code>visible</code> | <code>boolean</code> | Neither spherical body blocks the segment. |
| <code>distance_km</code> | <code>number</code> | Numeric value for distance km. |
| <code>light_time_s</code> | <code>number</code> | One-way geometric light time, even if blocked. |

### CcbSpaceState

<!-- ccb-lua-class:CcbSpaceState -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:22251</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L22251)

Parallel inertial axes for both centers. At simulation t=0 the Earth prime meridian lies on +X and north is +Z. This is not J2000 or UTC.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>center</code> | <code>CcbSpaceBody</code> | Configuration field for center. |
| <code>frame</code> | <code>&#x27;simulation_inertial&#x27;</code> | Configuration field for frame. |
| <code>time_s</code> | <code>number</code> | Shared simulation seconds; must be within +/- 1e11. |
| <code>position_km</code> | <code>CcbSpaceVector</code> | Configuration field for position km. |
| <code>velocity_km_s</code> | <code>CcbSpaceVector</code> | Configuration field for velocity km s. |

### CcbSpaceVector

<!-- ccb-lua-class:CcbSpaceVector -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:22235</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L22235)

Data structure for ccb space vector.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>x</code> | <code>number</code> | Numeric value for x. |
| <code>y</code> | <code>number</code> | Numeric value for y. |
| <code>z</code> | <code>number</code> | Numeric value for z. |

### CcbSpawnsApi

<!-- ccb-lua-class:CcbSpawnsApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:20914</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20914)

Data structure for ccb spawns api.

**Functions & Methods (9):**

<!-- ccb-lua-function:CcbSpawnsApi.choose_monster_from_group -->
#### `CcbSpawnsApi.choose_monster_from_group(group)` {#ccbspawnsapi-choose_monster_from_group}

Select one monster using the native group weights and RNG.

- **Parameters**
    - `group` (`GameId`, **required**): GameId&lt;monster_group&gt;.
- **Returns**
    - `GameId`: monster GameId&lt;monster&gt;.

<!-- ccb-lua-function:CcbSpawnsApi.group_members -->
#### `CcbSpawnsApi.group_members(monster_group)` {#ccbspawnsapi-group_members}

Return detached candidate members of a registered monster group.

- **Parameters**
    - `monster_group` (`GameId`, **required**): GameId&lt;monster_group&gt;.
- **Returns**
    - `table[]`

<!-- ccb-lua-function:CcbSpawnsApi.hallucination -->
#### `CcbSpawnsApi.hallucination(position, options)` {#ccbspawnsapi-hallucination}

Perform the hallucination operation on `CcbSpawnsApi`.

- **Parameters**
    - `position` (`TripointCoord`, **required**): Loaded absolute map-square center.
    - `options` (`CcbHallucinationSpawnOptions`, optional): Value for options.
- **Returns**
    - `CcbResult`: result Value contains spawned, handle, kind, and position.

<!-- ccb-lua-function:CcbSpawnsApi.hostile_hallucination -->
#### `CcbSpawnsApi.hostile_hallucination(position, target_range, lifespan)` {#ccbspawnsapi-hostile_hallucination}

Choose a loaded hostile monster near the avatar and place a hallucination of its type near position. One candidate uses no selection draw. Placement uses native randomized searches 1..10 tiles from position.

- **Parameters**
    - `position` (`TripointCoord`, **required**): Loaded absolute map-square center.
    - `target_range` (`integer`, **required**): Maximum native distance from the avatar when selecting candidates.
    - `lifespan` (`TimeDuration`, **required**): Native lifetime within 0 turns..10000 days; zero uses native defaults.
- **Returns**
    - `boolean`: spawned True when a hallucination was placed.

<!-- ccb-lua-function:CcbSpawnsApi.monster -->
#### `CcbSpawnsApi.monster(monster_type, position, radius, upgrade)` {#ccbspawnsapi-monster}

Perform the monster operation on `CcbSpawnsApi`.

- **Parameters**
    - `monster_type` (`GameId`, **required**): Monster definition ID.
    - `position` (`TripointCoord`, **required**): Loaded absolute map-square coordinate.
    - `radius` (`integer`, optional): Search radius 0..60, default 0; center first, then nearest available ring.
    - `upgrade` (`boolean`, optional): Apply native monster upgrade after placement; defaults to true.
- **Returns**
    - `CcbResult`: result Value contains handle, monster, position and hallucination; blocked when no position exists.

<!-- ccb-lua-function:CcbSpawnsApi.monster_configured -->
#### `CcbSpawnsApi.monster_configured(monster_type, position, options)` {#ccbspawnsapi-monster_configured}

Perform the monster configured operation on `CcbSpawnsApi`.

- **Parameters**
    - `monster_type` (`GameId`, **required**): GameId&lt;monster&gt;.
    - `position` (`TripointCoord`, **required**): Loaded absolute map-square center.
    - `options` (`CcbMonsterSpawnOptions`, optional): Value for options.
- **Returns**
    - `CcbResult`: result Value contains handle, monster, position and hallucination.

<!-- ccb-lua-function:CcbSpawnsApi.monster_from_group -->
#### `CcbSpawnsApi.monster_from_group(monster_group, position, options)` {#ccbspawnsapi-monster_from_group}

Perform the monster from group operation on `CcbSpawnsApi`.

- **Parameters**
    - `monster_group` (`GameId`, **required**): GameId&lt;monster_group&gt;.
    - `position` (`TripointCoord`, **required**): Loaded absolute map-square center.
    - `options` (`CcbMonsterSpawnOptions`, optional): Value for options.
- **Returns**
    - `CcbResult`: result Value contains handle, monster, position and hallucination.

<!-- ccb-lua-function:CcbSpawnsApi.npc -->
#### `CcbSpawnsApi.npc(template, position, options)` {#ccbspawnsapi-npc}

Spawn one native NPC from its template. Compose loops in Lua to create groups.

- **Parameters**
    - `template` (`GameId`, **required**): GameId&lt;npc_template&gt;.
    - `position` (`TripointCoord`, **required**): Loaded absolute map-square placement center.
    - `options` (`CcbNpcSpawnOptions`, optional): Value for options.
- **Returns**
    - `CcbResult`: result Value contains handle, template, id, unique_id, position and hallucination. tracked/visible follow the native default creature tracker and active Avatar vision. Expected placement failures use blocked, spawn_rejected or spawn_unavailable.

<!-- ccb-lua-function:CcbSpawnsApi.population -->
#### `CcbSpawnsApi.population(monster_type, position, options)` {#ccbspawnsapi-population}

Place a population through native randomized nearby-position searches. The native Monster prototype is prepared before the attempts; no additional upgrade pass runs. Counts/visibility follow the native loaded creature tracker, including hallucination tracking behavior. Blocked attempts are not errors and do not draw a lifespan.

- **Parameters**
    - `monster_type` (`GameId`, **required**): GameId&lt;monster&gt; for one prototype, or GameId&lt;monster_group&gt; to draw and prepare a new member before each placement attempt.
    - `position` (`TripointCoord`, **required**): Loaded absolute map-square center.
    - `options` (`CcbMonsterPopulationOptions`, optional): Value for options.
- **Returns**
    - `CcbResult`: result value contains native tracked spawned and visible counts.

### CcbSpellCastingAdjustmentOptions

<!-- ccb-lua-class:CcbSpellCastingAdjustmentOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:21119</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L21119)

Data structure for ccb spell casting adjustment options.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>spell?</code> | <code>GameId</code> | Match a single GameId&lt;spell&gt;. |
| <code>school?</code> | <code>GameId</code> | Match a GameId&lt;mutation&gt; spell class. |
| <code>mod?</code> | <code>GameId</code> | Match a GameId&lt;mod&gt;. |
| <code>flag_whitelist?</code> | <code>string</code> | Restrict matches to spells with this flag. |
| <code>flag_blacklist?</code> | <code>string</code> | Exclude matches with this flag. |

### CcbSpellLearnOptions

<!-- ccb-lua-class:CcbSpellLearnOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15132</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15132)

Data structure for ccb spell learn options.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>force?</code> | <code>boolean</code> | Learn even when prerequisites are unmet. |
| <code>level?</code> | <code>integer</code> | Initial spell level. |
| <code>experience?</code> | <code>integer</code> | Initial spell experience. |

### CcbSpellQueryOptions

<!-- ccb-lua-class:CcbSpellQueryOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15127</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15127)

Data structure for ccb spell query options.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | Non-negative page offset. |
| <code>limit?</code> | <code>integer</code> | Bounded page limit. |
| <code>query?</code> | <code>string</code> | Optional substring filter. |

### CcbSpellsApi

<!-- ccb-lua-class:CcbSpellsApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15137</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15137)

Data structure for ccb spells api.

**Functions & Methods (31):**

<!-- ccb-lua-function:CcbSpellsApi.adjust_casting -->
#### `CcbSpellsApi.adjust_casting(character, property, amount, options)` {#ccbspellsapi-adjust_casting}

Add a temporary adjustment to matching known spells.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character.
    - `property` (`'caster_level'|'casting_time'|'damage'|'cost'|'aoe'|'range'|'duration'|'difficulty'|'somatic_difficulty'|'sound'|'concentration'`, **required**): Value for property.
    - `amount` (`number`, **required**): Finite native adjustment.
    - `options` (`CcbSpellCastingAdjustmentOptions`, optional): Value for options.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbSpellsApi.adjust_school_levels -->
#### `CcbSpellsApi.adjust_school_levels(character, school, amount)` {#ccbspellsapi-adjust_school_levels}

Set each known spell of the school to its current effective level plus the signed amount. Native limits still apply. A negative resulting level forgets the spell.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character.
    - `school` (`GameId`, **required**): GameId&lt;mutation&gt; of the spell school.
    - `amount` (`integer`, **required**): Signed native integer offset.
- **Returns**
    - `CcbResult`: result value is the number of spells whose native setter was invoked.

<!-- ccb-lua-function:CcbSpellsApi.can_learn -->
#### `CcbSpellsApi.can_learn(character, id)` {#ccbspellsapi-can_learn}

Perform the can learn operation on `CcbSpellsApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character handle.
    - `id` (`GameId`, **required**): GameId&lt;spell&gt;.
- **Returns**
    - `CcbResult`: result `value` is boolean.

<!-- ccb-lua-function:CcbSpellsApi.count -->
#### `CcbSpellsApi.count(character, school)` {#ccbspellsapi-count}

Count matching entries in the native spellbook, including known level-zero spells.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character.
    - `school` (`GameId`, optional): GameId&lt;mutation&gt; of the spell school. Omit to count all schools.
- **Returns**
    - `CcbResult`: result value is the number of matching known spells.

<!-- ccb-lua-function:CcbSpellsApi.definition -->
#### `CcbSpellsApi.definition(id)` {#ccbspellsapi-definition}

Perform the definition operation on `CcbSpellsApi`.

- **Parameters**
    - `id` (`GameId`, **required**): GameId&lt;spell&gt;.
- **Returns**
    - `table`: Detached spell definition snapshot.

<!-- ccb-lua-function:CcbSpellsApi.definitions -->
#### `CcbSpellsApi.definitions(options)` {#ccbspellsapi-definitions}

Perform the definitions operation on `CcbSpellsApi`.

- **Parameters**
    - `options` (`CcbSpellQueryOptions`, optional): Value for options.
- **Returns**
    - `table`: Detached bounded page of registered spell definitions.

<!-- ccb-lua-function:CcbSpellsApi.difficulty -->
#### `CcbSpellsApi.difficulty(character, spell, baseline)` {#ccbspellsapi-difficulty}

Perform the difficulty operation on `CcbSpellsApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character.
    - `spell` (`GameId`, **required**): GameId&lt;spell&gt;.
    - `baseline` (`boolean`, optional): Use definition difficulty even for a known spell. Defaults to false.
- **Returns**
    - `CcbResult`: result value is the native numeric spell difficulty.

<!-- ccb-lua-function:CcbSpellsApi.effective_level -->
#### `CcbSpellsApi.effective_level(character, raw_spell_id)` {#ccbspellsapi-effective_level}

Read the Native math spell_level() result for an exact Character. The Native null id selects the highest known level; unknown ids return -1.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character handle; no avatar fallback.
    - `raw_spell_id` (`string`, **required**): Raw Native spell id text.
- **Returns**
    - `CcbResult`: result `value` is the Native effective level.

<!-- ccb-lua-function:CcbSpellsApi.experience_for_level -->
#### `CcbSpellsApi.experience_for_level(spell, level)` {#ccbspellsapi-experience_for_level}

Calculate the native spell-specific experience threshold at the supplied level.

- **Parameters**
    - `spell` (`GameId`, **required**): GameId&lt;spell&gt;.
    - `level` (`integer`, **required**): Native signed-int spell level.
- **Returns**
    - `integer`: Native experience threshold saturated to the signed-int range.

<!-- ccb-lua-function:CcbSpellsApi.forget -->
#### `CcbSpellsApi.forget(character, spell)` {#ccbspellsapi-forget}

Forget a known spell through native level removal.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character handle.
    - `spell` (`GameId`, **required**): GameId&lt;spell&gt;.
- **Returns**
    - `CcbResult`: result `value` contains the forgotten snapshot and whether the spell is still known. Unknown spells return not_known.

<!-- ccb-lua-function:CcbSpellsApi.gain_experience -->
#### `CcbSpellsApi.gain_experience(character, id, amount)` {#ccbspellsapi-gain_experience}

Perform the gain experience operation on `CcbSpellsApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character handle.
    - `id` (`GameId`, **required**): GameId&lt;spell&gt;.
    - `amount` (`integer`, **required**): Experience points to add.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbSpellsApi.gain_levels -->
#### `CcbSpellsApi.gain_levels(character, id, amount)` {#ccbspellsapi-gain_levels}

Perform the gain levels operation on `CcbSpellsApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character handle.
    - `id` (`GameId`, **required**): GameId&lt;spell&gt;.
    - `amount` (`integer`, **required**): Spell levels to add.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbSpellsApi.get -->
#### `CcbSpellsApi.get(character, spell)` {#ccbspellsapi-get}

Perform the get operation on `CcbSpellsApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character.
    - `spell` (`GameId`, **required**): GameId&lt;spell&gt;.
- **Returns**
    - `CcbResult`: result value contains a detached spell snapshot including experience, or not_known if absent.

<!-- ccb-lua-function:CcbSpellsApi.knows -->
#### `CcbSpellsApi.knows(character, id)` {#ccbspellsapi-knows}

Perform the knows operation on `CcbSpellsApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character handle.
    - `id` (`GameId`, **required**): GameId&lt;spell&gt;.
- **Returns**
    - `CcbResult`: result `value` is boolean.

<!-- ccb-lua-function:CcbSpellsApi.learn -->
#### `CcbSpellsApi.learn(character, id, options)` {#ccbspellsapi-learn}

Perform the learn operation on `CcbSpellsApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character handle.
    - `id` (`GameId`, **required**): GameId&lt;spell&gt;.
    - `options` (`CcbSpellLearnOptions`, optional): Value for options.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbSpellsApi.level_adjustment -->
#### `CcbSpellsApi.level_adjustment(character, spell_id)` {#ccbspellsapi-level_adjustment}

Perform the level adjustment operation on `CcbSpellsApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character handle.
    - `spell_id` (`GameId`, optional): Optional GameId&lt;spell&gt;; omitted reads the global spell level adjustment.
- **Returns**
    - `CcbResult`: result `value` is the numeric level adjustment.

<!-- ccb-lua-function:CcbSpellsApi.level_sum -->
#### `CcbSpellsApi.level_sum(character, school, minimum_level)` {#ccbspellsapi-level_sum}

Sum effective levels of known spells at or above the minimum level.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character.
    - `school` (`GameId`, optional): GameId&lt;mutation&gt; of the spell school. Omit to include all schools.
    - `minimum_level` (`integer`, optional): Minimum effective level, from 0 through 10000. Defaults to zero.
- **Returns**
    - `CcbResult`: result value is the sum of the matching effective levels.

<!-- ccb-lua-function:CcbSpellsApi.list -->
#### `CcbSpellsApi.list(character, options)` {#ccbspellsapi-list}

Perform the list operation on `CcbSpellsApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character handle.
    - `options` (`CcbSpellQueryOptions`, optional): Value for options.
- **Returns**
    - `CcbResult`: result `value` is a bounded page of known spell snapshots.

<!-- ccb-lua-function:CcbSpellsApi.mana -->
#### `CcbSpellsApi.mana(character)` {#ccbspellsapi-mana}

Read the native current and maximum mana.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character.
- **Returns**
    - `CcbResult`: result value includes current and maximum as integers.

<!-- ccb-lua-function:CcbSpellsApi.modify_mana -->
#### `CcbSpellsApi.modify_mana(character, amount)` {#ccbspellsapi-modify_mana}

Perform the modify mana operation on `CcbSpellsApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character handle.
    - `amount` (`integer`, **required**): Signed mana delta.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbSpellsApi.queue_cast -->
#### `CcbSpellsApi.queue_cast(character, id, target)` {#ccbspellsapi-queue_cast}

Perform the queue cast operation on `CcbSpellsApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character handle.
    - `id` (`GameId`, **required**): GameId&lt;spell&gt;.
    - `target` (`TripointCoord`, **required**): Absolute map-square target position.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbSpellsApi.school_level -->
#### `CcbSpellsApi.school_level(character, school)` {#ccbspellsapi-school_level}

Read the highest effective level among the Character's known spells of the supplied school.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character.
    - `school` (`GameId`, **required**): GameId&lt;mutation&gt; of the spell school.
- **Returns**
    - `CcbResult`: result value is the highest effective level, or -1 when no matching spell is known.

<!-- ccb-lua-function:CcbSpellsApi.school_level_adjustment -->
#### `CcbSpellsApi.school_level_adjustment(character, school)` {#ccbspellsapi-school_level_adjustment}

Perform the school level adjustment operation on `CcbSpellsApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character handle.
    - `school` (`GameId`, **required**): GameId&lt;mutation&gt; spell school trait id.
- **Returns**
    - `CcbResult`: result `value` is the school level adjustment.

<!-- ccb-lua-function:CcbSpellsApi.set_casting_ignore -->
#### `CcbSpellsApi.set_casting_ignore(character, enabled)` {#ccbspellsapi-set_casting_ignore}

Perform the set casting ignore operation on `CcbSpellsApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character handle.
    - `enabled` (`boolean`, **required**): Whether casting restriction ignore is enabled.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbSpellsApi.set_experience -->
#### `CcbSpellsApi.set_experience(character, spell, experience, native_assignment)` {#ccbspellsapi-set_experience}

Set experience. The default requires a known spell and accepts 0..1000000000.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character handle.
    - `spell` (`GameId`, **required**): GameId&lt;spell&gt;.
    - `experience` (`integer`, **required**): Value for experience.
    - `native_assignment` (`boolean`, optional): True uses native signed-int assignment. Nonnegative experience can learn an unknown spell and negative experience forgets a known spell.
- **Returns**
    - `CcbResult`: result Before and after snapshots are absent when the spell is unknown at that point.

<!-- ccb-lua-function:CcbSpellsApi.set_favorite -->
#### `CcbSpellsApi.set_favorite(character, id, favorite)` {#ccbspellsapi-set_favorite}

Perform the set favorite operation on `CcbSpellsApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character handle.
    - `id` (`GameId`, **required**): GameId&lt;spell&gt;.
    - `favorite` (`boolean`, **required**): Value for favorite.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbSpellsApi.set_level -->
#### `CcbSpellsApi.set_level(character, spell, level)` {#ccbspellsapi-set_level}

Assign a native spell level without granting its spell-school trait. Nonnegative levels can learn an unknown spell; negative levels forget it.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character.
    - `spell` (`GameId`, **required**): GameId&lt;spell&gt;.
    - `level` (`integer`, **required**): Native signed-int level, retained without an additional Platform cap.
- **Returns**
    - `CcbResult`: result value contains before and after snapshots, each absent when the spell is not known at that point.

<!-- ccb-lua-function:CcbSpellsApi.set_level_adjustment -->
#### `CcbSpellsApi.set_level_adjustment(character, amount, spell_id)` {#ccbspellsapi-set_level_adjustment}

Perform the set level adjustment operation on `CcbSpellsApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character handle.
    - `amount` (`number`, **required**): Target spell level adjustment.
    - `spell_id` (`GameId`, optional): Optional GameId&lt;spell&gt;; omitted updates the global adjustment.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbSpellsApi.set_mana -->
#### `CcbSpellsApi.set_mana(character, amount)` {#ccbspellsapi-set_mana}

Perform the set mana operation on `CcbSpellsApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character handle.
    - `amount` (`integer`, **required**): Target mana pool amount.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbSpellsApi.set_mana_raw -->
#### `CcbSpellsApi.set_mana_raw(character, amount)` {#ccbspellsapi-set_mana_raw}

Set native mana directly, preserving signed and over-maximum mana values.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character.
    - `amount` (`integer`, **required**): Native signed-int mana value.
- **Returns**
    - `CcbResult`: result value contains before and after mana snapshots.

<!-- ccb-lua-function:CcbSpellsApi.set_school_level_adjustment -->
#### `CcbSpellsApi.set_school_level_adjustment(character, school, amount)` {#ccbspellsapi-set_school_level_adjustment}

Perform the set school level adjustment operation on `CcbSpellsApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character handle.
    - `school` (`GameId`, **required**): GameId&lt;mutation&gt; spell school trait id.
    - `amount` (`number`, **required**): Target school level adjustment.
- **Returns**
    - `CcbResult`

### CcbStatisticsApi

<!-- ccb-lua-class:CcbStatisticsApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:16366</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16366)

Data structure for ccb statistics api.

**Functions & Methods (10):**

<!-- ccb-lua-function:CcbStatisticsApi.definition -->
#### `CcbStatisticsApi.definition(id)` {#ccbstatisticsapi-definition}

Perform the definition operation on `CcbStatisticsApi`.

- **Parameters**
    - `id` (`GameId`, **required**): GameId&lt;statistic&gt;.
- **Returns**
    - `table`: Detached statistic definition snapshot.

<!-- ccb-lua-function:CcbStatisticsApi.definitions -->
#### `CcbStatisticsApi.definitions(options)` {#ccbstatisticsapi-definitions}

Perform the definitions operation on `CcbStatisticsApi`.

- **Parameters**
    - `options` (`CcbStatisticsQueryOptions`, optional): Value for options.
- **Returns**
    - `table`: Detached bounded page of registered statistic definitions.

<!-- ccb-lua-function:CcbStatisticsApi.event -->
#### `CcbStatisticsApi.event(name, options)` {#ccbstatisticsapi-event}

Perform the event operation on `CcbStatisticsApi`.

- **Parameters**
    - `name` (`string`, **required**): Registered native event type name.
    - `options` (`CcbStatisticsQueryOptions`, optional): Value for options.
- **Returns**
    - `CcbResult`: result `value` is a detached event history snapshot.

<!-- ccb-lua-function:CcbStatisticsApi.event_types -->
#### `CcbStatisticsApi.event_types(options)` {#ccbstatisticsapi-event_types}

Perform the event types operation on `CcbStatisticsApi`.

- **Parameters**
    - `options` (`CcbStatisticsQueryOptions`, optional): Value for options.
- **Returns**
    - `table`: Detached bounded page of native event-type descriptors.

<!-- ccb-lua-function:CcbStatisticsApi.score -->
#### `CcbStatisticsApi.score(id)` {#ccbstatisticsapi-score}

Perform the score operation on `CcbStatisticsApi`.

- **Parameters**
    - `id` (`GameId`, **required**): GameId&lt;score&gt;.
- **Returns**
    - `CcbResult`: result `value` is a detached score snapshot.

<!-- ccb-lua-function:CcbStatisticsApi.scores -->
#### `CcbStatisticsApi.scores(options)` {#ccbstatisticsapi-scores}

Perform the scores operation on `CcbStatisticsApi`.

- **Parameters**
    - `options` (`CcbStatisticsQueryOptions`, optional): Value for options.
- **Returns**
    - `CcbResult`: result `value` is a bounded page of score snapshots.

<!-- ccb-lua-function:CcbStatisticsApi.transformation -->
#### `CcbStatisticsApi.transformation(id, options)` {#ccbstatisticsapi-transformation}

Perform the transformation operation on `CcbStatisticsApi`.

- **Parameters**
    - `id` (`GameId`, **required**): GameId&lt;event_transformation&gt;.
    - `options` (`CcbStatisticsQueryOptions`, optional): Value for options.
- **Returns**
    - `CcbResult`: result `value` is a detached event-transformation snapshot.

<!-- ccb-lua-function:CcbStatisticsApi.transformations -->
#### `CcbStatisticsApi.transformations(options)` {#ccbstatisticsapi-transformations}

Perform the transformations operation on `CcbStatisticsApi`.

- **Parameters**
    - `options` (`CcbStatisticsQueryOptions`, optional): Value for options.
- **Returns**
    - `table`: Detached bounded page of event-transformation definitions.

<!-- ccb-lua-function:CcbStatisticsApi.value -->
#### `CcbStatisticsApi.value(id)` {#ccbstatisticsapi-value}

Perform the value operation on `CcbStatisticsApi`.

- **Parameters**
    - `id` (`GameId`, **required**): GameId&lt;statistic&gt;.
- **Returns**
    - `CcbResult`: result `value` is a detached statistic value snapshot.

<!-- ccb-lua-function:CcbStatisticsApi.values -->
#### `CcbStatisticsApi.values(options)` {#ccbstatisticsapi-values}

Perform the values operation on `CcbStatisticsApi`.

- **Parameters**
    - `options` (`CcbStatisticsQueryOptions`, optional): Value for options.
- **Returns**
    - `CcbResult`: result `value` is a bounded page of statistic value snapshots.

### CcbStatisticsQueryOptions

<!-- ccb-lua-class:CcbStatisticsQueryOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:16361</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16361)

Data structure for ccb statistics query options.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | Non-negative page offset. |
| <code>limit?</code> | <code>integer</code> | Bounded page limit. |
| <code>query?</code> | <code>string</code> | Optional substring filter. |

### CcbTargetingApi

<!-- ccb-lua-class:CcbTargetingApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:13400</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13400)

Data structure for ccb targeting api.

**Functions & Methods (10):**

<!-- ccb-lua-function:CcbTargetingApi.choose_adjacent -->
#### `CcbTargetingApi.choose_adjacent(message, allow_vertical)` {#ccbtargetingapi-choose_adjacent}

Perform the choose adjacent operation on `CcbTargetingApi`.

- **Parameters**
    - `message` (`string`, **required**): Prompt text, at most 1024 UTF-8 bytes; may be empty.
    - `allow_vertical` (`boolean`, optional): Whether the picker may change z-level; defaults to false.
- **Returns**
    - `TripointCoord|nil`: selected Absolute adjacent map-square selection, or nil when cancelled.

<!-- ccb-lua-function:CcbTargetingApi.choose_adjacent_for_action -->
#### `CcbTargetingApi.choose_adjacent_for_action(message, failure_message, action, allow_vertical, allow_autoselect)` {#ccbtargetingapi-choose_adjacent_for_action}

Perform the choose adjacent for action operation on `CcbTargetingApi`.

- **Parameters**
    - `message` (`string`, **required**): Prompt text, at most 1024 UTF-8 bytes; may be empty.
    - `failure_message` (`string`, **required**): Failure text shown when no adjacent tile matches the action.
    - `action` (`string`, **required**): Native adjacent action selector.
    - `allow_vertical` (`boolean`, optional): Defaults to false.
    - `allow_autoselect` (`boolean`, optional): Defaults to true.
- **Returns**
    - `TripointCoord|nil`: selected Absolute map-square selection, or nil on failure/cancel.

<!-- ccb-lua-function:CcbTargetingApi.choose_adjacent_where -->
#### `CcbTargetingApi.choose_adjacent_where(message, failure_message, candidates, allow_vertical, allow_autoselect)` {#ccbtargetingapi-choose_adjacent_where}

Perform the choose adjacent where operation on `CcbTargetingApi`.

- **Parameters**
    - `message` (`string`, **required**): Prompt text, at most 1024 UTF-8 bytes; may be empty.
    - `failure_message` (`string`, **required**): Failure text shown when no candidate tile is adjacent.
    - `candidates` (`TripointCoord[]`, **required**): Dense candidate absolute map-square positions.
    - `allow_vertical` (`boolean`, optional): Defaults to false.
    - `allow_autoselect` (`boolean`, optional): Defaults to true.
- **Returns**
    - `TripointCoord|nil`: selected Absolute map-square selection, or nil on failure/cancel.

<!-- ccb-lua-function:CcbTargetingApi.choose_adjacent_where_at -->
#### `CcbTargetingApi.choose_adjacent_where_at(center, message, failure_message, candidates, allow_vertical, allow_autoselect)` {#ccbtargetingapi-choose_adjacent_where_at}

Perform the choose adjacent where at operation on `CcbTargetingApi`.

- **Parameters**
    - `center` (`TripointCoord`, **required**): Absolute map-square center inside the active map.
    - `message` (`string`, **required**): Prompt text, at most 1024 UTF-8 bytes; may be empty.
    - `failure_message` (`string`, **required**): Failure text, at most 1024 UTF-8 bytes; may be empty.
    - `candidates` (`TripointCoord[]`, optional): Dense candidate positions, each within one map square of center. Omit to allow all squares in the native adjacent selection area.
    - `allow_vertical` (`boolean`, optional): Whether the picker may change z-level; defaults to false.
    - `allow_autoselect` (`boolean`, optional): Whether to auto-select one valid candidate; defaults to true.
- **Returns**
    - `TripointCoord|nil`: selected Absolute map-square selection, or nil on failure/cancel.

<!-- ccb-lua-function:CcbTargetingApi.choose_area -->
#### `CcbTargetingApi.choose_area(message, start, allow_vertical)` {#ccbtargetingapi-choose_area}

Perform the choose area operation on `CcbTargetingApi`.

- **Parameters**
    - `message` (`string`, **required**): Prompt text, at most 1024 UTF-8 bytes; may be empty.
    - `start` (`TripointCoord`, optional): Optional absolute map-square starting corner.
    - `allow_vertical` (`boolean`, optional): Whether the area picker may change z-level; defaults to false.
- **Returns**
    - `table|nil`: area Detached `{ first: TripointCoord, second: TripointCoord }` selection, or nil when cancelled.

<!-- ccb-lua-function:CcbTargetingApi.choose_direction -->
#### `CcbTargetingApi.choose_direction(message, allow_vertical)` {#ccbtargetingapi-choose_direction}

Perform the choose direction operation on `CcbTargetingApi`.

- **Parameters**
    - `message` (`string`, **required**): Prompt text, at most 1024 UTF-8 bytes; may be empty.
    - `allow_vertical` (`boolean`, optional): Whether the picker may change z-level; defaults to false.
- **Returns**
    - `TripointCoord|nil`: offset Relative direction offset (`rel_ms`), or nil when cancelled.

<!-- ccb-lua-function:CcbTargetingApi.choose_map_square -->
#### `CcbTargetingApi.choose_map_square(message, center, allow_vertical)` {#ccbtargetingapi-choose_map_square}

Perform the choose map square operation on `CcbTargetingApi`.

- **Parameters**
    - `message` (`string`, **required**): Prompt text, at most 1024 UTF-8 bytes; may be empty.
    - `center` (`TripointCoord`, optional): Optional absolute map-square center inside the active map.
    - `allow_vertical` (`boolean`, optional): Whether the map picker may change z-level; defaults to false.
- **Returns**
    - `TripointCoord|nil`: selected Absolute map-square selection, or nil when cancelled.

<!-- ccb-lua-function:CcbTargetingApi.choose_overmap_point -->
#### `CcbTargetingApi.choose_overmap_point(message, center, distance)` {#ccbtargetingapi-choose_overmap_point}

Perform the choose overmap point operation on `CcbTargetingApi`.

- **Parameters**
    - `message` (`string`, **required**): Prompt text, at most 1024 UTF-8 bytes; may be empty.
    - `center` (`TripointCoord`, optional): Optional absolute overmap-terrain (`abs_omt`) starting center.
    - `distance` (`integer`, optional): Optional maximum selection distance.
- **Returns**
    - `TripointCoord|nil`: selected Absolute overmap-terrain (`abs_omt`) selection, or nil when cancelled.

<!-- ccb-lua-function:CcbTargetingApi.choose_visible_map_square -->
#### `CcbTargetingApi.choose_visible_map_square(message, range)` {#ccbtargetingapi-choose_visible_map_square}

Perform the choose visible map square operation on `CcbTargetingApi`.

- **Parameters**
    - `message` (`string`, **required**): Prompt text, at most 1024 UTF-8 bytes; may be empty.
    - `range` (`integer`, **required**): Targeting range from 0 through 1000.
- **Returns**
    - `TripointCoord|nil`: selected Absolute map-square selection, or nil when cancelled.

<!-- ccb-lua-function:CcbTargetingApi.look_around -->
#### `CcbTargetingApi.look_around()` {#ccbtargetingapi-look_around}

Perform the look around operation on `CcbTargetingApi`.

- **Parameters**
    - None
- **Returns**
    - `TripointCoord|nil`: selected Absolute map-square inspected by look-around, or nil when cancelled.

### CcbTechniqueChoice

<!-- ccb-lua-class:CcbTechniqueChoice -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14590</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14590)

Data structure for ccb technique choice.

**Fields (7):**

| Field | Type | Description |
| --- | --- | --- |
| <code>found</code> | <code>boolean</code> | Whether native selection produced a technique other than its tec_none fallback. |
| <code>accepted</code> | <code>boolean</code> | Same selection outcome as found. |
| <code>technique</code> | <code>GameId</code> | GameId&lt;martial_art_technique&gt;; inspect found before applying it. |
| <code>attack_vector</code> | <code>GameId</code> | GameId&lt;attack_vector&gt;. |
| <code>contact_area</code> | <code>GameId</code> | GameId&lt;sub_body_part&gt;. |
| <code>attacker</code> | <code>GameHandle</code> | Exact selecting Character. |
| <code>target</code> | <code>GameHandle</code> | Exact target Creature. |

### CcbTechniqueChoiceOptions

<!-- ccb-lua-class:CcbTechniqueChoiceOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14584</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14584)

Data structure for ccb technique choice options.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>critical?</code> | <code>boolean</code> | Defaults to false. |
| <code>dodge_counter?</code> | <code>boolean</code> | Defaults to false. |
| <code>block_counter?</code> | <code>boolean</code> | Defaults to false. |
| <code>blacklist?</code> | <code>(string&#124;GameId)[]</code> | Raw technique IDs, including empty, unknown, NUL-containing and long text; typed entries use martial_art_technique kind. Order and duplicates are preserved. |

### CcbTechniqueChoiceResult

<!-- ccb-lua-class:CcbTechniqueChoiceResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14599</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14599) · **Inherits:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

Data structure for ccb technique choice result.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>value</code> | <code>CcbTechniqueChoice&#124;nil</code> | Present on success. |

### CcbTechniqueDefinitionSnapshot

<!-- ccb-lua-class:CcbTechniqueDefinitionSnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:19909</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19909)

Data structure for ccb technique definition snapshot.

**Fields (45):**

| Field | Type | Description |
| --- | --- | --- |
| <code>cooldown_seconds</code> | <code>number</code> | Base manual-activation cooldown in game seconds. |
| <code>dynamic_cooldown</code> | <code>boolean</code> | Whether a cooldown-duration handler is attached. |
| <code>target_mode</code> | <code>&#x27;creature&#x27;&#124;&#x27;position&#x27;</code> | Native targeting mode. |
| <code>id</code> | <code>GameId</code> | GameId&lt;martial_art_technique&gt;. |
| <code>name</code> | <code>string</code> | Localized technique name. |
| <code>description</code> | <code>string</code> | Complete native rule description. |
| <code>flavor_description</code> | <code>string</code> | Localized authored short description, without generated rule text. |
| <code>goal</code> | <code>string</code> | String or ID for goal. |
| <code>avatar_message</code> | <code>string</code> | String or ID for avatar message. |
| <code>npc_message</code> | <code>string</code> | String or ID for npc message. |
| <code>defensive</code> | <code>boolean</code> | Boolean flag for defensive. |
| <code>side_switch</code> | <code>boolean</code> | Boolean flag for side switch. |
| <code>dummy</code> | <code>boolean</code> | Boolean flag for dummy. |
| <code>critical_only</code> | <code>boolean</code> | Boolean flag for critical only. |
| <code>critical_compatible</code> | <code>boolean</code> | Boolean flag for critical compatible. |
| <code>reach_only</code> | <code>boolean</code> | Boolean flag for reach only. |
| <code>reach_compatible</code> | <code>boolean</code> | Boolean flag for reach compatible. |
| <code>dodge_counter</code> | <code>boolean</code> | Boolean flag for dodge counter. |
| <code>block_counter</code> | <code>boolean</code> | Boolean flag for block counter. |
| <code>miss_recovery</code> | <code>boolean</code> | Boolean flag for miss recovery. |
| <code>grab_break</code> | <code>boolean</code> | Boolean flag for grab break. |
| <code>disarms</code> | <code>boolean</code> | Boolean flag for disarms. |
| <code>take_weapon</code> | <code>boolean</code> | Boolean flag for take weapon. |
| <code>needs_ammo</code> | <code>boolean</code> | Boolean flag for needs ammo. |
| <code>wall_adjacent</code> | <code>boolean</code> | Boolean flag for wall adjacent. |
| <code>weight</code> | <code>integer</code> | Numeric value for weight. |
| <code>repeat_min</code> | <code>integer</code> | Numeric value for repeat min. |
| <code>repeat_max</code> | <code>integer</code> | Numeric value for repeat max. |
| <code>down_duration</code> | <code>integer</code> | Numeric value for down duration. |
| <code>stun_duration</code> | <code>integer</code> | Numeric value for stun duration. |
| <code>knockback_distance</code> | <code>integer</code> | Numeric value for knockback distance. |
| <code>knockback_spread</code> | <code>number</code> | Numeric value for knockback spread. |
| <code>knockback_follow</code> | <code>boolean</code> | Boolean flag for knockback follow. |
| <code>area</code> | <code>string</code> | String or ID for area. |
| <code>flags</code> | <code>CcbTechniqueFlagPage</code> | Configuration field for flags. |
| <code>attack_vectors</code> | <code>CcbTechniqueIdPage</code> | GameId&lt;attack_vector&gt; entries. |
| <code>eocs</code> | <code>CcbTechniqueIdPage</code> | Native attached condition identifiers; not a Lua authoring interface. |
| <code>manual_activation</code> | <code>boolean</code> | Whether the player may select the technique as an active attack. |
| <code>cooldown_turns</code> | <code>integer</code> | Configured per-technique cooldown in game turns. |
| <code>conditional_activation</code> | <code>boolean</code> | Whether a Lua activation policy is attached. |
| <code>grapple_action</code> | <code>string</code> | Empty for non-grappling techniques; otherwise hold, drag or throw. |
| <code>grapple_power</code> | <code>integer</code> | Configured leverage percentage. |
| <code>grapple_stamina</code> | <code>integer</code> | Configured base stamina requirement. |
| <code>grapple_cooldown_turns</code> | <code>integer</code> | Shared action cooldown in game turns. |
| <code>scripted_grapple</code> | <code>boolean</code> | Whether a Lua grapple plan is attached. |

### CcbTechniqueFlagPage

<!-- ccb-lua-class:CcbTechniqueFlagPage -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:19903</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19903)

Data structure for ccb technique flag page.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>items</code> | <code>string[]</code> | Array list for items. |
| <code>total</code> | <code>integer</code> | Numeric value for total. |
| <code>returned</code> | <code>integer</code> | Numeric value for returned. |
| <code>truncated</code> | <code>boolean</code> | Boolean flag for truncated. |

### CcbTechniqueIdPage

<!-- ccb-lua-class:CcbTechniqueIdPage -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:19897</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19897)

Data structure for ccb technique id page.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>items</code> | <code>GameId[]</code> | Array list for items. |
| <code>total</code> | <code>integer</code> | Numeric value for total. |
| <code>returned</code> | <code>integer</code> | Numeric value for returned. |
| <code>truncated</code> | <code>boolean</code> | Boolean flag for truncated. |

### CcbTechniqueState

<!-- ccb-lua-class:CcbTechniqueState -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:20025</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20025)

Data structure for ccb technique state.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>GameId</code> | GameId&lt;martial_art_technique&gt;. |
| <code>available</code> | <code>boolean</code> | Whether native and Lua activation requirements permit starting now; target checks are separate. |
| <code>reason</code> | <code>string</code> | Localized unavailability reason, empty when available. |
| <code>base_cooldown_seconds</code> | <code>number</code> | Numeric value for base cooldown seconds. |
| <code>remaining_seconds</code> | <code>number</code> | Read-only remaining cooldown, derived from native calendar time. |

### CcbThermalSnapshotRestoreOptions

<!-- ccb-lua-class:CcbThermalSnapshotRestoreOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:18890</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18890)

Data structure for ccb thermal snapshot restore options.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>keep_snapshot?</code> | <code>boolean</code> | Keep the snapshot slot after restoring instead of consuming it. |
| <code>discard_last_damage_if_missing?</code> | <code>boolean</code> | Discard recorded last damage when the snapshot slot is missing. |
| <code>fallback_hit?</code> | <code>table</code> | Optional fallback legacy hit `{ part: string, amount: integer, pain?: integer }`. |

### CcbTimeApi

<!-- ccb-lua-class:CcbTimeApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:357</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L357)

Data structure for ccb time api.

**Functions & Methods (13):**

<!-- ccb-lua-function:CcbTimeApi.advance -->
#### `CcbTimeApi.advance(duration, expected)` {#ccbtimeapi-advance}

Perform the advance operation on `CcbTimeApi`.

- **Parameters**
    - `duration` (`TimeDuration`, **required**): Positive duration to advance.
    - `expected` (`TimePoint`, optional): Optional optimistic-concurrency expected current time.
- **Returns**
    - `CcbResult`: result `value` contains previous, current, delta, and simulated_turns.

<!-- ccb-lua-function:CcbTimeApi.before_time_starts -->
#### `CcbTimeApi.before_time_starts()` {#ccbtimeapi-before_time_starts}

Perform the before time starts operation on `CcbTimeApi`.

- **Parameters**
    - None
- **Returns**
    - `TimePoint`: Native before-time-starts sentinel.

<!-- ccb-lua-function:CcbTimeApi.calendar -->
#### `CcbTimeApi.calendar()` {#ccbtimeapi-calendar}

Perform the calendar operation on `CcbTimeApi`.

- **Parameters**
    - None
- **Returns**
    - `table`: Detached calendar configuration snapshot (season length, start points, eternal day/night/season flags).

<!-- ccb-lua-function:CcbTimeApi.duration -->
#### `CcbTimeApi.duration(value, unit)` {#ccbtimeapi-duration}

Perform the duration operation on `CcbTimeApi`.

- **Parameters**
    - `value` (`integer`, **required**): Whole units within the native signed-int turn range after conversion.
    - `unit` (`string`, **required**): Supported native time unit.
- **Returns**
    - `TimeDuration`

<!-- ccb-lua-function:CcbTimeApi.duration_from_turns -->
#### `CcbTimeApi.duration_from_turns(turns)` {#ccbtimeapi-duration_from_turns}

Convert fractional turns using native truncation toward zero; zero and negative values are preserved. Reject nonfinite values or a truncated result outside native signed-int bounds.

- **Parameters**
    - `turns` (`number`, **required**): Value for turns.
- **Returns**
    - `TimeDuration`
- **Example** (Create a 30-turn duration)

  ```lua
  local ccb = require("ccb")
  local dur = ccb.services.time.duration_from_turns(30)
  ```

<!-- ccb-lua-function:CcbTimeApi.infinite_duration -->
#### `CcbTimeApi.infinite_duration()` {#ccbtimeapi-infinite_duration}

Perform the infinite duration operation on `CcbTimeApi`.

- **Parameters**
    - None
- **Returns**
    - `TimeDuration`: Native indefinitely-long duration, matching authored infinite durations.

<!-- ccb-lua-function:CcbTimeApi.limits -->
#### `CcbTimeApi.limits()` {#ccbtimeapi-limits}

Perform the limits operation on `CcbTimeApi`.

- **Parameters**
    - None
- **Returns**
    - `table`: Bounded time-mutation limits and turn bounds.

<!-- ccb-lua-function:CcbTimeApi.now -->
#### `CcbTimeApi.now()` {#ccbtimeapi-now}

Perform the now operation on `CcbTimeApi`.

- **Parameters**
    - None
- **Returns**
    - `TimePoint`: Current native calendar time.

<!-- ccb-lua-function:CcbTimeApi.point -->
#### `CcbTimeApi.point(turn)` {#ccbtimeapi-point}

Perform the point operation on `CcbTimeApi`.

- **Parameters**
    - `turn` (`integer`, **required**): Native signed-int turn.
- **Returns**
    - `TimePoint`

<!-- ccb-lua-function:CcbTimeApi.reschedule -->
#### `CcbTimeApi.reschedule(key, duration)` {#ccbtimeapi-reschedule}

Perform the reschedule operation on `CcbTimeApi`.

- **Parameters**
    - `key` (`string`, **required**): Timed-event key to reschedule.
    - `duration` (`TimeDuration`, **required**): Relative reschedule offset.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbTimeApi.set_now -->
#### `CcbTimeApi.set_now(point, expected)` {#ccbtimeapi-set_now}

Perform the set now operation on `CcbTimeApi`.

- **Parameters**
    - `point` (`TimePoint`, **required**): Target calendar time point.
    - `expected` (`TimePoint`, optional): Optional optimistic-concurrency expected current time.
- **Returns**
    - `CcbResult`: result `value` contains previous, current, delta, and simulated_turns.

<!-- ccb-lua-function:CcbTimeApi.snapshot -->
#### `CcbTimeApi.snapshot(point)` {#ccbtimeapi-snapshot}

Perform the snapshot operation on `CcbTimeApi`.

- **Parameters**
    - `point` (`TimePoint`, optional): Target point; defaults to the current calendar time.
- **Returns**
    - `table`: Detached calendar snapshot for the time point.

<!-- ccb-lua-function:CcbTimeApi.turn_zero -->
#### `CcbTimeApi.turn_zero()` {#ccbtimeapi-turn_zero}

Perform the turn zero operation on `CcbTimeApi`.

- **Parameters**
    - None
- **Returns**
    - `TimePoint`: Native turn zero.

### CcbTimeSnapshot

<!-- ccb-lua-class:CcbTimeSnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:20637</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20637)

Data structure for ccb time snapshot.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>turn</code> | <code>integer</code> | Numeric value for turn. |
| <code>year</code> | <code>integer</code> | Numeric value for year. |
| <code>season_id</code> | <code>string</code> | String or ID for season id. |
| <code>season_name</code> | <code>string</code> | String or ID for season name. |

### CcbTimedActivityOptions

<!-- ccb-lua-class:CcbTimedActivityOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:18787</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18787)

Data structure for ccb timed activity options.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>allow_auto_needs?</code> | <code>boolean</code> | Permit an activity whose definition enables native automatic needs. |

### CcbTradeAllowanceSettlement

<!-- ccb-lua-class:CcbTradeAllowanceSettlement -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:18469</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18469)

Data structure for ccb trade allowance settlement.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>strategy</code> | <code>&#x27;npc_allowance&#x27;</code> | Commit the allowance and native offer price already bound into the quote. |
| <code>currency</code> | <code>&#x27;cash&#x27;</code> | Cash-denominated NPC allowance; no cash balance is transferred. |

### CcbTradeApi

<!-- ccb-lua-class:CcbTradeApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:18632</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18632)

Data structure for ccb trade api.

**Functions & Methods (7):**

<!-- ccb-lua-function:CcbTradeApi.commit -->
#### `CcbTradeApi.commit(token, settlement)` {#ccbtradeapi-commit}

Perform the commit operation on `CcbTradeApi`.

- **Parameters**
    - `token` (`TradeQuoteToken`, **required**): Runtime-owned nonpersistent quote token.
    - `settlement` (`CcbTradeSettlement`, **required**): Explicit `npc_debt` or `npc_allowance` settlement matching the quote; no implicit avatar/current trader is used.
- **Returns**
    - `CcbTradeCommitResult`: result `value` is published only after atomic two-way Item transfer and NPC debt settlement; `error.code` reports consumed/stale/rejection/rollback failures.

<!-- ccb-lua-function:CcbTradeApi.get -->
#### `CcbTradeApi.get(token)` {#ccbtradeapi-get}

Perform the get operation on `CcbTradeApi`.

- **Parameters**
    - `token` (`TradeQuoteToken`, **required**): Runtime-owned nonpersistent quote token.
- **Returns**
    - `CcbResult`: result `value` is the still-valid detached CcbTradeQuoteSnapshot; stale tokens fail closed.

<!-- ccb-lua-function:CcbTradeApi.open -->
#### `CcbTradeApi.open(seller, buyer, cost, title, use_delegate)` {#ccbtradeapi-open}

Open the native barter window. Both handles are explicit; only the active avatar is supported as buyer. Runtime write phase only. Does not replace exact-Item quote/commit.

- **Parameters**
    - `seller` (`GameHandle`, **required**): Exact NPC handle.
    - `buyer` (`GameHandle`, **required**): Exact active avatar handle.
    - `cost` (`integer`, **required**): Nonnegative service cost added to the barter balance.
    - `title` (`string`, **required**): Deal title, at most 4096 bytes and no NUL.
    - `use_delegate` (`boolean`, optional): Resolve the seller's native intercom trade delegate; defaults to false.
- **Returns**
    - `CcbResult`: result `value` is true when accepted, false when cancelled.

<!-- ccb-lua-function:CcbTradeApi.order_price -->
#### `CcbTradeApi.order_price(seller, buyer, item_type, count)` {#ccbtradeapi-order_price}

Read-only native price for a made-to-order item prototype, not an inventory reservation. Includes the native NPC pricing rules. Call again immediately before payment; delivery remains explicit Lua inventory logic.

- **Parameters**
    - `seller` (`GameHandle`, **required**): Exact NPC handle.
    - `buyer` (`GameHandle`, **required**): Exact different Character handle.
    - `item_type` (`GameId`, **required**): Valid GameId&lt;item&gt;.
    - `count` (`integer`, **required**): Quantity, 1..1000000 (charges for charge-counted items).
- **Returns**
    - `CcbResult`: result `value` is { item: GameId, item_name: string, count: integer, cost_cents: integer, count_by_charges: boolean }. Invalid/nonpositive/overflow prices fail closed.

<!-- ccb-lua-function:CcbTradeApi.pay -->
#### `CcbTradeApi.pay(seller, buyer, cost)` {#ccbtradeapi-pay}

Pay the NPC using their existing credit ledger or the native barter window. No implicit buyer. Runtime write phase only.

- **Parameters**
    - `seller` (`GameHandle`, **required**): Exact NPC handle.
    - `buyer` (`GameHandle`, **required**): Exact active avatar handle.
    - `cost` (`integer`, **required**): Nonnegative service cost in cents.
- **Returns**
    - `CcbResult`: result `value` is true when paid, false when cancelled.

<!-- ccb-lua-function:CcbTradeApi.quote -->
#### `CcbTradeApi.quote(seller, buyer, lines, options)` {#ccbtradeapi-quote}

Perform the quote operation on `CcbTradeApi`.

- **Parameters**
    - `seller` (`GameHandle`, **required**): Exact seller Character/NPC handle; never inferred from avatar/current trader.
    - `buyer` (`GameHandle`, **required**): Exact buyer Character/NPC handle; never inferred from avatar/current trader.
    - `lines` (`CcbTradeQuoteLineInput[]`, **required**): Dense explicit direction, Item, quantity, source-holder, and destination-holder lines.
    - `options` (`CcbTradeQuoteOptions`, **required**): Required explicit settlement strategy and currency.
- **Returns**
    - `CcbResult`: result `value` is a detached CcbTradeQuoteSnapshot; quote performs no Item, currency, debt, or opinion mutation.

<!-- ccb-lua-function:CcbTradeApi.selling_offers -->
#### `CcbTradeApi.selling_offers(seller)` {#ccbtradeapi-selling_offers}

Perform the selling offers operation on `CcbTradeApi`.

- **Parameters**
    - `seller` (`GameHandle`, **required**): Exact NPC.
- **Returns**
    - `CcbResult`: result Value is a dense CcbSellingOffer[] in native order, without truncation. Query does not reserve or transfer items; revalidate through exact-item transactions.

### CcbTradeCommitError

<!-- ccb-lua-class:CcbTradeCommitError -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:18598</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18598) · **Inherits:** [<code>CcbPlatformResultError</code>](entrypoint-and-core.md#ccbplatformresulterror)

Data structure for ccb trade commit error.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>code</code> | <code>CcbTradeCommitErrorCode</code> | Stable commit rejection, stale, or rollback code. |

### CcbTradeCommitLineResult

<!-- ccb-lua-class:CcbTradeCommitLineResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:18601</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18601)

Data structure for ccb trade commit line result.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>direction</code> | <code>&#x27;seller_to_buyer&#x27;&#124;&#x27;buyer_to_seller&#x27;</code> | Configuration field for direction. |
| <code>item_uid</code> | <code>integer</code> | Source Item UID captured by the quote. |
| <code>transferred_item_uid</code> | <code>integer</code> | Destination Item UID after full or partial extraction. |
| <code>quantity</code> | <code>integer</code> | Exact quantity transferred. |
| <code>total</code> | <code>integer</code> | Detached authoritative quoted line total. |

### CcbTradeCommitResult

<!-- ccb-lua-class:CcbTradeCommitResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:18628</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18628) · **Inherits:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

Data structure for ccb trade commit result.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>value?</code> | <code>CcbTradeCommitValue</code> | Present only after atomic Item transfer and publication of the selected NPC debt or allowance settlement. |
| <code>error?</code> | <code>CcbTradeCommitError</code> | Present for invalid, consumed, stale, rejected, or rollback-failed commits. |

### CcbTradeCommitValue

<!-- ccb-lua-class:CcbTradeCommitValue -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:18608</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18608)

Data structure for ccb trade commit value.

**Fields (18):**

| Field | Type | Description |
| --- | --- | --- |
| <code>committed</code> | <code>true</code> | True only after every Item and settlement publication succeeds. |
| <code>allowance?</code> | <code>integer</code> | Native allowance bound at quote time; present only for npc_allowance. |
| <code>allowance_offer_price?</code> | <code>number</code> | Native selling offer price bound at quote time; may be fractional. |
| <code>consumed</code> | <code>true</code> | The QuoteToken is permanently single-use after success. |
| <code>quote_id</code> | <code>integer</code> | Committed quote identity. |
| <code>commit_generation</code> | <code>integer</code> | Monotonic generation after consuming the token. |
| <code>settlement_strategy</code> | <code>CcbTradeCommitSettlementStrategy</code> | Configuration field for settlement strategy. |
| <code>currency</code> | <code>&#x27;cash&#x27;</code> | Configuration field for currency. |
| <code>settlement_amount</code> | <code>integer</code> | Authoritative net amount applied to the NPC debt account. |
| <code>debt_before</code> | <code>integer</code> | NPC debt before publication. |
| <code>debt_after</code> | <code>integer</code> | NPC debt after publication. |
| <code>sold_before</code> | <code>integer</code> | NPC sold/opinion value before publication. |
| <code>sold_after</code> | <code>integer</code> | NPC sold/opinion value after publication. |
| <code>buyer_cash_before</code> | <code>integer</code> | Detached buyer cash snapshot. |
| <code>seller_cash_before</code> | <code>integer</code> | Detached seller cash snapshot. |
| <code>buyer_cash_after</code> | <code>integer</code> | Detached buyer cash after the selected settlement plan. |
| <code>seller_cash_after</code> | <code>integer</code> | Detached seller cash after the selected settlement plan. |
| <code>lines</code> | <code>CcbTradeCommitLineResult[]</code> | Detached per-line transfer results. |

### CcbTradeNpcDebtSettlement

<!-- ccb-lua-class:CcbTradeNpcDebtSettlement -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:18465</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18465)

Data structure for ccb trade npc debt settlement.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>strategy</code> | <code>&#x27;npc_debt&#x27;</code> | Ordinary NPC debt settlement. |
| <code>currency</code> | <code>&#x27;cash&#x27;</code> | Explicit cash-denominated NPC debt account. |

### CcbTradeQuoteHolder

<!-- ccb-lua-class:CcbTradeQuoteHolder -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:18476</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18476)

Data structure for ccb trade quote holder.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>kind</code> | <code>&#x27;character&#x27;</code> | Exact Character owner; contained sources additionally name the exact container and pocket. No map/vehicle or implicit selection. |
| <code>character</code> | <code>GameHandle</code> | Exact Character/NPC holder handle. |
| <code>slot</code> | <code>&#x27;inventory&#x27;&#124;&#x27;worn&#x27;&#124;&#x27;wielded&#x27;&#124;&#x27;contained&#x27;</code> | Explicit source slot; destinations must use inventory. |
| <code>container?</code> | <code>GameHandle</code> | Required only for contained sources: exact Item container held by character. |
| <code>pocket_index?</code> | <code>integer</code> | Required only for contained sources: zero-based index across all native pockets; the Item must be a direct member. |

### CcbTradeQuoteHolderSnapshot

<!-- ccb-lua-class:CcbTradeQuoteHolderSnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:18483</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18483) · **Inherits:** [<code>CcbTradeQuoteHolder</code>](#ccbtradequoteholder)

Data structure for ccb trade quote holder snapshot.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>locator</code> | <code>table&lt;string, any&gt;</code> | Detached canonical holder locator captured at quote time. |
| <code>mutation_generation</code> | <code>integer</code> | Global holder epoch captured at quote time. |

### CcbTradeQuoteLineInput

<!-- ccb-lua-class:CcbTradeQuoteLineInput -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:18487</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18487)

Data structure for ccb trade quote line input.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>direction</code> | <code>&#x27;seller_to_buyer&#x27;&#124;&#x27;buyer_to_seller&#x27;</code> | Explicit transfer direction. |
| <code>item</code> | <code>GameHandle</code> | Exact generation-safe Item handle. |
| <code>quantity</code> | <code>integer</code> | Exact whole-item quantity or charge quantity; charge Items must use 1..current charges and non-charge Items must use 1. |
| <code>source_holder</code> | <code>CcbTradeQuoteHolder</code> | Exact source holder matching direction. |
| <code>destination_holder</code> | <code>CcbTradeQuoteHolder</code> | Exact destination holder matching direction. |

### CcbTradeQuoteLineSnapshot

<!-- ccb-lua-class:CcbTradeQuoteLineSnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:18498</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18498)

Data structure for ccb trade quote line snapshot.

**Fields (15):**

| Field | Type | Description |
| --- | --- | --- |
| <code>direction</code> | <code>&#x27;seller_to_buyer&#x27;&#124;&#x27;buyer_to_seller&#x27;</code> | Configuration field for direction. |
| <code>item</code> | <code>GameHandle</code> | Exact quoted Item handle. |
| <code>item_uid</code> | <code>integer</code> | Exact Item UID captured at quote time. |
| <code>item_identity_generation</code> | <code>integer</code> | Exact Item identity generation captured at quote time. |
| <code>quantity</code> | <code>integer</code> | Exact requested quantity captured at quote time. |
| <code>charges_at_quote</code> | <code>integer</code> | Exact complete charge count captured at quote time. |
| <code>source_holder</code> | <code>CcbTradeQuoteHolderSnapshot</code> | Canonical source holder locator and generation snapshot. |
| <code>destination_holder</code> | <code>CcbTradeQuoteHolderSnapshot</code> | Canonical destination holder locator and generation snapshot. |
| <code>source_holder_mutation_generation</code> | <code>integer</code> | Global holder mutation epoch at quote time. |
| <code>destination_holder_mutation_generation</code> | <code>integer</code> | Global holder mutation epoch at quote time. |
| <code>unit_price</code> | <code>integer</code> | Authoritative detached barter per-unit price; zero for npc_allowance, whose price is allowance_offer_price. |
| <code>total</code> | <code>integer</code> | Authoritative detached barter line total; zero for npc_allowance. |
| <code>tax</code> | <code>integer</code> | Detached line tax; currently zero when the native rule has no tax. |
| <code>accepted</code> | <code>boolean</code> | True for a line in a successful detached quote. |
| <code>rejection_reason?</code> | <code>string</code> | Present only when a line is rejected. |

### CcbTradeQuoteOptions

<!-- ccb-lua-class:CcbTradeQuoteOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:18494</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18494)

Data structure for ccb trade quote options.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>settlement</code> | <code>CcbTradeQuoteSettlement</code> | Explicit settlement options with `strategy` and `currency`; no implicit participant or player-cash default. |
| <code>expiry_turns?</code> | <code>integer</code> | Positive bounded quote lifetime in turns. |

### CcbTradeQuoteSettlement

<!-- ccb-lua-class:CcbTradeQuoteSettlement -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:18458</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18458)

Data structure for ccb trade quote settlement.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>strategy</code> | <code>CcbTradeQuoteSettlementStrategy</code> | Explicit quote settlement preflight strategy. |
| <code>currency</code> | <code>&#x27;cash&#x27;</code> | Explicit supported currency; quote rejects other currencies. |
| <code>allowance?</code> | <code>integer</code> | Required only for npc_allowance; native signed int. One whole native offered Item, NPC seller and active avatar buyer required; strict price < owed + allowance. The native offer price is recomputed, never supplied by Lua. |

### CcbTradeQuoteSnapshot

<!-- ccb-lua-class:CcbTradeQuoteSnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:18515</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18515)

Data structure for ccb trade quote snapshot.

**Fields (33):**

| Field | Type | Description |
| --- | --- | --- |
| <code>token</code> | <code>TradeQuoteToken</code> | Runtime-owned nonpersistent QuoteToken. |
| <code>allowance?</code> | <code>integer</code> | Native allowance bound at quote time; present only for npc_allowance. |
| <code>allowance_offer_price?</code> | <code>number</code> | Native selling offer price bound at quote time; may be fractional. |
| <code>seller</code> | <code>GameHandle</code> | Exact seller Character/NPC handle. |
| <code>buyer</code> | <code>GameHandle</code> | Exact buyer Character/NPC handle. |
| <code>seller_stable_id</code> | <code>integer</code> | Numeric value for seller stable id. |
| <code>buyer_stable_id</code> | <code>integer</code> | Numeric value for buyer stable id. |
| <code>seller_identity_generation</code> | <code>integer</code> | Numeric value for seller identity generation. |
| <code>buyer_identity_generation</code> | <code>integer</code> | Numeric value for buyer identity generation. |
| <code>holder_mutation_generation</code> | <code>integer</code> | Any Item mutation invalidates this quote and all other quotes. |
| <code>pricing_generation</code> | <code>integer</code> | Numeric value for pricing generation. |
| <code>faction_generation</code> | <code>integer</code> | Numeric value for faction generation. |
| <code>debt_generation</code> | <code>integer</code> | Numeric value for debt generation. |
| <code>opinion_generation</code> | <code>integer</code> | Numeric value for opinion generation. |
| <code>settlement_strategy</code> | <code>CcbTradeQuoteSettlementStrategy</code> | Explicit selected settlement strategy. |
| <code>currency</code> | <code>&#x27;cash&#x27;</code> | Explicit supported currency; unsupported currencies are rejected. |
| <code>seller_to_buyer_total</code> | <code>integer</code> | Total authoritative value moving from seller to buyer. |
| <code>buyer_to_seller_total</code> | <code>integer</code> | Total authoritative value moving from buyer to seller. |
| <code>net</code> | <code>integer</code> | Net settlement amount before the selected strategy is applied. |
| <code>tax</code> | <code>integer</code> | Detached aggregate tax. |
| <code>settlement_amount</code> | <code>integer</code> | Detached selected-strategy settlement amount. |
| <code>debt_before</code> | <code>integer&#124;nil</code> | Detached NPC debt before settlement. |
| <code>debt_after</code> | <code>integer&#124;nil</code> | Detached NPC debt after settlement. |
| <code>sold_before</code> | <code>integer&#124;nil</code> | Detached NPC sold/opinion value before settlement. |
| <code>sold_after</code> | <code>integer&#124;nil</code> | Detached NPC sold/opinion value after settlement. |
| <code>buyer_cash_before</code> | <code>integer</code> | Numeric value for buyer cash before. |
| <code>seller_cash_before</code> | <code>integer</code> | Numeric value for seller cash before. |
| <code>free_exchange</code> | <code>boolean</code> | Whether the authoritative NPC rules permit free exchange. |
| <code>issued_turn</code> | <code>integer</code> | Numeric value for issued turn. |
| <code>expires_turn</code> | <code>integer</code> | Numeric value for expires turn. |
| <code>available_settlement_modes</code> | <code>string[]</code> | Modes explicitly accepted by the authoritative rules. |
| <code>lines</code> | <code>CcbTradeQuoteLineSnapshot[]</code> | Detached line snapshots. |
| <code>rejection_reasons</code> | <code>string[]</code> | Empty for a successful quote; rejected requests return CcbResult.error instead. |

### CcbTroposphereReference

<!-- ccb-lua-class:CcbTroposphereReference -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:22182</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L22182)

Data structure for ccb troposphere reference.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>altitude_m</code> | <code>number</code> | Reference altitude above mean sea level, from -500 to 11000 m. |
| <code>temperature_k</code> | <code>number</code> | Reference temperature, from 180 to 340 K. |
| <code>pressure_pa</code> | <code>number</code> | Reference pressure, from 10000 to 120000 Pa. |

### CcbTroposphereSample

<!-- ccb-lua-class:CcbTroposphereSample -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:22187</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L22187)

Data structure for ccb troposphere sample.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>temperature_k</code> | <code>number</code> | Temperature in kelvin. |
| <code>pressure_pa</code> | <code>number</code> | Pressure in pascals. |
| <code>density_kg_m3</code> | <code>number</code> | Dry air density in kilograms per cubic meter. |
| <code>speed_of_sound_m_s</code> | <code>number</code> | Speed of sound in meters per second. |

### CcbTypesApi

<!-- ccb-lua-class:CcbTypesApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:19085</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19085)

Data structure for ccb types api.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>null</code> | <code>NullValue</code> | Immutable empty value retained across scalar payloads and saves. |

**Functions & Methods (2):**

<!-- ccb-lua-function:CcbTypesApi.id -->
#### `CcbTypesApi.id(kind, value)` {#ccbtypesapi-id}

Construct a typed ID; use is_valid() to inspect whether its definition exists.

- **Parameters**
    - `kind` (`string`, **required**): Supported native ID kind.
    - `value` (`string`, **required**): Stable ID text.
- **Returns**
    - `GameId`
- **Example** (Build a validated typed GameId)

  ```lua
  local ccb = require("ccb")
  local item_id = ccb.services.types.id("itype", "scrap")
  local eff_id = ccb.services.types.id("effect_type", "poison")
  ```

<!-- ccb-lua-function:CcbTypesApi.id_kinds -->
#### `CcbTypesApi.id_kinds()` {#ccbtypesapi-id_kinds}

Perform the id kinds operation on `CcbTypesApi`.

- **Parameters**
    - None
- **Returns**
    - `string[]`: Supported native ID kinds.

### CcbUnitsApi

<!-- ccb-lua-class:CcbUnitsApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:16411</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16411)

Data structure for ccb units api.

**Functions & Methods (3):**

<!-- ccb-lua-function:CcbUnitsApi.kinds -->
#### `CcbUnitsApi.kinds()` {#ccbunitsapi-kinds}

Perform the kinds operation on `CcbUnitsApi`.

- **Parameters**
    - None
- **Returns**
    - `string[]`: Supported native unit family kinds.

<!-- ccb-lua-function:CcbUnitsApi.new -->
#### `CcbUnitsApi.new(kind, value, unit)` {#ccbunitsapi-new}

Perform the new operation on `CcbUnitsApi`.

- **Parameters**
    - `kind` (`string`, **required**): Native unit family kind (e.g. 'mass', 'volume', 'energy', 'angle', 'length').
    - `value` (`integer|number`, **required**): Numeric magnitude.
    - `unit` (`string`, **required**): Unit name belonging to `kind`.
- **Returns**
    - `UnitValue`

<!-- ccb-lua-function:CcbUnitsApi.units -->
#### `CcbUnitsApi.units(kind)` {#ccbunitsapi-units}

Perform the units operation on `CcbUnitsApi`.

- **Parameters**
    - `kind` (`string`, **required**): Native unit family kind.
- **Returns**
    - `string[]`: Supported unit names for `kind`.

### CcbVariableCopyResult

<!-- ccb-lua-class:CcbVariableCopyResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:19118</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19118) · **Inherits:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

Data structure for ccb variable copy result.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>value?</code> | <code>CcbVariableCopyValue</code> | Configuration field for value. |

### CcbVariableCopyValue

<!-- ccb-lua-class:CcbVariableCopyValue -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:19114</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19114)

Data structure for ccb variable copy value.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>source_exists</code> | <code>boolean</code> | Boolean flag for source exists. |
| <code>destination_existed</code> | <code>boolean</code> | Boolean flag for destination existed. |

### CcbVariableMutationOptions

<!-- ccb-lua-class:CcbVariableMutationOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:19105</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19105)

Data structure for ccb variable mutation options.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>include_before?</code> | <code>boolean</code> | Include the prior value in the result (default true). False omits `value.before` and skips converting the prior value to Lua. |

### CcbVariableNumberReadOptions

<!-- ccb-lua-class:CcbVariableNumberReadOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:19199</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19199)

Data structure for ccb variable number read options.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>strict?</code> | <code>boolean</code> | Default false. True returns a variable_type_mismatch error for incompatible stored types, preserving valid zero and missing keys. |

### CcbVariableNumberReadResult

<!-- ccb-lua-class:CcbVariableNumberReadResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:19196</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19196) · **Inherits:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

Data structure for ccb variable number read result.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>value?</code> | <code>CcbVariableNumberReadValue</code> | Configuration field for value. |

### CcbVariableNumberReadValue

<!-- ccb-lua-class:CcbVariableNumberReadValue -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:19192</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19192)

Data structure for ccb variable number read value.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>exists</code> | <code>boolean</code> | Whether the selected native storage key is present. |
| <code>value?</code> | <code>number</code> | Native numeric read; explicit empty values yield zero, missing keys yield nil. |

### CcbVariableReadResult

<!-- ccb-lua-class:CcbVariableReadResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:19102</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19102) · **Inherits:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

Data structure for ccb variable read result.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>value?</code> | <code>CcbVariableReadValue</code> | Configuration field for value. |

### CcbVariableReadValue

<!-- ccb-lua-class:CcbVariableReadValue -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:19098</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19098)

Data structure for ccb variable read value.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>exists</code> | <code>boolean</code> | Whether the requested variable is present. |
| <code>value?</code> | <code>any</code> | Stored value; empty array slots use NullValue. Top-level empty and missing values are nil; use exists to distinguish. |

### CcbVariableStringReadResult

<!-- ccb-lua-class:CcbVariableStringReadResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:19167</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19167) · **Inherits:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

Data structure for ccb variable string read result.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>value?</code> | <code>CcbVariableStringReadValue</code> | Configuration field for value. |

### CcbVariableStringReadValue

<!-- ccb-lua-class:CcbVariableStringReadValue -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:19163</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19163)

Data structure for ccb variable string read value.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>exists</code> | <code>boolean</code> | Whether the selected storage key is present. |
| <code>value?</code> | <code>string</code> | Native string value; stored empty or incompatible values return the native empty string, while missing keys return nil. |

### CcbVariableTripointReadResult

<!-- ccb-lua-class:CcbVariableTripointReadResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:19233</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19233) · **Inherits:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

Data structure for ccb variable tripoint read result.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>value?</code> | <code>CcbVariableTripointReadValue</code> | Configuration field for value. |

### CcbVariableTripointReadValue

<!-- ccb-lua-class:CcbVariableTripointReadValue -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:19229</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19229)

Data structure for ccb variable tripoint read value.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>exists</code> | <code>boolean</code> | Whether the selected native storage key is present. |
| <code>value?</code> | <code>TripointCoord</code> | Native absolute map-square coordinate; missing keys yield nil. |

### CcbVariablesApi

<!-- ccb-lua-class:CcbVariablesApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:19108</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19108)

Data structure for ccb variables api.

**Functions & Methods (19):**

<!-- ccb-lua-function:CcbVariablesApi.copy -->
#### `CcbVariablesApi.copy(source_owner, source_key, destination_owner, destination_key)` {#ccbvariablesapi-copy}

Copy native values without converting arrays, nulls, coordinates, or full-length strings through Lua. Both owners are validated before mutation; missing sources write a stored empty value. An active write callback is required. Use nil owners for the global variable store.

- **Parameters**
    - `source_owner` (`GameHandle|CcbDialogueParticipant|nil`, **required**): Value for source owner.
    - `source_key` (`string`, **required**): Native GameHandle/global storage key; callback-context key limits do not apply.
    - `destination_owner` (`GameHandle|CcbDialogueParticipant|nil`, **required**): Value for destination owner.
    - `destination_key` (`string`, **required**): Native GameHandle/global storage key; callback-context key limits do not apply.
- **Returns**
    - `CcbVariableCopyResult`

<!-- ccb-lua-function:CcbVariablesApi.get -->
#### `CcbVariablesApi.get(owner, key)` {#ccbvariablesapi-get}

Perform the get operation on `CcbVariablesApi`.

- **Parameters**
    - `owner` (`GameHandle|CcbDialogueParticipant`, **required**): Explicit live variable-owning creature, item, vehicle, or computer talker.
    - `key` (`string`, **required**): Native actor/item/vehicle/computer storage key; callback-context key limits do not apply.
- **Returns**
    - `CcbVariableReadResult`

<!-- ccb-lua-function:CcbVariablesApi.get_context_number -->
#### `CcbVariablesApi.get_context_number(context, key, options)` {#ccbvariablesapi-get_context_number}

Read the numeric type of a callback slot. Boolean values use native numeric storage (1 or 0). NullValue yields zero without a diagnostic; strings, arrays and absolute map-square coordinates emit the native type diagnostic and yield zero. Array contents are not traversed. With strict=true, incompatible types return variable_type_mismatch without traversing array contents or emitting a type diagnostic.

- **Parameters**
    - `context` (`table<string, any>|nil`, **required**): Value for context.
    - `key` (`string`, **required**): Raw key, including empty, long and embedded-NUL bytes.
    - `options` (`CcbVariableNumberReadOptions`, optional): Value for options.
- **Returns**
    - `CcbVariableNumberReadResult`

<!-- ccb-lua-function:CcbVariablesApi.get_context_string -->
#### `CcbVariablesApi.get_context_string(context, key)` {#ccbvariablesapi-get_context_string}

Read the string type of a callback data slot, preserving missing versus explicit NullValue. Strings retain all bytes. Numbers/booleans, arrays and absolute map-square coordinates emit the same native diag_value string-type diagnostic and return an empty string; NullValue is empty without a diagnostic. Only the outer storage type is queried: Lua tables are array-typed here, and their contents are not copied or validated.

- **Parameters**
    - `context` (`table<string, any>|nil`, **required**): Callback data; nil means all keys are missing.
    - `key` (`string`, **required**): Raw storage key; empty, long, control and embedded-NUL bytes are allowed.
- **Returns**
    - `CcbVariableStringReadResult`

<!-- ccb-lua-function:CcbVariablesApi.get_context_tripoint -->
#### `CcbVariablesApi.get_context_tripoint(context, key)` {#ccbvariablesapi-get_context_tripoint}

Read only the coordinate type of a callback slot; accepted coordinates must be absolute map squares. NullValue yields zero without a diagnostic. Numeric/boolean, string and table values emit the Native type diagnostic and yield zero. Tables are queried as the Native array type without traversing their contents.

- **Parameters**
    - `context` (`table<string, any>|nil`, **required**): Nil means all keys are missing.
    - `key` (`string`, **required**): Raw callback storage key.
- **Returns**
    - `CcbVariableTripointReadResult`

<!-- ccb-lua-function:CcbVariablesApi.get_global -->
#### `CcbVariablesApi.get_global(key)` {#ccbvariablesapi-get_global}

Perform the get global operation on `CcbVariablesApi`.

- **Parameters**
    - `key` (`string`, **required**): Native global storage key; callback-context key limits do not apply.
- **Returns**
    - `CcbVariableReadResult`

<!-- ccb-lua-function:CcbVariablesApi.get_global_number -->
#### `CcbVariablesApi.get_global_number(key, options)` {#ccbvariablesapi-get_global_number}

Read the native numeric type directly, including legacy conversion and type diagnostics. A stored incompatible type emits its native diagnostic and yields zero; no array snapshot limits apply. With strict=true, incompatible types return a structured error instead of emitting a type diagnostic and yielding zero. Legacy conversion retains native caching and diagnostics in either mode.

- **Parameters**
    - `key` (`string`, **required**): Raw native global key.
    - `options` (`CcbVariableNumberReadOptions`, optional): Value for options.
- **Returns**
    - `CcbVariableNumberReadResult`

<!-- ccb-lua-function:CcbVariablesApi.get_global_string -->
#### `CcbVariablesApi.get_global_string(key)` {#ccbvariablesapi-get_global_string}

Read the native string type directly without converting the full stored value through Lua. Preserves native legacy-string conversion and type-mismatch diagnostics; array snapshot limits do not apply.

- **Parameters**
    - `key` (`string`, **required**): Native global storage key; full byte sequences are preserved.
- **Returns**
    - `CcbVariableStringReadResult`

<!-- ccb-lua-function:CcbVariablesApi.get_global_tripoint -->
#### `CcbVariablesApi.get_global_tripoint(key)` {#ccbvariablesapi-get_global_tripoint}

Read a Native global coordinate with the same conversion, presence and diagnostics as get_tripoint.

- **Parameters**
    - `key` (`string`, **required**): Raw native global storage key.
- **Returns**
    - `CcbVariableTripointReadResult`

<!-- ccb-lua-function:CcbVariablesApi.get_number -->
#### `CcbVariablesApi.get_number(owner, key, options)` {#ccbvariablesapi-get_number}

Read an actor, item or vehicle variable directly as a native number, retaining handle validation. Strict reads distinguish type errors from zero/missing; handle errors remain their original error codes.

- **Parameters**
    - `owner` (`GameHandle|CcbDialogueParticipant`, **required**): Creature, item, vehicle, or computer variable owner.
    - `key` (`string`, **required**): Raw native storage key.
    - `options` (`CcbVariableNumberReadOptions`, optional): Value for options.
- **Returns**
    - `CcbVariableNumberReadResult`

<!-- ccb-lua-function:CcbVariablesApi.get_string -->
#### `CcbVariablesApi.get_string(owner, key)` {#ccbvariablesapi-get_string}

Read an actor, item, or vehicle variable as the native string type without converting the full stored value through Lua. Preserves native legacy-string conversion and type-mismatch diagnostics; array snapshot limits do not apply.

- **Parameters**
    - `owner` (`GameHandle|CcbDialogueParticipant`, **required**): Creature, item, vehicle, or computer variable owner.
    - `key` (`string`, **required**): Native storage key; full byte sequences are preserved.
- **Returns**
    - `CcbVariableStringReadResult`

<!-- ccb-lua-function:CcbVariablesApi.get_tripoint -->
#### `CcbVariablesApi.get_tripoint(owner, key)` {#ccbvariablesapi-get_tripoint}

Read a stored Native coordinate, retaining legacy-string conversion and type-mismatch diagnostics. Explicit empty values yield the native zero coordinate; incompatible values yield zero with their native diagnostic. Ordinary strings are not parsed as legacy coordinates; unrelated arrays are not traversed or snapshotted.

- **Parameters**
    - `owner` (`GameHandle|CcbDialogueParticipant`, **required**): Creature, item, vehicle, or computer variable owner; retains handle lifetime checks.
    - `key` (`string`, **required**): Raw native key; empty, long and embedded-NUL bytes are supported.
- **Returns**
    - `CcbVariableTripointReadResult`

<!-- ccb-lua-function:CcbVariablesApi.remove -->
#### `CcbVariablesApi.remove(owner, key, options)` {#ccbvariablesapi-remove}

Perform the remove operation on `CcbVariablesApi`.

- **Parameters**
    - `owner` (`GameHandle|CcbDialogueParticipant`, **required**): Explicit live variable-owning creature, item, vehicle, or computer talker.
    - `key` (`string`, **required**): Native actor/item/vehicle/computer storage key; callback-context key limits do not apply.
    - `options` (`CcbVariableMutationOptions?`, **required**): Value for options.
- **Returns**
    - `CcbResult`: result `value` contains removed; before is present by default and omitted when include_before=false.

<!-- ccb-lua-function:CcbVariablesApi.remove_global -->
#### `CcbVariablesApi.remove_global(key, options)` {#ccbvariablesapi-remove_global}

Perform the remove global operation on `CcbVariablesApi`.

- **Parameters**
    - `key` (`string`, **required**): Native global storage key; callback-context key limits do not apply.
    - `options` (`CcbVariableMutationOptions?`, **required**): Value for options.
- **Returns**
    - `CcbResult`: result `value` contains removed; before is present by default and omitted when include_before=false.

<!-- ccb-lua-function:CcbVariablesApi.resolve -->
#### `CcbVariablesApi.resolve(context, actor, scope, key, participants)` {#ccbvariablesapi-resolve}

For u/npc scope the supplied actor is the owner; scope does not select a dialogue participant. Optional participants select alpha for u and beta for npc, including indirect references. When supplied, an absent participant means missing; otherwise actor remains the explicit owner. All lookup keys, including callback context and var references, use raw native string semantics. Empty, long, ASCII-control and embedded-NUL keys are allowed, including indirect targets.

- **Parameters**
    - `context` (`table<string, any>|nil`, **required**): Callback data for context/var references.
    - `actor` (`GameHandle|CcbDialogueParticipant|nil`, **required**): Explicit owner for actor references.
    - `scope` (`'u'|'npc'|'global'|'context'|'var'`, **required**): Value for scope.
    - `key` (`string`, **required**): Raw native storage key for the selected scope.
    - `participants` (`{alpha: (GameHandle|CcbDialogueParticipant)?, beta: (GameHandle|CcbDialogueParticipant)?}?`, **required**): Value for participants.
- **Returns**
    - `CcbVariableReadResult`

<!-- ccb-lua-function:CcbVariablesApi.set -->
#### `CcbVariablesApi.set(owner, key, value, options)` {#ccbvariablesapi-set}

Write phases and an active callback are required for variable mutations. Actor/global nil writes store an empty native value with exists=true; remove deletes the key. Top-level native strings preserve all bytes; strings in arrays remain bounded. Top-level numbers preserve IEEE double values, including infinity and NaN.

- **Parameters**
    - `owner` (`GameHandle|CcbDialogueParticipant`, **required**): Explicit live variable-owning creature, item, vehicle, or computer talker.
    - `key` (`string`, **required**): Native actor/item/vehicle/computer storage key; callback-context key limits do not apply.
    - `value` (`boolean|number|string|TripointCoord|NullValue|any[]|nil`, **required**): Value for value.
    - `options` (`CcbVariableMutationOptions?`, **required**): Value for options.
- **Returns**
    - `CcbResult`: result `value` contains existed and after; before is present by default and omitted when include_before=false.

<!-- ccb-lua-function:CcbVariablesApi.set_global -->
#### `CcbVariablesApi.set_global(key, value, options)` {#ccbvariablesapi-set_global}

Top-level native strings preserve all bytes; strings in arrays remain bounded. Top-level numbers preserve IEEE double values, including infinity and NaN.

- **Parameters**
    - `key` (`string`, **required**): Native global storage key; callback-context key limits do not apply.
    - `value` (`boolean|number|string|TripointCoord|NullValue|any[]|nil`, **required**): Value for value.
    - `options` (`CcbVariableMutationOptions?`, **required**): Value for options.
- **Returns**
    - `CcbResult`: result `value` contains existed and after; before is present by default and omitted when include_before=false.

<!-- ccb-lua-function:CcbVariablesApi.set_resolved -->
#### `CcbVariablesApi.set_resolved(context, actor, scope, key, value, participants, options)` {#ccbvariablesapi-set_resolved}

For context scope, nil clears the entry; services.types.null retains an empty value. resolve returns exists=true,value=nil for that explicit empty value. Native u/npc/global targets, including var-indirection targets ending there, preserve top-level string bytes. Context writes and nested array strings retain the existing bounded diag-value conversion. All lookup keys, including callback context and var references, use raw native string semantics. Empty, long, ASCII-control and embedded-NUL keys are allowed, including indirect targets. When include_before is false, the prior snapshot is omitted for every scope, including context.

- **Parameters**
    - `context` (`table<string, any>|nil`, **required**): Value for context.
    - `actor` (`GameHandle|CcbDialogueParticipant|nil`, **required**): Explicit owner, including indirect actor references.
    - `scope` (`'u'|'npc'|'global'|'context'|'var'`, **required**): Value for scope.
    - `key` (`string`, **required**): Raw native storage key for the selected scope.
    - `value` (`boolean|number|string|TripointCoord|NullValue|any[]|nil`, **required**): Value for value.
    - `participants` (`{alpha: (GameHandle|CcbDialogueParticipant)?, beta: (GameHandle|CcbDialogueParticipant)?}?`, **required**): Same participant selection as resolve.
    - `options` (`CcbVariableMutationOptions?`, **required**): Same snapshot behavior as set/remove. If passing options without participants, pass nil for participants.
- **Returns**
    - `CcbResult`: result `value` contains existed and after; before is present by default and omitted when include_before=false.

<!-- ccb-lua-function:CcbVariablesApi.set_string_notifying -->
#### `CcbVariablesApi.set_string_notifying(character, key, value)` {#ccbvariablesapi-set_string_notifying}

Store a native Character string and emit its variable-changed event during a writable callback.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character.
    - `key` (`string`, **required**): Raw native storage key.
    - `value` (`string`, **required**): Value for value.
- **Returns**
    - Nothing (side-effect only)

### CcbVehicleDefinitionPage

<!-- ccb-lua-class:CcbVehicleDefinitionPage -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:16676</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16676)

Data structure for ccb vehicle definition page.

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>items</code> | <code>CcbVehicleDefinitionSnapshot[]</code> | Array list for items. |
| <code>offset</code> | <code>integer</code> | Numeric value for offset. |
| <code>limit</code> | <code>integer</code> | Numeric value for limit. |
| <code>total</code> | <code>integer</code> | Numeric value for total. |
| <code>returned</code> | <code>integer</code> | Numeric value for returned. |
| <code>has_more</code> | <code>boolean</code> | Boolean flag for has more. |

### CcbVehicleDefinitionQueryOptions

<!-- ccb-lua-class:CcbVehicleDefinitionQueryOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:436</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L436)

Data structure for ccb vehicle definition query options.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | Numeric value for offset. |
| <code>limit?</code> | <code>integer</code> | Numeric value for limit. |
| <code>query?</code> | <code>string</code> | String or ID for query. |

### CcbVehicleDefinitionSnapshot

<!-- ccb-lua-class:CcbVehicleDefinitionSnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:16671</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16671)

Data structure for ccb vehicle definition snapshot.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>GameId</code> | GameId&lt;vehicle_prototype&gt; |
| <code>name</code> | <code>string</code> | String or ID for name. |
| <code>parts</code> | <code>integer</code> | Numeric value for parts. |

### CcbVehiclePartMutationResult

<!-- ccb-lua-class:CcbVehiclePartMutationResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:16695</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16695)

Data structure for ccb vehicle part mutation result.

**Fields (7):**

| Field | Type | Description |
| --- | --- | --- |
| <code>changed</code> | <code>boolean</code> | Boolean flag for changed. |
| <code>before?</code> | <code>CcbVehiclePartSnapshot</code> | Configuration field for before. |
| <code>after?</code> | <code>CcbVehiclePartSnapshot</code> | Configuration field for after. |
| <code>vehicle</code> | <code>GameHandle</code> | Exact owning Vehicle handle. |
| <code>part?</code> | <code>GameHandle</code> | New/current exact VehiclePart handle when still live. |
| <code>part_stale</code> | <code>boolean</code> | True when the operation removed/replaced the part. |
| <code>part_error?</code> | <code>string</code> | Stable stale diagnostic when no part handle remains. |

### CcbVehiclePartPageOptions

<!-- ccb-lua-class:CcbVehiclePartPageOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:441</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L441)

Data structure for ccb vehicle part page options.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | Numeric value for offset. |
| <code>limit?</code> | <code>integer</code> | Numeric value for limit. |

### CcbVehiclePartServiceResult

<!-- ccb-lua-class:CcbVehiclePartServiceResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:16704</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16704)

Data structure for ccb vehicle part service result.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>status</code> | <code>&quot;cancelled&quot;&#124;&quot;no_vehicle&quot;&#124;&quot;no_value&quot;&#124;&quot;no_output&quot;&#124;&quot;payment_cancelled&quot;&#124;&quot;invalidated&quot;&#124;&quot;repairing&quot;&#124;&quot;removing&quot;&#124;&quot;installing&quot;</code> | Immediate outcome of the service UI; a started activity has not yet completed. |

### CcbVehiclePartSnapshot

<!-- ccb-lua-class:CcbVehiclePartSnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:16618</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16618)

Data structure for ccb vehicle part snapshot.

**Fields (24):**

| Field | Type | Description |
| --- | --- | --- |
| <code>handle?</code> | <code>GameHandle</code> | Exact stable VehiclePart handle; absent for removed, fake, or unidentifiable parts. |
| <code>vehicle</code> | <code>GameHandle</code> | Exact owning Vehicle handle. |
| <code>part_uid?</code> | <code>integer</code> | Stable base-item UID; never a part-index lookup key. |
| <code>index</code> | <code>integer</code> | Current diagnostic ordering only; never an identity. |
| <code>id</code> | <code>GameId</code> | GameId&lt;vehicle_part&gt; |
| <code>location</code> | <code>GameId</code> | GameId&lt;vehicle_part_location&gt; |
| <code>name</code> | <code>string</code> | Detached bounded part name. |
| <code>mount</code> | <code>table&lt;string, integer&gt;</code> | Stable mount coordinates for diagnostics. |
| <code>position</code> | <code>TripointCoord</code> | Current absolute map-square position. |
| <code>variant</code> | <code>string</code> | String or ID for variant. |
| <code>direction_degrees</code> | <code>number</code> | Part-relative orientation, in degrees. |
| <code>hp</code> | <code>integer</code> | Numeric value for hp. |
| <code>durability</code> | <code>integer</code> | Numeric value for durability. |
| <code>damage_percent</code> | <code>number</code> | Numeric value for damage percent. |
| <code>broken</code> | <code>boolean</code> | Boolean flag for broken. |
| <code>available</code> | <code>boolean</code> | Boolean flag for available. |
| <code>enabled</code> | <code>boolean</code> | Boolean flag for enabled. |
| <code>removed</code> | <code>boolean</code> | Boolean flag for removed. |
| <code>fake</code> | <code>boolean</code> | Boolean flag for fake. |
| <code>engine?</code> | <code>table&lt;string, any&gt;</code> | Detached engine metadata including rated_shaft_power_watts, current rpm and optional typical_acceleration benchmark. |
| <code>transmission?</code> | <code>VehiclePartTransmissionOptions</code> | Detached gearbox ratios and type. |
| <code>tire?</code> | <code>VehiclePartTireOptions</code> | Detached tire data, plus overall_diameter_m. |
| <code>features</code> | <code>table&lt;string, boolean&gt;</code> | Mapping table for features. |
| <code>ammo?</code> | <code>table&lt;string, any&gt;</code> | Mapping table for ammo. |

### CcbVehiclePartsPage

<!-- ccb-lua-class:CcbVehiclePartsPage -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:16644</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16644)

Data structure for ccb vehicle parts page.

**Fields (8):**

| Field | Type | Description |
| --- | --- | --- |
| <code>items</code> | <code>CcbVehiclePartSnapshot[]</code> | Dense bounded native-order snapshots. |
| <code>offset</code> | <code>integer</code> | Requested diagnostic offset, not an identity cursor. |
| <code>limit</code> | <code>integer</code> | Bounded page limit. |
| <code>total</code> | <code>integer</code> | Current count of matching parts at query time. |
| <code>returned</code> | <code>integer</code> | Number of returned parts. |
| <code>has_more</code> | <code>boolean</code> | Whether another bounded page existed at query time. |
| <code>include_fake</code> | <code>boolean</code> | Boolean flag for include fake. |
| <code>include_removed</code> | <code>boolean</code> | Boolean flag for include removed. |

### CcbVehicleSnapshot

<!-- ccb-lua-class:CcbVehicleSnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:16654</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16654)

Data structure for ccb vehicle snapshot.

**Fields (15):**

| Field | Type | Description |
| --- | --- | --- |
| <code>name</code> | <code>string</code> | String or ID for name. |
| <code>display_name</code> | <code>string</code> | String or ID for display name. |
| <code>prototype</code> | <code>GameId</code> | GameId&lt;vehicle_prototype&gt; |
| <code>position</code> | <code>TripointCoord</code> | 3D map coordinate for position. |
| <code>parts</code> | <code>integer</code> | Current part count; part identity is exposed only by `vehicles.parts`. |
| <code>real_parts</code> | <code>integer</code> | Numeric value for real parts. |
| <code>power</code> | <code>table&lt;string, any&gt;</code> | Detached battery/power capacity snapshot. |
| <code>owner?</code> | <code>GameId</code> | Owning GameId&lt;faction&gt; when present. |
| <code>old_owner?</code> | <code>GameId</code> | Previous owning GameId&lt;faction&gt; when present. |
| <code>unloaded_mass</code> | <code>UnitValue</code> | Unloaded vehicle mass. |
| <code>friendly_passengers</code> | <code>integer</code> | Number of friendly passengers aboard. |
| <code>hostile_passengers</code> | <code>integer</code> | Number of hostile passengers aboard. |
| <code>state</code> | <code>table&lt;string, any&gt;</code> | Detached vehicle state. |
| <code>motion</code> | <code>table&lt;string, any&gt;</code> | Detached motion state including gear/load, drive_layout, shaft_power_watts, wheel_power_watts and combined driveline_efficiency. |
| <code>lift</code> | <code>table&lt;string, any&gt;</code> | Detached lift state. |

### CcbVehicleSpawnOptions

<!-- ccb-lua-class:CcbVehicleSpawnOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:16684</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16684)

Data structure for ccb vehicle spawn options.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>rotation_degrees?</code> | <code>integer</code> | Numeric value for rotation degrees. |
| <code>fuel_percent?</code> | <code>integer</code> | Numeric value for fuel percent. |
| <code>status?</code> | <code>integer</code> | Numeric value for status. |
| <code>merge_wrecks?</code> | <code>boolean</code> | Boolean flag for merge wrecks. |
| <code>owner?</code> | <code>GameId</code> | GameId&lt;faction&gt; |

### CcbVehicleSpawnResult

<!-- ccb-lua-class:CcbVehicleSpawnResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:16691</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16691)

Data structure for ccb vehicle spawn result.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>handle</code> | <code>GameHandle</code> | New exact Vehicle handle. |
| <code>vehicle</code> | <code>CcbVehicleSnapshot</code> | Detached vehicle snapshot. |

### CcbVehicleStopOptions

<!-- ccb-lua-class:CcbVehicleStopOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:445</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L445)

Data structure for ccb vehicle stop options.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>disable_cruise?</code> | <code>boolean</code> | Boolean flag for disable cruise. |

### CcbVehicleTeleportOptions

<!-- ccb-lua-class:CcbVehicleTeleportOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:16810</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16810)

Data structure for ccb vehicle teleport options.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>force?</code> | <code>boolean</code> | Skip collision checks when teleporting. |

### CcbVehicleValueOptions

<!-- ccb-lua-class:CcbVehicleValueOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:448</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L448)

Data structure for ccb vehicle value options.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>post_cataclysm?</code> | <code>boolean</code> | Boolean flag for post cataclysm. |

### CcbVehiclesApi

<!-- ccb-lua-class:CcbVehiclesApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:16708</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16708)

Data structure for ccb vehicles api.

**Functions & Methods (22):**

<!-- ccb-lua-function:CcbVehiclesApi.definition -->
#### `CcbVehiclesApi.definition(id)` {#ccbvehiclesapi-definition}

Perform the definition operation on `CcbVehiclesApi`.

- **Parameters**
    - `id` (`GameId`, **required**): GameId&lt;vehicle_prototype&gt;
- **Returns**
    - `CcbVehicleDefinitionSnapshot`: snapshot Bare detached prototype snapshot.

<!-- ccb-lua-function:CcbVehiclesApi.definitions -->
#### `CcbVehiclesApi.definitions(options)` {#ccbvehiclesapi-definitions}

Perform the definitions operation on `CcbVehiclesApi`.

- **Parameters**
    - `options` (`CcbVehicleDefinitionQueryOptions`, optional): Value for options.
- **Returns**
    - `CcbVehicleDefinitionPage`: page Bare bounded page of detached prototype snapshots.

<!-- ccb-lua-function:CcbVehiclesApi.destroy -->
#### `CcbVehiclesApi.destroy(vehicle)` {#ccbvehiclesapi-destroy}

Perform the destroy operation on `CcbVehiclesApi`.

- **Parameters**
    - `vehicle` (`GameHandle`, **required**): Exact live Vehicle handle.
- **Returns**
    - `CcbResult`: result `value.handle_stale` is always true after destruction.

<!-- ccb-lua-function:CcbVehiclesApi.fuels -->
#### `CcbVehiclesApi.fuels(vehicle)` {#ccbvehiclesapi-fuels}

Perform the fuels operation on `CcbVehiclesApi`.

- **Parameters**
    - `vehicle` (`GameHandle`, **required**): Exact live Vehicle handle.
- **Returns**
    - `CcbResult`: result `value` is a bounded detached fuel page.

<!-- ccb-lua-function:CcbVehiclesApi.get -->
#### `CcbVehiclesApi.get(vehicle)` {#ccbvehiclesapi-get}

Perform the get operation on `CcbVehiclesApi`.

- **Parameters**
    - `vehicle` (`GameHandle`, **required**): Exact live Vehicle handle.
- **Returns**
    - `CcbResult`: result `value` is a detached CcbVehicleSnapshot.

<!-- ccb-lua-function:CcbVehiclesApi.has_part_flag -->
#### `CcbVehiclesApi.has_part_flag(vehicle, flag, enabled)` {#ccbvehiclesapi-has_part_flag}

Perform the has part flag operation on `CcbVehiclesApi`.

- **Parameters**
    - `vehicle` (`GameHandle`, **required**): Exact live Vehicle handle.
    - `flag` (`string`, **required**): Value for flag.
    - `enabled` (`boolean`, optional): Value for enabled.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbVehiclesApi.is_player_controlling -->
#### `CcbVehiclesApi.is_player_controlling(vehicle)` {#ccbvehiclesapi-is_player_controlling}

Perform the is player controlling operation on `CcbVehiclesApi`.

- **Parameters**
    - `vehicle` (`GameHandle`, **required**): Exact live Vehicle handle.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbVehiclesApi.loaded -->
#### `CcbVehiclesApi.loaded(options)` {#ccbvehiclesapi-loaded}

List loaded vehicles matching optional spatial filters.

- **Parameters**
    - `options` (`CcbVehiclesLoadedOptions`, optional): Value for options.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbVehiclesApi.open_part_service -->
#### `CcbVehiclesApi.open_part_service(vehicle, mechanic, repair_multiplier, install_multiplier)` {#ccbvehiclesapi-open_part_service}

Open the native vehicle-service UI for any Mod's chosen vehicle and mechanic; requires a writable runtime phase. The vehicle must belong to the current player and must not be under the player's control. Offers single-part repair, removal, installation, and rectangular batch installation of one part type. The BATCH_INSTALL action selects an inclusive rectangle of at most 4096 mount positions. When some positions and parts remain available, incompatible positions and shortages each require a choice to cancel or install partially. Joint installation constraints can still reject the resulting order. Accepted partial orders charge and reserve parts only for actual installations, with time based on that count. Returns after cancellation or activity assignment. UI cancellation returns ok=true with status="cancelled"; payment cancellation uses "payment_cancelled". Handle failures return ok=false; invalid multipliers raise an error. Uses the supplied mechanic's stock, trading prices, and credit ledger. Removal requires a loaded f_counter near the mechanic in their faction's VEHICLE_SERVICE_OUTPUT zone. No Mod identity or NPC template is required.

- **Parameters**
    - `vehicle` (`GameHandle`, **required**): Exact live Vehicle handle.
    - `mechanic` (`GameHandle`, **required**): Exact live NPC/Character mechanic handle resolving to an NPC.
    - `repair_multiplier` (`number`, optional): Finite value in (0, 1000]; defaults to 1.
    - `install_multiplier` (`number`, optional): Finite value in (0, 1000]; defaults to 1.
- **Returns**
    - `CcbResult`: result `value` is a CcbVehiclePartServiceResult.

<!-- ccb-lua-function:CcbVehiclesApi.parts -->
#### `CcbVehiclesApi.parts(vehicle, options)` {#ccbvehiclesapi-parts}

Perform the parts operation on `CcbVehiclesApi`.

- **Parameters**
    - `vehicle` (`GameHandle`, **required**): Exact live Vehicle handle.
    - `options` (`CcbVehiclePartPageOptions`, optional): `offset`/`limit` page diagnostics; returned part handles are stable and exact.
- **Returns**
    - `CcbResult`: result `value` is a CcbVehiclePartsPage.

<!-- ccb-lua-function:CcbVehiclesApi.prototype_value -->
#### `CcbVehiclesApi.prototype_value(id, post_cataclysm)` {#ccbvehiclesapi-prototype_value}

Perform the prototype value operation on `CcbVehiclesApi`.

- **Parameters**
    - `id` (`GameId`, **required**): GameId&lt;vehicle_prototype&gt;
    - `post_cataclysm` (`boolean`, optional): Value for post cataclysm.
- **Returns**
    - `integer`

<!-- ccb-lua-function:CcbVehiclesApi.quote_full_repair -->
#### `CcbVehiclesApi.quote_full_repair(vehicle, mechanic, repair_multiplier)` {#ccbvehiclesapi-quote_full_repair}

Perform the quote full repair operation on `CcbVehiclesApi`.

- **Parameters**
    - `vehicle` (`GameHandle`, **required**): Exact live Vehicle handle.
    - `mechanic` (`GameHandle`, **required**): Exact live NPC/Character mechanic handle.
    - `repair_multiplier` (`number`, optional): Value for repair multiplier.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbVehiclesApi.rename -->
#### `CcbVehiclesApi.rename(vehicle, name)` {#ccbvehiclesapi-rename}

Perform the rename operation on `CcbVehiclesApi`.

- **Parameters**
    - `vehicle` (`GameHandle`, **required**): Exact live Vehicle handle.
    - `name` (`string`, **required**): Bounded vehicle name.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbVehiclesApi.set_cruise_velocity -->
#### `CcbVehiclesApi.set_cruise_velocity(vehicle, velocity)` {#ccbvehiclesapi-set_cruise_velocity}

Perform the set cruise velocity operation on `CcbVehiclesApi`.

- **Parameters**
    - `vehicle` (`GameHandle`, **required**): Exact live Vehicle handle.
    - `velocity` (`integer`, **required**): Value for velocity.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbVehiclesApi.set_owner -->
#### `CcbVehiclesApi.set_owner(vehicle, owner)` {#ccbvehiclesapi-set_owner}

Perform the set owner operation on `CcbVehiclesApi`.

- **Parameters**
    - `vehicle` (`GameHandle`, **required**): Exact live Vehicle handle.
    - `owner` (`GameId`, **required**): GameId&lt;faction&gt;
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbVehiclesApi.set_part_enabled -->
#### `CcbVehiclesApi.set_part_enabled(vehicle, part, enabled)` {#ccbvehiclesapi-set_part_enabled}

Perform the set part enabled operation on `CcbVehiclesApi`.

- **Parameters**
    - `vehicle` (`GameHandle`, **required**): Exact live Vehicle handle.
    - `part` (`GameHandle`, **required**): Exact stable VehiclePart handle returned by `vehicles.parts` and owned by `vehicle`.
    - `enabled` (`boolean`, **required**): Value for enabled.
- **Returns**
    - `CcbResult`: result `value` is a CcbVehiclePartMutationResult; stale/replaced parts return no writable handle.

<!-- ccb-lua-function:CcbVehiclesApi.set_tracking -->
#### `CcbVehiclesApi.set_tracking(vehicle, enabled)` {#ccbvehiclesapi-set_tracking}

Perform the set tracking operation on `CcbVehiclesApi`.

- **Parameters**
    - `vehicle` (`GameHandle`, **required**): Exact live Vehicle handle.
    - `enabled` (`boolean`, **required**): Value for enabled.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbVehiclesApi.spawn -->
#### `CcbVehiclesApi.spawn(prototype, position, options)` {#ccbvehiclesapi-spawn}

Perform the spawn operation on `CcbVehiclesApi`.

- **Parameters**
    - `prototype` (`GameId`, **required**): GameId&lt;vehicle_prototype&gt;
    - `position` (`TripointCoord`, **required**): Explicit absolute map-square spawn position.
    - `options` (`CcbVehicleSpawnOptions`, optional): Value for options.
- **Returns**
    - `CcbResult`: result `value` is a CcbVehicleSpawnResult.

<!-- ccb-lua-function:CcbVehiclesApi.start_full_repair -->
#### `CcbVehiclesApi.start_full_repair(vehicle, mechanic, repair_multiplier)` {#ccbvehiclesapi-start_full_repair}

Perform the start full repair operation on `CcbVehiclesApi`.

- **Parameters**
    - `vehicle` (`GameHandle`, **required**): Exact live Vehicle handle.
    - `mechanic` (`GameHandle`, **required**): Exact live NPC/Character mechanic handle.
    - `repair_multiplier` (`number`, optional): Value for repair multiplier.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbVehiclesApi.stop -->
#### `CcbVehiclesApi.stop(vehicle, options)` {#ccbvehiclesapi-stop}

Perform the stop operation on `CcbVehiclesApi`.

- **Parameters**
    - `vehicle` (`GameHandle`, **required**): Exact live Vehicle handle.
    - `options` (`CcbVehicleStopOptions`, optional): Value for options.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbVehiclesApi.teleport -->
#### `CcbVehiclesApi.teleport(vehicle, destination, options)` {#ccbvehiclesapi-teleport}

Teleport a loaded live vehicle to an absolute map-square destination.

- **Parameters**
    - `vehicle` (`GameHandle`, **required**): Exact live Vehicle handle.
    - `destination` (`TripointCoord`, **required**): Absolute map-square destination.
    - `options` (`CcbVehicleTeleportOptions`, optional): Value for options.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbVehiclesApi.value -->
#### `CcbVehiclesApi.value(vehicle, options)` {#ccbvehiclesapi-value}

Perform the value operation on `CcbVehiclesApi`.

- **Parameters**
    - `vehicle` (`GameHandle`, **required**): Exact live Vehicle handle.
    - `options` (`CcbVehicleValueOptions`, optional): Value for options.
- **Returns**
    - `CcbResult`

### CcbVehiclesLoadedOptions

<!-- ccb-lua-class:CcbVehiclesLoadedOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:16804</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16804)

Data structure for ccb vehicles loaded options.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>center?</code> | <code>TripointCoord</code> | Absolute map-square center; defaults to the avatar position. |
| <code>radius?</code> | <code>integer</code> | Non-negative Chebyshev distance radius around center. |
| <code>z_min?</code> | <code>integer</code> | Inclusive minimum z-level. |
| <code>z_max?</code> | <code>integer</code> | Inclusive maximum z-level. |

### CcbVisibleMonsterSummary

<!-- ccb-lua-class:CcbVisibleMonsterSummary -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:20611</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20611)

Data structure for ccb visible monster summary.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>direction</code> | <code>string</code> | Native cardinal direction id. |
| <code>count</code> | <code>integer</code> | Total visible monsters counted in the direction. |
| <code>type_count</code> | <code>integer</code> | Number of distinct visible monster types in the direction. |
| <code>present</code> | <code>boolean</code> | Whether at least one visible monster type exists in the direction. |
| <code>dangerous</code> | <code>boolean</code> | Native safe-mode danger state in the direction. |

### CcbVitaminDefinitionQuery

<!-- ccb-lua-class:CcbVitaminDefinitionQuery -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:20766</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20766)

Data structure for ccb vitamin definition query.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | Numeric value for offset. |
| <code>limit?</code> | <code>integer</code> | Numeric value for limit. |
| <code>query?</code> | <code>string</code> | Filter identifier or translated name. |
| <code>order?</code> | <code>&quot;id&quot;&#124;&quot;native&quot;</code> | Default id; native preserves loaded registry order after filtering. |

### CcbVitaminStateQueryOptions

<!-- ccb-lua-class:CcbVitaminStateQueryOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:20772</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20772)

Data structure for ccb vitamin state query options.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | Non-negative page offset. |
| <code>limit?</code> | <code>integer</code> | Bounded page limit. |
| <code>query?</code> | <code>string</code> | Optional substring filter. |

### CcbVitaminsApi

<!-- ccb-lua-class:CcbVitaminsApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:20777</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20777)

Data structure for ccb vitamins api.

**Functions & Methods (7):**

<!-- ccb-lua-function:CcbVitaminsApi.definition -->
#### `CcbVitaminsApi.definition(id)` {#ccbvitaminsapi-definition}

Perform the definition operation on `CcbVitaminsApi`.

- **Parameters**
    - `id` (`GameId`, **required**): GameId&lt;vitamin&gt;.
- **Returns**
    - `table`: Detached vitamin definition snapshot.

<!-- ccb-lua-function:CcbVitaminsApi.definitions -->
#### `CcbVitaminsApi.definitions(options)` {#ccbvitaminsapi-definitions}

Read detached vitamin definitions with bounded pagination.

- **Parameters**
    - `options` (`CcbVitaminDefinitionQuery`, optional): Value for options.
- **Returns**
    - `table`: page Contains items, total, offset, limit, returned and has_more; items contain vitamin GameIds in id.

<!-- ccb-lua-function:CcbVitaminsApi.get -->
#### `CcbVitaminsApi.get(character, id)` {#ccbvitaminsapi-get}

Perform the get operation on `CcbVitaminsApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character.
    - `id` (`GameId`, **required**): GameId&lt;vitamin&gt;.
- **Returns**
    - `CcbResult`: result `value` is a detached vitamin state snapshot.

<!-- ccb-lua-function:CcbVitaminsApi.list -->
#### `CcbVitaminsApi.list(character, options)` {#ccbvitaminsapi-list}

Perform the list operation on `CcbVitaminsApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character.
    - `options` (`CcbVitaminStateQueryOptions`, optional): Value for options.
- **Returns**
    - `CcbResult`: result `value` is a bounded page of vitamin state snapshots.

<!-- ccb-lua-function:CcbVitaminsApi.modify -->
#### `CcbVitaminsApi.modify(character, id, delta)` {#ccbvitaminsapi-modify}

Perform the modify operation on `CcbVitaminsApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character.
    - `id` (`GameId`, **required**): GameId&lt;vitamin&gt;.
    - `delta` (`integer`, **required**): Signed vitamin delta.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbVitaminsApi.reset_daily -->
#### `CcbVitaminsApi.reset_daily(character, id)` {#ccbvitaminsapi-reset_daily}

Perform the reset daily operation on `CcbVitaminsApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character.
    - `id` (`GameId`, **required**): GameId&lt;vitamin&gt;.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbVitaminsApi.set -->
#### `CcbVitaminsApi.set(character, id, amount)` {#ccbvitaminsapi-set}

Perform the set operation on `CcbVitaminsApi`.

- **Parameters**
    - `character` (`GameHandle`, **required**): Exact live Character.
    - `id` (`GameId`, **required**): GameId&lt;vitamin&gt;.
    - `amount` (`integer`, **required**): Target vitamin amount.
- **Returns**
    - `CcbResult`

### CcbWeatherApi

<!-- ccb-lua-class:CcbWeatherApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15630</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15630)

Data structure for ccb weather api.

**Functions & Methods (21):**

<!-- ccb-lua-function:CcbWeatherApi.activate_lightning -->
#### `CcbWeatherApi.activate_lightning()` {#ccbweatherapi-activate_lightning}

Perform the activate lightning operation on `CcbWeatherApi`.

- **Parameters**
    - None
- **Returns**
    - `CcbResult`: result `value` is a CcbWeatherCurrentSnapshot.

<!-- ccb-lua-function:CcbWeatherApi.append_light_event -->
#### `CcbWeatherApi.append_light_event(level, duration, key)` {#ccbweatherapi-append_light_event}

Perform the append light event operation on `CcbWeatherApi`.

- **Parameters**
    - `level` (`integer`, **required**): Native signed timed-event strength.
    - `duration` (`TimeDuration`, **required**): Signed duration before the native one-second expiry offset.
    - `key` (`string`, optional): Native timed-event key; every call appends, including duplicate keys.
- **Returns**
    - `CcbResult`: result `value` is a CcbWeatherLightOverrideResult with `replaced` always false.

<!-- ccb-lua-function:CcbWeatherApi.clear_override -->
#### `CcbWeatherApi.clear_override()` {#ccbweatherapi-clear_override}

Perform the clear override operation on `CcbWeatherApi`.

- **Parameters**
    - None
- **Returns**
    - `CcbResult`: result `value` is a CcbWeatherCurrentSnapshot.

<!-- ccb-lua-function:CcbWeatherApi.clear_overrides -->
#### `CcbWeatherApi.clear_overrides()` {#ccbweatherapi-clear_overrides}

Perform the clear overrides operation on `CcbWeatherApi`.

- **Parameters**
    - None
- **Returns**
    - `CcbResult`: result `value` is a CcbWeatherCurrentSnapshot.

<!-- ccb-lua-function:CcbWeatherApi.clear_temperature_override -->
#### `CcbWeatherApi.clear_temperature_override()` {#ccbweatherapi-clear_temperature_override}

Perform the clear temperature override operation on `CcbWeatherApi`.

- **Parameters**
    - None
- **Returns**
    - `CcbResult`: result `value` is a CcbWeatherCurrentSnapshot.

<!-- ccb-lua-function:CcbWeatherApi.current -->
#### `CcbWeatherApi.current()` {#ccbweatherapi-current}

Perform the current operation on `CcbWeatherApi`.

- **Parameters**
    - None
- **Returns**
    - `CcbWeatherCurrentSnapshot`: result Detached current-weather snapshot.
- **Example** (Read the current weather)

  ```lua
  local ccb = require("ccb")
  local weather = ccb.services.weather.current()
  if weather.ok then
      -- 读取 weather.value 里的天气详情
  end
  ```

<!-- ccb-lua-function:CcbWeatherApi.forecast -->
#### `CcbWeatherApi.forecast(options)` {#ccbweatherapi-forecast}

Perform the forecast operation on `CcbWeatherApi`.

- **Parameters**
    - `options` (`CcbWeatherForecastOptions`, optional): Value for options.
- **Returns**
    - `CcbWeatherForecastPage`: result Detached bounded forecast page.

<!-- ccb-lua-function:CcbWeatherApi.generator -->
#### `CcbWeatherApi.generator()` {#ccbweatherapi-generator}

Perform the generator operation on `CcbWeatherApi`.

- **Parameters**
    - None
- **Returns**
    - `CcbWeatherGeneratorSnapshot`: result Detached weather-generator snapshot.

<!-- ccb-lua-function:CcbWeatherApi.limits -->
#### `CcbWeatherApi.limits()` {#ccbweatherapi-limits}

Perform the limits operation on `CcbWeatherApi`.

- **Parameters**
    - None
- **Returns**
    - `CcbWeatherLimits`: result Detached weather API limits.

<!-- ccb-lua-function:CcbWeatherApi.override_light -->
#### `CcbWeatherApi.override_light(level, duration, key)` {#ccbweatherapi-override_light}

Perform the override light operation on `CcbWeatherApi`.

- **Parameters**
    - `level` (`integer`, **required**): Value for level.
    - `duration` (`TimeDuration`, **required**): Value for duration.
    - `key` (`string`, optional): Value for key.
- **Returns**
    - `CcbResult`: result `value` is a CcbWeatherLightOverrideResult.

<!-- ccb-lua-function:CcbWeatherApi.refresh -->
#### `CcbWeatherApi.refresh()` {#ccbweatherapi-refresh}

Perform the refresh operation on `CcbWeatherApi`.

- **Parameters**
    - None
- **Returns**
    - `CcbResult`: result `value` is a CcbWeatherCurrentSnapshot.

<!-- ccb-lua-function:CcbWeatherApi.request_update -->
#### `CcbWeatherApi.request_update()` {#ccbweatherapi-request_update}

Make the normal weather update due this turn without immediately recomputing weather.

- **Parameters**
    - None
- **Returns**
    - Nothing (side-effect only)

<!-- ccb-lua-function:CcbWeatherApi.set_current_temperature -->
#### `CcbWeatherApi.set_current_temperature(temperature)` {#ccbweatherapi-set_current_temperature}

Change the current weather sample and clear temperature caches. Normal weather refresh can replace the sample.

- **Parameters**
    - `temperature` (`UnitValue`, **required**): UnitValue&lt;temperature&gt;, within 0..1000 kelvin.
- **Returns**
    - `CcbResult`: result `value` is true after changing the sample.

<!-- ccb-lua-function:CcbWeatherApi.set_humidity -->
#### `CcbWeatherApi.set_humidity(humidity)` {#ccbweatherapi-set_humidity}

Change the current weather humidity sample and clear temperature caches.

- **Parameters**
    - `humidity` (`number`, **required**): Finite humidity value within -1000..1000.
- **Returns**
    - `CcbResult`: result `value` is true after changing the sample.

<!-- ccb-lua-function:CcbWeatherApi.set_override -->
#### `CcbWeatherApi.set_override(id)` {#ccbweatherapi-set_override}

Perform the set override operation on `CcbWeatherApi`.

- **Parameters**
    - `id` (`GameId`, **required**): GameId&lt;weather_type&gt;
- **Returns**
    - `CcbResult`: result `value` is a CcbWeatherCurrentSnapshot.

<!-- ccb-lua-function:CcbWeatherApi.set_pressure -->
#### `CcbWeatherApi.set_pressure(pressure)` {#ccbweatherapi-set_pressure}

Change the current weather pressure sample and clear temperature caches.

- **Parameters**
    - `pressure` (`number`, **required**): Finite pressure value within -10000..100000.
- **Returns**
    - `CcbResult`: result `value` is true after changing the sample.

<!-- ccb-lua-function:CcbWeatherApi.set_temperature_override -->
#### `CcbWeatherApi.set_temperature_override(temperature)` {#ccbweatherapi-set_temperature_override}

Perform the set temperature override operation on `CcbWeatherApi`.

- **Parameters**
    - `temperature` (`UnitValue`, **required**): UnitValue&lt;temperature&gt;
- **Returns**
    - `CcbResult`: result `value` is a CcbWeatherCurrentSnapshot.

<!-- ccb-lua-function:CcbWeatherApi.set_wind -->
#### `CcbWeatherApi.set_wind(options)` {#ccbweatherapi-set_wind}

Perform the set wind operation on `CcbWeatherApi`.

- **Parameters**
    - `options` (`CcbWeatherWindOptions`, **required**): Value for options.
- **Returns**
    - `CcbResult`: result `value` is a CcbWeatherCurrentSnapshot.

<!-- ccb-lua-function:CcbWeatherApi.set_windpower -->
#### `CcbWeatherApi.set_windpower(windpower)` {#ccbweatherapi-set_windpower}

Change the current weather sample windpower and clear temperature caches.

- **Parameters**
    - `windpower` (`number`, **required**): Finite windpower value within -1000..1000.
- **Returns**
    - `CcbResult`: result `value` is true after changing the sample.

<!-- ccb-lua-function:CcbWeatherApi.type -->
#### `CcbWeatherApi.type(id)` {#ccbweatherapi-type}

Perform the type operation on `CcbWeatherApi`.

- **Parameters**
    - `id` (`GameId`, **required**): GameId&lt;weather_type&gt;
- **Returns**
    - `CcbWeatherTypeSnapshot`: result Detached weather-type snapshot.

<!-- ccb-lua-function:CcbWeatherApi.types -->
#### `CcbWeatherApi.types(options)` {#ccbweatherapi-types}

Perform the types operation on `CcbWeatherApi`.

- **Parameters**
    - `options` (`CcbWeatherListOptions`, optional): Value for options.
- **Returns**
    - `CcbWeatherListPage`: result Detached bounded weather-type page.

### CcbWeatherCurrentSnapshot

<!-- ccb-lua-class:CcbWeatherCurrentSnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15551</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15551)

Data structure for ccb weather current snapshot.

**Fields (14):**

| Field | Type | Description |
| --- | --- | --- |
| <code>weather</code> | <code>GameId</code> | GameId&lt;weather_type&gt; Current weather id. |
| <code>type?</code> | <code>CcbWeatherTypeSnapshot</code> | Current weather definition, when valid. |
| <code>temperature</code> | <code>UnitValue</code> | Current temperature UnitValue&lt;temperature&gt; in kelvins. |
| <code>temperature_c</code> | <code>number</code> | Current temperature in Celsius. |
| <code>wind_speed_mph</code> | <code>integer</code> | Numeric value for wind speed mph. |
| <code>wind_direction_degrees</code> | <code>integer</code> | Numeric value for wind direction degrees. |
| <code>next_update</code> | <code>TimePoint</code> | Configuration field for next update. |
| <code>changed</code> | <code>boolean</code> | Boolean flag for changed. |
| <code>lightning_active</code> | <code>boolean</code> | Boolean flag for lightning active. |
| <code>weather_override?</code> | <code>GameId</code> | GameId&lt;weather_type&gt; Active weather override, when present. |
| <code>temperature_override?</code> | <code>UnitValue</code> | Temperature override UnitValue&lt;temperature&gt;, when present. |
| <code>wind_speed_override_mph?</code> | <code>integer</code> | Wind-speed override, when present. |
| <code>wind_direction_override_degrees?</code> | <code>integer</code> | Wind-direction override, when present. |
| <code>precise</code> | <code>CcbWeatherPointSnapshot</code> | Precise current weather sample. |

### CcbWeatherForecastOptions

<!-- ccb-lua-class:CcbWeatherForecastOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15598</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15598)

Data structure for ccb weather forecast options.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>start?</code> | <code>TimePoint</code> | Forecast start; defaults to the current turn. |
| <code>position?</code> | <code>TripointCoord</code> | Absolute map-square position; defaults to the avatar position. |
| <code>step?</code> | <code>TimeDuration</code> | Forecast step, from 1 minute through 24 hours. |
| <code>limit?</code> | <code>integer</code> | Number of samples, bounded to 0..168. |
| <code>respect_override?</code> | <code>boolean</code> | Whether the weather override affects conditions. |

### CcbWeatherForecastPage

<!-- ccb-lua-class:CcbWeatherForecastPage -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15605</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15605)

Data structure for ccb weather forecast page.

**Fields (7):**

| Field | Type | Description |
| --- | --- | --- |
| <code>items</code> | <code>CcbWeatherPointSnapshot[]</code> | Dense forecast samples. |
| <code>returned</code> | <code>integer</code> | Number of samples returned. |
| <code>limit</code> | <code>integer</code> | Effective sample limit. |
| <code>start</code> | <code>TimePoint</code> | Effective forecast start. |
| <code>step</code> | <code>TimeDuration</code> | Effective forecast step. |
| <code>position</code> | <code>TripointCoord</code> | Effective absolute map-square position. |
| <code>respected_override</code> | <code>boolean</code> | Whether an active weather override was applied. |

### CcbWeatherGeneratorSnapshot

<!-- ccb-lua-class:CcbWeatherGeneratorSnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15583</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15583)

Data structure for ccb weather generator snapshot.

**Fields (13):**

| Field | Type | Description |
| --- | --- | --- |
| <code>climate_station</code> | <code>string</code> | Station id, or an empty string when station-based climate is disabled. |
| <code>id</code> | <code>GameId</code> | GameId&lt;weather_generator&gt; |
| <code>loaded</code> | <code>boolean</code> | Whether the native generator was loaded. |
| <code>base_temperature_c</code> | <code>number</code> | Numeric value for base temperature c. |
| <code>base_humidity</code> | <code>number</code> | Numeric value for base humidity. |
| <code>base_pressure</code> | <code>number</code> | Numeric value for base pressure. |
| <code>base_wind_mph</code> | <code>number</code> | Numeric value for base wind mph. |
| <code>wind_distribution_peaks</code> | <code>integer</code> | Numeric value for wind distribution peaks. |
| <code>wind_season_variation</code> | <code>integer</code> | Numeric value for wind season variation. |
| <code>seasonal</code> | <code>CcbWeatherSeasonalSnapshot</code> | Configuration field for seasonal. |
| <code>blacklist</code> | <code>CcbWeatherStringPage</code> | Configuration field for blacklist. |
| <code>whitelist</code> | <code>CcbWeatherStringPage</code> | Configuration field for whitelist. |
| <code>sorted_weather</code> | <code>CcbWeatherTypeIdPage</code> | Configuration field for sorted weather. |

### CcbWeatherLightOverrideResult

<!-- ccb-lua-class:CcbWeatherLightOverrideResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15660</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15660)

Data structure for ccb weather light override result.

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>level</code> | <code>integer</code> | Applied custom-light level. |
| <code>duration</code> | <code>TimeDuration</code> | Requested custom-light duration. |
| <code>expires_at</code> | <code>TimePoint</code> | Custom-light expiration time. |
| <code>key</code> | <code>string</code> | Custom-light coordination key, or an empty string. |
| <code>accepted</code> | <code>boolean</code> | Whether the custom-light override was accepted. |
| <code>replaced</code> | <code>boolean</code> | Whether an existing keyed event was replaced; append_light_event always returns false. |

### CcbWeatherLimits

<!-- ccb-lua-class:CcbWeatherLimits -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15614</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15614)

Data structure for ccb weather limits.

**Fields (14):**

| Field | Type | Description |
| --- | --- | --- |
| <code>catalog_limit</code> | <code>integer</code> | Maximum weather-type page size. |
| <code>maximum_catalog_offset</code> | <code>integer</code> | Maximum weather-type catalog offset. |
| <code>maximum_nested_values</code> | <code>integer</code> | Maximum nested values returned by the weather API. |
| <code>forecast_limit</code> | <code>integer</code> | Maximum forecast sample count. |
| <code>forecast_minimum_step</code> | <code>TimeDuration</code> | Minimum forecast step. |
| <code>forecast_maximum_step</code> | <code>TimeDuration</code> | Maximum forecast step. |
| <code>forecast_maximum_horizon</code> | <code>TimeDuration</code> | Maximum forecast horizon. |
| <code>maximum_wind_speed_mph</code> | <code>integer</code> | Maximum wind-speed override. |
| <code>maximum_wind_direction_degrees</code> | <code>integer</code> | Maximum wind-direction override. |
| <code>maximum_temperature_kelvin</code> | <code>number</code> | Maximum temperature override in kelvins. |
| <code>maximum_custom_light_level</code> | <code>integer</code> | Maximum level accepted by override_light; append_light_event accepts the native signed integer range. |
| <code>maximum_custom_light_duration</code> | <code>TimeDuration</code> | Maximum duration accepted by override_light; append_light_event accepts signed engine durations. |
| <code>maximum_custom_light_key_bytes</code> | <code>integer</code> | Maximum key length accepted by override_light; append_light_event preserves native keys without this limit. |
| <code>maximum_pending_custom_light_events</code> | <code>integer</code> | Maximum pending events accepted by override_light; append_light_event appends without this limit. |

### CcbWeatherListOptions

<!-- ccb-lua-class:CcbWeatherListOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15518</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15518)

Data structure for ccb weather list options.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | Non-negative offset, bounded to 0..1000000. |
| <code>limit?</code> | <code>integer</code> | Requested page size, bounded to 0..256. |
| <code>query?</code> | <code>string</code> | Case-insensitive id/name query, at most 128 bytes. |
| <code>dangerous?</code> | <code>boolean</code> | Filter by the dangerous flag. |
| <code>rains?</code> | <code>boolean</code> | Filter by the rains flag. |

### CcbWeatherListPage

<!-- ccb-lua-class:CcbWeatherListPage -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15525</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15525)

Data structure for ccb weather list page.

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>items</code> | <code>CcbWeatherTypeSnapshot[]</code> | Bounded weather-type snapshots ordered by id. |
| <code>total</code> | <code>integer</code> | Total matching weather types. |
| <code>returned</code> | <code>integer</code> | Number of snapshots returned. |
| <code>offset</code> | <code>integer</code> | Effective page offset. |
| <code>limit</code> | <code>integer</code> | Effective page limit. |
| <code>truncated</code> | <code>boolean</code> | True when the page limit capped the result. |

### CcbWeatherPointSnapshot

<!-- ccb-lua-class:CcbWeatherPointSnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15533</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15533)

Data structure for ccb weather point snapshot.

**Fields (16):**

| Field | Type | Description |
| --- | --- | --- |
| <code>at</code> | <code>TimePoint</code> | Sample time. |
| <code>weather</code> | <code>GameId</code> | GameId&lt;weather_type&gt; Weather condition at the sample. |
| <code>temperature</code> | <code>UnitValue</code> | Temperature UnitValue&lt;temperature&gt; in kelvins. |
| <code>temperature_c</code> | <code>number</code> | Temperature in Celsius. |
| <code>humidity</code> | <code>number</code> | Numeric value for humidity. |
| <code>pressure</code> | <code>number</code> | Numeric value for pressure. |
| <code>wind_speed_mph</code> | <code>number</code> | Numeric value for wind speed mph. |
| <code>wind_direction_degrees</code> | <code>integer</code> | Numeric value for wind direction degrees. |
| <code>wind_description</code> | <code>string</code> | String or ID for wind description. |
| <code>position</code> | <code>TripointCoord</code> | Absolute map-square sample position. |
| <code>precipitation_mm_per_hour</code> | <code>number</code> | Numeric value for precipitation mm per hour. |
| <code>sunlight</code> | <code>number</code> | Numeric value for sunlight. |
| <code>sun_irradiance</code> | <code>number</code> | Numeric value for sun irradiance. |
| <code>moonlight</code> | <code>number</code> | Numeric value for moonlight. |
| <code>is_day</code> | <code>boolean</code> | Boolean flag for is day. |
| <code>is_night</code> | <code>boolean</code> | Boolean flag for is night. |

### CcbWeatherSeasonModifiers

<!-- ccb-lua-class:CcbWeatherSeasonModifiers -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15573</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15573)

Data structure for ccb weather season modifiers.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>temperature_modifier</code> | <code>integer</code> | Numeric value for temperature modifier. |
| <code>humidity_modifier</code> | <code>integer</code> | Numeric value for humidity modifier. |

### CcbWeatherSeasonalSnapshot

<!-- ccb-lua-class:CcbWeatherSeasonalSnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15577</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15577)

Data structure for ccb weather seasonal snapshot.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>spring</code> | <code>CcbWeatherSeasonModifiers</code> | Configuration field for spring. |
| <code>summer</code> | <code>CcbWeatherSeasonModifiers</code> | Configuration field for summer. |
| <code>autumn</code> | <code>CcbWeatherSeasonModifiers</code> | Configuration field for autumn. |
| <code>winter</code> | <code>CcbWeatherSeasonModifiers</code> | Configuration field for winter. |

### CcbWeatherSnapshot

<!-- ccb-lua-class:CcbWeatherSnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:20643</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20643)

Data structure for ccb weather snapshot.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |
| <code>temperature_c</code> | <code>number</code> | Numeric value for temperature c. |
| <code>wind_speed</code> | <code>number</code> | Numeric value for wind speed. |
| <code>wind_direction</code> | <code>number</code> | Numeric value for wind direction. |

### CcbWeatherSourcePage

<!-- ccb-lua-class:CcbWeatherSourcePage -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15487</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15487)

Data structure for ccb weather source page.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>items</code> | <code>CcbWeatherSourceSnapshot[]</code> | Bounded weather-type sources. |
| <code>total</code> | <code>integer</code> | Total sources. |
| <code>returned</code> | <code>integer</code> | Number of sources returned in the bounded page. |
| <code>truncated</code> | <code>boolean</code> | True when the native source list exceeded the nested bound. |

### CcbWeatherSourceSnapshot

<!-- ccb-lua-class:CcbWeatherSourceSnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15483</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15483)

Data structure for ccb weather source snapshot.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>weather</code> | <code>GameId</code> | GameId&lt;weather_type&gt; Source weather type. |
| <code>mod</code> | <code>string</code> | Mod id that supplied the source. |

### CcbWeatherStringPage

<!-- ccb-lua-class:CcbWeatherStringPage -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15567</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15567)

Data structure for ccb weather string page.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>items</code> | <code>string[]</code> | Bounded native strings. |
| <code>total</code> | <code>integer</code> | Total native strings. |
| <code>returned</code> | <code>integer</code> | Number of strings returned. |
| <code>truncated</code> | <code>boolean</code> | True when the native list exceeded the nested bound. |

### CcbWeatherTypeIdPage

<!-- ccb-lua-class:CcbWeatherTypeIdPage -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15477</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15477)

Data structure for ccb weather type id page.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>items</code> | <code>GameId[]</code> | Bounded weather-type ids. |
| <code>total</code> | <code>integer</code> | Total nested weather-type ids. |
| <code>returned</code> | <code>integer</code> | Number of ids returned in the bounded page. |
| <code>truncated</code> | <code>boolean</code> | True when the native list exceeded the nested bound. |

### CcbWeatherTypeSnapshot

<!-- ccb-lua-class:CcbWeatherTypeSnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15493</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15493)

Data structure for ccb weather type snapshot.

**Fields (23):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>GameId</code> | GameId&lt;weather_type&gt; |
| <code>name</code> | <code>string</code> | Detached translated weather name. |
| <code>loaded</code> | <code>boolean</code> | Whether the native definition was loaded. |
| <code>symbol</code> | <code>string</code> | Weather display symbol. |
| <code>sun_symbol</code> | <code>string</code> | Sun display symbol. |
| <code>ranged_penalty</code> | <code>integer</code> | Numeric value for ranged penalty. |
| <code>sight_penalty</code> | <code>number</code> | Numeric value for sight penalty. |
| <code>light_modifier</code> | <code>integer</code> | Numeric value for light modifier. |
| <code>light_multiplier</code> | <code>number</code> | Numeric value for light multiplier. |
| <code>sun_multiplier</code> | <code>number</code> | Numeric value for sun multiplier. |
| <code>sound_attenuation</code> | <code>integer</code> | Numeric value for sound attenuation. |
| <code>dangerous</code> | <code>boolean</code> | Boolean flag for dangerous. |
| <code>precipitation</code> | <code>&#x27;none&#x27;&#124;&#x27;very_light&#x27;&#124;&#x27;light&#x27;&#124;&#x27;heavy&#x27;</code> | Configuration field for precipitation. |
| <code>precipitation_mm_per_hour</code> | <code>number</code> | Numeric value for precipitation mm per hour. |
| <code>rains</code> | <code>boolean</code> | Boolean flag for rains. |
| <code>temperature_modifier_c</code> | <code>number</code> | Numeric value for temperature modifier c. |
| <code>priority</code> | <code>integer</code> | Numeric value for priority. |
| <code>tiles_animation</code> | <code>string</code> | String or ID for tiles animation. |
| <code>sound_category</code> | <code>&#x27;silent&#x27;&#124;&#x27;drizzle&#x27;&#124;&#x27;rainy&#x27;&#124;&#x27;rainstorm&#x27;&#124;&#x27;thunder&#x27;&#124;&#x27;flurries&#x27;&#124;&#x27;snowstorm&#x27;&#124;&#x27;snow&#x27;&#124;&#x27;portal_storm&#x27;&#124;&#x27;clear&#x27;&#124;&#x27;sunny&#x27;&#124;&#x27;cloudy&#x27;</code> | Configuration field for sound category. |
| <code>duration_min</code> | <code>TimeDuration</code> | Configuration field for duration min. |
| <code>duration_max</code> | <code>TimeDuration</code> | Configuration field for duration max. |
| <code>required_weathers</code> | <code>CcbWeatherTypeIdPage</code> | Configuration field for required weathers. |
| <code>sources</code> | <code>CcbWeatherSourcePage</code> | Configuration field for sources. |

### CcbWeatherWindOptions

<!-- ccb-lua-class:CcbWeatherWindOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15654</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15654)

Data structure for ccb weather wind options.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>speed_mph?</code> | <code>integer</code> | Wind-speed override in mph. |
| <code>direction_degrees?</code> | <code>integer</code> | Wind-direction override in degrees. |
| <code>clear_speed?</code> | <code>boolean</code> | Clear the wind-speed override. |
| <code>clear_direction?</code> | <code>boolean</code> | Clear the wind-direction override. |

### CcbWorldApi

<!-- ccb-lua-class:CcbWorldApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:644</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L644)

Data structure for ccb world api.

**Functions & Methods (25):**

<!-- ccb-lua-function:CcbWorldApi.bounds -->
#### `CcbWorldApi.bounds()` {#ccbworldapi-bounds}

Perform the bounds operation on `CcbWorldApi`.

- **Parameters**
    - None
- **Returns**
    - `table`: Loaded reality-bubble map coordinate bounds snapshot.

<!-- ccb-lua-function:CcbWorldApi.dimension -->
#### `CcbWorldApi.dimension()` {#ccbworldapi-dimension}

Perform the dimension operation on `CcbWorldApi`.

- **Parameters**
    - None
- **Returns**
    - `string`: Current dimension prefix string (empty for the primary overworld dimension).

<!-- ccb-lua-function:CcbWorldApi.emit -->
#### `CcbWorldApi.emit(position, emission, chance)` {#ccbworldapi-emit}

Perform the emit operation on `CcbWorldApi`.

- **Parameters**
    - `position` (`TripointCoord`, **required**): Absolute map-square position.
    - `emission` (`string`, **required**): Registered native emit id.
    - `chance` (`number`, optional): Optional chance multiplier.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbWorldApi.field_strength -->
#### `CcbWorldApi.field_strength(position, field)` {#ccbworldapi-field_strength}

Perform the field strength operation on `CcbWorldApi`.

- **Parameters**
    - `position` (`TripointCoord`, **required**): Absolute map-square position.
    - `field` (`GameId`, **required**): GameId&lt;field_type&gt;.
- **Returns**
    - `integer`: Current field intensity at the position (0 when absent).

<!-- ccb-lua-function:CcbWorldApi.find_location -->
#### `CcbWorldApi.find_location(origin, selector, options)` {#ccbworldapi-find_location}

Perform the find location operation on `CcbWorldApi`.

- **Parameters**
    - `origin` (`TripointCoord`, **required**): Explicit absolute map-square origin.
    - `selector` (`CcbWorldLocationSelector`, optional): Typed selector and optional matching GameId. Nil skips selector lookup while preserving native detached map loading.
    - `options` (`CcbWorldFindLocationOptions`, optional): Bounded search and random-placement options.
- **Returns**
    - `CcbWorldFindLocationResult`

<!-- ccb-lua-function:CcbWorldApi.has_line_of_sight -->
#### `CcbWorldApi.has_line_of_sight(first, second, range, with_fields)` {#ccbworldapi-has_line_of_sight}

Perform the has line of sight operation on `CcbWorldApi`.

- **Parameters**
    - `first` (`TripointCoord`, **required**): First absolute map-square position.
    - `second` (`TripointCoord`, **required**): Second absolute map-square position.
    - `range` (`integer`, optional): Optional explicit sight range.
    - `with_fields` (`boolean`, optional): Whether to consider fields blocking sight.
- **Returns**
    - `boolean`

<!-- ccb-lua-function:CcbWorldApi.items_nearby -->
#### `CcbWorldApi.items_nearby(origin, options)` {#ccbworldapi-items_nearby}

Perform the items nearby operation on `CcbWorldApi`.

- **Parameters**
    - `origin` (`TripointCoord`, **required**): Absolute map-square search origin.
    - `options` (`CcbWorldNearbyOptions`, optional): Value for options.
- **Returns**
    - `table`: Detached bounded page of nearby ground item handles and snapshots.

<!-- ccb-lua-function:CcbWorldApi.light_level -->
#### `CcbWorldApi.light_level(position)` {#ccbworldapi-light_level}

Perform the light level operation on `CcbWorldApi`.

- **Parameters**
    - `position` (`TripointCoord`, **required**): Absolute map-square position.
- **Returns**
    - `integer`: Native light level at the position.

<!-- ccb-lua-function:CcbWorldApi.override_place_name -->
#### `CcbWorldApi.override_place_name(name, duration, key)` {#ccbworldapi-override_place_name}

Queue a native place-name override. Translate authored text before calling if needed. Due time includes the native one-second offset and saturates only beyond the time_point range.

- **Parameters**
    - `name` (`string`, **required**): Display text; empty, NUL and arbitrary-length strings are valid.
    - `duration` (`TimeDuration`, **required**): Any native signed-int duration, including zero and negative values.
    - `key` (`string`, optional): Native event key; empty, NUL and arbitrary-length strings are valid.
- **Returns**
    - `CcbResult`: result `value` is a CcbWorldPlaceNameOverrideResult.

<!-- ccb-lua-function:CcbWorldApi.points_nearby -->
#### `CcbWorldApi.points_nearby(origin, options)` {#ccbworldapi-points_nearby}

Perform the points nearby operation on `CcbWorldApi`.

- **Parameters**
    - `origin` (`TripointCoord`, **required**): Explicit absolute map-square coordinate.
    - `options` (`CcbWorldPointsNearbyOptions`, optional): Bounded result page options.
- **Returns**
    - `CcbWorldNearbyPointsPage`

<!-- ccb-lua-function:CcbWorldApi.region -->
#### `CcbWorldApi.region(center, options)` {#ccbworldapi-region}

Perform the region operation on `CcbWorldApi`.

- **Parameters**
    - `center` (`TripointCoord`, **required**): Absolute map-square region center.
    - `options` (`CcbWorldRegionOptions`, optional): Value for options.
- **Returns**
    - `table`: Detached bounded page of loaded region tile snapshots.

<!-- ccb-lua-function:CcbWorldApi.remove_item -->
#### `CcbWorldApi.remove_item(position, handle)` {#ccbworldapi-remove_item}

Perform the remove item operation on `CcbWorldApi`.

- **Parameters**
    - `position` (`TripointCoord`, **required**): Absolute map-square position holding the item.
    - `handle` (`GameHandle`, **required**): Exact live map-tile Item handle.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbWorldApi.remove_trap -->
#### `CcbWorldApi.remove_trap(position)` {#ccbworldapi-remove_trap}

Remove the placed trap from the loaded map square through native trap removal.

- **Parameters**
    - `position` (`TripointCoord`, **required**): Absolute map-square position.
- **Returns**
    - Nothing (side-effect only)

<!-- ccb-lua-function:CcbWorldApi.reschedule_events -->
#### `CcbWorldApi.reschedule_events(key, delay)` {#ccbworldapi-reschedule_events}

Due time uses the native unoffset retime formula and saturates only beyond the `time_point` range.

- **Parameters**
    - `key` (`string`, **required**): Exact native timed-event key; empty and arbitrary-length keys are valid.
    - `delay` (`TimeDuration`, **required**): Any native signed-int turn delay, including zero, negative, and `INDEFINITELY_LONG_DURATION`.
- **Returns**
    - `CcbResult`: result `value` is a CcbWorldRescheduleEventsResult.

<!-- ccb-lua-function:CcbWorldApi.schedule_location_copy -->
#### `CcbWorldApi.schedule_location_copy(source, destination, delay, key)` {#ccbworldapi-schedule_location_copy}

Its four submaps must already exist or be loadable; missing source submaps are not generated. Fixes due time before destination generation, including the native one-second offset and saturation at `time_point` limits. Generates the destination first; owns and relocates each source snapshot before calling its provider in x-then-y order. Providers are never retained. Their errors or non-string results can leave earlier events queued; the operation is not transactional. On success copies the translocator and invalidates the destination map cache after all four events are queued.

- **Parameters**
    - `source` (`TripointCoord`, **required**): Explicit absolute overmap-terrain snapshot source.
    - `destination` (`TripointCoord`, **required**): Explicit absolute overmap-terrain copy destination.
    - `delay` (`TimeDuration`, **required**): Any native signed-int turn delay, including zero, negative, and `INDEFINITELY_LONG_DURATION`.
    - `key` (`string|fun():string`, optional): Raw key (nil means empty), or synchronous provider evaluated separately for each submap.
- **Returns**
    - `CcbResult`: result `value` is a CcbWorldLocationCopyResult.

<!-- ccb-lua-function:CcbWorldApi.schedule_location_revert -->
#### `CcbWorldApi.schedule_location_revert(position, delay, key)` {#ccbworldapi-schedule_location_revert}

Fixes the due time before loading/generating the OMT: current time plus delay plus one second, saturated at native time-point limits. Takes each submap snapshot before calling its provider in x-then-y order; providers are never retained. Native recovery restores terrain, furniture, traps, ground items, growth timestamps, finite liquid charges and cosmetics; pending snapshots persist in world data. A failing or non-string provider can leave events already queued by earlier calls; this operation is not transactional.

- **Parameters**
    - `position` (`TripointCoord`, **required**): Explicit absolute overmap-terrain coordinate.
    - `delay` (`TimeDuration`, **required**): Full native signed-int turn range, including zero and negative delays.
    - `key` (`string|fun():string`, optional): Raw event key (nil means empty), or synchronous provider called once for each of four submaps.
- **Returns**
    - `CcbResult`: result `value` is a CcbWorldLocationRevertResult.

<!-- ccb-lua-function:CcbWorldApi.spawn_item -->
#### `CcbWorldApi.spawn_item(position, id, quantity, allow_overflow, flags)` {#ccbworldapi-spawn_item}

Non-charge items receive native default ammo, and items with PRESERVE_SPAWN_LOC retain this position.

- **Parameters**
    - `position` (`TripointCoord`, **required**): Explicit absolute map-square coordinate in the loaded map.
    - `id` (`GameId`, **required**): GameId&lt;item&gt; identifying the item to create.
    - `quantity` (`integer`, **required**): Positive quantity up to 1,000,000; non-charge items are limited to 100 instances per call.
    - `allow_overflow` (`boolean`, optional): Allow native placement on nearby tiles when the requested tile cannot receive the item. Defaults to false.
    - `flags` (`GameId[]`, optional): Dense GameId&lt;json_flag&gt; array applied to the item before placement and stacking.
- **Returns**
    - `CcbResult`: result `value` is a CcbWorldSpawnItemResult.
- **Example** (Spawn an item on the player's tile)

  ```lua
  local ccb = require("ccb")
  local avatar = ccb.services.handles.avatar()
  if not avatar:is_valid() then return end
  local snap = ccb.services.creatures.snapshot(avatar)
  if snap.ok then
      local id = ccb.services.types.id("itype", "my_mod_charm")
      ccb.services.world.spawn_item(snap.value.position, id, 1, true)
  end
  ```

<!-- ccb-lua-function:CcbWorldApi.spawn_item_group -->
#### `CcbWorldApi.spawn_item_group(position, group, flags)` {#ccbworldapi-spawn_item_group}

Perform the spawn item group operation on `CcbWorldApi`.

- **Parameters**
    - `position` (`TripointCoord`, **required**): Absolute map-square spawn position.
    - `group` (`GameId`, **required**): GameId&lt;item_group&gt;.
    - `flags` (`string[]`, optional): Optional item flag ids applied to spawned items.
- **Returns**
    - `CcbResult`: result `value.items` contains the spawned CcbWorldSpawnedItem entries.

<!-- ccb-lua-function:CcbWorldApi.spawn_item_in_container -->
#### `CcbWorldApi.spawn_item_in_container(position, contents, quantity, container, flags)` {#ccbworldapi-spawn_item_in_container}

Perform the spawn item in container operation on `CcbWorldApi`.

- **Parameters**
    - `position` (`TripointCoord`, **required**): Absolute map-square spawn position.
    - `contents` (`GameId`, **required**): GameId&lt;item&gt; spawned inside the container.
    - `quantity` (`integer`, **required**): Positive quantity or charges.
    - `container` (`GameId`, **required**): GameId&lt;item&gt; container type.
    - `flags` (`string[]`, optional): Optional item flag ids applied to spawned items.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbWorldApi.tile_has_flag -->
#### `CcbWorldApi.tile_has_flag(position, layer, flag)` {#ccbworldapi-tile_has_flag}

Perform the tile has flag operation on `CcbWorldApi`.

- **Parameters**
    - `position` (`TripointCoord`, **required**): Absolute map-square position.
    - `layer` (`string`, **required**): Tile layer selector ('terrain', 'furniture', 'any').
    - `flag` (`string`, **required**): Native terrain or furniture flag name.
- **Returns**
    - `boolean`

<!-- ccb-lua-function:CcbWorldApi.to_absolute -->
#### `CcbWorldApi.to_absolute(position)` {#ccbworldapi-to_absolute}

Perform the to absolute operation on `CcbWorldApi`.

- **Parameters**
    - `position` (`TripointCoord`, **required**): Reality-bubble map-square or submap position.
- **Returns**
    - `TripointCoord`: position Absolute position with the same scale.

<!-- ccb-lua-function:CcbWorldApi.to_bubble -->
#### `CcbWorldApi.to_bubble(position)` {#ccbworldapi-to_bubble}

Perform the to bubble operation on `CcbWorldApi`.

- **Parameters**
    - `position` (`TripointCoord`, **required**): Absolute map-square or submap position.
- **Returns**
    - `TripointCoord`: position Reality-bubble position with the same scale.

<!-- ccb-lua-function:CcbWorldApi.transform_line -->
#### `CcbWorldApi.transform_line(first, second, transform_id)` {#ccbworldapi-transform_line}

Perform the transform line operation on `CcbWorldApi`.

- **Parameters**
    - `first` (`TripointCoord`, **required**): Absolute map-square start position.
    - `second` (`TripointCoord`, **required**): Absolute map-square end position.
    - `transform_id` (`GameId`, **required**): GameId&lt;ter_furn_transform&gt;.
- **Returns**
    - `CcbResult`

<!-- ccb-lua-function:CcbWorldApi.transform_radius -->
#### `CcbWorldApi.transform_radius(position, radius, transform, options)` {#ccbworldapi-transform_radius}

Applies the registered native terrain/furniture transform across the radius. Weighted transform outcomes use the native RNG; the Platform call preserves that behavior.

- **Parameters**
    - `position` (`TripointCoord`, **required**): Explicit absolute map-square center; actor selection is the caller's responsibility.
    - `radius` (`integer`, **required**): Integer native radius from 0 through 60.
    - `transform` (`GameId`, **required**): Valid GameId&lt;terrain_furniture_transform&gt;.
    - `options` (`CcbWorldTransformRadiusOptions`, optional): Optional native delay and timed-event key.
- **Returns**
    - `CcbResult`: result `value` is a CcbWorldTransformRadiusResult.

<!-- ccb-lua-function:CcbWorldApi.vehicles -->
#### `CcbWorldApi.vehicles(options)` {#ccbworldapi-vehicles}

Perform the vehicles operation on `CcbWorldApi`.

- **Parameters**
    - `options` (`CcbWorldVehicleQueryOptions`, optional): Value for options.
- **Returns**
    - `table`: Detached bounded page of loaded vehicle handles and summaries.

### CcbWorldFindLocationOptions

<!-- ccb-lua-class:CcbWorldFindLocationOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:766</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L766)

Data structure for ccb world find location options.

**Fields (8):**

| Field | Type | Description |
| --- | --- | --- |
| <code>min_radius?</code> | <code>integer</code> | Nonnegative random-placement radius; native maximum is 1000. |
| <code>max_radius?</code> | <code>integer</code> | Nonnegative random-placement radius; native maximum is 1000. |
| <code>target_min_radius?</code> | <code>integer</code> | Nonnegative minimum selector distance; native maximum is 1000. |
| <code>target_max_radius?</code> | <code>integer</code> | Nonnegative maximum selector distance; native maximum is 1000. |
| <code>distance_origin?</code> | <code>TripointCoord</code> | Absolute map-square position used for the selector's minimum-distance exclusion; defaults to origin. Does not move the search area or random-placement anchor. |
| <code>outdoor_only?</code> | <code>boolean</code> | Require an outdoor random-placement result. |
| <code>passable_only?</code> | <code>boolean</code> | Require a passable random-placement result. |
| <code>allow_unloaded_candidates?</code> | <code>boolean</code> | Allow random positions beyond the selected map's bounds. Defaults to false. |

### CcbWorldFindLocationResult

<!-- ccb-lua-class:CcbWorldFindLocationResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:776</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L776)

Data structure for ccb world find location result.

**Fields (8):**

| Field | Type | Description |
| --- | --- | --- |
| <code>found</code> | <code>boolean</code> | Whether a location was found. |
| <code>selector</code> | <code>string</code> | Effective selector kind. |
| <code>distant_map</code> | <code>boolean</code> | Whether the lookup loaded a detached map. |
| <code>origin</code> | <code>TripointCoord</code> | Requested absolute map-square origin. |
| <code>reason?</code> | <code>string</code> | Failure reason when found is false. |
| <code>anchor?</code> | <code>TripointCoord</code> | Selected selector anchor before random placement. |
| <code>position?</code> | <code>TripointCoord</code> | Final absolute map-square position; present when found is true. |
| <code>distance_from_origin?</code> | <code>integer</code> | Chebyshev distance from the requested origin. |

### CcbWorldLocationCopyResult

<!-- ccb-lua-class:CcbWorldLocationCopyResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:614</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L614)

Data structure for ccb world location copy result.

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>source</code> | <code>TripointCoord</code> | Absolute overmap-terrain snapshot source. |
| <code>destination</code> | <code>TripointCoord</code> | Absolute overmap-terrain copy destination. |
| <code>when</code> | <code>TimePoint</code> | Scheduled event time. |
| <code>key?</code> | <code>string</code> | Constant event key; omitted when a provider is supplied. |
| <code>keys</code> | <code>string[]</code> | Four event keys in submap x-then-y order. |
| <code>events</code> | <code>integer</code> | Number of scheduled submap events; currently four. |

### CcbWorldLocationRevertResult

<!-- ccb-lua-class:CcbWorldLocationRevertResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:607</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L607)

Data structure for ccb world location revert result.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>position</code> | <code>TripointCoord</code> | Absolute overmap-terrain position whose four submaps were snapshotted. |
| <code>when</code> | <code>TimePoint</code> | Scheduled event time. |
| <code>key?</code> | <code>string</code> | Constant event key; omitted when a provider is supplied. |
| <code>keys</code> | <code>string[]</code> | Four event keys in submap x-then-y order. |
| <code>events</code> | <code>integer</code> | Number of scheduled submap events; currently four. |

### CcbWorldLocationSelector

<!-- ccb-lua-class:CcbWorldLocationSelector -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:762</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L762)

Data structure for ccb world location selector.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>kind</code> | <code>string</code> | Native selector kind: terrain, furniture, field, trap, monster, species, npc, or zone. |
| <code>id?</code> | <code>GameId</code> | Optional id whose kind must match `kind`. |

### CcbWorldNearbyOptions

<!-- ccb-lua-class:CcbWorldNearbyOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:631</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L631)

Data structure for ccb world nearby options.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>min_radius?</code> | <code>integer</code> | Minimum map-square distance. |
| <code>max_radius?</code> | <code>integer</code> | Maximum map-square distance. |
| <code>offset?</code> | <code>integer</code> | Non-negative page offset. |
| <code>limit?</code> | <code>integer</code> | Bounded page size. |
| <code>filters?</code> | <code>table&lt;string, any&gt;</code> | Optional item filter predicates. |

### CcbWorldNearbyPoint

<!-- ccb-lua-class:CcbWorldNearbyPoint -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:592</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L592)

Data structure for ccb world nearby point.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>position</code> | <code>TripointCoord</code> | Absolute map-square position. |
| <code>distance</code> | <code>integer</code> | Chebyshev distance from the requested origin. |

### CcbWorldNearbyPointsPage

<!-- ccb-lua-class:CcbWorldNearbyPointsPage -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:596</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L596)

Data structure for ccb world nearby points page.

**Fields (9):**

| Field | Type | Description |
| --- | --- | --- |
| <code>items</code> | <code>CcbWorldNearbyPoint[]</code> | Dense one-based page of points. |
| <code>origin</code> | <code>TripointCoord</code> | Absolute map-square origin. |
| <code>min_radius</code> | <code>integer</code> | Effective minimum radius. |
| <code>max_radius</code> | <code>integer</code> | Effective maximum radius. |
| <code>offset</code> | <code>integer</code> | Effective page offset. |
| <code>limit</code> | <code>integer</code> | Effective page size. |
| <code>total</code> | <code>integer</code> | Total matching points before paging. |
| <code>returned</code> | <code>integer</code> | Number of points in this page. |
| <code>has_more</code> | <code>boolean</code> | Whether another page is available. |

### CcbWorldPlaceNameOverrideResult

<!-- ccb-lua-class:CcbWorldPlaceNameOverrideResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:834</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L834)

Data structure for ccb world place name override result.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>name</code> | <code>string</code> | Queued display name, preserving all source bytes. |
| <code>when</code> | <code>TimePoint</code> | Native due time for the queued override. |
| <code>key</code> | <code>string</code> | Native event key. |

### CcbWorldPointsNearbyOptions

<!-- ccb-lua-class:CcbWorldPointsNearbyOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:586</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L586)

Data structure for ccb world points nearby options.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>min_radius?</code> | <code>integer</code> | Nonnegative map-square radius; native maximum is 1000. |
| <code>max_radius?</code> | <code>integer</code> | Nonnegative map-square radius; native maximum is 1000. |
| <code>offset?</code> | <code>integer</code> | Nonnegative page offset; native maximum is 1,000,000. |
| <code>limit?</code> | <code>integer</code> | Nonnegative page size; native maximum is 1024. |

### CcbWorldRegionOptions

<!-- ccb-lua-class:CcbWorldRegionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:622</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L622)

Data structure for ccb world region options.

**Fields (7):**

| Field | Type | Description |
| --- | --- | --- |
| <code>radius?</code> | <code>integer</code> | Horizontal map-square radius. |
| <code>radius_z?</code> | <code>integer</code> | Vertical z-level radius. |
| <code>offset?</code> | <code>integer</code> | Non-negative page offset. |
| <code>limit?</code> | <code>integer</code> | Bounded tile page size. |
| <code>item_limit?</code> | <code>integer</code> | Per-tile item cap. |
| <code>field_limit?</code> | <code>integer</code> | Per-tile field cap. |
| <code>filters?</code> | <code>table&lt;string, any&gt;</code> | Optional region filter predicates. |

### CcbWorldRescheduleEventsResult

<!-- ccb-lua-class:CcbWorldRescheduleEventsResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:847</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L847)

Data structure for ccb world reschedule events result.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>key</code> | <code>string</code> | Native event key that was matched. |
| <code>matched</code> | <code>integer</code> | Number of queued timed events with this exact key. |
| <code>when</code> | <code>TimePoint</code> | Due time assigned to matching events, also returned when none matched. |

### CcbWorldSpawnItemResult

<!-- ccb-lua-class:CcbWorldSpawnItemResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:739</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L739)

Data structure for ccb world spawn item result.

**Fields (7):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>GameId</code> | GameId&lt;item&gt; requested for spawning. |
| <code>requested</code> | <code>integer</code> | Requested charge count or instance count. |
| <code>added</code> | <code>integer</code> | Charges or item instances added to the map. |
| <code>rejected</code> | <code>integer</code> | Requested quantity not added. |
| <code>count_by_charges</code> | <code>boolean</code> | Whether the item is counted by charges. |
| <code>instances</code> | <code>integer</code> | Number of item handles returned. |
| <code>items</code> | <code>CcbWorldSpawnedItem[]</code> | Dense one-based handles for added map items. |

### CcbWorldSpawnedItem

<!-- ccb-lua-class:CcbWorldSpawnedItem -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:732</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L732)

Data structure for ccb world spawned item.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>handle</code> | <code>GameHandle</code> | Generation-bound handle for the spawned map item. |
| <code>uid</code> | <code>integer</code> | Native item instance uid. |
| <code>id</code> | <code>GameId</code> | GameId&lt;item&gt; for the spawned item. |
| <code>name</code> | <code>string</code> | Localized native item name. |
| <code>charges</code> | <code>integer</code> | Native charge count reported for the spawned instance. |

### CcbWorldTransformRadiusOptions

<!-- ccb-lua-class:CcbWorldTransformRadiusOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:792</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L792)

Data structure for ccb world transform radius options.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>delay?</code> | <code>TimeDuration</code> | Non-negative delay up to 10000 days; zero applies immediately. |
| <code>key?</code> | <code>string</code> | Optional timed-event key, at most 256 UTF-8 bytes. |

### CcbWorldTransformRadiusResult

<!-- ccb-lua-class:CcbWorldTransformRadiusResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:796</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L796)

Data structure for ccb world transform radius result.

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>position</code> | <code>TripointCoord</code> | Explicit absolute map-square center supplied to the operation. |
| <code>radius</code> | <code>integer</code> | Integer trig-distance radius from 0 through 60. |
| <code>transform</code> | <code>GameId</code> | GameId&lt;terrain_furniture_transform&gt; used by the native transform. |
| <code>scheduled</code> | <code>boolean</code> | Whether the operation was queued as a timed event. |
| <code>when?</code> | <code>TimePoint</code> | Scheduled time when `scheduled` is true. |
| <code>key?</code> | <code>string</code> | Timed-event key when `scheduled` is true. |

### CcbWorldVehicleQueryOptions

<!-- ccb-lua-class:CcbWorldVehicleQueryOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:638</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L638)

Data structure for ccb world vehicle query options.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | Non-negative page offset. |
| <code>limit?</code> | <code>integer</code> | Bounded page size. |
| <code>uses_energy?</code> | <code>boolean</code> | Filter to vehicles using energy. |
| <code>filters?</code> | <code>table&lt;string, any&gt;</code> | Optional vehicle filter predicates. |

### CcbZoneCreateOptions

<!-- ccb-lua-class:CcbZoneCreateOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15812</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15812)

Data structure for ccb zone create options.

**Fields (8):**

| Field | Type | Description |
| --- | --- | --- |
| <code>name</code> | <code>string</code> | Bounded zone name. |
| <code>type</code> | <code>GameId</code> | GameId&lt;zone&gt; Zone type identity. |
| <code>faction?</code> | <code>GameId</code> | GameId&lt;faction&gt; Faction owning the zone; defaults to the native default faction. |
| <code>start</code> | <code>TripointCoord</code> | Zone start position; personal zones require relative coordinates, other kinds require absolute coordinates. |
| <code>end</code> | <code>TripointCoord</code> | Zone end position; personal zones require relative coordinates, other kinds require absolute coordinates. |
| <code>invert?</code> | <code>boolean</code> | Whether the zone's inclusion rule is inverted. |
| <code>enabled?</code> | <code>boolean</code> | Whether the zone is enabled. |
| <code>kind</code> | <code>&#x27;global&#x27;&#124;&#x27;personal&#x27;</code> | Zone storage and position kind; required. |

### CcbZoneListOptions

<!-- ccb-lua-class:CcbZoneListOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15761</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15761)

Data structure for ccb zone list options.

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | Numeric value for offset. |
| <code>limit?</code> | <code>integer</code> | Numeric value for limit. |
| <code>query?</code> | <code>string</code> | String or ID for query. |
| <code>faction?</code> | <code>GameId</code> | GameId&lt;faction&gt; |
| <code>type?</code> | <code>GameId</code> | GameId&lt;zone&gt; |
| <code>kind?</code> | <code>&#x27;global&#x27;&#124;&#x27;personal&#x27;&#124;&#x27;vehicle&#x27;</code> | Filter by zone storage and position kind. |

### CcbZoneListPage

<!-- ccb-lua-class:CcbZoneListPage -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15802</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15802)

Data structure for ccb zone list page.

**Fields (8):**

| Field | Type | Description |
| --- | --- | --- |
| <code>items</code> | <code>CcbZoneSnapshot[]</code> | Array list for items. |
| <code>faction</code> | <code>GameId</code> | GameId&lt;faction&gt; |
| <code>position?</code> | <code>TripointCoord</code> | 3D map coordinate for position. |
| <code>offset</code> | <code>integer</code> | Numeric value for offset. |
| <code>limit</code> | <code>integer</code> | Numeric value for limit. |
| <code>total</code> | <code>integer</code> | Numeric value for total. |
| <code>returned</code> | <code>integer</code> | Numeric value for returned. |
| <code>has_more</code> | <code>boolean</code> | Boolean flag for has more. |

### CcbZoneMutationResult

<!-- ccb-lua-class:CcbZoneMutationResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15822</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15822)

Data structure for ccb zone mutation result.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>changed</code> | <code>boolean</code> | Whether the requested mutation changed the zone. |
| <code>zone</code> | <code>CcbZoneSnapshot</code> | Resulting detached zone snapshot. |

### CcbZoneOptionDescription

<!-- ccb-lua-class:CcbZoneOptionDescription -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15769</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15769)

Data structure for ccb zone option description.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>label</code> | <code>string</code> | Human-readable option label. |
| <code>value</code> | <code>string</code> | Current option value. |

### CcbZoneOptionPage

<!-- ccb-lua-class:CcbZoneOptionPage -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15773</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15773)

Data structure for ccb zone option page.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>items</code> | <code>CcbZoneOptionDescription[]</code> | Bounded option descriptions. |
| <code>total</code> | <code>integer</code> | Total native option descriptions. |
| <code>returned</code> | <code>integer</code> | Number of option descriptions returned. |
| <code>truncated</code> | <code>boolean</code> | True when the nested option bound capped the page. |

### CcbZoneRemoveResult

<!-- ccb-lua-class:CcbZoneRemoveResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15826</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15826)

Data structure for ccb zone remove result.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>removed</code> | <code>boolean</code> | Whether the zone was removed. |
| <code>zone</code> | <code>CcbZoneSnapshot</code> | Detached snapshot of the removed zone. |

### CcbZoneSnapshot

<!-- ccb-lua-class:CcbZoneSnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15782</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15782)

Personal-zone position round-trips through `set_position` use the optional relative coordinates; absolute `start`/`end` are the current view. Vehicle-bound zone views are read-only and describe the loaded map only.

**Fields (18):**

| Field | Type | Description |
| --- | --- | --- |
| <code>token</code> | <code>ZoneToken</code> | Configuration field for token. |
| <code>name</code> | <code>string</code> | String or ID for name. |
| <code>type</code> | <code>GameId</code> | GameId&lt;zone&gt; |
| <code>type_name</code> | <code>string</code> | Player-facing zone type name. |
| <code>faction</code> | <code>GameId</code> | GameId&lt;faction&gt; |
| <code>start</code> | <code>TripointCoord</code> | 3D map coordinate for start. |
| <code>end</code> | <code>TripointCoord</code> | 3D map coordinate for end. |
| <code>relative_start?</code> | <code>TripointCoord</code> | Relative map-square start for personal zones. |
| <code>relative_end?</code> | <code>TripointCoord</code> | Relative map-square end for personal zones. |
| <code>center</code> | <code>TripointCoord</code> | Absolute map-square center. |
| <code>invert</code> | <code>boolean</code> | Whether the zone's inclusion rule is inverted. |
| <code>temporarily_disabled</code> | <code>boolean</code> | Whether the zone is temporarily disabled. |
| <code>displayed</code> | <code>boolean</code> | Whether the zone is currently displayed. |
| <code>vehicle</code> | <code>boolean</code> | Whether the zone is vehicle-bound; vehicle zones are read-only views limited to the loaded map. |
| <code>kind</code> | <code>&#x27;global&#x27;&#124;&#x27;personal&#x27;&#124;&#x27;vehicle&#x27;</code> | Zone storage and position kind. |
| <code>enabled</code> | <code>boolean</code> | Boolean flag for enabled. |
| <code>has_options</code> | <code>boolean</code> | Whether the zone has configurable options. |
| <code>options</code> | <code>CcbZoneOptionPage</code> | Basic bounded option-description page. |

### CcbZoneTypeListOptions

<!-- ccb-lua-class:CcbZoneTypeListOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15748</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15748)

Data structure for ccb zone type list options.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | Numeric value for offset. |
| <code>limit?</code> | <code>integer</code> | Numeric value for limit. |
| <code>query?</code> | <code>string</code> | String or ID for query. |

### CcbZoneTypePage

<!-- ccb-lua-class:CcbZoneTypePage -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15753</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15753)

Data structure for ccb zone type page.

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>items</code> | <code>CcbZoneTypeSnapshot[]</code> | Array list for items. |
| <code>offset</code> | <code>integer</code> | Numeric value for offset. |
| <code>limit</code> | <code>integer</code> | Numeric value for limit. |
| <code>total</code> | <code>integer</code> | Numeric value for total. |
| <code>returned</code> | <code>integer</code> | Numeric value for returned. |
| <code>has_more</code> | <code>boolean</code> | Boolean flag for has more. |

### CcbZoneTypeSnapshot

<!-- ccb-lua-class:CcbZoneTypeSnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15744</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15744)

Data structure for ccb zone type snapshot.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>GameId</code> | GameId&lt;zone&gt; |
| <code>name</code> | <code>string</code> | String or ID for name. |

### CcbZonesApi

<!-- ccb-lua-class:CcbZonesApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15830</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15830)

Data structure for ccb zones api.

**Functions & Methods (12):**

<!-- ccb-lua-function:CcbZonesApi.at -->
#### `CcbZonesApi.at(position, options)` {#ccbzonesapi-at}

Perform the at operation on `CcbZonesApi`.

- **Parameters**
    - `position` (`TripointCoord`, **required**): Value for position.
    - `options` (`CcbZoneListOptions`, optional): Value for options.
- **Returns**
    - `CcbResult`: result `value` is a CcbZoneListPage.

<!-- ccb-lua-function:CcbZonesApi.contains -->
#### `CcbZonesApi.contains(token, position)` {#ccbzonesapi-contains}

Perform the contains operation on `CcbZonesApi`.

- **Parameters**
    - `token` (`ZoneToken`, **required**): Value for token.
    - `position` (`TripointCoord`, **required**): Value for position.
- **Returns**
    - `CcbResult`: result `value` is boolean.

<!-- ccb-lua-function:CcbZonesApi.create -->
#### `CcbZonesApi.create(options)` {#ccbzonesapi-create}

Vehicle zones are read-only loaded-map views and cannot be created.

- **Parameters**
    - `options` (`CcbZoneCreateOptions`, **required**): Value for options.
- **Returns**
    - `CcbResult`: result `value` is a CcbZoneSnapshot.

<!-- ccb-lua-function:CcbZonesApi.get -->
#### `CcbZonesApi.get(token)` {#ccbzonesapi-get}

Perform the get operation on `CcbZonesApi`.

- **Parameters**
    - `token` (`ZoneToken`, **required**): Value for token.
- **Returns**
    - `CcbResult`: result `value` is a CcbZoneSnapshot.

<!-- ccb-lua-function:CcbZonesApi.list -->
#### `CcbZonesApi.list(options)` {#ccbzonesapi-list}

Perform the list operation on `CcbZonesApi`.

- **Parameters**
    - `options` (`CcbZoneListOptions`, optional): Value for options.
- **Returns**
    - `CcbResult`: result `value` is a CcbZoneListPage.

<!-- ccb-lua-function:CcbZonesApi.remove -->
#### `CcbZonesApi.remove(token)` {#ccbzonesapi-remove}

Perform the remove operation on `CcbZonesApi`.

- **Parameters**
    - `token` (`ZoneToken`, **required**): Value for token.
- **Returns**
    - `CcbResult`: result `value` is a CcbZoneRemoveResult; vehicle tokens return error.code `unsupported_vehicle_mutation`.

<!-- ccb-lua-function:CcbZonesApi.rename -->
#### `CcbZonesApi.rename(token, name)` {#ccbzonesapi-rename}

Perform the rename operation on `CcbZonesApi`.

- **Parameters**
    - `token` (`ZoneToken`, **required**): Value for token.
    - `name` (`string`, **required**): New bounded zone name.
- **Returns**
    - `CcbResult`: result `value` is a CcbZoneMutationResult; vehicle tokens return error.code `unsupported_vehicle_mutation`.

<!-- ccb-lua-function:CcbZonesApi.set_enabled -->
#### `CcbZonesApi.set_enabled(token, enabled)` {#ccbzonesapi-set_enabled}

Perform the set enabled operation on `CcbZonesApi`.

- **Parameters**
    - `token` (`ZoneToken`, **required**): Value for token.
    - `enabled` (`boolean`, **required**): Value for enabled.
- **Returns**
    - `CcbResult`: result `value` is a CcbZoneMutationResult; vehicle tokens return error.code `unsupported_vehicle_mutation`.

<!-- ccb-lua-function:CcbZonesApi.set_position -->
#### `CcbZonesApi.set_position(token, start, finish)` {#ccbzonesapi-set_position}

Personal zones require relative map-square coordinates; all other kinds require absolute map-square coordinates.

- **Parameters**
    - `token` (`ZoneToken`, **required**): Value for token.
    - `start` (`TripointCoord`, **required**): Value for start.
    - `finish` (`TripointCoord`, **required**): Value for finish.
- **Returns**
    - `CcbResult`: result `value` is a CcbZoneMutationResult; vehicle tokens return error.code `unsupported_vehicle_mutation`.

<!-- ccb-lua-function:CcbZonesApi.set_temporary_disabled -->
#### `CcbZonesApi.set_temporary_disabled(token, disabled)` {#ccbzonesapi-set_temporary_disabled}

Perform the set temporary disabled operation on `CcbZonesApi`.

- **Parameters**
    - `token` (`ZoneToken`, **required**): Value for token.
    - `disabled` (`boolean`, **required**): Value for disabled.
- **Returns**
    - `CcbResult`: result `value` is a CcbZoneMutationResult; vehicle tokens return error.code `unsupported_vehicle_mutation`.

<!-- ccb-lua-function:CcbZonesApi.type -->
#### `CcbZonesApi.type(id)` {#ccbzonesapi-type}

Perform the type operation on `CcbZonesApi`.

- **Parameters**
    - `id` (`GameId`, **required**): GameId&lt;zone&gt;
- **Returns**
    - `CcbZoneTypeSnapshot`

<!-- ccb-lua-function:CcbZonesApi.types -->
#### `CcbZonesApi.types(options)` {#ccbzonesapi-types}

Perform the types operation on `CcbZonesApi`.

- **Parameters**
    - `options` (`CcbZoneTypeListOptions`, optional): Value for options.
- **Returns**
    - `CcbZoneTypePage`

### HordeEntityToken

<!-- ccb-lua-class:HordeEntityToken -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15901</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15901)

Data structure for horde entity token.

**Fields (8):**

| Field | Type | Description |
| --- | --- | --- |
| <code>position</code> | <code>TripointCoord</code> | Absolute map-square position captured by this token. |
| <code>monster</code> | <code>GameId</code> | GameId&lt;monster&gt; captured by this token. |
| <code>runtime_generation</code> | <code>integer</code> | Lua Platform runtime generation bound at issuance. |
| <code>world_generation</code> | <code>integer</code> | World generation bound at issuance. |
| <code>owner_generation</code> | <code>integer</code> | Horde-token owner generation; changes when Platform runtime/world ownership is reset. |
| <code>identity_generation</code> | <code>integer</code> | Process-local native identity generation of the referenced entity. |
| <code>is_valid</code> | <code>fun(self: HordeEntityToken): boolean</code> | False when the token no longer resolves to the same live entity. |
| <code>__tostring</code> | <code>fun(self: HordeEntityToken): string</code> | Stable token identity string. |

**Operators:** <code>eq(HordeEntityToken): boolean Equality compares position, monster, runtime, world, and native identity.</code>

### LegacyHordeToken

<!-- ccb-lua-class:LegacyHordeToken -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15912</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15912)

Data structure for legacy horde token.

**Fields (8):**

| Field | Type | Description |
| --- | --- | --- |
| <code>position</code> | <code>TripointCoord</code> | Absolute submap position captured by this token. |
| <code>group</code> | <code>GameId</code> | GameId&lt;monster_group&gt; captured by this token. |
| <code>runtime_generation</code> | <code>integer</code> | Lua Platform runtime generation bound at issuance. |
| <code>world_generation</code> | <code>integer</code> | World generation bound at issuance. |
| <code>owner_generation</code> | <code>integer</code> | Horde-token owner generation; changes when Platform runtime/world ownership is reset. |
| <code>identity_generation</code> | <code>integer</code> | Process-local native identity generation of the referenced group. |
| <code>is_valid</code> | <code>fun(self: LegacyHordeToken): boolean</code> | False when the token no longer resolves to the same live group. |
| <code>__tostring</code> | <code>fun(self: LegacyHordeToken): string</code> | Stable token identity string. |

**Operators:** <code>eq(LegacyHordeToken): boolean Equality compares position, group, runtime, world, and native identity.</code>

### MissionToken

<!-- ccb-lua-class:MissionToken -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:16825</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16825)

Data structure for mission token.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>uid</code> | <code>integer</code> | Native mission instance id; not sufficient to resume after replacement. |
| <code>identity_generation</code> | <code>integer</code> | Native mission-instance generation. |
| <code>runtime_generation</code> | <code>integer</code> | Lua runtime generation bound to this token. |
| <code>world_generation</code> | <code>integer</code> | World generation bound to this token. |
| <code>is_valid</code> | <code>fun(self: MissionToken): boolean</code> | False after mission replacement, runtime replacement, or world reload. |

### TradeQuoteToken

<!-- ccb-lua-class:TradeQuoteToken -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:18438</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18438)

Data structure for trade quote token.

**Fields (16):**

| Field | Type | Description |
| --- | --- | --- |
| <code>quote_id</code> | <code>integer</code> | Opaque runtime-owned quote identity; never serialized or constructed by Lua. |
| <code>runtime_generation</code> | <code>integer</code> | Runtime owner generation captured at issuance. |
| <code>world_generation</code> | <code>integer</code> | World generation captured at issuance. |
| <code>seller_stable_id</code> | <code>integer</code> | Exact seller Character/NPC stable identity. |
| <code>buyer_stable_id</code> | <code>integer</code> | Exact buyer Character/NPC stable identity. |
| <code>seller_identity_generation</code> | <code>integer</code> | Exact seller identity generation. |
| <code>buyer_identity_generation</code> | <code>integer</code> | Exact buyer identity generation. |
| <code>holder_mutation_generation</code> | <code>integer</code> | Global authoritative Item-holder mutation epoch; any Item mutation invalidates all quotes. |
| <code>pricing_generation</code> | <code>integer</code> | Detached authoritative pricing-input generation. |
| <code>faction_generation</code> | <code>integer</code> | Detached faction pricing-input generation. |
| <code>debt_generation</code> | <code>integer</code> | Detached NPC debt-input generation. |
| <code>opinion_generation</code> | <code>integer</code> | Detached NPC opinion-input generation. |
| <code>issued_turn</code> | <code>integer</code> | Turn at which the quote was issued. |
| <code>expires_turn</code> | <code>integer</code> | Exclusive expiry turn; the quote is stale at or after this turn. |
| <code>registered</code> | <code>boolean</code> | True only while the token is in the active runtime registry. |
| <code>is_valid</code> | <code>fun(self: TradeQuoteToken): boolean</code> | False after any runtime, world, participant, Item, holder, pricing, settlement, expiry, save, or shutdown invalidation. |
