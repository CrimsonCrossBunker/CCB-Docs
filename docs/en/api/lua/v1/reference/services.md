---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: api.lua.v1.reference.services
title: Gameplay Services Overview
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
translation_source_fingerprint: 9e164494c4bde342b4fa797bd105e87f9857d6c1afddec3a850dcc287a32cfeb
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

# Gameplay Services Overview

Your day-to-day gameplay toolbox: 68 `ccb.services.*` sub-modules organized into 6 topic pages, plus 22 top-level shortcut functions right below.

[Mod API Overview](../index.md) · [Quick Cheatsheet](../cheatsheet.md) · [Game Events & Hooks](../hooks-reference.md) · [A–Z Class & Function Index](class-index.md) · Tutorials: [Character Stats, Skills & Actions](../../../../mods/scripting-and-services.md) · [Mod Tutorials](../../../../mods/index.md)

<!-- ccb-lua-api-v1-summary: total_classes=1494 total_functions=2098 volume_classes=1 volume_functions=22 -->

> **Quick tip:** Most action calls return a `CcbResult` with `ok = true/false`. Queries like `nearby` / `visible_monsters` return a plain list on success, and `{ ok = false, error = ... }` only on error. See [Return Values & Pitfalls](services-contracts.md).

**Quick start: grab the player handle and post a message**

```lua
local ccb = require("ccb")
-- Grab a temporary handle to the active avatar (invalid before world load)
local avatar = ccb.services.handles.avatar()
if avatar and avatar:is_valid() then
    -- Print the current turn counter to the message log
    ccb.services.message("Mod ready! Current turn: " .. ccb.services.turn())
end
```

## Browse Sub-modules by Topic

