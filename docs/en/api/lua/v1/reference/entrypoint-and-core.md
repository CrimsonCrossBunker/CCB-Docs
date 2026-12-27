---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: api.lua.v1.reference.entrypoint-and-core
title: Entrypoint & Core Types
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
translation_source_fingerprint: 1aa80152aed89cce9d19aa3d7475398346b4d3cb9e62278f69803d20a9a29074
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/api/lua/v1/reference/entrypoint-and-core/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/reference/entrypoint-and-core/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/api/lua/v1/reference/entrypoint-and-core/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/reference/entrypoint-and-core/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: data/lua/reference/ccb_platform_api_v1.json
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/reference/ccb_platform_api_v1.json
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28api.lua.v1.reference.entrypoint-and-core%29%3A+&body=Document+ID%3A+api.lua.v1.reference.entrypoint-and-core%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Entrypoint & Core Types

How to load `require("ccb")` and use the handful of building-block types: operation results (`CcbResult`), temporary handles (`GameHandle`), coordinates, time values, and units.

[Mod API Overview](../index.md) · [Quick Cheatsheet](../cheatsheet.md) · [Game Events & Hooks](../hooks-reference.md) · [A–Z Class & Function Index](class-index.md) · Tutorials: [Mod Tutorials](../../../../mods/index.md) · [10-Minute Quickstart](../../../../mods/quickstart.md) · [Mod Layout & Load Rules](../../../../mods/layout-and-loading.md)

<!-- ccb-lua-api-v1-summary: total_classes=1494 total_functions=2098 volume_classes=18 volume_functions=1 -->

## How to load `ccb`

Write `require("ccb")` at the top of any Mod file to get started (root type `CcbPlatformV1`, `platform_version = 1`). No extra globals are added (`global_tables = []`).

## Top-level entries on `ccb` (10 fields)

