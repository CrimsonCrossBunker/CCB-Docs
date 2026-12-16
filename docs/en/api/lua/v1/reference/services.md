---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: api.lua.v1.reference.services
title: 'Lua Platform v1: Domain Services (ccb.services)'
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
source_fingerprint: 8de69d25c97be3869a14b92984d512ea7828fe3f18d5212c4c4c518da0f2cb59
authority: api-contract
verified_commit: 51d8531eed168fba4b86eeb6bb1a5a72e6da947d
verified_at: '2026-12-16'
generated: true
generated_by: scripts/generate_lua_platform_v1_reference.py
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 4cd89a2cb405fa15e1d2644eedba2e7cb7b40578aaff3944e67f855821d7a890
prerequisites:
- api.lua.platform-v1.overview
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
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/51d8531eed168fba4b86eeb6bb1a5a72e6da947d
source_urls:
- path: data/lua/reference/ccb_platform_api_v1.json
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/reference/ccb_platform_api_v1.json
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28api.lua.v1.reference.services%29%3A+&body=Document+ID%3A+api.lua.v1.reference.services%0ALanguage%3A+en%0AVerified+commit%3A+51d8531eed168fba4b86eeb6bb1a5a72e6da947d%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Lua Platform v1: Domain Services (ccb.services)

> Generated from CCB Lua Platform v1 contracts and LuaLS declarations; do not edit by hand.
> Verified commit: `51d8531eed168fba4b86eeb6bb1a5a72e6da947d` · [Lua Platform v1 Overview](../overview.md) · [Complete Class & Function Index](class-index.md)

<!-- ccb-lua-api-v1-summary: total_classes=1492 total_functions=2095 volume_classes=512 volume_functions=951 -->
**Machine source:** `data/lua/reference/ccb_platform_api_v1.json`, `data/lua/types/ccb_platform_v1.d.lua`

**Contract summary:** 1492 classes, 2095 functions, 55 type aliases, 183 native export roots (409 registration files); this volume covers 512 classes and 951 functions.

**Reference Volumes:** [Lua Platform v1: Entrypoint and Core Types](entrypoint-and-core.md) · [Lua Platform v1: Content Definitions and Builders (ccb.content)](content.md) · [Lua Platform v1: Runtime and Event Hooks (ccb.runtime)](runtime-and-events.md) · **Lua Platform v1: Domain Services (ccb.services)** · [Lua Platform v1: NPC Dialogue System (ccb.dialogue)](dialogue.md) · [Lua Platform v1: State, Tasks, and Presentation](state-tasks-presentation.md) · [Lua Platform v1: Complete Class and Function Index](class-index.md)

`ccb.services` exposes 60+ domain sub-services and 22 top-level snapshot/text helpers. Live entity operations validate generation-checked `GameHandle` values and fail closed via `CcbResult`.

## ccb.services Sub-Service Directory

| Service | Type | Functions |
| --- | --- | --- |
| <code>ccb.services.lore</code> | [<code>CcbPlatformLoreApi</code>](#ccbplatformloreapi) | 3 |
| <code>ccb.services.native_events</code> | [<code>CcbPlatformNativeEventsApi</code>](runtime-and-events.md#ccbplatformnativeeventsapi) | 1 |
| <code>ccb.services.snippets</code> | [<code>CcbPlatformSnippetsApi</code>](#ccbplatformsnippetsapi) | 9 |
| <code>ccb.services.text</code> | [<code>CcbPlatformTextApi</code>](#ccbplatformtextapi) | 1 |
| <code>ccb.services.tileset</code> | [<code>CcbPlatformTilesetApi</code>](#ccbplatformtilesetapi) | 2 |
| <code>ccb.services.achievements</code> | [<code>CcbPlatformAchievementsApi</code>](#ccbplatformachievementsapi) | 1 |
| <code>ccb.services.activities</code> | [<code>CcbPlatformActivitiesApi</code>](#ccbplatformactivitiesapi) | 20 |
| <code>ccb.services.addictions</code> | [<code>CcbAddictionsApi</code>](#ccbaddictionsapi) | 8 |
| <code>ccb.services.bionics</code> | [<code>CcbPlatformBionicsApi</code>](#ccbplatformbionicsapi) | 14 |
| <code>ccb.services.camps</code> | [<code>CcbCampsApi</code>](#ccbcampsapi) | 10 |
| <code>ccb.services.characters</code> | [<code>CcbCharactersApi</code>](#ccbcharactersapi) | 60 |
| <code>ccb.services.constants</code> | [<code>CcbConstantsApi</code>](#ccbconstantsapi) | 1 |
| <code>ccb.services.coords</code> | [<code>CcbCoordsApi</code>](#ccbcoordsapi) | 45 |
| <code>ccb.services.crafting</code> | [<code>CcbCraftingApi</code>](#ccbcraftingapi) | 1 |
| <code>ccb.services.creatures</code> | [<code>CcbCreaturesApi</code>](#ccbcreaturesapi) | 17 |
| <code>ccb.services.effects</code> | [<code>CcbEffectsApi</code>](#ccbeffectsapi) | 9 |
| <code>ccb.services.enums</code> | [<code>CcbEnumsApi</code>](#ccbenumsapi) | 5 |
| <code>ccb.services.factions</code> | [<code>CcbFactionsApi</code>](#ccbfactionsapi) | 15 |
| <code>ccb.services.followers</code> | [<code>CcbFollowersApi</code>](#ccbfollowersapi) | 3 |
| <code>ccb.services.handles</code> | [<code>CcbHandlesApi</code>](entrypoint-and-core.md#ccbhandlesapi) | 1 |
| <code>ccb.services.interaction</code> | [<code>CcbPlatformInteractionApi</code>](#ccbplatforminteractionapi) | 4 |
| <code>ccb.services.hordes</code> | [<code>CcbHordesApi</code>](#ccbhordesapi) | 17 |
| <code>ccb.services.inventory</code> | [<code>CcbPlatformInventoryApi</code>](#ccbplatforminventoryapi) | 2 |
| <code>ccb.services.items</code> | [<code>CcbItemsApi</code>](#ccbitemsapi) | 29 |
| <code>ccb.services.item_categories</code> | [<code>CcbItemCategoriesApi</code>](#ccbitemcategoriesapi) | 3 |
| <code>ccb.services.martial_arts</code> | [<code>CcbPlatformMartialArtsApi</code>](#ccbplatformmartialartsapi) | 15 |
| <code>ccb.services.messages</code> | [<code>CcbPlatformMessagesApi</code>](#ccbplatformmessagesapi) | 4 |
| <code>ccb.services.missions</code> | [<code>CcbMissionsApi</code>](#ccbmissionsapi) | 21 |
| <code>ccb.services.mods</code> | [<code>CcbModsApi</code>](#ccbmodsapi) | 2 |
| <code>ccb.services.morale</code> | [<code>CcbPlatformMoraleApi</code>](#ccbplatformmoraleapi) | 2 |
| <code>ccb.services.mapgen</code> | [<code>CcbMapgenApi</code>](#ccbmapgenapi) | 10 |
| <code>ccb.services.map</code> | [<code>CcbMapApi</code>](#ccbmapapi) | 4 |
| <code>ccb.services.mutations</code> | [<code>CcbMutationsApi</code>](#ccbmutationsapi) | 23 |
| <code>ccb.services.needs</code> | [<code>CcbNeedsApi</code>](#ccbneedsapi) | 32 |
| <code>ccb.services.npcs</code> | [<code>CcbNpcsApi</code>](#ccbnpcsapi) | 55 |
| <code>ccb.services.options</code> | [<code>CcbOptionsApi</code>](#ccboptionsapi) | 1 |
| <code>ccb.services.overmap</code> | [<code>CcbOvermapApi</code>](#ccbovermapapi) | 20 |
| <code>ccb.services.proficiencies</code> | [<code>CcbProficienciesApi</code>](#ccbproficienciesapi) | 12 |
| <code>ccb.services.progression</code> | [<code>CcbPlatformProgressionApi</code>](#ccbplatformprogressionapi) | 1 |
| <code>ccb.services.random</code> | [<code>CcbPlatformRandomApi</code>](#ccbplatformrandomapi) | 10 |
| <code>ccb.services.recipes</code> | [<code>CcbPlatformRecipesApi</code>](#ccbplatformrecipesapi) | 11 |
| <code>ccb.services.relocation</code> | [<code>CcbRelocationApi</code>](#ccbrelocationapi) | 12 |
| <code>ccb.services.requirements</code> | [<code>CcbRequirementsApi</code>](#ccbrequirementsapi) | 4 |
| <code>ccb.services.registry</code> | [<code>CcbRegistryApi</code>](#ccbregistryapi) | 5 |
| <code>ccb.services.safety</code> | [<code>CcbSafetyApi</code>](#ccbsafetyapi) | 1 |
| <code>ccb.services.serde</code> | [<code>CcbSerdeApi</code>](#ccbserdeapi) | 3 |
| <code>ccb.services.skills</code> | [<code>CcbSkillsApi</code>](#ccbskillsapi) | 10 |
| <code>ccb.services.sound</code> | [<code>CcbPlatformSoundApi</code>](#ccbplatformsoundapi) | 6 |
| <code>ccb.services.space</code> | [<code>CcbSpaceApi</code>](#ccbspaceapi) | 9 |
| <code>ccb.services.monsters</code> | [<code>CcbMonstersApi</code>](#ccbmonstersapi) | 13 |
| <code>ccb.services.spawns</code> | [<code>CcbSpawnsApi</code>](#ccbspawnsapi) | 9 |
| <code>ccb.services.spells</code> | [<code>CcbSpellsApi</code>](#ccbspellsapi) | 31 |
| <code>ccb.services.statistics</code> | [<code>CcbStatisticsApi</code>](#ccbstatisticsapi) | 10 |
| <code>ccb.services.targeting</code> | [<code>CcbTargetingApi</code>](#ccbtargetingapi) | 10 |
| <code>ccb.services.time</code> | [<code>CcbTimeApi</code>](#ccbtimeapi) | 13 |
| <code>ccb.services.trade</code> | [<code>CcbTradeApi</code>](#ccbtradeapi) | 7 |
| <code>ccb.services.types</code> | [<code>CcbTypesApi</code>](#ccbtypesapi) | 2 |
| <code>ccb.services.units</code> | [<code>CcbUnitsApi</code>](#ccbunitsapi) | 3 |
| <code>ccb.services.variables</code> | [<code>CcbVariablesApi</code>](#ccbvariablesapi) | 19 |
| <code>ccb.services.vehicles</code> | [<code>CcbVehiclesApi</code>](#ccbvehiclesapi) | 22 |
| <code>ccb.services.vitamins</code> | [<code>CcbVitaminsApi</code>](#ccbvitaminsapi) | 7 |
| <code>ccb.services.environment_models</code> | [<code>CcbEnvironmentModelsApi</code>](#ccbenvironmentmodelsapi) | 3 |
| <code>ccb.services.weather</code> | [<code>CcbWeatherApi</code>](#ccbweatherapi) | 21 |
| <code>ccb.services.wounds</code> | [<code>CcbPlatformWoundsApi</code>](#ccbplatformwoundsapi) | 11 |
| <code>ccb.services.world</code> | [<code>CcbWorldApi</code>](#ccbworldapi) | 25 |
| <code>ccb.services.zones</code> | [<code>CcbZonesApi</code>](#ccbzonesapi) | 12 |
| <code>ccb.services.gameplay</code> | [<code>CcbPlatformGameplayApi</code>](#ccbplatformgameplayapi) | 0 |
| <code>ccb.services.equipment</code> | [<code>CcbEquipmentApi</code>](#ccbequipmentapi) | 4 |

## Types and API Reference

### CcbPlatformServices

<!-- ccb-lua-class:CcbPlatformServices -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:16371</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L16371)

**Fields (68):**

| Field | Type | Description |
| --- | --- | --- |
| <code>lore</code> | <code>CcbPlatformLoreApi</code> | none |
| <code>native_events</code> | <code>CcbPlatformNativeEventsApi</code> | none |
| <code>snippets</code> | <code>CcbPlatformSnippetsApi</code> | none |
| <code>text</code> | <code>CcbPlatformTextApi</code> | none |
| <code>tileset</code> | <code>CcbPlatformTilesetApi</code> | none |
| <code>achievements</code> | <code>CcbPlatformAchievementsApi</code> | none |
| <code>activities</code> | <code>CcbPlatformActivitiesApi</code> | none |
| <code>addictions</code> | <code>CcbAddictionsApi</code> | none |
| <code>bionics</code> | <code>CcbPlatformBionicsApi</code> | none |
| <code>camps</code> | <code>CcbCampsApi</code> | none |
| <code>characters</code> | <code>CcbCharactersApi</code> | none |
| <code>constants</code> | <code>CcbConstantsApi</code> | none |
| <code>coords</code> | <code>CcbCoordsApi</code> | none |
| <code>crafting</code> | <code>CcbCraftingApi</code> | none |
| <code>creatures</code> | <code>CcbCreaturesApi</code> | none |
| <code>effects</code> | <code>CcbEffectsApi</code> | none |
| <code>enums</code> | <code>CcbEnumsApi</code> | none |
| <code>factions</code> | <code>CcbFactionsApi</code> | none |
| <code>followers</code> | <code>CcbFollowersApi</code> | none |
| <code>handles</code> | <code>CcbHandlesApi</code> | Handles are bound to the exact Platform Mod runtime owner as well as its runtime/world generations. |
| <code>interaction</code> | <code>CcbPlatformInteractionApi</code> | none |
| <code>hordes</code> | <code>CcbHordesApi</code> | none |
| <code>inventory</code> | <code>CcbPlatformInventoryApi</code> | none |
| <code>items</code> | <code>CcbItemsApi</code> | none |
| <code>item_categories</code> | <code>CcbItemCategoriesApi</code> | Runtime item-category spawn-rate service; distinct from content.ItemCategoryDefinition. |
| <code>martial_arts</code> | <code>CcbPlatformMartialArtsApi</code> | none |
| <code>messages</code> | <code>CcbPlatformMessagesApi</code> | none |
| <code>missions</code> | <code>CcbMissionsApi</code> | none |
| <code>mods</code> | <code>CcbModsApi</code> | none |
| <code>morale</code> | <code>CcbPlatformMoraleApi</code> | none |
| <code>mapgen</code> | <code>CcbMapgenApi</code> | none |
| <code>map</code> | <code>CcbMapApi</code> | Token-gated loaded map tile snapshots and edits. |
| <code>mutations</code> | <code>CcbMutationsApi</code> | none |
| <code>needs</code> | <code>CcbNeedsApi</code> | none |
| <code>npcs</code> | <code>CcbNpcsApi</code> | none |
| <code>options</code> | <code>CcbOptionsApi</code> | none |
| <code>overmap</code> | <code>CcbOvermapApi</code> | none |
| <code>proficiencies</code> | <code>CcbProficienciesApi</code> | none |
| <code>progression</code> | <code>CcbPlatformProgressionApi</code> | none |
| <code>random</code> | <code>CcbPlatformRandomApi</code> | none |
| <code>recipes</code> | <code>CcbPlatformRecipesApi</code> | none |
| <code>relocation</code> | <code>CcbRelocationApi</code> | none |
| <code>requirements</code> | <code>CcbRequirementsApi</code> | none |
| <code>registry</code> | <code>CcbRegistryApi</code> | Read-only native definition registry. |
| <code>safety</code> | <code>CcbSafetyApi</code> | none |
| <code>serde</code> | <code>CcbSerdeApi</code> | none |
| <code>skills</code> | <code>CcbSkillsApi</code> | none |
| <code>sound</code> | <code>CcbPlatformSoundApi</code> | none |
| <code>space</code> | <code>CcbSpaceApi</code> | none |
| <code>monsters</code> | <code>CcbMonstersApi</code> | none |
| <code>spawns</code> | <code>CcbSpawnsApi</code> | none |
| <code>spells</code> | <code>CcbSpellsApi</code> | none |
| <code>statistics</code> | <code>CcbStatisticsApi</code> | none |
| <code>targeting</code> | <code>CcbTargetingApi</code> | none |
| <code>time</code> | <code>CcbTimeApi</code> | none |
| <code>trade</code> | <code>CcbTradeApi</code> | none |
| <code>types</code> | <code>CcbTypesApi</code> | none |
| <code>units</code> | <code>CcbUnitsApi</code> | none |
| <code>variables</code> | <code>CcbVariablesApi</code> | none |
| <code>vehicles</code> | <code>CcbVehiclesApi</code> | none |
| <code>vitamins</code> | <code>CcbVitaminsApi</code> | none |
| <code>environment_models</code> | <code>CcbEnvironmentModelsApi</code> | none |
| <code>weather</code> | <code>CcbWeatherApi</code> | none |
| <code>wounds</code> | <code>CcbPlatformWoundsApi</code> | none |
| <code>world</code> | <code>CcbWorldApi</code> | none |
| <code>zones</code> | <code>CcbZonesApi</code> | none |
| <code>gameplay</code> | <code>CcbPlatformGameplayApi</code> | none |
| <code>equipment</code> | <code>CcbEquipmentApi</code> | none |

**Methods and Functions (22):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:CcbPlatformServices.activity_snapshot --><code>CcbPlatformServices.activity_snapshot(character, limit)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character handle.<br><code>limit?</code>: <code>integer</code> | <code>CcbResult</code> — result `value` is a detached bounded activity snapshot. | none |
| <!-- ccb-lua-function:CcbPlatformServices.bionics_snapshot --><code>CcbPlatformServices.bionics_snapshot(character, limit)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character handle.<br><code>limit?</code>: <code>integer</code> | <code>CcbResult</code> — result `value` is a detached bounded bionic list. | none |
| <!-- ccb-lua-function:CcbPlatformServices.character_snapshot --><code>CcbPlatformServices.character_snapshot(character)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character handle; no implicit avatar is selected. | <code>CcbResult</code> — result `value` is a detached CcbCharacterSnapshot. | none |
| <!-- ccb-lua-function:CcbPlatformServices.current_tile_snapshot --><code>CcbPlatformServices.current_tile_snapshot(character, field_limit)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character handle.<br><code>field_limit?</code>: <code>integer</code> | <code>CcbResult</code> — result `value` is a detached bounded tile snapshot. | none |
| <!-- ccb-lua-function:CcbPlatformServices.diagnostic --><code>CcbPlatformServices.diagnostic(text)</code> | <code>text</code>: <code>string</code> — Diagnostic text, with no additional byte limit. | <code>nil</code> | Report an explicit developer diagnostic through the native debug-message facility. Requires an active world callback; does not evaluate an expression or change gameplay state. |
| <!-- ccb-lua-function:CcbPlatformServices.effects_snapshot --><code>CcbPlatformServices.effects_snapshot(character, limit)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character handle.<br><code>limit?</code>: <code>integer</code> | <code>CcbResult</code> — result `value` is a detached bounded effect list. | none |
| <!-- ccb-lua-function:CcbPlatformServices.equipment_snapshot --><code>CcbPlatformServices.equipment_snapshot(character, limit)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character handle.<br><code>limit?</code>: <code>integer</code> | <code>CcbResult</code> — result `value` is a detached bounded equipment snapshot. | none |
| <!-- ccb-lua-function:CcbPlatformServices.format --><code>CcbPlatformServices.format(text, arguments)</code> | <code>text</code>: <code>string</code> — Native printf format string.<br><code>arguments</code>: <code>(string&#124;number&#124;boolean)[]</code> — Dense ordered arguments; use an empty array for no arguments. | <code>string</code> | Format text with the game's native printf syntax, including positional %1$s arguments. Available after world_ready. Pass translated text from translate/translate_plural when needed. Arguments are a dense array; NUL text/strings, unsupported values and format mismatches raise errors. |
| <!-- ccb-lua-function:CcbPlatformServices.inventory_snapshot --><code>CcbPlatformServices.inventory_snapshot(character, limit)</code> | <code>limit?</code>: <code>integer</code><br><code>character</code>: <code>GameHandle</code> — Exact live Character handle.<br><code>limit?</code>: <code>integer</code> | <code>CcbResult</code> — result `value` is a detached CcbBoundedItemList. | none |
| <!-- ccb-lua-function:CcbPlatformServices.item_contents_snapshot --><code>CcbPlatformServices.item_contents_snapshot(character, item_handle, offset, limit)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character handle owning the searched inventory.<br><code>item_handle</code>: <code>GameHandle</code> — Exact item handle owned by `character`; no UID search is performed.<br><code>offset?</code>: <code>integer</code> — Non-negative bounded page offset.<br><code>limit?</code>: <code>integer</code> — Positive bounded page size. | <code>CcbResult</code> — result `value` is a detached bounded contents snapshot. | none |
| <!-- ccb-lua-function:CcbPlatformServices.message --><code>CcbPlatformServices.message(text)</code> | <code>text</code> | <code>nil</code> | none |
| <!-- ccb-lua-function:CcbPlatformServices.missions_snapshot --><code>CcbPlatformServices.missions_snapshot(character, limit)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character handle.<br><code>limit?</code>: <code>integer</code> | <code>CcbResult</code> — result `value` is a detached bounded mission list. | none |
| <!-- ccb-lua-function:CcbPlatformServices.movement_modes_snapshot --><code>CcbPlatformServices.movement_modes_snapshot(character)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character handle. | <code>CcbResult</code> — result `value` is a detached CcbMovementModesSnapshot. | none |
| <!-- ccb-lua-function:CcbPlatformServices.mutations_snapshot --><code>CcbPlatformServices.mutations_snapshot(character, limit)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character handle.<br><code>limit?</code>: <code>integer</code> | <code>CcbResult</code> — result `value` is a detached bounded mutation list. | none |
| <!-- ccb-lua-function:CcbPlatformServices.nearby_creatures_snapshot --><code>CcbPlatformServices.nearby_creatures_snapshot(character, radius, limit)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character handle used as the observer.<br><code>radius?</code>: <code>integer</code><br><code>limit?</code>: <code>integer</code> | <code>CcbResult</code> — result `value` is a detached bounded creature list. | none |
| <!-- ccb-lua-function:CcbPlatformServices.skills_snapshot --><code>CcbPlatformServices.skills_snapshot(character, limit)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character handle.<br><code>limit?</code>: <code>integer</code> | <code>CcbResult</code> — result `value` is a detached bounded skill list. | none |
| <!-- ccb-lua-function:CcbPlatformServices.time_snapshot --><code>CcbPlatformServices.time_snapshot()</code> | none | <code>CcbTimeSnapshot</code> | none |
| <!-- ccb-lua-function:CcbPlatformServices.translate --><code>CcbPlatformServices.translate(text, context)</code> | <code>text</code>: <code>string</code> — Literal source text for extraction.<br><code>context?</code>: <code>string</code> — Literal disambiguation context. | <code>string</code> | Translate runtime text using the current game language. Available after world_ready. Uses native translation-object semantics: empty text stays empty without a catalog lookup. Text and context accept embedded NUL and have no imposed byte limit. Context lookup uses C-string prefixes; without context, disabled localization preserves all source bytes. Missing translations return the native source text (or its C-string prefix). The lookup runs when called, so dialogue callbacks can compose separately translated fragments. |
| <!-- ccb-lua-function:CcbPlatformServices.translate_plural --><code>CcbPlatformServices.translate_plural(singular, plural, count, context)</code> | <code>singular</code>: <code>string</code> — Literal singular source text.<br><code>plural</code>: <code>string</code> — Literal plural source text.<br><code>count</code>: <code>integer</code> — Nonnegative and representable by the target's native size_t.<br><code>context?</code>: <code>string</code> — Literal disambiguation context. | <code>string</code> | Translate runtime plural text using the native catalog's plural rules. Without a translation, count 1 selects singular; other counts select plural. Available after world_ready. Text/context must not contain NUL. |
| <!-- ccb-lua-function:CcbPlatformServices.turn --><code>CcbPlatformServices.turn()</code> | none | <code>integer</code> | none |
| <!-- ccb-lua-function:CcbPlatformServices.turn_native_int --><code>CcbPlatformServices.turn_native_int()</code> | none | <code>integer</code> | Return the current turn using the native int conversion used by legacy effects. |
| <!-- ccb-lua-function:CcbPlatformServices.weather_snapshot --><code>CcbPlatformServices.weather_snapshot()</code> | none | <code>CcbWeatherSnapshot</code> | none |

### CampBlueprintNeeds

<!-- ccb-lua-class:CampBlueprintNeeds -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:2039</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L2039)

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
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:2046</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L2046)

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
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:2035</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L2035)

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Native camp capability or upgrade ID. |
| <code>amount?</code> | <code>integer</code> | Positive contribution or required amount; defaults to one. |

### CampExpansionToken

<!-- ccb-lua-class:CampExpansionToken -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:14082</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L14082)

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
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:8093</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L8093)

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>terrain</code> | <code>string</code> | Legacy overmap terrain that should have a camp. |
| <code>name</code> | <code>string&#124;LocalizedText</code> | Camp name without a context or plural. |
| <code>faction</code> | <code>string</code> | Owner of the migrated camp. |

### CampTaskToken

<!-- ccb-lua-class:CampTaskToken -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:14217</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L14217)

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
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:18652</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L18652)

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
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:18661</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L18661)

**Methods and Functions (7):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:CcbAchievementsApi.definition --><code>CcbAchievementsApi.definition(id)</code> | <code>id</code>: <code>GameId</code> — GameId&lt;achievement&gt;. | <code>table</code> — Detached achievement definition snapshot. | none |
| <!-- ccb-lua-function:CcbAchievementsApi.definitions --><code>CcbAchievementsApi.definitions(options)</code> | <code>options?</code>: <code>CcbAchievementQueryOptions</code> | <code>table</code> — Detached bounded page of achievement definitions. | none |
| <!-- ccb-lua-function:CcbAchievementsApi.get --><code>CcbAchievementsApi.get(id)</code> | <code>id</code>: <code>GameId</code> — GameId&lt;achievement&gt;. | <code>CcbResult</code> — result `value` is a detached live achievement state snapshot. | none |
| <!-- ccb-lua-function:CcbAchievementsApi.list --><code>CcbAchievementsApi.list(options)</code> | <code>options?</code>: <code>CcbAchievementQueryOptions</code> | <code>CcbResult</code> — result `value` is a bounded page of live achievement state snapshots. | none |
| <!-- ccb-lua-function:CcbAchievementsApi.report --><code>CcbAchievementsApi.report(id, completion)</code> | <code>id</code>: <code>GameId</code> — GameId&lt;achievement&gt;.<br><code>completion</code>: <code>string</code> — Completion status reported for a manual achievement. | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbAchievementsApi.reset --><code>CcbAchievementsApi.reset(id)</code> | <code>id</code>: <code>GameId</code> — GameId&lt;achievement&gt;. | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbAchievementsApi.set_enabled --><code>CcbAchievementsApi.set_enabled(enabled)</code> | <code>enabled</code>: <code>boolean</code> — Enable or disable achievement tracking. | <code>CcbResult</code> | none |

### CcbAddictionQueryOptions

<!-- ccb-lua-class:CcbAddictionQueryOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:16164</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L16164)

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | Non-negative page offset. |
| <code>limit?</code> | <code>integer</code> | Bounded page limit. |
| <code>query?</code> | <code>string</code> | Optional substring filter. |

### CcbAddictionSetAdjustments

<!-- ccb-lua-class:CcbAddictionSetAdjustments -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:16169</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L16169)

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>intensity?</code> | <code>integer</code> | Target addiction intensity. |
| <code>sated?</code> | <code>integer</code> | Target sated duration/ticks. |

### CcbAddictionsApi

<!-- ccb-lua-class:CcbAddictionsApi -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:16173</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L16173)

**Methods and Functions (8):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:CcbAddictionsApi.definition --><code>CcbAddictionsApi.definition(id)</code> | <code>id</code>: <code>GameId</code> — GameId&lt;addiction&gt;. | <code>table</code> — Detached addiction definition snapshot. | none |
| <!-- ccb-lua-function:CcbAddictionsApi.definitions --><code>CcbAddictionsApi.definitions(options)</code> | <code>options?</code>: <code>CcbAddictionQueryOptions</code> | <code>table</code> — Detached bounded page of registered addiction definitions. | none |
| <!-- ccb-lua-function:CcbAddictionsApi.expose --><code>CcbAddictionsApi.expose(character, id, strength)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character handle.<br><code>id</code>: <code>GameId</code> — GameId&lt;addiction&gt;.<br><code>strength</code>: <code>integer</code> — Exposure strength. | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbAddictionsApi.get --><code>CcbAddictionsApi.get(character, id)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character handle.<br><code>id</code>: <code>GameId</code> — GameId&lt;addiction&gt;. | <code>CcbResult</code> — result `value` is a detached addiction state snapshot. | none |
| <!-- ccb-lua-function:CcbAddictionsApi.list --><code>CcbAddictionsApi.list(character, options)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character handle.<br><code>options?</code>: <code>CcbAddictionQueryOptions</code> | <code>CcbResult</code> — result `value` is a bounded page of active addiction snapshots. | none |
| <!-- ccb-lua-function:CcbAddictionsApi.remove --><code>CcbAddictionsApi.remove(character, id)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character handle.<br><code>id</code>: <code>GameId</code> — GameId&lt;addiction&gt;. | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbAddictionsApi.run_effect --><code>CcbAddictionsApi.run_effect(character, id)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character handle.<br><code>id</code>: <code>GameId</code> — GameId&lt;addiction&gt;. | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbAddictionsApi.set --><code>CcbAddictionsApi.set(character, id, adjustments)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character handle.<br><code>id</code>: <code>GameId</code> — GameId&lt;addiction&gt;.<br><code>adjustments</code>: <code>CcbAddictionSetAdjustments</code> | <code>CcbResult</code> | none |

### CcbAvatarTeleportOptions

<!-- ccb-lua-class:CcbAvatarTeleportOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:15291</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L15291)

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>force?</code> | <code>boolean</code> | Native `force` policy: select a nearby passable tile for solid destinations and allow telefrag damage. |
| <code>force_safe?</code> | <code>boolean</code> | Native `force_safe` policy: select nearby passable/unoccupied destinations instead of telefragging. |

### CcbAvatarTeleportResult

<!-- ccb-lua-class:CcbAvatarTeleportResult -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:15303</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L15303) · **Inherits:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>value?</code> | <code>CcbAvatarTeleportValue</code> | Present when the request was well-formed and the exact Avatar handle resolved. |
| <code>error?</code> | <code>CcbPlatformResultError</code> | Present for unsupported/invalid handles; malformed options or non-absolute coordinates raise a Lua error. |

### CcbAvatarTeleportValue

<!-- ccb-lua-class:CcbAvatarTeleportValue -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:15295</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L15295)

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>accepted</code> | <code>boolean</code> | Native `teleport_to_point` return value; false means the teleport was not accepted, though native prechecks can still unboard the Avatar. |
| <code>changed</code> | <code>boolean</code> | True when native accepted the operation or the Avatar position/vehicle-boarded state changed; force fallback can end at the source square. |
| <code>scope</code> | <code>&#x27;avatar&#x27;</code> | none |
| <code>handle</code> | <code>GameHandle</code> | Current exact Avatar handle after the attempt. |
| <code>position</code> | <code>TripointCoord</code> | Current absolute map-square position after the attempt. |
| <code>overmap_terrain</code> | <code>TripointCoord</code> | Absolute overmap-terrain position derived from the current map-square position. |

### CcbBionicConfigureOptions

<!-- ccb-lua-class:CcbBionicConfigureOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:19618</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L19618)

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>auto_shutdown?</code> | <code>boolean</code> | Whether the bionic shuts down automatically at low power. |
| <code>safe_fuel_threshold?</code> | <code>number</code> | Safe fuel threshold percentage. |
| <code>show_sprite?</code> | <code>boolean</code> | Whether to render the bionic sprite. |

### CcbBionicDefinition

<!-- ccb-lua-class:CcbBionicDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:18992</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L18992)

Bionic definition field shape confirmed by current migration sources. Other snapshot fields are not declared here until their Lua contract is audited.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>name</code> | <code>string</code> | Localized display name. |

### CcbBionicDefinitionQueryOptions

<!-- ccb-lua-class:CcbBionicDefinitionQueryOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:19613</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L19613)

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | Non-negative page offset. |
| <code>limit?</code> | <code>integer</code> | Bounded page limit. |
| <code>query?</code> | <code>string</code> | Optional substring filter. |

### CcbBionicsApi

<!-- ccb-lua-class:CcbBionicsApi -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:18995</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L18995)

**Methods and Functions (5):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:CcbBionicsApi.definition --><code>CcbBionicsApi.definition(bionic)</code> | <code>bionic</code>: <code>GameId</code> — GameId&lt;bionic&gt;. | <code>CcbBionicDefinition</code> — detached definition snapshot. | none |
| <!-- ccb-lua-function:CcbBionicsApi.grant --><code>CcbBionicsApi.grant(character, bionic)</code> | <code>character</code>: <code>GameHandle</code><br><code>bionic</code>: <code>GameId</code> — GameId&lt;bionic&gt;. | <code>CcbResult</code> — result `value` contains changed, uid and count. | Grant directly through native Character rules, including storage capacity and duplicates. |
| <!-- ccb-lua-function:CcbBionicsApi.has --><code>CcbBionicsApi.has(character, bionic)</code> | <code>character</code>: <code>GameHandle</code><br><code>bionic</code>: <code>GameId</code> — GameId&lt;bionic&gt;. | <code>CcbResult</code> — result `value` is boolean. | Query one concrete bionic type; ANY is not a bionic GameId. |
| <!-- ccb-lua-function:CcbBionicsApi.remove_type --><code>CcbBionicsApi.remove_type(character, bionic)</code> | <code>character</code>: <code>GameHandle</code><br><code>bionic</code>: <code>GameId</code> — GameId&lt;bionic&gt;. | <code>CcbResult</code> — result `value` contains changed and count. | Remove the first matching native instance; absent types are harmless. |
| <!-- ccb-lua-function:CcbBionicsApi.summary --><code>CcbBionicsApi.summary(character)</code> | <code>character</code>: <code>GameHandle</code> — Exact avatar or NPC handle. | <code>CcbResult</code> — result `value` contains installed_count, power, maximum_power and has_capacity. | Inspect native installed count, stored power, maximum power and capacity independently. |

### CcbBodyPartIdResult

<!-- ccb-lua-class:CcbBodyPartIdResult -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:14522</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L14522) · **Inherits:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

by the same generation-safe native layer used by `ccb.services.characters`.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>value</code> | <code>GameId&#124;nil</code> | Anatomy-weighted selected body part; present on success. |

### CcbBodyPartsResult

<!-- ccb-lua-class:CcbBodyPartsResult -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:14525</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L14525) · **Inherits:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>value</code> | <code>GameId[]&#124;nil</code> | Complete body-part IDs in native anatomy order; present on success. |

### CcbBoundedItemList

<!-- ccb-lua-class:CcbBoundedItemList -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:20424</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L20424)

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>items</code> | <code>table</code> | none |
| <code>total</code> | <code>integer</code> | none |
| <code>returned</code> | <code>integer</code> | none |
| <code>limit</code> | <code>integer</code> | none |
| <code>truncated</code> | <code>boolean</code> | none |

### CcbCampCreateOptions

<!-- ccb-lua-class:CcbCampCreateOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:14461</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L14461)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>type</code> | <code>string</code> | Valid Platform camp type used to initialize the camp's base domain. |

### CcbCampExpansionDirection

<!-- ccb-lua-class:CcbCampExpansionDirection -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:14346</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L14346)

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>x</code> | <code>integer</code> | Relative OMT x direction in -1..1. |
| <code>y</code> | <code>integer</code> | Relative OMT y direction in -1..1. |

### CcbCampExpansionPage

<!-- ccb-lua-class:CcbCampExpansionPage -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:14367</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L14367)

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
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:14363</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L14363)

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | Explicit page offset, from 0 through 1000000. |
| <code>limit?</code> | <code>integer</code> | Maximum returned expansions, from 0 through 256. |

### CcbCampExpansionSnapshot

<!-- ccb-lua-class:CcbCampExpansionSnapshot -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:14350</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L14350)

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
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:14377</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L14377)

**Methods and Functions (4):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:CcbCampExpansionsApi.create --><code>CcbCampExpansionsApi.create(camp, manager, position, type, name)</code> | <code>camp</code>: <code>GameHandle</code> — Exact live camp handle.<br><code>manager</code>: <code>GameHandle</code> — Exact live avatar or NPC Character authorized for the camp.<br><code>position</code>: <code>TripointCoord</code> — Explicit absolute OMT expansion position in the camp domain.<br><code>type</code>: <code>string</code> — Valid Platform camp expansion type.<br><code>name</code>: <code>string</code> — Bounded detached expansion name. | <code>CcbResult</code> — result `value` is a CcbCampExpansionSnapshot with a stable token. | none |
| <!-- ccb-lua-function:CcbCampExpansionsApi.get --><code>CcbCampExpansionsApi.get(camp, manager, token)</code> | <code>camp</code>: <code>GameHandle</code> — Exact live camp handle.<br><code>manager</code>: <code>GameHandle</code> — Exact live avatar or NPC Character authorized for the camp.<br><code>token</code>: <code>CampExpansionToken</code> — Exact token for this camp and owner generation. | <code>CcbResult</code> — result `value` is a detached CcbCampExpansionSnapshot. | none |
| <!-- ccb-lua-function:CcbCampExpansionsApi.list --><code>CcbCampExpansionsApi.list(camp, manager, options)</code> | <code>camp</code>: <code>GameHandle</code> — Exact live camp handle.<br><code>manager</code>: <code>GameHandle</code> — Exact live avatar or NPC Character authorized for the camp.<br><code>options?</code>: <code>CcbCampExpansionPageOptions</code> | <code>CcbResult</code> — result `value` is a bounded CcbCampExpansionPage. | none |
| <!-- ccb-lua-function:CcbCampExpansionsApi.remove --><code>CcbCampExpansionsApi.remove(camp, manager, token)</code> | <code>camp</code>: <code>GameHandle</code> — Exact live camp handle.<br><code>manager</code>: <code>GameHandle</code> — Exact live avatar or NPC Character authorized for the camp.<br><code>token</code>: <code>CampExpansionToken</code> — Exact token for this camp and owner generation. | <code>CcbResult</code> — result `value` contains the retired expansion identity. | none |

### CcbCampFoodApi

<!-- ccb-lua-class:CcbCampFoodApi -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:14067</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L14067)

**Methods and Functions (2):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:CcbCampFoodApi.add --><code>CcbCampFoodApi.add(camp, manager, kcal)</code> | <code>camp</code>: <code>GameHandle</code> — Exact live camp handle.<br><code>manager</code>: <code>GameHandle</code> — Exact live avatar or NPC Character authorized for the camp.<br><code>kcal</code>: <code>integer</code> — Positive bounded calorie quantity. | <code>CcbResult</code> — result `value` is a CcbCampFoodMutation. | none |
| <!-- ccb-lua-function:CcbCampFoodApi.consume --><code>CcbCampFoodApi.consume(camp, manager, kcal)</code> | <code>camp</code>: <code>GameHandle</code> — Exact live camp handle.<br><code>manager</code>: <code>GameHandle</code> — Exact live avatar or NPC Character authorized for the camp.<br><code>kcal</code>: <code>integer</code> — Positive bounded calorie quantity. | <code>CcbResult</code> — result `value` is a CcbCampFoodMutation. | none |

### CcbCampFoodMutation

<!-- ccb-lua-class:CcbCampFoodMutation -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:14058</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L14058)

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
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:14013</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L14013)

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>kcal</code> | <code>integer</code> | Current owner-faction food supply in kilocalories. |
| <code>consumes_food</code> | <code>boolean</code> | Whether the owner has a finite consumable food supply. |

### CcbCampInventoryApi

<!-- ccb-lua-class:CcbCampInventoryApi -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:14420</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L14420)

**Methods and Functions (1):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:CcbCampInventoryApi.storage_tiles --><code>CcbCampInventoryApi.storage_tiles(camp, manager, options)</code> | <code>camp</code>: <code>GameHandle</code> — Exact live camp handle.<br><code>manager</code>: <code>GameHandle</code> — Exact live avatar or NPC Character authorized for the camp.<br><code>options?</code>: <code>table&lt;string, integer&gt;</code> — Bounded `offset` and `limit`. | <code>CcbResult</code> — result `value` is a CcbCampStorageTilePage; call services.items.page for live items. | none |

### CcbCampListOptions

<!-- ccb-lua-class:CcbCampListOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:14429</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L14429)

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>radius_omt?</code> | <code>integer</code> | Explicit query radius around the supplied absolute OMT center, from 0 through 360. |
| <code>limit?</code> | <code>integer</code> | Maximum returned snapshots, from 0 through 256. |

### CcbCampListPage

<!-- ccb-lua-class:CcbCampListPage -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:14445</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L14445)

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
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:14193</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L14193)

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
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:14203</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L14203)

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
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:14107</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L14107)

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>kind</code> | <code>&#x27;character&#x27;</code> | Exact holder kind accepted by recipe_work and upgrade_work. |
| <code>character</code> | <code>GameHandle</code> | Exact avatar or NPC Character handle owning the slot. |
| <code>slot</code> | <code>&#x27;inventory&#x27;&#124;&#x27;worn&#x27;&#124;&#x27;wielded&#x27;</code> | Explicit Character slot; no current-item fallback. |

### CcbCampRecipeHolderSnapshot

<!-- ccb-lua-class:CcbCampRecipeHolderSnapshot -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:14187</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L14187)

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>kind</code> | <code>&#x27;character&#x27;</code> | none |
| <code>character_id</code> | <code>integer</code> | Stable Character id recorded in the task descriptor. |
| <code>identity_generation</code> | <code>integer</code> | Character identity generation recorded at binding time. |
| <code>slot</code> | <code>&#x27;inventory&#x27;&#124;&#x27;worn&#x27;&#124;&#x27;wielded&#x27;</code> | none |

### CcbCampRecipeItemRequest

<!-- ccb-lua-class:CcbCampRecipeItemRequest -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:14181</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L14181)

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>item</code> | <code>GameHandle</code> | Exact generation-safe Item handle to escrow. |
| <code>source_holder</code> | <code>CcbCampRecipeHolder</code> | Exact holder containing `item` at start. |
| <code>quantity</code> | <code>integer</code> | Exact whole-item or charge quantity. |
| <code>tool</code> | <code>boolean</code> | True only for a complete owning tool Item; tools remain escrowed until claim. |

### CcbCampRecipeWorkDescriptor

<!-- ccb-lua-class:CcbCampRecipeWorkDescriptor -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:14112</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L14112)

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
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:14149</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L14149)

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
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:14009</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L14009)

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>GameId</code> | GameId&lt;item&gt; Existing camp resource fake id; vector indexes are not accepted. |
| <code>delta</code> | <code>integer</code> | Positive adds and negative consumes; the whole batch is preflighted. |

### CcbCampResourceEntry

<!-- ccb-lua-class:CcbCampResourceEntry -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:14003</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L14003)

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>GameId</code> | GameId&lt;item&gt; fake resource id; it is unique within this camp. |
| <code>ammo_id?</code> | <code>GameId</code> | GameId&lt;item&gt; Native charge id when the resource has one. |
| <code>available</code> | <code>integer</code> | Current available native charges. |
| <code>consumed</code> | <code>integer</code> | Native consumption bookkeeping value. |

### CcbCampResourcePage

<!-- ccb-lua-class:CcbCampResourcePage -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:14017</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L14017)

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
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:14096</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L14096)

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>GameId</code> | GameId&lt;item&gt; Existing camp resource fake id. |
| <code>amount</code> | <code>integer</code> | Positive bounded amount; duplicate keys are rejected. |

### CcbCampResourceWorkDescriptor

<!-- ccb-lua-class:CcbCampResourceWorkDescriptor -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:14100</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L14100)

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
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:14029</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L14029)

**Methods and Functions (4):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:CcbCampResourcesApi.add --><code>CcbCampResourcesApi.add(camp, manager, resource_id, amount)</code> | <code>camp</code>: <code>GameHandle</code> — Exact live camp handle.<br><code>manager</code>: <code>GameHandle</code> — Exact live avatar or NPC Character authorized for the camp.<br><code>resource_id</code>: <code>GameId</code> — GameId&lt;item&gt; existing camp resource fake id.<br><code>amount</code>: <code>integer</code> — Positive bounded native quantity. | <code>CcbResult</code> — result | none |
| <!-- ccb-lua-function:CcbCampResourcesApi.adjust --><code>CcbCampResourcesApi.adjust(camp, manager, changes)</code> | <code>camp</code>: <code>GameHandle</code> — Exact live camp handle.<br><code>manager</code>: <code>GameHandle</code> — Exact live avatar or NPC Character authorized for the camp.<br><code>changes</code>: <code>CcbCampResourceChange[]</code> — Dense typed resource changes; all are checked before commit. | <code>CcbResult</code> — result | none |
| <!-- ccb-lua-function:CcbCampResourcesApi.consume --><code>CcbCampResourcesApi.consume(camp, manager, resource_id, amount)</code> | <code>camp</code>: <code>GameHandle</code> — Exact live camp handle.<br><code>manager</code>: <code>GameHandle</code> — Exact live avatar or NPC Character authorized for the camp.<br><code>resource_id</code>: <code>GameId</code> — GameId&lt;item&gt; existing camp resource fake id.<br><code>amount</code>: <code>integer</code> — Positive bounded native quantity. | <code>CcbResult</code> — result | none |
| <!-- ccb-lua-function:CcbCampResourcesApi.snapshot --><code>CcbCampResourcesApi.snapshot(camp, manager, options)</code> | <code>camp</code>: <code>GameHandle</code> — Exact live camp handle.<br><code>manager</code>: <code>GameHandle</code> — Exact live avatar or NPC Character authorized for the camp.<br><code>options?</code>: <code>table&lt;string, integer&gt;</code> — Bounded `offset` and `limit`. | <code>CcbResult</code> — result `value` is a CcbCampResourcePage. | none |

### CcbCampSnapshot

<!-- ccb-lua-class:CcbCampSnapshot -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:14433</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L14433)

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
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:14406</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L14406)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>holder</code> | <code>CcbItemHolder</code> | Explicit `map_tile` holder for services.items.page/transfer. |

### CcbCampStorageTilePage

<!-- ccb-lua-class:CcbCampStorageTilePage -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:14409</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L14409)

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
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:14255</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L14255)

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
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:14211</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L14211)

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>resources</code> | <code>CcbCampResourceWorkChange[]</code> | Detached resource input liability currently held by the task. |
| <code>food_kcal</code> | <code>integer</code> | Detached owner-faction food liability currently held by the task. |
| <code>active</code> | <code>boolean</code> | True only while a reservation is held by a running task. |
| <code>discarded</code> | <code>boolean</code> | True when a terminal lifecycle boundary could not safely refund the liability. |

### CcbCampTaskSnapshot

<!-- ccb-lua-class:CcbCampTaskSnapshot -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:14230</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L14230)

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
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:14267</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L14267)

**Methods and Functions (10):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:CcbCampTasksApi.cancel --><code>CcbCampTasksApi.cancel(camp, manager, worker, token)</code> | <code>camp</code>: <code>GameHandle</code> — Exact live camp handle.<br><code>manager</code>: <code>GameHandle</code> — Exact live avatar or NPC Character authorized for the camp.<br><code>worker</code>: <code>GameHandle</code> — Exact live NPC worker handle.<br><code>token</code>: <code>CampTaskToken</code> — Exact active task token. | <code>CcbResult</code> — result `value` is a cancelled or `refund_pending` CcbCampTaskSnapshot; recipe/upgrade escrow is never silently dropped. | none |
| <!-- ccb-lua-function:CcbCampTasksApi.claim --><code>CcbCampTasksApi.claim(camp, manager, worker, token, destination_holder)</code> | <code>camp</code>: <code>GameHandle</code> — Exact live camp handle.<br><code>manager</code>: <code>GameHandle</code> — Exact live avatar or NPC Character authorized for the camp.<br><code>worker</code>: <code>GameHandle</code> — Exact worker identity carried by the token; recoverable escrow may use a stale unloaded handle.<br><code>token</code>: <code>CampTaskToken</code> — Exact refund_pending or completed_unclaimed token.<br><code>destination_holder</code>: <code>CcbCampRecipeHolder</code> — Explicit Character destination for recipe/upgrade escrow; all values must fit atomically. | <code>CcbResult</code> — result `value` is a retired CcbCampTaskSnapshot after successful claim. | none |
| <!-- ccb-lua-function:CcbCampTasksApi.complete --><code>CcbCampTasksApi.complete(camp, manager, worker, token)</code> | <code>camp</code>: <code>GameHandle</code> — Exact live camp handle.<br><code>manager</code>: <code>GameHandle</code> — Exact live avatar or NPC Character authorized for the camp.<br><code>worker</code>: <code>GameHandle</code> — Exact live NPC worker handle.<br><code>token</code>: <code>CampTaskToken</code> — Exact due running task token. | <code>CcbResult</code> — result `value` is a `completed_unclaimed` CcbCampTaskSnapshot for recipe_work or upgrade_work when escrow remains, or a completed snapshot otherwise. | none |
| <!-- ccb-lua-function:CcbCampTasksApi.create --><code>CcbCampTasksApi.create(camp, manager, worker, kind, descriptor)</code> | <code>camp</code>: <code>GameHandle</code> — Exact live camp handle.<br><code>manager</code>: <code>GameHandle</code> — Exact live avatar or NPC Character authorized for the camp.<br><code>worker</code>: <code>GameHandle</code> — Exact live NPC worker handle; no selected/current worker is used.<br><code>kind</code>: <code>CcbCampTaskKind</code> — Registered task kind; unsupported kinds fail closed.<br><code>descriptor?</code>: <code>CcbCampResourceWorkDescriptor&#124;CcbCampRecipeWorkDescriptor&#124;CcbCampUpgradeWorkDescriptor</code> — Required for typed task kinds; forbidden for `worker_reservation`. | <code>CcbResult</code> — result `value` is a pending CcbCampTaskSnapshot with a CampTaskToken. | none |
| <!-- ccb-lua-function:CcbCampTasksApi.get --><code>CcbCampTasksApi.get(camp, manager, worker, token)</code> | <code>camp</code>: <code>GameHandle</code> — Exact live camp handle.<br><code>manager</code>: <code>GameHandle</code> — Exact live avatar or NPC Character authorized for the camp.<br><code>worker</code>: <code>GameHandle</code> — Exact live NPC worker handle.<br><code>token</code>: <code>CampTaskToken</code> — Exact task token bound to all three handles. | <code>CcbResult</code> — result `value` is a CcbCampTaskSnapshot. | none |
| <!-- ccb-lua-function:CcbCampTasksApi.page --><code>CcbCampTasksApi.page(camp, manager, worker, options)</code> | <code>camp</code>: <code>GameHandle</code> — Exact live camp handle.<br><code>manager</code>: <code>GameHandle</code> — Exact live avatar or NPC Character authorized for the camp.<br><code>worker</code>: <code>GameHandle</code> — Exact live NPC worker handle.<br><code>options?</code>: <code>table&lt;string, integer&gt;</code> — Bounded `offset` and `limit`. | <code>CcbResult</code> — result `value` is a CcbCampTaskPage. | none |
| <!-- ccb-lua-function:CcbCampTasksApi.recall --><code>CcbCampTasksApi.recall(camp, manager, worker, token)</code> | <code>camp</code>: <code>GameHandle</code> — Exact live camp handle.<br><code>manager</code>: <code>GameHandle</code> — Exact live avatar or NPC Character authorized for the camp.<br><code>worker</code>: <code>GameHandle</code> — Exact live NPC worker handle.<br><code>token</code>: <code>CampTaskToken</code> — Exact active task token. | <code>CcbResult</code> — result `value` is a cancelled or `refund_pending` CcbCampTaskSnapshot; recipe/upgrade escrow is never silently dropped. | none |
| <!-- ccb-lua-function:CcbCampTasksApi.resolve --><code>CcbCampTasksApi.resolve(camp, manager, worker, token, destination_holder)</code> | <code>camp</code>: <code>GameHandle</code> — Exact live camp handle.<br><code>manager</code>: <code>GameHandle</code> — Exact live avatar or NPC Character authorized for the camp.<br><code>worker</code>: <code>GameHandle</code> — Exact live NPC worker handle.<br><code>token</code>: <code>CampTaskToken</code> — Exact task token bound to all three handles.<br><code>destination_holder?</code>: <code>CcbCampRecipeHolder</code> — Explicit Character destination for recipe/upgrade `refund_pending` or `completed_unclaimed` escrow; omitted means detached read only. | <code>CcbResult</code> — result `value` is a CcbCampTaskSnapshot. | none |
| <!-- ccb-lua-function:CcbCampTasksApi.retry --><code>CcbCampTasksApi.retry(camp, manager, worker, token, destination_holder)</code> | <code>camp</code>: <code>GameHandle</code> — Exact live camp handle.<br><code>manager</code>: <code>GameHandle</code> — Exact live avatar or NPC Character authorized for the camp.<br><code>worker</code>: <code>GameHandle</code> — Exact worker identity carried by the token; recoverable escrow may use a stale unloaded handle.<br><code>token</code>: <code>CampTaskToken</code> — Exact retryable refund_pending or completed_unclaimed token.<br><code>destination_holder</code>: <code>CcbCampRecipeHolder</code> — Explicit fallback holder for recipe/upgrade escrow; failure keeps escrow and token intact. | <code>CcbResult</code> — result `value` is a retired CcbCampTaskSnapshot after successful retry. | none |
| <!-- ccb-lua-function:CcbCampTasksApi.start --><code>CcbCampTasksApi.start(camp, manager, worker, token, requests_or_duration, duration_turns)</code> | <code>camp</code>: <code>GameHandle</code> — Exact live camp handle.<br><code>manager</code>: <code>GameHandle</code> — Exact live avatar or NPC Character authorized for the camp.<br><code>worker</code>: <code>GameHandle</code> — Exact live NPC worker handle.<br><code>token</code>: <code>CampTaskToken</code> — Exact pending task token.<br><code>requests_or_duration?</code>: <code>CcbCampRecipeItemRequest[]&#124;integer</code> — Typed recipe/upgrade Item requests, or the existing duration integer for worker/resource tasks.<br><code>duration_turns?</code>: <code>integer</code> — Optional second duration; recipe/upgrade/resource descriptors must match it exactly. | <code>CcbResult</code> — result `value` is a running CcbCampTaskSnapshot with task-owned escrow for recipe_work or upgrade_work. | none |

### CcbCampUpgradeCoreTarget

<!-- ccb-lua-class:CcbCampUpgradeCoreTarget -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:14125</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L14125)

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
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:14156</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L14156)

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>kind</code> | <code>&#x27;camp_core&#x27;</code> | none |
| <code>generation</code> | <code>integer</code> | Exact camp-core generation recorded in the task. |
| <code>position</code> | <code>TripointCoord</code> | Exact absolute overmap-terrain target position. |
| <code>terrain</code> | <code>string</code> | Exact expected pre-upgrade terrain. |
| <code>mapgen_args</code> | <code>CcbCampUpgradeMapgenArguments</code> | Detached authoritative blueprint arguments. |

### CcbCampUpgradeExpansionTarget

<!-- ccb-lua-class:CcbCampUpgradeExpansionTarget -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:14132</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L14132)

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
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:14163</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L14163)

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>kind</code> | <code>&#x27;expansion&#x27;</code> | none |
| <code>expansion_id</code> | <code>integer</code> | Stable expansion identity recorded in the task. |
| <code>expansion_generation</code> | <code>integer</code> | Expansion identity generation recorded in the task. |
| <code>position</code> | <code>TripointCoord</code> | Exact absolute overmap-terrain target position. |
| <code>terrain</code> | <code>string</code> | Exact expected pre-upgrade terrain. |
| <code>mapgen_args</code> | <code>CcbCampUpgradeMapgenArguments</code> | Detached authoritative blueprint arguments. |

### CcbCampUpgradeMapgenArgument

<!-- ccb-lua-class:CcbCampUpgradeMapgenArgument -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:14119</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L14119)

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>type</code> | <code>&#x27;int&#x27;&#124;&#x27;bool&#x27;&#124;&#x27;string&#x27;</code> | Detached primitive mapgen argument type. |
| <code>value</code> | <code>integer&#124;boolean&#124;string</code> | Detached primitive mapgen argument value. |

### CcbCampUpgradeWorkDescriptor

<!-- ccb-lua-class:CcbCampUpgradeWorkDescriptor -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:14141</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L14141)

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
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:14173</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L14173)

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
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:14453</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L14453)

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>resources</code> | <code>CcbCampResourcesApi</code> | none |
| <code>food</code> | <code>CcbCampFoodApi</code> | none |
| <code>inventory</code> | <code>CcbCampInventoryApi</code> | none |
| <code>tasks</code> | <code>CcbCampTasksApi</code> | none |
| <code>expansions</code> | <code>CcbCampExpansionsApi</code> | none |

**Methods and Functions (10):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:CcbCampsApi.assign_worker --><code>CcbCampsApi.assign_worker(camp, manager, worker)</code> | <code>camp</code>: <code>GameHandle</code> — Exact live camp handle.<br><code>manager</code>: <code>GameHandle</code> — Exact live avatar or NPC Character authorized for the camp.<br><code>worker</code>: <code>GameHandle</code> — Exact live NPC worker handle. | <code>CcbResult</code> — result `value` contains current camp/worker handles and assignment state. | none |
| <!-- ccb-lua-function:CcbCampsApi.create --><code>CcbCampsApi.create(owner_faction, manager, omt_position, name, options)</code> | <code>owner_faction</code>: <code>GameId</code> — Explicit faction owner; no player/avatar owner is inferred.<br><code>manager</code>: <code>GameHandle</code> — Exact live avatar or NPC Character belonging to owner_faction.<br><code>omt_position</code>: <code>TripointCoord</code> — Explicit absolute OMT position.<br><code>name</code>: <code>string</code> — Bounded camp name.<br><code>options</code>: <code>CcbCampCreateOptions</code> — Explicit camp type options. | <code>CcbResult</code> — result `value` is a detached CcbCampSnapshot with a new camp handle. | none |
| <!-- ccb-lua-function:CcbCampsApi.get --><code>CcbCampsApi.get(camp, manager)</code> | <code>camp</code>: <code>GameHandle</code> — Exact live camp handle.<br><code>manager</code>: <code>GameHandle</code> — Exact live avatar or NPC Character authorized for the camp. | <code>CcbResult</code> — result `value` is a detached CcbCampSnapshot. | none |
| <!-- ccb-lua-function:CcbCampsApi.has_player_owned_camp --><code>CcbCampsApi.has_player_owned_camp()</code> | none | <code>CcbResult</code> — result `value` is a boolean from the native global player camp-list and current-faction ownership query. | none |
| <!-- ccb-lua-function:CcbCampsApi.list --><code>CcbCampsApi.list(center, options)</code> | <code>center</code>: <code>TripointCoord</code> — Explicit absolute overmap-terrain query center; never inferred from the avatar.<br><code>options?</code>: <code>CcbCampListOptions</code> | <code>CcbResult</code> — result `value` is a bounded CcbCampListPage. | none |
| <!-- ccb-lua-function:CcbCampsApi.recall_worker --><code>CcbCampsApi.recall_worker(camp, manager, worker)</code> | <code>camp</code>: <code>GameHandle</code> — Exact live camp handle.<br><code>manager</code>: <code>GameHandle</code> — Exact live avatar or NPC Character authorized for the camp.<br><code>worker</code>: <code>GameHandle</code> — Exact live NPC worker handle. | <code>CcbResult</code> — result `value` contains current camp/worker handles and assignment state. | none |
| <!-- ccb-lua-function:CcbCampsApi.remove --><code>CcbCampsApi.remove(camp, manager)</code> | <code>camp</code>: <code>GameHandle</code> — Exact live camp handle.<br><code>manager</code>: <code>GameHandle</code> — Exact live avatar or NPC Character authorized for the camp. | <code>CcbResult</code> — result `value` contains the retired camp handle and stable id. | none |
| <!-- ccb-lua-function:CcbCampsApi.rename --><code>CcbCampsApi.rename(camp, manager, name)</code> | <code>camp</code>: <code>GameHandle</code> — Exact live camp handle.<br><code>manager</code>: <code>GameHandle</code> — Exact live avatar or NPC Character authorized for the camp.<br><code>name</code>: <code>string</code> — New bounded camp name. | <code>CcbResult</code> — result `value` contains the current camp handle and before/after names. | none |
| <!-- ccb-lua-function:CcbCampsApi.set_board_position --><code>CcbCampsApi.set_board_position(camp, manager, position)</code> | <code>camp</code>: <code>GameHandle</code> — Exact live camp handle.<br><code>manager</code>: <code>GameHandle</code> — Exact live avatar or NPC Character authorized for the camp.<br><code>position</code>: <code>TripointCoord</code> — Explicit absolute map-square board position inside this camp. | <code>CcbResult</code> — result `value` contains the current camp handle and before/after positions. | none |
| <!-- ccb-lua-function:CcbCampsApi.set_owner --><code>CcbCampsApi.set_owner(camp, manager, owner)</code> | <code>camp</code>: <code>GameHandle</code> — Exact live camp handle.<br><code>manager</code>: <code>GameHandle</code> — Exact live avatar or NPC Character authorized for the camp.<br><code>owner</code>: <code>GameId</code> — Faction owner. | <code>CcbResult</code> — result `value` contains the current camp handle and before/after owner. | none |

### CcbCharacterActivityStateSnapshot

<!-- ccb-lua-class:CcbCharacterActivityStateSnapshot -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:20298</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L20298)

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>active</code> | <code>boolean</code> | Whether the current native player_activity is non-null. |
| <code>id?</code> | <code>GameId</code> | GameId&lt;activity&gt; for the current activity, when present. |
| <code>level_index</code> | <code>integer</code> | Native Character activity level index. |

### CcbCharacterAdjustmentResult

<!-- ccb-lua-class:CcbCharacterAdjustmentResult -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:14592</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L14592) · **Inherits:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>value?</code> | <code>CcbCharacterAdjustmentValue</code> | Present on success. |

### CcbCharacterAdjustmentValue

<!-- ccb-lua-class:CcbCharacterAdjustmentValue -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:14588</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L14588)

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>before</code> | <code>CcbCharacterMutableState</code> | State before changes. |
| <code>after</code> | <code>CcbCharacterMutableState</code> | State after changes. |

### CcbCharacterAdjustments

<!-- ccb-lua-class:CcbCharacterAdjustments -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:14575</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L14575)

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
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:14865</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L14865)

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>allow_special?</code> | <code>boolean</code> | Allow special attack triggers. |
| <code>allow_unarmed?</code> | <code>boolean</code> | Allow unarmed attack fallback. |
| <code>forced_movecost?</code> | <code>integer</code> | Override native move cost for the attack. |

### CcbCharacterAttributeMutation

<!-- ccb-lua-class:CcbCharacterAttributeMutation -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:14905</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L14905)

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
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:20398</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L20398)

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
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:14895</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L14895)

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
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:14698</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L14698)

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
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:20344</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L20344)

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>weight_grams</code> | <code>integer</code> | none |
| <code>weight_capacity_grams</code> | <code>integer</code> | none |
| <code>free_weight_capacity_grams</code> | <code>integer</code> | none |
| <code>volume_ml</code> | <code>integer</code> | none |

### CcbCharacterCastSpellOptions

<!-- ccb-lua-class:CcbCharacterCastSpellOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:15031</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L15031)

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
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:20306</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L20306)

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
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:14890</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L14890)

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>radius?</code> | <code>integer</code> | Native search radius in map squares. |
| <code>attitude?</code> | <code>&#x27;any&#x27;&#124;&#x27;hostile&#x27;&#124;&#x27;friendly&#x27;&#124;&#x27;allies&#x27;&#124;&#x27;enemies&#x27;</code> | Relative attitude filter. |
| <code>allow_hallucinations?</code> | <code>boolean</code> | Include hallucination characters. |

### CcbCharacterDamageOptions

<!-- ccb-lua-class:CcbCharacterDamageOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:14600</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L14600)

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
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:14750</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L14750)

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>age?</code> | <code>integer</code> | Effective age in years, 0 through 10000. |
| <code>height_cm?</code> | <code>integer</code> | Base height in centimeters, 1 through 10000. |
| <code>male?</code> | <code>boolean</code> | Native Character gender flag. |

### CcbCharacterDieOptions

<!-- ccb-lua-class:CcbCharacterDieOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:15046</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L15046)

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>remove_corpse?</code> | <code>boolean</code> | Native NPC corpse policy; not applied to the Avatar. |
| <code>suppress_message?</code> | <code>boolean</code> | Native NPC quiet-death policy; not applied to the Avatar. |
| <code>final_effect?</code> | <code>GameId</code> | Registered GameId&lt;effect&gt; applied for one permanent turn after the native death attempt, even if death prevention saves the Character. The retained native Character is used; other APIs still reject dead handles. |

### CcbCharacterEnvironmentSnapshot

<!-- ccb-lua-class:CcbCharacterEnvironmentSnapshot -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:20412</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L20412)

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>outside</code> | <code>boolean</code> | Native is_creature_outside result, including its surface-z check. |
| <code>safe_space</code> | <code>boolean</code> | Native overmap safe-state combined with NPC danger-cache safety. |
| <code>climate_control_heat</code> | <code>integer</code> | Effective heating climate control strength. |
| <code>climate_control_chill</code> | <code>integer</code> | Effective cooling climate control strength. |

### CcbCharacterExplosionOptions

<!-- ccb-lua-class:CcbCharacterExplosionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:14877</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L14877)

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
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:14802</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L14802) · **Inherits:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>value?</code> | <code>CcbCharacterGender</code> | none |

### CcbCharacterKnockbackOptions

<!-- ccb-lua-class:CcbCharacterKnockbackOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:14870</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L14870)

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
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:20280</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L20280)

**Fields (9):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Active movement mode id. |
| <code>name</code> | <code>string</code> | Localized active movement mode name. |
| <code>speed</code> | <code>integer</code> | Current effective speed. |
| <code>speed_base</code> | <code>integer</code> | Base speed. |
| <code>speed_bonus</code> | <code>integer</code> | Speed bonus. |
| <code>mounted</code> | <code>boolean</code> | none |
| <code>driving</code> | <code>boolean</code> | Native absolute-position vehicle query converted to the Character's map square; true only when that vehicle is moving and the Character controls it. |
| <code>in_vehicle</code> | <code>boolean</code> | none |
| <code>controlling_vehicle</code> | <code>boolean</code> | Native bubble-position vehicle query; true when the Character controls the vehicle at its map square, whether or not it is moving. |

### CcbCharacterMutableState

<!-- ccb-lua-class:CcbCharacterMutableState -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:14560</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L14560)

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
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:425</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L425)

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
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:14849</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L14849)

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
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:20321</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L20321)

**Fields (21):**

| Field | Type | Description |
| --- | --- | --- |
| <code>stamina</code> | <code>integer</code> | none |
| <code>stamina_max</code> | <code>integer</code> | none |
| <code>hunger</code> | <code>integer</code> | none |
| <code>thirst</code> | <code>integer</code> | none |
| <code>sleepiness</code> | <code>integer</code> | none |
| <code>sleep_deprivation</code> | <code>integer</code> | none |
| <code>instant_thirst</code> | <code>integer</code> | none |
| <code>oxygen</code> | <code>integer</code> | none |
| <code>oxygen_max</code> | <code>integer</code> | none |
| <code>stimulant</code> | <code>integer</code> | none |
| <code>stored_kcal</code> | <code>integer</code> | none |
| <code>healthy_kcal</code> | <code>integer</code> | none |
| <code>kcal_percent</code> | <code>number</code> | none |
| <code>focus</code> | <code>integer</code> | none |
| <code>effective_focus</code> | <code>integer</code> | none |
| <code>morale</code> | <code>integer</code> | none |
| <code>radiation</code> | <code>integer</code> | none |
| <code>painkiller</code> | <code>integer</code> | none |
| <code>lifestyle</code> | <code>integer</code> | none |
| <code>daily_health</code> | <code>integer</code> | none |
| <code>health_tally</code> | <code>integer</code> | none |

### CcbCharacterNpcStateSnapshot

<!-- ccb-lua-class:CcbCharacterNpcStateSnapshot -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:20291</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L20291)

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
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:20268</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L20268)

**Fields (10):**

| Field | Type | Description |
| --- | --- | --- |
| <code>blind</code> | <code>boolean</code> | none |
| <code>deaf</code> | <code>boolean</code> | none |
| <code>invisible</code> | <code>boolean</code> | none |
| <code>quiet</code> | <code>boolean</code> | none |
| <code>stealthy</code> | <code>boolean</code> | none |
| <code>can_see</code> | <code>boolean</code> | Native Character visibility state: not blind and either awake or flagged SEESLEEP. |
| <code>has_watch</code> | <code>boolean</code> | none |
| <code>has_alarm_clock</code> | <code>boolean</code> | none |
| <code>fine_detail_vision_modifier</code> | <code>number</code> | none |
| <code>fine_detail_vision_legacy</code> | <code>integer</code> | Native fine-detail vision modifier rounded up for activity visibility checks. |

### CcbCharacterSetGenderResult

<!-- ccb-lua-class:CcbCharacterSetGenderResult -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:14809</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L14809) · **Inherits:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>value?</code> | <code>CcbCharacterSetGenderValue</code> | none |

### CcbCharacterSetGenderValue

<!-- ccb-lua-class:CcbCharacterSetGenderValue -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:14805</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L14805)

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>gender</code> | <code>CcbCharacterGender</code> | Gender after synchronous observers finish. |
| <code>changed</code> | <code>boolean</code> | Whether the requested write changed the previous value. |

### CcbCharacterSnapshot

<!-- ccb-lua-class:CcbCharacterSnapshot -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:20350</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L20350)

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
| <code>combat</code> | <code>CcbCharacterCombatSnapshot</code> | none |
| <code>name</code> | <code>string</code> | none |
| <code>x</code> | <code>integer</code> | none |
| <code>y</code> | <code>integer</code> | none |
| <code>z</code> | <code>integer</code> | none |
| <code>moves</code> | <code>integer</code> | none |
| <code>stamina</code> | <code>integer</code> | none |
| <code>stamina_max</code> | <code>integer</code> | none |
| <code>pain</code> | <code>integer</code> | none |
| <code>focus</code> | <code>integer</code> | none |
| <code>speed</code> | <code>integer</code> | none |
| <code>hunger</code> | <code>integer</code> | none |
| <code>thirst</code> | <code>integer</code> | none |
| <code>sleepiness</code> | <code>integer</code> | none |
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
| <code>stats</code> | <code>CcbCharacterAttributesSnapshot</code> | none |
| <code>senses</code> | <code>CcbCharacterSensesSnapshot</code> | none |
| <code>environment</code> | <code>CcbCharacterEnvironmentSnapshot</code> | none |
| <code>movement</code> | <code>CcbCharacterMovementSnapshot</code> | none |
| <code>npc_state</code> | <code>CcbCharacterNpcStateSnapshot</code> | none |
| <code>activity</code> | <code>CcbCharacterActivityStateSnapshot</code> | none |
| <code>travel</code> | <code>CcbCharacterTravelSnapshot</code> | none |

### CcbCharacterTeleportOptions

<!-- ccb-lua-class:CcbCharacterTeleportOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:15319</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L15319) · **Inherits:** [<code>CcbAvatarTeleportOptions</code>](#ccbavatarteleportoptions)

### CcbCharacterTeleportResult

<!-- ccb-lua-class:CcbCharacterTeleportResult -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:15329</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L15329) · **Inherits:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>value?</code> | <code>CcbCharacterTeleportValue</code> | Present when the exact Character resolved and the request was well-formed. |
| <code>error?</code> | <code>CcbPlatformResultError</code> | Present for unsupported, stale or invalid handles; malformed options or coordinates raise errors. |

### CcbCharacterTeleportValue

<!-- ccb-lua-class:CcbCharacterTeleportValue -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:15321</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L15321)

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>accepted</code> | <code>boolean</code> | Native teleport_to_point return value; a rejected attempt may still unboard the Character. |
| <code>changed</code> | <code>boolean</code> | True when native accepted the operation or position/boarded state changed. |
| <code>scope</code> | <code>&#x27;avatar&#x27;&#124;&#x27;npc&#x27;</code> | none |
| <code>handle</code> | <code>GameHandle</code> | Exact Character handle after the attempt. |
| <code>position</code> | <code>TripointCoord</code> | Current absolute map-square position. |
| <code>overmap_terrain</code> | <code>TripointCoord</code> | Current absolute overmap-terrain position. |

### CcbCharacterTrainingOffers

<!-- ccb-lua-class:CcbCharacterTrainingOffers -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:14546</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L14546)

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
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:14557</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L14557) · **Inherits:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>value?</code> | <code>CcbCharacterTrainingOffers</code> | Present on success. |

### CcbCharacterTravelSnapshot

<!-- ccb-lua-class:CcbCharacterTravelSnapshot -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:20303</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L20303)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>has_path</code> | <code>boolean</code> | Whether the native overmap travel path is non-empty. |

### CcbCharactersApi

<!-- ccb-lua-class:CcbCharactersApi -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:14597</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L14597)

**Methods and Functions (60):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:CcbCharactersApi.add_faction_trust --><code>CcbCharactersApi.add_faction_trust(character, amount)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character handle with a faction.<br><code>amount</code>: <code>integer</code> — Integer delta in -1000000..1000000. | <code>CcbResult</code> | Add an integer trust delta to the exact Character's faction. |
| <!-- ccb-lua-function:CcbCharactersApi.add_memorial --><code>CcbCharactersApi.add_memorial(character, male, female)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character.<br><code>male</code>: <code>string</code> — Translated text for a male avatar.<br><code>female</code>: <code>string</code> — Translated text for a female avatar. | <code>CcbResult</code> — result value is false for a non-avatar Character. | none |
| <!-- ccb-lua-function:CcbCharactersApi.add_msg_if_player --><code>CcbCharactersApi.add_msg_if_player(character, translated_format, argument)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character handle.<br><code>translated_format</code>: <code>string</code> — Already translated format string, at most 8192 UTF-8 bytes.<br><code>argument</code>: <code>string</code> — Single string formatting argument, at most 8192 UTF-8 bytes. | <code>CcbResult</code> — result value is true when the exact Character accepted the native call. | Send one string argument through the exact Character's native player-only message hook. The format string must already be translated and follows native add_msg_if_player(format, argument) semantics. NPC hooks are no-ops; messages are not broadcast through the global messages service. |
| <!-- ccb-lua-function:CcbCharactersApi.add_wet --><code>CcbCharactersApi.add_wet(character, amount)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character handle; monsters are rejected.<br><code>amount</code>: <code>integer</code> — Native int amount after dbl_or_var truncation; service range is -1000000..1000000. | <code>CcbResult</code> — result `value` is true when the native wetness routine ran. | Apply native wetness rules, including rain protection and periodic checks. |
| <!-- ccb-lua-function:CcbCharactersApi.adjust --><code>CcbCharactersApi.adjust(character, adjustments)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character handle.<br><code>adjustments</code>: <code>CcbCharacterAdjustments</code> | <code>CcbCharacterAdjustmentResult</code> — result | Apply bounded integer deltas to an exact live Character. |
| <!-- ccb-lua-function:CcbCharactersApi.armor --><code>CcbCharactersApi.armor(character, damage_type, body_part)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character handle.<br><code>damage_type</code>: <code>GameId</code> — GameId&lt;damage_type&gt;.<br><code>body_part</code>: <code>GameId</code> — GameId&lt;body_part&gt;. | <code>CcbResult</code> — result `value` is the native armor protection value. | none |
| <!-- ccb-lua-function:CcbCharactersApi.attack --><code>CcbCharactersApi.attack(attacker, target, technique, options)</code> | <code>attacker</code>: <code>GameHandle</code> — Character handle performing the attack.<br><code>target</code>: <code>GameHandle</code> — Any live Creature handle to attack.<br><code>technique</code>: <code>string</code> — Literal martial-art technique id; empty means no forced technique.<br><code>options?</code>: <code>CcbCharacterAttackOptions</code> | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbCharactersApi.avatar --><code>CcbCharactersApi.avatar()</code> | none | <code>GameHandle</code> — player Generation-checked player handle. | Return the actual game avatar, independently of dialogue participants. |
| <!-- ccb-lua-function:CcbCharactersApi.body_parts --><code>CcbCharactersApi.body_parts(character)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character handle. | <code>CcbBodyPartsResult</code> | Return a detached complete list without sorting or truncation; the unqualified part is not included. |
| <!-- ccb-lua-function:CcbCharactersApi.by_id --><code>CcbCharactersApi.by_id(id)</code> | <code>id</code>: <code>integer</code> — Stable native character_id integer. | <code>CcbResult</code> — result `value` is the matching live Character GameHandle. | none |
| <!-- ccb-lua-function:CcbCharactersApi.can_see_location --><code>CcbCharactersApi.can_see_location(observer, position)</code> | <code>observer</code>: <code>GameHandle</code> — Exact live Character observer handle.<br><code>position</code>: <code>TripointCoord</code> — Absolute map-square position to check visibility for. | <code>CcbResult</code> — result `value` is boolean. | none |
| <!-- ccb-lua-function:CcbCharactersApi.cast_spell --><code>CcbCharactersApi.cast_spell(character, spell, options)</code> | <code>character</code>: <code>GameHandle</code> — Character caster.<br><code>spell</code>: <code>GameId</code> — GameId&lt;spell&gt; to construct as a native fake spell.<br><code>options?</code>: <code>CcbCharacterCastSpellOptions</code> | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbCharactersApi.choose_body_part --><code>CcbCharactersApi.choose_body_part(character, options)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character handle.<br><code>options?</code>: <code>CcbCharacterBodyPartChoiceOptions</code> | <code>CcbResult</code> — result `value` contains the chosen body-part GameId or cancellation state. | none |
| <!-- ccb-lua-function:CcbCharactersApi.choose_technique --><code>CcbCharactersApi.choose_technique(attacker, target, options)</code> | <code>attacker</code>: <code>GameHandle</code> — Exact live Character.<br><code>target</code>: <code>GameHandle</code> — Exact live Creature.<br><code>options?</code>: <code>CcbTechniqueChoiceOptions</code> | <code>CcbTechniqueChoiceResult</code> | Select through native combat rules in an active write callback; does not execute the attack. |
| <!-- ccb-lua-function:CcbCharactersApi.consumption_count --><code>CcbCharactersApi.consumption_count(character, item, window)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character.<br><code>item?</code>: <code>GameId</code> — GameId&lt;item&gt;. Omit to count all items.<br><code>window?</code>: <code>TimeDuration</code> — Defaults to 48 hours. | <code>CcbResult</code> — result value is the number of matching events. | Count recorded consumption events in the native history window. Item matching includes eats_like aliases. |
| <!-- ccb-lua-function:CcbCharactersApi.count_nearby --><code>CcbCharactersApi.count_nearby(origin, observer, options)</code> | <code>origin</code>: <code>TripointCoord</code> — Absolute map-square center.<br><code>observer?</code>: <code>GameHandle</code> — Optional observer Character handle for attitude filtering.<br><code>options?</code>: <code>CcbCharacterCountNearbyOptions</code> | <code>CcbResult</code> — result `value` is the integer count of matching nearby characters. | none |
| <!-- ccb-lua-function:CcbCharactersApi.coverage --><code>CcbCharactersApi.coverage(character, body_part)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character handle.<br><code>body_part</code>: <code>GameId</code> — GameId&lt;body_part&gt;. | <code>CcbResult</code> — result `value` is the native armor coverage percentage. | none |
| <!-- ccb-lua-function:CcbCharactersApi.damage --><code>CcbCharactersApi.damage(character, damage_type, amount, options)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character; native damage source is the Character itself.<br><code>damage_type</code>: <code>GameId</code> — GameId&lt;damage_type&gt;<br><code>amount</code>: <code>number</code> — Finite -1000000..1000000.<br><code>options?</code>: <code>CcbCharacterDamageOptions</code> | <code>CcbDamageResult</code> | none |
| <!-- ccb-lua-function:CcbCharactersApi.die --><code>CcbCharactersApi.die(character, options)</code> | <code>character</code>: <code>GameHandle</code> — Character to kill through native death rules.<br><code>options?</code>: <code>CcbCharacterDieOptions</code> | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbCharactersApi.drop_weapon --><code>CcbCharactersApi.drop_weapon(character)</code> | <code>character</code>: <code>GameHandle</code> — Exact avatar Character handle. | <code>CcbResult</code> — result `value.dropped` is true when a physical wielded item was present. | Immediately drop this exact avatar's wielded item with the native deliberate-drop behavior. |
| <!-- ccb-lua-function:CcbCharactersApi.emit --><code>CcbCharactersApi.emit(character, emission, chance)</code> | <code>character</code>: <code>GameHandle</code> — Character whose tile receives the emission.<br><code>emission</code>: <code>string</code> — Valid native emission id.<br><code>chance?</code>: <code>number</code> — Finite multiplier from 0 through 1000; defaults to 1. | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbCharactersApi.enchantment_value --><code>CcbCharactersApi.enchantment_value(character, key, base)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character.<br><code>key</code>: <code>string</code> — Nonempty native custom value key, at most 256 bytes.<br><code>base?</code>: <code>number</code> — Value before the native modifier is applied. Defaults to zero. | <code>CcbResult</code> — result `value` is the modified number. | Read the current native enchantment cache's custom value for this character. |
| <!-- ccb-lua-function:CcbCharactersApi.explosion --><code>CcbCharactersApi.explosion(character, options)</code> | <code>character</code>: <code>GameHandle</code> — Character supplying the explosion source and default position.<br><code>options?</code>: <code>CcbCharacterExplosionOptions</code> | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbCharactersApi.get_gender --><code>CcbCharactersApi.get_gender(character)</code> | <code>character</code>: <code>GameHandle</code> | <code>CcbCharacterGenderResult</code> | Read the exact live Character's gender. |
| <!-- ccb-lua-function:CcbCharactersApi.has_flag --><code>CcbCharactersApi.has_flag(character, flag)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character handle.<br><code>flag</code>: <code>GameId</code> — GameId&lt;json_flag&gt;. MUTATION_THRESHOLD checks the native threshold state. | <code>CcbResult</code> — result `value` is the native flag membership. | none |
| <!-- ccb-lua-function:CcbCharactersApi.has_part_temp --><code>CcbCharactersApi.has_part_temp(character, body_part, minimum)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character handle.<br><code>body_part</code>: <code>GameId</code> — GameId&lt;body_part&gt;.<br><code>minimum</code>: <code>number</code> — Minimum temperature threshold. | <code>CcbResult</code> — result `value` is boolean. | none |
| <!-- ccb-lua-function:CcbCharactersApi.has_profession --><code>CcbCharactersApi.has_profession(character, profession_id)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character handle.<br><code>profession_id</code>: <code>string</code> — Native profession id. | <code>CcbResult</code> — result `value` is boolean. | Tests the Character's profession or a matching hobby. |
| <!-- ccb-lua-function:CcbCharactersApi.heal --><code>CcbCharactersApi.heal(character, body_part, amount)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character.<br><code>body_part</code>: <code>GameId</code> — GameId&lt;body_part&gt; present on the Character.<br><code>amount</code>: <code>integer</code> — 1..10000. | <code>CcbHealingResult</code> | none |
| <!-- ccb-lua-function:CcbCharactersApi.heal_all --><code>CcbCharactersApi.heal_all(character, amount)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character.<br><code>amount</code>: <code>integer</code> — Native healing amount applied to all body parts. | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbCharactersApi.hp --><code>CcbCharactersApi.hp(character, body_part)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character.<br><code>body_part</code>: <code>GameId</code> — Registered GameId&lt;body_part&gt;; current anatomy membership is not required. | <code>CcbResult</code> — result value is the native current HP, including the native null-body-part result when this Character lacks the registered part. | none |
| <!-- ccb-lua-function:CcbCharactersApi.hp_group --><code>CcbCharactersApi.hp_group(character, group)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character.<br><code>group</code>: <code>&#x27;ALL&#x27;&#124;&#x27;ALL_MAJOR&#x27;&#124;&#x27;ALL_MINOR&#x27;</code> | <code>CcbResult</code> — result `value` is the integer HP sum. | Read the native raw HP sum for all, major or minor body parts. |
| <!-- ccb-lua-function:CcbCharactersApi.hp_max --><code>CcbCharactersApi.hp_max(character, body_part)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character.<br><code>body_part</code>: <code>GameId</code> — Registered GameId&lt;body_part&gt;; current anatomy membership is not required. | <code>CcbResult</code> — result value is the native maximum HP for the requested part. | none |
| <!-- ccb-lua-function:CcbCharactersApi.hurt_all --><code>CcbCharactersApi.hurt_all(character, amount)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character.<br><code>amount</code>: <code>integer</code> — Native damage amount applied to all body parts without an attacker. | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbCharactersApi.intimidation --><code>CcbCharactersApi.intimidation(character)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character; no implicit dialogue participant. | <code>CcbResult</code> — result `value` is the current integer score; unavailable/stale handles return an error. | Read native intimidation, including weapons, stimulants, drunkenness and enchantment modifiers. |
| <!-- ccb-lua-function:CcbCharactersApi.is_alive --><code>CcbCharactersApi.is_alive(character)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character handle. | <code>CcbResult</code> — result `value` is boolean. | none |
| <!-- ccb-lua-function:CcbCharactersApi.is_in_vehicle --><code>CcbCharactersApi.is_in_vehicle(character)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character handle. | <code>CcbResult</code> — result `value` is true when a vehicle occupies character.pos_bub(). | Query vehicle occupancy at the Character's current map square, matching the native vehicle-at-position lookup. This may differ from snapshot movement.in_vehicle, which is a cached passenger flag. |
| <!-- ccb-lua-function:CcbCharactersApi.is_safe --><code>CcbCharactersApi.is_safe(character)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character handle. | <code>CcbResult</code> — result `value` is the NPC danger-cache safety result; non-NPC Characters return true. | none |
| <!-- ccb-lua-function:CcbCharactersApi.is_underwater --><code>CcbCharactersApi.is_underwater(character)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character handle. | <code>CcbResult</code> — result `value` is boolean. | none |
| <!-- ccb-lua-function:CcbCharactersApi.kill_experience --><code>CcbCharactersApi.kill_experience(character)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character. | <code>CcbResult</code> — result value is the Character's native signed kill-experience counter. | none |
| <!-- ccb-lua-function:CcbCharactersApi.knockback --><code>CcbCharactersApi.knockback(creature, options)</code> | <code>creature</code>: <code>GameHandle</code> — Exact live Creature handle (Character or monster) to knock back.<br><code>options?</code>: <code>CcbCharacterKnockbackOptions</code> | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbCharactersApi.limb_score --><code>CcbCharactersApi.limb_score(character, score, body_part_type)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character handle.<br><code>score</code>: <code>GameId</code> — GameId&lt;limb_score&gt;.<br><code>body_part_type?</code>: <code>string</code> — Optional body-part type filter. | <code>CcbResult</code> — result `value` is the effective limb score number. | none |
| <!-- ccb-lua-function:CcbCharactersApi.modify_attributes --><code>CcbCharactersApi.modify_attributes(character, deltas)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character handle.<br><code>deltas</code>: <code>CcbCharacterAttributeMutation</code> | <code>CcbResult</code> — result `value` contains before and after attribute snapshots. | none |
| <!-- ccb-lua-function:CcbCharactersApi.modify_kill_xp --><code>CcbCharactersApi.modify_kill_xp(character, delta)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character handle.<br><code>delta</code>: <code>integer</code> — Signed kill XP delta. | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbCharactersApi.nearby --><code>CcbCharactersApi.nearby(observer, options)</code> | <code>observer</code>: <code>GameHandle</code> — Exact live Character observer handle.<br><code>options?</code>: <code>CcbCharacterNearbyOptions</code> | <code>CcbCharacterNearbyPage&#124;CcbResult</code> — page Returns a bare CcbCharacterNearbyPage on valid handle, or a CcbResult error envelope (`ok = false`) on invalid handle. | none |
| <!-- ccb-lua-function:CcbCharactersApi.open_topic --><code>CcbCharactersApi.open_topic(character, topic)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character.<br><code>topic</code>: <code>string</code> — Nonempty native dialogue-topic id, with no extra byte limit. | <code>CcbResult</code> — result value is true when the topic conversation opened, false for a non-Avatar Character. | Open a native topic-only conversation for the exact Avatar. NPC Characters keep the native no-op behavior. No dialogue participant or Avatar fallback is inferred for a stale or invalid handle. |
| <!-- ccb-lua-function:CcbCharactersApi.pick_body_part --><code>CcbCharactersApi.pick_body_part(character, options)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character handle.<br><code>options?</code>: <code>CcbCharacterBodyPartPickOptions</code> | <code>CcbResult</code> — result `value` contains accepted, cancelled, body_part, candidates, interactive and optional wounded. | Select a uniform random main body part without opening a UI; an empty candidate set returns `no_match`. |
| <!-- ccb-lua-function:CcbCharactersApi.prevent_death --><code>CcbCharactersApi.prevent_death(character)</code> | <code>character</code>: <code>GameHandle</code> — Character whose vital parts should be restored through the virtual hook. | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbCharactersApi.random_body_part --><code>CcbCharactersApi.random_body_part(character, main_parts_only)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character handle.<br><code>main_parts_only?</code>: <code>boolean</code> — Map the weighted selection to its main part; defaults to false. | <code>CcbBodyPartIdResult</code> | Select using the character anatomy weights. Unlike pick_body_part, this is not uniform over parts. |
| <!-- ccb-lua-function:CcbCharactersApi.ranged_attack --><code>CcbCharactersApi.ranged_attack(attacker, target)</code> | <code>attacker</code>: <code>GameHandle</code> — Character handle with the wielded firearm.<br><code>target</code>: <code>GameHandle</code> — Any live Creature handle at which to fire. | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbCharactersApi.recalculate_enchantments --><code>CcbCharactersApi.recalculate_enchantments(character)</code> | <code>character</code>: <code>GameHandle</code> — Character whose native enchantment cache should be rebuilt. | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbCharactersApi.set_attributes --><code>CcbCharactersApi.set_attributes(character, values)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character handle.<br><code>values</code>: <code>CcbCharacterAttributeMutation</code> | <code>CcbResult</code> — result `value` contains before and after attribute snapshots. | none |
| <!-- ccb-lua-function:CcbCharactersApi.set_demographics --><code>CcbCharactersApi.set_demographics(character, updates)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character handle.<br><code>updates</code>: <code>CcbCharacterDemographicsUpdate</code> — At least one field is required. | <code>CcbResult</code> — result `value.before` and `value.after` contain demographic snapshots. | Update age, base height or the saved gender flag of an exact Character. |
| <!-- ccb-lua-function:CcbCharactersApi.set_faction_relationship --><code>CcbCharactersApi.set_faction_relationship(source, target, relationship, enabled)</code> | <code>source</code>: <code>GameHandle</code> — Exact live source Character handle.<br><code>target</code>: <code>GameHandle</code> — Exact live target Character handle.<br><code>relationship</code>: <code>string</code> — Native faction relationship rule id.<br><code>enabled</code>: <code>boolean</code> | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbCharactersApi.set_gender --><code>CcbCharactersApi.set_gender(character, gender)</code> | <code>character</code>: <code>GameHandle</code><br><code>gender</code>: <code>CcbCharacterGender</code> — Only 'male' and 'female' are accepted. | <code>CcbCharacterSetGenderResult</code> | Set the exact live Character's gender and notify on changes only. Returns a handle error if an observer removes or invalidates the Character. |
| <!-- ccb-lua-function:CcbCharactersApi.set_hp --><code>CcbCharactersApi.set_hp(character, body_part, hp, native_fallback)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character.<br><code>body_part</code>: <code>GameId</code> — Registered GameId&lt;body_part&gt;; must be present unless native_fallback is true.<br><code>hp</code>: <code>integer</code> — Native signed-int HP value.<br><code>native_fallback?</code>: <code>boolean</code> — Use the native best-match anatomy lookup, including equivalent or secondary parts. | <code>CcbResult</code> — result value contains body_part, before, after, maximum and changed. | Assign raw HP directly without healing, affliction removal or a maximum-HP clamp. |
| <!-- ccb-lua-function:CcbCharactersApi.set_hp_group --><code>CcbCharactersApi.set_hp_group(character, group, hp)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character.<br><code>group</code>: <code>&#x27;ALL&#x27;&#124;&#x27;ALL_MAJOR&#x27;&#124;&#x27;ALL_MINOR&#x27;</code><br><code>hp</code>: <code>integer</code> — Native signed-int raw HP value. | <code>CcbResult</code> — result `value` includes group, value_per_part, parts, before and after. | Set each selected body's raw HP to the same value; this does not clamp to maximum HP or add a healing delta. |
| <!-- ccb-lua-function:CcbCharactersApi.set_kill_xp --><code>CcbCharactersApi.set_kill_xp(character, value)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character handle.<br><code>value</code>: <code>integer</code> — Target kill XP value. | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbCharactersApi.set_movement_mode --><code>CcbCharactersApi.set_movement_mode(character, mode)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character handle.<br><code>mode</code>: <code>GameId</code> — GameId&lt;movement_mode&gt;. | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbCharactersApi.snapshot --><code>CcbCharactersApi.snapshot(character, body_part_limit)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character handle; subtype and lifecycle are checked before access.<br><code>body_part_limit?</code>: <code>integer</code> | <code>CcbResult</code> — result `value` is a detached CcbCharacterSnapshot. | none |
| <!-- ccb-lua-function:CcbCharactersApi.training_offers --><code>CcbCharactersApi.training_offers(trainer, student)</code> | <code>trainer</code>: <code>GameHandle</code> — Exact live trainer Character handle.<br><code>student</code>: <code>GameHandle</code> — Exact live student Character handle. | <code>CcbCharacterTrainingOffersResult</code> | Query native offers between two exact Character handles; counts are complete even if lists are truncated. |

### CcbColorGradingMask

<!-- ccb-lua-class:CcbColorGradingMask -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:17346</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L17346)

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>color?</code> | <code>string&#124;integer[]</code> | Opaque hex/named RGB color or dense three-channel RGB array (0..255); random selectors and console color names are rejected. Reads return hex. |
| <code>intensity?</code> | <code>number</code> | Finite 0..1 blend with the vehicle-paint recoloring result; defaults to 1. |
| <code>opacity?</code> | <code>number</code> | Finite 0..1 multiplier of the source sprite alpha; defaults to 1. |

### CcbConstantsApi

<!-- ccb-lua-class:CcbConstantsApi -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:16216</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L16216)

**Methods and Functions (1):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:CcbConstantsApi.snapshot --><code>CcbConstantsApi.snapshot()</code> | none | <code>table</code> — Detached engine constants snapshot (map sizes, z-levels, coordinate scales, timing). | none |

### CcbCoordsApi

<!-- ccb-lua-class:CcbCoordsApi -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:71</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L71)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>max_range_points</code> | <code>integer</code> | Maximum number of points returned by line, rectangle, or box ranges. |

**Methods and Functions (45):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:CcbCoordsApi.box --><code>CcbCoordsApi.box(from, to, max_points)</code> | <code>from</code>: <code>TripointCoord</code> — Inclusive box corner.<br><code>to</code>: <code>TripointCoord</code> — Inclusive opposite corner in the same frame.<br><code>max_points</code>: <code>integer</code> — Positive cap bounded by max_range_points. | <code>TripointCoord[]</code> | none |
| <!-- ccb-lua-function:CcbCoordsApi.kinds --><code>CcbCoordsApi.kinds()</code> | none | <code>string[]</code> — Supported named coordinate frame tags. | none |
| <!-- ccb-lua-function:CcbCoordsApi.line --><code>CcbCoordsApi.line(from, to, max_points)</code> | <code>from</code>: <code>PointCoord&#124;TripointCoord</code> — Inclusive line start.<br><code>to</code>: <code>PointCoord&#124;TripointCoord</code> — Inclusive line end in the same frame.<br><code>max_points</code>: <code>integer</code> — Positive cap bounded by max_range_points. | <code>(PointCoord&#124;TripointCoord)[]</code> | none |
| <!-- ccb-lua-function:CcbCoordsApi.point --><code>CcbCoordsApi.point(origin, scale, x, y)</code> | <code>origin</code>: <code>string</code> — Coordinate origin tag (e.g. 'abs', 'rel', 'bub', 'om', 'omt', 'sm').<br><code>scale</code>: <code>string</code> — Coordinate scale tag (e.g. 'ms', 'sm', 'omt', 'om', 'seg').<br><code>x</code>: <code>integer</code><br><code>y</code>: <code>integer</code> | <code>PointCoord</code> | none |
| <!-- ccb-lua-function:CcbCoordsApi.point_abs_ms --><code>CcbCoordsApi.point_abs_ms(x, y)</code> | <code>x</code>: <code>integer</code><br><code>y</code>: <code>integer</code> | <code>PointCoord</code> | none |
| <!-- ccb-lua-function:CcbCoordsApi.point_abs_om --><code>CcbCoordsApi.point_abs_om(x, y)</code> | <code>x</code>: <code>integer</code><br><code>y</code>: <code>integer</code> | <code>PointCoord</code> | none |
| <!-- ccb-lua-function:CcbCoordsApi.point_abs_omt --><code>CcbCoordsApi.point_abs_omt(x, y)</code> | <code>x</code>: <code>integer</code><br><code>y</code>: <code>integer</code> | <code>PointCoord</code> | none |
| <!-- ccb-lua-function:CcbCoordsApi.point_abs_seg --><code>CcbCoordsApi.point_abs_seg(x, y)</code> | <code>x</code>: <code>integer</code><br><code>y</code>: <code>integer</code> | <code>PointCoord</code> | none |
| <!-- ccb-lua-function:CcbCoordsApi.point_abs_sm --><code>CcbCoordsApi.point_abs_sm(x, y)</code> | <code>x</code>: <code>integer</code><br><code>y</code>: <code>integer</code> | <code>PointCoord</code> | none |
| <!-- ccb-lua-function:CcbCoordsApi.point_bub_ms --><code>CcbCoordsApi.point_bub_ms(x, y)</code> | <code>x</code>: <code>integer</code><br><code>y</code>: <code>integer</code> | <code>PointCoord</code> | none |
| <!-- ccb-lua-function:CcbCoordsApi.point_bub_sm --><code>CcbCoordsApi.point_bub_sm(x, y)</code> | <code>x</code>: <code>integer</code><br><code>y</code>: <code>integer</code> | <code>PointCoord</code> | none |
| <!-- ccb-lua-function:CcbCoordsApi.point_om_ms --><code>CcbCoordsApi.point_om_ms(x, y)</code> | <code>x</code>: <code>integer</code><br><code>y</code>: <code>integer</code> | <code>PointCoord</code> | none |
| <!-- ccb-lua-function:CcbCoordsApi.point_om_omt --><code>CcbCoordsApi.point_om_omt(x, y)</code> | <code>x</code>: <code>integer</code><br><code>y</code>: <code>integer</code> | <code>PointCoord</code> | none |
| <!-- ccb-lua-function:CcbCoordsApi.point_om_sm --><code>CcbCoordsApi.point_om_sm(x, y)</code> | <code>x</code>: <code>integer</code><br><code>y</code>: <code>integer</code> | <code>PointCoord</code> | none |
| <!-- ccb-lua-function:CcbCoordsApi.point_omt_ms --><code>CcbCoordsApi.point_omt_ms(x, y)</code> | <code>x</code>: <code>integer</code><br><code>y</code>: <code>integer</code> | <code>PointCoord</code> | none |
| <!-- ccb-lua-function:CcbCoordsApi.point_omt_sm --><code>CcbCoordsApi.point_omt_sm(x, y)</code> | <code>x</code>: <code>integer</code><br><code>y</code>: <code>integer</code> | <code>PointCoord</code> | none |
| <!-- ccb-lua-function:CcbCoordsApi.point_rel_ms --><code>CcbCoordsApi.point_rel_ms(x, y)</code> | <code>x</code>: <code>integer</code><br><code>y</code>: <code>integer</code> | <code>PointCoord</code> | none |
| <!-- ccb-lua-function:CcbCoordsApi.point_rel_om --><code>CcbCoordsApi.point_rel_om(x, y)</code> | <code>x</code>: <code>integer</code><br><code>y</code>: <code>integer</code> | <code>PointCoord</code> | none |
| <!-- ccb-lua-function:CcbCoordsApi.point_rel_omt --><code>CcbCoordsApi.point_rel_omt(x, y)</code> | <code>x</code>: <code>integer</code><br><code>y</code>: <code>integer</code> | <code>PointCoord</code> | none |
| <!-- ccb-lua-function:CcbCoordsApi.point_rel_seg --><code>CcbCoordsApi.point_rel_seg(x, y)</code> | <code>x</code>: <code>integer</code><br><code>y</code>: <code>integer</code> | <code>PointCoord</code> | none |
| <!-- ccb-lua-function:CcbCoordsApi.point_rel_sm --><code>CcbCoordsApi.point_rel_sm(x, y)</code> | <code>x</code>: <code>integer</code><br><code>y</code>: <code>integer</code> | <code>PointCoord</code> | none |
| <!-- ccb-lua-function:CcbCoordsApi.point_sm_ms --><code>CcbCoordsApi.point_sm_ms(x, y)</code> | <code>x</code>: <code>integer</code><br><code>y</code>: <code>integer</code> | <code>PointCoord</code> | none |
| <!-- ccb-lua-function:CcbCoordsApi.project_combine --><code>CcbCoordsApi.project_combine(coarse, remainder)</code> | <code>coarse</code>: <code>PointCoord&#124;TripointCoord</code> — Coarse coordinate.<br><code>remainder</code>: <code>PointCoord&#124;TripointCoord</code> — Fine remainder coordinate matching the coarse scale. | <code>PointCoord&#124;TripointCoord</code> — Combined fine coordinate. | none |
| <!-- ccb-lua-function:CcbCoordsApi.project_remain --><code>CcbCoordsApi.project_remain(value, scale)</code> | <code>value</code>: <code>PointCoord&#124;TripointCoord</code><br><code>scale</code>: <code>string</code> — Target coarse coordinate scale. | <code>PointCoord&#124;TripointCoord</code> — Remainder coordinate within the target scale. | none |
| <!-- ccb-lua-function:CcbCoordsApi.project_to --><code>CcbCoordsApi.project_to(value, scale)</code> | <code>value</code>: <code>PointCoord&#124;TripointCoord</code><br><code>scale</code>: <code>string</code> — Target coordinate scale. | <code>PointCoord&#124;TripointCoord</code> | none |
| <!-- ccb-lua-function:CcbCoordsApi.rectangle --><code>CcbCoordsApi.rectangle(from, to, max_points)</code> | <code>from</code>: <code>PointCoord</code> — Inclusive rectangle corner.<br><code>to</code>: <code>PointCoord</code> — Inclusive opposite corner in the same frame.<br><code>max_points</code>: <code>integer</code> — Positive cap bounded by max_range_points. | <code>PointCoord[]</code> | none |
| <!-- ccb-lua-function:CcbCoordsApi.tripoint --><code>CcbCoordsApi.tripoint(origin, scale, x, y, z)</code> | <code>origin</code>: <code>string</code> — Coordinate origin tag.<br><code>scale</code>: <code>string</code> — Coordinate scale tag.<br><code>x</code>: <code>integer</code><br><code>y</code>: <code>integer</code><br><code>z</code>: <code>integer</code> | <code>TripointCoord</code> | none |
| <!-- ccb-lua-function:CcbCoordsApi.tripoint_abs_ms --><code>CcbCoordsApi.tripoint_abs_ms(x, y, z)</code> | <code>x</code>: <code>integer</code><br><code>y</code>: <code>integer</code><br><code>z</code>: <code>integer</code> | <code>TripointCoord</code> — Absolute map-square coordinate. | none |
| <!-- ccb-lua-function:CcbCoordsApi.tripoint_abs_om --><code>CcbCoordsApi.tripoint_abs_om(x, y, z)</code> | <code>x</code>: <code>integer</code><br><code>y</code>: <code>integer</code><br><code>z</code>: <code>integer</code> | <code>TripointCoord</code> | none |
| <!-- ccb-lua-function:CcbCoordsApi.tripoint_abs_omt --><code>CcbCoordsApi.tripoint_abs_omt(x, y, z)</code> | <code>x</code>: <code>integer</code><br><code>y</code>: <code>integer</code><br><code>z</code>: <code>integer</code> | <code>TripointCoord</code> — Absolute overmap-terrain coordinate. | none |
| <!-- ccb-lua-function:CcbCoordsApi.tripoint_abs_seg --><code>CcbCoordsApi.tripoint_abs_seg(x, y, z)</code> | <code>x</code>: <code>integer</code><br><code>y</code>: <code>integer</code><br><code>z</code>: <code>integer</code> | <code>TripointCoord</code> | none |
| <!-- ccb-lua-function:CcbCoordsApi.tripoint_abs_sm --><code>CcbCoordsApi.tripoint_abs_sm(x, y, z)</code> | <code>x</code>: <code>integer</code><br><code>y</code>: <code>integer</code><br><code>z</code>: <code>integer</code> | <code>TripointCoord</code> | none |
| <!-- ccb-lua-function:CcbCoordsApi.tripoint_bub_ms --><code>CcbCoordsApi.tripoint_bub_ms(x, y, z)</code> | <code>x</code>: <code>integer</code><br><code>y</code>: <code>integer</code><br><code>z</code>: <code>integer</code> | <code>TripointCoord</code> | none |
| <!-- ccb-lua-function:CcbCoordsApi.tripoint_bub_sm --><code>CcbCoordsApi.tripoint_bub_sm(x, y, z)</code> | <code>x</code>: <code>integer</code><br><code>y</code>: <code>integer</code><br><code>z</code>: <code>integer</code> | <code>TripointCoord</code> | none |
| <!-- ccb-lua-function:CcbCoordsApi.tripoint_om_ms --><code>CcbCoordsApi.tripoint_om_ms(x, y, z)</code> | <code>x</code>: <code>integer</code><br><code>y</code>: <code>integer</code><br><code>z</code>: <code>integer</code> | <code>TripointCoord</code> | none |
| <!-- ccb-lua-function:CcbCoordsApi.tripoint_om_omt --><code>CcbCoordsApi.tripoint_om_omt(x, y, z)</code> | <code>x</code>: <code>integer</code><br><code>y</code>: <code>integer</code><br><code>z</code>: <code>integer</code> | <code>TripointCoord</code> | none |
| <!-- ccb-lua-function:CcbCoordsApi.tripoint_om_sm --><code>CcbCoordsApi.tripoint_om_sm(x, y, z)</code> | <code>x</code>: <code>integer</code><br><code>y</code>: <code>integer</code><br><code>z</code>: <code>integer</code> | <code>TripointCoord</code> | none |
| <!-- ccb-lua-function:CcbCoordsApi.tripoint_omt_ms --><code>CcbCoordsApi.tripoint_omt_ms(x, y, z)</code> | <code>x</code>: <code>integer</code><br><code>y</code>: <code>integer</code><br><code>z</code>: <code>integer</code> | <code>TripointCoord</code> | none |
| <!-- ccb-lua-function:CcbCoordsApi.tripoint_omt_sm --><code>CcbCoordsApi.tripoint_omt_sm(x, y, z)</code> | <code>x</code>: <code>integer</code><br><code>y</code>: <code>integer</code><br><code>z</code>: <code>integer</code> | <code>TripointCoord</code> | none |
| <!-- ccb-lua-function:CcbCoordsApi.tripoint_rel_ms --><code>CcbCoordsApi.tripoint_rel_ms(x, y, z)</code> | <code>x</code>: <code>integer</code><br><code>y</code>: <code>integer</code><br><code>z</code>: <code>integer</code> | <code>TripointCoord</code> — Relative map-square offset. | none |
| <!-- ccb-lua-function:CcbCoordsApi.tripoint_rel_om --><code>CcbCoordsApi.tripoint_rel_om(x, y, z)</code> | <code>x</code>: <code>integer</code><br><code>y</code>: <code>integer</code><br><code>z</code>: <code>integer</code> | <code>TripointCoord</code> | none |
| <!-- ccb-lua-function:CcbCoordsApi.tripoint_rel_omt --><code>CcbCoordsApi.tripoint_rel_omt(x, y, z)</code> | <code>x</code>: <code>integer</code><br><code>y</code>: <code>integer</code><br><code>z</code>: <code>integer</code> | <code>TripointCoord</code> — Relative overmap-terrain offset. | none |
| <!-- ccb-lua-function:CcbCoordsApi.tripoint_rel_seg --><code>CcbCoordsApi.tripoint_rel_seg(x, y, z)</code> | <code>x</code>: <code>integer</code><br><code>y</code>: <code>integer</code><br><code>z</code>: <code>integer</code> | <code>TripointCoord</code> | none |
| <!-- ccb-lua-function:CcbCoordsApi.tripoint_rel_sm --><code>CcbCoordsApi.tripoint_rel_sm(x, y, z)</code> | <code>x</code>: <code>integer</code><br><code>y</code>: <code>integer</code><br><code>z</code>: <code>integer</code> | <code>TripointCoord</code> | none |
| <!-- ccb-lua-function:CcbCoordsApi.tripoint_sm_ms --><code>CcbCoordsApi.tripoint_sm_ms(x, y, z)</code> | <code>x</code>: <code>integer</code><br><code>y</code>: <code>integer</code><br><code>z</code>: <code>integer</code> | <code>TripointCoord</code> | none |

### CcbCraftingApi

<!-- ccb-lua-class:CcbCraftingApi -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:19740</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L19740)

**Methods and Functions (1):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:CcbCraftingApi.start --><code>CcbCraftingApi.start(character, recipe, batch, continue_while_possible)</code> | <code>character</code>: <code>GameHandle</code> — Exact avatar; NPC crafting uses activities.assign_npc_job.<br><code>recipe</code>: <code>GameId</code> — GameId&lt;recipe&gt; currently available to the avatar.<br><code>batch?</code>: <code>integer</code> — 1..1000; defaults to 1.<br><code>continue_while_possible?</code>: <code>boolean</code> — Defaults to false. | <code>CcbCraftingStartResult</code> — result Native component selection may open prompts or be cancelled; the value reports the resulting activity. | none |

### CcbCraftingStartResult

<!-- ccb-lua-class:CcbCraftingStartResult -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:19737</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L19737) · **Inherits:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>value?</code> | <code>CcbCraftingStartValue</code> | none |

### CcbCraftingStartValue

<!-- ccb-lua-class:CcbCraftingStartValue -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:19730</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L19730)

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>recipe</code> | <code>GameId</code> | GameId&lt;recipe&gt; |
| <code>batch</code> | <code>integer</code> | none |
| <code>continue_while_possible</code> | <code>boolean</code> | none |
| <code>craft_activity_active</code> | <code>boolean</code> | none |
| <code>activity?</code> | <code>GameId</code> | GameId&lt;activity&gt; |

### CcbCreatureDamageOptions

<!-- ccb-lua-class:CcbCreatureDamageOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:14610</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L14610) · **Inherits:** [<code>CcbCharacterDamageOptions</code>](#ccbcharacterdamageoptions)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>source?</code> | <code>GameHandle</code> | Exact Creature source; omitted means no source. |

### CcbCreatureNearbyOptions

<!-- ccb-lua-class:CcbCreatureNearbyOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:489</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L489)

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
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:20470</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L20470)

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
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:20431</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L20431)

**Fields (37):**

| Field | Type | Description |
| --- | --- | --- |
| <code>color_grading_mask?</code> | <code>CcbColorGradingMask</code> | Detached effective type or instance mask. |
| <code>kind</code> | <code>&#x27;avatar&#x27;&#124;&#x27;npc&#x27;&#124;&#x27;monster&#x27;&#124;&#x27;creature&#x27;</code> | none |
| <code>size</code> | <code>&#x27;tiny&#x27;&#124;&#x27;small&#x27;&#124;&#x27;medium&#x27;&#124;&#x27;large&#x27;&#124;&#x27;huge&#x27;&#124;&#x27;unknown&#x27;</code> | none |
| <code>name</code> | <code>string</code> | none |
| <code>display_name</code> | <code>string</code> | none |
| <code>position</code> | <code>TripointCoord</code> | none |
| <code>outside</code> | <code>boolean</code> | Native is_creature_outside result, including its surface-z check. |
| <code>visible?</code> | <code>boolean</code> | Present only when a separate observer was supplied. |
| <code>distance?</code> | <code>integer</code> | Present only when a separate observer was supplied. |
| <code>attitude?</code> | <code>string</code> | Present only when a separate observer was supplied. |
| <code>dead</code> | <code>boolean</code> | none |
| <code>hallucination</code> | <code>boolean</code> | none |
| <code>hp</code> | <code>integer</code> | none |
| <code>hp_max</code> | <code>integer</code> | none |
| <code>hp_percent</code> | <code>integer</code> | none |
| <code>moves</code> | <code>integer</code> | none |
| <code>pain</code> | <code>integer</code> | none |
| <code>perceived_pain</code> | <code>integer</code> | Native perceived pain after applicable pain relief. |
| <code>speed</code> | <code>integer</code> | none |
| <code>power_rating</code> | <code>number</code> | none |
| <code>speed_rating</code> | <code>number</code> | none |
| <code>ranged_target_size</code> | <code>number</code> | none |
| <code>underwater</code> | <code>boolean</code> | none |
| <code>on_ground</code> | <code>boolean</code> | none |
| <code>digging</code> | <code>boolean</code> | none |
| <code>warm</code> | <code>boolean</code> | none |
| <code>has_weapon</code> | <code>boolean</code> | none |
| <code>effect_count</code> | <code>integer</code> | none |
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
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:15355</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L15355) · **Inherits:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>value?</code> | <code>CcbCreatureTeleportValue</code> | none |
| <code>error?</code> | <code>CcbPlatformResultError</code> | none |

### CcbCreatureTeleportValue

<!-- ccb-lua-class:CcbCreatureTeleportValue -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:15347</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L15347)

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>accepted</code> | <code>boolean</code> | Native teleport result. |
| <code>changed</code> | <code>boolean</code> | Whether the operation was accepted or changed position or boarding. |
| <code>scope</code> | <code>&#x27;avatar&#x27;&#124;&#x27;npc&#x27;&#124;&#x27;monster&#x27;&#124;&#x27;creature&#x27;</code> | none |
| <code>handle</code> | <code>GameHandle</code> | Exact Creature handle after the attempt. |
| <code>position</code> | <code>TripointCoord</code> | Current absolute map-square position after the attempt. |
| <code>overmap_terrain</code> | <code>TripointCoord</code> | Absolute overmap terrain derived from the new position. |

### CcbCreaturesApi

<!-- ccb-lua-class:CcbCreaturesApi -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:20486</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L20486)

**Methods and Functions (17):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:CcbCreaturesApi.at --><code>CcbCreaturesApi.at(position, allow_hallucination)</code> | <code>position</code>: <code>TripointCoord</code> — Absolute map-square position.<br><code>allow_hallucination?</code>: <code>boolean</code> — Include hallucinations. Defaults to true. | <code>CcbResult</code> — result `value` is the live creature handle at the given position. | none |
| <!-- ccb-lua-function:CcbCreaturesApi.avatar --><code>CcbCreaturesApi.avatar()</code> | none | <code>GameHandle</code> — Exact handle for the active avatar. | none |
| <!-- ccb-lua-function:CcbCreaturesApi.can_see --><code>CcbCreaturesApi.can_see(observer, target)</code> | <code>observer</code>: <code>GameHandle</code> — Exact live Creature observer handle.<br><code>target</code>: <code>GameHandle</code> — Exact live Creature target handle. | <code>CcbResult</code> — result `value` is boolean, using Creature::sees. | none |
| <!-- ccb-lua-function:CcbCreaturesApi.damage --><code>CcbCreaturesApi.damage(target, damage_type, amount, options)</code> | <code>target</code>: <code>GameHandle</code> — Exact live avatar, NPC or monster.<br><code>damage_type</code>: <code>GameId</code> — GameId&lt;damage_type&gt;<br><code>amount</code>: <code>number</code> — Finite -1000000..1000000.<br><code>options?</code>: <code>CcbCreatureDamageOptions</code> | <code>CcbDamageResult</code> — result Uses native damage and virtual HP; monsters have aggregate HP. | none |
| <!-- ccb-lua-function:CcbCreaturesApi.get_color_grading_mask --><code>CcbCreaturesApi.get_color_grading_mask(handle)</code> | <code>handle</code>: <code>GameHandle</code> — Exact live avatar, NPC or monster. | <code>CcbResult</code> — result `value` is the effective CcbColorGradingMask or nil. | none |
| <!-- ccb-lua-function:CcbCreaturesApi.has_body_type --><code>CcbCreaturesApi.has_body_type(creature, body_type)</code> | <code>creature</code>: <code>GameHandle</code> — Exact live Creature handle.<br><code>body_type</code>: <code>string</code> — Native body type, such as human or blob. | <code>CcbResult</code> — result `value` is the native body type match. | none |
| <!-- ccb-lua-function:CcbCreaturesApi.has_flag --><code>CcbCreaturesApi.has_flag(creature, flag)</code> | <code>creature</code>: <code>GameHandle</code> — Exact live Creature handle.<br><code>flag</code>: <code>GameId</code> — GameId&lt;json_flag&#124;monster_flag&gt;. Monster flags apply to monsters only. | <code>CcbResult</code> — result `value` is the native flag membership. | none |
| <!-- ccb-lua-function:CcbCreaturesApi.has_flag_text --><code>CcbCreaturesApi.has_flag_text(creature, flag)</code> | <code>creature</code>: <code>GameHandle</code> — Exact live Creature handle.<br><code>flag</code>: <code>string</code> — Raw native flag id. | <code>CcbResult</code> — result value is the native flag membership. | Query the native flag text without requiring a definition in one flag registry. Character and Monster virtual flag routing, including Monster effect flags and unknown ids, is preserved. |
| <!-- ccb-lua-function:CcbCreaturesApi.has_line_of_sight --><code>CcbCreaturesApi.has_line_of_sight(observer, target)</code> | <code>observer</code>: <code>GameHandle</code> — Exact live Creature observer handle.<br><code>target</code>: <code>GameHandle</code> — Exact live Creature target handle. | <code>CcbResult</code> — result `value` is boolean from coordinate-only map::sees at MAX_VIEW_DISTANCE. | none |
| <!-- ccb-lua-function:CcbCreaturesApi.has_species --><code>CcbCreaturesApi.has_species(creature, species)</code> | <code>creature</code>: <code>GameHandle</code> — Exact live Creature handle.<br><code>species</code>: <code>GameId</code> — GameId&lt;species&gt;. | <code>CcbResult</code> — result `value` is the native species membership. | none |
| <!-- ccb-lua-function:CcbCreaturesApi.heal --><code>CcbCreaturesApi.heal(target, body_part, amount)</code> | <code>target</code>: <code>GameHandle</code> — Exact live avatar, NPC or monster.<br><code>body_part</code>: <code>GameId</code> — GameId&lt;body_part&gt; present on the target.<br><code>amount</code>: <code>integer</code> — 1..10000. | <code>CcbHealingResult</code> — result Uses native healing; monster healing affects aggregate HP. | none |
| <!-- ccb-lua-function:CcbCreaturesApi.nearby --><code>CcbCreaturesApi.nearby(observer, options)</code> | <code>observer</code>: <code>GameHandle</code> — Exact live Character observer handle.<br><code>options?</code>: <code>CcbCreatureNearbyOptions</code> — Query limits and filters; results contain generation-safe handles and detached values. | <code>CcbCreatureNearbyPage&#124;CcbResult</code> — page Returns a bare CcbCreatureNearbyPage on valid handle, or a CcbResult error envelope (`ok = false`) on invalid handle or unavailable map. | none |
| <!-- ccb-lua-function:CcbCreaturesApi.player_can_see --><code>CcbCreaturesApi.player_can_see(target)</code> | <code>target</code>: <code>GameHandle</code> — Exact live Creature target handle. | <code>CcbResult</code> — result `value` is boolean from the active player view; this can differ from an avatar Creature's own vision. | none |
| <!-- ccb-lua-function:CcbCreaturesApi.set_color_grading_mask --><code>CcbCreaturesApi.set_color_grading_mask(handle, mask)</code> | <code>handle</code>: <code>GameHandle</code> — Exact live avatar, NPC or monster.<br><code>mask?</code>: <code>CcbColorGradingMask</code> — Nil restores the type default; an empty table installs an identity override. | <code>CcbResult</code> — result `value` is the effective CcbColorGradingMask or nil after the saved instance update. | none |
| <!-- ccb-lua-function:CcbCreaturesApi.snapshot --><code>CcbCreaturesApi.snapshot(handle)</code> | <code>handle</code>: <code>GameHandle</code> — Exact live Creature handle. | <code>CcbResult</code> — result `value` is a detached CcbCreatureSnapshot; stale or dead handles fail closed. | none |
| <!-- ccb-lua-function:CcbCreaturesApi.visible_monsters --><code>CcbCreaturesApi.visible_monsters(observer, direction)</code> | <code>observer</code>: <code>GameHandle</code> — Exact live avatar handle; NPC/monster/other Character handles fail closed.<br><code>direction</code>: <code>string</code> — One of N/NE/E/SE/S/SW/W/NW/L. | <code>CcbVisibleMonsterSummary&#124;CcbResult</code> — summary Returns a bare CcbVisibleMonsterSummary on valid avatar handle, or a CcbResult error envelope (`ok = false`) on invalid/non-avatar handle. | none |
| <!-- ccb-lua-function:CcbCreaturesApi.volume_ml --><code>CcbCreaturesApi.volume_ml(creature)</code> | <code>creature</code>: <code>GameHandle</code> — Exact live Creature handle. | <code>CcbResult</code> — result `value` is native volume in milliliters. | Use total volume, including carried and wielded items for Characters. |

### CcbDamageResult

<!-- ccb-lua-class:CcbDamageResult -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:14624</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L14624) · **Inherits:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>value?</code> | <code>CcbDamageValue</code> | none |

### CcbDamageValue

<!-- ccb-lua-class:CcbDamageValue -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:14613</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L14613)

**Fields (9):**

| Field | Type | Description |
| --- | --- | --- |
| <code>damage_type</code> | <code>GameId</code> | GameId&lt;damage_type&gt; |
| <code>body_part</code> | <code>GameId</code> | GameId&lt;body_part&gt; |
| <code>requested</code> | <code>number</code> | none |
| <code>before</code> | <code>integer</code> | none |
| <code>after</code> | <code>integer</code> | none |
| <code>dealt</code> | <code>integer</code> | none |
| <code>total_dealt</code> | <code>integer</code> | none |
| <code>changed</code> | <code>boolean</code> | none |
| <code>source?</code> | <code>GameHandle</code> | Present only for an explicit creatures.damage source. |

### CcbEffectAddOptions

<!-- ccb-lua-class:CcbEffectAddOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:18865</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L18865)

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>body_part?</code> | <code>GameId</code> | Registered GameId&lt;body_part&gt;; native effects may refer to parts outside the current anatomy. |
| <code>permanent?</code> | <code>boolean</code> | Defaults to false. |
| <code>intensity?</code> | <code>integer</code> | Native signed int range (-2147483648 through |
| <code>force?</code> | <code>boolean</code> | 2147483647); defaults to zero. Nonpositive values use native default/stacking rules, not a signed delta. Bypass native immunity checks; defaults to false. |

### CcbEffectRelatedIdPage

<!-- ccb-lua-class:CcbEffectRelatedIdPage -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:19244</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L19244)

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>items</code> | <code>GameId[]</code> | Detached related IDs. |
| <code>total</code> | <code>integer</code> | none |
| <code>returned</code> | <code>integer</code> | none |
| <code>truncated</code> | <code>boolean</code> | none |

### CcbEffectRemovePainDeltaOptions

<!-- ccb-lua-class:CcbEffectRemovePainDeltaOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:19349</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L19349)

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>body_part?</code> | <code>GameId&#124;string</code> | Optional GameId&lt;body_part&gt; or `"ALL"`. |
| <code>exact_base?</code> | <code>boolean</code> | When true, adjust base pain directly instead of perceived pain delta. |

### CcbEffectResistanceIds

<!-- ccb-lua-class:CcbEffectResistanceIds -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:19250</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L19250)

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>mutations</code> | <code>CcbEffectRelatedIdPage</code> | none |
| <code>effects</code> | <code>CcbEffectRelatedIdPage</code> | none |

### CcbEffectSnapshot

<!-- ccb-lua-class:CcbEffectSnapshot -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:19254</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L19254)

**Fields (23):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>GameId</code> | GameId&lt;effect&gt;. |
| <code>name</code> | <code>string</code> | none |
| <code>description</code> | <code>string</code> | none |
| <code>short_description</code> | <code>string</code> | none |
| <code>mod_source</code> | <code>string</code> | none |
| <code>uses_body_part_description</code> | <code>boolean</code> | none |
| <code>duration</code> | <code>TimeDuration</code> | none |
| <code>maximum_duration</code> | <code>TimeDuration</code> | none |
| <code>start_time</code> | <code>TimePoint</code> | none |
| <code>intensity</code> | <code>integer</code> | none |
| <code>maximum_intensity</code> | <code>integer</code> | none |
| <code>maximum_effective_intensity</code> | <code>integer</code> | none |
| <code>effective_intensity</code> | <code>integer</code> | none |
| <code>permanent</code> | <code>boolean</code> | none |
| <code>impairs_movement</code> | <code>boolean</code> | none |
| <code>harmful_cough</code> | <code>boolean</code> | none |
| <code>duration_add_percent</code> | <code>integer</code> | none |
| <code>intensity_add</code> | <code>integer</code> | none |
| <code>intensity_duration</code> | <code>TimeDuration</code> | none |
| <code>body_part?</code> | <code>GameId</code> | GameId&lt;body_part&gt;; absent for an unqualified effect. |
| <code>resisted_by</code> | <code>CcbEffectResistanceIds</code> | none |
| <code>blocks_effects</code> | <code>CcbEffectRelatedIdPage</code> | none |
| <code>removes_effects</code> | <code>CcbEffectRelatedIdPage</code> | none |

### CcbEffectSnapshotResult

<!-- ccb-lua-class:CcbEffectSnapshotResult -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:19286</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L19286) · **Inherits:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>value?</code> | <code>CcbEffectSnapshot</code> | none |

### CcbEffectUpdateOptions

<!-- ccb-lua-class:CcbEffectUpdateOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:19279</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L19279)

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
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:19289</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L19289)

**Methods and Functions (9):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:CcbEffectsApi.add --><code>CcbEffectsApi.add(creature, effect, duration, options)</code> | <code>creature</code>: <code>GameHandle</code> — Exact live Creature handle; Character or monster.<br><code>effect</code>: <code>GameId</code><br><code>duration</code>: <code>TimeDuration</code> — Native signed int turn range<br><code>options?</code>: <code>CcbEffectAddOptions</code> | <code>CcbResult</code> | Apply an effect through native Creature rules. Nonpositive duration is preserved; it still applies immediately and expires when native effect processing runs. (-2147483648 through 2147483647); effect definition applies its own maximum duration. |
| <!-- ccb-lua-function:CcbEffectsApi.adjust_intensity --><code>CcbEffectsApi.adjust_intensity(creature, effect, delta, body_part)</code> | <code>creature</code>: <code>GameHandle</code> — Exact live Creature handle; Character or monster.<br><code>effect</code>: <code>GameId</code> — GameId&lt;effect&gt;.<br><code>delta</code>: <code>integer</code> — Signed intensity delta.<br><code>body_part?</code>: <code>GameId</code> — Optional GameId&lt;body_part&gt;. | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbEffectsApi.exact_intensity --><code>CcbEffectsApi.exact_intensity(creature, effect, body_part)</code> | <code>creature</code>: <code>GameHandle</code> — Exact live Creature handle.<br><code>effect</code>: <code>GameId</code> — GameId&lt;effect&gt;. Unknown effect IDs count as absent.<br><code>body_part?</code>: <code>GameId</code> — GameId&lt;body_part&gt;. | <code>CcbResult</code> — result `value` is native intensity or nil if absent. | Inspect the effect for one exact body part. Omit the part for whole-body effects. |
| <!-- ccb-lua-function:CcbEffectsApi.get --><code>CcbEffectsApi.get(creature, effect, body_part)</code> | <code>creature</code>: <code>GameHandle</code> — Exact live Creature handle; Character or monster.<br><code>effect</code>: <code>GameId</code> — GameId&lt;effect&gt;.<br><code>body_part?</code>: <code>GameId</code> — Registered part ID; current anatomy membership is not required. Omit for native unqualified lookup. | <code>CcbEffectSnapshotResult</code> | Read a detached effect snapshot. Absence returns not_found; other failures must not be treated as absence. |
| <!-- ccb-lua-function:CcbEffectsApi.has --><code>CcbEffectsApi.has(creature, effect, body_part, intensity)</code> | <code>creature</code>: <code>GameHandle</code> — Exact live Creature handle; Character or monster.<br><code>effect</code>: <code>GameId</code><br><code>body_part?</code>: <code>GameId</code> — Registered part ID; current anatomy membership is not required. Omit to use native bp_null lookup, which matches effects on any body part.<br><code>intensity?</code>: <code>number</code> — Finite minimum intensity from -1000000 through 1000000. | <code>CcbResult</code> — result `value` is boolean. | Inspect one effect on the explicit Creature; compose any-of queries with Lua `or`. |
| <!-- ccb-lua-function:CcbEffectsApi.list --><code>CcbEffectsApi.list(creature, limit)</code> | <code>creature</code>: <code>GameHandle</code> — Exact live Creature handle; Character or monster.<br><code>limit?</code>: <code>integer</code> — Maximum number of active effect snapshots returned. | <code>CcbResult</code> — result `value` is a bounded page of detached CcbEffectSnapshot entries. | none |
| <!-- ccb-lua-function:CcbEffectsApi.remove --><code>CcbEffectsApi.remove(creature, effect, body_part)</code> | <code>creature</code>: <code>GameHandle</code> — Exact live Creature handle; Character or monster.<br><code>effect</code>: <code>GameId</code><br><code>body_part?</code>: <code>GameId</code> — Registered part ID; need not match current anatomy. Omit to use native bp_null, which removes all instances. | <code>CcbResult</code> — result `value` is whether any instance was removed. | Remove an effect by native body-part semantics; bp_null removes all instances. |
| <!-- ccb-lua-function:CcbEffectsApi.remove_with_pain_delta --><code>CcbEffectsApi.remove_with_pain_delta(character, effect, delta, options)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character handle.<br><code>effect</code>: <code>GameId</code> — GameId&lt;effect&gt;.<br><code>delta</code>: <code>integer</code> — Signed pain delta to apply.<br><code>options?</code>: <code>CcbEffectRemovePainDeltaOptions</code> | <code>CcbResult</code> — result `value` is boolean. | Remove an effect and apply a coupled pain delta inside one pain reaction scope. |
| <!-- ccb-lua-function:CcbEffectsApi.update --><code>CcbEffectsApi.update(creature, effect, options)</code> | <code>creature</code>: <code>GameHandle</code> — Exact live Creature handle; Character or monster.<br><code>effect</code>: <code>GameId</code> — GameId&lt;effect&gt;.<br><code>options</code>: <code>CcbEffectUpdateOptions</code> | <code>CcbResult</code> | none |

### CcbEnumsApi

<!-- ccb-lua-class:CcbEnumsApi -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:16222</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L16222)

**Methods and Functions (5):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:CcbEnumsApi.describe --><code>CcbEnumsApi.describe(kind)</code> | <code>kind</code>: <code>string</code> — Native enum kind name. | <code>table</code> — Detached descriptor for the enum kind. | none |
| <!-- ccb-lua-function:CcbEnumsApi.has --><code>CcbEnumsApi.has(kind, name)</code> | <code>kind</code>: <code>string</code> — Native enum kind name.<br><code>name</code>: <code>string</code> — Enum value name to test. | <code>boolean</code> | none |
| <!-- ccb-lua-function:CcbEnumsApi.kinds --><code>CcbEnumsApi.kinds()</code> | none | <code>string[]</code> — Supported native enum kind names. | none |
| <!-- ccb-lua-function:CcbEnumsApi.value --><code>CcbEnumsApi.value(kind, name)</code> | <code>kind</code>: <code>string</code> — Native enum kind name.<br><code>name</code>: <code>string</code> — Enum value name. | <code>GameEnum</code> | none |
| <!-- ccb-lua-function:CcbEnumsApi.values --><code>CcbEnumsApi.values(kind, offset, limit)</code> | <code>kind</code>: <code>string</code> — Native enum kind name.<br><code>offset?</code>: <code>integer</code> — Non-negative page offset.<br><code>limit?</code>: <code>integer</code> — Bounded page limit. | <code>table</code> — Detached bounded page of enum value names. | none |

### CcbEnvironmentModelVector

<!-- ccb-lua-class:CcbEnvironmentModelVector -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:22145</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L22145)

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>x</code> | <code>number</code> | X component. |
| <code>y</code> | <code>number</code> | Y component. |
| <code>z</code> | <code>number</code> | Z component. |

### CcbEnvironmentModelsApi

<!-- ccb-lua-class:CcbEnvironmentModelsApi -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:22156</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L22156)

**Methods and Functions (3):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:CcbEnvironmentModelsApi.ionosphere --><code>CcbEnvironmentModelsApi.ionosphere(altitude_km, solar_elevation_deg)</code> | <code>altitude_km</code>: <code>number</code> — Altitude from 60 to 1000 km.<br><code>solar_elevation_deg</code>: <code>number</code> — Sun elevation above local horizon, from -90 to 90 degrees. | <code>CcbIonosphereSample</code> | Gameplay approximation using D/E/F Chapman profiles; no space-weather inputs. |
| <!-- ccb-lua-function:CcbEnvironmentModelsApi.near_earth_orbit --><code>CcbEnvironmentModelsApi.near_earth_orbit(elements, elapsed_s)</code> | <code>elements</code>: <code>CcbNearEarthOrbitElements</code> — Orbital elements at elapsed_s = 0.<br><code>elapsed_s</code>: <code>number</code> — Finite time offset from the supplied epoch in seconds, positive or negative. | <code>CcbNearEarthOrbitState</code> | Two-body propagation in an Earth-centered inertial frame with +Z north and +X at zero ascending-node longitude. No drag, precession or Earth rotation. |
| <!-- ccb-lua-function:CcbEnvironmentModelsApi.troposphere --><code>CcbEnvironmentModelsApi.troposphere(altitude_m, reference)</code> | <code>altitude_m</code>: <code>number</code> — Altitude above mean sea level, from -500 to 11000 m.<br><code>reference?</code>: <code>CcbTroposphereReference</code> — Defaults to 0 m, 288.15 K and 101325 Pa. | <code>CcbTroposphereSample</code> | Dry hydrostatic column with a fixed lapse rate; no humidity or weather effects. |

### CcbEquipmentApi

<!-- ccb-lua-class:CcbEquipmentApi -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:17799</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L17799)

**Methods and Functions (4):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:CcbEquipmentApi.stow_current_weapon --><code>CcbEquipmentApi.stow_current_weapon(actor)</code> | <code>actor</code>: <code>GameHandle</code> — Exact live avatar, Character, or NPC actor handle; never inferred. | <code>CcbEquipmentStowResult</code> — result Mirrors native branch order and does not preflight with inventory.weapon_state.can_stow. Native i_add does not report whether the physical Item was stored; invoked only means that native code ran. | none |
| <!-- ccb-lua-function:CcbEquipmentApi.unequip --><code>CcbEquipmentApi.unequip(actor, item, destination_holder)</code> | <code>actor</code>: <code>GameHandle</code> — Exact live avatar, Character, or NPC actor handle; never inferred.<br><code>item</code>: <code>GameHandle</code> — Exact currently wielded or worn Item handle owned by `actor`.<br><code>destination_holder</code>: <code>CcbItemHolder</code> — Explicit Character inventory holder for the unequipped Item; capacity is preflighted atomically. | <code>CcbEquipmentResult</code> — result `value` is published only after the complete unequip transaction commits; `error` preserves equipment/destination on rejection. | none |
| <!-- ccb-lua-function:CcbEquipmentApi.wear --><code>CcbEquipmentApi.wear(actor, item, source_holder, displaced_destination)</code> | <code>actor</code>: <code>GameHandle</code> — Exact live avatar, Character, or NPC actor handle; never inferred.<br><code>item</code>: <code>GameHandle</code> — Exact live Item handle; never selected by type or current-item state.<br><code>source_holder</code>: <code>CcbItemHolder</code> — Exact holder containing `item`; Character slot must be inventory, worn, or wielded.<br><code>displaced_destination</code>: <code>CcbItemHolder</code> — Explicit Character inventory holder for displaced Items; capacity is preflighted atomically. | <code>CcbEquipmentResult</code> — result `value` is published only after the complete wear transaction commits; `error` preserves source/equipment/destination on rejection. | none |
| <!-- ccb-lua-function:CcbEquipmentApi.wield --><code>CcbEquipmentApi.wield(actor, item, source_holder, displaced_destination)</code> | <code>actor</code>: <code>GameHandle</code> — Exact live avatar, Character, or NPC actor handle; never inferred.<br><code>item</code>: <code>GameHandle</code> — Exact live Item handle; never selected by type or current-item state.<br><code>source_holder</code>: <code>CcbItemHolder</code> — Exact holder containing `item`; Character slot must be inventory, worn, or wielded.<br><code>displaced_destination</code>: <code>CcbItemHolder</code> — Explicit Character inventory holder for displaced Items; capacity is preflighted atomically. | <code>CcbEquipmentResult</code> — result `value` is published only after the complete wield transaction commits; `error` preserves source/equipment/destination on rejection. | none |

### CcbEquipmentDisplacedItem

<!-- ccb-lua-class:CcbEquipmentDisplacedItem -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:17766</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L17766)

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>source_uid</code> | <code>integer</code> | Display-only UID of the displaced source Item. |
| <code>source_handle_stale</code> | <code>boolean</code> | Always true after a committed displacement. |
| <code>handle</code> | <code>GameHandle</code> | New exact handle after displacement into the destination holder. |
| <code>item</code> | <code>table&lt;string, any&gt;</code> | Detached bounded snapshot of the displaced Item. |

### CcbEquipmentError

<!-- ccb-lua-class:CcbEquipmentError -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:17763</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L17763) · **Inherits:** [<code>CcbPlatformResultError</code>](entrypoint-and-core.md#ccbplatformresulterror)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>code</code> | <code>CcbEquipmentErrorCode</code> | Stable preflight, operation, or rollback rejection. |

### CcbEquipmentResult

<!-- ccb-lua-class:CcbEquipmentResult -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:17786</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L17786) · **Inherits:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>value?</code> | <code>CcbEquipmentValue</code> | Present only after the atomic equipment transaction commits. |
| <code>error?</code> | <code>CcbEquipmentError</code> | Present when preflight, operation, or rollback rejects the request. |

### CcbEquipmentStowResult

<!-- ccb-lua-class:CcbEquipmentStowResult -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:17795</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L17795) · **Inherits:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>value?</code> | <code>CcbEquipmentStowValue</code> | Present when the native operation was invoked. |
| <code>error?</code> | <code>CcbEquipmentError</code> | Present when the exact actor handle is rejected. |

### CcbEquipmentStowValue

<!-- ccb-lua-class:CcbEquipmentStowValue -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:17790</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L17790)

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>invoked</code> | <code>true</code> | True when the native stow branch was invoked; i_add may discard the physical Item when no pocket accepts it. |
| <code>path</code> | <code>CcbEquipmentStowPath</code> | 'weapon_bionic' deactivates the selected weapon bionic; 'remove_weapon_i_add' force-runs the native physical-item path. |
| <code>bionic_deactivated?</code> | <code>boolean</code> | Native deactivate_bionic result; false does not fall through to inventory stowing. |

### CcbEquipmentValue

<!-- ccb-lua-class:CcbEquipmentValue -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:17772</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L17772)

**Fields (12):**

| Field | Type | Description |
| --- | --- | --- |
| <code>accepted</code> | <code>true</code> | True only after the complete equipment transaction commits. |
| <code>changed</code> | <code>boolean</code> | Always true for a committed equipment operation. |
| <code>operation</code> | <code>CcbEquipmentOperation</code> | none |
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
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:16952</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L16952)

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>items</code> | <code>CcbFactionSnapshot[]</code> | none |
| <code>offset</code> | <code>integer</code> | none |
| <code>limit</code> | <code>integer</code> | none |
| <code>total</code> | <code>integer</code> | none |
| <code>returned</code> | <code>integer</code> | none |
| <code>has_more</code> | <code>boolean</code> | none |

### CcbFactionPolicy

<!-- ccb-lua-class:CcbFactionPolicy -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:16932</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L16932)

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>consumes_food</code> | <code>boolean</code> | none |
| <code>lone_wolf</code> | <code>boolean</code> | none |
| <code>limited_area_claim</code> | <code>boolean</code> | none |
| <code>stealing</code> | <code>&#x27;ask&#x27;&#124;&#x27;always&#x27;&#124;&#x27;never&#x27;</code> | none |

### CcbFactionPolicyOptions

<!-- ccb-lua-class:CcbFactionPolicyOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:465</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L465)

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>consumes_food?</code> | <code>boolean</code> | none |
| <code>stealing?</code> | <code>boolean</code> | none |

### CcbFactionQueryOptions

<!-- ccb-lua-class:CcbFactionQueryOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:460</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L460)

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | none |
| <code>limit?</code> | <code>integer</code> | none |
| <code>query?</code> | <code>string</code> | none |

### CcbFactionRelationshipOptions

<!-- ccb-lua-class:CcbFactionRelationshipOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:469</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L469)

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>kill_on_sight?</code> | <code>boolean</code> | none |
| <code>watch_your_back?</code> | <code>boolean</code> | none |
| <code>share_my_stuff?</code> | <code>boolean</code> | none |
| <code>guard_your_stuff?</code> | <code>boolean</code> | none |
| <code>lets_you_in?</code> | <code>boolean</code> | none |

### CcbFactionReputation

<!-- ccb-lua-class:CcbFactionReputation -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:16917</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L16917)

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>likes</code> | <code>integer</code> | none |
| <code>respects</code> | <code>integer</code> | none |
| <code>trusts</code> | <code>integer</code> | none |
| <code>ranking</code> | <code>string</code> | none |
| <code>respect</code> | <code>string</code> | none |

### CcbFactionResources

<!-- ccb-lua-class:CcbFactionResources -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:16924</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L16924)

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>size</code> | <code>integer</code> | none |
| <code>power</code> | <code>integer</code> | none |
| <code>wealth</code> | <code>integer</code> | none |
| <code>food_kcal</code> | <code>integer</code> | none |
| <code>wealth_description</code> | <code>string</code> | none |
| <code>combat_ability</code> | <code>string</code> | none |

### CcbFactionSnapshot

<!-- ccb-lua-class:CcbFactionSnapshot -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:16938</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L16938)

**Fields (12):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>GameId</code> | GameId&lt;faction&gt; |
| <code>name</code> | <code>string</code> | none |
| <code>description</code> | <code>string</code> | none |
| <code>summary</code> | <code>string</code> | none |
| <code>known_by_player</code> | <code>boolean</code> | none |
| <code>reputation</code> | <code>CcbFactionReputation</code> | none |
| <code>resources</code> | <code>CcbFactionResources</code> | none |
| <code>policy</code> | <code>CcbFactionPolicy</code> | none |
| <code>currency?</code> | <code>GameId</code> | GameId&lt;item&gt; |
| <code>monster_faction?</code> | <code>GameId</code> | GameId&lt;monster_faction&gt; |
| <code>members</code> | <code>integer</code> | none |
| <code>relationship_targets</code> | <code>integer</code> | none |

### CcbFactionsApi

<!-- ccb-lua-class:CcbFactionsApi -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:17145</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L17145)

**Methods and Functions (15):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:CcbFactionsApi.food --><code>CcbFactionsApi.food(id, options)</code> | <code>id</code>: <code>GameId</code> — GameId&lt;faction&gt;<br><code>options?</code>: <code>CcbFactionQueryOptions</code> — Bounded `offset` and `limit`. | <code>CcbResult</code> — result `value` contains food and vitamin snapshots. | none |
| <!-- ccb-lua-function:CcbFactionsApi.for_character --><code>CcbFactionsApi.for_character(character)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character handle; no global player fallback. | <code>CcbResult</code> — result `value` is the Character's faction snapshot. | none |
| <!-- ccb-lua-function:CcbFactionsApi.get --><code>CcbFactionsApi.get(id)</code> | <code>id</code>: <code>GameId</code> — GameId&lt;faction&gt; | <code>CcbResult</code> — result `value` is a CcbFactionSnapshot. | none |
| <!-- ccb-lua-function:CcbFactionsApi.list --><code>CcbFactionsApi.list(options)</code> | <code>options?</code>: <code>CcbFactionQueryOptions</code> — `offset`, `limit`, and bounded text `query`. | <code>CcbResult</code> — result `value` is a CcbFactionPage. | none |
| <!-- ccb-lua-function:CcbFactionsApi.members --><code>CcbFactionsApi.members(id, options)</code> | <code>id</code>: <code>GameId</code> — GameId&lt;faction&gt;<br><code>options?</code>: <code>CcbFactionQueryOptions</code> — Bounded `offset` and `limit`. | <code>CcbResult</code> — result `value` is a bounded member page. | none |
| <!-- ccb-lua-function:CcbFactionsApi.modify_food --><code>CcbFactionsApi.modify_food(id, kcal)</code> | <code>id</code>: <code>GameId</code> — GameId&lt;faction&gt;<br><code>kcal</code>: <code>integer</code> — Bounded food delta. | <code>CcbResult</code> — result | none |
| <!-- ccb-lua-function:CcbFactionsApi.modify_reputation --><code>CcbFactionsApi.modify_reputation(id, deltas)</code> | <code>id</code>: <code>GameId</code> — GameId&lt;faction&gt;<br><code>deltas</code>: <code>table&lt;string, integer&gt;</code> — Typed `likes`, `respects`, and/or `trusts` deltas. | <code>CcbResult</code> — result | none |
| <!-- ccb-lua-function:CcbFactionsApi.modify_resources --><code>CcbFactionsApi.modify_resources(id, deltas)</code> | <code>id</code>: <code>GameId</code> — GameId&lt;faction&gt;<br><code>deltas</code>: <code>table&lt;string, integer&gt;</code> — Typed `size`, `power`, and/or `wealth` deltas. | <code>CcbResult</code> — result | none |
| <!-- ccb-lua-function:CcbFactionsApi.relationship --><code>CcbFactionsApi.relationship(id, target)</code> | <code>id</code>: <code>GameId</code> — GameId&lt;faction&gt;<br><code>target</code>: <code>GameId</code> — GameId&lt;faction&gt; | <code>CcbResult</code> — result `value` is the typed relationship snapshot. | none |
| <!-- ccb-lua-function:CcbFactionsApi.relationships --><code>CcbFactionsApi.relationships(id, options)</code> | <code>id</code>: <code>GameId</code> — GameId&lt;faction&gt;<br><code>options?</code>: <code>CcbFactionQueryOptions</code> — Bounded `offset` and `limit`. | <code>CcbResult</code> — result `value` is a bounded relationship page. | none |
| <!-- ccb-lua-function:CcbFactionsApi.rename --><code>CcbFactionsApi.rename(id, name)</code> | <code>id</code>: <code>GameId</code> — GameId&lt;faction&gt;<br><code>name</code>: <code>string</code> — Non-empty bounded faction name. | <code>CcbResult</code> — result | none |
| <!-- ccb-lua-function:CcbFactionsApi.set_known --><code>CcbFactionsApi.set_known(id, known)</code> | <code>id</code>: <code>GameId</code> — GameId&lt;faction&gt;<br><code>known</code>: <code>boolean</code> | <code>CcbResult</code> — result | none |
| <!-- ccb-lua-function:CcbFactionsApi.set_policy --><code>CcbFactionsApi.set_policy(id, options)</code> | <code>id</code>: <code>GameId</code> — GameId&lt;faction&gt;<br><code>options</code>: <code>CcbFactionPolicyOptions</code> — Typed `consumes_food` and/or `stealing` values. | <code>CcbResult</code> — result | none |
| <!-- ccb-lua-function:CcbFactionsApi.set_relationship --><code>CcbFactionsApi.set_relationship(id, target, options)</code> | <code>id</code>: <code>GameId</code> — GameId&lt;faction&gt;<br><code>target</code>: <code>GameId</code> — GameId&lt;faction&gt;<br><code>options</code>: <code>CcbFactionRelationshipOptions</code> — Typed relationship flags. | <code>CcbResult</code> — result | none |
| <!-- ccb-lua-function:CcbFactionsApi.set_reputation --><code>CcbFactionsApi.set_reputation(id, values)</code> | <code>id</code>: <code>GameId</code> — GameId&lt;faction&gt;<br><code>values</code>: <code>table&lt;string, integer&gt;</code> — Typed `likes`, `respects`, and/or `trusts` values. | <code>CcbResult</code> — result | Sets the supplied reputation fields to absolute values and preserves omitted fields. |

### CcbFakeSpellOptions

<!-- ccb-lua-class:CcbFakeSpellOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:7350</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L7350)

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id?</code> | <code>string</code> | none |
| <code>spell?</code> | <code>string</code> | none |
| <code>trigger_message?</code> | <code>string&#124;LocalizedText</code> | none |
| <code>npc_trigger_message?</code> | <code>string&#124;LocalizedText</code> | none |
| <code>[string]</code> | <code>any</code> | none |

### CcbFollowersApi

<!-- ccb-lua-class:CcbFollowersApi -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:16248</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L16248)

**Methods and Functions (3):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:CcbFollowersApi.add --><code>CcbFollowersApi.add(npc)</code> | <code>npc</code>: <code>GameHandle</code> — Exact live NPC handle to add to the follower roster. | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbFollowersApi.list --><code>CcbFollowersApi.list()</code> | none | <code>CcbResult</code> — result `value` is a detached list of persistent follower NPC snapshots/handles. | none |
| <!-- ccb-lua-function:CcbFollowersApi.remove --><code>CcbFollowersApi.remove(npc)</code> | <code>npc</code>: <code>GameHandle</code> — Exact live NPC handle to remove from the follower roster. | <code>CcbResult</code> | none |

### CcbGameplayOptionSnapshot

<!-- ccb-lua-class:CcbGameplayOptionSnapshot -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:7618</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L7618)

**Fields (10):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |
| <code>type</code> | <code>string</code> | Native option type, such as string_select, string_input, bool, int, or float. |
| <code>value</code> | <code>string</code> | Native serialized value; not the localized display text. |
| <code>display_value</code> | <code>string</code> | Localized value shown to players. |
| <code>default_value</code> | <code>string</code> | Native default description. |
| <code>name</code> | <code>string</code> | Localized menu text. |
| <code>description</code> | <code>string</code> | Localized tooltip. |
| <code>page</code> | <code>string</code> | Native options page. |
| <code>hidden</code> | <code>boolean</code> | none |
| <code>prerequisite_satisfied</code> | <code>boolean</code> | none |

### CcbHallucinationSpawnOptions

<!-- ccb-lua-class:CcbHallucinationSpawnOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:20849</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L20849)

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
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:14635</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L14635) · **Inherits:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>value?</code> | <code>CcbHealingValue</code> | none |

### CcbHealingValue

<!-- ccb-lua-class:CcbHealingValue -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:14627</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L14627)

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>body_part</code> | <code>GameId</code> | GameId&lt;body_part&gt; |
| <code>requested</code> | <code>integer</code> | none |
| <code>before</code> | <code>integer</code> | none |
| <code>after</code> | <code>integer</code> | none |
| <code>maximum</code> | <code>integer</code> | none |
| <code>healed</code> | <code>integer</code> | none |

### CcbHealthDeltas

<!-- ccb-lua-class:CcbHealthDeltas -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:17110</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L17110)

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>lifestyle?</code> | <code>integer</code> | Native lifestyle delta within -200..200. |
| <code>daily_health?</code> | <code>integer</code> | Daily health delta within -200..200; requires daily_health_cap. |
| <code>daily_health_cap?</code> | <code>integer</code> | Native daily health cap within -200..200; requires daily_health. |
| <code>health_tally?</code> | <code>integer</code> | Native health tally delta within -1000000..1000000. |

### CcbHooksNative

<!-- ccb-lua-class:CcbHooksNative -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:22017</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L22017)

**Methods and Functions (22):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:CcbHooksNative.call_by_id --><code>CcbHooksNative.call_by_id(id, p, caller_chain)</code> | <code>id</code>: <code>string</code><br><code>p</code>: <code>table&lt;string, any&gt;</code><br><code>caller_chain?</code>: <code>string[]</code> | <code>...</code> | none |
| <!-- ccb-lua-function:CcbHooksNative.call_slot --><code>CcbHooksNative.call_slot(slot_id, p, caller_chain)</code> | <code>slot_id</code>: <code>integer</code><br><code>p</code>: <code>table&lt;string, any&gt;</code><br><code>caller_chain?</code>: <code>string[]</code> | <code>...</code> | none |
| <!-- ccb-lua-function:CcbHooksNative.emit_by_id --><code>CcbHooksNative.emit_by_id(id, p, caller_chain)</code> | <code>id</code>: <code>string</code><br><code>p</code>: <code>table&lt;string, any&gt;</code><br><code>caller_chain?</code>: <code>string[]</code> | <code>nil</code> | none |
| <!-- ccb-lua-function:CcbHooksNative.emit_slot --><code>CcbHooksNative.emit_slot(slot_id, p, caller_chain)</code> | <code>slot_id</code>: <code>integer</code><br><code>p</code>: <code>table&lt;string, any&gt;</code><br><code>caller_chain?</code>: <code>string[]</code> | <code>nil</code> | none |
| <!-- ccb-lua-function:CcbHooksNative.eval_when_by_id --><code>CcbHooksNative.eval_when_by_id(id, p, caller_chain)</code> | <code>id</code>: <code>string</code><br><code>p</code>: <code>table&lt;string, any&gt;</code><br><code>caller_chain?</code>: <code>string[]</code> | <code>any</code> | none |
| <!-- ccb-lua-function:CcbHooksNative.eval_when_slot --><code>CcbHooksNative.eval_when_slot(slot_id, p, caller_chain)</code> | <code>slot_id</code>: <code>integer</code><br><code>p</code>: <code>table&lt;string, any&gt;</code><br><code>caller_chain?</code>: <code>string[]</code> | <code>any</code> | none |
| <!-- ccb-lua-function:CcbHooksNative.is_dev_mode --><code>CcbHooksNative.is_dev_mode()</code> | none | <code>boolean</code> | none |
| <!-- ccb-lua-function:CcbHooksNative.is_frozen --><code>CcbHooksNative.is_frozen()</code> | none | <code>boolean</code> | none |
| <!-- ccb-lua-function:CcbHooksNative.max_depth --><code>CcbHooksNative.max_depth()</code> | none | <code>integer</code> | none |
| <!-- ccb-lua-function:CcbHooksNative.normalize_prefix --><code>CcbHooksNative.normalize_prefix(mod_id)</code> | <code>mod_id</code>: <code>string</code> | <code>string</code> | none |
| <!-- ccb-lua-function:CcbHooksNative.query_by_id --><code>CcbHooksNative.query_by_id(id, p, caller_chain)</code> | <code>id</code>: <code>string</code><br><code>p</code>: <code>table&lt;string, any&gt;</code><br><code>caller_chain?</code>: <code>string[]</code> | <code>...</code> | none |
| <!-- ccb-lua-function:CcbHooksNative.query_slot --><code>CcbHooksNative.query_slot(slot_id, p, caller_chain)</code> | <code>slot_id</code>: <code>integer</code><br><code>p</code>: <code>table&lt;string, any&gt;</code><br><code>caller_chain?</code>: <code>string[]</code> | <code>...</code> | none |
| <!-- ccb-lua-function:CcbHooksNative.register_character_recurring --><code>CcbHooksNative.register_character_recurring(opts)</code> | <code>opts</code>: <code>CcbNativeHookCharacterRecurringSpec</code> | <code>nil</code> | none |
| <!-- ccb-lua-function:CcbHooksNative.register_define --><code>CcbHooksNative.register_define(spec)</code> | <code>spec</code>: <code>CcbNativeHookDefineSpec</code> | <code>nil</code> | none |
| <!-- ccb-lua-function:CcbHooksNative.register_on --><code>CcbHooksNative.register_on(id, fn)</code> | <code>id</code>: <code>string</code><br><code>fn</code>: <code>fun(p: table&lt;string, any&gt;)</code> | <code>nil</code> | none |
| <!-- ccb-lua-function:CcbHooksNative.register_override --><code>CcbHooksNative.register_override(id, spec)</code> | <code>id</code>: <code>string</code><br><code>spec</code>: <code>CcbNativeHookOverrideSpec</code> | <code>nil</code> | none |
| <!-- ccb-lua-function:CcbHooksNative.register_wrap --><code>CcbHooksNative.register_wrap(id, fn)</code> | <code>id</code>: <code>string</code><br><code>fn</code>: <code>fun(next_fn: fun(p: table&lt;string, any&gt;): ..., p: table&lt;string, any&gt;): ...</code> | <code>nil</code> | none |
| <!-- ccb-lua-function:CcbHooksNative.schedule_hook_task --><code>CcbHooksNative.schedule_hook_task(turns, hook_id, args, opts)</code> | <code>turns</code>: <code>integer</code><br><code>hook_id</code>: <code>string</code><br><code>args?</code>: <code>table&lt;string, any&gt;</code><br><code>opts?</code>: <code>CcbNativeHookScheduleOpts</code> | <code>integer</code> | none |
| <!-- ccb-lua-function:CcbHooksNative.set_entry_depth_sink --><code>CcbHooksNative.set_entry_depth_sink(sink)</code> | <code>sink</code>: <code>fun(depth: integer, chain?: string[])</code> | <code>nil</code> | none |
| <!-- ccb-lua-function:CcbHooksNative.slot_of --><code>CcbHooksNative.slot_of(id)</code> | <code>id</code>: <code>string</code> | <code>integer&#124;nil</code> | none |
| <!-- ccb-lua-function:CcbHooksNative.throw_depth_error --><code>CcbHooksNative.throw_depth_error(chain, overflow_hook)</code> | <code>chain</code>: <code>string[]&#124;string</code><br><code>overflow_hook?</code>: <code>string</code> | <code>nil</code> | none |
| <!-- ccb-lua-function:CcbHooksNative.with_purity --><code>CcbHooksNative.with_purity(fn)</code> | <code>fn</code>: <code>fun(): ...</code> | <code>...</code> | none |

### CcbHordeAlertResult

<!-- ccb-lua-class:CcbHordeAlertResult -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:15985</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L15985)

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>status</code> | <code>&quot;committed&quot;</code> | Status of the single-entity commit. |
| <code>before</code> | <code>CcbHordeEntitySnapshot</code> | Detached pre-commit snapshot. |
| <code>after</code> | <code>CcbHordeEntitySnapshot</code> | Detached post-commit snapshot; the token remains valid. |

### CcbHordeDefinition

<!-- ccb-lua-class:CcbHordeDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:16057</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L16057)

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
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:16028</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L16028)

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
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:16041</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L16041)

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>items</code> | <code>CcbHordeDefinitionEntry[]</code> | Detached horde definition entries. |
| <code>total</code> | <code>integer</code> | none |
| <code>offset</code> | <code>integer</code> | none |
| <code>limit</code> | <code>integer</code> | none |
| <code>returned</code> | <code>integer</code> | none |
| <code>has_more</code> | <code>boolean</code> | none |

### CcbHordeDefinitionPage

<!-- ccb-lua-class:CcbHordeDefinitionPage -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:16049</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L16049)

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>items</code> | <code>CcbHordeDefinitionSummary[]</code> | Detached horde definitions. |
| <code>offset</code> | <code>integer</code> | none |
| <code>limit</code> | <code>integer</code> | none |
| <code>total</code> | <code>integer</code> | none |
| <code>returned</code> | <code>integer</code> | none |
| <code>has_more</code> | <code>boolean</code> | none |

### CcbHordeDefinitionSummary

<!-- ccb-lua-class:CcbHordeDefinitionSummary -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:16014</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L16014)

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
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:15990</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L15990) · **Inherits:** [<code>CcbHordeEntitySnapshot</code>](#ccbhordeentitysnapshot)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>status</code> | <code>&quot;committed&quot;</code> | Status of the single-entity creation commit. |

### CcbHordeEntityPage

<!-- ccb-lua-class:CcbHordeEntityPage -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:15916</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L15916)

**Fields (11):**

| Field | Type | Description |
| --- | --- | --- |
| <code>items</code> | <code>CcbHordeEntitySnapshot[]</code> | Detached entity snapshots. |
| <code>total</code> | <code>integer</code> | none |
| <code>offset</code> | <code>integer</code> | none |
| <code>limit</code> | <code>integer</code> | none |
| <code>returned</code> | <code>integer</code> | none |
| <code>has_more</code> | <code>boolean</code> | none |
| <code>radius</code> | <code>integer</code> | Effective query radius. |
| <code>radius_z</code> | <code>integer</code> | Effective vertical query radius. |
| <code>existing_overmaps</code> | <code>integer</code> | Number of existing overmaps inspected. |
| <code>existing_only</code> | <code>boolean</code> | Always true for this bounded API. |
| <code>flavors</code> | <code>integer</code> | Effective native flavor mask. |

### CcbHordeEntityQueryOptions

<!-- ccb-lua-class:CcbHordeEntityQueryOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:15871</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L15871) · **Inherits:** [<code>CcbHordePageOptions</code>](#ccbhordepageoptions)

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>radius?</code> | <code>integer</code> | Absolute OMT query radius from 0 through CcbHordeLimits.maximum_radius. |
| <code>radius_z?</code> | <code>integer</code> | Absolute vertical query radius from 0 through CcbHordeLimits.maximum_radius_z. |
| <code>flavors?</code> | <code>string[]</code> | Dense one-based flavor names. |
| <code>monster?</code> | <code>GameId</code> | GameId&lt;monster&gt; filter. |

### CcbHordeEntityRemoveResult

<!-- ccb-lua-class:CcbHordeEntityRemoveResult -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:16001</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L16001) · **Inherits:** [<code>CcbHordeEntitySnapshot</code>](#ccbhordeentitysnapshot)

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>status</code> | <code>&quot;committed&quot;</code> | Status of the single removal commit. |
| <code>removed</code> | <code>boolean</code> | Always true when returned as a successful value; the token is stale afterward. |

### CcbHordeEntitySnapshot

<!-- ccb-lua-class:CcbHordeEntitySnapshot -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:15902</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L15902)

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
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:15998</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L15998) · **Inherits:** [<code>CcbHordeLegacyGroupSnapshot</code>](#ccbhordelegacygroupsnapshot)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>status</code> | <code>&quot;committed&quot;</code> | Status of the single-group creation commit. |

### CcbHordeLegacyGroupOptions

<!-- ccb-lua-class:CcbHordeLegacyGroupOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:15882</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L15882)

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
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:15959</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L15959)

**Fields (11):**

| Field | Type | Description |
| --- | --- | --- |
| <code>items</code> | <code>CcbHordeLegacyGroupSnapshot[]</code> | Detached legacy-group snapshots. |
| <code>offset</code> | <code>integer</code> | none |
| <code>limit</code> | <code>integer</code> | none |
| <code>total</code> | <code>integer</code> | none |
| <code>returned</code> | <code>integer</code> | none |
| <code>has_more</code> | <code>boolean</code> | none |
| <code>radius</code> | <code>integer</code> | Effective query radius. |
| <code>radius_z</code> | <code>integer</code> | Effective vertical query radius. |
| <code>horde_only</code> | <code>boolean</code> | Effective horde-only filter. |
| <code>existing_overmaps</code> | <code>integer</code> | Number of existing overmaps inspected. |
| <code>existing_only</code> | <code>boolean</code> | Always true for this bounded API. |

### CcbHordeLegacyGroupRemoveResult

<!-- ccb-lua-class:CcbHordeLegacyGroupRemoveResult -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:16010</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L16010) · **Inherits:** [<code>CcbHordeLegacyGroupSnapshot</code>](#ccbhordelegacygroupsnapshot)

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>status</code> | <code>&quot;committed&quot;</code> | Status of the single removal commit. |
| <code>removed</code> | <code>boolean</code> | Always true when returned as a successful value; the token is stale afterward. |

### CcbHordeLegacyGroupSnapshot

<!-- ccb-lua-class:CcbHordeLegacyGroupSnapshot -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:15941</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L15941)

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
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:15893</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L15893)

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
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:15993</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L15993)

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>status</code> | <code>&quot;committed&quot;</code> | Status of the single-group commit. |
| <code>before</code> | <code>CcbHordeLegacyGroupSnapshot</code> | Detached pre-commit snapshot. |
| <code>after</code> | <code>CcbHordeLegacyGroupSnapshot</code> | Detached post-commit snapshot; the token remains valid. |

### CcbHordeLegacyMonsterPage

<!-- ccb-lua-class:CcbHordeLegacyMonsterPage -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:15934</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L15934)

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>items</code> | <code>CcbHordeLegacyMonsterSnapshot[]</code> | Detached tracked-monster snapshots. |
| <code>total</code> | <code>integer</code> | Total tracked monsters. |
| <code>limit</code> | <code>integer</code> | Fixed native safety limit. |
| <code>returned</code> | <code>integer</code> | none |
| <code>truncated</code> | <code>boolean</code> | True when the tracked-monster list exceeded the limit. |

### CcbHordeLegacyMonsterSnapshot

<!-- ccb-lua-class:CcbHordeLegacyMonsterSnapshot -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:15929</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L15929)

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>GameId</code> | GameId&lt;monster&gt; identity. |
| <code>name</code> | <code>string</code> | Detached monster name. |
| <code>position</code> | <code>TripointCoord</code> | Absolute map-square position. |

### CcbHordeLegacyQueryOptions

<!-- ccb-lua-class:CcbHordeLegacyQueryOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:15877</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L15877) · **Inherits:** [<code>CcbHordePageOptions</code>](#ccbhordepageoptions)

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>radius?</code> | <code>integer</code> | Absolute OMT query radius from 0 through CcbHordeLimits.maximum_radius. |
| <code>radius_z?</code> | <code>integer</code> | Absolute vertical query radius from 0 through CcbHordeLimits.maximum_radius_z. |
| <code>horde_only?</code> | <code>boolean</code> | Restrict results to legacy groups marked as hordes. |

### CcbHordeLimits

<!-- ccb-lua-class:CcbHordeLimits -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:15834</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L15834)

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
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:16068</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L16068)

**Fields (8):**

| Field | Type | Description |
| --- | --- | --- |
| <code>items</code> | <code>GameId[]</code> | GameId&lt;monster&gt; identities. |
| <code>group</code> | <code>GameId</code> | GameId&lt;monster_group&gt; Horde definition identity. |
| <code>recursive</code> | <code>boolean</code> | Whether recursively referenced groups were included. |
| <code>offset</code> | <code>integer</code> | none |
| <code>limit</code> | <code>integer</code> | none |
| <code>total</code> | <code>integer</code> | none |
| <code>returned</code> | <code>integer</code> | none |
| <code>has_more</code> | <code>boolean</code> | none |

### CcbHordeMonsterQuery

<!-- ccb-lua-class:CcbHordeMonsterQuery -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:16093</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L16093) · **Inherits:** [<code>CcbHordePageOptions</code>](#ccbhordepageoptions)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>order?</code> | <code>&quot;id&quot;&#124;&quot;native&quot;</code> | Default id sorts and deduplicates; native retains original order and duplicate occurrences. |

### CcbHordePageOptions

<!-- ccb-lua-class:CcbHordePageOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:15867</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L15867)

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | Non-negative bounded page offset. |
| <code>limit?</code> | <code>integer</code> | Page size, capped by CcbHordeLimits.maximum_limit. |

### CcbHordeSignalResult

<!-- ccb-lua-class:CcbHordeSignalResult -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:16005</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L16005)

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>status</code> | <code>&quot;broadcast&quot;</code> | Status of the completed signal broadcast. |
| <code>center</code> | <code>TripointCoord</code> | Absolute map-square origin after native submap normalization. |
| <code>signal_power</code> | <code>integer</code> | Broadcast signal power. |

### CcbHordeStringPage

<!-- ccb-lua-class:CcbHordeStringPage -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:16021</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L16021)

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>items</code> | <code>string[]</code> | Detached strings. |
| <code>total</code> | <code>integer</code> | none |
| <code>limit</code> | <code>integer</code> | none |
| <code>returned</code> | <code>integer</code> | none |
| <code>truncated</code> | <code>boolean</code> | none |

### CcbHordeSummary

<!-- ccb-lua-class:CcbHordeSummary -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:15972</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L15972)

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
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:16078</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L16078)

**Methods and Functions (17):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:CcbHordesApi.alert_entity --><code>CcbHordesApi.alert_entity(token, destination, intensity)</code> | <code>token</code>: <code>HordeEntityToken</code> — Exact generation-bound entity token.<br><code>destination</code>: <code>TripointCoord</code> — Absolute map-square destination.<br><code>intensity</code>: <code>integer</code> — Tracking intensity from 0 through CcbHordeLimits.maximum_tracking_intensity. | <code>CcbResult</code> — result `value` is a CcbHordeAlertResult; the token remains valid after commit. | none |
| <!-- ccb-lua-function:CcbHordesApi.broadcast_signal --><code>CcbHordesApi.broadcast_signal(center, signal_power)</code> | <code>center</code>: <code>TripointCoord</code> — Absolute map-square signal source; native behavior normalizes through absolute submap coordinates.<br><code>signal_power</code>: <code>integer</code> — Signal power from 0 through CcbHordeLimits.maximum_signal_power. | <code>CcbResult</code> — result `value` is a CcbHordeSignalResult. | none |
| <!-- ccb-lua-function:CcbHordesApi.contains --><code>CcbHordesApi.contains(group, monster)</code> | <code>group</code>: <code>GameId</code> — GameId&lt;monster_group&gt; Horde definition identity.<br><code>monster</code>: <code>GameId</code> — GameId&lt;monster&gt; Monster identity. | <code>boolean</code> | none |
| <!-- ccb-lua-function:CcbHordesApi.definition --><code>CcbHordesApi.definition(id, options)</code> | <code>id</code>: <code>GameId</code> — GameId&lt;monster_group&gt; Horde definition identity.<br><code>options?</code>: <code>CcbHordePageOptions</code> | <code>CcbHordeDefinition</code> | none |
| <!-- ccb-lua-function:CcbHordesApi.definitions --><code>CcbHordesApi.definitions(options)</code> | <code>options?</code>: <code>CcbHordePageOptions</code> | <code>CcbHordeDefinitionPage</code> | none |
| <!-- ccb-lua-function:CcbHordesApi.entities --><code>CcbHordesApi.entities(center, options)</code> | <code>center</code>: <code>TripointCoord</code> — Absolute OMT query center.<br><code>options?</code>: <code>CcbHordeEntityQueryOptions</code> | <code>CcbHordeEntityPage</code> | none |
| <!-- ccb-lua-function:CcbHordesApi.entity --><code>CcbHordesApi.entity(token)</code> | <code>token</code>: <code>HordeEntityToken</code> — Exact generation-bound entity token. | <code>CcbResult</code> — result `value` is a CcbHordeEntitySnapshot. | none |
| <!-- ccb-lua-function:CcbHordesApi.legacy_group --><code>CcbHordesApi.legacy_group(token)</code> | <code>token</code>: <code>LegacyHordeToken</code> — Exact generation-bound legacy-group token. | <code>CcbResult</code> — result `value` is a CcbHordeLegacyGroupSnapshot. | none |
| <!-- ccb-lua-function:CcbHordesApi.legacy_groups --><code>CcbHordesApi.legacy_groups(center, options)</code> | <code>center</code>: <code>TripointCoord</code> — Absolute OMT query center.<br><code>options?</code>: <code>CcbHordeLegacyQueryOptions</code> | <code>CcbHordeLegacyGroupPage</code> | none |
| <!-- ccb-lua-function:CcbHordesApi.limits --><code>CcbHordesApi.limits()</code> | none | <code>CcbHordeLimits</code> | none |
| <!-- ccb-lua-function:CcbHordesApi.monsters --><code>CcbHordesApi.monsters(id, recursive, options)</code> | <code>id</code>: <code>GameId</code> — GameId&lt;monster_group&gt; Horde definition identity.<br><code>recursive?</code>: <code>boolean</code> — Include recursively referenced groups.<br><code>options?</code>: <code>CcbHordeMonsterQuery</code> | <code>CcbHordeMonsterPage</code> | none |
| <!-- ccb-lua-function:CcbHordesApi.remove_entity --><code>CcbHordesApi.remove_entity(token)</code> | <code>token</code>: <code>HordeEntityToken</code> — Exact generation-bound entity token. | <code>CcbResult</code> — result `value` is a CcbHordeEntityRemoveResult; the token is stale after commit. | none |
| <!-- ccb-lua-function:CcbHordesApi.remove_legacy_group --><code>CcbHordesApi.remove_legacy_group(token)</code> | <code>token</code>: <code>LegacyHordeToken</code> — Exact generation-bound legacy-group token. | <code>CcbResult</code> — result `value` is a CcbHordeLegacyGroupRemoveResult; the token is stale after commit. | none |
| <!-- ccb-lua-function:CcbHordesApi.spawn_entity --><code>CcbHordesApi.spawn_entity(position, monster)</code> | <code>position</code>: <code>TripointCoord</code> — Absolute map-square insertion position.<br><code>monster</code>: <code>GameId</code> — GameId&lt;monster&gt; to create. | <code>CcbResult</code> — result `value` is a CcbHordeEntityCreateResult; the returned token is valid. | none |
| <!-- ccb-lua-function:CcbHordesApi.spawn_legacy_group --><code>CcbHordesApi.spawn_legacy_group(options)</code> | <code>options</code>: <code>CcbHordeLegacyGroupOptions</code> | <code>CcbResult</code> — result `value` is a CcbHordeLegacyGroupCreateResult; the returned token is valid. | none |
| <!-- ccb-lua-function:CcbHordesApi.summary --><code>CcbHordesApi.summary(position)</code> | <code>position</code>: <code>TripointCoord</code> — Absolute OMT query center. | <code>CcbHordeSummary</code> | none |
| <!-- ccb-lua-function:CcbHordesApi.update_legacy_group --><code>CcbHordesApi.update_legacy_group(token, options)</code> | <code>token</code>: <code>LegacyHordeToken</code> — Exact generation-bound legacy-group token.<br><code>options</code>: <code>CcbHordeLegacyGroupUpdateOptions</code> | <code>CcbResult</code> — result `value` is a CcbHordeLegacyGroupUpdateResult; the token remains valid after commit. | none |

### CcbInventoryApi

<!-- ccb-lua-class:CcbInventoryApi -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:17491</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L17491)

**Methods and Functions (34):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:CcbInventoryApi.carried_items --><code>CcbInventoryApi.carried_items(character)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character. | <code>CcbResult</code> — result `value` is a dense array of exact item handles. | Return the Character's complete native inventory selection in traversal order. Includes the physical wielded item, worn items, and their nested contents. |
| <!-- ccb-lua-function:CcbInventoryApi.category_count --><code>CcbInventoryApi.category_count(character, category)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character handle.<br><code>category</code>: <code>GameId</code> — GameId&lt;item_category&gt; | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbInventoryApi.choose --><code>CcbInventoryApi.choose(character, candidates, title)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character handle.<br><code>candidates</code>: <code>GameHandle[]</code> — Exact item handles belonging to character.<br><code>title?</code>: <code>string</code> | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbInventoryApi.choose_many --><code>CcbInventoryApi.choose_many(character, candidates, title)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character handle.<br><code>candidates</code>: <code>GameHandle[]</code> — Exact item handles belonging to character.<br><code>title?</code>: <code>string</code> | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbInventoryApi.choose_many_map --><code>CcbInventoryApi.choose_many_map(character, candidates, options)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character handle.<br><code>candidates</code>: <code>GameHandle[]</code> — Exact map item handles.<br><code>options?</code>: <code>CcbInventoryChoiceOptions</code> | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbInventoryApi.choose_map --><code>CcbInventoryApi.choose_map(character, candidates, options)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character handle.<br><code>candidates</code>: <code>GameHandle[]</code> — Exact map item handles.<br><code>options?</code>: <code>CcbInventoryChoiceOptions</code> | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbInventoryApi.consume --><code>CcbInventoryApi.consume(character, item_type, count, charges)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character handle.<br><code>item_type</code>: <code>GameId</code> — GameId&lt;item&gt;<br><code>count?</code>: <code>integer</code><br><code>charges?</code>: <code>integer</code> | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbInventoryApi.consume_by_type --><code>CcbInventoryApi.consume_by_type(character, item_type, count, charges)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character handle.<br><code>item_type</code>: <code>GameId</code> — GameId&lt;item&gt; whose type is consumed.<br><code>count</code>: <code>integer</code> — Native signed-int item count; negative and zero values retain native behavior.<br><code>charges</code>: <code>integer</code> — Native signed-int charge count; matching charges may come from tools. | <code>CcbResult</code> — result `value` is a CcbInventoryConsumeByTypeResult. | Uses the native Character search, including tool charges. Unknown IDs follow the native undefined-item and missing-popup path. Insufficient charges can still fall through to the amount branch; an unmatched request opens the native missing-item popup. |
| <!-- ccb-lua-function:CcbInventoryApi.consume_dialogue_sum --><code>CcbInventoryApi.consume_dialogue_sum(alpha, beta, participant, entries)</code> | <code>alpha</code>: <code>GameHandle&#124;nil</code> — Exact live dialogue alpha Character, when proven by the caller.<br><code>beta</code>: <code>GameHandle&#124;nil</code> — Exact live dialogue beta Character, when proven by the caller.<br><code>participant</code>: <code>CcbInventoryDialogueParticipant</code> — Native role requested by the effect.<br><code>entries</code>: <code>CcbInventoryConsumeSumEntry[]</code> — Ordered dense weighted item rows. | <code>CcbResult</code> | Apply native u_consume_item_sum/npc_consume_item_sum inventory mutations to the selected Character. Scans owned recursive inventory, nearby map items, and loaded vehicle cargo as one unordered candidate set. Rows are processed in order with shared fractional coverage. Whole-item removal spills contents; charge stacks may be decremented in place. Mutation is incremental and has no rollback. Accepts an empty array or up to 128 dense rows with finite positive amounts <= 1000000000. Unknown item IDs are native no-match values. When the requested alpha/beta participant is absent, use the other provided participant, matching mutable dialogue::actor fallback. Native debug logging for the missing-beta fallback is not reproduced. |
| <!-- ccb-lua-function:CcbInventoryApi.consume_sum --><code>CcbInventoryApi.consume_sum(character, entries)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character handle.<br><code>entries</code>: <code>table</code> | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbInventoryApi.contains --><code>CcbInventoryApi.contains(character, item)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character.<br><code>item</code>: <code>GameHandle</code> — Exact live Item; stale identities return the normal handle error. | <code>CcbResult</code> — result value is the native Character::has_item result. | Query ownership of this exact item instance, including nested, worn and wielded items. |
| <!-- ccb-lua-function:CcbInventoryApi.give --><code>CcbInventoryApi.give(character, item_type, quantity, options)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character handle.<br><code>item_type</code>: <code>GameId</code> — GameId&lt;item&gt;<br><code>quantity</code>: <code>integer</code><br><code>options?</code>: <code>CcbInventoryGiveOptions</code> | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbInventoryApi.give_group --><code>CcbInventoryApi.give_group(character, group, options)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character handle.<br><code>group</code>: <code>GameId</code> — GameId&lt;item_group&gt;<br><code>options?</code>: <code>CcbInventoryGiveOptions</code> | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbInventoryApi.hand_in --><code>CcbInventoryApi.hand_in(character, recipient, item_type, count, charges)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character handle.<br><code>recipient</code>: <code>GameHandle</code> — Exact live Character handle.<br><code>item_type</code>: <code>GameId</code> — GameId&lt;item&gt;<br><code>count?</code>: <code>integer</code><br><code>charges?</code>: <code>integer</code> | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbInventoryApi.has_item_flag --><code>CcbInventoryApi.has_item_flag(character, flag)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character handle.<br><code>flag</code>: <code>GameId</code> — GameId&lt;json_flag&gt; | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbInventoryApi.has_item_type_flag --><code>CcbInventoryApi.has_item_type_flag(character, flag)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character handle.<br><code>flag</code>: <code>GameId</code> — GameId&lt;json_flag&gt; | <code>CcbResult</code> | Test item type flags as native u_has_item_with_flag/npc_has_item_with_flag conditions do. This checks flags declared on item types, not per-instance flags. An unknown but well-formed flag ID keeps the native cache behavior. |
| <!-- ccb-lua-function:CcbInventoryApi.has_items --><code>CcbInventoryApi.has_items(character, item_type, count, charges)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character handle.<br><code>item_type</code>: <code>GameId</code> — Valid GameId&lt;item&gt; queried with native u_has_items/npc_has_items count and charge rules.<br><code>count</code>: <code>integer</code> — Non-negative requested item count, at most 1000000000.<br><code>charges</code>: <code>integer</code> — Non-negative requested charge count, at most 1000000000. | <code>CcbResult</code> — boolean native-style item requirement result. | none |
| <!-- ccb-lua-function:CcbInventoryApi.has_items_sum --><code>CcbInventoryApi.has_items_sum(character, entries)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character handle; counts its crafting inventory and all cargo of loaded vehicles owned by its faction.<br><code>entries</code>: <code>CcbInventorySumEntry[]</code> — Dense array of 1..128 weighted item entries. | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbInventoryApi.has_software --><code>CcbInventoryApi.has_software(character, software, minimum_charges, device)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character handle.<br><code>software</code>: <code>GameId</code> — GameId&lt;item&gt;<br><code>minimum_charges?</code>: <code>integer</code><br><code>device?</code>: <code>GameId</code> — GameId&lt;item&gt; | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbInventoryApi.has_stolen_from --><code>CcbInventoryApi.has_stolen_from(holder, owner)</code> | <code>holder</code>: <code>GameHandle</code> — Exact live Character whose inventory is searched.<br><code>owner</code>: <code>GameHandle</code> — Exact live Character compared with each item's old owner. | <code>CcbResult</code> — result `value` is a boolean. | Search the holder's native inventory dump and test each item with `item:is_old_owner(owner, true)`, matching the legacy stolen-item condition. An item with no old-owner faction therefore matches, as it does natively. |
| <!-- ccb-lua-function:CcbInventoryApi.has_type --><code>CcbInventoryApi.has_type(character, item_type)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character handle.<br><code>item_type</code>: <code>GameId</code> — GameId&lt;item&gt;. | <code>CcbResult</code> — result value is true when the Character has the item type. | Check for a carried instance or a positive native charge count of this item type. |
| <!-- ccb-lua-function:CcbInventoryApi.has_worn_flag --><code>CcbInventoryApi.has_worn_flag(character, flag, body_part)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character handle.<br><code>flag</code>: <code>GameId</code> — GameId&lt;json_flag&gt;<br><code>body_part?</code>: <code>GameId</code> — GameId&lt;body_part&gt; | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbInventoryApi.is_wearing --><code>CcbInventoryApi.is_wearing(character, item_type)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character handle.<br><code>item_type</code>: <code>GameId</code> — GameId&lt;item&gt; | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbInventoryApi.item_radiation --><code>CcbInventoryApi.item_radiation(character, flag, aggregate)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character handle.<br><code>flag</code>: <code>GameId</code> — GameId&lt;json_flag&gt;<br><code>aggregate?</code>: <code>&#x27;first&#x27;&#124;&#x27;last&#x27;&#124;&#x27;min&#x27;&#124;&#x27;max&#x27;&#124;&#x27;sum&#x27;&#124;&#x27;average&#x27;</code> | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbInventoryApi.items_of_type --><code>CcbInventoryApi.items_of_type(character, item_type, shuffle)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character.<br><code>item_type</code>: <code>GameId</code> — GameId&lt;item&gt;.<br><code>shuffle?</code>: <code>boolean</code> — Shuffle the matches with the native shared game RNG inside a writable callback. | <code>CcbResult</code> — result value is a dense array of live item handles. | Capture all exact matches in native carried-item order, including wielded, worn and nested items. |
| <!-- ccb-lua-function:CcbInventoryApi.items_with_flag --><code>CcbInventoryApi.items_with_flag(character, flag)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character.<br><code>flag</code>: <code>GameId</code> — GameId&lt;json_flag&gt;. | <code>CcbResult</code> — result value is a dense array of live item handles. | Capture all carried items with the effective native flag, in native traversal order. |
| <!-- ccb-lua-function:CcbInventoryApi.receive_group --><code>CcbInventoryApi.receive_group(character, group, options)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character.<br><code>group</code>: <code>GameId</code> — GameId&lt;item_group&gt;.<br><code>options?</code>: <code>CcbInventoryReceiptOptions</code> | <code>CcbResult</code> — result value contains id, attempted_instances and accepted_instances. Uses native group generation and drop fallback. | none |
| <!-- ccb-lua-function:CcbInventoryApi.receive_item --><code>CcbInventoryApi.receive_item(character, item_type, quantity, options)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character.<br><code>item_type</code>: <code>GameId</code> — GameId&lt;item&gt;.<br><code>quantity</code>: <code>integer</code> — Native signed-int quantity, including zero and negative values.<br><code>options?</code>: <code>CcbInventoryReceiptOptions</code> | <code>CcbResult</code> — result value contains id, name, attempted_instances and accepted_instances. Name is the native display text of the prepared item or container. | Deliver native-default items through native i_add_or_drop, including drop fallback. Preserves default ammunition and PRESERVE_SPAWN_LOC; charge-counted items use quantity as their charges. |
| <!-- ccb-lua-function:CcbInventoryApi.remove_type --><code>CcbInventoryApi.remove_type(character, item_type)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character handle.<br><code>item_type</code>: <code>GameId</code> — GameId&lt;item&gt; | <code>CcbResult</code> — result `value` contains the item id and matching-item removal count. | Removes matching items from inventory, worn equipment, wielded item, and nested contents. |
| <!-- ccb-lua-function:CcbInventoryApi.resources --><code>CcbInventoryApi.resources(character, item_type, quantity)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character handle.<br><code>item_type</code>: <code>GameId</code> — GameId&lt;item&gt;<br><code>quantity</code>: <code>integer</code> | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbInventoryApi.transfer_by_type --><code>CcbInventoryApi.transfer_by_type(character, recipient, item_type, count)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character inventory source.<br><code>recipient</code>: <code>GameHandle</code> — Exact live Character recipient; transferred fragments receive this Character's faction as owner.<br><code>item_type</code>: <code>GameId</code> — GameId&lt;item&gt;<br><code>count</code>: <code>integer</code> — Positive quantity within 1..1000000000; charge-counted items transfer matching charges first, then native item-count fallback. | <code>CcbResult</code> — result `value` is a CcbInventoryTransferByTypeResult. An insufficient-stock request is a successful service call with `matched = false` and no inventory mutation. | none |
| <!-- ccb-lua-function:CcbInventoryApi.weapon_state --><code>CcbInventoryApi.weapon_state(character)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character handle. | <code>CcbResult</code> — result `value` is a detached CcbInventoryWeaponState. | Read native weapon state without changing equipment. `can_stow` is false when the Character has no selected wielded weapon. |
| <!-- ccb-lua-function:CcbInventoryApi.wielded_matches --><code>CcbInventoryApi.wielded_matches(character, criterion)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character handle.<br><code>criterion</code>: <code>GameId</code> — A json_flag, weapon_category, skill, ammunition, or material. Material matches a positive native material portion. | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbInventoryApi.worn_items --><code>CcbInventoryApi.worn_items(character)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character. | <code>CcbResult</code> — result value is a dense array of live item handles. | Capture all directly worn items in native carried-item order. |

### CcbInventoryChoiceOptions

<!-- ccb-lua-class:CcbInventoryChoiceOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:476</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L476)

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>title?</code> | <code>string</code> | none |
| <code>allow_cancel?</code> | <code>boolean</code> | none |

### CcbInventoryConsumeByTypeResult

<!-- ccb-lua-class:CcbInventoryConsumeByTypeResult -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:17678</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L17678)

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>GameId</code> | GameId&lt;item&gt; that was requested. |
| <code>count</code> | <code>integer</code> | Effective native item count after count-by-charges conversion. |
| <code>charges</code> | <code>integer</code> | Effective native charge count after count-by-charges conversion. |
| <code>matched</code> | <code>boolean</code> | Whether the native amount-or-charge branch matched; zero-count requests can match without changing items. |

### CcbInventoryConsumeSumEntry

<!-- ccb-lua-class:CcbInventoryConsumeSumEntry -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:17494</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L17494)

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>item</code> | <code>GameId</code> | GameId&lt;item&gt; Static item type ID. Unknown IDs are accepted and match no items, as in native itype_id lookup. |
| <code>amount</code> | <code>number</code> | Finite positive value no greater than 1000000000. |

### CcbInventoryGiveOptions

<!-- ccb-lua-class:CcbInventoryGiveOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:480</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L480)

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>birthday?</code> | <code>TimePoint</code> | none |
| <code>charges?</code> | <code>integer</code> | none |

### CcbInventoryReceiptOptions

<!-- ccb-lua-class:CcbInventoryReceiptOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:17654</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L17654)

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>force_equip?</code> | <code>boolean</code> | Use native wear/wield/inventory fallback; defaults to false. This native dispatch has no success return and counts as an accepted attempt after dispatch. |
| <code>container?</code> | <code>GameId</code> | For receive_item, create one container of this item type and attempt to fill it with the requested charges before delivery. |

### CcbInventorySumEntry

<!-- ccb-lua-class:CcbInventorySumEntry -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:17583</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L17583)

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>item</code> | <code>GameId</code> | GameId&lt;item&gt; queried by native item type id. |
| <code>amount</code> | <code>number</code> | Finite desired quantity in (0, 1000000000]. |

### CcbInventoryTransferByTypeResult

<!-- ccb-lua-class:CcbInventoryTransferByTypeResult -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:17702</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L17702)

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
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:17507</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L17507)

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
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:22119</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L22119)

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
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:17271</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L17271)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>target</code> | <code>TripointCoord</code> | Required explicit absolute map-square target; no current-tile fallback. |

### CcbItemActivationResult

<!-- ccb-lua-class:CcbItemActivationResult -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:17274</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L17274)

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>accepted</code> | <code>boolean</code> | none |
| <code>destroyed</code> | <code>boolean</code> | none |
| <code>stale</code> | <code>boolean</code> | True when the input handle no longer resolves. |
| <code>method</code> | <code>string</code> | none |
| <code>item?</code> | <code>table&lt;string, any&gt;</code> | Detached item snapshot when still live. |
| <code>handle?</code> | <code>GameHandle</code> | Replacement/current handle when still live. |

### CcbItemActivityResult

<!-- ccb-lua-class:CcbItemActivityResult -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:17282</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L17282)

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>quantity</code> | <code>integer</code> | none |
| <code>item_uid</code> | <code>integer</code> | Display-only UID; never used to resolve a handle. |
| <code>input_handle_retired</code> | <code>boolean</code> | The scheduled operation retires the input handle before it runs. |
| <code>activity</code> | <code>table&lt;string, any&gt;</code> | Detached activity snapshot. |

### CcbItemCategoriesApi

<!-- ccb-lua-class:CcbItemCategoriesApi -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:17330</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L17330)

**Methods and Functions (3):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:CcbItemCategoriesApi.set_spawn_rate --><code>CcbItemCategoriesApi.set_spawn_rate(id, rate)</code> | <code>id</code>: <code>GameId</code> — GameId&lt;item_category&gt; Existing native item category.<br><code>rate</code>: <code>number</code> — Finite multiplier in the inclusive range 0..1000000. | <code>CcbResult</code> — result `value` is a CcbItemCategorySpawnRateResult. | none |
| <!-- ccb-lua-function:CcbItemCategoriesApi.set_spawn_rates --><code>CcbItemCategoriesApi.set_spawn_rates(updates)</code> | <code>updates</code>: <code>CcbItemCategorySpawnRateOptions[]</code> — Dense one-based array of at most 256 unique category updates; all entries are validated before the commit. | <code>CcbResult</code> — result `value` is a CcbItemCategorySpawnRateBatchResult. | none |
| <!-- ccb-lua-function:CcbItemCategoriesApi.spawn_rate --><code>CcbItemCategoriesApi.spawn_rate(id)</code> | <code>id</code>: <code>GameId</code> — GameId&lt;item_category&gt; Existing native item category. | <code>CcbResult</code> — result `value` is the current runtime spawn-rate number. | none |

### CcbItemCategorySpawnRateBatchResult

<!-- ccb-lua-class:CcbItemCategorySpawnRateBatchResult -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:17326</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L17326)

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>items</code> | <code>CcbItemCategorySpawnRateResult[]</code> | Results in submitted order. |
| <code>count</code> | <code>integer</code> | Number of committed unique category updates. |

### CcbItemCategorySpawnRateOptions

<!-- ccb-lua-class:CcbItemCategorySpawnRateOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:17316</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L17316)

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>GameId</code> | GameId&lt;item_category&gt; Existing native item category. |
| <code>spawn_rate</code> | <code>number</code> | Finite multiplier in the inclusive range 0..1000000. |

### CcbItemCategorySpawnRateResult

<!-- ccb-lua-class:CcbItemCategorySpawnRateResult -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:17320</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L17320)

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>GameId</code> | GameId&lt;item_category&gt; Category whose runtime rate was changed. |
| <code>before</code> | <code>number</code> | Runtime spawn rate before the commit. |
| <code>after</code> | <code>number</code> | Runtime spawn rate after the commit. |
| <code>changed</code> | <code>boolean</code> | Whether the runtime spawn rate changed. |

### CcbItemFaultOptions

<!-- ccb-lua-class:CcbItemFaultOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:17309</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L17309)

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>force?</code> | <code>boolean</code> | none |
| <code>message?</code> | <code>boolean</code> | none |
| <code>holder?</code> | <code>GameHandle</code> | Exact Character handle owning the item; never inferred. |

### CcbItemHolder

<!-- ccb-lua-class:CcbItemHolder -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:17217</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L17217)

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
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:17208</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L17208)

**Fields (7):**

| Field | Type | Description |
| --- | --- | --- |
| <code>continuation_id</code> | <code>integer</code> | Opaque single-use cursor id; do not construct or reuse after consumption. |
| <code>holder</code> | <code>CcbItemHolder</code> | Root holder bound to this cursor. |
| <code>page_size</code> | <code>integer</code> | Bound page size. |
| <code>max_depth</code> | <code>integer</code> | Bound nested-container depth. |
| <code>recursive</code> | <code>boolean</code> | Whether nested contents are traversed. |
| <code>same_runtime_world_holder</code> | <code>boolean</code> | True; runtime, world, holder, options, and holder mutation must remain unchanged. |
| <code>reason</code> | <code>&#x27;page&#x27;&#124;&#x27;node_budget&#x27;</code> | none |

### CcbItemPageEntry

<!-- ccb-lua-class:CcbItemPageEntry -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:17227</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L17227)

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
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:17235</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L17235)

**Fields (11):**

| Field | Type | Description |
| --- | --- | --- |
| <code>items</code> | <code>CcbItemPageEntry[]</code> | Dense bounded page. |
| <code>holder</code> | <code>CcbItemHolder</code> | Explicit query root holder. |
| <code>page_size</code> | <code>integer</code> | Requested bounded page size. |
| <code>returned</code> | <code>integer</code> | Number of entries in this page. |
| <code>complete</code> | <code>boolean</code> | True only when traversal reached its natural end under the query bounds. |
| <code>truncated</code> | <code>boolean</code> | True when a page, node budget, max depth, cycle, repetition, or invalid pocket stopped traversal. |
| <code>stop_reason</code> | <code>&#x27;empty&#x27;&#124;&#x27;complete&#x27;&#124;&#x27;page&#x27;&#124;&#x27;node_budget&#x27;&#124;&#x27;max_depth&#x27;&#124;&#x27;cycle&#x27;&#124;&#x27;repeated_item&#x27;&#124;&#x27;invalid_pocket&#x27;&#124;&#x27;stale_cursor&#x27;</code> | none |
| <code>max_depth</code> | <code>integer</code> | Explicit maximum nested depth. |
| <code>recursive</code> | <code>boolean</code> | Whether nested contents were traversed. |
| <code>continuation?</code> | <code>CcbItemPageContinuation</code> | Single-use continuation when traversal can safely resume. |
| <code>next?</code> | <code>CcbItemPageContinuation</code> | Alias of continuation for callers that use next cursors. |

### CcbItemRelocationValue

<!-- ccb-lua-class:CcbItemRelocationValue -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:15378</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L15378)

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
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:17298</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L17298)

**Fields (9):**

| Field | Type | Description |
| --- | --- | --- |
| <code>accepted</code> | <code>boolean</code> | True only after destination insertion and exact source removal/charge mutation commit. |
| <code>changed</code> | <code>boolean</code> | none |
| <code>quantity</code> | <code>integer</code> | Exact transferred quantity or charge count. |
| <code>source_handle_stale</code> | <code>boolean</code> | True for a full transfer; partial charge transfers retain the source handle. |
| <code>old_handle_stale</code> | <code>boolean</code> | Alias for source_handle_stale; the source handle is never silently re-resolved. |
| <code>handle</code> | <code>GameHandle</code> | Exact generation-safe handle for the destination identity. |
| <code>source_holder</code> | <code>CcbItemHolder</code> | Holder proven before the transfer. |
| <code>holder</code> | <code>CcbItemHolder</code> | Current typed destination holder. |
| <code>item</code> | <code>table&lt;string, any&gt;</code> | Detached bounded snapshot of the destination item. |

### CcbItemTransformOptions

<!-- ccb-lua-class:CcbItemTransformOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:17259</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L17259)

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>carrier?</code> | <code>GameHandle</code> | Exact Character handle; if present the item must be owned by it. |
| <code>active?</code> | <code>boolean</code> | none |
| <code>browsed?</code> | <code>boolean</code> | none |

### CcbItemTransformResult

<!-- ccb-lua-class:CcbItemTransformResult -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:17264</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L17264)

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>before</code> | <code>table&lt;string, any&gt;</code> | Detached state before conversion. |
| <code>after</code> | <code>table&lt;string, any&gt;</code> | Detached state after conversion. |
| <code>changed</code> | <code>boolean</code> | none |
| <code>old_handle_stale</code> | <code>boolean</code> | Always true; the input handle is retired. |
| <code>handle</code> | <code>GameHandle</code> | New generation-safe handle for the replacement identity. |

### CcbItemUpdateOptions

<!-- ccb-lua-class:CcbItemUpdateOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:17248</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L17248)

**Fields (9):**

| Field | Type | Description |
| --- | --- | --- |
| <code>charges?</code> | <code>integer</code> | none |
| <code>damage?</code> | <code>integer</code> | none |
| <code>degradation?</code> | <code>integer</code> | none |
| <code>burnt?</code> | <code>integer</code> | none |
| <code>favorite?</code> | <code>boolean</code> | none |
| <code>active?</code> | <code>boolean</code> | none |
| <code>browsed?</code> | <code>boolean</code> | none |
| <code>relative_rot?</code> | <code>number</code> | none |
| <code>rot?</code> | <code>TimeDuration</code> | none |

### CcbItemsApi

<!-- ccb-lua-class:CcbItemsApi -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:17351</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L17351)

**Methods and Functions (29):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:CcbItemsApi.activate --><code>CcbItemsApi.activate(item_handle, character_handle, method, options)</code> | <code>item_handle</code>: <code>GameHandle</code> — Exact live item handle.<br><code>character_handle</code>: <code>GameHandle</code> — Exact live Character holder.<br><code>method</code>: <code>string</code><br><code>options</code>: <code>CcbItemActivationOptions</code> — Required explicit target; no current-tile fallback. | <code>CcbResult</code> — result `value` is a CcbItemActivationResult. | none |
| <!-- ccb-lua-function:CcbItemsApi.ammo_sufficient --><code>CcbItemsApi.ammo_sufficient(item_handle, character, method, quantity)</code> | <code>item_handle</code>: <code>GameHandle</code> — Exact live item handle.<br><code>character</code>: <code>GameHandle</code> — Exact live Character holder; no avatar fallback.<br><code>method?</code>: <code>string</code><br><code>quantity?</code>: <code>integer</code> | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbItemsApi.clear_old_owner --><code>CcbItemsApi.clear_old_owner(item_handle)</code> | <code>item_handle</code>: <code>GameHandle</code> — Exact live item handle. | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbItemsApi.clear_owner --><code>CcbItemsApi.clear_owner(item_handle, remember_previous)</code> | <code>item_handle</code>: <code>GameHandle</code> — Exact live item handle.<br><code>remember_previous?</code>: <code>boolean</code> | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbItemsApi.erase_var --><code>CcbItemsApi.erase_var(handle, key)</code> | <code>handle</code>: <code>GameHandle</code> — Exact live item handle.<br><code>key</code>: <code>string</code> | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbItemsApi.food_fun --><code>CcbItemsApi.food_fun(id)</code> | <code>id</code>: <code>GameId</code> — GameId&lt;item&gt; | <code>integer</code> | none |
| <!-- ccb-lua-function:CcbItemsApi.get_color_grading_mask --><code>CcbItemsApi.get_color_grading_mask(handle)</code> | <code>handle</code>: <code>GameHandle</code> — Exact live item handle. | <code>CcbResult</code> — result `value` is the effective CcbColorGradingMask or nil. | none |
| <!-- ccb-lua-function:CcbItemsApi.get_var --><code>CcbItemsApi.get_var(handle, key)</code> | <code>handle</code>: <code>GameHandle</code> — Exact live item handle.<br><code>key</code>: <code>string</code> | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbItemsApi.gun_damage --><code>CcbItemsApi.gun_damage(handle, damage_type, with_ammo)</code> | <code>handle</code>: <code>GameHandle</code> — Exact live item handle.<br><code>damage_type?</code>: <code>GameId</code> — GameId&lt;damage_type&gt;<br><code>with_ammo?</code>: <code>boolean</code> | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbItemsApi.has_ammo --><code>CcbItemsApi.has_ammo(item_handle, character)</code> | <code>item_handle</code>: <code>GameHandle</code> — Exact live item talker handle; may be outside the Character's inventory.<br><code>character</code>: <code>GameHandle</code> — Exact live alpha Character; queried as the carrier for native has_ammo semantics. | <code>CcbResult</code> — boolean matching the native has_ammo condition. | none |
| <!-- ccb-lua-function:CcbItemsApi.has_flag --><code>CcbItemsApi.has_flag(handle, flag)</code> | <code>handle</code>: <code>GameHandle</code> — Exact live item handle.<br><code>flag</code>: <code>GameId</code> — GameId&lt;json_flag&gt; | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbItemsApi.has_technique --><code>CcbItemsApi.has_technique(handle, technique)</code> | <code>handle</code>: <code>GameHandle</code> — Exact live item handle.<br><code>technique</code>: <code>GameId</code> — GameId&lt;martial_art_technique&gt; | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbItemsApi.melee_damage --><code>CcbItemsApi.melee_damage(handle, damage_type)</code> | <code>handle</code>: <code>GameHandle</code> — Exact live item handle.<br><code>damage_type?</code>: <code>GameId</code> — GameId&lt;damage_type&gt; | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbItemsApi.modify_battery_charges --><code>CcbItemsApi.modify_battery_charges(handle, delta)</code> | <code>handle</code>: <code>GameHandle</code> — Exact live item.<br><code>delta</code>: <code>integer</code> — Signed native integer change. | <code>CcbResult</code> — result value contains before and after charge counts. | Change battery ammunition on an exact item, clamped between zero and its native battery capacity. |
| <!-- ccb-lua-function:CcbItemsApi.on_map --><code>CcbItemsApi.on_map(center, minimum, maximum)</code> | <code>center</code>: <code>TripointCoord</code> — Explicit absolute map-square search center.<br><code>minimum</code>: <code>integer</code> — Non-negative native signed-int minimum game distance.<br><code>maximum</code>: <code>integer</code> — Non-negative native signed-int square radius. | <code>CcbResult</code> — result value is a dense GameHandle array captured before caller mutations. | Capture all top-level loaded map items in native map::points_in_radius and map-stack order. Search is a same-z square clipped to the active map; the minimum exclusion uses native game distance. Nested contents are part of their container item, not separate returned handles. No snapshot or page limit applies. |
| <!-- ccb-lua-function:CcbItemsApi.page --><code>CcbItemsApi.page(holder, options, continuation)</code> | <code>holder</code>: <code>CcbItemHolder</code> — Explicit Character, map-tile, container-pocket, or vehicle-cargo root.<br><code>options?</code>: <code>table&lt;string, integer&#124;boolean&gt;</code> — `page_size` defaults to 64 (max 256); `max_depth` defaults to 8 (max 64); `recursive` defaults to true.<br><code>continuation?</code>: <code>CcbItemPageContinuation</code> — Single-use cursor returned by the prior page; holder/options must match exactly. | <code>CcbResult</code> — result `value` is a CcbItemPageResult; no total is claimed unless `complete` is true. | none |
| <!-- ccb-lua-function:CcbItemsApi.possible_from_group --><code>CcbItemsApi.possible_from_group(group, options)</code> | <code>group</code>: <code>GameId</code> — GameId&lt;item_group&gt;<br><code>options?</code>: <code>{order?: &quot;id&quot;&#124;&quot;native&quot;}</code> — Default ID sorting; native preserves current item-group enumeration order. | <code>table</code> | none |
| <!-- ccb-lua-function:CcbItemsApi.quality --><code>CcbItemsApi.quality(handle, quality, strict)</code> | <code>handle</code>: <code>GameHandle</code> — Exact live item handle.<br><code>quality</code>: <code>GameId</code> — GameId&lt;quality&gt;<br><code>strict?</code>: <code>boolean</code> | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbItemsApi.set_color_grading_mask --><code>CcbItemsApi.set_color_grading_mask(handle, mask)</code> | <code>handle</code>: <code>GameHandle</code> — Exact live item handle.<br><code>mask?</code>: <code>CcbColorGradingMask</code> — Nil restores the type default; an empty table installs an identity override. | <code>CcbResult</code> — result `value` is the effective CcbColorGradingMask or nil after the saved instance update. | none |
| <!-- ccb-lua-function:CcbItemsApi.set_fault --><code>CcbItemsApi.set_fault(handle, fault, options)</code> | <code>handle</code>: <code>GameHandle</code> — Exact live item handle.<br><code>fault</code>: <code>GameId</code> — GameId&lt;fault&gt;<br><code>options?</code>: <code>CcbItemFaultOptions</code> | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbItemsApi.set_flag --><code>CcbItemsApi.set_flag(handle, flag, enabled)</code> | <code>handle</code>: <code>GameHandle</code> — Exact live item handle.<br><code>flag</code>: <code>GameId</code> — GameId&lt;json_flag&gt;<br><code>enabled</code>: <code>boolean</code> | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbItemsApi.set_owner --><code>CcbItemsApi.set_owner(item_handle, owner, remember_previous)</code> | <code>item_handle</code>: <code>GameHandle</code> — Exact live item handle.<br><code>owner</code>: <code>GameHandle</code> — Exact Character owner.<br><code>remember_previous?</code>: <code>boolean</code> | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbItemsApi.set_random_fault --><code>CcbItemsApi.set_random_fault(handle, fault_type, options)</code> | <code>handle</code>: <code>GameHandle</code> — Exact live item handle.<br><code>fault_type</code>: <code>string</code><br><code>options?</code>: <code>CcbItemFaultOptions</code> | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbItemsApi.set_technique --><code>CcbItemsApi.set_technique(handle, technique, enabled)</code> | <code>handle</code>: <code>GameHandle</code> — Exact live item handle.<br><code>technique</code>: <code>GameId</code> — GameId&lt;martial_art_technique&gt;<br><code>enabled</code>: <code>boolean</code> | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbItemsApi.set_var --><code>CcbItemsApi.set_var(handle, key, value)</code> | <code>handle</code>: <code>GameHandle</code> — Exact live item handle.<br><code>key</code>: <code>string</code><br><code>value</code>: <code>string&#124;number&#124;TripointCoord</code> | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbItemsApi.snapshot --><code>CcbItemsApi.snapshot(handle, relation_limit)</code> | <code>handle</code>: <code>GameHandle</code> — Exact live item handle.<br><code>relation_limit?</code>: <code>integer</code> | <code>CcbResult</code> — result `value` is a detached bounded item snapshot, including optional effective `color_grading_mask` (CcbColorGradingMask). | none |
| <!-- ccb-lua-function:CcbItemsApi.transfer --><code>CcbItemsApi.transfer(item_handle, source_holder, destination_holder, quantity)</code> | <code>item_handle</code>: <code>GameHandle</code> — Exact live source Item handle; no same-id lookup.<br><code>source_holder</code>: <code>CcbItemHolder</code> — Exact current holder descriptor for the source.<br><code>destination_holder</code>: <code>CcbItemHolder</code> — Explicit destination holder descriptor.<br><code>quantity?</code>: <code>integer</code> — Whole item count or bounded charge count; defaults to the complete source item. Partial transfer of a container stack with contents returns unsupported_transfer. | <code>CcbResult</code> — result `value` is a CcbItemTransferResult; destination rejection leaves the source unchanged. | none |
| <!-- ccb-lua-function:CcbItemsApi.transform --><code>CcbItemsApi.transform(handle, target, options)</code> | <code>handle</code>: <code>GameHandle</code> — Exact live item handle.<br><code>target</code>: <code>GameId</code> — GameId&lt;item&gt;<br><code>options?</code>: <code>CcbItemTransformOptions</code> | <code>CcbResult</code> — result `value` is a CcbItemTransformResult; the old handle is always retired. | none |
| <!-- ccb-lua-function:CcbItemsApi.update --><code>CcbItemsApi.update(handle, updates)</code> | <code>handle</code>: <code>GameHandle</code> — Exact live item handle.<br><code>updates</code>: <code>CcbItemUpdateOptions</code> | <code>CcbResult</code> | none |

### CcbMapApi

<!-- ccb-lua-class:CcbMapApi -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:561</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L561)

**Methods and Functions (4):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:CcbMapApi.edit --><code>CcbMapApi.edit(tile, expected_revision, changes)</code> | <code>tile</code>: <code>MapTileToken</code> — Exact token for a currently loaded map tile.<br><code>expected_revision</code>: <code>integer</code> — Platform map revision captured by a prior snapshot.<br><code>changes</code>: <code>CcbMapTileChanges</code> — Bounded tile-state changes; emit/event state is not accepted. | <code>CcbResult</code> — result `value` is the committed CcbMapTileSnapshot. | none |
| <!-- ccb-lua-function:CcbMapApi.snapshot --><code>CcbMapApi.snapshot(tile, options)</code> | <code>tile</code>: <code>MapTileToken</code> — Exact token for a currently loaded map tile.<br><code>options?</code>: <code>CcbMapSnapshotOptions</code> — Bounded detached snapshot limits. | <code>CcbResult</code> — result `value` is a CcbMapTileSnapshot. | none |
| <!-- ccb-lua-function:CcbMapApi.tile --><code>CcbMapApi.tile(position)</code> | <code>position</code>: <code>TripointCoord</code> — Explicit absolute map-square coordinate; local/OMT/raw tables are rejected. | <code>CcbResult</code> — result `value` is a generation-bound MapTileToken. | none |
| <!-- ccb-lua-function:CcbMapApi.trap_set --><code>CcbMapApi.trap_set(tile, expected_revision, trap)</code> | <code>tile</code>: <code>MapTileToken</code> — Exact token for a currently loaded map tile.<br><code>expected_revision</code>: <code>integer</code> — Map revision captured by a prior snapshot.<br><code>trap</code>: <code>GameId</code> — GameId&lt;trap&gt; Native trap id to apply through `map::trap_set`. | <code>CcbResult</code> — result `value` is the resulting CcbMapTileSnapshot. | Calls the native setter even when the same trap id is already present; built-in terrain traps keep native no-op behavior. |

### CcbMapColorGradingMask

<!-- ccb-lua-class:CcbMapColorGradingMask -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:4618</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L4618)

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>color?</code> | <code>string&#124;integer[]</code> | Opaque hex/named RGB color or dense three-channel RGB array (0..255); random selectors and console color names are rejected. |
| <code>intensity?</code> | <code>number</code> | Finite 0..1 recoloring strength; defaults to 1. Terrain and furniture do not support sprite opacity changes. |

### CcbMapSnapshotOptions

<!-- ccb-lua-class:CcbMapSnapshotOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:557</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L557)

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>field_limit?</code> | <code>integer</code> | Maximum detached fields returned, from 0 through 128. |
| <code>signage_limit?</code> | <code>integer</code> | Maximum signage bytes returned, from 0 through 4096. |

### CcbMapTileChanges

<!-- ccb-lua-class:CcbMapTileChanges -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:547</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L547)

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
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:540</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L540)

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
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:524</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L524)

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
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:13954</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L13954)

**Methods and Functions (10):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:CcbMapgenApi.apply --><code>CcbMapgenApi.apply(target, update, options)</code> | <code>target</code>: <code>OvermapTileToken</code> — Exact target absolute OMT token.<br><code>update</code>: <code>MapgenUpdateToken</code> — Exact value-only update-mapgen token.<br><code>options?</code>: <code>CcbMapgenApplyOptions</code> — Optional strict transactional mapgen options. | <code>CcbMapgenTransactionResult</code> — result `ok=true` only when `value.state` is `'committed'`; `rejected`, `rolled_back`, and `rollback_failed` are reported in `error`. | none |
| <!-- ccb-lua-function:CcbMapgenApi.define --><code>CcbMapgenApi.define(descriptor)</code> | <code>descriptor</code>: <code>table</code> | <code>any</code> | none |
| <!-- ccb-lua-function:CcbMapgenApi.limits --><code>CcbMapgenApi.limits()</code> | none | <code>any</code> | none |
| <!-- ccb-lua-function:CcbMapgenApi.on_generate --><code>CcbMapgenApi.on_generate(handler_id, options)</code> | <code>handler_id</code>: <code>string</code> — Registered Platform handler receiving `{ context = ScriptMapgenContext }`.<br><code>options?</code>: <code>CcbPlatformMapgenRegistrationOptions</code> | <code>nil</code> | Register a primary OMT generator invoked before native missing-mapgen fallback. |
| <!-- ccb-lua-function:CcbMapgenApi.on_postprocess --><code>CcbMapgenApi.on_postprocess(handler_id, options)</code> | <code>handler_id</code>: <code>string</code> — Registered Platform handler receiving `{ context = ScriptMapgenContext }`.<br><code>options?</code>: <code>CcbPlatformMapgenRegistrationOptions</code> | <code>nil</code> | Register a generator invoked after the primary native or Platform mapgen finishes. |
| <!-- ccb-lua-function:CcbMapgenApi.patch --><code>CcbMapgenApi.patch()</code> | none | <code>MapgenPatch</code> | Create an OMT-local map patch for immediate application after world_ready. |
| <!-- ccb-lua-function:CcbMapgenApi.register_palette --><code>CcbMapgenApi.register_palette(descriptor)</code> | <code>descriptor</code>: <code>table</code> | <code>any</code> | none |
| <!-- ccb-lua-function:CcbMapgenApi.run_update --><code>CcbMapgenApi.run_update(target, update, options)</code> | <code>target</code>: <code>OvermapTileToken</code> — Exact target absolute OMT token.<br><code>update</code>: <code>MapgenUpdateToken&#124;MapgenPatch</code> — Registered update or Lua-authored map patch.<br><code>options?</code>: <code>CcbMapgenRunOptions</code> — Native immediate-update options. | <code>CcbResult</code> — result `value` is the native runner's success boolean. | Run one registered update or Lua patch through the native immediate mapgen path at an explicit OMT. Unlike `apply`, this operation does not use transactional preflight or rollback; external NPC, vehicle, and zone effects may be published even when the native runner reports failure. The native result is reported in `value`, while token/argument errors use the CcbResult error. |
| <!-- ccb-lua-function:CcbMapgenApi.schedule_update --><code>CcbMapgenApi.schedule_update(target, update, delay, key)</code> | <code>target</code>: <code>OvermapTileToken</code> — Exact target absolute OMT token.<br><code>update</code>: <code>MapgenUpdateToken</code> — Exact value-only update-mapgen token.<br><code>delay</code>: <code>TimeDuration</code> — Positive delay from the current game turn.<br><code>key?</code>: <code>string</code> — Native timed-event key. | <code>CcbResult</code> — result `value` is the scheduled TimePoint. | Queue one registered update through the native UPDATE_MAPGEN timed-event path. The delay must be positive. Native processing occurs one second after the requested delay, matching the EOC update_mapgen delayed branch. The selected mission is nil when the event runs. The optional key identifies the event. |
| <!-- ccb-lua-function:CcbMapgenApi.update_token --><code>CcbMapgenApi.update_token(id)</code> | <code>id</code>: <code>GameId</code> — GameId&lt;update_mapgen&gt; Existing registered update-mapgen definition. | <code>CcbResult</code> — result `value` is a value-only MapgenUpdateToken. | none |

### CcbMapgenApplyOptions

<!-- ccb-lua-class:CcbMapgenApplyOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:13836</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L13836)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>cancel_on_collision?</code> | <code>true</code> | Transforms are intentionally unavailable and fail closed until external NPC, zone, and vehicle state can participate in the transaction. Omitted or `{}` uses transactional collision cancellation; when supplied, this must be true. |

### CcbMapgenRunOptions

<!-- ccb-lua-class:CcbMapgenRunOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:13947</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L13947)

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>mission?</code> | <code>MissionToken</code> | Exact active mission used by mission-target mapgen placements. |
| <code>mission_source?</code> | <code>GameHandle</code> | Use this Character's current dialogue mission for placements. Mutually exclusive with mission. |
| <code>cancel_on_collision?</code> | <code>boolean</code> | Native collision cancellation, enabled by default. |

### CcbMapgenTransactionError

<!-- ccb-lua-class:CcbMapgenTransactionError -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:13824</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L13824) · **Inherits:** [<code>CcbPlatformResultError</code>](entrypoint-and-core.md#ccbplatformresulterror)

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
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:13832</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L13832) · **Inherits:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>value?</code> | <code>MapgenTransactionResult</code> | Present only when the transaction commits with `state = 'committed'`. |
| <code>error?</code> | <code>CcbMapgenTransactionError</code> | Present for rejected, rolled-back, or rollback-failed transactions. |

### CcbMartialArtQueryOptions

<!-- ccb-lua-class:CcbMartialArtQueryOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:19907</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L19907)

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | Non-negative page offset. |
| <code>limit?</code> | <code>integer</code> | Bounded page limit. |
| <code>query?</code> | <code>string</code> | Optional substring filter. |

### CcbMartialArtStateQueryOptions

<!-- ccb-lua-class:CcbMartialArtStateQueryOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:19912</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L19912)

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | Non-negative page offset. |
| <code>limit?</code> | <code>integer</code> | Bounded page limit. |
| <code>teachable_only?</code> | <code>boolean</code> | Restrict to teachable styles. |

### CcbMartialArtsApi

<!-- ccb-lua-class:CcbMartialArtsApi -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:19899</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L19899)

**Methods and Functions (1):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:CcbMartialArtsApi.current --><code>CcbMartialArtsApi.current(character)</code> | <code>character</code>: <code>GameHandle</code> — Character handle. | <code>CcbResult</code> — result `value.force_unarmed` is the selected style's native value. | Read the selected native style, including the force-unarmed rule used by weapon predicates. |

### CcbMissionActiveOptions

<!-- ccb-lua-class:CcbMissionActiveOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:456</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L456)

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | Starting index from 0 through 1000000. |
| <code>limit?</code> | <code>integer</code> | Page size from 1 through 256. |

### CcbMissionActivePage

<!-- ccb-lua-class:CcbMissionActivePage -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:16809</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L16809)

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
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:16818</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L16818)

**Fields (9):**

| Field | Type | Description |
| --- | --- | --- |
| <code>before?</code> | <code>CcbMissionSnapshot</code> | none |
| <code>after?</code> | <code>CcbMissionSnapshot</code> | none |
| <code>cancelled?</code> | <code>CcbMissionSnapshot</code> | none |
| <code>abandoned?</code> | <code>CcbMissionSnapshot</code> | none |
| <code>removed?</code> | <code>boolean</code> | none |
| <code>cleared?</code> | <code>boolean</code> | none |
| <code>changed?</code> | <code>boolean</code> | none |
| <code>step?</code> | <code>integer</code> | none |
| <code>forced?</code> | <code>boolean</code> | none |

### CcbMissionPage

<!-- ccb-lua-class:CcbMissionPage -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:16799</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L16799)

**Fields (8):**

| Field | Type | Description |
| --- | --- | --- |
| <code>items</code> | <code>CcbMissionSnapshot[]</code> | Missions assigned to the explicit owner. |
| <code>total</code> | <code>integer</code> | none |
| <code>offset</code> | <code>integer</code> | none |
| <code>limit</code> | <code>integer</code> | none |
| <code>returned</code> | <code>integer</code> | none |
| <code>has_more</code> | <code>boolean</code> | none |
| <code>owner</code> | <code>GameHandle</code> | Exact avatar owner used for the query. |
| <code>status</code> | <code>&#x27;all&#x27;&#124;&#x27;reserved&#x27;&#124;&#x27;active&#x27;&#124;&#x27;success&#x27;&#124;&#x27;failure&#x27;</code> | none |

### CcbMissionQueryOptions

<!-- ccb-lua-class:CcbMissionQueryOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:451</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L451)

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | none |
| <code>limit?</code> | <code>integer</code> | none |
| <code>status?</code> | <code>string</code> | none |

### CcbMissionSnapshot

<!-- ccb-lua-class:CcbMissionSnapshot -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:16776</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L16776)

**Fields (21):**

| Field | Type | Description |
| --- | --- | --- |
| <code>token</code> | <code>MissionToken</code> | Exact mission-instance token. |
| <code>uid</code> | <code>integer</code> | Display-only native mission uid. |
| <code>id</code> | <code>GameId</code> | GameId&lt;mission&gt; definition id. |
| <code>name</code> | <code>string</code> | none |
| <code>description</code> | <code>string</code> | none |
| <code>status</code> | <code>&#x27;reserved&#x27;&#124;&#x27;active&#x27;&#124;&#x27;success&#x27;&#124;&#x27;failure&#x27;</code> | none |
| <code>assigned</code> | <code>boolean</code> | none |
| <code>in_progress</code> | <code>boolean</code> | none |
| <code>failed</code> | <code>boolean</code> | none |
| <code>selected</code> | <code>boolean</code> | True only relative to the explicit owner supplied to the query. |
| <code>has_deadline</code> | <code>boolean</code> | none |
| <code>deadline?</code> | <code>TimePoint</code> | none |
| <code>has_target</code> | <code>boolean</code> | none |
| <code>target?</code> | <code>TripointCoord</code> | none |
| <code>follow_up?</code> | <code>GameId</code> | GameId&lt;mission&gt; |
| <code>value</code> | <code>integer</code> | none |
| <code>item?</code> | <code>GameId</code> | GameId&lt;item&gt; |
| <code>npc_id?</code> | <code>integer</code> | none |
| <code>assigned_player_id?</code> | <code>integer</code> | none |
| <code>likely_rewards</code> | <code>table</code> | none |
| <code>has_generic_rewards</code> | <code>boolean</code> | none |

### CcbMissionsApi

<!-- ccb-lua-class:CcbMissionsApi -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:16829</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L16829)

**Methods and Functions (21):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:CcbMissionsApi.abandon --><code>CcbMissionsApi.abandon(owner, token)</code> | <code>owner</code>: <code>GameHandle</code> — Exact avatar owner.<br><code>token</code>: <code>MissionToken</code> — Exact mission-instance token. | <code>CcbResult</code> — result `value` is a CcbMissionMutation. | none |
| <!-- ccb-lua-function:CcbMissionsApi.active --><code>CcbMissionsApi.active(owner, options)</code> | <code>owner</code>: <code>GameHandle</code> — Exact live Character owner; results preserve native active-vector order.<br><code>options?</code>: <code>CcbMissionActiveOptions</code> — `offset` and `limit`; continue through `has_more` to inspect every instance. | <code>CcbMissionActivePage</code> | none |
| <!-- ccb-lua-function:CcbMissionsApi.assign --><code>CcbMissionsApi.assign(owner, token)</code> | <code>owner</code>: <code>GameHandle</code> — Exact live Avatar or NPC owner.<br><code>token</code>: <code>MissionToken</code> — Exact mission-instance token. | <code>CcbResult</code> — result `value` is a CcbMissionSnapshot. | none |
| <!-- ccb-lua-function:CcbMissionsApi.cancel --><code>CcbMissionsApi.cancel(token)</code> | <code>token</code>: <code>MissionToken</code> — Exact unassigned mission-instance token. | <code>CcbResult</code> — result `value` is a CcbMissionMutation. | none |
| <!-- ccb-lua-function:CcbMissionsApi.complete --><code>CcbMissionsApi.complete(owner, token, force)</code> | <code>owner</code>: <code>GameHandle</code> — Exact avatar owner.<br><code>token</code>: <code>MissionToken</code> — Exact mission-instance token.<br><code>force?</code>: <code>boolean</code> — Explicit completion override. | <code>CcbResult</code> — result `value` is a CcbMissionMutation. | none |
| <!-- ccb-lua-function:CcbMissionsApi.definition --><code>CcbMissionsApi.definition(id)</code> | <code>id</code>: <code>GameId</code> — GameId&lt;mission&gt; | <code>table</code> — Detached mission definition. | none |
| <!-- ccb-lua-function:CcbMissionsApi.definitions --><code>CcbMissionsApi.definitions(options)</code> | <code>options?</code>: <code>CcbMissionQueryOptions</code> — `offset`, `limit`, and `status`; definitions are detached and bounded. | <code>table</code> | none |
| <!-- ccb-lua-function:CcbMissionsApi.fail --><code>CcbMissionsApi.fail(owner, token)</code> | <code>owner</code>: <code>GameHandle</code> — Exact avatar owner.<br><code>token</code>: <code>MissionToken</code> — Exact mission-instance token. | <code>CcbResult</code> — result `value` is a CcbMissionMutation. | none |
| <!-- ccb-lua-function:CcbMissionsApi.finish --><code>CcbMissionsApi.finish(owner, token)</code> | <code>owner</code>: <code>GameHandle</code> — Exact live Character owner.<br><code>token</code>: <code>MissionToken</code> — Exact active mission instance. | <code>CcbResult</code> — result `value` is a CcbMissionMutation; wraps up without querying goal completion, like native finish_mission success. | none |
| <!-- ccb-lua-function:CcbMissionsApi.get --><code>CcbMissionsApi.get(token)</code> | <code>token</code>: <code>MissionToken</code> — Exact mission-instance token. | <code>CcbResult</code> — result `value` is a CcbMissionSnapshot. | none |
| <!-- ccb-lua-function:CcbMissionsApi.has_active --><code>CcbMissionsApi.has_active(owner, id)</code> | <code>owner</code>: <code>GameHandle</code> — Exact live Avatar or NPC owner.<br><code>id</code>: <code>GameId</code> — GameId&lt;mission&gt; | <code>CcbResult</code> — result `value` is boolean. | none |
| <!-- ccb-lua-function:CcbMissionsApi.is_complete --><code>CcbMissionsApi.is_complete(owner, token, npc_id)</code> | <code>owner</code>: <code>GameHandle</code> — Exact avatar owner.<br><code>token</code>: <code>MissionToken</code> — Exact mission-instance token.<br><code>npc_id?</code>: <code>integer</code> — Explicit mission-giver id used by the native goal check. | <code>CcbResult</code> — result `value` is boolean. | none |
| <!-- ccb-lua-function:CcbMissionsApi.list --><code>CcbMissionsApi.list(owner, options)</code> | <code>owner</code>: <code>GameHandle</code> — Exact avatar owner; no ambient avatar is selected.<br><code>options?</code>: <code>CcbMissionQueryOptions</code> — `offset`, `limit`, and `status`. | <code>CcbMissionPage</code> | none |
| <!-- ccb-lua-function:CcbMissionsApi.random_definition --><code>CcbMissionsApi.random_definition(origin, position)</code> | <code>origin</code>: <code>GameEnum</code> — GameEnum&lt;MissionOrigin&gt;<br><code>position</code>: <code>TripointCoord</code> — Absolute overmap-terrain position. | <code>CcbResult</code> — result `value` is GameId&lt;mission&gt;. | none |
| <!-- ccb-lua-function:CcbMissionsApi.reserve --><code>CcbMissionsApi.reserve(id, npc_id)</code> | <code>id</code>: <code>GameId</code> — GameId&lt;mission&gt;<br><code>npc_id?</code>: <code>integer</code> — Mission giver id, or nil when there is no giver. | <code>CcbResult</code> — result `value` is a reserved CcbMissionSnapshot. | none |
| <!-- ccb-lua-function:CcbMissionsApi.reserve_random --><code>CcbMissionsApi.reserve_random(origin, position, npc_id)</code> | <code>origin</code>: <code>GameEnum</code> — GameEnum&lt;MissionOrigin&gt;<br><code>position</code>: <code>TripointCoord</code> — Absolute overmap-terrain position.<br><code>npc_id?</code>: <code>integer</code> — Mission giver id, or nil when there is no giver. | <code>CcbResult</code> — result `value` is a reserved CcbMissionSnapshot. | none |
| <!-- ccb-lua-function:CcbMissionsApi.select --><code>CcbMissionsApi.select(owner, token)</code> | <code>owner</code>: <code>GameHandle</code> — Exact avatar owner.<br><code>token</code>: <code>MissionToken</code> — Exact mission-instance token. | <code>CcbResult</code> — result `value` is a CcbMissionSnapshot. | none |
| <!-- ccb-lua-function:CcbMissionsApi.selected --><code>CcbMissionsApi.selected(owner)</code> | <code>owner</code>: <code>GameHandle</code> — Exact avatar owner; no ambient current mission is selected. | <code>CcbResult</code> — result `value` is the owner's selected mission snapshot. | none |
| <!-- ccb-lua-function:CcbMissionsApi.set_deadline --><code>CcbMissionsApi.set_deadline(token, deadline)</code> | <code>token</code>: <code>MissionToken</code> — Exact mission-instance token.<br><code>deadline?</code>: <code>TimePoint</code> | <code>CcbResult</code> — result `value` is a CcbMissionMutation. | none |
| <!-- ccb-lua-function:CcbMissionsApi.set_target --><code>CcbMissionsApi.set_target(owner, token, position)</code> | <code>owner</code>: <code>GameHandle</code> — Exact Character holding the active mission.<br><code>token</code>: <code>MissionToken</code> — Exact mission-instance token.<br><code>position</code>: <code>TripointCoord</code> — Absolute overmap-terrain target. | <code>CcbResult</code> — result `value` is the assigned target position. | none |
| <!-- ccb-lua-function:CcbMissionsApi.step_complete --><code>CcbMissionsApi.step_complete(owner, token, step)</code> | <code>owner</code>: <code>GameHandle</code> — Exact avatar owner.<br><code>token</code>: <code>MissionToken</code> — Exact mission-instance token.<br><code>step</code>: <code>integer</code> — Bounded native step. | <code>CcbResult</code> — result `value` is a CcbMissionMutation. | none |

### CcbModsApi

<!-- ccb-lua-class:CcbModsApi -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:16262</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L16262)

**Methods and Functions (2):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:CcbModsApi.active --><code>CcbModsApi.active()</code> | none | <code>string[]</code> — Active mod identifiers in load order. | none |
| <!-- ccb-lua-function:CcbModsApi.is_active --><code>CcbModsApi.is_active(id)</code> | <code>id</code>: <code>string</code> — Mod identifier. | <code>boolean</code> | none |

### CcbMonsterDeathOptions

<!-- ccb-lua-class:CcbMonsterDeathOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:20984</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L20984)

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>remove_corpse?</code> | <code>boolean</code> | Native death_drops policy; true disables native death drops. Omission preserves the Monster's existing policy. |
| <code>suppress_message?</code> | <code>boolean</code> | Native quiet_death policy. Omission preserves the existing policy. |

### CcbMonsterDispositionOptions

<!-- ccb-lua-class:CcbMonsterDispositionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:21005</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L21005)

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>anger?</code> | <code>integer</code> | Native anger value. |
| <code>morale?</code> | <code>integer</code> | Native morale value. |
| <code>friendly?</code> | <code>integer</code> | Native friendliness counter; zero is unfriendly, negative is permanent. |

### CcbMonsterPopulationOptions

<!-- ccb-lua-class:CcbMonsterPopulationOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:20895</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L20895)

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
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:20833</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L20833)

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
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:20941</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L20941)

**Methods and Functions (13):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:CcbMonstersApi.cast_spell --><code>CcbMonstersApi.cast_spell(monster, spell, options)</code> | <code>monster</code>: <code>GameHandle</code> — Exact live Monster.<br><code>spell</code>: <code>GameId</code> — GameId&lt;spell&gt;.<br><code>options?</code>: <code>CcbCharacterCastSpellOptions</code> | <code>CcbResult</code> | Cast a native fake spell from a live monster. With no target, use the caster's tile. |
| <!-- ccb-lua-function:CcbMonstersApi.count_groups_nearby --><code>CcbMonstersApi.count_groups_nearby(origin, groups, options)</code> | <code>origin</code>: <code>TripointCoord</code> — Absolute map-square center.<br><code>groups</code>: <code>GameId&#124;GameId[]</code> — Single GameId&lt;monster_group&gt; or dense array of monster group IDs.<br><code>options?</code>: <code>CcbNearbyMonsterCountOptions</code> | <code>CcbResult</code> — result `value` is the matching monster count. | none |
| <!-- ccb-lua-function:CcbMonstersApi.count_nearby --><code>CcbMonstersApi.count_nearby(origin, ids, options)</code> | <code>origin</code>: <code>TripointCoord</code> — Absolute map-square center.<br><code>ids?</code>: <code>GameId[]</code> — Dense array of at most 256 registered GameId&lt;monster&gt; values.<br><code>options?</code>: <code>CcbNearbyMonsterCountOptions</code> | <code>CcbResult</code> — result value is the native selected count. | Count the complete native creature selection without pagination. Nil/empty IDs match every monster type. |
| <!-- ccb-lua-function:CcbMonstersApi.count_species_nearby --><code>CcbMonstersApi.count_species_nearby(origin, species, options)</code> | <code>origin</code>: <code>TripointCoord</code> — Absolute map-square center.<br><code>species</code>: <code>GameId&#124;GameId[]</code> — Single GameId&lt;species&gt; or dense array of species IDs.<br><code>options?</code>: <code>CcbNearbyMonsterCountOptions</code> | <code>CcbResult</code> — result `value` is the matching monster count. | none |
| <!-- ccb-lua-function:CcbMonstersApi.die --><code>CcbMonstersApi.die(monster, options)</code> | <code>monster</code>: <code>GameHandle</code> — Exact live Monster belonging to the active native scene.<br><code>options?</code>: <code>CcbMonsterDeathOptions</code> | <code>CcbResult</code> — result value contains dead, changed and the explicitly requested flags; no removed Monster handle is fabricated. | Enter native Monster death, including its native death callbacks and events. Storage is retained until the detached result is produced, even if a death callback removes it from the scene. |
| <!-- ccb-lua-function:CcbMonstersApi.modify_disposition --><code>CcbMonstersApi.modify_disposition(monster, deltas)</code> | <code>monster</code>: <code>GameHandle</code> — Exact live monster.<br><code>deltas</code>: <code>CcbMonsterDispositionOptions</code> — Signed anger, morale, and friendly deltas. | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbMonstersApi.nearby --><code>CcbMonstersApi.nearby(origin, radius, ids)</code> | <code>origin</code>: <code>TripointCoord</code> — Absolute map-square center.<br><code>radius</code>: <code>integer</code> — Native game distance in 0..1000.<br><code>ids?</code>: <code>GameId[]</code> — Dense array of at most 256 registered GameId&lt;monster&gt; values. Nil or empty matches all. | <code>CcbNearbyMonstersResult</code> — result | Return live monsters on the origin's z-level in native tracker order. |
| <!-- ccb-lua-function:CcbMonstersApi.seeing_position --><code>CcbMonstersApi.seeing_position(position, radius)</code> | <code>position</code>: <code>TripointCoord</code> — Absolute map-square position.<br><code>radius</code>: <code>integer</code> — Native distance, 0 through 1000. | <code>GameHandle[]</code> — monsters | Return same-z monsters that can see the tile, in native creature iteration order. |
| <!-- ccb-lua-function:CcbMonstersApi.set_disposition --><code>CcbMonstersApi.set_disposition(monster, values)</code> | <code>monster</code>: <code>GameHandle</code> — Exact live monster.<br><code>values</code>: <code>CcbMonsterDispositionOptions</code> | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbMonstersApi.set_friendly --><code>CcbMonstersApi.set_friendly(monster, friendly)</code> | <code>monster</code>: <code>GameHandle</code> — Exact live monster.<br><code>friendly</code>: <code>boolean</code> — True sets permanent friendliness (-1); false sets 0. | <code>CcbResult</code> — result | none |
| <!-- ccb-lua-function:CcbMonstersApi.set_hp --><code>CcbMonstersApi.set_hp(monster, hp)</code> | <code>monster</code>: <code>GameHandle</code> — Exact live Monster.<br><code>hp</code>: <code>integer</code> — Native signed integer. | <code>CcbResult</code> — result The assigned HP. | Assign raw aggregate monster HP through the native setter, without clamping or running healing effects. |
| <!-- ccb-lua-function:CcbMonstersApi.set_summon --><code>CcbMonstersApi.set_summon(monster, lifespan, summoner, temporary_drop_items)</code> | <code>monster</code>: <code>GameHandle</code> — Exact live monster.<br><code>lifespan</code>: <code>TimeDuration</code> — Summon lifespan duration.<br><code>summoner?</code>: <code>GameHandle</code> — Optional summoner Creature handle.<br><code>temporary_drop_items?</code>: <code>boolean</code> — Whether the temporary summon drops items/corpse on death. | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbMonstersApi.type_has_flag --><code>CcbMonstersApi.type_has_flag(monster_type, flag)</code> | <code>monster_type</code>: <code>GameId</code> — GameId&lt;monster&gt;.<br><code>flag</code>: <code>GameId</code> — GameId&lt;monster_flag&gt;. | <code>boolean</code> | Read a flag from the registered monster type, including after the individual monster's death. |

### CcbMoraleAddOptions

<!-- ccb-lua-class:CcbMoraleAddOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:18873</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L18873)

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>duration?</code> | <code>TimeDuration</code> | Nonnegative; defaults to one hour. |
| <code>decay_start?</code> | <code>TimeDuration</code> | Nonnegative; defaults to thirty minutes. |
| <code>capped?</code> | <code>boolean</code> | Defaults to false; uses native stacking rules. |

### CcbMoraleApi

<!-- ccb-lua-class:CcbMoraleApi -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:18972</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L18972)

**Methods and Functions (2):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:CcbMoraleApi.add --><code>CcbMoraleApi.add(character, morale, bonus, max_bonus, options)</code> | <code>character</code>: <code>GameHandle</code><br><code>morale</code>: <code>GameId</code> — GameId&lt;morale&gt;.<br><code>bonus</code>: <code>integer</code> — Native signed 32-bit amount.<br><code>max_bonus</code>: <code>integer</code> — Native signed 32-bit cap.<br><code>options?</code>: <code>CcbMoraleAddOptions</code> | <code>CcbResult</code> — result `value` contains before, after and changed. | Add morale to the explicit Character, preserving native caps, stacking and decay. |
| <!-- ccb-lua-function:CcbMoraleApi.remove --><code>CcbMoraleApi.remove(character, morale)</code> | <code>character</code>: <code>GameHandle</code><br><code>morale</code>: <code>GameId</code> — GameId&lt;morale&gt;. | <code>CcbResult</code> — result `value` contains before, after and changed. | Remove one morale type. Repeated removal has no further effect. |

### CcbMovementModesSnapshot

<!-- ccb-lua-class:CcbMovementModesSnapshot -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:20418</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L20418)

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>items</code> | <code>table</code> | none |
| <code>count</code> | <code>integer</code> | none |
| <code>current_id</code> | <code>string</code> | none |
| <code>desired_id</code> | <code>string</code> | none |

### CcbMutationAttackOptions

<!-- ccb-lua-class:CcbMutationAttackOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:7459</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L7459)

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>player_message?</code> | <code>string&#124;LocalizedText</code> | none |
| <code>attack_text_u?</code> | <code>string&#124;LocalizedText</code> | none |
| <code>npc_message?</code> | <code>string&#124;LocalizedText</code> | none |
| <code>attack_text_npc?</code> | <code>string&#124;LocalizedText</code> | none |
| <code>[string]</code> | <code>any</code> | none |

### CcbMutationComfortOptions

<!-- ccb-lua-class:CcbMutationComfortOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:7474</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L7474)

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>try_message?</code> | <code>string&#124;LocalizedText</code> | none |
| <code>hint_message?</code> | <code>string&#124;LocalizedText</code> | none |
| <code>sleep_message?</code> | <code>string&#124;LocalizedText</code> | none |
| <code>[string]</code> | <code>any</code> | none |

### CcbMutationDefinitionQuery

<!-- ccb-lua-class:CcbMutationDefinitionQuery -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:19465</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L19465)

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | none |
| <code>limit?</code> | <code>integer</code> | none |
| <code>order?</code> | <code>&quot;id&quot;&#124;&quot;native&quot;</code> | Default id; native preserves the loaded mutation registry order. |

### CcbMutationReflexCondition

<!-- ccb-lua-class:CcbMutationReflexCondition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:7466</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L7466)

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>handler?</code> | <code>string</code> | Named boolean reflex handler evaluated for this condition. |
| <code>message_on?</code> | <code>string&#124;LocalizedText</code> | none |
| <code>msg_on?</code> | <code>string&#124;LocalizedText</code> | none |
| <code>message_off?</code> | <code>string&#124;LocalizedText</code> | none |
| <code>msg_off?</code> | <code>string&#124;LocalizedText</code> | none |
| <code>[string]</code> | <code>any</code> | none |

### CcbMutationReflexOptions

<!-- ccb-lua-class:CcbMutationReflexOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:7480</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L7480)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>conditions</code> | <code>CcbMutationReflexCondition[]</code> | none |

### CcbMutationStateQueryOptions

<!-- ccb-lua-class:CcbMutationStateQueryOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:19437</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L19437)

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | Non-negative page offset. |
| <code>limit?</code> | <code>integer</code> | Bounded page limit. |
| <code>query?</code> | <code>string</code> | Optional substring filter. |

### CcbMutationTransformOptions

<!-- ccb-lua-class:CcbMutationTransformOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:7453</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L7453)

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>target</code> | <code>string</code> | none |
| <code>message?</code> | <code>string&#124;LocalizedText</code> | none |
| <code>msg_transform?</code> | <code>string&#124;LocalizedText</code> | none |
| <code>[string]</code> | <code>any</code> | none |

### CcbMutationTypeRemoval

<!-- ccb-lua-class:CcbMutationTypeRemoval -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:18860</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L18860)

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>type</code> | <code>string</code> | Requested mutation type (a mutation's `types` membership, not its category). |
| <code>removed</code> | <code>GameId[]</code> | Detached GameId&lt;mutation&gt; array; ordering is unspecified. |
| <code>removed_count</code> | <code>integer</code> | Number of removed mutations; zero when nothing matches. |

### CcbMutationVariantOptions

<!-- ccb-lua-class:CcbMutationVariantOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:7447</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L7447)

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |
| <code>name</code> | <code>string&#124;LocalizedText</code> | none |
| <code>description</code> | <code>string&#124;LocalizedText</code> | none |
| <code>[string]</code> | <code>any</code> | none |

### CcbMutationsApi

<!-- ccb-lua-class:CcbMutationsApi -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:19442</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L19442)

**Methods and Functions (23):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:CcbMutationsApi.category_count --><code>CcbMutationsApi.category_count(character, category, count_type, owned_only)</code> | <code>character</code>: <code>GameHandle</code> — Exact avatar or NPC handle.<br><code>category</code>: <code>GameId</code> — GameId&lt;mutation_category&gt;.<br><code>count_type?</code>: <code>&quot;POSITIVE&quot;&#124;&quot;NEGATIVE&quot;&#124;&quot;ALL&quot;</code> — Defaults to ALL.<br><code>owned_only?</code>: <code>boolean</code> — Count currently held mutations rather than all entries in the category; defaults to false. | <code>CcbResult</code> — result `value` is the native mutation count. | Count native mutation-category entries. With owned_only, count the Character's held mutations. |
| <!-- ccb-lua-function:CcbMutationsApi.definition --><code>CcbMutationsApi.definition(id)</code> | <code>id</code>: <code>GameId</code> — GameId&lt;mutation&gt;. | <code>table</code> — Detached mutation definition snapshot. | none |
| <!-- ccb-lua-function:CcbMutationsApi.definitions --><code>CcbMutationsApi.definitions(options)</code> | <code>options?</code>: <code>CcbMutationDefinitionQuery</code> | <code>table</code> — page Contains items, total, offset, limit, returned and has_more; each item has a mutation GameId in id. | Read detached mutation definitions in pages, optionally preserving native registry order. |
| <!-- ccb-lua-function:CcbMutationsApi.erase --><code>CcbMutationsApi.erase(character, mutation)</code> | <code>character</code>: <code>GameHandle</code> — Exact avatar or NPC handle; runtime-callback write only.<br><code>mutation</code>: <code>GameId</code> — GameId&lt;mutation&gt;. | <code>CcbResult</code> — result `value` contains existed, present and base_trait. | Clear native mutation state, retaining base-trait bookkeeping and adding no loss event. An absent mutation is accepted; native unset hooks and cache updates still run as applicable. |
| <!-- ccb-lua-function:CcbMutationsApi.get --><code>CcbMutationsApi.get(character, id)</code> | <code>character</code>: <code>GameHandle</code> — Exact avatar or NPC handle.<br><code>id</code>: <code>GameId</code> — GameId&lt;mutation&gt;. | <code>CcbResult</code> — result `value` is a detached mutation state snapshot. | none |
| <!-- ccb-lua-function:CcbMutationsApi.grant --><code>CcbMutationsApi.grant(character, mutation, variant)</code> | <code>character</code>: <code>GameHandle</code> — Exact avatar or NPC handle; runtime-callback write only.<br><code>mutation</code>: <code>GameId</code> — GameId&lt;mutation&gt;.<br><code>variant?</code>: <code>string</code> — Optional known variant id. | <code>CcbResult</code> — result `value` is a detached mutation state snapshot. | Grant a new permanent mutation without clearing other mutations sharing its types. An existing mutation returns already_present; success emits gains_mutation. |
| <!-- ccb-lua-function:CcbMutationsApi.has --><code>CcbMutationsApi.has(character, mutation)</code> | <code>character</code>: <code>GameHandle</code> — Exact avatar or NPC handle.<br><code>mutation</code>: <code>GameId</code> — GameId&lt;mutation&gt;. | <code>CcbResult</code> — result `value` is boolean. | Read whether the explicit Character has a mutation; compose multiple queries with Lua `or`. |
| <!-- ccb-lua-function:CcbMutationsApi.has_id_text --><code>CcbMutationsApi.has_id_text(character, id_text)</code> | <code>character</code>: <code>GameHandle</code> — Exact avatar or NPC handle.<br><code>id_text</code>: <code>string</code> — Raw native mutation ID text; no GameId length or character validation is applied. | <code>CcbResult</code> — result `value` is boolean. | Read a Character's mutation cache by the exact native ID text used by native `has_trait` and `has_any_trait` predicates. Unknown text returns false like Character::has_trait. Long and control-containing text is passed through unchanged. |
| <!-- ccb-lua-function:CcbMutationsApi.invoke_activation --><code>CcbMutationsApi.invoke_activation(character, mutation, active)</code> | <code>character</code>: <code>GameHandle</code> — Exact avatar or NPC handle; runtime-callback write only.<br><code>mutation</code>: <code>GameId</code> — GameId&lt;mutation&gt;.<br><code>active</code>: <code>boolean</code> — true invokes activation; false invokes deactivation. | <code>CcbResult</code> — result `value` contains resulting present and active flags. | Invoke the native activation/deactivation action, including repeat costs, transforms and callbacks. Does not require a permanent or activatable trait. The native action may create cached mutation state. |
| <!-- ccb-lua-function:CcbMutationsApi.is_purifiable --><code>CcbMutationsApi.is_purifiable(character, mutation)</code> | <code>character</code>: <code>GameHandle</code> — Exact avatar or NPC handle.<br><code>mutation</code>: <code>GameId</code> — GameId&lt;mutation&gt;. | <code>CcbResult</code> — result `value` is boolean; stale handles return an error envelope. | Read the explicit Character's current purifiability, including intrinsic overrides. This is not the static mutation definition's purifiable flag. |
| <!-- ccb-lua-function:CcbMutationsApi.is_purifiable_id_text --><code>CcbMutationsApi.is_purifiable_id_text(character, id_text)</code> | <code>character</code>: <code>GameHandle</code> — Exact avatar or NPC handle.<br><code>id_text</code>: <code>string</code> — Raw native mutation ID text, without GameId validation. | <code>CcbResult</code> — result `value` is boolean; stale handles return an error envelope. | Read purifiability with the exact native ID text used by EOC conditions. Unknown text returns false; long and control-containing text passes through unchanged. This includes the definition flag and the Character's intrinsic override. |
| <!-- ccb-lua-function:CcbMutationsApi.is_visible_to --><code>CcbMutationsApi.is_visible_to(observed, observer, mutation)</code> | <code>observed</code>: <code>GameHandle</code> — Character whose mutation is inspected.<br><code>observer</code>: <code>GameHandle</code> — Character performing the observation.<br><code>mutation</code>: <code>GameId</code> — GameId&lt;mutation&gt;. | <code>CcbResult</code> — result `value` is boolean. | Check a mutation's visibility to the explicit observer, including the native visibility threshold. |
| <!-- ccb-lua-function:CcbMutationsApi.list --><code>CcbMutationsApi.list(character, options)</code> | <code>character</code>: <code>GameHandle</code> — Exact avatar or NPC handle.<br><code>options?</code>: <code>CcbMutationStateQueryOptions</code> | <code>CcbResult</code> — result `value` is a bounded page of active mutation state snapshots. | none |
| <!-- ccb-lua-function:CcbMutationsApi.mutate --><code>CcbMutationsApi.mutate(character, true_random_chance, use_vitamins)</code> | <code>character</code>: <code>GameHandle</code> — Exact avatar or NPC handle; runtime-callback write only.<br><code>true_random_chance?</code>: <code>integer</code> — Non-negative chance from 0 through 1000000; defaults to 0.<br><code>use_vitamins?</code>: <code>boolean</code> — Defaults to true. | <code>CcbResult</code> — result `value` contains changed, before_count and after_count. | Invoke native random mutation selection for the explicit Character. |
| <!-- ccb-lua-function:CcbMutationsApi.mutate_category --><code>CcbMutationsApi.mutate_category(character, category, use_vitamins, true_random)</code> | <code>character</code>: <code>GameHandle</code> — Exact avatar or NPC handle; runtime-callback write only.<br><code>category?</code>: <code>GameId</code> — GameId&lt;mutation_category&gt;; nil selects any category.<br><code>use_vitamins?</code>: <code>boolean</code> — Defaults to true.<br><code>true_random?</code>: <code>boolean</code> — Defaults to false. | <code>CcbResult</code> — result `value` contains changed, before_count and after_count. | Invoke native category mutation selection for the explicit Character. |
| <!-- ccb-lua-function:CcbMutationsApi.mutate_towards --><code>CcbMutationsApi.mutate_towards(character, mutation, category, use_vitamins)</code> | <code>character</code>: <code>GameHandle</code> — Exact avatar or NPC handle; runtime-callback write only.<br><code>mutation</code>: <code>GameId</code> — Valid GameId&lt;mutation&gt;.<br><code>category?</code>: <code>GameId</code> — Optional GameId&lt;mutation_category&gt;; nil uses native default category selection.<br><code>use_vitamins?</code>: <code>boolean</code> — Defaults to true. | <code>CcbResult</code> — result `value` contains changed, before_count, after_count and accepted. | Mutate the explicit Character toward a permanent mutation using native rules. |
| <!-- ccb-lua-function:CcbMutationsApi.remove --><code>CcbMutationsApi.remove(character, mutation)</code> | <code>character</code>: <code>GameHandle</code> — Exact avatar or NPC handle; runtime-callback write only.<br><code>mutation</code>: <code>GameId</code> — GameId&lt;mutation&gt;. | <code>CcbResult</code> — result `value` contains the removed snapshot and remaining present flag. | Remove a permanent mutation and synchronize base-trait bookkeeping and native events. An absent permanent mutation returns not_permanent. This is not legacy unset_mutation semantics. |
| <!-- ccb-lua-function:CcbMutationsApi.remove_category --><code>CcbMutationsApi.remove_category(character, category)</code> | <code>character</code>: <code>GameHandle</code> — Exact avatar or NPC handle; runtime-callback write only.<br><code>category</code>: <code>GameId</code> — Valid GameId&lt;mutation_category&gt;. | <code>CcbResult</code> — result `value` contains category, removed GameId&lt;mutation&gt;[] and removed_count. | Remove all mutations of a category using native unset semantics, without purifier downgrades. |
| <!-- ccb-lua-function:CcbMutationsApi.remove_type --><code>CcbMutationsApi.remove_type(character, mutation_type)</code> | <code>character</code>: <code>GameHandle</code> — Exact Character handle.<br><code>mutation_type</code>: <code>string</code> — Nonempty, NUL-free mutation type, at most 256 bytes. | <code>CcbResult</code> — result `value` is CcbMutationTypeRemoval. | Remove all mutations of a type from the explicit avatar or NPC; runtime-callback write only. Uses native unset semantics, without purifier downgrades or restoring prerequisites. Unknown types succeed with an empty result. Invalid types raise invalid_argument; expired, wrong-kind or stale handles return the normal GameHandle error envelope. |
| <!-- ccb-lua-function:CcbMutationsApi.replace --><code>CcbMutationsApi.replace(character, mutation, variant)</code> | <code>character</code>: <code>GameHandle</code> — Exact avatar or NPC handle; runtime-callback write only.<br><code>mutation</code>: <code>GameId</code> — GameId&lt;mutation&gt;.<br><code>variant?</code>: <code>string</code> — Native variant selection; unknown or omitted variants use native fallback. | <code>CcbResult</code> — result `value` contains present and variant. | Replace other mutations sharing any type, then apply the requested mutation using native set semantics. Keeps base-trait bookkeeping and adds no gain/loss events; native hooks still apply. |
| <!-- ccb-lua-function:CcbMutationsApi.set_active --><code>CcbMutationsApi.set_active(character, mutation, active, retrigger)</code> | <code>character</code>: <code>GameHandle</code> — Exact avatar or NPC handle; runtime-callback write only.<br><code>mutation</code>: <code>GameId</code> — GameId&lt;mutation&gt;.<br><code>active</code>: <code>boolean</code><br><code>retrigger?</code>: <code>boolean</code> — Invoke activation/deactivation again even if already in the requested state; defaults to false. Repeated calls may consume resources or run callbacks. | <code>CcbResult</code> — result `value` contains before, after, requested, accepted and present. | Request an activatable permanent mutation's state, skipping an already-satisfied state. Not-permanent or non-activatable mutations return errors; accepted indicates the resulting state. |
| <!-- ccb-lua-function:CcbMutationsApi.set_purifiable --><code>CcbMutationsApi.set_purifiable(character, mutation, purifiable)</code> | <code>character</code>: <code>GameHandle</code> — Exact avatar or NPC handle.<br><code>mutation</code>: <code>GameId</code> — GameId&lt;mutation&gt;.<br><code>purifiable</code>: <code>boolean</code> | <code>CcbResult</code> — result `value` contains present, before, after and changed booleans. | Set a present mutation's intrinsic purifiability override; runtime-callback write only. Absent mutations are unchanged. The definition's own non-purifiable flag still applies. |
| <!-- ccb-lua-function:CcbMutationsApi.set_variant --><code>CcbMutationsApi.set_variant(character, id, variant)</code> | <code>character</code>: <code>GameHandle</code> — Exact avatar or NPC handle.<br><code>id</code>: <code>GameId</code> — GameId&lt;mutation&gt;.<br><code>variant</code>: <code>string</code> — Variant identifier for the mutation. | <code>CcbResult</code> | none |

### CcbNativeHookCharacterRecurringSpec

<!-- ccb-lua-class:CcbNativeHookCharacterRecurringSpec -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:21985</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L21985)

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>hook_id</code> | <code>string</code> | none |
| <code>interval</code> | <code>integer&#124;fun(p: table&lt;string, any&gt;): integer</code> | none |
| <code>deact_key?</code> | <code>string</code> | none |
| <code>legacy_due_key?</code> | <code>string</code> | none |
| <code>avatar_only?</code> | <code>boolean</code> | none |

### CcbNativeHookDefineSpec

<!-- ccb-lua-class:CcbNativeHookDefineSpec -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:21974</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L21974)

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Canonical hook ID (`<prefix>:<domain>.<action>`). |
| <code>kind</code> | <code>&#x27;action&#x27;&#124;&#x27;query&#x27;&#124;&#x27;event&#x27;</code> | none |
| <code>params</code> | <code>table&lt;string, any&gt;</code> | Parameter schema table (required; `{}` when parameterless). |
| <code>when?</code> | <code>fun(p: table&lt;string, any&gt;): boolean</code> | none |
| <code>run?</code> | <code>fun(p: table&lt;string, any&gt;): ...</code> | none |

### CcbNativeHookFrozenEntry

<!-- ccb-lua-class:CcbNativeHookFrozenEntry -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:21998</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L21998)

**Fields (13):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |
| <code>slot_id</code> | <code>integer</code> | none |
| <code>kind</code> | <code>&#x27;action&#x27;&#124;&#x27;query&#x27;&#124;&#x27;event&#x27;</code> | none |
| <code>params</code> | <code>table&lt;string, any&gt;</code> | none |
| <code>owner_mod_id</code> | <code>string</code> | none |
| <code>when_owner_mod_id</code> | <code>string</code> | none |
| <code>run_owner_mod_id</code> | <code>string</code> | none |
| <code>single_state</code> | <code>boolean</code> | none |
| <code>when_fn?</code> | <code>fun(p: table&lt;string, any&gt;): boolean</code> | none |
| <code>run_fn?</code> | <code>fun(p: table&lt;string, any&gt;): ...</code> | none |
| <code>wrappers?</code> | <code>(fun(next_fn: fun(p: table&lt;string, any&gt;): ..., p: table&lt;string, any&gt;): ...)[]</code> | none |
| <code>listeners?</code> | <code>(fun(p: table&lt;string, any&gt;))[]</code> | none |
| <code>has_conflicts</code> | <code>boolean</code> | none |

### CcbNativeHookFrozenSnapshot

<!-- ccb-lua-class:CcbNativeHookFrozenSnapshot -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:22013</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L22013)

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>caller_mod_id</code> | <code>string</code> | none |
| <code>hooks</code> | <code>table&lt;string, CcbNativeHookFrozenEntry&gt;</code> | none |

### CcbNativeHookOverrideSpec

<!-- ccb-lua-class:CcbNativeHookOverrideSpec -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:21981</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L21981)

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>when?</code> | <code>fun(p: table&lt;string, any&gt;): boolean</code> | none |
| <code>run?</code> | <code>fun(p: table&lt;string, any&gt;): ...</code> | none |

### CcbNativeHookScheduleOpts

<!-- ccb-lua-class:CcbNativeHookScheduleOpts -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:21992</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L21992)

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>scope?</code> | <code>&#x27;world&#x27;&#124;&#x27;character&#x27;</code> | none |
| <code>actor?</code> | <code>GameHandle</code> | none |
| <code>participants?</code> | <code>table&lt;string, GameHandle&gt;</code> | none |
| <code>interval_turns?</code> | <code>integer</code> | none |

### CcbNearEarthOrbitElements

<!-- ccb-lua-class:CcbNearEarthOrbitElements -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:22137</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L22137)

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
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:22150</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L22150)

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>position_km</code> | <code>CcbEnvironmentModelVector</code> | Earth-centered inertial position in km. |
| <code>velocity_km_s</code> | <code>CcbEnvironmentModelVector</code> | Earth-centered inertial velocity in km/s. |
| <code>altitude_km</code> | <code>number</code> | Radial altitude above the 6371 km reference sphere. |
| <code>period_s</code> | <code>number</code> | Orbital period in seconds. |

### CcbNearbyMonsterCountOptions

<!-- ccb-lua-class:CcbNearbyMonsterCountOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:20973</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L20973)

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>radius?</code> | <code>integer</code> | Native game distance in 0..1000; defaults to 1000. |
| <code>attitude?</code> | <code>&#x27;hostile&#x27;&#124;&#x27;friendly&#x27;&#124;&#x27;both&#x27;</code> | Native monster attitude relative to the active player; defaults to hostile. |

### CcbNearbyMonstersResult

<!-- ccb-lua-class:CcbNearbyMonstersResult -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:20944</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L20944) · **Inherits:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>value?</code> | <code>GameHandle[]</code> | none |

### CcbNeedsApi

<!-- ccb-lua-class:CcbNeedsApi -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:16978</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L16978)

**Methods and Functions (32):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:CcbNeedsApi.add_morale --><code>CcbNeedsApi.add_morale(character, type, bonus, options)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character.<br><code>type</code>: <code>GameId</code> — GameId&lt;morale&gt;.<br><code>bonus</code>: <code>integer</code> — Morale bonus magnitude.<br><code>options?</code>: <code>CcbNeedsMoraleOptions</code> | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbNeedsApi.clear_morale --><code>CcbNeedsApi.clear_morale(character)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character. | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbNeedsApi.daily_calories --><code>CcbNeedsApi.daily_calories(character, day, kind)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character.<br><code>day?</code>: <code>integer</code> — Optional day offset.<br><code>kind?</code>: <code>string</code> — Optional calorie bucket selector. | <code>CcbResult</code> — result `value` is the daily calorie snapshot. | none |
| <!-- ccb-lua-function:CcbNeedsApi.fall_asleep --><code>CcbNeedsApi.fall_asleep(character, duration)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character.<br><code>duration</code>: <code>TimeDuration</code> — Native requested sleep duration. | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbNeedsApi.fill_stomach --><code>CcbNeedsApi.fill_stomach(character, capacity_fraction, calories_per_ml)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character.<br><code>capacity_fraction</code>: <code>number</code> — Target fraction of native stomach capacity.<br><code>calories_per_ml</code>: <code>number</code> — Kilocalories added per additional milliliter. | <code>CcbResult</code> — result value is the added volume in milliliters, or zero when already full enough. | none |
| <!-- ccb-lua-function:CcbNeedsApi.get --><code>CcbNeedsApi.get(character)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character. | <code>CcbResult</code> — result value is the detached native needs snapshot, including thirst, stamina/stamina_max, oxygen/oxygen_max and stored_kcal. | none |
| <!-- ccb-lua-function:CcbNeedsApi.get_base_pain --><code>CcbNeedsApi.get_base_pain(creature)</code> | <code>creature</code>: <code>GameHandle</code> — Exact live Creature handle (Character or monster). | <code>CcbResult</code> — result `value` is integer base pain. | Read raw base pain (`Creature::get_pain()`) excluding wound pain. |
| <!-- ccb-lua-function:CcbNeedsApi.get_gut_calories --><code>CcbNeedsApi.get_gut_calories(character)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character. | <code>CcbResult</code> — result `value` is current stomach/gut kilocalories. | none |
| <!-- ccb-lua-function:CcbNeedsApi.get_gut_vitamin --><code>CcbNeedsApi.get_gut_vitamin(character, id)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character.<br><code>id</code>: <code>GameId</code> — GameId&lt;vitamin&gt;. | <code>CcbResult</code> — result `value` is stomach/gut vitamin amount. | none |
| <!-- ccb-lua-function:CcbNeedsApi.get_vitamin --><code>CcbNeedsApi.get_vitamin(character, id)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character handle.<br><code>id</code>: <code>GameId</code> — GameId&lt;vitamin&gt;. | <code>CcbResult</code> — result `value` is the current vitamin amount. | none |
| <!-- ccb-lua-function:CcbNeedsApi.modify --><code>CcbNeedsApi.modify(character, deltas)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character.<br><code>deltas</code>: <code>CcbNeedsSetOptions</code> — Signed need deltas to apply. | <code>CcbResult</code> — result `value` contains before and after needs snapshots. | none |
| <!-- ccb-lua-function:CcbNeedsApi.modify_base_pain --><code>CcbNeedsApi.modify_base_pain(creature, delta)</code> | <code>creature</code>: <code>GameHandle</code> — Exact live Creature handle (Character or monster).<br><code>delta</code>: <code>integer</code> — Signed change to base pain. | <code>CcbResult</code> — result `value` is the updated base pain. | Adjust raw base pain directly, clamping at zero. |
| <!-- ccb-lua-function:CcbNeedsApi.modify_calories --><code>CcbNeedsApi.modify_calories(character, delta, ignore_weariness)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character handle.<br><code>delta</code>: <code>integer</code> — Signed kilocalorie change whose multiplication by 1000 fits the native signed-int calorie unit.<br><code>ignore_weariness?</code>: <code>boolean</code> — Skip the weariness adjustment when true. | <code>CcbResult</code> — result `value` contains before and after needs snapshots and the applied delta. | Adjust stored calories through native calorie accounting. |
| <!-- ccb-lua-function:CcbNeedsApi.modify_gut_calories --><code>CcbNeedsApi.modify_gut_calories(character, delta)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character.<br><code>delta</code>: <code>integer</code> — Signed stomach/gut kilocalories delta. | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbNeedsApi.modify_gut_vitamin --><code>CcbNeedsApi.modify_gut_vitamin(character, id, delta)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character.<br><code>id</code>: <code>GameId</code> — GameId&lt;vitamin&gt;.<br><code>delta</code>: <code>integer</code> — Signed stomach/gut vitamin delta. | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbNeedsApi.modify_health --><code>CcbNeedsApi.modify_health(character, deltas)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character handle.<br><code>deltas</code>: <code>CcbHealthDeltas</code> — At least one adjustment must be supplied. | <code>CcbResult</code> — result `value` contains before and after health snapshots. | Apply the supplied health adjustments through native Character setters. |
| <!-- ccb-lua-function:CcbNeedsApi.modify_pain --><code>CcbNeedsApi.modify_pain(character, delta)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character.<br><code>delta</code>: <code>integer</code> — Native signed-int pain change. | <code>CcbResult</code> | Apply a signed pain change through native Character rules, including pain resistance. |
| <!-- ccb-lua-function:CcbNeedsApi.modify_raw_pain --><code>CcbNeedsApi.modify_raw_pain(character, delta)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character handle.<br><code>delta</code>: <code>integer</code> — Signed change to raw pain. | <code>CcbResult</code> — result `value` is the updated raw pain. | Adjust raw pain through the native setter, ignoring pain resistance. |
| <!-- ccb-lua-function:CcbNeedsApi.modify_sleep --><code>CcbNeedsApi.modify_sleep(character, adjustments)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character.<br><code>adjustments</code>: <code>CcbNeedsSleepAdjustments</code> | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbNeedsApi.modify_vitamin --><code>CcbNeedsApi.modify_vitamin(character, id, delta)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character handle.<br><code>id</code>: <code>GameId</code> — GameId&lt;vitamin&gt;.<br><code>delta</code>: <code>integer</code> | <code>CcbResult</code> — result `value` contains before and after vitamin levels. | Adjust one Character's vitamin level through native clamping and daily tracking. |
| <!-- ccb-lua-function:CcbNeedsApi.morale --><code>CcbNeedsApi.morale(character, type)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character.<br><code>type?</code>: <code>GameId</code> — Optional GameId&lt;morale&gt;; omitted returns aggregate morale state. | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbNeedsApi.relieve_pain --><code>CcbNeedsApi.relieve_pain(character, amount, thermal_relief, duration)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character handle.<br><code>amount</code>: <code>integer</code> — Non-negative pain relief budget.<br><code>thermal_relief</code>: <code>GameId</code> — GameId&lt;effect&gt; of the thermal pain relief effect.<br><code>duration</code>: <code>TimeDuration</code> — Duration for any applied thermal pain relief effect. | <code>CcbResult</code> — result `value` is boolean. | Relieve character pain using a budget that lowers base pain first and spills remainder into a thermal pain relief effect. |
| <!-- ccb-lua-function:CcbNeedsApi.remove_morale --><code>CcbNeedsApi.remove_morale(character, type)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character.<br><code>type</code>: <code>GameId</code> — GameId&lt;morale&gt;. | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbNeedsApi.reset_sleep --><code>CcbNeedsApi.reset_sleep(character, scope)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character.<br><code>scope</code>: <code>string</code> — Sleep counter scope to reset ('daily', 'continuous', or 'all'). | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbNeedsApi.set --><code>CcbNeedsApi.set(character, values)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character.<br><code>values</code>: <code>CcbNeedsSetOptions</code> | <code>CcbResult</code> — result value contains before and after needs snapshots. | Assign the supplied fields through their native setters. At least one field is required; native clamps still apply. |
| <!-- ccb-lua-function:CcbNeedsApi.set_base_pain --><code>CcbNeedsApi.set_base_pain(creature, amount)</code> | <code>creature</code>: <code>GameHandle</code> — Exact live Creature handle (Character or monster).<br><code>amount</code>: <code>integer</code> — Target non-negative base pain. | <code>CcbResult</code> — result `value` is the updated base pain. | Assign raw base pain directly via native `Creature::set_pain()`. |
| <!-- ccb-lua-function:CcbNeedsApi.set_calories --><code>CcbNeedsApi.set_calories(character, kcal)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character.<br><code>kcal</code>: <code>integer</code> — Target stored kilocalories. | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbNeedsApi.set_gut_calories --><code>CcbNeedsApi.set_gut_calories(character, kcal)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character.<br><code>kcal</code>: <code>integer</code> — Target stomach/gut kilocalories. | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbNeedsApi.set_gut_vitamin --><code>CcbNeedsApi.set_gut_vitamin(character, id, amount)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character.<br><code>id</code>: <code>GameId</code> — GameId&lt;vitamin&gt;.<br><code>amount</code>: <code>integer</code> — Target stomach/gut vitamin amount. | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbNeedsApi.set_health --><code>CcbNeedsApi.set_health(character, adjustments)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character.<br><code>adjustments</code>: <code>CcbNeedsHealthAdjustments</code> | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbNeedsApi.set_vitamin --><code>CcbNeedsApi.set_vitamin(character, id, amount)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character handle.<br><code>id</code>: <code>GameId</code> — GameId&lt;vitamin&gt;.<br><code>amount</code>: <code>integer</code> — Requested vitamin level before native clamping. | <code>CcbResult</code> — result `value` contains before and after vitamin levels. | none |
| <!-- ccb-lua-function:CcbNeedsApi.vomit --><code>CcbNeedsApi.vomit(character)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character. | <code>CcbResult</code> | none |

### CcbNeedsHealthAdjustments

<!-- ccb-lua-class:CcbNeedsHealthAdjustments -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:16972</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L16972)

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>lifestyle?</code> | <code>integer</code> | Target lifestyle value. |
| <code>daily_health?</code> | <code>integer</code> | Target daily health value. |
| <code>daily_health_cap?</code> | <code>integer</code> | Target daily health cap. |
| <code>health_tally?</code> | <code>integer</code> | Target health tally. |

### CcbNeedsMoraleOptions

<!-- ccb-lua-class:CcbNeedsMoraleOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:16962</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L16962)

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>maximum_bonus?</code> | <code>integer</code> | Maximum stacked bonus. |
| <code>duration?</code> | <code>TimeDuration</code> | Effect duration. |
| <code>decay_start?</code> | <code>TimeDuration</code> | Duration before decay starts. |
| <code>capped?</code> | <code>boolean</code> | Whether bonus stacking is capped. |

### CcbNeedsSetOptions

<!-- ccb-lua-class:CcbNeedsSetOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:17068</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L17068)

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
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:16968</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L16968)

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>daily?</code> | <code>TimeDuration</code> | Daily sleep delta. |
| <code>continuous?</code> | <code>TimeDuration</code> | Continuous sleep delta. |

### CcbNpcAiRulesSnapshot

<!-- ccb-lua-class:CcbNpcAiRulesSnapshot -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:17834</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L17834)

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
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:18148</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L18148)

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>items</code> | <code>CcbNpcClassSnapshot[]</code> | none |
| <code>offset</code> | <code>integer</code> | none |
| <code>limit</code> | <code>integer</code> | none |
| <code>total</code> | <code>integer</code> | none |
| <code>returned</code> | <code>integer</code> | none |
| <code>has_more</code> | <code>boolean</code> | none |

### CcbNpcClassSnapshot

<!-- ccb-lua-class:CcbNpcClassSnapshot -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:18143</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L18143)

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>GameId</code> | GameId&lt;npc_class&gt; |
| <code>name</code> | <code>string</code> | none |
| <code>job_description</code> | <code>string</code> | none |

### CcbNpcControlMenuResult

<!-- ccb-lua-class:CcbNpcControlMenuResult -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:18156</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L18156)

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>changed</code> | <code>boolean</code> | Whether avatar control transferred to another character. |
| <code>speaker_id_before</code> | <code>integer</code> | Active avatar character id before the menu opened. |
| <code>speaker_id_after</code> | <code>integer</code> | Active avatar character id after the menu closed. |
| <code>handles_invalidated</code> | <code>boolean</code> | Whether live handles were invalidated due to control transfer. |

### CcbNpcGroomingApi

<!-- ccb-lua-class:CcbNpcGroomingApi -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:18068</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L18068)

**Methods and Functions (2):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:CcbNpcGroomingApi.open_style --><code>CcbNpcGroomingApi.open_style(provider, client, area)</code> | <code>provider</code>: <code>GameHandle</code> — Exact NPC provider handle.<br><code>client</code>: <code>GameHandle</code> — Exact active avatar handle; required, no fallback.<br><code>area</code>: <code>&#x27;hair&#x27;&#124;&#x27;beard&#x27;</code> | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbNpcGroomingApi.provide --><code>CcbNpcGroomingApi.provide(provider, client, service)</code> | <code>provider</code>: <code>GameHandle</code> — Exact NPC provider handle.<br><code>client</code>: <code>GameHandle</code> — Exact active avatar handle; required, no fallback.<br><code>service</code>: <code>&#x27;haircut&#x27;&#124;&#x27;shave&#x27;</code> | <code>CcbResult</code> | none |

### CcbNpcMedicalApi

<!-- ccb-lua-class:CcbNpcMedicalApi -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:18050</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L18050)

**Methods and Functions (3):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:CcbNpcMedicalApi.open_bionic_service --><code>CcbNpcMedicalApi.open_bionic_service(provider, operation, patient)</code> | <code>provider</code>: <code>GameHandle</code> — Exact NPC provider handle.<br><code>operation</code>: <code>&#x27;install&#x27;&#124;&#x27;remove&#x27;</code><br><code>patient</code>: <code>GameHandle</code> — Exact Character handle, including the provider; no ally restriction or implicit avatar fallback. | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbNpcMedicalApi.provide_aid --><code>CcbNpcMedicalApi.provide_aid(provider, patient, level, include_allies)</code> | <code>provider</code>: <code>GameHandle</code> — Exact NPC provider handle.<br><code>patient</code>: <code>GameHandle</code> — Exact active avatar handle; required, no avatar fallback.<br><code>level?</code>: <code>&#x27;basic&#x27;&#124;&#x27;advanced&#x27;</code><br><code>include_allies?</code>: <code>boolean</code> | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbNpcMedicalApi.repair_bionic_limbs --><code>CcbNpcMedicalApi.repair_bionic_limbs(provider, patient)</code> | <code>provider</code>: <code>GameHandle</code> — Exact NPC provider handle.<br><code>patient</code>: <code>GameHandle</code> — Exact active avatar handle; required, no fallback. | <code>CcbResult</code> | none |

### CcbNpcMissionActionResult

<!-- ccb-lua-class:CcbNpcMissionActionResult -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:17977</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L17977)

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
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:17971</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L17971)

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>mission</code> | <code>CcbNpcMissionSnapshot</code> | Newly assigned mission. |
| <code>owner</code> | <code>GameHandle</code> | Exact avatar owner used for assignment. |
| <code>before</code> | <code>CcbNpcMissionsState</code> | State before assignment. |
| <code>after</code> | <code>CcbNpcMissionsState</code> | State after assignment. |

### CcbNpcMissionOfferResult

<!-- ccb-lua-class:CcbNpcMissionOfferResult -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:17966</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L17966)

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>mission</code> | <code>CcbNpcMissionSnapshot</code> | Newly offered mission. |
| <code>before</code> | <code>CcbNpcMissionsState</code> | State before offering the mission. |
| <code>after</code> | <code>CcbNpcMissionsState</code> | State after offering the mission. |

### CcbNpcMissionPage

<!-- ccb-lua-class:CcbNpcMissionPage -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:17920</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L17920)

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>items</code> | <code>CcbNpcMissionSnapshot[]</code> | Dense live mission snapshots in native order. |
| <code>total</code> | <code>integer</code> | Number of live entries belonging to the provider. |
| <code>returned</code> | <code>integer</code> | Number of live entries returned in `items`. |
| <code>truncated</code> | <code>boolean</code> | True when the bounded result omitted source entries. |

### CcbNpcMissionSnapshot

<!-- ccb-lua-class:CcbNpcMissionSnapshot -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:17907</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L17907)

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
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:17987</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L17987)

**Methods and Functions (15):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:CcbNpcMissionsApi.add_assigned --><code>CcbNpcMissionsApi.add_assigned(provider, owner, mission)</code> | <code>provider</code>: <code>GameHandle</code> — Exact live NPC provider handle.<br><code>owner</code>: <code>GameHandle</code> — Exact avatar owner handle; no ambient avatar is selected.<br><code>mission</code>: <code>GameId</code> — GameId&lt;mission&gt; definition to reserve and assign. | <code>CcbResult</code> — result `value` is a CcbNpcMissionAssignmentResult. | none |
| <!-- ccb-lua-function:CcbNpcMissionsApi.assign_selected --><code>CcbNpcMissionsApi.assign_selected(provider, owner)</code> | <code>provider</code>: <code>GameHandle</code> — Exact live NPC provider handle.<br><code>owner</code>: <code>GameHandle</code> — Exact live avatar or active remotely controlled dialogue participant. | <code>CcbResult</code> — result `value` is a CcbNpcMissionActionResult. | none |
| <!-- ccb-lua-function:CcbNpcMissionsApi.assigned_for_owner --><code>CcbNpcMissionsApi.assigned_for_owner(provider, owner)</code> | <code>provider</code>: <code>GameHandle</code> — Exact live NPC provider handle.<br><code>owner</code>: <code>GameHandle</code> — Exact live avatar or active remotely controlled dialogue participant. | <code>CcbResult</code> — result `value` is the owner's assigned CcbNpcMissionPage, matching native dialogue mission ownership. | none |
| <!-- ccb-lua-function:CcbNpcMissionsApi.available_count --><code>CcbNpcMissionsApi.available_count(provider)</code> | <code>provider</code>: <code>GameHandle</code> — Exact live NPC provider handle. | <code>CcbResult</code> — result `value` counts live, unassigned missions offered by this NPC, matching native dialogue filtering. | none |
| <!-- ccb-lua-function:CcbNpcMissionsApi.claim_selected_reward --><code>CcbNpcMissionsApi.claim_selected_reward(provider, owner)</code> | <code>provider</code>: <code>GameHandle</code> — Exact live NPC provider handle.<br><code>owner</code>: <code>GameHandle</code> — Exact live avatar or active remotely controlled dialogue participant. | <code>CcbResult</code> — result `value` is a CcbNpcMissionActionResult; `error.code` is `no_generic_reward`, `already_claimed`, `not_successful`, or `reward_overflow` when claim preflight rejects. | none |
| <!-- ccb-lua-function:CcbNpcMissionsApi.clear_selected --><code>CcbNpcMissionsApi.clear_selected(provider, owner)</code> | <code>provider</code>: <code>GameHandle</code> — Exact live NPC provider handle.<br><code>owner</code>: <code>GameHandle</code> — Exact live avatar or active remotely controlled dialogue participant. | <code>CcbResult</code> — result `value` is a CcbNpcMissionActionResult. | none |
| <!-- ccb-lua-function:CcbNpcMissionsApi.fail_selected --><code>CcbNpcMissionsApi.fail_selected(provider, owner)</code> | <code>provider</code>: <code>GameHandle</code> — Exact live NPC provider handle.<br><code>owner</code>: <code>GameHandle</code> — Exact live avatar or active remotely controlled dialogue participant. | <code>CcbResult</code> — result `value` is a CcbNpcMissionActionResult. | none |
| <!-- ccb-lua-function:CcbNpcMissionsApi.offer --><code>CcbNpcMissionsApi.offer(provider, mission)</code> | <code>provider</code>: <code>GameHandle</code> — Exact live NPC provider handle.<br><code>mission</code>: <code>GameId</code> — GameId&lt;mission&gt; definition to reserve and offer. | <code>CcbResult</code> — result `value` is a CcbNpcMissionOfferResult. | none |
| <!-- ccb-lua-function:CcbNpcMissionsApi.open_selected_reward_trade --><code>CcbNpcMissionsApi.open_selected_reward_trade(provider, owner)</code> | <code>provider</code>: <code>GameHandle</code> — Exact live NPC provider handle used as native dialogue beta.<br><code>owner</code>: <code>GameHandle</code> — Exact active avatar or active remotely controlled dialogue participant. | <code>CcbResult</code> — result `value` is true when the native reward trade opens or is queued for the current dialogue. The reward is credited once. A standalone local call with a missing selection retains the native diagnostic path. | none |
| <!-- ccb-lua-function:CcbNpcMissionsApi.select --><code>CcbNpcMissionsApi.select(provider, token)</code> | <code>provider</code>: <code>GameHandle</code> — Exact live NPC provider handle.<br><code>token</code>: <code>MissionToken</code> — Exact mission-instance token offered or assigned by this provider. | <code>CcbResult</code> — result `value` is a CcbNpcMissionsStateResult. | none |
| <!-- ccb-lua-function:CcbNpcMissionsApi.selected_condition --><code>CcbNpcMissionsApi.selected_condition(provider, owner, predicate)</code> | <code>provider</code>: <code>GameHandle</code> — Exact live NPC provider handle.<br><code>owner</code>: <code>GameHandle</code> — Exact live avatar or active remotely controlled dialogue participant for native mission goal checks.<br><code>predicate</code>: <code>CcbNpcSelectedMissionPredicate</code> — Native selected-mission predicate to evaluate. | <code>CcbResult</code> — result `value` is boolean; missing or stale selections return false. Live selected pointers are evaluated even if they are not in this provider's mission collections. | none |
| <!-- ccb-lua-function:CcbNpcMissionsApi.selected_has_generic_rewards --><code>CcbNpcMissionsApi.selected_has_generic_rewards(provider)</code> | <code>provider</code>: <code>GameHandle</code> — Exact live NPC provider handle. | <code>CcbResult</code> — result Boolean matches the native condition; an empty selection returns true, stale nonempty selection errors, and native debugmsg logging is omitted. | none |
| <!-- ccb-lua-function:CcbNpcMissionsApi.selected_has_goal --><code>CcbNpcMissionsApi.selected_has_goal(provider, goal)</code> | <code>provider</code>: <code>GameHandle</code> — Exact live NPC provider handle.<br><code>goal</code>: <code>CcbNpcMissionGoal</code> — Native mission goal enum name. | <code>CcbResult</code> — result `value` is boolean; a missing or stale selection returns false. | none |
| <!-- ccb-lua-function:CcbNpcMissionsApi.state --><code>CcbNpcMissionsApi.state(provider)</code> | <code>provider</code>: <code>GameHandle</code> — Exact live NPC provider handle; no ambient provider is selected. | <code>CcbResult</code> — result `value` is a CcbNpcMissionsState. | none |
| <!-- ccb-lua-function:CcbNpcMissionsApi.succeed_selected --><code>CcbNpcMissionsApi.succeed_selected(provider, owner, force)</code> | <code>provider</code>: <code>GameHandle</code> — Exact live NPC provider handle.<br><code>owner</code>: <code>GameHandle</code> — Exact live avatar or active remotely controlled dialogue participant.<br><code>force?</code>: <code>boolean</code> — Explicit incomplete-goal success override. | <code>CcbResult</code> — result `value` is a CcbNpcMissionActionResult. | none |

### CcbNpcMissionsState

<!-- ccb-lua-class:CcbNpcMissionsState -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:17926</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L17926)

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
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:17962</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L17962)

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>before</code> | <code>CcbNpcMissionsState</code> | State before selecting a mission. |
| <code>after</code> | <code>CcbNpcMissionsState</code> | State after selecting a mission. |

### CcbNpcOpinion

<!-- ccb-lua-class:CcbNpcOpinion -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:17826</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L17826)

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>trust</code> | <code>integer</code> | none |
| <code>fear</code> | <code>integer</code> | none |
| <code>value</code> | <code>integer</code> | none |
| <code>anger</code> | <code>integer</code> | none |
| <code>owed</code> | <code>integer</code> | none |
| <code>sold</code> | <code>integer</code> | none |

### CcbNpcOrdersApi

<!-- ccb-lua-class:CcbNpcOrdersApi -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:18127</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L18127)

**Methods and Functions (4):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:CcbNpcOrdersApi.choose_combat_style --><code>CcbNpcOrdersApi.choose_combat_style(handle)</code> | <code>handle</code>: <code>GameHandle</code> — Exact NPC handle. | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbNpcOrdersApi.open_character_sheet --><code>CcbNpcOrdersApi.open_character_sheet(handle)</code> | <code>handle</code>: <code>GameHandle</code> — Exact NPC handle. | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbNpcOrdersApi.open_pickup_rules --><code>CcbNpcOrdersApi.open_pickup_rules(handle)</code> | <code>handle</code>: <code>GameHandle</code> — Exact NPC handle; ally membership is not required. | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbNpcOrdersApi.run --><code>CcbNpcOrdersApi.run(handle, order)</code> | <code>handle</code>: <code>GameHandle</code> — Exact NPC handle.<br><code>order</code>: <code>&#x27;dismount&#x27;&#124;&#x27;drop_carried_items&#x27;&#124;&#x27;drop_weapon&#x27;&#124;&#x27;wake&#x27;&#124;&#x27;clear_temporary_rules&#x27;&#124;&#x27;lead_to_safety&#x27;</code> | <code>CcbResult</code> | none |

### CcbNpcProviderState

<!-- ccb-lua-class:CcbNpcProviderState -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:17934</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L17934)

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
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:484</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L484)

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | none |
| <code>limit?</code> | <code>integer</code> | none |
| <code>query?</code> | <code>string</code> | none |

### CcbNpcRefusalResult

<!-- ccb-lua-class:CcbNpcRefusalResult -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:17955</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L17955)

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
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:17875</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L17875)

**Fields (7):**

| Field | Type | Description |
| --- | --- | --- |
| <code>token</code> | <code>MissionToken</code> | none |
| <code>uid</code> | <code>integer</code> | none |
| <code>id</code> | <code>GameId</code> | GameId&lt;mission&gt; |
| <code>assigned</code> | <code>boolean</code> | none |
| <code>in_progress</code> | <code>boolean</code> | none |
| <code>failed</code> | <code>boolean</code> | none |
| <code>has_generic_rewards</code> | <code>boolean</code> | none |

### CcbNpcSnapshot

<!-- ccb-lua-class:CcbNpcSnapshot -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:17844</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L17844)

**Fields (23):**

| Field | Type | Description |
| --- | --- | --- |
| <code>handle</code> | <code>GameHandle</code> | Exact live NPC handle. |
| <code>id</code> | <code>integer</code> | Native character identity; display-only. |
| <code>unique_id</code> | <code>string</code> | Stable unique NPC identity when present. |
| <code>assigned_missions_value</code> | <code>integer</code> | Native sum over every assigned mission, including finished entries until removed from the assigned list; not a paginated subtotal. |
| <code>name</code> | <code>string</code> | none |
| <code>display_name</code> | <code>string</code> | none |
| <code>position</code> | <code>TripointCoord</code> | none |
| <code>class</code> | <code>GameId</code> | GameId&lt;npc_class&gt; |
| <code>template</code> | <code>GameId&#124;nil</code> | GameId&lt;npc_template&gt; when present. |
| <code>faction</code> | <code>GameId&#124;nil</code> | GameId&lt;faction&gt; when present. |
| <code>attitude</code> | <code>GameId</code> | none |
| <code>attitude_name</code> | <code>string</code> | none |
| <code>has_assigned_camp</code> | <code>boolean</code> | none |
| <code>dead</code> | <code>boolean</code> | none |
| <code>enemy</code> | <code>boolean</code> | Native NPC enemy state (KILL or FLEE attitude). |
| <code>friendly</code> | <code>boolean</code> | Native is_friendly result against the global avatar. |
| <code>following</code> | <code>boolean</code> | Native FOLLOW or WAIT attitude. |
| <code>leader</code> | <code>boolean</code> | Native LEAD attitude. |
| <code>player_ally</code> | <code>boolean</code> | none |
| <code>first_topic</code> | <code>string</code> | none |
| <code>opinion</code> | <code>CcbNpcOpinion</code> | Stored opinion; no avatar lookup is performed. |
| <code>ai_rules</code> | <code>CcbNpcAiRulesSnapshot</code> | none |
| <code>dialogue_missions</code> | <code>CcbNpcDialogueMissions</code> | none |

### CcbNpcSpawnOptions

<!-- ccb-lua-class:CcbNpcSpawnOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:20923</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L20923)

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
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:18094</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L18094)

**Methods and Functions (3):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:CcbNpcTrainingApi.offerings --><code>CcbNpcTrainingApi.offerings(teacher, student)</code> | <code>teacher</code>: <code>GameHandle</code> — Exact Character/NPC teacher handle.<br><code>student</code>: <code>GameHandle</code> — Exact Character student handle. | <code>CcbResult</code> — result `value` is a detached CcbNpcTrainingOfferings snapshot. | none |
| <!-- ccb-lua-function:CcbNpcTrainingApi.start --><code>CcbNpcTrainingApi.start(teacher, students, subject)</code> | <code>teacher</code>: <code>GameHandle</code> — Exact Character/NPC teacher handle.<br><code>students</code>: <code>GameHandle[]</code> — Exact student handles.<br><code>subject</code>: <code>GameId</code> — GameId&lt;skill&#124;proficiency&#124;martial_art&#124;spell&gt; | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbNpcTrainingApi.start_selected --><code>CcbNpcTrainingApi.start_selected(provider, student, mode)</code> | <code>provider</code>: <code>GameHandle</code> — Exact NPC provider handle.<br><code>student</code>: <code>GameHandle</code> — Exact active avatar or active remotely controlled dialogue participant. In npc mode this participant teaches the NPC.<br><code>mode</code>: <code>&#x27;player&#x27;&#124;&#x27;seminar&#x27;&#124;&#x27;npc&#x27;</code> — Uses the NPC's selected course. Seminar mode lets the initiating player choose eligible nearby followers and themselves. | <code>CcbResult</code> — Activity flags describe current state. A remote seminar can queue participant selection and a paid course can queue payment before training starts. | none |

### CcbNpcTrainingOfferings

<!-- ccb-lua-class:CcbNpcTrainingOfferings -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:18081</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L18081)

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
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:18162</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L18162)

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>orders</code> | <code>CcbNpcOrdersApi</code> | none |
| <code>medical</code> | <code>CcbNpcMedicalApi</code> | none |
| <code>grooming</code> | <code>CcbNpcGroomingApi</code> | none |
| <code>training</code> | <code>CcbNpcTrainingApi</code> | none |
| <code>missions</code> | <code>CcbNpcMissionsApi</code> | none |
| <code>dialogue</code> | <code>CcbNpcDialogueActionsApi</code> | none |

**Methods and Functions (55):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:CcbNpcsApi.add_debt --><code>CcbNpcsApi.add_debt(handle, amount)</code> | <code>handle</code>: <code>GameHandle</code> — Exact NPC handle.<br><code>amount</code>: <code>integer</code> | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbNpcsApi.add_faction_rep --><code>CcbNpcsApi.add_faction_rep(handle, amount)</code> | <code>handle</code>: <code>GameHandle</code> — Exact NPC handle.<br><code>amount</code>: <code>integer</code> | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbNpcsApi.ai_rule_catalog --><code>CcbNpcsApi.ai_rule_catalog()</code> | none | <code>table</code> | none |
| <!-- ccb-lua-function:CcbNpcsApi.ai_rules --><code>CcbNpcsApi.ai_rules(handle)</code> | <code>handle</code>: <code>GameHandle</code> — Exact NPC handle. | <code>CcbResult</code> — result `value` is a CcbNpcAiRulesSnapshot. | none |
| <!-- ccb-lua-function:CcbNpcsApi.become_hostile --><code>CcbNpcsApi.become_hostile(handle)</code> | <code>handle</code>: <code>GameHandle</code> — Exact NPC handle. | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbNpcsApi.class --><code>CcbNpcsApi.class(id)</code> | <code>id</code>: <code>GameId</code> — GameId&lt;npc_class&gt; | <code>CcbNpcClassSnapshot</code> — snapshot Bare detached NPC-class definition snapshot. | none |
| <!-- ccb-lua-function:CcbNpcsApi.classes --><code>CcbNpcsApi.classes(options)</code> | <code>options?</code>: <code>CcbNpcQueryOptions</code> | <code>CcbNpcClassPage</code> — page Bare bounded NPC-class page. | none |
| <!-- ccb-lua-function:CcbNpcsApi.clear_stolen_item_claim --><code>CcbNpcsApi.clear_stolen_item_claim(handle)</code> | <code>handle</code>: <code>GameHandle</code> — Exact NPC handle. | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbNpcsApi.companion_state --><code>CcbNpcsApi.companion_state(handle)</code> | <code>handle</code>: <code>GameHandle</code> — Exact NPC handle. | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbNpcsApi.copy_ai_rules --><code>CcbNpcsApi.copy_ai_rules(target, source)</code> | <code>target</code>: <code>GameHandle</code> — Exact target NPC handle.<br><code>source</code>: <code>GameHandle</code> — Exact source NPC handle. | <code>CcbResult</code> | Copies AI rules only; does not re-equip or advance the NPC. Self-copy is a no-op. |
| <!-- ccb-lua-function:CcbNpcsApi.count_allies --><code>CcbNpcsApi.count_allies(global)</code> | <code>global?</code>: <code>boolean</code> | <code>integer</code> | none |
| <!-- ccb-lua-function:CcbNpcsApi.destinations --><code>CcbNpcsApi.destinations(handle)</code> | <code>handle</code>: <code>GameHandle</code> — Exact NPC handle. | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbNpcsApi.drop_stolen_items --><code>CcbNpcsApi.drop_stolen_items(handle)</code> | <code>handle</code>: <code>GameHandle</code> — Exact dialogue beta NPC whose faction owns the stolen items. | <code>CcbResult</code> — result Value.dropped reports whether any matching items were returned; matching items are recursively removed from the active avatar's inventory and placed at their current tile by the native operation. | none |
| <!-- ccb-lua-function:CcbNpcsApi.drop_weapon --><code>CcbNpcsApi.drop_weapon(handle)</code> | <code>handle</code>: <code>GameHandle</code> — Exact NPC handle. | <code>CcbResult</code> — result `value.dropped` is true only when a physical wielded item was dropped. | Run the native talk-effect drop on this NPC; hallucinations are ignored and even an unarmed call passes its null weapon to the map-drop path. |
| <!-- ccb-lua-function:CcbNpcsApi.find_unique --><code>CcbNpcsApi.find_unique(unique_id)</code> | <code>unique_id</code>: <code>string</code> — Explicit stable unique NPC id; no nearby/first lookup. | <code>CcbResult</code> — result `value` is a detached CcbNpcSnapshot. | none |
| <!-- ccb-lua-function:CcbNpcsApi.follow --><code>CcbNpcsApi.follow(follower, leader)</code> | <code>follower</code>: <code>GameHandle</code> — Exact live NPC.<br><code>leader</code>: <code>GameHandle</code> — Exact live Character leading the NPC. | <code>CcbResult</code> | Recruit an NPC through the native follower operation, including roster, faction, goals and cash transfer. |
| <!-- ccb-lua-function:CcbNpcsApi.follow_temporarily --><code>CcbNpcsApi.follow_temporarily(handle)</code> | <code>handle</code>: <code>GameHandle</code> — Exact NPC handle. | <code>CcbResult</code> | Clear prior mission, destination and guard goals without joining the player faction. |
| <!-- ccb-lua-function:CcbNpcsApi.get --><code>CcbNpcsApi.get(handle)</code> | <code>handle</code>: <code>GameHandle</code> — Exact live NPC handle. | <code>CcbResult</code> — result `value` is a detached CcbNpcSnapshot. | none |
| <!-- ccb-lua-function:CcbNpcsApi.has_follower_nearby --><code>CcbNpcsApi.has_follower_nearby(origin, class, radius)</code> | <code>origin</code>: <code>GameHandle</code> — Exact observer/Character/Creature handle.<br><code>class</code>: <code>GameId</code> — GameId&lt;npc_class&gt;<br><code>radius?</code>: <code>integer</code> | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbNpcsApi.has_role_nearby --><code>CcbNpcsApi.has_role_nearby(origin, role, radius)</code> | <code>origin</code>: <code>GameHandle</code> — Exact observer/Character/Creature handle.<br><code>role</code>: <code>string</code> — Role ID of at most 256 bytes; embedded NUL is rejected.<br><code>radius?</code>: <code>integer</code> — Same-z rl_dist radius; defaults to 48 and must be within 0..1000. | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbNpcsApi.join_player --><code>CcbNpcsApi.join_player(handle, avatar)</code> | <code>handle</code>: <code>GameHandle</code> — Exact NPC handle.<br><code>avatar</code>: <code>GameHandle</code> — Exact avatar owner handle; required, no global-player fallback. | <code>CcbResult</code> | Join the player faction, transfer cash and clear previous mission, destination and guard goals. |
| <!-- ccb-lua-function:CcbNpcsApi.lead_to --><code>CcbNpcsApi.lead_to(handle, goal)</code> | <code>handle</code>: <code>GameHandle</code> — Exact NPC handle.<br><code>goal</code>: <code>TripointCoord</code> | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbNpcsApi.leave_player --><code>CcbNpcsApi.leave_player(handle, avatar)</code> | <code>handle</code>: <code>GameHandle</code> — Exact NPC handle.<br><code>avatar</code>: <code>GameHandle</code> — Exact avatar owner handle; required, no global-player fallback. | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbNpcsApi.list --><code>CcbNpcsApi.list(options)</code> | <code>options?</code>: <code>CcbNpcQueryOptions</code> | <code>CcbResult</code> — result `value` is a bounded list of exact NPC snapshots. | none |
| <!-- ccb-lua-function:CcbNpcsApi.loaded --><code>CcbNpcsApi.loaded()</code> | none | <code>CcbResult</code> — result `value` is a dense CcbNpcSnapshot[] with exact generation-bound handles. | Complete loaded NPC snapshot in native scene iteration order, without ID sorting, visibility or allegiance filters. Capture once before moving NPCs; later position changes do not change the copied selection. |
| <!-- ccb-lua-function:CcbNpcsApi.make_neutral --><code>CcbNpcsApi.make_neutral(handle)</code> | <code>handle</code>: <code>GameHandle</code> — Exact NPC handle. | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbNpcsApi.make_thankful --><code>CcbNpcsApi.make_thankful(handle)</code> | <code>handle</code>: <code>GameHandle</code> — Exact NPC handle. | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbNpcsApi.modify_opinion --><code>CcbNpcsApi.modify_opinion(handle, deltas)</code> | <code>handle</code>: <code>GameHandle</code> — Exact NPC handle.<br><code>deltas</code>: <code>CcbNpcOpinion</code> | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbNpcsApi.offer_item --><code>CcbNpcsApi.offer_item(recipient, giver, item, use_item)</code> | <code>recipient</code>: <code>GameHandle</code> — Exact NPC recipient handle.<br><code>giver</code>: <code>GameHandle</code> — Exact Character giver handle; no avatar fallback.<br><code>item</code>: <code>GameHandle</code> — Exact item owned by giver.<br><code>use_item?</code>: <code>boolean</code> | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbNpcsApi.open_companion_missions --><code>CcbNpcsApi.open_companion_missions(handle, role)</code> | <code>handle</code>: <code>GameHandle</code> — Exact NPC handle.<br><code>role?</code>: <code>string</code> | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbNpcsApi.open_control_menu --><code>CcbNpcsApi.open_control_menu(avatar)</code> | <code>avatar?</code>: <code>GameHandle</code> — Optional exact avatar handle; when omitted, falls back to the primary active avatar. | <code>CcbResult</code> — result `value` is a CcbNpcControlMenuResult. | none |
| <!-- ccb-lua-function:CcbNpcsApi.open_dialogue --><code>CcbNpcsApi.open_dialogue(target, speaker, topic)</code> | <code>target</code>: <code>GameHandle&#124;CcbDialogueParticipant</code> — Exact NPC, talkative monster, or computer interlocutor (`GameHandle` or computer dialogue participant table).<br><code>speaker</code>: <code>GameHandle</code> — Exact avatar speaker; no global-avatar fallback.<br><code>topic?</code>: <code>string</code> — Optional registered topic id; when omitted, opens the target's default chat topics. | <code>CcbResult</code> — result `value` is a detached CcbNpcDialogueResult after synchronous UI teardown; it never carries a persistent or live dialogue session token. | none |
| <!-- ccb-lua-function:CcbNpcsApi.open_rules --><code>CcbNpcsApi.open_rules(handle)</code> | <code>handle</code>: <code>GameHandle</code> — Exact NPC handle; ally membership is not required. | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbNpcsApi.plan_travel --><code>CcbNpcsApi.plan_travel(handle, goal)</code> | <code>handle</code>: <code>GameHandle</code> — Exact NPC handle.<br><code>goal</code>: <code>TripointCoord</code> | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbNpcsApi.record_refusal --><code>CcbNpcsApi.record_refusal(handle, request)</code> | <code>handle</code>: <code>GameHandle</code> — Exact NPC handle.<br><code>request</code>: <code>CcbNpcRefusalRequest</code> — Exact legacy refusal category; applies the same native effect and duration as its talk effect. | <code>CcbResult</code> — result `value` is a CcbNpcRefusalResult; unsupported request strings are rejected. | none |
| <!-- ccb-lua-function:CcbNpcsApi.rename --><code>CcbNpcsApi.rename(handle, name)</code> | <code>handle</code>: <code>GameHandle</code> — Exact NPC handle.<br><code>name</code>: <code>string</code> | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbNpcsApi.request_talk --><code>CcbNpcsApi.request_talk(handle)</code> | <code>handle</code>: <code>GameHandle</code> — Exact NPC. | <code>CcbResult</code> — result Value.changed is false when already talking. Otherwise sets talk attitude and emits the native notification only when the NPC sees the avatar. | none |
| <!-- ccb-lua-function:CcbNpcsApi.set_ai_policy --><code>CcbNpcsApi.set_ai_policy(handle, family, rule)</code> | <code>handle</code>: <code>GameHandle</code> — Exact NPC handle.<br><code>family</code>: <code>&#x27;aim&#x27;&#124;&#x27;engagement&#x27;&#124;&#x27;cbm_recharge&#x27;&#124;&#x27;cbm_reserve&#x27;</code><br><code>rule</code>: <code>string</code> — Native rule id from the selected family's ai_rule_catalog() entry. | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbNpcsApi.set_ally_override --><code>CcbNpcsApi.set_ally_override(handle, rule, state)</code> | <code>handle</code>: <code>GameHandle</code> — Exact NPC handle.<br><code>rule</code>: <code>string</code><br><code>state</code>: <code>&#x27;inherit&#x27;&#124;&#x27;allow&#x27;&#124;&#x27;deny&#x27;</code> | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbNpcsApi.set_ally_rule --><code>CcbNpcsApi.set_ally_rule(handle, rule, enabled)</code> | <code>handle</code>: <code>GameHandle</code> — Exact NPC handle.<br><code>rule</code>: <code>string</code> — Native ally rule id from ai_rule_catalog().allies.<br><code>enabled?</code>: <code>boolean</code> — When omitted, toggle according to the effective rule (including overrides); before/after report the base flag. | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbNpcsApi.set_attitude --><code>CcbNpcsApi.set_attitude(handle, attitude)</code> | <code>handle</code>: <code>GameHandle</code> — Exact NPC handle.<br><code>attitude</code>: <code>string</code> | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbNpcsApi.set_class --><code>CcbNpcsApi.set_class(handle, class)</code> | <code>handle</code>: <code>GameHandle</code> — Exact NPC handle.<br><code>class</code>: <code>GameId</code> — GameId&lt;npc_class&gt; | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbNpcsApi.set_companion_role --><code>CcbNpcsApi.set_companion_role(handle, role)</code> | <code>handle</code>: <code>GameHandle</code> — Exact NPC handle.<br><code>role</code>: <code>string</code> | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbNpcsApi.set_faction --><code>CcbNpcsApi.set_faction(handle, faction)</code> | <code>handle</code>: <code>GameHandle</code> — Exact NPC handle.<br><code>faction</code>: <code>GameId</code> — GameId&lt;faction&gt; | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbNpcsApi.set_first_topic --><code>CcbNpcsApi.set_first_topic(handle, topic)</code> | <code>handle</code>: <code>GameHandle</code> — Exact NPC handle.<br><code>topic</code>: <code>string</code> — Explicit topic id. | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbNpcsApi.set_goal --><code>CcbNpcsApi.set_goal(handle, goal)</code> | <code>handle</code>: <code>GameHandle</code> — Exact NPC handle.<br><code>goal</code>: <code>TripointCoord</code> | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbNpcsApi.set_guard_position --><code>CcbNpcsApi.set_guard_position(handle, position)</code> | <code>handle</code>: <code>GameHandle</code> — Exact NPC handle.<br><code>position</code>: <code>TripointCoord</code> | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbNpcsApi.set_guarding --><code>CcbNpcsApi.set_guarding(handle, enabled)</code> | <code>handle</code>: <code>GameHandle</code> — Exact NPC handle.<br><code>enabled</code>: <code>boolean</code> | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbNpcsApi.set_radio_representative --><code>CcbNpcsApi.set_radio_representative(handle, avatar, enabled)</code> | <code>handle</code>: <code>GameHandle</code> — Exact NPC handle.<br><code>avatar</code>: <code>GameHandle</code> — Exact avatar owner handle; required, no global-player fallback.<br><code>enabled</code>: <code>boolean</code> | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbNpcsApi.start_fleeing --><code>CcbNpcsApi.start_fleeing(handle)</code> | <code>handle</code>: <code>GameHandle</code> — Exact NPC handle. | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbNpcsApi.start_mugging --><code>CcbNpcsApi.start_mugging(handle)</code> | <code>handle</code>: <code>GameHandle</code> — Exact NPC handle. | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbNpcsApi.stop_temporary_following --><code>CcbNpcsApi.stop_temporary_following(handle)</code> | <code>handle</code>: <code>GameHandle</code> — Exact NPC handle. | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbNpcsApi.take_control --><code>CcbNpcsApi.take_control(handle, avatar)</code> | <code>handle</code>: <code>GameHandle</code> — Exact allied NPC handle.<br><code>avatar</code>: <code>GameHandle</code> — Exact avatar owner handle; required, no global-player fallback. | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbNpcsApi.visible_allies --><code>CcbNpcsApi.visible_allies()</code> | none | <code>CcbResult</code> — result `value` is a dense CcbNpcSnapshot[] with exact live handles. | Loaded scene NPCs allied to the player and visible to the active player view. Preserves native scene iteration order; a complete snapshot, not the persistent follower roster. |
| <!-- ccb-lua-function:CcbNpcsApi.warn_player_departure --><code>CcbNpcsApi.warn_player_departure(handle)</code> | <code>handle</code>: <code>GameHandle</code> — Exact NPC handle. | <code>CcbResult</code> | none |

### CcbOfferedSkills

<!-- ccb-lua-class:CcbOfferedSkills -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:18878</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L18878)

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>items</code> | <code>GameId[]</code> | Detached skill ids, at most 256 entries. |
| <code>total</code> | <code>integer</code> | Number of teachable skills before truncation. |
| <code>returned</code> | <code>integer</code> | Number of returned ids. |
| <code>truncated</code> | <code>boolean</code> | Whether additional ids were omitted. |

### CcbOptionsApi

<!-- ccb-lua-class:CcbOptionsApi -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:16272</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L16272)

**Methods and Functions (1):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:CcbOptionsApi.get --><code>CcbOptionsApi.get(name)</code> | <code>name</code>: <code>string</code> — Native option key name. | <code>string</code> — Serialized native option value. | none |

### CcbOvermapApi

<!-- ccb-lua-class:CcbOvermapApi -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:924</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L924)

**Methods and Functions (20):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:CcbOvermapApi.closest --><code>CcbOvermapApi.closest(origin, options)</code> | <code>origin</code>: <code>TripointCoord</code> — Explicit absolute overmap-terrain (`abs_omt`) search origin.<br><code>options?</code>: <code>CcbOvermapSearchOptions</code> | <code>CcbResult</code> — result `value` is the closest matching overmap tile snapshot or nil. | none |
| <!-- ccb-lua-function:CcbOvermapApi.closest_city --><code>CcbOvermapApi.closest_city(origin, known)</code> | <code>origin</code>: <code>TripointCoord</code> — Explicit absolute overmap-terrain (`abs_omt`) search origin.<br><code>known?</code>: <code>boolean</code> — Restrict to seen/known cities; defaults to false. | <code>CcbResult</code> — result `value` is the closest city snapshot or nil. | none |
| <!-- ccb-lua-function:CcbOvermapApi.edit --><code>CcbOvermapApi.edit(token, expected_revision, changes)</code> | <code>token</code>: <code>OvermapTileToken</code> — Exact token for the requested overmap tile.<br><code>expected_revision</code>: <code>integer</code> — Tile revision captured by a prior snapshot.<br><code>changes</code>: <code>CcbOvermapTileChanges</code> — Bounded overmap-tile changes. | <code>CcbResult</code> — result `value` is a CcbOvermapEditResult. | none |
| <!-- ccb-lua-function:CcbOvermapApi.find_target --><code>CcbOvermapApi.find_target(origin, selector, options)</code> | <code>origin</code>: <code>TripointCoord</code> — Explicit absolute overmap-terrain (`abs_omt`) search origin.<br><code>selector</code>: <code>CcbOvermapTargetSelector&#124;string&#124;GameId</code> — Static terrain selector; string and GameId forms default to native match type `type`.<br><code>options?</code>: <code>CcbOvermapTargetOptions</code> | <code>TripointCoord&#124;nil</code> — Selected absolute OMT with `offset` applied. A miss uses the origin by default, or nil if fallback_to_origin is false. The retry may generate overmaps and needs an active runtime callback. | none |
| <!-- ccb-lua-function:CcbOvermapApi.is_camp --><code>CcbOvermapApi.is_camp(position, include_legacy_terrain)</code> | <code>position</code>: <code>TripointCoord</code> — Explicit absolute overmap-terrain (`abs_omt`) coordinate.<br><code>include_legacy_terrain?</code>: <code>boolean</code> — Also treat legacy camp terrain ids as camps. | <code>boolean</code> | none |
| <!-- ccb-lua-function:CcbOvermapApi.is_camp_start --><code>CcbOvermapApi.is_camp_start(position)</code> | <code>position</code>: <code>TripointCoord</code> — Explicit absolute overmap-terrain (`abs_omt`) coordinate. | <code>boolean</code> | none |
| <!-- ccb-lua-function:CcbOvermapApi.is_in_city --><code>CcbOvermapApi.is_in_city(position)</code> | <code>position</code>: <code>TripointCoord</code> — Explicit absolute overmap-terrain (`abs_omt`) coordinate. | <code>boolean</code> | none |
| <!-- ccb-lua-function:CcbOvermapApi.is_safe --><code>CcbOvermapApi.is_safe(position)</code> | <code>position</code>: <code>TripointCoord</code> — Explicit absolute overmap-terrain (`abs_omt`) coordinate. | <code>boolean</code> — True when every monster group at this overmap tile is safe. | none |
| <!-- ccb-lua-function:CcbOvermapApi.limits --><code>CcbOvermapApi.limits()</code> | none | <code>table</code> — Overmap query and mutation radius/page limits. | none |
| <!-- ccb-lua-function:CcbOvermapApi.matches --><code>CcbOvermapApi.matches(position, selector, match)</code> | <code>position</code>: <code>TripointCoord</code> — Explicit absolute overmap-terrain (`abs_omt`) coordinate.<br><code>selector</code>: <code>CcbOvermapTargetSelector&#124;string&#124;GameId</code> — Terrain id/text selector.<br><code>match?</code>: <code>GameEnum</code> — GameEnum&lt;OtMatchType&gt;. | <code>boolean</code> | none |
| <!-- ccb-lua-function:CcbOvermapApi.matches_location --><code>CcbOvermapApi.matches_location(position, location_id)</code> | <code>position</code>: <code>TripointCoord</code> — Explicit absolute overmap-terrain position.<br><code>location_id</code>: <code>string</code> — Native location text (1..256 UTF-8 bytes, without control characters), `FACTION_CAMP_ANY`, or `FACTION_CAMP_START`; this query may lazily load or create/populate its overmap. | <code>boolean</code> — Exact-tile location match used by native at-location conditions. | none |
| <!-- ccb-lua-function:CcbOvermapApi.matches_location_near --><code>CcbOvermapApi.matches_location_near(origin, location_id, radius)</code> | <code>origin</code>: <code>TripointCoord</code> — Explicit absolute overmap-terrain origin.<br><code>location_id</code>: <code>string</code> — Native location text (1..256 UTF-8 bytes, without control characters), `FACTION_CAMP_ANY`, or `FACTION_CAMP_START`.<br><code>radius</code>: <code>integer</code> — Nonnegative square radius from 0 through 30. | <code>boolean</code> — Native `u_near_om_location` / `npc_near_om_location` result, preserving candidate order and origin mapgen-argument lookups. | none |
| <!-- ccb-lua-function:CcbOvermapApi.matches_terrain --><code>CcbOvermapApi.matches_terrain(position, terrain_id)</code> | <code>position</code>: <code>TripointCoord</code> — Explicit absolute overmap-terrain position.<br><code>terrain_id</code>: <code>string</code> — Native terrain text (1..256 UTF-8 bytes, without control characters) compared with `oter_no_dir_or_connections`; this query may lazily load or create/populate its overmap. | <code>boolean</code> — True when the normalized native terrain id equals `terrain_id`. | none |
| <!-- ccb-lua-function:CcbOvermapApi.random --><code>CcbOvermapApi.random(origin, options)</code> | <code>origin</code>: <code>TripointCoord</code> — Explicit absolute overmap-terrain (`abs_omt`) search origin.<br><code>options?</code>: <code>CcbOvermapSearchOptions</code> | <code>CcbResult</code> — result `value` is a randomly chosen matching overmap tile snapshot or nil. | none |
| <!-- ccb-lua-function:CcbOvermapApi.reveal --><code>CcbOvermapApi.reveal(center, radius)</code> | <code>center</code>: <code>TripointCoord</code> — Explicit absolute overmap-terrain center.<br><code>radius</code>: <code>integer</code> — Nonnegative square reveal radius from 0 through 30. | <code>CcbResult</code> — result `value` is a CcbOvermapRevealResult. | none |
| <!-- ccb-lua-function:CcbOvermapApi.reveal_native --><code>CcbOvermapApi.reveal_native(center, radius)</code> | <code>center</code>: <code>TripointCoord</code> — Explicit absolute overmap-terrain center.<br><code>radius</code>: <code>integer</code> — Nonnegative native reveal radius, bounded to 0..36. Uses native CIRCLEDIST-aware geometry and may lazily create missing overmaps. | <code>boolean</code> — True when native overmap_buffer.reveal changes at least one tile's vision level. | none |
| <!-- ccb-lua-function:CcbOvermapApi.reveal_route --><code>CcbOvermapApi.reveal_route(start_abs_omt, end_abs_omt, radius, road_only)</code> | <code>start_abs_omt</code>: <code>TripointCoord</code> — Explicit absolute overmap-terrain route start; local, map-square, and raw coordinates are rejected.<br><code>end_abs_omt</code>: <code>TripointCoord</code> — Explicit absolute overmap-terrain route destination; native routing uses its x/y and stays on the start z-level.<br><code>radius</code>: <code>integer</code> — Per-path-node radius passed to native reveal (CIRCLEDIST-aware), bounded to 0..30.<br><code>road_only</code>: <code>boolean</code> — When true, reject terrain outside the connection guessed at the start; when false, penalize off-connection terrain and reject rivers. | <code>boolean</code> — True when native route search found a path, even if its tiles were already fully revealed; false when the source has no connection or no route was found. Search may lazily load or generate overmap terrain. | none |
| <!-- ccb-lua-function:CcbOvermapApi.search --><code>CcbOvermapApi.search(origin, options)</code> | <code>origin</code>: <code>TripointCoord</code> — Explicit absolute overmap-terrain (`abs_omt`) search origin.<br><code>options?</code>: <code>CcbOvermapSearchOptions</code> | <code>table</code> — Detached bounded page of matching overmap tile snapshots. | none |
| <!-- ccb-lua-function:CcbOvermapApi.snapshot --><code>CcbOvermapApi.snapshot(token)</code> | <code>token</code>: <code>OvermapTileToken</code> — Exact token for the requested overmap tile. | <code>CcbResult</code> — result `value` is a CcbOvermapTileSnapshot. | none |
| <!-- ccb-lua-function:CcbOvermapApi.tile_token --><code>CcbOvermapApi.tile_token(position)</code> | <code>position</code>: <code>TripointCoord</code> — Explicit absolute overmap-terrain (`abs_omt`) coordinate; local/map-square/raw tables are rejected. | <code>CcbResult</code> — result `value` is a generation-bound OvermapTileToken. | none |

### CcbOvermapEditResult

<!-- ccb-lua-class:CcbOvermapEditResult -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:903</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L903)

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
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:887</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L887)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>clear</code> | <code>true</code> | Clear the note; `clear` must be exactly true and is mutually exclusive with `value`. |

### CcbOvermapNoteDangerChange

<!-- ccb-lua-class:CcbOvermapNoteDangerChange -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:892</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L892)

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>dangerous</code> | <code>boolean</code> | Whether the note is dangerous. |
| <code>radius</code> | <code>integer</code> | Note-danger radius in the native 0..100 range. |

### CcbOvermapNoteValueChange

<!-- ccb-lua-class:CcbOvermapNoteValueChange -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:884</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L884)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>value</code> | <code>string</code> | Note value; this shape is mutually exclusive with `clear`. |

### CcbOvermapRevealResult

<!-- ccb-lua-class:CcbOvermapRevealResult -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:1004</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L1004)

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
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:912</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L912)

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
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:987</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L987)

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
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:983</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L983)

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>terrain</code> | <code>string&#124;GameId</code> | Static overmap terrain text or GameId&lt;overmap_terrain&gt;; the empty string skips searching. |
| <code>match?</code> | <code>GameEnum</code> | GameEnum&lt;OtMatchType&gt;; defaults to the native mission target match type, `type`. |

### CcbOvermapTileChanges

<!-- ccb-lua-class:CcbOvermapTileChanges -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:896</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L896)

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
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:858</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L858)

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
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:17288</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L17288)

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>extra_moves_per_item?</code> | <code>integer</code> | Native pickup extra-moves integer; negative values are passed through. |
| <code>max_volume_ml?</code> | <code>number</code> | Truncated toward zero to the native integer milliliter volume; values outside the native int range are rejected, and negative values are passed through. |
| <code>max_mass_g?</code> | <code>number</code> | Converted to integer milligrams by truncation toward zero; values outside native mass range are rejected, and negative values are passed through. This is the manual API's numeric limit, not a claim that legacy EOC max_mass migrates equivalently. |

### CcbPickupAtResult

<!-- ccb-lua-class:CcbPickupAtResult -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:17293</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L17293)

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>scheduled</code> | <code>boolean</code> | True when the native picker returned at least one selection and the character received one pickup activity. |
| <code>selected_count</code> | <code>integer</code> | Number of selected drop locations returned by the native picker. |
| <code>activity</code> | <code>table&lt;string, any&gt;</code> | Detached activity snapshot after selection; unchanged when scheduled is false. |

### CcbPlatformAchievementsApi

<!-- ccb-lua-class:CcbPlatformAchievementsApi -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:18693</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L18693) · **Inherits:** [<code>CcbAchievementsApi</code>](#ccbachievementsapi)

**Methods and Functions (1):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:CcbPlatformAchievementsApi.complete --><code>CcbPlatformAchievementsApi.complete(id)</code> | <code>id</code>: <code>GameId</code> — GameId&lt;achievement&gt; | <code>CcbResult</code> — result `value` is true only when this call changed the completion state. | Complete any currently tracked pending achievement, matching native gameplay awards. |

### CcbPlatformActivitiesApi

<!-- ccb-lua-class:CcbPlatformActivitiesApi -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:16441</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L16441)

**Methods and Functions (20):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:CcbPlatformActivitiesApi.assign_npc_job --><code>CcbPlatformActivitiesApi.assign_npc_job(handle, job)</code> | <code>handle</code>: <code>GameHandle</code><br><code>job</code>: <code>string</code> — Native NPC job. find_mount returns no_match when no mount is available and restores the NPC if it was performing a player activity. | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbPlatformActivitiesApi.assign_timed --><code>CcbPlatformActivitiesApi.assign_timed(character, id, duration, options)</code> | <code>character</code>: <code>GameHandle</code> — Character handle.<br><code>id</code>: <code>GameId</code> — GameId&lt;activity&gt;<br><code>duration</code>: <code>TimeDuration</code> — Positive duration whose move budget fits the native integer range.<br><code>options?</code>: <code>CcbTimedActivityOptions</code> — Authorizes automatic-needs handling when the activity opts into it. | <code>CcbResult</code> — result `value` is a CcbPlatformActivityMutation. | Assign a plain time-based activity through native Character assignment rules. Native actors/handlers, EOC policies, multi-activity workflows, and speed/neither budgets require dedicated services. |
| <!-- ccb-lua-function:CcbPlatformActivitiesApi.cancel --><code>CcbPlatformActivitiesApi.cancel(character)</code> | <code>character</code>: <code>GameHandle</code> — Character handle. | <code>CcbResult</code> — result `value` is a CcbPlatformActivityCancellation. | Cancel the current activity through native cleanup, backlog, and resumption rules. |
| <!-- ccb-lua-function:CcbPlatformActivitiesApi.clear_backlog --><code>CcbPlatformActivitiesApi.clear_backlog(character_handle)</code> | <code>character_handle</code>: <code>GameHandle</code> | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbPlatformActivitiesApi.dismount --><code>CcbPlatformActivitiesApi.dismount(npc_handle)</code> | <code>npc_handle</code>: <code>GameHandle</code> | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbPlatformActivitiesApi.drop_item --><code>CcbPlatformActivitiesApi.drop_item(character_handle, item_handle, quantity, placement, force_ground)</code> | <code>character_handle</code>: <code>GameHandle</code><br><code>item_handle</code>: <code>GameHandle</code><br><code>quantity</code>: <code>integer</code><br><code>placement</code>: <code>TripointCoord</code> — Required explicit relative map-square placement.<br><code>force_ground?</code>: <code>boolean</code> | <code>CcbResult</code> — result `value` is a CcbItemActivityResult; the input handle is retired before scheduling. | none |
| <!-- ccb-lua-function:CcbPlatformActivitiesApi.drop_nonfavorite_items --><code>CcbPlatformActivitiesApi.drop_nonfavorite_items(npc_handle)</code> | <code>npc_handle</code>: <code>GameHandle</code> | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbPlatformActivitiesApi.offer_interruption --><code>CcbPlatformActivitiesApi.offer_interruption(reason)</code> | <code>reason</code>: <code>string</code> | <code>any</code> | none |
| <!-- ccb-lua-function:CcbPlatformActivitiesApi.offer_portal_storm_interruption --><code>CcbPlatformActivitiesApi.offer_portal_storm_interruption(message)</code> | <code>message</code>: <code>string</code> | <code>any</code> | none |
| <!-- ccb-lua-function:CcbPlatformActivitiesApi.pickup_at --><code>CcbPlatformActivitiesApi.pickup_at(character_handle, target, options)</code> | <code>character_handle</code>: <code>GameHandle</code> — Exact avatar or NPC whose activity receives the selected batch.<br><code>target</code>: <code>TripointCoord</code> — Absolute map-square target passed to the native pickup selector.<br><code>options?</code>: <code>CcbPickupAtOptions</code> | <code>CcbResult</code> — result `value` is a CcbPickupAtResult. Requires a write phase and active callback; the native picker presents map and vehicle items at the target, then schedules one pickup activity with the selected quantities. Options constrain the picker only; the activity receives the same default pick_info as native f_pickup_items. An empty or cancelled selection leaves the character activity unchanged. | none |
| <!-- ccb-lua-function:CcbPlatformActivitiesApi.pickup_item --><code>CcbPlatformActivitiesApi.pickup_item(character_handle, item_handle, quantity, autopickup)</code> | <code>character_handle</code>: <code>GameHandle</code><br><code>item_handle</code>: <code>GameHandle</code><br><code>quantity</code>: <code>integer</code><br><code>autopickup?</code>: <code>boolean</code> | <code>CcbResult</code> — result `value` is a CcbItemActivityResult; the input handle is retired before scheduling. | none |
| <!-- ccb-lua-function:CcbPlatformActivitiesApi.read --><code>CcbPlatformActivitiesApi.read(character_handle, book_handle, duration, ereader_handle, continuous, learner_handle)</code> | <code>character_handle</code>: <code>GameHandle</code><br><code>book_handle</code>: <code>GameHandle</code><br><code>duration</code>: <code>TimeDuration</code><br><code>ereader_handle?</code>: <code>GameHandle</code><br><code>continuous?</code>: <code>boolean</code><br><code>learner_handle?</code>: <code>GameHandle</code> | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbPlatformActivitiesApi.resume --><code>CcbPlatformActivitiesApi.resume(character_handle)</code> | <code>character_handle</code>: <code>GameHandle</code> | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbPlatformActivitiesApi.revert_npc_job --><code>CcbPlatformActivitiesApi.revert_npc_job(handle)</code> | <code>handle</code>: <code>GameHandle</code> — Exact NPC. | <code>CcbResult</code> — result Always restores native mission/attitude and clears activity, backlog and destination. value.restored is true; legacy value.changed indicates a previously active job only. | none |
| <!-- ccb-lua-function:CcbPlatformActivitiesApi.snapshot --><code>CcbPlatformActivitiesApi.snapshot(character)</code> | <code>character</code>: <code>GameHandle</code> — Character handle. | <code>CcbResult</code> — result `value` is a CcbPlatformCharacterActivitySnapshot. | Read a detached snapshot of one Character's current native activity. |
| <!-- ccb-lua-function:CcbPlatformActivitiesApi.socialize --><code>CcbPlatformActivitiesApi.socialize(character_handle, partner_handle, duration)</code> | <code>character_handle</code>: <code>GameHandle</code><br><code>partner_handle</code>: <code>GameHandle</code><br><code>duration</code>: <code>TimeDuration</code> | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbPlatformActivitiesApi.start_training --><code>CcbPlatformActivitiesApi.start_training(teacher_handle, trainee_handles, subject_id, duration)</code> | <code>teacher_handle</code>: <code>GameHandle</code><br><code>trainee_handles</code>: <code>table</code><br><code>subject_id</code>: <code>GameId</code><br><code>duration</code>: <code>TimeDuration</code> | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbPlatformActivitiesApi.suspend --><code>CcbPlatformActivitiesApi.suspend(character_handle)</code> | <code>character_handle</code>: <code>GameHandle</code> | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbPlatformActivitiesApi.target_practice --><code>CcbPlatformActivitiesApi.target_practice(character_handle)</code> | <code>character_handle</code>: <code>GameHandle</code> | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbPlatformActivitiesApi.wait_for_npc --><code>CcbPlatformActivitiesApi.wait_for_npc(character_handle, npc_handle, duration)</code> | <code>character_handle</code>: <code>GameHandle</code><br><code>npc_handle</code>: <code>GameHandle</code><br><code>duration</code>: <code>TimeDuration</code> | <code>CcbResult</code> | none |

### CcbPlatformActivityCancellation

<!-- ccb-lua-class:CcbPlatformActivityCancellation -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:18723</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L18723) · **Inherits:** [<code>CcbPlatformActivityMutation</code>](#ccbplatformactivitymutation)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>activity</code> | <code>CcbPlatformCharacterActivitySnapshot</code> | Resulting current activity and backlog. |

### CcbPlatformActivityMutation

<!-- ccb-lua-class:CcbPlatformActivityMutation -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:18719</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L18719)

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>changed</code> | <code>boolean</code> | none |
| <code>activity</code> | <code>CcbPlatformActivitySnapshot</code> | Resulting current activity. |

### CcbPlatformActivitySnapshot

<!-- ccb-lua-class:CcbPlatformActivitySnapshot -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:18701</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L18701)

**Fields (11):**

| Field | Type | Description |
| --- | --- | --- |
| <code>active</code> | <code>boolean</code> | none |
| <code>id?</code> | <code>GameId</code> | GameId&lt;activity&gt;; nil when no activity is active. |
| <code>verb</code> | <code>string</code> | Player-facing progressive verb, or an empty string when inactive. |
| <code>moves_total</code> | <code>integer</code> | Native total move budget. |
| <code>moves_left</code> | <code>integer</code> | Native remaining move budget. |
| <code>interruptible</code> | <code>boolean</code> | none |
| <code>interruptible_with_keyboard</code> | <code>boolean</code> | none |
| <code>auto_resume</code> | <code>boolean</code> | none |
| <code>rooted</code> | <code>boolean</code> | none |
| <code>resumable</code> | <code>boolean</code> | none |
| <code>progress</code> | <code>number</code> | Clamped progress from zero through one when the move budget permits it. |

### CcbPlatformBeforInstallsCbmActors

<!-- ccb-lua-class:CcbPlatformBeforInstallsCbmActors -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:12608</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L12608)

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>character</code> | <code>GameHandle</code> | Patient Character. |
| <code>installer</code> | <code>GameHandle</code> | Installer Character; may be the same as the patient. |

### CcbPlatformBeforInstallsCbmData

<!-- ccb-lua-class:CcbPlatformBeforInstallsCbmData -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:12602</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L12602)

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>character</code> | <code>integer</code> | Patient character id. |
| <code>installer</code> | <code>integer</code> | Installer character id. |
| <code>bionic</code> | <code>string</code> | Bionic id being considered for installation. |
| <code>autodoc</code> | <code>boolean</code> | Whether this is an autodoc installation. |

### CcbPlatformBeforInstallsCbmEvent

<!-- ccb-lua-class:CcbPlatformBeforInstallsCbmEvent -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:12612</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L12612) · **Inherits:** [<code>CcbPlatformNativeEvent</code>](runtime-and-events.md#ccbplatformnativeevent)

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>type</code> | <code>&#x27;befor_installs_cbm&#x27;</code> | Lua-only synchronous installation permission request. |
| <code>data</code> | <code>CcbPlatformBeforInstallsCbmData</code> | none |
| <code>actors</code> | <code>CcbPlatformBeforInstallsCbmActors</code> | none |

### CcbPlatformBionicSummary

<!-- ccb-lua-class:CcbPlatformBionicSummary -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:19679</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L19679)

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>installed_count</code> | <code>integer</code> | Number of installed bionic instances; power-storage capacity may exist without an instance. |
| <code>power</code> | <code>UnitValue</code> | Current bionic energy. |
| <code>maximum_power</code> | <code>UnitValue</code> | Maximum bionic energy. |
| <code>has_capacity</code> | <code>boolean</code> | Whether maximum bionic energy is greater than zero. |

### CcbPlatformBionicsApi

<!-- ccb-lua-class:CcbPlatformBionicsApi -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:19623</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L19623) · **Inherits:** [<code>CcbBionicsApi</code>](#ccbbionicsapi)

**Methods and Functions (14):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:CcbPlatformBionicsApi.activate --><code>CcbPlatformBionicsApi.activate(character, uid)</code> | <code>character</code>: <code>GameHandle</code> — Character handle.<br><code>uid</code>: <code>integer</code> — Installed bionic instance UID. | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbPlatformBionicsApi.configure --><code>CcbPlatformBionicsApi.configure(character, uid, options)</code> | <code>character</code>: <code>GameHandle</code> — Character handle.<br><code>uid</code>: <code>integer</code> — Installed bionic instance UID.<br><code>options</code>: <code>CcbBionicConfigureOptions</code> | <code>CcbResult</code> — result `value` contains before and after bionic instance snapshots. | none |
| <!-- ccb-lua-function:CcbPlatformBionicsApi.deactivate --><code>CcbPlatformBionicsApi.deactivate(character, uid)</code> | <code>character</code>: <code>GameHandle</code> — Character handle.<br><code>uid</code>: <code>integer</code> — Installed bionic instance UID. | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbPlatformBionicsApi.definitions --><code>CcbPlatformBionicsApi.definitions(options)</code> | <code>options?</code>: <code>CcbBionicDefinitionQueryOptions</code> | <code>table</code> — Detached bounded page of registered bionic definitions. | none |
| <!-- ccb-lua-function:CcbPlatformBionicsApi.get --><code>CcbPlatformBionicsApi.get(character, uid)</code> | <code>character</code>: <code>GameHandle</code> — Character handle.<br><code>uid</code>: <code>integer</code> — Installed bionic instance UID. | <code>CcbResult</code> — result `value` is a detached bionic instance snapshot. | none |
| <!-- ccb-lua-function:CcbPlatformBionicsApi.grant --><code>CcbPlatformBionicsApi.grant(character, id)</code> | <code>character</code>: <code>GameHandle</code> — Character handle.<br><code>id</code>: <code>GameId</code> — GameId&lt;bionic&gt; | <code>CcbResult</code> — result `value.changed` reports whether the character gained instances. | Grant a bionic through native gameplay rules without an inspection-list limit. |
| <!-- ccb-lua-function:CcbPlatformBionicsApi.install --><code>CcbPlatformBionicsApi.install(character, id)</code> | <code>character</code>: <code>GameHandle</code> — Character handle.<br><code>id</code>: <code>GameId</code> — GameId&lt;bionic&gt;. | <code>CcbResult</code> — result `value` contains the installed bionic snapshot and uid. | none |
| <!-- ccb-lua-function:CcbPlatformBionicsApi.list --><code>CcbPlatformBionicsApi.list(character, limit)</code> | <code>character</code>: <code>GameHandle</code> — Character handle.<br><code>limit?</code>: <code>integer</code> — Maximum number of installed bionic snapshots returned. | <code>CcbResult</code> — result `value` is a bounded page of installed bionic instance snapshots. | none |
| <!-- ccb-lua-function:CcbPlatformBionicsApi.quote_limb_repairs --><code>CcbPlatformBionicsApi.quote_limb_repairs(character)</code> | <code>character</code>: <code>GameHandle</code> — Character handle. | <code>CcbResult</code> — result `value` is a quote of bionic limb repair costs and targets. | none |
| <!-- ccb-lua-function:CcbPlatformBionicsApi.remove --><code>CcbPlatformBionicsApi.remove(character, uid)</code> | <code>character</code>: <code>GameHandle</code> — Character handle.<br><code>uid</code>: <code>integer</code> — Installed bionic instance UID. | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbPlatformBionicsApi.remove_type --><code>CcbPlatformBionicsApi.remove_type(character, id)</code> | <code>character</code>: <code>GameHandle</code> — Character handle.<br><code>id</code>: <code>GameId</code> — GameId&lt;bionic&gt; | <code>CcbResult</code> — result `value.changed` reports whether an instance was removed. | Remove the first matching bionic instance through native gameplay rules. |
| <!-- ccb-lua-function:CcbPlatformBionicsApi.repair_limbs --><code>CcbPlatformBionicsApi.repair_limbs(character)</code> | <code>character</code>: <code>GameHandle</code> — Character handle. | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbPlatformBionicsApi.set_power --><code>CcbPlatformBionicsApi.set_power(character, power)</code> | <code>character</code>: <code>GameHandle</code> — Character handle.<br><code>power</code>: <code>UnitValue</code> — Target stored bionic energy (`energy` UnitValue). | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbPlatformBionicsApi.summary --><code>CcbPlatformBionicsApi.summary(character)</code> | <code>character</code>: <code>GameHandle</code> — Character handle. | <code>CcbResult</code> — result `value` is a CcbPlatformBionicSummary. | Read composable installed-count and power-capacity facts without a paginated instance scan. |

### CcbPlatformCharacterActivitySnapshot

<!-- ccb-lua-class:CcbPlatformCharacterActivitySnapshot -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:18714</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L18714) · **Inherits:** [<code>CcbPlatformActivitySnapshot</code>](#ccbplatformactivitysnapshot)

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>backlog_size</code> | <code>integer</code> | Total number of suspended native activities. |
| <code>backlog</code> | <code>CcbPlatformActivitySnapshot[]</code> | Detached snapshots of the first 128 suspended activities, in native order. |
| <code>backlog_truncated</code> | <code>boolean</code> | True when backlog_size exceeds the returned backlog length. |

### CcbPlatformCharacterGenderChangedActors

<!-- ccb-lua-class:CcbPlatformCharacterGenderChangedActors -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:12622</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L12622)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>character</code> | <code>GameHandle</code> | Character whose gender changed. |

### CcbPlatformCharacterGenderChangedData

<!-- ccb-lua-class:CcbPlatformCharacterGenderChangedData -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:12617</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L12617)

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>character</code> | <code>integer</code> | Character id. |
| <code>old_male</code> | <code>boolean</code> | Gender before the change. |
| <code>new_male</code> | <code>boolean</code> | Gender after the change. |

### CcbPlatformCharacterGenderChangedEvent

<!-- ccb-lua-class:CcbPlatformCharacterGenderChangedEvent -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:12625</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L12625) · **Inherits:** [<code>CcbPlatformNativeEvent</code>](runtime-and-events.md#ccbplatformnativeevent)

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>type</code> | <code>&#x27;character_gender_changed&#x27;</code> | none |
| <code>data</code> | <code>CcbPlatformCharacterGenderChangedData</code> | none |
| <code>actors</code> | <code>CcbPlatformCharacterGenderChangedActors</code> | none |

### CcbPlatformEnvironmentQueries

<!-- ccb-lua-class:CcbPlatformEnvironmentQueries -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:7612</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L7612)

**Methods and Functions (19):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:CcbPlatformEnvironmentQueries.add_field_area --><code>CcbPlatformEnvironmentQueries.add_field_area(position, field_id, options)</code> | <code>position</code>: <code>TripointCoord</code> — Absolute map-square center; native field placement considers exactly this z-level.<br><code>field_id</code>: <code>string</code> — Field type id; unknown ids return 0 without placement.<br><code>options?</code>: <code>CcbPlatformFieldAreaOptions</code> | <code>integer</code> — accepted_squares Number of current-map squares whose native map::add_field call succeeded. | Placement uses only the active map's existing submaps and does not load maps or z-levels. Radius is capped at 32767 for bounded integer distance; larger legacy radii remain TODO. |
| <!-- ccb-lua-function:CcbPlatformEnvironmentQueries.clear_saved_dimension --><code>CcbPlatformEnvironmentQueries.clear_saved_dimension(dimension)</code> | <code>dimension</code>: <code>string</code> | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbPlatformEnvironmentQueries.dimension --><code>CcbPlatformEnvironmentQueries.dimension()</code> | none | <code>string</code> — dimension_id Stable id of the currently active dimension. | none |
| <!-- ccb-lua-function:CcbPlatformEnvironmentQueries.field_exists --><code>CcbPlatformEnvironmentQueries.field_exists(position, field_id, alive_only)</code> | <code>position</code>: <code>TripointCoord</code> — Absolute map-square coordinate.<br><code>field_id</code>: <code>string</code> — Bounded non-empty field type id.<br><code>alive_only?</code>: <code>boolean</code> — Defaults to true. Pass false to also inspect entries awaiting field cleanup. | <code>boolean</code> | none |
| <!-- ccb-lua-function:CcbPlatformEnvironmentQueries.furniture_has_flag --><code>CcbPlatformEnvironmentQueries.furniture_has_flag(position, flag)</code> | <code>position</code>: <code>TripointCoord</code> — Absolute map-square coordinate inside the active map.<br><code>flag</code>: <code>string</code> — Bounded non-empty furniture flag id; unknown ids and out-of-bounds | <code>boolean</code> | positions return false. |
| <!-- ccb-lua-function:CcbPlatformEnvironmentQueries.furniture_id --><code>CcbPlatformEnvironmentQueries.furniture_id(position)</code> | <code>position</code>: <code>TripointCoord</code> — Absolute map-square coordinate; no inbounds gate | <code>string</code> | (mirrors the legacy map_furniture_id handler, so out-of-bounds resolves to the null furniture id). |
| <!-- ccb-lua-function:CcbPlatformEnvironmentQueries.is_divable --><code>CcbPlatformEnvironmentQueries.is_divable(position)</code> | <code>position</code>: <code>TripointCoord</code> — Absolute map-square coordinate. | <code>boolean</code> | Check for swimmable deep water using the native map's terrain and furniture flags. |
| <!-- ccb-lua-function:CcbPlatformEnvironmentQueries.is_indoor_tile --><code>CcbPlatformEnvironmentQueries.is_indoor_tile(position)</code> | <code>position</code>: <code>TripointCoord</code> — Absolute map-square coordinate; out-of-bounds | <code>boolean</code> — True when the tile is indoors or under cover. | returns false (mirroring the legacy map_is_outside handler). |
| <!-- ccb-lua-function:CcbPlatformEnvironmentQueries.is_night --><code>CcbPlatformEnvironmentQueries.is_night()</code> | none | <code>boolean</code> — is_night True while the sun is at or below civil dawn (i.e. it is not | the legacy EOC "is_day" state); ordinary Lua code may negate it directly. |
| <!-- ccb-lua-function:CcbPlatformEnvironmentQueries.is_outside --><code>CcbPlatformEnvironmentQueries.is_outside(position)</code> | <code>position</code>: <code>TripointCoord</code> — Absolute map-square coordinate; out-of-bounds positions return true, matching map::is_outside. | <code>boolean</code> | none |
| <!-- ccb-lua-function:CcbPlatformEnvironmentQueries.is_passable --><code>CcbPlatformEnvironmentQueries.is_passable(position)</code> | <code>position</code>: <code>TripointCoord</code> — Absolute map-square coordinate. | <code>boolean</code> — Native map passability, including furniture. | none |
| <!-- ccb-lua-function:CcbPlatformEnvironmentQueries.line_of_sight --><code>CcbPlatformEnvironmentQueries.line_of_sight(from, to, range, with_fields)</code> | <code>from</code>: <code>TripointCoord</code> — Absolute map-square coordinate; the source may be outside the active map.<br><code>to</code>: <code>TripointCoord</code> — Absolute map-square coordinate; map::sees returns false when the target is outside the active map.<br><code>range</code>: <code>number</code> — Finite value whose truncation toward zero fits native int. A negative native range disables the distance limit.<br><code>with_fields?</code>: <code>boolean</code> — Defaults to true; false ignores fields when checking transparency. | <code>boolean</code> — visible | none |
| <!-- ccb-lua-function:CcbPlatformEnvironmentQueries.marlossify --><code>CcbPlatformEnvironmentQueries.marlossify(position)</code> | <code>position</code>: <code>TripointCoord</code> — Absolute map-square coordinate. | <code>nil</code> | Apply native Marloss fungal spread at this tile, including its game RNG draws. |
| <!-- ccb-lua-function:CcbPlatformEnvironmentQueries.safe_mode_dangerous --><code>CcbPlatformEnvironmentQueries.safe_mode_dangerous(direction)</code> | <code>direction</code>: <code>string</code> — One of N/NE/E/SE/S/SW/W/NW (cardinal direction). | <code>boolean</code> — Whether the avatar's safe-mode visibility marks that | direction dangerous (mirrors the legacy u_safe_mode_trigger handler). |
| <!-- ccb-lua-function:CcbPlatformEnvironmentQueries.set_furniture --><code>CcbPlatformEnvironmentQueries.set_furniture(position, furniture_id, radius, square, avoid_creatures)</code> | <code>position</code>: <code>TripointCoord</code> — Absolute map-square center with z inside native map bounds; out-of-bounds z returns 0. set_furniture never infers a position from an EOC alpha/beta talker.<br><code>furniture_id</code>: <code>string</code> — Registered furniture id; use f_null to clear furniture.<br><code>radius?</code>: <code>number</code> — Defaults to 1. Finite value truncated toward zero; the result must be in 0..32767 map squares. The native EOC parser has no explicit upper bound, but larger circles can overflow its integer distance calculation.<br><code>square?</code>: <code>boolean</code> — Defaults to false; false uses the native circle rule trig_dist < radius + 0.5, true uses a square.<br><code>avoid_creatures?</code>: <code>boolean</code> — Defaults to false; true skips squares containing a creature, matching map::furn_set. | <code>integer</code> — accepted_squares Number of current-map squares whose furn_set call succeeded, including unchanged furniture. | Only squares on the requested z-level are considered. Without z-level support, native map setters resolve legal non-current z writes against the active map storage. The call does not load maps or generate map data. |
| <!-- ccb-lua-function:CcbPlatformEnvironmentQueries.set_terrain --><code>CcbPlatformEnvironmentQueries.set_terrain(position, terrain_id, radius, square, avoid_creatures)</code> | <code>position</code>: <code>TripointCoord</code> — Absolute map-square center with z inside native map bounds; out-of-bounds z returns 0. set_terrain never infers a position from an EOC alpha/beta talker.<br><code>terrain_id</code>: <code>string</code> — Registered terrain id.<br><code>radius?</code>: <code>number</code> — Defaults to 1. Finite value truncated toward zero; the result must be in 0..32767 map squares. Larger radii can overflow native integer distance calculations.<br><code>square?</code>: <code>boolean</code> — Defaults to false; false uses the native circle rule trig_dist < radius + 0.5, true uses a square.<br><code>avoid_creatures?</code>: <code>boolean</code> — Defaults to false; true skips squares containing a creature, matching map::ter_set. | <code>integer</code> — changed_squares Number of current-map squares whose terrain changed. | Only squares on the requested z-level are considered. Without z-level support, native map setters resolve legal non-current z writes against the active map storage. The call does not load maps or generate map data. |
| <!-- ccb-lua-function:CcbPlatformEnvironmentQueries.set_trap_area --><code>CcbPlatformEnvironmentQueries.set_trap_area(position, trap_id, radius, square)</code> | <code>position</code>: <code>TripointCoord</code> — Absolute map-square center; out-of-bounds z returns 0.<br><code>trap_id</code>: <code>string</code> — Native trap-id string. tr_null clears a placed trap; unknown byte strings retain native invalid-ID diagnostics and null-id fallback.<br><code>radius?</code>: <code>number</code> — Defaults to 1 and truncates toward zero like the native double-to-int conversion. The truncated value must fit a native int and center +/- radius must remain within native iterator arithmetic. Circle mode supports -46340..46340 because native trig_dist squares int coordinate differences; square mode may use larger native-safe radii.<br><code>square?</code>: <code>boolean</code> — Defaults to false; false uses native trig_dist < radius + 0.5, true uses a square. Negative radii visit no squares in either mode. | <code>integer</code> — attempted_squares Number of in-map map::trap_set calls, including same-id resets and attempts refused by built-in terrain traps. | The call uses only active-map coordinates and never loads maps or submaps. It preserves the requested z-level and native setter behavior; out-of-map XY candidates are skipped because map::trap_set silently ignores them. The string is not length-limited or NUL-filtered. |
| <!-- ccb-lua-function:CcbPlatformEnvironmentQueries.terrain_has_flag --><code>CcbPlatformEnvironmentQueries.terrain_has_flag(position, flag)</code> | <code>position</code>: <code>TripointCoord</code> — Absolute map-square coordinate.<br><code>flag</code>: <code>string</code> — Bounded non-empty terrain flag id. | <code>boolean</code> | none |
| <!-- ccb-lua-function:CcbPlatformEnvironmentQueries.terrain_id --><code>CcbPlatformEnvironmentQueries.terrain_id(position)</code> | <code>position</code>: <code>TripointCoord</code> — Absolute map-square coordinate; no inbounds gate | <code>string</code> | (mirrors the legacy map_terrain_id handler, so out-of-bounds resolves to the null terrain id). |

### CcbPlatformFieldAreaOptions

<!-- ccb-lua-class:CcbPlatformFieldAreaOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:20219</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L20219)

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
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:20261</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L20261)

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>strings</code> | <code>CcbPlatformStringPredicates</code> | none |
| <code>mods</code> | <code>CcbPlatformModQueries</code> | none |
| <code>environment</code> | <code>CcbPlatformEnvironmentQueries</code> | none |
| <code>options</code> | <code>CcbPlatformGameplayOptionsApi</code> | none |

### CcbPlatformGameplayOptionsApi

<!-- ccb-lua-class:CcbPlatformGameplayOptionsApi -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:7631</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L7631)

**Methods and Functions (5):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:CcbPlatformGameplayOptionsApi.get --><code>CcbPlatformGameplayOptionsApi.get(id)</code> | <code>id</code>: <code>string</code> — Existing or unknown bounded native option name. | <code>CcbGameplayOptionSnapshot?</code> — Nil when the option is unknown. | none |
| <!-- ccb-lua-function:CcbPlatformGameplayOptionsApi.get_number --><code>CcbPlatformGameplayOptionsApi.get_number(id)</code> | <code>id</code>: <code>string</code> — Raw native option name. | <code>number</code> — Native numeric value, including integer and boolean conversions. Unknown or incompatible options use native diagnostics and defaults. | none |
| <!-- ccb-lua-function:CcbPlatformGameplayOptionsApi.get_string --><code>CcbPlatformGameplayOptionsApi.get_string(id)</code> | <code>id</code>: <code>string</code> — Raw native option name passed through without validation. | <code>string</code> — Native string slot; unknown names and non-string types retain native diagnostics. | none |
| <!-- ccb-lua-function:CcbPlatformGameplayOptionsApi.has --><code>CcbPlatformGameplayOptionsApi.has(id)</code> | <code>id</code>: <code>string</code> | <code>boolean</code> | none |
| <!-- ccb-lua-function:CcbPlatformGameplayOptionsApi.value --><code>CcbPlatformGameplayOptionsApi.value(id)</code> | <code>id</code>: <code>string</code> | <code>string?</code> — Native serialized value, or nil for an unknown option. | none |

### CcbPlatformInteractionApi

<!-- ccb-lua-class:CcbPlatformInteractionApi -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:13408</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L13408)

**Methods and Functions (4):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:CcbPlatformInteractionApi.choose --><code>CcbPlatformInteractionApi.choose(entries, options)</code> | <code>entries</code>: <code>CcbPlatformInteractionChoice[]</code> — Nonempty dense array, limited only by native int row indices.<br><code>options?</code>: <code>CcbPlatformInteractionChoiceOptions</code> | <code>CcbPlatformInteractionChoiceResult</code> | In headless engine tests, required menus select the first enabled entry and optional menus cancel. |
| <!-- ccb-lua-function:CcbPlatformInteractionApi.confirm --><code>CcbPlatformInteractionApi.confirm(message)</code> | <code>message</code>: <code>string</code> | <code>boolean</code> — confirmed | none |
| <!-- ccb-lua-function:CcbPlatformInteractionApi.input_number --><code>CcbPlatformInteractionApi.input_number(description, default_value)</code> | <code>description</code>: <code>string</code><br><code>default_value</code>: <code>integer</code> | <code>PlatformInteractionNumberInputResult</code> — result | none |
| <!-- ccb-lua-function:CcbPlatformInteractionApi.input_text --><code>CcbPlatformInteractionApi.input_text(title, options)</code> | <code>title</code>: <code>string&#124;fun():string</code> — Raw label or a provider evaluated once after popup construction. Empty, long and embedded-NUL strings pass through to native UI without an extra limit.<br><code>options?</code>: <code>PlatformInteractionTextInputOptions</code> | <code>PlatformInteractionTextInputResult</code> — result | Requires an active writable callback. Providers run synchronously in label/help/identifier order and are not retained. Input length uses the native popup default, without an additional Platform quota. |

### CcbPlatformInteractionChoice

<!-- ccb-lua-class:CcbPlatformInteractionChoice -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:13411</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L13411)

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Unique Lua result ID; empty, long and embedded-NUL strings are allowed. |
| <code>label</code> | <code>string</code> | Native menu text; empty, long and embedded-NUL strings are preserved. |
| <code>description?</code> | <code>string</code> | Native menu description; no additional byte-length limit. |
| <code>enabled?</code> | <code>boolean</code> | none |
| <code>hotkey?</code> | <code>string</code> | Exactly one native char byte. Omission uses native automatic assignment; space and NUL disable the hotkey. Other bytes retain native key-mode behavior. |

### CcbPlatformInteractionChoiceOptions

<!-- ccb-lua-class:CcbPlatformInteractionChoiceOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:13418</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L13418)

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>title?</code> | <code>string</code> | Defaults to 'Select an option.'; supplied empty, long and embedded-NUL text is preserved. |
| <code>allow_cancel?</code> | <code>boolean</code> | none |
| <code>highlight_disabled?</code> | <code>boolean</code> | none |
| <code>show_descriptions?</code> | <code>boolean</code> | Explicitly show or hide the native description pane, even when every description is empty. Defaults to whether any description is nonempty. |

### CcbPlatformInteractionChoiceResult

<!-- ccb-lua-class:CcbPlatformInteractionChoiceResult -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:13424</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L13424)

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>accepted</code> | <code>boolean</code> | none |
| <code>cancelled</code> | <code>boolean</code> | none |
| <code>index?</code> | <code>integer</code> | One-based selected index. |
| <code>id?</code> | <code>string</code> | Selected entry id. |

### CcbPlatformInventoryApi

<!-- ccb-lua-class:CcbPlatformInventoryApi -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:18633</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L18633) · **Inherits:** [<code>CcbInventoryApi</code>](#ccbinventoryapi)

**Methods and Functions (2):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:CcbPlatformInventoryApi.is_wearing --><code>CcbPlatformInventoryApi.is_wearing(character, item)</code> | <code>character</code>: <code>GameHandle</code> — Character handle.<br><code>item</code>: <code>GameId</code> — GameId&lt;item&gt; | <code>CcbResult</code> — result `value` is true only when a worn item has the exact requested type id. | Test whether the Character wears an item whose exact `itype_id` equals the requested item id. Only `outfit::worn` membership is matched: the wielded item, json flags, categories, charges, and contained items are never considered, and an unknown or empty item id yields false instead of an error. |
| <!-- ccb-lua-function:CcbPlatformInventoryApi.wielded --><code>CcbPlatformInventoryApi.wielded(character)</code> | <code>character</code>: <code>GameHandle</code> — Character handle. | <code>CcbResult</code> — result `value` is a live item GameHandle or nil when no item is wielded. | Return the Character's singular physical wielded item without scanning a page. A force-unarmed martial-art style does not hide a physically wielded item; compose that policy separately through `martial_arts.current`. |

### CcbPlatformLoreApi

<!-- ccb-lua-class:CcbPlatformLoreApi -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:7648</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L7648)

**Methods and Functions (3):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:CcbPlatformLoreApi.known_snippets --><code>CcbPlatformLoreApi.known_snippets()</code> | none | <code>any</code> | none |
| <!-- ccb-lua-function:CcbPlatformLoreApi.knows_snippet --><code>CcbPlatformLoreApi.knows_snippet(id)</code> | <code>id</code>: <code>string</code> | <code>any</code> | none |
| <!-- ccb-lua-function:CcbPlatformLoreApi.remember_snippet --><code>CcbPlatformLoreApi.remember_snippet(id)</code> | <code>id</code>: <code>string</code> — Existing identified snippet ID or the native "null" sentinel. | <code>boolean</code> — True if the avatar had not recorded the ID. | none |

### CcbPlatformMapgenRegistrationOptions

<!-- ccb-lua-class:CcbPlatformMapgenRegistrationOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:13795</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L13795)

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>terrain_ids?</code> | <code>string[]</code> | Concrete directional overmap-terrain ids to match. |
| <code>z_min?</code> | <code>integer</code> | Minimum generated z level. |
| <code>z_max?</code> | <code>integer</code> | Maximum generated z level. |

### CcbPlatformMartialArtsApi

<!-- ccb-lua-class:CcbPlatformMartialArtsApi -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:19917</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L19917) · **Inherits:** [<code>CcbMartialArtsApi</code>](#ccbmartialartsapi)

**Methods and Functions (15):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:CcbPlatformMartialArtsApi.definition --><code>CcbPlatformMartialArtsApi.definition(id)</code> | <code>id</code>: <code>GameId</code> — GameId&lt;martial_art&gt;. | <code>table</code> — Detached martial-art definition snapshot. | none |
| <!-- ccb-lua-function:CcbPlatformMartialArtsApi.definitions --><code>CcbPlatformMartialArtsApi.definitions(options)</code> | <code>options?</code>: <code>CcbMartialArtQueryOptions</code> | <code>table</code> — Detached bounded page of registered martial-art definitions. | none |
| <!-- ccb-lua-function:CcbPlatformMartialArtsApi.forget --><code>CcbPlatformMartialArtsApi.forget(character, id)</code> | <code>character</code>: <code>GameHandle</code> — Character handle.<br><code>id</code>: <code>GameId</code> — GameId&lt;martial_art&gt; | <code>CcbResult</code> — result `value.changed` reports whether known state changed; `value.known` is the resulting state. | Forget one martial-art style through the character's native style collection. Uses the native effect's typed-id matching semantics; registry presence is not checked. |
| <!-- ccb-lua-function:CcbPlatformMartialArtsApi.get --><code>CcbPlatformMartialArtsApi.get(character, id)</code> | <code>character</code>: <code>GameHandle</code> — Character handle.<br><code>id</code>: <code>GameId</code> — GameId&lt;martial_art&gt;. | <code>CcbResult</code> — result `value` is a detached martial-art state snapshot. | none |
| <!-- ccb-lua-function:CcbPlatformMartialArtsApi.learn --><code>CcbPlatformMartialArtsApi.learn(character, id)</code> | <code>character</code>: <code>GameHandle</code> — Character handle.<br><code>id</code>: <code>GameId</code> — GameId&lt;martial_art&gt; | <code>CcbResult</code> — result `value.changed` reports whether known state changed; `value.known` is the resulting state. | Learn one martial-art style without coupling the mutation to presentation. Uses the native effect's typed-id storage semantics; registry presence is not checked. |
| <!-- ccb-lua-function:CcbPlatformMartialArtsApi.list --><code>CcbPlatformMartialArtsApi.list(character, options)</code> | <code>character</code>: <code>GameHandle</code> — Character handle.<br><code>options?</code>: <code>CcbMartialArtStateQueryOptions</code> | <code>CcbResult</code> — result `value` is a bounded page of known martial-art state snapshots. | none |
| <!-- ccb-lua-function:CcbPlatformMartialArtsApi.remove --><code>CcbPlatformMartialArtsApi.remove(character, id)</code> | <code>character</code>: <code>GameHandle</code> — Character handle.<br><code>id</code>: <code>GameId</code> — GameId&lt;martial_art&gt;. | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbPlatformMartialArtsApi.select --><code>CcbPlatformMartialArtsApi.select(character, id)</code> | <code>character</code>: <code>GameHandle</code> — Character handle.<br><code>id</code>: <code>GameId</code> — GameId&lt;martial_art&gt;. | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbPlatformMartialArtsApi.set_hands_free --><code>CcbPlatformMartialArtsApi.set_hands_free(character, keep_hands_free)</code> | <code>character</code>: <code>GameHandle</code> — Character handle.<br><code>keep_hands_free</code>: <code>boolean</code> — Whether to keep hands free for unarmed styles. | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbPlatformMartialArtsApi.technique_definition --><code>CcbPlatformMartialArtsApi.technique_definition(id)</code> | <code>id</code>: <code>GameId</code> — GameId&lt;martial_art_technique&gt;. | <code>CcbTechniqueDefinitionSnapshot</code> | Read a detached native technique definition, including short and complete descriptions. |
| <!-- ccb-lua-function:CcbPlatformMartialArtsApi.technique_definitions --><code>CcbPlatformMartialArtsApi.technique_definitions(options)</code> | <code>options?</code>: <code>CcbMartialArtQueryOptions</code> | <code>table</code> — Detached bounded page of registered martial-art technique definitions. | none |
| <!-- ccb-lua-function:CcbPlatformMartialArtsApi.technique_description --><code>CcbPlatformMartialArtsApi.technique_description(id)</code> | <code>id</code>: <code>string</code> — Raw technique ID; empty, NUL-containing and long IDs are not prevalidated. | <code>string</code> — description Localized authored short text, without generated rule text. | Read the native authored short description, translated at each call. Unknown IDs retain the native factory diagnostic and fallback definition. |
| <!-- ccb-lua-function:CcbPlatformMartialArtsApi.technique_name --><code>CcbPlatformMartialArtsApi.technique_name(id)</code> | <code>id</code>: <code>string</code> — Raw technique ID; empty, NUL-containing and long IDs are not prevalidated. | <code>string</code> — name Localized authored name. | Read the native technique name, translated at each call. Unknown IDs retain the native factory diagnostic and fallback definition. |
| <!-- ccb-lua-function:CcbPlatformMartialArtsApi.technique_state --><code>CcbPlatformMartialArtsApi.technique_state(character, id)</code> | <code>character</code>: <code>GameHandle</code><br><code>id</code>: <code>GameId</code> — GameId&lt;martial_art_technique&gt;. | <code>CcbResult</code> — result `value` is CcbTechniqueState. | Read detached character-specific availability without invoking a cooldown-duration handler. |
| <!-- ccb-lua-function:CcbPlatformMartialArtsApi.trigger --><code>CcbPlatformMartialArtsApi.trigger(character, trigger)</code> | <code>character</code>: <code>GameHandle</code> — Character handle.<br><code>trigger</code>: <code>string</code> — Native martial-art trigger name (e.g. 'onmove', 'onpause', 'onhit'). | <code>CcbResult</code> | none |

### CcbPlatformMessagesApi

<!-- ccb-lua-class:CcbPlatformMessagesApi -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:7668</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L7668)

**Methods and Functions (4):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:CcbPlatformMessagesApi.add --><code>CcbPlatformMessagesApi.add(message, type)</code> | <code>message</code>: <code>string</code><br><code>type?</code>: <code>CcbPlatformMessageType</code> — One of the native message severity names; defaults to neutral. | <code>boolean</code> | none |
| <!-- ccb-lua-function:CcbPlatformMessagesApi.add_from_outdoors --><code>CcbPlatformMessagesApi.add_from_outdoors(message, type)</code> | <code>message</code>: <code>string</code><br><code>type?</code>: <code>CcbPlatformMessageType</code> | <code>any</code> | none |
| <!-- ccb-lua-function:CcbPlatformMessagesApi.add_if_audible --><code>CcbPlatformMessagesApi.add_if_audible(message, type)</code> | <code>message</code>: <code>string</code><br><code>type?</code>: <code>CcbPlatformMessageType</code> | <code>any</code> | none |
| <!-- ccb-lua-function:CcbPlatformMessagesApi.recent --><code>CcbPlatformMessagesApi.recent(limit)</code> | <code>limit?</code>: <code>integer</code> — Maximum recent message entries to return. | <code>table</code> — Detached recent message history entries. | none |

### CcbPlatformModQueries

<!-- ccb-lua-class:CcbPlatformModQueries -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:16525</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L16525)

**Methods and Functions (3):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:CcbPlatformModQueries.is_active_in_world --><code>CcbPlatformModQueries.is_active_in_world(mod_id)</code> | <code>mod_id</code>: <code>string</code> — Bounded non-empty native Mod id; `dda` is treated as the `ccb` core alias. | <code>boolean</code> — True only when the canonical ID appears in the world's active Mod order. | none |
| <!-- ccb-lua-function:CcbPlatformModQueries.is_loaded --><code>CcbPlatformModQueries.is_loaded(mod_id)</code> | <code>mod_id</code>: <code>string</code> | <code>boolean</code> — loaded Includes active Lua-first Platform Mods and the world's active Mod order. | none |
| <!-- ccb-lua-function:CcbPlatformModQueries.load_order --><code>CcbPlatformModQueries.load_order(id)</code> | <code>id</code>: <code>string</code> | <code>any</code> | none |

### CcbPlatformMoraleApi

<!-- ccb-lua-class:CcbPlatformMoraleApi -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:20019</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L20019)

**Methods and Functions (2):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:CcbPlatformMoraleApi.add --><code>CcbPlatformMoraleApi.add(character, id, bonus, max_bonus, options)</code> | <code>character</code>: <code>GameHandle</code> — Character handle.<br><code>id</code>: <code>GameId</code> — GameId&lt;morale&gt;<br><code>bonus</code>: <code>integer</code><br><code>max_bonus</code>: <code>integer</code><br><code>options?</code>: <code>CcbPlatformMoraleOptions</code> | <code>CcbResult</code> — result `value.before` and `value.after` are the matching net bonuses. | Add or combine one typed morale instance through native stacking rules. |
| <!-- ccb-lua-function:CcbPlatformMoraleApi.remove --><code>CcbPlatformMoraleApi.remove(character, id)</code> | <code>character</code>: <code>GameHandle</code> — Character handle.<br><code>id</code>: <code>GameId</code> — GameId&lt;morale&gt; | <code>CcbResult</code> — result `value.before` and `value.after` are the matching net bonuses; `value.changed` reports whether they differ. | Remove all item-specific variants of one morale type. |

### CcbPlatformMoraleOptions

<!-- ccb-lua-class:CcbPlatformMoraleOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:20014</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L20014)

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>duration?</code> | <code>TimeDuration</code> | Non-negative; defaults to one hour. |
| <code>decay_start?</code> | <code>TimeDuration</code> | Non-negative; defaults to thirty minutes. |
| <code>capped?</code> | <code>boolean</code> | Defaults to false. |

### CcbPlatformProgressionApi

<!-- ccb-lua-class:CcbPlatformProgressionApi -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:20055</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L20055)

**Methods and Functions (1):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:CcbPlatformProgressionApi.grant_random_missing --><code>CcbPlatformProgressionApi.grant_random_missing(character, kind, ids)</code> | <code>character</code>: <code>GameHandle</code> — Live Character handle.<br><code>kind</code>: <code>CcbProgressionKind</code><br><code>ids</code>: <code>GameId[]</code> — Dense ordered list of same-kind typed IDs; duplicate rows contribute duplicate weight. | <code>CcbResult</code> — result `value` is a CcbProgressionGrantMissingResult; `id` and `name` are set when `granted` is true. | Select one missing progression entry with the native global game RNG and invoke its native setter. Filtering follows native talker has_* checks; for recipes this means learned recipes, not recipes merely available from books/groups. The input must be a dense ordered list of 1..64 valid GameIds of the requested kind, each at most 256 UTF-8 bytes. Duplicate IDs remain separate weighted rows. If every candidate is already present, returns granted=false without drawing. Otherwise consumes exactly one native rng(0, n-1) draw, including when only one missing row remains. |

### CcbPlatformRandomApi

<!-- ccb-lua-class:CcbPlatformRandomApi -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:20045</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L20045) · **Inherits:** [<code>CcbRandomApi</code>](#ccbrandomapi)

**Methods and Functions (10):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:CcbPlatformRandomApi.chance --><code>CcbPlatformRandomApi.chance(numerator, denominator)</code> | <code>numerator</code>: <code>integer</code><br><code>denominator</code>: <code>integer</code> — Positive denominator up to 1000000000. | <code>boolean</code> | none |
| <!-- ccb-lua-function:CcbPlatformRandomApi.contested --><code>CcbPlatformRandomApi.contested(check, difficulty, die_size)</code> | <code>check</code>: <code>number</code> — Finite check value.<br><code>difficulty</code>: <code>number</code> — Finite difficulty value.<br><code>die_size?</code>: <code>integer</code> — Inclusive upper bound in 1..1000000000; defaults to 10. | <code>boolean</code> — success True when `random(1, die_size) + check > difficulty`. | Roll on this Mod's isolated deterministic stream; unlike native_int, this does not advance the shared game RNG. |
| <!-- ccb-lua-function:CcbPlatformRandomApi.int --><code>CcbPlatformRandomApi.int(minimum, maximum)</code> | <code>minimum</code>: <code>integer</code> — Inclusive lower bound in native signed integer range -2147483648..2147483647.<br><code>maximum</code>: <code>integer</code> — Inclusive upper bound in native signed integer range -2147483648..2147483647. | <code>integer</code> | none |
| <!-- ccb-lua-function:CcbPlatformRandomApi.native_float --><code>CcbPlatformRandomApi.native_float(minimum, maximum)</code> | <code>minimum</code>: <code>number</code> — Native floating-point range endpoint.<br><code>maximum</code>: <code>number</code> — Native floating-point range endpoint. | <code>number</code> | Draw through native rng_float during a runtime or save-reconstruction enchantment callback. Reversed bounds are swapped. Equal finite bounds still consume a native draw. A NaN or infinite bound emits a native diagnostic and returns zero without drawing. |
| <!-- ccb-lua-function:CcbPlatformRandomApi.native_int --><code>CcbPlatformRandomApi.native_int(minimum, maximum)</code> | <code>minimum</code>: <code>integer</code> — Inclusive lower bound in native signed integer range -2147483648..2147483647.<br><code>maximum</code>: <code>integer</code> — Inclusive upper bound in native signed integer range -2147483648..2147483647. | <code>integer</code> | Draw through the native global game RNG during a runtime or save-reconstruction enchantment callback. |
| <!-- ccb-lua-function:CcbPlatformRandomApi.native_probability --><code>CcbPlatformRandomApi.native_probability(numerator, denominator)</code> | <code>numerator</code>: <code>number</code> — Native operand, passed through without clamping.<br><code>denominator</code>: <code>number</code> — Native operand, passed through without clamping. | <code>boolean</code> | Draw through native x_in_y using the shared game RNG, including in save-reconstruction enchantment callbacks. Always consumes one native floating-point draw and compares it to numerator / denominator. |
| <!-- ccb-lua-function:CcbPlatformRandomApi.one_in --><code>CcbPlatformRandomApi.one_in(denominator)</code> | <code>denominator</code>: <code>number</code> — Truncated toward zero into -2147483648..2147483647; values at or below one always succeed. | <code>boolean</code> | none |
| <!-- ccb-lua-function:CcbPlatformRandomApi.probability --><code>CcbPlatformRandomApi.probability(numerator, denominator)</code> | <code>numerator</code>: <code>number</code><br><code>denominator</code>: <code>number</code> — Positive finite denominator with `0 <= numerator <= denominator`. | <code>boolean</code> | none |
| <!-- ccb-lua-function:CcbPlatformRandomApi.sample_integers --><code>CcbPlatformRandomApi.sample_integers(minimum, maximum, count, with_replacement)</code> | <code>minimum</code>: <code>integer</code> — Inclusive lower bound.<br><code>maximum</code>: <code>integer</code> — Inclusive upper bound.<br><code>count</code>: <code>integer</code> — Number of results from 0 through 1024.<br><code>with_replacement?</code>: <code>boolean</code> — Defaults to false. | <code>integer[]</code> — values Dense sampled values; unique unless replacement was requested. | none |
| <!-- ccb-lua-function:CcbPlatformRandomApi.weighted_index --><code>CcbPlatformRandomApi.weighted_index(weights)</code> | <code>weights</code>: <code>integer[]</code> — Dense ordered array of native signed integers. | <code>integer&#124;nil</code> — index Original 1-based row selected, or nil when no row has positive weight. | Pick an original 1-based row using native weighted_int_list semantics and the shared game RNG. Rows with nonpositive weights are ignored. Dense rows are limited only by the native Lua integer index range, and the positive total must not exceed 2147483647. A zero-total list returns nil after one global RNG draw; a single positive row also consumes one draw. |

### CcbPlatformRecipeCategoryForget

<!-- ccb-lua-class:CcbPlatformRecipeCategoryForget -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:19824</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L19824)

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
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:19756</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L19756) · **Inherits:** [<code>CcbRecipesApi</code>](#ccbrecipesapi)

**Methods and Functions (11):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:CcbPlatformRecipesApi.all --><code>CcbPlatformRecipesApi.all(character, options)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character used for inventory/skill availability.<br><code>options?</code>: <code>CcbRecipeQueryOptions</code> | <code>CcbResult</code> — result `value` is a CcbRecipePage. | none |
| <!-- ccb-lua-function:CcbPlatformRecipesApi.by_flag --><code>CcbPlatformRecipesApi.by_flag(flag, character, options)</code> | <code>flag</code>: <code>string</code> — Bounded native recipe flag.<br><code>character</code>: <code>GameHandle</code> — Exact live Character used for availability.<br><code>options?</code>: <code>CcbRecipeQueryOptions</code> | <code>CcbResult</code> — result `value` is a CcbRecipePage. | none |
| <!-- ccb-lua-function:CcbPlatformRecipesApi.by_skill --><code>CcbPlatformRecipesApi.by_skill(skill, character, options)</code> | <code>skill</code>: <code>GameId</code> — GameId&lt;skill&gt;<br><code>character</code>: <code>GameHandle</code> — Exact live Character used for availability.<br><code>options?</code>: <code>CcbRecipeQueryOptions</code> | <code>CcbResult</code> — result `value` is a CcbRecipePage. | none |
| <!-- ccb-lua-function:CcbPlatformRecipesApi.forget --><code>CcbPlatformRecipesApi.forget(character, id)</code> | <code>character</code>: <code>GameHandle</code> — Character handle.<br><code>id</code>: <code>GameId</code> — GameId&lt;recipe&gt; | <code>CcbResult</code> — result `value.changed` reports whether learned state changed; `value.known` is the resulting state. | Forget one learned recipe through native character rules. |
| <!-- ccb-lua-function:CcbPlatformRecipesApi.forget_category --><code>CcbPlatformRecipesApi.forget_category(character, category, subcategory)</code> | <code>character</code>: <code>GameHandle</code> — Character handle.<br><code>category</code>: <code>GameId</code> — GameId&lt;crafting_category&gt;<br><code>subcategory?</code>: <code>string</code> — Native subcategory id; omitted or empty selects the whole category. | <code>CcbResult</code> — result `value` is a CcbPlatformRecipeCategoryForget. | Forget every learned recipe in one category, optionally narrowed to a subcategory. This does not enumerate or mutate recipes available only from books, helpers, or other temporary sources. Native CSC_ALL/FAVORITE/RECENT/HIDDEN selectors retain their engine selection rules. |
| <!-- ccb-lua-function:CcbPlatformRecipesApi.get --><code>CcbPlatformRecipesApi.get(character, id, batch)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character used for availability.<br><code>id</code>: <code>GameId</code> — GameId&lt;recipe&gt;<br><code>batch?</code>: <code>integer</code> | <code>CcbResult</code> — result `value` is a detached recipe snapshot. | none |
| <!-- ccb-lua-function:CcbPlatformRecipesApi.has_flag --><code>CcbPlatformRecipesApi.has_flag(id, flag)</code> | <code>id</code>: <code>GameId</code> — GameId&lt;recipe&gt;<br><code>flag</code>: <code>string</code> | <code>boolean</code> | none |
| <!-- ccb-lua-function:CcbPlatformRecipesApi.knows --><code>CcbPlatformRecipesApi.knows(character, id)</code> | <code>character</code>: <code>GameHandle</code> — Character handle.<br><code>id</code>: <code>GameId</code> — GameId&lt;recipe&gt; | <code>CcbResult</code> — result `value` is true only when the Character knows this recipe. | Query learned knowledge rather than temporary book/helper availability. |
| <!-- ccb-lua-function:CcbPlatformRecipesApi.learn --><code>CcbPlatformRecipesApi.learn(character, id)</code> | <code>character</code>: <code>GameHandle</code> — Character handle.<br><code>id</code>: <code>GameId</code> — GameId&lt;recipe&gt; | <code>CcbResult</code> — result `value.changed` reports whether learned state changed; `value.known` is the resulting state. | Teach a recipe through native character rules, including `never_learn` policy. |
| <!-- ccb-lua-function:CcbPlatformRecipesApi.limits --><code>CcbPlatformRecipesApi.limits()</code> | none | <code>table</code> — Bounded recipe query limits. | none |
| <!-- ccb-lua-function:CcbPlatformRecipesApi.list --><code>CcbPlatformRecipesApi.list(character, options)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character used for inventory/skill availability.<br><code>options?</code>: <code>CcbRecipeQueryOptions</code> | <code>CcbResult</code> — result `value` is a CcbRecipePage. | All recipe availability queries require an exact Character handle; no avatar fallback. |

### CcbPlatformSnippetsApi

<!-- ccb-lua-class:CcbPlatformSnippetsApi -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:7752</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L7752)

**Methods and Functions (9):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:CcbPlatformSnippetsApi.expand --><code>CcbPlatformSnippetsApi.expand(text)</code> | <code>text</code>: <code>string</code> | <code>any</code> | none |
| <!-- ccb-lua-function:CcbPlatformSnippetsApi.get --><code>CcbPlatformSnippetsApi.get(id)</code> | <code>id</code>: <code>string</code> | <code>any</code> | none |
| <!-- ccb-lua-function:CcbPlatformSnippetsApi.has --><code>CcbPlatformSnippetsApi.has(id)</code> | <code>id</code>: <code>string</code> | <code>any</code> | none |
| <!-- ccb-lua-function:CcbPlatformSnippetsApi.has_category --><code>CcbPlatformSnippetsApi.has_category(category)</code> | <code>category</code>: <code>string</code> | <code>any</code> | none |
| <!-- ccb-lua-function:CcbPlatformSnippetsApi.native_expand --><code>CcbPlatformSnippetsApi.native_expand(text)</code> | <code>text</code>: <code>string</code> — Input text. Dialogue tags are left for the appropriate context to expand. | <code>string</code> | Recursively expand native snippet tags with the shared native RNG during a live runtime callback. |
| <!-- ccb-lua-function:CcbPlatformSnippetsApi.native_random --><code>CcbPlatformSnippetsApi.native_random(category)</code> | <code>category</code>: <code>string</code> — Native category id, without extra byte limits. | <code>string&#124;nil</code> — Localized expanded text; nil for a missing or empty category. | Select and recursively expand a category with the game's shared native RNG. Available only in live runtime callbacks. Dialogue tags are left for text.expand_for. |
| <!-- ccb-lua-function:CcbPlatformSnippetsApi.native_random_id --><code>CcbPlatformSnippetsApi.native_random_id(category)</code> | <code>category</code>: <code>string</code> — Native snippet category. | <code>string</code> — Identified snippet ID, or the native "null" sentinel when none can be selected. | Select an identified snippet using the shared native RNG during a live runtime callback. |
| <!-- ccb-lua-function:CcbPlatformSnippetsApi.random --><code>CcbPlatformSnippetsApi.random(category)</code> | <code>category</code>: <code>string</code> | <code>any</code> | none |
| <!-- ccb-lua-function:CcbPlatformSnippetsApi.random_named --><code>CcbPlatformSnippetsApi.random_named(category)</code> | <code>category</code>: <code>string</code> | <code>any</code> | none |

### CcbPlatformSoundApi

<!-- ccb-lua-class:CcbPlatformSoundApi -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:7712</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L7712)

**Methods and Functions (6):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:CcbPlatformSoundApi.channels --><code>CcbPlatformSoundApi.channels()</code> | none | <code>string[]</code> — Supported ambient sound channel names. | none |
| <!-- ccb-lua-function:CcbPlatformSoundApi.emit --><code>CcbPlatformSoundApi.emit(position, volume, category, description, ambient, id, variant)</code> | <code>position</code>: <code>TripointCoord</code> — Loaded absolute map-square position.<br><code>volume</code>: <code>integer</code> — Native gameplay sound volume, 0..1000.<br><code>category</code>: <code>CcbPlatformSoundCategory</code> — Native gameplay sound category.<br><code>description</code>: <code>string</code> — Already localized caption; non-NUL and at most 4096 bytes.<br><code>ambient?</code>: <code>boolean</code> — Whether the sound is ambient; defaults to false.<br><code>id?</code>: <code>string</code> — Optional native sound-effect id, 1..128 bytes.<br><code>variant?</code>: <code>string</code> — Optional native variant id, 1..128 bytes. | <code>nil</code> | Talker tags are not interpolated by this service. |
| <!-- ccb-lua-function:CcbPlatformSoundApi.play --><code>CcbPlatformSoundApi.play(id, variant, volume, options)</code> | <code>id</code>: <code>string</code> — Native sound-effect id, 1..128 bytes.<br><code>variant</code>: <code>string</code> — Native variant id, 1..128 bytes.<br><code>volume</code>: <code>integer</code> — Playback volume, 0..128.<br><code>options?</code>: <code>CcbSoundPlayOptions</code> | <code>nil</code> | none |
| <!-- ccb-lua-function:CcbPlatformSoundApi.play_ambient --><code>CcbPlatformSoundApi.play_ambient(id, variant, volume, options)</code> | <code>id</code>: <code>string</code> — Native ambient sound-effect id, 1..128 bytes.<br><code>variant</code>: <code>string</code> — Native variant id, 1..128 bytes.<br><code>volume</code>: <code>integer</code> — Playback volume, 0..128.<br><code>options?</code>: <code>CcbSoundAmbientOptions</code> | <code>nil</code> | none |
| <!-- ccb-lua-function:CcbPlatformSoundApi.play_from_outdoors --><code>CcbPlatformSoundApi.play_from_outdoors(id, variant, volume)</code> | <code>id</code>: <code>string</code> — Native sound-effect id, 1..128 bytes.<br><code>variant</code>: <code>string</code> — Native variant id, 1..128 bytes.<br><code>volume?</code>: <code>integer</code> — Playback volume, 0..128; omission uses 80. | <code>boolean</code> — Whether playback passed the service gates; this does not confirm backend audio output. | Below-surface playback uses the Platform positive-depth probability gate. The audio-only random direction uses this Platform runtime's RNG and does not preserve the native RNG sequence. |
| <!-- ccb-lua-function:CcbPlatformSoundApi.play_if_audible --><code>CcbPlatformSoundApi.play_if_audible(id, variant, volume, native_direction)</code> | <code>id</code>: <code>string</code> — Native sound-effect id, 1..128 bytes.<br><code>variant</code>: <code>string</code> — Native variant id, 1..128 bytes.<br><code>volume?</code>: <code>integer</code> — Playback volume, 0..128; omission uses 80.<br><code>native_direction?</code>: <code>boolean</code> — Draw the playback direction from the shared native RNG when true. Defaults to the Mod's RNG. | <code>boolean</code> — Whether playback passed the player's hearing gate; this does not confirm backend audio output. | none |

### CcbPlatformStringPredicates

<!-- ccb-lua-class:CcbPlatformStringPredicates -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:20131</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L20131)

**Methods and Functions (2):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:CcbPlatformStringPredicates.all_equal --><code>CcbPlatformStringPredicates.all_equal(values)</code> | <code>values</code>: <code>string[]</code> — At least one string. | <code>boolean</code> — all_match | none |
| <!-- ccb-lua-function:CcbPlatformStringPredicates.any_equal --><code>CcbPlatformStringPredicates.any_equal(values)</code> | <code>values</code>: <code>string[]</code> — At least two strings. | <code>boolean</code> — duplicate_found | none |

### CcbPlatformTextApi

<!-- ccb-lua-class:CcbPlatformTextApi -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:7787</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L7787)

**Methods and Functions (1):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:CcbPlatformTextApi.expand_for --><code>CcbPlatformTextApi.expand_for(text, speaker_handle, interlocutor_handle, item_id, context, fallback_to_avatar)</code> | <code>text</code>: <code>string</code> — Raw native text to expand through snippet and dialogue tags; empty, long and embedded-NUL strings are preserved without an extra byte limit.<br><code>speaker_handle?</code>: <code>GameHandle</code> — Exact native dialogue alpha/speaker; nil requires fallback_to_avatar=true.<br><code>interlocutor_handle?</code>: <code>GameHandle</code> — Exact native dialogue beta/interlocutor; nil means no beta.<br><code>item_id?</code>: <code>string</code> — Raw native item ID for item tags; omitted or empty means the native null ID. Registration and diagnostics remain with the native parser.<br><code>context?</code>: <code>table&lt;string,any&gt;</code> — Copied dialogue variables: raw string keys; strings, numbers, booleans as native 1/0, NullValue, absolute map-square TripointCoord, and dense arrays. Arrays may share children but cannot contain cycles. No extra text/tree byte, node or depth quota is imposed; input is not mutated.<br><code>fallback_to_avatar?</code>: <code>boolean</code> — Default false; true expands tags for missing participants through the current avatar while keeping them absent in the copied dialogue. Present invalid handles still fail and are never replaced by the avatar. | <code>CcbResult</code> — result `value` is expanded text; snippets and dialogue tags use the native text parser once with the shared native RNG. | none |

### CcbPlatformTilesetApi

<!-- ccb-lua-class:CcbPlatformTilesetApi -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:7797</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L7797)

**Methods and Functions (2):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:CcbPlatformTilesetApi.limits --><code>CcbPlatformTilesetApi.limits()</code> | none | <code>any</code> | none |
| <!-- ccb-lua-function:CcbPlatformTilesetApi.register --><code>CcbPlatformTilesetApi.register(descriptor)</code> | <code>descriptor</code>: <code>table</code> | <code>any</code> | Tiles and subtiles in `descriptor` accept optional `subtile_scale? boolean` alongside `rotates`, `multitile`, `animated`, `height_3d`, `fg`, `bg`, `additional_tiles`. |

### CcbPlatformWoundMutation

<!-- ccb-lua-class:CcbPlatformWoundMutation -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:18756</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L18756)

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>changed</code> | <code>boolean</code> | Whether the exact body-part wound sequence changed. |
| <code>before</code> | <code>CcbPlatformWoundSnapshot[]</code> | Detached native-order snapshot before mutation. |
| <code>after</code> | <code>CcbPlatformWoundSnapshot[]</code> | Detached native-order snapshot after mutation. |

### CcbPlatformWoundSnapshot

<!-- ccb-lua-class:CcbPlatformWoundSnapshot -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:18748</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L18748)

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
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:18761</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L18761)

**Methods and Functions (11):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:CcbPlatformWoundsApi.add --><code>CcbPlatformWoundsApi.add(character, body_part, wound)</code> | <code>character</code>: <code>GameHandle</code> — Character handle.<br><code>body_part</code>: <code>GameId</code> — GameId&lt;body_part&gt;<br><code>wound</code>: <code>GameId</code> — GameId&lt;wound&gt; | <code>CcbResult</code> — result `value` is a CcbPlatformWoundMutation with detached native-order before/after arrays. | Add or worsen one typed wound on an exact body part; runtime-callback write only. The Wound per-part limit is authoritative; reaching it returns `changed = false`. The explicit body part is authoritative: direct add bypasses the Wound's natural damage-selection body-part eligibility. A changed add immediately resynchronizes the Character's perceived-pain derived state. Wrong GameId kinds or unknown ids raise invalid_argument before mutation. |
| <!-- ccb-lua-function:CcbPlatformWoundsApi.add_unbounded --><code>CcbPlatformWoundsApi.add_unbounded(character, body_part, wound)</code> | <code>character</code>: <code>GameHandle</code> — Character handle.<br><code>body_part</code>: <code>GameId</code> — GameId&lt;body_part&gt;; native next-best body-part fallback is used.<br><code>wound</code>: <code>GameId</code> — GameId&lt;wound&gt; | <code>CcbResult</code> — result `value` is a CcbPlatformWoundMutation with detached native-order before/after arrays. | Apply the native direct wound operation to the native next-best body part; runtime-callback write only. This intentionally bypasses Wound per-part limits and does not call Character::apply_wound, so it does not trigger that method's perceived-pain resynchronization. Wrong GameId kinds or unknown ids raise invalid_argument before mutation. |
| <!-- ccb-lua-function:CcbPlatformWoundsApi.count --><code>CcbPlatformWoundsApi.count(character, wound, body_part)</code> | <code>character</code>: <code>GameHandle</code> — Character handle.<br><code>wound</code>: <code>GameId</code> — GameId&lt;wound&gt;.<br><code>body_part?</code>: <code>GameId</code> — Optional GameId&lt;body_part&gt; to restrict counting to one part. | <code>CcbResult</code> — result `value` is the integer count. | Count instances of one wound type across the whole body or on a single exact body part. |
| <!-- ccb-lua-function:CcbPlatformWoundsApi.record_last_damage --><code>CcbPlatformWoundsApi.record_last_damage(character, body_part, amount, pain)</code> | <code>character</code>: <code>GameHandle</code> — Character handle.<br><code>body_part</code>: <code>GameId</code> — GameId&lt;body_part&gt;.<br><code>amount</code>: <code>integer</code> — Damage amount.<br><code>pain?</code>: <code>integer</code> — Pain added (defaults to 0). | <code>CcbResult</code> — result `value` is the resolved recipient body-part ID string. | Record a scripted damage event for subsequent last-damage reversal. |
| <!-- ccb-lua-function:CcbPlatformWoundsApi.remove --><code>CcbPlatformWoundsApi.remove(character, body_part, wound)</code> | <code>character</code>: <code>GameHandle</code> — Character handle.<br><code>body_part</code>: <code>GameId</code> — GameId&lt;body_part&gt;<br><code>wound</code>: <code>GameId</code> — GameId&lt;wound&gt; | <code>CcbResult</code> — result `value` has detached native-order before/after arrays; absent instances produce `changed = false`. | Remove every instance of one wound type from an exact body part; runtime-callback write only. A changed removal immediately resynchronizes the Character's perceived-pain derived state. Wrong GameId kinds or unknown ids raise invalid_argument before mutation. |
| <!-- ccb-lua-function:CcbPlatformWoundsApi.remove_all_direct --><code>CcbPlatformWoundsApi.remove_all_direct(character, body_part, wound)</code> | <code>character</code>: <code>GameHandle</code> — Character handle.<br><code>body_part</code>: <code>GameId</code> — GameId&lt;body_part&gt;; native next-best body-part fallback is used.<br><code>wound</code>: <code>GameId</code> — GameId&lt;wound&gt; | <code>CcbResult</code> — result `value` has detached native-order before/after arrays. | Remove every matching wound directly from the native next-best body part; runtime-callback write only. This intentionally does not call Character::on_stat_change or resynchronize perceived pain. Wrong GameId kinds or unknown ids raise invalid_argument before mutation. |
| <!-- ccb-lua-function:CcbPlatformWoundsApi.remove_all_parts --><code>CcbPlatformWoundsApi.remove_all_parts(character, wound, body_part)</code> | <code>character</code>: <code>GameHandle</code> — Character handle.<br><code>wound</code>: <code>GameId</code> — GameId&lt;wound&gt;.<br><code>body_part?</code>: <code>GameId</code> — Optional GameId&lt;body_part&gt;; omit to remove from all body parts. | <code>CcbResult</code> — result `value` is boolean indicating whether any wound was removed. | Remove all instances of one wound type from all body parts or a specific body part; resynchronizes perceived pain for thermal wounds. |
| <!-- ccb-lua-function:CcbPlatformWoundsApi.restore_thermal_snapshot --><code>CcbPlatformWoundsApi.restore_thermal_snapshot(character, slot, options)</code> | <code>character</code>: <code>GameHandle</code> — Character handle.<br><code>slot</code>: <code>string</code> — Named snapshot slot identifier.<br><code>options?</code>: <code>CcbThermalSnapshotRestoreOptions</code> | <code>CcbResult</code> — result `value` contains `restored` and `has_hp_baseline` booleans. | Restore the character's thermal wound state from a named rewind slot. |
| <!-- ccb-lua-function:CcbPlatformWoundsApi.revert_last_damage --><code>CcbPlatformWoundsApi.revert_last_damage(character, revert)</code> | <code>character</code>: <code>GameHandle</code> — Character handle.<br><code>revert</code>: <code>boolean</code> — True to revert and return details; false to forget the record. | <code>CcbResult</code> — result `value` contains `recorded`, `amount`, `pain`, `body_part`, and `burn_reverted`. | Consume and revert (or discard when `revert` is false) the character's recorded last damage. |
| <!-- ccb-lua-function:CcbPlatformWoundsApi.save_thermal_snapshot --><code>CcbPlatformWoundsApi.save_thermal_snapshot(character, slot, include_hp)</code> | <code>character</code>: <code>GameHandle</code> — Character handle.<br><code>slot</code>: <code>string</code> — Named snapshot slot identifier.<br><code>include_hp?</code>: <code>boolean</code> — Whether to capture limb HP baseline alongside thermal wound state. | <code>CcbResult</code> — result `value` is boolean. | Save the character's current thermal wound state (and optionally HP baseline) into a named rewind slot. |
| <!-- ccb-lua-function:CcbPlatformWoundsApi.snapshot --><code>CcbPlatformWoundsApi.snapshot(character, body_part)</code> | <code>character</code>: <code>GameHandle</code> — Character handle.<br><code>body_part</code>: <code>GameId</code> — GameId&lt;body_part&gt; | <code>CcbResult</code> — result `value` is a dense native-order CcbPlatformWoundSnapshot array. | Read one Character's wounds on an exact current-anatomy body part. No nearest-part or other body-part fallback is performed. Wrong GameId kinds or unknown ids raise invalid_argument; handle, target, and missing-part failures use the returned CcbResult error. |

### CcbProficienciesApi

<!-- ccb-lua-class:CcbProficienciesApi -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:19376</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L19376)

**Methods and Functions (12):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:CcbProficienciesApi.categories --><code>CcbProficienciesApi.categories(options)</code> | <code>options?</code>: <code>CcbProficiencyQueryOptions</code> | <code>table</code> — Detached bounded page of proficiency category definitions. | none |
| <!-- ccb-lua-function:CcbProficienciesApi.category --><code>CcbProficienciesApi.category(id)</code> | <code>id</code>: <code>GameId</code> — GameId&lt;proficiency_category&gt;. | <code>table</code> — Detached proficiency category snapshot. | none |
| <!-- ccb-lua-function:CcbProficienciesApi.definition --><code>CcbProficienciesApi.definition(id)</code> | <code>id</code>: <code>GameId</code> — GameId&lt;proficiency&gt;. | <code>table</code> — Definition snapshot with time_to_learn as TimeDuration. | none |
| <!-- ccb-lua-function:CcbProficienciesApi.definitions --><code>CcbProficienciesApi.definitions(options)</code> | <code>options?</code>: <code>CcbProficiencyQueryOptions</code> | <code>table</code> — Detached bounded page of registered proficiency definitions. | none |
| <!-- ccb-lua-function:CcbProficienciesApi.get --><code>CcbProficienciesApi.get(character, id)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character.<br><code>id</code>: <code>GameId</code> — GameId&lt;proficiency&gt;. | <code>CcbResult</code> — result The state snapshot in value includes practiced and remaining as TimeDuration. | none |
| <!-- ccb-lua-function:CcbProficienciesApi.grant --><code>CcbProficienciesApi.grant(character, id, options)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character.<br><code>id</code>: <code>GameId</code> — GameId&lt;proficiency&gt;.<br><code>options?</code>: <code>CcbProficiencyGrantOptions</code> | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbProficienciesApi.has_id_text --><code>CcbProficienciesApi.has_id_text(character, id_text)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character handle.<br><code>id_text</code>: <code>string</code> — Raw native proficiency ID text without GameId validation. | <code>CcbResult</code> — result `value` is boolean. | Read whether an exact Character knows a proficiency using native ID-text lookup. Unknown IDs return false, matching Character::has_proficiency; no registry lookup is required. |
| <!-- ccb-lua-function:CcbProficienciesApi.list --><code>CcbProficienciesApi.list(character, options)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character.<br><code>options?</code>: <code>CcbProficiencyStateOptions</code> | <code>CcbResult</code> — result `value` is a bounded page of proficiency state snapshots. | none |
| <!-- ccb-lua-function:CcbProficienciesApi.practice --><code>CcbProficienciesApi.practice(character, id, amount)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character.<br><code>id</code>: <code>GameId</code> — GameId&lt;proficiency&gt;.<br><code>amount</code>: <code>TimeDuration</code> — Positive practice duration. | <code>CcbResult</code> | Practice a proficiency with native prerequisites, focus and learning rules. |
| <!-- ccb-lua-function:CcbProficienciesApi.remove --><code>CcbProficienciesApi.remove(character, id)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character.<br><code>id</code>: <code>GameId</code> — GameId&lt;proficiency&gt;. | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbProficienciesApi.set_practiced_time --><code>CcbProficienciesApi.set_practiced_time(character, id, progress)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character.<br><code>id</code>: <code>GameId</code> — GameId&lt;proficiency&gt;.<br><code>progress</code>: <code>TimeDuration</code> — Native signed turn range. | <code>CcbResult</code> — result The before and after proficiency snapshots are in value. | Write the native practiced time directly. A negative time removes the proficiency. At or beyond the learning threshold, the engine clears partial progress and tries to learn it with native prerequisites. |
| <!-- ccb-lua-function:CcbProficienciesApi.set_progress --><code>CcbProficienciesApi.set_progress(character, id, progress)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character.<br><code>id</code>: <code>GameId</code> — GameId&lt;proficiency&gt;.<br><code>progress</code>: <code>TimeDuration</code> — Target practiced duration. | <code>CcbResult</code> | none |

### CcbProficiencyGrantOptions

<!-- ccb-lua-class:CcbProficiencyGrantOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:19373</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L19373)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>ignore_requirements?</code> | <code>boolean</code> | Grant without checking prerequisites. |

### CcbProficiencyQueryOptions

<!-- ccb-lua-class:CcbProficiencyQueryOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:19361</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L19361)

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | Non-negative page offset. |
| <code>limit?</code> | <code>integer</code> | Bounded page limit. |
| <code>query?</code> | <code>string</code> | Optional substring filter. |

### CcbProficiencyStateOptions

<!-- ccb-lua-class:CcbProficiencyStateOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:19366</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L19366)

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
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:20050</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L20050)

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>granted</code> | <code>boolean</code> | True when one missing candidate was selected and its native setter was invoked. |
| <code>id?</code> | <code>GameId</code> | Selected typed id; present only when granted is true. |
| <code>name?</code> | <code>string</code> | Native display name for the selected candidate; present only when granted is true. |

### CcbRandomApi

<!-- ccb-lua-class:CcbRandomApi -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:20037</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L20037)

**Methods and Functions (1):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:CcbRandomApi.real --><code>CcbRandomApi.real(minimum, maximum)</code> | <code>minimum</code>: <code>number</code> — Inclusive lower bound.<br><code>maximum</code>: <code>number</code> — Inclusive upper bound. | <code>number</code> — Random real number drawn from `[minimum, maximum]`. | none |

### CcbRecipePage

<!-- ccb-lua-class:CcbRecipePage -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:19713</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L19713)

**Fields (7):**

| Field | Type | Description |
| --- | --- | --- |
| <code>items</code> | <code>table</code> | none |
| <code>total</code> | <code>integer</code> | none |
| <code>offset</code> | <code>integer</code> | none |
| <code>limit</code> | <code>integer</code> | none |
| <code>returned</code> | <code>integer</code> | none |
| <code>has_more</code> | <code>boolean</code> | none |
| <code>batch</code> | <code>integer</code> | none |

### CcbRecipeQueryOptions

<!-- ccb-lua-class:CcbRecipeQueryOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:19702</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L19702)

**Fields (9):**

| Field | Type | Description |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | Non-negative bounded page offset. |
| <code>limit?</code> | <code>integer</code> | Positive bounded page size. |
| <code>batch?</code> | <code>integer</code> | Positive native crafting batch. |
| <code>include_obsolete?</code> | <code>boolean</code> | none |
| <code>known?</code> | <code>boolean</code> | none |
| <code>craftable?</code> | <code>boolean</code> | none |
| <code>skill?</code> | <code>GameId</code> | GameId&lt;skill&gt; |
| <code>result?</code> | <code>GameId</code> | GameId&lt;item&gt; |
| <code>flag?</code> | <code>string</code> | none |

### CcbRecipesApi

<!-- ccb-lua-class:CcbRecipesApi -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:19727</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L19727)

### CcbRegistryApi

<!-- ccb-lua-class:CcbRegistryApi -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:20807</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L20807)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>definitions</code> | <code>CcbRegistryDefinitionsApi</code> | none |

**Methods and Functions (5):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:CcbRegistryApi.get --><code>CcbRegistryApi.get(kind, id)</code> | <code>kind</code>: <code>string</code><br><code>id</code>: <code>string</code> | <code>CcbRegistryRawSnapshot?</code> — snapshot | none |
| <!-- ccb-lua-function:CcbRegistryApi.kinds --><code>CcbRegistryApi.kinds()</code> | none | <code>string[]</code> — Supported raw registry kind names. | none |
| <!-- ccb-lua-function:CcbRegistryApi.list --><code>CcbRegistryApi.list(kind, options)</code> | <code>kind</code>: <code>string</code><br><code>options?</code>: <code>CcbRegistryQuery</code> | <code>table</code> — page Item entries include `book_skill` when `details` is true and the book teaches a skill. | none |
| <!-- ccb-lua-function:CcbRegistryApi.monster_default_faction --><code>CcbRegistryApi.monster_default_faction(id)</code> | <code>id</code>: <code>string</code> — Raw monster ID, including empty, NUL-containing and long names; no snapshot ID validation. | <code>string</code> — faction Native default faction ID text. | Read the native monster definition's default faction as raw text. Unknown IDs retain the native factory diagnostic and fallback definition. |
| <!-- ccb-lua-function:CcbRegistryApi.revision --><code>CcbRegistryApi.revision()</code> | none | <code>integer</code> — Monotonic registry revision counter. | none |

### CcbRegistryDefinitionsApi

<!-- ccb-lua-class:CcbRegistryDefinitionsApi -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:20781</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L20781)

**Methods and Functions (6):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:CcbRegistryDefinitionsApi.describe --><code>CcbRegistryDefinitionsApi.describe(kind)</code> | <code>kind</code>: <code>string</code> — Supported typed GameId definition kind. | <code>table</code> — Detached descriptor for the definition kind. | none |
| <!-- ccb-lua-function:CcbRegistryDefinitionsApi.exists --><code>CcbRegistryDefinitionsApi.exists(id)</code> | <code>id</code>: <code>GameId</code> | <code>boolean</code> | none |
| <!-- ccb-lua-function:CcbRegistryDefinitionsApi.get --><code>CcbRegistryDefinitionsApi.get(id)</code> | <code>id</code>: <code>GameId</code> | <code>CcbRegistryTypedSnapshot?</code> — snapshot | none |
| <!-- ccb-lua-function:CcbRegistryDefinitionsApi.kinds --><code>CcbRegistryDefinitionsApi.kinds()</code> | none | <code>string[]</code> — Supported typed GameId definition kinds. | none |
| <!-- ccb-lua-function:CcbRegistryDefinitionsApi.list --><code>CcbRegistryDefinitionsApi.list(kind, options)</code> | <code>kind</code>: <code>string</code><br><code>options?</code>: <code>CcbRegistryQuery</code> | <code>table</code> — page Item entries include `book_skill` when `details` is true and the book teaches a skill. | none |
| <!-- ccb-lua-function:CcbRegistryDefinitionsApi.revision --><code>CcbRegistryDefinitionsApi.revision()</code> | none | <code>integer</code> — Monotonic registry revision counter. | none |

### CcbRegistryQuery

<!-- ccb-lua-class:CcbRegistryQuery -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:20760</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L20760)

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | none |
| <code>limit?</code> | <code>integer</code> | none |
| <code>query?</code> | <code>string</code> | none |
| <code>details?</code> | <code>boolean</code> | none |
| <code>order?</code> | <code>&quot;id&quot;&#124;&quot;native&quot;</code> | Default id; native retains registry enumeration order before filtering and pagination. |

### CcbRegistryRawSnapshot

<!-- ccb-lua-class:CcbRegistryRawSnapshot -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:20772</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L20772) · **Inherits:** [<code>CcbRegistrySnapshot</code>](#ccbregistrysnapshot)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |

### CcbRegistrySnapshot

<!-- ccb-lua-class:CcbRegistrySnapshot -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:20767</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L20767)

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>kind</code> | <code>string</code> | none |
| <code>name?</code> | <code>string</code> | none |
| <code>book_skill?</code> | <code>string</code> | Raw skill ID, present only for books that teach a skill. |

### CcbRegistryTypedSnapshot

<!-- ccb-lua-class:CcbRegistryTypedSnapshot -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:20775</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L20775) · **Inherits:** [<code>CcbRegistrySnapshot</code>](#ccbregistrysnapshot)

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>GameId</code> | none |
| <code>value</code> | <code>string</code> | none |
| <code>valid</code> | <code>true</code> | none |
| <code>detail_level</code> | <code>&quot;snapshot&quot;&#124;&quot;identity&quot;</code> | none |

### CcbRelocationApi

<!-- ccb-lua-class:CcbRelocationApi -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:15308</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L15308)

**Methods and Functions (12):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:CcbRelocationApi.clear_dimension --><code>CcbRelocationApi.clear_dimension(dimension)</code> | <code>dimension</code>: <code>string</code> — Dimension identifier whose saved data should be cleared. | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbRelocationApi.item_at --><code>CcbRelocationApi.item_at(item, position)</code> | <code>item</code>: <code>GameHandle</code> — Exact live top-level map Item handle.<br><code>position</code>: <code>TripointCoord</code> — Explicit absolute map-square destination; distant destinations load a temporary map. | <code>CcbResult</code> — result value is CcbItemRelocationValue. | Move one top-level loaded map item, including contents and linked-item offsets. Preserves separate stacks and retains the source if placement is rejected. |
| <!-- ccb-lua-function:CcbRelocationApi.local_at --><code>CcbRelocationApi.local_at(position)</code> | <code>position</code>: <code>TripointCoord</code> — Absolute map-square position to recenter local reality bubble at. | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbRelocationApi.move --><code>CcbRelocationApi.move(entity, target, options)</code> | <code>entity</code>: <code>GameHandle</code> — Exact live Monster, Avatar, NPC, or Vehicle GameHandle; generic Character and other unsupported subtypes return `unsupported`.<br><code>target</code>: <code>MapTileToken</code> — Exact token for the target map square; raw coordinates and implicit/fallback target lookup are unsupported.<br><code>options?</code>: <code>CcbRelocationMoveOptions</code> — Optional strict-only policy; omitted means strict mode. No force or fallback policy is supported. | <code>CcbRelocationMoveResult</code> — result `value` is a CcbRelocationMoveValue; failures return the typed error envelope. | none |
| <!-- ccb-lua-function:CcbRelocationApi.set_position --><code>CcbRelocationApi.set_position(creature, position)</code> | <code>creature</code>: <code>GameHandle</code> — Exact live Creature handle.<br><code>position</code>: <code>TripointCoord</code> — Absolute map-square destination. | <code>CcbResult</code> — result `value` is the updated TripointCoord position. | Set a live Creature's absolute map-square position directly via native `setpos`. |
| <!-- ccb-lua-function:CcbRelocationApi.teleport_avatar --><code>CcbRelocationApi.teleport_avatar(avatar, position, options)</code> | <code>avatar</code>: <code>GameHandle</code> — Exact live Avatar handle; NPCs, Monsters, generic Characters, Vehicles, Items, and Zones are unsupported.<br><code>position</code>: <code>TripointCoord</code> — Absolute map-square target; local, relative, and overmap coordinates are rejected.<br><code>options?</code>: <code>CcbAvatarTeleportOptions</code> — Optional native `force`/`force_safe` policy; omitted means both false. | <code>CcbAvatarTeleportResult</code> — result Uses native `teleport_to_point` with safe=true, no teleglow, and no internal messages. It may load/recenter the active map; requires an active Platform write callback. | none |
| <!-- ccb-lua-function:CcbRelocationApi.teleport_character --><code>CcbRelocationApi.teleport_character(character, position, options)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Avatar or NPC; other subtypes return unsupported.<br><code>position</code>: <code>TripointCoord</code> — Absolute map-square destination within native map-load coordinate bounds.<br><code>options?</code>: <code>CcbCharacterTeleportOptions</code> | <code>CcbCharacterTeleportResult</code> | Use native safe teleport rules for the exact Avatar or NPC, including force policies and linked-item translation on acceptance. Native target loading/recentering rules are retained. No teleglow or internal success/failure messages are added. |
| <!-- ccb-lua-function:CcbRelocationApi.teleport_creature --><code>CcbRelocationApi.teleport_creature(creature, position, options)</code> | <code>creature</code>: <code>GameHandle</code> — Exact live Creature handle.<br><code>position</code>: <code>TripointCoord</code> — Absolute map-square destination.<br><code>options?</code>: <code>CcbAvatarTeleportOptions</code> | <code>CcbCreatureTeleportResult</code> — result | Use the native teleport policy for a live Creature, including monsters. |
| <!-- ccb-lua-function:CcbRelocationApi.teleport_deceased_avatar --><code>CcbRelocationApi.teleport_deceased_avatar(position, options)</code> | <code>position</code>: <code>TripointCoord</code> — Absolute map-square destination.<br><code>options?</code>: <code>CcbAvatarTeleportOptions</code> | <code>boolean</code> — accepted Native teleport result. | Move the deceased avatar during the final avatar_death callback before native death camera and corpse placement. Does not grant a live handle or change death state. |
| <!-- ccb-lua-function:CcbRelocationApi.teleport_item --><code>CcbRelocationApi.teleport_item(item, position)</code> | <code>item</code>: <code>GameHandle</code> — Exact live top-level map Item handle.<br><code>position</code>: <code>TripointCoord</code> — Explicit absolute map-square destination. | <code>CcbResult</code> — result value is CcbItemRelocationValue; inspect accepted and source_removed separately. | Teleport one top-level loaded map item through native add_item_or_charges semantics. Merges charge stacks and always removes the source after the placement attempt, including native destination rejection. Contents and linked-item offsets move together. A remote result does not fabricate a live destination handle. |
| <!-- ccb-lua-function:CcbRelocationApi.travel_to_dimension --><code>CcbRelocationApi.travel_to_dimension(dimension, options)</code> | <code>dimension</code>: <code>string</code> — Registered dimension id.<br><code>options?</code>: <code>CcbRelocationDimensionTravelOptions</code> — Optional Avatar-centered NPC/item/vehicle selection options. | <code>CcbRelocationDimensionTravelResult</code> — result Requires an active map and a write callback; malformed options raise a Lua error. This operation may load/save worlds and change the active dimension. | none |
| <!-- ccb-lua-function:CcbRelocationApi.travel_to_omt --><code>CcbRelocationApi.travel_to_omt(avatar, target, options)</code> | <code>avatar</code>: <code>GameHandle</code> — Exact live Avatar handle; generic Character and other GameHandle subtypes are unsupported.<br><code>target</code>: <code>OvermapTileToken</code> — Exact absolute OMT target token; the operation is expected to shift/load the active map as needed.<br><code>options?</code>: <code>CcbRelocationMoveOptions</code> — Optional strict-only policy; omitted means strict mode. No force or fallback policy is supported. | <code>CcbRelocationMoveResult</code> — result `value` is a CcbRelocationMoveValue; failures return the typed error envelope. | none |

### CcbRelocationDimensionTravelOptions

<!-- ccb-lua-class:CcbRelocationDimensionTravelOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:15271</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L15271)

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>npc_travel_radius?</code> | <code>integer</code> | Radius from the Avatar for NPC selection, in 0..60; 0 selects none. |
| <code>npc_travel_filter?</code> | <code>&#x27;all&#x27;&#124;&#x27;follower&#x27;&#124;&#x27;enemy&#x27;&#124;&#x27;none&#x27;</code> | NPC selection predicate; default is `all`. |
| <code>item_travel_radius?</code> | <code>integer</code> | Radius from the Avatar for item selection, in -1..60; -1 disables item travel. |
| <code>take_vehicle?</code> | <code>boolean</code> | Include the vehicle at the Avatar's current tile; absence returns `no_vehicle`. |

### CcbRelocationDimensionTravelResult

<!-- ccb-lua-class:CcbRelocationDimensionTravelResult -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:15287</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L15287) · **Inherits:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>value?</code> | <code>CcbRelocationDimensionTravelValue</code> | Present for valid dimensions, including already-there no-ops. |
| <code>error?</code> | <code>CcbPlatformResultError</code> | Present when the dimension id is invalid or a requested vehicle is missing; malformed options raise a Lua error. |

### CcbRelocationDimensionTravelValue

<!-- ccb-lua-class:CcbRelocationDimensionTravelValue -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:15277</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L15277)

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
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:15257</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L15257)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>strict?</code> | <code>true</code> | Strict mode; when supplied it must be `true`. This is the only accepted option; force and fallback policies are unsupported. |

### CcbRelocationMoveResult

<!-- ccb-lua-class:CcbRelocationMoveResult -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:15267</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L15267) · **Inherits:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>value?</code> | <code>CcbRelocationMoveValue</code> | Present only when the typed relocation succeeds. |
| <code>error?</code> | <code>CcbPlatformResultError</code> | Present when the exact handle, target token, or strict relocation precondition is rejected. |

### CcbRelocationMoveValue

<!-- ccb-lua-class:CcbRelocationMoveValue -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:15260</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L15260)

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
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:19722</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L19722)

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | Non-negative bounded page offset. |
| <code>limit?</code> | <code>integer</code> | Positive bounded page size. |
| <code>batch?</code> | <code>integer</code> | Positive native crafting batch. |

### CcbRequirementsApi

<!-- ccb-lua-class:CcbRequirementsApi -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:19750</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L19750)

**Methods and Functions (4):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:CcbRequirementsApi.for_recipe --><code>CcbRequirementsApi.for_recipe(character, id, batch)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character used for inventory/skill availability.<br><code>id</code>: <code>GameId</code> — GameId&lt;recipe&gt;<br><code>batch?</code>: <code>integer</code> | <code>CcbResult</code> — result `value` is a detached requirement snapshot. | none |
| <!-- ccb-lua-function:CcbRequirementsApi.get --><code>CcbRequirementsApi.get(character, id, batch)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character used for inventory/skill availability.<br><code>id</code>: <code>string</code><br><code>batch?</code>: <code>integer</code> | <code>CcbResult</code> — result `value` is a detached requirement snapshot or nil. | none |
| <!-- ccb-lua-function:CcbRequirementsApi.limits --><code>CcbRequirementsApi.limits()</code> | none | <code>table</code> — Bounded requirement query limits. | none |
| <!-- ccb-lua-function:CcbRequirementsApi.list --><code>CcbRequirementsApi.list(character, options)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character used for inventory/skill availability.<br><code>options?</code>: <code>CcbRequirementQueryOptions</code> | <code>CcbResult</code> — result `value` is a bounded requirement page. | none |

### CcbSafetyApi

<!-- ccb-lua-class:CcbSafetyApi -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:16279</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L16279)

**Methods and Functions (1):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:CcbSafetyApi.snapshot --><code>CcbSafetyApi.snapshot()</code> | none | <code>table</code> — Detached safe-mode and danger-state snapshot. | none |

### CcbSellingOffer

<!-- ccb-lua-class:CcbSellingOffer -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:18603</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L18603)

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
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:16285</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L16285)

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>format</code> | <code>string</code> | Serialization format identifier (`'ccb_lua_value'`). |
| <code>version</code> | <code>integer</code> | Serialization format version. |
| <code>max_bytes</code> | <code>integer</code> | Maximum serialized document size in bytes. |
| <code>max_depth</code> | <code>integer</code> | Maximum table nesting depth. |
| <code>max_nodes</code> | <code>integer</code> | Maximum total serialized value nodes. |
| <code>max_table_entries</code> | <code>integer</code> | Maximum entries in one serialized table. |

**Methods and Functions (3):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:CcbSerdeApi.decode --><code>CcbSerdeApi.decode(input)</code> | <code>input</code>: <code>string</code> — Serialized document produced by `services.serde.encode`. | <code>CcbLuaValue</code> — Decoded Lua/Platform value. | none |
| <!-- ccb-lua-function:CcbSerdeApi.encode --><code>CcbSerdeApi.encode(value)</code> | <code>value</code>: <code>CcbLuaValue</code> — Detached Lua/Platform value to serialize. | <code>string</code> — Deterministic serialized representation. | none |
| <!-- ccb-lua-function:CcbSerdeApi.types --><code>CcbSerdeApi.types()</code> | none | <code>string[]</code> — Supported serializable Platform value type names. | none |

### CcbSkillPracticeOptions

<!-- ccb-lua-class:CcbSkillPracticeOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:18904</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L18904)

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
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:18897</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L18897)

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
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:18891</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L18891)

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>practical?</code> | <code>integer</code> | Requested practical level in 0..10. |
| <code>knowledge?</code> | <code>integer</code> | Requested theoretical level in 0..10, at least the practical level. |
| <code>exercise_percent?</code> | <code>integer</code> | Practical exercise percent in 0..99. Mutually exclusive with exercise_raw. |
| <code>exercise_raw?</code> | <code>integer</code> | Native signed-int practical exercise points. Applies native level rollover without training or focus modifiers. |

### CcbSkillState

<!-- ccb-lua-class:CcbSkillState -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:18884</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L18884)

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
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:18911</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L18911)

**Methods and Functions (10):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:CcbSkillsApi.definition --><code>CcbSkillsApi.definition(id)</code> | <code>id</code>: <code>GameId</code> — GameId&lt;skill&gt;. | <code>table</code> — Detached skill definition snapshot. | none |
| <!-- ccb-lua-function:CcbSkillsApi.definitions --><code>CcbSkillsApi.definitions(options)</code> | <code>options?</code>: <code>CcbSkillQueryOptions</code> | <code>table</code> — Detached bounded page of registered skill definitions. | none |
| <!-- ccb-lua-function:CcbSkillsApi.get --><code>CcbSkillsApi.get(character, id)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character.<br><code>id</code>: <code>GameId</code> — GameId&lt;skill&gt;. | <code>CcbResult</code> — result value is a detached CcbSkillState. | none |
| <!-- ccb-lua-function:CcbSkillsApi.level --><code>CcbSkillsApi.level(character, id)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character handle; never inferred from the avatar.<br><code>id</code>: <code>string</code> — Raw skill ID text; empty, embedded NUL and long strings follow native ID lookup. | <code>CcbResult</code> — result `value` is the effective numeric level from Character:get_skill_level. | Return the Character's effective skill level for an exact live Character handle. The raw ID is passed to the native getter without registry validation or an extra byte limit; unregistered IDs retain native zero-base-level and modifier behavior. |
| <!-- ccb-lua-function:CcbSkillsApi.list --><code>CcbSkillsApi.list(character, options)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character.<br><code>options?</code>: <code>CcbSkillQueryOptions</code> | <code>CcbResult</code> — result `value` is a bounded page of detached CcbSkillState entries. | none |
| <!-- ccb-lua-function:CcbSkillsApi.offered --><code>CcbSkillsApi.offered(teacher, student)</code> | <code>teacher</code>: <code>GameHandle</code> — Character handle.<br><code>student</code>: <code>GameHandle</code> — Character handle; never inferred from the avatar. | <code>CcbResult</code> — result `value` is CcbOfferedSkills; stale handles return an error. | Skills the teacher can teach this student, using the student's knowledge level. |
| <!-- ccb-lua-function:CcbSkillsApi.practice --><code>CcbSkillsApi.practice(character, id, amount, options)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character.<br><code>id</code>: <code>GameId</code> — GameId&lt;skill&gt;.<br><code>amount</code>: <code>integer</code> — Practice amount.<br><code>options?</code>: <code>CcbSkillPracticeOptions</code> | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbSkillsApi.set --><code>CcbSkillsApi.set(character, id, adjustments)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character.<br><code>id</code>: <code>GameId</code> — GameId&lt;skill&gt;.<br><code>adjustments</code>: <code>CcbSkillSetOptions</code> | <code>CcbResult</code> — result value contains before and after CcbSkillState snapshots. | none |
| <!-- ccb-lua-function:CcbSkillsApi.set_level --><code>CcbSkillsApi.set_level(character, id, level)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character.<br><code>id</code>: <code>GameId</code> — GameId&lt;skill&gt;.<br><code>level</code>: <code>integer</code> — Native signed-int level; no additional Platform level cap. | <code>CcbResult</code> — result value is the resulting effective skill level. | Assign through native Character::set_skill_level, including its practical/theory bookkeeping and native clamping. |
| <!-- ccb-lua-function:CcbSkillsApi.set_training --><code>CcbSkillsApi.set_training(character, id, training)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character.<br><code>id</code>: <code>GameId</code> — GameId&lt;skill&gt;.<br><code>training</code>: <code>boolean</code> — Whether skill training is enabled. | <code>CcbResult</code> | none |

### CcbSoundAmbientOptions

<!-- ccb-lua-class:CcbSoundAmbientOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:7706</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L7706)

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>channel?</code> | <code>string</code> | Ambient channel id from `services.sound.channels()`. |
| <code>fade_in_ms?</code> | <code>integer</code> | Fade-in duration in milliseconds. |
| <code>pitch?</code> | <code>number</code> | Playback pitch multiplier. |
| <code>loops?</code> | <code>integer</code> | Loop count. |

### CcbSoundPlayOptions

<!-- ccb-lua-class:CcbSoundPlayOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:7701</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L7701)

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>angle_degrees?</code> | <code>number</code> | Optional playback angle in degrees. |
| <code>pitch_min?</code> | <code>number</code> | Minimum random pitch multiplier. |
| <code>pitch_max?</code> | <code>number</code> | Maximum random pitch multiplier. |

### CcbSpaceApi

<!-- ccb-lua-class:CcbSpaceApi -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:22256</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L22256)

**Methods and Functions (9):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:CcbSpaceApi.line_of_sight --><code>CcbSpaceApi.line_of_sight(from, to)</code> | <code>from</code>: <code>CcbSpaceState</code><br><code>to</code>: <code>CcbSpaceState</code> | <code>CcbSpaceSightline</code> | Test a simultaneous line segment against Earth and Moon. |
| <!-- ccb-lua-function:CcbSpaceApi.moon_ephemeris --><code>CcbSpaceApi.moon_ephemeris(time_s)</code> | <code>time_s</code>: <code>number</code> | <code>CcbSpaceState</code> | Return the geocentric Moon state from a fixed, offline gameplay ephemeris. |
| <!-- ccb-lua-function:CcbSpaceApi.next_pass --><code>CcbSpaceApi.next_pass(elements, site, begin_s, end_s, minimum_elevation_deg)</code> | <code>elements</code>: <code>CcbSpaceOrbit</code><br><code>site</code>: <code>CcbSpaceObserver</code><br><code>begin_s</code>: <code>number</code><br><code>end_s</code>: <code>number</code><br><code>minimum_elevation_deg?</code>: <code>number</code> — 0 inclusive through 90 exclusive. Defaults to zero. | <code>CcbSpacePass?</code> | Find the first sampled above-mask window. Very short grazing passes can be missed; long searches may require smaller intervals. |
| <!-- ccb-lua-function:CcbSpaceApi.observe --><code>CcbSpaceApi.observe(target, site, minimum_elevation_deg)</code> | <code>target</code>: <code>CcbSpaceState</code><br><code>site</code>: <code>CcbSpaceObserver</code><br><code>minimum_elevation_deg?</code>: <code>number</code> — 0 inclusive through 90 exclusive. Defaults to zero. | <code>CcbSpaceObservation</code> | Compute topocentric geometry at a rotating spherical Earth station. |
| <!-- ccb-lua-function:CcbSpaceApi.plan_lunar_transfer --><code>CcbSpaceApi.plan_lunar_transfer(departure_s, earth_parking_altitude_km, lunar_parking_altitude_km)</code> | <code>departure_s</code>: <code>number</code><br><code>earth_parking_altitude_km</code>: <code>number</code> — 160 through 100000.<br><code>lunar_parking_altitude_km</code>: <code>number</code> — 20 through 20000. | <code>CcbSpaceLunarTransfer</code> | Plan a coplanar, Hohmann-like coast to lunar influence and estimate capture cost. |
| <!-- ccb-lua-function:CcbSpaceApi.propagate --><code>CcbSpaceApi.propagate(elements, time_s)</code> | <code>elements</code>: <code>CcbSpaceOrbit</code><br><code>time_s</code>: <code>number</code> | <code>CcbSpaceOrbitalState</code> | Propagate a bound two-body orbit about Earth or Moon, without perturbations. |
| <!-- ccb-lua-function:CcbSpaceApi.radiation --><code>CcbSpaceApi.radiation(target, options)</code> | <code>target</code>: <code>CcbSpaceState</code><br><code>options?</code>: <code>CcbSpaceRadiationOptions</code> | <code>CcbSpaceRadiationSample</code> | Estimate gameplay ionizing radiation. The tunable dose rates are not suitable for real exposure assessment. |
| <!-- ccb-lua-function:CcbSpaceApi.recenter --><code>CcbSpaceApi.recenter(target, center)</code> | <code>target</code>: <code>CcbSpaceState</code><br><code>center</code>: <code>CcbSpaceBody</code> | <code>CcbSpaceState</code> | Translate the origin of both position and velocity without rotating the axes. |
| <!-- ccb-lua-function:CcbSpaceApi.sunlit --><code>CcbSpaceApi.sunlit(target, direction_to_sun)</code> | <code>target</code>: <code>CcbSpaceState</code><br><code>direction_to_sun</code>: <code>CcbSpaceVector</code> | <code>boolean</code> | Test simplified Earth and Moon shadows using a caller-supplied inertial direction toward the Sun. No penumbra. |

### CcbSpaceLunarTransfer

<!-- ccb-lua-class:CcbSpaceLunarTransfer -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:22233</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L22233)

**Fields (9):**

| Field | Type | Description |
| --- | --- | --- |
| <code>earth_leg</code> | <code>CcbSpaceOrbit</code> | Valid as a transfer trajectory only from departure_s to lunar_entry_s. |
| <code>departure_s</code> | <code>number</code> | none |
| <code>lunar_entry_s</code> | <code>number</code> | Time of entry into the simplified lunar sphere of influence. |
| <code>lunar_encounter_s</code> | <code>number</code> | Nominal Moon center intercept used for targeting; not a flight endpoint. |
| <code>departure_delta_v_km_s</code> | <code>number</code> | From the required circular, coplanar parking state. |
| <code>capture_delta_v_km_s</code> | <code>number</code> | Estimated tangential circularization cost, not a solved lunar approach. |
| <code>total_delta_v_km_s</code> | <code>number</code> | Sum of modeled burns; excludes phasing and plane changes. |
| <code>required_parking_state</code> | <code>CcbSpaceState</code> | none |
| <code>lunar_entry</code> | <code>CcbSpaceState</code> | Moon-centered position and velocity at the end of the modeled trajectory. |

### CcbSpaceObservation

<!-- ccb-lua-class:CcbSpaceObservation -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:22211</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L22211)

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>azimuth_deg</code> | <code>number</code> | Clockwise from north. Indeterminate at zenith or nadir. |
| <code>elevation_deg</code> | <code>number</code> | Above the local horizontal. |
| <code>distance_km</code> | <code>number</code> | none |
| <code>range_rate_km_s</code> | <code>number</code> | Positive when the distance is increasing. |
| <code>visible</code> | <code>boolean</code> | Above the requested geometric elevation mask; not radio reception. |

### CcbSpaceObserver

<!-- ccb-lua-class:CcbSpaceObserver -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:22206</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L22206)

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>latitude_deg</code> | <code>number</code> | Spherical Earth latitude (-90 through 90). |
| <code>longitude_deg</code> | <code>number</code> | East-positive longitude (-180 through 180). |
| <code>altitude_km?</code> | <code>number</code> | 0 through 100 km above the spherical model. Defaults to zero. |

### CcbSpaceOrbit

<!-- ccb-lua-class:CcbSpaceOrbit -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:22184</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L22184)

**Fields (8):**

| Field | Type | Description |
| --- | --- | --- |
| <code>center</code> | <code>CcbSpaceBody</code> | none |
| <code>periapsis_altitude_km</code> | <code>number</code> | Altitude above the spherical reference body. Must be positive. |
| <code>apoapsis_altitude_km</code> | <code>number</code> | Radius limited to 450000 km from Earth or 66100 km from Moon. |
| <code>inclination_deg?</code> | <code>number</code> | 0 through 180. Defaults to zero. |
| <code>ascending_node_deg?</code> | <code>number</code> | 0 through 360. Defaults to zero. |
| <code>argument_of_periapsis_deg?</code> | <code>number</code> | 0 through 360. Defaults to zero. |
| <code>mean_anomaly_deg?</code> | <code>number</code> | 0 through 360. Defaults to zero. |
| <code>epoch_s?</code> | <code>number</code> | Shared simulation seconds. Defaults to zero. |

### CcbSpaceOrbitalState

<!-- ccb-lua-class:CcbSpaceOrbitalState -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:22202</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L22202) · **Inherits:** [<code>CcbSpaceState</code>](#ccbspacestate)

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>altitude_km</code> | <code>number</code> | none |
| <code>period_s</code> | <code>number</code> | none |

### CcbSpacePass

<!-- ccb-lua-class:CcbSpacePass -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:22218</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L22218)

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>rise_s</code> | <code>number</code> | none |
| <code>peak_s</code> | <code>number</code> | none |
| <code>set_s</code> | <code>number</code> | none |
| <code>peak_elevation_deg</code> | <code>number</code> | none |
| <code>clipped_at_start</code> | <code>boolean</code> | Pass is already underway at the start of the query. |
| <code>clipped_at_end</code> | <code>boolean</code> | Pass is still underway at the end of the query. |

### CcbSpaceRadiationOptions

<!-- ccb-lua-class:CcbSpaceRadiationOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:22244</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L22244)

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>shield_g_cm2?</code> | <code>number</code> | Effective areal density, 0 through 10000. Defaults to zero. |
| <code>solar_event_strength?</code> | <code>number</code> | Game intensity scale, 0 through 100. Defaults to zero. |
| <code>duration_s?</code> | <code>number</code> | Exposure at the sampled point, 0 through 1e9 seconds. Defaults to zero. |

### CcbSpaceRadiationSample

<!-- ccb-lua-class:CcbSpaceRadiationSample -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:22249</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L22249)

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>galactic_msv_h</code> | <code>number</code> | none |
| <code>trapped_msv_h</code> | <code>number</code> | none |
| <code>solar_msv_h</code> | <code>number</code> | none |
| <code>total_msv_h</code> | <code>number</code> | none |
| <code>dose_msv</code> | <code>number</code> | Sample rate times duration. No along-track integration. |

### CcbSpaceSightline

<!-- ccb-lua-class:CcbSpaceSightline -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:22226</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L22226)

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>earth_blocked</code> | <code>boolean</code> | none |
| <code>moon_blocked</code> | <code>boolean</code> | none |
| <code>visible</code> | <code>boolean</code> | Neither spherical body blocks the segment. |
| <code>distance_km</code> | <code>number</code> | none |
| <code>light_time_s</code> | <code>number</code> | One-way geometric light time, even if blocked. |

### CcbSpaceState

<!-- ccb-lua-class:CcbSpaceState -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:22195</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L22195)

Parallel inertial axes for both centers. At simulation t=0 the Earth prime meridian lies on +X and north is +Z. This is not J2000 or UTC.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>center</code> | <code>CcbSpaceBody</code> | none |
| <code>frame</code> | <code>&#x27;simulation_inertial&#x27;</code> | none |
| <code>time_s</code> | <code>number</code> | Shared simulation seconds; must be within +/- 1e11. |
| <code>position_km</code> | <code>CcbSpaceVector</code> | none |
| <code>velocity_km_s</code> | <code>CcbSpaceVector</code> | none |

### CcbSpaceVector

<!-- ccb-lua-class:CcbSpaceVector -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:22179</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L22179)

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>x</code> | <code>number</code> | none |
| <code>y</code> | <code>number</code> | none |
| <code>z</code> | <code>number</code> | none |

### CcbSpawnsApi

<!-- ccb-lua-class:CcbSpawnsApi -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:20858</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L20858)

**Methods and Functions (9):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:CcbSpawnsApi.choose_monster_from_group --><code>CcbSpawnsApi.choose_monster_from_group(group)</code> | <code>group</code>: <code>GameId</code> — GameId&lt;monster_group&gt;. | <code>GameId</code> — monster GameId&lt;monster&gt;. | Select one monster using the native group weights and RNG. |
| <!-- ccb-lua-function:CcbSpawnsApi.group_members --><code>CcbSpawnsApi.group_members(monster_group)</code> | <code>monster_group</code>: <code>GameId</code> — GameId&lt;monster_group&gt;. | <code>table[]</code> | Return detached candidate members of a registered monster group. |
| <!-- ccb-lua-function:CcbSpawnsApi.hallucination --><code>CcbSpawnsApi.hallucination(position, options)</code> | <code>position</code>: <code>TripointCoord</code> — Loaded absolute map-square center.<br><code>options?</code>: <code>CcbHallucinationSpawnOptions</code> | <code>CcbResult</code> — result Value contains spawned, handle, kind, and position. | none |
| <!-- ccb-lua-function:CcbSpawnsApi.hostile_hallucination --><code>CcbSpawnsApi.hostile_hallucination(position, target_range, lifespan)</code> | <code>position</code>: <code>TripointCoord</code> — Loaded absolute map-square center.<br><code>target_range</code>: <code>integer</code> — Maximum native distance from the avatar when selecting candidates.<br><code>lifespan</code>: <code>TimeDuration</code> — Native lifetime within 0 turns..10000 days; zero uses native defaults. | <code>boolean</code> — spawned True when a hallucination was placed. | Choose a loaded hostile monster near the avatar and place a hallucination of its type near position. One candidate uses no selection draw. Placement uses native randomized searches 1..10 tiles from position. |
| <!-- ccb-lua-function:CcbSpawnsApi.monster --><code>CcbSpawnsApi.monster(monster_type, position, radius, upgrade)</code> | <code>monster_type</code>: <code>GameId</code> — Monster definition ID.<br><code>position</code>: <code>TripointCoord</code> — Loaded absolute map-square coordinate.<br><code>radius?</code>: <code>integer</code> — Search radius 0..60, default 0; center first, then nearest available ring.<br><code>upgrade?</code>: <code>boolean</code> — Apply native monster upgrade after placement; defaults to true. | <code>CcbResult</code> — result Value contains handle, monster, position and hallucination; blocked when no position exists. | none |
| <!-- ccb-lua-function:CcbSpawnsApi.monster_configured --><code>CcbSpawnsApi.monster_configured(monster_type, position, options)</code> | <code>monster_type</code>: <code>GameId</code> — GameId&lt;monster&gt;.<br><code>position</code>: <code>TripointCoord</code> — Loaded absolute map-square center.<br><code>options?</code>: <code>CcbMonsterSpawnOptions</code> | <code>CcbResult</code> — result Value contains handle, monster, position and hallucination. | none |
| <!-- ccb-lua-function:CcbSpawnsApi.monster_from_group --><code>CcbSpawnsApi.monster_from_group(monster_group, position, options)</code> | <code>monster_group</code>: <code>GameId</code> — GameId&lt;monster_group&gt;.<br><code>position</code>: <code>TripointCoord</code> — Loaded absolute map-square center.<br><code>options?</code>: <code>CcbMonsterSpawnOptions</code> | <code>CcbResult</code> — result Value contains handle, monster, position and hallucination. | none |
| <!-- ccb-lua-function:CcbSpawnsApi.npc --><code>CcbSpawnsApi.npc(template, position, options)</code> | <code>template</code>: <code>GameId</code> — GameId&lt;npc_template&gt;.<br><code>position</code>: <code>TripointCoord</code> — Loaded absolute map-square placement center.<br><code>options?</code>: <code>CcbNpcSpawnOptions</code> | <code>CcbResult</code> — result Value contains handle, template, id, unique_id, position and hallucination. tracked/visible follow the native default creature tracker and active Avatar vision. Expected placement failures use blocked, spawn_rejected or spawn_unavailable. | Spawn one native NPC from its template. Compose loops in Lua to create groups. |
| <!-- ccb-lua-function:CcbSpawnsApi.population --><code>CcbSpawnsApi.population(monster_type, position, options)</code> | <code>monster_type</code>: <code>GameId</code> — GameId&lt;monster&gt; for one prototype, or GameId&lt;monster_group&gt; to draw and prepare a new member before each placement attempt.<br><code>position</code>: <code>TripointCoord</code> — Loaded absolute map-square center.<br><code>options?</code>: <code>CcbMonsterPopulationOptions</code> | <code>CcbResult</code> — result value contains native tracked spawned and visible counts. | Place a population through native randomized nearby-position searches. The native Monster prototype is prepared before the attempts; no additional upgrade pass runs. Counts/visibility follow the native loaded creature tracker, including hallucination tracking behavior. Blocked attempts are not errors and do not draw a lifespan. |

### CcbSpellCastingAdjustmentOptions

<!-- ccb-lua-class:CcbSpellCastingAdjustmentOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:21063</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L21063)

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
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:15076</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L15076)

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>force?</code> | <code>boolean</code> | Learn even when prerequisites are unmet. |
| <code>level?</code> | <code>integer</code> | Initial spell level. |
| <code>experience?</code> | <code>integer</code> | Initial spell experience. |

### CcbSpellQueryOptions

<!-- ccb-lua-class:CcbSpellQueryOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:15071</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L15071)

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | Non-negative page offset. |
| <code>limit?</code> | <code>integer</code> | Bounded page limit. |
| <code>query?</code> | <code>string</code> | Optional substring filter. |

### CcbSpellsApi

<!-- ccb-lua-class:CcbSpellsApi -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:15081</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L15081)

**Methods and Functions (31):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:CcbSpellsApi.adjust_casting --><code>CcbSpellsApi.adjust_casting(character, property, amount, options)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character.<br><code>property</code>: <code>&#x27;caster_level&#x27;&#124;&#x27;casting_time&#x27;&#124;&#x27;damage&#x27;&#124;&#x27;cost&#x27;&#124;&#x27;aoe&#x27;&#124;&#x27;range&#x27;&#124;&#x27;duration&#x27;&#124;&#x27;difficulty&#x27;&#124;&#x27;somatic_difficulty&#x27;&#124;&#x27;sound&#x27;&#124;&#x27;concentration&#x27;</code><br><code>amount</code>: <code>number</code> — Finite native adjustment.<br><code>options?</code>: <code>CcbSpellCastingAdjustmentOptions</code> | <code>CcbResult</code> | Add a temporary adjustment to matching known spells. |
| <!-- ccb-lua-function:CcbSpellsApi.adjust_school_levels --><code>CcbSpellsApi.adjust_school_levels(character, school, amount)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character.<br><code>school</code>: <code>GameId</code> — GameId&lt;mutation&gt; of the spell school.<br><code>amount</code>: <code>integer</code> — Signed native integer offset. | <code>CcbResult</code> — result value is the number of spells whose native setter was invoked. | Set each known spell of the school to its current effective level plus the signed amount. Native limits still apply. A negative resulting level forgets the spell. |
| <!-- ccb-lua-function:CcbSpellsApi.can_learn --><code>CcbSpellsApi.can_learn(character, id)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character handle.<br><code>id</code>: <code>GameId</code> — GameId&lt;spell&gt;. | <code>CcbResult</code> — result `value` is boolean. | none |
| <!-- ccb-lua-function:CcbSpellsApi.count --><code>CcbSpellsApi.count(character, school)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character.<br><code>school?</code>: <code>GameId</code> — GameId&lt;mutation&gt; of the spell school. Omit to count all schools. | <code>CcbResult</code> — result value is the number of matching known spells. | Count matching entries in the native spellbook, including known level-zero spells. |
| <!-- ccb-lua-function:CcbSpellsApi.definition --><code>CcbSpellsApi.definition(id)</code> | <code>id</code>: <code>GameId</code> — GameId&lt;spell&gt;. | <code>table</code> — Detached spell definition snapshot. | none |
| <!-- ccb-lua-function:CcbSpellsApi.definitions --><code>CcbSpellsApi.definitions(options)</code> | <code>options?</code>: <code>CcbSpellQueryOptions</code> | <code>table</code> — Detached bounded page of registered spell definitions. | none |
| <!-- ccb-lua-function:CcbSpellsApi.difficulty --><code>CcbSpellsApi.difficulty(character, spell, baseline)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character.<br><code>spell</code>: <code>GameId</code> — GameId&lt;spell&gt;.<br><code>baseline?</code>: <code>boolean</code> — Use definition difficulty even for a known spell. Defaults to false. | <code>CcbResult</code> — result value is the native numeric spell difficulty. | none |
| <!-- ccb-lua-function:CcbSpellsApi.effective_level --><code>CcbSpellsApi.effective_level(character, raw_spell_id)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character handle; no avatar fallback.<br><code>raw_spell_id</code>: <code>string</code> — Raw Native spell id text. | <code>CcbResult</code> — result `value` is the Native effective level. | Read the Native math spell_level() result for an exact Character. The Native null id selects the highest known level; unknown ids return -1. |
| <!-- ccb-lua-function:CcbSpellsApi.experience_for_level --><code>CcbSpellsApi.experience_for_level(spell, level)</code> | <code>spell</code>: <code>GameId</code> — GameId&lt;spell&gt;.<br><code>level</code>: <code>integer</code> — Native signed-int spell level. | <code>integer</code> — Native experience threshold saturated to the signed-int range. | Calculate the native spell-specific experience threshold at the supplied level. |
| <!-- ccb-lua-function:CcbSpellsApi.forget --><code>CcbSpellsApi.forget(character, spell)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character handle.<br><code>spell</code>: <code>GameId</code> — GameId&lt;spell&gt;. | <code>CcbResult</code> — result `value` contains the forgotten snapshot and whether the spell is still known. Unknown spells return not_known. | Forget a known spell through native level removal. |
| <!-- ccb-lua-function:CcbSpellsApi.gain_experience --><code>CcbSpellsApi.gain_experience(character, id, amount)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character handle.<br><code>id</code>: <code>GameId</code> — GameId&lt;spell&gt;.<br><code>amount</code>: <code>integer</code> — Experience points to add. | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbSpellsApi.gain_levels --><code>CcbSpellsApi.gain_levels(character, id, amount)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character handle.<br><code>id</code>: <code>GameId</code> — GameId&lt;spell&gt;.<br><code>amount</code>: <code>integer</code> — Spell levels to add. | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbSpellsApi.get --><code>CcbSpellsApi.get(character, spell)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character.<br><code>spell</code>: <code>GameId</code> — GameId&lt;spell&gt;. | <code>CcbResult</code> — result value contains a detached spell snapshot including experience, or not_known if absent. | none |
| <!-- ccb-lua-function:CcbSpellsApi.knows --><code>CcbSpellsApi.knows(character, id)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character handle.<br><code>id</code>: <code>GameId</code> — GameId&lt;spell&gt;. | <code>CcbResult</code> — result `value` is boolean. | none |
| <!-- ccb-lua-function:CcbSpellsApi.learn --><code>CcbSpellsApi.learn(character, id, options)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character handle.<br><code>id</code>: <code>GameId</code> — GameId&lt;spell&gt;.<br><code>options?</code>: <code>CcbSpellLearnOptions</code> | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbSpellsApi.level_adjustment --><code>CcbSpellsApi.level_adjustment(character, spell_id)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character handle.<br><code>spell_id?</code>: <code>GameId</code> — Optional GameId&lt;spell&gt;; omitted reads the global spell level adjustment. | <code>CcbResult</code> — result `value` is the numeric level adjustment. | none |
| <!-- ccb-lua-function:CcbSpellsApi.level_sum --><code>CcbSpellsApi.level_sum(character, school, minimum_level)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character.<br><code>school?</code>: <code>GameId</code> — GameId&lt;mutation&gt; of the spell school. Omit to include all schools.<br><code>minimum_level?</code>: <code>integer</code> — Minimum effective level, from 0 through 10000. Defaults to zero. | <code>CcbResult</code> — result value is the sum of the matching effective levels. | Sum effective levels of known spells at or above the minimum level. |
| <!-- ccb-lua-function:CcbSpellsApi.list --><code>CcbSpellsApi.list(character, options)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character handle.<br><code>options?</code>: <code>CcbSpellQueryOptions</code> | <code>CcbResult</code> — result `value` is a bounded page of known spell snapshots. | none |
| <!-- ccb-lua-function:CcbSpellsApi.mana --><code>CcbSpellsApi.mana(character)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character. | <code>CcbResult</code> — result value includes current and maximum as integers. | Read the native current and maximum mana. |
| <!-- ccb-lua-function:CcbSpellsApi.modify_mana --><code>CcbSpellsApi.modify_mana(character, amount)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character handle.<br><code>amount</code>: <code>integer</code> — Signed mana delta. | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbSpellsApi.queue_cast --><code>CcbSpellsApi.queue_cast(character, id, target)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character handle.<br><code>id</code>: <code>GameId</code> — GameId&lt;spell&gt;.<br><code>target</code>: <code>TripointCoord</code> — Absolute map-square target position. | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbSpellsApi.school_level --><code>CcbSpellsApi.school_level(character, school)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character.<br><code>school</code>: <code>GameId</code> — GameId&lt;mutation&gt; of the spell school. | <code>CcbResult</code> — result value is the highest effective level, or -1 when no matching spell is known. | Read the highest effective level among the Character's known spells of the supplied school. |
| <!-- ccb-lua-function:CcbSpellsApi.school_level_adjustment --><code>CcbSpellsApi.school_level_adjustment(character, school)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character handle.<br><code>school</code>: <code>GameId</code> — GameId&lt;mutation&gt; spell school trait id. | <code>CcbResult</code> — result `value` is the school level adjustment. | none |
| <!-- ccb-lua-function:CcbSpellsApi.set_casting_ignore --><code>CcbSpellsApi.set_casting_ignore(character, enabled)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character handle.<br><code>enabled</code>: <code>boolean</code> — Whether casting restriction ignore is enabled. | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbSpellsApi.set_experience --><code>CcbSpellsApi.set_experience(character, spell, experience, native_assignment)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character handle.<br><code>spell</code>: <code>GameId</code> — GameId&lt;spell&gt;.<br><code>experience</code>: <code>integer</code><br><code>native_assignment?</code>: <code>boolean</code> — True uses native signed-int assignment. Nonnegative experience can learn an unknown spell and negative experience forgets a known spell. | <code>CcbResult</code> — result Before and after snapshots are absent when the spell is unknown at that point. | Set experience. The default requires a known spell and accepts 0..1000000000. |
| <!-- ccb-lua-function:CcbSpellsApi.set_favorite --><code>CcbSpellsApi.set_favorite(character, id, favorite)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character handle.<br><code>id</code>: <code>GameId</code> — GameId&lt;spell&gt;.<br><code>favorite</code>: <code>boolean</code> | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbSpellsApi.set_level --><code>CcbSpellsApi.set_level(character, spell, level)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character.<br><code>spell</code>: <code>GameId</code> — GameId&lt;spell&gt;.<br><code>level</code>: <code>integer</code> — Native signed-int level, retained without an additional Platform cap. | <code>CcbResult</code> — result value contains before and after snapshots, each absent when the spell is not known at that point. | Assign a native spell level without granting its spell-school trait. Nonnegative levels can learn an unknown spell; negative levels forget it. |
| <!-- ccb-lua-function:CcbSpellsApi.set_level_adjustment --><code>CcbSpellsApi.set_level_adjustment(character, amount, spell_id)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character handle.<br><code>amount</code>: <code>number</code> — Target spell level adjustment.<br><code>spell_id?</code>: <code>GameId</code> — Optional GameId&lt;spell&gt;; omitted updates the global adjustment. | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbSpellsApi.set_mana --><code>CcbSpellsApi.set_mana(character, amount)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character handle.<br><code>amount</code>: <code>integer</code> — Target mana pool amount. | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbSpellsApi.set_mana_raw --><code>CcbSpellsApi.set_mana_raw(character, amount)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character.<br><code>amount</code>: <code>integer</code> — Native signed-int mana value. | <code>CcbResult</code> — result value contains before and after mana snapshots. | Set native mana directly, preserving signed and over-maximum mana values. |
| <!-- ccb-lua-function:CcbSpellsApi.set_school_level_adjustment --><code>CcbSpellsApi.set_school_level_adjustment(character, school, amount)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character handle.<br><code>school</code>: <code>GameId</code> — GameId&lt;mutation&gt; spell school trait id.<br><code>amount</code>: <code>number</code> — Target school level adjustment. | <code>CcbResult</code> | none |

### CcbStatisticsApi

<!-- ccb-lua-class:CcbStatisticsApi -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:16310</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L16310)

**Methods and Functions (10):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:CcbStatisticsApi.definition --><code>CcbStatisticsApi.definition(id)</code> | <code>id</code>: <code>GameId</code> — GameId&lt;statistic&gt;. | <code>table</code> — Detached statistic definition snapshot. | none |
| <!-- ccb-lua-function:CcbStatisticsApi.definitions --><code>CcbStatisticsApi.definitions(options)</code> | <code>options?</code>: <code>CcbStatisticsQueryOptions</code> | <code>table</code> — Detached bounded page of registered statistic definitions. | none |
| <!-- ccb-lua-function:CcbStatisticsApi.event --><code>CcbStatisticsApi.event(name, options)</code> | <code>name</code>: <code>string</code> — Registered native event type name.<br><code>options?</code>: <code>CcbStatisticsQueryOptions</code> | <code>CcbResult</code> — result `value` is a detached event history snapshot. | none |
| <!-- ccb-lua-function:CcbStatisticsApi.event_types --><code>CcbStatisticsApi.event_types(options)</code> | <code>options?</code>: <code>CcbStatisticsQueryOptions</code> | <code>table</code> — Detached bounded page of native event-type descriptors. | none |
| <!-- ccb-lua-function:CcbStatisticsApi.score --><code>CcbStatisticsApi.score(id)</code> | <code>id</code>: <code>GameId</code> — GameId&lt;score&gt;. | <code>CcbResult</code> — result `value` is a detached score snapshot. | none |
| <!-- ccb-lua-function:CcbStatisticsApi.scores --><code>CcbStatisticsApi.scores(options)</code> | <code>options?</code>: <code>CcbStatisticsQueryOptions</code> | <code>CcbResult</code> — result `value` is a bounded page of score snapshots. | none |
| <!-- ccb-lua-function:CcbStatisticsApi.transformation --><code>CcbStatisticsApi.transformation(id, options)</code> | <code>id</code>: <code>GameId</code> — GameId&lt;event_transformation&gt;.<br><code>options?</code>: <code>CcbStatisticsQueryOptions</code> | <code>CcbResult</code> — result `value` is a detached event-transformation snapshot. | none |
| <!-- ccb-lua-function:CcbStatisticsApi.transformations --><code>CcbStatisticsApi.transformations(options)</code> | <code>options?</code>: <code>CcbStatisticsQueryOptions</code> | <code>table</code> — Detached bounded page of event-transformation definitions. | none |
| <!-- ccb-lua-function:CcbStatisticsApi.value --><code>CcbStatisticsApi.value(id)</code> | <code>id</code>: <code>GameId</code> — GameId&lt;statistic&gt;. | <code>CcbResult</code> — result `value` is a detached statistic value snapshot. | none |
| <!-- ccb-lua-function:CcbStatisticsApi.values --><code>CcbStatisticsApi.values(options)</code> | <code>options?</code>: <code>CcbStatisticsQueryOptions</code> | <code>CcbResult</code> — result `value` is a bounded page of statistic value snapshots. | none |

### CcbStatisticsQueryOptions

<!-- ccb-lua-class:CcbStatisticsQueryOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:16305</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L16305)

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | Non-negative page offset. |
| <code>limit?</code> | <code>integer</code> | Bounded page limit. |
| <code>query?</code> | <code>string</code> | Optional substring filter. |

### CcbTargetingApi

<!-- ccb-lua-class:CcbTargetingApi -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:13344</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L13344)

**Methods and Functions (10):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:CcbTargetingApi.choose_adjacent --><code>CcbTargetingApi.choose_adjacent(message, allow_vertical)</code> | <code>message</code>: <code>string</code> — Prompt text, at most 1024 UTF-8 bytes; may be empty.<br><code>allow_vertical?</code>: <code>boolean</code> — Whether the picker may change z-level; defaults to false. | <code>TripointCoord&#124;nil</code> — selected Absolute adjacent map-square selection, or nil when cancelled. | none |
| <!-- ccb-lua-function:CcbTargetingApi.choose_adjacent_for_action --><code>CcbTargetingApi.choose_adjacent_for_action(message, failure_message, action, allow_vertical, allow_autoselect)</code> | <code>message</code>: <code>string</code> — Prompt text, at most 1024 UTF-8 bytes; may be empty.<br><code>failure_message</code>: <code>string</code> — Failure text shown when no adjacent tile matches the action.<br><code>action</code>: <code>string</code> — Native adjacent action selector.<br><code>allow_vertical?</code>: <code>boolean</code> — Defaults to false.<br><code>allow_autoselect?</code>: <code>boolean</code> — Defaults to true. | <code>TripointCoord&#124;nil</code> — selected Absolute map-square selection, or nil on failure/cancel. | none |
| <!-- ccb-lua-function:CcbTargetingApi.choose_adjacent_where --><code>CcbTargetingApi.choose_adjacent_where(message, failure_message, candidates, allow_vertical, allow_autoselect)</code> | <code>message</code>: <code>string</code> — Prompt text, at most 1024 UTF-8 bytes; may be empty.<br><code>failure_message</code>: <code>string</code> — Failure text shown when no candidate tile is adjacent.<br><code>candidates</code>: <code>TripointCoord[]</code> — Dense candidate absolute map-square positions.<br><code>allow_vertical?</code>: <code>boolean</code> — Defaults to false.<br><code>allow_autoselect?</code>: <code>boolean</code> — Defaults to true. | <code>TripointCoord&#124;nil</code> — selected Absolute map-square selection, or nil on failure/cancel. | none |
| <!-- ccb-lua-function:CcbTargetingApi.choose_adjacent_where_at --><code>CcbTargetingApi.choose_adjacent_where_at(center, message, failure_message, candidates, allow_vertical, allow_autoselect)</code> | <code>center</code>: <code>TripointCoord</code> — Absolute map-square center inside the active map.<br><code>message</code>: <code>string</code> — Prompt text, at most 1024 UTF-8 bytes; may be empty.<br><code>failure_message</code>: <code>string</code> — Failure text, at most 1024 UTF-8 bytes; may be empty.<br><code>candidates?</code>: <code>TripointCoord[]</code> — Dense candidate positions, each within one map square of center. Omit to allow all squares in the native adjacent selection area.<br><code>allow_vertical?</code>: <code>boolean</code> — Whether the picker may change z-level; defaults to false.<br><code>allow_autoselect?</code>: <code>boolean</code> — Whether to auto-select one valid candidate; defaults to true. | <code>TripointCoord&#124;nil</code> — selected Absolute map-square selection, or nil on failure/cancel. | none |
| <!-- ccb-lua-function:CcbTargetingApi.choose_area --><code>CcbTargetingApi.choose_area(message, start, allow_vertical)</code> | <code>message</code>: <code>string</code> — Prompt text, at most 1024 UTF-8 bytes; may be empty.<br><code>start?</code>: <code>TripointCoord</code> — Optional absolute map-square starting corner.<br><code>allow_vertical?</code>: <code>boolean</code> — Whether the area picker may change z-level; defaults to false. | <code>table&#124;nil</code> — area Detached `{ first: TripointCoord, second: TripointCoord }` selection, or nil when cancelled. | none |
| <!-- ccb-lua-function:CcbTargetingApi.choose_direction --><code>CcbTargetingApi.choose_direction(message, allow_vertical)</code> | <code>message</code>: <code>string</code> — Prompt text, at most 1024 UTF-8 bytes; may be empty.<br><code>allow_vertical?</code>: <code>boolean</code> — Whether the picker may change z-level; defaults to false. | <code>TripointCoord&#124;nil</code> — offset Relative direction offset (`rel_ms`), or nil when cancelled. | none |
| <!-- ccb-lua-function:CcbTargetingApi.choose_map_square --><code>CcbTargetingApi.choose_map_square(message, center, allow_vertical)</code> | <code>message</code>: <code>string</code> — Prompt text, at most 1024 UTF-8 bytes; may be empty.<br><code>center?</code>: <code>TripointCoord</code> — Optional absolute map-square center inside the active map.<br><code>allow_vertical?</code>: <code>boolean</code> — Whether the map picker may change z-level; defaults to false. | <code>TripointCoord&#124;nil</code> — selected Absolute map-square selection, or nil when cancelled. | none |
| <!-- ccb-lua-function:CcbTargetingApi.choose_overmap_point --><code>CcbTargetingApi.choose_overmap_point(message, center, distance)</code> | <code>message</code>: <code>string</code> — Prompt text, at most 1024 UTF-8 bytes; may be empty.<br><code>center?</code>: <code>TripointCoord</code> — Optional absolute overmap-terrain (`abs_omt`) starting center.<br><code>distance?</code>: <code>integer</code> — Optional maximum selection distance. | <code>TripointCoord&#124;nil</code> — selected Absolute overmap-terrain (`abs_omt`) selection, or nil when cancelled. | none |
| <!-- ccb-lua-function:CcbTargetingApi.choose_visible_map_square --><code>CcbTargetingApi.choose_visible_map_square(message, range)</code> | <code>message</code>: <code>string</code> — Prompt text, at most 1024 UTF-8 bytes; may be empty.<br><code>range</code>: <code>integer</code> — Targeting range from 0 through 1000. | <code>TripointCoord&#124;nil</code> — selected Absolute map-square selection, or nil when cancelled. | none |
| <!-- ccb-lua-function:CcbTargetingApi.look_around --><code>CcbTargetingApi.look_around()</code> | none | <code>TripointCoord&#124;nil</code> — selected Absolute map-square inspected by look-around, or nil when cancelled. | none |

### CcbTechniqueChoice

<!-- ccb-lua-class:CcbTechniqueChoice -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:14534</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L14534)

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
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:14528</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L14528)

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>critical?</code> | <code>boolean</code> | Defaults to false. |
| <code>dodge_counter?</code> | <code>boolean</code> | Defaults to false. |
| <code>block_counter?</code> | <code>boolean</code> | Defaults to false. |
| <code>blacklist?</code> | <code>(string&#124;GameId)[]</code> | Raw technique IDs, including empty, unknown, NUL-containing and long text; typed entries use martial_art_technique kind. Order and duplicates are preserved. |

### CcbTechniqueChoiceResult

<!-- ccb-lua-class:CcbTechniqueChoiceResult -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:14543</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L14543) · **Inherits:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>value</code> | <code>CcbTechniqueChoice&#124;nil</code> | Present on success. |

### CcbTechniqueDefinitionSnapshot

<!-- ccb-lua-class:CcbTechniqueDefinitionSnapshot -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:19853</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L19853)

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
| <code>goal</code> | <code>string</code> | none |
| <code>avatar_message</code> | <code>string</code> | none |
| <code>npc_message</code> | <code>string</code> | none |
| <code>defensive</code> | <code>boolean</code> | none |
| <code>side_switch</code> | <code>boolean</code> | none |
| <code>dummy</code> | <code>boolean</code> | none |
| <code>critical_only</code> | <code>boolean</code> | none |
| <code>critical_compatible</code> | <code>boolean</code> | none |
| <code>reach_only</code> | <code>boolean</code> | none |
| <code>reach_compatible</code> | <code>boolean</code> | none |
| <code>dodge_counter</code> | <code>boolean</code> | none |
| <code>block_counter</code> | <code>boolean</code> | none |
| <code>miss_recovery</code> | <code>boolean</code> | none |
| <code>grab_break</code> | <code>boolean</code> | none |
| <code>disarms</code> | <code>boolean</code> | none |
| <code>take_weapon</code> | <code>boolean</code> | none |
| <code>needs_ammo</code> | <code>boolean</code> | none |
| <code>wall_adjacent</code> | <code>boolean</code> | none |
| <code>weight</code> | <code>integer</code> | none |
| <code>repeat_min</code> | <code>integer</code> | none |
| <code>repeat_max</code> | <code>integer</code> | none |
| <code>down_duration</code> | <code>integer</code> | none |
| <code>stun_duration</code> | <code>integer</code> | none |
| <code>knockback_distance</code> | <code>integer</code> | none |
| <code>knockback_spread</code> | <code>number</code> | none |
| <code>knockback_follow</code> | <code>boolean</code> | none |
| <code>area</code> | <code>string</code> | none |
| <code>flags</code> | <code>CcbTechniqueFlagPage</code> | none |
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
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:19847</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L19847)

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>items</code> | <code>string[]</code> | none |
| <code>total</code> | <code>integer</code> | none |
| <code>returned</code> | <code>integer</code> | none |
| <code>truncated</code> | <code>boolean</code> | none |

### CcbTechniqueIdPage

<!-- ccb-lua-class:CcbTechniqueIdPage -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:19841</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L19841)

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>items</code> | <code>GameId[]</code> | none |
| <code>total</code> | <code>integer</code> | none |
| <code>returned</code> | <code>integer</code> | none |
| <code>truncated</code> | <code>boolean</code> | none |

### CcbTechniqueState

<!-- ccb-lua-class:CcbTechniqueState -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:19969</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L19969)

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>GameId</code> | GameId&lt;martial_art_technique&gt;. |
| <code>available</code> | <code>boolean</code> | Whether native and Lua activation requirements permit starting now; target checks are separate. |
| <code>reason</code> | <code>string</code> | Localized unavailability reason, empty when available. |
| <code>base_cooldown_seconds</code> | <code>number</code> | none |
| <code>remaining_seconds</code> | <code>number</code> | Read-only remaining cooldown, derived from native calendar time. |

### CcbThermalSnapshotRestoreOptions

<!-- ccb-lua-class:CcbThermalSnapshotRestoreOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:18834</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L18834)

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>keep_snapshot?</code> | <code>boolean</code> | Keep the snapshot slot after restoring instead of consuming it. |
| <code>discard_last_damage_if_missing?</code> | <code>boolean</code> | Discard recorded last damage when the snapshot slot is missing. |
| <code>fallback_hit?</code> | <code>table</code> | Optional fallback legacy hit `{ part: string, amount: integer, pain?: integer }`. |

### CcbTimeApi

<!-- ccb-lua-class:CcbTimeApi -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:357</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L357)

**Methods and Functions (13):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:CcbTimeApi.advance --><code>CcbTimeApi.advance(duration, expected)</code> | <code>duration</code>: <code>TimeDuration</code> — Positive duration to advance.<br><code>expected?</code>: <code>TimePoint</code> — Optional optimistic-concurrency expected current time. | <code>CcbResult</code> — result `value` contains previous, current, delta, and simulated_turns. | none |
| <!-- ccb-lua-function:CcbTimeApi.before_time_starts --><code>CcbTimeApi.before_time_starts()</code> | none | <code>TimePoint</code> — Native before-time-starts sentinel. | none |
| <!-- ccb-lua-function:CcbTimeApi.calendar --><code>CcbTimeApi.calendar()</code> | none | <code>table</code> — Detached calendar configuration snapshot (season length, start points, eternal day/night/season flags). | none |
| <!-- ccb-lua-function:CcbTimeApi.duration --><code>CcbTimeApi.duration(value, unit)</code> | <code>value</code>: <code>integer</code> — Whole units within the native signed-int turn range after conversion.<br><code>unit</code>: <code>string</code> — Supported native time unit. | <code>TimeDuration</code> | none |
| <!-- ccb-lua-function:CcbTimeApi.duration_from_turns --><code>CcbTimeApi.duration_from_turns(turns)</code> | <code>turns</code>: <code>number</code> | <code>TimeDuration</code> | Convert fractional turns using native truncation toward zero; zero and negative values are preserved. Reject nonfinite values or a truncated result outside native signed-int bounds. |
| <!-- ccb-lua-function:CcbTimeApi.infinite_duration --><code>CcbTimeApi.infinite_duration()</code> | none | <code>TimeDuration</code> — Native indefinitely-long duration, matching authored infinite durations. | none |
| <!-- ccb-lua-function:CcbTimeApi.limits --><code>CcbTimeApi.limits()</code> | none | <code>table</code> — Bounded time-mutation limits and turn bounds. | none |
| <!-- ccb-lua-function:CcbTimeApi.now --><code>CcbTimeApi.now()</code> | none | <code>TimePoint</code> — Current native calendar time. | none |
| <!-- ccb-lua-function:CcbTimeApi.point --><code>CcbTimeApi.point(turn)</code> | <code>turn</code>: <code>integer</code> — Native signed-int turn. | <code>TimePoint</code> | none |
| <!-- ccb-lua-function:CcbTimeApi.reschedule --><code>CcbTimeApi.reschedule(key, duration)</code> | <code>key</code>: <code>string</code> — Timed-event key to reschedule.<br><code>duration</code>: <code>TimeDuration</code> — Relative reschedule offset. | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbTimeApi.set_now --><code>CcbTimeApi.set_now(point, expected)</code> | <code>point</code>: <code>TimePoint</code> — Target calendar time point.<br><code>expected?</code>: <code>TimePoint</code> — Optional optimistic-concurrency expected current time. | <code>CcbResult</code> — result `value` contains previous, current, delta, and simulated_turns. | none |
| <!-- ccb-lua-function:CcbTimeApi.snapshot --><code>CcbTimeApi.snapshot(point)</code> | <code>point?</code>: <code>TimePoint</code> — Target point; defaults to the current calendar time. | <code>table</code> — Detached calendar snapshot for the time point. | none |
| <!-- ccb-lua-function:CcbTimeApi.turn_zero --><code>CcbTimeApi.turn_zero()</code> | none | <code>TimePoint</code> — Native turn zero. | none |

### CcbTimeSnapshot

<!-- ccb-lua-class:CcbTimeSnapshot -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:20581</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L20581)

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>turn</code> | <code>integer</code> | none |
| <code>year</code> | <code>integer</code> | none |
| <code>season_id</code> | <code>string</code> | none |
| <code>season_name</code> | <code>string</code> | none |

### CcbTimedActivityOptions

<!-- ccb-lua-class:CcbTimedActivityOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:18731</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L18731)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>allow_auto_needs?</code> | <code>boolean</code> | Permit an activity whose definition enables native automatic needs. |

### CcbTradeAllowanceSettlement

<!-- ccb-lua-class:CcbTradeAllowanceSettlement -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:18413</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L18413)

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>strategy</code> | <code>&#x27;npc_allowance&#x27;</code> | Commit the allowance and native offer price already bound into the quote. |
| <code>currency</code> | <code>&#x27;cash&#x27;</code> | Cash-denominated NPC allowance; no cash balance is transferred. |

### CcbTradeApi

<!-- ccb-lua-class:CcbTradeApi -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:18576</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L18576)

**Methods and Functions (7):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:CcbTradeApi.commit --><code>CcbTradeApi.commit(token, settlement)</code> | <code>token</code>: <code>TradeQuoteToken</code> — Runtime-owned nonpersistent quote token.<br><code>settlement</code>: <code>CcbTradeSettlement</code> — Explicit `npc_debt` or `npc_allowance` settlement matching the quote; no implicit avatar/current trader is used. | <code>CcbTradeCommitResult</code> — result `value` is published only after atomic two-way Item transfer and NPC debt settlement; `error.code` reports consumed/stale/rejection/rollback failures. | none |
| <!-- ccb-lua-function:CcbTradeApi.get --><code>CcbTradeApi.get(token)</code> | <code>token</code>: <code>TradeQuoteToken</code> — Runtime-owned nonpersistent quote token. | <code>CcbResult</code> — result `value` is the still-valid detached CcbTradeQuoteSnapshot; stale tokens fail closed. | none |
| <!-- ccb-lua-function:CcbTradeApi.open --><code>CcbTradeApi.open(seller, buyer, cost, title, use_delegate)</code> | <code>seller</code>: <code>GameHandle</code> — Exact NPC handle.<br><code>buyer</code>: <code>GameHandle</code> — Exact active avatar handle.<br><code>cost</code>: <code>integer</code> — Nonnegative service cost added to the barter balance.<br><code>title</code>: <code>string</code> — Deal title, at most 4096 bytes and no NUL.<br><code>use_delegate?</code>: <code>boolean</code> — Resolve the seller's native intercom trade delegate; defaults to false. | <code>CcbResult</code> — result `value` is true when accepted, false when cancelled. | Open the native barter window. Both handles are explicit; only the active avatar is supported as buyer. Runtime write phase only. Does not replace exact-Item quote/commit. |
| <!-- ccb-lua-function:CcbTradeApi.order_price --><code>CcbTradeApi.order_price(seller, buyer, item_type, count)</code> | <code>seller</code>: <code>GameHandle</code> — Exact NPC handle.<br><code>buyer</code>: <code>GameHandle</code> — Exact different Character handle.<br><code>item_type</code>: <code>GameId</code> — Valid GameId&lt;item&gt;.<br><code>count</code>: <code>integer</code> — Quantity, 1..1000000 (charges for charge-counted items). | <code>CcbResult</code> — result `value` is { item: GameId, item_name: string, count: integer, cost_cents: integer, count_by_charges: boolean }. Invalid/nonpositive/overflow prices fail closed. | Read-only native price for a made-to-order item prototype, not an inventory reservation. Includes the native NPC pricing rules. Call again immediately before payment; delivery remains explicit Lua inventory logic. |
| <!-- ccb-lua-function:CcbTradeApi.pay --><code>CcbTradeApi.pay(seller, buyer, cost)</code> | <code>seller</code>: <code>GameHandle</code> — Exact NPC handle.<br><code>buyer</code>: <code>GameHandle</code> — Exact active avatar handle.<br><code>cost</code>: <code>integer</code> — Nonnegative service cost in cents. | <code>CcbResult</code> — result `value` is true when paid, false when cancelled. | Pay the NPC using their existing credit ledger or the native barter window. No implicit buyer. Runtime write phase only. |
| <!-- ccb-lua-function:CcbTradeApi.quote --><code>CcbTradeApi.quote(seller, buyer, lines, options)</code> | <code>seller</code>: <code>GameHandle</code> — Exact seller Character/NPC handle; never inferred from avatar/current trader.<br><code>buyer</code>: <code>GameHandle</code> — Exact buyer Character/NPC handle; never inferred from avatar/current trader.<br><code>lines</code>: <code>CcbTradeQuoteLineInput[]</code> — Dense explicit direction, Item, quantity, source-holder, and destination-holder lines.<br><code>options</code>: <code>CcbTradeQuoteOptions</code> — Required explicit settlement strategy and currency. | <code>CcbResult</code> — result `value` is a detached CcbTradeQuoteSnapshot; quote performs no Item, currency, debt, or opinion mutation. | none |
| <!-- ccb-lua-function:CcbTradeApi.selling_offers --><code>CcbTradeApi.selling_offers(seller)</code> | <code>seller</code>: <code>GameHandle</code> — Exact NPC. | <code>CcbResult</code> — result Value is a dense CcbSellingOffer[] in native order, without truncation. Query does not reserve or transfer items; revalidate through exact-item transactions. | none |

### CcbTradeCommitError

<!-- ccb-lua-class:CcbTradeCommitError -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:18542</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L18542) · **Inherits:** [<code>CcbPlatformResultError</code>](entrypoint-and-core.md#ccbplatformresulterror)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>code</code> | <code>CcbTradeCommitErrorCode</code> | Stable commit rejection, stale, or rollback code. |

### CcbTradeCommitLineResult

<!-- ccb-lua-class:CcbTradeCommitLineResult -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:18545</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L18545)

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>direction</code> | <code>&#x27;seller_to_buyer&#x27;&#124;&#x27;buyer_to_seller&#x27;</code> | none |
| <code>item_uid</code> | <code>integer</code> | Source Item UID captured by the quote. |
| <code>transferred_item_uid</code> | <code>integer</code> | Destination Item UID after full or partial extraction. |
| <code>quantity</code> | <code>integer</code> | Exact quantity transferred. |
| <code>total</code> | <code>integer</code> | Detached authoritative quoted line total. |

### CcbTradeCommitResult

<!-- ccb-lua-class:CcbTradeCommitResult -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:18572</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L18572) · **Inherits:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>value?</code> | <code>CcbTradeCommitValue</code> | Present only after atomic Item transfer and publication of the selected NPC debt or allowance settlement. |
| <code>error?</code> | <code>CcbTradeCommitError</code> | Present for invalid, consumed, stale, rejected, or rollback-failed commits. |

### CcbTradeCommitValue

<!-- ccb-lua-class:CcbTradeCommitValue -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:18552</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L18552)

**Fields (18):**

| Field | Type | Description |
| --- | --- | --- |
| <code>committed</code> | <code>true</code> | True only after every Item and settlement publication succeeds. |
| <code>allowance?</code> | <code>integer</code> | Native allowance bound at quote time; present only for npc_allowance. |
| <code>allowance_offer_price?</code> | <code>number</code> | Native selling offer price bound at quote time; may be fractional. |
| <code>consumed</code> | <code>true</code> | The QuoteToken is permanently single-use after success. |
| <code>quote_id</code> | <code>integer</code> | Committed quote identity. |
| <code>commit_generation</code> | <code>integer</code> | Monotonic generation after consuming the token. |
| <code>settlement_strategy</code> | <code>CcbTradeCommitSettlementStrategy</code> | none |
| <code>currency</code> | <code>&#x27;cash&#x27;</code> | none |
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
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:18409</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L18409)

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>strategy</code> | <code>&#x27;npc_debt&#x27;</code> | Ordinary NPC debt settlement. |
| <code>currency</code> | <code>&#x27;cash&#x27;</code> | Explicit cash-denominated NPC debt account. |

### CcbTradeQuoteHolder

<!-- ccb-lua-class:CcbTradeQuoteHolder -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:18420</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L18420)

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
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:18427</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L18427) · **Inherits:** [<code>CcbTradeQuoteHolder</code>](#ccbtradequoteholder)

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>locator</code> | <code>table&lt;string, any&gt;</code> | Detached canonical holder locator captured at quote time. |
| <code>mutation_generation</code> | <code>integer</code> | Global holder epoch captured at quote time. |

### CcbTradeQuoteLineInput

<!-- ccb-lua-class:CcbTradeQuoteLineInput -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:18431</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L18431)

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
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:18442</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L18442)

**Fields (15):**

| Field | Type | Description |
| --- | --- | --- |
| <code>direction</code> | <code>&#x27;seller_to_buyer&#x27;&#124;&#x27;buyer_to_seller&#x27;</code> | none |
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
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:18438</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L18438)

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>settlement</code> | <code>CcbTradeQuoteSettlement</code> | Explicit settlement options with `strategy` and `currency`; no implicit participant or player-cash default. |
| <code>expiry_turns?</code> | <code>integer</code> | Positive bounded quote lifetime in turns. |

### CcbTradeQuoteSettlement

<!-- ccb-lua-class:CcbTradeQuoteSettlement -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:18402</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L18402)

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>strategy</code> | <code>CcbTradeQuoteSettlementStrategy</code> | Explicit quote settlement preflight strategy. |
| <code>currency</code> | <code>&#x27;cash&#x27;</code> | Explicit supported currency; quote rejects other currencies. |
| <code>allowance?</code> | <code>integer</code> | Required only for npc_allowance; native signed int. One whole native offered Item, NPC seller and active avatar buyer required; strict price < owed + allowance. The native offer price is recomputed, never supplied by Lua. |

### CcbTradeQuoteSnapshot

<!-- ccb-lua-class:CcbTradeQuoteSnapshot -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:18459</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L18459)

**Fields (33):**

| Field | Type | Description |
| --- | --- | --- |
| <code>token</code> | <code>TradeQuoteToken</code> | Runtime-owned nonpersistent QuoteToken. |
| <code>allowance?</code> | <code>integer</code> | Native allowance bound at quote time; present only for npc_allowance. |
| <code>allowance_offer_price?</code> | <code>number</code> | Native selling offer price bound at quote time; may be fractional. |
| <code>seller</code> | <code>GameHandle</code> | Exact seller Character/NPC handle. |
| <code>buyer</code> | <code>GameHandle</code> | Exact buyer Character/NPC handle. |
| <code>seller_stable_id</code> | <code>integer</code> | none |
| <code>buyer_stable_id</code> | <code>integer</code> | none |
| <code>seller_identity_generation</code> | <code>integer</code> | none |
| <code>buyer_identity_generation</code> | <code>integer</code> | none |
| <code>holder_mutation_generation</code> | <code>integer</code> | Any Item mutation invalidates this quote and all other quotes. |
| <code>pricing_generation</code> | <code>integer</code> | none |
| <code>faction_generation</code> | <code>integer</code> | none |
| <code>debt_generation</code> | <code>integer</code> | none |
| <code>opinion_generation</code> | <code>integer</code> | none |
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
| <code>buyer_cash_before</code> | <code>integer</code> | none |
| <code>seller_cash_before</code> | <code>integer</code> | none |
| <code>free_exchange</code> | <code>boolean</code> | Whether the authoritative NPC rules permit free exchange. |
| <code>issued_turn</code> | <code>integer</code> | none |
| <code>expires_turn</code> | <code>integer</code> | none |
| <code>available_settlement_modes</code> | <code>string[]</code> | Modes explicitly accepted by the authoritative rules. |
| <code>lines</code> | <code>CcbTradeQuoteLineSnapshot[]</code> | Detached line snapshots. |
| <code>rejection_reasons</code> | <code>string[]</code> | Empty for a successful quote; rejected requests return CcbResult.error instead. |

### CcbTroposphereReference

<!-- ccb-lua-class:CcbTroposphereReference -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:22126</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L22126)

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>altitude_m</code> | <code>number</code> | Reference altitude above mean sea level, from -500 to 11000 m. |
| <code>temperature_k</code> | <code>number</code> | Reference temperature, from 180 to 340 K. |
| <code>pressure_pa</code> | <code>number</code> | Reference pressure, from 10000 to 120000 Pa. |

### CcbTroposphereSample

<!-- ccb-lua-class:CcbTroposphereSample -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:22131</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L22131)

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>temperature_k</code> | <code>number</code> | Temperature in kelvin. |
| <code>pressure_pa</code> | <code>number</code> | Pressure in pascals. |
| <code>density_kg_m3</code> | <code>number</code> | Dry air density in kilograms per cubic meter. |
| <code>speed_of_sound_m_s</code> | <code>number</code> | Speed of sound in meters per second. |

### CcbTypesApi

<!-- ccb-lua-class:CcbTypesApi -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:19029</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L19029)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>null</code> | <code>NullValue</code> | Immutable empty value retained across scalar payloads and saves. |

**Methods and Functions (2):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:CcbTypesApi.id --><code>CcbTypesApi.id(kind, value)</code> | <code>kind</code>: <code>string</code> — Supported native ID kind.<br><code>value</code>: <code>string</code> — Stable ID text. | <code>GameId</code> | Construct a typed ID; use is_valid() to inspect whether its definition exists. |
| <!-- ccb-lua-function:CcbTypesApi.id_kinds --><code>CcbTypesApi.id_kinds()</code> | none | <code>string[]</code> — Supported native ID kinds. | none |

### CcbUnitsApi

<!-- ccb-lua-class:CcbUnitsApi -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:16355</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L16355)

**Methods and Functions (3):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:CcbUnitsApi.kinds --><code>CcbUnitsApi.kinds()</code> | none | <code>string[]</code> — Supported native unit family kinds. | none |
| <!-- ccb-lua-function:CcbUnitsApi.new --><code>CcbUnitsApi.new(kind, value, unit)</code> | <code>kind</code>: <code>string</code> — Native unit family kind (e.g. 'mass', 'volume', 'energy', 'angle', 'length').<br><code>value</code>: <code>integer&#124;number</code> — Numeric magnitude.<br><code>unit</code>: <code>string</code> — Unit name belonging to `kind`. | <code>UnitValue</code> | none |
| <!-- ccb-lua-function:CcbUnitsApi.units --><code>CcbUnitsApi.units(kind)</code> | <code>kind</code>: <code>string</code> — Native unit family kind. | <code>string[]</code> — Supported unit names for `kind`. | none |

### CcbVariableCopyResult

<!-- ccb-lua-class:CcbVariableCopyResult -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:19062</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L19062) · **Inherits:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>value?</code> | <code>CcbVariableCopyValue</code> | none |

### CcbVariableCopyValue

<!-- ccb-lua-class:CcbVariableCopyValue -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:19058</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L19058)

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>source_exists</code> | <code>boolean</code> | none |
| <code>destination_existed</code> | <code>boolean</code> | none |

### CcbVariableMutationOptions

<!-- ccb-lua-class:CcbVariableMutationOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:19049</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L19049)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>include_before?</code> | <code>boolean</code> | Include the prior value in the result (default true). False omits `value.before` and skips converting the prior value to Lua. |

### CcbVariableNumberReadOptions

<!-- ccb-lua-class:CcbVariableNumberReadOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:19143</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L19143)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>strict?</code> | <code>boolean</code> | Default false. True returns a variable_type_mismatch error for incompatible stored types, preserving valid zero and missing keys. |

### CcbVariableNumberReadResult

<!-- ccb-lua-class:CcbVariableNumberReadResult -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:19140</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L19140) · **Inherits:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>value?</code> | <code>CcbVariableNumberReadValue</code> | none |

### CcbVariableNumberReadValue

<!-- ccb-lua-class:CcbVariableNumberReadValue -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:19136</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L19136)

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>exists</code> | <code>boolean</code> | Whether the selected native storage key is present. |
| <code>value?</code> | <code>number</code> | Native numeric read; explicit empty values yield zero, missing keys yield nil. |

### CcbVariableReadResult

<!-- ccb-lua-class:CcbVariableReadResult -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:19046</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L19046) · **Inherits:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>value?</code> | <code>CcbVariableReadValue</code> | none |

### CcbVariableReadValue

<!-- ccb-lua-class:CcbVariableReadValue -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:19042</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L19042)

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>exists</code> | <code>boolean</code> | Whether the requested variable is present. |
| <code>value?</code> | <code>any</code> | Stored value; empty array slots use NullValue. Top-level empty and missing values are nil; use exists to distinguish. |

### CcbVariableStringReadResult

<!-- ccb-lua-class:CcbVariableStringReadResult -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:19111</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L19111) · **Inherits:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>value?</code> | <code>CcbVariableStringReadValue</code> | none |

### CcbVariableStringReadValue

<!-- ccb-lua-class:CcbVariableStringReadValue -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:19107</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L19107)

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>exists</code> | <code>boolean</code> | Whether the selected storage key is present. |
| <code>value?</code> | <code>string</code> | Native string value; stored empty or incompatible values return the native empty string, while missing keys return nil. |

### CcbVariableTripointReadResult

<!-- ccb-lua-class:CcbVariableTripointReadResult -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:19177</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L19177) · **Inherits:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>value?</code> | <code>CcbVariableTripointReadValue</code> | none |

### CcbVariableTripointReadValue

<!-- ccb-lua-class:CcbVariableTripointReadValue -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:19173</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L19173)

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>exists</code> | <code>boolean</code> | Whether the selected native storage key is present. |
| <code>value?</code> | <code>TripointCoord</code> | Native absolute map-square coordinate; missing keys yield nil. |

### CcbVariablesApi

<!-- ccb-lua-class:CcbVariablesApi -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:19052</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L19052)

**Methods and Functions (19):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:CcbVariablesApi.copy --><code>CcbVariablesApi.copy(source_owner, source_key, destination_owner, destination_key)</code> | <code>source_owner</code>: <code>GameHandle&#124;CcbDialogueParticipant&#124;nil</code><br><code>source_key</code>: <code>string</code> — Native GameHandle/global storage key; callback-context key limits do not apply.<br><code>destination_owner</code>: <code>GameHandle&#124;CcbDialogueParticipant&#124;nil</code><br><code>destination_key</code>: <code>string</code> — Native GameHandle/global storage key; callback-context key limits do not apply. | <code>CcbVariableCopyResult</code> | Copy native values without converting arrays, nulls, coordinates, or full-length strings through Lua. Both owners are validated before mutation; missing sources write a stored empty value. An active write callback is required. Use nil owners for the global variable store. |
| <!-- ccb-lua-function:CcbVariablesApi.get --><code>CcbVariablesApi.get(owner, key)</code> | <code>owner</code>: <code>GameHandle&#124;CcbDialogueParticipant</code> — Explicit live variable-owning creature, item, vehicle, or computer talker.<br><code>key</code>: <code>string</code> — Native actor/item/vehicle/computer storage key; callback-context key limits do not apply. | <code>CcbVariableReadResult</code> | none |
| <!-- ccb-lua-function:CcbVariablesApi.get_context_number --><code>CcbVariablesApi.get_context_number(context, key, options)</code> | <code>context</code>: <code>table&lt;string, any&gt;&#124;nil</code><br><code>key</code>: <code>string</code> — Raw key, including empty, long and embedded-NUL bytes.<br><code>options?</code>: <code>CcbVariableNumberReadOptions</code> | <code>CcbVariableNumberReadResult</code> | Read the numeric type of a callback slot. Boolean values use native numeric storage (1 or 0). NullValue yields zero without a diagnostic; strings, arrays and absolute map-square coordinates emit the native type diagnostic and yield zero. Array contents are not traversed. With strict=true, incompatible types return variable_type_mismatch without traversing array contents or emitting a type diagnostic. |
| <!-- ccb-lua-function:CcbVariablesApi.get_context_string --><code>CcbVariablesApi.get_context_string(context, key)</code> | <code>context</code>: <code>table&lt;string, any&gt;&#124;nil</code> — Callback data; nil means all keys are missing.<br><code>key</code>: <code>string</code> — Raw storage key; empty, long, control and embedded-NUL bytes are allowed. | <code>CcbVariableStringReadResult</code> | Read the string type of a callback data slot, preserving missing versus explicit NullValue. Strings retain all bytes. Numbers/booleans, arrays and absolute map-square coordinates emit the same native diag_value string-type diagnostic and return an empty string; NullValue is empty without a diagnostic. Only the outer storage type is queried: Lua tables are array-typed here, and their contents are not copied or validated. |
| <!-- ccb-lua-function:CcbVariablesApi.get_context_tripoint --><code>CcbVariablesApi.get_context_tripoint(context, key)</code> | <code>context</code>: <code>table&lt;string, any&gt;&#124;nil</code> — Nil means all keys are missing.<br><code>key</code>: <code>string</code> — Raw callback storage key. | <code>CcbVariableTripointReadResult</code> | Read only the coordinate type of a callback slot; accepted coordinates must be absolute map squares. NullValue yields zero without a diagnostic. Numeric/boolean, string and table values emit the Native type diagnostic and yield zero. Tables are queried as the Native array type without traversing their contents. |
| <!-- ccb-lua-function:CcbVariablesApi.get_global --><code>CcbVariablesApi.get_global(key)</code> | <code>key</code>: <code>string</code> — Native global storage key; callback-context key limits do not apply. | <code>CcbVariableReadResult</code> | none |
| <!-- ccb-lua-function:CcbVariablesApi.get_global_number --><code>CcbVariablesApi.get_global_number(key, options)</code> | <code>key</code>: <code>string</code> — Raw native global key.<br><code>options?</code>: <code>CcbVariableNumberReadOptions</code> | <code>CcbVariableNumberReadResult</code> | Read the native numeric type directly, including legacy conversion and type diagnostics. A stored incompatible type emits its native diagnostic and yields zero; no array snapshot limits apply. With strict=true, incompatible types return a structured error instead of emitting a type diagnostic and yielding zero. Legacy conversion retains native caching and diagnostics in either mode. |
| <!-- ccb-lua-function:CcbVariablesApi.get_global_string --><code>CcbVariablesApi.get_global_string(key)</code> | <code>key</code>: <code>string</code> — Native global storage key; full byte sequences are preserved. | <code>CcbVariableStringReadResult</code> | Read the native string type directly without converting the full stored value through Lua. Preserves native legacy-string conversion and type-mismatch diagnostics; array snapshot limits do not apply. |
| <!-- ccb-lua-function:CcbVariablesApi.get_global_tripoint --><code>CcbVariablesApi.get_global_tripoint(key)</code> | <code>key</code>: <code>string</code> — Raw native global storage key. | <code>CcbVariableTripointReadResult</code> | Read a Native global coordinate with the same conversion, presence and diagnostics as get_tripoint. |
| <!-- ccb-lua-function:CcbVariablesApi.get_number --><code>CcbVariablesApi.get_number(owner, key, options)</code> | <code>owner</code>: <code>GameHandle&#124;CcbDialogueParticipant</code> — Creature, item, vehicle, or computer variable owner.<br><code>key</code>: <code>string</code> — Raw native storage key.<br><code>options?</code>: <code>CcbVariableNumberReadOptions</code> | <code>CcbVariableNumberReadResult</code> | Read an actor, item or vehicle variable directly as a native number, retaining handle validation. Strict reads distinguish type errors from zero/missing; handle errors remain their original error codes. |
| <!-- ccb-lua-function:CcbVariablesApi.get_string --><code>CcbVariablesApi.get_string(owner, key)</code> | <code>owner</code>: <code>GameHandle&#124;CcbDialogueParticipant</code> — Creature, item, vehicle, or computer variable owner.<br><code>key</code>: <code>string</code> — Native storage key; full byte sequences are preserved. | <code>CcbVariableStringReadResult</code> | Read an actor, item, or vehicle variable as the native string type without converting the full stored value through Lua. Preserves native legacy-string conversion and type-mismatch diagnostics; array snapshot limits do not apply. |
| <!-- ccb-lua-function:CcbVariablesApi.get_tripoint --><code>CcbVariablesApi.get_tripoint(owner, key)</code> | <code>owner</code>: <code>GameHandle&#124;CcbDialogueParticipant</code> — Creature, item, vehicle, or computer variable owner; retains handle lifetime checks.<br><code>key</code>: <code>string</code> — Raw native key; empty, long and embedded-NUL bytes are supported. | <code>CcbVariableTripointReadResult</code> | Read a stored Native coordinate, retaining legacy-string conversion and type-mismatch diagnostics. Explicit empty values yield the native zero coordinate; incompatible values yield zero with their native diagnostic. Ordinary strings are not parsed as legacy coordinates; unrelated arrays are not traversed or snapshotted. |
| <!-- ccb-lua-function:CcbVariablesApi.remove --><code>CcbVariablesApi.remove(owner, key, options)</code> | <code>owner</code>: <code>GameHandle&#124;CcbDialogueParticipant</code> — Explicit live variable-owning creature, item, vehicle, or computer talker.<br><code>key</code>: <code>string</code> — Native actor/item/vehicle/computer storage key; callback-context key limits do not apply.<br><code>options</code>: <code>CcbVariableMutationOptions?</code> | <code>CcbResult</code> — result `value` contains removed; before is present by default and omitted when include_before=false. | none |
| <!-- ccb-lua-function:CcbVariablesApi.remove_global --><code>CcbVariablesApi.remove_global(key, options)</code> | <code>key</code>: <code>string</code> — Native global storage key; callback-context key limits do not apply.<br><code>options</code>: <code>CcbVariableMutationOptions?</code> | <code>CcbResult</code> — result `value` contains removed; before is present by default and omitted when include_before=false. | none |
| <!-- ccb-lua-function:CcbVariablesApi.resolve --><code>CcbVariablesApi.resolve(context, actor, scope, key, participants)</code> | <code>context</code>: <code>table&lt;string, any&gt;&#124;nil</code> — Callback data for context/var references.<br><code>actor</code>: <code>GameHandle&#124;CcbDialogueParticipant&#124;nil</code> — Explicit owner for actor references.<br><code>scope</code>: <code>&#x27;u&#x27;&#124;&#x27;npc&#x27;&#124;&#x27;global&#x27;&#124;&#x27;context&#x27;&#124;&#x27;var&#x27;</code><br><code>key</code>: <code>string</code> — Raw native storage key for the selected scope.<br><code>participants</code>: <code>{alpha: (GameHandle&#124;CcbDialogueParticipant)?, beta: (GameHandle&#124;CcbDialogueParticipant)?}?</code> | <code>CcbVariableReadResult</code> | For u/npc scope the supplied actor is the owner; scope does not select a dialogue participant. Optional participants select alpha for u and beta for npc, including indirect references. When supplied, an absent participant means missing; otherwise actor remains the explicit owner. All lookup keys, including callback context and var references, use raw native string semantics. Empty, long, ASCII-control and embedded-NUL keys are allowed, including indirect targets. |
| <!-- ccb-lua-function:CcbVariablesApi.set --><code>CcbVariablesApi.set(owner, key, value, options)</code> | <code>owner</code>: <code>GameHandle&#124;CcbDialogueParticipant</code> — Explicit live variable-owning creature, item, vehicle, or computer talker.<br><code>key</code>: <code>string</code> — Native actor/item/vehicle/computer storage key; callback-context key limits do not apply.<br><code>value</code>: <code>boolean&#124;number&#124;string&#124;TripointCoord&#124;NullValue&#124;any[]&#124;nil</code><br><code>options</code>: <code>CcbVariableMutationOptions?</code> | <code>CcbResult</code> — result `value` contains existed and after; before is present by default and omitted when include_before=false. | Write phases and an active callback are required for variable mutations. Actor/global nil writes store an empty native value with exists=true; remove deletes the key. Top-level native strings preserve all bytes; strings in arrays remain bounded. Top-level numbers preserve IEEE double values, including infinity and NaN. |
| <!-- ccb-lua-function:CcbVariablesApi.set_global --><code>CcbVariablesApi.set_global(key, value, options)</code> | <code>key</code>: <code>string</code> — Native global storage key; callback-context key limits do not apply.<br><code>value</code>: <code>boolean&#124;number&#124;string&#124;TripointCoord&#124;NullValue&#124;any[]&#124;nil</code><br><code>options</code>: <code>CcbVariableMutationOptions?</code> | <code>CcbResult</code> — result `value` contains existed and after; before is present by default and omitted when include_before=false. | Top-level native strings preserve all bytes; strings in arrays remain bounded. Top-level numbers preserve IEEE double values, including infinity and NaN. |
| <!-- ccb-lua-function:CcbVariablesApi.set_resolved --><code>CcbVariablesApi.set_resolved(context, actor, scope, key, value, participants, options)</code> | <code>context</code>: <code>table&lt;string, any&gt;&#124;nil</code><br><code>actor</code>: <code>GameHandle&#124;CcbDialogueParticipant&#124;nil</code> — Explicit owner, including indirect actor references.<br><code>scope</code>: <code>&#x27;u&#x27;&#124;&#x27;npc&#x27;&#124;&#x27;global&#x27;&#124;&#x27;context&#x27;&#124;&#x27;var&#x27;</code><br><code>key</code>: <code>string</code> — Raw native storage key for the selected scope.<br><code>value</code>: <code>boolean&#124;number&#124;string&#124;TripointCoord&#124;NullValue&#124;any[]&#124;nil</code><br><code>participants</code>: <code>{alpha: (GameHandle&#124;CcbDialogueParticipant)?, beta: (GameHandle&#124;CcbDialogueParticipant)?}?</code> — Same participant selection as resolve.<br><code>options</code>: <code>CcbVariableMutationOptions?</code> — Same snapshot behavior as set/remove. If passing options without participants, pass nil for participants. | <code>CcbResult</code> — result `value` contains existed and after; before is present by default and omitted when include_before=false. | For context scope, nil clears the entry; services.types.null retains an empty value. resolve returns exists=true,value=nil for that explicit empty value. Native u/npc/global targets, including var-indirection targets ending there, preserve top-level string bytes. Context writes and nested array strings retain the existing bounded diag-value conversion. All lookup keys, including callback context and var references, use raw native string semantics. Empty, long, ASCII-control and embedded-NUL keys are allowed, including indirect targets. When include_before is false, the prior snapshot is omitted for every scope, including context. |
| <!-- ccb-lua-function:CcbVariablesApi.set_string_notifying --><code>CcbVariablesApi.set_string_notifying(character, key, value)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character.<br><code>key</code>: <code>string</code> — Raw native storage key.<br><code>value</code>: <code>string</code> | <code>nil</code> | Store a native Character string and emit its variable-changed event during a writable callback. |

### CcbVehicleDefinitionPage

<!-- ccb-lua-class:CcbVehicleDefinitionPage -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:16620</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L16620)

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>items</code> | <code>CcbVehicleDefinitionSnapshot[]</code> | none |
| <code>offset</code> | <code>integer</code> | none |
| <code>limit</code> | <code>integer</code> | none |
| <code>total</code> | <code>integer</code> | none |
| <code>returned</code> | <code>integer</code> | none |
| <code>has_more</code> | <code>boolean</code> | none |

### CcbVehicleDefinitionQueryOptions

<!-- ccb-lua-class:CcbVehicleDefinitionQueryOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:436</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L436)

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | none |
| <code>limit?</code> | <code>integer</code> | none |
| <code>query?</code> | <code>string</code> | none |

### CcbVehicleDefinitionSnapshot

<!-- ccb-lua-class:CcbVehicleDefinitionSnapshot -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:16615</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L16615)

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>GameId</code> | GameId&lt;vehicle_prototype&gt; |
| <code>name</code> | <code>string</code> | none |
| <code>parts</code> | <code>integer</code> | none |

### CcbVehiclePartMutationResult

<!-- ccb-lua-class:CcbVehiclePartMutationResult -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:16639</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L16639)

**Fields (7):**

| Field | Type | Description |
| --- | --- | --- |
| <code>changed</code> | <code>boolean</code> | none |
| <code>before?</code> | <code>CcbVehiclePartSnapshot</code> | none |
| <code>after?</code> | <code>CcbVehiclePartSnapshot</code> | none |
| <code>vehicle</code> | <code>GameHandle</code> | Exact owning Vehicle handle. |
| <code>part?</code> | <code>GameHandle</code> | New/current exact VehiclePart handle when still live. |
| <code>part_stale</code> | <code>boolean</code> | True when the operation removed/replaced the part. |
| <code>part_error?</code> | <code>string</code> | Stable stale diagnostic when no part handle remains. |

### CcbVehiclePartPageOptions

<!-- ccb-lua-class:CcbVehiclePartPageOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:441</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L441)

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | none |
| <code>limit?</code> | <code>integer</code> | none |

### CcbVehiclePartServiceResult

<!-- ccb-lua-class:CcbVehiclePartServiceResult -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:16648</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L16648)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>status</code> | <code>&quot;cancelled&quot;&#124;&quot;no_vehicle&quot;&#124;&quot;no_value&quot;&#124;&quot;no_output&quot;&#124;&quot;payment_cancelled&quot;&#124;&quot;invalidated&quot;&#124;&quot;repairing&quot;&#124;&quot;removing&quot;&#124;&quot;installing&quot;</code> | Immediate outcome of the service UI; a started activity has not yet completed. |

### CcbVehiclePartSnapshot

<!-- ccb-lua-class:CcbVehiclePartSnapshot -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:16562</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L16562)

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
| <code>variant</code> | <code>string</code> | none |
| <code>direction_degrees</code> | <code>number</code> | Part-relative orientation, in degrees. |
| <code>hp</code> | <code>integer</code> | none |
| <code>durability</code> | <code>integer</code> | none |
| <code>damage_percent</code> | <code>number</code> | none |
| <code>broken</code> | <code>boolean</code> | none |
| <code>available</code> | <code>boolean</code> | none |
| <code>enabled</code> | <code>boolean</code> | none |
| <code>removed</code> | <code>boolean</code> | none |
| <code>fake</code> | <code>boolean</code> | none |
| <code>engine?</code> | <code>table&lt;string, any&gt;</code> | Detached engine metadata including rated_shaft_power_watts, current rpm and optional typical_acceleration benchmark. |
| <code>transmission?</code> | <code>VehiclePartTransmissionOptions</code> | Detached gearbox ratios and type. |
| <code>tire?</code> | <code>VehiclePartTireOptions</code> | Detached tire data, plus overall_diameter_m. |
| <code>features</code> | <code>table&lt;string, boolean&gt;</code> | none |
| <code>ammo?</code> | <code>table&lt;string, any&gt;</code> | none |

### CcbVehiclePartsPage

<!-- ccb-lua-class:CcbVehiclePartsPage -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:16588</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L16588)

**Fields (8):**

| Field | Type | Description |
| --- | --- | --- |
| <code>items</code> | <code>CcbVehiclePartSnapshot[]</code> | Dense bounded native-order snapshots. |
| <code>offset</code> | <code>integer</code> | Requested diagnostic offset, not an identity cursor. |
| <code>limit</code> | <code>integer</code> | Bounded page limit. |
| <code>total</code> | <code>integer</code> | Current count of matching parts at query time. |
| <code>returned</code> | <code>integer</code> | Number of returned parts. |
| <code>has_more</code> | <code>boolean</code> | Whether another bounded page existed at query time. |
| <code>include_fake</code> | <code>boolean</code> | none |
| <code>include_removed</code> | <code>boolean</code> | none |

### CcbVehicleSnapshot

<!-- ccb-lua-class:CcbVehicleSnapshot -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:16598</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L16598)

**Fields (15):**

| Field | Type | Description |
| --- | --- | --- |
| <code>name</code> | <code>string</code> | none |
| <code>display_name</code> | <code>string</code> | none |
| <code>prototype</code> | <code>GameId</code> | GameId&lt;vehicle_prototype&gt; |
| <code>position</code> | <code>TripointCoord</code> | none |
| <code>parts</code> | <code>integer</code> | Current part count; part identity is exposed only by `vehicles.parts`. |
| <code>real_parts</code> | <code>integer</code> | none |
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
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:16628</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L16628)

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>rotation_degrees?</code> | <code>integer</code> | none |
| <code>fuel_percent?</code> | <code>integer</code> | none |
| <code>status?</code> | <code>integer</code> | none |
| <code>merge_wrecks?</code> | <code>boolean</code> | none |
| <code>owner?</code> | <code>GameId</code> | GameId&lt;faction&gt; |

### CcbVehicleSpawnResult

<!-- ccb-lua-class:CcbVehicleSpawnResult -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:16635</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L16635)

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>handle</code> | <code>GameHandle</code> | New exact Vehicle handle. |
| <code>vehicle</code> | <code>CcbVehicleSnapshot</code> | Detached vehicle snapshot. |

### CcbVehicleStopOptions

<!-- ccb-lua-class:CcbVehicleStopOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:445</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L445)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>disable_cruise?</code> | <code>boolean</code> | none |

### CcbVehicleTeleportOptions

<!-- ccb-lua-class:CcbVehicleTeleportOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:16754</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L16754)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>force?</code> | <code>boolean</code> | Skip collision checks when teleporting. |

### CcbVehicleValueOptions

<!-- ccb-lua-class:CcbVehicleValueOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:448</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L448)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>post_cataclysm?</code> | <code>boolean</code> | none |

### CcbVehiclesApi

<!-- ccb-lua-class:CcbVehiclesApi -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:16652</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L16652)

**Methods and Functions (22):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:CcbVehiclesApi.definition --><code>CcbVehiclesApi.definition(id)</code> | <code>id</code>: <code>GameId</code> — GameId&lt;vehicle_prototype&gt; | <code>CcbVehicleDefinitionSnapshot</code> — snapshot Bare detached prototype snapshot. | none |
| <!-- ccb-lua-function:CcbVehiclesApi.definitions --><code>CcbVehiclesApi.definitions(options)</code> | <code>options?</code>: <code>CcbVehicleDefinitionQueryOptions</code> | <code>CcbVehicleDefinitionPage</code> — page Bare bounded page of detached prototype snapshots. | none |
| <!-- ccb-lua-function:CcbVehiclesApi.destroy --><code>CcbVehiclesApi.destroy(vehicle)</code> | <code>vehicle</code>: <code>GameHandle</code> — Exact live Vehicle handle. | <code>CcbResult</code> — result `value.handle_stale` is always true after destruction. | none |
| <!-- ccb-lua-function:CcbVehiclesApi.fuels --><code>CcbVehiclesApi.fuels(vehicle)</code> | <code>vehicle</code>: <code>GameHandle</code> — Exact live Vehicle handle. | <code>CcbResult</code> — result `value` is a bounded detached fuel page. | none |
| <!-- ccb-lua-function:CcbVehiclesApi.get --><code>CcbVehiclesApi.get(vehicle)</code> | <code>vehicle</code>: <code>GameHandle</code> — Exact live Vehicle handle. | <code>CcbResult</code> — result `value` is a detached CcbVehicleSnapshot. | none |
| <!-- ccb-lua-function:CcbVehiclesApi.has_part_flag --><code>CcbVehiclesApi.has_part_flag(vehicle, flag, enabled)</code> | <code>vehicle</code>: <code>GameHandle</code> — Exact live Vehicle handle.<br><code>flag</code>: <code>string</code><br><code>enabled?</code>: <code>boolean</code> | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbVehiclesApi.is_player_controlling --><code>CcbVehiclesApi.is_player_controlling(vehicle)</code> | <code>vehicle</code>: <code>GameHandle</code> — Exact live Vehicle handle. | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbVehiclesApi.loaded --><code>CcbVehiclesApi.loaded(options)</code> | <code>options?</code>: <code>CcbVehiclesLoadedOptions</code> | <code>CcbResult</code> | List loaded vehicles matching optional spatial filters. |
| <!-- ccb-lua-function:CcbVehiclesApi.open_part_service --><code>CcbVehiclesApi.open_part_service(vehicle, mechanic, repair_multiplier, install_multiplier)</code> | <code>vehicle</code>: <code>GameHandle</code> — Exact live Vehicle handle.<br><code>mechanic</code>: <code>GameHandle</code> — Exact live NPC/Character mechanic handle resolving to an NPC.<br><code>repair_multiplier?</code>: <code>number</code> — Finite value in (0, 1000]; defaults to 1.<br><code>install_multiplier?</code>: <code>number</code> — Finite value in (0, 1000]; defaults to 1. | <code>CcbResult</code> — result `value` is a CcbVehiclePartServiceResult. | Open the native vehicle-service UI for any Mod's chosen vehicle and mechanic; requires a writable runtime phase. The vehicle must belong to the current player and must not be under the player's control. Offers single-part repair, removal, installation, and rectangular batch installation of one part type. The BATCH_INSTALL action selects an inclusive rectangle of at most 4096 mount positions. When some positions and parts remain available, incompatible positions and shortages each require a choice to cancel or install partially. Joint installation constraints can still reject the resulting order. Accepted partial orders charge and reserve parts only for actual installations, with time based on that count. Returns after cancellation or activity assignment. UI cancellation returns ok=true with status="cancelled"; payment cancellation uses "payment_cancelled". Handle failures return ok=false; invalid multipliers raise an error. Uses the supplied mechanic's stock, trading prices, and credit ledger. Removal requires a loaded f_counter near the mechanic in their faction's VEHICLE_SERVICE_OUTPUT zone. No Mod identity or NPC template is required. |
| <!-- ccb-lua-function:CcbVehiclesApi.parts --><code>CcbVehiclesApi.parts(vehicle, options)</code> | <code>vehicle</code>: <code>GameHandle</code> — Exact live Vehicle handle.<br><code>options?</code>: <code>CcbVehiclePartPageOptions</code> — `offset`/`limit` page diagnostics; returned part handles are stable and exact. | <code>CcbResult</code> — result `value` is a CcbVehiclePartsPage. | none |
| <!-- ccb-lua-function:CcbVehiclesApi.prototype_value --><code>CcbVehiclesApi.prototype_value(id, post_cataclysm)</code> | <code>id</code>: <code>GameId</code> — GameId&lt;vehicle_prototype&gt;<br><code>post_cataclysm?</code>: <code>boolean</code> | <code>integer</code> | none |
| <!-- ccb-lua-function:CcbVehiclesApi.quote_full_repair --><code>CcbVehiclesApi.quote_full_repair(vehicle, mechanic, repair_multiplier)</code> | <code>vehicle</code>: <code>GameHandle</code> — Exact live Vehicle handle.<br><code>mechanic</code>: <code>GameHandle</code> — Exact live NPC/Character mechanic handle.<br><code>repair_multiplier?</code>: <code>number</code> | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbVehiclesApi.rename --><code>CcbVehiclesApi.rename(vehicle, name)</code> | <code>vehicle</code>: <code>GameHandle</code> — Exact live Vehicle handle.<br><code>name</code>: <code>string</code> — Bounded vehicle name. | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbVehiclesApi.set_cruise_velocity --><code>CcbVehiclesApi.set_cruise_velocity(vehicle, velocity)</code> | <code>vehicle</code>: <code>GameHandle</code> — Exact live Vehicle handle.<br><code>velocity</code>: <code>integer</code> | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbVehiclesApi.set_owner --><code>CcbVehiclesApi.set_owner(vehicle, owner)</code> | <code>vehicle</code>: <code>GameHandle</code> — Exact live Vehicle handle.<br><code>owner</code>: <code>GameId</code> — GameId&lt;faction&gt; | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbVehiclesApi.set_part_enabled --><code>CcbVehiclesApi.set_part_enabled(vehicle, part, enabled)</code> | <code>vehicle</code>: <code>GameHandle</code> — Exact live Vehicle handle.<br><code>part</code>: <code>GameHandle</code> — Exact stable VehiclePart handle returned by `vehicles.parts` and owned by `vehicle`.<br><code>enabled</code>: <code>boolean</code> | <code>CcbResult</code> — result `value` is a CcbVehiclePartMutationResult; stale/replaced parts return no writable handle. | none |
| <!-- ccb-lua-function:CcbVehiclesApi.set_tracking --><code>CcbVehiclesApi.set_tracking(vehicle, enabled)</code> | <code>vehicle</code>: <code>GameHandle</code> — Exact live Vehicle handle.<br><code>enabled</code>: <code>boolean</code> | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbVehiclesApi.spawn --><code>CcbVehiclesApi.spawn(prototype, position, options)</code> | <code>prototype</code>: <code>GameId</code> — GameId&lt;vehicle_prototype&gt;<br><code>position</code>: <code>TripointCoord</code> — Explicit absolute map-square spawn position.<br><code>options?</code>: <code>CcbVehicleSpawnOptions</code> | <code>CcbResult</code> — result `value` is a CcbVehicleSpawnResult. | none |
| <!-- ccb-lua-function:CcbVehiclesApi.start_full_repair --><code>CcbVehiclesApi.start_full_repair(vehicle, mechanic, repair_multiplier)</code> | <code>vehicle</code>: <code>GameHandle</code> — Exact live Vehicle handle.<br><code>mechanic</code>: <code>GameHandle</code> — Exact live NPC/Character mechanic handle.<br><code>repair_multiplier?</code>: <code>number</code> | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbVehiclesApi.stop --><code>CcbVehiclesApi.stop(vehicle, options)</code> | <code>vehicle</code>: <code>GameHandle</code> — Exact live Vehicle handle.<br><code>options?</code>: <code>CcbVehicleStopOptions</code> | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbVehiclesApi.teleport --><code>CcbVehiclesApi.teleport(vehicle, destination, options)</code> | <code>vehicle</code>: <code>GameHandle</code> — Exact live Vehicle handle.<br><code>destination</code>: <code>TripointCoord</code> — Absolute map-square destination.<br><code>options?</code>: <code>CcbVehicleTeleportOptions</code> | <code>CcbResult</code> | Teleport a loaded live vehicle to an absolute map-square destination. |
| <!-- ccb-lua-function:CcbVehiclesApi.value --><code>CcbVehiclesApi.value(vehicle, options)</code> | <code>vehicle</code>: <code>GameHandle</code> — Exact live Vehicle handle.<br><code>options?</code>: <code>CcbVehicleValueOptions</code> | <code>CcbResult</code> | none |

### CcbVehiclesLoadedOptions

<!-- ccb-lua-class:CcbVehiclesLoadedOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:16748</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L16748)

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>center?</code> | <code>TripointCoord</code> | Absolute map-square center; defaults to the avatar position. |
| <code>radius?</code> | <code>integer</code> | Non-negative Chebyshev distance radius around center. |
| <code>z_min?</code> | <code>integer</code> | Inclusive minimum z-level. |
| <code>z_max?</code> | <code>integer</code> | Inclusive maximum z-level. |

### CcbVisibleMonsterSummary

<!-- ccb-lua-class:CcbVisibleMonsterSummary -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:20555</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L20555)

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
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:20710</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L20710)

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | none |
| <code>limit?</code> | <code>integer</code> | none |
| <code>query?</code> | <code>string</code> | Filter identifier or translated name. |
| <code>order?</code> | <code>&quot;id&quot;&#124;&quot;native&quot;</code> | Default id; native preserves loaded registry order after filtering. |

### CcbVitaminStateQueryOptions

<!-- ccb-lua-class:CcbVitaminStateQueryOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:20716</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L20716)

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | Non-negative page offset. |
| <code>limit?</code> | <code>integer</code> | Bounded page limit. |
| <code>query?</code> | <code>string</code> | Optional substring filter. |

### CcbVitaminsApi

<!-- ccb-lua-class:CcbVitaminsApi -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:20721</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L20721)

**Methods and Functions (7):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:CcbVitaminsApi.definition --><code>CcbVitaminsApi.definition(id)</code> | <code>id</code>: <code>GameId</code> — GameId&lt;vitamin&gt;. | <code>table</code> — Detached vitamin definition snapshot. | none |
| <!-- ccb-lua-function:CcbVitaminsApi.definitions --><code>CcbVitaminsApi.definitions(options)</code> | <code>options?</code>: <code>CcbVitaminDefinitionQuery</code> | <code>table</code> — page Contains items, total, offset, limit, returned and has_more; items contain vitamin GameIds in id. | Read detached vitamin definitions with bounded pagination. |
| <!-- ccb-lua-function:CcbVitaminsApi.get --><code>CcbVitaminsApi.get(character, id)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character.<br><code>id</code>: <code>GameId</code> — GameId&lt;vitamin&gt;. | <code>CcbResult</code> — result `value` is a detached vitamin state snapshot. | none |
| <!-- ccb-lua-function:CcbVitaminsApi.list --><code>CcbVitaminsApi.list(character, options)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character.<br><code>options?</code>: <code>CcbVitaminStateQueryOptions</code> | <code>CcbResult</code> — result `value` is a bounded page of vitamin state snapshots. | none |
| <!-- ccb-lua-function:CcbVitaminsApi.modify --><code>CcbVitaminsApi.modify(character, id, delta)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character.<br><code>id</code>: <code>GameId</code> — GameId&lt;vitamin&gt;.<br><code>delta</code>: <code>integer</code> — Signed vitamin delta. | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbVitaminsApi.reset_daily --><code>CcbVitaminsApi.reset_daily(character, id)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character.<br><code>id</code>: <code>GameId</code> — GameId&lt;vitamin&gt;. | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbVitaminsApi.set --><code>CcbVitaminsApi.set(character, id, amount)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character.<br><code>id</code>: <code>GameId</code> — GameId&lt;vitamin&gt;.<br><code>amount</code>: <code>integer</code> — Target vitamin amount. | <code>CcbResult</code> | none |

### CcbWeatherApi

<!-- ccb-lua-class:CcbWeatherApi -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:15574</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L15574)

**Methods and Functions (21):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:CcbWeatherApi.activate_lightning --><code>CcbWeatherApi.activate_lightning()</code> | none | <code>CcbResult</code> — result `value` is a CcbWeatherCurrentSnapshot. | none |
| <!-- ccb-lua-function:CcbWeatherApi.append_light_event --><code>CcbWeatherApi.append_light_event(level, duration, key)</code> | <code>level</code>: <code>integer</code> — Native signed timed-event strength.<br><code>duration</code>: <code>TimeDuration</code> — Signed duration before the native one-second expiry offset.<br><code>key?</code>: <code>string</code> — Native timed-event key; every call appends, including duplicate keys. | <code>CcbResult</code> — result `value` is a CcbWeatherLightOverrideResult with `replaced` always false. | none |
| <!-- ccb-lua-function:CcbWeatherApi.clear_override --><code>CcbWeatherApi.clear_override()</code> | none | <code>CcbResult</code> — result `value` is a CcbWeatherCurrentSnapshot. | none |
| <!-- ccb-lua-function:CcbWeatherApi.clear_overrides --><code>CcbWeatherApi.clear_overrides()</code> | none | <code>CcbResult</code> — result `value` is a CcbWeatherCurrentSnapshot. | none |
| <!-- ccb-lua-function:CcbWeatherApi.clear_temperature_override --><code>CcbWeatherApi.clear_temperature_override()</code> | none | <code>CcbResult</code> — result `value` is a CcbWeatherCurrentSnapshot. | none |
| <!-- ccb-lua-function:CcbWeatherApi.current --><code>CcbWeatherApi.current()</code> | none | <code>CcbWeatherCurrentSnapshot</code> — result Detached current-weather snapshot. | none |
| <!-- ccb-lua-function:CcbWeatherApi.forecast --><code>CcbWeatherApi.forecast(options)</code> | <code>options?</code>: <code>CcbWeatherForecastOptions</code> | <code>CcbWeatherForecastPage</code> — result Detached bounded forecast page. | none |
| <!-- ccb-lua-function:CcbWeatherApi.generator --><code>CcbWeatherApi.generator()</code> | none | <code>CcbWeatherGeneratorSnapshot</code> — result Detached weather-generator snapshot. | none |
| <!-- ccb-lua-function:CcbWeatherApi.limits --><code>CcbWeatherApi.limits()</code> | none | <code>CcbWeatherLimits</code> — result Detached weather API limits. | none |
| <!-- ccb-lua-function:CcbWeatherApi.override_light --><code>CcbWeatherApi.override_light(level, duration, key)</code> | <code>level</code>: <code>integer</code><br><code>duration</code>: <code>TimeDuration</code><br><code>key?</code>: <code>string</code> | <code>CcbResult</code> — result `value` is a CcbWeatherLightOverrideResult. | none |
| <!-- ccb-lua-function:CcbWeatherApi.refresh --><code>CcbWeatherApi.refresh()</code> | none | <code>CcbResult</code> — result `value` is a CcbWeatherCurrentSnapshot. | none |
| <!-- ccb-lua-function:CcbWeatherApi.request_update --><code>CcbWeatherApi.request_update()</code> | none | <code>nil</code> | Make the normal weather update due this turn without immediately recomputing weather. |
| <!-- ccb-lua-function:CcbWeatherApi.set_current_temperature --><code>CcbWeatherApi.set_current_temperature(temperature)</code> | <code>temperature</code>: <code>UnitValue</code> — UnitValue&lt;temperature&gt;, within 0..1000 kelvin. | <code>CcbResult</code> — result `value` is true after changing the sample. | Change the current weather sample and clear temperature caches. Normal weather refresh can replace the sample. |
| <!-- ccb-lua-function:CcbWeatherApi.set_humidity --><code>CcbWeatherApi.set_humidity(humidity)</code> | <code>humidity</code>: <code>number</code> — Finite humidity value within -1000..1000. | <code>CcbResult</code> — result `value` is true after changing the sample. | Change the current weather humidity sample and clear temperature caches. |
| <!-- ccb-lua-function:CcbWeatherApi.set_override --><code>CcbWeatherApi.set_override(id)</code> | <code>id</code>: <code>GameId</code> — GameId&lt;weather_type&gt; | <code>CcbResult</code> — result `value` is a CcbWeatherCurrentSnapshot. | none |
| <!-- ccb-lua-function:CcbWeatherApi.set_pressure --><code>CcbWeatherApi.set_pressure(pressure)</code> | <code>pressure</code>: <code>number</code> — Finite pressure value within -10000..100000. | <code>CcbResult</code> — result `value` is true after changing the sample. | Change the current weather pressure sample and clear temperature caches. |
| <!-- ccb-lua-function:CcbWeatherApi.set_temperature_override --><code>CcbWeatherApi.set_temperature_override(temperature)</code> | <code>temperature</code>: <code>UnitValue</code> — UnitValue&lt;temperature&gt; | <code>CcbResult</code> — result `value` is a CcbWeatherCurrentSnapshot. | none |
| <!-- ccb-lua-function:CcbWeatherApi.set_wind --><code>CcbWeatherApi.set_wind(options)</code> | <code>options</code>: <code>CcbWeatherWindOptions</code> | <code>CcbResult</code> — result `value` is a CcbWeatherCurrentSnapshot. | none |
| <!-- ccb-lua-function:CcbWeatherApi.set_windpower --><code>CcbWeatherApi.set_windpower(windpower)</code> | <code>windpower</code>: <code>number</code> — Finite windpower value within -1000..1000. | <code>CcbResult</code> — result `value` is true after changing the sample. | Change the current weather sample windpower and clear temperature caches. |
| <!-- ccb-lua-function:CcbWeatherApi.type --><code>CcbWeatherApi.type(id)</code> | <code>id</code>: <code>GameId</code> — GameId&lt;weather_type&gt; | <code>CcbWeatherTypeSnapshot</code> — result Detached weather-type snapshot. | none |
| <!-- ccb-lua-function:CcbWeatherApi.types --><code>CcbWeatherApi.types(options)</code> | <code>options?</code>: <code>CcbWeatherListOptions</code> | <code>CcbWeatherListPage</code> — result Detached bounded weather-type page. | none |

### CcbWeatherCurrentSnapshot

<!-- ccb-lua-class:CcbWeatherCurrentSnapshot -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:15495</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L15495)

**Fields (14):**

| Field | Type | Description |
| --- | --- | --- |
| <code>weather</code> | <code>GameId</code> | GameId&lt;weather_type&gt; Current weather id. |
| <code>type?</code> | <code>CcbWeatherTypeSnapshot</code> | Current weather definition, when valid. |
| <code>temperature</code> | <code>UnitValue</code> | Current temperature UnitValue&lt;temperature&gt; in kelvins. |
| <code>temperature_c</code> | <code>number</code> | Current temperature in Celsius. |
| <code>wind_speed_mph</code> | <code>integer</code> | none |
| <code>wind_direction_degrees</code> | <code>integer</code> | none |
| <code>next_update</code> | <code>TimePoint</code> | none |
| <code>changed</code> | <code>boolean</code> | none |
| <code>lightning_active</code> | <code>boolean</code> | none |
| <code>weather_override?</code> | <code>GameId</code> | GameId&lt;weather_type&gt; Active weather override, when present. |
| <code>temperature_override?</code> | <code>UnitValue</code> | Temperature override UnitValue&lt;temperature&gt;, when present. |
| <code>wind_speed_override_mph?</code> | <code>integer</code> | Wind-speed override, when present. |
| <code>wind_direction_override_degrees?</code> | <code>integer</code> | Wind-direction override, when present. |
| <code>precise</code> | <code>CcbWeatherPointSnapshot</code> | Precise current weather sample. |

### CcbWeatherForecastOptions

<!-- ccb-lua-class:CcbWeatherForecastOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:15542</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L15542)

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
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:15549</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L15549)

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
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:15527</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L15527)

**Fields (13):**

| Field | Type | Description |
| --- | --- | --- |
| <code>climate_station</code> | <code>string</code> | Station id, or an empty string when station-based climate is disabled. |
| <code>id</code> | <code>GameId</code> | GameId&lt;weather_generator&gt; |
| <code>loaded</code> | <code>boolean</code> | Whether the native generator was loaded. |
| <code>base_temperature_c</code> | <code>number</code> | none |
| <code>base_humidity</code> | <code>number</code> | none |
| <code>base_pressure</code> | <code>number</code> | none |
| <code>base_wind_mph</code> | <code>number</code> | none |
| <code>wind_distribution_peaks</code> | <code>integer</code> | none |
| <code>wind_season_variation</code> | <code>integer</code> | none |
| <code>seasonal</code> | <code>CcbWeatherSeasonalSnapshot</code> | none |
| <code>blacklist</code> | <code>CcbWeatherStringPage</code> | none |
| <code>whitelist</code> | <code>CcbWeatherStringPage</code> | none |
| <code>sorted_weather</code> | <code>CcbWeatherTypeIdPage</code> | none |

### CcbWeatherLightOverrideResult

<!-- ccb-lua-class:CcbWeatherLightOverrideResult -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:15604</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L15604)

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
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:15558</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L15558)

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
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:15462</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L15462)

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
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:15469</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L15469)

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
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:15477</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L15477)

**Fields (16):**

| Field | Type | Description |
| --- | --- | --- |
| <code>at</code> | <code>TimePoint</code> | Sample time. |
| <code>weather</code> | <code>GameId</code> | GameId&lt;weather_type&gt; Weather condition at the sample. |
| <code>temperature</code> | <code>UnitValue</code> | Temperature UnitValue&lt;temperature&gt; in kelvins. |
| <code>temperature_c</code> | <code>number</code> | Temperature in Celsius. |
| <code>humidity</code> | <code>number</code> | none |
| <code>pressure</code> | <code>number</code> | none |
| <code>wind_speed_mph</code> | <code>number</code> | none |
| <code>wind_direction_degrees</code> | <code>integer</code> | none |
| <code>wind_description</code> | <code>string</code> | none |
| <code>position</code> | <code>TripointCoord</code> | Absolute map-square sample position. |
| <code>precipitation_mm_per_hour</code> | <code>number</code> | none |
| <code>sunlight</code> | <code>number</code> | none |
| <code>sun_irradiance</code> | <code>number</code> | none |
| <code>moonlight</code> | <code>number</code> | none |
| <code>is_day</code> | <code>boolean</code> | none |
| <code>is_night</code> | <code>boolean</code> | none |

### CcbWeatherSeasonModifiers

<!-- ccb-lua-class:CcbWeatherSeasonModifiers -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:15517</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L15517)

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>temperature_modifier</code> | <code>integer</code> | none |
| <code>humidity_modifier</code> | <code>integer</code> | none |

### CcbWeatherSeasonalSnapshot

<!-- ccb-lua-class:CcbWeatherSeasonalSnapshot -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:15521</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L15521)

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>spring</code> | <code>CcbWeatherSeasonModifiers</code> | none |
| <code>summer</code> | <code>CcbWeatherSeasonModifiers</code> | none |
| <code>autumn</code> | <code>CcbWeatherSeasonModifiers</code> | none |
| <code>winter</code> | <code>CcbWeatherSeasonModifiers</code> | none |

### CcbWeatherSnapshot

<!-- ccb-lua-class:CcbWeatherSnapshot -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:20587</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L20587)

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |
| <code>temperature_c</code> | <code>number</code> | none |
| <code>wind_speed</code> | <code>number</code> | none |
| <code>wind_direction</code> | <code>number</code> | none |

### CcbWeatherSourcePage

<!-- ccb-lua-class:CcbWeatherSourcePage -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:15431</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L15431)

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>items</code> | <code>CcbWeatherSourceSnapshot[]</code> | Bounded weather-type sources. |
| <code>total</code> | <code>integer</code> | Total sources. |
| <code>returned</code> | <code>integer</code> | Number of sources returned in the bounded page. |
| <code>truncated</code> | <code>boolean</code> | True when the native source list exceeded the nested bound. |

### CcbWeatherSourceSnapshot

<!-- ccb-lua-class:CcbWeatherSourceSnapshot -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:15427</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L15427)

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>weather</code> | <code>GameId</code> | GameId&lt;weather_type&gt; Source weather type. |
| <code>mod</code> | <code>string</code> | Mod id that supplied the source. |

### CcbWeatherStringPage

<!-- ccb-lua-class:CcbWeatherStringPage -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:15511</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L15511)

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>items</code> | <code>string[]</code> | Bounded native strings. |
| <code>total</code> | <code>integer</code> | Total native strings. |
| <code>returned</code> | <code>integer</code> | Number of strings returned. |
| <code>truncated</code> | <code>boolean</code> | True when the native list exceeded the nested bound. |

### CcbWeatherTypeIdPage

<!-- ccb-lua-class:CcbWeatherTypeIdPage -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:15421</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L15421)

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>items</code> | <code>GameId[]</code> | Bounded weather-type ids. |
| <code>total</code> | <code>integer</code> | Total nested weather-type ids. |
| <code>returned</code> | <code>integer</code> | Number of ids returned in the bounded page. |
| <code>truncated</code> | <code>boolean</code> | True when the native list exceeded the nested bound. |

### CcbWeatherTypeSnapshot

<!-- ccb-lua-class:CcbWeatherTypeSnapshot -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:15437</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L15437)

**Fields (23):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>GameId</code> | GameId&lt;weather_type&gt; |
| <code>name</code> | <code>string</code> | Detached translated weather name. |
| <code>loaded</code> | <code>boolean</code> | Whether the native definition was loaded. |
| <code>symbol</code> | <code>string</code> | Weather display symbol. |
| <code>sun_symbol</code> | <code>string</code> | Sun display symbol. |
| <code>ranged_penalty</code> | <code>integer</code> | none |
| <code>sight_penalty</code> | <code>number</code> | none |
| <code>light_modifier</code> | <code>integer</code> | none |
| <code>light_multiplier</code> | <code>number</code> | none |
| <code>sun_multiplier</code> | <code>number</code> | none |
| <code>sound_attenuation</code> | <code>integer</code> | none |
| <code>dangerous</code> | <code>boolean</code> | none |
| <code>precipitation</code> | <code>&#x27;none&#x27;&#124;&#x27;very_light&#x27;&#124;&#x27;light&#x27;&#124;&#x27;heavy&#x27;</code> | none |
| <code>precipitation_mm_per_hour</code> | <code>number</code> | none |
| <code>rains</code> | <code>boolean</code> | none |
| <code>temperature_modifier_c</code> | <code>number</code> | none |
| <code>priority</code> | <code>integer</code> | none |
| <code>tiles_animation</code> | <code>string</code> | none |
| <code>sound_category</code> | <code>&#x27;silent&#x27;&#124;&#x27;drizzle&#x27;&#124;&#x27;rainy&#x27;&#124;&#x27;rainstorm&#x27;&#124;&#x27;thunder&#x27;&#124;&#x27;flurries&#x27;&#124;&#x27;snowstorm&#x27;&#124;&#x27;snow&#x27;&#124;&#x27;portal_storm&#x27;&#124;&#x27;clear&#x27;&#124;&#x27;sunny&#x27;&#124;&#x27;cloudy&#x27;</code> | none |
| <code>duration_min</code> | <code>TimeDuration</code> | none |
| <code>duration_max</code> | <code>TimeDuration</code> | none |
| <code>required_weathers</code> | <code>CcbWeatherTypeIdPage</code> | none |
| <code>sources</code> | <code>CcbWeatherSourcePage</code> | none |

### CcbWeatherWindOptions

<!-- ccb-lua-class:CcbWeatherWindOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:15598</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L15598)

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>speed_mph?</code> | <code>integer</code> | Wind-speed override in mph. |
| <code>direction_degrees?</code> | <code>integer</code> | Wind-direction override in degrees. |
| <code>clear_speed?</code> | <code>boolean</code> | Clear the wind-speed override. |
| <code>clear_direction?</code> | <code>boolean</code> | Clear the wind-direction override. |

### CcbWorldApi

<!-- ccb-lua-class:CcbWorldApi -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:644</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L644)

**Methods and Functions (25):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:CcbWorldApi.bounds --><code>CcbWorldApi.bounds()</code> | none | <code>table</code> — Loaded reality-bubble map coordinate bounds snapshot. | none |
| <!-- ccb-lua-function:CcbWorldApi.dimension --><code>CcbWorldApi.dimension()</code> | none | <code>string</code> — Current dimension prefix string (empty for the primary overworld dimension). | none |
| <!-- ccb-lua-function:CcbWorldApi.emit --><code>CcbWorldApi.emit(position, emission, chance)</code> | <code>position</code>: <code>TripointCoord</code> — Absolute map-square position.<br><code>emission</code>: <code>string</code> — Registered native emit id.<br><code>chance?</code>: <code>number</code> — Optional chance multiplier. | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbWorldApi.field_strength --><code>CcbWorldApi.field_strength(position, field)</code> | <code>position</code>: <code>TripointCoord</code> — Absolute map-square position.<br><code>field</code>: <code>GameId</code> — GameId&lt;field_type&gt;. | <code>integer</code> — Current field intensity at the position (0 when absent). | none |
| <!-- ccb-lua-function:CcbWorldApi.find_location --><code>CcbWorldApi.find_location(origin, selector, options)</code> | <code>origin</code>: <code>TripointCoord</code> — Explicit absolute map-square origin.<br><code>selector?</code>: <code>CcbWorldLocationSelector</code> — Typed selector and optional matching GameId. Nil skips selector lookup while preserving native detached map loading.<br><code>options?</code>: <code>CcbWorldFindLocationOptions</code> — Bounded search and random-placement options. | <code>CcbWorldFindLocationResult</code> | none |
| <!-- ccb-lua-function:CcbWorldApi.has_line_of_sight --><code>CcbWorldApi.has_line_of_sight(first, second, range, with_fields)</code> | <code>first</code>: <code>TripointCoord</code> — First absolute map-square position.<br><code>second</code>: <code>TripointCoord</code> — Second absolute map-square position.<br><code>range?</code>: <code>integer</code> — Optional explicit sight range.<br><code>with_fields?</code>: <code>boolean</code> — Whether to consider fields blocking sight. | <code>boolean</code> | none |
| <!-- ccb-lua-function:CcbWorldApi.items_nearby --><code>CcbWorldApi.items_nearby(origin, options)</code> | <code>origin</code>: <code>TripointCoord</code> — Absolute map-square search origin.<br><code>options?</code>: <code>CcbWorldNearbyOptions</code> | <code>table</code> — Detached bounded page of nearby ground item handles and snapshots. | none |
| <!-- ccb-lua-function:CcbWorldApi.light_level --><code>CcbWorldApi.light_level(position)</code> | <code>position</code>: <code>TripointCoord</code> — Absolute map-square position. | <code>integer</code> — Native light level at the position. | none |
| <!-- ccb-lua-function:CcbWorldApi.override_place_name --><code>CcbWorldApi.override_place_name(name, duration, key)</code> | <code>name</code>: <code>string</code> — Display text; empty, NUL and arbitrary-length strings are valid.<br><code>duration</code>: <code>TimeDuration</code> — Any native signed-int duration, including zero and negative values.<br><code>key?</code>: <code>string</code> — Native event key; empty, NUL and arbitrary-length strings are valid. | <code>CcbResult</code> — result `value` is a CcbWorldPlaceNameOverrideResult. | Queue a native place-name override. Translate authored text before calling if needed. Due time includes the native one-second offset and saturates only beyond the time_point range. |
| <!-- ccb-lua-function:CcbWorldApi.points_nearby --><code>CcbWorldApi.points_nearby(origin, options)</code> | <code>origin</code>: <code>TripointCoord</code> — Explicit absolute map-square coordinate.<br><code>options?</code>: <code>CcbWorldPointsNearbyOptions</code> — Bounded result page options. | <code>CcbWorldNearbyPointsPage</code> | none |
| <!-- ccb-lua-function:CcbWorldApi.region --><code>CcbWorldApi.region(center, options)</code> | <code>center</code>: <code>TripointCoord</code> — Absolute map-square region center.<br><code>options?</code>: <code>CcbWorldRegionOptions</code> | <code>table</code> — Detached bounded page of loaded region tile snapshots. | none |
| <!-- ccb-lua-function:CcbWorldApi.remove_item --><code>CcbWorldApi.remove_item(position, handle)</code> | <code>position</code>: <code>TripointCoord</code> — Absolute map-square position holding the item.<br><code>handle</code>: <code>GameHandle</code> — Exact live map-tile Item handle. | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbWorldApi.remove_trap --><code>CcbWorldApi.remove_trap(position)</code> | <code>position</code>: <code>TripointCoord</code> — Absolute map-square position. | <code>nil</code> | Remove the placed trap from the loaded map square through native trap removal. |
| <!-- ccb-lua-function:CcbWorldApi.reschedule_events --><code>CcbWorldApi.reschedule_events(key, delay)</code> | <code>key</code>: <code>string</code> — Exact native timed-event key; empty and arbitrary-length keys are valid.<br><code>delay</code>: <code>TimeDuration</code> — Any native signed-int turn delay, including zero, negative, and `INDEFINITELY_LONG_DURATION`. | <code>CcbResult</code> — result `value` is a CcbWorldRescheduleEventsResult. | Due time uses the native unoffset retime formula and saturates only beyond the `time_point` range. |
| <!-- ccb-lua-function:CcbWorldApi.schedule_location_copy --><code>CcbWorldApi.schedule_location_copy(source, destination, delay, key)</code> | <code>source</code>: <code>TripointCoord</code> — Explicit absolute overmap-terrain snapshot source.<br><code>destination</code>: <code>TripointCoord</code> — Explicit absolute overmap-terrain copy destination.<br><code>delay</code>: <code>TimeDuration</code> — Any native signed-int turn delay, including zero, negative, and `INDEFINITELY_LONG_DURATION`.<br><code>key?</code>: <code>string&#124;fun():string</code> — Raw key (nil means empty), or synchronous provider evaluated separately for each submap. | <code>CcbResult</code> — result `value` is a CcbWorldLocationCopyResult. | Its four submaps must already exist or be loadable; missing source submaps are not generated. Fixes due time before destination generation, including the native one-second offset and saturation at `time_point` limits. Generates the destination first; owns and relocates each source snapshot before calling its provider in x-then-y order. Providers are never retained. Their errors or non-string results can leave earlier events queued; the operation is not transactional. On success copies the translocator and invalidates the destination map cache after all four events are queued. |
| <!-- ccb-lua-function:CcbWorldApi.schedule_location_revert --><code>CcbWorldApi.schedule_location_revert(position, delay, key)</code> | <code>position</code>: <code>TripointCoord</code> — Explicit absolute overmap-terrain coordinate.<br><code>delay</code>: <code>TimeDuration</code> — Full native signed-int turn range, including zero and negative delays.<br><code>key?</code>: <code>string&#124;fun():string</code> — Raw event key (nil means empty), or synchronous provider called once for each of four submaps. | <code>CcbResult</code> — result `value` is a CcbWorldLocationRevertResult. | Fixes the due time before loading/generating the OMT: current time plus delay plus one second, saturated at native time-point limits. Takes each submap snapshot before calling its provider in x-then-y order; providers are never retained. Native recovery restores terrain, furniture, traps, ground items, growth timestamps, finite liquid charges and cosmetics; pending snapshots persist in world data. A failing or non-string provider can leave events already queued by earlier calls; this operation is not transactional. |
| <!-- ccb-lua-function:CcbWorldApi.spawn_item --><code>CcbWorldApi.spawn_item(position, id, quantity, allow_overflow, flags)</code> | <code>position</code>: <code>TripointCoord</code> — Explicit absolute map-square coordinate in the loaded map.<br><code>id</code>: <code>GameId</code> — GameId&lt;item&gt; identifying the item to create.<br><code>quantity</code>: <code>integer</code> — Positive quantity up to 1,000,000; non-charge items are limited to 100 instances per call.<br><code>allow_overflow?</code>: <code>boolean</code> — Allow native placement on nearby tiles when the requested tile cannot receive the item. Defaults to false.<br><code>flags?</code>: <code>GameId[]</code> — Dense GameId&lt;json_flag&gt; array applied to the item before placement and stacking. | <code>CcbResult</code> — result `value` is a CcbWorldSpawnItemResult. | Non-charge items receive native default ammo, and items with PRESERVE_SPAWN_LOC retain this position. |
| <!-- ccb-lua-function:CcbWorldApi.spawn_item_group --><code>CcbWorldApi.spawn_item_group(position, group, flags)</code> | <code>position</code>: <code>TripointCoord</code> — Absolute map-square spawn position.<br><code>group</code>: <code>GameId</code> — GameId&lt;item_group&gt;.<br><code>flags?</code>: <code>string[]</code> — Optional item flag ids applied to spawned items. | <code>CcbResult</code> — result `value.items` contains the spawned CcbWorldSpawnedItem entries. | none |
| <!-- ccb-lua-function:CcbWorldApi.spawn_item_in_container --><code>CcbWorldApi.spawn_item_in_container(position, contents, quantity, container, flags)</code> | <code>position</code>: <code>TripointCoord</code> — Absolute map-square spawn position.<br><code>contents</code>: <code>GameId</code> — GameId&lt;item&gt; spawned inside the container.<br><code>quantity</code>: <code>integer</code> — Positive quantity or charges.<br><code>container</code>: <code>GameId</code> — GameId&lt;item&gt; container type.<br><code>flags?</code>: <code>string[]</code> — Optional item flag ids applied to spawned items. | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbWorldApi.tile_has_flag --><code>CcbWorldApi.tile_has_flag(position, layer, flag)</code> | <code>position</code>: <code>TripointCoord</code> — Absolute map-square position.<br><code>layer</code>: <code>string</code> — Tile layer selector ('terrain', 'furniture', 'any').<br><code>flag</code>: <code>string</code> — Native terrain or furniture flag name. | <code>boolean</code> | none |
| <!-- ccb-lua-function:CcbWorldApi.to_absolute --><code>CcbWorldApi.to_absolute(position)</code> | <code>position</code>: <code>TripointCoord</code> — Reality-bubble map-square or submap position. | <code>TripointCoord</code> — position Absolute position with the same scale. | none |
| <!-- ccb-lua-function:CcbWorldApi.to_bubble --><code>CcbWorldApi.to_bubble(position)</code> | <code>position</code>: <code>TripointCoord</code> — Absolute map-square or submap position. | <code>TripointCoord</code> — position Reality-bubble position with the same scale. | none |
| <!-- ccb-lua-function:CcbWorldApi.transform_line --><code>CcbWorldApi.transform_line(first, second, transform_id)</code> | <code>first</code>: <code>TripointCoord</code> — Absolute map-square start position.<br><code>second</code>: <code>TripointCoord</code> — Absolute map-square end position.<br><code>transform_id</code>: <code>GameId</code> — GameId&lt;ter_furn_transform&gt;. | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbWorldApi.transform_radius --><code>CcbWorldApi.transform_radius(position, radius, transform, options)</code> | <code>position</code>: <code>TripointCoord</code> — Explicit absolute map-square center; actor selection is the caller's responsibility.<br><code>radius</code>: <code>integer</code> — Integer native radius from 0 through 60.<br><code>transform</code>: <code>GameId</code> — Valid GameId&lt;terrain_furniture_transform&gt;.<br><code>options?</code>: <code>CcbWorldTransformRadiusOptions</code> — Optional native delay and timed-event key. | <code>CcbResult</code> — result `value` is a CcbWorldTransformRadiusResult. | Applies the registered native terrain/furniture transform across the radius. Weighted transform outcomes use the native RNG; the Platform call preserves that behavior. |
| <!-- ccb-lua-function:CcbWorldApi.vehicles --><code>CcbWorldApi.vehicles(options)</code> | <code>options?</code>: <code>CcbWorldVehicleQueryOptions</code> | <code>table</code> — Detached bounded page of loaded vehicle handles and summaries. | none |

### CcbWorldFindLocationOptions

<!-- ccb-lua-class:CcbWorldFindLocationOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:766</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L766)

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
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:776</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L776)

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
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:614</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L614)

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
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:607</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L607)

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
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:762</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L762)

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>kind</code> | <code>string</code> | Native selector kind: terrain, furniture, field, trap, monster, species, npc, or zone. |
| <code>id?</code> | <code>GameId</code> | Optional id whose kind must match `kind`. |

### CcbWorldNearbyOptions

<!-- ccb-lua-class:CcbWorldNearbyOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:631</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L631)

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
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:592</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L592)

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>position</code> | <code>TripointCoord</code> | Absolute map-square position. |
| <code>distance</code> | <code>integer</code> | Chebyshev distance from the requested origin. |

### CcbWorldNearbyPointsPage

<!-- ccb-lua-class:CcbWorldNearbyPointsPage -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:596</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L596)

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
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:834</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L834)

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>name</code> | <code>string</code> | Queued display name, preserving all source bytes. |
| <code>when</code> | <code>TimePoint</code> | Native due time for the queued override. |
| <code>key</code> | <code>string</code> | Native event key. |

### CcbWorldPointsNearbyOptions

<!-- ccb-lua-class:CcbWorldPointsNearbyOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:586</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L586)

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>min_radius?</code> | <code>integer</code> | Nonnegative map-square radius; native maximum is 1000. |
| <code>max_radius?</code> | <code>integer</code> | Nonnegative map-square radius; native maximum is 1000. |
| <code>offset?</code> | <code>integer</code> | Nonnegative page offset; native maximum is 1,000,000. |
| <code>limit?</code> | <code>integer</code> | Nonnegative page size; native maximum is 1024. |

### CcbWorldRegionOptions

<!-- ccb-lua-class:CcbWorldRegionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:622</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L622)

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
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:847</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L847)

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>key</code> | <code>string</code> | Native event key that was matched. |
| <code>matched</code> | <code>integer</code> | Number of queued timed events with this exact key. |
| <code>when</code> | <code>TimePoint</code> | Due time assigned to matching events, also returned when none matched. |

### CcbWorldSpawnItemResult

<!-- ccb-lua-class:CcbWorldSpawnItemResult -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:739</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L739)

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
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:732</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L732)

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
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:792</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L792)

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>delay?</code> | <code>TimeDuration</code> | Non-negative delay up to 10000 days; zero applies immediately. |
| <code>key?</code> | <code>string</code> | Optional timed-event key, at most 256 UTF-8 bytes. |

### CcbWorldTransformRadiusResult

<!-- ccb-lua-class:CcbWorldTransformRadiusResult -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:796</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L796)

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
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:638</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L638)

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | Non-negative page offset. |
| <code>limit?</code> | <code>integer</code> | Bounded page size. |
| <code>uses_energy?</code> | <code>boolean</code> | Filter to vehicles using energy. |
| <code>filters?</code> | <code>table&lt;string, any&gt;</code> | Optional vehicle filter predicates. |

### CcbZoneCreateOptions

<!-- ccb-lua-class:CcbZoneCreateOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:15756</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L15756)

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
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:15705</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L15705)

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | none |
| <code>limit?</code> | <code>integer</code> | none |
| <code>query?</code> | <code>string</code> | none |
| <code>faction?</code> | <code>GameId</code> | GameId&lt;faction&gt; |
| <code>type?</code> | <code>GameId</code> | GameId&lt;zone&gt; |
| <code>kind?</code> | <code>&#x27;global&#x27;&#124;&#x27;personal&#x27;&#124;&#x27;vehicle&#x27;</code> | Filter by zone storage and position kind. |

### CcbZoneListPage

<!-- ccb-lua-class:CcbZoneListPage -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:15746</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L15746)

**Fields (8):**

| Field | Type | Description |
| --- | --- | --- |
| <code>items</code> | <code>CcbZoneSnapshot[]</code> | none |
| <code>faction</code> | <code>GameId</code> | GameId&lt;faction&gt; |
| <code>position?</code> | <code>TripointCoord</code> | none |
| <code>offset</code> | <code>integer</code> | none |
| <code>limit</code> | <code>integer</code> | none |
| <code>total</code> | <code>integer</code> | none |
| <code>returned</code> | <code>integer</code> | none |
| <code>has_more</code> | <code>boolean</code> | none |

### CcbZoneMutationResult

<!-- ccb-lua-class:CcbZoneMutationResult -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:15766</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L15766)

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>changed</code> | <code>boolean</code> | Whether the requested mutation changed the zone. |
| <code>zone</code> | <code>CcbZoneSnapshot</code> | Resulting detached zone snapshot. |

### CcbZoneOptionDescription

<!-- ccb-lua-class:CcbZoneOptionDescription -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:15713</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L15713)

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>label</code> | <code>string</code> | Human-readable option label. |
| <code>value</code> | <code>string</code> | Current option value. |

### CcbZoneOptionPage

<!-- ccb-lua-class:CcbZoneOptionPage -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:15717</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L15717)

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>items</code> | <code>CcbZoneOptionDescription[]</code> | Bounded option descriptions. |
| <code>total</code> | <code>integer</code> | Total native option descriptions. |
| <code>returned</code> | <code>integer</code> | Number of option descriptions returned. |
| <code>truncated</code> | <code>boolean</code> | True when the nested option bound capped the page. |

### CcbZoneRemoveResult

<!-- ccb-lua-class:CcbZoneRemoveResult -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:15770</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L15770)

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>removed</code> | <code>boolean</code> | Whether the zone was removed. |
| <code>zone</code> | <code>CcbZoneSnapshot</code> | Detached snapshot of the removed zone. |

### CcbZoneSnapshot

<!-- ccb-lua-class:CcbZoneSnapshot -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:15726</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L15726)

Personal-zone position round-trips through `set_position` use the optional relative coordinates; absolute `start`/`end` are the current view. Vehicle-bound zone views are read-only and describe the loaded map only.

**Fields (18):**

| Field | Type | Description |
| --- | --- | --- |
| <code>token</code> | <code>ZoneToken</code> | none |
| <code>name</code> | <code>string</code> | none |
| <code>type</code> | <code>GameId</code> | GameId&lt;zone&gt; |
| <code>type_name</code> | <code>string</code> | Player-facing zone type name. |
| <code>faction</code> | <code>GameId</code> | GameId&lt;faction&gt; |
| <code>start</code> | <code>TripointCoord</code> | none |
| <code>end</code> | <code>TripointCoord</code> | none |
| <code>relative_start?</code> | <code>TripointCoord</code> | Relative map-square start for personal zones. |
| <code>relative_end?</code> | <code>TripointCoord</code> | Relative map-square end for personal zones. |
| <code>center</code> | <code>TripointCoord</code> | Absolute map-square center. |
| <code>invert</code> | <code>boolean</code> | Whether the zone's inclusion rule is inverted. |
| <code>temporarily_disabled</code> | <code>boolean</code> | Whether the zone is temporarily disabled. |
| <code>displayed</code> | <code>boolean</code> | Whether the zone is currently displayed. |
| <code>vehicle</code> | <code>boolean</code> | Whether the zone is vehicle-bound; vehicle zones are read-only views limited to the loaded map. |
| <code>kind</code> | <code>&#x27;global&#x27;&#124;&#x27;personal&#x27;&#124;&#x27;vehicle&#x27;</code> | Zone storage and position kind. |
| <code>enabled</code> | <code>boolean</code> | none |
| <code>has_options</code> | <code>boolean</code> | Whether the zone has configurable options. |
| <code>options</code> | <code>CcbZoneOptionPage</code> | Basic bounded option-description page. |

### CcbZoneTypeListOptions

<!-- ccb-lua-class:CcbZoneTypeListOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:15692</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L15692)

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | none |
| <code>limit?</code> | <code>integer</code> | none |
| <code>query?</code> | <code>string</code> | none |

### CcbZoneTypePage

<!-- ccb-lua-class:CcbZoneTypePage -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:15697</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L15697)

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>items</code> | <code>CcbZoneTypeSnapshot[]</code> | none |
| <code>offset</code> | <code>integer</code> | none |
| <code>limit</code> | <code>integer</code> | none |
| <code>total</code> | <code>integer</code> | none |
| <code>returned</code> | <code>integer</code> | none |
| <code>has_more</code> | <code>boolean</code> | none |

### CcbZoneTypeSnapshot

<!-- ccb-lua-class:CcbZoneTypeSnapshot -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:15688</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L15688)

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>GameId</code> | GameId&lt;zone&gt; |
| <code>name</code> | <code>string</code> | none |

### CcbZonesApi

<!-- ccb-lua-class:CcbZonesApi -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:15774</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L15774)

**Methods and Functions (12):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:CcbZonesApi.at --><code>CcbZonesApi.at(position, options)</code> | <code>position</code>: <code>TripointCoord</code><br><code>options?</code>: <code>CcbZoneListOptions</code> | <code>CcbResult</code> — result `value` is a CcbZoneListPage. | none |
| <!-- ccb-lua-function:CcbZonesApi.contains --><code>CcbZonesApi.contains(token, position)</code> | <code>token</code>: <code>ZoneToken</code><br><code>position</code>: <code>TripointCoord</code> | <code>CcbResult</code> — result `value` is boolean. | none |
| <!-- ccb-lua-function:CcbZonesApi.create --><code>CcbZonesApi.create(options)</code> | <code>options</code>: <code>CcbZoneCreateOptions</code> | <code>CcbResult</code> — result `value` is a CcbZoneSnapshot. | Vehicle zones are read-only loaded-map views and cannot be created. |
| <!-- ccb-lua-function:CcbZonesApi.get --><code>CcbZonesApi.get(token)</code> | <code>token</code>: <code>ZoneToken</code> | <code>CcbResult</code> — result `value` is a CcbZoneSnapshot. | none |
| <!-- ccb-lua-function:CcbZonesApi.list --><code>CcbZonesApi.list(options)</code> | <code>options?</code>: <code>CcbZoneListOptions</code> | <code>CcbResult</code> — result `value` is a CcbZoneListPage. | none |
| <!-- ccb-lua-function:CcbZonesApi.remove --><code>CcbZonesApi.remove(token)</code> | <code>token</code>: <code>ZoneToken</code> | <code>CcbResult</code> — result `value` is a CcbZoneRemoveResult; vehicle tokens return error.code `unsupported_vehicle_mutation`. | none |
| <!-- ccb-lua-function:CcbZonesApi.rename --><code>CcbZonesApi.rename(token, name)</code> | <code>token</code>: <code>ZoneToken</code><br><code>name</code>: <code>string</code> — New bounded zone name. | <code>CcbResult</code> — result `value` is a CcbZoneMutationResult; vehicle tokens return error.code `unsupported_vehicle_mutation`. | none |
| <!-- ccb-lua-function:CcbZonesApi.set_enabled --><code>CcbZonesApi.set_enabled(token, enabled)</code> | <code>token</code>: <code>ZoneToken</code><br><code>enabled</code>: <code>boolean</code> | <code>CcbResult</code> — result `value` is a CcbZoneMutationResult; vehicle tokens return error.code `unsupported_vehicle_mutation`. | none |
| <!-- ccb-lua-function:CcbZonesApi.set_position --><code>CcbZonesApi.set_position(token, start, finish)</code> | <code>token</code>: <code>ZoneToken</code><br><code>start</code>: <code>TripointCoord</code><br><code>finish</code>: <code>TripointCoord</code> | <code>CcbResult</code> — result `value` is a CcbZoneMutationResult; vehicle tokens return error.code `unsupported_vehicle_mutation`. | Personal zones require relative map-square coordinates; all other kinds require absolute map-square coordinates. |
| <!-- ccb-lua-function:CcbZonesApi.set_temporary_disabled --><code>CcbZonesApi.set_temporary_disabled(token, disabled)</code> | <code>token</code>: <code>ZoneToken</code><br><code>disabled</code>: <code>boolean</code> | <code>CcbResult</code> — result `value` is a CcbZoneMutationResult; vehicle tokens return error.code `unsupported_vehicle_mutation`. | none |
| <!-- ccb-lua-function:CcbZonesApi.type --><code>CcbZonesApi.type(id)</code> | <code>id</code>: <code>GameId</code> — GameId&lt;zone&gt; | <code>CcbZoneTypeSnapshot</code> | none |
| <!-- ccb-lua-function:CcbZonesApi.types --><code>CcbZonesApi.types(options)</code> | <code>options?</code>: <code>CcbZoneTypeListOptions</code> | <code>CcbZoneTypePage</code> | none |

### HordeEntityToken

<!-- ccb-lua-class:HordeEntityToken -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:15845</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L15845)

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
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:15856</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L15856)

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
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:16769</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L16769)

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
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:18382</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/51d8531eed168fba4b86eeb6bb1a5a72e6da947d/data/lua/types/ccb_platform_v1.d.lua#L18382)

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
