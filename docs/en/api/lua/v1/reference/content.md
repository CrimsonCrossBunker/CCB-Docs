---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: api.lua.v1.reference.content
title: Content Definitions and Builders (ccb.content)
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
translation_source_fingerprint: e7d61eec811d590a6570d091811b142993c541e6d594561b2ec0c090993d1fc2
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/api/lua/v1/reference/content/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/reference/content/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/api/lua/v1/reference/content/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/reference/content/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: data/lua/reference/ccb_platform_api_v1.json
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/reference/ccb_platform_api_v1.json
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28api.lua.v1.reference.content%29%3A+&body=Document+ID%3A+api.lua.v1.reference.content%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Content Definitions and Builders (ccb.content)

> Generated from CCB Lua Platform v1 contracts and LuaLS declarations; do not edit by hand.
> Verified commit: `190733344837853438b0954ab27d54926f060802` · [Mod API Dictionary](../index.md) · [Cheatsheet](../cheatsheet.md) · [Hooks & Events Dictionary](../hooks-reference.md) · [Platform Overview](../overview.md) · [Complete Class, Function & A–Z Index](class-index.md)
> **Companion tutorials:** [Declarative Content (.data.lua)](../../../../mods/content-data-lua.md) · [Dialogue & Mapgen](../../../../mods/dialogue-and-mapgen.md)

<!-- ccb-lua-api-v1-summary: total_classes=1494 total_functions=2098 volume_classes=340 volume_functions=1010 -->
**Machine source:** `data/lua/reference/ccb_platform_api_v1.json`, `data/lua/types/ccb_platform_v1.d.lua`

**Contract summary:** 1494 classes, 2098 functions, 55 type aliases, 183 native export roots (411 registration files); this volume covers 340 classes and 1010 functions.

**Dictionary Volumes:** [Entrypoint and Core Types](entrypoint-and-core.md) · **Content Definitions and Builders (ccb.content)** · [Runtime and Event Payloads (ccb.runtime)](runtime-and-events.md) · [Domain Services (ccb.services)](services.md) · [NPC Dialogue System (ccb.dialogue)](dialogue.md) · [State, Tasks, and Presentation](state-tasks-presentation.md) · [Complete Class, Function & A–Z Index](class-index.md)

`ccb.content` runs during the static data phase (`*.data.lua` or `load_with_data`) to define, patch, or upsert game content, alongside procedural mapgen builders `ScriptMapgenContext` and `MapgenPatch`.

## Quick Lookup Summary

| Group | Methods | Purpose | Representative APIs |
| --- | --- | --- | --- |
| Constructors and Builders | 159 | Transactional builders used in main.lua (chainable objects) | <code>Achievement</code>, <code>ActivityType</code>, <code>AddictionType</code>, <code>AmmoEffect</code>, <code>AmmunitionType</code> |
| define_* Definition APIs | 70 | Ordered static definitions for *.data.lua files | <code>define_achievement</code>, <code>define_addiction_type</code>, <code>define_ammunition_type</code>, <code>define_ascii_art</code>, <code>define_camp_migration</code> |
| edit_* Patch APIs | 121 | Non-destructive patchers for existing content definitions | <code>edit_activity_type</code>, <code>edit_addiction_type</code>, <code>edit_ammo_effect</code>, <code>edit_ammunition_type</code>, <code>edit_anatomy</code> |
| upsert_* Upsert APIs | 10 | Insert-or-update definition helpers | <code>upsert_ammunition_type</code>, <code>upsert_construction_group</code>, <code>upsert_effect_type</code>, <code>upsert_emission</code>, <code>upsert_enchantment</code> |
| Other Helpers and Operations | 22 | i18n text helpers, mapgen patches, and generic registration | <code>add</code>, <code>add_nested_mapgen</code>, <code>add_update_mapgen</code>, <code>append_speech_pool</code>, <code>bind_monster_death</code> |

## Types and API Reference

### CcbPlatformContent

<!-- ccb-lua-class:CcbPlatformContent -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:7148</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7148)

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>widget_conditions</code> | <code>StaticWidgetConditions</code> | Only available while loading ordered data. |
| <code>dialogue_predicates</code> | <code>StaticDialoguePredicates</code> | Only available while loading ordered data. |
| <code>dialogue_actions</code> | <code>StaticDialogueActions</code> | Only available while loading ordered data. |

#### Constructors and Builders (159)

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:CcbPlatformContent.Achievement --><code>CcbPlatformContent.Achievement(options)</code> | <code>options</code>: <code>AchievementDefinitionOptions</code> | <code>AchievementDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.ActivityType --><code>CcbPlatformContent.ActivityType(options)</code> | <code>options</code>: <code>ActivityTypeDefinitionOptions</code> | <code>ActivityTypeDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.AddictionType --><code>CcbPlatformContent.AddictionType(options)</code> | <code>options</code>: <code>AddictionTypeDefinitionOptions</code> | <code>AddictionTypeDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.AmmoEffect --><code>CcbPlatformContent.AmmoEffect(options)</code> | <code>options</code>: <code>AmmoEffectDefinitionOptions</code> | <code>AmmoEffectDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.AmmunitionType --><code>CcbPlatformContent.AmmunitionType(options)</code> | <code>options</code>: <code>AmmunitionTypeDefinitionOptions</code> | <code>AmmunitionTypeDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.Anatomy --><code>CcbPlatformContent.Anatomy(options)</code> | <code>options</code>: <code>AnatomyDefinitionOptions</code> | <code>AnatomyDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.AsciiArt --><code>CcbPlatformContent.AsciiArt(options)</code> | <code>options</code>: <code>AsciiArtDefinitionOptions</code> | <code>AsciiArtDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.AttackVector --><code>CcbPlatformContent.AttackVector(options)</code> | <code>options</code>: <code>AttackVectorDefinitionOptions</code> | <code>AttackVectorDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.BashDamageProfile --><code>CcbPlatformContent.BashDamageProfile(options)</code> | <code>options</code>: <code>BashDamageProfileDefinitionOptions</code> | <code>BashDamageProfileDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.Behavior --><code>CcbPlatformContent.Behavior(options)</code> | <code>options</code>: <code>BehaviorDefinitionOptions</code> | <code>BehaviorDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.Bionic --><code>CcbPlatformContent.Bionic(options)</code> | <code>options</code>: <code>BionicDefinitionOptions</code> | <code>BionicDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.Blacklist --><code>CcbPlatformContent.Blacklist(options)</code> | <code>options</code>: <code>BlacklistDefinitionOptions</code> | <code>BlacklistDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.BodyGraph --><code>CcbPlatformContent.BodyGraph(options)</code> | <code>options</code>: <code>BodyGraphDefinitionOptions</code> | <code>BodyGraphDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.BodyPart --><code>CcbPlatformContent.BodyPart(options)</code> | <code>options</code>: <code>BodyPartDefinitionOptions</code> | <code>BodyPartDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.ButcheryRequirement --><code>CcbPlatformContent.ButcheryRequirement(options)</code> | <code>options</code>: <code>ButcheryRequirementDefinitionOptions</code> | <code>ButcheryRequirementDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.CharacterModifier --><code>CcbPlatformContent.CharacterModifier(options)</code> | <code>options</code>: <code>CharacterModifierDefinitionOptions</code> | <code>CharacterModifierDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.City --><code>CcbPlatformContent.City(options)</code> | <code>options</code>: <code>CityDefinitionOptions</code> | <code>CityDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.CityBuilding --><code>CcbPlatformContent.CityBuilding(options)</code> | <code>options</code>: <code>CcbLuaValue</code> | <code>any</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.ClimbingAid --><code>CcbPlatformContent.ClimbingAid(options)</code> | <code>options</code>: <code>ClimbingAidDefinitionOptions</code> | <code>ClimbingAidDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.ClothingMod --><code>CcbPlatformContent.ClothingMod(options)</code> | <code>options</code>: <code>ClothingModDefinitionOptions</code> | <code>ClothingModDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.Conduct --><code>CcbPlatformContent.Conduct(options)</code> | <code>options</code>: <code>ConductDefinitionOptions</code> | <code>AchievementDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.ConnectGroup --><code>CcbPlatformContent.ConnectGroup(options)</code> | <code>options</code>: <code>ConnectGroupDefinitionOptions</code> | <code>ConnectGroupDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.Construction --><code>CcbPlatformContent.Construction(options)</code> | <code>options</code>: <code>ConstructionDefinitionOptions</code> | <code>ConstructionDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.ConstructionCategory --><code>CcbPlatformContent.ConstructionCategory(options)</code> | <code>options</code>: <code>ConstructionCategoryDefinitionOptions</code> | <code>ConstructionCategoryDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.ConstructionGroup --><code>CcbPlatformContent.ConstructionGroup(options)</code> | <code>options</code>: <code>ConstructionGroupDefinitionOptions</code> | <code>ConstructionGroupDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.DamageInfoOrder --><code>CcbPlatformContent.DamageInfoOrder(options)</code> | <code>options</code>: <code>DamageInfoOrderDefinitionOptions</code> | <code>DamageInfoOrderDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.DamageType --><code>CcbPlatformContent.DamageType(options)</code> | <code>options</code>: <code>DamageTypeDefinitionOptions</code> | <code>DamageTypeDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.Dimension --><code>CcbPlatformContent.Dimension(options)</code> | <code>options</code>: <code>DimensionDefinitionOptions</code> | <code>DimensionDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.DimensionRegionLayout --><code>CcbPlatformContent.DimensionRegionLayout(options)</code> | <code>options</code>: <code>DimensionRegionLayoutDefinitionOptions</code> | <code>DimensionRegionLayoutDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.DiseaseType --><code>CcbPlatformContent.DiseaseType(options)</code> | <code>options</code>: <code>DiseaseTypeDefinitionOptions</code> | <code>DiseaseTypeDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.Dream --><code>CcbPlatformContent.Dream(options)</code> | <code>options</code>: <code>DreamDefinitionOptions</code> | <code>DreamDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.EffectType --><code>CcbPlatformContent.EffectType(options)</code> | <code>options</code>: <code>EffectTypeDefinitionOptions</code> | <code>EffectTypeDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.Emission --><code>CcbPlatformContent.Emission(options)</code> | <code>options</code>: <code>EmissionDefinitionOptions</code> | <code>EmissionDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.Enchantment --><code>CcbPlatformContent.Enchantment(options)</code> | <code>options</code>: <code>EnchantmentDefinitionOptions</code> | <code>EnchantmentDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.EndScreen --><code>CcbPlatformContent.EndScreen(options)</code> | <code>options</code>: <code>EndScreenDefinitionOptions</code> | <code>EndScreenDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.EventStatistic --><code>CcbPlatformContent.EventStatistic(options)</code> | <code>options</code>: <code>CcbLuaValue</code> | <code>any</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.EventTransformation --><code>CcbPlatformContent.EventTransformation(options)</code> | <code>options</code>: <code>CcbLuaValue</code> | <code>any</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.ExplosionLight --><code>CcbPlatformContent.ExplosionLight(options)</code> | <code>options</code>: <code>ExplosionLightDefinitionOptions</code> | <code>ExplosionLightDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.Faction --><code>CcbPlatformContent.Faction(options)</code> | <code>options</code>: <code>FactionDefinitionOptions</code> | <code>FactionDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.FactionMission --><code>CcbPlatformContent.FactionMission(options)</code> | <code>options</code>: <code>FactionMissionDefinitionOptions</code> | <code>FactionMissionDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.Fault --><code>CcbPlatformContent.Fault(options)</code> | <code>options</code>: <code>FaultDefinitionOptions</code> | <code>FaultDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.FaultFix --><code>CcbPlatformContent.FaultFix(options)</code> | <code>options</code>: <code>FaultFixDefinitionOptions</code> | <code>FaultFixDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.FaultGroup --><code>CcbPlatformContent.FaultGroup(options)</code> | <code>options</code>: <code>FaultGroupDefinitionOptions</code> | <code>FaultGroupDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.FieldType --><code>CcbPlatformContent.FieldType(options)</code> | <code>options</code>: <code>FieldTypeDefinitionOptions</code> | <code>FieldTypeDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.ForestBiomeComponent --><code>CcbPlatformContent.ForestBiomeComponent(options)</code> | <code>options</code>: <code>ForestBiomeComponentDefinitionOptions</code> | <code>ForestBiomeComponentDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.ForestBiomeMapgen --><code>CcbPlatformContent.ForestBiomeMapgen(options)</code> | <code>options</code>: <code>ForestBiomeMapgenDefinitionOptions</code> | <code>ForestBiomeMapgenDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.Furniture --><code>CcbPlatformContent.Furniture(options)</code> | <code>options</code>: <code>FurnitureDefinitionOptions</code> | <code>FurnitureDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.Gate --><code>CcbPlatformContent.Gate(options)</code> | <code>options</code>: <code>GateDefinitionOptions</code> | <code>GateDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.Harvest --><code>CcbPlatformContent.Harvest(options)</code> | <code>options</code>: <code>HarvestDefinitionOptions</code> | <code>HarvestDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.HarvestDropType --><code>CcbPlatformContent.HarvestDropType(options)</code> | <code>options</code>: <code>HarvestDropTypeDefinitionOptions</code> | <code>HarvestDropTypeDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.HelpTopic --><code>CcbPlatformContent.HelpTopic(options)</code> | <code>options</code>: <code>HelpTopicDefinitionOptions</code> | <code>HelpTopicDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.HitRange --><code>CcbPlatformContent.HitRange(options)</code> | <code>options</code>: <code>HitRangeDefinitionOptions</code> | <code>HitRangeDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.Item --><code>CcbPlatformContent.Item(options)</code> | <code>options</code>: <code>ItemDefinitionOptions</code> | <code>ItemDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.ItemAction --><code>CcbPlatformContent.ItemAction(options)</code> | <code>options</code>: <code>ItemActionDefinitionOptions</code> | <code>ItemActionDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.ItemCategory --><code>CcbPlatformContent.ItemCategory(options)</code> | <code>options</code>: <code>ItemCategoryDefinitionOptions</code> | <code>ItemCategoryDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.ItemGroup --><code>CcbPlatformContent.ItemGroup(options)</code> | <code>options</code>: <code>ItemGroupDefinitionOptions</code> | <code>ItemGroupDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.ItemMigration --><code>CcbPlatformContent.ItemMigration(options)</code> | <code>options</code>: <code>ItemMigrationDefinitionOptions</code> | <code>ItemMigrationDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.JsonFlag --><code>CcbPlatformContent.JsonFlag(options)</code> | <code>options</code>: <code>JsonFlagDefinitionOptions</code> | <code>JsonFlagDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.LimbScore --><code>CcbPlatformContent.LimbScore(options)</code> | <code>options</code>: <code>LimbScoreDefinitionOptions</code> | <code>LimbScoreDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.MagicType --><code>CcbPlatformContent.MagicType(options)</code> | <code>options</code>: <code>MagicTypeDefinitionOptions</code> | <code>MagicTypeDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.MapExtra --><code>CcbPlatformContent.MapExtra(options)</code> | <code>options</code>: <code>MapExtraDefinitionOptions</code> | <code>MapExtraDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.MapExtraCollection --><code>CcbPlatformContent.MapExtraCollection(options)</code> | <code>options</code>: <code>MapExtraCollectionDefinitionOptions</code> | <code>MapExtraCollectionDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.MartialArt --><code>CcbPlatformContent.MartialArt(options)</code> | <code>options</code>: <code>MartialArtDefinitionOptions</code> | <code>MartialArtDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.Material --><code>CcbPlatformContent.Material(options)</code> | <code>options</code>: <code>MaterialDefinitionOptions</code> | <code>MaterialDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.Migration --><code>CcbPlatformContent.Migration(options)</code> | <code>options</code>: <code>MigrationDefinitionOptions</code> | <code>MigrationDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.Mission --><code>CcbPlatformContent.Mission(options)</code> | <code>options</code>: <code>MissionDefinitionOptions</code> | <code>MissionDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.Monster --><code>CcbPlatformContent.Monster(options)</code> | <code>options</code>: <code>MonsterDefinitionOptions</code> | <code>MonsterDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.MonsterAdjustment --><code>CcbPlatformContent.MonsterAdjustment(options)</code> | <code>options</code>: <code>MonsterAdjustmentDefinitionOptions</code> | <code>MonsterAdjustmentDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.MonsterAttack --><code>CcbPlatformContent.MonsterAttack(options)</code> | <code>options</code>: <code>MonsterAttackDefinitionOptions</code> | <code>MonsterAttackDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.MonsterFaction --><code>CcbPlatformContent.MonsterFaction(options)</code> | <code>options</code>: <code>MonsterFactionDefinitionOptions</code> | <code>MonsterFactionDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.MonsterFlag --><code>CcbPlatformContent.MonsterFlag(options)</code> | <code>options</code>: <code>MonsterFlagDefinitionOptions</code> | <code>MonsterFlagDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.MonsterGroup --><code>CcbPlatformContent.MonsterGroup(options)</code> | <code>options</code>: <code>MonsterGroupDefinitionOptions</code> | <code>MonsterGroupDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.MoodFace --><code>CcbPlatformContent.MoodFace(options)</code> | <code>options</code>: <code>MoodFaceDefinitionOptions</code> | <code>MoodFaceDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.MoraleType --><code>CcbPlatformContent.MoraleType(options)</code> | <code>options</code>: <code>MoraleTypeDefinitionOptions</code> | <code>MoraleTypeDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.MovementMode --><code>CcbPlatformContent.MovementMode(options)</code> | <code>options</code>: <code>MovementModeDefinitionOptions</code> | <code>MovementModeDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.Mutation --><code>CcbPlatformContent.Mutation(options)</code> | <code>options</code>: <code>MutationDefinitionOptions</code> | <code>MutationDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.MutationCategory --><code>CcbPlatformContent.MutationCategory(options)</code> | <code>options</code>: <code>MutationCategoryDefinitionOptions</code> | <code>MutationCategoryDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.MutationType --><code>CcbPlatformContent.MutationType(options)</code> | <code>options</code>: <code>MutationTypeDefinitionOptions</code> | <code>MutationTypeDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.NamedColor --><code>CcbPlatformContent.NamedColor(options)</code> | <code>options</code>: <code>NamedColorDefinitionOptions</code> | <code>NamedColorDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.NestedRecipeCategory --><code>CcbPlatformContent.NestedRecipeCategory(options)</code> | <code>options</code>: <code>NestedRecipeCategoryDefinitionOptions</code> | <code>NestedRecipeCategoryDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.Npc --><code>CcbPlatformContent.Npc(options)</code> | <code>options</code>: <code>NpcDefinitionOptions</code> | <code>NpcDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.NpcClass --><code>CcbPlatformContent.NpcClass(options)</code> | <code>options</code>: <code>NpcClassDefinitionOptions</code> | <code>NpcClassDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.OmtPlaceholder --><code>CcbPlatformContent.OmtPlaceholder(options)</code> | <code>options</code>: <code>OmtPlaceholderDefinitionOptions</code> | <code>OmtPlaceholderDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.OptionSlider --><code>CcbPlatformContent.OptionSlider(options)</code> | <code>options</code>: <code>OptionSliderDefinitionOptions</code> | <code>OptionSliderDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.OverlayOrder --><code>CcbPlatformContent.OverlayOrder()</code> | none | <code>OverlayOrderDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.OvermapConnection --><code>CcbPlatformContent.OvermapConnection(options)</code> | <code>options</code>: <code>OvermapConnectionDefinitionOptions</code> | <code>OvermapConnectionDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.OvermapLandUseCode --><code>CcbPlatformContent.OvermapLandUseCode(options)</code> | <code>options</code>: <code>OvermapLandUseCodeDefinitionOptions</code> | <code>OvermapLandUseCodeDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.OvermapLocation --><code>CcbPlatformContent.OvermapLocation(options)</code> | <code>options</code>: <code>OvermapLocationDefinitionOptions</code> | <code>OvermapLocationDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.OvermapSpecial --><code>CcbPlatformContent.OvermapSpecial(options)</code> | <code>options</code>: <code>OvermapSpecialDefinitionOptions</code> | <code>OvermapSpecialDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.OvermapTerrain --><code>CcbPlatformContent.OvermapTerrain(options)</code> | <code>options</code>: <code>OvermapTerrainDefinitionOptions</code> | <code>OvermapTerrainDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.OvermapVision --><code>CcbPlatformContent.OvermapVision(options)</code> | <code>options</code>: <code>OvermapVisionDefinitionOptions</code> | <code>OvermapVisionDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.PlantLifecycle --><code>CcbPlatformContent.PlantLifecycle(options)</code> | <code>options</code>: <code>CcbLuaValue</code> | <code>any</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.Playlist --><code>CcbPlatformContent.Playlist(options)</code> | <code>options</code>: <code>PlaylistDefinitionOptions</code> | <code>PlaylistDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.PostProcessGenerator --><code>CcbPlatformContent.PostProcessGenerator(options)</code> | <code>options</code>: <code>CcbLuaValue</code> | <code>any</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.Profession --><code>CcbPlatformContent.Profession(options)</code> | <code>options</code>: <code>ProfessionDefinitionOptions</code> | <code>ProfessionDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.ProfessionGroup --><code>CcbPlatformContent.ProfessionGroup(options)</code> | <code>options</code>: <code>ProfessionGroupDefinitionOptions</code> | <code>ProfessionGroupDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.ProfessionItemBonus --><code>CcbPlatformContent.ProfessionItemBonus(options)</code> | <code>options</code>: <code>CcbLuaValue</code> | <code>any</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.ProfessionItemSubstitution --><code>CcbPlatformContent.ProfessionItemSubstitution(options)</code> | <code>options</code>: <code>CcbLuaValue</code> | <code>any</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.Proficiency --><code>CcbPlatformContent.Proficiency(options)</code> | <code>options</code>: <code>ProficiencyDefinitionOptions</code> | <code>ProficiencyDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.ProficiencyCategory --><code>CcbPlatformContent.ProficiencyCategory(options)</code> | <code>options</code>: <code>ProficiencyCategoryDefinitionOptions</code> | <code>ProficiencyCategoryDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.Recipe --><code>CcbPlatformContent.Recipe(options)</code> | <code>options</code>: <code>RecipeDefinitionOptions</code> | <code>RecipeDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.RecipeCategory --><code>CcbPlatformContent.RecipeCategory(options)</code> | <code>options</code>: <code>RecipeCategoryDefinitionOptions</code> | <code>RecipeCategoryDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.RecipeGroup --><code>CcbPlatformContent.RecipeGroup(options)</code> | <code>options</code>: <code>RecipeGroupDefinitionOptions</code> | <code>RecipeGroupDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.RegionSettings --><code>CcbPlatformContent.RegionSettings(options)</code> | <code>options</code>: <code>RegionSettingsDefinitionOptions</code> | <code>RegionSettingsDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.RegionSettingsCity --><code>CcbPlatformContent.RegionSettingsCity(options)</code> | <code>options</code>: <code>RegionSettingsCityDefinitionOptions</code> | <code>RegionSettingsCityDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.RegionSettingsForest --><code>CcbPlatformContent.RegionSettingsForest(options)</code> | <code>options</code>: <code>RegionSettingsForestDefinitionOptions</code> | <code>RegionSettingsForestDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.RegionSettingsForestMapgen --><code>CcbPlatformContent.RegionSettingsForestMapgen(options)</code> | <code>options</code>: <code>RegionSettingsForestMapgenDefinitionOptions</code> | <code>RegionSettingsForestMapgenDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.RegionSettingsForestTrail --><code>CcbPlatformContent.RegionSettingsForestTrail(options)</code> | <code>options</code>: <code>RegionSettingsForestTrailDefinitionOptions</code> | <code>RegionSettingsForestTrailDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.RegionSettingsHighway --><code>CcbPlatformContent.RegionSettingsHighway(options)</code> | <code>options</code>: <code>RegionSettingsHighwayDefinitionOptions</code> | <code>RegionSettingsHighwayDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.RegionSettingsLake --><code>CcbPlatformContent.RegionSettingsLake(options)</code> | <code>options</code>: <code>RegionSettingsLakeDefinitionOptions</code> | <code>RegionSettingsLakeDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.RegionSettingsMapExtras --><code>CcbPlatformContent.RegionSettingsMapExtras(options)</code> | <code>options</code>: <code>RegionSettingsMapExtrasDefinitionOptions</code> | <code>RegionSettingsMapExtrasDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.RegionSettingsOcean --><code>CcbPlatformContent.RegionSettingsOcean(options)</code> | <code>options</code>: <code>RegionSettingsOceanDefinitionOptions</code> | <code>RegionSettingsOceanDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.RegionSettingsRavine --><code>CcbPlatformContent.RegionSettingsRavine(options)</code> | <code>options</code>: <code>RegionSettingsRavineDefinitionOptions</code> | <code>RegionSettingsRavineDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.RegionSettingsRiver --><code>CcbPlatformContent.RegionSettingsRiver(options)</code> | <code>options</code>: <code>RegionSettingsRiverDefinitionOptions</code> | <code>RegionSettingsRiverDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.RegionSettingsTerrainFurniture --><code>CcbPlatformContent.RegionSettingsTerrainFurniture(options)</code> | <code>options</code>: <code>RegionSettingsTerrainFurnitureDefinitionOptions</code> | <code>RegionSettingsTerrainFurnitureDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.RegionTerrainFurniture --><code>CcbPlatformContent.RegionTerrainFurniture(options)</code> | <code>options</code>: <code>RegionTerrainFurnitureDefinitionOptions</code> | <code>RegionTerrainFurnitureDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.RelicProcgen --><code>CcbPlatformContent.RelicProcgen(options)</code> | <code>options</code>: <code>CcbLuaValue</code> | <code>any</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.Requirement --><code>CcbPlatformContent.Requirement(options)</code> | <code>options</code>: <code>RequirementDefinitionOptions</code> | <code>RequirementDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.RotatableSymbol --><code>CcbPlatformContent.RotatableSymbol(options)</code> | <code>options</code>: <code>RotatableSymbolDefinitionOptions</code> | <code>RotatableSymbolDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.Scenario --><code>CcbPlatformContent.Scenario(options)</code> | <code>options</code>: <code>ScenarioDefinitionOptions</code> | <code>ScenarioDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.ScentType --><code>CcbPlatformContent.ScentType(options)</code> | <code>options</code>: <code>ScentTypeDefinitionOptions</code> | <code>ScentTypeDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.Score --><code>CcbPlatformContent.Score(options)</code> | <code>options</code>: <code>ScoreDefinitionOptions</code> | <code>ScoreDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.ShopkeeperBlacklist --><code>CcbPlatformContent.ShopkeeperBlacklist(options)</code> | <code>options</code>: <code>ShopkeeperDefinitionOptions</code> | <code>ShopkeeperDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.ShopkeeperConsumptionRates --><code>CcbPlatformContent.ShopkeeperConsumptionRates(options)</code> | <code>options</code>: <code>ShopkeeperDefinitionOptions</code> | <code>ShopkeeperDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.ShopkeeperWhitelist --><code>CcbPlatformContent.ShopkeeperWhitelist(options)</code> | <code>options</code>: <code>ShopkeeperDefinitionOptions</code> | <code>ShopkeeperDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.Skill --><code>CcbPlatformContent.Skill(options)</code> | <code>options</code>: <code>SkillDefinitionOptions</code> | <code>SkillDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.SkillDisplay --><code>CcbPlatformContent.SkillDisplay(options)</code> | <code>options</code>: <code>SkillDisplayDefinitionOptions</code> | <code>SkillDisplayDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.SnippetCategory --><code>CcbPlatformContent.SnippetCategory(options)</code> | <code>options</code>: <code>SnippetCategoryDefinitionOptions</code> | <code>SnippetCategoryDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.SoundEffect --><code>CcbPlatformContent.SoundEffect(options)</code> | <code>options</code>: <code>SoundEffectDefinitionOptions</code> | <code>SoundEffectDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.SoundEffectPreload --><code>CcbPlatformContent.SoundEffectPreload(options)</code> | <code>options</code>: <code>SoundEffectPreloadDefinitionOptions</code> | <code>SoundEffectDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.Species --><code>CcbPlatformContent.Species(options)</code> | <code>options</code>: <code>SpeciesDefinitionOptions</code> | <code>SpeciesDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.SpeechPool --><code>CcbPlatformContent.SpeechPool(options)</code> | <code>options</code>: <code>SpeechPoolDefinitionOptions</code> | <code>SpeechPoolDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.SpeedDescription --><code>CcbPlatformContent.SpeedDescription(options)</code> | <code>options</code>: <code>SpeedDescriptionDefinitionOptions</code> | <code>SpeedDescriptionDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.Spell --><code>CcbPlatformContent.Spell(options)</code> | <code>options</code>: <code>SpellDefinitionOptions</code> | <code>SpellDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.StartLocation --><code>CcbPlatformContent.StartLocation(options)</code> | <code>options</code>: <code>StartLocationDefinitionOptions</code> | <code>StartLocationDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.SubBodyPart --><code>CcbPlatformContent.SubBodyPart(options)</code> | <code>options</code>: <code>SubBodyPartDefinitionOptions</code> | <code>SubBodyPartDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.Technique --><code>CcbPlatformContent.Technique(options)</code> | <code>options</code>: <code>TechniqueDefinitionOptions</code> | <code>TechniqueDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.Terrain --><code>CcbPlatformContent.Terrain(options)</code> | <code>options</code>: <code>TerrainDefinitionOptions</code> | <code>TerrainDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.TerrainTransform --><code>CcbPlatformContent.TerrainTransform(options)</code> | <code>options</code>: <code>CcbLuaValue</code> | <code>any</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.ToolQuality --><code>CcbPlatformContent.ToolQuality(options)</code> | <code>options</code>: <code>ToolQualityDefinitionOptions</code> | <code>ToolQualityDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.TraitGroup --><code>CcbPlatformContent.TraitGroup(options)</code> | <code>options</code>: <code>TraitGroupDefinitionOptions</code> | <code>TraitGroupDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.Trap --><code>CcbPlatformContent.Trap(options)</code> | <code>options</code>: <code>TrapDefinitionOptions</code> | <code>TrapDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.Vehicle --><code>CcbPlatformContent.Vehicle(options)</code> | <code>options</code>: <code>VehicleDefinitionOptions</code> | <code>VehicleDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.VehicleColorPalette --><code>CcbPlatformContent.VehicleColorPalette(options)</code> | <code>options</code>: <code>VehicleColorPaletteDefinitionOptions</code> | <code>VehicleColorPaletteDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.VehicleGroup --><code>CcbPlatformContent.VehicleGroup(options)</code> | <code>options</code>: <code>VehicleGroupDefinitionOptions</code> | <code>VehicleGroupDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.VehiclePart --><code>CcbPlatformContent.VehiclePart(options)</code> | <code>options</code>: <code>VehiclePartDefinitionOptions</code> | <code>VehiclePartDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.VehiclePartCategory --><code>CcbPlatformContent.VehiclePartCategory(options)</code> | <code>options</code>: <code>VehiclePartCategoryDefinitionOptions</code> | <code>VehiclePartCategoryDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.VehiclePartLocation --><code>CcbPlatformContent.VehiclePartLocation(options)</code> | <code>options</code>: <code>VehiclePartLocationDefinitionOptions</code> | <code>VehiclePartLocationDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.VehiclePlacement --><code>CcbPlatformContent.VehiclePlacement(options)</code> | <code>options</code>: <code>CcbLuaValue</code> | <code>any</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.VehicleSpawn --><code>CcbPlatformContent.VehicleSpawn(options)</code> | <code>options</code>: <code>CcbLuaValue</code> | <code>any</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.Vitamin --><code>CcbPlatformContent.Vitamin(options)</code> | <code>options</code>: <code>VitaminDefinitionOptions</code> | <code>VitaminDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.WeakpointSet --><code>CcbPlatformContent.WeakpointSet(options)</code> | <code>options</code>: <code>WeakpointSetDefinitionOptions</code> | <code>WeakpointSetDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.WeaponCategory --><code>CcbPlatformContent.WeaponCategory(options)</code> | <code>options</code>: <code>WeaponCategoryDefinitionOptions</code> | <code>WeaponCategoryDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.WeatherGenerator --><code>CcbPlatformContent.WeatherGenerator(options)</code> | <code>options</code>: <code>WeatherGeneratorDefinitionOptions</code> | <code>WeatherGeneratorDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.WeatherType --><code>CcbPlatformContent.WeatherType(options)</code> | <code>options</code>: <code>WeatherTypeDefinitionOptions</code> | <code>WeatherTypeDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.Widget --><code>CcbPlatformContent.Widget(options)</code> | <code>options</code>: <code>WidgetDefinitionOptions</code> | <code>WidgetDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.Wound --><code>CcbPlatformContent.Wound(options)</code> | <code>options</code>: <code>WoundDefinitionOptions</code> | <code>WoundDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.WoundFix --><code>CcbPlatformContent.WoundFix(options)</code> | <code>options</code>: <code>WoundFixDefinitionOptions</code> | <code>WoundFixDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.ZoneType --><code>CcbPlatformContent.ZoneType(options)</code> | <code>options</code>: <code>ZoneTypeDefinitionOptions</code> | <code>ZoneTypeDefinition</code> | none |

#### define_* Definition APIs (70)

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:CcbPlatformContent.define_achievement --><code>CcbPlatformContent.define_achievement(options)</code> | <code>options</code>: <code>StaticAchievementOptions</code> | <code>nil</code> | Load a tracked achievement at its position in Mod data order. |
| <!-- ccb-lua-function:CcbPlatformContent.define_addiction_type --><code>CcbPlatformContent.define_addiction_type(options)</code> | <code>options</code>: <code>StaticAddictionTypeOptions</code> | <code>nil</code> | Define a static addiction type during ordered data loading. |
| <!-- ccb-lua-function:CcbPlatformContent.define_ammunition_type --><code>CcbPlatformContent.define_ammunition_type(options)</code> | <code>options</code>: <code>OrderedAmmunitionTypeOptions</code> | <code>nil</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.define_ascii_art --><code>CcbPlatformContent.define_ascii_art(options)</code> | <code>options</code>: <code>StaticAsciiArtOptions</code> | <code>nil</code> | Define ASCII art in file order during ordered data loading. |
| <!-- ccb-lua-function:CcbPlatformContent.define_camp_migration --><code>CcbPlatformContent.define_camp_migration(options)</code> | <code>options</code>: <code>CampMigrationOptions</code> | <code>nil</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.define_character_modifier --><code>CcbPlatformContent.define_character_modifier(options)</code> | <code>options</code>: <code>NativeCharacterModifierOptions</code> | <code>nil</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.define_city_building --><code>CcbPlatformContent.define_city_building(options)</code> | <code>options</code>: <code>StaticCityBuildingOptions</code> | <code>nil</code> | Define a city building in file order during ordered data loading. |
| <!-- ccb-lua-function:CcbPlatformContent.define_climate_station --><code>CcbPlatformContent.define_climate_station(options)</code> | <code>options</code>: <code>ClimateStationOptions</code> | <code>nil</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.define_conduct --><code>CcbPlatformContent.define_conduct(options)</code> | <code>options</code>: <code>StaticAchievementOptions</code> | <code>nil</code> | Load a tracked conduct at its position in Mod data order. |
| <!-- ccb-lua-function:CcbPlatformContent.define_construction --><code>CcbPlatformContent.define_construction(options)</code> | <code>options</code>: <code>StaticConstructionOptions</code> | <code>nil</code> | Define a construction and its inline requirements in ordered data. |
| <!-- ccb-lua-function:CcbPlatformContent.define_dialogue_topic --><code>CcbPlatformContent.define_dialogue_topic(options)</code> | <code>options</code>: <code>StaticDialogueTopicOptions</code> | <code>nil</code> | Contribute dialogue in native Mod data order, appending to existing topics with the same id. |
| <!-- ccb-lua-function:CcbPlatformContent.define_external_option --><code>CcbPlatformContent.define_external_option(options)</code> | <code>options</code>: <code>ExternalOptionDefinitionOptions</code> | <code>nil</code> | Set the initial value and native type of an external option during ordered data loading. |
| <!-- ccb-lua-function:CcbPlatformContent.define_fault --><code>CcbPlatformContent.define_fault(options)</code> | <code>options</code>: <code>StaticFaultOptions</code> | <code>nil</code> | Define a fault at its position during ordered data loading. |
| <!-- ccb-lua-function:CcbPlatformContent.define_fault_fix --><code>CcbPlatformContent.define_fault_fix(options)</code> | <code>options</code>: <code>StaticFaultFixOptions</code> | <code>nil</code> | Define a repair at its position during ordered data loading. |
| <!-- ccb-lua-function:CcbPlatformContent.define_field_type --><code>CcbPlatformContent.define_field_type(options)</code> | <code>options</code>: <code>StaticFieldTypeOptions</code> | <code>nil</code> | Define a field at its position during ordered data loading. |
| <!-- ccb-lua-function:CcbPlatformContent.define_fixed_overmap_special --><code>CcbPlatformContent.define_fixed_overmap_special(options)</code> | <code>options</code>: <code>StaticFixedOvermapSpecialOptions</code> | <code>nil</code> | Define a fixed-layout overmap special in file order during ordered data loading. |
| <!-- ccb-lua-function:CcbPlatformContent.define_forest_biome_component --><code>CcbPlatformContent.define_forest_biome_component(options)</code> | <code>options</code>: <code>StaticForestBiomeComponent</code> | <code>nil</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.define_forest_biome_mapgen --><code>CcbPlatformContent.define_forest_biome_mapgen(options)</code> | <code>options</code>: <code>StaticForestBiomeMapgen</code> | <code>nil</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.define_furniture --><code>CcbPlatformContent.define_furniture(options)</code> | <code>options</code>: <code>StaticFurnitureOptions</code> | <code>nil</code> | Define native furniture in ordered data. |
| <!-- ccb-lua-function:CcbPlatformContent.define_harvest --><code>CcbPlatformContent.define_harvest(options)</code> | <code>options</code>: <code>StaticHarvestOptions</code> | <code>nil</code> | Define or extend a harvest list in ordered data. |
| <!-- ccb-lua-function:CcbPlatformContent.define_item --><code>CcbPlatformContent.define_item(options)</code> | <code>options</code>: <code>StaticItemOptions</code> | <code>nil</code> | Register an item in the Mod's ordered data load, preserving native inheritance and finalization. |
| <!-- ccb-lua-function:CcbPlatformContent.define_item_action --><code>CcbPlatformContent.define_item_action(options)</code> | <code>options</code>: <code>ItemActionDefinitionOptions</code> | <code>nil</code> | Define an item action name at its ordered position during native content loading. |
| <!-- ccb-lua-function:CcbPlatformContent.define_magic_type --><code>CcbPlatformContent.define_magic_type(options)</code> | <code>options</code>: <code>OrderedMagicType</code> | <code>nil</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.define_map_extra --><code>CcbPlatformContent.define_map_extra(options)</code> | <code>options</code>: <code>OrderedMapExtraOptions</code> | <code>nil</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.define_map_extra_collection --><code>CcbPlatformContent.define_map_extra_collection(options)</code> | <code>options</code>: <code>OrderedMapExtraCollectionOptions</code> | <code>nil</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.define_mapgen --><code>CcbPlatformContent.define_mapgen(options)</code> | <code>options</code>: <code>StaticMapgenDefinitionOptions</code> | <code>nil</code> | Register mapgen during the Mod's ordered data load. |
| <!-- ccb-lua-function:CcbPlatformContent.define_mapgen_palette --><code>CcbPlatformContent.define_mapgen_palette(options)</code> | <code>options</code>: <code>StaticMapgenPaletteOptions</code> | <code>nil</code> | Register a palette during the Mod's ordered data load. |
| <!-- ccb-lua-function:CcbPlatformContent.define_martial_art --><code>CcbPlatformContent.define_martial_art(options)</code> | <code>options</code>: <code>StaticMartialArtOptions</code> | <code>nil</code> | Load a martial art style in file order during ordered data loading. |
| <!-- ccb-lua-function:CcbPlatformContent.define_mission --><code>CcbPlatformContent.define_mission(options)</code> | <code>options</code>: <code>StaticMissionOptions</code> | <code>nil</code> | Load a mission type at its position in native content order. |
| <!-- ccb-lua-function:CcbPlatformContent.define_mod_migration --><code>CcbPlatformContent.define_mod_migration(options)</code> | <code>options</code>: <code>ModMigrationDefinitionOptions</code> | <code>nil</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.define_monster --><code>CcbPlatformContent.define_monster(options)</code> | <code>options</code>: <code>StaticMonsterOptions</code> | <code>nil</code> | Register a monster during ordered Mod data loading, using native inheritance and finalization. |
| <!-- ccb-lua-function:CcbPlatformContent.define_monster_attack --><code>CcbPlatformContent.define_monster_attack(options)</code> | <code>options</code>: <code>StaticMonsterAttackOverride</code> | <code>nil</code> | Register a monster attack in file order so later monster definitions can clone and override it. |
| <!-- ccb-lua-function:CcbPlatformContent.define_monster_faction --><code>CcbPlatformContent.define_monster_faction(options)</code> | <code>options</code>: <code>StaticMonsterFactionOptions</code> | <code>nil</code> | Define a monster faction in file order during ordered data loading. |
| <!-- ccb-lua-function:CcbPlatformContent.define_mutable_overmap_special --><code>CcbPlatformContent.define_mutable_overmap_special(options)</code> | <code>options</code>: <code>StaticMutableOvermapSpecialOptions</code> | <code>nil</code> | Define a mutable overmap special in file order during ordered data loading. |
| <!-- ccb-lua-function:CcbPlatformContent.define_mutation --><code>CcbPlatformContent.define_mutation(options)</code> | <code>options</code>: <code>StaticMutationOptions</code> | <code>nil</code> | Register a mutation during ordered Mod data loading, preserving native inheritance. |
| <!-- ccb-lua-function:CcbPlatformContent.define_mutation_type --><code>CcbPlatformContent.define_mutation_type(options)</code> | <code>options</code>: <code>StaticMutationTypeOptions</code> | <code>nil</code> | Define a mutation type in file order during ordered data loading. |
| <!-- ccb-lua-function:CcbPlatformContent.define_npc --><code>CcbPlatformContent.define_npc(options)</code> | <code>options</code>: <code>StaticNpcOptions</code> | <code>nil</code> | Define an NPC template at its ordered position during native content loading. |
| <!-- ccb-lua-function:CcbPlatformContent.define_npc_class --><code>CcbPlatformContent.define_npc_class(options)</code> | <code>options</code>: <code>StaticNpcClassOptions</code> | <code>nil</code> | Define an NPC class at its ordered position during native content loading. |
| <!-- ccb-lua-function:CcbPlatformContent.define_overmap_terrain --><code>CcbPlatformContent.define_overmap_terrain(options)</code> | <code>options</code>: <code>StaticOvermapTerrainOptions</code> | <code>nil</code> | Define an overmap terrain or inheritance template at the Mod's native data load position. |
| <!-- ccb-lua-function:CcbPlatformContent.define_pet_slot --><code>CcbPlatformContent.define_pet_slot(options)</code> | <code>options</code>: <code>StaticPetSlotOptions</code> | <code>nil</code> | Define a pet equipment slot in file order during ordered data loading. |
| <!-- ccb-lua-function:CcbPlatformContent.define_profession --><code>CcbPlatformContent.define_profession(options)</code> | <code>options</code>: <code>StaticProfessionOptions</code> | <code>nil</code> | Define a profession or hobby at its ordered position during native content loading. |
| <!-- ccb-lua-function:CcbPlatformContent.define_proficiency --><code>CcbPlatformContent.define_proficiency(options)</code> | <code>options</code>: <code>StaticProficiencyOptions</code> | <code>nil</code> | Define a proficiency at its ordered position during native content loading. |
| <!-- ccb-lua-function:CcbPlatformContent.define_proficiency_category --><code>CcbPlatformContent.define_proficiency_category(options)</code> | <code>options</code>: <code>StaticProficiencyCategoryOptions</code> | <code>nil</code> | Define a proficiency category at its ordered position during native content loading. |
| <!-- ccb-lua-function:CcbPlatformContent.define_recipe_category --><code>CcbPlatformContent.define_recipe_category(options)</code> | <code>options</code>: <code>StaticRecipeCategoryOptions</code> | <code>nil</code> | Define or extend a crafting recipe category during ordered data loading. |
| <!-- ccb-lua-function:CcbPlatformContent.define_region_settings_forest --><code>CcbPlatformContent.define_region_settings_forest(options)</code> | <code>options</code>: <code>OrderedRegionSettingsForest</code> | <code>nil</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.define_region_settings_forest_mapgen --><code>CcbPlatformContent.define_region_settings_forest_mapgen(options)</code> | <code>options</code>: <code>OrderedRegionSettingsForestMapgen</code> | <code>nil</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.define_region_settings_forest_trail --><code>CcbPlatformContent.define_region_settings_forest_trail(options)</code> | <code>options</code>: <code>OrderedRegionSettingsForestTrail</code> | <code>nil</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.define_region_settings_lake --><code>CcbPlatformContent.define_region_settings_lake(options)</code> | <code>options</code>: <code>OrderedRegionSettingsLake</code> | <code>nil</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.define_region_settings_map_extras --><code>CcbPlatformContent.define_region_settings_map_extras(options)</code> | <code>options</code>: <code>OrderedRegionSettingsMapExtras</code> | <code>nil</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.define_region_settings_ocean --><code>CcbPlatformContent.define_region_settings_ocean(options)</code> | <code>options</code>: <code>OrderedRegionSettingsOcean</code> | <code>nil</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.define_region_settings_ravine --><code>CcbPlatformContent.define_region_settings_ravine(options)</code> | <code>options</code>: <code>OrderedRegionSettingsRavine</code> | <code>nil</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.define_region_settings_river --><code>CcbPlatformContent.define_region_settings_river(options)</code> | <code>options</code>: <code>OrderedRegionSettingsRiver</code> | <code>nil</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.define_region_settings_terrain_furniture --><code>CcbPlatformContent.define_region_settings_terrain_furniture(options)</code> | <code>options</code>: <code>OrderedRegionSettingsTerrainFurniture</code> | <code>nil</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.define_region_terrain_furniture --><code>CcbPlatformContent.define_region_terrain_furniture(options)</code> | <code>options</code>: <code>OrderedRegionTerrainFurniture</code> | <code>nil</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.define_riding_config --><code>CcbPlatformContent.define_riding_config(options)</code> | <code>options</code>: <code>StaticRidingConfigOptions</code> | <code>nil</code> | Configure mounted riding balance and proficiency parameters during ordered data loading. |
| <!-- ccb-lua-function:CcbPlatformContent.define_scenario --><code>CcbPlatformContent.define_scenario(options)</code> | <code>options</code>: <code>StaticScenarioOptions</code> | <code>nil</code> | Load a scenario at its original position among core or Mod definitions. |
| <!-- ccb-lua-function:CcbPlatformContent.define_spell --><code>CcbPlatformContent.define_spell(options)</code> | <code>options</code>: <code>StaticSpellOptions</code> | <code>nil</code> | Define a spell with a native effect at its ordered position during content loading. |
| <!-- ccb-lua-function:CcbPlatformContent.define_start_location --><code>CcbPlatformContent.define_start_location(options)</code> | <code>options</code>: <code>StaticStartLocationOptions</code> | <code>nil</code> | Define a start location at its ordered position during native content loading. |
| <!-- ccb-lua-function:CcbPlatformContent.define_technique --><code>CcbPlatformContent.define_technique(options)</code> | <code>options</code>: <code>StaticTechniqueOptions</code> | <code>nil</code> | Load a martial technique with native rules at this definition's position in Mod data order. |
| <!-- ccb-lua-function:CcbPlatformContent.define_ter_furn_migration --><code>CcbPlatformContent.define_ter_furn_migration(options)</code> | <code>options</code>: <code>StaticTerFurnMigrationOptions</code> | <code>nil</code> | Define a terrain or furniture migration mapping during ordered data loading. |
| <!-- ccb-lua-function:CcbPlatformContent.define_terrain --><code>CcbPlatformContent.define_terrain(options)</code> | <code>options</code>: <code>StaticTerrainOptions</code> | <code>nil</code> | Define native terrain in ordered data. |
| <!-- ccb-lua-function:CcbPlatformContent.define_trait_group --><code>CcbPlatformContent.define_trait_group(options)</code> | <code>options</code>: <code>StaticTraitGroupOptions</code> | <code>nil</code> | Append a trait group definition in file order during ordered data loading. |
| <!-- ccb-lua-function:CcbPlatformContent.define_trait_migration --><code>CcbPlatformContent.define_trait_migration(options)</code> | <code>options</code>: <code>TraitMigrationOptions</code> | <code>nil</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.define_trap --><code>CcbPlatformContent.define_trap(options)</code> | <code>options</code>: <code>StaticTrapOptions</code> | <code>nil</code> | Define a trap at its ordered position during native content loading. |
| <!-- ccb-lua-function:CcbPlatformContent.define_vehicle --><code>CcbPlatformContent.define_vehicle(options)</code> | <code>options</code>: <code>StaticVehicleOptions</code> | <code>nil</code> | Define a vehicle prototype at its ordered position during native content loading. |
| <!-- ccb-lua-function:CcbPlatformContent.define_vehicle_group --><code>CcbPlatformContent.define_vehicle_group(options)</code> | <code>options</code>: <code>StaticVehicleGroupOptions</code> | <code>nil</code> | Append weighted vehicle entries in file order during ordered data loading. |
| <!-- ccb-lua-function:CcbPlatformContent.define_vehicle_part --><code>CcbPlatformContent.define_vehicle_part(options)</code> | <code>options</code>: <code>StaticVehiclePartOptions</code> | <code>nil</code> | Define a vehicle part at its ordered position during native content loading. |
| <!-- ccb-lua-function:CcbPlatformContent.define_vehicle_part_location --><code>CcbPlatformContent.define_vehicle_part_location(options)</code> | <code>options</code>: <code>OrderedVehiclePartLocationOptions</code> | <code>nil</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.define_weakpoint_set --><code>CcbPlatformContent.define_weakpoint_set(options)</code> | <code>options</code>: <code>StaticWeakpointSetOptions</code> | <code>nil</code> | Define a weakpoint set at its position during ordered data loading. |
| <!-- ccb-lua-function:CcbPlatformContent.define_widget --><code>CcbPlatformContent.define_widget(options)</code> | <code>options</code>: <code>StaticWidgetOptions</code> | <code>nil</code> | Define a widget with display variables and conditional clauses in ordered data. |

#### edit_* Patch APIs (121)

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:CcbPlatformContent.edit_activity_type --><code>CcbPlatformContent.edit_activity_type(id)</code> | <code>id</code>: <code>string</code> — Activity-type id staged earlier by this Mod. | <code>ActivityTypeDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.edit_addiction_type --><code>CcbPlatformContent.edit_addiction_type(id)</code> | <code>id</code>: <code>string</code> — Addiction-type id staged earlier by this Mod. | <code>AddictionTypeDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.edit_ammo_effect --><code>CcbPlatformContent.edit_ammo_effect(id)</code> | <code>id</code>: <code>string</code> — Ammunition-effect id staged earlier by this Mod. | <code>AmmoEffectDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.edit_ammunition_type --><code>CcbPlatformContent.edit_ammunition_type(id)</code> | <code>id</code>: <code>string</code> — Ammunition-type id staged earlier by this Mod. | <code>AmmunitionTypeDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.edit_anatomy --><code>CcbPlatformContent.edit_anatomy(id)</code> | <code>id</code>: <code>string</code> — Anatomy id staged earlier by this Mod. | <code>AnatomyDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.edit_ascii_art --><code>CcbPlatformContent.edit_ascii_art(id)</code> | <code>id</code>: <code>string</code> — ASCII-art id staged earlier by this Mod. | <code>AsciiArtDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.edit_attack_vector --><code>CcbPlatformContent.edit_attack_vector(id)</code> | <code>id</code>: <code>string</code> — Attack-vector id staged earlier by this Mod. | <code>AttackVectorDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.edit_bash_damage_profile --><code>CcbPlatformContent.edit_bash_damage_profile(id)</code> | <code>id</code>: <code>string</code> — Bash-damage profile id staged earlier by this Mod. | <code>BashDamageProfileDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.edit_behavior --><code>CcbPlatformContent.edit_behavior(id)</code> | <code>id</code>: <code>string</code> — Behavior id staged earlier by this Mod. | <code>BehaviorDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.edit_bionic --><code>CcbPlatformContent.edit_bionic(id)</code> | <code>id</code>: <code>string</code> | <code>any</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.edit_body_graph --><code>CcbPlatformContent.edit_body_graph(id)</code> | <code>id</code>: <code>string</code> — BodyGraph id staged earlier by this Mod. | <code>BodyGraphDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.edit_body_part --><code>CcbPlatformContent.edit_body_part(id)</code> | <code>id</code>: <code>string</code> — BodyPart id staged earlier by this Mod. | <code>BodyPartDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.edit_character_modifier --><code>CcbPlatformContent.edit_character_modifier(id)</code> | <code>id</code>: <code>string</code> — Character-modifier id staged earlier by this Mod. | <code>CharacterModifierDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.edit_city --><code>CcbPlatformContent.edit_city(id)</code> | <code>id</code>: <code>string</code> — City id staged earlier by this Mod. | <code>CityDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.edit_climbing_aid --><code>CcbPlatformContent.edit_climbing_aid(id)</code> | <code>id</code>: <code>string</code> — Climbing-aid id staged earlier by this Mod. | <code>ClimbingAidDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.edit_clothing_mod --><code>CcbPlatformContent.edit_clothing_mod(id)</code> | <code>id</code>: <code>string</code> — Clothing-modification id staged earlier by this Mod. | <code>ClothingModDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.edit_connect_group --><code>CcbPlatformContent.edit_connect_group(id)</code> | <code>id</code>: <code>string</code> — Connect-group id staged earlier by this Mod. | <code>ConnectGroupDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.edit_construction_category --><code>CcbPlatformContent.edit_construction_category(id)</code> | <code>id</code>: <code>string</code> — Construction-category id staged earlier by this Mod. | <code>ConstructionCategoryDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.edit_construction_group --><code>CcbPlatformContent.edit_construction_group(id)</code> | <code>id</code>: <code>string</code> — Construction-group id staged earlier by this Mod. | <code>ConstructionGroupDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.edit_damage_info_order --><code>CcbPlatformContent.edit_damage_info_order(id)</code> | <code>id</code>: <code>string</code> — Damage-info order id staged earlier by this Mod. | <code>DamageInfoOrderDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.edit_damage_type --><code>CcbPlatformContent.edit_damage_type(id)</code> | <code>id</code>: <code>string</code> — Damage type id staged earlier by this Mod. | <code>DamageTypeDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.edit_dimension --><code>CcbPlatformContent.edit_dimension(id)</code> | <code>id</code>: <code>string</code> — Dimension id staged earlier by this Mod. | <code>DimensionDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.edit_dimension_region_layout --><code>CcbPlatformContent.edit_dimension_region_layout(id)</code> | <code>id</code>: <code>string</code> — Dimension-region-layout id staged earlier by this Mod. | <code>DimensionRegionLayoutDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.edit_disease_type --><code>CcbPlatformContent.edit_disease_type(id)</code> | <code>id</code>: <code>string</code> — Disease-type id staged earlier by this Mod. | <code>DiseaseTypeDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.edit_effect_type --><code>CcbPlatformContent.edit_effect_type(id)</code> | <code>id</code>: <code>string</code> — EffectType id staged earlier by this Mod. | <code>EffectTypeDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.edit_emission --><code>CcbPlatformContent.edit_emission(id)</code> | <code>id</code>: <code>string</code> — Emission id staged earlier by this Mod. | <code>EmissionDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.edit_enchantment --><code>CcbPlatformContent.edit_enchantment(id)</code> | <code>id</code>: <code>string</code> | <code>any</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.edit_end_screen --><code>CcbPlatformContent.edit_end_screen(id)</code> | <code>id</code>: <code>string</code> — End-screen id staged earlier by this Mod. | <code>EndScreenDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.edit_event_statistic --><code>CcbPlatformContent.edit_event_statistic(id)</code> | <code>id</code>: <code>string</code> | <code>any</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.edit_event_transformation --><code>CcbPlatformContent.edit_event_transformation(id)</code> | <code>id</code>: <code>string</code> | <code>any</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.edit_explosion_light --><code>CcbPlatformContent.edit_explosion_light(id)</code> | <code>id</code>: <code>string</code> — Explosion-light id staged earlier by this Mod. | <code>ExplosionLightDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.edit_faction_mission --><code>CcbPlatformContent.edit_faction_mission(id)</code> | <code>id</code>: <code>string</code> — Faction-mission id staged earlier by this Mod. | <code>FactionMissionDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.edit_fault_group --><code>CcbPlatformContent.edit_fault_group(id)</code> | <code>id</code>: <code>string</code> — Fault-group id staged earlier by this Mod. | <code>FaultGroupDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.edit_field_type --><code>CcbPlatformContent.edit_field_type(id)</code> | <code>id</code>: <code>string</code> — FieldType id staged earlier by this Mod. | <code>FieldTypeDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.edit_forest_biome_component --><code>CcbPlatformContent.edit_forest_biome_component(id)</code> | <code>id</code>: <code>string</code> — Forest-biome-component id staged earlier by this Mod. | <code>ForestBiomeComponentDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.edit_forest_biome_mapgen --><code>CcbPlatformContent.edit_forest_biome_mapgen(id)</code> | <code>id</code>: <code>string</code> — Forest-biome-mapgen id staged earlier by this Mod. | <code>ForestBiomeMapgenDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.edit_harvest --><code>CcbPlatformContent.edit_harvest(id)</code> | <code>id</code>: <code>string</code> — Harvest-list id staged earlier by this Mod. | <code>HarvestDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.edit_harvest_drop_type --><code>CcbPlatformContent.edit_harvest_drop_type(id)</code> | <code>id</code>: <code>string</code> — Harvest-drop type id staged earlier by this Mod. | <code>HarvestDropTypeDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.edit_help_topic --><code>CcbPlatformContent.edit_help_topic(id)</code> | <code>id</code>: <code>string</code> — Help-topic id staged earlier by this Mod. | <code>HelpTopicDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.edit_item --><code>CcbPlatformContent.edit_item(id)</code> | <code>id</code>: <code>string</code> — Item id staged earlier by this Mod in the current candidate. | <code>ItemDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.edit_item_category --><code>CcbPlatformContent.edit_item_category(id)</code> | <code>id</code>: <code>string</code> — Item-category id staged earlier by this Mod. | <code>ItemCategoryDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.edit_item_group --><code>CcbPlatformContent.edit_item_group(id)</code> | <code>id</code>: <code>string</code> — ItemGroup id staged earlier by this Mod. | <code>ItemGroupDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.edit_json_flag --><code>CcbPlatformContent.edit_json_flag(id)</code> | <code>id</code>: <code>string</code> — JSON flag id staged earlier by this Mod. | <code>JsonFlagDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.edit_limb_score --><code>CcbPlatformContent.edit_limb_score(id)</code> | <code>id</code>: <code>string</code> — Limb-score id staged earlier by this Mod. | <code>LimbScoreDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.edit_magic_type --><code>CcbPlatformContent.edit_magic_type(id)</code> | <code>id</code>: <code>string</code> — Magic-type id staged earlier by this Mod. | <code>MagicTypeDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.edit_map_extra_collection --><code>CcbPlatformContent.edit_map_extra_collection(id)</code> | <code>id</code>: <code>string</code> — Map-extra collection id staged earlier by this Mod. | <code>MapExtraCollectionDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.edit_martial_art --><code>CcbPlatformContent.edit_martial_art(id)</code> | <code>id</code>: <code>string</code> — Martial-art id staged earlier by this Mod. | <code>MartialArtDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.edit_material --><code>CcbPlatformContent.edit_material(id)</code> | <code>id</code>: <code>string</code> — Material id staged earlier by this Mod. | <code>MaterialDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.edit_mission --><code>CcbPlatformContent.edit_mission(id)</code> | <code>id</code>: <code>string</code> | <code>any</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.edit_monster --><code>CcbPlatformContent.edit_monster(id)</code> | <code>id</code>: <code>string</code> — Monster id staged earlier by this Mod. | <code>MonsterDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.edit_monster_attack --><code>CcbPlatformContent.edit_monster_attack(id)</code> | <code>id</code>: <code>string</code> — MonsterAttack id staged earlier by this Mod. | <code>MonsterAttackDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.edit_monster_faction --><code>CcbPlatformContent.edit_monster_faction(id)</code> | <code>id</code>: <code>string</code> — Monster-faction id staged earlier by this Mod. | <code>MonsterFactionDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.edit_monster_flag --><code>CcbPlatformContent.edit_monster_flag(id)</code> | <code>id</code>: <code>string</code> — Monster-flag id staged earlier by this Mod. | <code>MonsterFlagDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.edit_mood_face --><code>CcbPlatformContent.edit_mood_face(id)</code> | <code>id</code>: <code>string</code> — Mood-face id staged earlier by this Mod. | <code>MoodFaceDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.edit_morale_type --><code>CcbPlatformContent.edit_morale_type(id)</code> | <code>id</code>: <code>string</code> — Morale-type id staged earlier by this Mod. | <code>MoraleTypeDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.edit_movement_mode --><code>CcbPlatformContent.edit_movement_mode(id)</code> | <code>id</code>: <code>string</code> — Movement-mode id staged earlier by this Mod. | <code>MovementModeDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.edit_mutation --><code>CcbPlatformContent.edit_mutation(id)</code> | <code>id</code>: <code>string</code> | <code>any</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.edit_mutation_category --><code>CcbPlatformContent.edit_mutation_category(id)</code> | <code>id</code>: <code>string</code> — Mutation-category id staged earlier by this Mod. | <code>MutationCategoryDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.edit_mutation_type --><code>CcbPlatformContent.edit_mutation_type(id)</code> | <code>id</code>: <code>string</code> — Mutation-type id staged earlier by this Mod. | <code>MutationTypeDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.edit_named_color --><code>CcbPlatformContent.edit_named_color(name)</code> | <code>name</code>: <code>string</code> — Named-color identity staged earlier by this Mod. | <code>NamedColorDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.edit_nested_recipe_category --><code>CcbPlatformContent.edit_nested_recipe_category(id)</code> | <code>id</code>: <code>string</code> — Nested recipe-category id staged earlier by this Mod. | <code>NestedRecipeCategoryDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.edit_omt_placeholder --><code>CcbPlatformContent.edit_omt_placeholder(id)</code> | <code>id</code>: <code>string</code> — Overmap-terrain-placeholder id staged earlier by this Mod. | <code>OmtPlaceholderDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.edit_option_slider --><code>CcbPlatformContent.edit_option_slider(id)</code> | <code>id</code>: <code>string</code> — Option-slider id staged earlier by this Mod. | <code>OptionSliderDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.edit_overlay_order --><code>CcbPlatformContent.edit_overlay_order()</code> | none | <code>OverlayOrderDefinition</code> — Clone of the global overlay-order singleton staged earlier by this Mod. | none |
| <!-- ccb-lua-function:CcbPlatformContent.edit_overmap_land_use_code --><code>CcbPlatformContent.edit_overmap_land_use_code(id)</code> | <code>id</code>: <code>string</code> — Overmap land-use id staged earlier by this Mod. | <code>OvermapLandUseCodeDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.edit_overmap_location --><code>CcbPlatformContent.edit_overmap_location(id)</code> | <code>id</code>: <code>string</code> — Overmap-location id staged earlier by this Mod. | <code>OvermapLocationDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.edit_overmap_vision --><code>CcbPlatformContent.edit_overmap_vision(id)</code> | <code>id</code>: <code>string</code> — Overmap-vision id staged earlier by this Mod. | <code>OvermapVisionDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.edit_playlist --><code>CcbPlatformContent.edit_playlist(id)</code> | <code>id</code>: <code>string</code> — Playlist id staged earlier by this Mod. | <code>PlaylistDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.edit_post_process_generator --><code>CcbPlatformContent.edit_post_process_generator(id)</code> | <code>id</code>: <code>string</code> | <code>any</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.edit_profession --><code>CcbPlatformContent.edit_profession(id)</code> | <code>id</code>: <code>string</code> | <code>any</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.edit_profession_group --><code>CcbPlatformContent.edit_profession_group(id)</code> | <code>id</code>: <code>string</code> — Profession-group id staged earlier by this Mod. | <code>ProfessionGroupDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.edit_profession_item_bonus --><code>CcbPlatformContent.edit_profession_item_bonus(id)</code> | <code>id</code>: <code>string</code> | <code>any</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.edit_profession_item_substitution --><code>CcbPlatformContent.edit_profession_item_substitution(id)</code> | <code>id</code>: <code>string</code> | <code>any</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.edit_proficiency --><code>CcbPlatformContent.edit_proficiency(id)</code> | <code>id</code>: <code>string</code> — Proficiency id staged earlier by this Mod. | <code>ProficiencyDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.edit_proficiency_category --><code>CcbPlatformContent.edit_proficiency_category(id)</code> | <code>id</code>: <code>string</code> — Proficiency-category id staged earlier by this Mod. | <code>ProficiencyCategoryDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.edit_recipe --><code>CcbPlatformContent.edit_recipe(id)</code> | <code>id</code>: <code>string</code> — Recipe id staged earlier by this Mod in the current candidate. | <code>RecipeDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.edit_recipe_category --><code>CcbPlatformContent.edit_recipe_category(id)</code> | <code>id</code>: <code>string</code> — Recipe-category id staged earlier by this Mod. | <code>RecipeCategoryDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.edit_recipe_group --><code>CcbPlatformContent.edit_recipe_group(id)</code> | <code>id</code>: <code>string</code> — Recipe-group id staged earlier by this Mod. | <code>RecipeGroupDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.edit_region_settings --><code>CcbPlatformContent.edit_region_settings(id)</code> | <code>id</code>: <code>string</code> — Region-settings id staged earlier by this Mod. | <code>RegionSettingsDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.edit_region_settings_city --><code>CcbPlatformContent.edit_region_settings_city(id)</code> | <code>id</code>: <code>string</code> — Region-settings-city id staged earlier by this Mod. | <code>RegionSettingsCityDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.edit_region_settings_forest --><code>CcbPlatformContent.edit_region_settings_forest(id)</code> | <code>id</code>: <code>string</code> — Region-settings-forest id staged earlier by this Mod. | <code>RegionSettingsForestDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.edit_region_settings_forest_mapgen --><code>CcbPlatformContent.edit_region_settings_forest_mapgen(id)</code> | <code>id</code>: <code>string</code> — Region-settings-forest-mapgen id staged earlier by this Mod. | <code>RegionSettingsForestMapgenDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.edit_region_settings_forest_trail --><code>CcbPlatformContent.edit_region_settings_forest_trail(id)</code> | <code>id</code>: <code>string</code> — Region-settings-forest-trail id staged earlier by this Mod. | <code>RegionSettingsForestTrailDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.edit_region_settings_highway --><code>CcbPlatformContent.edit_region_settings_highway(id)</code> | <code>id</code>: <code>string</code> — Region-settings-highway id staged earlier by this Mod. | <code>RegionSettingsHighwayDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.edit_region_settings_lake --><code>CcbPlatformContent.edit_region_settings_lake(id)</code> | <code>id</code>: <code>string</code> — Region-settings-lake id staged earlier by this Mod. | <code>RegionSettingsLakeDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.edit_region_settings_map_extras --><code>CcbPlatformContent.edit_region_settings_map_extras(id)</code> | <code>id</code>: <code>string</code> — Region-settings-map-extras id staged earlier by this Mod. | <code>RegionSettingsMapExtrasDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.edit_region_settings_ocean --><code>CcbPlatformContent.edit_region_settings_ocean(id)</code> | <code>id</code>: <code>string</code> — Region-settings-ocean id staged earlier by this Mod. | <code>RegionSettingsOceanDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.edit_region_settings_ravine --><code>CcbPlatformContent.edit_region_settings_ravine(id)</code> | <code>id</code>: <code>string</code> — Region-settings-ravine id staged earlier by this Mod. | <code>RegionSettingsRavineDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.edit_region_settings_river --><code>CcbPlatformContent.edit_region_settings_river(id)</code> | <code>id</code>: <code>string</code> — Region-settings-river id staged earlier by this Mod. | <code>RegionSettingsRiverDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.edit_region_settings_terrain_furniture --><code>CcbPlatformContent.edit_region_settings_terrain_furniture(id)</code> | <code>id</code>: <code>string</code> — Region-settings-terrain-furniture id staged earlier by this Mod. | <code>RegionSettingsTerrainFurnitureDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.edit_region_terrain_furniture --><code>CcbPlatformContent.edit_region_terrain_furniture(id)</code> | <code>id</code>: <code>string</code> — Region-terrain-furniture id staged earlier by this Mod. | <code>RegionTerrainFurnitureDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.edit_relic_procgen --><code>CcbPlatformContent.edit_relic_procgen(id)</code> | <code>id</code>: <code>string</code> | <code>any</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.edit_requirement --><code>CcbPlatformContent.edit_requirement(id)</code> | <code>id</code>: <code>string</code> — Reusable requirement id staged earlier by this Mod. | <code>RequirementDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.edit_rotatable_symbol --><code>CcbPlatformContent.edit_rotatable_symbol(key)</code> | <code>key</code>: <code>string</code> — First glyph of a rotatable-symbol group staged earlier by this Mod. | <code>RotatableSymbolDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.edit_scent_type --><code>CcbPlatformContent.edit_scent_type(id)</code> | <code>id</code>: <code>string</code> — Scent-type id staged earlier by this Mod. | <code>ScentTypeDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.edit_score --><code>CcbPlatformContent.edit_score(id)</code> | <code>id</code>: <code>string</code> — Score id staged earlier by this Mod. | <code>ScoreDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.edit_skill --><code>CcbPlatformContent.edit_skill(id)</code> | <code>id</code>: <code>string</code> — Skill id staged earlier by this Mod. | <code>SkillDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.edit_skill_display --><code>CcbPlatformContent.edit_skill_display(id)</code> | <code>id</code>: <code>string</code> — Skill display-category id staged earlier by this Mod. | <code>SkillDisplayDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.edit_snippet_category --><code>CcbPlatformContent.edit_snippet_category(id)</code> | <code>id</code>: <code>string</code> — Snippet-category id staged earlier by this Mod. | <code>SnippetCategoryDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.edit_species --><code>CcbPlatformContent.edit_species(id)</code> | <code>id</code>: <code>string</code> — Species id staged earlier by this Mod. | <code>SpeciesDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.edit_speech_pool --><code>CcbPlatformContent.edit_speech_pool(id)</code> | <code>id</code>: <code>string</code> — Speech-pool id staged earlier by this Mod. | <code>SpeechPoolDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.edit_speed_description --><code>CcbPlatformContent.edit_speed_description(id)</code> | <code>id</code>: <code>string</code> — Speed-description id staged earlier by this Mod. | <code>SpeedDescriptionDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.edit_spell --><code>CcbPlatformContent.edit_spell(id)</code> | <code>id</code>: <code>string</code> | <code>any</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.edit_start_location --><code>CcbPlatformContent.edit_start_location(id)</code> | <code>id</code>: <code>string</code> — Start-location id staged earlier by this Mod. | <code>StartLocationDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.edit_sub_body_part --><code>CcbPlatformContent.edit_sub_body_part(id)</code> | <code>id</code>: <code>string</code> — SubBodyPart id staged earlier by this Mod. | <code>SubBodyPartDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.edit_technique --><code>CcbPlatformContent.edit_technique(id)</code> | <code>id</code>: <code>string</code> — Technique id staged earlier by this Mod. | <code>TechniqueDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.edit_terrain_transform --><code>CcbPlatformContent.edit_terrain_transform(id)</code> | <code>id</code>: <code>string</code> | <code>any</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.edit_tool_quality --><code>CcbPlatformContent.edit_tool_quality(id)</code> | <code>id</code>: <code>string</code> — Tool-quality id staged earlier by this Mod. | <code>ToolQualityDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.edit_vehicle_group --><code>CcbPlatformContent.edit_vehicle_group(id)</code> | <code>id</code>: <code>string</code> — Vehicle-group id staged earlier by this Mod. | <code>VehicleGroupDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.edit_vehicle_part_category --><code>CcbPlatformContent.edit_vehicle_part_category(id)</code> | <code>id</code>: <code>string</code> — Vehicle-part category id staged earlier by this Mod. | <code>VehiclePartCategoryDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.edit_vehicle_part_location --><code>CcbPlatformContent.edit_vehicle_part_location(id)</code> | <code>id</code>: <code>string</code> — Vehicle-part location id staged earlier by this Mod. | <code>VehiclePartLocationDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.edit_vehicle_placement --><code>CcbPlatformContent.edit_vehicle_placement(id)</code> | <code>id</code>: <code>string</code> | <code>any</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.edit_vehicle_spawn --><code>CcbPlatformContent.edit_vehicle_spawn(id)</code> | <code>id</code>: <code>string</code> | <code>any</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.edit_vitamin --><code>CcbPlatformContent.edit_vitamin(id)</code> | <code>id</code>: <code>string</code> — Vitamin id staged earlier by this Mod. | <code>VitaminDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.edit_weakpoint_set --><code>CcbPlatformContent.edit_weakpoint_set(id)</code> | <code>id</code>: <code>string</code> — WeakpointSet id staged earlier by this Mod. | <code>WeakpointSetDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.edit_weapon_category --><code>CcbPlatformContent.edit_weapon_category(id)</code> | <code>id</code>: <code>string</code> — Weapon-category id staged earlier by this Mod. | <code>WeaponCategoryDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.edit_weather_type --><code>CcbPlatformContent.edit_weather_type(id)</code> | <code>id</code>: <code>string</code> — Weather-type id staged earlier by this Mod. | <code>WeatherTypeDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.edit_widget --><code>CcbPlatformContent.edit_widget(id)</code> | <code>id</code>: <code>string</code> | <code>any</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.edit_wound --><code>CcbPlatformContent.edit_wound(id)</code> | <code>id</code>: <code>string</code> — Wound id staged earlier by this Mod. | <code>WoundDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.edit_wound_fix --><code>CcbPlatformContent.edit_wound_fix(id)</code> | <code>id</code>: <code>string</code> — Wound-fix id staged earlier by this Mod. | <code>WoundFixDefinition</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.edit_zone_type --><code>CcbPlatformContent.edit_zone_type(id)</code> | <code>id</code>: <code>string</code> — Zone-type id staged earlier by this Mod. | <code>ZoneTypeDefinition</code> | none |

#### upsert_* Upsert APIs (10)

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:CcbPlatformContent.upsert_ammunition_type --><code>CcbPlatformContent.upsert_ammunition_type(definition)</code> | <code>definition</code>: <code>AmmunitionTypeDefinition</code> | <code>nil</code> | Registers an ammunition type in Mod load order, preserving fields from later JSON overlays. |
| <!-- ccb-lua-function:CcbPlatformContent.upsert_construction_group --><code>CcbPlatformContent.upsert_construction_group(definition)</code> | <code>definition</code>: <code>ConstructionGroupDefinition</code> | <code>nil</code> | Register a construction group shared by optional Mods at this Mod's load position. |
| <!-- ccb-lua-function:CcbPlatformContent.upsert_effect_type --><code>CcbPlatformContent.upsert_effect_type(definition)</code> | <code>definition</code>: <code>EffectTypeDefinition</code> | <code>nil</code> | Register an effect type that may also be defined by another Mod. The last registered definition in native Mod load order takes effect. |
| <!-- ccb-lua-function:CcbPlatformContent.upsert_emission --><code>CcbPlatformContent.upsert_emission(definition)</code> | <code>definition</code>: <code>EmissionDefinition</code> | <code>nil</code> | Register an emission shared by optional Mods at this Mod's load position. |
| <!-- ccb-lua-function:CcbPlatformContent.upsert_enchantment --><code>CcbPlatformContent.upsert_enchantment(definition)</code> | <code>definition</code>: <code>EnchantmentDefinition</code> | <code>nil</code> | Add or replace an enchantment in active Mod load order. |
| <!-- ccb-lua-function:CcbPlatformContent.upsert_item --><code>CcbPlatformContent.upsert_item(definition)</code> | <code>definition</code>: <code>ItemDefinition</code> | <code>nil</code> | Register a complete item or template at this Mod's load position, replacing the existing definition if present. |
| <!-- ccb-lua-function:CcbPlatformContent.upsert_item_group --><code>CcbPlatformContent.upsert_item_group(definition)</code> | <code>definition</code>: <code>ItemGroupDefinition</code> — Complete group definition. Adds it when absent or replaces it at the owning Mod's load position when present. | <code>nil</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.upsert_json_flag --><code>CcbPlatformContent.upsert_json_flag(definition)</code> | <code>definition</code>: <code>JsonFlagDefinition</code> | <code>nil</code> | Registers a shared flag, replacing an earlier Mod's definition if present. |
| <!-- ccb-lua-function:CcbPlatformContent.upsert_spell --><code>CcbPlatformContent.upsert_spell(definition)</code> | <code>definition</code>: <code>SpellDefinition</code> | <code>nil</code> | Add a spell or replace a definition from the same or an earlier source in Mod load order. |
| <!-- ccb-lua-function:CcbPlatformContent.upsert_uncraft --><code>CcbPlatformContent.upsert_uncraft(definition)</code> | <code>definition</code>: <code>RecipeDefinition</code> — A recipe with `uncraft = true`. | <code>nil</code> | Registers a disassembly definition even if another loaded Mod already defines the result. Nonempty inline requirements replace the matching groups from the previous definition. |

#### Other Helpers and Operations (22)

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:CcbPlatformContent.add --><code>CcbPlatformContent.add(definition)</code> | <code>definition</code>: <code>PlatformContentDefinition</code> | <code>nil</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.add_nested_mapgen --><code>CcbPlatformContent.add_nested_mapgen(options)</code> | <code>options</code>: <code>NestedMapgenOptions</code> | <code>nil</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.add_update_mapgen --><code>CcbPlatformContent.add_update_mapgen(options)</code> | <code>options</code>: <code>UpdateMapgenOptions</code> | <code>nil</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.append_speech_pool --><code>CcbPlatformContent.append_speech_pool(definition)</code> | <code>definition</code>: <code>SpeechPoolDefinition</code> | <code>nil</code> | Appends lines in Mod load order, retaining repeated lines as separate entries. |
| <!-- ccb-lua-function:CcbPlatformContent.bind_monster_death --><code>CcbPlatformContent.bind_monster_death(monster_id, handler_id)</code> | <code>monster_id</code>: <code>string</code> — Native or same-transaction Monster id.<br><code>handler_id</code>: <code>string</code> — Named handler receiving a CcbMonsterDefinitionDeathPayload. | <code>nil</code> | Bind an existing monster's Lua death callback without redefining its native stats, attacks, or corpse rules. |
| <!-- ccb-lua-function:CcbPlatformContent.edit --><code>CcbPlatformContent.edit(definition)</code> | <code>definition</code>: <code>PlatformContentDefinition</code> — Clone of a definition staged earlier by this Mod. | <code>nil</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.extend_item_group --><code>CcbPlatformContent.extend_item_group(definition)</code> | <code>definition</code>: <code>ItemGroupDefinition</code> — Entry-only patch for an existing group of the same kind; preserves prior entries and rolls back transactionally. | <code>nil</code> | none |
| <!-- ccb-lua-function:CcbPlatformContent.extend_monster_group --><code>CcbPlatformContent.extend_monster_group(definition)</code> | <code>definition</code>: <code>MonsterGroupDefinition</code> | <code>nil</code> | Append entries to an existing group at the owning Mod's load position. An explicit default replaces the earlier default. |
| <!-- ccb-lua-function:CcbPlatformContent.extend_overmap_special_flags --><code>CcbPlatformContent.extend_overmap_special_flags(id, flags)</code> | <code>id</code>: <code>string</code> — Existing overmap special ID.<br><code>flags</code>: <code>string[]</code> — Non-empty list of flags to append. | <code>nil</code> | At bootstrap, append flags to a native special or one staged by this Mod. |
| <!-- ccb-lua-function:CcbPlatformContent.extend_sidebar --><code>CcbPlatformContent.extend_sidebar(id, children)</code> | <code>id</code>: <code>string</code><br><code>children</code>: <code>string[]</code> | <code>nil</code> | Append widgets to a sidebar at the owning Mod's load position. |
| <!-- ccb-lua-function:CcbPlatformContent.gendered_line --><code>CcbPlatformContent.gendered_line(text, participants)</code> | <code>text</code>: <code>string</code><br><code>participants</code>: <code>StaticDialogueParticipant[]</code> | <code>StaticDialogueGenderedLine</code> | Record literal gendered dialogue text for native translation at display time. |
| <!-- ccb-lua-function:CcbPlatformContent.is_mod_active --><code>CcbPlatformContent.is_mod_active(mod_id)</code> | <code>mod_id</code>: <code>string</code> | <code>boolean</code> | Check a selected Mod by its stable ID, including data-only Mods. Available during entry loading. A script reload uses the same selection as the loaded world. |
| <!-- ccb-lua-function:CcbPlatformContent.merge_requirement --><code>CcbPlatformContent.merge_requirement(definition, alternatives)</code> | <code>definition</code>: <code>RequirementDefinition</code><br><code>alternatives?</code>: <code>RequirementDefinition</code> | <code>nil</code> | Define or change a crafting requirement in Mod load order. Supplied component, tool and quality lists replace the corresponding groups. Omitted lists leave their groups intact. The optional second builder adds choices by group position and has no id or name. |
| <!-- ccb-lua-function:CcbPlatformContent.patch_overmap_terrain --><code>CcbPlatformContent.patch_overmap_terrain(options)</code> | <code>options</code>: <code>OvermapTerrainPatchOptions</code> | <code>nil</code> | Apply an inherited terrain patch at the Mod's native data load position. |
| <!-- ccb-lua-function:CcbPlatformContent.patch_profession --><code>CcbPlatformContent.patch_profession(id, options)</code> | <code>id</code>: <code>string</code><br><code>options</code>: <code>ProfessionPatchOptions</code> | <code>nil</code> | Update the requested fields of the existing profession. |
| <!-- ccb-lua-function:CcbPlatformContent.plural_text --><code>CcbPlatformContent.plural_text(singular, plural, context)</code> | <code>singular</code>: <code>string</code> — Nonempty source text without NUL.<br><code>plural</code>: <code>string</code> — Nonempty plural source text without NUL.<br><code>context?</code>: <code>string</code> — Translation context without NUL. | <code>LocalizedText</code> | Mark singular/plural static content text. Translation is deferred until native display. |
| <!-- ccb-lua-function:CcbPlatformContent.replace --><code>CcbPlatformContent.replace(definition)</code> | <code>definition</code>: <code>PlatformContentDefinition</code> | <code>nil</code> | Scenario blacklists replace the earlier list at the owning Mod's load position. |
| <!-- ccb-lua-function:CcbPlatformContent.retire_recipe --><code>CcbPlatformContent.retire_recipe(id, result)</code> | <code>id</code>: <code>string</code> — Stable recipe ID.<br><code>result</code>: <code>string</code> — Result item ID associated with the retired recipe. | <code>nil</code> | Retire a recipe in normal Mod load order. Retains its ID and result for native lookup. |
| <!-- ccb-lua-function:CcbPlatformContent.set_martial_art_handler --><code>CcbPlatformContent.set_martial_art_handler(id, phase, handler_id)</code> | <code>id</code>: <code>string</code> — Stable style ID.<br><code>phase</code>: <code>CcbMartialArtPhase</code><br><code>handler_id</code>: <code>string</code> — Named handler receiving CcbMartialArtPhaseContext. | <code>nil</code> | Set one lifecycle callback on an already loaded style from an ordered data file. After native effects for the phase, invoke the named handler from this Mod's runtime. |
| <!-- ccb-lua-function:CcbPlatformContent.text --><code>CcbPlatformContent.text(text, context)</code> | <code>text</code>: <code>string</code> — Nonempty source text without NUL.<br><code>context?</code>: <code>string</code> — Translation context without NUL. | <code>LocalizedText</code> | Mark static content text for deferred translation, including after language changes. |
| <!-- ccb-lua-function:CcbPlatformContent.text_without_extraction --><code>CcbPlatformContent.text_without_extraction(singular, plural, context)</code> | <code>singular</code>: <code>string</code><br><code>plural?</code>: <code>string</code><br><code>context?</code>: <code>string</code> | <code>LocalizedText</code> | Create a native translation value whose source forms are omitted from catalog extraction. |
| <!-- ccb-lua-function:CcbPlatformContent.upsert --><code>CcbPlatformContent.upsert(definition)</code> | <code>definition</code>: <code>PlatformContentDefinition</code> | <code>nil</code> | Registers a definition at this Mod's load position, adding it when absent or replacing an earlier definition when present. |

### ScriptMapgenContext

<!-- ccb-lua-class:ScriptMapgenContext -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:13528</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13528)

Callback-scoped mapgen transaction context. A callback transaction failure automatically rolls back its mapgen mutations. Ordinary `services` write operations are prohibited from mapgen callbacks; use this context's transactional operations instead.

**Methods and Functions (58):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:ScriptMapgenContext.above --><code>ScriptMapgenContext:above()</code> | none | <code>GameId</code> | none |
| <!-- ccb-lua-function:ScriptMapgenContext.add_computer_chat_topic --><code>ScriptMapgenContext:add_computer_chat_topic(x, y, topic_id)</code> | <code>x</code>: <code>integer</code><br><code>y</code>: <code>integer</code><br><code>topic_id</code>: <code>string</code> | <code>nil</code> | none |
| <!-- ccb-lua-function:ScriptMapgenContext.add_computer_failure --><code>ScriptMapgenContext:add_computer_failure(x, y, failure)</code> | <code>x</code>: <code>integer</code><br><code>y</code>: <code>integer</code><br><code>failure</code>: <code>string</code> | <code>nil</code> | none |
| <!-- ccb-lua-function:ScriptMapgenContext.add_computer_option --><code>ScriptMapgenContext:add_computer_option(x, y, name, action, security)</code> | <code>x</code>: <code>integer</code><br><code>y</code>: <code>integer</code><br><code>name</code>: <code>string</code><br><code>action</code>: <code>string</code><br><code>security</code>: <code>integer</code> | <code>nil</code> | none |
| <!-- ccb-lua-function:ScriptMapgenContext.add_field --><code>ScriptMapgenContext:add_field(x, y, field_id, intensity, age_turns)</code> | <code>x</code>: <code>integer</code><br><code>y</code>: <code>integer</code><br><code>field_id</code>: <code>string</code><br><code>intensity</code>: <code>integer</code><br><code>age_turns</code>: <code>integer</code> | <code>boolean</code> | none |
| <!-- ccb-lua-function:ScriptMapgenContext.below --><code>ScriptMapgenContext:below()</code> | none | <code>GameId</code> | none |
| <!-- ccb-lua-function:ScriptMapgenContext.east --><code>ScriptMapgenContext:east()</code> | none | <code>GameId</code> | none |
| <!-- ccb-lua-function:ScriptMapgenContext.fill_groundcover --><code>ScriptMapgenContext:fill_groundcover()</code> | none | <code>nil</code> | none |
| <!-- ccb-lua-function:ScriptMapgenContext.furniture_at --><code>ScriptMapgenContext:furniture_at(x, y)</code> | <code>x</code>: <code>integer</code><br><code>y</code>: <code>integer</code> | <code>GameId&#124;nil</code> | none |
| <!-- ccb-lua-function:ScriptMapgenContext.get_direction --><code>ScriptMapgenContext:get_direction(index)</code> | <code>index</code>: <code>integer</code> | <code>integer</code> | none |
| <!-- ccb-lua-function:ScriptMapgenContext.get_nesw --><code>ScriptMapgenContext:get_nesw(index)</code> | <code>index</code>: <code>integer</code> | <code>GameId</code> | none |
| <!-- ccb-lua-function:ScriptMapgenContext.get_rot_suffix --><code>ScriptMapgenContext:get_rot_suffix()</code> | none | <code>string</code> | none |
| <!-- ccb-lua-function:ScriptMapgenContext.get_rotation --><code>ScriptMapgenContext:get_rotation()</code> | none | <code>integer</code> | none |
| <!-- ccb-lua-function:ScriptMapgenContext.id --><code>ScriptMapgenContext:id()</code> | none | <code>GameId</code> | none |
| <!-- ccb-lua-function:ScriptMapgenContext.make_rubble --><code>ScriptMapgenContext:make_rubble(x, y, furniture_id, items, floor_terrain_id, overwrite)</code> | <code>x</code>: <code>integer</code><br><code>y</code>: <code>integer</code><br><code>furniture_id</code>: <code>string</code><br><code>items</code>: <code>boolean</code><br><code>floor_terrain_id</code>: <code>string</code><br><code>overwrite</code>: <code>boolean</code> | <code>nil</code> | none |
| <!-- ccb-lua-function:ScriptMapgenContext.neast --><code>ScriptMapgenContext:neast()</code> | none | <code>GameId</code> | none |
| <!-- ccb-lua-function:ScriptMapgenContext.north --><code>ScriptMapgenContext:north()</code> | none | <code>GameId</code> | none |
| <!-- ccb-lua-function:ScriptMapgenContext.nwest --><code>ScriptMapgenContext:nwest()</code> | none | <code>GameId</code> | none |
| <!-- ccb-lua-function:ScriptMapgenContext.operations_remaining --><code>ScriptMapgenContext:operations_remaining()</code> | none | <code>integer</code> | none |
| <!-- ccb-lua-function:ScriptMapgenContext.operations_used --><code>ScriptMapgenContext:operations_used()</code> | none | <code>integer</code> | none |
| <!-- ccb-lua-function:ScriptMapgenContext.place_computer --><code>ScriptMapgenContext:place_computer(x, y, name, security, access_denied, mission_target)</code> | <code>x</code>: <code>integer</code><br><code>y</code>: <code>integer</code><br><code>name</code>: <code>string</code><br><code>security</code>: <code>integer</code><br><code>access_denied</code>: <code>string</code><br><code>mission_target</code>: <code>boolean</code> | <code>boolean</code> | none |
| <!-- ccb-lua-function:ScriptMapgenContext.place_corpse --><code>ScriptMapgenContext:place_corpse(x, y, monster_id, age_days)</code> | <code>x</code>: <code>integer</code><br><code>y</code>: <code>integer</code><br><code>monster_id</code>: <code>string</code><br><code>age_days</code>: <code>integer</code> | <code>nil</code> | none |
| <!-- ccb-lua-function:ScriptMapgenContext.place_corpse_from_group --><code>ScriptMapgenContext:place_corpse_from_group(x, y, group_id, age_days)</code> | <code>x</code>: <code>integer</code><br><code>y</code>: <code>integer</code><br><code>group_id</code>: <code>string</code><br><code>age_days</code>: <code>integer</code> | <code>nil</code> | none |
| <!-- ccb-lua-function:ScriptMapgenContext.place_gas_pump --><code>ScriptMapgenContext:place_gas_pump(x, y, charges, fuel_id)</code> | <code>x</code>: <code>integer</code><br><code>y</code>: <code>integer</code><br><code>charges</code>: <code>integer</code><br><code>fuel_id</code>: <code>string</code> | <code>nil</code> | none |
| <!-- ccb-lua-function:ScriptMapgenContext.place_item --><code>ScriptMapgenContext:place_item(x, y, item_id, quantity, charges, faction_id)</code> | <code>x</code>: <code>integer</code><br><code>y</code>: <code>integer</code><br><code>item_id</code>: <code>string</code><br><code>quantity</code>: <code>integer</code><br><code>charges</code>: <code>integer</code><br><code>faction_id</code>: <code>string</code> | <code>nil</code> | none |
| <!-- ccb-lua-function:ScriptMapgenContext.place_item_group --><code>ScriptMapgenContext:place_item_group(x1, y1, x2, y2, group_id, chance, faction_id)</code> | <code>x1</code>: <code>integer</code><br><code>y1</code>: <code>integer</code><br><code>x2</code>: <code>integer</code><br><code>y2</code>: <code>integer</code><br><code>group_id</code>: <code>string</code><br><code>chance</code>: <code>integer</code><br><code>faction_id</code>: <code>string</code> | <code>nil</code> | none |
| <!-- ccb-lua-function:ScriptMapgenContext.place_liquid --><code>ScriptMapgenContext:place_liquid(x, y, item_id, charges)</code> | <code>x</code>: <code>integer</code><br><code>y</code>: <code>integer</code><br><code>item_id</code>: <code>string</code><br><code>charges</code>: <code>integer</code> | <code>nil</code> | none |
| <!-- ccb-lua-function:ScriptMapgenContext.place_monster --><code>ScriptMapgenContext:place_monster(x, y, monster_id, count, friendly, name, mission_target)</code> | <code>x</code>: <code>integer</code><br><code>y</code>: <code>integer</code><br><code>monster_id</code>: <code>string</code><br><code>count</code>: <code>integer</code><br><code>friendly</code>: <code>boolean</code><br><code>name</code>: <code>string</code><br><code>mission_target</code>: <code>boolean</code> | <code>nil</code> | none |
| <!-- ccb-lua-function:ScriptMapgenContext.place_monster_group --><code>ScriptMapgenContext:place_monster_group(x1, y1, x2, y2, group_id, chance, density, individual, friendly, name, mission_target)</code> | <code>x1</code>: <code>integer</code><br><code>y1</code>: <code>integer</code><br><code>x2</code>: <code>integer</code><br><code>y2</code>: <code>integer</code><br><code>group_id</code>: <code>string</code><br><code>chance</code>: <code>integer</code><br><code>density</code>: <code>number</code><br><code>individual</code>: <code>boolean</code><br><code>friendly</code>: <code>boolean</code><br><code>name</code>: <code>string</code><br><code>mission_target</code>: <code>boolean</code> | <code>nil</code> | none |
| <!-- ccb-lua-function:ScriptMapgenContext.place_sealed_item --><code>ScriptMapgenContext:place_sealed_item(x, y, furniture_id, item_id, quantity, charges, item_group_name, item_group_chance, faction_id)</code> | <code>x</code>: <code>integer</code><br><code>y</code>: <code>integer</code><br><code>furniture_id</code>: <code>string</code><br><code>item_id</code>: <code>string</code><br><code>quantity</code>: <code>integer</code><br><code>charges</code>: <code>integer</code><br><code>item_group_name</code>: <code>string</code><br><code>item_group_chance</code>: <code>integer</code><br><code>faction_id</code>: <code>string</code> | <code>nil</code> | none |
| <!-- ccb-lua-function:ScriptMapgenContext.place_sign --><code>ScriptMapgenContext:place_sign(x, y, text, furniture_id)</code> | <code>x</code>: <code>integer</code><br><code>y</code>: <code>integer</code><br><code>text</code>: <code>string</code><br><code>furniture_id</code>: <code>string</code> | <code>nil</code> | none |
| <!-- ccb-lua-function:ScriptMapgenContext.place_toilet --><code>ScriptMapgenContext:place_toilet(x, y, charges)</code> | <code>x</code>: <code>integer</code><br><code>y</code>: <code>integer</code><br><code>charges</code>: <code>integer</code> | <code>nil</code> | none |
| <!-- ccb-lua-function:ScriptMapgenContext.place_vending_machine --><code>ScriptMapgenContext:place_vending_machine(x, y, item_group_id, reinforced, lootable, powered, networked)</code> | <code>x</code>: <code>integer</code><br><code>y</code>: <code>integer</code><br><code>item_group_id</code>: <code>string</code><br><code>reinforced</code>: <code>boolean</code><br><code>lootable</code>: <code>boolean</code><br><code>powered</code>: <code>boolean</code><br><code>networked</code>: <code>boolean</code> | <code>nil</code> | none |
| <!-- ccb-lua-function:ScriptMapgenContext.queue_npc --><code>ScriptMapgenContext:queue_npc(x, y, template_id, unique_id)</code> | <code>x</code>: <code>integer</code> — Local x, 0..23.<br><code>y</code>: <code>integer</code> — Local y, 0..23.<br><code>template_id</code>: <code>string</code> — Existing NPC template ID.<br><code>unique_id</code>: <code>string</code> — Empty, or a unique ID of at most 256 non-NUL bytes. | <code>nil</code> | Stage a native static NPC; published only after this map callback commits. At most 128 NPC requests per context. Existing unique IDs are skipped at publication. Callback failure discards all requests; this method does not return a live NPC handle. Native publication errors are logged without rolling back the already committed map. |
| <!-- ccb-lua-function:ScriptMapgenContext.queue_point --><code>ScriptMapgenContext:queue_point(name, x, y)</code> | <code>name</code>: <code>string</code><br><code>x</code>: <code>integer</code><br><code>y</code>: <code>integer</code> | <code>nil</code> | none |
| <!-- ccb-lua-function:ScriptMapgenContext.queue_zone --><code>ScriptMapgenContext:queue_zone(x1, y1, x2, y2, zone_type, faction, name, filter)</code> | <code>x1</code>: <code>integer</code> — Local start x, 0..23.<br><code>y1</code>: <code>integer</code> — Local start y, 0..23.<br><code>x2</code>: <code>integer</code> — Local end x, x1..23.<br><code>y2</code>: <code>integer</code> — Local end y, y1..23.<br><code>zone_type</code>: <code>string</code> — Existing zone type ID.<br><code>faction</code>: <code>string</code> — Existing faction ID.<br><code>name</code>: <code>string</code> — At most 4096 non-NUL bytes.<br><code>filter</code>: <code>string</code> — Empty, or at most 4096 non-NUL bytes for a custom loot zone. | <code>nil</code> | Stage a global zone; published before queued NPCs, only after the map callback commits. At most 128 zone requests per context; no vehicle binding or personal zones. Native publication errors are logged without rolling back the already committed map. |
| <!-- ccb-lua-function:ScriptMapgenContext.random_chance --><code>ScriptMapgenContext:random_chance(numerator, denominator)</code> | <code>numerator</code>: <code>integer</code><br><code>denominator</code>: <code>integer</code> | <code>boolean</code> | none |
| <!-- ccb-lua-function:ScriptMapgenContext.random_int --><code>ScriptMapgenContext:random_int(minimum, maximum)</code> | <code>minimum</code>: <code>integer</code><br><code>maximum</code>: <code>integer</code> | <code>integer</code> | none |
| <!-- ccb-lua-function:ScriptMapgenContext.remove_field --><code>ScriptMapgenContext:remove_field(x, y, field_id)</code> | <code>x</code>: <code>integer</code><br><code>y</code>: <code>integer</code><br><code>field_id</code>: <code>string</code> | <code>boolean</code> | none |
| <!-- ccb-lua-function:ScriptMapgenContext.reset --><code>ScriptMapgenContext:reset(terrain_id)</code> | <code>terrain_id</code>: <code>string</code> | <code>nil</code> | none |
| <!-- ccb-lua-function:ScriptMapgenContext.seast --><code>ScriptMapgenContext:seast()</code> | none | <code>GameId</code> | none |
| <!-- ccb-lua-function:ScriptMapgenContext.set_computer_access_handler --><code>ScriptMapgenContext:set_computer_access_handler(x, y, handler_id)</code> | <code>x</code>: <code>integer</code><br><code>y</code>: <code>integer</code><br><code>handler_id</code>: <code>string</code> | <code>nil</code> | none |
| <!-- ccb-lua-function:ScriptMapgenContext.set_dir --><code>ScriptMapgenContext:set_dir(index, value)</code> | <code>index</code>: <code>integer</code><br><code>value</code>: <code>integer</code> | <code>nil</code> | none |
| <!-- ccb-lua-function:ScriptMapgenContext.set_furniture --><code>ScriptMapgenContext:set_furniture(x, y, id)</code> | <code>x</code>: <code>integer</code><br><code>y</code>: <code>integer</code><br><code>id</code>: <code>GameId&#124;nil</code> | <code>boolean</code> | none |
| <!-- ccb-lua-function:ScriptMapgenContext.set_furniture_id --><code>ScriptMapgenContext:set_furniture_id(x, y, id)</code> | <code>x</code>: <code>integer</code><br><code>y</code>: <code>integer</code><br><code>id</code>: <code>string</code> | <code>boolean</code> | none |
| <!-- ccb-lua-function:ScriptMapgenContext.set_graffiti --><code>ScriptMapgenContext:set_graffiti(x, y, text)</code> | <code>x</code>: <code>integer</code><br><code>y</code>: <code>integer</code><br><code>text</code>: <code>string</code> | <code>nil</code> | none |
| <!-- ccb-lua-function:ScriptMapgenContext.set_item_faction --><code>ScriptMapgenContext:set_item_faction(x1, y1, x2, y2, faction)</code> | <code>x1</code>: <code>integer</code> — Local start x, 0..23.<br><code>y1</code>: <code>integer</code> — Local start y, 0..23.<br><code>x2</code>: <code>integer</code> — Local end x, x1..23.<br><code>y2</code>: <code>integer</code> — Local end y, y1..23.<br><code>faction</code>: <code>string</code> — Existing non-empty faction ID. | <code>nil</code> | Assign ownership to ground items and their contents within the current OMT. Does not change vehicles, vehicle cargo, NPCs, furniture or terrain. Uses the submap transaction, so callback failure restores prior ownership. Consumes one operation per tile and per top-level item, reserved before any change. |
| <!-- ccb-lua-function:ScriptMapgenContext.set_terrain --><code>ScriptMapgenContext:set_terrain(x, y, id)</code> | <code>x</code>: <code>integer</code><br><code>y</code>: <code>integer</code><br><code>id</code>: <code>GameId</code> | <code>boolean</code> | none |
| <!-- ccb-lua-function:ScriptMapgenContext.set_terrain_id --><code>ScriptMapgenContext:set_terrain_id(x, y, id)</code> | <code>x</code>: <code>integer</code><br><code>y</code>: <code>integer</code><br><code>id</code>: <code>string</code> | <code>boolean</code> | none |
| <!-- ccb-lua-function:ScriptMapgenContext.set_trap --><code>ScriptMapgenContext:set_trap(x, y, id)</code> | <code>x</code>: <code>integer</code><br><code>y</code>: <code>integer</code><br><code>id</code>: <code>GameId&#124;nil</code> | <code>boolean</code> | none |
| <!-- ccb-lua-function:ScriptMapgenContext.set_trap_id --><code>ScriptMapgenContext:set_trap_id(x, y, id)</code> | <code>x</code>: <code>integer</code><br><code>y</code>: <code>integer</code><br><code>id</code>: <code>string</code> | <code>boolean</code> | none |
| <!-- ccb-lua-function:ScriptMapgenContext.south --><code>ScriptMapgenContext:south()</code> | none | <code>GameId</code> | none |
| <!-- ccb-lua-function:ScriptMapgenContext.swest --><code>ScriptMapgenContext:swest()</code> | none | <code>GameId</code> | none |
| <!-- ccb-lua-function:ScriptMapgenContext.terrain_at --><code>ScriptMapgenContext:terrain_at(x, y)</code> | <code>x</code>: <code>integer</code><br><code>y</code>: <code>integer</code> | <code>GameId</code> | none |
| <!-- ccb-lua-function:ScriptMapgenContext.trap_at --><code>ScriptMapgenContext:trap_at(x, y)</code> | <code>x</code>: <code>integer</code><br><code>y</code>: <code>integer</code> | <code>GameId&#124;nil</code> | none |
| <!-- ccb-lua-function:ScriptMapgenContext.valid --><code>ScriptMapgenContext:valid()</code> | none | <code>boolean</code> | none |
| <!-- ccb-lua-function:ScriptMapgenContext.west --><code>ScriptMapgenContext:west()</code> | none | <code>GameId</code> | none |
| <!-- ccb-lua-function:ScriptMapgenContext.zlevel --><code>ScriptMapgenContext:zlevel()</code> | none | <code>integer</code> | none |

### MapgenPatch

<!-- ccb-lua-class:MapgenPatch -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:13910</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13910)

**Methods and Functions (14):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:MapgenPatch.clear_items --><code>MapgenPatch:clear_items(x1, y1, x2, y2)</code> | <code>x1</code>: <code>integer</code><br><code>y1</code>: <code>integer</code><br><code>x2</code>: <code>integer</code><br><code>y2</code>: <code>integer</code> | <code>nil</code> | Clear items in an inclusive local rectangle. Uses native mapgen collision checks. |
| <!-- ccb-lua-function:MapgenPatch.erase_before_terrain --><code>MapgenPatch:erase_before_terrain()</code> | none | <code>nil</code> | Erase furniture, traps and items on squares where this patch places terrain. |
| <!-- ccb-lua-function:MapgenPatch.furniture --><code>MapgenPatch:furniture(x, y, id)</code> | <code>x</code>: <code>MapgenPatchRange</code> — OMT-local x coordinate or inclusive range.<br><code>y</code>: <code>MapgenPatchRange</code> — OMT-local y coordinate or inclusive range.<br><code>id</code>: <code>string&#124;MapgenPatchChoices</code> — Native furniture ID or weighted choices. | <code>nil</code> | none |
| <!-- ccb-lua-function:MapgenPatch.keep_orientation --><code>MapgenPatch:keep_orientation()</code> | none | <code>nil</code> | Apply local coordinates in the OMT's fixed orientation. |
| <!-- ccb-lua-function:MapgenPatch.place_item_group --><code>MapgenPatch:place_item_group(group, x, y, options)</code> | <code>group</code>: <code>string</code> — Native item group ID.<br><code>x</code>: <code>MapgenPatchRange</code><br><code>y</code>: <code>MapgenPatchRange</code><br><code>options?</code>: <code>MapgenPatchItemGroupOptions</code> | <code>nil</code> | Sample a native item group within this inclusive local rectangle. |
| <!-- ccb-lua-function:MapgenPatch.preserve_tile_contents --><code>MapgenPatch:preserve_tile_contents()</code> | none | <code>nil</code> | Keep existing furniture, traps and items when placing terrain. |
| <!-- ccb-lua-function:MapgenPatch.remove_npc --><code>MapgenPatch:remove_npc(template, unique_id)</code> | <code>template</code>: <code>string</code> — Native NPC template ID.<br><code>unique_id</code>: <code>string</code> — Native unique NPC id. | <code>nil</code> | Remove live NPCs in the updated OMT matching both identities. |
| <!-- ccb-lua-function:MapgenPatch.set_faction_owner --><code>MapgenPatch:set_faction_owner(faction, x, y)</code> | <code>faction</code>: <code>string</code> — Native faction ID.<br><code>x</code>: <code>MapgenPatchRange</code><br><code>y</code>: <code>MapgenPatchRange</code> | <code>nil</code> | Assign native faction ownership to items and vehicles in an inclusive local rectangle. |
| <!-- ccb-lua-function:MapgenPatch.spawn_group --><code>MapgenPatch:spawn_group(group, x, y, options)</code> | <code>group</code>: <code>string</code> — Native monster-group ID. Uses native single-monster mapgen selection and density rules.<br><code>x</code>: <code>MapgenPatchRange</code><br><code>y</code>: <code>MapgenPatchRange</code><br><code>options?</code>: <code>MapgenPatchMonsterOptions</code> | <code>nil</code> | none |
| <!-- ccb-lua-function:MapgenPatch.spawn_monster --><code>MapgenPatch:spawn_monster(monster, x, y, options)</code> | <code>monster</code>: <code>string</code> — Native monster type ID.<br><code>x</code>: <code>MapgenPatchRange</code><br><code>y</code>: <code>MapgenPatchRange</code><br><code>options?</code>: <code>MapgenPatchMonsterSpawnOptions</code> | <code>nil</code> | none |
| <!-- ccb-lua-function:MapgenPatch.spawn_npc --><code>MapgenPatch:spawn_npc(template, x, y, options)</code> | <code>template</code>: <code>string</code> — Native NPC template ID.<br><code>x</code>: <code>MapgenPatchRange</code><br><code>y</code>: <code>MapgenPatchRange</code><br><code>options?</code>: <code>MapgenPatchNpcOptions</code> | <code>nil</code> | none |
| <!-- ccb-lua-function:MapgenPatch.stamp --><code>MapgenPatch:stamp(layout, x, y, options)</code> | <code>layout</code>: <code>MapgenPatch</code><br><code>x</code>: <code>MapgenPatchRange</code><br><code>y</code>: <code>MapgenPatchRange</code><br><code>options?</code>: <code>MapgenPatchStampOptions</code> | <code>nil</code> | Place a snapshot of another patch in the native nested placement phase. |
| <!-- ccb-lua-function:MapgenPatch.stamp_named --><code>MapgenPatch:stamp_named(id, x, y, z)</code> | <code>id</code>: <code>string&#124;MapgenPatchChoices</code> — Native nested IDs; `null` skips placement.<br><code>x</code>: <code>MapgenPatchRange</code><br><code>y</code>: <code>MapgenPatchRange</code><br><code>z?</code>: <code>integer</code> — Z-level offset. Defaults to zero. | <code>nil</code> | Choose a registered nested mapgen before sampling its native variants. |
| <!-- ccb-lua-function:MapgenPatch.terrain --><code>MapgenPatch:terrain(x, y, id)</code> | <code>x</code>: <code>MapgenPatchRange</code> — OMT-local x coordinate or inclusive range.<br><code>y</code>: <code>MapgenPatchRange</code> — OMT-local y coordinate or inclusive range.<br><code>id</code>: <code>string&#124;MapgenPatchChoices</code> — Native terrain ID or weighted choices. | <code>nil</code> | none |

### AchievementDefinition

<!-- ccb-lua-class:AchievementDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:4795</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4795)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |

**Methods and Functions (1):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:AchievementDefinition.hidden_by --><code>AchievementDefinition:hidden_by(achievement_id)</code> | <code>achievement_id</code>: <code>string</code> — Achievement id hidden while this one is visible. | <code>AchievementDefinition</code> — self | none |

### AchievementDefinitionOptions

<!-- ccb-lua-class:AchievementDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:4789</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4789)

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable achievement id. |
| <code>name</code> | <code>string</code> | Player-facing achievement name. |
| <code>description?</code> | <code>string</code> | Achievement description. |
| <code>is_conduct?</code> | <code>boolean</code> | Whether this is a conduct tracked by the legacy conduct UI. |

### ActivityTypeDefinition

<!-- ccb-lua-class:ActivityTypeDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:4142</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4142)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |

**Methods and Functions (3):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:ActivityTypeDefinition.ignore --><code>ActivityTypeDefinition:ignore(distraction)</code> | <code>distraction</code>: <code>&#x27;noise&#x27;&#124;&#x27;pain&#x27;&#124;&#x27;attacked&#x27;&#124;&#x27;hostile_spotted_far&#x27;&#124;&#x27;hostile_spotted_near&#x27;&#124;&#x27;talked_to&#x27;&#124;&#x27;asthma&#x27;&#124;&#x27;motion_alarm&#x27;&#124;&#x27;weather_change&#x27;&#124;&#x27;portal_storm_popup&#x27;&#124;&#x27;eoc&#x27;&#124;&#x27;dangerous_field&#x27;&#124;&#x27;hunger&#x27;&#124;&#x27;thirst&#x27;&#124;&#x27;temperature&#x27;&#124;&#x27;mutation&#x27;&#124;&#x27;oxygen&#x27;&#124;&#x27;withdrawal&#x27;&#124;&#x27;craft_step_complete&#x27;</code> | <code>ActivityTypeDefinition</code> — self | none |
| <!-- ccb-lua-function:ActivityTypeDefinition.on_finish --><code>ActivityTypeDefinition:on_finish(handler_id)</code> | <code>handler_id</code>: <code>string</code> — Named callback registered with ccb.runtime.handler; it may return nil or ActivityPolicyResult. | <code>ActivityTypeDefinition</code> — self | none |
| <!-- ccb-lua-function:ActivityTypeDefinition.on_turn --><code>ActivityTypeDefinition:on_turn(handler_id)</code> | <code>handler_id</code>: <code>string</code> — Named callback registered with ccb.runtime.handler; it may return nil or ActivityPolicyResult. | <code>ActivityTypeDefinition</code> — self | none |

### ActivityTypeDefinitionOptions

<!-- ccb-lua-class:ActivityTypeDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:4109</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4109)

**Fields (13):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable native activity id. |
| <code>verb</code> | <code>string&#124;LocalizedText</code> | Player-facing progressive verb used by activity UI; plural text is rejected. |
| <code>rooted?</code> | <code>boolean</code> | Whether the character is rooted while the activity runs. |
| <code>interruptable?</code> | <code>boolean</code> | Whether gameplay may interrupt the activity; defaults to true. |
| <code>interruptable_with_keyboard?</code> | <code>boolean</code> | Whether keyboard input may interrupt it; defaults to true. |
| <code>based_on?</code> | <code>&#x27;time&#x27;&#124;&#x27;speed&#x27;&#124;&#x27;neither&#x27;</code> | Progress model; defaults to `speed`. |
| <code>can_resume?</code> | <code>boolean</code> | Whether compatible activities can resume this one; defaults to true. |
| <code>multi_activity?</code> | <code>boolean</code> | Whether it participates in multi-activity workflows. |
| <code>fetch_items_to_zone?</code> | <code>boolean</code> | Whether native fetching may supply the activity; defaults to true. |
| <code>refuel_fires?</code> | <code>boolean</code> | Whether native fire-refuelling support is enabled. |
| <code>auto_needs?</code> | <code>boolean</code> | Whether native auto-eat/drink support is enabled. |
| <code>mute_npc_completion?</code> | <code>boolean</code> | Suppress the NPC activity completion message. Defaults to false. |
| <code>activity_level?</code> | <code>number</code> | Positive finite native exertion multiplier; defaults to 1. |

### AddictionTypeDefinition

<!-- ccb-lua-class:AddictionTypeDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:3818</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3818)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |

**Methods and Functions (1):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:AddictionTypeDefinition.tick_policy --><code>AddictionTypeDefinition:tick_policy(handler_id)</code> | <code>handler_id</code>: <code>string</code> — Named callback registered with ccb.runtime.handler; it must return whether the tick produced an observable effect. | <code>AddictionTypeDefinition</code> — self | none |

### AddictionTypeDefinitionOptions

<!-- ccb-lua-class:AddictionTypeDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:3803</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3803)

**Fields (7):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable addiction-type id. |
| <code>name</code> | <code>string</code> | Player-facing withdrawal name. |
| <code>type_name</code> | <code>string</code> | Noun phrase completing “became addicted to …”. |
| <code>description</code> | <code>string</code> | Player-facing effects description. |
| <code>craving_morale?</code> | <code>string</code> | Native morale-type id used for cravings. |
| <code>sated_turns?</code> | <code>integer</code> | Default sated duration in turns. |
| <code>satisfying_effects?</code> | <code>string[]</code> | Effect type ids that satisfy cravings. |

### AmmoEffectDefinition

<!-- ccb-lua-class:AmmoEffectDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:3753</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3753)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |

**Methods and Functions (12):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:AmmoEffectDefinition.area_effect --><code>AmmoEffectDefinition:area_effect(options)</code> | <code>options</code>: <code>AmmoAreaEffectOptions</code> | <code>AmmoEffectDefinition</code> — self | none |
| <!-- ccb-lua-function:AmmoEffectDefinition.cast_spells_on_miss --><code>AmmoEffectDefinition:cast_spells_on_miss(enabled)</code> | <code>enabled?</code>: <code>boolean</code> — Defaults to true. | <code>AmmoEffectDefinition</code> — self | none |
| <!-- ccb-lua-function:AmmoEffectDefinition.emp --><code>AmmoEffectDefinition:emp()</code> | none | <code>AmmoEffectDefinition</code> — self | none |
| <!-- ccb-lua-function:AmmoEffectDefinition.explosion --><code>AmmoEffectDefinition:explosion(options)</code> | <code>options</code>: <code>AmmoExplosionOptions</code> | <code>AmmoEffectDefinition</code> — self | none |
| <!-- ccb-lua-function:AmmoEffectDefinition.field_burst --><code>AmmoEffectDefinition:field_burst(options)</code> | <code>options</code>: <code>AmmoFieldBurstOptions</code> | <code>AmmoEffectDefinition</code> — self | none |
| <!-- ccb-lua-function:AmmoEffectDefinition.flashbang --><code>AmmoEffectDefinition:flashbang()</code> | none | <code>AmmoEffectDefinition</code> — self | none |
| <!-- ccb-lua-function:AmmoEffectDefinition.foamcrete --><code>AmmoEffectDefinition:foamcrete()</code> | none | <code>AmmoEffectDefinition</code> — self | none |
| <!-- ccb-lua-function:AmmoEffectDefinition.impact_policy --><code>AmmoEffectDefinition:impact_policy(handler_id)</code> | <code>handler_id</code>: <code>string</code> — Named callback registered with ccb.runtime.handler. | <code>AmmoEffectDefinition</code> — self | none |
| <!-- ccb-lua-function:AmmoEffectDefinition.on_hit --><code>AmmoEffectDefinition:on_hit(options)</code> | <code>options</code>: <code>AmmoOnHitOptions</code> | <code>AmmoEffectDefinition</code> — self | none |
| <!-- ccb-lua-function:AmmoEffectDefinition.shrapnel --><code>AmmoEffectDefinition:shrapnel(options)</code> | <code>options</code>: <code>AmmoShrapnelOptions</code> — Must follow explosion(). | <code>AmmoEffectDefinition</code> — self | none |
| <!-- ccb-lua-function:AmmoEffectDefinition.spell --><code>AmmoEffectDefinition:spell(spell_id, options)</code> | <code>spell_id</code>: <code>string</code> — Native spell id.<br><code>options?</code>: <code>AmmoSpellOptions</code> | <code>AmmoEffectDefinition</code> — self | none |
| <!-- ccb-lua-function:AmmoEffectDefinition.trail --><code>AmmoEffectDefinition:trail(options)</code> | <code>options</code>: <code>AmmoTrailOptions</code> | <code>AmmoEffectDefinition</code> — self | none |

### AmmoEffectDefinitionOptions

<!-- ccb-lua-class:AmmoEffectDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:3691</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3691)

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable ammunition-effect id. |
| <code>trigger_chance?</code> | <code>integer</code> | Percentage chance, from zero through 100, that the recipe runs on impact. |

### AmmunitionTypeDefinition

<!-- ccb-lua-class:AmmunitionTypeDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:6384</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6384)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |

### AmmunitionTypeDefinitionOptions

<!-- ccb-lua-class:AmmunitionTypeDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:6379</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6379)

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable ammunition-family id. |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | Display name; defaults to id. Plural text is rejected. |
| <code>default_item?</code> | <code>string</code> | Default ammunition item id. |

### AnatomyDefinition

<!-- ccb-lua-class:AnatomyDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:3098</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3098)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |

**Methods and Functions (1):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:AnatomyDefinition.part --><code>AnatomyDefinition:part(body_part_id)</code> | <code>body_part_id</code>: <code>string</code> — Existing or same-transaction BodyPart id. | <code>AnatomyDefinition</code> — self | none |

### AnatomyDefinitionOptions

<!-- ccb-lua-class:AnatomyDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:3096</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3096)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable native anatomy id. |

### ArmorDefinitionOptions

<!-- ccb-lua-class:ArmorDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:1436</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L1436)

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>warmth?</code> | <code>integer</code> | Native signed-int warmth. Omission inherits; new armor defaults to zero. |
| <code>max_worn?</code> | <code>integer</code> | Native signed-int per-type wear limit. Omission inherits or retains the engine default. |

### ArmorPortionDefinitionOptions

<!-- ccb-lua-class:ArmorPortionDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:1445</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L1445)

**Fields (7):**

| Field | Type | Description |
| --- | --- | --- |
| <code>covers</code> | <code>string[]</code> | Body-part IDs covered by this portion. An empty array covers none. |
| <code>sub_parts?</code> | <code>string[]</code> | Explicit covered sub-body-part IDs. Omission retains native body-part expansion during finalization. |
| <code>encumbrance?</code> | <code>integer</code> | Native signed-int encumbrance; defaults to zero. |
| <code>coverage?</code> | <code>integer</code> | Native signed-int coverage; also supplies melee and ranged coverage. Vitals coverage retains the native zero default. |
| <code>materials?</code> | <code>string[]</code> | Native material IDs at full material coverage. |
| <code>material_thickness?</code> | <code>number</code> | Native average material thickness; defaults to zero. |
| <code>environmental_protection?</code> | <code>integer</code> | Native environmental protection; defaults to zero. |

### AsciiArtDefinition

<!-- ccb-lua-class:AsciiArtDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:3481</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3481)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |

**Methods and Functions (1):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:AsciiArtDefinition.line --><code>AsciiArtDefinition:line(text)</code> | <code>text</code>: <code>string</code> — One display line, at most 41 terminal cells after color tags are removed. | <code>AsciiArtDefinition</code> — self | none |

### AsciiArtDefinitionOptions

<!-- ccb-lua-class:AsciiArtDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:3478</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3478)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable ASCII-art id. |

### AttackVectorDefinition

<!-- ccb-lua-class:AttackVectorDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:4244</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4244)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |

**Methods and Functions (5):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:AttackVectorDefinition.contact --><code>AttackVectorDefinition:contact(sub_body_part_id)</code> | <code>sub_body_part_id</code>: <code>string</code> — Native SubBodyPart id used as the contact surface. | <code>AttackVectorDefinition</code> — self | none |
| <!-- ccb-lua-function:AttackVectorDefinition.forbids_flag --><code>AttackVectorDefinition:forbids_flag(flag_id)</code> | <code>flag_id</code>: <code>string</code> — Native character/body-part flag forbidden on an eligible limb. | <code>AttackVectorDefinition</code> — self | none |
| <!-- ccb-lua-function:AttackVectorDefinition.limb --><code>AttackVectorDefinition:limb(body_part_id)</code> | <code>body_part_id</code>: <code>string</code> — Native BodyPart id eligible to deliver the attack. | <code>AttackVectorDefinition</code> — self | none |
| <!-- ccb-lua-function:AttackVectorDefinition.requires_flag --><code>AttackVectorDefinition:requires_flag(flag_id)</code> | <code>flag_id</code>: <code>string</code> — Native character/body-part flag required on an eligible limb. | <code>AttackVectorDefinition</code> — self | none |
| <!-- ccb-lua-function:AttackVectorDefinition.requires_limb --><code>AttackVectorDefinition:requires_limb(kind, count)</code> | <code>kind</code>: <code>&#x27;head&#x27;&#124;&#x27;torso&#x27;&#124;&#x27;sensor&#x27;&#124;&#x27;mouth&#x27;&#124;&#x27;arm&#x27;&#124;&#x27;hand&#x27;&#124;&#x27;leg&#x27;&#124;&#x27;foot&#x27;&#124;&#x27;wing&#x27;&#124;&#x27;tail&#x27;&#124;&#x27;other&#x27;</code><br><code>count</code>: <code>integer</code> — Positive required number of healthy limbs of this anatomical kind. | <code>AttackVectorDefinition</code> — self | none |

### AttackVectorDefinitionOptions

<!-- ccb-lua-class:AttackVectorDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:4236</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4236)

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable attack-vector id. |
| <code>weapon?</code> | <code>boolean</code> | Whether this vector represents the wielded weapon. |
| <code>strict_limbs?</code> | <code>boolean</code> | Disable automatic substitution of anatomically similar parts. |
| <code>armor_bonus?</code> | <code>boolean</code> | Include worn unarmed-weapon damage; defaults to true. |
| <code>encumbrance_limit?</code> | <code>integer</code> | Maximum eligible limb encumbrance; defaults to 100. |
| <code>health_percent_limit?</code> | <code>integer</code> | Minimum eligible limb health percentage from zero through 100. |

### BashDamageProfileDefinition

<!-- ccb-lua-class:BashDamageProfileDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:3509</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3509)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |

**Methods and Functions (1):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:BashDamageProfileDefinition.factor --><code>BashDamageProfileDefinition:factor(damage_type_id, multiplier)</code> | <code>damage_type_id</code>: <code>string</code> — Native DamageType id.<br><code>multiplier</code>: <code>number</code> — Finite non-negative susceptibility multiplier. | <code>BashDamageProfileDefinition</code> — self | none |

### BashDamageProfileDefinitionOptions

<!-- ccb-lua-class:BashDamageProfileDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:3506</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3506)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable bash-damage profile id. |

### BehaviorDefinition

<!-- ccb-lua-class:BehaviorDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:2425</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2425)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |

**Methods and Functions (5):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:BehaviorDefinition.child --><code>BehaviorDefinition:child(behavior_id)</code> | <code>behavior_id</code>: <code>string</code> — Existing or same-transaction child behavior id. | <code>BehaviorDefinition</code> — self | none |
| <!-- ccb-lua-function:BehaviorDefinition.score --><code>BehaviorDefinition:score(handler_id, argument)</code> | <code>handler_id</code>: <code>string</code> — Named callback receiving BehaviorPolicyPayload and returning one finite native-range number.<br><code>argument?</code>: <code>string</code> — Bounded opaque argument passed to the callback. | <code>BehaviorDefinition</code> — self | none |
| <!-- ccb-lua-function:BehaviorDefinition.score_native --><code>BehaviorDefinition:score_native(predicate_id, argument)</code> | <code>predicate_id</code>: <code>string</code> — Registered native behavior score predicate.<br><code>argument?</code>: <code>string</code> — Bounded native predicate argument. | <code>BehaviorDefinition</code> — self | none |
| <!-- ccb-lua-function:BehaviorDefinition.when --><code>BehaviorDefinition:when(handler_id, argument, inverted)</code> | <code>handler_id</code>: <code>string</code> — Named callback receiving BehaviorPolicyPayload and returning one boolean.<br><code>argument?</code>: <code>string</code> — Bounded opaque argument passed to the callback.<br><code>inverted?</code>: <code>boolean</code> — Invert the callback result before traversal. | <code>BehaviorDefinition</code> — self | none |
| <!-- ccb-lua-function:BehaviorDefinition.when_native --><code>BehaviorDefinition:when_native(predicate_id, argument, inverted)</code> | <code>predicate_id</code>: <code>string</code> — Registered native behavior predicate.<br><code>argument?</code>: <code>string</code> — Bounded native predicate argument.<br><code>inverted?</code>: <code>boolean</code> — Invert the predicate result before traversal. | <code>BehaviorDefinition</code> — self | none |

### BehaviorDefinitionOptions

<!-- ccb-lua-class:BehaviorDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:2414</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2414)

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable native behavior-node id. |
| <code>strategy?</code> | <code>string</code> | Native traversal strategy for a branch node, such as `sequential`, `fallback`, or `utility`. |
| <code>goal?</code> | <code>string</code> | Goal selected by a leaf node; a definition must provide either this field or one or more child() calls, never both. |

### BionicDefinition

<!-- ccb-lua-class:BionicDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:6872</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6872)

**Fields (22):**

| Field | Type | Description |
| --- | --- | --- |
| <code>activation_spell</code> | <code>fun(self:BionicDefinition, options:CcbFakeSpellOptions):BionicDefinition</code> | none |
| <code>armor</code> | <code>any</code> | none |
| <code>auto_deactivate</code> | <code>any</code> | none |
| <code>available_upgrade</code> | <code>any</code> | none |
| <code>cancel_mutation</code> | <code>any</code> | none |
| <code>conflict_mutation</code> | <code>any</code> | none |
| <code>enchantment</code> | <code>any</code> | none |
| <code>encumbers</code> | <code>any</code> | none |
| <code>environment_protection</code> | <code>any</code> | none |
| <code>flag</code> | <code>any</code> | none |
| <code>fuel</code> | <code>any</code> | none |
| <code>give_mutation_when_removed</code> | <code>any</code> | none |
| <code>id</code> | <code>any</code> | none |
| <code>include_bionic</code> | <code>any</code> | none |
| <code>installable_weapon_flag</code> | <code>any</code> | none |
| <code>learn_spell</code> | <code>any</code> | none |
| <code>martial_art</code> | <code>any</code> | none |
| <code>occupies</code> | <code>any</code> | none |
| <code>passive_item</code> | <code>any</code> | none |
| <code>proficiency</code> | <code>any</code> | none |
| <code>replace_bodypart</code> | <code>any</code> | none |
| <code>toggled_item</code> | <code>any</code> | none |

### BionicDefinitionOptions

<!-- ccb-lua-class:BionicDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:7138</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7138)

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |
| <code>name</code> | <code>string&#124;LocalizedText</code> | none |
| <code>description</code> | <code>string&#124;LocalizedText</code> | none |
| <code>cant_remove_reason?</code> | <code>string&#124;LocalizedText</code> | none |
| <code>activation_spell?</code> | <code>CcbFakeSpellOptions</code> | none |
| <code>[string]</code> | <code>any</code> | none |

### BlacklistDefinition

<!-- ccb-lua-class:BlacklistDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:4813</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4813)

**Methods and Functions (3):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:BlacklistDefinition.category --><code>BlacklistDefinition:category(category_id)</code> | <code>category_id</code>: <code>string</code> | <code>BlacklistDefinition</code> — self | Add a native category to a monster blacklist or whitelist. |
| <!-- ccb-lua-function:BlacklistDefinition.entry --><code>BlacklistDefinition:entry(entry_id)</code> | <code>entry_id</code>: <code>string</code> — Native id added to the blacklist or whitelist. | <code>BlacklistDefinition</code> — self | none |
| <!-- ccb-lua-function:BlacklistDefinition.species --><code>BlacklistDefinition:species(species_id)</code> | <code>species_id</code>: <code>string</code> | <code>BlacklistDefinition</code> — self | Add a native species to a monster blacklist or whitelist. |

### BlacklistDefinitionOptions

<!-- ccb-lua-class:BlacklistDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:4808</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4808)

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>kind</code> | <code>&#x27;item&#x27;&#124;&#x27;trait&#x27;&#124;&#x27;monster&#x27;&#124;&#x27;scenario&#x27;&#124;&#x27;profession&#x27;&#124;&#x27;charge_removal&#x27;&#124;&#x27;temperature_removal&#x27;</code> | Native blacklist target kind. |
| <code>whitelist?</code> | <code>boolean</code> | Whether entries are whitelisted instead. |
| <code>exclusive?</code> | <code>boolean</code> | Only for monster whitelists. A populated exclusive whitelist blocks monsters not matched by an entry, category, or species. |

### BodyGraphDefinition

<!-- ccb-lua-class:BodyGraphDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:3118</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3118)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |

**Methods and Functions (2):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:BodyGraphDefinition.part --><code>BodyGraphDefinition:part(symbol, options)</code> | <code>symbol</code>: <code>string</code> — Unique one-cell graph symbol.<br><code>options</code>: <code>BodyGraphPartOptions</code> | <code>BodyGraphDefinition</code> — self | none |
| <!-- ccb-lua-function:BodyGraphDefinition.row --><code>BodyGraphDefinition:row(row, fill_row)</code> | <code>row</code>: <code>string</code> — One through 40 display cells; all rows use one width.<br><code>fill_row?</code>: <code>string</code> — Optional fill row of the same width; supply it for every row or none. | <code>BodyGraphDefinition</code> — self | none |

### BodyGraphDefinitionOptions

<!-- ccb-lua-class:BodyGraphDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:3111</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3111)

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable native body-graph id. |
| <code>parent_body_part?</code> | <code>string</code> | Existing or same-transaction BodyPart id. |
| <code>mirror?</code> | <code>string</code> | Existing or same-transaction BodyGraph id; mirrored graphs omit rows. |
| <code>label_fill?</code> | <code>string</code> | none |
| <code>fill_symbol?</code> | <code>string</code> | Exactly one display-cell glyph. |
| <code>fill_color?</code> | <code>string</code> | Native color name. |

### BodyPartDefinition

<!-- ccb-lua-class:BodyPartDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:3008</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3008)

**Fields (9):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |
| <code>name</code> | <code>fun(self:BodyPartDefinition, text:string&#124;LocalizedText):BodyPartDefinition</code> | none |
| <code>plural_name</code> | <code>fun(self:BodyPartDefinition, text:string&#124;LocalizedText):BodyPartDefinition</code> | none |
| <code>accusative</code> | <code>fun(self:BodyPartDefinition, text:string&#124;LocalizedText):BodyPartDefinition</code> | none |
| <code>plural_accusative</code> | <code>fun(self:BodyPartDefinition, text:string&#124;LocalizedText):BodyPartDefinition</code> | none |
| <code>heading</code> | <code>fun(self:BodyPartDefinition, text:string&#124;LocalizedText):BodyPartDefinition</code> | none |
| <code>plural_heading</code> | <code>fun(self:BodyPartDefinition, text:string&#124;LocalizedText):BodyPartDefinition</code> | none |
| <code>encumbrance_text</code> | <code>fun(self:BodyPartDefinition, text:string&#124;LocalizedText):BodyPartDefinition</code> | none |
| <code>hp_bar_text</code> | <code>fun(self:BodyPartDefinition, text:string&#124;LocalizedText):BodyPartDefinition</code> | none |

**Methods and Functions (11):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:BodyPartDefinition.armor --><code>BodyPartDefinition:armor(damage_type, amount)</code> | <code>damage_type</code>: <code>string</code><br><code>amount</code>: <code>number</code> | <code>BodyPartDefinition</code> — self | none |
| <!-- ccb-lua-function:BodyPartDefinition.conditional_flag --><code>BodyPartDefinition:conditional_flag(id)</code> | <code>id</code>: <code>string</code> — Conditional character flag. | <code>BodyPartDefinition</code> — self | none |
| <!-- ccb-lua-function:BodyPartDefinition.flag --><code>BodyPartDefinition:flag(flag_id)</code> | <code>flag_id</code>: <code>string</code> — Existing or same-transaction JsonFlag id. | <code>BodyPartDefinition</code> — self | none |
| <!-- ccb-lua-function:BodyPartDefinition.hit_effect --><code>BodyPartDefinition:hit_effect(definition)</code> | <code>definition</code>: <code>BodyPartHitEffect</code> | <code>BodyPartDefinition</code> — self | none |
| <!-- ccb-lua-function:BodyPartDefinition.limb_score --><code>BodyPartDefinition:limb_score(limb_score_id, score, maximum)</code> | <code>limb_score_id</code>: <code>string</code> — Existing or same-transaction LimbScore id.<br><code>score</code>: <code>number</code><br><code>maximum?</code>: <code>number</code> | <code>BodyPartDefinition</code> — self | none |
| <!-- ccb-lua-function:BodyPartDefinition.limb_type --><code>BodyPartDefinition:limb_type(kind, weight)</code> | <code>kind</code>: <code>&#x27;head&#x27;&#124;&#x27;torso&#x27;&#124;&#x27;sensor&#x27;&#124;&#x27;mouth&#x27;&#124;&#x27;arm&#x27;&#124;&#x27;hand&#x27;&#124;&#x27;leg&#x27;&#124;&#x27;foot&#x27;&#124;&#x27;wing&#x27;&#124;&#x27;tail&#x27;&#124;&#x27;other&#x27;</code><br><code>weight?</code>: <code>number</code> — Finite non-negative weight. | <code>BodyPartDefinition</code> — self | none |
| <!-- ccb-lua-function:BodyPartDefinition.quality --><code>BodyPartDefinition:quality(quality_id, level, disable_fraction)</code> | <code>quality_id</code>: <code>string</code> — Existing or same-transaction ToolQuality id.<br><code>level</code>: <code>integer</code><br><code>disable_fraction?</code>: <code>number</code> — Fraction from zero through one. | <code>BodyPartDefinition</code> — self | none |
| <!-- ccb-lua-function:BodyPartDefinition.sub_part --><code>BodyPartDefinition:sub_part(id)</code> | <code>id</code>: <code>string</code> — Existing or same-transaction SubBodyPart id. | <code>BodyPartDefinition</code> — self | none |
| <!-- ccb-lua-function:BodyPartDefinition.technique --><code>BodyPartDefinition:technique(id)</code> | <code>id</code>: <code>string</code> — Limb-specific attack technique. | <code>BodyPartDefinition</code> — self | none |
| <!-- ccb-lua-function:BodyPartDefinition.unarmed_damage --><code>BodyPartDefinition:unarmed_damage(damage_type, amount, armor_penetration)</code> | <code>damage_type</code>: <code>string</code><br><code>amount</code>: <code>number</code><br><code>armor_penetration?</code>: <code>number</code> | <code>BodyPartDefinition</code> — self | none |
| <!-- ccb-lua-function:BodyPartDefinition.weight_encumbrance --><code>BodyPartDefinition:weight_encumbrance(weight_mg, encumbrance)</code> | <code>weight_mg</code>: <code>integer</code> — Load threshold in milligrams.<br><code>encumbrance</code>: <code>integer</code> — Encumbrance at this weight. | <code>BodyPartDefinition</code> — self | none |

### BodyPartDefinitionOptions

<!-- ccb-lua-class:BodyPartDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:2956</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2956)

**Fields (50):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable native body-part id. |
| <code>name</code> | <code>string&#124;LocalizedText</code> | Player-facing singular name. |
| <code>plural_name?</code> | <code>string&#124;LocalizedText</code> | Pair/plural name. |
| <code>accusative?</code> | <code>string&#124;LocalizedText</code> | Accusative singular name. |
| <code>plural_accusative?</code> | <code>string&#124;LocalizedText</code> | Accusative pair/plural name. |
| <code>heading?</code> | <code>string&#124;LocalizedText</code> | UI heading. |
| <code>plural_heading?</code> | <code>string&#124;LocalizedText</code> | UI pair/plural heading. |
| <code>encumbrance_text?</code> | <code>string&#124;LocalizedText</code> | Encumbrance UI label. |
| <code>hp_bar_text?</code> | <code>string&#124;LocalizedText</code> | HP-bar UI label. |
| <code>main_part?</code> | <code>string</code> | Existing or same-transaction main BodyPart; defaults to self. |
| <code>connected_to?</code> | <code>string</code> | Existing or same-transaction connected BodyPart. |
| <code>opposite?</code> | <code>string</code> | Existing or same-transaction opposite BodyPart; defaults to self. |
| <code>side?</code> | <code>&#x27;left&#x27;&#124;&#x27;right&#x27;&#124;&#x27;both&#x27;</code> | none |
| <code>hit_size?</code> | <code>number</code> | Finite positive targeting size. |
| <code>hit_difficulty?</code> | <code>number</code> | Finite non-negative targeting difficulty. |
| <code>base_health?</code> | <code>integer</code> | Positive base HP. |
| <code>drench_capacity?</code> | <code>integer</code> | Non-negative wetness capacity. |
| <code>limb?</code> | <code>boolean</code> | none |
| <code>vital?</code> | <code>boolean</code> | none |
| <code>smash_message?</code> | <code>string&#124;LocalizedText</code> | none |
| <code>health_scaling?</code> | <code>BodyPartHealthScaling</code> | none |
| <code>legacy_id?</code> | <code>string</code> | Native slot for standard parts; omit for modded limbs. |
| <code>similar_body_part?</code> | <code>string</code> | Part whose armor coverage applies to this part. |
| <code>winded_effect?</code> | <code>string</code> | none |
| <code>no_power_effect?</code> | <code>string</code> | none |
| <code>heal_bonus?</code> | <code>integer</code> | none |
| <code>mend_rate?</code> | <code>number</code> | none |
| <code>drench_increment?</code> | <code>integer</code> | none |
| <code>drying_rate?</code> | <code>number</code> | none |
| <code>wet_morale?</code> | <code>integer</code> | none |
| <code>ugliness?</code> | <code>integer</code> | none |
| <code>ugliness_mandatory?</code> | <code>integer</code> | none |
| <code>environmental_protection?</code> | <code>integer</code> | none |
| <code>fire_warmth_c?</code> | <code>number</code> | Temperature difference in degrees Celsius. |
| <code>minimum_temperature_c?</code> | <code>number</code> | Intrinsic temperature adjustment in degrees Celsius. |
| <code>maximum_temperature_c?</code> | <code>number</code> | Temperature adjustment in degrees Celsius when not overheated. |
| <code>smash_efficiency?</code> | <code>number</code> | none |
| <code>pain_multiplier?</code> | <code>number</code> | none |
| <code>hot_morale?</code> | <code>number</code> | none |
| <code>cold_morale?</code> | <code>number</code> | none |
| <code>feels_discomfort?</code> | <code>boolean</code> | none |
| <code>squeamish_penalty?</code> | <code>integer</code> | none |
| <code>bionic_slots?</code> | <code>integer</code> | none |
| <code>encumbrance_threshold?</code> | <code>integer</code> | none |
| <code>encumbrance_limit?</code> | <code>integer</code> | none |
| <code>health_limit?</code> | <code>integer</code> | none |
| <code>technique_encumbrance_limit?</code> | <code>integer</code> | none |
| <code>bmi_encumbrance_threshold?</code> | <code>integer</code> | none |
| <code>bmi_encumbrance_scalar?</code> | <code>number</code> | none |
| <code>power_efficiency?</code> | <code>integer</code> | Millijoules per stamina point. |

### BookDefinitionOptions

<!-- ccb-lua-class:BookDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:1408</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L1408)

**Fields (11):**

| Field | Type | Description |
| --- | --- | --- |
| <code>skill?</code> | <code>string</code> | Existing or same-transaction skill id. Omit for a book with no skill training. |
| <code>martial_art?</code> | <code>string</code> | Native martial art taught by a manual. |
| <code>required_level</code> | <code>integer</code> | Minimum skill needed to understand the book. |
| <code>maximum_level</code> | <code>integer</code> | Maximum skill level trained by the book. |
| <code>intelligence</code> | <code>integer</code> | Minimum intelligence needed to read it. |
| <code>read_time_turns</code> | <code>integer</code> | Non-negative native time per chapter. Zero is used for books without reading time. |
| <code>fun</code> | <code>integer</code> | Reading enjoyment. |
| <code>chapters?</code> | <code>integer</code> | Number of chapters; defaults to zero. |
| <code>scannable?</code> | <code>boolean</code> | Whether the book supports scanning; defaults to false. |
| <code>generic?</code> | <code>boolean</code> | Track chapters per item instance; defaults to false. |
| <code>proficiencies?</code> | <code>BookProficiencyOptions[]</code> | Ordered proficiency bonuses granted by the book. |

### ButcheryRequirementDefinition

<!-- ccb-lua-class:ButcheryRequirementDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:2196</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2196)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |

**Methods and Functions (1):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:ButcheryRequirementDefinition.requirement --><code>ButcheryRequirementDefinition:requirement(speed, size, butcher, requirement_id)</code> | <code>speed</code>: <code>number</code> — Finite non-negative speed bonus for this row.<br><code>size</code>: <code>string</code> — Creature-size name: TINY, SMALL, MEDIUM, LARGE, or HUGE.<br><code>butcher</code>: <code>string</code> — Butcher-type name: BLEED, QUICK, FULL, FIELD_DRESS, SKIN, QUARTER, DISMEMBER, or DISSECT.<br><code>requirement_id</code>: <code>string</code> — Native requirement id the row resolves to. | <code>ButcheryRequirementDefinition</code> — self | none |

### ButcheryRequirementDefinitionOptions

<!-- ccb-lua-class:ButcheryRequirementDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:2193</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2193)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable butchery-requirement id. |

### CharacterModifierDefinition

<!-- ccb-lua-class:CharacterModifierDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:3836</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3836)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |

**Methods and Functions (1):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:CharacterModifierDefinition.evaluate_with --><code>CharacterModifierDefinition:evaluate_with(handler_id)</code> | <code>handler_id</code>: <code>string</code> — Named callback registered with ccb.runtime.handler; it must return one finite native-range number. | <code>CharacterModifierDefinition</code> — self | none |

### CharacterModifierDefinitionOptions

<!-- ccb-lua-class:CharacterModifierDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:3826</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3826)

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable character-modifier id. |
| <code>description</code> | <code>string</code> | Player-facing explanation of the modifier. |
| <code>operation?</code> | <code>&#x27;add&#x27;&#124;&#x27;multiply&#x27;&#124;&#x27;none&#x27;</code> | How consumers display and combine the returned value; defaults to multiply. |

### CityDefinition

<!-- ccb-lua-class:CityDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:5832</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5832)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |

**Methods and Functions (6):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:CityDefinition.database_id --><code>CityDefinition:database_id(value)</code> | <code>value</code>: <code>integer</code> | <code>CityDefinition</code> — self | none |
| <!-- ccb-lua-function:CityDefinition.name --><code>CityDefinition:name(value)</code> | <code>value</code>: <code>string</code> | <code>CityDefinition</code> — self | none |
| <!-- ccb-lua-function:CityDefinition.population --><code>CityDefinition:population(value)</code> | <code>value</code>: <code>integer</code> — Non-negative population. | <code>CityDefinition</code> — self | none |
| <!-- ccb-lua-function:CityDefinition.pos --><code>CityDefinition:pos(x, y)</code> | <code>x</code>: <code>integer&#124;integer[]&#124;{x: integer, y: integer}</code><br><code>y?</code>: <code>integer</code> | <code>CityDefinition</code> — self | none |
| <!-- ccb-lua-function:CityDefinition.pos_om --><code>CityDefinition:pos_om(x, y)</code> | <code>x</code>: <code>integer&#124;integer[]&#124;{x: integer, y: integer}</code><br><code>y?</code>: <code>integer</code> | <code>CityDefinition</code> — self | none |
| <!-- ccb-lua-function:CityDefinition.size --><code>CityDefinition:size(value)</code> | <code>value</code>: <code>integer</code> — Size >= -1. | <code>CityDefinition</code> — self | none |

### CityDefinitionOptions

<!-- ccb-lua-class:CityDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:5823</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5823)

**Fields (7):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable city id. |
| <code>database_id</code> | <code>integer</code> | Native city database id. |
| <code>name?</code> | <code>string</code> | City name; defaults to empty. |
| <code>population?</code> | <code>integer</code> | Population; defaults to 0. |
| <code>size?</code> | <code>integer</code> | Size; defaults to -1. |
| <code>pos_om</code> | <code>integer[]&#124;{x: integer, y: integer}</code> | Overmap coordinate [x, y]. |
| <code>pos</code> | <code>integer[]&#124;{x: integer, y: integer}</code> | Overmap-terrain coordinate [x, y]. |

### ClimbingAidDefinition

<!-- ccb-lua-class:ClimbingAidDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:3907</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3907)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |

**Methods and Functions (4):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:ClimbingAidDefinition.available_when --><code>ClimbingAidDefinition:available_when(options)</code> | <code>options</code>: <code>ClimbingAidAvailabilityOptions</code> | <code>ClimbingAidDefinition</code> — self | none |
| <!-- ccb-lua-function:ClimbingAidDefinition.cost --><code>ClimbingAidDefinition:cost(options)</code> | <code>options</code>: <code>ClimbingAidCostOptions</code> | <code>ClimbingAidDefinition</code> — self | none |
| <!-- ccb-lua-function:ClimbingAidDefinition.deploy --><code>ClimbingAidDefinition:deploy(furniture_id)</code> | <code>furniture_id</code>: <code>string</code> — Native furniture id deployed below the climber. | <code>ClimbingAidDefinition</code> — self | none |
| <!-- ccb-lua-function:ClimbingAidDefinition.descent --><code>ClimbingAidDefinition:descent(options)</code> | <code>options</code>: <code>ClimbingAidDescentOptions</code> | <code>ClimbingAidDefinition</code> — self | none |

### ClimbingAidDefinitionOptions

<!-- ccb-lua-class:ClimbingAidDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:3880</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3880)

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable climbing-aid id. |
| <code>slip_chance_modifier?</code> | <code>integer</code> | Signed modifier applied to native slip chance. |

### ClothingModDefinition

<!-- ccb-lua-class:ClothingModDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:3532</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3532)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |

**Methods and Functions (1):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:ClothingModDefinition.modifier --><code>ClothingModDefinition:modifier(options)</code> | <code>options</code>: <code>ClothingModifierOptions</code> | <code>ClothingModDefinition</code> — self | none |

### ClothingModDefinitionOptions

<!-- ccb-lua-class:ClothingModDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:3518</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3518)

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable clothing-modification id. |
| <code>flag</code> | <code>string</code> | Item flag applied by the modification. |
| <code>material_item</code> | <code>string</code> | Item consumed to apply the modification. |
| <code>apply_prompt</code> | <code>string</code> | Player-facing action prompt. |
| <code>remove_prompt</code> | <code>string</code> | Player-facing removal prompt. |
| <code>restricted?</code> | <code>boolean</code> | Whether the modification is restricted to compatible armor. |

### ComestibleDefinitionOptions

<!-- ccb-lua-class:ComestibleDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:1381</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L1381)

**Fields (9):**

| Field | Type | Description |
| --- | --- | --- |
| <code>type</code> | <code>&quot;FOOD&quot;&#124;&quot;DRINK&quot;&#124;&quot;MED&quot;</code> | none |
| <code>calories?</code> | <code>integer</code> | Fixed kilocalories per serving; required for food/drink, defaults to zero for medicine. |
| <code>fun?</code> | <code>integer</code> | Base enjoyment; defaults to zero. |
| <code>healthy?</code> | <code>integer</code> | Health modifier; defaults to zero. |
| <code>quench?</code> | <code>integer</code> | Thirst modifier; defaults to zero. |
| <code>spoils_in_turns?</code> | <code>integer</code> | Non-negative shelf life; zero never spoils. |
| <code>freezing_point_celsius?</code> | <code>number</code> | Finite native-float freezing point in degrees Celsius; defaults to zero. Negative values retain native behavior. |
| <code>charges?</code> | <code>integer</code> | Default serving count; defaults to one for food/drink and zero for medicine. Zero uses the native default for the item type. |
| <code>stack_size?</code> | <code>integer</code> | Servings represented by the volume; defaults to charges. Zero derives the size during native finalization. |

### ConductDefinitionOptions

<!-- ccb-lua-class:ConductDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:4803</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4803)

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable conduct id. |
| <code>name</code> | <code>string</code> | Player-facing conduct name. |
| <code>description?</code> | <code>string</code> | Conduct description. |

### ConnectGroupDefinition

<!-- ccb-lua-class:ConnectGroupDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:3373</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3373)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |

### ConnectGroupDefinitionOptions

<!-- ccb-lua-class:ConnectGroupDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:3370</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3370)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable terrain/furniture connection-group id. |

### ConstructionCategoryDefinition

<!-- ccb-lua-class:ConstructionCategoryDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:3400</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3400)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |

### ConstructionCategoryDefinitionOptions

<!-- ccb-lua-class:ConstructionCategoryDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:3396</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3396)

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable construction-category id. |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | Player-facing category name; defaults to id. |

### ConstructionDefinition

<!-- ccb-lua-class:ConstructionDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:4568</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4568)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |

**Methods and Functions (6):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:ConstructionDefinition.post_flag --><code>ConstructionDefinition:post_flag(flag_id)</code> | <code>flag_id</code>: <code>string</code> — Native flag applied after the construction. | <code>ConstructionDefinition</code> — self | none |
| <!-- ccb-lua-function:ConstructionDefinition.pre_flag --><code>ConstructionDefinition:pre_flag(flag_id, force_terrain)</code> | <code>flag_id</code>: <code>string</code> — Native flag required before the construction.<br><code>force_terrain?</code>: <code>boolean</code> — Whether the flag forces the terrain check. | <code>ConstructionDefinition</code> — self | none |
| <!-- ccb-lua-function:ConstructionDefinition.pre_terrain --><code>ConstructionDefinition:pre_terrain(terrain_id)</code> | <code>terrain_id</code>: <code>string</code> — Terrain or furniture id required before the construction. | <code>ConstructionDefinition</code> — self | none |
| <!-- ccb-lua-function:ConstructionDefinition.precheck --><code>ConstructionDefinition:precheck(name)</code> | <code>name</code>: <code>string</code> — Built-in construction placement check, such as "check_empty". | <code>ConstructionDefinition</code> — self | none |
| <!-- ccb-lua-function:ConstructionDefinition.requires_skill --><code>ConstructionDefinition:requires_skill(skill_id, level)</code> | <code>skill_id</code>: <code>string</code> — Native skill id.<br><code>level</code>: <code>integer</code> — Non-negative minimum skill level. | <code>ConstructionDefinition</code> — self | none |
| <!-- ccb-lua-function:ConstructionDefinition.using_requirement --><code>ConstructionDefinition:using_requirement(requirement_id, multiplier)</code> | <code>requirement_id</code>: <code>string</code> — Native requirement id consumed by the construction.<br><code>multiplier</code>: <code>integer</code> — Positive requirement multiplier. | <code>ConstructionDefinition</code> — self | none |

### ConstructionDefinitionOptions

<!-- ccb-lua-class:ConstructionDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:4557</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4557)

**Fields (9):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable construction id. |
| <code>group</code> | <code>string</code> | Native construction-group id. |
| <code>category?</code> | <code>string</code> | Native construction-category id. |
| <code>pre_note?</code> | <code>string</code> | Note shown alongside the requirements. |
| <code>post_terrain?</code> | <code>string</code> | Terrain or furniture id created on success. |
| <code>byproducts?</code> | <code>string</code> | Item group spawned on success. |
| <code>requirements?</code> | <code>RequirementDefinition</code> | Unnamed builder copied as the construction's inline requirements. |
| <code>duration_moves?</code> | <code>integer</code> | Non-negative base duration in moves. |
| <code>activity_level?</code> | <code>number</code> | Non-negative native exertion multiplier; defaults to 1. |

### ConstructionGroupDefinition

<!-- ccb-lua-class:ConstructionGroupDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:3408</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3408)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |

### ConstructionGroupDefinitionOptions

<!-- ccb-lua-class:ConstructionGroupDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:3404</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3404)

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable construction-group id. |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | Player-facing group name; defaults to id. |

### DamageInfoOrderDefinition

<!-- ccb-lua-class:DamageInfoOrderDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:3440</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3440)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |

**Methods and Functions (1):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:DamageInfoOrderDefinition.section --><code>DamageInfoOrderDefinition:section(section, order, show_type)</code> | <code>section</code>: <code>&#x27;bionic&#x27;&#124;&#x27;protection&#x27;&#124;&#x27;pet_protection&#x27;&#124;&#x27;melee&#x27;&#124;&#x27;ablative&#x27;</code><br><code>order</code>: <code>integer</code> — Sort order for this presentation section.<br><code>show_type</code>: <code>boolean</code> — Whether the damage type appears in this section. | <code>DamageInfoOrderDefinition</code> — self | none |

### DamageInfoOrderDefinitionOptions

<!-- ccb-lua-class:DamageInfoOrderDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:3435</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3435)

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | DamageType id whose presentation this definition controls. |
| <code>display?</code> | <code>&#x27;none&#x27;&#124;&#x27;basic&#x27;&#124;&#x27;detailed&#x27;</code> | Overall item-info detail level. |
| <code>verb?</code> | <code>string&#124;LocalizedText</code> | Player-facing damage verb; defaults to the damage-type name. |

### DamageTypeDefinition

<!-- ccb-lua-class:DamageTypeDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:6274</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6274)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |

**Methods and Functions (5):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:DamageTypeDefinition.derived --><code>DamageTypeDefinition:derived(damage_type_id, factor)</code> | <code>damage_type_id</code>: <code>string</code><br><code>factor</code>: <code>number</code> | <code>DamageTypeDefinition</code> — self | none |
| <!-- ccb-lua-function:DamageTypeDefinition.immune_character_flag --><code>DamageTypeDefinition:immune_character_flag(flag)</code> | <code>flag</code>: <code>string</code> | <code>DamageTypeDefinition</code> — self | none |
| <!-- ccb-lua-function:DamageTypeDefinition.immune_monster_flag --><code>DamageTypeDefinition:immune_monster_flag(flag)</code> | <code>flag</code>: <code>string</code> | <code>DamageTypeDefinition</code> — self | none |
| <!-- ccb-lua-function:DamageTypeDefinition.on_damage --><code>DamageTypeDefinition:on_damage(handler_id)</code> | <code>handler_id</code>: <code>string</code> — Named handler receiving PlatformDamageTypePayload. | <code>DamageTypeDefinition</code> — self | none |
| <!-- ccb-lua-function:DamageTypeDefinition.on_hit --><code>DamageTypeDefinition:on_hit(handler_id)</code> | <code>handler_id</code>: <code>string</code> — Named handler receiving PlatformDamageTypePayload. | <code>DamageTypeDefinition</code> — self | none |

### DamageTypeDefinitionOptions

<!-- ccb-lua-class:DamageTypeDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:6256</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6256)

**Fields (16):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable damage-type id. |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | Display name; defaults to id. Plural text is rejected. |
| <code>skill?</code> | <code>string</code> | Associated Skill id. |
| <code>magic_color?</code> | <code>string</code> | Native color name. |
| <code>bash_conversion_factor?</code> | <code>number</code> | Non-negative conversion factor. |
| <code>melee_crit_dmg_mult?</code> | <code>number</code> | Base critical damage multiplier. |
| <code>melee_crit_dmg_mult_per_skill?</code> | <code>number</code> | Critical damage multiplier gained per skill level; requires a valid skill. |
| <code>melee_crit_armor_mult?</code> | <code>number</code> | Armor multiplier applied on critical hits at full crit_mod; 1.0 disables it. |
| <code>melee_crit_armor_penetration?</code> | <code>number</code> | Extra armor penetration applied on critical hits. |
| <code>melee_only?</code> | <code>boolean</code> | none |
| <code>physical?</code> | <code>boolean</code> | none |
| <code>monster_difficulty?</code> | <code>boolean</code> | none |
| <code>no_resist?</code> | <code>boolean</code> | none |
| <code>edged?</code> | <code>boolean</code> | none |
| <code>environmental?</code> | <code>boolean</code> | none |
| <code>material_required?</code> | <code>boolean</code> | none |

### DimensionDefinition

<!-- ccb-lua-class:DimensionDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:5736</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5736)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |

**Methods and Functions (1):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:DimensionDefinition.region_layout --><code>DimensionDefinition:region_layout(value)</code> | <code>value</code>: <code>string</code> — Dimension region-layout id. | <code>DimensionDefinition</code> — self | none |

### DimensionDefinitionOptions

<!-- ccb-lua-class:DimensionDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:5732</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5732)

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable dimension id. |
| <code>region_layout</code> | <code>string</code> | Dimension region-layout id. |

### DimensionRegionLayoutDefinition

<!-- ccb-lua-class:DimensionRegionLayoutDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:5720</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5720)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |

**Methods and Functions (2):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:DimensionRegionLayoutDefinition.generation_mode --><code>DimensionRegionLayoutDefinition:generation_mode(value)</code> | <code>value</code>: <code>&quot;UNIFORM&quot;</code> | <code>DimensionRegionLayoutDefinition</code> — self | none |
| <!-- ccb-lua-function:DimensionRegionLayoutDefinition.uniform_region --><code>DimensionRegionLayoutDefinition:uniform_region(value)</code> | <code>value</code>: <code>string</code> — Region-settings id. | <code>DimensionRegionLayoutDefinition</code> — self | none |

### DimensionRegionLayoutDefinitionOptions

<!-- ccb-lua-class:DimensionRegionLayoutDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:5715</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5715)

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable dimension region-layout id. |
| <code>generation_mode?</code> | <code>&quot;UNIFORM&quot;</code> | The currently supported native generation mode. |
| <code>uniform_region</code> | <code>string</code> | Region-settings id used by every generated overmap. |

### DiseaseTypeDefinition

<!-- ccb-lua-class:DiseaseTypeDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:3281</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3281)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |

**Methods and Functions (1):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:DiseaseTypeDefinition.affected_body_part --><code>DiseaseTypeDefinition:affected_body_part(body_part_id)</code> | <code>body_part_id</code>: <code>string</code> — Native body-part id affected by the disease. | <code>DiseaseTypeDefinition</code> — self | none |

### DiseaseTypeDefinitionOptions

<!-- ccb-lua-class:DiseaseTypeDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:3272</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3272)

**Fields (7):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable disease-type id. |
| <code>symptoms</code> | <code>string</code> | Native effect id applied as symptoms. |
| <code>minimum_duration_turns?</code> | <code>integer</code> | Positive minimum duration in game turns. |
| <code>maximum_duration_turns?</code> | <code>integer</code> | Positive maximum duration no shorter than the minimum. |
| <code>minimum_intensity?</code> | <code>integer</code> | Positive minimum symptom intensity. |
| <code>maximum_intensity?</code> | <code>integer</code> | Positive maximum symptom intensity no lower than the minimum. |
| <code>health_threshold?</code> | <code>integer</code> | Health above which the character is immune. |

### DreamDefinition

<!-- ccb-lua-class:DreamDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:4782</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4782)

**Methods and Functions (1):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:DreamDefinition.message --><code>DreamDefinition:message(text)</code> | <code>text</code>: <code>string</code> — Dream message text. | <code>DreamDefinition</code> — self | none |

### DreamDefinitionOptions

<!-- ccb-lua-class:DreamDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:4778</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4778)

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>category</code> | <code>string</code> | Mutation category that triggers the dream. |
| <code>strength?</code> | <code>integer</code> | Non-negative category strength required. |

### EffectTypeDefinition

<!-- ccb-lua-class:EffectTypeDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:2542</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2542)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |

**Methods and Functions (23):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:EffectTypeDefinition.apply_message --><code>EffectTypeDefinition:apply_message(text, rating)</code> | <code>text</code>: <code>string&#124;LocalizedText</code><br><code>rating</code>: <code>&#x27;neutral&#x27;&#124;&#x27;good&#x27;&#124;&#x27;bad&#x27;&#124;&#x27;mixed&#x27;</code> | <code>EffectTypeDefinition</code> — self | Append an application message starting at intensity one. This series takes precedence over the single constructor message. |
| <!-- ccb-lua-function:EffectTypeDefinition.blocks_effect --><code>EffectTypeDefinition:blocks_effect(id)</code> | <code>id</code>: <code>string</code> — Existing or same-transaction EffectType id. | <code>EffectTypeDefinition</code> — self | none |
| <!-- ccb-lua-function:EffectTypeDefinition.blocks_optional_effect --><code>EffectTypeDefinition:blocks_optional_effect(id)</code> | <code>id</code>: <code>string</code> — Native effect id. | <code>EffectTypeDefinition</code> — self | Suppress the effect if it is supplied by an enabled Mod. |
| <!-- ccb-lua-function:EffectTypeDefinition.death_chance --><code>EffectTypeDefinition:death_chance(options)</code> | <code>options</code>: <code>EffectDeathChanceOptions</code> — Appends to the normal series and optionally the separate resisted series. Higher intensities repeat the last entry. With an empty resisted series, resistance skips the roll. | <code>EffectTypeDefinition</code> — self | none |
| <!-- ccb-lua-function:EffectTypeDefinition.decay_message --><code>EffectTypeDefinition:decay_message(text, rating)</code> | <code>text</code>: <code>string&#124;LocalizedText</code><br><code>rating</code>: <code>&#x27;neutral&#x27;&#124;&#x27;good&#x27;&#124;&#x27;bad&#x27;&#124;&#x27;mixed&#x27;</code> | <code>EffectTypeDefinition</code> — self | Append the message for falling to this intensity, starting at intensity one. |
| <!-- ccb-lua-function:EffectTypeDefinition.description --><code>EffectTypeDefinition:description(text)</code> | <code>text</code>: <code>string&#124;LocalizedText</code> | <code>EffectTypeDefinition</code> — self | none |
| <!-- ccb-lua-function:EffectTypeDefinition.enchantment --><code>EffectTypeDefinition:enchantment(id)</code> | <code>id</code>: <code>string</code> — Existing or same-transaction Enchantment id. | <code>EffectTypeDefinition</code> — self | Append an enchantment in authored order; repeated references remain repeated. |
| <!-- ccb-lua-function:EffectTypeDefinition.flag --><code>EffectTypeDefinition:flag(id)</code> | <code>id</code>: <code>string</code> | <code>EffectTypeDefinition</code> — self | none |
| <!-- ccb-lua-function:EffectTypeDefinition.immune_bodypart_flag --><code>EffectTypeDefinition:immune_bodypart_flag(id)</code> | <code>id</code>: <code>string</code> | <code>EffectTypeDefinition</code> — self | none |
| <!-- ccb-lua-function:EffectTypeDefinition.immune_character_flag --><code>EffectTypeDefinition:immune_character_flag(id)</code> | <code>id</code>: <code>string</code> | <code>EffectTypeDefinition</code> — self | none |
| <!-- ccb-lua-function:EffectTypeDefinition.limb_score --><code>EffectTypeDefinition:limb_score(score_id, options)</code> | <code>score_id</code>: <code>string</code> — Existing or same-transaction LimbScore id.<br><code>options</code>: <code>EffectLimbScoreOptions</code> | <code>EffectTypeDefinition</code> — self | Append a native limb score modifier. The effect flags select local or global application. |
| <!-- ccb-lua-function:EffectTypeDefinition.miss_message --><code>EffectTypeDefinition:miss_message(text, weight)</code> | <code>text</code>: <code>string&#124;LocalizedText</code><br><code>weight</code>: <code>integer</code> — Nonnegative native weight. | <code>EffectTypeDefinition</code> — self | Append a weighted reason for a melee miss. |
| <!-- ccb-lua-function:EffectTypeDefinition.modifier --><code>EffectTypeDefinition:modifier(kind, action, options)</code> | <code>kind</code>: <code>&#x27;pain&#x27;&#124;&#x27;cough&#x27;&#124;&#x27;hurt&#x27;&#124;&#x27;strength&#x27;&#124;&#x27;dexterity&#x27;&#124;&#x27;perception&#x27;&#124;&#x27;intelligence&#x27;&#124;&#x27;speed&#x27;&#124;&#x27;health&#x27;&#124;&#x27;health_modifier&#x27;&#124;&#x27;sleepiness&#x27;&#124;&#x27;painkiller&#x27;&#124;&#x27;radiation&#x27;&#124;&#x27;vomiting&#x27;&#124;&#x27;healing&#x27;&#124;&#x27;healing_head&#x27;&#124;&#x27;healing_torso&#x27;&#124;&#x27;dodge&#x27;&#124;&#x27;hit&#x27;&#124;&#x27;bash&#x27;&#124;&#x27;cut&#x27;&#124;&#x27;stamina&#x27;&#124;&#x27;stimulant&#x27;&#124;&#x27;perspiration&#x27;&#124;&#x27;hunger&#x27;&#124;&#x27;thirst&#x27;&#124;&#x27;focus&#x27;&#124;&#x27;sensitivity&#x27;&#124;&#x27;blood_pressure&#x27;&#124;&#x27;heart_rate&#x27;&#124;&#x27;respiratory_rate&#x27;&#124;&#x27;sleep&#x27;&#124;&#x27;size&#x27;</code><br><code>action</code>: <code>&#x27;amount&#x27;&#124;&#x27;minimum&#x27;&#124;&#x27;maximum&#x27;&#124;&#x27;minimum_value&#x27;&#124;&#x27;maximum_value&#x27;&#124;&#x27;chance_numerator&#x27;&#124;&#x27;chance_denominator&#x27;&#124;&#x27;tick&#x27;</code> — Stats and healing accept amount only. Cough and vomiting accept chance and tick. Value bounds follow the native modifier kind.<br><code>options</code>: <code>EffectModifierOptions</code> — Finite native modifier values; setting the same kind/action replaces its previous value. | <code>EffectTypeDefinition</code> — self | none |
| <!-- ccb-lua-function:EffectTypeDefinition.monster_death_chance --><code>EffectTypeDefinition:monster_death_chance(numerator, denominator)</code> | <code>numerator</code>: <code>integer</code> — Native chance numerator.<br><code>denominator</code>: <code>integer</code> — Positive native probability denominator. | <code>EffectTypeDefinition</code> — self | Append a monster-only death chance starting at intensity one. Higher intensities repeat the last entry. A resisted effect or a Character skips the roll. Use a separate effect for general death chances. |
| <!-- ccb-lua-function:EffectTypeDefinition.name --><code>EffectTypeDefinition:name(text)</code> | <code>text</code>: <code>string&#124;LocalizedText</code> | <code>EffectTypeDefinition</code> — self | none |
| <!-- ccb-lua-function:EffectTypeDefinition.on_hit_effect_duration --><code>EffectTypeDefinition:on_hit_effect_duration(effect_id, multiplier, same_body_part)</code> | <code>effect_id</code>: <code>string</code> — Existing or same-transaction EffectType id.<br><code>multiplier</code>: <code>number</code> — Finite native multiplier. Multiple active sources multiply together.<br><code>same_body_part?</code>: <code>boolean</code> — Require the source effect to be on the affected body part. Defaults to false. | <code>EffectTypeDefinition</code> — self | Scale the duration of a matching effect applied by native hit processing. |
| <!-- ccb-lua-function:EffectTypeDefinition.reduced_description --><code>EffectTypeDefinition:reduced_description(text)</code> | <code>text</code>: <code>string&#124;LocalizedText</code> | <code>EffectTypeDefinition</code> — self | none |
| <!-- ccb-lua-function:EffectTypeDefinition.removes_effect --><code>EffectTypeDefinition:removes_effect(id)</code> | <code>id</code>: <code>string</code> — Existing or same-transaction EffectType id. | <code>EffectTypeDefinition</code> — self | Append an effect to remove during native processing, in authored order. |
| <!-- ccb-lua-function:EffectTypeDefinition.removes_optional_effect --><code>EffectTypeDefinition:removes_optional_effect(id)</code> | <code>id</code>: <code>string</code> — Native effect id. An absent effect has no removal action. | <code>EffectTypeDefinition</code> — self | Append an effect to remove when it exists, including when another enabled Mod supplies it. |
| <!-- ccb-lua-function:EffectTypeDefinition.resist_effect --><code>EffectTypeDefinition:resist_effect(id)</code> | <code>id</code>: <code>string</code> — Existing or same-transaction EffectType id. | <code>EffectTypeDefinition</code> — self | none |
| <!-- ccb-lua-function:EffectTypeDefinition.resist_optional_effect --><code>EffectTypeDefinition:resist_optional_effect(id)</code> | <code>id</code>: <code>string</code> — Native effect id, including an id supplied by another enabled Mod. | <code>EffectTypeDefinition</code> — self | Use resistance values when the target has this effect. An absent effect does not grant resistance. |
| <!-- ccb-lua-function:EffectTypeDefinition.resist_trait --><code>EffectTypeDefinition:resist_trait(id)</code> | <code>id</code>: <code>string</code> | <code>EffectTypeDefinition</code> — self | none |
| <!-- ccb-lua-function:EffectTypeDefinition.vitamin --><code>EffectTypeDefinition:vitamin(vitamin_id, options)</code> | <code>vitamin_id</code>: <code>string</code> — Existing or same-transaction Vitamin id.<br><code>options</code>: <code>EffectVitaminOptions</code> | <code>EffectTypeDefinition</code> — self | Append one native vitamin modifier. Multiple modifiers for the same vitamin run in authored order. |

### EffectTypeDefinitionOptions

<!-- ccb-lua-class:EffectTypeDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:2511</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2511)

**Fields (29):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable native effect-type id. |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | First intensity name; additional intensities use name(). |
| <code>speed_name?</code> | <code>string&#124;LocalizedText</code> | Effect label for speed descriptions. |
| <code>description?</code> | <code>string&#124;LocalizedText</code> | First intensity description; additional intensities use description(). |
| <code>remove_message?</code> | <code>string&#124;LocalizedText</code> | Player-facing removal message. |
| <code>apply_message?</code> | <code>string&#124;LocalizedText</code> | Player-facing application message. |
| <code>rating?</code> | <code>&#x27;neutral&#x27;&#124;&#x27;good&#x27;&#124;&#x27;bad&#x27;&#124;&#x27;mixed&#x27;</code> | Message rating; defaults to neutral. |
| <code>death_message?</code> | <code>string&#124;LocalizedText</code> | Player-facing death message. |
| <code>death_event?</code> | <code>string</code> | Native event with only a character field. When supplied, sent on avatar death from this effect. |
| <code>harmful_cough?</code> | <code>boolean</code> | Whether coughing causes damage. |
| <code>apply_memorial_log?</code> | <code>string</code> | Memorial text recorded when applied. |
| <code>remove_memorial_log?</code> | <code>string</code> | Memorial text recorded when removed. |
| <code>blood_analysis_description?</code> | <code>string&#124;LocalizedText</code> | Player-facing blood-analysis description. |
| <code>maximum_intensity?</code> | <code>integer</code> | Positive native maximum intensity; defaults to one. |
| <code>maximum_effective_intensity?</code> | <code>integer</code> | Cap used by native effect calculations. Zero leaves effective intensity uncapped. |
| <code>maximum_duration_turns?</code> | <code>integer</code> | Non-negative maximum duration. |
| <code>intensity_duration_turns?</code> | <code>integer</code> | Non-negative duration represented by one intensity. |
| <code>duration_add_percent?</code> | <code>integer</code> | Duration stacking percentage; defaults to 100. |
| <code>intensity_add_value?</code> | <code>integer</code> | Intensity added when stacking. |
| <code>intensity_decay_step?</code> | <code>integer</code> | Decay step, where -1 is the native default. |
| <code>intensity_decay_tick?</code> | <code>integer</code> | Non-negative turns per intensity-decay tick. |
| <code>intensity_decay_removes?</code> | <code>boolean</code> | Whether decay removes the effect. |
| <code>main_parts_only?</code> | <code>boolean</code> | Whether body-part application targets only main parts. |
| <code>pain_sizing?</code> | <code>boolean</code> | Scale pain by the affected Creature's native body size. |
| <code>hurt_sizing?</code> | <code>boolean</code> | Scale direct damage by the affected Creature's native body size. |
| <code>painkiller_addiction_reduces?</code> | <code>boolean</code> | Reduce pain relief using the native addiction adjustment. |
| <code>show_in_info?</code> | <code>boolean</code> | Whether the effect appears in item/character information. |
| <code>show_intensity?</code> | <code>boolean</code> | Whether UI displays intensity; defaults to true. |
| <code>part_descriptions?</code> | <code>boolean</code> | Whether descriptions vary by body part. |

### EmissionDefinition

<!-- ccb-lua-class:EmissionDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:3342</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3342)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |

**Methods and Functions (1):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:EmissionDefinition.profile --><code>EmissionDefinition:profile(handler_id)</code> | <code>handler_id</code>: <code>string</code> — Named handler receiving EmissionProfilePayload and returning one complete EmissionProfile table or nil for the fallback. | <code>EmissionDefinition</code> — self | none |

### EmissionDefinitionOptions

<!-- ccb-lua-class:EmissionDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:3324</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3324)

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable field-emission id. |
| <code>field</code> | <code>string</code> | Native field-type id used by the static fallback profile. |
| <code>intensity?</code> | <code>integer</code> | Positive fallback intensity no greater than the field type's maximum; defaults to one. |
| <code>quantity?</code> | <code>integer</code> | Positive fallback field quantity; defaults to one. |
| <code>chance?</code> | <code>integer</code> | Fallback emission chance from one through 100; defaults to 100. |

### EnchantmentDefinition

<!-- ccb-lua-class:EnchantmentDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:6929</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6929)

**Fields (18):**

| Field | Type | Description |
| --- | --- | --- |
| <code>active_when</code> | <code>any</code> | none |
| <code>bodypart_change</code> | <code>any</code> | none |
| <code>custom</code> | <code>any</code> | none |
| <code>effect</code> | <code>any</code> | none |
| <code>encumbrance</code> | <code>any</code> | none |
| <code>every</code> | <code>fun(self:EnchantmentDefinition, turns:integer, options:CcbFakeSpellOptions):EnchantmentDefinition</code> | none |
| <code>hit_me</code> | <code>fun(self:EnchantmentDefinition, options:CcbFakeSpellOptions):EnchantmentDefinition</code> | none |
| <code>hit_you</code> | <code>fun(self:EnchantmentDefinition, options:CcbFakeSpellOptions):EnchantmentDefinition</code> | none |
| <code>id</code> | <code>any</code> | none |
| <code>incoming_damage</code> | <code>any</code> | none |
| <code>limb_score</code> | <code>any</code> | none |
| <code>max_hp</code> | <code>any</code> | none |
| <code>melee_damage</code> | <code>any</code> | none |
| <code>mutation</code> | <code>any</code> | none |
| <code>post_armor_damage</code> | <code>any</code> | none |
| <code>skill</code> | <code>any</code> | none |
| <code>value</code> | <code>fun(self:EnchantmentDefinition, value:string, options:CcbEnchantmentValueModifierOptions):EnchantmentDefinition</code> | none |
| <code>vision</code> | <code>fun(self:EnchantmentDefinition, options:CcbEnchantmentVisionOptions):EnchantmentDefinition</code> | none |

### EnchantmentDefinitionOptions

<!-- ccb-lua-class:EnchantmentDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:7336</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7336)

**Fields (7):**

| Field | Type | Description |
| --- | --- | --- |
| <code>item_instance?</code> | <code>boolean</code> | Store constant modifiers in each relic item instance. Numeric and distance handlers are rejected; activation and vision predicates stay linked across saves. |
| <code>id</code> | <code>string</code> | none |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | none |
| <code>description?</code> | <code>string&#124;LocalizedText</code> | none |
| <code>load_character_inputs?</code> | <code>CcbEnchantmentCharacterInputs</code> | Detached inputs available to activation, modifier and vision callbacks during save reconstruction. |
| <code>native_modifier_order?</code> | <code>boolean</code> | Invoke modifier handlers in the engine’s normal stat and damage slot order. |
| <code>[string]</code> | <code>any</code> | none |

### EndScreenDefinition

<!-- ccb-lua-class:EndScreenDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:4095</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4095)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |

**Methods and Functions (2):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:EndScreenDefinition.condition --><code>EndScreenDefinition:condition(handler_id)</code> | <code>handler_id</code>: <code>string</code> — Named callback registered with ccb.runtime.handler; it must return one boolean. | <code>EndScreenDefinition</code> — self | none |
| <!-- ccb-lua-function:EndScreenDefinition.info --><code>EndScreenDefinition:info(column, row, text)</code> | <code>column</code>: <code>integer</code> — Text column in the ASCII-art layout.<br><code>row</code>: <code>integer</code> — Text row in the ASCII-art layout.<br><code>text</code>: <code>string</code> — Player-facing information template. | <code>EndScreenDefinition</code> — self | none |

### EndScreenDefinitionOptions

<!-- ccb-lua-class:EndScreenDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:4081</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4081)

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable end-screen id. |
| <code>picture</code> | <code>string</code> | Native ASCII-art id. |
| <code>priority?</code> | <code>integer</code> | Higher priorities are considered first. |
| <code>last_words_label?</code> | <code>string</code> | Optional label for the final text input. |

### EventStatisticDefinition

<!-- ccb-lua-class:EventStatisticDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:6949</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6949)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>any</code> | none |

### EventTransformationDefinition

<!-- ccb-lua-class:EventTransformationDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:6952</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6952)

**Fields (10):**

| Field | Type | Description |
| --- | --- | --- |
| <code>derive</code> | <code>any</code> | none |
| <code>drop</code> | <code>any</code> | none |
| <code>id</code> | <code>any</code> | none |
| <code>where_any</code> | <code>any</code> | none |
| <code>where_equals</code> | <code>any</code> | none |
| <code>where_gt</code> | <code>any</code> | none |
| <code>where_gte</code> | <code>any</code> | none |
| <code>where_lt</code> | <code>any</code> | none |
| <code>where_lte</code> | <code>any</code> | none |
| <code>where_statistic</code> | <code>any</code> | none |

### ExplosionLightDefinition

<!-- ccb-lua-class:ExplosionLightDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:3663</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3663)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |

**Methods and Functions (5):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:ExplosionLightDefinition.duration --><code>ExplosionLightDefinition:duration(options)</code> | <code>options</code>: <code>ExplosionLightDurationOptions</code> | <code>ExplosionLightDefinition</code> — self | none |
| <!-- ccb-lua-function:ExplosionLightDefinition.screen_shake --><code>ExplosionLightDefinition:screen_shake(magnitude, duration_ms)</code> | <code>magnitude</code>: <code>number</code> — Non-negative peak screen displacement.<br><code>duration_ms</code>: <code>number</code> — Non-negative shake duration. | <code>ExplosionLightDefinition</code> — self | none |
| <!-- ccb-lua-function:ExplosionLightDefinition.shockwave --><code>ExplosionLightDefinition:shockwave(options)</code> | <code>options</code>: <code>ExplosionLightShockwaveOptions</code> | <code>ExplosionLightDefinition</code> — self | none |
| <!-- ccb-lua-function:ExplosionLightDefinition.stop --><code>ExplosionLightDefinition:stop(red, green, blue, alpha)</code> | <code>red</code>: <code>integer</code> — Color component from zero through 255.<br><code>green</code>: <code>integer</code> — Color component from zero through 255.<br><code>blue</code>: <code>integer</code> — Color component from zero through 255.<br><code>alpha</code>: <code>integer</code> — Translucent opacity from zero through 255. | <code>ExplosionLightDefinition</code> — self | none |
| <!-- ccb-lua-function:ExplosionLightDefinition.waves --><code>ExplosionLightDefinition:waves(options)</code> | <code>options</code>: <code>ExplosionLightWaveOptions</code> | <code>ExplosionLightDefinition</code> — self | none |

### ExplosionLightDefinitionOptions

<!-- ccb-lua-class:ExplosionLightDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:3637</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3637)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable explosion-light recipe id. |

### ExternalOptionDefinitionOptions

<!-- ccb-lua-class:ExternalOptionDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:7832</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7832)

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |
| <code>kind</code> | <code>&quot;bool&quot;&#124;&quot;int&quot;&#124;&quot;float&quot;&#124;&quot;string&quot;&#124;&quot;string_input&quot;</code> | none |
| <code>value</code> | <code>boolean&#124;number&#124;string</code> | none |

### FactionDefinition

<!-- ccb-lua-class:FactionDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:6541</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6541)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |

### FactionDefinitionOptions

<!-- ccb-lua-class:FactionDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:6520</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6520)

**Fields (19):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable faction id. |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | Player-facing name; defaults to id. The native faction display uses context-free translation. |
| <code>description?</code> | <code>string&#124;LocalizedText</code> | Player-facing description; plural text is rejected. |
| <code>likes?</code> | <code>integer</code> | Initial player like score. |
| <code>respects?</code> | <code>integer</code> | Initial player respect score. |
| <code>trusts?</code> | <code>integer</code> | Initial player trust score. |
| <code>known?</code> | <code>boolean</code> | Whether the player initially knows the faction. |
| <code>size?</code> | <code>integer</code> | Initial member count. |
| <code>power?</code> | <code>integer</code> | Initial power score. |
| <code>wealth?</code> | <code>integer</code> | Initial wealth score. |
| <code>food_calories?</code> | <code>integer</code> | Initial food energy in kilocalories. |
| <code>food_vitamins?</code> | <code>table&lt;string, integer&gt;</code> | Initial native vitamin units keyed by vitamin id. |
| <code>consumes_food?</code> | <code>boolean</code> | Whether faction members consume the shared supply. |
| <code>lone_wolf?</code> | <code>boolean</code> | Whether the faction is a lone-wolf faction. |
| <code>limited_area?</code> | <code>boolean</code> | Whether area claims are limited. |
| <code>currency?</code> | <code>string</code> | Existing item id used as faction currency. |
| <code>monster_faction?</code> | <code>string</code> | Existing monster-faction id; defaults to human. |
| <code>relations?</code> | <code>table&lt;string, string[]&gt;</code> | Relation flags keyed by target faction id. |
| <code>price_rules?</code> | <code>NpcPriceRuleOptions[]</code> | Faction trading rules; rule messages are singular text. |

### FactionMissionDefinition

<!-- ccb-lua-class:FactionMissionDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:5878</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5878)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |

**Methods and Functions (17):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:FactionMissionDefinition.activity --><code>FactionMissionDefinition:activity(value)</code> | <code>value</code>: <code>string</code> | <code>FactionMissionDefinition</code> — self | none |
| <!-- ccb-lua-function:FactionMissionDefinition.add_effect --><code>FactionMissionDefinition:add_effect(value)</code> | <code>value</code>: <code>string&#124;LocalizedText</code> | <code>FactionMissionDefinition</code> — self | none |
| <!-- ccb-lua-function:FactionMissionDefinition.add_items_possibility --><code>FactionMissionDefinition:add_items_possibility(value)</code> | <code>value</code>: <code>string&#124;LocalizedText</code> | <code>FactionMissionDefinition</code> — self | none |
| <!-- ccb-lua-function:FactionMissionDefinition.desc --><code>FactionMissionDefinition:desc(value)</code> | <code>value</code>: <code>string&#124;LocalizedText</code> | <code>FactionMissionDefinition</code> — self | none |
| <!-- ccb-lua-function:FactionMissionDefinition.description --><code>FactionMissionDefinition:description(value)</code> | <code>value</code>: <code>string&#124;LocalizedText</code> | <code>FactionMissionDefinition</code> — self | none |
| <!-- ccb-lua-function:FactionMissionDefinition.difficulty --><code>FactionMissionDefinition:difficulty(value)</code> | <code>value</code>: <code>string</code> | <code>FactionMissionDefinition</code> — self | none |
| <!-- ccb-lua-function:FactionMissionDefinition.effect --><code>FactionMissionDefinition:effect(value)</code> | <code>value</code>: <code>string&#124;LocalizedText</code> | <code>FactionMissionDefinition</code> — self | none |
| <!-- ccb-lua-function:FactionMissionDefinition.effects --><code>FactionMissionDefinition:effects(table)</code> | <code>table</code>: <code>(string&#124;LocalizedText)[]</code> | <code>FactionMissionDefinition</code> — self | none |
| <!-- ccb-lua-function:FactionMissionDefinition.footer --><code>FactionMissionDefinition:footer(value)</code> | <code>value</code>: <code>string&#124;LocalizedText</code> | <code>FactionMissionDefinition</code> — self | none |
| <!-- ccb-lua-function:FactionMissionDefinition.items_label --><code>FactionMissionDefinition:items_label(value)</code> | <code>value</code>: <code>string&#124;LocalizedText</code> | <code>FactionMissionDefinition</code> — self | none |
| <!-- ccb-lua-function:FactionMissionDefinition.items_possibilities --><code>FactionMissionDefinition:items_possibilities(table)</code> | <code>table</code>: <code>(string&#124;LocalizedText)[]</code> | <code>FactionMissionDefinition</code> — self | none |
| <!-- ccb-lua-function:FactionMissionDefinition.items_possibility --><code>FactionMissionDefinition:items_possibility(value)</code> | <code>value</code>: <code>string&#124;LocalizedText</code> | <code>FactionMissionDefinition</code> — self | none |
| <!-- ccb-lua-function:FactionMissionDefinition.name --><code>FactionMissionDefinition:name(value)</code> | <code>value</code>: <code>string&#124;LocalizedText</code> | <code>FactionMissionDefinition</code> — self | none |
| <!-- ccb-lua-function:FactionMissionDefinition.positions --><code>FactionMissionDefinition:positions(value)</code> | <code>value</code>: <code>integer</code> | <code>FactionMissionDefinition</code> — self | none |
| <!-- ccb-lua-function:FactionMissionDefinition.risk --><code>FactionMissionDefinition:risk(value)</code> | <code>value</code>: <code>string</code> | <code>FactionMissionDefinition</code> — self | none |
| <!-- ccb-lua-function:FactionMissionDefinition.skill --><code>FactionMissionDefinition:skill(value)</code> | <code>value</code>: <code>string</code> | <code>FactionMissionDefinition</code> — self | none |
| <!-- ccb-lua-function:FactionMissionDefinition.time --><code>FactionMissionDefinition:time(value)</code> | <code>value</code>: <code>string&#124;LocalizedText</code> | <code>FactionMissionDefinition</code> — self | none |

### FactionMissionDefinitionOptions

<!-- ccb-lua-class:FactionMissionDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:5862</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5862)

**Fields (14):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable faction mission id. |
| <code>name</code> | <code>string&#124;LocalizedText</code> | Name; plural text is rejected. |
| <code>desc</code> | <code>string&#124;LocalizedText</code> | Description; plural text is rejected. |
| <code>description?</code> | <code>string&#124;LocalizedText</code> | Description alias; plural text is rejected. |
| <code>skill?</code> | <code>string</code> | Required skill id. |
| <code>difficulty?</code> | <code>string</code> | Difficulty enum name. |
| <code>risk?</code> | <code>string</code> | Risk enum name. |
| <code>activity?</code> | <code>string</code> | Activity level name. |
| <code>time?</code> | <code>string&#124;LocalizedText</code> | Time estimate description; plural text is rejected. |
| <code>positions?</code> | <code>integer</code> | Number of positions (0-65535). |
| <code>items_label?</code> | <code>string&#124;LocalizedText</code> | Items label; plural text is rejected. |
| <code>items_possibilities?</code> | <code>(string&#124;LocalizedText)[]</code> | Items possibilities; plural text is rejected. |
| <code>effects?</code> | <code>(string&#124;LocalizedText)[]</code> | Mission effects descriptions; plural text is rejected. |
| <code>footer?</code> | <code>string&#124;LocalizedText</code> | Footer text; plural text is rejected. |

### FaultDefinition

<!-- ccb-lua-class:FaultDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:4737</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4737)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |

**Methods and Functions (3):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:FaultDefinition.block_fault --><code>FaultDefinition:block_fault(fault_id)</code> | <code>fault_id</code>: <code>string</code> — Fault id blocked by this fault. | <code>FaultDefinition</code> — self | none |
| <!-- ccb-lua-function:FaultDefinition.fix --><code>FaultDefinition:fix(fix_id)</code> | <code>fix_id</code>: <code>string</code> — Fault-fix id usable on this fault. | <code>FaultDefinition</code> — self | none |
| <!-- ccb-lua-function:FaultDefinition.flag --><code>FaultDefinition:flag(flag_id)</code> | <code>flag_id</code>: <code>string</code> — Native fault flag id. | <code>FaultDefinition</code> — self | none |

### FaultDefinitionOptions

<!-- ccb-lua-class:FaultDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:4718</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4718)

**Fields (17):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable fault id. |
| <code>fault_type</code> | <code>string</code> | Fault type id grouping faults by item prefix. |
| <code>name</code> | <code>string</code> | Player-facing fault name. |
| <code>description?</code> | <code>string</code> | Fault description. |
| <code>item_prefix?</code> | <code>string</code> | Prefix added to the affected item name. |
| <code>item_suffix?</code> | <code>string</code> | Suffix added to the affected item name. |
| <code>message?</code> | <code>string</code> | Message shown when the fault is discovered. |
| <code>color?</code> | <code>string</code> | Native color name. |
| <code>price_modifier?</code> | <code>number</code> | Item price multiplier; defaults to 1. |
| <code>degradation_mod?</code> | <code>integer</code> | Temporary degradation added by the fault. |
| <code>instant_damage?</code> | <code>integer</code> | Damage applied when the fault appears. |
| <code>contact_area_mod?</code> | <code>number</code> | Contact-area multiplier. |
| <code>rolling_resistance_mod?</code> | <code>number</code> | Rolling-resistance multiplier. |
| <code>vehicle_move_penalty_mod?</code> | <code>integer</code> | Vehicle move penalty. |
| <code>encumbrance_mod_flat?</code> | <code>integer</code> | Flat encumbrance modifier. |
| <code>encumbrance_mod_mult?</code> | <code>number</code> | Encumbrance multiplier. |
| <code>affected_by_degradation?</code> | <code>boolean</code> | Whether degradation affects the fault. |

### FaultFixDefinition

<!-- ccb-lua-class:FaultFixDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:4761</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4761)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |

**Methods and Functions (3):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:FaultFixDefinition.adds_fault --><code>FaultFixDefinition:adds_fault(fault_id)</code> | <code>fault_id</code>: <code>string</code> — Fault id added by the fix. | <code>FaultFixDefinition</code> — self | none |
| <!-- ccb-lua-function:FaultFixDefinition.removes_fault --><code>FaultFixDefinition:removes_fault(fault_id)</code> | <code>fault_id</code>: <code>string</code> — Fault id removed by the fix. | <code>FaultFixDefinition</code> — self | none |
| <!-- ccb-lua-function:FaultFixDefinition.requires_skill --><code>FaultFixDefinition:requires_skill(skill_id, level)</code> | <code>skill_id</code>: <code>string</code> — Native skill id.<br><code>level</code>: <code>integer</code> — Non-negative minimum skill level. | <code>FaultFixDefinition</code> — self | none |

### FaultFixDefinitionOptions

<!-- ccb-lua-class:FaultFixDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:4753</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4753)

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable fault-fix id. |
| <code>name</code> | <code>string</code> | Player-facing fix name. |
| <code>success_msg?</code> | <code>string</code> | Message shown on a successful fix. |
| <code>time_seconds?</code> | <code>integer</code> | Non-negative fix duration in seconds. |
| <code>mod_damage?</code> | <code>integer</code> | Damage modifier applied by the fix. |
| <code>mod_degradation?</code> | <code>integer</code> | Degradation modifier applied by the fix. |

### FaultGroupDefinition

<!-- ccb-lua-class:FaultGroupDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:3628</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3628)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |

**Methods and Functions (1):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:FaultGroupDefinition.fault --><code>FaultGroupDefinition:fault(fault_id, weight)</code> | <code>fault_id</code>: <code>string</code> — Native fault id.<br><code>weight</code>: <code>integer</code> — Positive selection weight. | <code>FaultGroupDefinition</code> — self | none |

### FaultGroupDefinitionOptions

<!-- ccb-lua-class:FaultGroupDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:3625</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3625)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable fault-group id. |

### FieldTypeDefinition

<!-- ccb-lua-class:FieldTypeDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:2785</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2785)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |

**Methods and Functions (4):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:FieldTypeDefinition.block_monster --><code>FieldTypeDefinition:block_monster(monster_id)</code> | <code>monster_id</code>: <code>string</code> — Existing or same-transaction Monster id. | <code>FieldTypeDefinition</code> — self | none |
| <!-- ccb-lua-function:FieldTypeDefinition.effect --><code>FieldTypeDefinition:effect(one_based_intensity, options)</code> | <code>one_based_intensity</code>: <code>integer</code><br><code>options</code>: <code>FieldEffectOptions</code> | <code>FieldTypeDefinition</code> — self | none |
| <!-- ccb-lua-function:FieldTypeDefinition.immune_monster --><code>FieldTypeDefinition:immune_monster(monster_id)</code> | <code>monster_id</code>: <code>string</code> — Existing or same-transaction Monster id. | <code>FieldTypeDefinition</code> — self | none |
| <!-- ccb-lua-function:FieldTypeDefinition.intensity --><code>FieldTypeDefinition:intensity(options)</code> | <code>options</code>: <code>FieldIntensityOptions</code> | <code>FieldTypeDefinition</code> — self | none |

### FieldTypeDefinitionOptions

<!-- ccb-lua-class:FieldTypeDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:2758</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2758)

**Fields (25):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable native field-type id. |
| <code>underwater_age_speedup_turns?</code> | <code>integer</code> | none |
| <code>outdoor_age_speedup_turns?</code> | <code>integer</code> | none |
| <code>decay_amount_factor?</code> | <code>integer</code> | none |
| <code>percent_spread?</code> | <code>integer</code> | Chance from zero through 100. |
| <code>gas_absorption_turns?</code> | <code>integer</code> | Non-negative absorption duration. |
| <code>priority?</code> | <code>integer</code> | none |
| <code>half_life_turns?</code> | <code>integer</code> | Non-negative half life. |
| <code>phase?</code> | <code>&#x27;null&#x27;&#124;&#x27;solid&#x27;&#124;&#x27;liquid&#x27;&#124;&#x27;gas&#x27;&#124;&#x27;plasma&#x27;</code> | none |
| <code>description_affix?</code> | <code>&#x27;in&#x27;&#124;&#x27;covered_in&#x27;&#124;&#x27;on&#x27;&#124;&#x27;under&#x27;&#124;&#x27;illuminated_by&#x27;</code> | none |
| <code>wandering_field?</code> | <code>string</code> | Existing or same-transaction FieldType id. |
| <code>looks_like?</code> | <code>string</code> | Tileset fallback id. |
| <code>splattering?</code> | <code>boolean</code> | none |
| <code>has_fire?</code> | <code>boolean</code> | none |
| <code>has_acid?</code> | <code>boolean</code> | none |
| <code>has_electricity?</code> | <code>boolean</code> | none |
| <code>has_fume?</code> | <code>boolean</code> | none |
| <code>moppable?</code> | <code>boolean</code> | none |
| <code>accelerated_decay?</code> | <code>boolean</code> | none |
| <code>display_items?</code> | <code>boolean</code> | none |
| <code>display_field?</code> | <code>boolean</code> | none |
| <code>linear_half_life?</code> | <code>boolean</code> | none |
| <code>indestructible?</code> | <code>boolean</code> | none |
| <code>mopsafe?</code> | <code>boolean</code> | none |
| <code>decrease_intensity_on_contact?</code> | <code>boolean</code> | none |

### ForestBiomeComponentDefinition

<!-- ccb-lua-class:ForestBiomeComponentDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:5801</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5801)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |

**Methods and Functions (4):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:ForestBiomeComponentDefinition.add_type --><code>ForestBiomeComponentDefinition:add_type(ter_furn_id, weight)</code> | <code>ter_furn_id</code>: <code>string</code> — Terrain, furniture, or region terrain furniture id.<br><code>weight</code>: <code>integer</code> — Positive weight. | <code>ForestBiomeComponentDefinition</code> — self | none |
| <!-- ccb-lua-function:ForestBiomeComponentDefinition.chance --><code>ForestBiomeComponentDefinition:chance(value)</code> | <code>value</code>: <code>integer</code> | <code>ForestBiomeComponentDefinition</code> — self | none |
| <!-- ccb-lua-function:ForestBiomeComponentDefinition.sequence --><code>ForestBiomeComponentDefinition:sequence(value)</code> | <code>value</code>: <code>integer</code> | <code>ForestBiomeComponentDefinition</code> — self | none |
| <!-- ccb-lua-function:ForestBiomeComponentDefinition.type --><code>ForestBiomeComponentDefinition:type(ter_furn_id, weight)</code> | <code>ter_furn_id</code>: <code>string</code> — Terrain, furniture, or region terrain furniture id.<br><code>weight</code>: <code>integer</code> — Positive weight. | <code>ForestBiomeComponentDefinition</code> — self | none |

### ForestBiomeComponentDefinitionOptions

<!-- ccb-lua-class:ForestBiomeComponentDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:5795</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5795)

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable forest biome component id. |
| <code>chance?</code> | <code>integer</code> | Feature chance; defaults to 0. |
| <code>sequence?</code> | <code>integer</code> | Feature sequence; defaults to 0. |
| <code>types?</code> | <code>PlatformWeightedEntry[]</code> | Component types; duplicate ids replace weights. |

### ForestBiomeMapgenDefinition

<!-- ccb-lua-class:ForestBiomeMapgenDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:6057</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6057)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |

**Methods and Functions (14):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:ForestBiomeMapgenDefinition.add_component --><code>ForestBiomeMapgenDefinition:add_component(value)</code> | <code>value</code>: <code>string</code> | <code>ForestBiomeMapgenDefinition</code> — self | none |
| <!-- ccb-lua-function:ForestBiomeMapgenDefinition.add_groundcover --><code>ForestBiomeMapgenDefinition:add_groundcover(ter_id, weight)</code> | <code>ter_id</code>: <code>string</code><br><code>weight</code>: <code>integer</code> | <code>ForestBiomeMapgenDefinition</code> — self | none |
| <!-- ccb-lua-function:ForestBiomeMapgenDefinition.add_terrain --><code>ForestBiomeMapgenDefinition:add_terrain(value)</code> | <code>value</code>: <code>string</code> | <code>ForestBiomeMapgenDefinition</code> — self | none |
| <!-- ccb-lua-function:ForestBiomeMapgenDefinition.add_terrain_furniture --><code>ForestBiomeMapgenDefinition:add_terrain_furniture(ter_id, chance, furniture_table)</code> | <code>ter_id</code>: <code>string</code><br><code>chance</code>: <code>integer</code><br><code>furniture_table</code>: <code>PlatformWeightedEntry[]</code> | <code>ForestBiomeMapgenDefinition</code> — self | none |
| <!-- ccb-lua-function:ForestBiomeMapgenDefinition.component --><code>ForestBiomeMapgenDefinition:component(value)</code> | <code>value</code>: <code>string</code> | <code>ForestBiomeMapgenDefinition</code> — self | none |
| <!-- ccb-lua-function:ForestBiomeMapgenDefinition.components --><code>ForestBiomeMapgenDefinition:components(table)</code> | <code>table</code>: <code>string[]</code> | <code>ForestBiomeMapgenDefinition</code> — self | none |
| <!-- ccb-lua-function:ForestBiomeMapgenDefinition.groundcover --><code>ForestBiomeMapgenDefinition:groundcover(ter_id, weight)</code> | <code>ter_id</code>: <code>string&#124;PlatformWeightedEntry[]</code><br><code>weight?</code>: <code>integer</code> | <code>ForestBiomeMapgenDefinition</code> — self | none |
| <!-- ccb-lua-function:ForestBiomeMapgenDefinition.item_group --><code>ForestBiomeMapgenDefinition:item_group(value)</code> | <code>value</code>: <code>string</code> | <code>ForestBiomeMapgenDefinition</code> — self | none |
| <!-- ccb-lua-function:ForestBiomeMapgenDefinition.item_group_chance --><code>ForestBiomeMapgenDefinition:item_group_chance(value)</code> | <code>value</code>: <code>integer</code> | <code>ForestBiomeMapgenDefinition</code> — self | none |
| <!-- ccb-lua-function:ForestBiomeMapgenDefinition.item_spawn_iterations --><code>ForestBiomeMapgenDefinition:item_spawn_iterations(value)</code> | <code>value</code>: <code>integer</code> | <code>ForestBiomeMapgenDefinition</code> — self | none |
| <!-- ccb-lua-function:ForestBiomeMapgenDefinition.sparseness_adjacency_factor --><code>ForestBiomeMapgenDefinition:sparseness_adjacency_factor(value)</code> | <code>value</code>: <code>integer</code> | <code>ForestBiomeMapgenDefinition</code> — self | none |
| <!-- ccb-lua-function:ForestBiomeMapgenDefinition.terrain --><code>ForestBiomeMapgenDefinition:terrain(value)</code> | <code>value</code>: <code>string</code> | <code>ForestBiomeMapgenDefinition</code> — self | none |
| <!-- ccb-lua-function:ForestBiomeMapgenDefinition.terrain_furniture --><code>ForestBiomeMapgenDefinition:terrain_furniture(ter_id, chance, furniture_table)</code> | <code>ter_id</code>: <code>string&#124;table&lt;string, {chance: integer, furniture: PlatformWeightedEntry[]}&gt;</code><br><code>chance?</code>: <code>integer</code><br><code>furniture_table?</code>: <code>PlatformWeightedEntry[]</code> | <code>ForestBiomeMapgenDefinition</code> — self | none |
| <!-- ccb-lua-function:ForestBiomeMapgenDefinition.terrains --><code>ForestBiomeMapgenDefinition:terrains(table)</code> | <code>table</code>: <code>string[]</code> | <code>ForestBiomeMapgenDefinition</code> — self | none |

### ForestBiomeMapgenDefinitionOptions

<!-- ccb-lua-class:ForestBiomeMapgenDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:6046</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6046)

**Fields (9):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable forest biome mapgen id. |
| <code>sparseness_adjacency_factor?</code> | <code>integer</code> | none |
| <code>item_group?</code> | <code>string</code> | none |
| <code>item_group_chance?</code> | <code>integer</code> | none |
| <code>item_spawn_iterations?</code> | <code>integer</code> | none |
| <code>terrains?</code> | <code>string[]</code> | none |
| <code>components?</code> | <code>string[]</code> | none |
| <code>groundcover?</code> | <code>PlatformWeightedEntry[]</code> | none |
| <code>terrain_furniture?</code> | <code>table&lt;string, {chance: integer, furniture: PlatformWeightedEntry[]}&gt;</code> | none |

### FurnitureDefinition

<!-- ccb-lua-class:FurnitureDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:4649</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4649)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |

**Methods and Functions (2):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:FurnitureDefinition.flag --><code>FurnitureDefinition:flag(flag_id)</code> | <code>flag_id</code>: <code>string</code> — Native furniture flag id. | <code>FurnitureDefinition</code> — self | none |
| <!-- ccb-lua-function:FurnitureDefinition.on_examine --><code>FurnitureDefinition:on_examine(handler_id)</code> | <code>handler_id</code>: <code>string</code> | <code>FurnitureDefinition</code> — self | none |

### FurnitureDefinitionOptions

<!-- ccb-lua-class:FurnitureDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:4622</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4622)

**Fields (25):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable furniture id. |
| <code>name</code> | <code>string&#124;LocalizedText</code> | Player-facing furniture name. |
| <code>description?</code> | <code>string&#124;LocalizedText</code> | Furniture description. |
| <code>color</code> | <code>string</code> | Native color name. |
| <code>color_grading_mask?</code> | <code>CcbMapColorGradingMask</code> | Type-level sprite recoloring; omitted or nil means no grading in this complete definition. |
| <code>symbol</code> | <code>string</code> | Single map symbol character. |
| <code>looks_like?</code> | <code>string</code> | Native tileset fallback furniture id. |
| <code>coverage?</code> | <code>integer</code> | Native signed-int concealment coverage. |
| <code>move_cost_mod?</code> | <code>integer</code> | Native signed-int move cost modifier; negative values make the furniture impassable. |
| <code>required_str?</code> | <code>integer</code> | Native movement strength requirement; -1 prevents moving the furniture. |
| <code>light_emitted?</code> | <code>integer</code> | Non-negative light emitted. |
| <code>comfort?</code> | <code>integer</code> | Non-negative sleeping comfort. |
| <code>max_volume_ml?</code> | <code>integer</code> | Non-negative native signed-int tile storage volume in milliliters; omission uses the game's DEFAULT_TILE_VOLUME. |
| <code>mass_grams?</code> | <code>integer</code> | Non-negative furniture mass in grams. |
| <code>keg_capacity_ml?</code> | <code>integer</code> | Non-negative keg storage volume in milliliters. |
| <code>transparent?</code> | <code>boolean</code> | Whether sight passes through. |
| <code>open?</code> | <code>string</code> | Furniture id to transform into when opened. |
| <code>close?</code> | <code>string</code> | Furniture id to transform into when closed. |
| <code>lockpick_result?</code> | <code>string</code> | Furniture id to transform into when lockpicked. |
| <code>crafting_pseudo_item?</code> | <code>string</code> | Item id used for in-place crafting. |
| <code>deployed_item?</code> | <code>string</code> | Item id that deploys this furniture. |
| <code>builtin_examine?</code> | <code>string</code> | Native examine action, such as deployed_furniture. |
| <code>surgery_skill_multiplier?</code> | <code>number</code> | Positive native surgery skill multiplier for autodocs. |
| <code>bash?</code> | <code>TileBashOptions</code> | none |
| <code>deconstruct_drops?</code> | <code>string</code> | Item group recovered by deconstructing the furniture. |

### GateDefinition

<!-- ccb-lua-class:GateDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:4710</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4710)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |

**Methods and Functions (1):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:GateDefinition.wall --><code>GateDefinition:wall(terrain_id)</code> | <code>terrain_id</code>: <code>string</code> — Terrain id usable as a gate wall section. | <code>GateDefinition</code> — self | none |

### GateDefinitionOptions

<!-- ccb-lua-class:GateDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:4699</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4699)

**Fields (9):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable gate id; the matching terrain acts as the winch. |
| <code>door</code> | <code>string</code> | Terrain id acting as the gate door. |
| <code>floor</code> | <code>string</code> | Terrain id acting as the gate floor. |
| <code>pull_message?</code> | <code>string</code> | Message shown when the gate is pulled. |
| <code>open_message?</code> | <code>string</code> | Message shown when the gate opens. |
| <code>close_message?</code> | <code>string</code> | Message shown when the gate closes. |
| <code>fail_message?</code> | <code>string</code> | Message shown when the gate fails. |
| <code>moves?</code> | <code>integer</code> | Non-negative operation cost in moves. |
| <code>bashing_damage?</code> | <code>integer</code> | Non-negative damage dealt by the closing gate. |

### HarvestDefinition

<!-- ccb-lua-class:HarvestDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:2396</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2396)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |

**Methods and Functions (3):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:HarvestDefinition.drop --><code>HarvestDefinition:drop(options)</code> | <code>options</code>: <code>HarvestDropOptions</code> | <code>HarvestDefinition</code> — self | none |
| <!-- ccb-lua-function:HarvestDefinition.item_fault --><code>HarvestDefinition:item_fault(output, fault_id)</code> | <code>output</code>: <code>string</code> — Output id staged earlier on this harvest definition.<br><code>fault_id</code>: <code>string</code> — Existing native item-fault id. | <code>HarvestDefinition</code> — self | none |
| <!-- ccb-lua-function:HarvestDefinition.item_flag --><code>HarvestDefinition:item_flag(output, flag_id)</code> | <code>output</code>: <code>string</code> — Output id staged earlier on this harvest definition.<br><code>flag_id</code>: <code>string</code> — Existing or same-transaction native item flag id. | <code>HarvestDefinition</code> — self | none |

### HarvestDefinitionOptions

<!-- ccb-lua-class:HarvestDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:2380</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2380)

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable harvest-list id referenced by monsters or other native content. |
| <code>message?</code> | <code>string</code> | Player-facing message used when this harvest is available. |
| <code>leftovers?</code> | <code>string</code> | Native item id left after butchery; defaults to `ruined_chunks`. |
| <code>butchery_requirements?</code> | <code>string</code> | Native butchery-requirements id; defaults to `default`. |

### HarvestDropTypeDefinition

<!-- ccb-lua-class:HarvestDropTypeDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:2372</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2372)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |

**Methods and Functions (1):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:HarvestDropTypeDefinition.skill --><code>HarvestDropTypeDefinition:skill(skill_id)</code> | <code>skill_id</code>: <code>string</code> — Native skill used by harvest rolls; the implicit default is `survival` when none are added. | <code>HarvestDropTypeDefinition</code> — self | none |

### HarvestDropTypeDefinitionOptions

<!-- ccb-lua-class:HarvestDropTypeDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:2361</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2361)

**Fields (9):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable harvest-drop type id. |
| <code>field_dress_success?</code> | <code>string</code> | Snippet category for successful field dressing. |
| <code>field_dress_failure?</code> | <code>string</code> | Snippet category for failed field dressing. |
| <code>butcher_success?</code> | <code>string</code> | Snippet category for successful butchery. |
| <code>butcher_failure?</code> | <code>string</code> | Snippet category for failed butchery. |
| <code>dissect_success?</code> | <code>string</code> | Snippet category for successful dissection. |
| <code>dissect_failure?</code> | <code>string</code> | Snippet category for failed dissection. |
| <code>item_group?</code> | <code>boolean</code> | Whether the harvested drop is an item-group id. |
| <code>dissect_only?</code> | <code>boolean</code> | Whether the drop is available only through dissection. |

### HelpTopicDefinition

<!-- ccb-lua-class:HelpTopicDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:4163</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4163)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |

**Methods and Functions (1):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:HelpTopicDefinition.paragraph --><code>HelpTopicDefinition:paragraph(text)</code> | <code>text</code>: <code>string&#124;LocalizedText</code> — Player-facing paragraph; native help tokens remain available and plural text is rejected. | <code>HelpTopicDefinition</code> — self | none |

### HelpTopicDefinitionOptions

<!-- ccb-lua-class:HelpTopicDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:4158</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4158)

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable Lua-first help-topic id. |
| <code>title</code> | <code>string&#124;LocalizedText</code> | Player-facing topic title; plural text is rejected. |
| <code>order?</code> | <code>integer</code> | Optional global display order; omitted topics append in deterministic Mod load order. |

### HitRangeDefinition

<!-- ccb-lua-class:HitRangeDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:3502</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3502)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>&#x27;global&#x27;</code> | Singleton identity; use `content.replace`. |

### HitRangeDefinitionOptions

<!-- ccb-lua-class:HitRangeDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:3499</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3499)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>even_good</code> | <code>integer[]</code> | Dense global dispersion table indexed by range. |

### ItemActionDefinition

<!-- ccb-lua-class:ItemActionDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:2211</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2211)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |

### ItemActionDefinitionOptions

<!-- ccb-lua-class:ItemActionDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:2207</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2207)

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable item-action id. |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | Display name; defaults to the id. Plural text is rejected. |

### ItemAmmunitionDefinitionOptions

<!-- ccb-lua-class:ItemAmmunitionDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:1367</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L1367)

**Fields (7):**

| Field | Type | Description |
| --- | --- | --- |
| <code>type</code> | <code>string</code> | Native ammunition-type id, including a type staged by this Mod. |
| <code>count?</code> | <code>integer</code> | Positive native signed-int default charges. Omission preserves an inherited slot; a new slot defaults to one. |
| <code>stack_size?</code> | <code>integer</code> | Positive native signed-int charges represented by the volume. Omission preserves an inherited slot; native finalization derives a new slot's size from default charges. |
| <code>damage?</code> | <code>ItemDamageEntry[]</code> | Replace the native ammunition damage entries. |
| <code>dispersion?</code> | <code>integer</code> | Nonnegative native ammunition dispersion. |
| <code>loudness?</code> | <code>integer</code> | Nonnegative native ammunition loudness. Omit for inherited or calculated loudness. |
| <code>recovery_chance?</code> | <code>integer</code> | Nonnegative native recovery chance after firing. |

### ItemCategoryDefinition

<!-- ccb-lua-class:ItemCategoryDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:6396</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6396)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |

**Methods and Functions (1):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:ItemCategoryDefinition.priority_zone --><code>ItemCategoryDefinition:priority_zone(zone_id, flags, filthy)</code> | <code>zone_id</code>: <code>string</code><br><code>flags</code>: <code>string[]</code> — Dense list of item flags; may be empty when `filthy` is true.<br><code>filthy?</code>: <code>boolean</code> — Whether the rule matches filthy items. | <code>ItemCategoryDefinition</code> — self | none |

### ItemCategoryDefinitionOptions

<!-- ccb-lua-class:ItemCategoryDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:6388</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6388)

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable inventory category id. |
| <code>header?</code> | <code>string&#124;LocalizedText</code> | Inventory header; defaults to id. Plural text is rejected. |
| <code>noun?</code> | <code>string&#124;LocalizedText</code> | Noun used in descriptive text; defaults to header. Plural text is rejected. |
| <code>sort_rank?</code> | <code>integer</code> | Lower ranks sort first. |
| <code>spawn_rate?</code> | <code>number</code> | Non-negative item spawn multiplier. |
| <code>zone?</code> | <code>string</code> | Default zone id. |

### ItemDefinition

<!-- ccb-lua-class:ItemDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:1175</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L1175)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |

**Methods and Functions (68):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:ItemDefinition.activate_effects --><code>ItemDefinition:activate_effects(options)</code> | <code>options</code>: <code>ItemActivationEffectsOptions</code> | <code>ItemDefinition</code> — self | Activate an item through the native drug action, including tolerance modifiers and charge consumption. |
| <!-- ccb-lua-function:ItemDefinition.adjust_measurements --><code>ItemDefinition:adjust_measurements(changes)</code> | <code>changes</code>: <code>ItemMeasurementChanges</code> | <code>ItemDefinition</code> | Adjust the inherited or explicitly set measurements before material substitutions. Scaled values truncate to native integer units. |
| <!-- ccb-lua-function:ItemDefinition.adjust_melee_damage --><code>ItemDefinition:adjust_melee_damage(changes)</code> | <code>changes</code>: <code>ItemMeleeDamageChanges</code> | <code>ItemDefinition</code> | Apply damage multipliers and then bonuses using native melee rounding, after any explicit melee damage. |
| <!-- ccb-lua-function:ItemDefinition.adjust_quality --><code>ItemDefinition:adjust_quality(id, level_offset)</code> | <code>id</code>: <code>string</code> — Existing staged or inherited quality ID.<br><code>level_offset</code>: <code>integer</code> — Signed level adjustment in the native integer range. | <code>ItemDefinition</code> — self | Adjust an existing quality level, preserving its native speed multiplier. |
| <!-- ccb-lua-function:ItemDefinition.ammo_pocket --><code>ItemDefinition:ammo_pocket(ammo_type, capacity)</code> | <code>ammo_type</code>: <code>string</code> — Existing or same-transaction ammunition-type ID.<br><code>capacity</code>: <code>integer</code> — Positive native signed-int capacity. | <code>ItemDefinition</code> — self | Accumulate an ammunition type and positive native signed-int capacity into one appended rigid ammunition-storage pocket. This leaves the item's native magazine subtype unchanged. |
| <!-- ccb-lua-function:ItemDefinition.ammunition --><code>ItemDefinition:ammunition(options)</code> | <code>options</code>: <code>ItemAmmunitionDefinitionOptions</code> | <code>ItemDefinition</code> — self | Create or update the native ammunition slot, preserving all unspecified inherited ballistics and effects. |
| <!-- ccb-lua-function:ItemDefinition.armor --><code>ItemDefinition:armor(options)</code> | <code>options?</code>: <code>ArmorDefinitionOptions</code> | <code>ItemDefinition</code> — self | Ensure the item has a native armor slot. Missing armor receives native defaults with no covered body parts; unspecified inherited armor data remains intact. |
| <!-- ccb-lua-function:ItemDefinition.armor_portion --><code>ItemDefinition:armor_portion(options)</code> | <code>options</code>: <code>ArmorPortionDefinitionOptions</code> | <code>ItemDefinition</code> — self | Append one native armor portion, ensuring an armor slot exists. Native finalization derives layers, sub-part aggregation and material properties. |
| <!-- ccb-lua-function:ItemDefinition.assemble_ammo_belt --><code>ItemDefinition:assemble_ammo_belt(belt)</code> | <code>belt</code>: <code>string</code> — Resulting belt item id. | <code>ItemDefinition</code> — self | Attach the native linkage action that assembles and loads the selected ammunition belt. |
| <!-- ccb-lua-function:ItemDefinition.book --><code>ItemDefinition:book(options)</code> | <code>options</code>: <code>BookDefinitionOptions</code> | <code>ItemDefinition</code> — self | none |
| <!-- ccb-lua-function:ItemDefinition.capture_creature --><code>ItemDefinition:capture_creature(max_size)</code> | <code>max_size</code>: <code>&#x27;TINY&#x27;&#124;&#x27;SMALL&#x27;&#124;&#x27;MEDIUM&#x27;&#124;&#x27;LARGE&#x27;&#124;&#x27;HUGE&#x27;</code> | <code>ItemDefinition</code> — self | Install the native capture and release action with a maximum creature size. |
| <!-- ccb-lua-function:ItemDefinition.cast_spell --><code>ItemDefinition:cast_spell(options)</code> | <code>options</code>: <code>ItemSpellUseOptions</code> | <code>ItemDefinition</code> — self | Attach the native spell activation action. |
| <!-- ccb-lua-function:ItemDefinition.cast_spell_on_expiry --><code>ItemDefinition:cast_spell_on_expiry(options)</code> | <code>options</code>: <code>ItemSpellUseOptions</code> | <code>ItemDefinition</code> — self | Cast a spell through the native expiry action when the active countdown ends. |
| <!-- ccb-lua-function:ItemDefinition.clear_flags --><code>ItemDefinition:clear_flags()</code> | none | <code>ItemDefinition</code> — self | Clear inherited and staged item flags. Add replacement flags with flag. |
| <!-- ccb-lua-function:ItemDefinition.clear_melee_damage --><code>ItemDefinition:clear_melee_damage()</code> | none | <code>ItemDefinition</code> — self | Clear inherited and staged melee damage. Add replacement values with melee_damage. |
| <!-- ccb-lua-function:ItemDefinition.clear_mounted_charge --><code>ItemDefinition:clear_mounted_charge()</code> | none | <code>ItemDefinition</code> | Remove an inherited mounted charge profile. |
| <!-- ccb-lua-function:ItemDefinition.clear_tick_actions --><code>ItemDefinition:clear_tick_actions()</code> | none | <code>ItemDefinition</code> — self | Remove inherited and staged active-processing actions. Activation, expiry and consumption actions are independent. |
| <!-- ccb-lua-function:ItemDefinition.clear_use_actions --><code>ItemDefinition:clear_use_actions()</code> | none | <code>ItemDefinition</code> — self | Remove inherited activation actions and reset staged callbacks, transformations, messages, treatment, spell use, cable linking, capture, deployment, fire starting, trap placement, instrument activation, belt assembly, native_use, reveal_map, deploy_appliance, teach_spells and martial_arts_manual. Call on_use afterwards to install a replacement action. Consumption hooks are independent. |
| <!-- ccb-lua-function:ItemDefinition.comestible --><code>ItemDefinition:comestible(options)</code> | <code>options</code>: <code>ComestibleDefinitionOptions</code> | <code>ItemDefinition</code> — self | none |
| <!-- ccb-lua-function:ItemDefinition.conditional_names --><code>ItemDefinition:conditional_names(rules)</code> | <code>rules</code>: <code>ItemConditionalName[]</code> | <code>ItemDefinition</code> — self | Replace inherited conditional names. The native item name applies the supplied rules in order. |
| <!-- ccb-lua-function:ItemDefinition.container_pocket --><code>ItemDefinition:container_pocket(options)</code> | <code>options</code>: <code>ItemContainerPocketOptions</code> | <code>ItemDefinition</code> — self | Append an ordinary native storage pocket. Existing pockets keep their order. |
| <!-- ccb-lua-function:ItemDefinition.deploy_appliance --><code>ItemDefinition:deploy_appliance(base_item)</code> | <code>base_item</code>: <code>string</code> — Item ID used by the native appliance deployment action. | <code>ItemDefinition</code> — self | Install native appliance deployment using the given appliance base item. |
| <!-- ccb-lua-function:ItemDefinition.deploy_furniture --><code>ItemDefinition:deploy_furniture(furniture_id)</code> | <code>furniture_id</code>: <code>string</code> — Native furniture id. | <code>ItemDefinition</code> — self | Install the native furniture deployment action, including its target choice and placement checks. |
| <!-- ccb-lua-function:ItemDefinition.deploy_monster --><code>ItemDefinition:deploy_monster(options)</code> | <code>options</code>: <code>ItemMonsterDeploymentOptions</code> | <code>ItemDefinition</code> — self | Install the native item deployment action with its normal placement and programming checks. |
| <!-- ccb-lua-function:ItemDefinition.fault --><code>ItemDefinition:fault(id, weight)</code> | <code>id</code>: <code>string</code><br><code>weight</code>: <code>integer</code> | <code>ItemDefinition</code> | Append a possible native fault to the item. |
| <!-- ccb-lua-function:ItemDefinition.fault_group --><code>ItemDefinition:fault_group(id, options)</code> | <code>id</code>: <code>string</code><br><code>options</code>: <code>ItemFaultGroupOptions</code> | <code>ItemDefinition</code> | Append faults from a native fault group. |
| <!-- ccb-lua-function:ItemDefinition.file_storage_pocket --><code>ItemDefinition:file_storage_pocket(options)</code> | <code>options</code>: <code>ItemFileStoragePocketOptions</code> | <code>ItemDefinition</code> — self | Append a native electronic file storage pocket in call order. |
| <!-- ccb-lua-function:ItemDefinition.firestarter --><code>ItemDefinition:firestarter(options)</code> | <code>options</code>: <code>ItemFirestarterOptions</code> | <code>ItemDefinition</code> — self | Install the native fire-starting action and its targeting flow. |
| <!-- ccb-lua-function:ItemDefinition.flag --><code>ItemDefinition:flag(id)</code> | <code>id</code>: <code>string</code> | <code>ItemDefinition</code> — self | none |
| <!-- ccb-lua-function:ItemDefinition.heal --><code>ItemDefinition:heal(options)</code> | <code>options</code>: <code>ItemHealingOptions</code> | <code>ItemDefinition</code> — self | Install native first-aid targeting, skill scaling and item consumption. |
| <!-- ccb-lua-function:ItemDefinition.link_cable --><code>ItemDefinition:link_cable(options)</code> | <code>options</code>: <code>ItemCableLinkOptions</code> | <code>ItemDefinition</code> — self | Install the native cable action and its endpoint selection. |
| <!-- ccb-lua-function:ItemDefinition.magazine_ammo --><code>ItemDefinition:magazine_ammo(ammo_type, capacity)</code> | <code>ammo_type</code>: <code>string</code><br><code>capacity</code>: <code>integer</code> | <code>ItemDefinition</code> — self | none |
| <!-- ccb-lua-function:ItemDefinition.magazine_capacity --><code>ItemDefinition:magazine_capacity(capacity)</code> | <code>capacity</code>: <code>integer</code> — Positive legacy magazine capacity, independent of per-ammo pocket restrictions. | <code>ItemDefinition</code> — self | none |
| <!-- ccb-lua-function:ItemDefinition.magazine_pocket --><code>ItemDefinition:magazine_pocket(options)</code> | <code>options</code>: <code>ItemMagazinePocketOptions</code> | <code>ItemDefinition</code> — self | Append a native ammunition magazine pocket in call order. |
| <!-- ccb-lua-function:ItemDefinition.magazine_well --><code>ItemDefinition:magazine_well(options)</code> | <code>options</code>: <code>MagazineWellDefinitionOptions</code> | <code>ItemDefinition</code> — self | Append one native magazine-well pocket. Existing pockets remain in their original order. |
| <!-- ccb-lua-function:ItemDefinition.martial_arts_manual --><code>ItemDefinition:martial_arts_manual()</code> | none | <code>ItemDefinition</code> — self | Install the native martial-arts learning action. The book supplies the style. |
| <!-- ccb-lua-function:ItemDefinition.mass_grams --><code>ItemDefinition:mass_grams(grams)</code> | <code>grams</code>: <code>integer</code> | <code>ItemDefinition</code> — self | none |
| <!-- ccb-lua-function:ItemDefinition.mass_milligrams --><code>ItemDefinition:mass_milligrams(milligrams)</code> | <code>milligrams</code>: <code>integer</code> — Non-negative native signed-64-bit mass. Replaces any previously staged gram mass. | <code>ItemDefinition</code> — self | none |
| <!-- ccb-lua-function:ItemDefinition.material --><code>ItemDefinition:material(id, portions)</code> | <code>id</code>: <code>string</code><br><code>portions</code>: <code>integer</code> | <code>ItemDefinition</code> — self | none |
| <!-- ccb-lua-function:ItemDefinition.melee_damage --><code>ItemDefinition:melee_damage(damage_type, amount)</code> | <code>damage_type</code>: <code>string</code><br><code>amount</code>: <code>number</code> | <code>ItemDefinition</code> — self | none |
| <!-- ccb-lua-function:ItemDefinition.message_on_use --><code>ItemDefinition:message_on_use(options)</code> | <code>options</code>: <code>ItemUseMessageOptions</code> | <code>ItemDefinition</code> — self | Install the native message action, which displays text without consuming charges. |
| <!-- ccb-lua-function:ItemDefinition.mounted_charge --><code>ItemDefinition:mounted_charge(options)</code> | <code>options</code>: <code>ItemMountedChargeOptions</code> | <code>ItemDefinition</code> | Set the native mounted charge profile. |
| <!-- ccb-lua-function:ItemDefinition.music_on_tick --><code>ItemDefinition:music_on_tick(options)</code> | <code>options</code>: <code>ItemTickMusicOptions</code> | <code>ItemDefinition</code> — self | Play music through native active-item processing. |
| <!-- ccb-lua-function:ItemDefinition.native_on_expiry --><code>ItemDefinition:native_on_expiry(action)</code> | <code>action</code>: <code>string</code> — Registered native action ID. | <code>ItemDefinition</code> — self | Set a single parameterless native action to run when the active countdown expires. |
| <!-- ccb-lua-function:ItemDefinition.native_on_tick --><code>ItemDefinition:native_on_tick(action)</code> | <code>action</code>: <code>string</code> — Registered native action ID. | <code>ItemDefinition</code> — self | Install a parameterless native action for active item processing. |
| <!-- ccb-lua-function:ItemDefinition.native_use --><code>ItemDefinition:native_use(action)</code> | <code>action</code>: <code>string</code> — Native action ID. | <code>ItemDefinition</code> — self | Attach a registered native item action that requires no per-item configuration. |
| <!-- ccb-lua-function:ItemDefinition.on_consume --><code>ItemDefinition:on_consume(handler_id, label)</code> | <code>handler_id</code>: <code>string</code><br><code>label?</code>: <code>string</code> | <code>ItemDefinition</code> — self | none |
| <!-- ccb-lua-function:ItemDefinition.on_tick --><code>ItemDefinition:on_tick(handler_id)</code> | <code>handler_id</code>: <code>string</code> — Registered handler id. | <code>ItemDefinition</code> — self | Append one named Lua callback to the item's native active-processing actions. The callback has the same item/character/position payload as on_use; character is nil for an uncarried item. It runs only when native processing ticks the active item, including on the map. Return nil or zero for ordinary ticking; a positive native return retains the engine's charge/destruction policy. |
| <!-- ccb-lua-function:ItemDefinition.on_use --><code>ItemDefinition:on_use(handler_id, label, description, options)</code> | <code>handler_id</code>: <code>string</code><br><code>label?</code>: <code>string&#124;LocalizedText</code> — Action menu label; content.text stays dynamically translated, plain strings remain literal, and omission defaults to handler_id.<br><code>description?</code>: <code>string&#124;LocalizedText</code> — Action description shown in item info.<br><code>options?</code>: <code>ItemUseActionOptions</code> | <code>ItemDefinition</code> — self | none |
| <!-- ccb-lua-function:ItemDefinition.passive_enchantment --><code>ItemDefinition:passive_enchantment(enchantment_id)</code> | <code>enchantment_id</code>: <code>string</code> — Existing or same-transaction enchantment id. | <code>ItemDefinition</code> — self | Append a passive native enchantment, preserving item-instance behavior and inherited passives. |
| <!-- ccb-lua-function:ItemDefinition.place_trap --><code>ItemDefinition:place_trap(options)</code> | <code>options</code>: <code>ItemTrapPlacementOptions</code> | <code>ItemDefinition</code> — self | Install the native trap placement action with its ordinary restrictions. |
| <!-- ccb-lua-function:ItemDefinition.play_instrument --><code>ItemDefinition:play_instrument()</code> | none | <code>ItemDefinition</code> — self | Install the native action that starts or stops playing the instrument. |
| <!-- ccb-lua-function:ItemDefinition.price_cents --><code>ItemDefinition:price_cents(cents)</code> | <code>cents</code>: <code>integer</code> | <code>ItemDefinition</code> — self | none |
| <!-- ccb-lua-function:ItemDefinition.price_postapoc_cents --><code>ItemDefinition:price_postapoc_cents(cents)</code> | <code>cents</code>: <code>integer</code> | <code>ItemDefinition</code> — self | none |
| <!-- ccb-lua-function:ItemDefinition.quality --><code>ItemDefinition:quality(id, level, speed)</code> | <code>id</code>: <code>string</code><br><code>level</code>: <code>integer</code><br><code>speed?</code>: <code>number</code> — Positive native quality speed multiplier. Defaults to one. | <code>ItemDefinition</code> — self | none |
| <!-- ccb-lua-function:ItemDefinition.replace_material --><code>ItemDefinition:replace_material(original, replacement)</code> | <code>original</code>: <code>string</code><br><code>replacement</code>: <code>string</code> | <code>ItemDefinition</code> | Substitute a material and adjust mass using the two material densities. Multiple substitutions apply in call order. |
| <!-- ccb-lua-function:ItemDefinition.reveal_map --><code>ItemDefinition:reveal_map(options)</code> | <code>options</code>: <code>ItemMapRevealOptions</code> | <code>ItemDefinition</code> — self | Install the native map use action with its ordinary vision and prior-use rules. |
| <!-- ccb-lua-function:ItemDefinition.sound_on_tick --><code>ItemDefinition:sound_on_tick(options)</code> | <code>options</code>: <code>ItemTickSoundOptions</code> | <code>ItemDefinition</code> — self | Emit a native sound while this item is active. |
| <!-- ccb-lua-function:ItemDefinition.teach_spells --><code>ItemDefinition:teach_spells(spells)</code> | <code>spells</code>: <code>string[]</code> — Native spell IDs. | <code>ItemDefinition</code> — self | Install the native spell-learning action with the supplied spell menu order. |
| <!-- ccb-lua-function:ItemDefinition.throw_correction --><code>ItemDefinition:throw_correction(options)</code> | <code>options?</code>: <code>ItemThrowCorrection</code> | <code>ItemDefinition</code> — self | Set a complete throwing correction for compatible projectiles while this item is wielded. Pass nil to clear an inherited profile. |
| <!-- ccb-lua-function:ItemDefinition.throwing_damage --><code>ItemDefinition:throwing_damage(entries)</code> | <code>entries</code>: <code>ItemDamageEntry[]</code> — Ordered damage entries. Native rules combine repeated types. | <code>ItemDefinition</code> — self | Replace the native throwing damage profile. An empty list restores native default derivation. |
| <!-- ccb-lua-function:ItemDefinition.tool --><code>ItemDefinition:tool(options)</code> | <code>options?</code>: <code>ToolDefinitionOptions</code> | <code>ItemDefinition</code> — self | Ensure the native tool slot exists; unspecified settings remain inherited or use native defaults for a new tool. |
| <!-- ccb-lua-function:ItemDefinition.transform_into --><code>ItemDefinition:transform_into(result)</code> | <code>result</code>: <code>ItemTransformationOptions</code> | <code>ItemDefinition</code> — self | Set a fixed native result for automatic deactivation, expiry and tool depletion. |
| <!-- ccb-lua-function:ItemDefinition.transform_on_tick --><code>ItemDefinition:transform_on_tick(options)</code> | <code>options</code>: <code>ItemUseTransformationOptions</code> — Native transform options without an interactive timer or minimum age. | <code>ItemDefinition</code> — self | Use the native transform action during active item processing. |
| <!-- ccb-lua-function:ItemDefinition.transform_on_use --><code>ItemDefinition:transform_on_use(options)</code> | <code>options</code>: <code>ItemUseTransformationOptions</code> | <code>ItemDefinition</code> — self | Attach the native transformation action and its activation requirements. |
| <!-- ccb-lua-function:ItemDefinition.variants --><code>ItemDefinition:variants(variants)</code> | <code>variants</code>: <code>ItemVariantDefinitionOptions[]</code> | <code>ItemDefinition</code> — self | Replace the inherited variant list, preserving the order of the supplied entries. |
| <!-- ccb-lua-function:ItemDefinition.vitamin --><code>ItemDefinition:vitamin(vitamin_id, amount)</code> | <code>vitamin_id</code>: <code>string</code> — Existing or same-transaction vitamin id.<br><code>amount</code>: <code>integer</code> — Vitamin units per serving. | <code>ItemDefinition</code> — self | none |
| <!-- ccb-lua-function:ItemDefinition.volume_ml --><code>ItemDefinition:volume_ml(milliliters)</code> | <code>milliliters</code>: <code>integer</code> | <code>ItemDefinition</code> — self | none |

### ItemDefinitionOptions

<!-- ccb-lua-class:ItemDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:1125</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L1125)

**Fields (48):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable item type id. |
| <code>abstract?</code> | <code>boolean</code> | Register an inheritance template without creating an item that can spawn. |
| <code>copy_from?</code> | <code>string</code> | Existing item id used as the patch base. A replacement may use its own id to copy the preceding native definition. |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | Display name; defaults to id. Explicit plural text supplies counted names. |
| <code>description?</code> | <code>string&#124;LocalizedText</code> | Player-facing description; plural text is rejected. |
| <code>symbol?</code> | <code>string</code> | Map symbol; defaults to `?`. |
| <code>color?</code> | <code>string</code> | Native color id. |
| <code>color_grading_mask?</code> | <code>CcbColorGradingMask</code> | Omit to inherit from `copy_from`; `{}` sets an identity mask. |
| <code>category?</code> | <code>string</code> | Native item-category id. |
| <code>looks_like?</code> | <code>string</code> | Tileset key used for presentation fallback; need not identify a registered item. |
| <code>ascii_picture?</code> | <code>string</code> | Native ASCII art id for the item. |
| <code>snippet_category?</code> | <code>string</code> | Snippet category from which the item draws descriptions. |
| <code>variant_kind?</code> | <code>&#x27;generic&#x27;&#124;&#x27;gun&#x27;&#124;&#x27;drug&#x27;</code> | Selects the category of the native item-variant option. |
| <code>melee_to_hit?</code> | <code>integer</code> | Native melee accuracy modifier. |
| <code>melee_accuracy?</code> | <code>ItemMeleeAccuracyOptions</code> | Compute to-hit from the native melee profile. Supply either melee_accuracy or melee_to_hit. |
| <code>electronic_size_kb?</code> | <code>integer</code> | Native electronic file size in kilobytes. |
| <code>countdown_turns?</code> | <code>integer</code> | Native countdown interval for a newly created item. Zero disables an inherited interval. |
| <code>stackable?</code> | <code>boolean</code> | Whether identical items combine into a stack. |
| <code>stack_size?</code> | <code>integer</code> | Positive number of units represented by the item's volume. |
| <code>light?</code> | <code>integer</code> | Native light emission. |
| <code>max_worn?</code> | <code>integer</code> | Native per-type wear limit. |
| <code>insulation?</code> | <code>number</code> | Native item insulation factor. |
| <code>display_type?</code> | <code>&#x27;DEFAULT&#x27;&#124;&#x27;BY_WEIGHT&#x27;&#124;&#x27;BY_VOLUME&#x27;&#124;&#x27;BY_LENGTH&#x27;</code> | Native presentation units. |
| <code>phase?</code> | <code>&#x27;null&#x27;&#124;&#x27;solid&#x27;&#124;&#x27;liquid&#x27;&#124;&#x27;gas&#x27;&#124;&#x27;plasma&#x27;</code> | Physical phase. Fresh liquids use the game's smart display default when no display type is specified. |
| <code>fall_damage_reduction?</code> | <code>integer</code> | Native fall damage reduction when landing on this item. |
| <code>repair_like?</code> | <code>string</code> | Item type used to resolve repair tools for this item. |
| <code>source_monster?</code> | <code>string</code> | Native monster type used as the source of a corpse. |
| <code>capture_capacity?</code> | <code>&#x27;TINY&#x27;&#124;&#x27;SMALL&#x27;&#124;&#x27;MEDIUM&#x27;&#124;&#x27;LARGE&#x27;&#124;&#x27;HUGE&#x27;</code> | Maximum creature size for native capture actions, including vehicle carriers. |
| <code>field_emissions?</code> | <code>string[]</code> | Replace the native field emission IDs used while this item processes. |
| <code>repair_materials?</code> | <code>string[]</code> | Replace the native material IDs used to resolve compatible repair tools. |
| <code>expand_snippets?</code> | <code>boolean</code> | Expand description snippet tags when the item is created. |
| <code>techniques?</code> | <code>string[]</code> | Replace the item's martial technique list. |
| <code>remove_techniques?</code> | <code>string[]</code> | Remove these existing martial techniques after applying replacements. |
| <code>weapon_categories?</code> | <code>string[]</code> | Replace the item's weapon categories. |
| <code>replace_qualities?</code> | <code>boolean</code> | Clear inherited tool qualities before applying staged qualities. |
| <code>charged_qualities?</code> | <code>ItemChargedQualityOptions[]</code> | Replace tool qualities that require power. An empty array clears the inherited list. |
| <code>remove_qualities?</code> | <code>string[]</code> | Remove these existing tool qualities after applying staged qualities and adjustments. |
| <code>replace_pockets?</code> | <code>boolean</code> | Clear inherited pockets before applying staged pockets. |
| <code>minimum_skills?</code> | <code>table&lt;string, integer&gt;</code> | Replace native skill requirements by skill ID. |
| <code>throwing_recovery_chance?</code> | <code>integer</code> | Native recovery probability after a throw, from 0 to 100. |
| <code>default_container?</code> | <code>string</code> | Default package item id; `null` explicitly disables inherited packaging. |
| <code>mass_grams?</code> | <code>integer</code> | Non-negative mass in grams. |
| <code>mass_milligrams?</code> | <code>integer</code> | Non-negative native signed-64-bit mass in milligrams; cannot be combined with mass_grams in one constructor. |
| <code>volume_ml?</code> | <code>integer</code> | Non-negative volume in milliliters. |
| <code>longest_side_mm?</code> | <code>integer</code> | Longest side in millimeters. Omit to inherit; -1 derives length from volume. |
| <code>price_cents?</code> | <code>integer</code> | Non-negative pre-Cataclysm price in cents. |
| <code>price_postapoc_cents?</code> | <code>integer</code> | Non-negative post-Cataclysm price in cents. |
| <code>magazine_capacity?</code> | <code>integer</code> | Positive legacy magazine capacity, independent of per-ammo pocket restrictions. |

### ItemGroupDefinition

<!-- ccb-lua-class:ItemGroupDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:2812</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2812)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |

**Methods and Functions (3):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:ItemGroupDefinition.entry --><code>ItemGroupDefinition:entry(options)</code> | <code>options</code>: <code>ItemGroupEntryOptions</code> | <code>ItemGroupDefinition</code> — self | none |
| <!-- ccb-lua-function:ItemGroupDefinition.group --><code>ItemGroupDefinition:group(group_id, probability)</code> | <code>group_id</code>: <code>string</code> — Existing or same-transaction ItemGroup id.<br><code>probability?</code>: <code>integer</code> — Positive distribution weight or collection percentage. | <code>ItemGroupDefinition</code> — self | none |
| <!-- ccb-lua-function:ItemGroupDefinition.item --><code>ItemGroupDefinition:item(item_id, probability, variant)</code> | <code>item_id</code>: <code>string</code> — Existing or same-transaction Item id.<br><code>probability?</code>: <code>integer</code> — Positive distribution weight or collection percentage.<br><code>variant?</code>: <code>string</code> — Native item variant id. | <code>ItemGroupDefinition</code> — self | none |

### ItemGroupDefinitionOptions

<!-- ccb-lua-class:ItemGroupDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:2802</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2802)

**Fields (8):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable native item-group id. |
| <code>kind?</code> | <code>&#x27;distribution&#x27;&#124;&#x27;collection&#x27;</code> | none |
| <code>with_ammo?</code> | <code>integer</code> | Chance from zero through 100. |
| <code>with_magazine?</code> | <code>integer</code> | Chance from zero through 100. |
| <code>container?</code> | <code>string</code> | Item containing the group's output. |
| <code>container_variant?</code> | <code>string</code> | Variant of the group's container item. |
| <code>overflow?</code> | <code>&#x27;none&#x27;&#124;&#x27;spill&#x27;&#124;&#x27;discard&#x27;</code> | Native overflow behavior for a group with a container. |
| <code>sealed?</code> | <code>boolean</code> | Whether the group's container is sealed. Defaults to true. |

### ItemMigrationDefinition

<!-- ccb-lua-class:ItemMigrationDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:4911</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4911)

### ItemMigrationDefinitionOptions

<!-- ccb-lua-class:ItemMigrationDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:4900</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4900)

**Fields (9):**

| Field | Type | Description |
| --- | --- | --- |
| <code>from</code> | <code>string&#124;string[]</code> | Legacy item id or dense array of ids. |
| <code>to</code> | <code>string</code> | Replacement item id. |
| <code>from_variant?</code> | <code>string</code> | Apply only when the old item has this variant. |
| <code>variant?</code> | <code>string</code> | Variant assigned on the resulting item. |
| <code>flags?</code> | <code>string[]</code> | Item flags added on migration. |
| <code>charges?</code> | <code>integer</code> | Positive charges replace the saved charge count; zero preserves it. |
| <code>contents?</code> | <code>ItemMigrationContentOptions[]</code> | Items inserted in the declared order. |
| <code>sealed?</code> | <code>boolean</code> | Seal migrated contents; defaults to true. |
| <code>reset_item_vars?</code> | <code>boolean</code> | Reset instance variables to the replacement item's defaults. |

### ItemVariantDefinitionOptions

<!-- ccb-lua-class:ItemVariantDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:1340</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L1340)

**Fields (9):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable native variant ID. |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | Localized variant name. Defaults to the base item's name. |
| <code>description?</code> | <code>string&#124;LocalizedText</code> | Variant description. Defaults to the base item's description. |
| <code>symbol?</code> | <code>string</code> | Map symbol override. |
| <code>color?</code> | <code>string</code> | Native color override. |
| <code>ascii_picture?</code> | <code>string</code> | Native ASCII art override. |
| <code>weight?</code> | <code>integer</code> | Non-negative selection weight. Defaults to one. |
| <code>append?</code> | <code>boolean</code> | Append the variant's description to the base description. |
| <code>expand_snippets?</code> | <code>boolean</code> | Expand snippet tags on item creation. |

### JsonFlagDefinition

<!-- ccb-lua-class:JsonFlagDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:6248</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6248)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |

**Methods and Functions (1):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:JsonFlagDefinition.conflicts_with --><code>JsonFlagDefinition:conflicts_with(flag_id)</code> | <code>flag_id</code>: <code>string</code> | <code>JsonFlagDefinition</code> — self | none |

### JsonFlagDefinitionOptions

<!-- ccb-lua-class:JsonFlagDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:6236</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6236)

**Fields (10):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable flag id. |
| <code>info?</code> | <code>string&#124;LocalizedText</code> | Informative UI text; plural text is rejected. |
| <code>restriction?</code> | <code>string&#124;LocalizedText</code> | Restriction phrase; plural text is rejected. |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | Player-facing name; plural text is rejected. |
| <code>item_prefix?</code> | <code>string&#124;LocalizedText</code> | Item-name prefix; plural text is rejected. |
| <code>item_suffix?</code> | <code>string&#124;LocalizedText</code> | Item-name suffix; plural text is rejected. |
| <code>requires_flag?</code> | <code>string</code> | Required companion flag id. |
| <code>taste_modifier?</code> | <code>integer</code> | Comestible fun modifier. |
| <code>inherit?</code> | <code>boolean</code> | Whether attached items pass the flag to their base item. |
| <code>craft_inherit?</code> | <code>boolean</code> | Whether components pass the flag to a crafted item. |

### LimbScoreDefinition

<!-- ccb-lua-class:LimbScoreDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:3495</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3495)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |

### LimbScoreDefinitionOptions

<!-- ccb-lua-class:LimbScoreDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:3489</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3489)

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable limb-score id. |
| <code>name?</code> | <code>string</code> | Player-facing score name; defaults to id. |
| <code>affected_by_wounds?</code> | <code>boolean</code> | Whether wounds reduce this score. |
| <code>affected_by_encumbrance?</code> | <code>boolean</code> | Whether encumbrance reduces this score. |

### MagazineWellDefinitionOptions

<!-- ccb-lua-class:MagazineWellDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:1823</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L1823) · **Inherits:** [<code>ItemSizedPocketOptions</code>](class-index.md#itemsizedpocketoptions)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>flags?</code> | <code>string[]</code> | Alternative to allowed_flags for magazine wells. |

### MagicTypeDefinition

<!-- ccb-lua-class:MagicTypeDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:4983</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4983)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |

**Methods and Functions (7):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:MagicTypeDefinition.cannot_cast_when --><code>MagicTypeDefinition:cannot_cast_when(flag_id)</code> | <code>flag_id</code>: <code>string</code> — Character flag that prevents casting spells of this type. | <code>MagicTypeDefinition</code> — self | none |
| <!-- ccb-lua-function:MagicTypeDefinition.casting_experience --><code>MagicTypeDefinition:casting_experience(handler_id)</code> | <code>handler_id</code>: <code>string</code> — Named handler returning non-negative casting experience from `{ magic_type_id, spell_id, phase, input, caster }`. | <code>MagicTypeDefinition</code> — self | none |
| <!-- ccb-lua-function:MagicTypeDefinition.failure_chance --><code>MagicTypeDefinition:failure_chance(handler_id)</code> | <code>handler_id</code>: <code>string</code> — Named handler returning a failure chance from zero through one from `{ magic_type_id, spell_id, phase, input, caster }`. | <code>MagicTypeDefinition</code> — self | none |
| <!-- ccb-lua-function:MagicTypeDefinition.failure_cost --><code>MagicTypeDefinition:failure_cost(handler_id)</code> | <code>handler_id</code>: <code>string</code> — Named handler returning a non-negative failed-cast cost fraction from `{ magic_type_id, spell_id, phase, input, caster }`. | <code>MagicTypeDefinition</code> — self | none |
| <!-- ccb-lua-function:MagicTypeDefinition.failure_experience --><code>MagicTypeDefinition:failure_experience(handler_id)</code> | <code>handler_id</code>: <code>string</code> — Named handler returning a non-negative failed-cast experience fraction from `{ magic_type_id, spell_id, phase, input, caster }`. | <code>MagicTypeDefinition</code> — self | none |
| <!-- ccb-lua-function:MagicTypeDefinition.on_failure --><code>MagicTypeDefinition:on_failure(handler_id)</code> | <code>handler_id</code>: <code>string</code> — Named side-effect handler receiving `{ magic_type_id, spell_id, caster }` after a cast fails. | <code>MagicTypeDefinition</code> — self | none |
| <!-- ccb-lua-function:MagicTypeDefinition.progression --><code>MagicTypeDefinition:progression(level_for_experience_handler, experience_for_level_handler)</code> | <code>level_for_experience_handler</code>: <code>string</code> — Named handler receiving `{ magic_type_id, spell_id, phase, input, experience, caster }` and returning a non-negative level.<br><code>experience_for_level_handler</code>: <code>string</code> — Named handler receiving `{ magic_type_id, spell_id, phase, input, level, caster }` and returning non-negative required experience. | <code>MagicTypeDefinition</code> — self | none |

### MagicTypeDefinitionOptions

<!-- ccb-lua-class:MagicTypeDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:4973</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4973)

**Fields (8):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable magic-system id. |
| <code>energy?</code> | <code>&#x27;hp&#x27;&#124;&#x27;mana&#x27;&#124;&#x27;stamina&#x27;&#124;&#x27;bionic&#x27;&#124;&#x27;vitamin&#x27;&#124;&#x27;none&#x27;</code> | Native resource consumed by spells; defaults to none. |
| <code>vitamin?</code> | <code>string</code> | Required native Vitamin id when energy is vitamin. |
| <code>energy_color?</code> | <code>string</code> | Native color name used for the resource display; defaults to cyan. |
| <code>cannot_cast_message?</code> | <code>string</code> | Message shown when a casting restriction is active. |
| <code>max_book_level?</code> | <code>integer</code> | Maximum level learnable from books; omitted means no type-level override. |
| <code>failure_cost_fraction?</code> | <code>number</code> | Non-negative default fraction of the successful spell cost paid on failure. |
| <code>failure_experience_fraction?</code> | <code>number</code> | Non-negative default fraction of casting experience awarded on failure. |

### MapExtraCollectionDefinition

<!-- ccb-lua-class:MapExtraCollectionDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:3604</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3604)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |

**Methods and Functions (1):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:MapExtraCollectionDefinition.extra --><code>MapExtraCollectionDefinition:extra(map_extra_id, weight)</code> | <code>map_extra_id</code>: <code>string</code> — Native map-extra id.<br><code>weight</code>: <code>integer</code> — Positive selection weight. | <code>MapExtraCollectionDefinition</code> — self | none |

### MapExtraCollectionDefinitionOptions

<!-- ccb-lua-class:MapExtraCollectionDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:3600</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3600)

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable map-extra collection id. |
| <code>chance?</code> | <code>integer</code> | Non-negative collection selection chance; defaults to zero. |

### MapExtraDefinition

<!-- ccb-lua-class:MapExtraDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:4841</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4841)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |

**Methods and Functions (1):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:MapExtraDefinition.flag --><code>MapExtraDefinition:flag(flag_id)</code> | <code>flag_id</code>: <code>string</code> — Native map-extra flag id. | <code>MapExtraDefinition</code> — self | none |

### MapExtraDefinitionOptions

<!-- ccb-lua-class:MapExtraDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:4830</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4830)

**Fields (9):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable map-extra id. |
| <code>name</code> | <code>string&#124;LocalizedText</code> | Player-facing map-extra name. |
| <code>description?</code> | <code>string&#124;LocalizedText</code> | Map-extra description. |
| <code>generator_id?</code> | <code>string</code> | ID in the selected native generator registry. |
| <code>generator_method?</code> | <code>&#x27;null&#x27;&#124;&#x27;map_extra_function&#x27;&#124;&#x27;mapgen&#x27;&#124;&#x27;update_mapgen&#x27;</code> | Defaults to `null`. |
| <code>autonote_visibility?</code> | <code>&#x27;none&#x27;&#124;&#x27;always&#x27;&#124;&#x27;vague&#x27;&#124;&#x27;outlines&#x27;&#124;&#x27;details&#x27;&#124;&#x27;full&#x27;&#124;&#x27;same_tile&#x27;</code> | Defaults to `none`. |
| <code>z_levels?</code> | <code>integer[]</code> | Inclusive minimum and maximum z levels. Defaults to all levels. |
| <code>symbol?</code> | <code>string</code> | Single map symbol character. |
| <code>color?</code> | <code>string</code> | Native color name. |

### MapTileToken

<!-- ccb-lua-class:MapTileToken -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:508</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L508)

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>position</code> | <code>TripointCoord</code> | Explicit absolute map-square position captured by this token. |
| <code>runtime_generation</code> | <code>integer</code> | Lua Platform runtime generation bound at issuance. |
| <code>world_generation</code> | <code>integer</code> | World generation bound at issuance. |
| <code>owner_generation</code> | <code>integer</code> | Active map-token owner generation; changes on runtime/world/map reset. |
| <code>is_valid</code> | <code>fun(self: MapTileToken): boolean</code> | False when the owner/runtime/world, z-level, bounds, or loaded bubble no longer match. |

### MapgenTransactionFootprint

<!-- ccb-lua-class:MapgenTransactionFootprint -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:13863</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13863)

**Fields (7):**

| Field | Type | Description |
| --- | --- | --- |
| <code>min_submap_x</code> | <code>integer</code> | Inclusive minimum submap x offset relative to the target OMT. |
| <code>max_submap_x</code> | <code>integer</code> | Inclusive maximum submap x offset relative to the target OMT. |
| <code>min_submap_y</code> | <code>integer</code> | Inclusive minimum submap y offset relative to the target OMT. |
| <code>max_submap_y</code> | <code>integer</code> | Inclusive maximum submap y offset relative to the target OMT. |
| <code>min_z</code> | <code>integer</code> | Inclusive minimum z-level in the transactional footprint. |
| <code>max_z</code> | <code>integer</code> | Inclusive maximum z-level in the transactional footprint. |
| <code>complete_omt_z_stack</code> | <code>boolean</code> | True when the footprint covers the complete target OMT z-stack. |

### MapgenTransactionResult

<!-- ccb-lua-class:MapgenTransactionResult -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:13872</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13872)

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>state</code> | <code>&#x27;committed&#x27;</code> | Committed native transaction state; this value is published only after commit. |
| <code>code</code> | <code>&#x27;committed&#x27;</code> | Stable native transaction success code. |
| <code>message</code> | <code>&#x27;&#x27;</code> | Empty native transaction diagnostic on success. |
| <code>footprint</code> | <code>MapgenTransactionFootprint</code> | Exact valid transactional footprint committed by native mapgen. |
| <code>target</code> | <code>OvermapTileToken</code> | Exact target token supplied to the transaction. |
| <code>update</code> | <code>MapgenUpdateToken</code> | Exact update token supplied to the transaction. |

### MapgenUpdateToken

<!-- ccb-lua-class:MapgenUpdateToken -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:13856</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13856)

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>GameId</code> | GameId&lt;update_mapgen&gt; Typed identity of the registered update-mapgen definition. |
| <code>runtime_generation</code> | <code>integer</code> | Lua Platform runtime generation bound at issuance. |
| <code>world_generation</code> | <code>integer</code> | World generation bound at issuance. |
| <code>owner_is_current</code> | <code>fun(self: MapgenUpdateToken): boolean</code> | False when the issuing runtime owner is no longer live. |
| <code>is_valid</code> | <code>fun(self: MapgenUpdateToken): boolean</code> | False when the owner, runtime, world, or registered update-mapgen identity is stale. |

### MartialArtDefinition

<!-- ccb-lua-class:MartialArtDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:4475</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4475)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |

**Methods and Functions (5):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:MartialArtDefinition.autolearn --><code>MartialArtDefinition:autolearn(skill_id, level)</code> | <code>skill_id</code>: <code>string</code> — Native skill id.<br><code>level</code>: <code>integer</code> — Non-negative skill level at which the style is auto-learned. | <code>MartialArtDefinition</code> — self | none |
| <!-- ccb-lua-function:MartialArtDefinition.on --><code>MartialArtDefinition:on(phase, handler_id)</code> | <code>phase</code>: <code>CcbMartialArtPhase</code><br><code>handler_id</code>: <code>string</code> — Named handler receiving CcbMartialArtPhaseContext. | <code>MartialArtDefinition</code> — self | none |
| <!-- ccb-lua-function:MartialArtDefinition.technique --><code>MartialArtDefinition:technique(technique_id)</code> | <code>technique_id</code>: <code>string</code> — Native technique id available to the style. | <code>MartialArtDefinition</code> — self | none |
| <!-- ccb-lua-function:MartialArtDefinition.weapon --><code>MartialArtDefinition:weapon(item_id)</code> | <code>item_id</code>: <code>string</code> — Native item id usable as a style weapon. | <code>MartialArtDefinition</code> — self | none |
| <!-- ccb-lua-function:MartialArtDefinition.weapon_category --><code>MartialArtDefinition:weapon_category(category_id)</code> | <code>category_id</code>: <code>string</code> — Native weapon-category id usable with the style. | <code>MartialArtDefinition</code> — self | none |

### MartialArtDefinitionOptions

<!-- ccb-lua-class:MartialArtDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:4455</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4455)

**Fields (18):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable martial-art style id. |
| <code>name</code> | <code>string&#124;LocalizedText</code> | Player-facing style name; plural text is rejected. |
| <code>description?</code> | <code>string&#124;LocalizedText</code> | Style description; plural text is rejected. |
| <code>initiate_avatar?</code> | <code>string&#124;LocalizedText</code> | Message shown when the avatar starts the style; plural text is rejected. |
| <code>initiate_npc?</code> | <code>string&#124;LocalizedText</code> | Message shown when an NPC starts the style; plural text is rejected. |
| <code>priority?</code> | <code>integer</code> | Style selection priority; defaults to 0. |
| <code>primary_skill?</code> | <code>string</code> | Primary skill id; empty means unarmed. |
| <code>learn_difficulty?</code> | <code>integer</code> | Non-negative learning difficulty. |
| <code>teachable?</code> | <code>boolean</code> | Whether the style is teachable; defaults to true. |
| <code>arm_block?</code> | <code>integer</code> | Arm-block effectiveness from zero through 100. |
| <code>leg_block?</code> | <code>integer</code> | Leg-block effectiveness from zero through 100. |
| <code>arm_block_with_bio_armor_arms?</code> | <code>boolean</code> | Arm blocking works with bionic arms. |
| <code>leg_block_with_bio_armor_legs?</code> | <code>boolean</code> | Leg blocking works with bionic legs. |
| <code>strictly_unarmed?</code> | <code>boolean</code> | Punch daggers and similar only. |
| <code>strictly_melee?</code> | <code>boolean</code> | A melee weapon is required. |
| <code>allow_all_weapons?</code> | <code>boolean</code> | Any weapon or unarmed works. |
| <code>force_unarmed?</code> | <code>boolean</code> | Never use weapons with this style. |
| <code>prevent_weapon_blocking?</code> | <code>boolean</code> | Weapon blocking is disabled. |

### MaterialDefinition

<!-- ccb-lua-class:MaterialDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:6332</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6332)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |

**Methods and Functions (7):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:MaterialDefinition.burn --><code>MaterialDefinition:burn(intensity, immune, volume_ml_per_turn, fuel, smoke, burned)</code> | <code>intensity</code>: <code>integer</code> — One-based fire intensity.<br><code>immune</code>: <code>boolean</code><br><code>volume_ml_per_turn</code>: <code>integer</code><br><code>fuel</code>: <code>number</code><br><code>smoke</code>: <code>number</code><br><code>burned</code>: <code>number</code> | <code>MaterialDefinition</code> — self | none |
| <!-- ccb-lua-function:MaterialDefinition.burn_product --><code>MaterialDefinition:burn_product(item_id, efficiency)</code> | <code>item_id</code>: <code>string</code><br><code>efficiency</code>: <code>number</code> | <code>MaterialDefinition</code> — self | none |
| <!-- ccb-lua-function:MaterialDefinition.damage_adjective --><code>MaterialDefinition:damage_adjective(level, text)</code> | <code>level</code>: <code>integer</code> — One-based damage adjective level.<br><code>text</code>: <code>string&#124;LocalizedText</code> — Damage adjective; plural text is rejected. | <code>MaterialDefinition</code> — self | none |
| <!-- ccb-lua-function:MaterialDefinition.fuel --><code>MaterialDefinition:fuel(energy_kilojoules, pump_terrain, perpetual)</code> | <code>energy_kilojoules</code>: <code>integer</code><br><code>pump_terrain?</code>: <code>string</code><br><code>perpetual?</code>: <code>boolean</code> | <code>MaterialDefinition</code> — self | none |
| <!-- ccb-lua-function:MaterialDefinition.fuel_explosion --><code>MaterialDefinition:fuel_explosion(chance_hot, chance_cold, factor, fiery, size_factor)</code> | <code>chance_hot</code>: <code>integer</code><br><code>chance_cold</code>: <code>integer</code><br><code>factor</code>: <code>number</code><br><code>fiery</code>: <code>boolean</code><br><code>size_factor</code>: <code>number</code> | <code>MaterialDefinition</code> — self | none |
| <!-- ccb-lua-function:MaterialDefinition.resistance --><code>MaterialDefinition:resistance(damage_type_id, amount)</code> | <code>damage_type_id</code>: <code>string</code><br><code>amount</code>: <code>number</code> | <code>MaterialDefinition</code> — self | none |
| <!-- ccb-lua-function:MaterialDefinition.vitamin --><code>MaterialDefinition:vitamin(vitamin_id, amount)</code> | <code>vitamin_id</code>: <code>string</code><br><code>amount</code>: <code>number</code> | <code>MaterialDefinition</code> — self | none |

### MaterialDefinitionOptions

<!-- ccb-lua-class:MaterialDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:6308</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6308)

**Fields (22):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable material id. |
| <code>copy_from?</code> | <code>string</code> | Native material or abstract to inherit. Omitted options retain the parent's values. |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | Display name. Fresh definitions default to the id. Plural text is rejected. |
| <code>salvaged_into?</code> | <code>string</code> | Item id produced by salvage. |
| <code>repaired_with?</code> | <code>string&#124;string[]</code> | One repair item id or a dense array of repair item ids; repair accepts any one of them. |
| <code>repaired_with_name?</code> | <code>string&#124;LocalizedText</code> | Display name that overrides the automatic enumeration of the repaired_with items. |
| <code>bash_damage_verb?</code> | <code>string&#124;LocalizedText</code> | Bash damage verb; plural text is rejected. |
| <code>cut_damage_verb?</code> | <code>string&#124;LocalizedText</code> | Cut damage verb; plural text is rejected. |
| <code>chip_resistance?</code> | <code>integer</code> | Non-negative native resistance. |
| <code>breathability?</code> | <code>integer</code> | Native breathability rank from zero through five. |
| <code>repair_difficulty?</code> | <code>integer</code> | Native skill difficulty. |
| <code>wind_resistance?</code> | <code>integer</code> | Percentage from zero through 100. |
| <code>density?</code> | <code>number</code> | Positive relative density. |
| <code>sheet_thickness?</code> | <code>number</code> | Non-negative sheet thickness. |
| <code>specific_heat_liquid?</code> | <code>number</code> | none |
| <code>specific_heat_solid?</code> | <code>number</code> | none |
| <code>latent_heat?</code> | <code>number</code> | none |
| <code>freezing_point?</code> | <code>number</code> | Celsius. |
| <code>rotting?</code> | <code>boolean</code> | none |
| <code>soft?</code> | <code>boolean</code> | none |
| <code>uncomfortable?</code> | <code>boolean</code> | none |
| <code>conductive?</code> | <code>boolean</code> | none |

### MigrationDefinition

<!-- ccb-lua-class:MigrationDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:4893</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4893)

### MigrationDefinitionOptions

<!-- ccb-lua-class:MigrationDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:4888</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4888)

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>kind</code> | <code>&#x27;bionic&#x27;&#124;&#x27;effect&#x27;&#124;&#x27;field_type&#x27;&#124;&#x27;furniture&#x27;&#124;&#x27;oter&#x27;&#124;&#x27;overmap_special&#x27;&#124;&#x27;proficiency&#x27;&#124;&#x27;terrain&#x27;&#124;&#x27;trap&#x27;&#124;&#x27;var&#x27;&#124;&#x27;vehicle_part&#x27;</code> | Native migration target kind. |
| <code>from</code> | <code>string</code> | Legacy id being migrated. |
| <code>to?</code> | <code>string</code> | New id; empty means removed. |

### MissionDefinition

<!-- ccb-lua-class:MissionDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:6971</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6971)

**Fields (7):**

| Field | Type | Description |
| --- | --- | --- |
| <code>complete_when</code> | <code>any</code> | none |
| <code>deadline</code> | <code>any</code> | none |
| <code>dialogue</code> | <code>any</code> | none |
| <code>dynamic_deadline</code> | <code>any</code> | none |
| <code>id</code> | <code>any</code> | none |
| <code>origin</code> | <code>any</code> | none |
| <code>place_when</code> | <code>any</code> | none |

**Methods and Functions (4):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:MissionDefinition.fail_with --><code>MissionDefinition:fail_with(handler_id)</code> | <code>handler_id</code>: <code>string</code> — Registered handler receiving MissionPhasePayload when the mission fails. | <code>MissionDefinition</code> — self | none |
| <!-- ccb-lua-function:MissionDefinition.finish_with --><code>MissionDefinition:finish_with(handler_id)</code> | <code>handler_id</code>: <code>string</code> — Registered handler receiving MissionPhasePayload when the mission succeeds. | <code>MissionDefinition</code> — self | none |
| <!-- ccb-lua-function:MissionDefinition.reward --><code>MissionDefinition:reward(value, item, quantity_variable)</code> | <code>value</code>: <code>number</code> — Quantity, or the default quantity when the variable is absent.<br><code>item</code>: <code>string</code> — Native reward item id.<br><code>quantity_variable?</code>: <code>string</code> — Exact world variable key used as the reward count. | <code>MissionDefinition</code> — self | Declare reward metadata for the mission UI and queries. The completion handler grants the item. |
| <!-- ccb-lua-function:MissionDefinition.start_with --><code>MissionDefinition:start_with(handler_id)</code> | <code>handler_id</code>: <code>string</code> — Registered handler receiving MissionPhasePayload when the mission starts. | <code>MissionDefinition</code> — self | none |

### MissionDefinitionOptions

<!-- ccb-lua-class:MissionDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:7415</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7415)

**Fields (10):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |
| <code>name</code> | <code>string&#124;LocalizedText</code> | none |
| <code>description?</code> | <code>string&#124;LocalizedText</code> | none |
| <code>goal?</code> | <code>string</code> | Native mission goal enum. |
| <code>difficulty?</code> | <code>integer</code> | Native mission difficulty. |
| <code>value?</code> | <code>integer</code> | Mission reward value. |
| <code>origins?</code> | <code>string[]</code> | Native mission origin enums. |
| <code>item?</code> | <code>string</code> | Item required by find-item goals. |
| <code>item_count?</code> | <code>integer</code> | Required item count; defaults to one. |
| <code>[string]</code> | <code>any</code> | none |

### ModMigrationDefinitionOptions

<!-- ccb-lua-class:ModMigrationDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:8101</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L8101)

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Old Mod ID in a saved world. |
| <code>replace_with?</code> | <code>string</code> | Successor Mod ID. |
| <code>removal_reason?</code> | <code>string&#124;LocalizedText</code> | Shown on removal when there is no successor. |

### MonsterAdjustmentDefinition

<!-- ccb-lua-class:MonsterAdjustmentDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:4929</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4929)

### MonsterAdjustmentDefinitionOptions

<!-- ccb-lua-class:MonsterAdjustmentDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:4921</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4921)

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>species</code> | <code>string</code> | Native species id adjusted by this entry. |
| <code>stat?</code> | <code>string</code> | Stat name adjusted (speed, hp, armor...). |
| <code>stat_adjust?</code> | <code>number</code> | Stat multiplier; defaults to 1. |
| <code>flag?</code> | <code>string</code> | Monster flag toggled by this entry. |
| <code>flag_val?</code> | <code>boolean</code> | Flag value; defaults to false. |
| <code>special?</code> | <code>string</code> | Special attack adjusted by this entry. |

### MonsterAttackDefinition

<!-- ccb-lua-class:MonsterAttackDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:2493</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2493)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |

**Methods and Functions (3):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:MonsterAttackDefinition.melee --><code>MonsterAttackDefinition:melee(options)</code> | <code>options</code>: <code>MonsterMeleeAttackOptions</code> | <code>MonsterAttackDefinition</code> — self | Configure a native melee attack with engine targeting and damage resolution. |
| <!-- ccb-lua-function:MonsterAttackDefinition.on_hit --><code>MonsterAttackDefinition:on_hit(handler_id)</code> | <code>handler_id</code>: <code>string</code> — Handler receiving MonsterAttackResultPayload. | <code>MonsterAttackDefinition</code> — self | Register a named callback for a resolved native melee hit, including hits that dealt zero damage. |
| <!-- ccb-lua-function:MonsterAttackDefinition.policy --><code>MonsterAttackDefinition:policy(handler_id)</code> | <code>handler_id</code>: <code>string</code> — Named handler receiving MonsterAttackPolicyPayload and returning one boolean. | <code>MonsterAttackDefinition</code> — self | none |

### MonsterAttackDefinitionOptions

<!-- ccb-lua-class:MonsterAttackDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:2455</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2455)

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable native monster-attack id. |
| <code>cooldown?</code> | <code>number</code> | Finite non-negative default cooldown; defaults to one turn. |
| <code>policy?</code> | <code>string</code> | Named Lua handler returning one boolean. |

### MonsterDefenseDefinitionOptions

<!-- ccb-lua-class:MonsterDefenseDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:3130</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3130)

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Native defense id. |
| <code>chance</code> | <code>integer</code> | Trigger probability from zero through 100. |

### MonsterDefinition

<!-- ccb-lua-class:MonsterDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:3180</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3180)

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |
| <code>name</code> | <code>fun(self:MonsterDefinition, text:string&#124;LocalizedText):MonsterDefinition</code> | none |
| <code>plural_name</code> | <code>fun(self:MonsterDefinition, text:string):MonsterDefinition</code> | none |
| <code>description</code> | <code>fun(self:MonsterDefinition, text:string&#124;LocalizedText):MonsterDefinition</code> | none |

**Methods and Functions (20):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:MonsterDefinition.anger_trigger --><code>MonsterDefinition:anger_trigger(trigger)</code> | <code>trigger</code>: <code>&#x27;STALK&#x27;&#124;&#x27;PLAYER_WEAK&#x27;&#124;&#x27;PLAYER_CLOSE&#x27;&#124;&#x27;HOSTILE_SEEN&#x27;&#124;&#x27;HURT&#x27;&#124;&#x27;FIRE&#x27;&#124;&#x27;FRIEND_DIED&#x27;&#124;&#x27;FRIEND_ATTACKED&#x27;&#124;&#x27;SOUND&#x27;&#124;&#x27;PLAYER_NEAR_BABY&#x27;&#124;&#x27;MATING_SEASON&#x27;&#124;&#x27;BRIGHT_LIGHT&#x27;</code> | <code>MonsterDefinition</code> — self | none |
| <!-- ccb-lua-function:MonsterDefinition.armor --><code>MonsterDefinition:armor(damage_type, amount)</code> | <code>damage_type</code>: <code>string</code><br><code>amount</code>: <code>number</code> | <code>MonsterDefinition</code> — self | none |
| <!-- ccb-lua-function:MonsterDefinition.attack --><code>MonsterDefinition:attack(attack_id, cooldown)</code> | <code>attack_id</code>: <code>string</code> — Existing or same-transaction MonsterAttack id.<br><code>cooldown?</code>: <code>number</code> — Optional finite non-negative cooldown override. | <code>MonsterDefinition</code> — self | none |
| <!-- ccb-lua-function:MonsterDefinition.category --><code>MonsterDefinition:category(category)</code> | <code>category</code>: <code>string</code> | <code>MonsterDefinition</code> — self | none |
| <!-- ccb-lua-function:MonsterDefinition.emission --><code>MonsterDefinition:emission(emission_id, interval_turns)</code> | <code>emission_id</code>: <code>string</code> — Existing or same-transaction Emission id.<br><code>interval_turns</code>: <code>integer</code> — Positive interval. | <code>MonsterDefinition</code> — self | none |
| <!-- ccb-lua-function:MonsterDefinition.fear_trigger --><code>MonsterDefinition:fear_trigger(trigger)</code> | <code>trigger</code>: <code>&#x27;STALK&#x27;&#124;&#x27;PLAYER_WEAK&#x27;&#124;&#x27;PLAYER_CLOSE&#x27;&#124;&#x27;HOSTILE_SEEN&#x27;&#124;&#x27;HURT&#x27;&#124;&#x27;FIRE&#x27;&#124;&#x27;FRIEND_DIED&#x27;&#124;&#x27;FRIEND_ATTACKED&#x27;&#124;&#x27;SOUND&#x27;&#124;&#x27;PLAYER_NEAR_BABY&#x27;&#124;&#x27;MATING_SEASON&#x27;&#124;&#x27;BRIGHT_LIGHT&#x27;</code> | <code>MonsterDefinition</code> — self | none |
| <!-- ccb-lua-function:MonsterDefinition.flag --><code>MonsterDefinition:flag(flag_id)</code> | <code>flag_id</code>: <code>string</code> — Existing or same-transaction MonsterFlag id; `GEN_DORMANT` is not transaction-safe. | <code>MonsterDefinition</code> — self | none |
| <!-- ccb-lua-function:MonsterDefinition.goal --><code>MonsterDefinition:goal(behavior_id)</code> | <code>behavior_id</code>: <code>string</code> — Existing or same-transaction Behavior id. | <code>MonsterDefinition</code> — self | none |
| <!-- ccb-lua-function:MonsterDefinition.ignore_scent --><code>MonsterDefinition:ignore_scent(scent_id)</code> | <code>scent_id</code>: <code>string</code> — Existing or same-transaction ScentType id. | <code>MonsterDefinition</code> — self | none |
| <!-- ccb-lua-function:MonsterDefinition.material --><code>MonsterDefinition:material(material_id, portions)</code> | <code>material_id</code>: <code>string</code> — Existing or same-transaction Material id.<br><code>portions?</code>: <code>integer</code> — Positive material portions. | <code>MonsterDefinition</code> — self | none |
| <!-- ccb-lua-function:MonsterDefinition.melee_damage --><code>MonsterDefinition:melee_damage(damage_type, amount, armor_penetration)</code> | <code>damage_type</code>: <code>string</code><br><code>amount</code>: <code>number</code><br><code>armor_penetration?</code>: <code>number</code> | <code>MonsterDefinition</code> — self | none |
| <!-- ccb-lua-function:MonsterDefinition.on_attack --><code>MonsterDefinition:on_attack(handler_id)</code> | <code>handler_id</code>: <code>string</code> | <code>MonsterDefinition</code> — self | none |
| <!-- ccb-lua-function:MonsterDefinition.on_death --><code>MonsterDefinition:on_death(handler_id)</code> | <code>handler_id</code>: <code>string</code> — Handler receiving a CcbMonsterDefinitionDeathPayload. | <code>MonsterDefinition</code> — self | none |
| <!-- ccb-lua-function:MonsterDefinition.placate_trigger --><code>MonsterDefinition:placate_trigger(trigger)</code> | <code>trigger</code>: <code>&#x27;STALK&#x27;&#124;&#x27;PLAYER_WEAK&#x27;&#124;&#x27;PLAYER_CLOSE&#x27;&#124;&#x27;HOSTILE_SEEN&#x27;&#124;&#x27;HURT&#x27;&#124;&#x27;FIRE&#x27;&#124;&#x27;FRIEND_DIED&#x27;&#124;&#x27;FRIEND_ATTACKED&#x27;&#124;&#x27;SOUND&#x27;&#124;&#x27;PLAYER_NEAR_BABY&#x27;&#124;&#x27;MATING_SEASON&#x27;&#124;&#x27;BRIGHT_LIGHT&#x27;</code> | <code>MonsterDefinition</code> — self | none |
| <!-- ccb-lua-function:MonsterDefinition.regeneration_modifier --><code>MonsterDefinition:regeneration_modifier(effect_id, amount)</code> | <code>effect_id</code>: <code>string</code> — Existing or same-transaction EffectType id.<br><code>amount</code>: <code>integer</code> — Native regeneration modifier. | <code>MonsterDefinition</code> — self | none |
| <!-- ccb-lua-function:MonsterDefinition.species --><code>MonsterDefinition:species(species_id)</code> | <code>species_id</code>: <code>string</code> — Existing or same-transaction Species id. | <code>MonsterDefinition</code> — self | none |
| <!-- ccb-lua-function:MonsterDefinition.starting_ammo --><code>MonsterDefinition:starting_ammo(item_id, amount)</code> | <code>item_id</code>: <code>string</code> — Existing or same-transaction Item id.<br><code>amount</code>: <code>integer</code> — Positive starting quantity. | <code>MonsterDefinition</code> — self | none |
| <!-- ccb-lua-function:MonsterDefinition.track_scent --><code>MonsterDefinition:track_scent(scent_id)</code> | <code>scent_id</code>: <code>string</code> — Existing or same-transaction ScentType id. | <code>MonsterDefinition</code> — self | none |
| <!-- ccb-lua-function:MonsterDefinition.weakpoint_family --><code>MonsterDefinition:weakpoint_family(proficiency, options)</code> | <code>proficiency</code>: <code>string</code> — Existing or same-transaction Proficiency id.<br><code>options?</code>: <code>MonsterWeakpointFamilyOptions</code> | <code>MonsterDefinition</code> — self | none |
| <!-- ccb-lua-function:MonsterDefinition.weakpoint_set --><code>MonsterDefinition:weakpoint_set(set_id)</code> | <code>set_id</code>: <code>string</code> — Existing or same-transaction WeakpointSet id. | <code>MonsterDefinition</code> — self | none |

### MonsterDefinitionOptions

<!-- ccb-lua-class:MonsterDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:3134</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3134)

**Fields (44):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable native monster id. |
| <code>copy_from?</code> | <code>string</code> | Concrete monster or native abstract to inherit before data finalization. |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | Counted name. Omit to keep the inherited name. |
| <code>defense?</code> | <code>MonsterDefenseDefinitionOptions</code> | Native reaction when the monster is struck. |
| <code>plural_name?</code> | <code>string</code> | Player-facing plural name. |
| <code>description?</code> | <code>string&#124;LocalizedText</code> | Player-facing description. |
| <code>symbol?</code> | <code>string</code> | Exactly one display-cell glyph. |
| <code>color?</code> | <code>string</code> | Native color name. |
| <code>color_grading_mask?</code> | <code>CcbColorGradingMask</code> | Default sprite mask for instances of this monster type. |
| <code>looks_like?</code> | <code>string</code> | Tileset fallback id. |
| <code>body_type?</code> | <code>string</code> | Native visual body-type tag. |
| <code>default_faction?</code> | <code>string</code> | Existing or same-transaction MonsterFaction id. Omit to inherit the parent's faction. |
| <code>harvest?</code> | <code>string</code> | Existing or same-transaction Harvest id; defaults to `human`. |
| <code>dissect?</code> | <code>string</code> | Existing or same-transaction Harvest id. |
| <code>decay?</code> | <code>string</code> | Existing or same-transaction Harvest id. |
| <code>speed_description?</code> | <code>string</code> | Existing or same-transaction SpeedDescription id. |
| <code>death_drops?</code> | <code>string</code> | Existing or same-transaction ItemGroup id. |
| <code>death_corpse_type?</code> | <code>&#x27;NORMAL&#x27;&#124;&#x27;SPLATTER&#x27;&#124;&#x27;BROKEN&#x27;&#124;&#x27;NO_CORPSE&#x27;</code> | Native corpse disposition; defaults to NORMAL. |
| <code>death_message?</code> | <code>string&#124;LocalizedText</code> | Death message with the native monster-name `%s` substitution. |
| <code>volume_ml?</code> | <code>integer</code> | Positive native volume. |
| <code>weight_grams?</code> | <code>integer</code> | Positive native mass. |
| <code>phase?</code> | <code>&#x27;null&#x27;&#124;&#x27;solid&#x27;&#124;&#x27;liquid&#x27;&#124;&#x27;gas&#x27;&#124;&#x27;plasma&#x27;</code> | none |
| <code>difficulty_adjustment?</code> | <code>integer</code> | none |
| <code>hp?</code> | <code>integer</code> | Positive base HP before world scaling. |
| <code>speed?</code> | <code>integer</code> | Non-negative base speed before world scaling. |
| <code>aggression?</code> | <code>integer</code> | Value from -100 through 100. |
| <code>morale?</code> | <code>integer</code> | none |
| <code>tracking_distance?</code> | <code>integer</code> | At least three tiles. |
| <code>attack_cost?</code> | <code>integer</code> | Non-negative move cost. |
| <code>grab_strength?</code> | <code>integer</code> | Native non-negative grab intensity; defaults to one. |
| <code>melee_skill?</code> | <code>integer</code> | Non-negative melee skill. |
| <code>melee_dice?</code> | <code>integer</code> | Non-negative bonus bash dice. |
| <code>melee_sides?</code> | <code>integer</code> | Non-negative sides per bonus die. |
| <code>melee_armor_penetration?</code> | <code>integer</code> | none |
| <code>dodge?</code> | <code>integer</code> | Non-negative dodge skill. |
| <code>vision_day?</code> | <code>integer</code> | Non-negative daylight vision. |
| <code>vision_night?</code> | <code>integer</code> | Non-negative dark vision. |
| <code>regenerates?</code> | <code>integer</code> | HP regenerated per turn. |
| <code>bleed_rate?</code> | <code>integer</code> | Non-negative percentage. |
| <code>status_chance_multiplier?</code> | <code>number</code> | Finite value from zero through five. |
| <code>luminance?</code> | <code>number</code> | Finite non-negative light emission. |
| <code>regenerates_in_dark?</code> | <code>boolean</code> | none |
| <code>regenerates_morale?</code> | <code>boolean</code> | none |
| <code>aggressive_to_characters?</code> | <code>boolean</code> | none |

### MonsterFactionDefinition

<!-- ccb-lua-class:MonsterFactionDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:3354</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3354)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |

**Methods and Functions (1):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:MonsterFactionDefinition.attitude --><code>MonsterFactionDefinition:attitude(kind, target)</code> | <code>kind</code>: <code>&#x27;by_mood&#x27;&#124;&#x27;neutral&#x27;&#124;&#x27;friendly&#x27;&#124;&#x27;hate&#x27;</code> — Direct relation kind.<br><code>target</code>: <code>string</code> — Native MonsterFaction id receiving the relation. | <code>MonsterFactionDefinition</code> — self | none |

### MonsterFactionDefinitionOptions

<!-- ccb-lua-class:MonsterFactionDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:3350</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3350)

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable monster-faction id. |
| <code>base?</code> | <code>string</code> | Native MonsterFaction id inherited when no direct relation exists; defaults to the sentinel root. |

### MonsterFlagDefinition

<!-- ccb-lua-class:MonsterFlagDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:3292</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3292)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |

### MonsterFlagDefinitionOptions

<!-- ccb-lua-class:MonsterFlagDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:3289</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3289)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable monster-flag id. |

### MonsterGroupDefinition

<!-- ccb-lua-class:MonsterGroupDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:2312</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2312)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |

**Methods and Functions (2):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:MonsterGroupDefinition.group --><code>MonsterGroupDefinition:group(group_id, weight, cost_multiplier, pack_minimum, pack_maximum, options)</code> | <code>group_id</code>: <code>string</code> — Native monster-group id referenced by this entry.<br><code>weight</code>: <code>integer</code> — Non-negative spawn weight.<br><code>cost_multiplier</code>: <code>integer</code> — Non-negative spawn cost multiplier.<br><code>pack_minimum</code>: <code>integer</code> — Minimum pack size (0..pack_maximum).<br><code>pack_maximum</code>: <code>integer</code> — Maximum pack size.<br><code>options?</code>: <code>MonsterGroupSpawnOptions</code> | <code>MonsterGroupDefinition</code> — self | none |
| <!-- ccb-lua-function:MonsterGroupDefinition.monster --><code>MonsterGroupDefinition:monster(monster_id, weight, cost_multiplier, pack_minimum, pack_maximum, options)</code> | <code>monster_id</code>: <code>string</code> — Native monster id for this entry.<br><code>weight</code>: <code>integer</code> — Non-negative spawn weight.<br><code>cost_multiplier</code>: <code>integer</code> — Non-negative spawn cost multiplier.<br><code>pack_minimum</code>: <code>integer</code> — Minimum pack size (0..pack_maximum).<br><code>pack_maximum</code>: <code>integer</code> — Maximum pack size.<br><code>options?</code>: <code>MonsterGroupSpawnOptions</code> | <code>MonsterGroupDefinition</code> — self | none |

### MonsterGroupDefinitionOptions

<!-- ccb-lua-class:MonsterGroupDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:2292</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2292)

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable monster-group id. |
| <code>default_monster?</code> | <code>string</code> | Native monster id used when no entry rolls. |
| <code>is_animal?</code> | <code>boolean</code> | Marks the group as animal-only for missions. |
| <code>is_safe?</code> | <code>boolean</code> | Sets the native safe-group flag. |
| <code>load_mode?</code> | <code>&#x27;append&#x27;&#124;&#x27;replace&#x27;</code> | Use with content.add to place a group layer at this Mod's load position. Append creates the group if needed. Replace starts with an empty group. |

### MoodFaceDefinition

<!-- ccb-lua-class:MoodFaceDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:3426</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3426)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |

**Methods and Functions (1):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:MoodFaceDefinition.value --><code>MoodFaceDefinition:value(score, face)</code> | <code>score</code>: <code>integer</code> — Morale threshold, within the native integer range.<br><code>face</code>: <code>string</code> — Player-facing face markup used at or above the threshold. | <code>MoodFaceDefinition</code> — self | none |

### MoodFaceDefinitionOptions

<!-- ccb-lua-class:MoodFaceDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:3423</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3423)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable mood-face table id. |

### MoraleTypeDefinition

<!-- ccb-lua-class:MoraleTypeDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:3267</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3267)

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |
| <code>text</code> | <code>fun(self:MoraleTypeDefinition, text:string&#124;LocalizedText):MoraleTypeDefinition</code> | none |

### MoraleTypeDefinitionOptions

<!-- ccb-lua-class:MoraleTypeDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:3262</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3262)

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable morale-type id. |
| <code>text</code> | <code>string&#124;LocalizedText</code> | Player-facing description; may contain one `%s` item-name placeholder. |
| <code>permanent?</code> | <code>boolean</code> | Whether morale instances of this type are permanent. |

### MovementModeDefinition

<!-- ccb-lua-class:MovementModeDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:5038</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5038)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |

**Methods and Functions (1):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:MovementModeDefinition.messages --><code>MovementModeDefinition:messages(steed, options)</code> | <code>steed</code>: <code>&#x27;none&#x27;&#124;&#x27;animal&#x27;&#124;&#x27;mech&#x27;</code><br><code>options</code>: <code>MovementModeMessageOptions</code> | <code>MovementModeDefinition</code> — self | none |

### MovementModeDefinitionOptions

<!-- ccb-lua-class:MovementModeDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:5016</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5016)

**Fields (15):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable movement-mode id. |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | Player-facing mode name; defaults to id. Plural text is rejected. |
| <code>kind?</code> | <code>&#x27;prone&#x27;&#124;&#x27;crouching&#x27;&#124;&#x27;walking&#x27;&#124;&#x27;running&#x27;</code> | Native posture/movement category. |
| <code>character_symbol</code> | <code>string</code> | Exactly one Unicode codepoint used in character state. |
| <code>panel_symbol</code> | <code>string</code> | Exactly one Unicode codepoint used by the movement panel. |
| <code>panel_color?</code> | <code>string</code> | Native panel color; defaults to white. |
| <code>symbol_color?</code> | <code>string</code> | Native character-symbol color; defaults to white. |
| <code>exertion?</code> | <code>number</code> | Non-negative metabolic activity level; defaults to 1. |
| <code>riding_exertion?</code> | <code>number</code> | Non-negative metabolic level while riding; defaults to zero. |
| <code>stamina_multiplier?</code> | <code>number</code> | Non-negative stamina cost multiplier; defaults to one. |
| <code>sound_multiplier?</code> | <code>number</code> | Non-negative movement sound multiplier; defaults to one. |
| <code>speed_multiplier?</code> | <code>number</code> | Positive movement-speed multiplier; defaults to one. |
| <code>mech_power_kilojoules?</code> | <code>integer</code> | Non-negative mech energy cost; defaults to two. |
| <code>swim_speed_modifier?</code> | <code>integer</code> | Native swim-speed adjustment; defaults to zero. |
| <code>stop_hauling?</code> | <code>boolean</code> | Whether entering the mode stops hauling. |

### MutationCategoryDefinition

<!-- ccb-lua-class:MutationCategoryDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:3390</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3390)

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |
| <code>name</code> | <code>fun(self:MutationCategoryDefinition, text:string&#124;LocalizedText):MutationCategoryDefinition</code> | none |
| <code>mutagen_message</code> | <code>fun(self:MutationCategoryDefinition, text:string&#124;LocalizedText):MutationCategoryDefinition</code> | none |

### MutationCategoryDefinitionOptions

<!-- ccb-lua-class:MutationCategoryDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:3377</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3377)

**Fields (11):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable mutation-category id. |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | Player-facing category name; defaults to id. |
| <code>threshold_mutation?</code> | <code>string</code> | Native Mutation id granted at the threshold. |
| <code>mutagen_message</code> | <code>string&#124;LocalizedText</code> | Player-facing message after consuming category mutagen. |
| <code>memorial_message?</code> | <code>string</code> | Memorial text after crossing the threshold. |
| <code>vitamin?</code> | <code>string</code> | Native Vitamin id used as category mutagen; defaults to `null`. |
| <code>threshold_minimum?</code> | <code>integer</code> | Non-negative vitamin amount required for a threshold attempt. |
| <code>base_removal_chance?</code> | <code>integer</code> | Starting-trait removal chance from zero through 100. |
| <code>base_removal_cost_multiplier?</code> | <code>number</code> | Finite non-negative vitamin-cost multiplier. |
| <code>work_in_progress?</code> | <code>boolean</code> | Marks an intentionally unfinished content category. |
| <code>skip_consistency_test?</code> | <code>boolean</code> | Skips category consistency review for dummy-only categories. |

### MutationDefinition

<!-- ccb-lua-class:MutationDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:6999</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6999)

**Fields (16):**

| Field | Type | Description |
| --- | --- | --- |
| <code>name</code> | <code>fun(self:MutationDefinition, text:string&#124;LocalizedText):MutationDefinition</code> | none |
| <code>description</code> | <code>fun(self:MutationDefinition, text:string&#124;LocalizedText):MutationDefinition</code> | none |
| <code>activation_message</code> | <code>fun(self:MutationDefinition, text:string&#124;LocalizedText):MutationDefinition</code> | none |
| <code>armor</code> | <code>any</code> | none |
| <code>attack</code> | <code>fun(self:MutationDefinition, options:CcbMutationAttackOptions):MutationDefinition</code> | none |
| <code>comfort</code> | <code>fun(self:MutationDefinition, options:CcbMutationComfortOptions):MutationDefinition</code> | none |
| <code>decimal_value</code> | <code>any</code> | none |
| <code>id</code> | <code>any</code> | none |
| <code>integer_value</code> | <code>any</code> | none |
| <code>personality</code> | <code>any</code> | none |
| <code>reflex</code> | <code>fun(self:MutationDefinition, options:CcbMutationReflexOptions&#124;CcbMutationReflexCondition[]):MutationDefinition</code> | none |
| <code>relationship</code> | <code>any</code> | none |
| <code>transform</code> | <code>fun(self:MutationDefinition, options:CcbMutationTransformOptions):MutationDefinition</code> | none |
| <code>variant</code> | <code>fun(self:MutationDefinition, options:CcbMutationVariantOptions):MutationDefinition</code> | none |
| <code>vitamin_absorption</code> | <code>any</code> | none |
| <code>wet_protection</code> | <code>any</code> | none |

### MutationDefinitionOptions

<!-- ccb-lua-class:MutationDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:7435</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7435)

**Fields (10):**

| Field | Type | Description |
| --- | --- | --- |
| <code>on_activate?</code> | <code>string</code> | Registered handler called after native activation costs with a MutationActivationPayload. Requires active=true. |
| <code>on_deactivate?</code> | <code>string</code> | Registered handler called after native deactivation and enchantment updates with a MutationActivationPayload, including repeated native deactivation. Requires active=true. |
| <code>activation_stays_on?</code> | <code>boolean</code> | Keep the mutation powered after on_activate. Defaults to false. |
| <code>id</code> | <code>string</code> | none |
| <code>name</code> | <code>string&#124;LocalizedText</code> | none |
| <code>description</code> | <code>string&#124;LocalizedText</code> | none |
| <code>activation_message?</code> | <code>string&#124;LocalizedText</code> | none |
| <code>spawn_item_message?</code> | <code>string&#124;LocalizedText</code> | none |
| <code>ranged_mutation_message?</code> | <code>string&#124;LocalizedText</code> | none |
| <code>[string]</code> | <code>any</code> | none |

### MutationTypeDefinition

<!-- ccb-lua-class:MutationTypeDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:3366</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3366)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |

### MutationTypeDefinitionOptions

<!-- ccb-lua-class:MutationTypeDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:3363</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3363)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable mutation-type grouping id. |

### NamedColorDefinition

<!-- ccb-lua-class:NamedColorDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:3467</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3467)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>name</code> | <code>string</code> | none |

### NamedColorDefinitionOptions

<!-- ccb-lua-class:NamedColorDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:3460</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3460)

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>name</code> | <code>string</code> | Stable player-facing color name. |
| <code>red?</code> | <code>integer</code> | Red channel from 0 through 255. |
| <code>green?</code> | <code>integer</code> | Green channel from 0 through 255. |
| <code>blue?</code> | <code>integer</code> | Blue channel from 0 through 255. |
| <code>alpha?</code> | <code>integer</code> | Alpha channel from 0 through 255; defaults to 255. |

### NestedRecipeCategoryDefinition

<!-- ccb-lua-class:NestedRecipeCategoryDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:2089</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2089)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |

**Methods and Functions (2):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:NestedRecipeCategoryDefinition.recipe --><code>NestedRecipeCategoryDefinition:recipe(recipe_id, optional)</code> | <code>recipe_id</code>: <code>string</code> — Native, same-transaction recipe, or nested-category id.<br><code>optional?</code>: <code>boolean</code> — Allow the member to be absent after loading the active Mods. Defaults to false. | <code>NestedRecipeCategoryDefinition</code> — self | none |
| <!-- ccb-lua-function:NestedRecipeCategoryDefinition.requires_skill --><code>NestedRecipeCategoryDefinition:requires_skill(skill, level)</code> | <code>skill</code>: <code>string</code> — Native skill id.<br><code>level</code>: <code>integer</code> — Minimum level used until a member supplies secondary requirements. | <code>NestedRecipeCategoryDefinition</code> — self | none |

### NestedRecipeCategoryDefinitionOptions

<!-- ccb-lua-class:NestedRecipeCategoryDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:2079</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2079)

**Fields (8):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable nested-category recipe id. |
| <code>name</code> | <code>string&#124;LocalizedText</code> | Player-facing nested category name; plural text is rejected. |
| <code>description?</code> | <code>string&#124;LocalizedText</code> | Player-facing category description; plural text is rejected. |
| <code>category</code> | <code>string</code> | Native crafting category id. |
| <code>subcategory</code> | <code>string</code> | Native crafting subcategory id. |
| <code>activity_level?</code> | <code>number</code> | Positive exertion multiplier; defaults to no exercise. |
| <code>skill?</code> | <code>string</code> | Native primary skill used until a member supplies its own; omitted means none. |
| <code>difficulty?</code> | <code>integer</code> | Native difficulty before member difficulty is derived. Defaults to 0. |

### NpcClassDefinition

<!-- ccb-lua-class:NpcClassDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:6594</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6594)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |

### NpcClassDefinitionOptions

<!-- ccb-lua-class:NpcClassDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:6573</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6573)

**Fields (19):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable NPC-class id. |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | Player-facing class name; defaults to id. Plural text is rejected. |
| <code>job_description?</code> | <code>string&#124;LocalizedText</code> | Player-facing job description; plural text is rejected. |
| <code>common?</code> | <code>boolean</code> | Whether random NPC generation may select the class. |
| <code>sells_belongings?</code> | <code>boolean</code> | Whether the NPC sells personal belongings. |
| <code>worn?</code> | <code>string</code> | Existing starting worn item-group id. |
| <code>carry?</code> | <code>string</code> | Existing starting carried item-group id. |
| <code>weapon?</code> | <code>string</code> | Existing starting weapon item-group id. |
| <code>traits?</code> | <code>string</code> | Existing or same-transaction trait-group id. |
| <code>consumption_rates?</code> | <code>string</code> | Existing shopkeeper-consumption-rates id. |
| <code>whitelist?</code> | <code>string</code> | Existing or same-transaction shopkeeper whitelist id. |
| <code>strength?</code> | <code>NpcDistribution</code> | none |
| <code>dexterity?</code> | <code>NpcDistribution</code> | none |
| <code>intelligence?</code> | <code>NpcDistribution</code> | none |
| <code>perception?</code> | <code>NpcDistribution</code> | none |
| <code>skills?</code> | <code>table&lt;string, number&#124;NpcDistribution&gt;</code> | Base skill distributions keyed by skill id. |
| <code>bonus_skills?</code> | <code>table&lt;string, number&#124;NpcDistribution&gt;</code> | Bonus skill distributions keyed by skill id. |
| <code>shop_groups?</code> | <code>NpcShopGroupOptions[]</code> | none |
| <code>price_rules?</code> | <code>NpcPriceRuleOptions[]</code> | none |

### NpcDefinition

<!-- ccb-lua-class:NpcDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:6619</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6619)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |

### NpcDefinitionOptions

<!-- ccb-lua-class:NpcDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:6598</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6598)

**Fields (16):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable NPC-template id. |
| <code>unique_name?</code> | <code>string&#124;LocalizedText</code> | Fixed personal name; plural text is rejected. |
| <code>suffix?</code> | <code>string&#124;LocalizedText</code> | Display-name suffix; plural text is rejected. |
| <code>temporary_suffix?</code> | <code>string&#124;LocalizedText</code> | Temporary display-name suffix; plural text is rejected. |
| <code>gender?</code> | <code>&#x27;male&#x27;&#124;&#x27;female&#x27;&#124;&#x27;random&#x27;</code> | none |
| <code>class</code> | <code>string</code> | Existing or same-transaction NPC-class id. |
| <code>faction?</code> | <code>string</code> | Existing or same-transaction faction id. |
| <code>attitude?</code> | <code>integer</code> | Native NPC-attitude value. |
| <code>mission?</code> | <code>string</code> | Native NPC-mission enum name. |
| <code>chat?</code> | <code>string</code> | Initial dialogue topic id. |
| <code>stole_item_chat?</code> | <code>string</code> | Stolen-item dialogue topic id. |
| <code>snippets?</code> | <code>table&lt;string, string&#124;LocalizedText&gt;</code> | Snippet slot ids mapped to singular player-facing text. |
| <code>personality?</code> | <code>{aggression: integer, bravery: integer, collector: integer, altruism: integer}</code> | Generated personality overrides. |
| <code>age?</code> | <code>integer</code> | Fixed generated age. |
| <code>height?</code> | <code>integer</code> | Fixed generated height in centimeters. |
| <code>on_death?</code> | <code>string</code> | Registered handler receiving CcbNpcDeathContext. |

### OmtPlaceholderDefinition

<!-- ccb-lua-class:OmtPlaceholderDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:5748</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5748)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |

**Methods and Functions (1):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:OmtPlaceholderDefinition.grid --><code>OmtPlaceholderDefinition:grid(values)</code> | <code>values</code>: <code>string[]</code> — Exactly 24 strings of 24 binary cells (`0` or `1`). | <code>OmtPlaceholderDefinition</code> — self | none |

### OmtPlaceholderDefinitionOptions

<!-- ccb-lua-class:OmtPlaceholderDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:5744</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5744)

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable overmap terrain placeholder id. |
| <code>grid</code> | <code>string[]</code> | Exactly 24 strings of 24 binary cells (`0` or `1`). |

### OptionSliderDefinition

<!-- ccb-lua-class:OptionSliderDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:5691</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5691)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |

**Methods and Functions (5):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:OptionSliderDefinition.context --><code>OptionSliderDefinition:context(value)</code> | <code>value</code>: <code>string</code> | <code>OptionSliderDefinition</code> — self | none |
| <!-- ccb-lua-function:OptionSliderDefinition.default_level --><code>OptionSliderDefinition:default_level(value)</code> | <code>value</code>: <code>integer</code> | <code>OptionSliderDefinition</code> — self | none |
| <!-- ccb-lua-function:OptionSliderDefinition.level --><code>OptionSliderDefinition:level(value)</code> | <code>value</code>: <code>OptionSliderLevel</code> — Adds or replaces the matching numeric level. | <code>OptionSliderDefinition</code> — self | none |
| <!-- ccb-lua-function:OptionSliderDefinition.levels --><code>OptionSliderDefinition:levels(values)</code> | <code>values</code>: <code>OptionSliderLevel[]</code> | <code>OptionSliderDefinition</code> — self | none |
| <!-- ccb-lua-function:OptionSliderDefinition.name --><code>OptionSliderDefinition:name(value)</code> | <code>value</code>: <code>string</code> | <code>OptionSliderDefinition</code> — self | none |

### OptionSliderDefinitionOptions

<!-- ccb-lua-class:OptionSliderDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:5684</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5684)

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable option slider id. |
| <code>name</code> | <code>string</code> | Display name. |
| <code>context?</code> | <code>string</code> | Option-page context. |
| <code>default_level?</code> | <code>integer</code> | Default level; defaults to zero. |
| <code>levels</code> | <code>OptionSliderLevel[]</code> | One or more densely numbered levels. |

### OrderedAmmunitionTypeOptions

<!-- ccb-lua-class:OrderedAmmunitionTypeOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:7860</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7860)

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | none |
| <code>default_item</code> | <code>string</code> | none |

### OrderedMagicType

<!-- ccb-lua-class:OrderedMagicType -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:8024</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L8024)

**Fields (14):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id?</code> | <code>string</code> | Set id or abstract. |
| <code>abstract?</code> | <code>string</code> | none |
| <code>copy_from?</code> | <code>string</code> | Parent magic type or abstract id. |
| <code>get_level_formula?</code> | <code>string</code> | Named Lua handler receiving `{ magic_type_id, spell_id, phase, input, experience, caster }` (`phase = "level_for_experience"`) and returning a non-negative level, paired with exp_for_level_formula. |
| <code>exp_for_level_formula?</code> | <code>string</code> | Named Lua handler receiving `{ magic_type_id, spell_id, phase, input, level, caster }` (`phase = "experience_for_level"`) and returning non-negative required experience. |
| <code>casting_xp_formula?</code> | <code>string</code> | Named Lua handler receiving `{ magic_type_id, spell_id, phase, input, caster }` (`phase = "casting_experience"`) and returning non-negative casting experience. |
| <code>failure_chance_formula?</code> | <code>string</code> | Named Lua handler receiving `{ magic_type_id, spell_id, phase, input, caster }` (`phase = "failure_chance"`) and returning a failure chance in `0..1`. |
| <code>energy_source?</code> | <code>string&#124;StaticSpellEnergy</code> | none |
| <code>cannot_cast_flags?</code> | <code>string&#124;string[]</code> | Native blocking Character flags, added to inherited flags. |
| <code>cannot_cast_message?</code> | <code>string&#124;LocalizedText</code> | none |
| <code>max_book_level?</code> | <code>integer</code> | none |
| <code>failure_cost_fraction?</code> | <code>number</code> | Fraction of the casting cost paid on failure. Defaults to 0. |
| <code>failure_experience_fraction?</code> | <code>number</code> | Fraction of casting experience gained on failure. Defaults to 0.2. |
| <code>on_failure?</code> | <code>string</code> | Handler for a new magic type. Children inherit it with its defining Mod. |

### OrderedMapExtraCollectionOptions

<!-- ccb-lua-class:OrderedMapExtraCollectionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:8073</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L8073)

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |
| <code>copy_from?</code> | <code>string</code> | none |
| <code>chance?</code> | <code>integer</code> | none |
| <code>extras?</code> | <code>WeightedMapExtra[]</code> | none |
| <code>add_extras?</code> | <code>WeightedMapExtra[]</code> | none |

### OrderedMapExtraGenerator

<!-- ccb-lua-class:OrderedMapExtraGenerator -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:7878</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7878)

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>method</code> | <code>&quot;null&quot;&#124;&quot;mapgen&quot;&#124;&quot;update_mapgen&quot;&#124;&quot;map_extra_function&quot;</code> | none |
| <code>id</code> | <code>string</code> | none |

### OrderedMapExtraOptions

<!-- ccb-lua-class:OrderedMapExtraOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:7882</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7882)

**Fields (11):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |
| <code>copy_from?</code> | <code>string</code> | none |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | none |
| <code>description?</code> | <code>string&#124;LocalizedText</code> | none |
| <code>generator?</code> | <code>OrderedMapExtraGenerator</code> | none |
| <code>symbol?</code> | <code>string</code> | none |
| <code>color?</code> | <code>string</code> | none |
| <code>visibility?</code> | <code>string</code> | none |
| <code>z_levels?</code> | <code>[integer, integer]</code> | none |
| <code>flags?</code> | <code>string[]</code> | none |
| <code>add_flags?</code> | <code>string[]</code> | none |

### OrderedRegionSettingsForest

<!-- ccb-lua-class:OrderedRegionSettingsForest -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:7952</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7952)

**Fields (10):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |
| <code>copy_from?</code> | <code>string</code> | Parent id; a matching id overrides the previous definition. |
| <code>noise_threshold_forest?</code> | <code>number</code> | none |
| <code>noise_threshold_forest_thick?</code> | <code>number</code> | none |
| <code>noise_threshold_swamp_adjacent_water?</code> | <code>number</code> | none |
| <code>noise_threshold_swamp_isolated?</code> | <code>number</code> | none |
| <code>forest_threshold_limit?</code> | <code>number</code> | none |
| <code>river_floodplain_buffer_distance_min?</code> | <code>integer</code> | none |
| <code>river_floodplain_buffer_distance_max?</code> | <code>integer</code> | none |
| <code>forest_threshold_increase?</code> | <code>[number,number,number,number]</code> | North, east, south and west. |

### OrderedRegionSettingsForestMapgen

<!-- ccb-lua-class:OrderedRegionSettingsForestMapgen -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:7983</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7983)

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |
| <code>copy_from?</code> | <code>string</code> | Parent id; a matching id overrides the previous definition. |
| <code>biomes?</code> | <code>string[]</code> | none |
| <code>add_biomes?</code> | <code>string[]</code> | none |

### OrderedRegionSettingsForestTrail

<!-- ccb-lua-class:OrderedRegionSettingsForestTrail -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:7967</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7967)

**Fields (11):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |
| <code>copy_from?</code> | <code>string</code> | Parent id; a matching id overrides the previous definition. |
| <code>chance?</code> | <code>integer</code> | none |
| <code>border_point_chance?</code> | <code>integer</code> | none |
| <code>minimum_forest_size?</code> | <code>integer</code> | none |
| <code>random_point_min?</code> | <code>integer</code> | none |
| <code>random_point_max?</code> | <code>integer</code> | none |
| <code>random_point_size_scalar?</code> | <code>integer</code> | none |
| <code>trailhead_chance?</code> | <code>integer</code> | none |
| <code>trailhead_road_distance?</code> | <code>integer</code> | none |
| <code>trailheads?</code> | <code>RegionWeightedId[]</code> | none |

### OrderedRegionSettingsLake

<!-- ccb-lua-class:OrderedRegionSettingsLake -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:7913</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7913)

**Fields (7):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |
| <code>copy_from?</code> | <code>string</code> | Parent id; a matching id overrides the previous definition. |
| <code>noise_threshold_lake?</code> | <code>number</code> | none |
| <code>lake_size_min?</code> | <code>integer</code> | none |
| <code>lake_depth?</code> | <code>integer</code> | none |
| <code>shore_terrains?</code> | <code>string[]</code> | none |
| <code>shore_aliases?</code> | <code>{terrain:string,match:string,alias:string}[]</code> | none |

### OrderedRegionSettingsMapExtras

<!-- ccb-lua-class:OrderedRegionSettingsMapExtras -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:8013</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L8013)

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |
| <code>copy_from?</code> | <code>string</code> | Parent id; a matching id overrides the previous definition. |
| <code>extras?</code> | <code>string[]</code> | none |
| <code>add_extras?</code> | <code>string[]</code> | none |
| <code>remove_extras?</code> | <code>string[]</code> | none |

### OrderedRegionSettingsOcean

<!-- ccb-lua-class:OrderedRegionSettingsOcean -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:7925</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7925)

**Fields (10):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |
| <code>copy_from?</code> | <code>string</code> | Parent id; a matching id overrides the previous definition. |
| <code>noise_threshold_ocean?</code> | <code>number</code> | none |
| <code>ocean_size_min?</code> | <code>integer</code> | none |
| <code>ocean_depth?</code> | <code>integer</code> | none |
| <code>sandy_beach_width?</code> | <code>integer</code> | none |
| <code>ocean_start_north?</code> | <code>integer&#124;false</code> | Pass false to clear the inherited boundary. |
| <code>ocean_start_east?</code> | <code>integer&#124;false</code> | Pass false to clear the inherited boundary. |
| <code>ocean_start_west?</code> | <code>integer&#124;false</code> | Pass false to clear the inherited boundary. |
| <code>ocean_start_south?</code> | <code>integer&#124;false</code> | Pass false to clear the inherited boundary. |

### OrderedRegionSettingsRavine

<!-- ccb-lua-class:OrderedRegionSettingsRavine -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:7940</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7940)

**Fields (7):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |
| <code>copy_from?</code> | <code>string</code> | Parent id; a matching id overrides the previous definition. |
| <code>num_ravines?</code> | <code>integer</code> | none |
| <code>ravine_width?</code> | <code>integer</code> | none |
| <code>ravine_range?</code> | <code>integer</code> | none |
| <code>ravine_depth?</code> | <code>integer</code> | none |
| <code>bottom_terrain?</code> | <code>string</code> | none |

### OrderedRegionSettingsRiver

<!-- ccb-lua-class:OrderedRegionSettingsRiver -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:7901</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7901)

**Fields (7):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |
| <code>copy_from?</code> | <code>string</code> | Parent id; a matching id overrides the previous definition. |
| <code>river_scale?</code> | <code>integer</code> | none |
| <code>river_frequency?</code> | <code>number</code> | none |
| <code>river_branch_chance?</code> | <code>number</code> | none |
| <code>river_branch_remerge_chance?</code> | <code>number</code> | none |
| <code>river_branch_scale_decrease?</code> | <code>number</code> | none |

### OrderedRegionSettingsTerrainFurniture

<!-- ccb-lua-class:OrderedRegionSettingsTerrainFurniture -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:7992</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7992)

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |
| <code>copy_from?</code> | <code>string</code> | Parent id; a matching id overrides the previous definition. |
| <code>replacements?</code> | <code>string[]</code> | none |

### OrderedRegionTerrainFurniture

<!-- ccb-lua-class:OrderedRegionTerrainFurniture -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:8000</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L8000)

**Fields (8):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |
| <code>copy_from?</code> | <code>string</code> | Parent id; a matching id overrides the previous definition. |
| <code>terrain?</code> | <code>string</code> | none |
| <code>furniture?</code> | <code>string</code> | none |
| <code>terrain_choices?</code> | <code>RegionWeightedId[]</code> | none |
| <code>furniture_choices?</code> | <code>RegionWeightedId[]</code> | none |
| <code>add_terrain_choices?</code> | <code>RegionWeightedId[]</code> | none |
| <code>add_furniture_choices?</code> | <code>RegionWeightedId[]</code> | none |

### OrderedSpellStat

<!-- ccb-lua-class:OrderedSpellStat -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:21159</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L21159)

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>handler</code> | <code>string</code> | Named runtime handler evaluated with the spell's dialogue participants. |
| <code>fallback</code> | <code>number</code> | Value available before world callbacks are ready or if the handler fails. |

### OrderedVehiclePartLocationOptions

<!-- ccb-lua-class:OrderedVehiclePartLocationOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:7868</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7868)

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |
| <code>name</code> | <code>string&#124;LocalizedText</code> | none |
| <code>description?</code> | <code>string&#124;LocalizedText</code> | none |
| <code>z_order?</code> | <code>integer</code> | none |
| <code>list_order?</code> | <code>integer</code> | none |

### OverlayOrderDefinition

<!-- ccb-lua-class:OverlayOrderDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:4048</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4048)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Always `global`; overlay ordering is an engine-wide singleton. |

**Methods and Functions (1):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:OverlayOrderDefinition.mutation --><code>OverlayOrderDefinition:mutation(mutation_id, order)</code> | <code>mutation_id</code>: <code>string</code> — Stable mutation or overlay id.<br><code>order</code>: <code>integer</code> — Signed native display order; lower values render first. | <code>OverlayOrderDefinition</code> — self | none |

### OvermapConnectionDefinition

<!-- ccb-lua-class:OvermapConnectionDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:2337</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2337)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |

**Methods and Functions (1):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:OvermapConnectionDefinition.subtype --><code>OvermapConnectionDefinition:subtype(terrain, basic_cost, locations, orthogonal, perpendicular_crossing)</code> | <code>terrain</code>: <code>string</code> — Native oter-type terrain id for this subtype.<br><code>basic_cost</code>: <code>integer</code> — Non-negative base pathing cost.<br><code>locations</code>: <code>string[]</code> — Dense array of overmap-location ids allowed for this subtype.<br><code>orthogonal</code>: <code>boolean</code> — Whether the subtype only connects orthogonally.<br><code>perpendicular_crossing</code>: <code>boolean</code> — Whether the subtype supports perpendicular crossings. | <code>OvermapConnectionDefinition</code> — self | none |

### OvermapConnectionDefinitionOptions

<!-- ccb-lua-class:OvermapConnectionDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:2334</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2334)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable overmap-connection id. |

### OvermapLandUseCodeDefinition

<!-- ccb-lua-class:OvermapLandUseCodeDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:3548</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3548)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |

### OvermapLandUseCodeDefinitionOptions

<!-- ccb-lua-class:OvermapLandUseCodeDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:3540</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3540)

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable overmap land-use id. |
| <code>code?</code> | <code>integer</code> | External numeric classification code; defaults to zero. |
| <code>name?</code> | <code>string</code> | Player-facing name; defaults to id. |
| <code>description?</code> | <code>string</code> | Detailed player-facing definition. |
| <code>symbol</code> | <code>string</code> | Exactly one Unicode codepoint. |
| <code>color?</code> | <code>string</code> | Native color name; defaults to black. |

### OvermapLocationDefinition

<!-- ccb-lua-class:OvermapLocationDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:3577</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3577)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |

**Methods and Functions (2):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:OvermapLocationDefinition.terrain --><code>OvermapLocationDefinition:terrain(terrain_type_id)</code> | <code>terrain_type_id</code>: <code>string</code> — Native overmap terrain-type id accepted by this location. | <code>OvermapLocationDefinition</code> — self | none |
| <!-- ccb-lua-function:OvermapLocationDefinition.terrain_flag --><code>OvermapLocationDefinition:terrain_flag(flag)</code> | <code>flag</code>: <code>string</code> — Native overmap-terrain flag accepted by this location. | <code>OvermapLocationDefinition</code> — self | none |

### OvermapLocationDefinitionOptions

<!-- ccb-lua-class:OvermapLocationDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:3572</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3572)

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable overmap-location predicate id. |
| <code>terrains?</code> | <code>string[]</code> | Native terrain-type IDs accepted by this location. |
| <code>flags?</code> | <code>string[]</code> | Native terrain flags accepted by this location. |

### OvermapSpecialDefinition

<!-- ccb-lua-class:OvermapSpecialDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:6680</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6680)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |

### OvermapSpecialDefinitionOptions

<!-- ccb-lua-class:OvermapSpecialDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:6664</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6664)

**Fields (14):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable overmap-special id. |
| <code>condition_handler?</code> | <code>string</code> | Optional Platform placement-condition handler. |
| <code>on_place?</code> | <code>string</code> | Platform handler invoked when the special is placed. |
| <code>terrains?</code> | <code>OvermapSpecialTerrainOptions[]</code> | none |
| <code>mutable_overmaps?</code> | <code>table&lt;string, MutableOvermapSpecialTerrainOptions&gt;</code> | Mutable terrain descriptors keyed by overmap id. |
| <code>overmaps?</code> | <code>table&lt;string, MutableOvermapSpecialTerrainOptions&gt;</code> | Alias for mutable_overmaps. |
| <code>connections?</code> | <code>OvermapSpecialConnectionOptions[]</code> | none |
| <code>locations?</code> | <code>string[]</code> | Default overmap-location ids. |
| <code>flags?</code> | <code>string[]</code> | Native overmap-special flags. |
| <code>city_size?</code> | <code>integer[]</code> | Two-element inclusive city-size interval. |
| <code>city_distance?</code> | <code>integer[]</code> | Two-element inclusive city-distance interval. |
| <code>occurrences?</code> | <code>integer[]</code> | Two-element inclusive occurrence interval. |
| <code>priority?</code> | <code>integer</code> | Placement priority. |
| <code>rotate?</code> | <code>boolean</code> | Whether the special may rotate. |

### OvermapTerrainDefinition

<!-- ccb-lua-class:OvermapTerrainDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:6637</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6637)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |

### OvermapTerrainDefinitionOptions

<!-- ccb-lua-class:OvermapTerrainDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:6623</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6623)

**Fields (12):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable overmap-terrain type id. |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | Player-facing name; defaults to id. Plural text is rejected. |
| <code>symbol?</code> | <code>string</code> | Single display symbol. |
| <code>color?</code> | <code>string</code> | Native color id. |
| <code>see_cost?</code> | <code>string</code> | Native overmap see-cost enum name. |
| <code>travel_cost?</code> | <code>string</code> | Native overmap travel-cost enum name. |
| <code>on_entry?</code> | <code>string</code> | Platform handler invoked on entering this terrain. |
| <code>on_exit?</code> | <code>string</code> | Platform handler invoked on leaving this terrain. |
| <code>default_map_data?</code> | <code>string</code> | Native map-data-summary id; defaults to `full_omt`. |
| <code>vision_levels?</code> | <code>string</code> | Native overmap-vision id; defaults to `default`. |
| <code>monster_density?</code> | <code>integer</code> | Native monster density. |
| <code>flags?</code> | <code>string[]</code> | Native overmap-terrain flags. |

### OvermapTileToken

<!-- ccb-lua-class:OvermapTileToken -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:515</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L515)

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>position</code> | <code>TripointCoord</code> | Explicit absolute overmap-terrain (`abs_omt`) position captured by this token. |
| <code>runtime_generation</code> | <code>integer</code> | Lua Platform runtime generation bound at issuance. |
| <code>world_generation</code> | <code>integer</code> | World generation bound at issuance. |
| <code>owner_generation</code> | <code>integer</code> | Active overmap-token owner generation; changes when overmap token ownership is reset. |
| <code>is_valid</code> | <code>fun(self: OvermapTileToken): boolean</code> | False after the owner/runtime/world or absolute OMT identity is invalidated. |
| <code>__tostring</code> | <code>fun(self: OvermapTileToken): string</code> | Stable `OvermapTileToken<position:runtime:world:owner>` identity string. |

**Operators:** <code>eq(OvermapTileToken): boolean Equality compares the absolute OMT position and runtime/world/owner identity generations.</code>

### OvermapVisionDefinition

<!-- ccb-lua-class:OvermapVisionDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:3561</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3561)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |

**Methods and Functions (2):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:OvermapVisionDefinition.appearance --><code>OvermapVisionDefinition:appearance(options)</code> | <code>options</code>: <code>OvermapVisionAppearanceOptions</code> | <code>OvermapVisionDefinition</code> — self | none |
| <!-- ccb-lua-function:OvermapVisionDefinition.blend_adjacent --><code>OvermapVisionDefinition:blend_adjacent()</code> | none | <code>OvermapVisionDefinition</code> — self | none |

### OvermapVisionDefinitionOptions

<!-- ccb-lua-class:OvermapVisionDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:3552</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3552)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable overmap-vision profile id. |

### PlantLifecycleDefinition

<!-- ccb-lua-class:PlantLifecycleDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:7017</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7017)

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>any</code> | none |
| <code>on</code> | <code>any</code> | none |

### PlaylistDefinition

<!-- ccb-lua-class:PlaylistDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:4204</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4204)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |

**Methods and Functions (1):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:PlaylistDefinition.track --><code>PlaylistDefinition:track(relative_file, volume)</code> | <code>relative_file</code>: <code>string</code> — Track path relative to the active soundpack; absolute and parent-traversing paths are rejected.<br><code>volume?</code>: <code>integer</code> — Native volume from 0 through 128; defaults to 100. | <code>PlaylistDefinition</code> — self | none |

### PlaylistDefinitionOptions

<!-- ccb-lua-class:PlaylistDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:4200</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4200)

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable playlist id; standard native contexts include `title`, `mp3`, `instrument`, and `sound`. |
| <code>shuffle?</code> | <code>boolean</code> | Randomize track order per playlist cycle. |

### PostProcessGeneratorDefinition

<!-- ccb-lua-class:PostProcessGeneratorDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:7021</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7021)

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>any</code> | none |
| <code>stage</code> | <code>any</code> | none |

### ProfessionDefinition

<!-- ccb-lua-class:ProfessionDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:7025</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7025)

**Fields (18):**

| Field | Type | Description |
| --- | --- | --- |
| <code>addiction</code> | <code>any</code> | none |
| <code>cbm</code> | <code>any</code> | none |
| <code>flag</code> | <code>any</code> | none |
| <code>forbid_trait</code> | <code>any</code> | none |
| <code>hobby</code> | <code>any</code> | none |
| <code>id</code> | <code>any</code> | none |
| <code>items</code> | <code>any</code> | none |
| <code>martial_art</code> | <code>any</code> | none |
| <code>martial_art_choice</code> | <code>any</code> | none |
| <code>mission</code> | <code>any</code> | none |
| <code>on_start</code> | <code>any</code> | none |
| <code>pet</code> | <code>any</code> | none |
| <code>proficiency</code> | <code>any</code> | none |
| <code>recipe</code> | <code>any</code> | none |
| <code>requirement</code> | <code>any</code> | none |
| <code>skill</code> | <code>any</code> | none |
| <code>spell</code> | <code>any</code> | none |
| <code>trait</code> | <code>any</code> | none |

### ProfessionDefinitionOptions

<!-- ccb-lua-class:ProfessionDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:7493</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7493)

**Fields (8):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | none |
| <code>name_male?</code> | <code>string&#124;LocalizedText</code> | none |
| <code>name_female?</code> | <code>string&#124;LocalizedText</code> | none |
| <code>description?</code> | <code>string&#124;LocalizedText</code> | none |
| <code>description_male?</code> | <code>string&#124;LocalizedText</code> | none |
| <code>description_female?</code> | <code>string&#124;LocalizedText</code> | none |
| <code>[string]</code> | <code>any</code> | none |

### ProfessionGroupDefinition

<!-- ccb-lua-class:ProfessionGroupDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:3592</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3592)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |

**Methods and Functions (1):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:ProfessionGroupDefinition.profession --><code>ProfessionGroupDefinition:profession(profession_id)</code> | <code>profession_id</code>: <code>string</code> — Native profession id included once in this group. | <code>ProfessionGroupDefinition</code> — self | none |

### ProfessionGroupDefinitionOptions

<!-- ccb-lua-class:ProfessionGroupDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:3589</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3589)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable profession-group id. |

### ProfessionItemBonusDefinition

<!-- ccb-lua-class:ProfessionItemBonusDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:7045</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7045)

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>any</code> | none |
| <code>when</code> | <code>any</code> | none |

### ProfessionItemSubstitutionDefinition

<!-- ccb-lua-class:ProfessionItemSubstitutionDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:7049</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7049)

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>any</code> | none |
| <code>when</code> | <code>any</code> | none |

### ProficiencyCategoryDefinition

<!-- ccb-lua-class:ProficiencyCategoryDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:6426</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6426)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |

### ProficiencyCategoryDefinitionOptions

<!-- ccb-lua-class:ProficiencyCategoryDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:6421</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6421)

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable proficiency category id. |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | Display name; defaults to id. Plural text is rejected. |
| <code>description</code> | <code>string&#124;LocalizedText</code> | Player-facing description; plural text is rejected. |

### ProficiencyDefinition

<!-- ccb-lua-class:ProficiencyDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:6444</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6444)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |

**Methods and Functions (2):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:ProficiencyDefinition.bonus --><code>ProficiencyDefinition:bonus(category, attribute, value)</code> | <code>category</code>: <code>string</code> — Native bonus category.<br><code>attribute</code>: <code>&#x27;strength&#x27;&#124;&#x27;dexterity&#x27;&#124;&#x27;intelligence&#x27;&#124;&#x27;perception&#x27;&#124;&#x27;stamina&#x27;</code><br><code>value</code>: <code>number</code> | <code>ProficiencyDefinition</code> — self | none |
| <!-- ccb-lua-function:ProficiencyDefinition.requires --><code>ProficiencyDefinition:requires(proficiency_id)</code> | <code>proficiency_id</code>: <code>string</code> | <code>ProficiencyDefinition</code> — self | none |

### ProficiencyDefinitionOptions

<!-- ccb-lua-class:ProficiencyDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:6430</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6430)

**Fields (12):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable proficiency id. |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | Display name; defaults to id. Plural text is rejected. |
| <code>description</code> | <code>string&#124;LocalizedText</code> | Player-facing description; plural text is rejected. |
| <code>category</code> | <code>string</code> | ProficiencyCategory id. |
| <code>time_to_learn_turns?</code> | <code>integer</code> | Positive training time in game turns. |
| <code>time_multiplier?</code> | <code>number</code> | Non-negative default crafting time multiplier. |
| <code>skill_penalty?</code> | <code>number</code> | Non-negative default crafting skill penalty. |
| <code>weakpoint_bonus?</code> | <code>number</code> | none |
| <code>weakpoint_penalty?</code> | <code>number</code> | none |
| <code>can_learn?</code> | <code>boolean</code> | none |
| <code>ignore_focus?</code> | <code>boolean</code> | none |
| <code>teachable?</code> | <code>boolean</code> | none |

### RecipeCategoryDefinition

<!-- ccb-lua-class:RecipeCategoryDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:6413</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6413)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |

**Methods and Functions (1):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:RecipeCategoryDefinition.subcategory --><code>RecipeCategoryDefinition:subcategory(id)</code> | <code>id</code>: <code>string</code> — `CSC_ALL` or a subcategory id matching this category. | <code>RecipeCategoryDefinition</code> — self | none |

### RecipeCategoryDefinitionOptions

<!-- ccb-lua-class:RecipeCategoryDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:6406</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6406)

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable `CC_` crafting category id. |
| <code>hidden?</code> | <code>boolean</code> | none |
| <code>practice?</code> | <code>boolean</code> | none |
| <code>building?</code> | <code>boolean</code> | none |
| <code>wildcard?</code> | <code>boolean</code> | none |

### RecipeDefinition

<!-- ccb-lua-class:RecipeDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:1887</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L1887)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |

**Methods and Functions (24):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:RecipeDefinition.batch_discount --><code>RecipeDefinition:batch_discount(maximum_percent, at_batch)</code> | <code>maximum_percent</code>: <code>number</code> — Maximum crafting time discount in percent.<br><code>at_batch</code>: <code>integer</code> — Batch size at which the discount curve reaches its target. | <code>RecipeDefinition</code> — self | none |
| <!-- ccb-lua-function:RecipeDefinition.batch_setup --><code>RecipeDefinition:batch_setup(setup_moves, max_batch)</code> | <code>setup_moves</code>: <code>integer</code> — Work in moves shared across a batch.<br><code>max_batch?</code>: <code>integer</code> — Maximum number of units that share one setup. | <code>RecipeDefinition</code> — self | none |
| <!-- ccb-lua-function:RecipeDefinition.book --><code>RecipeDefinition:book(item_id, skill_level, options)</code> | <code>item_id</code>: <code>string</code> — Existing book item id.<br><code>skill_level?</code>: <code>integer</code> — Required primary skill level. Omit to use the native book and recipe levels.<br><code>options?</code>: <code>RecipeBookOptions</code> | <code>RecipeDefinition</code> — self | none |
| <!-- ccb-lua-function:RecipeDefinition.byproduct --><code>RecipeDefinition:byproduct(item_id, count)</code> | <code>item_id</code>: <code>string</code> — Item produced alongside the result.<br><code>count</code>: <code>integer</code> — Positive byproduct count per craft. | <code>RecipeDefinition</code> — self | none |
| <!-- ccb-lua-function:RecipeDefinition.byproducts_from_group --><code>RecipeDefinition:byproducts_from_group(item_group_id)</code> | <code>item_group_id</code>: <code>string</code> — Native item group to roll for each crafted unit. | <code>RecipeDefinition</code> — self | none |
| <!-- ccb-lua-function:RecipeDefinition.camp_blueprint --><code>RecipeDefinition:camp_blueprint(options)</code> | <code>options</code>: <code>CampBlueprintOptions</code> | <code>RecipeDefinition</code> — self | Attach a native camp construction blueprint to a recipe. The result token is automatically provided and excluded. |
| <!-- ccb-lua-function:RecipeDefinition.component --><code>RecipeDefinition:component(id, count, requirement, recoverable)</code> | <code>id</code>: <code>string</code><br><code>count</code>: <code>integer</code><br><code>requirement?</code>: <code>boolean</code> — Treat `id` as a native Requirement id.<br><code>recoverable?</code>: <code>boolean</code> — Whether disassembly can recover this component; defaults to true. | <code>RecipeDefinition</code> — self | none |
| <!-- ccb-lua-function:RecipeDefinition.component_any --><code>RecipeDefinition:component_any(choices)</code> | <code>choices</code>: <code>RecipeComponentAlternative[]</code> — Dense one-based array with at most 128 entries. | <code>RecipeDefinition</code> — self | none |
| <!-- ccb-lua-function:RecipeDefinition.duration_moves --><code>RecipeDefinition:duration_moves(moves)</code> | <code>moves</code>: <code>integer</code> — Non-negative base duration in moves. | <code>RecipeDefinition</code> — self | none |
| <!-- ccb-lua-function:RecipeDefinition.learn_automatically --><code>RecipeDefinition:learn_automatically(skill_id, level)</code> | <code>skill_id</code>: <code>string</code> — Native skill required for automatic learning.<br><code>level</code>: <code>integer</code> — Minimum skill level. | <code>RecipeDefinition</code> — self | none |
| <!-- ccb-lua-function:RecipeDefinition.learn_by_disassembly --><code>RecipeDefinition:learn_by_disassembly(skill_id, level)</code> | <code>skill_id</code>: <code>string</code> — Native skill required to learn the crafting recipe through disassembly.<br><code>level</code>: <code>integer</code> — Minimum skill level. | <code>RecipeDefinition</code> — self | none |
| <!-- ccb-lua-function:RecipeDefinition.on_complete --><code>RecipeDefinition:on_complete(handler_id)</code> | <code>handler_id</code>: <code>string</code> | <code>RecipeDefinition</code> — self | none |
| <!-- ccb-lua-function:RecipeDefinition.proficiency --><code>RecipeDefinition:proficiency(proficiency_id, options)</code> | <code>proficiency_id</code>: <code>string</code> — Existing proficiency id.<br><code>options?</code>: <code>RecipeProficiencyOptions</code> | <code>RecipeDefinition</code> — self | none |
| <!-- ccb-lua-function:RecipeDefinition.quality --><code>RecipeDefinition:quality(id, level, count)</code> | <code>id</code>: <code>string</code> — Native tool quality id.<br><code>level</code>: <code>integer</code> — Positive native signed-int required quality level.<br><code>count</code>: <code>integer</code> — Positive native signed-int number of tools providing the quality. | <code>RecipeDefinition</code> — self | none |
| <!-- ccb-lua-function:RecipeDefinition.quality_any --><code>RecipeDefinition:quality_any(choices)</code> | <code>choices</code>: <code>RequirementQualityAlternative[]</code> — Dense one-based array of interchangeable qualities. | <code>RecipeDefinition</code> — self | none |
| <!-- ccb-lua-function:RecipeDefinition.remove_result_flag --><code>RecipeDefinition:remove_result_flag(flag_id)</code> | <code>flag_id</code>: <code>string</code> — Native item flag to remove from the crafted result. | <code>RecipeDefinition</code> — self | none |
| <!-- ccb-lua-function:RecipeDefinition.requirement --><code>RecipeDefinition:requirement(requirement_id, multiplier)</code> | <code>requirement_id</code>: <code>string</code> — Native Requirement id.<br><code>multiplier</code>: <code>integer</code> — Positive multiplier. | <code>RecipeDefinition</code> — self | none |
| <!-- ccb-lua-function:RecipeDefinition.requires_skill --><code>RecipeDefinition:requires_skill(id, level)</code> | <code>id</code>: <code>string</code><br><code>level</code>: <code>integer</code> | <code>RecipeDefinition</code> — self | none |
| <!-- ccb-lua-function:RecipeDefinition.requires_stat --><code>RecipeDefinition:requires_stat(name, minimum)</code> | <code>name</code>: <code>&quot;strength&quot;&#124;&quot;dexterity&quot;&#124;&quot;intelligence&quot;&#124;&quot;perception&quot;</code><br><code>minimum</code>: <code>integer</code> — Native non-negative stat value. Zero clears the requirement. | <code>RecipeDefinition</code> — self | Require the crafter to meet a native primary-stat minimum to start crafting. |
| <!-- ccb-lua-function:RecipeDefinition.result_charges --><code>RecipeDefinition:result_charges(charges)</code> | <code>charges</code>: <code>integer</code> — Positive number of result charges/servings. | <code>RecipeDefinition</code> — self | none |
| <!-- ccb-lua-function:RecipeDefinition.step --><code>RecipeDefinition:step(options)</code> | <code>options</code>: <code>RecipeStepOptions</code> | <code>RecipeDefinition</code> — self | Append one native crafting stage. Root components and shared requirements remain on the recipe. The native crafter derives the total duration and exertion from the stages. |
| <!-- ccb-lua-function:RecipeDefinition.tool --><code>RecipeDefinition:tool(id, count, requirement)</code> | <code>id</code>: <code>string</code><br><code>count</code>: <code>integer</code> — Positive number of tool instances; tools are not consumed.<br><code>requirement?</code>: <code>boolean</code> — Treat `id` as a native Requirement id. | <code>RecipeDefinition</code> — self | none |
| <!-- ccb-lua-function:RecipeDefinition.tool_any --><code>RecipeDefinition:tool_any(choices)</code> | <code>choices</code>: <code>RecipeToolAlternative[]</code> — Dense one-based array with at most 128 entries. | <code>RecipeDefinition</code> — self | none |
| <!-- ccb-lua-function:RecipeDefinition.tool_charges --><code>RecipeDefinition:tool_charges(id, charges, requirement)</code> | <code>id</code>: <code>string</code><br><code>charges</code>: <code>integer</code> — Positive charges consumed by crafting.<br><code>requirement?</code>: <code>boolean</code> — Treat `id` as a native Requirement id. | <code>RecipeDefinition</code> — self | none |

### RecipeDefinitionOptions

<!-- ccb-lua-class:RecipeDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:1850</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L1850)

**Fields (28):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable recipe id. |
| <code>obsolete?</code> | <code>boolean</code> | Retire the recipe while keeping its ID and result for native lookup. |
| <code>result_multiplier?</code> | <code>integer</code> | Positive native signed-int multiplier for the produced results; defaults to one. |
| <code>result?</code> | <code>string</code> | Stable result item id. Omit for a named recipe with a completion handler and no item output. |
| <code>scripted_output?</code> | <code>boolean</code> | The completion handler supplies results. Use normal craft completion messages and memorization even with no primary item. |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | Display name. Required when the recipe has no item output. |
| <code>description?</code> | <code>string&#124;LocalizedText</code> | Recipe description. |
| <code>flags?</code> | <code>string[]</code> | Native recipe flags. |
| <code>category?</code> | <code>string</code> | Native crafting category id. Can be absent for disassembly recipes. |
| <code>subcategory?</code> | <code>string</code> | Native crafting subcategory id. Can be absent for disassembly recipes. |
| <code>skill?</code> | <code>string</code> | Primary skill id. |
| <code>difficulty?</code> | <code>integer</code> | Difficulty from zero through the native maximum skill level. |
| <code>duration_moves?</code> | <code>integer</code> | Non-negative base duration in moves. |
| <code>autolearn?</code> | <code>boolean</code> | Whether the recipe is automatically learnable. |
| <code>never_learn?</code> | <code>boolean</code> | Prevent the recipe from appearing in learned character recipes. |
| <code>reversible?</code> | <code>boolean</code> | Whether the recipe supplies disassembly data. |
| <code>disassembly_moves?</code> | <code>integer</code> | Explicit disassembly duration in moves. A positive value makes the recipe reversible. |
| <code>variant?</code> | <code>string</code> | Item variant of the crafted result. |
| <code>contained?</code> | <code>boolean</code> | Wrap the result in its default container. |
| <code>container?</code> | <code>string</code> | Use this item as the result container. |
| <code>container_variant?</code> | <code>string</code> | Item variant of the result container. |
| <code>sealed?</code> | <code>boolean</code> | Seal the result container; defaults to true. |
| <code>practice?</code> | <code>boolean&#124;RecipePracticeOptions</code> | Native practice progression when supplied as options. The boolean form retains its existing scripted-recipe behavior. |
| <code>character_resources?</code> | <code>RecipeCharacterResources</code> | Resources charged through native crafting progress. |
| <code>uncraft?</code> | <code>boolean</code> | Whether this is a disassembly recipe staged into the |
| <code>activity_level?</code> | <code>number</code> | native uncraft dictionary. Positive native exertion multiplier. |
| <code>morale_bonus?</code> | <code>integer</code> | Signed native morale modifier. |
| <code>morale_duration_turns?</code> | <code>integer</code> | Non-negative duration of the recipe morale modifier in turns. |

### RecipeGroupDefinition

<!-- ccb-lua-class:RecipeGroupDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:2161</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2161)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |

**Methods and Functions (3):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:RecipeGroupDefinition.recipe --><code>RecipeGroupDefinition:recipe(recipe_id, description)</code> | <code>recipe_id</code>: <code>string</code><br><code>description</code>: <code>string&#124;LocalizedText</code> — Player-facing action description; plural text is rejected. | <code>RecipeGroupDefinition</code> — self | none |
| <!-- ccb-lua-function:RecipeGroupDefinition.terrain --><code>RecipeGroupDefinition:terrain(recipe_id, overmap_terrain, match_type)</code> | <code>recipe_id</code>: <code>string</code> — Recipe entry added earlier to this group.<br><code>overmap_terrain</code>: <code>string</code> — Overmap terrain matcher or `ANY`.<br><code>match_type</code>: <code>&#x27;EXACT&#x27;&#124;&#x27;TYPE&#x27;&#124;&#x27;SUBTYPE&#x27;&#124;&#x27;PREFIX&#x27;&#124;&#x27;CONTAINS&#x27;</code> | <code>RecipeGroupDefinition</code> — self | none |
| <!-- ccb-lua-function:RecipeGroupDefinition.terrain_parameter --><code>RecipeGroupDefinition:terrain_parameter(recipe_id, parameter, values)</code> | <code>recipe_id</code>: <code>string</code> — Recipe whose most recently added terrain receives the parameter.<br><code>parameter</code>: <code>string</code> — Mapgen parameter name.<br><code>values</code>: <code>string[]</code> — Dense accepted-value list. | <code>RecipeGroupDefinition</code> — self | none |

### RecipeGroupDefinitionOptions

<!-- ccb-lua-class:RecipeGroupDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:2157</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2157)

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable recipe-group id. |
| <code>building_type?</code> | <code>string</code> | Native camp/building group; defaults to `NONE`. |

### RegionSettingsCityDefinition

<!-- ccb-lua-class:RegionSettingsCityDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:5968</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5968)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |

**Methods and Functions (17):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:RegionSettingsCityDefinition.add_house --><code>RegionSettingsCityDefinition:add_house(special_id, weight)</code> | <code>special_id</code>: <code>string</code><br><code>weight</code>: <code>integer</code> | <code>RegionSettingsCityDefinition</code> — self | none |
| <!-- ccb-lua-function:RegionSettingsCityDefinition.add_park --><code>RegionSettingsCityDefinition:add_park(special_id, weight)</code> | <code>special_id</code>: <code>string</code><br><code>weight</code>: <code>integer</code> | <code>RegionSettingsCityDefinition</code> — self | none |
| <!-- ccb-lua-function:RegionSettingsCityDefinition.add_shop --><code>RegionSettingsCityDefinition:add_shop(special_id, weight)</code> | <code>special_id</code>: <code>string</code><br><code>weight</code>: <code>integer</code> | <code>RegionSettingsCityDefinition</code> — self | none |
| <!-- ccb-lua-function:RegionSettingsCityDefinition.city_size --><code>RegionSettingsCityDefinition:city_size(value)</code> | <code>value</code>: <code>integer</code> | <code>RegionSettingsCityDefinition</code> — self | none |
| <!-- ccb-lua-function:RegionSettingsCityDefinition.city_spacing --><code>RegionSettingsCityDefinition:city_spacing(value)</code> | <code>value</code>: <code>integer</code> | <code>RegionSettingsCityDefinition</code> — self | none |
| <!-- ccb-lua-function:RegionSettingsCityDefinition.house --><code>RegionSettingsCityDefinition:house(special_id, weight)</code> | <code>special_id</code>: <code>string</code><br><code>weight</code>: <code>integer</code> | <code>RegionSettingsCityDefinition</code> — self | none |
| <!-- ccb-lua-function:RegionSettingsCityDefinition.houses --><code>RegionSettingsCityDefinition:houses(table)</code> | <code>table</code>: <code>PlatformWeightedEntry[]</code> | <code>RegionSettingsCityDefinition</code> — self | none |
| <!-- ccb-lua-function:RegionSettingsCityDefinition.is_megacity --><code>RegionSettingsCityDefinition:is_megacity(value)</code> | <code>value</code>: <code>boolean</code> | <code>RegionSettingsCityDefinition</code> — self | none |
| <!-- ccb-lua-function:RegionSettingsCityDefinition.name_snippet --><code>RegionSettingsCityDefinition:name_snippet(value)</code> | <code>value</code>: <code>string</code> | <code>RegionSettingsCityDefinition</code> — self | none |
| <!-- ccb-lua-function:RegionSettingsCityDefinition.park --><code>RegionSettingsCityDefinition:park(special_id, weight)</code> | <code>special_id</code>: <code>string</code><br><code>weight</code>: <code>integer</code> | <code>RegionSettingsCityDefinition</code> — self | none |
| <!-- ccb-lua-function:RegionSettingsCityDefinition.park_radius --><code>RegionSettingsCityDefinition:park_radius(value)</code> | <code>value</code>: <code>integer</code> | <code>RegionSettingsCityDefinition</code> — self | none |
| <!-- ccb-lua-function:RegionSettingsCityDefinition.park_sigma --><code>RegionSettingsCityDefinition:park_sigma(value)</code> | <code>value</code>: <code>integer</code> | <code>RegionSettingsCityDefinition</code> — self | none |
| <!-- ccb-lua-function:RegionSettingsCityDefinition.parks --><code>RegionSettingsCityDefinition:parks(table)</code> | <code>table</code>: <code>PlatformWeightedEntry[]</code> | <code>RegionSettingsCityDefinition</code> — self | none |
| <!-- ccb-lua-function:RegionSettingsCityDefinition.shop --><code>RegionSettingsCityDefinition:shop(special_id, weight)</code> | <code>special_id</code>: <code>string</code><br><code>weight</code>: <code>integer</code> | <code>RegionSettingsCityDefinition</code> — self | none |
| <!-- ccb-lua-function:RegionSettingsCityDefinition.shop_radius --><code>RegionSettingsCityDefinition:shop_radius(value)</code> | <code>value</code>: <code>integer</code> | <code>RegionSettingsCityDefinition</code> — self | none |
| <!-- ccb-lua-function:RegionSettingsCityDefinition.shop_sigma --><code>RegionSettingsCityDefinition:shop_sigma(value)</code> | <code>value</code>: <code>integer</code> | <code>RegionSettingsCityDefinition</code> — self | none |
| <!-- ccb-lua-function:RegionSettingsCityDefinition.shops --><code>RegionSettingsCityDefinition:shops(table)</code> | <code>table</code>: <code>PlatformWeightedEntry[]</code> | <code>RegionSettingsCityDefinition</code> — self | none |

### RegionSettingsCityDefinitionOptions

<!-- ccb-lua-class:RegionSettingsCityDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:5950</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5950)

**Fields (16):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable region settings city id. |
| <code>extends?</code> | <code>string</code> | Snapshot an earlier native city profile before applying these fields. |
| <code>is_megacity?</code> | <code>boolean</code> | none |
| <code>city_size?</code> | <code>integer</code> | Native city-size bound. Required when there is no parent. |
| <code>city_spacing?</code> | <code>integer</code> | none |
| <code>shop_radius?</code> | <code>integer</code> | none |
| <code>shop_sigma?</code> | <code>integer</code> | none |
| <code>park_radius?</code> | <code>integer</code> | none |
| <code>park_sigma?</code> | <code>integer</code> | none |
| <code>name_snippet?</code> | <code>string</code> | none |
| <code>houses?</code> | <code>PlatformWeightedEntry[]</code> | Replace the inherited building pool. |
| <code>add_houses?</code> | <code>PlatformWeightedEntry[]</code> | Add or reweight buildings in the inherited pool. |
| <code>shops?</code> | <code>PlatformWeightedEntry[]</code> | Replace the inherited building pool. |
| <code>add_shops?</code> | <code>PlatformWeightedEntry[]</code> | Add or reweight buildings in the inherited pool. |
| <code>parks?</code> | <code>PlatformWeightedEntry[]</code> | Replace the inherited building pool. |
| <code>add_parks?</code> | <code>PlatformWeightedEntry[]</code> | Add or reweight buildings in the inherited pool. |

### RegionSettingsDefinition

<!-- ccb-lua-class:RegionSettingsDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:5542</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5542)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |

**Methods and Functions (31):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:RegionSettingsDefinition.cities --><code>RegionSettingsDefinition:cities(value)</code> | <code>value</code>: <code>string</code> | <code>RegionSettingsDefinition</code> — self | none |
| <!-- ccb-lua-function:RegionSettingsDefinition.default_groundcover --><code>RegionSettingsDefinition:default_groundcover(values)</code> | <code>values</code>: <code>PlatformWeightedEntry[]</code> | <code>RegionSettingsDefinition</code> — self | none |
| <!-- ccb-lua-function:RegionSettingsDefinition.default_oter --><code>RegionSettingsDefinition:default_oter(values)</code> | <code>values</code>: <code>string[]</code> — Exactly 21 overmap terrain ids ordered from highest z-level to lowest. | <code>RegionSettingsDefinition</code> — self | none |
| <!-- ccb-lua-function:RegionSettingsDefinition.feature_blacklisted --><code>RegionSettingsDefinition:feature_blacklisted(flag)</code> | <code>flag</code>: <code>string</code> | <code>RegionSettingsDefinition</code> — self | none |
| <!-- ccb-lua-function:RegionSettingsDefinition.feature_whitelisted --><code>RegionSettingsDefinition:feature_whitelisted(flag)</code> | <code>flag</code>: <code>string</code> | <code>RegionSettingsDefinition</code> — self | none |
| <!-- ccb-lua-function:RegionSettingsDefinition.forest_composition --><code>RegionSettingsDefinition:forest_composition(value)</code> | <code>value</code>: <code>string</code> | <code>RegionSettingsDefinition</code> — self | none |
| <!-- ccb-lua-function:RegionSettingsDefinition.forest_trails --><code>RegionSettingsDefinition:forest_trails(value)</code> | <code>value</code>: <code>string&#124;false</code> — Use false to disable the inherited setting. | <code>RegionSettingsDefinition</code> — self | none |
| <!-- ccb-lua-function:RegionSettingsDefinition.forests --><code>RegionSettingsDefinition:forests(value)</code> | <code>value</code>: <code>string&#124;false</code> — Use false to disable the inherited setting. | <code>RegionSettingsDefinition</code> — self | none |
| <!-- ccb-lua-function:RegionSettingsDefinition.groundcover --><code>RegionSettingsDefinition:groundcover(terrain_id, weight)</code> | <code>terrain_id</code>: <code>string</code><br><code>weight</code>: <code>integer</code> | <code>RegionSettingsDefinition</code> — self | none |
| <!-- ccb-lua-function:RegionSettingsDefinition.highways --><code>RegionSettingsDefinition:highways(value)</code> | <code>value</code>: <code>string&#124;false</code> — Use false to disable the inherited setting. | <code>RegionSettingsDefinition</code> — self | none |
| <!-- ccb-lua-function:RegionSettingsDefinition.inter_city_road_connection --><code>RegionSettingsDefinition:inter_city_road_connection(value)</code> | <code>value</code>: <code>string</code> | <code>RegionSettingsDefinition</code> — self | none |
| <!-- ccb-lua-function:RegionSettingsDefinition.intra_city_road_connection --><code>RegionSettingsDefinition:intra_city_road_connection(value)</code> | <code>value</code>: <code>string</code> | <code>RegionSettingsDefinition</code> — self | none |
| <!-- ccb-lua-function:RegionSettingsDefinition.lakes --><code>RegionSettingsDefinition:lakes(value)</code> | <code>value</code>: <code>string&#124;false</code> — Use false to disable the inherited setting. | <code>RegionSettingsDefinition</code> — self | none |
| <!-- ccb-lua-function:RegionSettingsDefinition.map_extras --><code>RegionSettingsDefinition:map_extras(value)</code> | <code>value</code>: <code>string</code> | <code>RegionSettingsDefinition</code> — self | none |
| <!-- ccb-lua-function:RegionSettingsDefinition.max_urbanity --><code>RegionSettingsDefinition:max_urbanity(value)</code> | <code>value</code>: <code>number</code> | <code>RegionSettingsDefinition</code> — self | none |
| <!-- ccb-lua-function:RegionSettingsDefinition.neighbor_connections --><code>RegionSettingsDefinition:neighbor_connections(value)</code> | <code>value</code>: <code>boolean</code> | <code>RegionSettingsDefinition</code> — self | none |
| <!-- ccb-lua-function:RegionSettingsDefinition.ocean --><code>RegionSettingsDefinition:ocean(value)</code> | <code>value</code>: <code>string&#124;false</code> — Use false to disable the inherited setting. | <code>RegionSettingsDefinition</code> — self | none |
| <!-- ccb-lua-function:RegionSettingsDefinition.place_railroads --><code>RegionSettingsDefinition:place_railroads(value)</code> | <code>value</code>: <code>boolean</code> | <code>RegionSettingsDefinition</code> — self | none |
| <!-- ccb-lua-function:RegionSettingsDefinition.place_railroads_before_roads --><code>RegionSettingsDefinition:place_railroads_before_roads(value)</code> | <code>value</code>: <code>boolean</code> | <code>RegionSettingsDefinition</code> — self | none |
| <!-- ccb-lua-function:RegionSettingsDefinition.place_roads --><code>RegionSettingsDefinition:place_roads(value)</code> | <code>value</code>: <code>boolean</code> | <code>RegionSettingsDefinition</code> — self | none |
| <!-- ccb-lua-function:RegionSettingsDefinition.place_specials --><code>RegionSettingsDefinition:place_specials(value)</code> | <code>value</code>: <code>boolean</code> | <code>RegionSettingsDefinition</code> — self | none |
| <!-- ccb-lua-function:RegionSettingsDefinition.place_swamps --><code>RegionSettingsDefinition:place_swamps(value)</code> | <code>value</code>: <code>boolean</code> | <code>RegionSettingsDefinition</code> — self | none |
| <!-- ccb-lua-function:RegionSettingsDefinition.rail_connection --><code>RegionSettingsDefinition:rail_connection(value)</code> | <code>value</code>: <code>string</code> | <code>RegionSettingsDefinition</code> — self | none |
| <!-- ccb-lua-function:RegionSettingsDefinition.ravines --><code>RegionSettingsDefinition:ravines(value)</code> | <code>value</code>: <code>string&#124;false</code> — Use false to disable the inherited setting. | <code>RegionSettingsDefinition</code> — self | none |
| <!-- ccb-lua-function:RegionSettingsDefinition.rivers --><code>RegionSettingsDefinition:rivers(value)</code> | <code>value</code>: <code>string&#124;false</code> — Use false to disable the inherited setting. | <code>RegionSettingsDefinition</code> — self | none |
| <!-- ccb-lua-function:RegionSettingsDefinition.sewer_connection --><code>RegionSettingsDefinition:sewer_connection(value)</code> | <code>value</code>: <code>string</code> | <code>RegionSettingsDefinition</code> — self | none |
| <!-- ccb-lua-function:RegionSettingsDefinition.subway_connection --><code>RegionSettingsDefinition:subway_connection(value)</code> | <code>value</code>: <code>string</code> | <code>RegionSettingsDefinition</code> — self | none |
| <!-- ccb-lua-function:RegionSettingsDefinition.terrain_furniture --><code>RegionSettingsDefinition:terrain_furniture(value)</code> | <code>value</code>: <code>string</code> | <code>RegionSettingsDefinition</code> — self | none |
| <!-- ccb-lua-function:RegionSettingsDefinition.trail_connection --><code>RegionSettingsDefinition:trail_connection(value)</code> | <code>value</code>: <code>string</code> | <code>RegionSettingsDefinition</code> — self | none |
| <!-- ccb-lua-function:RegionSettingsDefinition.urbanity_increase --><code>RegionSettingsDefinition:urbanity_increase(values)</code> | <code>values</code>: <code>number[]</code> — Exactly four north/east/south/west increases. | <code>RegionSettingsDefinition</code> — self | none |
| <!-- ccb-lua-function:RegionSettingsDefinition.weather --><code>RegionSettingsDefinition:weather(value)</code> | <code>value</code>: <code>string</code> | <code>RegionSettingsDefinition</code> — self | none |

### RegionSettingsDefinitionOptions

<!-- ccb-lua-class:RegionSettingsDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:5513</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5513)

**Fields (27):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable region settings id. |
| <code>extends?</code> | <code>string</code> | Snapshot an earlier native region before applying these fields. |
| <code>default_oter?</code> | <code>string[]</code> | Exactly 21 overmap terrain ids ordered from highest z-level to lowest. |
| <code>default_groundcover?</code> | <code>PlatformWeightedEntry[]</code> | Weighted terrain ids. |
| <code>cities?</code> | <code>string</code> | Region settings city id. Required when there is no parent. |
| <code>forest_composition?</code> | <code>string</code> | Region settings forest mapgen id. |
| <code>forest_trails?</code> | <code>string&#124;false</code> | Region settings forest trail id. Use false to disable the inherited setting. |
| <code>weather?</code> | <code>string</code> | Weather generator id. |
| <code>forests?</code> | <code>string&#124;false</code> | Region settings forest id. Use false to disable the inherited setting. |
| <code>rivers?</code> | <code>string&#124;false</code> | Region settings river id. Use false to disable the inherited setting. |
| <code>lakes?</code> | <code>string&#124;false</code> | Region settings lake id. Use false to disable the inherited setting. |
| <code>ocean?</code> | <code>string&#124;false</code> | Region settings ocean id. Use false to disable the inherited setting. |
| <code>highways?</code> | <code>string&#124;false</code> | Region settings highway id. Use false to disable the inherited setting. |
| <code>ravines?</code> | <code>string&#124;false</code> | Region settings ravine id. Use false to disable the inherited setting. |
| <code>map_extras?</code> | <code>string</code> | Region settings map extras id. |
| <code>terrain_furniture?</code> | <code>string</code> | Region settings terrain furniture id. |
| <code>feature_flag_settings?</code> | <code>RegionSettingsFeatureFlagOptions</code> | none |
| <code>connections?</code> | <code>RegionSettingsConnectionOptions</code> | none |
| <code>place_swamps?</code> | <code>boolean</code> | Whether swamp placement is enabled; defaults to true. |
| <code>place_roads?</code> | <code>boolean</code> | Whether road placement is enabled; defaults to true. |
| <code>place_railroads?</code> | <code>boolean</code> | Whether railroad placement is enabled; defaults to false. |
| <code>place_railroads_before_roads?</code> | <code>boolean</code> | Whether railroads are placed before roads; defaults to false. |
| <code>place_specials?</code> | <code>boolean</code> | Whether overmap special placement is enabled; defaults to true. |
| <code>neighbor_connections?</code> | <code>boolean</code> | Whether connections may continue into neighboring overmaps; defaults to true. |
| <code>max_urbanity?</code> | <code>number</code> | Maximum urbanity; defaults to 8. |
| <code>npc_spawn_time?</code> | <code>number</code> | Native NPC spawn time; defaults to 4. |
| <code>urbanity_increase?</code> | <code>number[]</code> | Exactly four north/east/south/west increases. |

### RegionSettingsForestDefinition

<!-- ccb-lua-class:RegionSettingsForestDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:5201</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5201)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |

**Methods and Functions (8):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:RegionSettingsForestDefinition.forest_threshold_increase --><code>RegionSettingsForestDefinition:forest_threshold_increase(increase)</code> | <code>increase</code>: <code>number[]</code> | <code>RegionSettingsForestDefinition</code> — self | none |
| <!-- ccb-lua-function:RegionSettingsForestDefinition.forest_threshold_limit --><code>RegionSettingsForestDefinition:forest_threshold_limit(limit)</code> | <code>limit</code>: <code>number</code> | <code>RegionSettingsForestDefinition</code> — self | none |
| <!-- ccb-lua-function:RegionSettingsForestDefinition.noise_threshold_forest --><code>RegionSettingsForestDefinition:noise_threshold_forest(threshold)</code> | <code>threshold</code>: <code>number</code> | <code>RegionSettingsForestDefinition</code> — self | none |
| <!-- ccb-lua-function:RegionSettingsForestDefinition.noise_threshold_forest_thick --><code>RegionSettingsForestDefinition:noise_threshold_forest_thick(threshold)</code> | <code>threshold</code>: <code>number</code> | <code>RegionSettingsForestDefinition</code> — self | none |
| <!-- ccb-lua-function:RegionSettingsForestDefinition.noise_threshold_swamp_adjacent_water --><code>RegionSettingsForestDefinition:noise_threshold_swamp_adjacent_water(threshold)</code> | <code>threshold</code>: <code>number</code> | <code>RegionSettingsForestDefinition</code> — self | none |
| <!-- ccb-lua-function:RegionSettingsForestDefinition.noise_threshold_swamp_isolated --><code>RegionSettingsForestDefinition:noise_threshold_swamp_isolated(threshold)</code> | <code>threshold</code>: <code>number</code> | <code>RegionSettingsForestDefinition</code> — self | none |
| <!-- ccb-lua-function:RegionSettingsForestDefinition.river_floodplain_buffer_distance_max --><code>RegionSettingsForestDefinition:river_floodplain_buffer_distance_max(distance)</code> | <code>distance</code>: <code>integer</code> | <code>RegionSettingsForestDefinition</code> — self | none |
| <!-- ccb-lua-function:RegionSettingsForestDefinition.river_floodplain_buffer_distance_min --><code>RegionSettingsForestDefinition:river_floodplain_buffer_distance_min(distance)</code> | <code>distance</code>: <code>integer</code> | <code>RegionSettingsForestDefinition</code> — self | none |

### RegionSettingsForestDefinitionOptions

<!-- ccb-lua-class:RegionSettingsForestDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:5189</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5189)

**Fields (10):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable region settings forest id. |
| <code>noise_threshold_forest?</code> | <code>number</code> | Forest noise threshold; defaults to 0.25. |
| <code>noise_threshold_forest_thick?</code> | <code>number</code> | Thick forest noise threshold; defaults to 0.3. |
| <code>noise_threshold_swamp_adjacent_water?</code> | <code>number</code> | Swamp adjacent water noise threshold; defaults to 0.3. |
| <code>noise_threshold_swamp_isolated?</code> | <code>number</code> | Isolated swamp noise threshold; defaults to 0.6. |
| <code>river_floodplain_buffer_distance_min?</code> | <code>integer</code> | Minimum floodplain buffer distance; defaults to 3. |
| <code>river_floodplain_buffer_distance_max?</code> | <code>integer</code> | Maximum floodplain buffer distance; defaults to 15. |
| <code>forest_threshold_limit?</code> | <code>number</code> | Forest threshold limit (max_forest); defaults to 0.395. |
| <code>max_forest?</code> | <code>number</code> | Forest threshold limit; alias for forest_threshold_limit. |
| <code>forest_threshold_increase?</code> | <code>number[]</code> | Forest threshold increase array of 4 floats; defaults to {0, 0, 0, 0}. |

### RegionSettingsForestMapgenDefinition

<!-- ccb-lua-class:RegionSettingsForestMapgenDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:5273</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5273)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |

**Methods and Functions (2):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:RegionSettingsForestMapgenDefinition.biome --><code>RegionSettingsForestMapgenDefinition:biome(biome_id)</code> | <code>biome_id</code>: <code>string</code> | <code>RegionSettingsForestMapgenDefinition</code> — self | none |
| <!-- ccb-lua-function:RegionSettingsForestMapgenDefinition.biomes --><code>RegionSettingsForestMapgenDefinition:biomes(biomes)</code> | <code>biomes</code>: <code>string[]</code> | <code>RegionSettingsForestMapgenDefinition</code> — self | none |

### RegionSettingsForestMapgenDefinitionOptions

<!-- ccb-lua-class:RegionSettingsForestMapgenDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:5269</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5269)

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable region settings forest mapgen id. |
| <code>biomes?</code> | <code>string[]</code> | Forest biome mapgen ids; defaults to {}. |

### RegionSettingsForestTrailDefinition

<!-- ccb-lua-class:RegionSettingsForestTrailDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:5331</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5331)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |

**Methods and Functions (10):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:RegionSettingsForestTrailDefinition.add_trailhead --><code>RegionSettingsForestTrailDefinition:add_trailhead(special_id, weight)</code> | <code>special_id</code>: <code>string</code> — Overmap special id.<br><code>weight</code>: <code>integer</code> — Positive weight. | <code>RegionSettingsForestTrailDefinition</code> — self | none |
| <!-- ccb-lua-function:RegionSettingsForestTrailDefinition.border_point_chance --><code>RegionSettingsForestTrailDefinition:border_point_chance(value)</code> | <code>value</code>: <code>integer</code> | <code>RegionSettingsForestTrailDefinition</code> — self | none |
| <!-- ccb-lua-function:RegionSettingsForestTrailDefinition.chance --><code>RegionSettingsForestTrailDefinition:chance(value)</code> | <code>value</code>: <code>integer</code> | <code>RegionSettingsForestTrailDefinition</code> — self | none |
| <!-- ccb-lua-function:RegionSettingsForestTrailDefinition.minimum_forest_size --><code>RegionSettingsForestTrailDefinition:minimum_forest_size(value)</code> | <code>value</code>: <code>integer</code> | <code>RegionSettingsForestTrailDefinition</code> — self | none |
| <!-- ccb-lua-function:RegionSettingsForestTrailDefinition.random_point_max --><code>RegionSettingsForestTrailDefinition:random_point_max(value)</code> | <code>value</code>: <code>integer</code> | <code>RegionSettingsForestTrailDefinition</code> — self | none |
| <!-- ccb-lua-function:RegionSettingsForestTrailDefinition.random_point_min --><code>RegionSettingsForestTrailDefinition:random_point_min(value)</code> | <code>value</code>: <code>integer</code> | <code>RegionSettingsForestTrailDefinition</code> — self | none |
| <!-- ccb-lua-function:RegionSettingsForestTrailDefinition.random_point_size_scalar --><code>RegionSettingsForestTrailDefinition:random_point_size_scalar(value)</code> | <code>value</code>: <code>integer</code> | <code>RegionSettingsForestTrailDefinition</code> — self | none |
| <!-- ccb-lua-function:RegionSettingsForestTrailDefinition.trailhead --><code>RegionSettingsForestTrailDefinition:trailhead(special_id, weight)</code> | <code>special_id</code>: <code>string</code> — Overmap special id.<br><code>weight</code>: <code>integer</code> — Positive weight. | <code>RegionSettingsForestTrailDefinition</code> — self | none |
| <!-- ccb-lua-function:RegionSettingsForestTrailDefinition.trailhead_chance --><code>RegionSettingsForestTrailDefinition:trailhead_chance(value)</code> | <code>value</code>: <code>integer</code> | <code>RegionSettingsForestTrailDefinition</code> — self | none |
| <!-- ccb-lua-function:RegionSettingsForestTrailDefinition.trailhead_road_distance --><code>RegionSettingsForestTrailDefinition:trailhead_road_distance(value)</code> | <code>value</code>: <code>integer</code> | <code>RegionSettingsForestTrailDefinition</code> — self | none |

### RegionSettingsForestTrailDefinitionOptions

<!-- ccb-lua-class:RegionSettingsForestTrailDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:5319</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5319)

**Fields (10):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable region settings forest trail id. |
| <code>chance?</code> | <code>integer</code> | Forest trail chance; defaults to 1. |
| <code>border_point_chance?</code> | <code>integer</code> | Border point chance; defaults to 2. |
| <code>minimum_forest_size?</code> | <code>integer</code> | Minimum forest size; defaults to 50. |
| <code>random_point_min?</code> | <code>integer</code> | Random point min; defaults to 4. |
| <code>random_point_max?</code> | <code>integer</code> | Random point max; defaults to 50. |
| <code>random_point_size_scalar?</code> | <code>integer</code> | Random point size scalar; defaults to 100. |
| <code>trailhead_chance?</code> | <code>integer</code> | Trailhead chance; defaults to 1. |
| <code>trailhead_road_distance?</code> | <code>integer</code> | Trailhead road distance; defaults to 6. |
| <code>trailheads?</code> | <code>PlatformWeightedEntry[]</code> | Trailheads; duplicate ids replace the prior weight. |

### RegionSettingsHighwayDefinition

<!-- ccb-lua-class:RegionSettingsHighwayDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:5402</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5402)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |

**Methods and Functions (22):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:RegionSettingsHighwayDefinition.bend --><code>RegionSettingsHighwayDefinition:bend(special_id, weight)</code> | <code>special_id</code>: <code>string</code> — Overmap special id.<br><code>weight</code>: <code>integer</code> — Positive weight. | <code>RegionSettingsHighwayDefinition</code> — self | none |
| <!-- ccb-lua-function:RegionSettingsHighwayDefinition.clockwise_slant_special --><code>RegionSettingsHighwayDefinition:clockwise_slant_special(value)</code> | <code>value</code>: <code>string</code> | <code>RegionSettingsHighwayDefinition</code> — self | none |
| <!-- ccb-lua-function:RegionSettingsHighwayDefinition.counterclockwise_slant_special --><code>RegionSettingsHighwayDefinition:counterclockwise_slant_special(value)</code> | <code>value</code>: <code>string</code> | <code>RegionSettingsHighwayDefinition</code> — self | none |
| <!-- ccb-lua-function:RegionSettingsHighwayDefinition.fallback_bend_special --><code>RegionSettingsHighwayDefinition:fallback_bend_special(value)</code> | <code>value</code>: <code>string</code> | <code>RegionSettingsHighwayDefinition</code> — self | none |
| <!-- ccb-lua-function:RegionSettingsHighwayDefinition.fallback_four_way_intersection_special --><code>RegionSettingsHighwayDefinition:fallback_four_way_intersection_special(value)</code> | <code>value</code>: <code>string</code> | <code>RegionSettingsHighwayDefinition</code> — self | none |
| <!-- ccb-lua-function:RegionSettingsHighwayDefinition.fallback_onramp_special --><code>RegionSettingsHighwayDefinition:fallback_onramp_special(value)</code> | <code>value</code>: <code>string</code> | <code>RegionSettingsHighwayDefinition</code> — self | none |
| <!-- ccb-lua-function:RegionSettingsHighwayDefinition.fallback_supports --><code>RegionSettingsHighwayDefinition:fallback_supports(value)</code> | <code>value</code>: <code>string</code> | <code>RegionSettingsHighwayDefinition</code> — self | none |
| <!-- ccb-lua-function:RegionSettingsHighwayDefinition.fallback_three_way_intersection_special --><code>RegionSettingsHighwayDefinition:fallback_three_way_intersection_special(value)</code> | <code>value</code>: <code>string</code> | <code>RegionSettingsHighwayDefinition</code> — self | none |
| <!-- ccb-lua-function:RegionSettingsHighwayDefinition.four_way_intersection --><code>RegionSettingsHighwayDefinition:four_way_intersection(special_id, weight)</code> | <code>special_id</code>: <code>string</code> — Overmap special id.<br><code>weight</code>: <code>integer</code> — Positive weight. | <code>RegionSettingsHighwayDefinition</code> — self | none |
| <!-- ccb-lua-function:RegionSettingsHighwayDefinition.interchange --><code>RegionSettingsHighwayDefinition:interchange(special_id, weight)</code> | <code>special_id</code>: <code>string</code> — Overmap special id.<br><code>weight</code>: <code>integer</code> — Positive weight. | <code>RegionSettingsHighwayDefinition</code> — self | none |
| <!-- ccb-lua-function:RegionSettingsHighwayDefinition.reserved_terrain_id --><code>RegionSettingsHighwayDefinition:reserved_terrain_id(value)</code> | <code>value</code>: <code>string</code> | <code>RegionSettingsHighwayDefinition</code> — self | none |
| <!-- ccb-lua-function:RegionSettingsHighwayDefinition.reserved_terrain_water_id --><code>RegionSettingsHighwayDefinition:reserved_terrain_water_id(value)</code> | <code>value</code>: <code>string</code> | <code>RegionSettingsHighwayDefinition</code> — self | none |
| <!-- ccb-lua-function:RegionSettingsHighwayDefinition.road_connection --><code>RegionSettingsHighwayDefinition:road_connection(special_id, weight)</code> | <code>special_id</code>: <code>string</code> — Overmap special id.<br><code>weight</code>: <code>integer</code> — Positive weight. | <code>RegionSettingsHighwayDefinition</code> — self | none |
| <!-- ccb-lua-function:RegionSettingsHighwayDefinition.segment_bridge_special --><code>RegionSettingsHighwayDefinition:segment_bridge_special(value)</code> | <code>value</code>: <code>string</code> | <code>RegionSettingsHighwayDefinition</code> — self | none |
| <!-- ccb-lua-function:RegionSettingsHighwayDefinition.segment_bridge_supports_special --><code>RegionSettingsHighwayDefinition:segment_bridge_supports_special(value)</code> | <code>value</code>: <code>string</code> | <code>RegionSettingsHighwayDefinition</code> — self | none |
| <!-- ccb-lua-function:RegionSettingsHighwayDefinition.segment_flat_special --><code>RegionSettingsHighwayDefinition:segment_flat_special(value)</code> | <code>value</code>: <code>string</code> | <code>RegionSettingsHighwayDefinition</code> — self | none |
| <!-- ccb-lua-function:RegionSettingsHighwayDefinition.segment_overpass_special --><code>RegionSettingsHighwayDefinition:segment_overpass_special(value)</code> | <code>value</code>: <code>string</code> | <code>RegionSettingsHighwayDefinition</code> — self | none |
| <!-- ccb-lua-function:RegionSettingsHighwayDefinition.segment_ramp_special --><code>RegionSettingsHighwayDefinition:segment_ramp_special(value)</code> | <code>value</code>: <code>string</code> | <code>RegionSettingsHighwayDefinition</code> — self | none |
| <!-- ccb-lua-function:RegionSettingsHighwayDefinition.segment_road_bridge_special --><code>RegionSettingsHighwayDefinition:segment_road_bridge_special(value)</code> | <code>value</code>: <code>string</code> | <code>RegionSettingsHighwayDefinition</code> — self | none |
| <!-- ccb-lua-function:RegionSettingsHighwayDefinition.straightness_chance --><code>RegionSettingsHighwayDefinition:straightness_chance(value)</code> | <code>value</code>: <code>number</code> | <code>RegionSettingsHighwayDefinition</code> — self | none |
| <!-- ccb-lua-function:RegionSettingsHighwayDefinition.three_way_intersection --><code>RegionSettingsHighwayDefinition:three_way_intersection(special_id, weight)</code> | <code>special_id</code>: <code>string</code> — Overmap special id.<br><code>weight</code>: <code>integer</code> — Positive weight. | <code>RegionSettingsHighwayDefinition</code> — self | none |
| <!-- ccb-lua-function:RegionSettingsHighwayDefinition.width_of_segments --><code>RegionSettingsHighwayDefinition:width_of_segments(value)</code> | <code>value</code>: <code>integer</code> | <code>RegionSettingsHighwayDefinition</code> — self | none |

### RegionSettingsHighwayDefinitionOptions

<!-- ccb-lua-class:RegionSettingsHighwayDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:5377</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5377)

**Fields (23):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable region settings highway id. |
| <code>width_of_segments?</code> | <code>integer</code> | Width of segments; defaults to 2. |
| <code>straightness_chance?</code> | <code>number</code> | Straightness chance; defaults to 0.6. |
| <code>reserved_terrain_id?</code> | <code>string</code> | Reserved terrain id. |
| <code>reserved_terrain_water_id?</code> | <code>string</code> | Reserved terrain water id. |
| <code>segment_flat_special?</code> | <code>string</code> | Segment flat special. |
| <code>segment_ramp_special?</code> | <code>string</code> | Segment ramp special. |
| <code>segment_road_bridge_special?</code> | <code>string</code> | Segment road bridge special. |
| <code>segment_bridge_special?</code> | <code>string</code> | Segment bridge special. |
| <code>segment_bridge_supports_special?</code> | <code>string</code> | Segment bridge supports special. |
| <code>segment_overpass_special?</code> | <code>string</code> | Segment overpass special. |
| <code>clockwise_slant_special?</code> | <code>string</code> | Clockwise slant special. |
| <code>counterclockwise_slant_special?</code> | <code>string</code> | Counterclockwise slant special. |
| <code>fallback_onramp_special?</code> | <code>string</code> | Fallback onramp special. |
| <code>fallback_bend_special?</code> | <code>string</code> | Fallback bend special. |
| <code>fallback_three_way_intersection_special?</code> | <code>string</code> | Fallback three way intersection special. |
| <code>fallback_four_way_intersection_special?</code> | <code>string</code> | Fallback four way intersection special. |
| <code>fallback_supports?</code> | <code>string</code> | Fallback supports. |
| <code>four_way_intersections?</code> | <code>PlatformWeightedEntry[]</code> | Four way intersections; duplicate ids replace weights. |
| <code>three_way_intersections?</code> | <code>PlatformWeightedEntry[]</code> | Three way intersections; duplicate ids replace weights. |
| <code>bends?</code> | <code>PlatformWeightedEntry[]</code> | Bends; duplicate ids replace weights. |
| <code>road_connections?</code> | <code>PlatformWeightedEntry[]</code> | Road connections; duplicate ids replace weights. |
| <code>interchanges?</code> | <code>PlatformWeightedEntry[]</code> | Interchanges; duplicate ids replace weights. |

### RegionSettingsLakeDefinition

<!-- ccb-lua-class:RegionSettingsLakeDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:5096</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5096)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |

**Methods and Functions (10):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:RegionSettingsLakeDefinition.bed_ter --><code>RegionSettingsLakeDefinition:bed_ter(terrain)</code> | <code>terrain</code>: <code>string</code> | <code>RegionSettingsLakeDefinition</code> — self | none |
| <!-- ccb-lua-function:RegionSettingsLakeDefinition.interior_ter --><code>RegionSettingsLakeDefinition:interior_ter(terrain)</code> | <code>terrain</code>: <code>string</code> | <code>RegionSettingsLakeDefinition</code> — self | none |
| <!-- ccb-lua-function:RegionSettingsLakeDefinition.invert_lakes --><code>RegionSettingsLakeDefinition:invert_lakes(invert)</code> | <code>invert</code>: <code>boolean</code> | <code>RegionSettingsLakeDefinition</code> — self | none |
| <!-- ccb-lua-function:RegionSettingsLakeDefinition.lake_depth --><code>RegionSettingsLakeDefinition:lake_depth(depth)</code> | <code>depth</code>: <code>integer</code> | <code>RegionSettingsLakeDefinition</code> — self | none |
| <!-- ccb-lua-function:RegionSettingsLakeDefinition.lake_size_min --><code>RegionSettingsLakeDefinition:lake_size_min(size)</code> | <code>size</code>: <code>integer</code> | <code>RegionSettingsLakeDefinition</code> — self | none |
| <!-- ccb-lua-function:RegionSettingsLakeDefinition.noise_threshold_lake --><code>RegionSettingsLakeDefinition:noise_threshold_lake(threshold)</code> | <code>threshold</code>: <code>number</code> | <code>RegionSettingsLakeDefinition</code> — self | none |
| <!-- ccb-lua-function:RegionSettingsLakeDefinition.shore_extendable_alias --><code>RegionSettingsLakeDefinition:shore_extendable_alias(options_or_terrain, alias, match_type)</code> | <code>options_or_terrain</code>: <code>RegionSettingsLakeAliasOptions&#124;string</code> — Alias options, or the source overmap terrain for the positional form.<br><code>alias?</code>: <code>string</code> — Required alias terrain when using the positional form.<br><code>match_type?</code>: <code>&#x27;exact&#x27;&#124;&#x27;type&#x27;&#124;&#x27;subtype&#x27;&#124;&#x27;prefix&#x27;&#124;&#x27;contains&#x27;</code> — Optional positional match type; legacy uppercase spellings are accepted. | <code>RegionSettingsLakeDefinition</code> — self | none |
| <!-- ccb-lua-function:RegionSettingsLakeDefinition.shore_extendable_terrain --><code>RegionSettingsLakeDefinition:shore_extendable_terrain(terrain)</code> | <code>terrain</code>: <code>string</code> | <code>RegionSettingsLakeDefinition</code> — self | none |
| <!-- ccb-lua-function:RegionSettingsLakeDefinition.shore_ter --><code>RegionSettingsLakeDefinition:shore_ter(terrain)</code> | <code>terrain</code>: <code>string</code> | <code>RegionSettingsLakeDefinition</code> — self | none |
| <!-- ccb-lua-function:RegionSettingsLakeDefinition.surface_ter --><code>RegionSettingsLakeDefinition:surface_ter(terrain)</code> | <code>terrain</code>: <code>string</code> | <code>RegionSettingsLakeDefinition</code> — self | none |

### RegionSettingsLakeDefinitionOptions

<!-- ccb-lua-class:RegionSettingsLakeDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:5079</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5079)

**Fields (15):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable region settings lake id. |
| <code>noise_threshold_lake?</code> | <code>number</code> | Lake noise threshold; defaults to 0.25. |
| <code>lake_size_min?</code> | <code>integer</code> | Minimum lake size; defaults to 20. |
| <code>lake_depth?</code> | <code>integer</code> | Lake depth; defaults to -5. |
| <code>invert_lakes?</code> | <code>boolean</code> | Whether to invert lakes; defaults to false. |
| <code>surface?</code> | <code>string</code> | Surface terrain id; defaults to "lake_surface". |
| <code>surface_ter?</code> | <code>string</code> | Surface terrain id; alias for surface. |
| <code>shore?</code> | <code>string</code> | Shore terrain id; defaults to "lake_shore". |
| <code>shore_ter?</code> | <code>string</code> | Shore terrain id; alias for shore. |
| <code>interior?</code> | <code>string</code> | Interior terrain id; defaults to "lake_water_cube". |
| <code>interior_ter?</code> | <code>string</code> | Interior terrain id; alias for interior. |
| <code>bed?</code> | <code>string</code> | Bed terrain id; defaults to "lake_bed". |
| <code>bed_ter?</code> | <code>string</code> | Bed terrain id; alias for bed. |
| <code>shore_extendable_overmap_terrain?</code> | <code>string[]</code> | Overmap terrains allowed for shore extension. |
| <code>shore_extendable_overmap_terrain_aliases?</code> | <code>RegionSettingsLakeAliasOptions[]</code> | Overmap terrain aliases. |

### RegionSettingsMapExtrasDefinition

<!-- ccb-lua-class:RegionSettingsMapExtrasDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:5289</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5289)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |

**Methods and Functions (2):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:RegionSettingsMapExtrasDefinition.extra --><code>RegionSettingsMapExtrasDefinition:extra(extra_id)</code> | <code>extra_id</code>: <code>string</code> | <code>RegionSettingsMapExtrasDefinition</code> — self | none |
| <!-- ccb-lua-function:RegionSettingsMapExtrasDefinition.extras --><code>RegionSettingsMapExtrasDefinition:extras(extras)</code> | <code>extras</code>: <code>string[]</code> | <code>RegionSettingsMapExtrasDefinition</code> — self | none |

### RegionSettingsMapExtrasDefinitionOptions

<!-- ccb-lua-class:RegionSettingsMapExtrasDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:5285</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5285)

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable region settings map extras id. |
| <code>extras?</code> | <code>string[]</code> | Map extra collection ids; defaults to {}. |

### RegionSettingsOceanDefinition

<!-- ccb-lua-class:RegionSettingsOceanDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:5153</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5153)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |

**Methods and Functions (8):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:RegionSettingsOceanDefinition.noise_threshold_ocean --><code>RegionSettingsOceanDefinition:noise_threshold_ocean(threshold)</code> | <code>threshold</code>: <code>number</code> | <code>RegionSettingsOceanDefinition</code> — self | none |
| <!-- ccb-lua-function:RegionSettingsOceanDefinition.ocean_depth --><code>RegionSettingsOceanDefinition:ocean_depth(depth)</code> | <code>depth</code>: <code>integer</code> | <code>RegionSettingsOceanDefinition</code> — self | none |
| <!-- ccb-lua-function:RegionSettingsOceanDefinition.ocean_size_min --><code>RegionSettingsOceanDefinition:ocean_size_min(size)</code> | <code>size</code>: <code>integer</code> | <code>RegionSettingsOceanDefinition</code> — self | none |
| <!-- ccb-lua-function:RegionSettingsOceanDefinition.ocean_start_east --><code>RegionSettingsOceanDefinition:ocean_start_east(distance)</code> | <code>distance</code>: <code>integer&#124;nil</code> — Pass nil to clear the optional distance. | <code>RegionSettingsOceanDefinition</code> — self | none |
| <!-- ccb-lua-function:RegionSettingsOceanDefinition.ocean_start_north --><code>RegionSettingsOceanDefinition:ocean_start_north(distance)</code> | <code>distance</code>: <code>integer&#124;nil</code> — Pass nil to clear the optional distance. | <code>RegionSettingsOceanDefinition</code> — self | none |
| <!-- ccb-lua-function:RegionSettingsOceanDefinition.ocean_start_south --><code>RegionSettingsOceanDefinition:ocean_start_south(distance)</code> | <code>distance</code>: <code>integer&#124;nil</code> — Pass nil to clear the optional distance. | <code>RegionSettingsOceanDefinition</code> — self | none |
| <!-- ccb-lua-function:RegionSettingsOceanDefinition.ocean_start_west --><code>RegionSettingsOceanDefinition:ocean_start_west(distance)</code> | <code>distance</code>: <code>integer&#124;nil</code> — Pass nil to clear the optional distance. | <code>RegionSettingsOceanDefinition</code> — self | none |
| <!-- ccb-lua-function:RegionSettingsOceanDefinition.sandy_beach_width --><code>RegionSettingsOceanDefinition:sandy_beach_width(width)</code> | <code>width</code>: <code>integer</code> | <code>RegionSettingsOceanDefinition</code> — self | none |

### RegionSettingsOceanDefinitionOptions

<!-- ccb-lua-class:RegionSettingsOceanDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:5142</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5142)

**Fields (9):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable region settings ocean id. |
| <code>noise_threshold_ocean?</code> | <code>number</code> | Ocean noise threshold; defaults to 0.25. |
| <code>ocean_size_min?</code> | <code>integer</code> | Minimum ocean size; defaults to 100. |
| <code>ocean_depth?</code> | <code>integer</code> | Ocean depth; defaults to -9. |
| <code>ocean_start_north?</code> | <code>integer</code> | Distance to north edge; optional. |
| <code>ocean_start_east?</code> | <code>integer</code> | Distance to east edge; optional. |
| <code>ocean_start_west?</code> | <code>integer</code> | Distance to west edge; optional. |
| <code>ocean_start_south?</code> | <code>integer</code> | Distance to south edge; optional. |
| <code>sandy_beach_width?</code> | <code>integer</code> | Sandy beach width; defaults to 2. |

### RegionSettingsRavineDefinition

<!-- ccb-lua-class:RegionSettingsRavineDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:5054</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5054)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |

**Methods and Functions (4):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:RegionSettingsRavineDefinition.num_ravines --><code>RegionSettingsRavineDefinition:num_ravines(count)</code> | <code>count</code>: <code>integer</code> | <code>RegionSettingsRavineDefinition</code> — self | none |
| <!-- ccb-lua-function:RegionSettingsRavineDefinition.ravine_depth --><code>RegionSettingsRavineDefinition:ravine_depth(depth)</code> | <code>depth</code>: <code>integer</code> | <code>RegionSettingsRavineDefinition</code> — self | none |
| <!-- ccb-lua-function:RegionSettingsRavineDefinition.ravine_range --><code>RegionSettingsRavineDefinition:ravine_range(range)</code> | <code>range</code>: <code>integer</code> | <code>RegionSettingsRavineDefinition</code> — self | none |
| <!-- ccb-lua-function:RegionSettingsRavineDefinition.ravine_width --><code>RegionSettingsRavineDefinition:ravine_width(width)</code> | <code>width</code>: <code>integer</code> | <code>RegionSettingsRavineDefinition</code> — self | none |

### RegionSettingsRavineDefinitionOptions

<!-- ccb-lua-class:RegionSettingsRavineDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:5047</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5047)

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable region settings ravine id. |
| <code>num_ravines?</code> | <code>integer</code> | Number of ravines; defaults to 0. |
| <code>ravine_range?</code> | <code>integer</code> | Ravine range; defaults to 45. |
| <code>ravine_width?</code> | <code>integer</code> | Ravine width; defaults to 1. |
| <code>ravine_depth?</code> | <code>integer</code> | Ravine depth; defaults to -3. |

### RegionSettingsRiverDefinition

<!-- ccb-lua-class:RegionSettingsRiverDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:5245</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5245)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |

**Methods and Functions (5):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:RegionSettingsRiverDefinition.river_branch_chance --><code>RegionSettingsRiverDefinition:river_branch_chance(chance)</code> | <code>chance</code>: <code>number</code> | <code>RegionSettingsRiverDefinition</code> — self | none |
| <!-- ccb-lua-function:RegionSettingsRiverDefinition.river_branch_remerge_chance --><code>RegionSettingsRiverDefinition:river_branch_remerge_chance(chance)</code> | <code>chance</code>: <code>number</code> | <code>RegionSettingsRiverDefinition</code> — self | none |
| <!-- ccb-lua-function:RegionSettingsRiverDefinition.river_branch_scale_decrease --><code>RegionSettingsRiverDefinition:river_branch_scale_decrease(decrease)</code> | <code>decrease</code>: <code>number</code> | <code>RegionSettingsRiverDefinition</code> — self | none |
| <!-- ccb-lua-function:RegionSettingsRiverDefinition.river_frequency --><code>RegionSettingsRiverDefinition:river_frequency(frequency)</code> | <code>frequency</code>: <code>number</code> | <code>RegionSettingsRiverDefinition</code> — self | none |
| <!-- ccb-lua-function:RegionSettingsRiverDefinition.river_scale --><code>RegionSettingsRiverDefinition:river_scale(scale)</code> | <code>scale</code>: <code>integer</code> | <code>RegionSettingsRiverDefinition</code> — self | none |

### RegionSettingsRiverDefinitionOptions

<!-- ccb-lua-class:RegionSettingsRiverDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:5237</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5237)

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable region settings river id. |
| <code>river_scale?</code> | <code>integer</code> | River scale; defaults to 1. |
| <code>river_frequency?</code> | <code>number</code> | River frequency; defaults to 1.5. |
| <code>river_branch_chance?</code> | <code>number</code> | River branch chance; defaults to 64.0. |
| <code>river_branch_remerge_chance?</code> | <code>number</code> | River branch remerge chance; defaults to 4.0. |
| <code>river_branch_scale_decrease?</code> | <code>number</code> | River branch scale decrease; defaults to 1.0. |

### RegionSettingsTerrainFurnitureDefinition

<!-- ccb-lua-class:RegionSettingsTerrainFurnitureDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:5305</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5305)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |

**Methods and Functions (2):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:RegionSettingsTerrainFurnitureDefinition.ter_furn --><code>RegionSettingsTerrainFurnitureDefinition:ter_furn(ter_furn)</code> | <code>ter_furn</code>: <code>string[]</code> | <code>RegionSettingsTerrainFurnitureDefinition</code> — self | none |
| <!-- ccb-lua-function:RegionSettingsTerrainFurnitureDefinition.terrain_furniture --><code>RegionSettingsTerrainFurnitureDefinition:terrain_furniture(tf_id)</code> | <code>tf_id</code>: <code>string</code> | <code>RegionSettingsTerrainFurnitureDefinition</code> — self | none |

### RegionSettingsTerrainFurnitureDefinitionOptions

<!-- ccb-lua-class:RegionSettingsTerrainFurnitureDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:5301</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5301)

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable region settings terrain furniture id. |
| <code>ter_furn?</code> | <code>string[]</code> | Region terrain furniture ids; defaults to {}. |

### RegionTerrainFurnitureDefinition

<!-- ccb-lua-class:RegionTerrainFurnitureDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:5763</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5763)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |

**Methods and Functions (6):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:RegionTerrainFurnitureDefinition.furn_id --><code>RegionTerrainFurnitureDefinition:furn_id(value)</code> | <code>value</code>: <code>string</code> | <code>RegionTerrainFurnitureDefinition</code> — self | none |
| <!-- ccb-lua-function:RegionTerrainFurnitureDefinition.replace_furniture --><code>RegionTerrainFurnitureDefinition:replace_furniture(furniture_id, weight)</code> | <code>furniture_id</code>: <code>string</code> — Furniture id.<br><code>weight</code>: <code>integer</code> — Positive weight. | <code>RegionTerrainFurnitureDefinition</code> — self | none |
| <!-- ccb-lua-function:RegionTerrainFurnitureDefinition.replace_terrain --><code>RegionTerrainFurnitureDefinition:replace_terrain(terrain_id, weight)</code> | <code>terrain_id</code>: <code>string</code> — Terrain id.<br><code>weight</code>: <code>integer</code> — Positive weight. | <code>RegionTerrainFurnitureDefinition</code> — self | none |
| <!-- ccb-lua-function:RegionTerrainFurnitureDefinition.replace_with_furniture --><code>RegionTerrainFurnitureDefinition:replace_with_furniture(furniture_id, weight)</code> | <code>furniture_id</code>: <code>string</code> — Furniture id.<br><code>weight</code>: <code>integer</code> — Positive weight. | <code>RegionTerrainFurnitureDefinition</code> — self | none |
| <!-- ccb-lua-function:RegionTerrainFurnitureDefinition.replace_with_terrain --><code>RegionTerrainFurnitureDefinition:replace_with_terrain(terrain_id, weight)</code> | <code>terrain_id</code>: <code>string</code> — Terrain id.<br><code>weight</code>: <code>integer</code> — Positive weight. | <code>RegionTerrainFurnitureDefinition</code> — self | none |
| <!-- ccb-lua-function:RegionTerrainFurnitureDefinition.ter_id --><code>RegionTerrainFurnitureDefinition:ter_id(value)</code> | <code>value</code>: <code>string</code> | <code>RegionTerrainFurnitureDefinition</code> — self | none |

### RegionTerrainFurnitureDefinitionOptions

<!-- ccb-lua-class:RegionTerrainFurnitureDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:5756</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5756)

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable region terrain furniture id. |
| <code>ter_id?</code> | <code>string</code> | Target terrain id. |
| <code>furn_id?</code> | <code>string</code> | Target furniture id. |
| <code>replace_with_terrain?</code> | <code>PlatformWeightedEntry[]</code> | Replacement terrains; duplicate ids replace weights. |
| <code>replace_with_furniture?</code> | <code>PlatformWeightedEntry[]</code> | Replacement furniture; duplicate ids replace weights. |

### RelicProcgenDefinition

<!-- ccb-lua-class:RelicProcgenDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:7053</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7053)

**Fields (9):**

| Field | Type | Description |
| --- | --- | --- |
| <code>activated_spell</code> | <code>any</code> | none |
| <code>charge</code> | <code>any</code> | none |
| <code>id</code> | <code>any</code> | none |
| <code>item</code> | <code>any</code> | none |
| <code>on_hit_me</code> | <code>any</code> | none |
| <code>on_hit_you</code> | <code>any</code> | none |
| <code>passive_add</code> | <code>any</code> | none |
| <code>passive_multiplier</code> | <code>any</code> | none |
| <code>type</code> | <code>any</code> | none |

### RequirementDefinition

<!-- ccb-lua-class:RequirementDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:2117</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2117)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |

**Methods and Functions (7):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:RequirementDefinition.component --><code>RequirementDefinition:component(item_id, count, requirement)</code> | <code>item_id</code>: <code>string</code><br><code>count</code>: <code>integer</code><br><code>requirement?</code>: <code>boolean</code> — Treat `item_id` as another native Requirement id. | <code>RequirementDefinition</code> — self | none |
| <!-- ccb-lua-function:RequirementDefinition.component_any --><code>RequirementDefinition:component_any(choices)</code> | <code>choices</code>: <code>RequirementAlternative[]</code> — Nonempty dense one-based array. | <code>RequirementDefinition</code> — self | none |
| <!-- ccb-lua-function:RequirementDefinition.quality --><code>RequirementDefinition:quality(quality_id, level, count)</code> | <code>quality_id</code>: <code>string</code><br><code>level</code>: <code>integer</code><br><code>count</code>: <code>integer</code> | <code>RequirementDefinition</code> — self | none |
| <!-- ccb-lua-function:RequirementDefinition.quality_any --><code>RequirementDefinition:quality_any(choices)</code> | <code>choices</code>: <code>RequirementQualityAlternative[]</code> — Nonempty dense one-based array. | <code>RequirementDefinition</code> — self | none |
| <!-- ccb-lua-function:RequirementDefinition.tool --><code>RequirementDefinition:tool(item_id, count, requirement)</code> | <code>item_id</code>: <code>string</code><br><code>count</code>: <code>integer</code> — Positive non-consuming instance count.<br><code>requirement?</code>: <code>boolean</code> — Treat `item_id` as another native Requirement id. | <code>RequirementDefinition</code> — self | none |
| <!-- ccb-lua-function:RequirementDefinition.tool_any --><code>RequirementDefinition:tool_any(choices)</code> | <code>choices</code>: <code>RecipeToolAlternative[]</code> — Nonempty dense one-based array. | <code>RequirementDefinition</code> — self | none |
| <!-- ccb-lua-function:RequirementDefinition.tool_charges --><code>RequirementDefinition:tool_charges(item_id, charges, requirement)</code> | <code>item_id</code>: <code>string</code><br><code>charges</code>: <code>integer</code> — Positive charge count consumed.<br><code>requirement?</code>: <code>boolean</code> — Treat `item_id` as another native Requirement id. | <code>RequirementDefinition</code> — self | none |

### RequirementDefinitionOptions

<!-- ccb-lua-class:RequirementDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:2103</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2103)

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id?</code> | <code>string</code> | Stable reusable requirement id. Omit for an inline builder. |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | Optional player-facing name; plural text is rejected. |

### RotatableSymbolDefinition

<!-- ccb-lua-class:RotatableSymbolDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:3474</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3474)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>key</code> | <code>string</code> | First glyph, used as the stable transaction identity. |

### RotatableSymbolDefinitionOptions

<!-- ccb-lua-class:RotatableSymbolDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:3471</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3471)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>symbols</code> | <code>string[]</code> | Dense array of two or four distinct, single-codepoint glyphs in clockwise order. |

### ScenarioDefinition

<!-- ccb-lua-class:ScenarioDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:2243</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2243)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |

**Methods and Functions (8):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:ScenarioDefinition.allowed_trait --><code>ScenarioDefinition:allowed_trait(trait_id)</code> | <code>trait_id</code>: <code>string</code> — Native trait id allowed for this scenario. | <code>ScenarioDefinition</code> — self | none |
| <!-- ccb-lua-function:ScenarioDefinition.flag --><code>ScenarioDefinition:flag(name)</code> | <code>name</code>: <code>string</code> — Scenario flag name. | <code>ScenarioDefinition</code> — self | none |
| <!-- ccb-lua-function:ScenarioDefinition.forbidden_trait --><code>ScenarioDefinition:forbidden_trait(trait_id)</code> | <code>trait_id</code>: <code>string</code> — Native trait id forbidden by this scenario. | <code>ScenarioDefinition</code> — self | none |
| <!-- ccb-lua-function:ScenarioDefinition.forced_trait --><code>ScenarioDefinition:forced_trait(trait_id)</code> | <code>trait_id</code>: <code>string</code> — Native trait id forced by this scenario. | <code>ScenarioDefinition</code> — self | none |
| <!-- ccb-lua-function:ScenarioDefinition.location --><code>ScenarioDefinition:location(location_id)</code> | <code>location_id</code>: <code>string</code> — Native start-location id. | <code>ScenarioDefinition</code> — self | none |
| <!-- ccb-lua-function:ScenarioDefinition.on_start --><code>ScenarioDefinition:on_start(handler_id)</code> | <code>handler_id</code>: <code>string</code> | <code>ScenarioDefinition</code> — self | none |
| <!-- ccb-lua-function:ScenarioDefinition.profession --><code>ScenarioDefinition:profession(profession_id)</code> | <code>profession_id</code>: <code>string</code> — Native profession id. | <code>ScenarioDefinition</code> — self | none |
| <!-- ccb-lua-function:ScenarioDefinition.requirement --><code>ScenarioDefinition:requirement(achievement_id)</code> | <code>achievement_id</code>: <code>string</code> — Native achievement id required to unlock the scenario. | <code>ScenarioDefinition</code> — self | none |

### ScenarioDefinitionOptions

<!-- ccb-lua-class:ScenarioDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:2215</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2215)

**Fields (24):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Calendar defaults match native JSON scenarios without explicit dates, using SEASON_LENGTH. Game start is at 08:00; the cataclysm begins five calendar days earlier at 00:00. Stable scenario id. |
| <code>inherits?</code> | <code>string</code> | Existing scenario, or a scenario registered earlier in this transaction. Omitted fields inherit. Legacy startup behavior requires an explicit on_start replacement. |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | Scenario display name; also used for female characters unless female_name is supplied. Defaults to id for fresh definitions. |
| <code>female_name?</code> | <code>string&#124;LocalizedText</code> | Female-character display name, including its own translation context. |
| <code>description?</code> | <code>string&#124;LocalizedText</code> | Scenario description; also used for female characters unless female_description is supplied. |
| <code>female_description?</code> | <code>string&#124;LocalizedText</code> | Female-character scenario description. |
| <code>start_name?</code> | <code>string&#124;LocalizedText</code> | Start-location display name. |
| <code>points?</code> | <code>integer</code> | Character-creation point cost; defaults to 0. |
| <code>blacklist?</code> | <code>boolean</code> | Professions are a blacklist instead of a whitelist. |
| <code>extra_professions?</code> | <code>boolean</code> | Professions add to the default set. |
| <code>whitelist_hobbies?</code> | <code>boolean</code> | Use the hobby list as a whitelist. False excludes the listed hobbies. Omitted values inherit or default to true. |
| <code>reveal_locale?</code> | <code>boolean</code> | Whether the start locale is revealed; defaults to true. |
| <code>hard_requirement?</code> | <code>boolean</code> | Whether the unlock requirement applies with metaprogression disabled. |
| <code>distance_initial_visibility?</code> | <code>integer</code> | Initial overmap visibility distance. |
| <code>map_extra?</code> | <code>string</code> | Native map-extra id applied at game start; empty string clears an inherited value. |
| <code>requirement?</code> | <code>string</code> | Unlock achievement id; empty string clears an inherited requirement. |
| <code>on_start?</code> | <code>string</code> | Registered character-start handler; empty string removes an inherited handler. |
| <code>locations?</code> | <code>string[]</code> | Starting-location ids. Arrays replace inherited lists, including an explicit empty array; a scenario must retain at least one location. |
| <code>professions?</code> | <code>string[]</code> | Profession ids replacing the inherited list. |
| <code>hobbies?</code> | <code>string[]</code> | Hobby ids replacing the inherited list. An explicit empty array clears the list. |
| <code>allowed_traits?</code> | <code>string[]</code> | Selectable trait ids replacing the inherited set. |
| <code>forced_traits?</code> | <code>string[]</code> | Forced trait ids replacing the inherited set. |
| <code>forbidden_traits?</code> | <code>string[]</code> | Forbidden trait ids replacing the inherited set. |
| <code>flags?</code> | <code>string[]</code> | Native scenario flags replacing the inherited set. |

### ScentTypeDefinition

<!-- ccb-lua-class:ScentTypeDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:2185</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2185)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |

**Methods and Functions (1):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:ScentTypeDefinition.receptive_species --><code>ScentTypeDefinition:receptive_species(species_id)</code> | <code>species_id</code>: <code>string</code> — Native monster-species id that can perceive this scent. | <code>ScentTypeDefinition</code> — self | none |

### ScentTypeDefinitionOptions

<!-- ccb-lua-class:ScentTypeDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:2182</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2182)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable scent-type id. |

### ScoreDefinition

<!-- ccb-lua-class:ScoreDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:4044</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4044)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |

### ScoreDefinitionOptions

<!-- ccb-lua-class:ScoreDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:4039</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4039)

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable score id. |
| <code>statistic</code> | <code>string</code> | Native event-statistic id whose value is displayed. |
| <code>description?</code> | <code>string&#124;LocalizedText</code> | Optional format string receiving the statistic value; plural text is rejected. |

### ShopkeeperDefinition

<!-- ccb-lua-class:ShopkeeperDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:4960</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4960)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |

**Methods and Functions (1):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:ShopkeeperDefinition.entry --><code>ShopkeeperDefinition:entry(item, category, item_group, message, rate, condition_handler)</code> | <code>item</code>: <code>string</code> — Item id matched by this entry.<br><code>category</code>: <code>string</code> — Item-category id matched by this entry.<br><code>item_group</code>: <code>string</code> — Item-group id matched by this entry.<br><code>message</code>: <code>string&#124;LocalizedText</code> — Message shown when the entry matches.<br><code>rate?</code>: <code>integer</code> — Optional consumption rate override for ShopkeeperConsumptionRates entries.<br><code>condition_handler?</code>: <code>string</code> — Optional predicate receiving CcbNpcShopConditionContext. | <code>ShopkeeperDefinition</code> — self | none |

### ShopkeeperDefinitionOptions

<!-- ccb-lua-class:ShopkeeperDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:4949</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4949)

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable shopkeeper rule id. |
| <code>message?</code> | <code>string&#124;LocalizedText</code> | Override message shown when entries match. |
| <code>default_rate?</code> | <code>integer</code> | Default consumption rate. |
| <code>junk_threshold_cents?</code> | <code>integer</code> | Minimum item value in cents before a shopkeeper treats it as junk; defaults to 1. |
| <code>predicate?</code> | <code>string</code> | Named boolean handler for a dynamic whitelist; receives a detached ShopkeeperWhitelistPayload. |

### SkillDefinition

<!-- ccb-lua-class:SkillDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:6154</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6154)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |

**Methods and Functions (8):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:SkillDefinition.attack_time --><code>SkillDefinition:attack_time(minimum, base, reduction_per_level)</code> | <code>minimum</code>: <code>integer</code> — Non-negative absolute minimum attack time.<br><code>base</code>: <code>integer</code> — Base attack time, no lower than minimum.<br><code>reduction_per_level</code>: <code>integer</code> — Non-negative reduction per level. | <code>SkillDefinition</code> — self | none |
| <!-- ccb-lua-function:SkillDefinition.companion_practice --><code>SkillDefinition:companion_practice(practice_id, weight)</code> | <code>practice_id</code>: <code>string</code> — Companion-practice category.<br><code>weight</code>: <code>integer</code> — Native weighting value. | <code>SkillDefinition</code> — self | none |
| <!-- ccb-lua-function:SkillDefinition.companion_rank_factors --><code>SkillDefinition:companion_rank_factors(combat, survival, industry)</code> | <code>combat</code>: <code>integer</code><br><code>survival</code>: <code>integer</code><br><code>industry</code>: <code>integer</code> | <code>SkillDefinition</code> — self | none |
| <!-- ccb-lua-function:SkillDefinition.level_description --><code>SkillDefinition:level_description(level, theory, practice)</code> | <code>level</code>: <code>integer</code> — Level from zero through the native skill maximum.<br><code>theory</code>: <code>string&#124;LocalizedText</code> — Theory-level description; plural text is rejected.<br><code>practice?</code>: <code>string&#124;LocalizedText</code> — Practical-level description; plural text is rejected. Omitted means theory-only, | <code>SkillDefinition</code> — self | matching the legacy independent theory/practice maps. |
| <!-- ccb-lua-function:SkillDefinition.level_description_practice --><code>SkillDefinition:level_description_practice(level, practice)</code> | <code>level</code>: <code>integer</code> — Level from zero through the native skill maximum.<br><code>practice</code>: <code>string&#124;LocalizedText</code> — Practical-level description for a practice-only level; plural text is rejected. | <code>SkillDefinition</code> — self | none |
| <!-- ccb-lua-function:SkillDefinition.requires_all_trait --><code>SkillDefinition:requires_all_trait(trait_id)</code> | <code>trait_id</code>: <code>string</code> — Trait that must be present. | <code>SkillDefinition</code> — self | none |
| <!-- ccb-lua-function:SkillDefinition.requires_any_trait --><code>SkillDefinition:requires_any_trait(trait_id)</code> | <code>trait_id</code>: <code>string</code> — One alternative trait that permits use. | <code>SkillDefinition</code> — self | none |
| <!-- ccb-lua-function:SkillDefinition.tag --><code>SkillDefinition:tag(tag)</code> | <code>tag</code>: <code>string</code> — Native skill tag such as `combat_skill` or `contextual_skill`. | <code>SkillDefinition</code> — self | none |

### SkillDefinitionOptions

<!-- ccb-lua-class:SkillDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:6144</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6144)

**Fields (8):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable skill id. |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | Display name; defaults to id. Plural text is rejected. |
| <code>description</code> | <code>string&#124;LocalizedText</code> | Player-facing description; plural text is rejected. |
| <code>display_category?</code> | <code>string</code> | SkillDisplay id; defaults to `none`. |
| <code>sort_rank?</code> | <code>integer</code> | Native display ordering rank. |
| <code>teachable?</code> | <code>boolean</code> | Whether NPCs may teach the skill. |
| <code>obsolete?</code> | <code>boolean</code> | Whether the skill is retained only for compatibility. |
| <code>consumes_focus?</code> | <code>boolean</code> | Whether training consumes focus. |

### SkillDisplayDefinition

<!-- ccb-lua-class:SkillDisplayDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:6140</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6140)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |

### SkillDisplayDefinitionOptions

<!-- ccb-lua-class:SkillDisplayDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:6136</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6136)

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable skill display-category id. |
| <code>label?</code> | <code>string&#124;LocalizedText</code> | Player-facing category label; defaults to id. Plural text is rejected. |

### SnippetCategoryDefinition

<!-- ccb-lua-class:SnippetCategoryDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:4187</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4187)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |

**Methods and Functions (2):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:SnippetCategoryDefinition.entry --><code>SnippetCategoryDefinition:entry(options)</code> | <code>options</code>: <code>SnippetEntryOptions</code> | <code>SnippetCategoryDefinition</code> — self | none |
| <!-- ccb-lua-function:SnippetCategoryDefinition.text --><code>SnippetCategoryDefinition:text(text, weight)</code> | <code>text</code>: <code>string&#124;LocalizedText</code> — Player-facing anonymous snippet text. An explicit empty string participates in selection; plural text is rejected.<br><code>weight?</code>: <code>integer</code> — Positive selection weight; defaults to 1. | <code>SnippetCategoryDefinition</code> — self | none |

### SnippetCategoryDefinitionOptions

<!-- ccb-lua-class:SnippetCategoryDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:4171</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4171)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable category/tag, including angle brackets when used by recursive expansion. |

### SoundEffectDefinition

<!-- ccb-lua-class:SoundEffectDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:4221</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4221)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |

**Methods and Functions (1):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:SoundEffectDefinition.file --><code>SoundEffectDefinition:file(relative_file)</code> | <code>relative_file</code>: <code>string</code> — Sound file relative to the active soundpack; absolute and parent-traversing paths are rejected. | <code>SoundEffectDefinition</code> — self | none |

### SoundEffectDefinitionOptions

<!-- ccb-lua-class:SoundEffectDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:4213</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4213)

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable ambient sound id. |
| <code>variant?</code> | <code>string</code> | Sound variant id; defaults to `default`. |
| <code>season?</code> | <code>string</code> | Season filter id; empty means every season. |
| <code>is_indoors?</code> | <code>boolean</code> | Indoor filter; omitted means both indoor and outdoor. |
| <code>is_night?</code> | <code>boolean</code> | Night filter; omitted means both day and night. |
| <code>volume?</code> | <code>integer</code> | Native volume from 0 through 128; defaults to 100. |

### SoundEffectPreloadDefinitionOptions

<!-- ccb-lua-class:SoundEffectPreloadDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:4229</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4229)

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable ambient sound id to preload. |
| <code>variant?</code> | <code>string</code> | Sound variant id; defaults to `default`. |
| <code>season?</code> | <code>string</code> | Season filter id; empty means every season. |
| <code>is_indoors?</code> | <code>boolean</code> | Indoor filter; omitted means both indoor and outdoor. |
| <code>is_night?</code> | <code>boolean</code> | Night filter; omitted means both day and night. |

### SpeciesDefinition

<!-- ccb-lua-class:SpeciesDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:3302</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3302)

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |
| <code>description</code> | <code>fun(self:SpeciesDefinition, text:string&#124;LocalizedText):SpeciesDefinition</code> | none |
| <code>footsteps</code> | <code>fun(self:SpeciesDefinition, text:string&#124;LocalizedText):SpeciesDefinition</code> | none |

**Methods and Functions (4):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:SpeciesDefinition.anger --><code>SpeciesDefinition:anger(trigger)</code> | <code>trigger</code>: <code>&#x27;STALK&#x27;&#124;&#x27;PLAYER_WEAK&#x27;&#124;&#x27;PLAYER_CLOSE&#x27;&#124;&#x27;HOSTILE_SEEN&#x27;&#124;&#x27;HURT&#x27;&#124;&#x27;FIRE&#x27;&#124;&#x27;FRIEND_DIED&#x27;&#124;&#x27;FRIEND_ATTACKED&#x27;&#124;&#x27;SOUND&#x27;&#124;&#x27;PLAYER_NEAR_BABY&#x27;&#124;&#x27;MATING_SEASON&#x27;&#124;&#x27;BRIGHT_LIGHT&#x27;</code> | <code>SpeciesDefinition</code> — self | none |
| <!-- ccb-lua-function:SpeciesDefinition.fear --><code>SpeciesDefinition:fear(trigger)</code> | <code>trigger</code>: <code>&#x27;STALK&#x27;&#124;&#x27;PLAYER_WEAK&#x27;&#124;&#x27;PLAYER_CLOSE&#x27;&#124;&#x27;HOSTILE_SEEN&#x27;&#124;&#x27;HURT&#x27;&#124;&#x27;FIRE&#x27;&#124;&#x27;FRIEND_DIED&#x27;&#124;&#x27;FRIEND_ATTACKED&#x27;&#124;&#x27;SOUND&#x27;&#124;&#x27;PLAYER_NEAR_BABY&#x27;&#124;&#x27;MATING_SEASON&#x27;&#124;&#x27;BRIGHT_LIGHT&#x27;</code> | <code>SpeciesDefinition</code> — self | none |
| <!-- ccb-lua-function:SpeciesDefinition.flag --><code>SpeciesDefinition:flag(flag_id)</code> | <code>flag_id</code>: <code>string</code> — Native MonsterFlag id inherited by every monster in the species. | <code>SpeciesDefinition</code> — self | none |
| <!-- ccb-lua-function:SpeciesDefinition.placate --><code>SpeciesDefinition:placate(trigger)</code> | <code>trigger</code>: <code>&#x27;STALK&#x27;&#124;&#x27;PLAYER_WEAK&#x27;&#124;&#x27;PLAYER_CLOSE&#x27;&#124;&#x27;HOSTILE_SEEN&#x27;&#124;&#x27;HURT&#x27;&#124;&#x27;FIRE&#x27;&#124;&#x27;FRIEND_DIED&#x27;&#124;&#x27;FRIEND_ATTACKED&#x27;&#124;&#x27;SOUND&#x27;&#124;&#x27;PLAYER_NEAR_BABY&#x27;&#124;&#x27;MATING_SEASON&#x27;&#124;&#x27;BRIGHT_LIGHT&#x27;</code> | <code>SpeciesDefinition</code> — self | none |

### SpeciesDefinitionOptions

<!-- ccb-lua-class:SpeciesDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:3296</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3296)

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable monster-species id. |
| <code>description?</code> | <code>string&#124;LocalizedText</code> | Player-facing species description. |
| <code>footsteps?</code> | <code>string&#124;LocalizedText</code> | Player-facing footstep description; defaults to `footsteps.`. |
| <code>bleeds?</code> | <code>string</code> | Native field-type id produced by bleeding; defaults to `fd_null`. |

### SpeechPoolDefinition

<!-- ccb-lua-class:SpeechPoolDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:4072</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4072)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |

**Methods and Functions (1):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:SpeechPoolDefinition.line --><code>SpeechPoolDefinition:line(sound, volume)</code> | <code>sound</code>: <code>string&#124;LocalizedText</code> — Player-facing speech text or sound description; plural text is rejected.<br><code>volume</code>: <code>integer</code> — Signed native sound volume. | <code>SpeechPoolDefinition</code> — self | none |

### SpeechPoolDefinitionOptions

<!-- ccb-lua-class:SpeechPoolDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:4069</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4069)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable speaker or speech-pool label. |

### SpeedDescriptionDefinition

<!-- ccb-lua-class:SpeedDescriptionDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:2352</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2352)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |

**Methods and Functions (1):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:SpeedDescriptionDefinition.value --><code>SpeedDescriptionDefinition:value(threshold, descriptions)</code> | <code>threshold</code>: <code>number</code> — Finite non-negative relative-speed threshold.<br><code>descriptions</code>: <code>string[]</code> — Dense non-empty list of alternative player-facing descriptions. | <code>SpeedDescriptionDefinition</code> — self | none |

### SpeedDescriptionDefinitionOptions

<!-- ccb-lua-class:SpeedDescriptionDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:2349</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2349)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable speed-description id. |

### SpellDefinition

<!-- ccb-lua-class:SpellDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:7064</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7064)

**Fields (17):**

| Field | Type | Description |
| --- | --- | --- |
| <code>bodypart</code> | <code>any</code> | none |
| <code>caster_when</code> | <code>fun(self:SpellDefinition, handler:string, failure_message:string&#124;LocalizedText):SpellDefinition</code> | none |
| <code>dynamic_stat</code> | <code>any</code> | none |
| <code>extra_spell</code> | <code>fun(self:SpellDefinition, options:CcbFakeSpellOptions):SpellDefinition</code> | none |
| <code>flag</code> | <code>any</code> | none |
| <code>id</code> | <code>any</code> | none |
| <code>ignore_species</code> | <code>any</code> | none |
| <code>learn_spell</code> | <code>any</code> | none |
| <code>lua_effect</code> | <code>any</code> | none |
| <code>lua_impact</code> | <code>fun(self:SpellDefinition, handler:string):SpellDefinition</code> | Run the handler for each tile accepted by the native spell area. The payload includes the live caster, the bubble position and an optional target_creature. |
| <code>progression</code> | <code>fun(self:SpellDefinition, level_handler:string, experience_handler:string):SpellDefinition</code> | Named handlers overriding level-for-experience and experience-for-level progression. |
| <code>stat</code> | <code>any</code> | none |
| <code>stat_range</code> | <code>any</code> | none |
| <code>target</code> | <code>any</code> | none |
| <code>target_monster</code> | <code>any</code> | none |
| <code>target_species</code> | <code>any</code> | none |
| <code>target_when</code> | <code>fun(self:SpellDefinition, handler:string, failure_message:string&#124;LocalizedText):SpellDefinition</code> | none |

### SpellDefinitionOptions

<!-- ccb-lua-class:SpellDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:7526</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7526)

**Fields (9):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |
| <code>name</code> | <code>string&#124;LocalizedText</code> | none |
| <code>description</code> | <code>string&#124;LocalizedText</code> | none |
| <code>skill?</code> | <code>string</code> | Native casting skill. Defaults to spellcraft, which is accepted in worlds without that skill. |
| <code>message?</code> | <code>string&#124;LocalizedText</code> | Casting message. An explicit empty string suppresses it. |
| <code>sound_description?</code> | <code>string&#124;LocalizedText</code> | none |
| <code>caster_condition_fail_message?</code> | <code>string&#124;LocalizedText</code> | none |
| <code>target_condition_fail_message?</code> | <code>string&#124;LocalizedText</code> | none |
| <code>[string]</code> | <code>any</code> | none |

### StartLocationDefinition

<!-- ccb-lua-class:StartLocationDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:3852</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3852)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |

**Methods and Functions (5):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:StartLocationDefinition.city_distance --><code>StartLocationDefinition:city_distance(minimum, maximum)</code> | <code>minimum</code>: <code>integer</code> — Non-negative minimum distance from a city edge.<br><code>maximum</code>: <code>integer</code> — Maximum distance no smaller than minimum. | <code>StartLocationDefinition</code> — self | none |
| <!-- ccb-lua-function:StartLocationDefinition.city_size --><code>StartLocationDefinition:city_size(minimum, maximum)</code> | <code>minimum</code>: <code>integer</code> — Non-negative minimum city size.<br><code>maximum</code>: <code>integer</code> — Maximum city size no smaller than minimum. | <code>StartLocationDefinition</code> — self | none |
| <!-- ccb-lua-function:StartLocationDefinition.flag --><code>StartLocationDefinition:flag(flag_id)</code> | <code>flag_id</code>: <code>string</code> — Native start-placement flag. | <code>StartLocationDefinition</code> — self | none |
| <!-- ccb-lua-function:StartLocationDefinition.terrain --><code>StartLocationDefinition:terrain(terrain_id, options)</code> | <code>terrain_id</code>: <code>string</code> — Native overmap terrain or type selector.<br><code>options?</code>: <code>StartLocationTerrainOptions</code> | <code>StartLocationDefinition</code> — self | none |
| <!-- ccb-lua-function:StartLocationDefinition.z_levels --><code>StartLocationDefinition:z_levels(minimum, maximum)</code> | <code>minimum</code>: <code>integer</code> — Minimum native overmap z level.<br><code>maximum</code>: <code>integer</code> — Maximum native overmap z level. | <code>StartLocationDefinition</code> — self | none |

### StartLocationDefinitionOptions

<!-- ccb-lua-class:StartLocationDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:3844</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3844)

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable start-location id. |
| <code>name</code> | <code>string&#124;LocalizedText</code> | Player-facing location name. Plain strings remain literal; content.text retains native translation. |

### StaticMapgenDefinitionOptions

<!-- ccb-lua-class:StaticMapgenDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:11493</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L11493)

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>kind</code> | <code>&#x27;overmap&#x27;&#124;&#x27;nested&#x27;&#124;&#x27;update&#x27;</code> | Selects the native mapgen registry. |
| <code>id</code> | <code>string&#124;string[]&#124;string[][]</code> | Single ID, or for overmap mapgen a shared-generator list or a grid in row-major order. |
| <code>layout</code> | <code>StaticOvermapMapgenLayout</code> | none |
| <code>weight?</code> | <code>integer&#124;StaticMapgenGlobalWeight</code> | Native selection weight or global variable override for overmap and nested variants. |

### StaticWidgetConditions

<!-- ccb-lua-class:StaticWidgetConditions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:8539</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L8539)

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>compare</code> | <code>fun(reading:WidgetReading, operator:&quot;==&quot;&#124;&quot;!=&quot;&#124;&quot;&gt;&quot;&#124;&quot;&gt;=&quot;&#124;&quot;&lt;&quot;&#124;&quot;&lt;=&quot;, threshold:number, argument?:string):StaticDialoguePredicate</code> | Item radiation takes a flag, vitamins, spells and effects take an ID, and variables take a key. Body-part readings use the displayed body part. |
| <code>test</code> | <code>fun(state:WidgetState, argument?:string):StaticDialoguePredicate</code> | Direction, movement, equipment and terrain checks take their direction, ID or flag. |

### SubBodyPartDefinition

<!-- ccb-lua-class:SubBodyPartDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:2879</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2879)

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |
| <code>name</code> | <code>fun(self:SubBodyPartDefinition, text:string&#124;LocalizedText):SubBodyPartDefinition</code> | none |
| <code>plural_name</code> | <code>fun(self:SubBodyPartDefinition, text:string&#124;LocalizedText):SubBodyPartDefinition</code> | none |

**Methods and Functions (2):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:SubBodyPartDefinition.location_under --><code>SubBodyPartDefinition:location_under(sub_body_part_id)</code> | <code>sub_body_part_id</code>: <code>string</code> — Existing or same-transaction lower location. | <code>SubBodyPartDefinition</code> — self | none |
| <!-- ccb-lua-function:SubBodyPartDefinition.unarmed_damage --><code>SubBodyPartDefinition:unarmed_damage(damage_type, amount)</code> | <code>damage_type</code>: <code>string</code><br><code>amount</code>: <code>number</code> | <code>SubBodyPartDefinition</code> — self | none |

### SubBodyPartDefinitionOptions

<!-- ccb-lua-class:SubBodyPartDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:2867</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2867)

**Fields (10):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable native sub-body-part id. |
| <code>name</code> | <code>string&#124;LocalizedText</code> | Player-facing singular name. |
| <code>plural_name?</code> | <code>string&#124;LocalizedText</code> | Pair/plural name; defaults to name. |
| <code>parent</code> | <code>string</code> | Existing or same-transaction BodyPart id. |
| <code>opposite?</code> | <code>string</code> | Existing or same-transaction SubBodyPart id; defaults to self. |
| <code>side?</code> | <code>&#x27;left&#x27;&#124;&#x27;right&#x27;&#124;&#x27;both&#x27;</code> | none |
| <code>secondary?</code> | <code>boolean</code> | none |
| <code>maximum_coverage?</code> | <code>integer</code> | Positive percentage no greater than 100. |
| <code>similar_body_part?</code> | <code>string</code> | Existing or same-transaction SubBodyPart id used for armor coverage. |
| <code>locations_under?</code> | <code>string[]</code> | Lower locations in order; defaults to this part. |

### TechniqueDefinition

<!-- ccb-lua-class:TechniqueDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:4404</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4404)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |

**Methods and Functions (12):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:TechniqueDefinition.accuracy_bonus --><code>TechniqueDefinition:accuracy_bonus(bonus)</code> | <code>bonus</code>: <code>number</code> — Finite accuracy adjustment in [-20, 20]. | <code>TechniqueDefinition</code> — self | none |
| <!-- ccb-lua-function:TechniqueDefinition.active_when --><code>TechniqueDefinition:active_when(handler_id)</code> | <code>handler_id</code>: <code>string</code> — Named Lua handler that receives a CcbTechniqueConditionPayload and returns one boolean. | <code>TechniqueDefinition</code> — self | none |
| <!-- ccb-lua-function:TechniqueDefinition.attack_vector --><code>TechniqueDefinition:attack_vector(attack_vector_id)</code> | <code>attack_vector_id</code>: <code>string</code> — Native attack-vector id. | <code>TechniqueDefinition</code> — self | none |
| <!-- ccb-lua-function:TechniqueDefinition.charge_damage --><code>TechniqueDefinition:charge_damage(handler_id)</code> | <code>handler_id</code>: <code>string</code> — Named handler receiving CcbMountedChargeDamagePayload and returning one finite number. Invoked before the native mounted-charge melee attack, only after movement with positive mount speed. Other attacks do not invoke it. | <code>TechniqueDefinition</code> — self | none |
| <!-- ccb-lua-function:TechniqueDefinition.cooldown_duration --><code>TechniqueDefinition:cooldown_duration(handler_id)</code> | <code>handler_id</code>: <code>string</code> | <code>TechniqueDefinition</code> | none |
| <!-- ccb-lua-function:TechniqueDefinition.damage_multiplier --><code>TechniqueDefinition:damage_multiplier(damage_type, multiplier)</code> | <code>damage_type</code>: <code>string</code> — Native damage type id.<br><code>multiplier</code>: <code>number</code> — Finite value in (0, 10]; replaces the previous multiplier for this damage type. | <code>TechniqueDefinition</code> — self | none |
| <!-- ccb-lua-function:TechniqueDefinition.flag --><code>TechniqueDefinition:flag(flag_id)</code> | <code>flag_id</code>: <code>string</code> — Native technique flag id. | <code>TechniqueDefinition</code> — self | none |
| <!-- ccb-lua-function:TechniqueDefinition.move_cost_multiplier --><code>TechniqueDefinition:move_cost_multiplier(multiplier)</code> | <code>multiplier</code>: <code>number</code> — Finite value in (0, 10]. | <code>TechniqueDefinition</code> — self | none |
| <!-- ccb-lua-function:TechniqueDefinition.on_apply --><code>TechniqueDefinition:on_apply(handler_id)</code> | <code>handler_id</code>: <code>string</code> — Named handler receiving CcbTechniqueApplicationContext. | <code>TechniqueDefinition</code> — self | none |
| <!-- ccb-lua-function:TechniqueDefinition.requires_skill --><code>TechniqueDefinition:requires_skill(skill_id, level)</code> | <code>skill_id</code>: <code>string</code> — Native skill id.<br><code>level</code>: <code>integer</code> — Non-negative minimum skill level. | <code>TechniqueDefinition</code> — self | none |
| <!-- ccb-lua-function:TechniqueDefinition.style --><code>TechniqueDefinition:style(style_id)</code> | <code>style_id</code>: <code>string</code> — Existing or locally staged martial-art style. Appends this technique without replacing style buffs or requirements; rolls back with the content transaction. | <code>TechniqueDefinition</code> — self | none |
| <!-- ccb-lua-function:TechniqueDefinition.weapon_category --><code>TechniqueDefinition:weapon_category(category_id)</code> | <code>category_id</code>: <code>string</code> — Native weapon category; multiple categories are alternatives. | <code>TechniqueDefinition</code> — self | none |

### TechniqueDefinitionOptions

<!-- ccb-lua-class:TechniqueDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:4269</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4269)

**Fields (44):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable technique id. |
| <code>name</code> | <code>string&#124;LocalizedText</code> | Player-facing technique name; plural text is rejected. |
| <code>description?</code> | <code>string&#124;LocalizedText</code> | Technique description; plural text is rejected. |
| <code>avatar_message?</code> | <code>string&#124;LocalizedText</code> | Message shown to the avatar on use; plural text is rejected. |
| <code>npc_message?</code> | <code>string&#124;LocalizedText</code> | Message shown to NPC observers on use; plural text is rejected. |
| <code>crit_tec?</code> | <code>boolean</code> | Automatic critical-only technique; incompatible with manual_activation. |
| <code>crit_ok?</code> | <code>boolean</code> | Usable on critical hits. |
| <code>wall_adjacent?</code> | <code>boolean</code> | Only works near a wall. |
| <code>reach_tec?</code> | <code>boolean</code> | Only usable during reach attacks. |
| <code>reach_ok?</code> | <code>boolean</code> | Usable during reach attacks. |
| <code>needs_ammo?</code> | <code>boolean</code> | Only works while the weapon is loaded. |
| <code>defensive?</code> | <code>boolean</code> | Defensive technique. |
| <code>disarms?</code> | <code>boolean</code> | Disarms the target. |
| <code>take_weapon?</code> | <code>boolean</code> | Disarms and equips the weapon when hands are free. |
| <code>side_switch?</code> | <code>boolean</code> | Moves the target behind the user. |
| <code>dummy?</code> | <code>boolean</code> | Placeholder technique. |
| <code>dodge_counter?</code> | <code>boolean</code> | Counter activated on a dodge. |
| <code>block_counter?</code> | <code>boolean</code> | Counter activated on a block. |
| <code>miss_recovery?</code> | <code>boolean</code> | Halves the move cost of a miss. |
| <code>grab_break?</code> | <code>boolean</code> | Allows grab breaks. |
| <code>weighting?</code> | <code>integer</code> | Non-negative usage frequency weight; defaults to 1. |
| <code>repeat_min?</code> | <code>integer</code> | Minimum repeats; defaults to 1. |
| <code>repeat_max?</code> | <code>integer</code> | Maximum repeats; defaults to 1. |
| <code>down_dur?</code> | <code>integer</code> | Non-negative knockdown duration. |
| <code>stun_dur?</code> | <code>integer</code> | Non-negative stun duration. |
| <code>knockback_dist?</code> | <code>integer</code> | Non-negative knockback distance. |
| <code>knockback_spread?</code> | <code>number</code> | Non-negative knockback randomness. |
| <code>knockback_follow?</code> | <code>boolean</code> | Follow a knocked-back target. |
| <code>aoe?</code> | <code>string</code> | Native area-of-effect shape id; empty means single target. |
| <code>unarmed_allowed?</code> | <code>boolean</code> | Whether unarmed characters may use it. |
| <code>melee_allowed?</code> | <code>boolean</code> | Whether armed characters may use it. |
| <code>strictly_unarmed?</code> | <code>boolean</code> | Ignore force-unarmed styles. |
| <code>manual_activation?</code> | <code>boolean</code> | Restrict activation to the active technique menu. Offensive non-counter, non-critical-only techniques are selectable by default. |
| <code>active_when?</code> | <code>string</code> | Named Lua handler that decides whether the technique is available. |
| <code>cooldown_seconds?</code> | <code>number</code> | Base manual-activation cooldown, 0..86400 game seconds; defaults to zero and rounds up to whole seconds. |
| <code>cooldown_duration?</code> | <code>string</code> | Named handler receiving CcbTechniqueCooldownPayload; called only for an attempted execution, never to draw UI. Invalid results fall back to the base cooldown. |
| <code>charge_damage?</code> | <code>string</code> | Named mounted-charge damage handler receiving CcbMountedChargeDamagePayload and returning one finite multiplier. Native code clamps it to 1..max_multiplier; unavailable or invalid callbacks use the native speed-based formula. |
| <code>cooldown_turns?</code> | <code>integer</code> | Game-turn cooldown from zero through one day; defaults to zero. cooldown_seconds takes effect when this value is zero. A positive value requires manual_activation. |
| <code>grapple_action?</code> | <code>&#x27;hold&#x27;&#124;&#x27;drag&#x27;&#124;&#x27;throw&#x27;</code> | Requires manual activation, strictly_unarmed, no reach, and positive grapple parameters. |
| <code>grapple_power?</code> | <code>integer</code> | Positive grappling leverage percentage; defaults to 100. |
| <code>grapple_stamina?</code> | <code>integer</code> | Positive base stamina requirement. |
| <code>grapple_cooldown_turns?</code> | <code>integer</code> | Positive shared action cooldown in game turns. |
| <code>grapple_plan?</code> | <code>string</code> | Registered handler receiving CcbTechniqueGrapplePayload and returning CcbTechniqueGrapplePlan. Errors reject execution without native fallback. |
| <code>position_plan?</code> | <code>string</code> | Registered CcbTechniquePositionPayload -> CcbTechniquePositionPlan handler. Requires manual activation; incompatible with grapple_plan, on_apply and creature-only effects. Targets clear visible adjacent positions, not creatures or vehicles. |

### TerrainDefinition

<!-- ccb-lua-class:TerrainDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:4688</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4688)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |

**Methods and Functions (2):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:TerrainDefinition.flag --><code>TerrainDefinition:flag(flag_id)</code> | <code>flag_id</code>: <code>string</code> — Native terrain flag id. | <code>TerrainDefinition</code> — self | none |
| <!-- ccb-lua-function:TerrainDefinition.on_examine --><code>TerrainDefinition:on_examine(handler_id)</code> | <code>handler_id</code>: <code>string</code> | <code>TerrainDefinition</code> — self | none |

### TerrainDefinitionOptions

<!-- ccb-lua-class:TerrainDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:4660</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4660)

**Fields (26):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable terrain id. |
| <code>copy_from?</code> | <code>string</code> | Concrete terrain or native abstract to inherit. An earlier Lua terrain may also be inherited. |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | Player-facing terrain name. Required without copy_from. |
| <code>description?</code> | <code>string&#124;LocalizedText</code> | Terrain description. |
| <code>color?</code> | <code>string</code> | Native color name. Required without copy_from. |
| <code>color_grading_mask?</code> | <code>CcbMapColorGradingMask</code> | Type-level sprite recoloring; omitted or nil means no grading in this complete definition. |
| <code>symbol?</code> | <code>string</code> | Single map symbol character. Required without copy_from. |
| <code>looks_like?</code> | <code>string</code> | Native tileset fallback id; defaults to the parent id when inherited. |
| <code>move_cost?</code> | <code>integer</code> | Non-negative move cost modifier. |
| <code>coverage?</code> | <code>integer</code> | Native signed-int concealment coverage. |
| <code>light_emitted?</code> | <code>integer</code> | Non-negative light emitted. |
| <code>light_color?</code> | <code>integer[]</code> | Three RGB channels from 0 through 255. |
| <code>comfort?</code> | <code>integer</code> | Non-negative sleeping comfort. |
| <code>max_volume_ml?</code> | <code>integer</code> | Non-negative tile storage volume in milliliters. Fresh terrain defaults to DEFAULT_TILE_VOLUME. |
| <code>heat_radiation?</code> | <code>integer</code> | Non-negative heat radiated. |
| <code>transparent?</code> | <code>boolean</code> | Whether sight passes through. |
| <code>connect_groups?</code> | <code>string[]</code> | Replaces inherited groups that other terrain can connect to. |
| <code>connects_to?</code> | <code>string[]</code> | Replaces inherited target groups this terrain connects to. |
| <code>bash?</code> | <code>TerrainBashOptions</code> | Replaces the inherited bash behavior. |
| <code>shoot?</code> | <code>TerrainShootOptions</code> | Replaces the inherited projectile resistance. |
| <code>open?</code> | <code>string</code> | Terrain id to transform into when opened. |
| <code>close?</code> | <code>string</code> | Terrain id to transform into when closed. |
| <code>transforms_into?</code> | <code>string</code> | Terrain id to transform into. |
| <code>roof?</code> | <code>string</code> | Terrain id acting as this terrain's roof. |
| <code>lockpick_result?</code> | <code>string</code> | Terrain id to transform into when lockpicked. |
| <code>trap?</code> | <code>string</code> | Native trap id embedded in this terrain. |

### TerrainTransformDefinition

<!-- ccb-lua-class:TerrainTransformDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:7091</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7091)

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>field</code> | <code>fun(self:TerrainTransformDefinition, rule:TerrainTransformRuleOptions):TerrainTransformDefinition</code> | none |
| <code>furniture</code> | <code>fun(self:TerrainTransformDefinition, rule:TerrainTransformRuleOptions):TerrainTransformDefinition</code> | none |
| <code>id</code> | <code>any</code> | none |
| <code>terrain</code> | <code>fun(self:TerrainTransformDefinition, rule:TerrainTransformRuleOptions):TerrainTransformDefinition</code> | none |
| <code>trap</code> | <code>fun(self:TerrainTransformDefinition, rule:TerrainTransformRuleOptions):TerrainTransformDefinition</code> | none |

### ToolDefinitionOptions

<!-- ccb-lua-class:ToolDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:1807</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L1807)

**Fields (9):**

| Field | Type | Description |
| --- | --- | --- |
| <code>ammo_types?</code> | <code>string[]</code> | Native ammunition types accepted by the tool. Omission inherits; an empty array clears them. |
| <code>charges_per_use?</code> | <code>integer</code> | Non-negative native signed-int charge requirement for activation. Omission inherits; the use handler's return value controls actual consumption. |
| <code>max_charges?</code> | <code>integer</code> | Non-negative native maximum charge count. |
| <code>initial_charges?</code> | <code>integer</code> | Non-negative native starting charge count for newly created tools. |
| <code>charge_factor?</code> | <code>integer</code> | Positive multiplier used for component and charge accounting. |
| <code>turns_per_charge?</code> | <code>integer</code> | Non-negative native turns per charge while active. |
| <code>power_milliwatts?</code> | <code>integer</code> | Non-negative power draw in milliwatts. |
| <code>crafting_subtype?</code> | <code>string</code> | Item type treated as equivalent for tool requirements. |
| <code>revert_message?</code> | <code>string&#124;LocalizedText</code> | Message displayed on the native tool reversion path. |

### ToolQualityDefinition

<!-- ccb-lua-class:ToolQualityDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:6127</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6127)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |

**Methods and Functions (1):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:ToolQualityDefinition.usage --><code>ToolQualityDefinition:usage(level, text)</code> | <code>level</code>: <code>integer</code> — Non-negative quality level.<br><code>text</code>: <code>string</code> — Player-facing usage description. | <code>ToolQualityDefinition</code> — self | none |

### ToolQualityDefinitionOptions

<!-- ccb-lua-class:ToolQualityDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:6123</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6123)

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable tool-quality id. |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | Display name; defaults to id. Plural text is rejected. |

### TraitGroupDefinition

<!-- ccb-lua-class:TraitGroupDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:4917</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4917)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |

**Methods and Functions (2):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:TraitGroupDefinition.group --><code>TraitGroupDefinition:group(group_id, weight)</code> | <code>group_id</code>: <code>string</code> — Existing trait-group id.<br><code>weight</code>: <code>integer</code> — Positive weight. | <code>TraitGroupDefinition</code> — self | none |
| <!-- ccb-lua-function:TraitGroupDefinition.trait --><code>TraitGroupDefinition:trait(trait_id, weight, variant)</code> | <code>trait_id</code>: <code>string</code> — Native trait id weighted by this group.<br><code>weight</code>: <code>integer</code> — Positive weight.<br><code>variant?</code>: <code>string</code> — Native mutation variant id. | <code>TraitGroupDefinition</code> — self | none |

### TraitGroupDefinitionOptions

<!-- ccb-lua-class:TraitGroupDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:4914</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4914)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable trait-group id. |

### TrapDefinition

<!-- ccb-lua-class:TrapDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:4532</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4532)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |

**Methods and Functions (3):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:TrapDefinition.drop --><code>TrapDefinition:drop(item_id, quantity, charges)</code> | <code>item_id</code>: <code>string</code> — Native item id dropped by disassembly.<br><code>quantity?</code>: <code>integer</code> — Positive quantity; defaults to 1.<br><code>charges?</code>: <code>integer</code> — Positive charges; defaults to 1. | <code>TrapDefinition</code> — self | none |
| <!-- ccb-lua-function:TrapDefinition.flag --><code>TrapDefinition:flag(flag_id)</code> | <code>flag_id</code>: <code>string</code> — Native trap flag id. | <code>TrapDefinition</code> — self | CONSUME_ON_TRIGGER removes the trap after a handled Lua trigger or a successful native action. |
| <!-- ccb-lua-function:TrapDefinition.on_trigger --><code>TrapDefinition:on_trigger(handler_id)</code> | <code>handler_id</code>: <code>string</code> — Named handler receiving CcbTrapTriggerContext. Return true to continue with the native action, or false/nil to mark the trigger as handled. | <code>TrapDefinition</code> — self | none |

### TrapDefinitionOptions

<!-- ccb-lua-class:TrapDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:4509</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4509)

**Fields (21):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable trap id. |
| <code>name</code> | <code>string&#124;LocalizedText</code> | Player-facing trap name. Use an explicit empty string for an unnamed trap. |
| <code>color</code> | <code>string</code> | Native color name. |
| <code>symbol</code> | <code>string</code> | Single map symbol character. |
| <code>visibility?</code> | <code>integer</code> | Native signed spotting difficulty; smaller is easier. Negative native values are preserved. |
| <code>avoidance?</code> | <code>integer</code> | Non-negative dodge difficulty. |
| <code>difficulty?</code> | <code>integer</code> | Disarm difficulty from zero through 99; zero means always disarmable. |
| <code>action</code> | <code>string</code> | Native trap action id, such as `spike` or `none`. |
| <code>spell?</code> | <code>string</code> | Spell ID used by the native `spell` action. |
| <code>memorial_male?</code> | <code>string&#124;LocalizedText</code> | Memorial message for male victims; must pair with memorial_female. |
| <code>memorial_female?</code> | <code>string&#124;LocalizedText</code> | Memorial message for female victims; must pair with memorial_male. |
| <code>trigger_message_u?</code> | <code>string&#124;LocalizedText</code> | Message shown when the avatar triggers the trap. |
| <code>trigger_message_npc?</code> | <code>string&#124;LocalizedText</code> | Message shown when an NPC triggers the trap. |
| <code>trap_radius?</code> | <code>integer</code> | Non-negative trigger radius. |
| <code>benign?</code> | <code>boolean</code> | Non-dangerous trap without safety queries. |
| <code>always_invisible?</code> | <code>boolean</code> | Never visible without special search. |
| <code>funnel_radius?</code> | <code>integer</code> | Non-negative funnel collection radius. |
| <code>comfort?</code> | <code>integer</code> | Non-negative sleeping comfort. |
| <code>trigger_weight_grams?</code> | <code>integer</code> | Minimum thrown weight in grams that triggers the trap; defaults to 500. |
| <code>sound_threshold_min?</code> | <code>integer</code> | Non-negative minimum triggering volume. |
| <code>sound_threshold_max?</code> | <code>integer</code> | Non-negative maximum triggering volume. |

### VehicleColorPaletteDefinition

<!-- ccb-lua-class:VehicleColorPaletteDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:2283</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2283)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |

**Methods and Functions (1):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:VehicleColorPaletteDefinition.group --><code>VehicleColorPaletteDefinition:group(fuzzy_ids, colors)</code> | <code>fuzzy_ids</code>: <code>string[]</code> — Dense array of fuzzy part-id prefixes mapped to this color group.<br><code>colors</code>: <code>table[]</code> — Dense array of { color_name, positive_weight } pairs for this group. | <code>VehicleColorPaletteDefinition</code> — self | none |

### VehicleColorPaletteDefinitionOptions

<!-- ccb-lua-class:VehicleColorPaletteDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:2280</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2280)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable vehicle color palette id. |

### VehicleDefinition

<!-- ccb-lua-class:VehicleDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:6868</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6868)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |

### VehicleDefinitionOptions

<!-- ccb-lua-class:VehicleDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:6847</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6847)

**Fields (15):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable vehicle prototype id. |
| <code>copy_from?</code> | <code>string</code> | Existing or same-transaction vehicle id used as the patch base. |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | Player-facing vehicle name; plural text is rejected. Omitted names inherit from copy_from or default to id. |
| <code>grid_scale?</code> | <code>integer</code> | Sub-tile grid resolution (1..8). |
| <code>curb_mass_grams?</code> | <code>integer</code> | Target curb mass in grams for chassis ballast calibration. |
| <code>color_palette?</code> | <code>string</code> | Existing vehicle-color-palette id. |
| <code>drive_layout?</code> | <code>&quot;FWD&quot;&#124;&quot;RWD&quot;&#124;&quot;AWD&quot;&#124;&quot;&quot;</code> | Populate physical driveline components; empty clears an inherited profile. |
| <code>engine_orientation?</code> | <code>&quot;longitudinal&quot;&#124;&quot;transverse&quot;&#124;&quot;&quot;</code> | Prototype engine orientation; empty preserves explicit part directions. |
| <code>gear_selector?</code> | <code>&quot;floor&quot;&#124;&quot;column&quot;&#124;&quot;&quot;</code> | Populate a selector at the controls; empty uses floor. |
| <code>front_tire?</code> | <code>string</code> | Factory front-axle wheel-part id; omission inherits, empty keeps the authored wheel. |
| <code>rear_tire?</code> | <code>string</code> | Factory rear-axle wheel-part id; omission inherits, empty keeps the authored wheel. |
| <code>parts</code> | <code>VehiclePartPlacementOptions[]</code> | none |
| <code>items?</code> | <code>VehicleItemPlacementOptions[]</code> | none |
| <code>zones?</code> | <code>VehicleZonePlacementOptions[]</code> | none |
| <code>patch?</code> | <code>VehicleDefinitionPatch</code> | Typed extend/delete operations; requires copy_from. |

### VehicleGroupDefinition

<!-- ccb-lua-class:VehicleGroupDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:3616</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3616)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |

**Methods and Functions (1):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:VehicleGroupDefinition.vehicle --><code>VehicleGroupDefinition:vehicle(vehicle_id, weight)</code> | <code>vehicle_id</code>: <code>string</code> — Native vehicle prototype id.<br><code>weight</code>: <code>integer</code> — Positive selection weight. | <code>VehicleGroupDefinition</code> — self | none |

### VehicleGroupDefinitionOptions

<!-- ccb-lua-class:VehicleGroupDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:3613</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3613)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable vehicle-group id. |

### VehiclePartCategoryDefinition

<!-- ccb-lua-class:VehiclePartCategoryDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:3456</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3456)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |

### VehiclePartCategoryDefinitionOptions

<!-- ccb-lua-class:VehiclePartCategoryDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:3450</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3450)

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable vehicle-part category id. |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | Player-facing category name; defaults to id. |
| <code>short_name?</code> | <code>string&#124;LocalizedText</code> | Compact player-facing label; defaults to name. |
| <code>priority?</code> | <code>integer</code> | UI tab order. |

### VehiclePartDefinition

<!-- ccb-lua-class:VehiclePartDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:6815</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6815)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |

### VehiclePartDefinitionOptions

<!-- ccb-lua-class:VehiclePartDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:6760</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6760)

**Fields (53):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable vehicle-part id. |
| <code>copy_from?</code> | <code>string</code> | Existing vehicle-part id used as the patch base. |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | Player-facing name; plural text is rejected. |
| <code>description?</code> | <code>string&#124;LocalizedText</code> | Player-facing description; plural text is rejected. |
| <code>item?</code> | <code>string</code> | Existing or same-transaction base item id. |
| <code>location?</code> | <code>string</code> | Existing vehicle-part-location id. |
| <code>looks_like?</code> | <code>string</code> | Existing vehicle-part id used for presentation. |
| <code>color?</code> | <code>string</code> | Native color id. |
| <code>broken_color?</code> | <code>string</code> | Native broken color id. |
| <code>fuel_type?</code> | <code>string</code> | Existing fuel item id. |
| <code>wheel?</code> | <code>VehiclePartWheelOptions</code> | Optional wheel slot; replaces inherited wheel data. |
| <code>durability?</code> | <code>integer</code> | Positive durability. |
| <code>hardness?</code> | <code>integer</code> | Structural/material impact hardness rating. |
| <code>sub_size?</code> | <code>[integer, integer]</code> | Physical footprint [length, width] in 0.125-tile units. |
| <code>size_ml?</code> | <code>integer</code> | Cargo size in milliliters. |
| <code>damage_modifier?</code> | <code>integer</code> | Native damage modifier. |
| <code>power_watts?</code> | <code>integer</code> | Mechanical power in watts. |
| <code>epower_watts?</code> | <code>integer</code> | Electrical power in watts. |
| <code>energy_consumption_watts?</code> | <code>integer</code> | Fuel-energy consumption in watts. |
| <code>typical_fuel_economy?</code> | <code>VehiclePartFuelEconomyOptions</code> | Reference consumption for a liquid-fuel road engine. |
| <code>typical_acceleration?</code> | <code>VehiclePartAccelerationReference</code> | Detached real-world benchmark; never drives physics. |
| <code>transmission?</code> | <code>VehiclePartTransmissionOptions</code> | Installable transmission metadata replacing the inherited gearbox. |
| <code>shell?</code> | <code>VehiclePartShellOptions</code> | Optional aerodynamic/impact shell parameters; also sets VEHICLE_SHELL. |
| <code>displacement_ml?</code> | <code>integer</code> | Engine displacement in millilitres. |
| <code>rated_rpm?</code> | <code>integer</code> | Engine speed at rated power. |
| <code>idle_rpm?</code> | <code>integer</code> | Positive idle RPM; defaults to 750. |
| <code>redline_rpm?</code> | <code>integer</code> | RPM limiter threshold; zero derives a legacy default. |
| <code>continuous_rpm?</code> | <code>integer</code> | Sustained engine RPM; zero derives 90% of redline. |
| <code>peak_torque_nm?</code> | <code>integer</code> | Peak torque in newton metres. |
| <code>peak_torque_rpm?</code> | <code>integer</code> | Engine speed at peak torque. |
| <code>altitude_compensation_m?</code> | <code>integer</code> | Altitude compensation ceiling in meters. |
| <code>fuel_model_turbine?</code> | <code>boolean</code> | Use Brayton-cycle turbine fuel curve. |
| <code>max_flight_altitude_m?</code> | <code>integer</code> | Operating altitude ceiling in meters MSL for rotor or balloon parts. |
| <code>balloon_height?</code> | <code>number</code> | Per-part balloon lift in kilograms. |
| <code>backfire_threshold?</code> | <code>number</code> | Engine backfire threshold. |
| <code>backfire_frequency?</code> | <code>integer</code> | Engine backfire frequency. |
| <code>damaged_power_factor?</code> | <code>number</code> | Damaged engine power factor. |
| <code>noise_factor?</code> | <code>integer</code> | Engine noise factor. |
| <code>m2c?</code> | <code>integer</code> | Engine mechanical-to-combustion factor. |
| <code>categories?</code> | <code>string[]</code> | Vehicle-part category ids replacing inherited categories. |
| <code>flags?</code> | <code>string[]</code> | Vehicle-part flags replacing inherited flags. |
| <code>variants?</code> | <code>VehiclePartVariantOptions[]</code> | Variants replacing inherited variants. |
| <code>fuel_options?</code> | <code>string[]</code> | Engine fuel item ids replacing inherited options. |
| <code>engine_exclusions?</code> | <code>string[]</code> | Engine exclusion flags replacing inherited exclusions. |
| <code>variant_bases?</code> | <code>VehiclePartVariantOptions[]</code> | Ordered inherited variant bases. |
| <code>on_activate?</code> | <code>string</code> | Platform handler invoked when the part activates. |
| <code>damage_reduction?</code> | <code>table&lt;string, number&gt;</code> | Damage reduction keyed by damage-type id. |
| <code>breaks_into?</code> | <code>string</code> | Existing or same-transaction item-group id. |
| <code>install?</code> | <code>VehiclePartRequirementOptions</code> | none |
| <code>removal?</code> | <code>VehiclePartRequirementOptions</code> | none |
| <code>repair?</code> | <code>VehiclePartRequirementOptions</code> | none |
| <code>control?</code> | <code>VehiclePartControlOptions</code> | none |
| <code>patch?</code> | <code>VehiclePartCollectionPatch</code> | Typed extend/delete operations; requires copy_from. |

### VehiclePartLocationDefinition

<!-- ccb-lua-class:VehiclePartLocationDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:3419</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3419)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |

### VehiclePartLocationDefinitionOptions

<!-- ccb-lua-class:VehiclePartLocationDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:3412</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3412)

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable vehicle-part location id. |
| <code>name?</code> | <code>string</code> | Player-facing location name; defaults to id. |
| <code>description?</code> | <code>string</code> | Player-facing location description. |
| <code>z_order?</code> | <code>integer</code> | Rendering order; higher locations render above lower locations. |
| <code>list_order?</code> | <code>integer</code> | Vehicle-interaction display order; lower locations appear first. |

### VehiclePlacementDefinition

<!-- ccb-lua-class:VehiclePlacementDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:7098</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7098)

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>any</code> | none |
| <code>location</code> | <code>any</code> | none |

### VehicleSpawnDefinition

<!-- ccb-lua-class:VehicleSpawnDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:7102</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7102)

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>builtin</code> | <code>any</code> | none |
| <code>id</code> | <code>any</code> | none |
| <code>vehicle</code> | <code>any</code> | none |

### VitaminDefinition

<!-- ccb-lua-class:VitaminDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:6209</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6209)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |

**Methods and Functions (5):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:VitaminDefinition.decays_into --><code>VitaminDefinition:decays_into(vitamin_id, rate)</code> | <code>vitamin_id</code>: <code>string</code><br><code>rate</code>: <code>integer</code> — Signed native proportion added to the other vitamin during consumption. | <code>VitaminDefinition</code> — self | none |
| <!-- ccb-lua-function:VitaminDefinition.deficiency_range --><code>VitaminDefinition:deficiency_range(start, finish)</code> | <code>start</code>: <code>integer</code><br><code>finish</code>: <code>integer</code> | <code>VitaminDefinition</code> — self | none |
| <!-- ccb-lua-function:VitaminDefinition.excess_range --><code>VitaminDefinition:excess_range(start, finish)</code> | <code>start</code>: <code>integer</code><br><code>finish</code>: <code>integer</code> | <code>VitaminDefinition</code> — self | none |
| <!-- ccb-lua-function:VitaminDefinition.flag --><code>VitaminDefinition:flag(flag)</code> | <code>flag</code>: <code>string</code> | <code>VitaminDefinition</code> — self | none |
| <!-- ccb-lua-function:VitaminDefinition.weight_micrograms --><code>VitaminDefinition:weight_micrograms(micrograms)</code> | <code>micrograms</code>: <code>integer</code> — Positive mass per unit. | <code>VitaminDefinition</code> — self | none |

### VitaminDefinitionOptions

<!-- ccb-lua-class:VitaminDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:6199</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6199)

**Fields (8):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable vitamin id. |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | Display name; defaults to id. Plural text is rejected. |
| <code>kind?</code> | <code>&#x27;vitamin&#x27;&#124;&#x27;toxin&#x27;&#124;&#x27;drug&#x27;&#124;&#x27;counter&#x27;</code> | none |
| <code>deficiency?</code> | <code>string</code> | Effect id used for deficiency. |
| <code>excess?</code> | <code>string</code> | Effect id used for excess. |
| <code>minimum?</code> | <code>integer</code> | Lower native accumulation bound. |
| <code>maximum?</code> | <code>integer</code> | Upper native accumulation bound. |
| <code>rate_turns?</code> | <code>integer</code> | Native interval in turns. Positive consumes a unit, negative generates one, zero leaves it unchanged. |

### WeakpointDefinitionOptions

<!-- ccb-lua-class:WeakpointDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:2678</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2678)

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Unique weakpoint id within its set. |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | Player-facing weakpoint name. |
| <code>coverage?</code> | <code>number</code> | Finite non-negative selection weight; defaults to 100. |
| <code>good?</code> | <code>boolean</code> | Whether hitting the point is beneficial to the attacker. |
| <code>head?</code> | <code>boolean</code> | Whether this is a head weakpoint. |

### WeakpointSetDefinition

<!-- ccb-lua-class:WeakpointSetDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:2700</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2700)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |

**Methods and Functions (6):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:WeakpointSetDefinition.armor_multiplier --><code>WeakpointSetDefinition:armor_multiplier(weakpoint_id, damage_type, value)</code> | <code>weakpoint_id</code>: <code>string</code><br><code>damage_type</code>: <code>string</code><br><code>value</code>: <code>number</code> | <code>WeakpointSetDefinition</code> — self | none |
| <!-- ccb-lua-function:WeakpointSetDefinition.armor_penalty --><code>WeakpointSetDefinition:armor_penalty(weakpoint_id, damage_type, value)</code> | <code>weakpoint_id</code>: <code>string</code><br><code>damage_type</code>: <code>string</code><br><code>value</code>: <code>number</code> | <code>WeakpointSetDefinition</code> — self | none |
| <!-- ccb-lua-function:WeakpointSetDefinition.critical_multiplier --><code>WeakpointSetDefinition:critical_multiplier(weakpoint_id, damage_type, value)</code> | <code>weakpoint_id</code>: <code>string</code><br><code>damage_type</code>: <code>string</code><br><code>value</code>: <code>number</code> | <code>WeakpointSetDefinition</code> — self | none |
| <!-- ccb-lua-function:WeakpointSetDefinition.damage_multiplier --><code>WeakpointSetDefinition:damage_multiplier(weakpoint_id, damage_type, value)</code> | <code>weakpoint_id</code>: <code>string</code><br><code>damage_type</code>: <code>string</code><br><code>value</code>: <code>number</code> | <code>WeakpointSetDefinition</code> — self | none |
| <!-- ccb-lua-function:WeakpointSetDefinition.effect --><code>WeakpointSetDefinition:effect(weakpoint_id, options)</code> | <code>weakpoint_id</code>: <code>string</code><br><code>options</code>: <code>WeakpointEffectOptions</code> | <code>WeakpointSetDefinition</code> — self | none |
| <!-- ccb-lua-function:WeakpointSetDefinition.weakpoint --><code>WeakpointSetDefinition:weakpoint(options)</code> | <code>options</code>: <code>WeakpointDefinitionOptions</code> | <code>WeakpointSetDefinition</code> — self | none |

### WeakpointSetDefinitionOptions

<!-- ccb-lua-class:WeakpointSetDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:2697</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2697)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable native weakpoint-set id. |

### WeaponCategoryDefinition

<!-- ccb-lua-class:WeaponCategoryDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:6462</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6462)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |

**Methods and Functions (1):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:WeaponCategoryDefinition.proficiency --><code>WeaponCategoryDefinition:proficiency(proficiency_id)</code> | <code>proficiency_id</code>: <code>string</code> | <code>WeaponCategoryDefinition</code> — self | none |

### WeaponCategoryDefinitionOptions

<!-- ccb-lua-class:WeaponCategoryDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:6458</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6458)

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable weapon category id. |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | Display name; defaults to id. Plural text is rejected. |

### WeatherGeneratorDefinition

<!-- ccb-lua-class:WeatherGeneratorDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:4868</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4868)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |

**Methods and Functions (4):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:WeatherGeneratorDefinition.blacklisted_weather --><code>WeatherGeneratorDefinition:blacklisted_weather(weather_id)</code> | <code>weather_id</code>: <code>string</code> — Weather type id excluded from this generator. | <code>WeatherGeneratorDefinition</code> — self | none |
| <!-- ccb-lua-function:WeatherGeneratorDefinition.clear_blacklist --><code>WeatherGeneratorDefinition:clear_blacklist()</code> | none | <code>WeatherGeneratorDefinition</code> — self | Replace the inherited blacklist with an empty list; subsequent blacklisted_weather calls append. |
| <!-- ccb-lua-function:WeatherGeneratorDefinition.clear_whitelist --><code>WeatherGeneratorDefinition:clear_whitelist()</code> | none | <code>WeatherGeneratorDefinition</code> — self | Replace the inherited whitelist with an empty list; subsequent whitelisted_weather calls append. |
| <!-- ccb-lua-function:WeatherGeneratorDefinition.whitelisted_weather --><code>WeatherGeneratorDefinition:whitelisted_weather(weather_id)</code> | <code>weather_id</code>: <code>string</code> — Weather type id forced into this generator. | <code>WeatherGeneratorDefinition</code> — self | none |

### WeatherGeneratorDefinitionOptions

<!-- ccb-lua-class:WeatherGeneratorDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:4849</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4849)

**Fields (17):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable weather-generator id. |
| <code>inherits?</code> | <code>string</code> | Existing generator or an earlier generator in this transaction. Omitted fields retain the parent value. |
| <code>climate_station?</code> | <code>string</code> | Regional climate station id; an empty string disables station-based climate. |
| <code>base_temperature?</code> | <code>number</code> | Base temperature. |
| <code>base_humidity?</code> | <code>number</code> | Base humidity. |
| <code>base_pressure?</code> | <code>number</code> | Base pressure. |
| <code>base_wind?</code> | <code>number</code> | Base wind speed. |
| <code>base_wind_distrib_peaks?</code> | <code>integer</code> | Non-negative wind distribution peaks. |
| <code>base_wind_season_variation?</code> | <code>integer</code> | Signed native seasonal wind variation divisor. |
| <code>summer_temp_manual_mod?</code> | <code>integer</code> | Summer temperature modifier. |
| <code>spring_temp_manual_mod?</code> | <code>integer</code> | Spring temperature modifier. |
| <code>autumn_temp_manual_mod?</code> | <code>integer</code> | Autumn temperature modifier. |
| <code>winter_temp_manual_mod?</code> | <code>integer</code> | Winter temperature modifier. |
| <code>spring_humidity_manual_mod?</code> | <code>integer</code> | Spring humidity modifier. |
| <code>summer_humidity_manual_mod?</code> | <code>integer</code> | Summer humidity modifier. |
| <code>autumn_humidity_manual_mod?</code> | <code>integer</code> | Autumn humidity modifier. |
| <code>winter_humidity_manual_mod?</code> | <code>integer</code> | Winter humidity modifier. |

### WeatherTypeDefinition

<!-- ccb-lua-class:WeatherTypeDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:4003</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4003)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |

**Methods and Functions (7):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:WeatherTypeDefinition.animation --><code>WeatherTypeDefinition:animation(options)</code> | <code>options</code>: <code>WeatherAnimationOptions</code> | <code>WeatherTypeDefinition</code> — self | none |
| <!-- ccb-lua-function:WeatherTypeDefinition.condition --><code>WeatherTypeDefinition:condition(handler_id)</code> | <code>handler_id</code>: <code>string</code> — Named callback registered with ccb.runtime.handler; it must return one boolean. | <code>WeatherTypeDefinition</code> — self | Without a condition callback the weather is unconditional. |
| <!-- ccb-lua-function:WeatherTypeDefinition.debug_actions --><code>WeatherTypeDefinition:debug_actions(options)</code> | <code>options</code>: <code>WeatherDebugActionsOptions</code> | <code>WeatherTypeDefinition</code> — self | Runs only for explicit selections in the debug weather menu, in leave-then-enter order. Normal weather changes do not invoke these actions. Callback errors are reported without falling through to legacy actions. |
| <!-- ccb-lua-function:WeatherTypeDefinition.duration --><code>WeatherTypeDefinition:duration(minimum_turns, maximum_turns)</code> | <code>minimum_turns</code>: <code>integer</code> — Positive minimum duration in game turns.<br><code>maximum_turns</code>: <code>integer</code> — Maximum duration no shorter than the minimum. | <code>WeatherTypeDefinition</code> — self | none |
| <!-- ccb-lua-function:WeatherTypeDefinition.passive_effect --><code>WeatherTypeDefinition:passive_effect(options)</code> | <code>options</code>: <code>WeatherPassiveEffectOptions</code> | <code>WeatherTypeDefinition</code> — self | none |
| <!-- ccb-lua-function:WeatherTypeDefinition.requires --><code>WeatherTypeDefinition:requires(weather_id)</code> | <code>weather_id</code>: <code>string</code> — Native or same-transaction prerequisite weather id. | <code>WeatherTypeDefinition</code> — self | none |
| <!-- ccb-lua-function:WeatherTypeDefinition.tint --><code>WeatherTypeDefinition:tint(options)</code> | <code>options</code>: <code>WeatherTintOptions</code> | <code>WeatherTypeDefinition</code> — self | none |

### WeatherTypeDefinitionOptions

<!-- ccb-lua-class:WeatherTypeDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:3927</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3927)

**Fields (19):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable weather-type id. |
| <code>name</code> | <code>string&#124;LocalizedText</code> | Player-facing weather name. |
| <code>color?</code> | <code>string</code> | Native text color; defaults to white. |
| <code>map_color?</code> | <code>string</code> | Native overmap color; defaults to white. |
| <code>symbol?</code> | <code>string</code> | Exactly one Unicode codepoint used by text displays. |
| <code>sun_symbol?</code> | <code>string</code> | Exactly one Unicode codepoint used for the sun display. |
| <code>ranged_penalty?</code> | <code>integer</code> | Signed native ranged-attack penalty. |
| <code>sight_penalty?</code> | <code>number</code> | Non-negative per-tile visibility penalty. |
| <code>light_modifier?</code> | <code>integer</code> | Signed ambient-light modifier. |
| <code>temperature_delta_kelvin?</code> | <code>number</code> | Signed temperature delta in kelvins. |
| <code>light_multiplier?</code> | <code>number</code> | Non-negative ambient-light multiplier. |
| <code>sun_multiplier?</code> | <code>number</code> | Non-negative solar-radiation multiplier. |
| <code>sound_attenuation?</code> | <code>integer</code> | Signed native sound attenuation. |
| <code>dangerous?</code> | <code>boolean</code> | Whether entering this weather may interrupt activities. |
| <code>precipitation?</code> | <code>&#x27;none&#x27;&#124;&#x27;very_light&#x27;&#124;&#x27;light&#x27;&#124;&#x27;heavy&#x27;</code> | none |
| <code>rains?</code> | <code>boolean</code> | Whether precipitation falls as rain. |
| <code>tiles_animation?</code> | <code>string</code> | Tiles animation id; an empty string disables it. |
| <code>sound_category?</code> | <code>&#x27;silent&#x27;&#124;&#x27;drizzle&#x27;&#124;&#x27;rainy&#x27;&#124;&#x27;rainstorm&#x27;&#124;&#x27;thunder&#x27;&#124;&#x27;flurries&#x27;&#124;&#x27;snowstorm&#x27;&#124;&#x27;snow&#x27;&#124;&#x27;portal_storm&#x27;&#124;&#x27;clear&#x27;&#124;&#x27;sunny&#x27;&#124;&#x27;cloudy&#x27;</code> | none |
| <code>priority?</code> | <code>integer</code> | Higher matching priorities replace lower ones. |

### WidgetClauseDefinitionOptions

<!-- ccb-lua-class:WidgetClauseDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:7107</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7107)

**Fields (10):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id?</code> | <code>string</code> | Clause id passed to the condition handler. |
| <code>text?</code> | <code>string&#124;LocalizedText</code> | Text displayed when this clause is selected. |
| <code>symbol?</code> | <code>string</code> | none |
| <code>sym?</code> | <code>string</code> | Alias of symbol. |
| <code>color?</code> | <code>string</code> | Native color id. |
| <code>value?</code> | <code>integer</code> | Native threshold. |
| <code>condition?</code> | <code>string</code> | Named handler receiving avatar, widget, clause, and bodypart. Returns a boolean. |
| <code>condition_handler?</code> | <code>string</code> | Alias of condition. |
| <code>parse_tags?</code> | <code>boolean</code> | none |
| <code>widgets?</code> | <code>string[]</code> | Child widget ids. |

### WidgetDefinition

<!-- ccb-lua-class:WidgetDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:7127</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7127)

**Fields (9):**

| Field | Type | Description |
| --- | --- | --- |
| <code>bodypart</code> | <code>any</code> | none |
| <code>break_at</code> | <code>any</code> | none |
| <code>child</code> | <code>any</code> | none |
| <code>clause</code> | <code>fun(self:WidgetDefinition, options:WidgetClauseDefinitionOptions):WidgetDefinition</code> | none |
| <code>color</code> | <code>any</code> | none |
| <code>custom_value</code> | <code>any</code> | none |
| <code>default_clause</code> | <code>fun(self:WidgetDefinition, options:WidgetClauseDefinitionOptions):WidgetDefinition</code> | none |
| <code>flag</code> | <code>any</code> | none |
| <code>id</code> | <code>string</code> | none |

### WidgetDefinitionOptions

<!-- ccb-lua-class:WidgetDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:7119</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7119)

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable widget id. |
| <code>label?</code> | <code>string&#124;LocalizedText</code> | Player-facing label; plural text is rejected. |
| <code>clauses?</code> | <code>WidgetClauseDefinitionOptions[]</code> | none |
| <code>default_clause?</code> | <code>WidgetClauseDefinitionOptions</code> | none |
| <code>description?</code> | <code>string</code> | Native widget description. |
| <code>[string]</code> | <code>any</code> | Other accepted native widget options. |

### WoundDefinition

<!-- ccb-lua-class:WoundDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:2908</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2908)

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |
| <code>name</code> | <code>fun(self:WoundDefinition, text:string&#124;LocalizedText):WoundDefinition</code> | none |
| <code>plural_name</code> | <code>fun(self:WoundDefinition, text:string):WoundDefinition</code> | none |
| <code>description</code> | <code>fun(self:WoundDefinition, text:string&#124;LocalizedText):WoundDefinition</code> | none |

**Methods and Functions (5):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:WoundDefinition.damage_type --><code>WoundDefinition:damage_type(id)</code> | <code>id</code>: <code>string</code> — Existing or same-transaction DamageType id; each id may be added once. | <code>WoundDefinition</code> — self | none |
| <!-- ccb-lua-function:WoundDefinition.forbid_body_part_type --><code>WoundDefinition:forbid_body_part_type(kind)</code> | <code>kind</code>: <code>&#x27;head&#x27;&#124;&#x27;torso&#x27;&#124;&#x27;sensor&#x27;&#124;&#x27;mouth&#x27;&#124;&#x27;arm&#x27;&#124;&#x27;hand&#x27;&#124;&#x27;leg&#x27;&#124;&#x27;foot&#x27;&#124;&#x27;wing&#x27;&#124;&#x27;tail&#x27;&#124;&#x27;other&#x27;</code> | <code>WoundDefinition</code> — self | Forbid this body-part type during natural damage-selection candidate filtering. |
| <!-- ccb-lua-function:WoundDefinition.limb_score --><code>WoundDefinition:limb_score(id, penalty)</code> | <code>id</code>: <code>string</code> — Existing or same-transaction LimbScore id.<br><code>penalty</code>: <code>number</code> — Finite penalty from zero through one. | <code>WoundDefinition</code> — self | none |
| <!-- ccb-lua-function:WoundDefinition.progression --><code>WoundDefinition:progression(id, chance)</code> | <code>id</code>: <code>string</code> — Existing or same-transaction non-self Wound id.<br><code>chance</code>: <code>integer</code> — Progression chance from zero through 100. | <code>WoundDefinition</code> — self | none |
| <!-- ccb-lua-function:WoundDefinition.require_body_part_type --><code>WoundDefinition:require_body_part_type(kind)</code> | <code>kind</code>: <code>&#x27;head&#x27;&#124;&#x27;torso&#x27;&#124;&#x27;sensor&#x27;&#124;&#x27;mouth&#x27;&#124;&#x27;arm&#x27;&#124;&#x27;hand&#x27;&#124;&#x27;leg&#x27;&#124;&#x27;foot&#x27;&#124;&#x27;wing&#x27;&#124;&#x27;tail&#x27;&#124;&#x27;other&#x27;</code> | <code>WoundDefinition</code> — self | Require this body-part type during natural damage-selection candidate filtering. |

### WoundDefinitionOptions

<!-- ccb-lua-class:WoundDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:2892</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2892)

**Fields (14):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable native wound-type id. |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | Counted name; defaults to id. |
| <code>plural_name?</code> | <code>string</code> | Player-facing plural name; defaults to name. |
| <code>description</code> | <code>string&#124;LocalizedText</code> | Non-empty player-facing description. |
| <code>pain_min?</code> | <code>integer</code> | Minimum pain rolled when the wound is created; defaults to zero. |
| <code>pain_max?</code> | <code>integer</code> | Maximum pain no lower than pain_min; defaults to zero. |
| <code>healing_min_turns?</code> | <code>integer</code> | Positive minimum healing duration in turns; defaults to one. |
| <code>healing_max_turns?</code> | <code>integer</code> | Maximum healing duration no shorter than healing_min_turns; defaults to one. |
| <code>damage_min?</code> | <code>integer</code> | Non-negative minimum incoming damage used by natural wound candidate selection. |
| <code>damage_max?</code> | <code>integer</code> | Maximum incoming damage no lower than damage_min, used by natural candidate selection. |
| <code>weight?</code> | <code>integer</code> | Non-negative relative natural-selection weight; zero disables natural selection; defaults to one. |
| <code>per_part_limit?</code> | <code>integer</code> | Non-negative per-body-part instance limit; zero is unlimited. |
| <code>required_body_part_flag?</code> | <code>string</code> | Existing or same-transaction JsonFlag required when natural damage selection tests a body part. |
| <code>forbidden_body_part_flag?</code> | <code>string</code> | Existing or same-transaction JsonFlag forbidden when natural damage selection tests a body part. |

### WoundFixDefinition

<!-- ccb-lua-class:WoundFixDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:3070</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3070)

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |
| <code>name</code> | <code>fun(self:WoundFixDefinition, text:string&#124;LocalizedText):WoundFixDefinition</code> | none |
| <code>description</code> | <code>fun(self:WoundFixDefinition, text:string&#124;LocalizedText):WoundFixDefinition</code> | none |
| <code>success_message</code> | <code>fun(self:WoundFixDefinition, text:string&#124;LocalizedText):WoundFixDefinition</code> | none |

**Methods and Functions (5):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:WoundFixDefinition.adds --><code>WoundFixDefinition:adds(id)</code> | <code>id</code>: <code>string</code> — Existing or same-transaction Wound id added by the treatment. | <code>WoundFixDefinition</code> — self | none |
| <!-- ccb-lua-function:WoundFixDefinition.proficiency --><code>WoundFixDefinition:proficiency(id, multiplier, mandatory)</code> | <code>id</code>: <code>string</code> — Existing or same-transaction Proficiency id.<br><code>multiplier</code>: <code>number</code> — Positive finite treatment-time multiplier that remains positive as a native float.<br><code>mandatory</code>: <code>boolean</code> — Whether the proficiency is required to perform the treatment. | <code>WoundFixDefinition</code> — self | none |
| <!-- ccb-lua-function:WoundFixDefinition.removes --><code>WoundFixDefinition:removes(id)</code> | <code>id</code>: <code>string</code> — Existing or same-transaction Wound id removed by the treatment; at least one removal is required. | <code>WoundFixDefinition</code> — self | none |
| <!-- ccb-lua-function:WoundFixDefinition.requires --><code>WoundFixDefinition:requires(id, count)</code> | <code>id</code>: <code>string</code> — Existing or same-transaction Requirement id.<br><code>count</code>: <code>integer</code> — Positive native requirement multiplier; multiplied and subsequently consolidated component/tool counts must fit signed native integers. | <code>WoundFixDefinition</code> — self | none |
| <!-- ccb-lua-function:WoundFixDefinition.skill --><code>WoundFixDefinition:skill(id, level)</code> | <code>id</code>: <code>string</code> — Existing or same-transaction Skill id.<br><code>level</code>: <code>integer</code> — Required level from zero through the native skill maximum. | <code>WoundFixDefinition</code> — self | none |

### WoundFixDefinitionOptions

<!-- ccb-lua-class:WoundFixDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:3062</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3062)

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable native wound-fix id. |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | Player-facing action name; defaults to id. |
| <code>description</code> | <code>string&#124;LocalizedText</code> | Non-empty player-facing treatment description. |
| <code>success_message?</code> | <code>string&#124;LocalizedText</code> | Player-facing successful-treatment message. |
| <code>duration_turns?</code> | <code>integer</code> | Non-negative base duration whose move cost fits the native integer range. |
| <code>health_delta?</code> | <code>integer</code> | Signed body-part HP change applied by the treatment. |

### ZoneToken

<!-- ccb-lua-class:ZoneToken -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:15730</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15730)

**Fields (12):**

| Field | Type | Description |
| --- | --- | --- |
| <code>faction</code> | <code>GameId</code> | GameId&lt;faction&gt; Faction owning the zone. |
| <code>type</code> | <code>GameId</code> | GameId&lt;zone&gt; Zone type identity. |
| <code>name</code> | <code>string</code> | Zone name. |
| <code>start</code> | <code>TripointCoord</code> | Absolute map-square start; for personal zones this is the current absolute view. |
| <code>end</code> | <code>TripointCoord</code> | Absolute map-square end; for personal zones this is the current absolute view. |
| <code>relative_start?</code> | <code>TripointCoord</code> | Relative map-square start for personal zones; use this for `set_position` round-trips. |
| <code>relative_end?</code> | <code>TripointCoord</code> | Relative map-square end for personal zones; use this for `set_position` round-trips. |
| <code>vehicle</code> | <code>boolean</code> | Whether the zone is vehicle-bound; vehicle zones are read-only loaded-map views. |
| <code>personal</code> | <code>boolean</code> | Whether the zone is a personal avatar-relative zone. |
| <code>kind</code> | <code>&#x27;global&#x27;&#124;&#x27;personal&#x27;&#124;&#x27;vehicle&#x27;</code> | Zone storage and position kind. |
| <code>is_valid</code> | <code>fun(self: ZoneToken): boolean</code> | False after the native zone, runtime, or world identity becomes stale. |
| <code>status</code> | <code>fun(self: ZoneToken): CcbResult</code> | Typed status with a fail-closed error when the token is stale or no longer resolves. |

### ZoneTypeDefinition

<!-- ccb-lua-class:ZoneTypeDefinition -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:4065</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4065)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | none |

### ZoneTypeDefinitionOptions

<!-- ccb-lua-class:ZoneTypeDefinitionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:4057</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4057)

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable native zone-type id. |
| <code>name</code> | <code>string&#124;LocalizedText</code> | Player-facing zone name; plural text is rejected. |
| <code>description?</code> | <code>string&#124;LocalizedText</code> | Player-facing explanation shown by zone UIs; plural text is rejected. |
| <code>display_field</code> | <code>string</code> | Native field type used to display marked tiles. |
| <code>can_be_personal?</code> | <code>boolean</code> | Whether a character may own a personal instance. |
| <code>hidden?</code> | <code>boolean</code> | Whether ordinary zone-type selection hides this definition. |