| Field | Type | Volume | What it does |
| --- | --- | --- | --- |
| <code>ModDefinition</code> | <code>fun(options: ModDefinitionOptions): ModDefinition</code> | [<code>ModDefinition</code>](#moddefinition) | Base field: declare Mod ID, name, version, and dependencies in mod.lua |
| <code>_hooks_native</code> | <code>CcbHooksNative</code> | [<code>CcbHooksNative</code>](runtime-and-events.md#ccbhooksnative) | Internal bridge for ccb_hooks.lua; use require("ccb_hooks") in Mods instead |
| <code>content</code> | <code>CcbPlatformContent</code> | [<code>CcbPlatformContent</code>](content.md#ccbplatformcontent) | Core domain: add or edit items, recipes, monsters, and mapgen in .data.lua and main.lua |
| <code>dialogue</code> | <code>CcbPlatformDialogueApi</code> | [<code>CcbPlatformDialogueApi</code>](dialogue.md#ccbplatformdialogueapi) | Core domain: register dynamic NPC dialogue topics or extend existing ones |
| <code>platform_version</code> | <code>1</code> | <code>1</code> | Base field: current Lua platform version (always 1); check it at startup |
| <code>presentation</code> | <code>CcbPlatformPresentation</code> | [<code>CcbPlatformPresentation</code>](state-tasks-presentation.md#ccbplatformpresentation) | Core domain: show choice menus, text prompts, confirm dialogs, and a mini canvas |
| <code>runtime</code> | <code>CcbPlatformRuntime</code> | [<code>CcbPlatformRuntime</code>](runtime-and-events.md#ccbplatformruntime) | Core domain: register named handlers, subscribe to lifecycle events, and attach engine hooks |
| <code>services</code> | <code>CcbPlatformServices</code> | [<code>CcbPlatformServices</code>](services.md#ccbplatformservices) | Core domain: 68 sub-modules for characters, items, buffs, weather, space, and more |
| <code>state</code> | <code>CcbPlatformState</code> | [<code>CcbPlatformState</code>](state-tasks-presentation.md#ccbplatformstate) | Core domain: persist world-scoped or character-scoped data across saves |
| <code>tasks</code> | <code>CcbPlatformTasks</code> | [<code>CcbPlatformTasks</code>](state-tasks-presentation.md#ccbplatformtasks) | Core domain: schedule one-shot or recurring turn timers that survive save/load |

## Built-in Engine Interfaces (C++)

The C++ engine exposes **183** Lua entrypoints directly (spread across **411** source files) if you ever want to see where an API lives under the hood.

<details markdown="1">
<summary>For engine contributors: expand all 183 C++ export entrypoints</summary>

| Lua Name | C++ Type | Installer | Source |
| --- | --- | --- | --- |
| <code>AchievementDefinition</code> | <code>achievement_definition_handle</code> | <code>platform_v1.content_transaction.install_core_content_usertypes_mechanics</code> | [<code>src/scripting/lua_platform/lua_platform_runtime.cpp:131</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_runtime.cpp#L131) |
| <code>ActivityTypeDefinition</code> | <code>activity_type_definition_handle</code> | <code>platform_v1.presentation_content_transaction.install_lua_api</code> | [<code>src/scripting/lua_platform/lua_platform_content_presentation.cpp:382</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_content_presentation.cpp#L382) |
| <code>AddictionTypeDefinition</code> | <code>addiction_type_definition_handle</code> | <code>platform_v1.content_transaction.install_core_content_usertypes_mechanics</code> | [<code>src/scripting/lua_platform/lua_platform_runtime.cpp:57</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_runtime.cpp#L57) |
| <code>AmmoEffectDefinition</code> | <code>ammo_effect_definition_handle</code> | <code>platform_v1.items_content_transaction.install_items_usertypes_recipes_groups</code> | [<code>src/scripting/lua_platform/lua_platform_content_items.cpp:154</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_content_items.cpp#L154) |
| <code>AmmunitionTypeDefinition</code> | <code>ammunition_type_definition_handle</code> | <code>platform_v1.items_content_transaction.install_lua_api</code> | [<code>src/scripting/lua_platform/lua_platform_content_items.cpp:296</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_content_items.cpp#L296) |
| <code>AnatomyDefinition</code> | <code>anatomy_definition_handle</code> | <code>platform_v1.creatures_content_transaction.install_creatures_usertypes_monsters_mutations</code> | [<code>src/scripting/lua_platform/lua_platform_content_creatures.cpp:37</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_content_creatures.cpp#L37) |
| <code>AsciiArtDefinition</code> | <code>ascii_art_definition_handle</code> | <code>platform_v1.content_transaction.install_lua_api</code> | [<code>src/scripting/lua_platform/lua_platform_runtime.cpp:334</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_runtime.cpp#L334) |
| <code>AttackVectorDefinition</code> | <code>attack_vector_definition_handle</code> | <code>platform_v1.content_transaction.install_core_content_usertypes_mechanics</code> | [<code>src/scripting/lua_platform/lua_platform_runtime.cpp:96</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_runtime.cpp#L96) |
| <code>BashDamageProfileDefinition</code> | <code>bash_damage_profile_definition_handle</code> | <code>platform_v1.content_transaction.install_lua_api</code> | [<code>src/scripting/lua_platform/lua_platform_runtime.cpp:341</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_runtime.cpp#L341) |
| <code>BehaviorDefinition</code> | <code>behavior_definition_handle</code> | <code>platform_v1.creatures_content_transaction.install_lua_api</code> | [<code>src/scripting/lua_platform/lua_platform_content_creatures.cpp:145</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_content_creatures.cpp#L145) |
| <code>BionicDefinition</code> | <code>bionic_definition_handle</code> | <code>platform_v1.character_content_transaction.install_character_usertypes_abilities</code> | [<code>src/scripting/lua_platform/lua_platform_content_character.cpp:68</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_content_character.cpp#L68) |
| <code>BlacklistDefinition</code> | <code>blacklist_definition_handle</code> | <code>platform_v1.content_transaction.install_core_content_usertypes_mechanics</code> | [<code>src/scripting/lua_platform/lua_platform_runtime.cpp:135</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_runtime.cpp#L135) |
| <code>BodyGraphDefinition</code> | <code>body_graph_definition_handle</code> | <code>platform_v1.creatures_content_transaction.install_creatures_usertypes_monsters_mutations</code> | [<code>src/scripting/lua_platform/lua_platform_content_creatures.cpp:41</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_content_creatures.cpp#L41) |
| <code>BodyPartDefinition</code> | <code>body_part_definition_handle</code> | <code>platform_v1.creatures_content_transaction.install_lua_api</code> | [<code>src/scripting/lua_platform/lua_platform_content_creatures.cpp:219</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_content_creatures.cpp#L219) |
| <code>ButcheryRequirementDefinition</code> | <code>butchery_requirement_definition_handle</code> | <code>platform_v1.items_content_transaction.install_items_usertypes_recipes_groups</code> | [<code>src/scripting/lua_platform/lua_platform_content_items.cpp:139</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_content_items.cpp#L139) |
| <code>CampExpansionToken</code> | <code>camp_expansion_token</code> | <code>shared.install_camp_api</code> | [<code>src/scripting/lua_platform/lua_platform_camps.cpp:49</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_camps.cpp#L49) |
| <code>CampTaskToken</code> | <code>camp_task_token</code> | <code>shared.install_camp_api</code> | [<code>src/scripting/lua_platform/lua_platform_camps.cpp:18</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_camps.cpp#L18) |
| <code>CharacterModifierDefinition</code> | <code>character_modifier_definition_handle</code> | <code>platform_v1.content_transaction.install_core_content_usertypes_mechanics</code> | [<code>src/scripting/lua_platform/lua_platform_runtime.cpp:60</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_runtime.cpp#L60) |
| <code>CityDefinition</code> | <code>city_definition_handle</code> | <code>platform_v1.worldgen_content_transaction.install_worldgen_usertypes_biomes_missions</code> | [<code>src/scripting/lua_platform/lua_platform_content_worldgen.cpp:559</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_content_worldgen.cpp#L559) |
| <code>ClimbingAidDefinition</code> | <code>climbing_aid_definition_handle</code> | <code>platform_v1.content_transaction.install_core_content_usertypes_mechanics</code> | [<code>src/scripting/lua_platform/lua_platform_runtime.cpp:70</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_runtime.cpp#L70) |
| <code>ClothingModDefinition</code> | <code>clothing_mod_definition_handle</code> | <code>platform_v1.content_transaction.install_lua_api</code> | [<code>src/scripting/lua_platform/lua_platform_runtime.cpp:344</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_runtime.cpp#L344) |
| <code>ComputerAccessContext</code> | <code>computer_access_context</code> | <code>platform_v1.install_runtime_api</code> | [<code>src/scripting/lua_platform/lua_platform_runtime_services.cpp:687</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_runtime_services.cpp#L687) |
| <code>ConnectGroupDefinition</code> | <code>connect_group_definition_handle</code> | <code>platform_v1.creatures_content_transaction.install_creatures_usertypes_monsters_mutations</code> | [<code>src/scripting/lua_platform/lua_platform_content_creatures.cpp:103</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_content_creatures.cpp#L103) |
| <code>ConstructionCategoryDefinition</code> | <code>construction_category_definition_handle</code> | <code>platform_v1.content_transaction.install_lua_api</code> | [<code>src/scripting/lua_platform/lua_platform_runtime.cpp:316</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_runtime.cpp#L316) |
| <code>ConstructionDefinition</code> | <code>construction_definition_handle</code> | <code>platform_v1.content_transaction.install_core_content_usertypes_mechanics</code> | [<code>src/scripting/lua_platform/lua_platform_runtime.cpp:105</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_runtime.cpp#L105) |
| <code>ConstructionGroupDefinition</code> | <code>construction_group_definition_handle</code> | <code>platform_v1.content_transaction.install_lua_api</code> | [<code>src/scripting/lua_platform/lua_platform_runtime.cpp:318</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_runtime.cpp#L318) |
| <code>DamageInfoOrderDefinition</code> | <code>damage_info_order_definition_handle</code> | <code>platform_v1.content_transaction.install_lua_api</code> | [<code>src/scripting/lua_platform/lua_platform_runtime.cpp:325</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_runtime.cpp#L325) |
| <code>DamageTypeDefinition</code> | <code>damage_type_definition_handle</code> | <code>platform_v1.items_content_transaction.install_lua_api</code> | [<code>src/scripting/lua_platform/lua_platform_content_items.cpp:278</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_content_items.cpp#L278) |
| <code>DimensionDefinition</code> | <code>dimension_definition_handle</code> | <code>platform_v1.worldgen_content_transaction.install_worldgen_usertypes_highways_cities</code> | [<code>src/scripting/lua_platform/lua_platform_content_worldgen.cpp:531</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_content_worldgen.cpp#L531) |
| <code>DimensionRegionLayoutDefinition</code> | <code>dimension_region_layout_definition_handle</code> | <code>platform_v1.worldgen_content_transaction.install_worldgen_usertypes_highways_cities</code> | [<code>src/scripting/lua_platform/lua_platform_content_worldgen.cpp:526</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_content_worldgen.cpp#L526) |
| <code>DiseaseTypeDefinition</code> | <code>disease_type_definition_handle</code> | <code>platform_v1.creatures_content_transaction.install_creatures_usertypes_monsters_mutations</code> | [<code>src/scripting/lua_platform/lua_platform_content_creatures.cpp:76</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_content_creatures.cpp#L76) |
| <code>DreamDefinition</code> | <code>dream_definition_handle</code> | <code>platform_v1.content_transaction.install_core_content_usertypes_mechanics</code> | [<code>src/scripting/lua_platform/lua_platform_runtime.cpp:129</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_runtime.cpp#L129) |
| <code>EffectTypeDefinition</code> | <code>effect_type_definition_handle</code> | <code>platform_v1.creatures_content_transaction.install_lua_api</code> | [<code>src/scripting/lua_platform/lua_platform_content_creatures.cpp:153</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_content_creatures.cpp#L153) |
| <code>EmissionDefinition</code> | <code>emission_definition_handle</code> | <code>platform_v1.creatures_content_transaction.install_creatures_usertypes_monsters_mutations</code> | [<code>src/scripting/lua_platform/lua_platform_content_creatures.cpp:92</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_content_creatures.cpp#L92) |
| <code>EnchantmentDefinition</code> | <code>enchantment_definition_handle</code> | <code>platform_v1.character_content_transaction.install_lua_api</code> | [<code>src/scripting/lua_platform/lua_platform_content_character.cpp:263</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_content_character.cpp#L263) |
| <code>EndScreenDefinition</code> | <code>end_screen_definition_handle</code> | <code>platform_v1.presentation_content_transaction.install_lua_api</code> | [<code>src/scripting/lua_platform/lua_platform_content_presentation.cpp:377</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_content_presentation.cpp#L377) |
| <code>EventStatisticDefinition</code> | <code>event_statistic_definition_handle</code> | <code>platform_v1.content_transaction.install_core_content_usertypes_mechanics</code> | [<code>src/scripting/lua_platform/lua_platform_runtime.cpp:86</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_runtime.cpp#L86) |
| <code>EventTransformationDefinition</code> | <code>event_transformation_definition_handle</code> | <code>platform_v1.content_transaction.install_core_content_usertypes_mechanics</code> | [<code>src/scripting/lua_platform/lua_platform_runtime.cpp:80</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_runtime.cpp#L80) |
| <code>ExplosionLightDefinition</code> | <code>explosion_light_definition_handle</code> | <code>platform_v1.content_transaction.install_core_content_usertypes_mechanics</code> | [<code>src/scripting/lua_platform/lua_platform_runtime.cpp:53</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_runtime.cpp#L53) |
| <code>FactionDefinition</code> | <code>faction_handle</code> | <code>platform_v1.world_content_transaction.install_lua_api</code> | [<code>src/scripting/lua_platform/lua_platform_world_content.cpp:29</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_world_content.cpp#L29) |
| <code>FactionMissionDefinition</code> | <code>faction_mission_definition_handle</code> | <code>platform_v1.worldgen_content_transaction.install_worldgen_usertypes_biomes_missions</code> | [<code>src/scripting/lua_platform/lua_platform_content_worldgen.cpp:574</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_content_worldgen.cpp#L574) |
| <code>FaultDefinition</code> | <code>fault_definition_handle</code> | <code>platform_v1.content_transaction.install_core_content_usertypes_mechanics</code> | [<code>src/scripting/lua_platform/lua_platform_runtime.cpp:122</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_runtime.cpp#L122) |
| <code>FaultFixDefinition</code> | <code>fault_fix_definition_handle</code> | <code>platform_v1.content_transaction.install_core_content_usertypes_mechanics</code> | [<code>src/scripting/lua_platform/lua_platform_runtime.cpp:126</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_runtime.cpp#L126) |
| <code>FaultGroupDefinition</code> | <code>fault_group_definition_handle</code> | <code>platform_v1.content_transaction.install_core_content_usertypes_mechanics</code> | [<code>src/scripting/lua_platform/lua_platform_runtime.cpp:49</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_runtime.cpp#L49) |
| <code>FieldTypeDefinition</code> | <code>field_type_definition_handle</code> | <code>platform_v1.creatures_content_transaction.install_lua_api</code> | [<code>src/scripting/lua_platform/lua_platform_content_creatures.cpp:194</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_content_creatures.cpp#L194) |
| <code>ForestBiomeComponentDefinition</code> | <code>forest_biome_component_definition_handle</code> | <code>platform_v1.worldgen_content_transaction.install_worldgen_usertypes_biomes_missions</code> | [<code>src/scripting/lua_platform/lua_platform_content_worldgen.cpp:552</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_content_worldgen.cpp#L552) |
| <code>ForestBiomeMapgenDefinition</code> | <code>forest_biome_mapgen_definition_handle</code> | <code>platform_v1.worldgen_content_transaction.install_worldgen_usertypes_biomes_missions</code> | [<code>src/scripting/lua_platform/lua_platform_content_worldgen.cpp:614</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_content_worldgen.cpp#L614) |
| <code>FurnitureDefinition</code> | <code>furniture_definition_handle</code> | <code>platform_v1.content_transaction.install_core_content_usertypes_mechanics</code> | [<code>src/scripting/lua_platform/lua_platform_runtime.cpp:111</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_runtime.cpp#L111) |
| <code>GameEnum</code> | <code>script_enum_value</code> | <code>shared.install_enum_value_api</code> | [<code>src/scripting/lua_platform/lua_platform_bindings_enums.cpp:518</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_bindings_enums.cpp#L518) |
| <code>GameHandle</code> | <code>game_handle</code> | <code>shared.install_game_handle_api</code> | [<code>src/scripting/lua_platform/lua_platform_handle.cpp:738</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_handle.cpp#L738) |
| <code>GameId</code> | <code>script_game_id</code> | <code>shared.install_value_type_api</code> | [<code>src/scripting/lua_platform/lua_platform_bindings_values.cpp:642</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_bindings_values.cpp#L642) |
| <code>GateDefinition</code> | <code>gate_definition_handle</code> | <code>platform_v1.content_transaction.install_core_content_usertypes_mechanics</code> | [<code>src/scripting/lua_platform/lua_platform_runtime.cpp:118</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_runtime.cpp#L118) |
| <code>HarvestDefinition</code> | <code>harvest_definition_handle</code> | <code>platform_v1.content_transaction.install_lua_api</code> | [<code>src/scripting/lua_platform/lua_platform_runtime.cpp:313</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_runtime.cpp#L313) |
| <code>HarvestDropTypeDefinition</code> | <code>harvest_drop_type_definition_handle</code> | <code>platform_v1.content_transaction.install_lua_api</code> | [<code>src/scripting/lua_platform/lua_platform_runtime.cpp:309</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_runtime.cpp#L309) |
| <code>HelpTopicDefinition</code> | <code>help_topic_definition_handle</code> | <code>platform_v1.presentation_content_transaction.install_lua_api</code> | [<code>src/scripting/lua_platform/lua_platform_content_presentation.cpp:388</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_content_presentation.cpp#L388) |
| <code>HitRangeDefinition</code> | <code>hit_range_definition_handle</code> | <code>platform_v1.content_transaction.install_lua_api</code> | [<code>src/scripting/lua_platform/lua_platform_runtime.cpp:339</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_runtime.cpp#L339) |
| <code>HordeEntityToken</code> | <code>horde_entity_token</code> | <code>shared.install_horde_api</code> | [<code>src/scripting/lua_platform/lua_platform_hordes.cpp:250</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_hordes.cpp#L250) |
| <code>ItemActionDefinition</code> | <code>item_action_definition_handle</code> | <code>platform_v1.items_content_transaction.install_items_usertypes_recipes_groups</code> | [<code>src/scripting/lua_platform/lua_platform_content_items.cpp:145</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_content_items.cpp#L145) |
| <code>ItemCategoryDefinition</code> | <code>item_category_definition_handle</code> | <code>platform_v1.items_content_transaction.install_lua_api</code> | [<code>src/scripting/lua_platform/lua_platform_content_items.cpp:299</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_content_items.cpp#L299) |
| <code>ItemDefinition</code> | <code>item_definition_handle</code> | <code>platform_v1.items_content_transaction.install_items_usertypes_item_def</code> | [<code>src/scripting/lua_platform/lua_platform_content_items.cpp:43</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_content_items.cpp#L43) |
| <code>ItemGroupDefinition</code> | <code>item_group_definition_handle</code> | <code>platform_v1.items_content_transaction.install_items_usertypes_recipes_groups</code> | [<code>src/scripting/lua_platform/lua_platform_content_items.cpp:148</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_content_items.cpp#L148) |
| <code>ItemMigrationDefinition</code> | <code>item_migration_definition_handle</code> | <code>platform_v1.items_content_transaction.install_items_usertypes_recipes_groups</code> | [<code>src/scripting/lua_platform/lua_platform_content_items.cpp:143</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_content_items.cpp#L143) |
| <code>ItemUseContext</code> | <code>use_context_data</code> | <code>platform_v1.install_runtime_api</code> | [<code>src/scripting/lua_platform/lua_platform_runtime_services.cpp:672</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_runtime_services.cpp#L672) |
| <code>JsonFlagDefinition</code> | <code>json_flag_definition_handle</code> | <code>platform_v1.items_content_transaction.install_lua_api</code> | [<code>src/scripting/lua_platform/lua_platform_content_items.cpp:274</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_content_items.cpp#L274) |
| <code>LegacyHordeToken</code> | <code>legacy_horde_token</code> | <code>shared.install_horde_api</code> | [<code>src/scripting/lua_platform/lua_platform_hordes.cpp:290</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_hordes.cpp#L290) |
| <code>LimbScoreDefinition</code> | <code>limb_score_definition_handle</code> | <code>platform_v1.content_transaction.install_lua_api</code> | [<code>src/scripting/lua_platform/lua_platform_runtime.cpp:337</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_runtime.cpp#L337) |
| <code>LocalizedText</code> | <code>detail::localized_text</code> | <code>platform_v1.install_mod_definition</code> | [<code>src/scripting/lua_platform/lua_platform_loader.cpp:180</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_loader.cpp#L180) |
| <code>MagicTypeDefinition</code> | <code>magic_type_definition_handle</code> | <code>platform_v1.character_content_transaction.install_character_usertypes_abilities</code> | [<code>src/scripting/lua_platform/lua_platform_content_character.cpp:155</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_content_character.cpp#L155) |
| <code>MapExtraCollectionDefinition</code> | <code>map_extra_collection_definition_handle</code> | <code>platform_v1.content_transaction.install_core_content_usertypes_mechanics</code> | [<code>src/scripting/lua_platform/lua_platform_runtime.cpp:35</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_runtime.cpp#L35) |
| <code>MapExtraDefinition</code> | <code>map_extra_definition_handle</code> | <code>platform_v1.content_transaction.install_core_content_usertypes_mechanics</code> | [<code>src/scripting/lua_platform/lua_platform_runtime.cpp:137</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_runtime.cpp#L137) |
| <code>MapTileToken</code> | <code>map_tile_token</code> | <code>shared.install_map_api</code> | [<code>src/scripting/lua_platform/lua_platform_world.cpp:20</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_world.cpp#L20) |
| <code>MapgenPatch</code> | <code>mapgen_patch</code> | <code>shared.install_mapgen_service_api</code> | [<code>src/scripting/lua_platform/lua_platform_mapgen.cpp:378</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_mapgen.cpp#L378) |
| <code>MapgenUpdateToken</code> | <code>mapgen_update_token</code> | <code>shared.install_mapgen_service_api</code> | [<code>src/scripting/lua_platform/lua_platform_mapgen.cpp:351</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_mapgen.cpp#L351) |
| <code>MartialArtDefinition</code> | <code>martial_art_definition_handle</code> | <code>platform_v1.character_content_transaction.install_character_usertypes_abilities</code> | [<code>src/scripting/lua_platform/lua_platform_content_character.cpp:147</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_content_character.cpp#L147) |
| <code>MaterialDefinition</code> | <code>material_definition_handle</code> | <code>platform_v1.items_content_transaction.install_lua_api</code> | [<code>src/scripting/lua_platform/lua_platform_content_items.cpp:286</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_content_items.cpp#L286) |
| <code>MigrationDefinition</code> | <code>migration_definition_handle</code> | <code>platform_v1.content_transaction.install_core_content_usertypes_mechanics</code> | [<code>src/scripting/lua_platform/lua_platform_runtime.cpp:146</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_runtime.cpp#L146) |
| <code>MissionDefinition</code> | <code>mission_definition_handle</code> | <code>platform_v1.character_content_transaction.install_character_usertypes_abilities</code> | [<code>src/scripting/lua_platform/lua_platform_content_character.cpp:111</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_content_character.cpp#L111) |
| <code>MissionToken</code> | <code>mission_token</code> | <code>shared.install_mission_api</code> | [<code>src/scripting/lua_platform/lua_platform_missions.cpp:699</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_missions.cpp#L699) |
| <code>ModDefinition</code> | <code>mod_definition</code> | <code>platform_v1.install_mod_definition</code> | [<code>src/scripting/lua_platform/lua_platform_loader.cpp:181</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_loader.cpp#L181) |
| <code>MonsterAdjustmentDefinition</code> | <code>monster_adjustment_definition_handle</code> | <code>platform_v1.content_transaction.install_core_content_usertypes_mechanics</code> | [<code>src/scripting/lua_platform/lua_platform_runtime.cpp:153</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_runtime.cpp#L153) |
| <code>MonsterAttackDefinition</code> | <code>monster_attack_definition_handle</code> | <code>platform_v1.creatures_content_transaction.install_lua_api</code> | [<code>src/scripting/lua_platform/lua_platform_content_creatures.cpp:179</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_content_creatures.cpp#L179) |
| <code>MonsterDefinition</code> | <code>monster_definition_handle</code> | <code>platform_v1.creatures_content_transaction.install_creatures_usertypes_monsters_mutations</code> | [<code>src/scripting/lua_platform/lua_platform_content_creatures.cpp:46</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_content_creatures.cpp#L46) |
| <code>MonsterFactionDefinition</code> | <code>monster_faction_definition_handle</code> | <code>platform_v1.creatures_content_transaction.install_creatures_usertypes_monsters_mutations</code> | [<code>src/scripting/lua_platform/lua_platform_content_creatures.cpp:96</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_content_creatures.cpp#L96) |
| <code>MonsterFlagDefinition</code> | <code>monster_flag_definition_handle</code> | <code>platform_v1.creatures_content_transaction.install_creatures_usertypes_monsters_mutations</code> | [<code>src/scripting/lua_platform/lua_platform_content_creatures.cpp:80</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_content_creatures.cpp#L80) |
| <code>MonsterGroupDefinition</code> | <code>monster_group_definition_handle</code> | <code>platform_v1.content_transaction.install_lua_api</code> | [<code>src/scripting/lua_platform/lua_platform_runtime.cpp:300</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_runtime.cpp#L300) |
| <code>MoodFaceDefinition</code> | <code>mood_face_definition_handle</code> | <code>platform_v1.content_transaction.install_lua_api</code> | [<code>src/scripting/lua_platform/lua_platform_runtime.cpp:322</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_runtime.cpp#L322) |
| <code>MoraleTypeDefinition</code> | <code>morale_type_definition_handle</code> | <code>platform_v1.creatures_content_transaction.install_creatures_usertypes_monsters_mutations</code> | [<code>src/scripting/lua_platform/lua_platform_content_creatures.cpp:72</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_content_creatures.cpp#L72) |
| <code>MovementModeDefinition</code> | <code>movement_mode_definition_handle</code> | <code>platform_v1.character_content_transaction.install_character_usertypes_abilities</code> | [<code>src/scripting/lua_platform/lua_platform_content_character.cpp:165</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_content_character.cpp#L165) |
| <code>MutationCategoryDefinition</code> | <code>mutation_category_definition_handle</code> | <code>platform_v1.creatures_content_transaction.install_creatures_usertypes_monsters_mutations</code> | [<code>src/scripting/lua_platform/lua_platform_content_creatures.cpp:106</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_content_creatures.cpp#L106) |
| <code>MutationDefinition</code> | <code>mutation_definition_handle</code> | <code>platform_v1.creatures_content_transaction.install_creatures_usertypes_monsters_mutations</code> | [<code>src/scripting/lua_platform/lua_platform_content_creatures.cpp:111</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_content_creatures.cpp#L111) |
| <code>MutationTypeDefinition</code> | <code>mutation_type_definition_handle</code> | <code>platform_v1.creatures_content_transaction.install_creatures_usertypes_monsters_mutations</code> | [<code>src/scripting/lua_platform/lua_platform_content_creatures.cpp:100</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_content_creatures.cpp#L100) |
| <code>NamedColorDefinition</code> | <code>named_color_definition_handle</code> | <code>platform_v1.content_transaction.install_lua_api</code> | [<code>src/scripting/lua_platform/lua_platform_runtime.cpp:330</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_runtime.cpp#L330) |
| <code>NestedRecipeCategoryDefinition</code> | <code>nested_recipe_category_definition_handle</code> | <code>platform_v1.items_content_transaction.install_items_usertypes_recipes_groups</code> | [<code>src/scripting/lua_platform/lua_platform_content_items.cpp:114</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_content_items.cpp#L114) |
| <code>NpcClassDefinition</code> | <code>npc_class_handle</code> | <code>platform_v1.world_content_transaction.install_lua_api</code> | [<code>src/scripting/lua_platform/lua_platform_world_content.cpp:31</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_world_content.cpp#L31) |
| <code>NpcDefinition</code> | <code>npc_handle</code> | <code>platform_v1.world_content_transaction.install_lua_api</code> | [<code>src/scripting/lua_platform/lua_platform_world_content.cpp:33</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_world_content.cpp#L33) |
| <code>NullValue</code> | <code>script_null_value</code> | <code>shared.install_value_type_api</code> | [<code>src/scripting/lua_platform/lua_platform_bindings_values.cpp:638</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_bindings_values.cpp#L638) |
| <code>OmtPlaceholderDefinition</code> | <code>omt_placeholder_definition_handle</code> | <code>platform_v1.worldgen_content_transaction.install_worldgen_usertypes_highways_cities</code> | [<code>src/scripting/lua_platform/lua_platform_content_worldgen.cpp:535</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_content_worldgen.cpp#L535) |
| <code>OptionSliderDefinition</code> | <code>option_slider_definition_handle</code> | <code>platform_v1.worldgen_content_transaction.install_worldgen_usertypes_highways_cities</code> | [<code>src/scripting/lua_platform/lua_platform_content_worldgen.cpp:518</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_content_worldgen.cpp#L518) |
| <code>OverlayOrderDefinition</code> | <code>overlay_order_definition_handle</code> | <code>platform_v1.presentation_content_transaction.install_lua_api</code> | [<code>src/scripting/lua_platform/lua_platform_content_presentation.cpp:366</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_content_presentation.cpp#L366) |
| <code>OvermapConnectionDefinition</code> | <code>overmap_connection_definition_handle</code> | <code>platform_v1.content_transaction.install_lua_api</code> | [<code>src/scripting/lua_platform/lua_platform_runtime.cpp:303</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_runtime.cpp#L303) |
| <code>OvermapLandUseCodeDefinition</code> | <code>overmap_land_use_code_definition_handle</code> | <code>platform_v1.content_transaction.install_lua_api</code> | [<code>src/scripting/lua_platform/lua_platform_runtime.cpp:347</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_runtime.cpp#L347) |
| <code>OvermapLocationDefinition</code> | <code>overmap_location_definition_handle</code> | <code>platform_v1.content_transaction.install_core_content_usertypes_mechanics</code> | [<code>src/scripting/lua_platform/lua_platform_runtime.cpp:32</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_runtime.cpp#L32) |
| <code>OvermapSpecialDefinition</code> | <code>special_handle</code> | <code>platform_v1.world_content_transaction.install_lua_api</code> | [<code>src/scripting/lua_platform/lua_platform_world_content.cpp:37</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_world_content.cpp#L37) |
| <code>OvermapTerrainDefinition</code> | <code>omt_handle</code> | <code>platform_v1.world_content_transaction.install_lua_api</code> | [<code>src/scripting/lua_platform/lua_platform_world_content.cpp:35</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_world_content.cpp#L35) |
| <code>OvermapTileToken</code> | <code>overmap_tile_token</code> | <code>shared.install_overmap_api</code> | [<code>src/scripting/lua_platform/lua_platform_overmap.cpp:398</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_overmap.cpp#L398) |
| <code>OvermapVisionDefinition</code> | <code>overmap_vision_definition_handle</code> | <code>platform_v1.content_transaction.install_core_content_usertypes_mechanics</code> | [<code>src/scripting/lua_platform/lua_platform_runtime.cpp:28</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_runtime.cpp#L28) |
| <code>PlantLifecycleDefinition</code> | <code>plant_lifecycle_definition_handle</code> | <code>platform_v1.items_content_transaction.install_items_usertypes_recipes_groups</code> | [<code>src/scripting/lua_platform/lua_platform_content_items.cpp:110</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_content_items.cpp#L110) |
| <code>PlatformCanvasContext</code> | <code>platform_canvas_context</code> | <code>platform_v1.install_runtime_dialogue_presentation_api</code> | [<code>src/scripting/lua_platform/lua_platform_runtime_dialogue.cpp:275</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_runtime_dialogue.cpp#L275) |
| <code>PlatformDialogueContext</code> | <code>platform_dialogue_context</code> | <code>platform_v1.install_runtime_dialogue_presentation_api</code> | [<code>src/scripting/lua_platform/lua_platform_runtime_dialogue.cpp:310</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_runtime_dialogue.cpp#L310) |
| <code>PlaylistDefinition</code> | <code>playlist_definition_handle</code> | <code>platform_v1.presentation_content_transaction.install_lua_api</code> | [<code>src/scripting/lua_platform/lua_platform_content_presentation.cpp:397</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_content_presentation.cpp#L397) |
| <code>PointCoord</code> | <code>script_point_coord</code> | <code>shared.install_coordinate_value_api</code> | [<code>src/scripting/lua_platform/lua_platform_bindings_coords.cpp:495</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_bindings_coords.cpp#L495) |
| <code>PostProcessGeneratorDefinition</code> | <code>post_process_generator_definition_handle</code> | <code>platform_v1.content_transaction.install_lua_api</code> | [<code>src/scripting/lua_platform/lua_platform_runtime.cpp:287</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_runtime.cpp#L287) |
| <code>ProfessionDefinition</code> | <code>profession_definition_handle</code> | <code>platform_v1.character_content_transaction.install_lua_api</code> | [<code>src/scripting/lua_platform/lua_platform_content_character.cpp:228</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_content_character.cpp#L228) |
| <code>ProfessionGroupDefinition</code> | <code>profession_group_definition_handle</code> | <code>platform_v1.character_content_transaction.install_lua_api</code> | [<code>src/scripting/lua_platform/lua_platform_content_character.cpp:248</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_content_character.cpp#L248) |
| <code>ProfessionItemBonusDefinition</code> | <code>profession_item_bonus_definition_handle</code> | <code>platform_v1.character_content_transaction.install_character_usertypes_abilities</code> | [<code>src/scripting/lua_platform/lua_platform_content_character.cpp:128</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_content_character.cpp#L128) |
| <code>ProfessionItemSubstitutionDefinition</code> | <code>profession_item_substitution_definition_handle</code> | <code>platform_v1.character_content_transaction.install_character_usertypes_abilities</code> | [<code>src/scripting/lua_platform/lua_platform_content_character.cpp:124</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_content_character.cpp#L124) |
| <code>ProficiencyCategoryDefinition</code> | <code>proficiency_category_definition_handle</code> | <code>platform_v1.items_content_transaction.install_lua_api</code> | [<code>src/scripting/lua_platform/lua_platform_content_items.cpp:307</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_content_items.cpp#L307) |
| <code>ProficiencyDefinition</code> | <code>proficiency_definition_handle</code> | <code>platform_v1.items_content_transaction.install_lua_api</code> | [<code>src/scripting/lua_platform/lua_platform_content_items.cpp:310</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_content_items.cpp#L310) |
| <code>RecipeCategoryDefinition</code> | <code>crafting_category_definition_handle</code> | <code>platform_v1.items_content_transaction.install_lua_api</code> | [<code>src/scripting/lua_platform/lua_platform_content_items.cpp:303</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_content_items.cpp#L303) |
| <code>RecipeDefinition</code> | <code>recipe_definition_handle</code> | <code>platform_v1.items_content_transaction.install_items_usertypes_recipes_groups</code> | [<code>src/scripting/lua_platform/lua_platform_content_items.cpp:83</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_content_items.cpp#L83) |
| <code>RecipeGroupDefinition</code> | <code>recipe_group_definition_handle</code> | <code>platform_v1.items_content_transaction.install_items_usertypes_recipes_groups</code> | [<code>src/scripting/lua_platform/lua_platform_content_items.cpp:129</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_content_items.cpp#L129) |
| <code>RegionSettingsCityDefinition</code> | <code>region_settings_city_definition_handle</code> | <code>platform_v1.worldgen_content_transaction.install_worldgen_usertypes_biomes_missions</code> | [<code>src/scripting/lua_platform/lua_platform_content_worldgen.cpp:594</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_content_worldgen.cpp#L594) |
| <code>RegionSettingsDefinition</code> | <code>region_settings_definition_handle</code> | <code>platform_v1.worldgen_content_transaction.install_worldgen_usertypes_highways_cities</code> | [<code>src/scripting/lua_platform/lua_platform_content_worldgen.cpp:481</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_content_worldgen.cpp#L481) |
| <code>RegionSettingsForestDefinition</code> | <code>region_settings_forest_definition_handle</code> | <code>platform_v1.worldgen_content_transaction.install_lua_api</code> | [<code>src/scripting/lua_platform/lua_platform_content_worldgen.cpp:673</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_content_worldgen.cpp#L673) |
| <code>RegionSettingsForestMapgenDefinition</code> | <code>region_settings_forest_mapgen_definition_handle</code> | <code>platform_v1.worldgen_content_transaction.install_lua_api</code> | [<code>src/scripting/lua_platform/lua_platform_content_worldgen.cpp:700</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_content_worldgen.cpp#L700) |
| <code>RegionSettingsForestTrailDefinition</code> | <code>region_settings_forest_trail_definition_handle</code> | <code>platform_v1.worldgen_content_transaction.install_lua_api</code> | [<code>src/scripting/lua_platform/lua_platform_content_worldgen.cpp:716</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_content_worldgen.cpp#L716) |
| <code>RegionSettingsHighwayDefinition</code> | <code>region_settings_highway_definition_handle</code> | <code>platform_v1.worldgen_content_transaction.install_worldgen_usertypes_highways_cities</code> | [<code>src/scripting/lua_platform/lua_platform_content_worldgen.cpp:449</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_content_worldgen.cpp#L449) |
| <code>RegionSettingsLakeDefinition</code> | <code>region_settings_lake_definition_handle</code> | <code>platform_v1.worldgen_content_transaction.install_lua_api</code> | [<code>src/scripting/lua_platform/lua_platform_content_worldgen.cpp:649</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_content_worldgen.cpp#L649) |
| <code>RegionSettingsMapExtrasDefinition</code> | <code>region_settings_map_extras_definition_handle</code> | <code>platform_v1.worldgen_content_transaction.install_lua_api</code> | [<code>src/scripting/lua_platform/lua_platform_content_worldgen.cpp:705</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_content_worldgen.cpp#L705) |
| <code>RegionSettingsOceanDefinition</code> | <code>region_settings_ocean_definition_handle</code> | <code>platform_v1.worldgen_content_transaction.install_lua_api</code> | [<code>src/scripting/lua_platform/lua_platform_content_worldgen.cpp:662</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_content_worldgen.cpp#L662) |
| <code>RegionSettingsRavineDefinition</code> | <code>region_settings_ravine_definition_handle</code> | <code>platform_v1.worldgen_content_transaction.install_lua_api</code> | [<code>src/scripting/lua_platform/lua_platform_content_worldgen.cpp:642</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_content_worldgen.cpp#L642) |
| <code>RegionSettingsRiverDefinition</code> | <code>region_settings_river_definition_handle</code> | <code>platform_v1.worldgen_content_transaction.install_lua_api</code> | [<code>src/scripting/lua_platform/lua_platform_content_worldgen.cpp:690</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_content_worldgen.cpp#L690) |
| <code>RegionSettingsTerrainFurnitureDefinition</code> | <code>region_settings_terrain_furniture_definition_handle</code> | <code>platform_v1.worldgen_content_transaction.install_lua_api</code> | [<code>src/scripting/lua_platform/lua_platform_content_worldgen.cpp:710</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_content_worldgen.cpp#L710) |
| <code>RegionTerrainFurnitureDefinition</code> | <code>region_terrain_furniture_definition_handle</code> | <code>platform_v1.worldgen_content_transaction.install_worldgen_usertypes_biomes_missions</code> | [<code>src/scripting/lua_platform/lua_platform_content_worldgen.cpp:543</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_content_worldgen.cpp#L543) |
| <code>RelicProcgenDefinition</code> | <code>relic_procgen_definition_handle</code> | <code>platform_v1.content_transaction.install_core_content_usertypes_mechanics</code> | [<code>src/scripting/lua_platform/lua_platform_runtime.cpp:89</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_runtime.cpp#L89) |
| <code>RequirementDefinition</code> | <code>requirement_definition_handle</code> | <code>platform_v1.items_content_transaction.install_items_usertypes_recipes_groups</code> | [<code>src/scripting/lua_platform/lua_platform_content_items.cpp:119</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_content_items.cpp#L119) |
| <code>RotatableSymbolDefinition</code> | <code>rotatable_symbol_definition_handle</code> | <code>platform_v1.content_transaction.install_lua_api</code> | [<code>src/scripting/lua_platform/lua_platform_runtime.cpp:332</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_runtime.cpp#L332) |
| <code>ScenarioDefinition</code> | <code>scenario_definition_handle</code> | <code>platform_v1.content_transaction.install_lua_api</code> | [<code>src/scripting/lua_platform/lua_platform_runtime.cpp:291</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_runtime.cpp#L291) |
| <code>ScentTypeDefinition</code> | <code>scent_type_definition_handle</code> | <code>platform_v1.items_content_transaction.install_items_usertypes_recipes_groups</code> | [<code>src/scripting/lua_platform/lua_platform_content_items.cpp:135</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_content_items.cpp#L135) |
| <code>ScoreDefinition</code> | <code>score_definition_handle</code> | <code>platform_v1.presentation_content_transaction.install_lua_api</code> | [<code>src/scripting/lua_platform/lua_platform_content_presentation.cpp:363</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_content_presentation.cpp#L363) |
| <code>ScriptMapgenContext</code> | <code>script_mapgen_context</code> | <code>shared.install_script_mapgen_context_api</code> | [<code>src/scripting/lua_platform/lua_platform_mapgen.cpp:409</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_mapgen.cpp#L409) |
| <code>ShopkeeperDefinition</code> | <code>shopkeeper_definition_handle</code> | <code>platform_v1.content_transaction.install_core_content_usertypes_mechanics</code> | [<code>src/scripting/lua_platform/lua_platform_runtime.cpp:147</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_runtime.cpp#L147) |
| <code>SkillDefinition</code> | <code>skill_definition_handle</code> | <code>platform_v1.items_content_transaction.install_lua_api</code> | [<code>src/scripting/lua_platform/lua_platform_content_items.cpp:255</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_content_items.cpp#L255) |
| <code>SkillDisplayDefinition</code> | <code>skill_display_definition_handle</code> | <code>platform_v1.items_content_transaction.install_lua_api</code> | [<code>src/scripting/lua_platform/lua_platform_content_items.cpp:252</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_content_items.cpp#L252) |
| <code>SnippetCategoryDefinition</code> | <code>snippet_category_definition_handle</code> | <code>platform_v1.presentation_content_transaction.install_lua_api</code> | [<code>src/scripting/lua_platform/lua_platform_content_presentation.cpp:392</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_content_presentation.cpp#L392) |
| <code>SoundEffectDefinition</code> | <code>sound_effect_definition_handle</code> | <code>platform_v1.presentation_content_transaction.install_lua_api</code> | [<code>src/scripting/lua_platform/lua_platform_content_presentation.cpp:401</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_content_presentation.cpp#L401) |
| <code>SpeciesDefinition</code> | <code>species_definition_handle</code> | <code>platform_v1.creatures_content_transaction.install_creatures_usertypes_monsters_mutations</code> | [<code>src/scripting/lua_platform/lua_platform_content_creatures.cpp:83</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_content_creatures.cpp#L83) |
| <code>SpeechPoolDefinition</code> | <code>speech_pool_definition_handle</code> | <code>platform_v1.presentation_content_transaction.install_lua_api</code> | [<code>src/scripting/lua_platform/lua_platform_content_presentation.cpp:373</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_content_presentation.cpp#L373) |
| <code>SpeedDescriptionDefinition</code> | <code>speed_description_definition_handle</code> | <code>platform_v1.content_transaction.install_lua_api</code> | [<code>src/scripting/lua_platform/lua_platform_runtime.cpp:306</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_runtime.cpp#L306) |
| <code>SpellDefinition</code> | <code>spell_definition_handle</code> | <code>platform_v1.character_content_transaction.install_character_usertypes_abilities</code> | [<code>src/scripting/lua_platform/lua_platform_content_character.cpp:92</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_content_character.cpp#L92) |
| <code>StartLocationDefinition</code> | <code>start_location_definition_handle</code> | <code>platform_v1.content_transaction.install_core_content_usertypes_mechanics</code> | [<code>src/scripting/lua_platform/lua_platform_runtime.cpp:65</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_runtime.cpp#L65) |
| <code>StaticDialogueAction</code> | <code>loader_detail::static_dialogue_action</code> | <code>platform_v1.initialize_state</code> | [<code>src/scripting/lua_platform/lua_platform_loader.cpp:233</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_loader.cpp#L233) |
| <code>StaticDialoguePredicate</code> | <code>loader_detail::static_dialogue_predicate</code> | <code>platform_v1.initialize_state</code> | [<code>src/scripting/lua_platform/lua_platform_loader.cpp:231</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_loader.cpp#L231) |
| <code>SubBodyPartDefinition</code> | <code>sub_body_part_definition_handle</code> | <code>platform_v1.creatures_content_transaction.install_lua_api</code> | [<code>src/scripting/lua_platform/lua_platform_content_creatures.cpp:201</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_content_creatures.cpp#L201) |
| <code>TechniqueDefinition</code> | <code>technique_definition_handle</code> | <code>platform_v1.character_content_transaction.install_character_usertypes_abilities</code> | [<code>src/scripting/lua_platform/lua_platform_content_character.cpp:132</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_content_character.cpp#L132) |
| <code>TerrainDefinition</code> | <code>terrain_definition_handle</code> | <code>platform_v1.content_transaction.install_core_content_usertypes_mechanics</code> | [<code>src/scripting/lua_platform/lua_platform_runtime.cpp:115</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_runtime.cpp#L115) |
| <code>TerrainTransformDefinition</code> | <code>terrain_transform_definition_handle</code> | <code>platform_v1.content_transaction.install_lua_api</code> | [<code>src/scripting/lua_platform/lua_platform_runtime.cpp:284</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_runtime.cpp#L284) |
| <code>TimeDuration</code> | <code>script_time_duration</code> | <code>shared.install_value_type_api</code> | [<code>src/scripting/lua_platform/lua_platform_bindings_values.cpp:673</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_bindings_values.cpp#L673) |
| <code>TimePoint</code> | <code>script_time_point</code> | <code>shared.install_value_type_api</code> | [<code>src/scripting/lua_platform/lua_platform_bindings_values.cpp:691</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_bindings_values.cpp#L691) |
| <code>ToolQualityDefinition</code> | <code>tool_quality_definition_handle</code> | <code>platform_v1.items_content_transaction.install_lua_api</code> | [<code>src/scripting/lua_platform/lua_platform_content_items.cpp:248</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_content_items.cpp#L248) |
| <code>TradeQuoteToken</code> | <code>trade_quote_token</code> | <code>shared.install_trade_api</code> | [<code>src/scripting/lua_platform/lua_platform_trade.cpp:194</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_trade.cpp#L194) |
| <code>TraitGroupDefinition</code> | <code>trait_group_definition_handle</code> | <code>platform_v1.content_transaction.install_core_content_usertypes_mechanics</code> | [<code>src/scripting/lua_platform/lua_platform_runtime.cpp:151</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_runtime.cpp#L151) |
| <code>TrapDefinition</code> | <code>trap_definition_handle</code> | <code>platform_v1.content_transaction.install_core_content_usertypes_mechanics</code> | [<code>src/scripting/lua_platform/lua_platform_runtime.cpp:101</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_runtime.cpp#L101) |
| <code>TripointCoord</code> | <code>script_tripoint_coord</code> | <code>shared.install_coordinate_value_api</code> | [<code>src/scripting/lua_platform/lua_platform_bindings_coords.cpp:532</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_bindings_coords.cpp#L532) |
| <code>UnitValue</code> | <code>script_unit_value</code> | <code>shared.install_value_type_api</code> | [<code>src/scripting/lua_platform/lua_platform_bindings_values.cpp:653</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_bindings_values.cpp#L653) |
| <code>VehicleColorPaletteDefinition</code> | <code>vehicle_color_palette_definition_handle</code> | <code>platform_v1.content_transaction.install_lua_api</code> | [<code>src/scripting/lua_platform/lua_platform_runtime.cpp:296</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_runtime.cpp#L296) |
| <code>VehicleDefinition</code> | <code>vehicle_handle</code> | <code>platform_v1.world_content_transaction.install_lua_api</code> | [<code>src/scripting/lua_platform/lua_platform_world_content.cpp:41</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_world_content.cpp#L41) |
| <code>VehicleGroupDefinition</code> | <code>vehicle_group_definition_handle</code> | <code>platform_v1.content_transaction.install_core_content_usertypes_mechanics</code> | [<code>src/scripting/lua_platform/lua_platform_runtime.cpp:39</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_runtime.cpp#L39) |
| <code>VehiclePartCategoryDefinition</code> | <code>vehicle_part_category_definition_handle</code> | <code>platform_v1.content_transaction.install_lua_api</code> | [<code>src/scripting/lua_platform/lua_platform_runtime.cpp:328</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_runtime.cpp#L328) |
| <code>VehiclePartDefinition</code> | <code>vpart_handle</code> | <code>platform_v1.world_content_transaction.install_lua_api</code> | [<code>src/scripting/lua_platform/lua_platform_world_content.cpp:39</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_world_content.cpp#L39) |
| <code>VehiclePartLocationDefinition</code> | <code>vehicle_part_location_definition_handle</code> | <code>platform_v1.content_transaction.install_lua_api</code> | [<code>src/scripting/lua_platform/lua_platform_runtime.cpp:320</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_runtime.cpp#L320) |
| <code>VehiclePlacementDefinition</code> | <code>vehicle_placement_definition_handle</code> | <code>platform_v1.content_transaction.install_core_content_usertypes_mechanics</code> | [<code>src/scripting/lua_platform/lua_platform_runtime.cpp:42</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_runtime.cpp#L42) |
| <code>VehicleSpawnDefinition</code> | <code>vehicle_spawn_definition_handle</code> | <code>platform_v1.content_transaction.install_core_content_usertypes_mechanics</code> | [<code>src/scripting/lua_platform/lua_platform_runtime.cpp:46</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_runtime.cpp#L46) |
| <code>VitaminDefinition</code> | <code>vitamin_definition_handle</code> | <code>platform_v1.items_content_transaction.install_lua_api</code> | [<code>src/scripting/lua_platform/lua_platform_content_items.cpp:266</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_content_items.cpp#L266) |
| <code>WeakpointSetDefinition</code> | <code>weakpoint_set_definition_handle</code> | <code>platform_v1.creatures_content_transaction.install_lua_api</code> | [<code>src/scripting/lua_platform/lua_platform_content_creatures.cpp:185</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_content_creatures.cpp#L185) |
| <code>WeaponCategoryDefinition</code> | <code>weapon_category_definition_handle</code> | <code>platform_v1.items_content_transaction.install_lua_api</code> | [<code>src/scripting/lua_platform/lua_platform_content_items.cpp:315</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_content_items.cpp#L315) |
| <code>WeatherGeneratorDefinition</code> | <code>weather_generator_definition_handle</code> | <code>platform_v1.content_transaction.install_core_content_usertypes_mechanics</code> | [<code>src/scripting/lua_platform/lua_platform_runtime.cpp:141</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_runtime.cpp#L141) |
| <code>WeatherTypeDefinition</code> | <code>weather_type_definition_handle</code> | <code>platform_v1.content_transaction.install_core_content_usertypes_mechanics</code> | [<code>src/scripting/lua_platform/lua_platform_runtime.cpp:74</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_runtime.cpp#L74) |
| <code>WidgetDefinition</code> | <code>widget_definition_handle</code> | <code>platform_v1.character_content_transaction.install_lua_api</code> | [<code>src/scripting/lua_platform/lua_platform_content_character.cpp:252</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_content_character.cpp#L252) |
| <code>WoundDefinition</code> | <code>wound_type_definition_handle</code> | <code>platform_v1.creatures_content_transaction.install_lua_api</code> | [<code>src/scripting/lua_platform/lua_platform_content_creatures.cpp:208</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_content_creatures.cpp#L208) |
| <code>WoundFixDefinition</code> | <code>wound_fix_definition_handle</code> | <code>platform_v1.creatures_content_transaction.install_creatures_usertypes_monsters_mutations</code> | [<code>src/scripting/lua_platform/lua_platform_content_creatures.cpp:26</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_content_creatures.cpp#L26) |
| <code>ZoneToken</code> | <code>script_zone_token</code> | <code>shared.install_zone_api</code> | [<code>src/scripting/lua_platform/lua_platform_zones.cpp:271</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_zones.cpp#L271) |
| <code>ZoneTypeDefinition</code> | <code>zone_type_definition_handle</code> | <code>platform_v1.presentation_content_transaction.install_lua_api</code> | [<code>src/scripting/lua_platform/lua_platform_content_presentation.cpp:370</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_content_presentation.cpp#L370) |

</details>

## Core Types

### `CcbPlatformV1` {#ccbplatformv1}

<!-- ccb-lua-class:CcbPlatformV1 -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:22373</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L22373)

Data structure for ccb platform v1.

**Fields (10):**

| Field | Type | Description |
| --- | --- | --- |
| <code>platform_version</code> | <code>1</code> | Configuration field for platform version. |
| <code>ModDefinition</code> | <code>fun(options: ModDefinitionOptions): ModDefinition</code> | Callback function for mod definition. |
| <code>content</code> | [<code>CcbPlatformContent</code>](content.md#ccbplatformcontent) | Configuration field for content. |
| <code>runtime</code> | [<code>CcbPlatformRuntime</code>](runtime-and-events.md#ccbplatformruntime) | Configuration field for runtime. |
| <code>_hooks_native</code> | [<code>CcbHooksNative</code>](runtime-and-events.md#ccbhooksnative) | Configuration field for hooks native. |
| <code>dialogue</code> | [<code>CcbPlatformDialogueApi</code>](dialogue.md#ccbplatformdialogueapi) | Configuration field for dialogue. |
| <code>state</code> | [<code>CcbPlatformState</code>](state-tasks-presentation.md#ccbplatformstate) | Configuration field for state. |
| <code>tasks</code> | [<code>CcbPlatformTasks</code>](state-tasks-presentation.md#ccbplatformtasks) | Configuration field for tasks. |
| <code>presentation</code> | [<code>CcbPlatformPresentation</code>](state-tasks-presentation.md#ccbplatformpresentation) | Configuration field for presentation. |
| <code>services</code> | [<code>CcbPlatformServices</code>](services.md#ccbplatformservices) | Configuration field for services. |

### `ModDefinition` {#moddefinition}

<!-- ccb-lua-class:ModDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:1076</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L1076)

Data structure for mod definition.

**Fields (19):**

| Field | Type | Description |
| --- | --- | --- |
| <code>data_path</code> | <code>string</code> | String or ID for data path. |
| <code>load_with_data</code> | <code>boolean</code> | Boolean flag for load with data. |
| <code>ordered_data_files</code> | <code>boolean</code> | Boolean flag for ordered data files. |
| <code>id</code> | <code>string</code> | String or ID for id. |
| <code>name</code> | <code>string</code> | String or ID for name. |
| <code>version</code> | <code>string</code> | String or ID for version. |
| <code>entry</code> | <code>string</code> | String or ID for entry. |
| <code>dependencies</code> | <code>string[]</code> | Array list for dependencies. |
| <code>authors</code> | <code>string[]</code> | Array list for authors. |
| <code>description</code> | <code>string</code> | String or ID for description. |
| <code>category</code> | <code>string</code> | String or ID for category. |
| <code>core</code> | <code>boolean</code> | Boolean flag for core. |
| <code>conflicts</code> | <code>string[]</code> | Array list for conflicts. |
| <code>maintainers</code> | <code>string[]</code> | Array list for maintainers. |
| <code>loading_images</code> | <code>string[]</code> | Array list for loading images. |
| <code>disable_other_loading_screens</code> | <code>boolean</code> | Boolean flag for disable other loading screens. |
| <code>obsolete</code> | <code>boolean</code> | Boolean flag for obsolete. |
| <code>world_options</code> | <code>table&lt;string, boolean&#124;number&#124;string&gt;</code> | Mapping table for world options. |
| <code>interaction_world_options</code> | <code>table&lt;string, table&lt;string, boolean&#124;number&#124;string&gt;&gt;</code> | Mapping table for interaction world options. |

### `ModDefinitionOptions` {#moddefinitionoptions}

<!-- ccb-lua-class:ModDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:1055</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L1055)

Data structure for mod definition options.

**Fields (19):**

| Field | Type | Description |
| --- | --- | --- |
| <code>data_path?</code> | <code>string</code> | Native and ordered content directory relative to the Mod root. The entry and its modules resolve from the Mod root. |
| <code>id?</code> | <code>string</code> | Stable 1-256-byte Mod id without `#`; defaults to the root directory name when omitted. |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | 1-512-byte display name; defaults to the resolved Mod id. |
| <code>version?</code> | <code>string</code> | 1-128-byte author-defined Mod version. |
| <code>entry?</code> | <code>string</code> | Root-relative entry path of at most 4096 bytes; defaults to main.lua. A Mod declaring static data files or world options can omit main.lua. |
| <code>load_with_data?</code> | <code>boolean</code> | Execute the static entry in native Mod and companion order during world loading. |
| <code>ordered_data_files?</code> | <code>boolean</code> | Load .data.lua static definition files among JSON files under the Mod's data directory and active companion directories. The regular entry keeps its usual phase. |
| <code>dependencies?</code> | <code>string[]</code> | Dense one-based array of at most 256 unique stable Mod ids loaded before this Mod. |
| <code>authors?</code> | <code>string[]</code> | Dense one-based array of unique author names. |
| <code>description?</code> | <code>string&#124;LocalizedText</code> | Player-facing Mod description of at most 4096 bytes. |
| <code>category?</code> | <code>string</code> | Existing Mod-list category id. |
| <code>core?</code> | <code>boolean</code> | Whether this is a core Mod. |
| <code>conflicts?</code> | <code>string[]</code> | Stable Mod IDs incompatible with this Mod. |
| <code>maintainers?</code> | <code>string[]</code> | Maintainer names. |
| <code>loading_images?</code> | <code>string[]</code> | Loading image filenames relative to the Mod tree. |
| <code>disable_other_loading_screens?</code> | <code>boolean</code> | Use this Mod's loading images in place of other loading screens. |
| <code>obsolete?</code> | <code>boolean</code> | Keep the Mod available to existing saves only. |
| <code>world_options?</code> | <code>table&lt;string, boolean&#124;number&#124;string&gt;</code> | World or external options applied after this Mod's JSON and before the next Mod. Later Mod and interaction overrides retain priority. |
| <code>interaction_world_options?</code> | <code>table&lt;string, table&lt;string, boolean&#124;number&#124;string&gt;&gt;</code> | Options keyed by active companion Mod id; applied after the JSON for that companion in native interaction order. |

### `CcbResult` {#ccbresult}

<!-- ccb-lua-class:CcbResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:10</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L10)

Data structure for ccb result.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>ok</code> | <code>boolean</code> | True only when `value` is present. |
| <code>value?</code> | <code>any</code> | Detached value returned by the Platform operation. |
| <code>error?</code> | [<code>CcbPlatformResultError</code>](#ccbplatformresulterror) | Present when the exact handle or value was rejected. |

### `CcbPlatformResultError` {#ccbplatformresulterror}

<!-- ccb-lua-class:CcbPlatformResultError -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:6</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6)

Data structure for ccb platform result error.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>code</code> | <code>string</code> | Stable fail-closed error code. |
| <code>message</code> | <code>string</code> | Human-readable diagnostic. |

### `GameHandle` {#gamehandle}

<!-- ccb-lua-class:GameHandle -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:500</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L500)

Data structure for game handle.

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>kind</code> | <code>&#x27;creature&#x27;&#124;&#x27;item&#x27;&#124;&#x27;vehicle&#x27;&#124;&#x27;vehicle_part&#x27;&#124;&#x27;camp&#x27;&#124;&#x27;computer&#x27;&#124;&#x27;none&#x27;</code> | Broad native storage kind. |
| <code>subtype</code> | <code>&#x27;avatar&#x27;&#124;&#x27;character&#x27;&#124;&#x27;npc&#x27;&#124;&#x27;monster&#x27;&#124;&#x27;creature&#x27;&#124;&#x27;item&#x27;&#124;&#x27;vehicle&#x27;&#124;&#x27;vehicle_part&#x27;&#124;&#x27;camp&#x27;&#124;&#x27;computer&#x27;</code> | Diagnostic subtype hint; exact domain APIs validate the live subtype again. |
| <code>locator</code> | <code>fun(self: GameHandle): table&lt;string, any&gt;</code> | Bounded locator copied from native identity data. |
| <code>identity_generation</code> | <code>integer</code> | Native identity generation; changes when the referenced object is replaced, relocated, unloaded, or retired. |
| <code>is_valid</code> | <code>fun(self: GameHandle): boolean</code> | False after owner/runtime/world/entity invalidation. |
| <code>status</code> | <code>fun(self: GameHandle): CcbResult</code> | Typed status with a fail-closed error when stale, dead, or destroyed. |

### `ccb.services.handles` {#ccbhandlesapi}

<!-- ccb-lua-class:CcbHandlesApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:1049</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L1049)

Data structure for ccb handles api.

**Functions & Methods (1):**

<!-- ccb-lua-function:CcbHandlesApi.avatar -->
#### `ccb.services.handles.avatar()` {#ccbhandlesapi-avatar}

Perform the avatar operation on `CcbHandlesApi`.

- **Parameters**
    - None
- **Returns**
    - [<code>GameHandle</code>](#gamehandle)
- **Example** (Get the player handle and check validity first)

  ```lua
  local ccb = require("ccb")
  -- Fetch the player's live handle and always verify :is_valid() first
  local avatar = ccb.services.handles.avatar()
  if not avatar:is_valid() then
      return
  end
  ```

### `GameId` {#gameid}

<!-- ccb-lua-class:GameId -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:17</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17)

Data structure for game id.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>kind</code> | <code>string</code> | Native typed-id kind. |
| <code>value</code> | <code>string</code> | Stable string id. |
| <code>is_null</code> | <code>fun(self: GameId): boolean</code> | Callback function for is null. |
| <code>is_valid</code> | <code>fun(self: GameId): boolean</code> | Callback function for is valid. |

**Operators:** <code>eq(GameId): boolean</code>

### `GameEnum` {#gameenum}

<!-- ccb-lua-class:GameEnum -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:24</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L24)

Data structure for game enum.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>kind</code> | <code>string</code> | Native enum kind. |
| <code>name</code> | <code>string</code> | Stable enum name. |
| <code>ordinal</code> | <code>integer</code> | Native enum ordinal. |

**Operators:** <code>eq(GameEnum): boolean</code>

### `PointCoord` {#pointcoord}

<!-- ccb-lua-class:PointCoord -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:30</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L30)

Data structure for point coord.

**Fields (17):**

| Field | Type | Description |
| --- | --- | --- |
| <code>origin</code> | <code>string</code> | Coordinate origin tag. |
| <code>scale</code> | <code>string</code> | Coordinate scale tag. |
| <code>type</code> | <code>string</code> | Native coordinate type. |
| <code>x</code> | <code>integer</code> | Integer value for x. |
| <code>y</code> | <code>integer</code> | Integer value for y. |
| <code>add</code> | <code>fun(self: PointCoord, other: PointCoord): PointCoord</code> | Callback function for add. |
| <code>subtract</code> | <code>fun(self: PointCoord, other: PointCoord): PointCoord</code> | Callback function for subtract. |
| <code>scale_by</code> | <code>fun(self: PointCoord, factor: integer): PointCoord</code> | Callback function for scale by. |
| <code>compare</code> | <code>fun(self: PointCoord, other: PointCoord): integer</code> | Callback function for compare. |
| <code>square_distance</code> | <code>fun(self: PointCoord, other: PointCoord): integer</code> | Callback function for square distance. |
| <code>game_distance</code> | <code>fun(self: PointCoord, other: PointCoord): integer</code> | Uses the game's square/trigonometric distance setting, retaining native float rounding and integer truncation; wide axes do not overflow native ints. |
| <code>manhattan_distance</code> | <code>fun(self: PointCoord, other: PointCoord): integer</code> | Callback function for manhattan distance. |
| <code>euclidean_distance</code> | <code>fun(self: PointCoord, other: PointCoord): number</code> | Callback function for euclidean distance. |
| <code>project_to</code> | <code>fun(self: PointCoord, scale: string): PointCoord</code> | Callback function for project to. |
| <code>project_remain</code> | <code>fun(self: PointCoord, scale: string): PointCoord</code> | Callback function for project remain. |
| <code>project_combine</code> | <code>fun(self: PointCoord, remainder: PointCoord): PointCoord</code> | Callback function for project combine. |
| <code>to</code> | <code>fun(self: PointCoord, scale: string): PointCoord</code> | Callback function for to. |

**Operators:** <code>add(PointCoord): PointCoord</code>, <code>sub(PointCoord): PointCoord</code>, <code>mul(integer): PointCoord</code>, <code>unm: PointCoord</code>, <code>eq(PointCoord): boolean</code>

### `TripointCoord` {#tripointcoord}

<!-- ccb-lua-class:TripointCoord -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:55</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L55) · **Inherits:** [<code>PointCoord</code>](#pointcoord)

Data structure for tripoint coord.

**Fields (11):**

| Field | Type | Description |
| --- | --- | --- |
| <code>game_distance</code> | <code>fun(self: TripointCoord, other: TripointCoord): integer</code> | Callback function for game distance. |
| <code>z</code> | <code>integer</code> | Integer value for z. |
| <code>xy</code> | <code>fun(self: TripointCoord): PointCoord</code> | Callback function for xy. |
| <code>add</code> | <code>fun(self: TripointCoord, other: TripointCoord): TripointCoord</code> | Callback function for add. |
| <code>subtract</code> | <code>fun(self: TripointCoord, other: TripointCoord): TripointCoord</code> | Callback function for subtract. |
| <code>mirror_around</code> | <code>fun(self: TripointCoord, center: TripointCoord): TripointCoord</code> | Reflects self around center (2 * center - self), retaining matching origin and scale. Uses wide intermediates; rejects mixed coordinate frames and out-of-range final axes. |
| <code>scale_by</code> | <code>fun(self: TripointCoord, factor: integer): TripointCoord</code> | Callback function for scale by. |
| <code>project_to</code> | <code>fun(self: TripointCoord, scale: string): TripointCoord</code> | Callback function for project to. |
| <code>project_remain</code> | <code>fun(self: TripointCoord, scale: string): TripointCoord</code> | Callback function for project remain. |
| <code>project_combine</code> | <code>fun(self: TripointCoord, remainder: TripointCoord): TripointCoord</code> | Callback function for project combine. |
| <code>to</code> | <code>fun(self: TripointCoord, scale: string): TripointCoord</code> | Callback function for to. |

### `TimeDuration` {#timeduration}

<!-- ccb-lua-class:TimeDuration -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:324</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L324)

Data structure for time duration.

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>turns</code> | <code>integer</code> | Integer value for turns. |
| <code>value</code> | <code>fun(self: TimeDuration, unit: string): number</code> | Callback function for value. |
| <code>display</code> | <code>fun(self: TimeDuration): string</code> | Callback function for display. |
| <code>compare</code> | <code>fun(self: TimeDuration, other: TimeDuration): integer</code> | Callback function for compare. |
| <code>scale</code> | <code>fun(self: TimeDuration, factor: number): TimeDuration</code> | Callback function for scale. |
| <code>divide</code> | <code>fun(self: TimeDuration, divisor: number): TimeDuration</code> | Callback function for divide. |

**Operators:** <code>add(TimeDuration): TimeDuration</code>, <code>sub(TimeDuration): TimeDuration</code>, <code>mul(number): TimeDuration</code>, <code>div(number): TimeDuration</code>, <code>unm: TimeDuration</code>, <code>eq(TimeDuration): boolean</code>

### `TimePoint` {#timepoint}

<!-- ccb-lua-class:TimePoint -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:338</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L338)

Data structure for time point.

**Fields (14):**

| Field | Type | Description |
| --- | --- | --- |
| <code>turn</code> | <code>integer</code> | Integer value for turn. |
| <code>display</code> | <code>fun(self: TimePoint): string</code> | Callback function for display. |
| <code>compare</code> | <code>fun(self: TimePoint, other: TimePoint): integer</code> | Callback function for compare. |
| <code>hour_of_day</code> | <code>fun(self: TimePoint): integer</code> | Callback function for hour of day. |
| <code>minute_of_hour</code> | <code>fun(self: TimePoint): integer</code> | Callback function for minute of hour. |
| <code>second_of_minute</code> | <code>fun(self: TimePoint): integer</code> | Callback function for second of minute. |
| <code>season</code> | <code>fun(self: TimePoint): string</code> | Callback function for season. |
| <code>moon_phase</code> | <code>fun(self: TimePoint): string</code> | Callback function for moon phase. |
| <code>sunrise</code> | <code>fun(self: TimePoint): TimePoint</code> | Callback function for sunrise. |
| <code>sunset</code> | <code>fun(self: TimePoint): TimePoint</code> | Callback function for sunset. |
| <code>is_dawn</code> | <code>fun(self: TimePoint): boolean</code> | Callback function for is dawn. |
| <code>is_day</code> | <code>fun(self: TimePoint): boolean</code> | Callback function for is day. |
| <code>is_dusk</code> | <code>fun(self: TimePoint): boolean</code> | Callback function for is dusk. |
| <code>is_night</code> | <code>fun(self: TimePoint): boolean</code> | Callback function for is night. |

**Operators:** <code>add(TimeDuration): TimePoint</code>, <code>sub(TimePoint|TimeDuration): TimeDuration|TimePoint</code>, <code>eq(TimePoint): boolean</code>

### `UnitValue` {#unitvalue}

<!-- ccb-lua-class:UnitValue -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:412</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L412)

Data structure for unit value.

**Fields (8):**

| Field | Type | Description |
| --- | --- | --- |
| <code>kind</code> | <code>string</code> | Native unit kind. |
| <code>value</code> | <code>fun(self: UnitValue, unit: string): number</code> | Callback function for value. |
| <code>canonical_unit</code> | <code>string</code> | String or ID for canonical unit. |
| <code>is_integral</code> | <code>fun(self: UnitValue): boolean</code> | Callback function for is integral. |
| <code>add</code> | <code>fun(self: UnitValue, other: UnitValue): UnitValue</code> | Callback function for add. |
| <code>subtract</code> | <code>fun(self: UnitValue, other: UnitValue): UnitValue</code> | Callback function for subtract. |
| <code>scale</code> | <code>fun(self: UnitValue, factor: number): UnitValue</code> | Callback function for scale. |
| <code>compare</code> | <code>fun(self: UnitValue, other: UnitValue): integer</code> | Callback function for compare. |

**Operators:** <code>add(UnitValue): UnitValue</code>, <code>sub(UnitValue): UnitValue</code>, <code>eq(UnitValue): boolean</code>

### `LocalizedText` {#localizedtext}

<!-- ccb-lua-class:LocalizedText -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:1112</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L1112)

Immutable deferred translation value for native text fields declared to accept it. Each field declaration determines whether plural text is accepted. Plain strings retain that field's existing behavior.

### `NullValue` {#nullvalue}

<!-- ccb-lua-class:NullValue -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:19083</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19083)

Explicit present empty value. Unlike nil it occupies a table/state key. Compare with services.types.null; tostring yields the empty string.

### `CcbPlatformAbsoluteMapSquarePayload` {#ccbplatformabsolutemapsquarepayload}

<!-- ccb-lua-class:CcbPlatformAbsoluteMapSquarePayload -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:1104</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L1104)

Data structure for ccb platform absolute map square payload.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>coordinate_space</code> | <code>&#x27;abs_ms&#x27;</code> | Literal native space tag. |
| <code>x</code> | <code>integer</code> | Absolute map-square x coordinate. |
| <code>y</code> | <code>integer</code> | Absolute map-square y coordinate. |
| <code>z</code> | <code>integer</code> | Absolute map-square z coordinate. |

### `CcbPlatformBubbleMapSquarePayload` {#ccbplatformbubblemapsquarepayload}

<!-- ccb-lua-class:CcbPlatformBubbleMapSquarePayload -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:1098</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L1098)

Data structure for ccb platform bubble map square payload.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>coordinate_space</code> | <code>&#x27;bub_ms&#x27;</code> | Literal native space tag. |
| <code>x</code> | <code>integer</code> | Bubble map-square x coordinate. |
| <code>y</code> | <code>integer</code> | Bubble map-square y coordinate. |
| <code>z</code> | <code>integer</code> | Bubble map-square z coordinate. |