| Area | Page | Sub-modules |
| --- | --- | --- |
| Characters & Stats | [Characters & Stats](services-characters.md) | [<code>handles</code>](entrypoint-and-core.md#ccbhandlesapi) (1), [<code>characters</code>](services-characters.md#ccbcharactersapi) (60), [<code>needs</code>](services-characters.md#ccbneedsapi) (32), [<code>wounds</code>](services-characters.md#ccbplatformwoundsapi) (11), [<code>vitamins</code>](services-characters.md#ccbvitaminsapi) (7), [<code>addictions</code>](services-characters.md#ccbaddictionsapi) (8), [<code>morale</code>](services-characters.md#ccbplatformmoraleapi) (2), [<code>skills</code>](services-characters.md#ccbskillsapi) (10), [<code>proficiencies</code>](services-characters.md#ccbproficienciesapi) (12), [<code>mutations</code>](services-characters.md#ccbmutationsapi) (23), [<code>bionics</code>](services-characters.md#ccbplatformbionicsapi) (14), [<code>activities</code>](services-characters.md#ccbplatformactivitiesapi) (20), [<code>progression</code>](services-characters.md#ccbplatformprogressionapi) (1), [<code>achievements</code>](services-characters.md#ccbplatformachievementsapi) (1), [<code>statistics</code>](services-characters.md#ccbstatisticsapi) (10) |
| Combat, Monsters & Spells | [Combat, Monsters & Spells](services-combat.md) | [<code>creatures</code>](services-combat.md#ccbcreaturesapi) (17), [<code>monsters</code>](services-combat.md#ccbmonstersapi) (13), [<code>effects</code>](services-combat.md#ccbeffectsapi) (9), [<code>spells</code>](services-combat.md#ccbspellsapi) (31), [<code>martial_arts</code>](services-combat.md#ccbplatformmartialartsapi) (15), [<code>targeting</code>](services-combat.md#ccbtargetingapi) (10), [<code>spawns</code>](services-combat.md#ccbspawnsapi) (9), [<code>hordes</code>](services-combat.md#ccbhordesapi) (17) |
| Items, Inventory & Trade | [Items, Inventory & Trade](services-items.md) | [<code>items</code>](services-items.md#ccbitemsapi) (29), [<code>inventory</code>](services-items.md#ccbplatforminventoryapi) (2), [<code>equipment</code>](services-items.md#ccbequipmentapi) (4), [<code>crafting</code>](services-items.md#ccbcraftingapi) (1), [<code>recipes</code>](services-items.md#ccbplatformrecipesapi) (11), [<code>requirements</code>](services-items.md#ccbrequirementsapi) (4), [<code>trade</code>](services-items.md#ccbtradeapi) (7), [<code>item_categories</code>](services-items.md#ccbitemcategoriesapi) (3) |
| World, Maps & Vehicles | [World, Maps & Vehicles](services-world.md) | [<code>world</code>](services-world.md#ccbworldapi) (25), [<code>map</code>](services-world.md#ccbmapapi) (4), [<code>mapgen</code>](services-world.md#ccbmapgenapi) (10), [<code>overmap</code>](services-world.md#ccbovermapapi) (20), [<code>relocation</code>](services-world.md#ccbrelocationapi) (12), [<code>vehicles</code>](services-world.md#ccbvehiclesapi) (22), [<code>weather</code>](services-world.md#ccbweatherapi) (21), [<code>zones</code>](services-world.md#ccbzonesapi) (12), [<code>space</code>](services-world.md#ccbspaceapi) (9), [<code>environment_models</code>](services-world.md#ccbenvironmentmodelsapi) (3), [<code>coords</code>](services-world.md#ccbcoordsapi) (45) |
| NPCs, Factions & Missions | [NPCs, Factions & Missions](services-npcs.md) | [<code>npcs</code>](services-npcs.md#ccbnpcsapi) (55), [<code>factions</code>](services-npcs.md#ccbfactionsapi) (15), [<code>followers</code>](services-npcs.md#ccbfollowersapi) (3), [<code>camps</code>](services-npcs.md#ccbcampsapi) (10), [<code>missions</code>](services-npcs.md#ccbmissionsapi) (21), [<code>interaction</code>](services-npcs.md#ccbplatforminteractionapi) (4), [<code>lore</code>](services-npcs.md#ccbplatformloreapi) (3), [<code>snippets</code>](services-npcs.md#ccbplatformsnippetsapi) (9), [<code>text</code>](services-npcs.md#ccbplatformtextapi) (1) |
| Time, UI & Utilities | [Time, UI & Utilities](services-utility.md) | [<code>time</code>](services-utility.md#ccbtimeapi) (13), [<code>units</code>](services-utility.md#ccbunitsapi) (3), [<code>random</code>](services-utility.md#ccbplatformrandomapi) (10), [<code>constants</code>](services-utility.md#ccbconstantsapi) (1), [<code>variables</code>](services-utility.md#ccbvariablesapi) (19), [<code>enums</code>](services-utility.md#ccbenumsapi) (5), [<code>types</code>](services-utility.md#ccbtypesapi) (2), [<code>registry</code>](services-utility.md#ccbregistryapi) (5), [<code>serde</code>](services-utility.md#ccbserdeapi) (3), [<code>mods</code>](services-utility.md#ccbmodsapi) (2), [<code>options</code>](services-utility.md#ccboptionsapi) (1), [<code>safety</code>](services-utility.md#ccbsafetyapi) (1), [<code>messages</code>](services-utility.md#ccbplatformmessagesapi) (4), [<code>sound</code>](services-utility.md#ccbplatformsoundapi) (6), [<code>tileset</code>](services-utility.md#ccbplatformtilesetapi) (2), [<code>gameplay</code>](services-utility.md#ccbplatformgameplayapi) (0), [<code>native_events</code>](runtime-and-events.md#ccbplatformnativeeventsapi) (1) |

## Top-level `ccb.services` shortcuts

### `ccb.services` {#ccbplatformservices}

<!-- ccb-lua-class:CcbPlatformServices -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:16427</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16427)

Data structure for ccb platform services.

**Functions & Methods (22):**

<!-- ccb-lua-function:CcbPlatformServices.activity_snapshot -->
#### `ccb.services.activity_snapshot(character, limit)` {#ccbplatformservices-activity_snapshot}

Perform the activity snapshot operation on `CcbPlatformServices`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character handle.
    - `limit` (<code>integer</code>, optional) — Value for limit.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a detached bounded activity snapshot.

<!-- ccb-lua-function:CcbPlatformServices.bionics_snapshot -->
#### `ccb.services.bionics_snapshot(character, limit)` {#ccbplatformservices-bionics_snapshot}

Perform the bionics snapshot operation on `CcbPlatformServices`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character handle.
    - `limit` (<code>integer</code>, optional) — Value for limit.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a detached bounded bionic list.

<!-- ccb-lua-function:CcbPlatformServices.character_snapshot -->
#### `ccb.services.character_snapshot(character)` {#ccbplatformservices-character_snapshot}

Perform the character snapshot operation on `CcbPlatformServices`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character handle; no implicit avatar is selected.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a detached CcbCharacterSnapshot.

<!-- ccb-lua-function:CcbPlatformServices.current_tile_snapshot -->
#### `ccb.services.current_tile_snapshot(character, field_limit)` {#ccbplatformservices-current_tile_snapshot}

Perform the current tile snapshot operation on `CcbPlatformServices`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character handle.
    - `field_limit` (<code>integer</code>, optional) — Value for field limit.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a detached bounded tile snapshot.

<!-- ccb-lua-function:CcbPlatformServices.diagnostic -->
#### `ccb.services.diagnostic(text)` {#ccbplatformservices-diagnostic}

Report an explicit developer diagnostic through the native debug-message facility. Requires an active world callback; does not evaluate an expression or change gameplay state.

- **Parameters**
    - `text` (<code>string</code>) — Diagnostic text, with no additional byte limit.
- **Returns**
    - Nothing (side-effect only)

<!-- ccb-lua-function:CcbPlatformServices.effects_snapshot -->
#### `ccb.services.effects_snapshot(character, limit)` {#ccbplatformservices-effects_snapshot}

Perform the effects snapshot operation on `CcbPlatformServices`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character handle.
    - `limit` (<code>integer</code>, optional) — Value for limit.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a detached bounded effect list.

<!-- ccb-lua-function:CcbPlatformServices.equipment_snapshot -->
#### `ccb.services.equipment_snapshot(character, limit)` {#ccbplatformservices-equipment_snapshot}

Perform the equipment snapshot operation on `CcbPlatformServices`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character handle.
    - `limit` (<code>integer</code>, optional) — Value for limit.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a detached bounded equipment snapshot.

<!-- ccb-lua-function:CcbPlatformServices.format -->
#### `ccb.services.format(text, arguments)` {#ccbplatformservices-format}

Format text with the game's native printf syntax, including positional %1$s arguments. Available after world_ready. Pass translated text from translate/translate_plural when needed. Arguments are a dense array; NUL text/strings, unsupported values and format mismatches raise errors.

- **Parameters**
    - `text` (<code>string</code>) — Native printf format string.
    - `arguments` (<code>(string|number|boolean)[]</code>) — Dense ordered arguments; use an empty array for no arguments.
- **Returns**
    - <code>string</code>

<!-- ccb-lua-function:CcbPlatformServices.inventory_snapshot -->
#### `ccb.services.inventory_snapshot(character, limit)` {#ccbplatformservices-inventory_snapshot}

Perform the inventory snapshot operation on `CcbPlatformServices`.

- **Parameters**
    - `limit` (<code>integer</code>, optional) — Value for limit.
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character handle.
    - `limit` (<code>integer</code>, optional) — Value for limit.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a detached CcbBoundedItemList.

<!-- ccb-lua-function:CcbPlatformServices.item_contents_snapshot -->
#### `ccb.services.item_contents_snapshot(character, item_handle, offset, limit)` {#ccbplatformservices-item_contents_snapshot}

Perform the item contents snapshot operation on `CcbPlatformServices`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character handle owning the searched inventory.
    - `item_handle` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact item handle owned by `character`; no UID search is performed.
    - `offset` (<code>integer</code>, optional) — Non-negative bounded page offset.
    - `limit` (<code>integer</code>, optional) — Positive bounded page size.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a detached bounded contents snapshot.

<!-- ccb-lua-function:CcbPlatformServices.message -->
#### `ccb.services.message(text)` {#ccbplatformservices-message}

Perform the message operation on `CcbPlatformServices`.

- **Parameters**
    - `text` — Value for text.
- **Returns**
    - Nothing (side-effect only)
- **Example** (Post a message to the log)

  ```lua
  local ccb = require("ccb")
  -- Print a status line to the in-game message log
  ccb.services.message("Welcome back! Turn: " .. tostring(ccb.services.turn()))
  ```

<!-- ccb-lua-function:CcbPlatformServices.missions_snapshot -->
#### `ccb.services.missions_snapshot(character, limit)` {#ccbplatformservices-missions_snapshot}

Perform the missions snapshot operation on `CcbPlatformServices`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character handle.
    - `limit` (<code>integer</code>, optional) — Value for limit.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a detached bounded mission list.

<!-- ccb-lua-function:CcbPlatformServices.movement_modes_snapshot -->
#### `ccb.services.movement_modes_snapshot(character)` {#ccbplatformservices-movement_modes_snapshot}

Perform the movement modes snapshot operation on `CcbPlatformServices`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character handle.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a detached CcbMovementModesSnapshot.

<!-- ccb-lua-function:CcbPlatformServices.mutations_snapshot -->
#### `ccb.services.mutations_snapshot(character, limit)` {#ccbplatformservices-mutations_snapshot}

Perform the mutations snapshot operation on `CcbPlatformServices`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character handle.
    - `limit` (<code>integer</code>, optional) — Value for limit.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a detached bounded mutation list.

<!-- ccb-lua-function:CcbPlatformServices.nearby_creatures_snapshot -->
#### `ccb.services.nearby_creatures_snapshot(character, radius, limit)` {#ccbplatformservices-nearby_creatures_snapshot}

Perform the nearby creatures snapshot operation on `CcbPlatformServices`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character handle used as the observer.
    - `radius` (<code>integer</code>, optional) — Value for radius.
    - `limit` (<code>integer</code>, optional) — Value for limit.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a detached bounded creature list.

<!-- ccb-lua-function:CcbPlatformServices.skills_snapshot -->
#### `ccb.services.skills_snapshot(character, limit)` {#ccbplatformservices-skills_snapshot}

Perform the skills snapshot operation on `CcbPlatformServices`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character handle.
    - `limit` (<code>integer</code>, optional) — Value for limit.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a detached bounded skill list.

<!-- ccb-lua-function:CcbPlatformServices.time_snapshot -->
#### `ccb.services.time_snapshot()` {#ccbplatformservices-time_snapshot}

Perform the time snapshot operation on `CcbPlatformServices`.

- **Parameters**
    - None
- **Returns**
    - [<code>CcbTimeSnapshot</code>](services-utility.md#ccbtimesnapshot)

<!-- ccb-lua-function:CcbPlatformServices.translate -->
#### `ccb.services.translate(text, context)` {#ccbplatformservices-translate}

Translate runtime text using the current game language. Available after world_ready. Uses native translation-object semantics: empty text stays empty without a catalog lookup. Text and context accept embedded NUL and have no imposed byte limit. Context lookup uses C-string prefixes; without context, disabled localization preserves all source bytes. Missing translations return the native source text (or its C-string prefix). The lookup runs when called, so dialogue callbacks can compose separately translated fragments.

- **Parameters**
    - `text` (<code>string</code>) — Literal source text for extraction.
    - `context` (<code>string</code>, optional) — Literal disambiguation context.
- **Returns**
    - <code>string</code>
- **Example** (Translate text using active game locale)

  ```lua
  local ccb = require("ccb")
  -- Translate runtime text using the player's active language catalog
  local text = ccb.services.translate("Charge complete")
  ```

<!-- ccb-lua-function:CcbPlatformServices.translate_plural -->
#### `ccb.services.translate_plural(singular, plural, count, context)` {#ccbplatformservices-translate_plural}

Translate runtime plural text using the native catalog's plural rules. Without a translation, count 1 selects singular; other counts select plural. Available after world_ready. Text/context must not contain NUL.

- **Parameters**
    - `singular` (<code>string</code>) — Literal singular source text.
    - `plural` (<code>string</code>) — Literal plural source text.
    - `count` (<code>integer</code>) — Nonnegative and representable by the target's native size_t.
    - `context` (<code>string</code>, optional) — Literal disambiguation context.
- **Returns**
    - <code>string</code>

<!-- ccb-lua-function:CcbPlatformServices.turn -->
#### `ccb.services.turn()` {#ccbplatformservices-turn}

Perform the turn operation on `CcbPlatformServices`.

- **Parameters**
    - None
- **Returns**
    - <code>integer</code>
- **Example** (Read the current turn number)

  ```lua
  local ccb = require("ccb")
  -- Read the current game turn count
  local now = ccb.services.turn()
  ```

<!-- ccb-lua-function:CcbPlatformServices.turn_native_int -->
#### `ccb.services.turn_native_int()` {#ccbplatformservices-turn_native_int}

Return the current turn using the native int conversion used by legacy effects.

- **Parameters**
    - None
- **Returns**
    - <code>integer</code>

<!-- ccb-lua-function:CcbPlatformServices.weather_snapshot -->
#### `ccb.services.weather_snapshot()` {#ccbplatformservices-weather_snapshot}

Perform the weather snapshot operation on `CcbPlatformServices`.

- **Parameters**
    - None
- **Returns**
    - [<code>CcbWeatherSnapshot</code>](services-world.md#ccbweathersnapshot)
