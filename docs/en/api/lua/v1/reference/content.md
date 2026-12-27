---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: api.lua.v1.reference.content
title: Content Builders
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
translation_source_fingerprint: 4855f88379eec9e23d529e2d5905e71baaec3a93d5d99ad37d17723bb4a62df3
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

# Content Builders

Everything under `ccb.content` for adding items and monsters, editing vanilla content, and writing mapgen patches. Uniform builders, `define_*`, `edit_*`, and `upsert_*` families are grouped into compact tables; helper functions keep full cards.

[Mod API Overview](../index.md) · [Quick Cheatsheet](../cheatsheet.md) · [Game Events & Hooks](../hooks-reference.md) · [A–Z Class & Function Index](class-index.md) · Tutorials: [Items, Tools & Static Data](../../../../mods/content-data-lua.md) · [Weapons, Guns & Ammo](../../../../mods/weapons-guns-and-ammo.md) · [Editing Vanilla & Localization](../../../../mods/editing-vanilla-and-i18n.md)

<!-- ccb-lua-api-v1-summary: total_classes=1494 total_functions=2098 volume_classes=340 volume_functions=1010 -->

## Modules in this Page

| Group | Methods | When to use it | Examples |
| --- | --- | --- | --- |
| Chainable Builders (`main.lua`) | 159 | Build items, recipes, monsters, and more in `main.lua` | <code>Achievement</code>, <code>ActivityType</code>, <code>AddictionType</code>, <code>AmmoEffect</code>, <code>AmmunitionType</code> |
| `define_*` Static Configs (`.data.lua`) | 70 | Define game content in `*.data.lua` static config files | <code>define_achievement</code>, <code>define_addiction_type</code>, <code>define_ammunition_type</code>, <code>define_ascii_art</code>, <code>define_camp_migration</code> |
| `edit_*` Edit Existing Content | 121 | Tweak only the fields you care about without replacing the rest | <code>edit_activity_type</code>, <code>edit_addiction_type</code>, <code>edit_ammo_effect</code>, <code>edit_ammunition_type</code>, <code>edit_anatomy</code> |
| `upsert_*` Update or Create | 10 | Update an entry if its ID exists, or create a new one | <code>upsert_ammunition_type</code>, <code>upsert_construction_group</code>, <code>upsert_effect_type</code>, <code>upsert_emission</code>, <code>upsert_enchantment</code> |
| Translation & Helper Functions | 22 | Translatable text helpers, mapgen patches, and registration helpers | <code>add</code>, <code>add_nested_mapgen</code>, <code>add_update_mapgen</code>, <code>append_speech_pool</code>, <code>bind_monster_death</code> |

## Modules & Functions

### `ccb.content` {#ccbplatformcontent}

<!-- ccb-lua-class:CcbPlatformContent -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:7148</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7148)

Data structure for ccb platform content.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>widget_conditions</code> | [<code>StaticWidgetConditions</code>](#staticwidgetconditions) | Only available while loading ordered data. |
| <code>dialogue_predicates</code> | [<code>StaticDialoguePredicates</code>](dialogue.md#staticdialoguepredicates) | Only available while loading ordered data. |
| <code>dialogue_actions</code> | [<code>StaticDialogueActions</code>](dialogue.md#staticdialogueactions) | Only available while loading ordered data. |

#### Chainable Builders (`main.lua`) (159)

Call a capitalized builder in `main.lua`, chain methods, then pass it to `ccb.content.add(...)`:

```lua
local ccb = require("ccb")
-- Create an item builder and wrap its display name for localization
local charm = ccb.content.Item {
    id = "my_charm",
    name = ccb.content.text("purification tag"),
    symbol = "*",
}
-- Set mass in grams (50 g), then stage it into the current mod transaction
charm:mass_grams(50)
ccb.content.add(charm)
```

| Function | Options / Input | Summary |
| --- | --- | --- |
| <a id="ccbplatformcontent-achievement"></a><!-- ccb-lua-function:CcbPlatformContent.Achievement --><code>ccb.content.Achievement(options)</code> | [<code>AchievementDefinitionOptions</code>](#achievementdefinitionoptions) | Perform the achievement operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-activitytype"></a><!-- ccb-lua-function:CcbPlatformContent.ActivityType --><code>ccb.content.ActivityType(options)</code> | [<code>ActivityTypeDefinitionOptions</code>](#activitytypedefinitionoptions) | Perform the activity type operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-addictiontype"></a><!-- ccb-lua-function:CcbPlatformContent.AddictionType --><code>ccb.content.AddictionType(options)</code> | [<code>AddictionTypeDefinitionOptions</code>](#addictiontypedefinitionoptions) | Perform the addiction type operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-ammoeffect"></a><!-- ccb-lua-function:CcbPlatformContent.AmmoEffect --><code>ccb.content.AmmoEffect(options)</code> | [<code>AmmoEffectDefinitionOptions</code>](#ammoeffectdefinitionoptions) | Perform the ammo effect operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-ammunitiontype"></a><!-- ccb-lua-function:CcbPlatformContent.AmmunitionType --><code>ccb.content.AmmunitionType(options)</code> | [<code>AmmunitionTypeDefinitionOptions</code>](#ammunitiontypedefinitionoptions) | Perform the ammunition type operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-anatomy"></a><!-- ccb-lua-function:CcbPlatformContent.Anatomy --><code>ccb.content.Anatomy(options)</code> | [<code>AnatomyDefinitionOptions</code>](#anatomydefinitionoptions) | Perform the anatomy operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-asciiart"></a><!-- ccb-lua-function:CcbPlatformContent.AsciiArt --><code>ccb.content.AsciiArt(options)</code> | [<code>AsciiArtDefinitionOptions</code>](#asciiartdefinitionoptions) | Perform the ascii art operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-attackvector"></a><!-- ccb-lua-function:CcbPlatformContent.AttackVector --><code>ccb.content.AttackVector(options)</code> | [<code>AttackVectorDefinitionOptions</code>](#attackvectordefinitionoptions) | Perform the attack vector operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-bashdamageprofile"></a><!-- ccb-lua-function:CcbPlatformContent.BashDamageProfile --><code>ccb.content.BashDamageProfile(options)</code> | [<code>BashDamageProfileDefinitionOptions</code>](#bashdamageprofiledefinitionoptions) | Perform the bash damage profile operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-behavior"></a><!-- ccb-lua-function:CcbPlatformContent.Behavior --><code>ccb.content.Behavior(options)</code> | [<code>BehaviorDefinitionOptions</code>](#behaviordefinitionoptions) | Perform the behavior operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-bionic"></a><!-- ccb-lua-function:CcbPlatformContent.Bionic --><code>ccb.content.Bionic(options)</code> | [<code>BionicDefinitionOptions</code>](#bionicdefinitionoptions) | Perform the bionic operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-blacklist"></a><!-- ccb-lua-function:CcbPlatformContent.Blacklist --><code>ccb.content.Blacklist(options)</code> | [<code>BlacklistDefinitionOptions</code>](#blacklistdefinitionoptions) | Perform the blacklist operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-bodygraph"></a><!-- ccb-lua-function:CcbPlatformContent.BodyGraph --><code>ccb.content.BodyGraph(options)</code> | [<code>BodyGraphDefinitionOptions</code>](#bodygraphdefinitionoptions) | Perform the body graph operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-bodypart"></a><!-- ccb-lua-function:CcbPlatformContent.BodyPart --><code>ccb.content.BodyPart(options)</code> | [<code>BodyPartDefinitionOptions</code>](#bodypartdefinitionoptions) | Perform the body part operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-butcheryrequirement"></a><!-- ccb-lua-function:CcbPlatformContent.ButcheryRequirement --><code>ccb.content.ButcheryRequirement(options)</code> | [<code>ButcheryRequirementDefinitionOptions</code>](#butcheryrequirementdefinitionoptions) | Perform the butchery requirement operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-charactermodifier"></a><!-- ccb-lua-function:CcbPlatformContent.CharacterModifier --><code>ccb.content.CharacterModifier(options)</code> | [<code>CharacterModifierDefinitionOptions</code>](#charactermodifierdefinitionoptions) | Perform the character modifier operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-city"></a><!-- ccb-lua-function:CcbPlatformContent.City --><code>ccb.content.City(options)</code> | [<code>CityDefinitionOptions</code>](#citydefinitionoptions) | Perform the city operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-citybuilding"></a><!-- ccb-lua-function:CcbPlatformContent.CityBuilding --><code>ccb.content.CityBuilding(options)</code> | <code>CcbLuaValue</code> | Perform the city building operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-climbingaid"></a><!-- ccb-lua-function:CcbPlatformContent.ClimbingAid --><code>ccb.content.ClimbingAid(options)</code> | [<code>ClimbingAidDefinitionOptions</code>](#climbingaiddefinitionoptions) | Perform the climbing aid operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-clothingmod"></a><!-- ccb-lua-function:CcbPlatformContent.ClothingMod --><code>ccb.content.ClothingMod(options)</code> | [<code>ClothingModDefinitionOptions</code>](#clothingmoddefinitionoptions) | Perform the clothing mod operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-conduct"></a><!-- ccb-lua-function:CcbPlatformContent.Conduct --><code>ccb.content.Conduct(options)</code> | [<code>ConductDefinitionOptions</code>](#conductdefinitionoptions) | Perform the conduct operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-connectgroup"></a><!-- ccb-lua-function:CcbPlatformContent.ConnectGroup --><code>ccb.content.ConnectGroup(options)</code> | [<code>ConnectGroupDefinitionOptions</code>](#connectgroupdefinitionoptions) | Perform the connect group operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-construction"></a><!-- ccb-lua-function:CcbPlatformContent.Construction --><code>ccb.content.Construction(options)</code> | [<code>ConstructionDefinitionOptions</code>](#constructiondefinitionoptions) | Perform the construction operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-constructioncategory"></a><!-- ccb-lua-function:CcbPlatformContent.ConstructionCategory --><code>ccb.content.ConstructionCategory(options)</code> | [<code>ConstructionCategoryDefinitionOptions</code>](#constructioncategorydefinitionoptions) | Perform the construction category operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-constructiongroup"></a><!-- ccb-lua-function:CcbPlatformContent.ConstructionGroup --><code>ccb.content.ConstructionGroup(options)</code> | [<code>ConstructionGroupDefinitionOptions</code>](#constructiongroupdefinitionoptions) | Perform the construction group operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-damageinfoorder"></a><!-- ccb-lua-function:CcbPlatformContent.DamageInfoOrder --><code>ccb.content.DamageInfoOrder(options)</code> | [<code>DamageInfoOrderDefinitionOptions</code>](#damageinfoorderdefinitionoptions) | Perform the damage info order operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-damagetype"></a><!-- ccb-lua-function:CcbPlatformContent.DamageType --><code>ccb.content.DamageType(options)</code> | [<code>DamageTypeDefinitionOptions</code>](#damagetypedefinitionoptions) | Perform the damage type operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-dimension"></a><!-- ccb-lua-function:CcbPlatformContent.Dimension --><code>ccb.content.Dimension(options)</code> | [<code>DimensionDefinitionOptions</code>](#dimensiondefinitionoptions) | Perform the dimension operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-dimensionregionlayout"></a><!-- ccb-lua-function:CcbPlatformContent.DimensionRegionLayout --><code>ccb.content.DimensionRegionLayout(options)</code> | [<code>DimensionRegionLayoutDefinitionOptions</code>](#dimensionregionlayoutdefinitionoptions) | Perform the dimension region layout operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-diseasetype"></a><!-- ccb-lua-function:CcbPlatformContent.DiseaseType --><code>ccb.content.DiseaseType(options)</code> | [<code>DiseaseTypeDefinitionOptions</code>](#diseasetypedefinitionoptions) | Perform the disease type operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-dream"></a><!-- ccb-lua-function:CcbPlatformContent.Dream --><code>ccb.content.Dream(options)</code> | [<code>DreamDefinitionOptions</code>](#dreamdefinitionoptions) | Perform the dream operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-effecttype"></a><!-- ccb-lua-function:CcbPlatformContent.EffectType --><code>ccb.content.EffectType(options)</code> | [<code>EffectTypeDefinitionOptions</code>](#effecttypedefinitionoptions) | Perform the effect type operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-emission"></a><!-- ccb-lua-function:CcbPlatformContent.Emission --><code>ccb.content.Emission(options)</code> | [<code>EmissionDefinitionOptions</code>](#emissiondefinitionoptions) | Perform the emission operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-enchantment"></a><!-- ccb-lua-function:CcbPlatformContent.Enchantment --><code>ccb.content.Enchantment(options)</code> | [<code>EnchantmentDefinitionOptions</code>](#enchantmentdefinitionoptions) | Perform the enchantment operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-endscreen"></a><!-- ccb-lua-function:CcbPlatformContent.EndScreen --><code>ccb.content.EndScreen(options)</code> | [<code>EndScreenDefinitionOptions</code>](#endscreendefinitionoptions) | Perform the end screen operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-eventstatistic"></a><!-- ccb-lua-function:CcbPlatformContent.EventStatistic --><code>ccb.content.EventStatistic(options)</code> | <code>CcbLuaValue</code> | Perform the event statistic operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-eventtransformation"></a><!-- ccb-lua-function:CcbPlatformContent.EventTransformation --><code>ccb.content.EventTransformation(options)</code> | <code>CcbLuaValue</code> | Perform the event transformation operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-explosionlight"></a><!-- ccb-lua-function:CcbPlatformContent.ExplosionLight --><code>ccb.content.ExplosionLight(options)</code> | [<code>ExplosionLightDefinitionOptions</code>](#explosionlightdefinitionoptions) | Perform the explosion light operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-faction"></a><!-- ccb-lua-function:CcbPlatformContent.Faction --><code>ccb.content.Faction(options)</code> | [<code>FactionDefinitionOptions</code>](#factiondefinitionoptions) | Perform the faction operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-factionmission"></a><!-- ccb-lua-function:CcbPlatformContent.FactionMission --><code>ccb.content.FactionMission(options)</code> | [<code>FactionMissionDefinitionOptions</code>](#factionmissiondefinitionoptions) | Perform the faction mission operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-fault"></a><!-- ccb-lua-function:CcbPlatformContent.Fault --><code>ccb.content.Fault(options)</code> | [<code>FaultDefinitionOptions</code>](#faultdefinitionoptions) | Perform the fault operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-faultfix"></a><!-- ccb-lua-function:CcbPlatformContent.FaultFix --><code>ccb.content.FaultFix(options)</code> | [<code>FaultFixDefinitionOptions</code>](#faultfixdefinitionoptions) | Perform the fault fix operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-faultgroup"></a><!-- ccb-lua-function:CcbPlatformContent.FaultGroup --><code>ccb.content.FaultGroup(options)</code> | [<code>FaultGroupDefinitionOptions</code>](#faultgroupdefinitionoptions) | Perform the fault group operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-fieldtype"></a><!-- ccb-lua-function:CcbPlatformContent.FieldType --><code>ccb.content.FieldType(options)</code> | [<code>FieldTypeDefinitionOptions</code>](#fieldtypedefinitionoptions) | Perform the field type operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-forestbiomecomponent"></a><!-- ccb-lua-function:CcbPlatformContent.ForestBiomeComponent --><code>ccb.content.ForestBiomeComponent(options)</code> | [<code>ForestBiomeComponentDefinitionOptions</code>](#forestbiomecomponentdefinitionoptions) | Perform the forest biome component operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-forestbiomemapgen"></a><!-- ccb-lua-function:CcbPlatformContent.ForestBiomeMapgen --><code>ccb.content.ForestBiomeMapgen(options)</code> | [<code>ForestBiomeMapgenDefinitionOptions</code>](#forestbiomemapgendefinitionoptions) | Perform the forest biome mapgen operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-furniture"></a><!-- ccb-lua-function:CcbPlatformContent.Furniture --><code>ccb.content.Furniture(options)</code> | [<code>FurnitureDefinitionOptions</code>](#furnituredefinitionoptions) | Perform the furniture operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-gate"></a><!-- ccb-lua-function:CcbPlatformContent.Gate --><code>ccb.content.Gate(options)</code> | [<code>GateDefinitionOptions</code>](#gatedefinitionoptions) | Perform the gate operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-harvest"></a><!-- ccb-lua-function:CcbPlatformContent.Harvest --><code>ccb.content.Harvest(options)</code> | [<code>HarvestDefinitionOptions</code>](#harvestdefinitionoptions) | Perform the harvest operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-harvestdroptype"></a><!-- ccb-lua-function:CcbPlatformContent.HarvestDropType --><code>ccb.content.HarvestDropType(options)</code> | [<code>HarvestDropTypeDefinitionOptions</code>](#harvestdroptypedefinitionoptions) | Perform the harvest drop type operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-helptopic"></a><!-- ccb-lua-function:CcbPlatformContent.HelpTopic --><code>ccb.content.HelpTopic(options)</code> | [<code>HelpTopicDefinitionOptions</code>](#helptopicdefinitionoptions) | Perform the help topic operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-hitrange"></a><!-- ccb-lua-function:CcbPlatformContent.HitRange --><code>ccb.content.HitRange(options)</code> | [<code>HitRangeDefinitionOptions</code>](#hitrangedefinitionoptions) | Perform the hit range operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-item"></a><!-- ccb-lua-function:CcbPlatformContent.Item --><code>ccb.content.Item(options)</code> | [<code>ItemDefinitionOptions</code>](#itemdefinitionoptions) | Perform the item operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-itemaction"></a><!-- ccb-lua-function:CcbPlatformContent.ItemAction --><code>ccb.content.ItemAction(options)</code> | [<code>ItemActionDefinitionOptions</code>](#itemactiondefinitionoptions) | Perform the item action operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-itemcategory"></a><!-- ccb-lua-function:CcbPlatformContent.ItemCategory --><code>ccb.content.ItemCategory(options)</code> | [<code>ItemCategoryDefinitionOptions</code>](#itemcategorydefinitionoptions) | Perform the item category operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-itemgroup"></a><!-- ccb-lua-function:CcbPlatformContent.ItemGroup --><code>ccb.content.ItemGroup(options)</code> | [<code>ItemGroupDefinitionOptions</code>](#itemgroupdefinitionoptions) | Perform the item group operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-itemmigration"></a><!-- ccb-lua-function:CcbPlatformContent.ItemMigration --><code>ccb.content.ItemMigration(options)</code> | [<code>ItemMigrationDefinitionOptions</code>](#itemmigrationdefinitionoptions) | Perform the item migration operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-jsonflag"></a><!-- ccb-lua-function:CcbPlatformContent.JsonFlag --><code>ccb.content.JsonFlag(options)</code> | [<code>JsonFlagDefinitionOptions</code>](#jsonflagdefinitionoptions) | Perform the json flag operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-limbscore"></a><!-- ccb-lua-function:CcbPlatformContent.LimbScore --><code>ccb.content.LimbScore(options)</code> | [<code>LimbScoreDefinitionOptions</code>](#limbscoredefinitionoptions) | Perform the limb score operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-magictype"></a><!-- ccb-lua-function:CcbPlatformContent.MagicType --><code>ccb.content.MagicType(options)</code> | [<code>MagicTypeDefinitionOptions</code>](#magictypedefinitionoptions) | Perform the magic type operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-mapextra"></a><!-- ccb-lua-function:CcbPlatformContent.MapExtra --><code>ccb.content.MapExtra(options)</code> | [<code>MapExtraDefinitionOptions</code>](#mapextradefinitionoptions) | Perform the map extra operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-mapextracollection"></a><!-- ccb-lua-function:CcbPlatformContent.MapExtraCollection --><code>ccb.content.MapExtraCollection(options)</code> | [<code>MapExtraCollectionDefinitionOptions</code>](#mapextracollectiondefinitionoptions) | Perform the map extra collection operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-martialart"></a><!-- ccb-lua-function:CcbPlatformContent.MartialArt --><code>ccb.content.MartialArt(options)</code> | [<code>MartialArtDefinitionOptions</code>](#martialartdefinitionoptions) | Perform the martial art operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-material"></a><!-- ccb-lua-function:CcbPlatformContent.Material --><code>ccb.content.Material(options)</code> | [<code>MaterialDefinitionOptions</code>](#materialdefinitionoptions) | Perform the material operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-migration"></a><!-- ccb-lua-function:CcbPlatformContent.Migration --><code>ccb.content.Migration(options)</code> | [<code>MigrationDefinitionOptions</code>](#migrationdefinitionoptions) | Perform the migration operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-mission"></a><!-- ccb-lua-function:CcbPlatformContent.Mission --><code>ccb.content.Mission(options)</code> | [<code>MissionDefinitionOptions</code>](#missiondefinitionoptions) | Perform the mission operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-monster"></a><!-- ccb-lua-function:CcbPlatformContent.Monster --><code>ccb.content.Monster(options)</code> | [<code>MonsterDefinitionOptions</code>](#monsterdefinitionoptions) | Perform the monster operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-monsteradjustment"></a><!-- ccb-lua-function:CcbPlatformContent.MonsterAdjustment --><code>ccb.content.MonsterAdjustment(options)</code> | [<code>MonsterAdjustmentDefinitionOptions</code>](#monsteradjustmentdefinitionoptions) | Perform the monster adjustment operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-monsterattack"></a><!-- ccb-lua-function:CcbPlatformContent.MonsterAttack --><code>ccb.content.MonsterAttack(options)</code> | [<code>MonsterAttackDefinitionOptions</code>](#monsterattackdefinitionoptions) | Perform the monster attack operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-monsterfaction"></a><!-- ccb-lua-function:CcbPlatformContent.MonsterFaction --><code>ccb.content.MonsterFaction(options)</code> | [<code>MonsterFactionDefinitionOptions</code>](#monsterfactiondefinitionoptions) | Perform the monster faction operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-monsterflag"></a><!-- ccb-lua-function:CcbPlatformContent.MonsterFlag --><code>ccb.content.MonsterFlag(options)</code> | [<code>MonsterFlagDefinitionOptions</code>](#monsterflagdefinitionoptions) | Perform the monster flag operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-monstergroup"></a><!-- ccb-lua-function:CcbPlatformContent.MonsterGroup --><code>ccb.content.MonsterGroup(options)</code> | [<code>MonsterGroupDefinitionOptions</code>](#monstergroupdefinitionoptions) | Perform the monster group operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-moodface"></a><!-- ccb-lua-function:CcbPlatformContent.MoodFace --><code>ccb.content.MoodFace(options)</code> | [<code>MoodFaceDefinitionOptions</code>](#moodfacedefinitionoptions) | Perform the mood face operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-moraletype"></a><!-- ccb-lua-function:CcbPlatformContent.MoraleType --><code>ccb.content.MoraleType(options)</code> | [<code>MoraleTypeDefinitionOptions</code>](#moraletypedefinitionoptions) | Perform the morale type operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-movementmode"></a><!-- ccb-lua-function:CcbPlatformContent.MovementMode --><code>ccb.content.MovementMode(options)</code> | [<code>MovementModeDefinitionOptions</code>](#movementmodedefinitionoptions) | Perform the movement mode operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-mutation"></a><!-- ccb-lua-function:CcbPlatformContent.Mutation --><code>ccb.content.Mutation(options)</code> | [<code>MutationDefinitionOptions</code>](#mutationdefinitionoptions) | Perform the mutation operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-mutationcategory"></a><!-- ccb-lua-function:CcbPlatformContent.MutationCategory --><code>ccb.content.MutationCategory(options)</code> | [<code>MutationCategoryDefinitionOptions</code>](#mutationcategorydefinitionoptions) | Perform the mutation category operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-mutationtype"></a><!-- ccb-lua-function:CcbPlatformContent.MutationType --><code>ccb.content.MutationType(options)</code> | [<code>MutationTypeDefinitionOptions</code>](#mutationtypedefinitionoptions) | Perform the mutation type operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-namedcolor"></a><!-- ccb-lua-function:CcbPlatformContent.NamedColor --><code>ccb.content.NamedColor(options)</code> | [<code>NamedColorDefinitionOptions</code>](#namedcolordefinitionoptions) | Perform the named color operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-nestedrecipecategory"></a><!-- ccb-lua-function:CcbPlatformContent.NestedRecipeCategory --><code>ccb.content.NestedRecipeCategory(options)</code> | [<code>NestedRecipeCategoryDefinitionOptions</code>](#nestedrecipecategorydefinitionoptions) | Perform the nested recipe category operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-npc"></a><!-- ccb-lua-function:CcbPlatformContent.Npc --><code>ccb.content.Npc(options)</code> | [<code>NpcDefinitionOptions</code>](#npcdefinitionoptions) | Perform the npc operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-npcclass"></a><!-- ccb-lua-function:CcbPlatformContent.NpcClass --><code>ccb.content.NpcClass(options)</code> | [<code>NpcClassDefinitionOptions</code>](#npcclassdefinitionoptions) | Perform the npc class operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-omtplaceholder"></a><!-- ccb-lua-function:CcbPlatformContent.OmtPlaceholder --><code>ccb.content.OmtPlaceholder(options)</code> | [<code>OmtPlaceholderDefinitionOptions</code>](#omtplaceholderdefinitionoptions) | Perform the omt placeholder operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-optionslider"></a><!-- ccb-lua-function:CcbPlatformContent.OptionSlider --><code>ccb.content.OptionSlider(options)</code> | [<code>OptionSliderDefinitionOptions</code>](#optionsliderdefinitionoptions) | Perform the option slider operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-overlayorder"></a><!-- ccb-lua-function:CcbPlatformContent.OverlayOrder --><code>ccb.content.OverlayOrder()</code> | — | Perform the overlay order operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-overmapconnection"></a><!-- ccb-lua-function:CcbPlatformContent.OvermapConnection --><code>ccb.content.OvermapConnection(options)</code> | [<code>OvermapConnectionDefinitionOptions</code>](#overmapconnectiondefinitionoptions) | Perform the overmap connection operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-overmaplandusecode"></a><!-- ccb-lua-function:CcbPlatformContent.OvermapLandUseCode --><code>ccb.content.OvermapLandUseCode(options)</code> | [<code>OvermapLandUseCodeDefinitionOptions</code>](#overmaplandusecodedefinitionoptions) | Perform the overmap land use code operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-overmaplocation"></a><!-- ccb-lua-function:CcbPlatformContent.OvermapLocation --><code>ccb.content.OvermapLocation(options)</code> | [<code>OvermapLocationDefinitionOptions</code>](#overmaplocationdefinitionoptions) | Perform the overmap location operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-overmapspecial"></a><!-- ccb-lua-function:CcbPlatformContent.OvermapSpecial --><code>ccb.content.OvermapSpecial(options)</code> | [<code>OvermapSpecialDefinitionOptions</code>](#overmapspecialdefinitionoptions) | Perform the overmap special operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-overmapterrain"></a><!-- ccb-lua-function:CcbPlatformContent.OvermapTerrain --><code>ccb.content.OvermapTerrain(options)</code> | [<code>OvermapTerrainDefinitionOptions</code>](#overmapterraindefinitionoptions) | Perform the overmap terrain operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-overmapvision"></a><!-- ccb-lua-function:CcbPlatformContent.OvermapVision --><code>ccb.content.OvermapVision(options)</code> | [<code>OvermapVisionDefinitionOptions</code>](#overmapvisiondefinitionoptions) | Perform the overmap vision operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-plantlifecycle"></a><!-- ccb-lua-function:CcbPlatformContent.PlantLifecycle --><code>ccb.content.PlantLifecycle(options)</code> | <code>CcbLuaValue</code> | Perform the plant lifecycle operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-playlist"></a><!-- ccb-lua-function:CcbPlatformContent.Playlist --><code>ccb.content.Playlist(options)</code> | [<code>PlaylistDefinitionOptions</code>](#playlistdefinitionoptions) | Perform the playlist operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-postprocessgenerator"></a><!-- ccb-lua-function:CcbPlatformContent.PostProcessGenerator --><code>ccb.content.PostProcessGenerator(options)</code> | <code>CcbLuaValue</code> | Perform the post process generator operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-profession"></a><!-- ccb-lua-function:CcbPlatformContent.Profession --><code>ccb.content.Profession(options)</code> | [<code>ProfessionDefinitionOptions</code>](#professiondefinitionoptions) | Perform the profession operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-professiongroup"></a><!-- ccb-lua-function:CcbPlatformContent.ProfessionGroup --><code>ccb.content.ProfessionGroup(options)</code> | [<code>ProfessionGroupDefinitionOptions</code>](#professiongroupdefinitionoptions) | Perform the profession group operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-professionitembonus"></a><!-- ccb-lua-function:CcbPlatformContent.ProfessionItemBonus --><code>ccb.content.ProfessionItemBonus(options)</code> | <code>CcbLuaValue</code> | Perform the profession item bonus operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-professionitemsubstitution"></a><!-- ccb-lua-function:CcbPlatformContent.ProfessionItemSubstitution --><code>ccb.content.ProfessionItemSubstitution(options)</code> | <code>CcbLuaValue</code> | Perform the profession item substitution operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-proficiency"></a><!-- ccb-lua-function:CcbPlatformContent.Proficiency --><code>ccb.content.Proficiency(options)</code> | [<code>ProficiencyDefinitionOptions</code>](#proficiencydefinitionoptions) | Perform the proficiency operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-proficiencycategory"></a><!-- ccb-lua-function:CcbPlatformContent.ProficiencyCategory --><code>ccb.content.ProficiencyCategory(options)</code> | [<code>ProficiencyCategoryDefinitionOptions</code>](#proficiencycategorydefinitionoptions) | Perform the proficiency category operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-recipe"></a><!-- ccb-lua-function:CcbPlatformContent.Recipe --><code>ccb.content.Recipe(options)</code> | [<code>RecipeDefinitionOptions</code>](#recipedefinitionoptions) | Perform the recipe operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-recipecategory"></a><!-- ccb-lua-function:CcbPlatformContent.RecipeCategory --><code>ccb.content.RecipeCategory(options)</code> | [<code>RecipeCategoryDefinitionOptions</code>](#recipecategorydefinitionoptions) | Perform the recipe category operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-recipegroup"></a><!-- ccb-lua-function:CcbPlatformContent.RecipeGroup --><code>ccb.content.RecipeGroup(options)</code> | [<code>RecipeGroupDefinitionOptions</code>](#recipegroupdefinitionoptions) | Perform the recipe group operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-regionsettings"></a><!-- ccb-lua-function:CcbPlatformContent.RegionSettings --><code>ccb.content.RegionSettings(options)</code> | [<code>RegionSettingsDefinitionOptions</code>](#regionsettingsdefinitionoptions) | Perform the region settings operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-regionsettingscity"></a><!-- ccb-lua-function:CcbPlatformContent.RegionSettingsCity --><code>ccb.content.RegionSettingsCity(options)</code> | [<code>RegionSettingsCityDefinitionOptions</code>](#regionsettingscitydefinitionoptions) | Perform the region settings city operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-regionsettingsforest"></a><!-- ccb-lua-function:CcbPlatformContent.RegionSettingsForest --><code>ccb.content.RegionSettingsForest(options)</code> | [<code>RegionSettingsForestDefinitionOptions</code>](#regionsettingsforestdefinitionoptions) | Perform the region settings forest operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-regionsettingsforestmapgen"></a><!-- ccb-lua-function:CcbPlatformContent.RegionSettingsForestMapgen --><code>ccb.content.RegionSettingsForestMapgen(options)</code> | [<code>RegionSettingsForestMapgenDefinitionOptions</code>](#regionsettingsforestmapgendefinitionoptions) | Perform the region settings forest mapgen operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-regionsettingsforesttrail"></a><!-- ccb-lua-function:CcbPlatformContent.RegionSettingsForestTrail --><code>ccb.content.RegionSettingsForestTrail(options)</code> | [<code>RegionSettingsForestTrailDefinitionOptions</code>](#regionsettingsforesttraildefinitionoptions) | Perform the region settings forest trail operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-regionsettingshighway"></a><!-- ccb-lua-function:CcbPlatformContent.RegionSettingsHighway --><code>ccb.content.RegionSettingsHighway(options)</code> | [<code>RegionSettingsHighwayDefinitionOptions</code>](#regionsettingshighwaydefinitionoptions) | Perform the region settings highway operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-regionsettingslake"></a><!-- ccb-lua-function:CcbPlatformContent.RegionSettingsLake --><code>ccb.content.RegionSettingsLake(options)</code> | [<code>RegionSettingsLakeDefinitionOptions</code>](#regionsettingslakedefinitionoptions) | Perform the region settings lake operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-regionsettingsmapextras"></a><!-- ccb-lua-function:CcbPlatformContent.RegionSettingsMapExtras --><code>ccb.content.RegionSettingsMapExtras(options)</code> | [<code>RegionSettingsMapExtrasDefinitionOptions</code>](#regionsettingsmapextrasdefinitionoptions) | Perform the region settings map extras operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-regionsettingsocean"></a><!-- ccb-lua-function:CcbPlatformContent.RegionSettingsOcean --><code>ccb.content.RegionSettingsOcean(options)</code> | [<code>RegionSettingsOceanDefinitionOptions</code>](#regionsettingsoceandefinitionoptions) | Perform the region settings ocean operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-regionsettingsravine"></a><!-- ccb-lua-function:CcbPlatformContent.RegionSettingsRavine --><code>ccb.content.RegionSettingsRavine(options)</code> | [<code>RegionSettingsRavineDefinitionOptions</code>](#regionsettingsravinedefinitionoptions) | Perform the region settings ravine operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-regionsettingsriver"></a><!-- ccb-lua-function:CcbPlatformContent.RegionSettingsRiver --><code>ccb.content.RegionSettingsRiver(options)</code> | [<code>RegionSettingsRiverDefinitionOptions</code>](#regionsettingsriverdefinitionoptions) | Perform the region settings river operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-regionsettingsterrainfurniture"></a><!-- ccb-lua-function:CcbPlatformContent.RegionSettingsTerrainFurniture --><code>ccb.content.RegionSettingsTerrainFurniture(options)</code> | [<code>RegionSettingsTerrainFurnitureDefinitionOptions</code>](#regionsettingsterrainfurnituredefinitionoptions) | Perform the region settings terrain furniture operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-regionterrainfurniture"></a><!-- ccb-lua-function:CcbPlatformContent.RegionTerrainFurniture --><code>ccb.content.RegionTerrainFurniture(options)</code> | [<code>RegionTerrainFurnitureDefinitionOptions</code>](#regionterrainfurnituredefinitionoptions) | Perform the region terrain furniture operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-relicprocgen"></a><!-- ccb-lua-function:CcbPlatformContent.RelicProcgen --><code>ccb.content.RelicProcgen(options)</code> | <code>CcbLuaValue</code> | Perform the relic procgen operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-requirement"></a><!-- ccb-lua-function:CcbPlatformContent.Requirement --><code>ccb.content.Requirement(options)</code> | [<code>RequirementDefinitionOptions</code>](#requirementdefinitionoptions) | Perform the requirement operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-rotatablesymbol"></a><!-- ccb-lua-function:CcbPlatformContent.RotatableSymbol --><code>ccb.content.RotatableSymbol(options)</code> | [<code>RotatableSymbolDefinitionOptions</code>](#rotatablesymboldefinitionoptions) | Perform the rotatable symbol operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-scenario"></a><!-- ccb-lua-function:CcbPlatformContent.Scenario --><code>ccb.content.Scenario(options)</code> | [<code>ScenarioDefinitionOptions</code>](#scenariodefinitionoptions) | Perform the scenario operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-scenttype"></a><!-- ccb-lua-function:CcbPlatformContent.ScentType --><code>ccb.content.ScentType(options)</code> | [<code>ScentTypeDefinitionOptions</code>](#scenttypedefinitionoptions) | Perform the scent type operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-score"></a><!-- ccb-lua-function:CcbPlatformContent.Score --><code>ccb.content.Score(options)</code> | [<code>ScoreDefinitionOptions</code>](#scoredefinitionoptions) | Perform the score operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-shopkeeperblacklist"></a><!-- ccb-lua-function:CcbPlatformContent.ShopkeeperBlacklist --><code>ccb.content.ShopkeeperBlacklist(options)</code> | [<code>ShopkeeperDefinitionOptions</code>](#shopkeeperdefinitionoptions) | Perform the shopkeeper blacklist operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-shopkeeperconsumptionrates"></a><!-- ccb-lua-function:CcbPlatformContent.ShopkeeperConsumptionRates --><code>ccb.content.ShopkeeperConsumptionRates(options)</code> | [<code>ShopkeeperDefinitionOptions</code>](#shopkeeperdefinitionoptions) | Perform the shopkeeper consumption rates operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-shopkeeperwhitelist"></a><!-- ccb-lua-function:CcbPlatformContent.ShopkeeperWhitelist --><code>ccb.content.ShopkeeperWhitelist(options)</code> | [<code>ShopkeeperDefinitionOptions</code>](#shopkeeperdefinitionoptions) | Perform the shopkeeper whitelist operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-skill"></a><!-- ccb-lua-function:CcbPlatformContent.Skill --><code>ccb.content.Skill(options)</code> | [<code>SkillDefinitionOptions</code>](#skilldefinitionoptions) | Perform the skill operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-skilldisplay"></a><!-- ccb-lua-function:CcbPlatformContent.SkillDisplay --><code>ccb.content.SkillDisplay(options)</code> | [<code>SkillDisplayDefinitionOptions</code>](#skilldisplaydefinitionoptions) | Perform the skill display operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-snippetcategory"></a><!-- ccb-lua-function:CcbPlatformContent.SnippetCategory --><code>ccb.content.SnippetCategory(options)</code> | [<code>SnippetCategoryDefinitionOptions</code>](#snippetcategorydefinitionoptions) | Perform the snippet category operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-soundeffect"></a><!-- ccb-lua-function:CcbPlatformContent.SoundEffect --><code>ccb.content.SoundEffect(options)</code> | [<code>SoundEffectDefinitionOptions</code>](#soundeffectdefinitionoptions) | Perform the sound effect operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-soundeffectpreload"></a><!-- ccb-lua-function:CcbPlatformContent.SoundEffectPreload --><code>ccb.content.SoundEffectPreload(options)</code> | [<code>SoundEffectPreloadDefinitionOptions</code>](#soundeffectpreloaddefinitionoptions) | Perform the sound effect preload operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-species"></a><!-- ccb-lua-function:CcbPlatformContent.Species --><code>ccb.content.Species(options)</code> | [<code>SpeciesDefinitionOptions</code>](#speciesdefinitionoptions) | Perform the species operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-speechpool"></a><!-- ccb-lua-function:CcbPlatformContent.SpeechPool --><code>ccb.content.SpeechPool(options)</code> | [<code>SpeechPoolDefinitionOptions</code>](#speechpooldefinitionoptions) | Perform the speech pool operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-speeddescription"></a><!-- ccb-lua-function:CcbPlatformContent.SpeedDescription --><code>ccb.content.SpeedDescription(options)</code> | [<code>SpeedDescriptionDefinitionOptions</code>](#speeddescriptiondefinitionoptions) | Perform the speed description operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-spell"></a><!-- ccb-lua-function:CcbPlatformContent.Spell --><code>ccb.content.Spell(options)</code> | [<code>SpellDefinitionOptions</code>](#spelldefinitionoptions) | Perform the spell operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-startlocation"></a><!-- ccb-lua-function:CcbPlatformContent.StartLocation --><code>ccb.content.StartLocation(options)</code> | [<code>StartLocationDefinitionOptions</code>](#startlocationdefinitionoptions) | Perform the start location operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-subbodypart"></a><!-- ccb-lua-function:CcbPlatformContent.SubBodyPart --><code>ccb.content.SubBodyPart(options)</code> | [<code>SubBodyPartDefinitionOptions</code>](#subbodypartdefinitionoptions) | Perform the sub body part operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-technique"></a><!-- ccb-lua-function:CcbPlatformContent.Technique --><code>ccb.content.Technique(options)</code> | [<code>TechniqueDefinitionOptions</code>](#techniquedefinitionoptions) | Perform the technique operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-terrain"></a><!-- ccb-lua-function:CcbPlatformContent.Terrain --><code>ccb.content.Terrain(options)</code> | [<code>TerrainDefinitionOptions</code>](#terraindefinitionoptions) | Perform the terrain operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-terraintransform"></a><!-- ccb-lua-function:CcbPlatformContent.TerrainTransform --><code>ccb.content.TerrainTransform(options)</code> | <code>CcbLuaValue</code> | Perform the terrain transform operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-toolquality"></a><!-- ccb-lua-function:CcbPlatformContent.ToolQuality --><code>ccb.content.ToolQuality(options)</code> | [<code>ToolQualityDefinitionOptions</code>](#toolqualitydefinitionoptions) | Perform the tool quality operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-traitgroup"></a><!-- ccb-lua-function:CcbPlatformContent.TraitGroup --><code>ccb.content.TraitGroup(options)</code> | [<code>TraitGroupDefinitionOptions</code>](#traitgroupdefinitionoptions) | Perform the trait group operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-trap"></a><!-- ccb-lua-function:CcbPlatformContent.Trap --><code>ccb.content.Trap(options)</code> | [<code>TrapDefinitionOptions</code>](#trapdefinitionoptions) | Perform the trap operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-vehicle"></a><!-- ccb-lua-function:CcbPlatformContent.Vehicle --><code>ccb.content.Vehicle(options)</code> | [<code>VehicleDefinitionOptions</code>](#vehicledefinitionoptions) | Perform the vehicle operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-vehiclecolorpalette"></a><!-- ccb-lua-function:CcbPlatformContent.VehicleColorPalette --><code>ccb.content.VehicleColorPalette(options)</code> | [<code>VehicleColorPaletteDefinitionOptions</code>](#vehiclecolorpalettedefinitionoptions) | Perform the vehicle color palette operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-vehiclegroup"></a><!-- ccb-lua-function:CcbPlatformContent.VehicleGroup --><code>ccb.content.VehicleGroup(options)</code> | [<code>VehicleGroupDefinitionOptions</code>](#vehiclegroupdefinitionoptions) | Perform the vehicle group operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-vehiclepart"></a><!-- ccb-lua-function:CcbPlatformContent.VehiclePart --><code>ccb.content.VehiclePart(options)</code> | [<code>VehiclePartDefinitionOptions</code>](#vehiclepartdefinitionoptions) | Perform the vehicle part operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-vehiclepartcategory"></a><!-- ccb-lua-function:CcbPlatformContent.VehiclePartCategory --><code>ccb.content.VehiclePartCategory(options)</code> | [<code>VehiclePartCategoryDefinitionOptions</code>](#vehiclepartcategorydefinitionoptions) | Perform the vehicle part category operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-vehiclepartlocation"></a><!-- ccb-lua-function:CcbPlatformContent.VehiclePartLocation --><code>ccb.content.VehiclePartLocation(options)</code> | [<code>VehiclePartLocationDefinitionOptions</code>](#vehiclepartlocationdefinitionoptions) | Perform the vehicle part location operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-vehicleplacement"></a><!-- ccb-lua-function:CcbPlatformContent.VehiclePlacement --><code>ccb.content.VehiclePlacement(options)</code> | <code>CcbLuaValue</code> | Perform the vehicle placement operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-vehiclespawn"></a><!-- ccb-lua-function:CcbPlatformContent.VehicleSpawn --><code>ccb.content.VehicleSpawn(options)</code> | <code>CcbLuaValue</code> | Perform the vehicle spawn operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-vitamin"></a><!-- ccb-lua-function:CcbPlatformContent.Vitamin --><code>ccb.content.Vitamin(options)</code> | [<code>VitaminDefinitionOptions</code>](#vitamindefinitionoptions) | Perform the vitamin operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-weakpointset"></a><!-- ccb-lua-function:CcbPlatformContent.WeakpointSet --><code>ccb.content.WeakpointSet(options)</code> | [<code>WeakpointSetDefinitionOptions</code>](#weakpointsetdefinitionoptions) | Perform the weakpoint set operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-weaponcategory"></a><!-- ccb-lua-function:CcbPlatformContent.WeaponCategory --><code>ccb.content.WeaponCategory(options)</code> | [<code>WeaponCategoryDefinitionOptions</code>](#weaponcategorydefinitionoptions) | Perform the weapon category operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-weathergenerator"></a><!-- ccb-lua-function:CcbPlatformContent.WeatherGenerator --><code>ccb.content.WeatherGenerator(options)</code> | [<code>WeatherGeneratorDefinitionOptions</code>](#weathergeneratordefinitionoptions) | Perform the weather generator operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-weathertype"></a><!-- ccb-lua-function:CcbPlatformContent.WeatherType --><code>ccb.content.WeatherType(options)</code> | [<code>WeatherTypeDefinitionOptions</code>](#weathertypedefinitionoptions) | Perform the weather type operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-widget"></a><!-- ccb-lua-function:CcbPlatformContent.Widget --><code>ccb.content.Widget(options)</code> | [<code>WidgetDefinitionOptions</code>](#widgetdefinitionoptions) | Perform the widget operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-wound"></a><!-- ccb-lua-function:CcbPlatformContent.Wound --><code>ccb.content.Wound(options)</code> | [<code>WoundDefinitionOptions</code>](#wounddefinitionoptions) | Perform the wound operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-woundfix"></a><!-- ccb-lua-function:CcbPlatformContent.WoundFix --><code>ccb.content.WoundFix(options)</code> | [<code>WoundFixDefinitionOptions</code>](#woundfixdefinitionoptions) | Perform the wound fix operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-zonetype"></a><!-- ccb-lua-function:CcbPlatformContent.ZoneType --><code>ccb.content.ZoneType(options)</code> | [<code>ZoneTypeDefinitionOptions</code>](#zonetypedefinitionoptions) | Perform the zone type operation on `CcbPlatformContent`. |

#### `define_*` Static Configs (`.data.lua`) (70)

Call `define_*` directly inside `*.data.lua` static data files (no `add(...)` needed):

```lua
local ccb = require("ccb")
-- define_* registers a static table directly in .data.lua without add(...)
ccb.content.define_ascii_art {
    id = "my_badge",
    lines = { "<color_c_light_blue>[CCB]</color>" },
}
```

| Function | Options / Input | Summary |
| --- | --- | --- |
| <a id="ccbplatformcontent-define_achievement"></a><!-- ccb-lua-function:CcbPlatformContent.define_achievement --><code>ccb.content.define_achievement(options)</code> | [<code>StaticAchievementOptions</code>](class-index.md#staticachievementoptions) | Load a tracked achievement at its position in Mod data order. |
| <a id="ccbplatformcontent-define_addiction_type"></a><!-- ccb-lua-function:CcbPlatformContent.define_addiction_type --><code>ccb.content.define_addiction_type(options)</code> | [<code>StaticAddictionTypeOptions</code>](class-index.md#staticaddictiontypeoptions) | Define a static addiction type during ordered data loading. |
| <a id="ccbplatformcontent-define_ammunition_type"></a><!-- ccb-lua-function:CcbPlatformContent.define_ammunition_type --><code>ccb.content.define_ammunition_type(options)</code> | [<code>OrderedAmmunitionTypeOptions</code>](#orderedammunitiontypeoptions) | Perform the define ammunition type operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-define_ascii_art"></a><!-- ccb-lua-function:CcbPlatformContent.define_ascii_art --><code>ccb.content.define_ascii_art(options)</code> | [<code>StaticAsciiArtOptions</code>](class-index.md#staticasciiartoptions) | Define ASCII art in file order during ordered data loading. |
| <a id="ccbplatformcontent-define_camp_migration"></a><!-- ccb-lua-function:CcbPlatformContent.define_camp_migration --><code>ccb.content.define_camp_migration(options)</code> | [<code>CampMigrationOptions</code>](services-npcs.md#campmigrationoptions) | Perform the define camp migration operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-define_character_modifier"></a><!-- ccb-lua-function:CcbPlatformContent.define_character_modifier --><code>ccb.content.define_character_modifier(options)</code> | [<code>NativeCharacterModifierOptions</code>](class-index.md#nativecharactermodifieroptions) | Perform the define character modifier operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-define_city_building"></a><!-- ccb-lua-function:CcbPlatformContent.define_city_building --><code>ccb.content.define_city_building(options)</code> | [<code>StaticCityBuildingOptions</code>](class-index.md#staticcitybuildingoptions) | Define a city building in file order during ordered data loading. |
| <a id="ccbplatformcontent-define_climate_station"></a><!-- ccb-lua-function:CcbPlatformContent.define_climate_station --><code>ccb.content.define_climate_station(options)</code> | [<code>ClimateStationOptions</code>](class-index.md#climatestationoptions) | Perform the define climate station operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-define_conduct"></a><!-- ccb-lua-function:CcbPlatformContent.define_conduct --><code>ccb.content.define_conduct(options)</code> | [<code>StaticAchievementOptions</code>](class-index.md#staticachievementoptions) | Load a tracked conduct at its position in Mod data order. |
| <a id="ccbplatformcontent-define_construction"></a><!-- ccb-lua-function:CcbPlatformContent.define_construction --><code>ccb.content.define_construction(options)</code> | [<code>StaticConstructionOptions</code>](class-index.md#staticconstructionoptions) | Define a construction and its inline requirements in ordered data. |
| <a id="ccbplatformcontent-define_dialogue_topic"></a><!-- ccb-lua-function:CcbPlatformContent.define_dialogue_topic --><code>ccb.content.define_dialogue_topic(options)</code> | [<code>StaticDialogueTopicOptions</code>](dialogue.md#staticdialoguetopicoptions) | Contribute dialogue in native Mod data order, appending to existing topics with the same id. |
| <a id="ccbplatformcontent-define_external_option"></a><!-- ccb-lua-function:CcbPlatformContent.define_external_option --><code>ccb.content.define_external_option(options)</code> | [<code>ExternalOptionDefinitionOptions</code>](#externaloptiondefinitionoptions) | Set the initial value and native type of an external option during ordered data loading. |
| <a id="ccbplatformcontent-define_fault"></a><!-- ccb-lua-function:CcbPlatformContent.define_fault --><code>ccb.content.define_fault(options)</code> | [<code>StaticFaultOptions</code>](class-index.md#staticfaultoptions) | Define a fault at its position during ordered data loading. |
| <a id="ccbplatformcontent-define_fault_fix"></a><!-- ccb-lua-function:CcbPlatformContent.define_fault_fix --><code>ccb.content.define_fault_fix(options)</code> | [<code>StaticFaultFixOptions</code>](class-index.md#staticfaultfixoptions) | Define a repair at its position during ordered data loading. |
| <a id="ccbplatformcontent-define_field_type"></a><!-- ccb-lua-function:CcbPlatformContent.define_field_type --><code>ccb.content.define_field_type(options)</code> | [<code>StaticFieldTypeOptions</code>](class-index.md#staticfieldtypeoptions) | Define a field at its position during ordered data loading. |
| <a id="ccbplatformcontent-define_fixed_overmap_special"></a><!-- ccb-lua-function:CcbPlatformContent.define_fixed_overmap_special --><code>ccb.content.define_fixed_overmap_special(options)</code> | [<code>StaticFixedOvermapSpecialOptions</code>](class-index.md#staticfixedovermapspecialoptions) | Define a fixed-layout overmap special in file order during ordered data loading. |
| <a id="ccbplatformcontent-define_forest_biome_component"></a><!-- ccb-lua-function:CcbPlatformContent.define_forest_biome_component --><code>ccb.content.define_forest_biome_component(options)</code> | [<code>StaticForestBiomeComponent</code>](class-index.md#staticforestbiomecomponent) | Perform the define forest biome component operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-define_forest_biome_mapgen"></a><!-- ccb-lua-function:CcbPlatformContent.define_forest_biome_mapgen --><code>ccb.content.define_forest_biome_mapgen(options)</code> | [<code>StaticForestBiomeMapgen</code>](class-index.md#staticforestbiomemapgen) | Perform the define forest biome mapgen operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-define_furniture"></a><!-- ccb-lua-function:CcbPlatformContent.define_furniture --><code>ccb.content.define_furniture(options)</code> | [<code>StaticFurnitureOptions</code>](class-index.md#staticfurnitureoptions) | Define native furniture in ordered data. |
| <a id="ccbplatformcontent-define_harvest"></a><!-- ccb-lua-function:CcbPlatformContent.define_harvest --><code>ccb.content.define_harvest(options)</code> | [<code>StaticHarvestOptions</code>](class-index.md#staticharvestoptions) | Define or extend a harvest list in ordered data. |
| <a id="ccbplatformcontent-define_item"></a><!-- ccb-lua-function:CcbPlatformContent.define_item --><code>ccb.content.define_item(options)</code> | [<code>StaticItemOptions</code>](class-index.md#staticitemoptions) | Register an item in the Mod's ordered data load, preserving native inheritance and finalization. |
| <a id="ccbplatformcontent-define_item_action"></a><!-- ccb-lua-function:CcbPlatformContent.define_item_action --><code>ccb.content.define_item_action(options)</code> | [<code>ItemActionDefinitionOptions</code>](#itemactiondefinitionoptions) | Define an item action name at its ordered position during native content loading. |
| <a id="ccbplatformcontent-define_magic_type"></a><!-- ccb-lua-function:CcbPlatformContent.define_magic_type --><code>ccb.content.define_magic_type(options)</code> | [<code>OrderedMagicType</code>](#orderedmagictype) | Perform the define magic type operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-define_map_extra"></a><!-- ccb-lua-function:CcbPlatformContent.define_map_extra --><code>ccb.content.define_map_extra(options)</code> | [<code>OrderedMapExtraOptions</code>](#orderedmapextraoptions) | Perform the define map extra operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-define_map_extra_collection"></a><!-- ccb-lua-function:CcbPlatformContent.define_map_extra_collection --><code>ccb.content.define_map_extra_collection(options)</code> | [<code>OrderedMapExtraCollectionOptions</code>](#orderedmapextracollectionoptions) | Perform the define map extra collection operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-define_mapgen"></a><!-- ccb-lua-function:CcbPlatformContent.define_mapgen --><code>ccb.content.define_mapgen(options)</code> | [<code>StaticMapgenDefinitionOptions</code>](#staticmapgendefinitionoptions) | Register mapgen during the Mod's ordered data load. |
| <a id="ccbplatformcontent-define_mapgen_palette"></a><!-- ccb-lua-function:CcbPlatformContent.define_mapgen_palette --><code>ccb.content.define_mapgen_palette(options)</code> | [<code>StaticMapgenPaletteOptions</code>](class-index.md#staticmapgenpaletteoptions) | Register a palette during the Mod's ordered data load. |
| <a id="ccbplatformcontent-define_martial_art"></a><!-- ccb-lua-function:CcbPlatformContent.define_martial_art --><code>ccb.content.define_martial_art(options)</code> | [<code>StaticMartialArtOptions</code>](class-index.md#staticmartialartoptions) | Load a martial art style in file order during ordered data loading. |
| <a id="ccbplatformcontent-define_mission"></a><!-- ccb-lua-function:CcbPlatformContent.define_mission --><code>ccb.content.define_mission(options)</code> | [<code>StaticMissionOptions</code>](class-index.md#staticmissionoptions) | Load a mission type at its position in native content order. |
| <a id="ccbplatformcontent-define_mod_migration"></a><!-- ccb-lua-function:CcbPlatformContent.define_mod_migration --><code>ccb.content.define_mod_migration(options)</code> | [<code>ModMigrationDefinitionOptions</code>](#modmigrationdefinitionoptions) | Perform the define mod migration operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-define_monster"></a><!-- ccb-lua-function:CcbPlatformContent.define_monster --><code>ccb.content.define_monster(options)</code> | [<code>StaticMonsterOptions</code>](class-index.md#staticmonsteroptions) | Register a monster during ordered Mod data loading, using native inheritance and finalization. |
| <a id="ccbplatformcontent-define_monster_attack"></a><!-- ccb-lua-function:CcbPlatformContent.define_monster_attack --><code>ccb.content.define_monster_attack(options)</code> | [<code>StaticMonsterAttackOverride</code>](class-index.md#staticmonsterattackoverride) | Register a monster attack in file order so later monster definitions can clone and override it. |
| <a id="ccbplatformcontent-define_monster_faction"></a><!-- ccb-lua-function:CcbPlatformContent.define_monster_faction --><code>ccb.content.define_monster_faction(options)</code> | [<code>StaticMonsterFactionOptions</code>](class-index.md#staticmonsterfactionoptions) | Define a monster faction in file order during ordered data loading. |
| <a id="ccbplatformcontent-define_mutable_overmap_special"></a><!-- ccb-lua-function:CcbPlatformContent.define_mutable_overmap_special --><code>ccb.content.define_mutable_overmap_special(options)</code> | [<code>StaticMutableOvermapSpecialOptions</code>](class-index.md#staticmutableovermapspecialoptions) | Define a mutable overmap special in file order during ordered data loading. |
| <a id="ccbplatformcontent-define_mutation"></a><!-- ccb-lua-function:CcbPlatformContent.define_mutation --><code>ccb.content.define_mutation(options)</code> | [<code>StaticMutationOptions</code>](class-index.md#staticmutationoptions) | Register a mutation during ordered Mod data loading, preserving native inheritance. |
| <a id="ccbplatformcontent-define_mutation_type"></a><!-- ccb-lua-function:CcbPlatformContent.define_mutation_type --><code>ccb.content.define_mutation_type(options)</code> | [<code>StaticMutationTypeOptions</code>](class-index.md#staticmutationtypeoptions) | Define a mutation type in file order during ordered data loading. |
| <a id="ccbplatformcontent-define_npc"></a><!-- ccb-lua-function:CcbPlatformContent.define_npc --><code>ccb.content.define_npc(options)</code> | [<code>StaticNpcOptions</code>](class-index.md#staticnpcoptions) | Define an NPC template at its ordered position during native content loading. |
| <a id="ccbplatformcontent-define_npc_class"></a><!-- ccb-lua-function:CcbPlatformContent.define_npc_class --><code>ccb.content.define_npc_class(options)</code> | [<code>StaticNpcClassOptions</code>](class-index.md#staticnpcclassoptions) | Define an NPC class at its ordered position during native content loading. |
| <a id="ccbplatformcontent-define_overmap_terrain"></a><!-- ccb-lua-function:CcbPlatformContent.define_overmap_terrain --><code>ccb.content.define_overmap_terrain(options)</code> | [<code>StaticOvermapTerrainOptions</code>](class-index.md#staticovermapterrainoptions) | Define an overmap terrain or inheritance template at the Mod's native data load position. |
| <a id="ccbplatformcontent-define_pet_slot"></a><!-- ccb-lua-function:CcbPlatformContent.define_pet_slot --><code>ccb.content.define_pet_slot(options)</code> | [<code>StaticPetSlotOptions</code>](class-index.md#staticpetslotoptions) | Define a pet equipment slot in file order during ordered data loading. |
| <a id="ccbplatformcontent-define_profession"></a><!-- ccb-lua-function:CcbPlatformContent.define_profession --><code>ccb.content.define_profession(options)</code> | [<code>StaticProfessionOptions</code>](class-index.md#staticprofessionoptions) | Define a profession or hobby at its ordered position during native content loading. |
| <a id="ccbplatformcontent-define_proficiency"></a><!-- ccb-lua-function:CcbPlatformContent.define_proficiency --><code>ccb.content.define_proficiency(options)</code> | [<code>StaticProficiencyOptions</code>](class-index.md#staticproficiencyoptions) | Define a proficiency at its ordered position during native content loading. |
| <a id="ccbplatformcontent-define_proficiency_category"></a><!-- ccb-lua-function:CcbPlatformContent.define_proficiency_category --><code>ccb.content.define_proficiency_category(options)</code> | [<code>StaticProficiencyCategoryOptions</code>](class-index.md#staticproficiencycategoryoptions) | Define a proficiency category at its ordered position during native content loading. |
| <a id="ccbplatformcontent-define_recipe_category"></a><!-- ccb-lua-function:CcbPlatformContent.define_recipe_category --><code>ccb.content.define_recipe_category(options)</code> | [<code>StaticRecipeCategoryOptions</code>](class-index.md#staticrecipecategoryoptions) | Define or extend a crafting recipe category during ordered data loading. |
| <a id="ccbplatformcontent-define_region_settings_forest"></a><!-- ccb-lua-function:CcbPlatformContent.define_region_settings_forest --><code>ccb.content.define_region_settings_forest(options)</code> | [<code>OrderedRegionSettingsForest</code>](#orderedregionsettingsforest) | Perform the define region settings forest operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-define_region_settings_forest_mapgen"></a><!-- ccb-lua-function:CcbPlatformContent.define_region_settings_forest_mapgen --><code>ccb.content.define_region_settings_forest_mapgen(options)</code> | [<code>OrderedRegionSettingsForestMapgen</code>](#orderedregionsettingsforestmapgen) | Perform the define region settings forest mapgen operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-define_region_settings_forest_trail"></a><!-- ccb-lua-function:CcbPlatformContent.define_region_settings_forest_trail --><code>ccb.content.define_region_settings_forest_trail(options)</code> | [<code>OrderedRegionSettingsForestTrail</code>](#orderedregionsettingsforesttrail) | Perform the define region settings forest trail operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-define_region_settings_lake"></a><!-- ccb-lua-function:CcbPlatformContent.define_region_settings_lake --><code>ccb.content.define_region_settings_lake(options)</code> | [<code>OrderedRegionSettingsLake</code>](#orderedregionsettingslake) | Perform the define region settings lake operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-define_region_settings_map_extras"></a><!-- ccb-lua-function:CcbPlatformContent.define_region_settings_map_extras --><code>ccb.content.define_region_settings_map_extras(options)</code> | [<code>OrderedRegionSettingsMapExtras</code>](#orderedregionsettingsmapextras) | Perform the define region settings map extras operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-define_region_settings_ocean"></a><!-- ccb-lua-function:CcbPlatformContent.define_region_settings_ocean --><code>ccb.content.define_region_settings_ocean(options)</code> | [<code>OrderedRegionSettingsOcean</code>](#orderedregionsettingsocean) | Perform the define region settings ocean operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-define_region_settings_ravine"></a><!-- ccb-lua-function:CcbPlatformContent.define_region_settings_ravine --><code>ccb.content.define_region_settings_ravine(options)</code> | [<code>OrderedRegionSettingsRavine</code>](#orderedregionsettingsravine) | Perform the define region settings ravine operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-define_region_settings_river"></a><!-- ccb-lua-function:CcbPlatformContent.define_region_settings_river --><code>ccb.content.define_region_settings_river(options)</code> | [<code>OrderedRegionSettingsRiver</code>](#orderedregionsettingsriver) | Perform the define region settings river operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-define_region_settings_terrain_furniture"></a><!-- ccb-lua-function:CcbPlatformContent.define_region_settings_terrain_furniture --><code>ccb.content.define_region_settings_terrain_furniture(options)</code> | [<code>OrderedRegionSettingsTerrainFurniture</code>](#orderedregionsettingsterrainfurniture) | Perform the define region settings terrain furniture operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-define_region_terrain_furniture"></a><!-- ccb-lua-function:CcbPlatformContent.define_region_terrain_furniture --><code>ccb.content.define_region_terrain_furniture(options)</code> | [<code>OrderedRegionTerrainFurniture</code>](#orderedregionterrainfurniture) | Perform the define region terrain furniture operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-define_riding_config"></a><!-- ccb-lua-function:CcbPlatformContent.define_riding_config --><code>ccb.content.define_riding_config(options)</code> | [<code>StaticRidingConfigOptions</code>](class-index.md#staticridingconfigoptions) | Configure mounted riding balance and proficiency parameters during ordered data loading. |
| <a id="ccbplatformcontent-define_scenario"></a><!-- ccb-lua-function:CcbPlatformContent.define_scenario --><code>ccb.content.define_scenario(options)</code> | [<code>StaticScenarioOptions</code>](class-index.md#staticscenariooptions) | Load a scenario at its original position among core or Mod definitions. |
| <a id="ccbplatformcontent-define_spell"></a><!-- ccb-lua-function:CcbPlatformContent.define_spell --><code>ccb.content.define_spell(options)</code> | [<code>StaticSpellOptions</code>](class-index.md#staticspelloptions) | Define a spell with a native effect at its ordered position during content loading. |
| <a id="ccbplatformcontent-define_start_location"></a><!-- ccb-lua-function:CcbPlatformContent.define_start_location --><code>ccb.content.define_start_location(options)</code> | [<code>StaticStartLocationOptions</code>](class-index.md#staticstartlocationoptions) | Define a start location at its ordered position during native content loading. |
| <a id="ccbplatformcontent-define_technique"></a><!-- ccb-lua-function:CcbPlatformContent.define_technique --><code>ccb.content.define_technique(options)</code> | [<code>StaticTechniqueOptions</code>](class-index.md#statictechniqueoptions) | Load a martial technique with native rules at this definition's position in Mod data order. |
| <a id="ccbplatformcontent-define_ter_furn_migration"></a><!-- ccb-lua-function:CcbPlatformContent.define_ter_furn_migration --><code>ccb.content.define_ter_furn_migration(options)</code> | [<code>StaticTerFurnMigrationOptions</code>](class-index.md#staticterfurnmigrationoptions) | Define a terrain or furniture migration mapping during ordered data loading. |
| <a id="ccbplatformcontent-define_terrain"></a><!-- ccb-lua-function:CcbPlatformContent.define_terrain --><code>ccb.content.define_terrain(options)</code> | [<code>StaticTerrainOptions</code>](class-index.md#staticterrainoptions) | Define native terrain in ordered data. |
| <a id="ccbplatformcontent-define_trait_group"></a><!-- ccb-lua-function:CcbPlatformContent.define_trait_group --><code>ccb.content.define_trait_group(options)</code> | [<code>StaticTraitGroupOptions</code>](class-index.md#statictraitgroupoptions) | Append a trait group definition in file order during ordered data loading. |
| <a id="ccbplatformcontent-define_trait_migration"></a><!-- ccb-lua-function:CcbPlatformContent.define_trait_migration --><code>ccb.content.define_trait_migration(options)</code> | [<code>TraitMigrationOptions</code>](class-index.md#traitmigrationoptions) | Perform the define trait migration operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-define_trap"></a><!-- ccb-lua-function:CcbPlatformContent.define_trap --><code>ccb.content.define_trap(options)</code> | [<code>StaticTrapOptions</code>](class-index.md#statictrapoptions) | Define a trap at its ordered position during native content loading. |
| <a id="ccbplatformcontent-define_vehicle"></a><!-- ccb-lua-function:CcbPlatformContent.define_vehicle --><code>ccb.content.define_vehicle(options)</code> | [<code>StaticVehicleOptions</code>](class-index.md#staticvehicleoptions) | Define a vehicle prototype at its ordered position during native content loading. |
| <a id="ccbplatformcontent-define_vehicle_group"></a><!-- ccb-lua-function:CcbPlatformContent.define_vehicle_group --><code>ccb.content.define_vehicle_group(options)</code> | [<code>StaticVehicleGroupOptions</code>](class-index.md#staticvehiclegroupoptions) | Append weighted vehicle entries in file order during ordered data loading. |
| <a id="ccbplatformcontent-define_vehicle_part"></a><!-- ccb-lua-function:CcbPlatformContent.define_vehicle_part --><code>ccb.content.define_vehicle_part(options)</code> | [<code>StaticVehiclePartOptions</code>](class-index.md#staticvehiclepartoptions) | Define a vehicle part at its ordered position during native content loading. |
| <a id="ccbplatformcontent-define_vehicle_part_location"></a><!-- ccb-lua-function:CcbPlatformContent.define_vehicle_part_location --><code>ccb.content.define_vehicle_part_location(options)</code> | [<code>OrderedVehiclePartLocationOptions</code>](#orderedvehiclepartlocationoptions) | Perform the define vehicle part location operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-define_weakpoint_set"></a><!-- ccb-lua-function:CcbPlatformContent.define_weakpoint_set --><code>ccb.content.define_weakpoint_set(options)</code> | [<code>StaticWeakpointSetOptions</code>](class-index.md#staticweakpointsetoptions) | Define a weakpoint set at its position during ordered data loading. |
| <a id="ccbplatformcontent-define_widget"></a><!-- ccb-lua-function:CcbPlatformContent.define_widget --><code>ccb.content.define_widget(options)</code> | [<code>StaticWidgetOptions</code>](class-index.md#staticwidgetoptions) | Define a widget with display variables and conditional clauses in ordered data. |

#### `edit_*` Edit Existing Content (121)

Use `edit_*` to tweak specific fields of an existing definition:

```lua
local ccb = require("ccb")
-- Patch vanilla water_clean: change price to 250 cents ($2.50), keep other fields
local patch = ccb.content.edit_item("water_clean")
patch:price_cents(250)
ccb.content.edit(patch)
```

| Function | Options / Input | Summary |
| --- | --- | --- |
| <a id="ccbplatformcontent-edit_activity_type"></a><!-- ccb-lua-function:CcbPlatformContent.edit_activity_type --><code>ccb.content.edit_activity_type(id)</code> | <code>string</code> | Perform the edit activity type operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-edit_addiction_type"></a><!-- ccb-lua-function:CcbPlatformContent.edit_addiction_type --><code>ccb.content.edit_addiction_type(id)</code> | <code>string</code> | Perform the edit addiction type operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-edit_ammo_effect"></a><!-- ccb-lua-function:CcbPlatformContent.edit_ammo_effect --><code>ccb.content.edit_ammo_effect(id)</code> | <code>string</code> | Perform the edit ammo effect operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-edit_ammunition_type"></a><!-- ccb-lua-function:CcbPlatformContent.edit_ammunition_type --><code>ccb.content.edit_ammunition_type(id)</code> | <code>string</code> | Perform the edit ammunition type operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-edit_anatomy"></a><!-- ccb-lua-function:CcbPlatformContent.edit_anatomy --><code>ccb.content.edit_anatomy(id)</code> | <code>string</code> | Perform the edit anatomy operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-edit_ascii_art"></a><!-- ccb-lua-function:CcbPlatformContent.edit_ascii_art --><code>ccb.content.edit_ascii_art(id)</code> | <code>string</code> | Perform the edit ascii art operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-edit_attack_vector"></a><!-- ccb-lua-function:CcbPlatformContent.edit_attack_vector --><code>ccb.content.edit_attack_vector(id)</code> | <code>string</code> | Perform the edit attack vector operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-edit_bash_damage_profile"></a><!-- ccb-lua-function:CcbPlatformContent.edit_bash_damage_profile --><code>ccb.content.edit_bash_damage_profile(id)</code> | <code>string</code> | Perform the edit bash damage profile operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-edit_behavior"></a><!-- ccb-lua-function:CcbPlatformContent.edit_behavior --><code>ccb.content.edit_behavior(id)</code> | <code>string</code> | Perform the edit behavior operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-edit_bionic"></a><!-- ccb-lua-function:CcbPlatformContent.edit_bionic --><code>ccb.content.edit_bionic(id)</code> | <code>string</code> | Perform the edit bionic operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-edit_body_graph"></a><!-- ccb-lua-function:CcbPlatformContent.edit_body_graph --><code>ccb.content.edit_body_graph(id)</code> | <code>string</code> | Perform the edit body graph operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-edit_body_part"></a><!-- ccb-lua-function:CcbPlatformContent.edit_body_part --><code>ccb.content.edit_body_part(id)</code> | <code>string</code> | Perform the edit body part operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-edit_character_modifier"></a><!-- ccb-lua-function:CcbPlatformContent.edit_character_modifier --><code>ccb.content.edit_character_modifier(id)</code> | <code>string</code> | Perform the edit character modifier operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-edit_city"></a><!-- ccb-lua-function:CcbPlatformContent.edit_city --><code>ccb.content.edit_city(id)</code> | <code>string</code> | Perform the edit city operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-edit_climbing_aid"></a><!-- ccb-lua-function:CcbPlatformContent.edit_climbing_aid --><code>ccb.content.edit_climbing_aid(id)</code> | <code>string</code> | Perform the edit climbing aid operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-edit_clothing_mod"></a><!-- ccb-lua-function:CcbPlatformContent.edit_clothing_mod --><code>ccb.content.edit_clothing_mod(id)</code> | <code>string</code> | Perform the edit clothing mod operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-edit_connect_group"></a><!-- ccb-lua-function:CcbPlatformContent.edit_connect_group --><code>ccb.content.edit_connect_group(id)</code> | <code>string</code> | Perform the edit connect group operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-edit_construction_category"></a><!-- ccb-lua-function:CcbPlatformContent.edit_construction_category --><code>ccb.content.edit_construction_category(id)</code> | <code>string</code> | Perform the edit construction category operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-edit_construction_group"></a><!-- ccb-lua-function:CcbPlatformContent.edit_construction_group --><code>ccb.content.edit_construction_group(id)</code> | <code>string</code> | Perform the edit construction group operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-edit_damage_info_order"></a><!-- ccb-lua-function:CcbPlatformContent.edit_damage_info_order --><code>ccb.content.edit_damage_info_order(id)</code> | <code>string</code> | Perform the edit damage info order operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-edit_damage_type"></a><!-- ccb-lua-function:CcbPlatformContent.edit_damage_type --><code>ccb.content.edit_damage_type(id)</code> | <code>string</code> | Perform the edit damage type operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-edit_dimension"></a><!-- ccb-lua-function:CcbPlatformContent.edit_dimension --><code>ccb.content.edit_dimension(id)</code> | <code>string</code> | Perform the edit dimension operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-edit_dimension_region_layout"></a><!-- ccb-lua-function:CcbPlatformContent.edit_dimension_region_layout --><code>ccb.content.edit_dimension_region_layout(id)</code> | <code>string</code> | Perform the edit dimension region layout operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-edit_disease_type"></a><!-- ccb-lua-function:CcbPlatformContent.edit_disease_type --><code>ccb.content.edit_disease_type(id)</code> | <code>string</code> | Perform the edit disease type operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-edit_effect_type"></a><!-- ccb-lua-function:CcbPlatformContent.edit_effect_type --><code>ccb.content.edit_effect_type(id)</code> | <code>string</code> | Perform the edit effect type operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-edit_emission"></a><!-- ccb-lua-function:CcbPlatformContent.edit_emission --><code>ccb.content.edit_emission(id)</code> | <code>string</code> | Perform the edit emission operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-edit_enchantment"></a><!-- ccb-lua-function:CcbPlatformContent.edit_enchantment --><code>ccb.content.edit_enchantment(id)</code> | <code>string</code> | Perform the edit enchantment operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-edit_end_screen"></a><!-- ccb-lua-function:CcbPlatformContent.edit_end_screen --><code>ccb.content.edit_end_screen(id)</code> | <code>string</code> | Perform the edit end screen operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-edit_event_statistic"></a><!-- ccb-lua-function:CcbPlatformContent.edit_event_statistic --><code>ccb.content.edit_event_statistic(id)</code> | <code>string</code> | Perform the edit event statistic operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-edit_event_transformation"></a><!-- ccb-lua-function:CcbPlatformContent.edit_event_transformation --><code>ccb.content.edit_event_transformation(id)</code> | <code>string</code> | Perform the edit event transformation operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-edit_explosion_light"></a><!-- ccb-lua-function:CcbPlatformContent.edit_explosion_light --><code>ccb.content.edit_explosion_light(id)</code> | <code>string</code> | Perform the edit explosion light operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-edit_faction_mission"></a><!-- ccb-lua-function:CcbPlatformContent.edit_faction_mission --><code>ccb.content.edit_faction_mission(id)</code> | <code>string</code> | Perform the edit faction mission operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-edit_fault_group"></a><!-- ccb-lua-function:CcbPlatformContent.edit_fault_group --><code>ccb.content.edit_fault_group(id)</code> | <code>string</code> | Perform the edit fault group operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-edit_field_type"></a><!-- ccb-lua-function:CcbPlatformContent.edit_field_type --><code>ccb.content.edit_field_type(id)</code> | <code>string</code> | Perform the edit field type operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-edit_forest_biome_component"></a><!-- ccb-lua-function:CcbPlatformContent.edit_forest_biome_component --><code>ccb.content.edit_forest_biome_component(id)</code> | <code>string</code> | Perform the edit forest biome component operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-edit_forest_biome_mapgen"></a><!-- ccb-lua-function:CcbPlatformContent.edit_forest_biome_mapgen --><code>ccb.content.edit_forest_biome_mapgen(id)</code> | <code>string</code> | Perform the edit forest biome mapgen operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-edit_harvest"></a><!-- ccb-lua-function:CcbPlatformContent.edit_harvest --><code>ccb.content.edit_harvest(id)</code> | <code>string</code> | Perform the edit harvest operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-edit_harvest_drop_type"></a><!-- ccb-lua-function:CcbPlatformContent.edit_harvest_drop_type --><code>ccb.content.edit_harvest_drop_type(id)</code> | <code>string</code> | Perform the edit harvest drop type operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-edit_help_topic"></a><!-- ccb-lua-function:CcbPlatformContent.edit_help_topic --><code>ccb.content.edit_help_topic(id)</code> | <code>string</code> | Perform the edit help topic operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-edit_item"></a><!-- ccb-lua-function:CcbPlatformContent.edit_item --><code>ccb.content.edit_item(id)</code> | <code>string</code> | Perform the edit item operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-edit_item_category"></a><!-- ccb-lua-function:CcbPlatformContent.edit_item_category --><code>ccb.content.edit_item_category(id)</code> | <code>string</code> | Perform the edit item category operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-edit_item_group"></a><!-- ccb-lua-function:CcbPlatformContent.edit_item_group --><code>ccb.content.edit_item_group(id)</code> | <code>string</code> | Perform the edit item group operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-edit_json_flag"></a><!-- ccb-lua-function:CcbPlatformContent.edit_json_flag --><code>ccb.content.edit_json_flag(id)</code> | <code>string</code> | Perform the edit json flag operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-edit_limb_score"></a><!-- ccb-lua-function:CcbPlatformContent.edit_limb_score --><code>ccb.content.edit_limb_score(id)</code> | <code>string</code> | Perform the edit limb score operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-edit_magic_type"></a><!-- ccb-lua-function:CcbPlatformContent.edit_magic_type --><code>ccb.content.edit_magic_type(id)</code> | <code>string</code> | Perform the edit magic type operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-edit_map_extra_collection"></a><!-- ccb-lua-function:CcbPlatformContent.edit_map_extra_collection --><code>ccb.content.edit_map_extra_collection(id)</code> | <code>string</code> | Perform the edit map extra collection operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-edit_martial_art"></a><!-- ccb-lua-function:CcbPlatformContent.edit_martial_art --><code>ccb.content.edit_martial_art(id)</code> | <code>string</code> | Perform the edit martial art operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-edit_material"></a><!-- ccb-lua-function:CcbPlatformContent.edit_material --><code>ccb.content.edit_material(id)</code> | <code>string</code> | Perform the edit material operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-edit_mission"></a><!-- ccb-lua-function:CcbPlatformContent.edit_mission --><code>ccb.content.edit_mission(id)</code> | <code>string</code> | Perform the edit mission operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-edit_monster"></a><!-- ccb-lua-function:CcbPlatformContent.edit_monster --><code>ccb.content.edit_monster(id)</code> | <code>string</code> | Perform the edit monster operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-edit_monster_attack"></a><!-- ccb-lua-function:CcbPlatformContent.edit_monster_attack --><code>ccb.content.edit_monster_attack(id)</code> | <code>string</code> | Perform the edit monster attack operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-edit_monster_faction"></a><!-- ccb-lua-function:CcbPlatformContent.edit_monster_faction --><code>ccb.content.edit_monster_faction(id)</code> | <code>string</code> | Perform the edit monster faction operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-edit_monster_flag"></a><!-- ccb-lua-function:CcbPlatformContent.edit_monster_flag --><code>ccb.content.edit_monster_flag(id)</code> | <code>string</code> | Perform the edit monster flag operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-edit_mood_face"></a><!-- ccb-lua-function:CcbPlatformContent.edit_mood_face --><code>ccb.content.edit_mood_face(id)</code> | <code>string</code> | Perform the edit mood face operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-edit_morale_type"></a><!-- ccb-lua-function:CcbPlatformContent.edit_morale_type --><code>ccb.content.edit_morale_type(id)</code> | <code>string</code> | Perform the edit morale type operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-edit_movement_mode"></a><!-- ccb-lua-function:CcbPlatformContent.edit_movement_mode --><code>ccb.content.edit_movement_mode(id)</code> | <code>string</code> | Perform the edit movement mode operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-edit_mutation"></a><!-- ccb-lua-function:CcbPlatformContent.edit_mutation --><code>ccb.content.edit_mutation(id)</code> | <code>string</code> | Perform the edit mutation operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-edit_mutation_category"></a><!-- ccb-lua-function:CcbPlatformContent.edit_mutation_category --><code>ccb.content.edit_mutation_category(id)</code> | <code>string</code> | Perform the edit mutation category operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-edit_mutation_type"></a><!-- ccb-lua-function:CcbPlatformContent.edit_mutation_type --><code>ccb.content.edit_mutation_type(id)</code> | <code>string</code> | Perform the edit mutation type operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-edit_named_color"></a><!-- ccb-lua-function:CcbPlatformContent.edit_named_color --><code>ccb.content.edit_named_color(name)</code> | <code>string</code> | Perform the edit named color operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-edit_nested_recipe_category"></a><!-- ccb-lua-function:CcbPlatformContent.edit_nested_recipe_category --><code>ccb.content.edit_nested_recipe_category(id)</code> | <code>string</code> | Perform the edit nested recipe category operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-edit_omt_placeholder"></a><!-- ccb-lua-function:CcbPlatformContent.edit_omt_placeholder --><code>ccb.content.edit_omt_placeholder(id)</code> | <code>string</code> | Perform the edit omt placeholder operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-edit_option_slider"></a><!-- ccb-lua-function:CcbPlatformContent.edit_option_slider --><code>ccb.content.edit_option_slider(id)</code> | <code>string</code> | Perform the edit option slider operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-edit_overlay_order"></a><!-- ccb-lua-function:CcbPlatformContent.edit_overlay_order --><code>ccb.content.edit_overlay_order()</code> | — | Perform the edit overlay order operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-edit_overmap_land_use_code"></a><!-- ccb-lua-function:CcbPlatformContent.edit_overmap_land_use_code --><code>ccb.content.edit_overmap_land_use_code(id)</code> | <code>string</code> | Perform the edit overmap land use code operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-edit_overmap_location"></a><!-- ccb-lua-function:CcbPlatformContent.edit_overmap_location --><code>ccb.content.edit_overmap_location(id)</code> | <code>string</code> | Perform the edit overmap location operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-edit_overmap_vision"></a><!-- ccb-lua-function:CcbPlatformContent.edit_overmap_vision --><code>ccb.content.edit_overmap_vision(id)</code> | <code>string</code> | Perform the edit overmap vision operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-edit_playlist"></a><!-- ccb-lua-function:CcbPlatformContent.edit_playlist --><code>ccb.content.edit_playlist(id)</code> | <code>string</code> | Perform the edit playlist operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-edit_post_process_generator"></a><!-- ccb-lua-function:CcbPlatformContent.edit_post_process_generator --><code>ccb.content.edit_post_process_generator(id)</code> | <code>string</code> | Perform the edit post process generator operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-edit_profession"></a><!-- ccb-lua-function:CcbPlatformContent.edit_profession --><code>ccb.content.edit_profession(id)</code> | <code>string</code> | Perform the edit profession operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-edit_profession_group"></a><!-- ccb-lua-function:CcbPlatformContent.edit_profession_group --><code>ccb.content.edit_profession_group(id)</code> | <code>string</code> | Perform the edit profession group operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-edit_profession_item_bonus"></a><!-- ccb-lua-function:CcbPlatformContent.edit_profession_item_bonus --><code>ccb.content.edit_profession_item_bonus(id)</code> | <code>string</code> | Perform the edit profession item bonus operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-edit_profession_item_substitution"></a><!-- ccb-lua-function:CcbPlatformContent.edit_profession_item_substitution --><code>ccb.content.edit_profession_item_substitution(id)</code> | <code>string</code> | Perform the edit profession item substitution operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-edit_proficiency"></a><!-- ccb-lua-function:CcbPlatformContent.edit_proficiency --><code>ccb.content.edit_proficiency(id)</code> | <code>string</code> | Perform the edit proficiency operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-edit_proficiency_category"></a><!-- ccb-lua-function:CcbPlatformContent.edit_proficiency_category --><code>ccb.content.edit_proficiency_category(id)</code> | <code>string</code> | Perform the edit proficiency category operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-edit_recipe"></a><!-- ccb-lua-function:CcbPlatformContent.edit_recipe --><code>ccb.content.edit_recipe(id)</code> | <code>string</code> | Perform the edit recipe operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-edit_recipe_category"></a><!-- ccb-lua-function:CcbPlatformContent.edit_recipe_category --><code>ccb.content.edit_recipe_category(id)</code> | <code>string</code> | Perform the edit recipe category operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-edit_recipe_group"></a><!-- ccb-lua-function:CcbPlatformContent.edit_recipe_group --><code>ccb.content.edit_recipe_group(id)</code> | <code>string</code> | Perform the edit recipe group operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-edit_region_settings"></a><!-- ccb-lua-function:CcbPlatformContent.edit_region_settings --><code>ccb.content.edit_region_settings(id)</code> | <code>string</code> | Perform the edit region settings operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-edit_region_settings_city"></a><!-- ccb-lua-function:CcbPlatformContent.edit_region_settings_city --><code>ccb.content.edit_region_settings_city(id)</code> | <code>string</code> | Perform the edit region settings city operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-edit_region_settings_forest"></a><!-- ccb-lua-function:CcbPlatformContent.edit_region_settings_forest --><code>ccb.content.edit_region_settings_forest(id)</code> | <code>string</code> | Perform the edit region settings forest operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-edit_region_settings_forest_mapgen"></a><!-- ccb-lua-function:CcbPlatformContent.edit_region_settings_forest_mapgen --><code>ccb.content.edit_region_settings_forest_mapgen(id)</code> | <code>string</code> | Perform the edit region settings forest mapgen operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-edit_region_settings_forest_trail"></a><!-- ccb-lua-function:CcbPlatformContent.edit_region_settings_forest_trail --><code>ccb.content.edit_region_settings_forest_trail(id)</code> | <code>string</code> | Perform the edit region settings forest trail operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-edit_region_settings_highway"></a><!-- ccb-lua-function:CcbPlatformContent.edit_region_settings_highway --><code>ccb.content.edit_region_settings_highway(id)</code> | <code>string</code> | Perform the edit region settings highway operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-edit_region_settings_lake"></a><!-- ccb-lua-function:CcbPlatformContent.edit_region_settings_lake --><code>ccb.content.edit_region_settings_lake(id)</code> | <code>string</code> | Perform the edit region settings lake operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-edit_region_settings_map_extras"></a><!-- ccb-lua-function:CcbPlatformContent.edit_region_settings_map_extras --><code>ccb.content.edit_region_settings_map_extras(id)</code> | <code>string</code> | Perform the edit region settings map extras operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-edit_region_settings_ocean"></a><!-- ccb-lua-function:CcbPlatformContent.edit_region_settings_ocean --><code>ccb.content.edit_region_settings_ocean(id)</code> | <code>string</code> | Perform the edit region settings ocean operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-edit_region_settings_ravine"></a><!-- ccb-lua-function:CcbPlatformContent.edit_region_settings_ravine --><code>ccb.content.edit_region_settings_ravine(id)</code> | <code>string</code> | Perform the edit region settings ravine operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-edit_region_settings_river"></a><!-- ccb-lua-function:CcbPlatformContent.edit_region_settings_river --><code>ccb.content.edit_region_settings_river(id)</code> | <code>string</code> | Perform the edit region settings river operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-edit_region_settings_terrain_furniture"></a><!-- ccb-lua-function:CcbPlatformContent.edit_region_settings_terrain_furniture --><code>ccb.content.edit_region_settings_terrain_furniture(id)</code> | <code>string</code> | Perform the edit region settings terrain furniture operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-edit_region_terrain_furniture"></a><!-- ccb-lua-function:CcbPlatformContent.edit_region_terrain_furniture --><code>ccb.content.edit_region_terrain_furniture(id)</code> | <code>string</code> | Perform the edit region terrain furniture operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-edit_relic_procgen"></a><!-- ccb-lua-function:CcbPlatformContent.edit_relic_procgen --><code>ccb.content.edit_relic_procgen(id)</code> | <code>string</code> | Perform the edit relic procgen operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-edit_requirement"></a><!-- ccb-lua-function:CcbPlatformContent.edit_requirement --><code>ccb.content.edit_requirement(id)</code> | <code>string</code> | Perform the edit requirement operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-edit_rotatable_symbol"></a><!-- ccb-lua-function:CcbPlatformContent.edit_rotatable_symbol --><code>ccb.content.edit_rotatable_symbol(key)</code> | <code>string</code> | Perform the edit rotatable symbol operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-edit_scent_type"></a><!-- ccb-lua-function:CcbPlatformContent.edit_scent_type --><code>ccb.content.edit_scent_type(id)</code> | <code>string</code> | Perform the edit scent type operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-edit_score"></a><!-- ccb-lua-function:CcbPlatformContent.edit_score --><code>ccb.content.edit_score(id)</code> | <code>string</code> | Perform the edit score operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-edit_skill"></a><!-- ccb-lua-function:CcbPlatformContent.edit_skill --><code>ccb.content.edit_skill(id)</code> | <code>string</code> | Perform the edit skill operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-edit_skill_display"></a><!-- ccb-lua-function:CcbPlatformContent.edit_skill_display --><code>ccb.content.edit_skill_display(id)</code> | <code>string</code> | Perform the edit skill display operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-edit_snippet_category"></a><!-- ccb-lua-function:CcbPlatformContent.edit_snippet_category --><code>ccb.content.edit_snippet_category(id)</code> | <code>string</code> | Perform the edit snippet category operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-edit_species"></a><!-- ccb-lua-function:CcbPlatformContent.edit_species --><code>ccb.content.edit_species(id)</code> | <code>string</code> | Perform the edit species operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-edit_speech_pool"></a><!-- ccb-lua-function:CcbPlatformContent.edit_speech_pool --><code>ccb.content.edit_speech_pool(id)</code> | <code>string</code> | Perform the edit speech pool operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-edit_speed_description"></a><!-- ccb-lua-function:CcbPlatformContent.edit_speed_description --><code>ccb.content.edit_speed_description(id)</code> | <code>string</code> | Perform the edit speed description operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-edit_spell"></a><!-- ccb-lua-function:CcbPlatformContent.edit_spell --><code>ccb.content.edit_spell(id)</code> | <code>string</code> | Perform the edit spell operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-edit_start_location"></a><!-- ccb-lua-function:CcbPlatformContent.edit_start_location --><code>ccb.content.edit_start_location(id)</code> | <code>string</code> | Perform the edit start location operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-edit_sub_body_part"></a><!-- ccb-lua-function:CcbPlatformContent.edit_sub_body_part --><code>ccb.content.edit_sub_body_part(id)</code> | <code>string</code> | Perform the edit sub body part operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-edit_technique"></a><!-- ccb-lua-function:CcbPlatformContent.edit_technique --><code>ccb.content.edit_technique(id)</code> | <code>string</code> | Perform the edit technique operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-edit_terrain_transform"></a><!-- ccb-lua-function:CcbPlatformContent.edit_terrain_transform --><code>ccb.content.edit_terrain_transform(id)</code> | <code>string</code> | Perform the edit terrain transform operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-edit_tool_quality"></a><!-- ccb-lua-function:CcbPlatformContent.edit_tool_quality --><code>ccb.content.edit_tool_quality(id)</code> | <code>string</code> | Perform the edit tool quality operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-edit_vehicle_group"></a><!-- ccb-lua-function:CcbPlatformContent.edit_vehicle_group --><code>ccb.content.edit_vehicle_group(id)</code> | <code>string</code> | Perform the edit vehicle group operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-edit_vehicle_part_category"></a><!-- ccb-lua-function:CcbPlatformContent.edit_vehicle_part_category --><code>ccb.content.edit_vehicle_part_category(id)</code> | <code>string</code> | Perform the edit vehicle part category operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-edit_vehicle_part_location"></a><!-- ccb-lua-function:CcbPlatformContent.edit_vehicle_part_location --><code>ccb.content.edit_vehicle_part_location(id)</code> | <code>string</code> | Perform the edit vehicle part location operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-edit_vehicle_placement"></a><!-- ccb-lua-function:CcbPlatformContent.edit_vehicle_placement --><code>ccb.content.edit_vehicle_placement(id)</code> | <code>string</code> | Perform the edit vehicle placement operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-edit_vehicle_spawn"></a><!-- ccb-lua-function:CcbPlatformContent.edit_vehicle_spawn --><code>ccb.content.edit_vehicle_spawn(id)</code> | <code>string</code> | Perform the edit vehicle spawn operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-edit_vitamin"></a><!-- ccb-lua-function:CcbPlatformContent.edit_vitamin --><code>ccb.content.edit_vitamin(id)</code> | <code>string</code> | Perform the edit vitamin operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-edit_weakpoint_set"></a><!-- ccb-lua-function:CcbPlatformContent.edit_weakpoint_set --><code>ccb.content.edit_weakpoint_set(id)</code> | <code>string</code> | Perform the edit weakpoint set operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-edit_weapon_category"></a><!-- ccb-lua-function:CcbPlatformContent.edit_weapon_category --><code>ccb.content.edit_weapon_category(id)</code> | <code>string</code> | Perform the edit weapon category operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-edit_weather_type"></a><!-- ccb-lua-function:CcbPlatformContent.edit_weather_type --><code>ccb.content.edit_weather_type(id)</code> | <code>string</code> | Perform the edit weather type operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-edit_widget"></a><!-- ccb-lua-function:CcbPlatformContent.edit_widget --><code>ccb.content.edit_widget(id)</code> | <code>string</code> | Perform the edit widget operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-edit_wound"></a><!-- ccb-lua-function:CcbPlatformContent.edit_wound --><code>ccb.content.edit_wound(id)</code> | <code>string</code> | Perform the edit wound operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-edit_wound_fix"></a><!-- ccb-lua-function:CcbPlatformContent.edit_wound_fix --><code>ccb.content.edit_wound_fix(id)</code> | <code>string</code> | Perform the edit wound fix operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-edit_zone_type"></a><!-- ccb-lua-function:CcbPlatformContent.edit_zone_type --><code>ccb.content.edit_zone_type(id)</code> | <code>string</code> | Perform the edit zone type operation on `CcbPlatformContent`. |

#### `upsert_*` Update or Create (10)

Use `upsert_*` to update an entry if its ID exists, or create a new one:

```lua
local ccb = require("ccb")
-- Update 'my_group' if another mod defined it, or create it fresh
local cg = ccb.content.upsert_construction_group("my_group")
cg:name(ccb.content.text("Purifier Assembly"))
ccb.content.upsert(cg)
```

| Function | Options / Input | Summary |
| --- | --- | --- |
| <a id="ccbplatformcontent-upsert_ammunition_type"></a><!-- ccb-lua-function:CcbPlatformContent.upsert_ammunition_type --><code>ccb.content.upsert_ammunition_type(definition)</code> | [<code>AmmunitionTypeDefinition</code>](#ammunitiontypedefinition) | Registers an ammunition type in Mod load order, preserving fields from later JSON overlays. |
| <a id="ccbplatformcontent-upsert_construction_group"></a><!-- ccb-lua-function:CcbPlatformContent.upsert_construction_group --><code>ccb.content.upsert_construction_group(definition)</code> | [<code>ConstructionGroupDefinition</code>](#constructiongroupdefinition) | Register a construction group shared by optional Mods at this Mod's load position. |
| <a id="ccbplatformcontent-upsert_effect_type"></a><!-- ccb-lua-function:CcbPlatformContent.upsert_effect_type --><code>ccb.content.upsert_effect_type(definition)</code> | [<code>EffectTypeDefinition</code>](#effecttypedefinition) | Register an effect type that may also be defined by another Mod. The last registered definition in native Mod load order takes effect. |
| <a id="ccbplatformcontent-upsert_emission"></a><!-- ccb-lua-function:CcbPlatformContent.upsert_emission --><code>ccb.content.upsert_emission(definition)</code> | [<code>EmissionDefinition</code>](#emissiondefinition) | Register an emission shared by optional Mods at this Mod's load position. |
| <a id="ccbplatformcontent-upsert_enchantment"></a><!-- ccb-lua-function:CcbPlatformContent.upsert_enchantment --><code>ccb.content.upsert_enchantment(definition)</code> | [<code>EnchantmentDefinition</code>](#enchantmentdefinition) | Add or replace an enchantment in active Mod load order. |
| <a id="ccbplatformcontent-upsert_item"></a><!-- ccb-lua-function:CcbPlatformContent.upsert_item --><code>ccb.content.upsert_item(definition)</code> | [<code>ItemDefinition</code>](#itemdefinition) | Register a complete item or template at this Mod's load position, replacing the existing definition if present. |
| <a id="ccbplatformcontent-upsert_item_group"></a><!-- ccb-lua-function:CcbPlatformContent.upsert_item_group --><code>ccb.content.upsert_item_group(definition)</code> | [<code>ItemGroupDefinition</code>](#itemgroupdefinition) | Perform the upsert item group operation on `CcbPlatformContent`. |
| <a id="ccbplatformcontent-upsert_json_flag"></a><!-- ccb-lua-function:CcbPlatformContent.upsert_json_flag --><code>ccb.content.upsert_json_flag(definition)</code> | [<code>JsonFlagDefinition</code>](#jsonflagdefinition) | Registers a shared flag, replacing an earlier Mod's definition if present. |
| <a id="ccbplatformcontent-upsert_spell"></a><!-- ccb-lua-function:CcbPlatformContent.upsert_spell --><code>ccb.content.upsert_spell(definition)</code> | [<code>SpellDefinition</code>](#spelldefinition) | Add a spell or replace a definition from the same or an earlier source in Mod load order. |
| <a id="ccbplatformcontent-upsert_uncraft"></a><!-- ccb-lua-function:CcbPlatformContent.upsert_uncraft --><code>ccb.content.upsert_uncraft(definition)</code> | [<code>RecipeDefinition</code>](#recipedefinition) | Registers a disassembly definition even if another loaded Mod already defines the result. Nonempty inline requirements replace the matching groups from the previous definition. |

#### Translation & Helper Functions (22)

<!-- ccb-lua-function:CcbPlatformContent.add -->
#### `ccb.content.add(definition)` {#ccbplatformcontent-add}

Perform the add operation on `CcbPlatformContent`.

- **Parameters**
    - `definition` (<code>PlatformContentDefinition</code>) — Value for definition.
- **Returns**
    - Nothing (side-effect only)

<!-- ccb-lua-function:CcbPlatformContent.add_nested_mapgen -->
#### `ccb.content.add_nested_mapgen(options)` {#ccbplatformcontent-add_nested_mapgen}

Perform the add nested mapgen operation on `CcbPlatformContent`.

- **Parameters**
    - `options` ([<code>NestedMapgenOptions</code>](class-index.md#nestedmapgenoptions)) — Value for options.
- **Returns**
    - Nothing (side-effect only)

<!-- ccb-lua-function:CcbPlatformContent.add_update_mapgen -->
#### `ccb.content.add_update_mapgen(options)` {#ccbplatformcontent-add_update_mapgen}

Perform the add update mapgen operation on `CcbPlatformContent`.

- **Parameters**
    - `options` ([<code>UpdateMapgenOptions</code>](class-index.md#updatemapgenoptions)) — Value for options.
- **Returns**
    - Nothing (side-effect only)

<!-- ccb-lua-function:CcbPlatformContent.append_speech_pool -->
#### `ccb.content.append_speech_pool(definition)` {#ccbplatformcontent-append_speech_pool}

Appends lines in Mod load order, retaining repeated lines as separate entries.

- **Parameters**
    - `definition` ([<code>SpeechPoolDefinition</code>](#speechpooldefinition)) — Value for definition.
- **Returns**
    - Nothing (side-effect only)

<!-- ccb-lua-function:CcbPlatformContent.bind_monster_death -->
#### `ccb.content.bind_monster_death(monster_id, handler_id)` {#ccbplatformcontent-bind_monster_death}

Bind an existing monster's Lua death callback without redefining its native stats, attacks, or corpse rules.

- **Parameters**
    - `monster_id` (<code>string</code>) — Native or same-transaction Monster id.
    - `handler_id` (<code>string</code>) — Named handler receiving a CcbMonsterDefinitionDeathPayload.
- **Returns**
    - Nothing (side-effect only)

<!-- ccb-lua-function:CcbPlatformContent.edit -->
#### `ccb.content.edit(definition)` {#ccbplatformcontent-edit}

Perform the edit operation on `CcbPlatformContent`.

- **Parameters**
    - `definition` (<code>PlatformContentDefinition</code>) — Clone of a definition staged earlier by this Mod.
- **Returns**
    - Nothing (side-effect only)

<!-- ccb-lua-function:CcbPlatformContent.extend_item_group -->
#### `ccb.content.extend_item_group(definition)` {#ccbplatformcontent-extend_item_group}

Perform the extend item group operation on `CcbPlatformContent`.

- **Parameters**
    - `definition` ([<code>ItemGroupDefinition</code>](#itemgroupdefinition)) — Entry-only patch for an existing group of the same kind; preserves prior entries and rolls back transactionally.
- **Returns**
    - Nothing (side-effect only)

<!-- ccb-lua-function:CcbPlatformContent.extend_monster_group -->
#### `ccb.content.extend_monster_group(definition)` {#ccbplatformcontent-extend_monster_group}

Append entries to an existing group at the owning Mod's load position. An explicit default replaces the earlier default.

- **Parameters**
    - `definition` ([<code>MonsterGroupDefinition</code>](#monstergroupdefinition)) — Value for definition.
- **Returns**
    - Nothing (side-effect only)

<!-- ccb-lua-function:CcbPlatformContent.extend_overmap_special_flags -->
#### `ccb.content.extend_overmap_special_flags(id, flags)` {#ccbplatformcontent-extend_overmap_special_flags}

At bootstrap, append flags to a native special or one staged by this Mod.

- **Parameters**
    - `id` (<code>string</code>) — Existing overmap special ID.
    - `flags` (<code>string[]</code>) — Non-empty list of flags to append.
- **Returns**
    - Nothing (side-effect only)

<!-- ccb-lua-function:CcbPlatformContent.extend_sidebar -->
#### `ccb.content.extend_sidebar(id, children)` {#ccbplatformcontent-extend_sidebar}

Append widgets to a sidebar at the owning Mod's load position.

- **Parameters**
    - `id` (<code>string</code>) — Value for id.
    - `children` (<code>string[]</code>) — Value for children.
- **Returns**
    - Nothing (side-effect only)

<!-- ccb-lua-function:CcbPlatformContent.gendered_line -->
#### `ccb.content.gendered_line(text, participants)` {#ccbplatformcontent-gendered_line}

Record literal gendered dialogue text for native translation at display time.

- **Parameters**
    - `text` (<code>string</code>) — Value for text.
    - `participants` (<code>StaticDialogueParticipant[]</code>) — Value for participants.
- **Returns**
    - [<code>StaticDialogueGenderedLine</code>](dialogue.md#staticdialoguegenderedline)

<!-- ccb-lua-function:CcbPlatformContent.is_mod_active -->
#### `ccb.content.is_mod_active(mod_id)` {#ccbplatformcontent-is_mod_active}

Check a selected Mod by its stable ID, including data-only Mods. Available during entry loading. A script reload uses the same selection as the loaded world.

- **Parameters**
    - `mod_id` (<code>string</code>) — Value for mod id.
- **Returns**
    - <code>boolean</code>

<!-- ccb-lua-function:CcbPlatformContent.merge_requirement -->
#### `ccb.content.merge_requirement(definition, alternatives)` {#ccbplatformcontent-merge_requirement}

Define or change a crafting requirement in Mod load order. Supplied component, tool and quality lists replace the corresponding groups. Omitted lists leave their groups intact. The optional second builder adds choices by group position and has no id or name.

- **Parameters**
    - `definition` ([<code>RequirementDefinition</code>](#requirementdefinition)) — Value for definition.
    - `alternatives` ([<code>RequirementDefinition</code>](#requirementdefinition), optional) — Value for alternatives.
- **Returns**
    - Nothing (side-effect only)

<!-- ccb-lua-function:CcbPlatformContent.patch_overmap_terrain -->
#### `ccb.content.patch_overmap_terrain(options)` {#ccbplatformcontent-patch_overmap_terrain}

Apply an inherited terrain patch at the Mod's native data load position.

- **Parameters**
    - `options` ([<code>OvermapTerrainPatchOptions</code>](class-index.md#overmapterrainpatchoptions)) — Value for options.
- **Returns**
    - Nothing (side-effect only)

<!-- ccb-lua-function:CcbPlatformContent.patch_profession -->
#### `ccb.content.patch_profession(id, options)` {#ccbplatformcontent-patch_profession}

Update the requested fields of the existing profession.

- **Parameters**
    - `id` (<code>string</code>) — Value for id.
    - `options` ([<code>ProfessionPatchOptions</code>](class-index.md#professionpatchoptions)) — Value for options.
- **Returns**
    - Nothing (side-effect only)

<!-- ccb-lua-function:CcbPlatformContent.plural_text -->
#### `ccb.content.plural_text(singular, plural, context)` {#ccbplatformcontent-plural_text}

Mark singular/plural static content text. Translation is deferred until native display.

- **Parameters**
    - `singular` (<code>string</code>) — Nonempty source text without NUL.
    - `plural` (<code>string</code>) — Nonempty plural source text without NUL.
    - `context` (<code>string</code>, optional) — Translation context without NUL.
- **Returns**
    - [<code>LocalizedText</code>](entrypoint-and-core.md#localizedtext)
- **Example** (Create singular/plural translatable text)

  ```lua
  local ccb = require("ccb")
  -- Provide singular and plural source forms (note: description fields reject plurals)
  local name = ccb.content.plural_text("water filter", "water filters")
  ```

<!-- ccb-lua-function:CcbPlatformContent.replace -->
#### `ccb.content.replace(definition)` {#ccbplatformcontent-replace}

Scenario blacklists replace the earlier list at the owning Mod's load position.

- **Parameters**
    - `definition` (<code>PlatformContentDefinition</code>) — Value for definition.
- **Returns**
    - Nothing (side-effect only)

<!-- ccb-lua-function:CcbPlatformContent.retire_recipe -->
#### `ccb.content.retire_recipe(id, result)` {#ccbplatformcontent-retire_recipe}

Retire a recipe in normal Mod load order. Retains its ID and result for native lookup.

- **Parameters**
    - `id` (<code>string</code>) — Stable recipe ID.
    - `result` (<code>string</code>) — Result item ID associated with the retired recipe.
- **Returns**
    - Nothing (side-effect only)

<!-- ccb-lua-function:CcbPlatformContent.set_martial_art_handler -->
#### `ccb.content.set_martial_art_handler(id, phase, handler_id)` {#ccbplatformcontent-set_martial_art_handler}

Set one lifecycle callback on an already loaded style from an ordered data file. After native effects for the phase, invoke the named handler from this Mod's runtime.

- **Parameters**
    - `id` (<code>string</code>) — Stable style ID.
    - `phase` (<code>CcbMartialArtPhase</code>) — Value for phase.
    - `handler_id` (<code>string</code>) — Named handler receiving CcbMartialArtPhaseContext.
- **Returns**
    - Nothing (side-effect only)

<!-- ccb-lua-function:CcbPlatformContent.text -->
#### `ccb.content.text(text, context)` {#ccbplatformcontent-text}

Mark static content text for deferred translation, including after language changes.

- **Parameters**
    - `text` (<code>string</code>) — Nonempty source text without NUL.
    - `context` (<code>string</code>, optional) — Translation context without NUL.
- **Returns**
    - [<code>LocalizedText</code>](entrypoint-and-core.md#localizedtext)
- **Example** (Create translatable text)

  ```lua
  local ccb = require("ccb")
  -- Optional second argument disambiguates identical English strings for translators
  local label = ccb.content.text("Cleanwater Charm", "item name")
  ```

<!-- ccb-lua-function:CcbPlatformContent.text_without_extraction -->
#### `ccb.content.text_without_extraction(singular, plural, context)` {#ccbplatformcontent-text_without_extraction}

Create a native translation value whose source forms are omitted from catalog extraction.

- **Parameters**
    - `singular` (<code>string</code>) — Value for singular.
    - `plural` (<code>string</code>, optional) — Value for plural.
    - `context` (<code>string</code>, optional) — Value for context.
- **Returns**
    - [<code>LocalizedText</code>](entrypoint-and-core.md#localizedtext)

<!-- ccb-lua-function:CcbPlatformContent.upsert -->
#### `ccb.content.upsert(definition)` {#ccbplatformcontent-upsert}

Registers a definition at this Mod's load position, adding it when absent or replacing an earlier definition when present.

- **Parameters**
    - `definition` (<code>PlatformContentDefinition</code>) — Value for definition.
- **Returns**
    - Nothing (side-effect only)

### `ItemDefinition` {#itemdefinition}

<!-- ccb-lua-class:ItemDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:1175</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L1175)

Data structure for item definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |

**Functions & Methods (68):**

<!-- ccb-lua-function:ItemDefinition.activate_effects -->
#### `ItemDefinition:activate_effects(options)` {#itemdefinition-activate_effects}

Activate an item through the native drug action, including tolerance modifiers and charge consumption.

- **Parameters**
    - `options` ([<code>ItemActivationEffectsOptions</code>](class-index.md#itemactivationeffectsoptions)) — Value for options.
- **Returns**
    - [<code>ItemDefinition</code>](#itemdefinition) — self

<!-- ccb-lua-function:ItemDefinition.adjust_measurements -->
#### `ItemDefinition:adjust_measurements(changes)` {#itemdefinition-adjust_measurements}

Adjust the inherited or explicitly set measurements before material substitutions. Scaled values truncate to native integer units.

- **Parameters**
    - `changes` ([<code>ItemMeasurementChanges</code>](class-index.md#itemmeasurementchanges)) — Value for changes.
- **Returns**
    - [<code>ItemDefinition</code>](#itemdefinition)

<!-- ccb-lua-function:ItemDefinition.adjust_melee_damage -->
#### `ItemDefinition:adjust_melee_damage(changes)` {#itemdefinition-adjust_melee_damage}

Apply damage multipliers and then bonuses using native melee rounding, after any explicit melee damage.

- **Parameters**
    - `changes` ([<code>ItemMeleeDamageChanges</code>](class-index.md#itemmeleedamagechanges)) — Value for changes.
- **Returns**
    - [<code>ItemDefinition</code>](#itemdefinition)

<!-- ccb-lua-function:ItemDefinition.adjust_quality -->
#### `ItemDefinition:adjust_quality(id, level_offset)` {#itemdefinition-adjust_quality}

Adjust an existing quality level, preserving its native speed multiplier.

- **Parameters**
    - `id` (<code>string</code>) — Existing staged or inherited quality ID.
    - `level_offset` (<code>integer</code>) — Signed level adjustment in the native integer range.
- **Returns**
    - [<code>ItemDefinition</code>](#itemdefinition) — self

<!-- ccb-lua-function:ItemDefinition.ammo_pocket -->
#### `ItemDefinition:ammo_pocket(ammo_type, capacity)` {#itemdefinition-ammo_pocket}

Accumulate an ammunition type and positive native signed-int capacity into one appended rigid ammunition-storage pocket. This leaves the item's native magazine subtype unchanged.

- **Parameters**
    - `ammo_type` (<code>string</code>) — Existing or same-transaction ammunition-type ID.
    - `capacity` (<code>integer</code>) — Positive native signed-int capacity.
- **Returns**
    - [<code>ItemDefinition</code>](#itemdefinition) — self

<!-- ccb-lua-function:ItemDefinition.ammunition -->
#### `ItemDefinition:ammunition(options)` {#itemdefinition-ammunition}

Create or update the native ammunition slot, preserving all unspecified inherited ballistics and effects.

- **Parameters**
    - `options` ([<code>ItemAmmunitionDefinitionOptions</code>](#itemammunitiondefinitionoptions)) — Value for options.
- **Returns**
    - [<code>ItemDefinition</code>](#itemdefinition) — self

<!-- ccb-lua-function:ItemDefinition.armor -->
#### `ItemDefinition:armor(options)` {#itemdefinition-armor}

Ensure the item has a native armor slot. Missing armor receives native defaults with no covered body parts; unspecified inherited armor data remains intact.

- **Parameters**
    - `options` ([<code>ArmorDefinitionOptions</code>](#armordefinitionoptions), optional) — Value for options.
- **Returns**
    - [<code>ItemDefinition</code>](#itemdefinition) — self
- **Example** (Enable armor properties on an item)

  ```lua
  -- Enable wearable armor properties: warmth 10, at most 1 worn at once
  vest:armor { warmth = 10, max_worn = 1 }
  ```

<!-- ccb-lua-function:ItemDefinition.armor_portion -->
#### `ItemDefinition:armor_portion(options)` {#itemdefinition-armor_portion}

Append one native armor portion, ensuring an armor slot exists. Native finalization derives layers, sub-part aggregation and material properties.

- **Parameters**
    - `options` ([<code>ArmorPortionDefinitionOptions</code>](#armorportiondefinitionoptions)) — Value for options.
- **Returns**
    - [<code>ItemDefinition</code>](#itemdefinition) — self
- **Example** (Configure torso armor protection)

  ```lua
  -- Protect the torso: 8 encumbrance, 85% coverage, 2.0 mm thickness
  vest:armor_portion {
      covers = { "torso" },
      encumbrance = 8,
      coverage = 85,
      material_thickness = 2.0,
  }
  ```

<!-- ccb-lua-function:ItemDefinition.assemble_ammo_belt -->
#### `ItemDefinition:assemble_ammo_belt(belt)` {#itemdefinition-assemble_ammo_belt}

Attach the native linkage action that assembles and loads the selected ammunition belt.

- **Parameters**
    - `belt` (<code>string</code>) — Resulting belt item id.
- **Returns**
    - [<code>ItemDefinition</code>](#itemdefinition) — self

<!-- ccb-lua-function:ItemDefinition.book -->
#### `ItemDefinition:book(options)` {#itemdefinition-book}

Perform the book operation on `ItemDefinition`.

- **Parameters**
    - `options` ([<code>BookDefinitionOptions</code>](#bookdefinitionoptions)) — Value for options.
- **Returns**
    - [<code>ItemDefinition</code>](#itemdefinition) — self

<!-- ccb-lua-function:ItemDefinition.capture_creature -->
#### `ItemDefinition:capture_creature(max_size)` {#itemdefinition-capture_creature}

Install the native capture and release action with a maximum creature size.

- **Parameters**
    - `max_size` (<code>&#x27;TINY&#x27;|&#x27;SMALL&#x27;|&#x27;MEDIUM&#x27;|&#x27;LARGE&#x27;|&#x27;HUGE&#x27;</code>) — Value for max size.
- **Returns**
    - [<code>ItemDefinition</code>](#itemdefinition) — self

<!-- ccb-lua-function:ItemDefinition.cast_spell -->
#### `ItemDefinition:cast_spell(options)` {#itemdefinition-cast_spell}

Attach the native spell activation action.

- **Parameters**
    - `options` ([<code>ItemSpellUseOptions</code>](class-index.md#itemspelluseoptions)) — Value for options.
- **Returns**
    - [<code>ItemDefinition</code>](#itemdefinition) — self

<!-- ccb-lua-function:ItemDefinition.cast_spell_on_expiry -->
#### `ItemDefinition:cast_spell_on_expiry(options)` {#itemdefinition-cast_spell_on_expiry}

Cast a spell through the native expiry action when the active countdown ends.

- **Parameters**
    - `options` ([<code>ItemSpellUseOptions</code>](class-index.md#itemspelluseoptions)) — Value for options.
- **Returns**
    - [<code>ItemDefinition</code>](#itemdefinition) — self

<!-- ccb-lua-function:ItemDefinition.clear_flags -->
#### `ItemDefinition:clear_flags()` {#itemdefinition-clear_flags}

Clear inherited and staged item flags. Add replacement flags with flag.

- **Parameters**
    - None
- **Returns**
    - [<code>ItemDefinition</code>](#itemdefinition) — self

<!-- ccb-lua-function:ItemDefinition.clear_melee_damage -->
#### `ItemDefinition:clear_melee_damage()` {#itemdefinition-clear_melee_damage}

Clear inherited and staged melee damage. Add replacement values with melee_damage.

- **Parameters**
    - None
- **Returns**
    - [<code>ItemDefinition</code>](#itemdefinition) — self

<!-- ccb-lua-function:ItemDefinition.clear_mounted_charge -->
#### `ItemDefinition:clear_mounted_charge()` {#itemdefinition-clear_mounted_charge}

Remove an inherited mounted charge profile.

- **Parameters**
    - None
- **Returns**
    - [<code>ItemDefinition</code>](#itemdefinition)

<!-- ccb-lua-function:ItemDefinition.clear_tick_actions -->
#### `ItemDefinition:clear_tick_actions()` {#itemdefinition-clear_tick_actions}

Remove inherited and staged active-processing actions. Activation, expiry and consumption actions are independent.

- **Parameters**
    - None
- **Returns**
    - [<code>ItemDefinition</code>](#itemdefinition) — self

<!-- ccb-lua-function:ItemDefinition.clear_use_actions -->
#### `ItemDefinition:clear_use_actions()` {#itemdefinition-clear_use_actions}

Remove inherited activation actions and reset staged callbacks, transformations, messages, treatment, spell use, cable linking, capture, deployment, fire starting, trap placement, instrument activation, belt assembly, native_use, reveal_map, deploy_appliance, teach_spells and martial_arts_manual. Call on_use afterwards to install a replacement action. Consumption hooks are independent.

- **Parameters**
    - None
- **Returns**
    - [<code>ItemDefinition</code>](#itemdefinition) — self

<!-- ccb-lua-function:ItemDefinition.comestible -->
#### `ItemDefinition:comestible(options)` {#itemdefinition-comestible}

Perform the comestible operation on `ItemDefinition`.

- **Parameters**
    - `options` ([<code>ComestibleDefinitionOptions</code>](#comestibledefinitionoptions)) — Value for options.
- **Returns**
    - [<code>ItemDefinition</code>](#itemdefinition) — self

<!-- ccb-lua-function:ItemDefinition.conditional_names -->
#### `ItemDefinition:conditional_names(rules)` {#itemdefinition-conditional_names}

Replace inherited conditional names. The native item name applies the supplied rules in order.

- **Parameters**
    - `rules` (<code>ItemConditionalName[]</code>) — Value for rules.
- **Returns**
    - [<code>ItemDefinition</code>](#itemdefinition) — self

<!-- ccb-lua-function:ItemDefinition.container_pocket -->
#### `ItemDefinition:container_pocket(options)` {#itemdefinition-container_pocket}

Append an ordinary native storage pocket. Existing pockets keep their order.

- **Parameters**
    - `options` ([<code>ItemContainerPocketOptions</code>](class-index.md#itemcontainerpocketoptions)) — Value for options.
- **Returns**
    - [<code>ItemDefinition</code>](#itemdefinition) — self
- **Example** (Add a watertight container pocket)

  ```lua
  -- Add a 500 ml / 1 kg watertight pocket; sealing slows spoilage to 0.25x
  pack:container_pocket {
      description = "Sealed bladder",
      max_volume_ml = 500,
      max_weight_milligrams = 1000000,
      watertight = true,
      sealed_spoil_multiplier = 0.25,
  }
  ```

<!-- ccb-lua-function:ItemDefinition.deploy_appliance -->
#### `ItemDefinition:deploy_appliance(base_item)` {#itemdefinition-deploy_appliance}

Install native appliance deployment using the given appliance base item.

- **Parameters**
    - `base_item` (<code>string</code>) — Item ID used by the native appliance deployment action.
- **Returns**
    - [<code>ItemDefinition</code>](#itemdefinition) — self

<!-- ccb-lua-function:ItemDefinition.deploy_furniture -->
#### `ItemDefinition:deploy_furniture(furniture_id)` {#itemdefinition-deploy_furniture}

Install the native furniture deployment action, including its target choice and placement checks.

- **Parameters**
    - `furniture_id` (<code>string</code>) — Native furniture id.
- **Returns**
    - [<code>ItemDefinition</code>](#itemdefinition) — self

<!-- ccb-lua-function:ItemDefinition.deploy_monster -->
#### `ItemDefinition:deploy_monster(options)` {#itemdefinition-deploy_monster}

Install the native item deployment action with its normal placement and programming checks.

- **Parameters**
    - `options` ([<code>ItemMonsterDeploymentOptions</code>](class-index.md#itemmonsterdeploymentoptions)) — Value for options.
- **Returns**
    - [<code>ItemDefinition</code>](#itemdefinition) — self

<!-- ccb-lua-function:ItemDefinition.fault -->
#### `ItemDefinition:fault(id, weight)` {#itemdefinition-fault}

Append a possible native fault to the item.

- **Parameters**
    - `id` (<code>string</code>) — Value for id.
    - `weight` (<code>integer</code>) — Value for weight.
- **Returns**
    - [<code>ItemDefinition</code>](#itemdefinition)

<!-- ccb-lua-function:ItemDefinition.fault_group -->
#### `ItemDefinition:fault_group(id, options)` {#itemdefinition-fault_group}

Append faults from a native fault group.

- **Parameters**
    - `id` (<code>string</code>) — Value for id.
    - `options` ([<code>ItemFaultGroupOptions</code>](class-index.md#itemfaultgroupoptions)) — Value for options.
- **Returns**
    - [<code>ItemDefinition</code>](#itemdefinition)

<!-- ccb-lua-function:ItemDefinition.file_storage_pocket -->
#### `ItemDefinition:file_storage_pocket(options)` {#itemdefinition-file_storage_pocket}

Append a native electronic file storage pocket in call order.

- **Parameters**
    - `options` ([<code>ItemFileStoragePocketOptions</code>](class-index.md#itemfilestoragepocketoptions)) — Value for options.
- **Returns**
    - [<code>ItemDefinition</code>](#itemdefinition) — self
- **Example** (Add an electronic storage pocket)

  ```lua
  -- Add a 4096 KB internal electronic file-storage pocket
  device:file_storage_pocket {
      description = "Internal SSD",
      max_volume_ml = 50,
      max_weight_milligrams = 100000,
      memory_kb = 4096,
  }
  ```

<!-- ccb-lua-function:ItemDefinition.firestarter -->
#### `ItemDefinition:firestarter(options)` {#itemdefinition-firestarter}

Install the native fire-starting action and its targeting flow.

- **Parameters**
    - `options` ([<code>ItemFirestarterOptions</code>](class-index.md#itemfirestarteroptions)) — Value for options.
- **Returns**
    - [<code>ItemDefinition</code>](#itemdefinition) — self

<!-- ccb-lua-function:ItemDefinition.flag -->
#### `ItemDefinition:flag(id)` {#itemdefinition-flag}

Perform the flag operation on `ItemDefinition`.

- **Parameters**
    - `id` (<code>string</code>) — Value for id.
- **Returns**
    - [<code>ItemDefinition</code>](#itemdefinition) — self

<!-- ccb-lua-function:ItemDefinition.heal -->
#### `ItemDefinition:heal(options)` {#itemdefinition-heal}

Install native first-aid targeting, skill scaling and item consumption.

- **Parameters**
    - `options` ([<code>ItemHealingOptions</code>](class-index.md#itemhealingoptions)) — Value for options.
- **Returns**
    - [<code>ItemDefinition</code>](#itemdefinition) — self

<!-- ccb-lua-function:ItemDefinition.link_cable -->
#### `ItemDefinition:link_cable(options)` {#itemdefinition-link_cable}

Install the native cable action and its endpoint selection.

- **Parameters**
    - `options` ([<code>ItemCableLinkOptions</code>](class-index.md#itemcablelinkoptions)) — Value for options.
- **Returns**
    - [<code>ItemDefinition</code>](#itemdefinition) — self

<!-- ccb-lua-function:ItemDefinition.magazine_ammo -->
#### `ItemDefinition:magazine_ammo(ammo_type, capacity)` {#itemdefinition-magazine_ammo}

Perform the magazine ammo operation on `ItemDefinition`.

- **Parameters**
    - `ammo_type` (<code>string</code>) — Value for ammo type.
    - `capacity` (<code>integer</code>) — Value for capacity.
- **Returns**
    - [<code>ItemDefinition</code>](#itemdefinition) — self

<!-- ccb-lua-function:ItemDefinition.magazine_capacity -->
#### `ItemDefinition:magazine_capacity(capacity)` {#itemdefinition-magazine_capacity}

Perform the magazine capacity operation on `ItemDefinition`.

- **Parameters**
    - `capacity` (<code>integer</code>) — Positive legacy magazine capacity, independent of per-ammo pocket restrictions.
- **Returns**
    - [<code>ItemDefinition</code>](#itemdefinition) — self

<!-- ccb-lua-function:ItemDefinition.magazine_pocket -->
#### `ItemDefinition:magazine_pocket(options)` {#itemdefinition-magazine_pocket}

Append a native ammunition magazine pocket in call order.

- **Parameters**
    - `options` ([<code>ItemMagazinePocketOptions</code>](class-index.md#itemmagazinepocketoptions)) — Value for options.
- **Returns**
    - [<code>ItemDefinition</code>](#itemdefinition) — self
- **Example** (Add a magazine pocket)

  ```lua
  -- Add a rigid magazine pocket holding up to fifteen 9mm rounds
  rig:magazine_pocket {
      description = "Spare mag pouch",
      ammo_capacities = { ["9mm"] = 15 },
      rigid = true,
  }
  ```

<!-- ccb-lua-function:ItemDefinition.magazine_well -->
#### `ItemDefinition:magazine_well(options)` {#itemdefinition-magazine_well}

Append one native magazine-well pocket. Existing pockets remain in their original order.

- **Parameters**
    - `options` ([<code>MagazineWellDefinitionOptions</code>](#magazinewelldefinitionoptions)) — Value for options.
- **Returns**
    - [<code>ItemDefinition</code>](#itemdefinition) — self

<!-- ccb-lua-function:ItemDefinition.martial_arts_manual -->
#### `ItemDefinition:martial_arts_manual()` {#itemdefinition-martial_arts_manual}

Install the native martial-arts learning action. The book supplies the style.

- **Parameters**
    - None
- **Returns**
    - [<code>ItemDefinition</code>](#itemdefinition) — self

<!-- ccb-lua-function:ItemDefinition.mass_grams -->
#### `ItemDefinition:mass_grams(grams)` {#itemdefinition-mass_grams}

Perform the mass grams operation on `ItemDefinition`.

- **Parameters**
    - `grams` (<code>integer</code>) — Value for grams.
- **Returns**
    - [<code>ItemDefinition</code>](#itemdefinition) — self

<!-- ccb-lua-function:ItemDefinition.mass_milligrams -->
#### `ItemDefinition:mass_milligrams(milligrams)` {#itemdefinition-mass_milligrams}

Perform the mass milligrams operation on `ItemDefinition`.

- **Parameters**
    - `milligrams` (<code>integer</code>) — Non-negative native signed-64-bit mass. Replaces any previously staged gram mass.
- **Returns**
    - [<code>ItemDefinition</code>](#itemdefinition) — self

<!-- ccb-lua-function:ItemDefinition.material -->
#### `ItemDefinition:material(id, portions)` {#itemdefinition-material}

Perform the material operation on `ItemDefinition`.

- **Parameters**
    - `id` (<code>string</code>) — Value for id.
    - `portions` (<code>integer</code>) — Value for portions.
- **Returns**
    - [<code>ItemDefinition</code>](#itemdefinition) — self

<!-- ccb-lua-function:ItemDefinition.melee_damage -->
#### `ItemDefinition:melee_damage(damage_type, amount)` {#itemdefinition-melee_damage}

Perform the melee damage operation on `ItemDefinition`.

- **Parameters**
    - `damage_type` (<code>string</code>) — Value for damage type.
    - `amount` (<code>number</code>) — Value for amount.
- **Returns**
    - [<code>ItemDefinition</code>](#itemdefinition) — self

<!-- ccb-lua-function:ItemDefinition.message_on_use -->
#### `ItemDefinition:message_on_use(options)` {#itemdefinition-message_on_use}

Install the native message action, which displays text without consuming charges.

- **Parameters**
    - `options` ([<code>ItemUseMessageOptions</code>](class-index.md#itemusemessageoptions)) — Value for options.
- **Returns**
    - [<code>ItemDefinition</code>](#itemdefinition) — self

<!-- ccb-lua-function:ItemDefinition.mounted_charge -->
#### `ItemDefinition:mounted_charge(options)` {#itemdefinition-mounted_charge}

Set the native mounted charge profile.

- **Parameters**
    - `options` ([<code>ItemMountedChargeOptions</code>](class-index.md#itemmountedchargeoptions)) — Value for options.
- **Returns**
    - [<code>ItemDefinition</code>](#itemdefinition)

<!-- ccb-lua-function:ItemDefinition.music_on_tick -->
#### `ItemDefinition:music_on_tick(options)` {#itemdefinition-music_on_tick}

Play music through native active-item processing.

- **Parameters**
    - `options` ([<code>ItemTickMusicOptions</code>](class-index.md#itemtickmusicoptions)) — Value for options.
- **Returns**
    - [<code>ItemDefinition</code>](#itemdefinition) — self

<!-- ccb-lua-function:ItemDefinition.native_on_expiry -->
#### `ItemDefinition:native_on_expiry(action)` {#itemdefinition-native_on_expiry}

Set a single parameterless native action to run when the active countdown expires.

- **Parameters**
    - `action` (<code>string</code>) — Registered native action ID.
- **Returns**
    - [<code>ItemDefinition</code>](#itemdefinition) — self

<!-- ccb-lua-function:ItemDefinition.native_on_tick -->
#### `ItemDefinition:native_on_tick(action)` {#itemdefinition-native_on_tick}

Install a parameterless native action for active item processing.

- **Parameters**
    - `action` (<code>string</code>) — Registered native action ID.
- **Returns**
    - [<code>ItemDefinition</code>](#itemdefinition) — self

<!-- ccb-lua-function:ItemDefinition.native_use -->
#### `ItemDefinition:native_use(action)` {#itemdefinition-native_use}

Attach a registered native item action that requires no per-item configuration.

- **Parameters**
    - `action` (<code>string</code>) — Native action ID.
- **Returns**
    - [<code>ItemDefinition</code>](#itemdefinition) — self

<!-- ccb-lua-function:ItemDefinition.on_consume -->
#### `ItemDefinition:on_consume(handler_id, label)` {#itemdefinition-on_consume}

Perform the on consume operation on `ItemDefinition`.

- **Parameters**
    - `handler_id` (<code>string</code>) — Value for handler id.
    - `label` (<code>string</code>, optional) — Value for label.
- **Returns**
    - [<code>ItemDefinition</code>](#itemdefinition) — self

<!-- ccb-lua-function:ItemDefinition.on_tick -->
#### `ItemDefinition:on_tick(handler_id)` {#itemdefinition-on_tick}

Append one named Lua callback to the item's native active-processing actions. The callback has the same item/character/position payload as on_use; character is nil for an uncarried item. It runs only when native processing ticks the active item, including on the map. Return nil or zero for ordinary ticking; a positive native return retains the engine's charge/destruction policy.

- **Parameters**
    - `handler_id` (<code>string</code>) — Registered handler id.
- **Returns**
    - [<code>ItemDefinition</code>](#itemdefinition) — self

<!-- ccb-lua-function:ItemDefinition.on_use -->
#### `ItemDefinition:on_use(handler_id, label, description, options)` {#itemdefinition-on_use}

Perform the on use operation on `ItemDefinition`.

- **Parameters**
    - `handler_id` (<code>string</code>) — Value for handler id.
    - `label` (<code>string|LocalizedText</code>, optional) — Action menu label; content.text stays dynamically translated, plain strings remain literal, and omission defaults to handler_id.
    - `description` (<code>string|LocalizedText</code>, optional) — Action description shown in item info.
    - `options` ([<code>ItemUseActionOptions</code>](class-index.md#itemuseactionoptions), optional) — Value for options.
- **Returns**
    - [<code>ItemDefinition</code>](#itemdefinition) — self
- **Example** (Bind an on-use handler to an item)

  ```lua
  -- Bind a handler registered via ccb.runtime.handler plus its action-menu label
  charm:on_use("use_cleanwater_charm", "Listen to the charm")
  ```

<!-- ccb-lua-function:ItemDefinition.passive_enchantment -->
#### `ItemDefinition:passive_enchantment(enchantment_id)` {#itemdefinition-passive_enchantment}

Append a passive native enchantment, preserving item-instance behavior and inherited passives.

- **Parameters**
    - `enchantment_id` (<code>string</code>) — Existing or same-transaction enchantment id.
- **Returns**
    - [<code>ItemDefinition</code>](#itemdefinition) — self

<!-- ccb-lua-function:ItemDefinition.place_trap -->
#### `ItemDefinition:place_trap(options)` {#itemdefinition-place_trap}

Install the native trap placement action with its ordinary restrictions.

- **Parameters**
    - `options` ([<code>ItemTrapPlacementOptions</code>](class-index.md#itemtrapplacementoptions)) — Value for options.
- **Returns**
    - [<code>ItemDefinition</code>](#itemdefinition) — self

<!-- ccb-lua-function:ItemDefinition.play_instrument -->
#### `ItemDefinition:play_instrument()` {#itemdefinition-play_instrument}

Install the native action that starts or stops playing the instrument.

- **Parameters**
    - None
- **Returns**
    - [<code>ItemDefinition</code>](#itemdefinition) — self

<!-- ccb-lua-function:ItemDefinition.price_cents -->
#### `ItemDefinition:price_cents(cents)` {#itemdefinition-price_cents}

Perform the price cents operation on `ItemDefinition`.

- **Parameters**
    - `cents` (<code>integer</code>) — Value for cents.
- **Returns**
    - [<code>ItemDefinition</code>](#itemdefinition) — self

<!-- ccb-lua-function:ItemDefinition.price_postapoc_cents -->
#### `ItemDefinition:price_postapoc_cents(cents)` {#itemdefinition-price_postapoc_cents}

Perform the price postapoc cents operation on `ItemDefinition`.

- **Parameters**
    - `cents` (<code>integer</code>) — Value for cents.
- **Returns**
    - [<code>ItemDefinition</code>](#itemdefinition) — self

<!-- ccb-lua-function:ItemDefinition.quality -->
#### `ItemDefinition:quality(id, level, speed)` {#itemdefinition-quality}

Perform the quality operation on `ItemDefinition`.

- **Parameters**
    - `id` (<code>string</code>) — Value for id.
    - `level` (<code>integer</code>) — Value for level.
    - `speed` (<code>number</code>, optional) — Positive native quality speed multiplier. Defaults to one.
- **Returns**
    - [<code>ItemDefinition</code>](#itemdefinition) — self
- **Example** (Give an item CUT level 3 tool quality)

  ```lua
  tool:quality("CUT", 3)        -- Level 3 cutting quality (default speed 1.0)
  tool:quality("SAW_M", 1, 1.2) -- Level 1 metal sawing at 1.2x work speed
  ```

<!-- ccb-lua-function:ItemDefinition.replace_material -->
#### `ItemDefinition:replace_material(original, replacement)` {#itemdefinition-replace_material}

Substitute a material and adjust mass using the two material densities. Multiple substitutions apply in call order.

- **Parameters**
    - `original` (<code>string</code>) — Value for original.
    - `replacement` (<code>string</code>) — Value for replacement.
- **Returns**
    - [<code>ItemDefinition</code>](#itemdefinition)

<!-- ccb-lua-function:ItemDefinition.reveal_map -->
#### `ItemDefinition:reveal_map(options)` {#itemdefinition-reveal_map}

Install the native map use action with its ordinary vision and prior-use rules.

- **Parameters**
    - `options` ([<code>ItemMapRevealOptions</code>](class-index.md#itemmaprevealoptions)) — Value for options.
- **Returns**
    - [<code>ItemDefinition</code>](#itemdefinition) — self

<!-- ccb-lua-function:ItemDefinition.sound_on_tick -->
#### `ItemDefinition:sound_on_tick(options)` {#itemdefinition-sound_on_tick}

Emit a native sound while this item is active.

- **Parameters**
    - `options` ([<code>ItemTickSoundOptions</code>](class-index.md#itemticksoundoptions)) — Value for options.
- **Returns**
    - [<code>ItemDefinition</code>](#itemdefinition) — self

<!-- ccb-lua-function:ItemDefinition.teach_spells -->
#### `ItemDefinition:teach_spells(spells)` {#itemdefinition-teach_spells}

Install the native spell-learning action with the supplied spell menu order.

- **Parameters**
    - `spells` (<code>string[]</code>) — Native spell IDs.
- **Returns**
    - [<code>ItemDefinition</code>](#itemdefinition) — self

<!-- ccb-lua-function:ItemDefinition.throw_correction -->
#### `ItemDefinition:throw_correction(options)` {#itemdefinition-throw_correction}

Set a complete throwing correction for compatible projectiles while this item is wielded. Pass nil to clear an inherited profile.

- **Parameters**
    - `options` ([<code>ItemThrowCorrection</code>](class-index.md#itemthrowcorrection), optional) — Value for options.
- **Returns**
    - [<code>ItemDefinition</code>](#itemdefinition) — self

<!-- ccb-lua-function:ItemDefinition.throwing_damage -->
#### `ItemDefinition:throwing_damage(entries)` {#itemdefinition-throwing_damage}

Replace the native throwing damage profile. An empty list restores native default derivation.

- **Parameters**
    - `entries` (<code>ItemDamageEntry[]</code>) — Ordered damage entries. Native rules combine repeated types.
- **Returns**
    - [<code>ItemDefinition</code>](#itemdefinition) — self

<!-- ccb-lua-function:ItemDefinition.tool -->
#### `ItemDefinition:tool(options)` {#itemdefinition-tool}

Ensure the native tool slot exists; unspecified settings remain inherited or use native defaults for a new tool.

- **Parameters**
    - `options` ([<code>ToolDefinitionOptions</code>](#tooldefinitionoptions), optional) — Value for options.
- **Returns**
    - [<code>ItemDefinition</code>](#itemdefinition) — self

<!-- ccb-lua-function:ItemDefinition.transform_into -->
#### `ItemDefinition:transform_into(result)` {#itemdefinition-transform_into}

Set a fixed native result for automatic deactivation, expiry and tool depletion.

- **Parameters**
    - `result` ([<code>ItemTransformationOptions</code>](class-index.md#itemtransformationoptions)) — Value for result.
- **Returns**
    - [<code>ItemDefinition</code>](#itemdefinition) — self

<!-- ccb-lua-function:ItemDefinition.transform_on_tick -->
#### `ItemDefinition:transform_on_tick(options)` {#itemdefinition-transform_on_tick}

Use the native transform action during active item processing.

- **Parameters**
    - `options` ([<code>ItemUseTransformationOptions</code>](class-index.md#itemusetransformationoptions)) — Native transform options without an interactive timer or minimum age.
- **Returns**
    - [<code>ItemDefinition</code>](#itemdefinition) — self

<!-- ccb-lua-function:ItemDefinition.transform_on_use -->
#### `ItemDefinition:transform_on_use(options)` {#itemdefinition-transform_on_use}

Attach the native transformation action and its activation requirements.

- **Parameters**
    - `options` ([<code>ItemUseTransformationOptions</code>](class-index.md#itemusetransformationoptions)) — Value for options.
- **Returns**
    - [<code>ItemDefinition</code>](#itemdefinition) — self

<!-- ccb-lua-function:ItemDefinition.variants -->
#### `ItemDefinition:variants(variants)` {#itemdefinition-variants}

Replace the inherited variant list, preserving the order of the supplied entries.

- **Parameters**
    - `variants` (<code>ItemVariantDefinitionOptions[]</code>) — Value for variants.
- **Returns**
    - [<code>ItemDefinition</code>](#itemdefinition) — self

<!-- ccb-lua-function:ItemDefinition.vitamin -->
#### `ItemDefinition:vitamin(vitamin_id, amount)` {#itemdefinition-vitamin}

Perform the vitamin operation on `ItemDefinition`.

- **Parameters**
    - `vitamin_id` (<code>string</code>) — Existing or same-transaction vitamin id.
    - `amount` (<code>integer</code>) — Vitamin units per serving.
- **Returns**
    - [<code>ItemDefinition</code>](#itemdefinition) — self

<!-- ccb-lua-function:ItemDefinition.volume_ml -->
#### `ItemDefinition:volume_ml(milliliters)` {#itemdefinition-volume_ml}

Perform the volume ml operation on `ItemDefinition`.

- **Parameters**
    - `milliliters` (<code>integer</code>) — Value for milliliters.
- **Returns**
    - [<code>ItemDefinition</code>](#itemdefinition) — self

### `RecipeDefinition` {#recipedefinition}

<!-- ccb-lua-class:RecipeDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:1887</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L1887)

Data structure for recipe definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |

**Functions & Methods (24):**

<!-- ccb-lua-function:RecipeDefinition.batch_discount -->
#### `RecipeDefinition:batch_discount(maximum_percent, at_batch)` {#recipedefinition-batch_discount}

Perform the batch discount operation on `RecipeDefinition`.

- **Parameters**
    - `maximum_percent` (<code>number</code>) — Maximum crafting time discount in percent.
    - `at_batch` (<code>integer</code>) — Batch size at which the discount curve reaches its target.
- **Returns**
    - [<code>RecipeDefinition</code>](#recipedefinition) — self

<!-- ccb-lua-function:RecipeDefinition.batch_setup -->
#### `RecipeDefinition:batch_setup(setup_moves, max_batch)` {#recipedefinition-batch_setup}

Perform the batch setup operation on `RecipeDefinition`.

- **Parameters**
    - `setup_moves` (<code>integer</code>) — Work in moves shared across a batch.
    - `max_batch` (<code>integer</code>, optional) — Maximum number of units that share one setup.
- **Returns**
    - [<code>RecipeDefinition</code>](#recipedefinition) — self

<!-- ccb-lua-function:RecipeDefinition.book -->
#### `RecipeDefinition:book(item_id, skill_level, options)` {#recipedefinition-book}

Perform the book operation on `RecipeDefinition`.

- **Parameters**
    - `item_id` (<code>string</code>) — Existing book item id.
    - `skill_level` (<code>integer</code>, optional) — Required primary skill level. Omit to use the native book and recipe levels.
    - `options` ([<code>RecipeBookOptions</code>](class-index.md#recipebookoptions), optional) — Value for options.
- **Returns**
    - [<code>RecipeDefinition</code>](#recipedefinition) — self

<!-- ccb-lua-function:RecipeDefinition.byproduct -->
#### `RecipeDefinition:byproduct(item_id, count)` {#recipedefinition-byproduct}

Perform the byproduct operation on `RecipeDefinition`.

- **Parameters**
    - `item_id` (<code>string</code>) — Item produced alongside the result.
    - `count` (<code>integer</code>) — Positive byproduct count per craft.
- **Returns**
    - [<code>RecipeDefinition</code>](#recipedefinition) — self

<!-- ccb-lua-function:RecipeDefinition.byproducts_from_group -->
#### `RecipeDefinition:byproducts_from_group(item_group_id)` {#recipedefinition-byproducts_from_group}

Perform the byproducts from group operation on `RecipeDefinition`.

- **Parameters**
    - `item_group_id` (<code>string</code>) — Native item group to roll for each crafted unit.
- **Returns**
    - [<code>RecipeDefinition</code>](#recipedefinition) — self

<!-- ccb-lua-function:RecipeDefinition.camp_blueprint -->
#### `RecipeDefinition:camp_blueprint(options)` {#recipedefinition-camp_blueprint}

Attach a native camp construction blueprint to a recipe. The result token is automatically provided and excluded.

- **Parameters**
    - `options` ([<code>CampBlueprintOptions</code>](services-npcs.md#campblueprintoptions)) — Value for options.
- **Returns**
    - [<code>RecipeDefinition</code>](#recipedefinition) — self

<!-- ccb-lua-function:RecipeDefinition.component -->
#### `RecipeDefinition:component(id, count, requirement, recoverable)` {#recipedefinition-component}

Perform the component operation on `RecipeDefinition`.

- **Parameters**
    - `id` (<code>string</code>) — Value for id.
    - `count` (<code>integer</code>) — Value for count.
    - `requirement` (<code>boolean</code>, optional) — Treat `id` as a native Requirement id.
    - `recoverable` (<code>boolean</code>, optional) — Whether disassembly can recover this component; defaults to true.
- **Returns**
    - [<code>RecipeDefinition</code>](#recipedefinition) — self

<!-- ccb-lua-function:RecipeDefinition.component_any -->
#### `RecipeDefinition:component_any(choices)` {#recipedefinition-component_any}

Perform the component any operation on `RecipeDefinition`.

- **Parameters**
    - `choices` (<code>RecipeComponentAlternative[]</code>) — Dense one-based array with at most 128 entries.
- **Returns**
    - [<code>RecipeDefinition</code>](#recipedefinition) — self
- **Example** (Allow any alternative component)

  ```lua
  -- Entries in one list are OR alternatives: 1 scrap OR 1 steel chunk
  recipe:component_any {
      { id = "scrap", count = 1 },
      { id = "steel_chunk", count = 1 },
  }
  ```

<!-- ccb-lua-function:RecipeDefinition.duration_moves -->
#### `RecipeDefinition:duration_moves(moves)` {#recipedefinition-duration_moves}

Perform the duration moves operation on `RecipeDefinition`.

- **Parameters**
    - `moves` (<code>integer</code>) — Non-negative base duration in moves.
- **Returns**
    - [<code>RecipeDefinition</code>](#recipedefinition) — self

<!-- ccb-lua-function:RecipeDefinition.learn_automatically -->
#### `RecipeDefinition:learn_automatically(skill_id, level)` {#recipedefinition-learn_automatically}

Perform the learn automatically operation on `RecipeDefinition`.

- **Parameters**
    - `skill_id` (<code>string</code>) — Native skill required for automatic learning.
    - `level` (<code>integer</code>) — Minimum skill level.
- **Returns**
    - [<code>RecipeDefinition</code>](#recipedefinition) — self

<!-- ccb-lua-function:RecipeDefinition.learn_by_disassembly -->
#### `RecipeDefinition:learn_by_disassembly(skill_id, level)` {#recipedefinition-learn_by_disassembly}

Perform the learn by disassembly operation on `RecipeDefinition`.

- **Parameters**
    - `skill_id` (<code>string</code>) — Native skill required to learn the crafting recipe through disassembly.
    - `level` (<code>integer</code>) — Minimum skill level.
- **Returns**
    - [<code>RecipeDefinition</code>](#recipedefinition) — self

<!-- ccb-lua-function:RecipeDefinition.on_complete -->
#### `RecipeDefinition:on_complete(handler_id)` {#recipedefinition-on_complete}

Perform the on complete operation on `RecipeDefinition`.

- **Parameters**
    - `handler_id` (<code>string</code>) — Value for handler id.
- **Returns**
    - [<code>RecipeDefinition</code>](#recipedefinition) — self

<!-- ccb-lua-function:RecipeDefinition.proficiency -->
#### `RecipeDefinition:proficiency(proficiency_id, options)` {#recipedefinition-proficiency}

Perform the proficiency operation on `RecipeDefinition`.

- **Parameters**
    - `proficiency_id` (<code>string</code>) — Existing proficiency id.
    - `options` ([<code>RecipeProficiencyOptions</code>](class-index.md#recipeproficiencyoptions), optional) — Value for options.
- **Returns**
    - [<code>RecipeDefinition</code>](#recipedefinition) — self

<!-- ccb-lua-function:RecipeDefinition.quality -->
#### `RecipeDefinition:quality(id, level, count)` {#recipedefinition-quality}

Perform the quality operation on `RecipeDefinition`.

- **Parameters**
    - `id` (<code>string</code>) — Native tool quality id.
    - `level` (<code>integer</code>) — Positive native signed-int required quality level.
    - `count` (<code>integer</code>) — Positive native signed-int number of tools providing the quality.
- **Returns**
    - [<code>RecipeDefinition</code>](#recipedefinition) — self

<!-- ccb-lua-function:RecipeDefinition.quality_any -->
#### `RecipeDefinition:quality_any(choices)` {#recipedefinition-quality_any}

Perform the quality any operation on `RecipeDefinition`.

- **Parameters**
    - `choices` (<code>RequirementQualityAlternative[]</code>) — Dense one-based array of interchangeable qualities.
- **Returns**
    - [<code>RecipeDefinition</code>](#recipedefinition) — self

<!-- ccb-lua-function:RecipeDefinition.remove_result_flag -->
#### `RecipeDefinition:remove_result_flag(flag_id)` {#recipedefinition-remove_result_flag}

Perform the remove result flag operation on `RecipeDefinition`.

- **Parameters**
    - `flag_id` (<code>string</code>) — Native item flag to remove from the crafted result.
- **Returns**
    - [<code>RecipeDefinition</code>](#recipedefinition) — self

<!-- ccb-lua-function:RecipeDefinition.requirement -->
#### `RecipeDefinition:requirement(requirement_id, multiplier)` {#recipedefinition-requirement}

Perform the requirement operation on `RecipeDefinition`.

- **Parameters**
    - `requirement_id` (<code>string</code>) — Native Requirement id.
    - `multiplier` (<code>integer</code>) — Positive multiplier.
- **Returns**
    - [<code>RecipeDefinition</code>](#recipedefinition) — self

<!-- ccb-lua-function:RecipeDefinition.requires_skill -->
#### `RecipeDefinition:requires_skill(id, level)` {#recipedefinition-requires_skill}

Perform the requires skill operation on `RecipeDefinition`.

- **Parameters**
    - `id` (<code>string</code>) — Value for id.
    - `level` (<code>integer</code>) — Value for level.
- **Returns**
    - [<code>RecipeDefinition</code>](#recipedefinition) — self

<!-- ccb-lua-function:RecipeDefinition.requires_stat -->
#### `RecipeDefinition:requires_stat(name, minimum)` {#recipedefinition-requires_stat}

Require the crafter to meet a native primary-stat minimum to start crafting.

- **Parameters**
    - `name` (<code>&quot;strength&quot;|&quot;dexterity&quot;|&quot;intelligence&quot;|&quot;perception&quot;</code>) — Value for name.
    - `minimum` (<code>integer</code>) — Native non-negative stat value. Zero clears the requirement.
- **Returns**
    - [<code>RecipeDefinition</code>](#recipedefinition) — self

<!-- ccb-lua-function:RecipeDefinition.result_charges -->
#### `RecipeDefinition:result_charges(charges)` {#recipedefinition-result_charges}

Perform the result charges operation on `RecipeDefinition`.

- **Parameters**
    - `charges` (<code>integer</code>) — Positive number of result charges/servings.
- **Returns**
    - [<code>RecipeDefinition</code>](#recipedefinition) — self

<!-- ccb-lua-function:RecipeDefinition.step -->
#### `RecipeDefinition:step(options)` {#recipedefinition-step}

Append one native crafting stage. Root components and shared requirements remain on the recipe. The native crafter derives the total duration and exertion from the stages.

- **Parameters**
    - `options` ([<code>RecipeStepOptions</code>](class-index.md#recipestepoptions)) — Value for options.
- **Returns**
    - [<code>RecipeDefinition</code>](#recipedefinition) — self

<!-- ccb-lua-function:RecipeDefinition.tool -->
#### `RecipeDefinition:tool(id, count, requirement)` {#recipedefinition-tool}

Perform the tool operation on `RecipeDefinition`.

- **Parameters**
    - `id` (<code>string</code>) — Value for id.
    - `count` (<code>integer</code>) — Positive number of tool instances; tools are not consumed.
    - `requirement` (<code>boolean</code>, optional) — Treat `id` as a native Requirement id.
- **Returns**
    - [<code>RecipeDefinition</code>](#recipedefinition) — self

<!-- ccb-lua-function:RecipeDefinition.tool_any -->
#### `RecipeDefinition:tool_any(choices)` {#recipedefinition-tool_any}

Perform the tool any operation on `RecipeDefinition`.

- **Parameters**
    - `choices` (<code>RecipeToolAlternative[]</code>) — Dense one-based array with at most 128 entries.
- **Returns**
    - [<code>RecipeDefinition</code>](#recipedefinition) — self
- **Example** (Allow any alternative tool)

  ```lua
  -- Require either a hammer or a rock (count means the tool is not consumed)
  recipe:tool_any {
      { id = "hammer", count = 1 },
      { id = "rock", count = 1 },
  }
  ```

<!-- ccb-lua-function:RecipeDefinition.tool_charges -->
#### `RecipeDefinition:tool_charges(id, charges, requirement)` {#recipedefinition-tool_charges}

Perform the tool charges operation on `RecipeDefinition`.

- **Parameters**
    - `id` (<code>string</code>) — Value for id.
    - `charges` (<code>integer</code>) — Positive charges consumed by crafting.
    - `requirement` (<code>boolean</code>, optional) — Treat `id` as a native Requirement id.
- **Returns**
    - [<code>RecipeDefinition</code>](#recipedefinition) — self

### `MonsterDefinition` {#monsterdefinition}

<!-- ccb-lua-class:MonsterDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:3180</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3180)

Data structure for monster definition.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |
| <code>name</code> | <code>fun(self:MonsterDefinition, text:string&#124;LocalizedText):MonsterDefinition</code> | Translatable text for name. |
| <code>plural_name</code> | <code>fun(self:MonsterDefinition, text:string):MonsterDefinition</code> | Callback function for plural name. |
| <code>description</code> | <code>fun(self:MonsterDefinition, text:string&#124;LocalizedText):MonsterDefinition</code> | Translatable text for description. |

**Functions & Methods (20):**

<!-- ccb-lua-function:MonsterDefinition.anger_trigger -->
#### `MonsterDefinition:anger_trigger(trigger)` {#monsterdefinition-anger_trigger}

Perform the anger trigger operation on `MonsterDefinition`.

- **Parameters**
    - `trigger` (<code>&#x27;STALK&#x27;|&#x27;PLAYER_WEAK&#x27;|&#x27;PLAYER_CLOSE&#x27;|&#x27;HOSTILE_SEEN&#x27;|&#x27;HURT&#x27;|&#x27;FIRE&#x27;|&#x27;FRIEND_DIED&#x27;|&#x27;FRIEND_ATTACKED&#x27;|&#x27;SOUND&#x27;|&#x27;PLAYER_NEAR_BABY&#x27;|&#x27;MATING_SEASON&#x27;|&#x27;BRIGHT_LIGHT&#x27;</code>) — Value for trigger.
- **Returns**
    - [<code>MonsterDefinition</code>](#monsterdefinition) — self

<!-- ccb-lua-function:MonsterDefinition.armor -->
#### `MonsterDefinition:armor(damage_type, amount)` {#monsterdefinition-armor}

Perform the armor operation on `MonsterDefinition`.

- **Parameters**
    - `damage_type` (<code>string</code>) — Value for damage type.
    - `amount` (<code>number</code>) — Value for amount.
- **Returns**
    - [<code>MonsterDefinition</code>](#monsterdefinition) — self

<!-- ccb-lua-function:MonsterDefinition.attack -->
#### `MonsterDefinition:attack(attack_id, cooldown)` {#monsterdefinition-attack}

Perform the attack operation on `MonsterDefinition`.

- **Parameters**
    - `attack_id` (<code>string</code>) — Existing or same-transaction MonsterAttack id.
    - `cooldown` (<code>number</code>, optional) — Optional finite non-negative cooldown override.
- **Returns**
    - [<code>MonsterDefinition</code>](#monsterdefinition) — self

<!-- ccb-lua-function:MonsterDefinition.category -->
#### `MonsterDefinition:category(category)` {#monsterdefinition-category}

Perform the category operation on `MonsterDefinition`.

- **Parameters**
    - `category` (<code>string</code>) — Value for category.
- **Returns**
    - [<code>MonsterDefinition</code>](#monsterdefinition) — self

<!-- ccb-lua-function:MonsterDefinition.emission -->
#### `MonsterDefinition:emission(emission_id, interval_turns)` {#monsterdefinition-emission}

Perform the emission operation on `MonsterDefinition`.

- **Parameters**
    - `emission_id` (<code>string</code>) — Existing or same-transaction Emission id.
    - `interval_turns` (<code>integer</code>) — Positive interval.
- **Returns**
    - [<code>MonsterDefinition</code>](#monsterdefinition) — self

<!-- ccb-lua-function:MonsterDefinition.fear_trigger -->
#### `MonsterDefinition:fear_trigger(trigger)` {#monsterdefinition-fear_trigger}

Perform the fear trigger operation on `MonsterDefinition`.

- **Parameters**
    - `trigger` (<code>&#x27;STALK&#x27;|&#x27;PLAYER_WEAK&#x27;|&#x27;PLAYER_CLOSE&#x27;|&#x27;HOSTILE_SEEN&#x27;|&#x27;HURT&#x27;|&#x27;FIRE&#x27;|&#x27;FRIEND_DIED&#x27;|&#x27;FRIEND_ATTACKED&#x27;|&#x27;SOUND&#x27;|&#x27;PLAYER_NEAR_BABY&#x27;|&#x27;MATING_SEASON&#x27;|&#x27;BRIGHT_LIGHT&#x27;</code>) — Value for trigger.
- **Returns**
    - [<code>MonsterDefinition</code>](#monsterdefinition) — self

<!-- ccb-lua-function:MonsterDefinition.flag -->
#### `MonsterDefinition:flag(flag_id)` {#monsterdefinition-flag}

Perform the flag operation on `MonsterDefinition`.

- **Parameters**
    - `flag_id` (<code>string</code>) — Existing or same-transaction MonsterFlag id; `GEN_DORMANT` is not transaction-safe.
- **Returns**
    - [<code>MonsterDefinition</code>](#monsterdefinition) — self

<!-- ccb-lua-function:MonsterDefinition.goal -->
#### `MonsterDefinition:goal(behavior_id)` {#monsterdefinition-goal}

Perform the goal operation on `MonsterDefinition`.

- **Parameters**
    - `behavior_id` (<code>string</code>) — Existing or same-transaction Behavior id.
- **Returns**
    - [<code>MonsterDefinition</code>](#monsterdefinition) — self

<!-- ccb-lua-function:MonsterDefinition.ignore_scent -->
#### `MonsterDefinition:ignore_scent(scent_id)` {#monsterdefinition-ignore_scent}

Perform the ignore scent operation on `MonsterDefinition`.

- **Parameters**
    - `scent_id` (<code>string</code>) — Existing or same-transaction ScentType id.
- **Returns**
    - [<code>MonsterDefinition</code>](#monsterdefinition) — self

<!-- ccb-lua-function:MonsterDefinition.material -->
#### `MonsterDefinition:material(material_id, portions)` {#monsterdefinition-material}

Perform the material operation on `MonsterDefinition`.

- **Parameters**
    - `material_id` (<code>string</code>) — Existing or same-transaction Material id.
    - `portions` (<code>integer</code>, optional) — Positive material portions.
- **Returns**
    - [<code>MonsterDefinition</code>](#monsterdefinition) — self

<!-- ccb-lua-function:MonsterDefinition.melee_damage -->
#### `MonsterDefinition:melee_damage(damage_type, amount, armor_penetration)` {#monsterdefinition-melee_damage}

Perform the melee damage operation on `MonsterDefinition`.

- **Parameters**
    - `damage_type` (<code>string</code>) — Value for damage type.
    - `amount` (<code>number</code>) — Value for amount.
    - `armor_penetration` (<code>number</code>, optional) — Value for armor penetration.
- **Returns**
    - [<code>MonsterDefinition</code>](#monsterdefinition) — self

<!-- ccb-lua-function:MonsterDefinition.on_attack -->
#### `MonsterDefinition:on_attack(handler_id)` {#monsterdefinition-on_attack}

Perform the on attack operation on `MonsterDefinition`.

- **Parameters**
    - `handler_id` (<code>string</code>) — Value for handler id.
- **Returns**
    - [<code>MonsterDefinition</code>](#monsterdefinition) — self

<!-- ccb-lua-function:MonsterDefinition.on_death -->
#### `MonsterDefinition:on_death(handler_id)` {#monsterdefinition-on_death}

Perform the on death operation on `MonsterDefinition`.

- **Parameters**
    - `handler_id` (<code>string</code>) — Handler receiving a CcbMonsterDefinitionDeathPayload.
- **Returns**
    - [<code>MonsterDefinition</code>](#monsterdefinition) — self

<!-- ccb-lua-function:MonsterDefinition.placate_trigger -->
#### `MonsterDefinition:placate_trigger(trigger)` {#monsterdefinition-placate_trigger}

Perform the placate trigger operation on `MonsterDefinition`.

- **Parameters**
    - `trigger` (<code>&#x27;STALK&#x27;|&#x27;PLAYER_WEAK&#x27;|&#x27;PLAYER_CLOSE&#x27;|&#x27;HOSTILE_SEEN&#x27;|&#x27;HURT&#x27;|&#x27;FIRE&#x27;|&#x27;FRIEND_DIED&#x27;|&#x27;FRIEND_ATTACKED&#x27;|&#x27;SOUND&#x27;|&#x27;PLAYER_NEAR_BABY&#x27;|&#x27;MATING_SEASON&#x27;|&#x27;BRIGHT_LIGHT&#x27;</code>) — Value for trigger.
- **Returns**
    - [<code>MonsterDefinition</code>](#monsterdefinition) — self

<!-- ccb-lua-function:MonsterDefinition.regeneration_modifier -->
#### `MonsterDefinition:regeneration_modifier(effect_id, amount)` {#monsterdefinition-regeneration_modifier}

Perform the regeneration modifier operation on `MonsterDefinition`.

- **Parameters**
    - `effect_id` (<code>string</code>) — Existing or same-transaction EffectType id.
    - `amount` (<code>integer</code>) — Native regeneration modifier.
- **Returns**
    - [<code>MonsterDefinition</code>](#monsterdefinition) — self

<!-- ccb-lua-function:MonsterDefinition.species -->
#### `MonsterDefinition:species(species_id)` {#monsterdefinition-species}

Perform the species operation on `MonsterDefinition`.

- **Parameters**
    - `species_id` (<code>string</code>) — Existing or same-transaction Species id.
- **Returns**
    - [<code>MonsterDefinition</code>](#monsterdefinition) — self

<!-- ccb-lua-function:MonsterDefinition.starting_ammo -->
#### `MonsterDefinition:starting_ammo(item_id, amount)` {#monsterdefinition-starting_ammo}

Perform the starting ammo operation on `MonsterDefinition`.

- **Parameters**
    - `item_id` (<code>string</code>) — Existing or same-transaction Item id.
    - `amount` (<code>integer</code>) — Positive starting quantity.
- **Returns**
    - [<code>MonsterDefinition</code>](#monsterdefinition) — self

<!-- ccb-lua-function:MonsterDefinition.track_scent -->
#### `MonsterDefinition:track_scent(scent_id)` {#monsterdefinition-track_scent}

Perform the track scent operation on `MonsterDefinition`.

- **Parameters**
    - `scent_id` (<code>string</code>) — Existing or same-transaction ScentType id.
- **Returns**
    - [<code>MonsterDefinition</code>](#monsterdefinition) — self

<!-- ccb-lua-function:MonsterDefinition.weakpoint_family -->
#### `MonsterDefinition:weakpoint_family(proficiency, options)` {#monsterdefinition-weakpoint_family}

Perform the weakpoint family operation on `MonsterDefinition`.

- **Parameters**
    - `proficiency` (<code>string</code>) — Existing or same-transaction Proficiency id.
    - `options` ([<code>MonsterWeakpointFamilyOptions</code>](class-index.md#monsterweakpointfamilyoptions), optional) — Value for options.
- **Returns**
    - [<code>MonsterDefinition</code>](#monsterdefinition) — self

<!-- ccb-lua-function:MonsterDefinition.weakpoint_set -->
#### `MonsterDefinition:weakpoint_set(set_id)` {#monsterdefinition-weakpoint_set}

Perform the weakpoint set operation on `MonsterDefinition`.

- **Parameters**
    - `set_id` (<code>string</code>) — Existing or same-transaction WeakpointSet id.
- **Returns**
    - [<code>MonsterDefinition</code>](#monsterdefinition) — self

### `EffectTypeDefinition` {#effecttypedefinition}

<!-- ccb-lua-class:EffectTypeDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:2542</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2542)

Data structure for effect type definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |

**Functions & Methods (23):**

<!-- ccb-lua-function:EffectTypeDefinition.apply_message -->
#### `EffectTypeDefinition:apply_message(text, rating)` {#effecttypedefinition-apply_message}

Append an application message starting at intensity one. This series takes precedence over the single constructor message.

- **Parameters**
    - `text` (<code>string|LocalizedText</code>) — Value for text.
    - `rating` (<code>&#x27;neutral&#x27;|&#x27;good&#x27;|&#x27;bad&#x27;|&#x27;mixed&#x27;</code>) — Value for rating.
- **Returns**
    - [<code>EffectTypeDefinition</code>](#effecttypedefinition) — self

<!-- ccb-lua-function:EffectTypeDefinition.blocks_effect -->
#### `EffectTypeDefinition:blocks_effect(id)` {#effecttypedefinition-blocks_effect}

Perform the blocks effect operation on `EffectTypeDefinition`.

- **Parameters**
    - `id` (<code>string</code>) — Existing or same-transaction EffectType id.
- **Returns**
    - [<code>EffectTypeDefinition</code>](#effecttypedefinition) — self

<!-- ccb-lua-function:EffectTypeDefinition.blocks_optional_effect -->
#### `EffectTypeDefinition:blocks_optional_effect(id)` {#effecttypedefinition-blocks_optional_effect}

Suppress the effect if it is supplied by an enabled Mod.

- **Parameters**
    - `id` (<code>string</code>) — Native effect id.
- **Returns**
    - [<code>EffectTypeDefinition</code>](#effecttypedefinition) — self

<!-- ccb-lua-function:EffectTypeDefinition.death_chance -->
#### `EffectTypeDefinition:death_chance(options)` {#effecttypedefinition-death_chance}

Perform the death chance operation on `EffectTypeDefinition`.

- **Parameters**
    - `options` ([<code>EffectDeathChanceOptions</code>](class-index.md#effectdeathchanceoptions)) — Appends to the normal series and optionally the separate resisted series. Higher intensities repeat the last entry. With an empty resisted series, resistance skips the roll.
- **Returns**
    - [<code>EffectTypeDefinition</code>](#effecttypedefinition) — self

<!-- ccb-lua-function:EffectTypeDefinition.decay_message -->
#### `EffectTypeDefinition:decay_message(text, rating)` {#effecttypedefinition-decay_message}

Append the message for falling to this intensity, starting at intensity one.

- **Parameters**
    - `text` (<code>string|LocalizedText</code>) — Value for text.
    - `rating` (<code>&#x27;neutral&#x27;|&#x27;good&#x27;|&#x27;bad&#x27;|&#x27;mixed&#x27;</code>) — Value for rating.
- **Returns**
    - [<code>EffectTypeDefinition</code>](#effecttypedefinition) — self

<!-- ccb-lua-function:EffectTypeDefinition.description -->
#### `EffectTypeDefinition:description(text)` {#effecttypedefinition-description}

Perform the description operation on `EffectTypeDefinition`.

- **Parameters**
    - `text` (<code>string|LocalizedText</code>) — Value for text.
- **Returns**
    - [<code>EffectTypeDefinition</code>](#effecttypedefinition) — self

<!-- ccb-lua-function:EffectTypeDefinition.enchantment -->
#### `EffectTypeDefinition:enchantment(id)` {#effecttypedefinition-enchantment}

Append an enchantment in authored order; repeated references remain repeated.

- **Parameters**
    - `id` (<code>string</code>) — Existing or same-transaction Enchantment id.
- **Returns**
    - [<code>EffectTypeDefinition</code>](#effecttypedefinition) — self

<!-- ccb-lua-function:EffectTypeDefinition.flag -->
#### `EffectTypeDefinition:flag(id)` {#effecttypedefinition-flag}

Perform the flag operation on `EffectTypeDefinition`.

- **Parameters**
    - `id` (<code>string</code>) — Value for id.
- **Returns**
    - [<code>EffectTypeDefinition</code>](#effecttypedefinition) — self

<!-- ccb-lua-function:EffectTypeDefinition.immune_bodypart_flag -->
#### `EffectTypeDefinition:immune_bodypart_flag(id)` {#effecttypedefinition-immune_bodypart_flag}

Perform the immune bodypart flag operation on `EffectTypeDefinition`.

- **Parameters**
    - `id` (<code>string</code>) — Value for id.
- **Returns**
    - [<code>EffectTypeDefinition</code>](#effecttypedefinition) — self

<!-- ccb-lua-function:EffectTypeDefinition.immune_character_flag -->
#### `EffectTypeDefinition:immune_character_flag(id)` {#effecttypedefinition-immune_character_flag}

Perform the immune character flag operation on `EffectTypeDefinition`.

- **Parameters**
    - `id` (<code>string</code>) — Value for id.
- **Returns**
    - [<code>EffectTypeDefinition</code>](#effecttypedefinition) — self

<!-- ccb-lua-function:EffectTypeDefinition.limb_score -->
#### `EffectTypeDefinition:limb_score(score_id, options)` {#effecttypedefinition-limb_score}

Append a native limb score modifier. The effect flags select local or global application.

- **Parameters**
    - `score_id` (<code>string</code>) — Existing or same-transaction LimbScore id.
    - `options` ([<code>EffectLimbScoreOptions</code>](class-index.md#effectlimbscoreoptions)) — Value for options.
- **Returns**
    - [<code>EffectTypeDefinition</code>](#effecttypedefinition) — self

<!-- ccb-lua-function:EffectTypeDefinition.miss_message -->
#### `EffectTypeDefinition:miss_message(text, weight)` {#effecttypedefinition-miss_message}

Append a weighted reason for a melee miss.

- **Parameters**
    - `text` (<code>string|LocalizedText</code>) — Value for text.
    - `weight` (<code>integer</code>) — Nonnegative native weight.
- **Returns**
    - [<code>EffectTypeDefinition</code>](#effecttypedefinition) — self

<!-- ccb-lua-function:EffectTypeDefinition.modifier -->
#### `EffectTypeDefinition:modifier(kind, action, options)` {#effecttypedefinition-modifier}

Perform the modifier operation on `EffectTypeDefinition`.

- **Parameters**
    - `kind` (<code>&#x27;pain&#x27;|&#x27;cough&#x27;|&#x27;hurt&#x27;|&#x27;strength&#x27;|&#x27;dexterity&#x27;|&#x27;perception&#x27;|&#x27;intelligence&#x27;|&#x27;speed&#x27;|&#x27;health&#x27;|&#x27;health_modifier&#x27;|&#x27;sleepiness&#x27;|&#x27;painkiller&#x27;|&#x27;radiation&#x27;|&#x27;vomiting&#x27;|&#x27;healing&#x27;|&#x27;healing_head&#x27;|&#x27;healing_torso&#x27;|&#x27;dodge&#x27;|&#x27;hit&#x27;|&#x27;bash&#x27;|&#x27;cut&#x27;|&#x27;stamina&#x27;|&#x27;stimulant&#x27;|&#x27;perspiration&#x27;|&#x27;hunger&#x27;|&#x27;thirst&#x27;|&#x27;focus&#x27;|&#x27;sensitivity&#x27;|&#x27;blood_pressure&#x27;|&#x27;heart_rate&#x27;|&#x27;respiratory_rate&#x27;|&#x27;sleep&#x27;|&#x27;size&#x27;</code>) — Value for kind.
    - `action` (<code>&#x27;amount&#x27;|&#x27;minimum&#x27;|&#x27;maximum&#x27;|&#x27;minimum_value&#x27;|&#x27;maximum_value&#x27;|&#x27;chance_numerator&#x27;|&#x27;chance_denominator&#x27;|&#x27;tick&#x27;</code>) — Stats and healing accept amount only. Cough and vomiting accept chance and tick. Value bounds follow the native modifier kind.
    - `options` ([<code>EffectModifierOptions</code>](class-index.md#effectmodifieroptions)) — Finite native modifier values; setting the same kind/action replaces its previous value.
- **Returns**
    - [<code>EffectTypeDefinition</code>](#effecttypedefinition) — self

<!-- ccb-lua-function:EffectTypeDefinition.monster_death_chance -->
#### `EffectTypeDefinition:monster_death_chance(numerator, denominator)` {#effecttypedefinition-monster_death_chance}

Append a monster-only death chance starting at intensity one. Higher intensities repeat the last entry. A resisted effect or a Character skips the roll. Use a separate effect for general death chances.

- **Parameters**
    - `numerator` (<code>integer</code>) — Native chance numerator.
    - `denominator` (<code>integer</code>) — Positive native probability denominator.
- **Returns**
    - [<code>EffectTypeDefinition</code>](#effecttypedefinition) — self

<!-- ccb-lua-function:EffectTypeDefinition.name -->
#### `EffectTypeDefinition:name(text)` {#effecttypedefinition-name}

Perform the name operation on `EffectTypeDefinition`.

- **Parameters**
    - `text` (<code>string|LocalizedText</code>) — Value for text.
- **Returns**
    - [<code>EffectTypeDefinition</code>](#effecttypedefinition) — self

<!-- ccb-lua-function:EffectTypeDefinition.on_hit_effect_duration -->
#### `EffectTypeDefinition:on_hit_effect_duration(effect_id, multiplier, same_body_part)` {#effecttypedefinition-on_hit_effect_duration}

Scale the duration of a matching effect applied by native hit processing.

- **Parameters**
    - `effect_id` (<code>string</code>) — Existing or same-transaction EffectType id.
    - `multiplier` (<code>number</code>) — Finite native multiplier. Multiple active sources multiply together.
    - `same_body_part` (<code>boolean</code>, optional) — Require the source effect to be on the affected body part. Defaults to false.
- **Returns**
    - [<code>EffectTypeDefinition</code>](#effecttypedefinition) — self

<!-- ccb-lua-function:EffectTypeDefinition.reduced_description -->
#### `EffectTypeDefinition:reduced_description(text)` {#effecttypedefinition-reduced_description}

Perform the reduced description operation on `EffectTypeDefinition`.

- **Parameters**
    - `text` (<code>string|LocalizedText</code>) — Value for text.
- **Returns**
    - [<code>EffectTypeDefinition</code>](#effecttypedefinition) — self

<!-- ccb-lua-function:EffectTypeDefinition.removes_effect -->
#### `EffectTypeDefinition:removes_effect(id)` {#effecttypedefinition-removes_effect}

Append an effect to remove during native processing, in authored order.

- **Parameters**
    - `id` (<code>string</code>) — Existing or same-transaction EffectType id.
- **Returns**
    - [<code>EffectTypeDefinition</code>](#effecttypedefinition) — self

<!-- ccb-lua-function:EffectTypeDefinition.removes_optional_effect -->
#### `EffectTypeDefinition:removes_optional_effect(id)` {#effecttypedefinition-removes_optional_effect}

Append an effect to remove when it exists, including when another enabled Mod supplies it.

- **Parameters**
    - `id` (<code>string</code>) — Native effect id. An absent effect has no removal action.
- **Returns**
    - [<code>EffectTypeDefinition</code>](#effecttypedefinition) — self

<!-- ccb-lua-function:EffectTypeDefinition.resist_effect -->
#### `EffectTypeDefinition:resist_effect(id)` {#effecttypedefinition-resist_effect}

Perform the resist effect operation on `EffectTypeDefinition`.

- **Parameters**
    - `id` (<code>string</code>) — Existing or same-transaction EffectType id.
- **Returns**
    - [<code>EffectTypeDefinition</code>](#effecttypedefinition) — self

<!-- ccb-lua-function:EffectTypeDefinition.resist_optional_effect -->
#### `EffectTypeDefinition:resist_optional_effect(id)` {#effecttypedefinition-resist_optional_effect}

Use resistance values when the target has this effect. An absent effect does not grant resistance.

- **Parameters**
    - `id` (<code>string</code>) — Native effect id, including an id supplied by another enabled Mod.
- **Returns**
    - [<code>EffectTypeDefinition</code>](#effecttypedefinition) — self

<!-- ccb-lua-function:EffectTypeDefinition.resist_trait -->
#### `EffectTypeDefinition:resist_trait(id)` {#effecttypedefinition-resist_trait}

Perform the resist trait operation on `EffectTypeDefinition`.

- **Parameters**
    - `id` (<code>string</code>) — Value for id.
- **Returns**
    - [<code>EffectTypeDefinition</code>](#effecttypedefinition) — self

<!-- ccb-lua-function:EffectTypeDefinition.vitamin -->
#### `EffectTypeDefinition:vitamin(vitamin_id, options)` {#effecttypedefinition-vitamin}

Append one native vitamin modifier. Multiple modifiers for the same vitamin run in authored order.

- **Parameters**
    - `vitamin_id` (<code>string</code>) — Existing or same-transaction Vitamin id.
    - `options` ([<code>EffectVitaminOptions</code>](class-index.md#effectvitaminoptions)) — Value for options.
- **Returns**
    - [<code>EffectTypeDefinition</code>](#effecttypedefinition) — self

### `ConstructionDefinition` {#constructiondefinition}

<!-- ccb-lua-class:ConstructionDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:4568</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4568)

Data structure for construction definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |

**Functions & Methods (6):**

<!-- ccb-lua-function:ConstructionDefinition.post_flag -->
#### `ConstructionDefinition:post_flag(flag_id)` {#constructiondefinition-post_flag}

Perform the post flag operation on `ConstructionDefinition`.

- **Parameters**
    - `flag_id` (<code>string</code>) — Native flag applied after the construction.
- **Returns**
    - [<code>ConstructionDefinition</code>](#constructiondefinition) — self

<!-- ccb-lua-function:ConstructionDefinition.pre_flag -->
#### `ConstructionDefinition:pre_flag(flag_id, force_terrain)` {#constructiondefinition-pre_flag}

Perform the pre flag operation on `ConstructionDefinition`.

- **Parameters**
    - `flag_id` (<code>string</code>) — Native flag required before the construction.
    - `force_terrain` (<code>boolean</code>, optional) — Whether the flag forces the terrain check.
- **Returns**
    - [<code>ConstructionDefinition</code>](#constructiondefinition) — self

<!-- ccb-lua-function:ConstructionDefinition.pre_terrain -->
#### `ConstructionDefinition:pre_terrain(terrain_id)` {#constructiondefinition-pre_terrain}

Perform the pre terrain operation on `ConstructionDefinition`.

- **Parameters**
    - `terrain_id` (<code>string</code>) — Terrain or furniture id required before the construction.
- **Returns**
    - [<code>ConstructionDefinition</code>](#constructiondefinition) — self

<!-- ccb-lua-function:ConstructionDefinition.precheck -->
#### `ConstructionDefinition:precheck(name)` {#constructiondefinition-precheck}

Perform the precheck operation on `ConstructionDefinition`.

- **Parameters**
    - `name` (<code>string</code>) — Built-in construction placement check, such as "check_empty".
- **Returns**
    - [<code>ConstructionDefinition</code>](#constructiondefinition) — self

<!-- ccb-lua-function:ConstructionDefinition.requires_skill -->
#### `ConstructionDefinition:requires_skill(skill_id, level)` {#constructiondefinition-requires_skill}

Perform the requires skill operation on `ConstructionDefinition`.

- **Parameters**
    - `skill_id` (<code>string</code>) — Native skill id.
    - `level` (<code>integer</code>) — Non-negative minimum skill level.
- **Returns**
    - [<code>ConstructionDefinition</code>](#constructiondefinition) — self

<!-- ccb-lua-function:ConstructionDefinition.using_requirement -->
#### `ConstructionDefinition:using_requirement(requirement_id, multiplier)` {#constructiondefinition-using_requirement}

Perform the using requirement operation on `ConstructionDefinition`.

- **Parameters**
    - `requirement_id` (<code>string</code>) — Native requirement id consumed by the construction.
    - `multiplier` (<code>integer</code>) — Positive requirement multiplier.
- **Returns**
    - [<code>ConstructionDefinition</code>](#constructiondefinition) — self

### `ScriptMapgenContext` {#scriptmapgencontext}

<!-- ccb-lua-class:ScriptMapgenContext -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:13528</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13528)

Callback-scoped mapgen transaction context. A callback transaction failure automatically rolls back its mapgen mutations. Ordinary `services` write operations are prohibited from mapgen callbacks; use this context's transactional operations instead.

**Functions & Methods (58):**

<!-- ccb-lua-function:ScriptMapgenContext.above -->
#### `ScriptMapgenContext:above()` {#scriptmapgencontext-above}

Perform the above operation on `ScriptMapgenContext`.

- **Parameters**
    - None
- **Returns**
    - [<code>GameId</code>](entrypoint-and-core.md#gameid)

<!-- ccb-lua-function:ScriptMapgenContext.add_computer_chat_topic -->
#### `ScriptMapgenContext:add_computer_chat_topic(x, y, topic_id)` {#scriptmapgencontext-add_computer_chat_topic}

Perform the add computer chat topic operation on `ScriptMapgenContext`.

- **Parameters**
    - `x` (<code>integer</code>) — Value for x.
    - `y` (<code>integer</code>) — Value for y.
    - `topic_id` (<code>string</code>) — Value for topic id.
- **Returns**
    - Nothing (side-effect only)

<!-- ccb-lua-function:ScriptMapgenContext.add_computer_failure -->
#### `ScriptMapgenContext:add_computer_failure(x, y, failure)` {#scriptmapgencontext-add_computer_failure}

Perform the add computer failure operation on `ScriptMapgenContext`.

- **Parameters**
    - `x` (<code>integer</code>) — Value for x.
    - `y` (<code>integer</code>) — Value for y.
    - `failure` (<code>string</code>) — Value for failure.
- **Returns**
    - Nothing (side-effect only)

<!-- ccb-lua-function:ScriptMapgenContext.add_computer_option -->
#### `ScriptMapgenContext:add_computer_option(x, y, name, action, security)` {#scriptmapgencontext-add_computer_option}

Perform the add computer option operation on `ScriptMapgenContext`.

- **Parameters**
    - `x` (<code>integer</code>) — Value for x.
    - `y` (<code>integer</code>) — Value for y.
    - `name` (<code>string</code>) — Value for name.
    - `action` (<code>string</code>) — Value for action.
    - `security` (<code>integer</code>) — Value for security.
- **Returns**
    - Nothing (side-effect only)

<!-- ccb-lua-function:ScriptMapgenContext.add_field -->
#### `ScriptMapgenContext:add_field(x, y, field_id, intensity, age_turns)` {#scriptmapgencontext-add_field}

Perform the add field operation on `ScriptMapgenContext`.

- **Parameters**
    - `x` (<code>integer</code>) — Value for x.
    - `y` (<code>integer</code>) — Value for y.
    - `field_id` (<code>string</code>) — Value for field id.
    - `intensity` (<code>integer</code>) — Value for intensity.
    - `age_turns` (<code>integer</code>) — Value for age turns.
- **Returns**
    - <code>boolean</code>

<!-- ccb-lua-function:ScriptMapgenContext.below -->
#### `ScriptMapgenContext:below()` {#scriptmapgencontext-below}

Perform the below operation on `ScriptMapgenContext`.

- **Parameters**
    - None
- **Returns**
    - [<code>GameId</code>](entrypoint-and-core.md#gameid)

<!-- ccb-lua-function:ScriptMapgenContext.east -->
#### `ScriptMapgenContext:east()` {#scriptmapgencontext-east}

Perform the east operation on `ScriptMapgenContext`.

- **Parameters**
    - None
- **Returns**
    - [<code>GameId</code>](entrypoint-and-core.md#gameid)

<!-- ccb-lua-function:ScriptMapgenContext.fill_groundcover -->
#### `ScriptMapgenContext:fill_groundcover()` {#scriptmapgencontext-fill_groundcover}

Perform the fill groundcover operation on `ScriptMapgenContext`.

- **Parameters**
    - None
- **Returns**
    - Nothing (side-effect only)

<!-- ccb-lua-function:ScriptMapgenContext.furniture_at -->
#### `ScriptMapgenContext:furniture_at(x, y)` {#scriptmapgencontext-furniture_at}

Perform the furniture at operation on `ScriptMapgenContext`.

- **Parameters**
    - `x` (<code>integer</code>) — Value for x.
    - `y` (<code>integer</code>) — Value for y.
- **Returns**
    - <code>GameId|nil</code>

<!-- ccb-lua-function:ScriptMapgenContext.get_direction -->
#### `ScriptMapgenContext:get_direction(index)` {#scriptmapgencontext-get_direction}

Perform the get direction operation on `ScriptMapgenContext`.

- **Parameters**
    - `index` (<code>integer</code>) — Value for index.
- **Returns**
    - <code>integer</code>

<!-- ccb-lua-function:ScriptMapgenContext.get_nesw -->
#### `ScriptMapgenContext:get_nesw(index)` {#scriptmapgencontext-get_nesw}

Perform the get nesw operation on `ScriptMapgenContext`.

- **Parameters**
    - `index` (<code>integer</code>) — Value for index.
- **Returns**
    - [<code>GameId</code>](entrypoint-and-core.md#gameid)

<!-- ccb-lua-function:ScriptMapgenContext.get_rot_suffix -->
#### `ScriptMapgenContext:get_rot_suffix()` {#scriptmapgencontext-get_rot_suffix}

Perform the get rot suffix operation on `ScriptMapgenContext`.

- **Parameters**
    - None
- **Returns**
    - <code>string</code>

<!-- ccb-lua-function:ScriptMapgenContext.get_rotation -->
#### `ScriptMapgenContext:get_rotation()` {#scriptmapgencontext-get_rotation}

Perform the get rotation operation on `ScriptMapgenContext`.

- **Parameters**
    - None
- **Returns**
    - <code>integer</code>

<!-- ccb-lua-function:ScriptMapgenContext.id -->
#### `ScriptMapgenContext:id()` {#scriptmapgencontext-id}

Perform the id operation on `ScriptMapgenContext`.

- **Parameters**
    - None
- **Returns**
    - [<code>GameId</code>](entrypoint-and-core.md#gameid)

<!-- ccb-lua-function:ScriptMapgenContext.make_rubble -->
#### `ScriptMapgenContext:make_rubble(x, y, furniture_id, items, floor_terrain_id, overwrite)` {#scriptmapgencontext-make_rubble}

Perform the make rubble operation on `ScriptMapgenContext`.

- **Parameters**
    - `x` (<code>integer</code>) — Value for x.
    - `y` (<code>integer</code>) — Value for y.
    - `furniture_id` (<code>string</code>) — Value for furniture id.
    - `items` (<code>boolean</code>) — Value for items.
    - `floor_terrain_id` (<code>string</code>) — Value for floor terrain id.
    - `overwrite` (<code>boolean</code>) — Value for overwrite.
- **Returns**
    - Nothing (side-effect only)

<!-- ccb-lua-function:ScriptMapgenContext.neast -->
#### `ScriptMapgenContext:neast()` {#scriptmapgencontext-neast}

Perform the neast operation on `ScriptMapgenContext`.

- **Parameters**
    - None
- **Returns**
    - [<code>GameId</code>](entrypoint-and-core.md#gameid)

<!-- ccb-lua-function:ScriptMapgenContext.north -->
#### `ScriptMapgenContext:north()` {#scriptmapgencontext-north}

Perform the north operation on `ScriptMapgenContext`.

- **Parameters**
    - None
- **Returns**
    - [<code>GameId</code>](entrypoint-and-core.md#gameid)

<!-- ccb-lua-function:ScriptMapgenContext.nwest -->
#### `ScriptMapgenContext:nwest()` {#scriptmapgencontext-nwest}

Perform the nwest operation on `ScriptMapgenContext`.

- **Parameters**
    - None
- **Returns**
    - [<code>GameId</code>](entrypoint-and-core.md#gameid)

<!-- ccb-lua-function:ScriptMapgenContext.operations_remaining -->
#### `ScriptMapgenContext:operations_remaining()` {#scriptmapgencontext-operations_remaining}

Perform the operations remaining operation on `ScriptMapgenContext`.

- **Parameters**
    - None
- **Returns**
    - <code>integer</code>

<!-- ccb-lua-function:ScriptMapgenContext.operations_used -->
#### `ScriptMapgenContext:operations_used()` {#scriptmapgencontext-operations_used}

Perform the operations used operation on `ScriptMapgenContext`.

- **Parameters**
    - None
- **Returns**
    - <code>integer</code>

<!-- ccb-lua-function:ScriptMapgenContext.place_computer -->
#### `ScriptMapgenContext:place_computer(x, y, name, security, access_denied, mission_target)` {#scriptmapgencontext-place_computer}

Perform the place computer operation on `ScriptMapgenContext`.

- **Parameters**
    - `x` (<code>integer</code>) — Value for x.
    - `y` (<code>integer</code>) — Value for y.
    - `name` (<code>string</code>) — Value for name.
    - `security` (<code>integer</code>) — Value for security.
    - `access_denied` (<code>string</code>) — Value for access denied.
    - `mission_target` (<code>boolean</code>) — Value for mission target.
- **Returns**
    - <code>boolean</code>

<!-- ccb-lua-function:ScriptMapgenContext.place_corpse -->
#### `ScriptMapgenContext:place_corpse(x, y, monster_id, age_days)` {#scriptmapgencontext-place_corpse}

Perform the place corpse operation on `ScriptMapgenContext`.

- **Parameters**
    - `x` (<code>integer</code>) — Value for x.
    - `y` (<code>integer</code>) — Value for y.
    - `monster_id` (<code>string</code>) — Value for monster id.
    - `age_days` (<code>integer</code>) — Value for age days.
- **Returns**
    - Nothing (side-effect only)

<!-- ccb-lua-function:ScriptMapgenContext.place_corpse_from_group -->
#### `ScriptMapgenContext:place_corpse_from_group(x, y, group_id, age_days)` {#scriptmapgencontext-place_corpse_from_group}

Perform the place corpse from group operation on `ScriptMapgenContext`.

- **Parameters**
    - `x` (<code>integer</code>) — Value for x.
    - `y` (<code>integer</code>) — Value for y.
    - `group_id` (<code>string</code>) — Value for group id.
    - `age_days` (<code>integer</code>) — Value for age days.
- **Returns**
    - Nothing (side-effect only)

<!-- ccb-lua-function:ScriptMapgenContext.place_gas_pump -->
#### `ScriptMapgenContext:place_gas_pump(x, y, charges, fuel_id)` {#scriptmapgencontext-place_gas_pump}

Perform the place gas pump operation on `ScriptMapgenContext`.

- **Parameters**
    - `x` (<code>integer</code>) — Value for x.
    - `y` (<code>integer</code>) — Value for y.
    - `charges` (<code>integer</code>) — Value for charges.
    - `fuel_id` (<code>string</code>) — Value for fuel id.
- **Returns**
    - Nothing (side-effect only)

<!-- ccb-lua-function:ScriptMapgenContext.place_item -->
#### `ScriptMapgenContext:place_item(x, y, item_id, quantity, charges, faction_id)` {#scriptmapgencontext-place_item}

Perform the place item operation on `ScriptMapgenContext`.

- **Parameters**
    - `x` (<code>integer</code>) — Value for x.
    - `y` (<code>integer</code>) — Value for y.
    - `item_id` (<code>string</code>) — Value for item id.
    - `quantity` (<code>integer</code>) — Value for quantity.
    - `charges` (<code>integer</code>) — Value for charges.
    - `faction_id` (<code>string</code>) — Value for faction id.
- **Returns**
    - Nothing (side-effect only)

<!-- ccb-lua-function:ScriptMapgenContext.place_item_group -->
#### `ScriptMapgenContext:place_item_group(x1, y1, x2, y2, group_id, chance, faction_id)` {#scriptmapgencontext-place_item_group}

Perform the place item group operation on `ScriptMapgenContext`.

- **Parameters**
    - `x1` (<code>integer</code>) — Value for x1.
    - `y1` (<code>integer</code>) — Value for y1.
    - `x2` (<code>integer</code>) — Value for x2.
    - `y2` (<code>integer</code>) — Value for y2.
    - `group_id` (<code>string</code>) — Value for group id.
    - `chance` (<code>integer</code>) — Value for chance.
    - `faction_id` (<code>string</code>) — Value for faction id.
- **Returns**
    - Nothing (side-effect only)

<!-- ccb-lua-function:ScriptMapgenContext.place_liquid -->
#### `ScriptMapgenContext:place_liquid(x, y, item_id, charges)` {#scriptmapgencontext-place_liquid}

Perform the place liquid operation on `ScriptMapgenContext`.

- **Parameters**
    - `x` (<code>integer</code>) — Value for x.
    - `y` (<code>integer</code>) — Value for y.
    - `item_id` (<code>string</code>) — Value for item id.
    - `charges` (<code>integer</code>) — Value for charges.
- **Returns**
    - Nothing (side-effect only)

<!-- ccb-lua-function:ScriptMapgenContext.place_monster -->
#### `ScriptMapgenContext:place_monster(x, y, monster_id, count, friendly, name, mission_target)` {#scriptmapgencontext-place_monster}

Perform the place monster operation on `ScriptMapgenContext`.

- **Parameters**
    - `x` (<code>integer</code>) — Value for x.
    - `y` (<code>integer</code>) — Value for y.
    - `monster_id` (<code>string</code>) — Value for monster id.
    - `count` (<code>integer</code>) — Value for count.
    - `friendly` (<code>boolean</code>) — Value for friendly.
    - `name` (<code>string</code>) — Value for name.
    - `mission_target` (<code>boolean</code>) — Value for mission target.
- **Returns**
    - Nothing (side-effect only)

<!-- ccb-lua-function:ScriptMapgenContext.place_monster_group -->
#### `ScriptMapgenContext:place_monster_group(x1, y1, x2, y2, group_id, chance, density, individual, friendly, name, mission_target)` {#scriptmapgencontext-place_monster_group}

Perform the place monster group operation on `ScriptMapgenContext`.

- **Parameters**
    - `x1` (<code>integer</code>) — Value for x1.
    - `y1` (<code>integer</code>) — Value for y1.
    - `x2` (<code>integer</code>) — Value for x2.
    - `y2` (<code>integer</code>) — Value for y2.
    - `group_id` (<code>string</code>) — Value for group id.
    - `chance` (<code>integer</code>) — Value for chance.
    - `density` (<code>number</code>) — Value for density.
    - `individual` (<code>boolean</code>) — Value for individual.
    - `friendly` (<code>boolean</code>) — Value for friendly.
    - `name` (<code>string</code>) — Value for name.
    - `mission_target` (<code>boolean</code>) — Value for mission target.
- **Returns**
    - Nothing (side-effect only)

<!-- ccb-lua-function:ScriptMapgenContext.place_sealed_item -->
#### `ScriptMapgenContext:place_sealed_item(x, y, furniture_id, item_id, quantity, charges, item_group_name, item_group_chance, faction_id)` {#scriptmapgencontext-place_sealed_item}

Perform the place sealed item operation on `ScriptMapgenContext`.

- **Parameters**
    - `x` (<code>integer</code>) — Value for x.
    - `y` (<code>integer</code>) — Value for y.
    - `furniture_id` (<code>string</code>) — Value for furniture id.
    - `item_id` (<code>string</code>) — Value for item id.
    - `quantity` (<code>integer</code>) — Value for quantity.
    - `charges` (<code>integer</code>) — Value for charges.
    - `item_group_name` (<code>string</code>) — Value for item group name.
    - `item_group_chance` (<code>integer</code>) — Value for item group chance.
    - `faction_id` (<code>string</code>) — Value for faction id.
- **Returns**
    - Nothing (side-effect only)

<!-- ccb-lua-function:ScriptMapgenContext.place_sign -->
#### `ScriptMapgenContext:place_sign(x, y, text, furniture_id)` {#scriptmapgencontext-place_sign}

Perform the place sign operation on `ScriptMapgenContext`.

- **Parameters**
    - `x` (<code>integer</code>) — Value for x.
    - `y` (<code>integer</code>) — Value for y.
    - `text` (<code>string</code>) — Value for text.
    - `furniture_id` (<code>string</code>) — Value for furniture id.
- **Returns**
    - Nothing (side-effect only)

<!-- ccb-lua-function:ScriptMapgenContext.place_toilet -->
#### `ScriptMapgenContext:place_toilet(x, y, charges)` {#scriptmapgencontext-place_toilet}

Perform the place toilet operation on `ScriptMapgenContext`.

- **Parameters**
    - `x` (<code>integer</code>) — Value for x.
    - `y` (<code>integer</code>) — Value for y.
    - `charges` (<code>integer</code>) — Value for charges.
- **Returns**
    - Nothing (side-effect only)

<!-- ccb-lua-function:ScriptMapgenContext.place_vending_machine -->
#### `ScriptMapgenContext:place_vending_machine(x, y, item_group_id, reinforced, lootable, powered, networked)` {#scriptmapgencontext-place_vending_machine}

Perform the place vending machine operation on `ScriptMapgenContext`.

- **Parameters**
    - `x` (<code>integer</code>) — Value for x.
    - `y` (<code>integer</code>) — Value for y.
    - `item_group_id` (<code>string</code>) — Value for item group id.
    - `reinforced` (<code>boolean</code>) — Value for reinforced.
    - `lootable` (<code>boolean</code>) — Value for lootable.
    - `powered` (<code>boolean</code>) — Value for powered.
    - `networked` (<code>boolean</code>) — Value for networked.
- **Returns**
    - Nothing (side-effect only)

<!-- ccb-lua-function:ScriptMapgenContext.queue_npc -->
#### `ScriptMapgenContext:queue_npc(x, y, template_id, unique_id)` {#scriptmapgencontext-queue_npc}

Stage a native static NPC; published only after this map callback commits. At most 128 NPC requests per context. Existing unique IDs are skipped at publication. Callback failure discards all requests; this method does not return a live NPC handle. Native publication errors are logged without rolling back the already committed map.

- **Parameters**
    - `x` (<code>integer</code>) — Local x, 0..23.
    - `y` (<code>integer</code>) — Local y, 0..23.
    - `template_id` (<code>string</code>) — Existing NPC template ID.
    - `unique_id` (<code>string</code>) — Empty, or a unique ID of at most 256 non-NUL bytes.
- **Returns**
    - Nothing (side-effect only)

<!-- ccb-lua-function:ScriptMapgenContext.queue_point -->
#### `ScriptMapgenContext:queue_point(name, x, y)` {#scriptmapgencontext-queue_point}

Perform the queue point operation on `ScriptMapgenContext`.

- **Parameters**
    - `name` (<code>string</code>) — Value for name.
    - `x` (<code>integer</code>) — Value for x.
    - `y` (<code>integer</code>) — Value for y.
- **Returns**
    - Nothing (side-effect only)

<!-- ccb-lua-function:ScriptMapgenContext.queue_zone -->
#### `ScriptMapgenContext:queue_zone(x1, y1, x2, y2, zone_type, faction, name, filter)` {#scriptmapgencontext-queue_zone}

Stage a global zone; published before queued NPCs, only after the map callback commits. At most 128 zone requests per context; no vehicle binding or personal zones. Native publication errors are logged without rolling back the already committed map.

- **Parameters**
    - `x1` (<code>integer</code>) — Local start x, 0..23.
    - `y1` (<code>integer</code>) — Local start y, 0..23.
    - `x2` (<code>integer</code>) — Local end x, x1..23.
    - `y2` (<code>integer</code>) — Local end y, y1..23.
    - `zone_type` (<code>string</code>) — Existing zone type ID.
    - `faction` (<code>string</code>) — Existing faction ID.
    - `name` (<code>string</code>) — At most 4096 non-NUL bytes.
    - `filter` (<code>string</code>) — Empty, or at most 4096 non-NUL bytes for a custom loot zone.
- **Returns**
    - Nothing (side-effect only)

<!-- ccb-lua-function:ScriptMapgenContext.random_chance -->
#### `ScriptMapgenContext:random_chance(numerator, denominator)` {#scriptmapgencontext-random_chance}

Perform the random chance operation on `ScriptMapgenContext`.

- **Parameters**
    - `numerator` (<code>integer</code>) — Value for numerator.
    - `denominator` (<code>integer</code>) — Value for denominator.
- **Returns**
    - <code>boolean</code>

<!-- ccb-lua-function:ScriptMapgenContext.random_int -->
#### `ScriptMapgenContext:random_int(minimum, maximum)` {#scriptmapgencontext-random_int}

Perform the random int operation on `ScriptMapgenContext`.

- **Parameters**
    - `minimum` (<code>integer</code>) — Value for minimum.
    - `maximum` (<code>integer</code>) — Value for maximum.
- **Returns**
    - <code>integer</code>

<!-- ccb-lua-function:ScriptMapgenContext.remove_field -->
#### `ScriptMapgenContext:remove_field(x, y, field_id)` {#scriptmapgencontext-remove_field}

Perform the remove field operation on `ScriptMapgenContext`.

- **Parameters**
    - `x` (<code>integer</code>) — Value for x.
    - `y` (<code>integer</code>) — Value for y.
    - `field_id` (<code>string</code>) — Value for field id.
- **Returns**
    - <code>boolean</code>

<!-- ccb-lua-function:ScriptMapgenContext.reset -->
#### `ScriptMapgenContext:reset(terrain_id)` {#scriptmapgencontext-reset}

Perform the reset operation on `ScriptMapgenContext`.

- **Parameters**
    - `terrain_id` (<code>string</code>) — Value for terrain id.
- **Returns**
    - Nothing (side-effect only)

<!-- ccb-lua-function:ScriptMapgenContext.seast -->
#### `ScriptMapgenContext:seast()` {#scriptmapgencontext-seast}

Perform the seast operation on `ScriptMapgenContext`.

- **Parameters**
    - None
- **Returns**
    - [<code>GameId</code>](entrypoint-and-core.md#gameid)

<!-- ccb-lua-function:ScriptMapgenContext.set_computer_access_handler -->
#### `ScriptMapgenContext:set_computer_access_handler(x, y, handler_id)` {#scriptmapgencontext-set_computer_access_handler}

Perform the set computer access handler operation on `ScriptMapgenContext`.

- **Parameters**
    - `x` (<code>integer</code>) — Value for x.
    - `y` (<code>integer</code>) — Value for y.
    - `handler_id` (<code>string</code>) — Value for handler id.
- **Returns**
    - Nothing (side-effect only)

<!-- ccb-lua-function:ScriptMapgenContext.set_dir -->
#### `ScriptMapgenContext:set_dir(index, value)` {#scriptmapgencontext-set_dir}

Perform the set dir operation on `ScriptMapgenContext`.

- **Parameters**
    - `index` (<code>integer</code>) — Value for index.
    - `value` (<code>integer</code>) — Value for value.
- **Returns**
    - Nothing (side-effect only)

<!-- ccb-lua-function:ScriptMapgenContext.set_furniture -->
#### `ScriptMapgenContext:set_furniture(x, y, id)` {#scriptmapgencontext-set_furniture}

Perform the set furniture operation on `ScriptMapgenContext`.

- **Parameters**
    - `x` (<code>integer</code>) — Value for x.
    - `y` (<code>integer</code>) — Value for y.
    - `id` (<code>GameId|nil</code>) — Value for id.
- **Returns**
    - <code>boolean</code>

<!-- ccb-lua-function:ScriptMapgenContext.set_furniture_id -->
#### `ScriptMapgenContext:set_furniture_id(x, y, id)` {#scriptmapgencontext-set_furniture_id}

Perform the set furniture id operation on `ScriptMapgenContext`.

- **Parameters**
    - `x` (<code>integer</code>) — Value for x.
    - `y` (<code>integer</code>) — Value for y.
    - `id` (<code>string</code>) — Value for id.
- **Returns**
    - <code>boolean</code>

<!-- ccb-lua-function:ScriptMapgenContext.set_graffiti -->
#### `ScriptMapgenContext:set_graffiti(x, y, text)` {#scriptmapgencontext-set_graffiti}

Perform the set graffiti operation on `ScriptMapgenContext`.

- **Parameters**
    - `x` (<code>integer</code>) — Value for x.
    - `y` (<code>integer</code>) — Value for y.
    - `text` (<code>string</code>) — Value for text.
- **Returns**
    - Nothing (side-effect only)

<!-- ccb-lua-function:ScriptMapgenContext.set_item_faction -->
#### `ScriptMapgenContext:set_item_faction(x1, y1, x2, y2, faction)` {#scriptmapgencontext-set_item_faction}

Assign ownership to ground items and their contents within the current OMT. Does not change vehicles, vehicle cargo, NPCs, furniture or terrain. Uses the submap transaction, so callback failure restores prior ownership. Consumes one operation per tile and per top-level item, reserved before any change.

- **Parameters**
    - `x1` (<code>integer</code>) — Local start x, 0..23.
    - `y1` (<code>integer</code>) — Local start y, 0..23.
    - `x2` (<code>integer</code>) — Local end x, x1..23.
    - `y2` (<code>integer</code>) — Local end y, y1..23.
    - `faction` (<code>string</code>) — Existing non-empty faction ID.
- **Returns**
    - Nothing (side-effect only)

<!-- ccb-lua-function:ScriptMapgenContext.set_terrain -->
#### `ScriptMapgenContext:set_terrain(x, y, id)` {#scriptmapgencontext-set_terrain}

Perform the set terrain operation on `ScriptMapgenContext`.

- **Parameters**
    - `x` (<code>integer</code>) — Value for x.
    - `y` (<code>integer</code>) — Value for y.
    - `id` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — Value for id.
- **Returns**
    - <code>boolean</code>

<!-- ccb-lua-function:ScriptMapgenContext.set_terrain_id -->
#### `ScriptMapgenContext:set_terrain_id(x, y, id)` {#scriptmapgencontext-set_terrain_id}

Perform the set terrain id operation on `ScriptMapgenContext`.

- **Parameters**
    - `x` (<code>integer</code>) — Value for x.
    - `y` (<code>integer</code>) — Value for y.
    - `id` (<code>string</code>) — Value for id.
- **Returns**
    - <code>boolean</code>

<!-- ccb-lua-function:ScriptMapgenContext.set_trap -->
#### `ScriptMapgenContext:set_trap(x, y, id)` {#scriptmapgencontext-set_trap}

Perform the set trap operation on `ScriptMapgenContext`.

- **Parameters**
    - `x` (<code>integer</code>) — Value for x.
    - `y` (<code>integer</code>) — Value for y.
    - `id` (<code>GameId|nil</code>) — Value for id.
- **Returns**
    - <code>boolean</code>

<!-- ccb-lua-function:ScriptMapgenContext.set_trap_id -->
#### `ScriptMapgenContext:set_trap_id(x, y, id)` {#scriptmapgencontext-set_trap_id}

Perform the set trap id operation on `ScriptMapgenContext`.

- **Parameters**
    - `x` (<code>integer</code>) — Value for x.
    - `y` (<code>integer</code>) — Value for y.
    - `id` (<code>string</code>) — Value for id.
- **Returns**
    - <code>boolean</code>

<!-- ccb-lua-function:ScriptMapgenContext.south -->
#### `ScriptMapgenContext:south()` {#scriptmapgencontext-south}

Perform the south operation on `ScriptMapgenContext`.

- **Parameters**
    - None
- **Returns**
    - [<code>GameId</code>](entrypoint-and-core.md#gameid)

<!-- ccb-lua-function:ScriptMapgenContext.swest -->
#### `ScriptMapgenContext:swest()` {#scriptmapgencontext-swest}

Perform the swest operation on `ScriptMapgenContext`.

- **Parameters**
    - None
- **Returns**
    - [<code>GameId</code>](entrypoint-and-core.md#gameid)

<!-- ccb-lua-function:ScriptMapgenContext.terrain_at -->
#### `ScriptMapgenContext:terrain_at(x, y)` {#scriptmapgencontext-terrain_at}

Perform the terrain at operation on `ScriptMapgenContext`.

- **Parameters**
    - `x` (<code>integer</code>) — Value for x.
    - `y` (<code>integer</code>) — Value for y.
- **Returns**
    - [<code>GameId</code>](entrypoint-and-core.md#gameid)

<!-- ccb-lua-function:ScriptMapgenContext.trap_at -->
#### `ScriptMapgenContext:trap_at(x, y)` {#scriptmapgencontext-trap_at}

Perform the trap at operation on `ScriptMapgenContext`.

- **Parameters**
    - `x` (<code>integer</code>) — Value for x.
    - `y` (<code>integer</code>) — Value for y.
- **Returns**
    - <code>GameId|nil</code>

<!-- ccb-lua-function:ScriptMapgenContext.valid -->
#### `ScriptMapgenContext:valid()` {#scriptmapgencontext-valid}

Perform the valid operation on `ScriptMapgenContext`.

- **Parameters**
    - None
- **Returns**
    - <code>boolean</code>

<!-- ccb-lua-function:ScriptMapgenContext.west -->
#### `ScriptMapgenContext:west()` {#scriptmapgencontext-west}

Perform the west operation on `ScriptMapgenContext`.

- **Parameters**
    - None
- **Returns**
    - [<code>GameId</code>](entrypoint-and-core.md#gameid)

<!-- ccb-lua-function:ScriptMapgenContext.zlevel -->
#### `ScriptMapgenContext:zlevel()` {#scriptmapgencontext-zlevel}

Perform the zlevel operation on `ScriptMapgenContext`.

- **Parameters**
    - None
- **Returns**
    - <code>integer</code>

### `MapgenPatch` {#mapgenpatch}

<!-- ccb-lua-class:MapgenPatch -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:13910</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13910)

Data structure for mapgen patch.

**Functions & Methods (14):**

<!-- ccb-lua-function:MapgenPatch.clear_items -->
#### `MapgenPatch:clear_items(x1, y1, x2, y2)` {#mapgenpatch-clear_items}

Clear items in an inclusive local rectangle. Uses native mapgen collision checks.

- **Parameters**
    - `x1` (<code>integer</code>) — Value for x1.
    - `y1` (<code>integer</code>) — Value for y1.
    - `x2` (<code>integer</code>) — Value for x2.
    - `y2` (<code>integer</code>) — Value for y2.
- **Returns**
    - Nothing (side-effect only)

<!-- ccb-lua-function:MapgenPatch.erase_before_terrain -->
#### `MapgenPatch:erase_before_terrain()` {#mapgenpatch-erase_before_terrain}

Erase furniture, traps and items on squares where this patch places terrain.

- **Parameters**
    - None
- **Returns**
    - Nothing (side-effect only)

<!-- ccb-lua-function:MapgenPatch.furniture -->
#### `MapgenPatch:furniture(x, y, id)` {#mapgenpatch-furniture}

Perform the furniture operation on `MapgenPatch`.

- **Parameters**
    - `x` (<code>MapgenPatchRange</code>) — OMT-local x coordinate or inclusive range.
    - `y` (<code>MapgenPatchRange</code>) — OMT-local y coordinate or inclusive range.
    - `id` (<code>string|MapgenPatchChoices</code>) — Native furniture ID or weighted choices.
- **Returns**
    - Nothing (side-effect only)

<!-- ccb-lua-function:MapgenPatch.keep_orientation -->
#### `MapgenPatch:keep_orientation()` {#mapgenpatch-keep_orientation}

Apply local coordinates in the OMT's fixed orientation.

- **Parameters**
    - None
- **Returns**
    - Nothing (side-effect only)

<!-- ccb-lua-function:MapgenPatch.place_item_group -->
#### `MapgenPatch:place_item_group(group, x, y, options)` {#mapgenpatch-place_item_group}

Sample a native item group within this inclusive local rectangle.

- **Parameters**
    - `group` (<code>string</code>) — Native item group ID.
    - `x` (<code>MapgenPatchRange</code>) — Value for x.
    - `y` (<code>MapgenPatchRange</code>) — Value for y.
    - `options` ([<code>MapgenPatchItemGroupOptions</code>](class-index.md#mapgenpatchitemgroupoptions), optional) — Value for options.
- **Returns**
    - Nothing (side-effect only)

<!-- ccb-lua-function:MapgenPatch.preserve_tile_contents -->
#### `MapgenPatch:preserve_tile_contents()` {#mapgenpatch-preserve_tile_contents}

Keep existing furniture, traps and items when placing terrain.

- **Parameters**
    - None
- **Returns**
    - Nothing (side-effect only)

<!-- ccb-lua-function:MapgenPatch.remove_npc -->
#### `MapgenPatch:remove_npc(template, unique_id)` {#mapgenpatch-remove_npc}

Remove live NPCs in the updated OMT matching both identities.

- **Parameters**
    - `template` (<code>string</code>) — Native NPC template ID.
    - `unique_id` (<code>string</code>) — Native unique NPC id.
- **Returns**
    - Nothing (side-effect only)

<!-- ccb-lua-function:MapgenPatch.set_faction_owner -->
#### `MapgenPatch:set_faction_owner(faction, x, y)` {#mapgenpatch-set_faction_owner}

Assign native faction ownership to items and vehicles in an inclusive local rectangle.

- **Parameters**
    - `faction` (<code>string</code>) — Native faction ID.
    - `x` (<code>MapgenPatchRange</code>) — Value for x.
    - `y` (<code>MapgenPatchRange</code>) — Value for y.
- **Returns**
    - Nothing (side-effect only)

<!-- ccb-lua-function:MapgenPatch.spawn_group -->
#### `MapgenPatch:spawn_group(group, x, y, options)` {#mapgenpatch-spawn_group}

Perform the spawn group operation on `MapgenPatch`.

- **Parameters**
    - `group` (<code>string</code>) — Native monster-group ID. Uses native single-monster mapgen selection and density rules.
    - `x` (<code>MapgenPatchRange</code>) — Value for x.
    - `y` (<code>MapgenPatchRange</code>) — Value for y.
    - `options` ([<code>MapgenPatchMonsterOptions</code>](class-index.md#mapgenpatchmonsteroptions), optional) — Value for options.
- **Returns**
    - Nothing (side-effect only)

<!-- ccb-lua-function:MapgenPatch.spawn_monster -->
#### `MapgenPatch:spawn_monster(monster, x, y, options)` {#mapgenpatch-spawn_monster}

Perform the spawn monster operation on `MapgenPatch`.

- **Parameters**
    - `monster` (<code>string</code>) — Native monster type ID.
    - `x` (<code>MapgenPatchRange</code>) — Value for x.
    - `y` (<code>MapgenPatchRange</code>) — Value for y.
    - `options` ([<code>MapgenPatchMonsterSpawnOptions</code>](class-index.md#mapgenpatchmonsterspawnoptions), optional) — Value for options.
- **Returns**
    - Nothing (side-effect only)

<!-- ccb-lua-function:MapgenPatch.spawn_npc -->
#### `MapgenPatch:spawn_npc(template, x, y, options)` {#mapgenpatch-spawn_npc}

Perform the spawn npc operation on `MapgenPatch`.

- **Parameters**
    - `template` (<code>string</code>) — Native NPC template ID.
    - `x` (<code>MapgenPatchRange</code>) — Value for x.
    - `y` (<code>MapgenPatchRange</code>) — Value for y.
    - `options` ([<code>MapgenPatchNpcOptions</code>](class-index.md#mapgenpatchnpcoptions), optional) — Value for options.
- **Returns**
    - Nothing (side-effect only)

<!-- ccb-lua-function:MapgenPatch.stamp -->
#### `MapgenPatch:stamp(layout, x, y, options)` {#mapgenpatch-stamp}

Place a snapshot of another patch in the native nested placement phase.

- **Parameters**
    - `layout` ([<code>MapgenPatch</code>](#mapgenpatch)) — Value for layout.
    - `x` (<code>MapgenPatchRange</code>) — Value for x.
    - `y` (<code>MapgenPatchRange</code>) — Value for y.
    - `options` ([<code>MapgenPatchStampOptions</code>](class-index.md#mapgenpatchstampoptions), optional) — Value for options.
- **Returns**
    - Nothing (side-effect only)

<!-- ccb-lua-function:MapgenPatch.stamp_named -->
#### `MapgenPatch:stamp_named(id, x, y, z)` {#mapgenpatch-stamp_named}

Choose a registered nested mapgen before sampling its native variants.

- **Parameters**
    - `id` (<code>string|MapgenPatchChoices</code>) — Native nested IDs; `null` skips placement.
    - `x` (<code>MapgenPatchRange</code>) — Value for x.
    - `y` (<code>MapgenPatchRange</code>) — Value for y.
    - `z` (<code>integer</code>, optional) — Z-level offset. Defaults to zero.
- **Returns**
    - Nothing (side-effect only)

<!-- ccb-lua-function:MapgenPatch.terrain -->
#### `MapgenPatch:terrain(x, y, id)` {#mapgenpatch-terrain}

Perform the terrain operation on `MapgenPatch`.

- **Parameters**
    - `x` (<code>MapgenPatchRange</code>) — OMT-local x coordinate or inclusive range.
    - `y` (<code>MapgenPatchRange</code>) — OMT-local y coordinate or inclusive range.
    - `id` (<code>string|MapgenPatchChoices</code>) — Native terrain ID or weighted choices.
- **Returns**
    - Nothing (side-effect only)

### `AchievementDefinition` {#achievementdefinition}

<!-- ccb-lua-class:AchievementDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:4795</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4795)

Data structure for achievement definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |

**Functions & Methods (1):**

<!-- ccb-lua-function:AchievementDefinition.hidden_by -->
#### `AchievementDefinition:hidden_by(achievement_id)` {#achievementdefinition-hidden_by}

Perform the hidden by operation on `AchievementDefinition`.

- **Parameters**
    - `achievement_id` (<code>string</code>) — Achievement id hidden while this one is visible.
- **Returns**
    - [<code>AchievementDefinition</code>](#achievementdefinition) — self

### `ActivityTypeDefinition` {#activitytypedefinition}

<!-- ccb-lua-class:ActivityTypeDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:4142</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4142)

Data structure for activity type definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |

**Functions & Methods (3):**

<!-- ccb-lua-function:ActivityTypeDefinition.ignore -->
#### `ActivityTypeDefinition:ignore(distraction)` {#activitytypedefinition-ignore}

Perform the ignore operation on `ActivityTypeDefinition`.

- **Parameters**
    - `distraction` (<code>&#x27;noise&#x27;|&#x27;pain&#x27;|&#x27;attacked&#x27;|&#x27;hostile_spotted_far&#x27;|&#x27;hostile_spotted_near&#x27;|&#x27;talked_to&#x27;|&#x27;asthma&#x27;|&#x27;motion_alarm&#x27;|&#x27;weather_change&#x27;|&#x27;portal_storm_popup&#x27;|&#x27;eoc&#x27;|&#x27;dangerous_field&#x27;|&#x27;hunger&#x27;|&#x27;thirst&#x27;|&#x27;temperature&#x27;|&#x27;mutation&#x27;|&#x27;oxygen&#x27;|&#x27;withdrawal&#x27;|&#x27;craft_step_complete&#x27;</code>) — Value for distraction.
- **Returns**
    - [<code>ActivityTypeDefinition</code>](#activitytypedefinition) — self

<!-- ccb-lua-function:ActivityTypeDefinition.on_finish -->
#### `ActivityTypeDefinition:on_finish(handler_id)` {#activitytypedefinition-on_finish}

Perform the on finish operation on `ActivityTypeDefinition`.

- **Parameters**
    - `handler_id` (<code>string</code>) — Named callback registered with ccb.runtime.handler; it may return nil or ActivityPolicyResult.
- **Returns**
    - [<code>ActivityTypeDefinition</code>](#activitytypedefinition) — self

<!-- ccb-lua-function:ActivityTypeDefinition.on_turn -->
#### `ActivityTypeDefinition:on_turn(handler_id)` {#activitytypedefinition-on_turn}

Perform the on turn operation on `ActivityTypeDefinition`.

- **Parameters**
    - `handler_id` (<code>string</code>) — Named callback registered with ccb.runtime.handler; it may return nil or ActivityPolicyResult.
- **Returns**
    - [<code>ActivityTypeDefinition</code>](#activitytypedefinition) — self

### `AddictionTypeDefinition` {#addictiontypedefinition}

<!-- ccb-lua-class:AddictionTypeDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:3818</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3818)

Data structure for addiction type definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |

**Functions & Methods (1):**

<!-- ccb-lua-function:AddictionTypeDefinition.tick_policy -->
#### `AddictionTypeDefinition:tick_policy(handler_id)` {#addictiontypedefinition-tick_policy}

Perform the tick policy operation on `AddictionTypeDefinition`.

- **Parameters**
    - `handler_id` (<code>string</code>) — Named callback registered with ccb.runtime.handler; it must return whether the tick produced an observable effect.
- **Returns**
    - [<code>AddictionTypeDefinition</code>](#addictiontypedefinition) — self

### `AmmoEffectDefinition` {#ammoeffectdefinition}

<!-- ccb-lua-class:AmmoEffectDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:3753</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3753)

Data structure for ammo effect definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |

**Functions & Methods (12):**

<!-- ccb-lua-function:AmmoEffectDefinition.area_effect -->
#### `AmmoEffectDefinition:area_effect(options)` {#ammoeffectdefinition-area_effect}

Perform the area effect operation on `AmmoEffectDefinition`.

- **Parameters**
    - `options` ([<code>AmmoAreaEffectOptions</code>](class-index.md#ammoareaeffectoptions)) — Value for options.
- **Returns**
    - [<code>AmmoEffectDefinition</code>](#ammoeffectdefinition) — self

<!-- ccb-lua-function:AmmoEffectDefinition.cast_spells_on_miss -->
#### `AmmoEffectDefinition:cast_spells_on_miss(enabled)` {#ammoeffectdefinition-cast_spells_on_miss}

Perform the cast spells on miss operation on `AmmoEffectDefinition`.

- **Parameters**
    - `enabled` (<code>boolean</code>, optional) — Defaults to true.
- **Returns**
    - [<code>AmmoEffectDefinition</code>](#ammoeffectdefinition) — self

<!-- ccb-lua-function:AmmoEffectDefinition.emp -->
#### `AmmoEffectDefinition:emp()` {#ammoeffectdefinition-emp}

Perform the emp operation on `AmmoEffectDefinition`.

- **Parameters**
    - None
- **Returns**
    - [<code>AmmoEffectDefinition</code>](#ammoeffectdefinition) — self

<!-- ccb-lua-function:AmmoEffectDefinition.explosion -->
#### `AmmoEffectDefinition:explosion(options)` {#ammoeffectdefinition-explosion}

Perform the explosion operation on `AmmoEffectDefinition`.

- **Parameters**
    - `options` ([<code>AmmoExplosionOptions</code>](class-index.md#ammoexplosionoptions)) — Value for options.
- **Returns**
    - [<code>AmmoEffectDefinition</code>](#ammoeffectdefinition) — self

<!-- ccb-lua-function:AmmoEffectDefinition.field_burst -->
#### `AmmoEffectDefinition:field_burst(options)` {#ammoeffectdefinition-field_burst}

Perform the field burst operation on `AmmoEffectDefinition`.

- **Parameters**
    - `options` ([<code>AmmoFieldBurstOptions</code>](class-index.md#ammofieldburstoptions)) — Value for options.
- **Returns**
    - [<code>AmmoEffectDefinition</code>](#ammoeffectdefinition) — self

<!-- ccb-lua-function:AmmoEffectDefinition.flashbang -->
#### `AmmoEffectDefinition:flashbang()` {#ammoeffectdefinition-flashbang}

Perform the flashbang operation on `AmmoEffectDefinition`.

- **Parameters**
    - None
- **Returns**
    - [<code>AmmoEffectDefinition</code>](#ammoeffectdefinition) — self

<!-- ccb-lua-function:AmmoEffectDefinition.foamcrete -->
#### `AmmoEffectDefinition:foamcrete()` {#ammoeffectdefinition-foamcrete}

Perform the foamcrete operation on `AmmoEffectDefinition`.

- **Parameters**
    - None
- **Returns**
    - [<code>AmmoEffectDefinition</code>](#ammoeffectdefinition) — self

<!-- ccb-lua-function:AmmoEffectDefinition.impact_policy -->
#### `AmmoEffectDefinition:impact_policy(handler_id)` {#ammoeffectdefinition-impact_policy}

Perform the impact policy operation on `AmmoEffectDefinition`.

- **Parameters**
    - `handler_id` (<code>string</code>) — Named callback registered with ccb.runtime.handler.
- **Returns**
    - [<code>AmmoEffectDefinition</code>](#ammoeffectdefinition) — self

<!-- ccb-lua-function:AmmoEffectDefinition.on_hit -->
#### `AmmoEffectDefinition:on_hit(options)` {#ammoeffectdefinition-on_hit}

Perform the on hit operation on `AmmoEffectDefinition`.

- **Parameters**
    - `options` ([<code>AmmoOnHitOptions</code>](class-index.md#ammoonhitoptions)) — Value for options.
- **Returns**
    - [<code>AmmoEffectDefinition</code>](#ammoeffectdefinition) — self

<!-- ccb-lua-function:AmmoEffectDefinition.shrapnel -->
#### `AmmoEffectDefinition:shrapnel(options)` {#ammoeffectdefinition-shrapnel}

Perform the shrapnel operation on `AmmoEffectDefinition`.

- **Parameters**
    - `options` ([<code>AmmoShrapnelOptions</code>](class-index.md#ammoshrapneloptions)) — Must follow explosion().
- **Returns**
    - [<code>AmmoEffectDefinition</code>](#ammoeffectdefinition) — self

<!-- ccb-lua-function:AmmoEffectDefinition.spell -->
#### `AmmoEffectDefinition:spell(spell_id, options)` {#ammoeffectdefinition-spell}

Perform the spell operation on `AmmoEffectDefinition`.

- **Parameters**
    - `spell_id` (<code>string</code>) — Native spell id.
    - `options` ([<code>AmmoSpellOptions</code>](class-index.md#ammospelloptions), optional) — Value for options.
- **Returns**
    - [<code>AmmoEffectDefinition</code>](#ammoeffectdefinition) — self

<!-- ccb-lua-function:AmmoEffectDefinition.trail -->
#### `AmmoEffectDefinition:trail(options)` {#ammoeffectdefinition-trail}

Perform the trail operation on `AmmoEffectDefinition`.

- **Parameters**
    - `options` ([<code>AmmoTrailOptions</code>](class-index.md#ammotrailoptions)) — Value for options.
- **Returns**
    - [<code>AmmoEffectDefinition</code>](#ammoeffectdefinition) — self

### `AnatomyDefinition` {#anatomydefinition}

<!-- ccb-lua-class:AnatomyDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:3098</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3098)

Data structure for anatomy definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |

**Functions & Methods (1):**

<!-- ccb-lua-function:AnatomyDefinition.part -->
#### `AnatomyDefinition:part(body_part_id)` {#anatomydefinition-part}

Perform the part operation on `AnatomyDefinition`.

- **Parameters**
    - `body_part_id` (<code>string</code>) — Existing or same-transaction BodyPart id.
- **Returns**
    - [<code>AnatomyDefinition</code>](#anatomydefinition) — self

### `AsciiArtDefinition` {#asciiartdefinition}

<!-- ccb-lua-class:AsciiArtDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:3481</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3481)

Data structure for ascii art definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |

**Functions & Methods (1):**

<!-- ccb-lua-function:AsciiArtDefinition.line -->
#### `AsciiArtDefinition:line(text)` {#asciiartdefinition-line}

Perform the line operation on `AsciiArtDefinition`.

- **Parameters**
    - `text` (<code>string</code>) — One display line, at most 41 terminal cells after color tags are removed.
- **Returns**
    - [<code>AsciiArtDefinition</code>](#asciiartdefinition) — self

### `AttackVectorDefinition` {#attackvectordefinition}

<!-- ccb-lua-class:AttackVectorDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:4244</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4244)

Data structure for attack vector definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |

**Functions & Methods (5):**

<!-- ccb-lua-function:AttackVectorDefinition.contact -->
#### `AttackVectorDefinition:contact(sub_body_part_id)` {#attackvectordefinition-contact}

Perform the contact operation on `AttackVectorDefinition`.

- **Parameters**
    - `sub_body_part_id` (<code>string</code>) — Native SubBodyPart id used as the contact surface.
- **Returns**
    - [<code>AttackVectorDefinition</code>](#attackvectordefinition) — self

<!-- ccb-lua-function:AttackVectorDefinition.forbids_flag -->
#### `AttackVectorDefinition:forbids_flag(flag_id)` {#attackvectordefinition-forbids_flag}

Perform the forbids flag operation on `AttackVectorDefinition`.

- **Parameters**
    - `flag_id` (<code>string</code>) — Native character/body-part flag forbidden on an eligible limb.
- **Returns**
    - [<code>AttackVectorDefinition</code>](#attackvectordefinition) — self

<!-- ccb-lua-function:AttackVectorDefinition.limb -->
#### `AttackVectorDefinition:limb(body_part_id)` {#attackvectordefinition-limb}

Perform the limb operation on `AttackVectorDefinition`.

- **Parameters**
    - `body_part_id` (<code>string</code>) — Native BodyPart id eligible to deliver the attack.
- **Returns**
    - [<code>AttackVectorDefinition</code>](#attackvectordefinition) — self

<!-- ccb-lua-function:AttackVectorDefinition.requires_flag -->
#### `AttackVectorDefinition:requires_flag(flag_id)` {#attackvectordefinition-requires_flag}

Perform the requires flag operation on `AttackVectorDefinition`.

- **Parameters**
    - `flag_id` (<code>string</code>) — Native character/body-part flag required on an eligible limb.
- **Returns**
    - [<code>AttackVectorDefinition</code>](#attackvectordefinition) — self

<!-- ccb-lua-function:AttackVectorDefinition.requires_limb -->
#### `AttackVectorDefinition:requires_limb(kind, count)` {#attackvectordefinition-requires_limb}

Perform the requires limb operation on `AttackVectorDefinition`.

- **Parameters**
    - `kind` (<code>&#x27;head&#x27;|&#x27;torso&#x27;|&#x27;sensor&#x27;|&#x27;mouth&#x27;|&#x27;arm&#x27;|&#x27;hand&#x27;|&#x27;leg&#x27;|&#x27;foot&#x27;|&#x27;wing&#x27;|&#x27;tail&#x27;|&#x27;other&#x27;</code>) — Value for kind.
    - `count` (<code>integer</code>) — Positive required number of healthy limbs of this anatomical kind.
- **Returns**
    - [<code>AttackVectorDefinition</code>](#attackvectordefinition) — self

### `BashDamageProfileDefinition` {#bashdamageprofiledefinition}

<!-- ccb-lua-class:BashDamageProfileDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:3509</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3509)

Data structure for bash damage profile definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |

**Functions & Methods (1):**

<!-- ccb-lua-function:BashDamageProfileDefinition.factor -->
#### `BashDamageProfileDefinition:factor(damage_type_id, multiplier)` {#bashdamageprofiledefinition-factor}

Perform the factor operation on `BashDamageProfileDefinition`.

- **Parameters**
    - `damage_type_id` (<code>string</code>) — Native DamageType id.
    - `multiplier` (<code>number</code>) — Finite non-negative susceptibility multiplier.
- **Returns**
    - [<code>BashDamageProfileDefinition</code>](#bashdamageprofiledefinition) — self

### `BehaviorDefinition` {#behaviordefinition}

<!-- ccb-lua-class:BehaviorDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:2425</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2425)

Data structure for behavior definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |

**Functions & Methods (5):**

<!-- ccb-lua-function:BehaviorDefinition.child -->
#### `BehaviorDefinition:child(behavior_id)` {#behaviordefinition-child}

Perform the child operation on `BehaviorDefinition`.

- **Parameters**
    - `behavior_id` (<code>string</code>) — Existing or same-transaction child behavior id.
- **Returns**
    - [<code>BehaviorDefinition</code>](#behaviordefinition) — self

<!-- ccb-lua-function:BehaviorDefinition.score -->
#### `BehaviorDefinition:score(handler_id, argument)` {#behaviordefinition-score}

Perform the score operation on `BehaviorDefinition`.

- **Parameters**
    - `handler_id` (<code>string</code>) — Named callback receiving BehaviorPolicyPayload and returning one finite native-range number.
    - `argument` (<code>string</code>, optional) — Bounded opaque argument passed to the callback.
- **Returns**
    - [<code>BehaviorDefinition</code>](#behaviordefinition) — self

<!-- ccb-lua-function:BehaviorDefinition.score_native -->
#### `BehaviorDefinition:score_native(predicate_id, argument)` {#behaviordefinition-score_native}

Perform the score native operation on `BehaviorDefinition`.

- **Parameters**
    - `predicate_id` (<code>string</code>) — Registered native behavior score predicate.
    - `argument` (<code>string</code>, optional) — Bounded native predicate argument.
- **Returns**
    - [<code>BehaviorDefinition</code>](#behaviordefinition) — self

<!-- ccb-lua-function:BehaviorDefinition.when -->
#### `BehaviorDefinition:when(handler_id, argument, inverted)` {#behaviordefinition-when}

Perform the when operation on `BehaviorDefinition`.

- **Parameters**
    - `handler_id` (<code>string</code>) — Named callback receiving BehaviorPolicyPayload and returning one boolean.
    - `argument` (<code>string</code>, optional) — Bounded opaque argument passed to the callback.
    - `inverted` (<code>boolean</code>, optional) — Invert the callback result before traversal.
- **Returns**
    - [<code>BehaviorDefinition</code>](#behaviordefinition) — self

<!-- ccb-lua-function:BehaviorDefinition.when_native -->
#### `BehaviorDefinition:when_native(predicate_id, argument, inverted)` {#behaviordefinition-when_native}

Perform the when native operation on `BehaviorDefinition`.

- **Parameters**
    - `predicate_id` (<code>string</code>) — Registered native behavior predicate.
    - `argument` (<code>string</code>, optional) — Bounded native predicate argument.
    - `inverted` (<code>boolean</code>, optional) — Invert the predicate result before traversal.
- **Returns**
    - [<code>BehaviorDefinition</code>](#behaviordefinition) — self

### `BlacklistDefinition` {#blacklistdefinition}

<!-- ccb-lua-class:BlacklistDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:4813</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4813)

Data structure for blacklist definition.

**Functions & Methods (3):**

<!-- ccb-lua-function:BlacklistDefinition.category -->
#### `BlacklistDefinition:category(category_id)` {#blacklistdefinition-category}

Add a native category to a monster blacklist or whitelist.

- **Parameters**
    - `category_id` (<code>string</code>) — Value for category id.
- **Returns**
    - [<code>BlacklistDefinition</code>](#blacklistdefinition) — self

<!-- ccb-lua-function:BlacklistDefinition.entry -->
#### `BlacklistDefinition:entry(entry_id)` {#blacklistdefinition-entry}

Perform the entry operation on `BlacklistDefinition`.

- **Parameters**
    - `entry_id` (<code>string</code>) — Native id added to the blacklist or whitelist.
- **Returns**
    - [<code>BlacklistDefinition</code>](#blacklistdefinition) — self

<!-- ccb-lua-function:BlacklistDefinition.species -->
#### `BlacklistDefinition:species(species_id)` {#blacklistdefinition-species}

Add a native species to a monster blacklist or whitelist.

- **Parameters**
    - `species_id` (<code>string</code>) — Value for species id.
- **Returns**
    - [<code>BlacklistDefinition</code>](#blacklistdefinition) — self

### `BodyGraphDefinition` {#bodygraphdefinition}

<!-- ccb-lua-class:BodyGraphDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:3118</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3118)

Data structure for body graph definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |

**Functions & Methods (2):**

<!-- ccb-lua-function:BodyGraphDefinition.part -->
#### `BodyGraphDefinition:part(symbol, options)` {#bodygraphdefinition-part}

Perform the part operation on `BodyGraphDefinition`.

- **Parameters**
    - `symbol` (<code>string</code>) — Unique one-cell graph symbol.
    - `options` ([<code>BodyGraphPartOptions</code>](class-index.md#bodygraphpartoptions)) — Value for options.
- **Returns**
    - [<code>BodyGraphDefinition</code>](#bodygraphdefinition) — self

<!-- ccb-lua-function:BodyGraphDefinition.row -->
#### `BodyGraphDefinition:row(row, fill_row)` {#bodygraphdefinition-row}

Perform the row operation on `BodyGraphDefinition`.

- **Parameters**
    - `row` (<code>string</code>) — One through 40 display cells; all rows use one width.
    - `fill_row` (<code>string</code>, optional) — Optional fill row of the same width; supply it for every row or none.
- **Returns**
    - [<code>BodyGraphDefinition</code>](#bodygraphdefinition) — self

### `BodyPartDefinition` {#bodypartdefinition}

<!-- ccb-lua-class:BodyPartDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:3008</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3008)

Data structure for body part definition.

**Fields (9):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |
| <code>name</code> | <code>fun(self:BodyPartDefinition, text:string&#124;LocalizedText):BodyPartDefinition</code> | Translatable text for name. |
| <code>plural_name</code> | <code>fun(self:BodyPartDefinition, text:string&#124;LocalizedText):BodyPartDefinition</code> | Translatable text for plural name. |
| <code>accusative</code> | <code>fun(self:BodyPartDefinition, text:string&#124;LocalizedText):BodyPartDefinition</code> | Translatable text for accusative. |
| <code>plural_accusative</code> | <code>fun(self:BodyPartDefinition, text:string&#124;LocalizedText):BodyPartDefinition</code> | Translatable text for plural accusative. |
| <code>heading</code> | <code>fun(self:BodyPartDefinition, text:string&#124;LocalizedText):BodyPartDefinition</code> | Translatable text for heading. |
| <code>plural_heading</code> | <code>fun(self:BodyPartDefinition, text:string&#124;LocalizedText):BodyPartDefinition</code> | Translatable text for plural heading. |
| <code>encumbrance_text</code> | <code>fun(self:BodyPartDefinition, text:string&#124;LocalizedText):BodyPartDefinition</code> | Translatable text for encumbrance text. |
| <code>hp_bar_text</code> | <code>fun(self:BodyPartDefinition, text:string&#124;LocalizedText):BodyPartDefinition</code> | Translatable text for hp bar text. |

**Functions & Methods (11):**

<!-- ccb-lua-function:BodyPartDefinition.armor -->
#### `BodyPartDefinition:armor(damage_type, amount)` {#bodypartdefinition-armor}

Perform the armor operation on `BodyPartDefinition`.

- **Parameters**
    - `damage_type` (<code>string</code>) — Value for damage type.
    - `amount` (<code>number</code>) — Value for amount.
- **Returns**
    - [<code>BodyPartDefinition</code>](#bodypartdefinition) — self

<!-- ccb-lua-function:BodyPartDefinition.conditional_flag -->
#### `BodyPartDefinition:conditional_flag(id)` {#bodypartdefinition-conditional_flag}

Perform the conditional flag operation on `BodyPartDefinition`.

- **Parameters**
    - `id` (<code>string</code>) — Conditional character flag.
- **Returns**
    - [<code>BodyPartDefinition</code>](#bodypartdefinition) — self

<!-- ccb-lua-function:BodyPartDefinition.flag -->
#### `BodyPartDefinition:flag(flag_id)` {#bodypartdefinition-flag}

Perform the flag operation on `BodyPartDefinition`.

- **Parameters**
    - `flag_id` (<code>string</code>) — Existing or same-transaction JsonFlag id.
- **Returns**
    - [<code>BodyPartDefinition</code>](#bodypartdefinition) — self

<!-- ccb-lua-function:BodyPartDefinition.hit_effect -->
#### `BodyPartDefinition:hit_effect(definition)` {#bodypartdefinition-hit_effect}

Perform the hit effect operation on `BodyPartDefinition`.

- **Parameters**
    - `definition` ([<code>BodyPartHitEffect</code>](class-index.md#bodyparthiteffect)) — Value for definition.
- **Returns**
    - [<code>BodyPartDefinition</code>](#bodypartdefinition) — self

<!-- ccb-lua-function:BodyPartDefinition.limb_score -->
#### `BodyPartDefinition:limb_score(limb_score_id, score, maximum)` {#bodypartdefinition-limb_score}

Perform the limb score operation on `BodyPartDefinition`.

- **Parameters**
    - `limb_score_id` (<code>string</code>) — Existing or same-transaction LimbScore id.
    - `score` (<code>number</code>) — Value for score.
    - `maximum` (<code>number</code>, optional) — Value for maximum.
- **Returns**
    - [<code>BodyPartDefinition</code>](#bodypartdefinition) — self

<!-- ccb-lua-function:BodyPartDefinition.limb_type -->
#### `BodyPartDefinition:limb_type(kind, weight)` {#bodypartdefinition-limb_type}

Perform the limb type operation on `BodyPartDefinition`.

- **Parameters**
    - `kind` (<code>&#x27;head&#x27;|&#x27;torso&#x27;|&#x27;sensor&#x27;|&#x27;mouth&#x27;|&#x27;arm&#x27;|&#x27;hand&#x27;|&#x27;leg&#x27;|&#x27;foot&#x27;|&#x27;wing&#x27;|&#x27;tail&#x27;|&#x27;other&#x27;</code>) — Value for kind.
    - `weight` (<code>number</code>, optional) — Finite non-negative weight.
- **Returns**
    - [<code>BodyPartDefinition</code>](#bodypartdefinition) — self

<!-- ccb-lua-function:BodyPartDefinition.quality -->
#### `BodyPartDefinition:quality(quality_id, level, disable_fraction)` {#bodypartdefinition-quality}

Perform the quality operation on `BodyPartDefinition`.

- **Parameters**
    - `quality_id` (<code>string</code>) — Existing or same-transaction ToolQuality id.
    - `level` (<code>integer</code>) — Value for level.
    - `disable_fraction` (<code>number</code>, optional) — Fraction from zero through one.
- **Returns**
    - [<code>BodyPartDefinition</code>](#bodypartdefinition) — self

<!-- ccb-lua-function:BodyPartDefinition.sub_part -->
#### `BodyPartDefinition:sub_part(id)` {#bodypartdefinition-sub_part}

Perform the sub part operation on `BodyPartDefinition`.

- **Parameters**
    - `id` (<code>string</code>) — Existing or same-transaction SubBodyPart id.
- **Returns**
    - [<code>BodyPartDefinition</code>](#bodypartdefinition) — self

<!-- ccb-lua-function:BodyPartDefinition.technique -->
#### `BodyPartDefinition:technique(id)` {#bodypartdefinition-technique}

Perform the technique operation on `BodyPartDefinition`.

- **Parameters**
    - `id` (<code>string</code>) — Limb-specific attack technique.
- **Returns**
    - [<code>BodyPartDefinition</code>](#bodypartdefinition) — self

<!-- ccb-lua-function:BodyPartDefinition.unarmed_damage -->
#### `BodyPartDefinition:unarmed_damage(damage_type, amount, armor_penetration)` {#bodypartdefinition-unarmed_damage}

Perform the unarmed damage operation on `BodyPartDefinition`.

- **Parameters**
    - `damage_type` (<code>string</code>) — Value for damage type.
    - `amount` (<code>number</code>) — Value for amount.
    - `armor_penetration` (<code>number</code>, optional) — Value for armor penetration.
- **Returns**
    - [<code>BodyPartDefinition</code>](#bodypartdefinition) — self

<!-- ccb-lua-function:BodyPartDefinition.weight_encumbrance -->
#### `BodyPartDefinition:weight_encumbrance(weight_mg, encumbrance)` {#bodypartdefinition-weight_encumbrance}

Perform the weight encumbrance operation on `BodyPartDefinition`.

- **Parameters**
    - `weight_mg` (<code>integer</code>) — Load threshold in milligrams.
    - `encumbrance` (<code>integer</code>) — Encumbrance at this weight.
- **Returns**
    - [<code>BodyPartDefinition</code>](#bodypartdefinition) — self

### `ButcheryRequirementDefinition` {#butcheryrequirementdefinition}

<!-- ccb-lua-class:ButcheryRequirementDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:2196</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2196)

Data structure for butchery requirement definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |

**Functions & Methods (1):**

<!-- ccb-lua-function:ButcheryRequirementDefinition.requirement -->
#### `ButcheryRequirementDefinition:requirement(speed, size, butcher, requirement_id)` {#butcheryrequirementdefinition-requirement}

Perform the requirement operation on `ButcheryRequirementDefinition`.

- **Parameters**
    - `speed` (<code>number</code>) — Finite non-negative speed bonus for this row.
    - `size` (<code>string</code>) — Creature-size name: TINY, SMALL, MEDIUM, LARGE, or HUGE.
    - `butcher` (<code>string</code>) — Butcher-type name: BLEED, QUICK, FULL, FIELD_DRESS, SKIN, QUARTER, DISMEMBER, or DISSECT.
    - `requirement_id` (<code>string</code>) — Native requirement id the row resolves to.
- **Returns**
    - [<code>ButcheryRequirementDefinition</code>](#butcheryrequirementdefinition) — self

### `CharacterModifierDefinition` {#charactermodifierdefinition}

<!-- ccb-lua-class:CharacterModifierDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:3836</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3836)

Data structure for character modifier definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |

**Functions & Methods (1):**

<!-- ccb-lua-function:CharacterModifierDefinition.evaluate_with -->
#### `CharacterModifierDefinition:evaluate_with(handler_id)` {#charactermodifierdefinition-evaluate_with}

Perform the evaluate with operation on `CharacterModifierDefinition`.

- **Parameters**
    - `handler_id` (<code>string</code>) — Named callback registered with ccb.runtime.handler; it must return one finite native-range number.
- **Returns**
    - [<code>CharacterModifierDefinition</code>](#charactermodifierdefinition) — self

### `CityDefinition` {#citydefinition}

<!-- ccb-lua-class:CityDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:5832</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5832)

Data structure for city definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |

**Functions & Methods (6):**

<!-- ccb-lua-function:CityDefinition.database_id -->
#### `CityDefinition:database_id(value)` {#citydefinition-database_id}

Perform the database id operation on `CityDefinition`.

- **Parameters**
    - `value` (<code>integer</code>) — Value for value.
- **Returns**
    - [<code>CityDefinition</code>](#citydefinition) — self

<!-- ccb-lua-function:CityDefinition.name -->
#### `CityDefinition:name(value)` {#citydefinition-name}

Perform the name operation on `CityDefinition`.

- **Parameters**
    - `value` (<code>string</code>) — Value for value.
- **Returns**
    - [<code>CityDefinition</code>](#citydefinition) — self

<!-- ccb-lua-function:CityDefinition.population -->
#### `CityDefinition:population(value)` {#citydefinition-population}

Perform the population operation on `CityDefinition`.

- **Parameters**
    - `value` (<code>integer</code>) — Non-negative population.
- **Returns**
    - [<code>CityDefinition</code>](#citydefinition) — self

<!-- ccb-lua-function:CityDefinition.pos -->
#### `CityDefinition:pos(x, y)` {#citydefinition-pos}

Perform the pos operation on `CityDefinition`.

- **Parameters**
    - `x` (<code>integer|integer[]|{x: integer, y: integer}</code>) — Value for x.
    - `y` (<code>integer</code>, optional) — Value for y.
- **Returns**
    - [<code>CityDefinition</code>](#citydefinition) — self

<!-- ccb-lua-function:CityDefinition.pos_om -->
#### `CityDefinition:pos_om(x, y)` {#citydefinition-pos_om}

Perform the pos om operation on `CityDefinition`.

- **Parameters**
    - `x` (<code>integer|integer[]|{x: integer, y: integer}</code>) — Value for x.
    - `y` (<code>integer</code>, optional) — Value for y.
- **Returns**
    - [<code>CityDefinition</code>](#citydefinition) — self

<!-- ccb-lua-function:CityDefinition.size -->
#### `CityDefinition:size(value)` {#citydefinition-size}

Perform the size operation on `CityDefinition`.

- **Parameters**
    - `value` (<code>integer</code>) — Size >= -1.
- **Returns**
    - [<code>CityDefinition</code>](#citydefinition) — self

### `ClimbingAidDefinition` {#climbingaiddefinition}

<!-- ccb-lua-class:ClimbingAidDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:3907</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3907)

Data structure for climbing aid definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |

**Functions & Methods (4):**

<!-- ccb-lua-function:ClimbingAidDefinition.available_when -->
#### `ClimbingAidDefinition:available_when(options)` {#climbingaiddefinition-available_when}

Perform the available when operation on `ClimbingAidDefinition`.

- **Parameters**
    - `options` ([<code>ClimbingAidAvailabilityOptions</code>](class-index.md#climbingaidavailabilityoptions)) — Value for options.
- **Returns**
    - [<code>ClimbingAidDefinition</code>](#climbingaiddefinition) — self

<!-- ccb-lua-function:ClimbingAidDefinition.cost -->
#### `ClimbingAidDefinition:cost(options)` {#climbingaiddefinition-cost}

Perform the cost operation on `ClimbingAidDefinition`.

- **Parameters**
    - `options` ([<code>ClimbingAidCostOptions</code>](class-index.md#climbingaidcostoptions)) — Value for options.
- **Returns**
    - [<code>ClimbingAidDefinition</code>](#climbingaiddefinition) — self

<!-- ccb-lua-function:ClimbingAidDefinition.deploy -->
#### `ClimbingAidDefinition:deploy(furniture_id)` {#climbingaiddefinition-deploy}

Perform the deploy operation on `ClimbingAidDefinition`.

- **Parameters**
    - `furniture_id` (<code>string</code>) — Native furniture id deployed below the climber.
- **Returns**
    - [<code>ClimbingAidDefinition</code>](#climbingaiddefinition) — self

<!-- ccb-lua-function:ClimbingAidDefinition.descent -->
#### `ClimbingAidDefinition:descent(options)` {#climbingaiddefinition-descent}

Perform the descent operation on `ClimbingAidDefinition`.

- **Parameters**
    - `options` ([<code>ClimbingAidDescentOptions</code>](class-index.md#climbingaiddescentoptions)) — Value for options.
- **Returns**
    - [<code>ClimbingAidDefinition</code>](#climbingaiddefinition) — self

### `ClothingModDefinition` {#clothingmoddefinition}

<!-- ccb-lua-class:ClothingModDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:3532</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3532)

Data structure for clothing mod definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |

**Functions & Methods (1):**

<!-- ccb-lua-function:ClothingModDefinition.modifier -->
#### `ClothingModDefinition:modifier(options)` {#clothingmoddefinition-modifier}

Perform the modifier operation on `ClothingModDefinition`.

- **Parameters**
    - `options` ([<code>ClothingModifierOptions</code>](class-index.md#clothingmodifieroptions)) — Value for options.
- **Returns**
    - [<code>ClothingModDefinition</code>](#clothingmoddefinition) — self

### `DamageInfoOrderDefinition` {#damageinfoorderdefinition}

<!-- ccb-lua-class:DamageInfoOrderDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:3440</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3440)

Data structure for damage info order definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |

**Functions & Methods (1):**

<!-- ccb-lua-function:DamageInfoOrderDefinition.section -->
#### `DamageInfoOrderDefinition:section(section, order, show_type)` {#damageinfoorderdefinition-section}

Perform the section operation on `DamageInfoOrderDefinition`.

- **Parameters**
    - `section` (<code>&#x27;bionic&#x27;|&#x27;protection&#x27;|&#x27;pet_protection&#x27;|&#x27;melee&#x27;|&#x27;ablative&#x27;</code>) — Value for section.
    - `order` (<code>integer</code>) — Sort order for this presentation section.
    - `show_type` (<code>boolean</code>) — Whether the damage type appears in this section.
- **Returns**
    - [<code>DamageInfoOrderDefinition</code>](#damageinfoorderdefinition) — self

### `DamageTypeDefinition` {#damagetypedefinition}

<!-- ccb-lua-class:DamageTypeDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:6274</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6274)

Data structure for damage type definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |

**Functions & Methods (5):**

<!-- ccb-lua-function:DamageTypeDefinition.derived -->
#### `DamageTypeDefinition:derived(damage_type_id, factor)` {#damagetypedefinition-derived}

Perform the derived operation on `DamageTypeDefinition`.

- **Parameters**
    - `damage_type_id` (<code>string</code>) — Value for damage type id.
    - `factor` (<code>number</code>) — Value for factor.
- **Returns**
    - [<code>DamageTypeDefinition</code>](#damagetypedefinition) — self

<!-- ccb-lua-function:DamageTypeDefinition.immune_character_flag -->
#### `DamageTypeDefinition:immune_character_flag(flag)` {#damagetypedefinition-immune_character_flag}

Perform the immune character flag operation on `DamageTypeDefinition`.

- **Parameters**
    - `flag` (<code>string</code>) — Value for flag.
- **Returns**
    - [<code>DamageTypeDefinition</code>](#damagetypedefinition) — self

<!-- ccb-lua-function:DamageTypeDefinition.immune_monster_flag -->
#### `DamageTypeDefinition:immune_monster_flag(flag)` {#damagetypedefinition-immune_monster_flag}

Perform the immune monster flag operation on `DamageTypeDefinition`.

- **Parameters**
    - `flag` (<code>string</code>) — Value for flag.
- **Returns**
    - [<code>DamageTypeDefinition</code>](#damagetypedefinition) — self

<!-- ccb-lua-function:DamageTypeDefinition.on_damage -->
#### `DamageTypeDefinition:on_damage(handler_id)` {#damagetypedefinition-on_damage}

Perform the on damage operation on `DamageTypeDefinition`.

- **Parameters**
    - `handler_id` (<code>string</code>) — Named handler receiving PlatformDamageTypePayload.
- **Returns**
    - [<code>DamageTypeDefinition</code>](#damagetypedefinition) — self

<!-- ccb-lua-function:DamageTypeDefinition.on_hit -->
#### `DamageTypeDefinition:on_hit(handler_id)` {#damagetypedefinition-on_hit}

Perform the on hit operation on `DamageTypeDefinition`.

- **Parameters**
    - `handler_id` (<code>string</code>) — Named handler receiving PlatformDamageTypePayload.
- **Returns**
    - [<code>DamageTypeDefinition</code>](#damagetypedefinition) — self

### `DimensionDefinition` {#dimensiondefinition}

<!-- ccb-lua-class:DimensionDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:5736</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5736)

Data structure for dimension definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |

**Functions & Methods (1):**

<!-- ccb-lua-function:DimensionDefinition.region_layout -->
#### `DimensionDefinition:region_layout(value)` {#dimensiondefinition-region_layout}

Perform the region layout operation on `DimensionDefinition`.

- **Parameters**
    - `value` (<code>string</code>) — Dimension region-layout id.
- **Returns**
    - [<code>DimensionDefinition</code>](#dimensiondefinition) — self

### `DimensionRegionLayoutDefinition` {#dimensionregionlayoutdefinition}

<!-- ccb-lua-class:DimensionRegionLayoutDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:5720</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5720)

Data structure for dimension region layout definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |

**Functions & Methods (2):**

<!-- ccb-lua-function:DimensionRegionLayoutDefinition.generation_mode -->
#### `DimensionRegionLayoutDefinition:generation_mode(value)` {#dimensionregionlayoutdefinition-generation_mode}

Perform the generation mode operation on `DimensionRegionLayoutDefinition`.

- **Parameters**
    - `value` (<code>&quot;UNIFORM&quot;</code>) — Value for value.
- **Returns**
    - [<code>DimensionRegionLayoutDefinition</code>](#dimensionregionlayoutdefinition) — self

<!-- ccb-lua-function:DimensionRegionLayoutDefinition.uniform_region -->
#### `DimensionRegionLayoutDefinition:uniform_region(value)` {#dimensionregionlayoutdefinition-uniform_region}

Perform the uniform region operation on `DimensionRegionLayoutDefinition`.

- **Parameters**
    - `value` (<code>string</code>) — Region-settings id.
- **Returns**
    - [<code>DimensionRegionLayoutDefinition</code>](#dimensionregionlayoutdefinition) — self

### `DiseaseTypeDefinition` {#diseasetypedefinition}

<!-- ccb-lua-class:DiseaseTypeDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:3281</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3281)

Data structure for disease type definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |

**Functions & Methods (1):**

<!-- ccb-lua-function:DiseaseTypeDefinition.affected_body_part -->
#### `DiseaseTypeDefinition:affected_body_part(body_part_id)` {#diseasetypedefinition-affected_body_part}

Perform the affected body part operation on `DiseaseTypeDefinition`.

- **Parameters**
    - `body_part_id` (<code>string</code>) — Native body-part id affected by the disease.
- **Returns**
    - [<code>DiseaseTypeDefinition</code>](#diseasetypedefinition) — self

### `DreamDefinition` {#dreamdefinition}

<!-- ccb-lua-class:DreamDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:4782</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4782)

Data structure for dream definition.

**Functions & Methods (1):**

<!-- ccb-lua-function:DreamDefinition.message -->
#### `DreamDefinition:message(text)` {#dreamdefinition-message}

Perform the message operation on `DreamDefinition`.

- **Parameters**
    - `text` (<code>string</code>) — Dream message text.
- **Returns**
    - [<code>DreamDefinition</code>](#dreamdefinition) — self

### `EmissionDefinition` {#emissiondefinition}

<!-- ccb-lua-class:EmissionDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:3342</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3342)

Data structure for emission definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |

**Functions & Methods (1):**

<!-- ccb-lua-function:EmissionDefinition.profile -->
#### `EmissionDefinition:profile(handler_id)` {#emissiondefinition-profile}

Perform the profile operation on `EmissionDefinition`.

- **Parameters**
    - `handler_id` (<code>string</code>) — Named handler receiving EmissionProfilePayload and returning one complete EmissionProfile table or nil for the fallback.
- **Returns**
    - [<code>EmissionDefinition</code>](#emissiondefinition) — self

### `EndScreenDefinition` {#endscreendefinition}

<!-- ccb-lua-class:EndScreenDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:4095</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4095)

Data structure for end screen definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |

**Functions & Methods (2):**

<!-- ccb-lua-function:EndScreenDefinition.condition -->
#### `EndScreenDefinition:condition(handler_id)` {#endscreendefinition-condition}

Perform the condition operation on `EndScreenDefinition`.

- **Parameters**
    - `handler_id` (<code>string</code>) — Named callback registered with ccb.runtime.handler; it must return one boolean.
- **Returns**
    - [<code>EndScreenDefinition</code>](#endscreendefinition) — self

<!-- ccb-lua-function:EndScreenDefinition.info -->
#### `EndScreenDefinition:info(column, row, text)` {#endscreendefinition-info}

Perform the info operation on `EndScreenDefinition`.

- **Parameters**
    - `column` (<code>integer</code>) — Text column in the ASCII-art layout.
    - `row` (<code>integer</code>) — Text row in the ASCII-art layout.
    - `text` (<code>string</code>) — Player-facing information template.
- **Returns**
    - [<code>EndScreenDefinition</code>](#endscreendefinition) — self

### `ExplosionLightDefinition` {#explosionlightdefinition}

<!-- ccb-lua-class:ExplosionLightDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:3663</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3663)

Data structure for explosion light definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |

**Functions & Methods (5):**

<!-- ccb-lua-function:ExplosionLightDefinition.duration -->
#### `ExplosionLightDefinition:duration(options)` {#explosionlightdefinition-duration}

Perform the duration operation on `ExplosionLightDefinition`.

- **Parameters**
    - `options` ([<code>ExplosionLightDurationOptions</code>](class-index.md#explosionlightdurationoptions)) — Value for options.
- **Returns**
    - [<code>ExplosionLightDefinition</code>](#explosionlightdefinition) — self

<!-- ccb-lua-function:ExplosionLightDefinition.screen_shake -->
#### `ExplosionLightDefinition:screen_shake(magnitude, duration_ms)` {#explosionlightdefinition-screen_shake}

Perform the screen shake operation on `ExplosionLightDefinition`.

- **Parameters**
    - `magnitude` (<code>number</code>) — Non-negative peak screen displacement.
    - `duration_ms` (<code>number</code>) — Non-negative shake duration.
- **Returns**
    - [<code>ExplosionLightDefinition</code>](#explosionlightdefinition) — self

<!-- ccb-lua-function:ExplosionLightDefinition.shockwave -->
#### `ExplosionLightDefinition:shockwave(options)` {#explosionlightdefinition-shockwave}

Perform the shockwave operation on `ExplosionLightDefinition`.

- **Parameters**
    - `options` ([<code>ExplosionLightShockwaveOptions</code>](class-index.md#explosionlightshockwaveoptions)) — Value for options.
- **Returns**
    - [<code>ExplosionLightDefinition</code>](#explosionlightdefinition) — self

<!-- ccb-lua-function:ExplosionLightDefinition.stop -->
#### `ExplosionLightDefinition:stop(red, green, blue, alpha)` {#explosionlightdefinition-stop}

Perform the stop operation on `ExplosionLightDefinition`.

- **Parameters**
    - `red` (<code>integer</code>) — Color component from zero through 255.
    - `green` (<code>integer</code>) — Color component from zero through 255.
    - `blue` (<code>integer</code>) — Color component from zero through 255.
    - `alpha` (<code>integer</code>) — Translucent opacity from zero through 255.
- **Returns**
    - [<code>ExplosionLightDefinition</code>](#explosionlightdefinition) — self

<!-- ccb-lua-function:ExplosionLightDefinition.waves -->
#### `ExplosionLightDefinition:waves(options)` {#explosionlightdefinition-waves}

Perform the waves operation on `ExplosionLightDefinition`.

- **Parameters**
    - `options` ([<code>ExplosionLightWaveOptions</code>](class-index.md#explosionlightwaveoptions)) — Value for options.
- **Returns**
    - [<code>ExplosionLightDefinition</code>](#explosionlightdefinition) — self

### `FactionMissionDefinition` {#factionmissiondefinition}

<!-- ccb-lua-class:FactionMissionDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:5878</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5878)

Data structure for faction mission definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |

**Functions & Methods (17):**

<!-- ccb-lua-function:FactionMissionDefinition.activity -->
#### `FactionMissionDefinition:activity(value)` {#factionmissiondefinition-activity}

Perform the activity operation on `FactionMissionDefinition`.

- **Parameters**
    - `value` (<code>string</code>) — Value for value.
- **Returns**
    - [<code>FactionMissionDefinition</code>](#factionmissiondefinition) — self

<!-- ccb-lua-function:FactionMissionDefinition.add_effect -->
#### `FactionMissionDefinition:add_effect(value)` {#factionmissiondefinition-add_effect}

Perform the add effect operation on `FactionMissionDefinition`.

- **Parameters**
    - `value` (<code>string|LocalizedText</code>) — Value for value.
- **Returns**
    - [<code>FactionMissionDefinition</code>](#factionmissiondefinition) — self

<!-- ccb-lua-function:FactionMissionDefinition.add_items_possibility -->
#### `FactionMissionDefinition:add_items_possibility(value)` {#factionmissiondefinition-add_items_possibility}

Perform the add items possibility operation on `FactionMissionDefinition`.

- **Parameters**
    - `value` (<code>string|LocalizedText</code>) — Value for value.
- **Returns**
    - [<code>FactionMissionDefinition</code>](#factionmissiondefinition) — self

<!-- ccb-lua-function:FactionMissionDefinition.desc -->
#### `FactionMissionDefinition:desc(value)` {#factionmissiondefinition-desc}

Perform the desc operation on `FactionMissionDefinition`.

- **Parameters**
    - `value` (<code>string|LocalizedText</code>) — Value for value.
- **Returns**
    - [<code>FactionMissionDefinition</code>](#factionmissiondefinition) — self

<!-- ccb-lua-function:FactionMissionDefinition.description -->
#### `FactionMissionDefinition:description(value)` {#factionmissiondefinition-description}

Perform the description operation on `FactionMissionDefinition`.

- **Parameters**
    - `value` (<code>string|LocalizedText</code>) — Value for value.
- **Returns**
    - [<code>FactionMissionDefinition</code>](#factionmissiondefinition) — self

<!-- ccb-lua-function:FactionMissionDefinition.difficulty -->
#### `FactionMissionDefinition:difficulty(value)` {#factionmissiondefinition-difficulty}

Perform the difficulty operation on `FactionMissionDefinition`.

- **Parameters**
    - `value` (<code>string</code>) — Value for value.
- **Returns**
    - [<code>FactionMissionDefinition</code>](#factionmissiondefinition) — self

<!-- ccb-lua-function:FactionMissionDefinition.effect -->
#### `FactionMissionDefinition:effect(value)` {#factionmissiondefinition-effect}

Perform the effect operation on `FactionMissionDefinition`.

- **Parameters**
    - `value` (<code>string|LocalizedText</code>) — Value for value.
- **Returns**
    - [<code>FactionMissionDefinition</code>](#factionmissiondefinition) — self

<!-- ccb-lua-function:FactionMissionDefinition.effects -->
#### `FactionMissionDefinition:effects(table)` {#factionmissiondefinition-effects}

Perform the effects operation on `FactionMissionDefinition`.

- **Parameters**
    - `table` (<code>(string|LocalizedText)[]</code>) — Value for table.
- **Returns**
    - [<code>FactionMissionDefinition</code>](#factionmissiondefinition) — self

<!-- ccb-lua-function:FactionMissionDefinition.footer -->
#### `FactionMissionDefinition:footer(value)` {#factionmissiondefinition-footer}

Perform the footer operation on `FactionMissionDefinition`.

- **Parameters**
    - `value` (<code>string|LocalizedText</code>) — Value for value.
- **Returns**
    - [<code>FactionMissionDefinition</code>](#factionmissiondefinition) — self

<!-- ccb-lua-function:FactionMissionDefinition.items_label -->
#### `FactionMissionDefinition:items_label(value)` {#factionmissiondefinition-items_label}

Perform the items label operation on `FactionMissionDefinition`.

- **Parameters**
    - `value` (<code>string|LocalizedText</code>) — Value for value.
- **Returns**
    - [<code>FactionMissionDefinition</code>](#factionmissiondefinition) — self

<!-- ccb-lua-function:FactionMissionDefinition.items_possibilities -->
#### `FactionMissionDefinition:items_possibilities(table)` {#factionmissiondefinition-items_possibilities}

Perform the items possibilities operation on `FactionMissionDefinition`.

- **Parameters**
    - `table` (<code>(string|LocalizedText)[]</code>) — Value for table.
- **Returns**
    - [<code>FactionMissionDefinition</code>](#factionmissiondefinition) — self

<!-- ccb-lua-function:FactionMissionDefinition.items_possibility -->
#### `FactionMissionDefinition:items_possibility(value)` {#factionmissiondefinition-items_possibility}

Perform the items possibility operation on `FactionMissionDefinition`.

- **Parameters**
    - `value` (<code>string|LocalizedText</code>) — Value for value.
- **Returns**
    - [<code>FactionMissionDefinition</code>](#factionmissiondefinition) — self

<!-- ccb-lua-function:FactionMissionDefinition.name -->
#### `FactionMissionDefinition:name(value)` {#factionmissiondefinition-name}

Perform the name operation on `FactionMissionDefinition`.

- **Parameters**
    - `value` (<code>string|LocalizedText</code>) — Value for value.
- **Returns**
    - [<code>FactionMissionDefinition</code>](#factionmissiondefinition) — self

<!-- ccb-lua-function:FactionMissionDefinition.positions -->
#### `FactionMissionDefinition:positions(value)` {#factionmissiondefinition-positions}

Perform the positions operation on `FactionMissionDefinition`.

- **Parameters**
    - `value` (<code>integer</code>) — Value for value.
- **Returns**
    - [<code>FactionMissionDefinition</code>](#factionmissiondefinition) — self

<!-- ccb-lua-function:FactionMissionDefinition.risk -->
#### `FactionMissionDefinition:risk(value)` {#factionmissiondefinition-risk}

Perform the risk operation on `FactionMissionDefinition`.

- **Parameters**
    - `value` (<code>string</code>) — Value for value.
- **Returns**
    - [<code>FactionMissionDefinition</code>](#factionmissiondefinition) — self

<!-- ccb-lua-function:FactionMissionDefinition.skill -->
#### `FactionMissionDefinition:skill(value)` {#factionmissiondefinition-skill}

Perform the skill operation on `FactionMissionDefinition`.

- **Parameters**
    - `value` (<code>string</code>) — Value for value.
- **Returns**
    - [<code>FactionMissionDefinition</code>](#factionmissiondefinition) — self

<!-- ccb-lua-function:FactionMissionDefinition.time -->
#### `FactionMissionDefinition:time(value)` {#factionmissiondefinition-time}

Perform the time operation on `FactionMissionDefinition`.

- **Parameters**
    - `value` (<code>string|LocalizedText</code>) — Value for value.
- **Returns**
    - [<code>FactionMissionDefinition</code>](#factionmissiondefinition) — self

### `FaultDefinition` {#faultdefinition}

<!-- ccb-lua-class:FaultDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:4737</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4737)

Data structure for fault definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |

**Functions & Methods (3):**

<!-- ccb-lua-function:FaultDefinition.block_fault -->
#### `FaultDefinition:block_fault(fault_id)` {#faultdefinition-block_fault}

Perform the block fault operation on `FaultDefinition`.

- **Parameters**
    - `fault_id` (<code>string</code>) — Fault id blocked by this fault.
- **Returns**
    - [<code>FaultDefinition</code>](#faultdefinition) — self

<!-- ccb-lua-function:FaultDefinition.fix -->
#### `FaultDefinition:fix(fix_id)` {#faultdefinition-fix}

Perform the fix operation on `FaultDefinition`.

- **Parameters**
    - `fix_id` (<code>string</code>) — Fault-fix id usable on this fault.
- **Returns**
    - [<code>FaultDefinition</code>](#faultdefinition) — self

<!-- ccb-lua-function:FaultDefinition.flag -->
#### `FaultDefinition:flag(flag_id)` {#faultdefinition-flag}

Perform the flag operation on `FaultDefinition`.

- **Parameters**
    - `flag_id` (<code>string</code>) — Native fault flag id.
- **Returns**
    - [<code>FaultDefinition</code>](#faultdefinition) — self

### `FaultFixDefinition` {#faultfixdefinition}

<!-- ccb-lua-class:FaultFixDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:4761</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4761)

Data structure for fault fix definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |

**Functions & Methods (3):**

<!-- ccb-lua-function:FaultFixDefinition.adds_fault -->
#### `FaultFixDefinition:adds_fault(fault_id)` {#faultfixdefinition-adds_fault}

Perform the adds fault operation on `FaultFixDefinition`.

- **Parameters**
    - `fault_id` (<code>string</code>) — Fault id added by the fix.
- **Returns**
    - [<code>FaultFixDefinition</code>](#faultfixdefinition) — self

<!-- ccb-lua-function:FaultFixDefinition.removes_fault -->
#### `FaultFixDefinition:removes_fault(fault_id)` {#faultfixdefinition-removes_fault}

Perform the removes fault operation on `FaultFixDefinition`.

- **Parameters**
    - `fault_id` (<code>string</code>) — Fault id removed by the fix.
- **Returns**
    - [<code>FaultFixDefinition</code>](#faultfixdefinition) — self

<!-- ccb-lua-function:FaultFixDefinition.requires_skill -->
#### `FaultFixDefinition:requires_skill(skill_id, level)` {#faultfixdefinition-requires_skill}

Perform the requires skill operation on `FaultFixDefinition`.

- **Parameters**
    - `skill_id` (<code>string</code>) — Native skill id.
    - `level` (<code>integer</code>) — Non-negative minimum skill level.
- **Returns**
    - [<code>FaultFixDefinition</code>](#faultfixdefinition) — self

### `FaultGroupDefinition` {#faultgroupdefinition}

<!-- ccb-lua-class:FaultGroupDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:3628</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3628)

Data structure for fault group definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |

**Functions & Methods (1):**

<!-- ccb-lua-function:FaultGroupDefinition.fault -->
#### `FaultGroupDefinition:fault(fault_id, weight)` {#faultgroupdefinition-fault}

Perform the fault operation on `FaultGroupDefinition`.

- **Parameters**
    - `fault_id` (<code>string</code>) — Native fault id.
    - `weight` (<code>integer</code>) — Positive selection weight.
- **Returns**
    - [<code>FaultGroupDefinition</code>](#faultgroupdefinition) — self

### `FieldTypeDefinition` {#fieldtypedefinition}

<!-- ccb-lua-class:FieldTypeDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:2785</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2785)

Data structure for field type definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |

**Functions & Methods (4):**

<!-- ccb-lua-function:FieldTypeDefinition.block_monster -->
#### `FieldTypeDefinition:block_monster(monster_id)` {#fieldtypedefinition-block_monster}

Perform the block monster operation on `FieldTypeDefinition`.

- **Parameters**
    - `monster_id` (<code>string</code>) — Existing or same-transaction Monster id.
- **Returns**
    - [<code>FieldTypeDefinition</code>](#fieldtypedefinition) — self

<!-- ccb-lua-function:FieldTypeDefinition.effect -->
#### `FieldTypeDefinition:effect(one_based_intensity, options)` {#fieldtypedefinition-effect}

Perform the effect operation on `FieldTypeDefinition`.

- **Parameters**
    - `one_based_intensity` (<code>integer</code>) — Value for one based intensity.
    - `options` ([<code>FieldEffectOptions</code>](class-index.md#fieldeffectoptions)) — Value for options.
- **Returns**
    - [<code>FieldTypeDefinition</code>](#fieldtypedefinition) — self

<!-- ccb-lua-function:FieldTypeDefinition.immune_monster -->
#### `FieldTypeDefinition:immune_monster(monster_id)` {#fieldtypedefinition-immune_monster}

Perform the immune monster operation on `FieldTypeDefinition`.

- **Parameters**
    - `monster_id` (<code>string</code>) — Existing or same-transaction Monster id.
- **Returns**
    - [<code>FieldTypeDefinition</code>](#fieldtypedefinition) — self

<!-- ccb-lua-function:FieldTypeDefinition.intensity -->
#### `FieldTypeDefinition:intensity(options)` {#fieldtypedefinition-intensity}

Perform the intensity operation on `FieldTypeDefinition`.

- **Parameters**
    - `options` ([<code>FieldIntensityOptions</code>](class-index.md#fieldintensityoptions)) — Value for options.
- **Returns**
    - [<code>FieldTypeDefinition</code>](#fieldtypedefinition) — self

### `ForestBiomeComponentDefinition` {#forestbiomecomponentdefinition}

<!-- ccb-lua-class:ForestBiomeComponentDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:5801</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5801)

Data structure for forest biome component definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |

**Functions & Methods (4):**

<!-- ccb-lua-function:ForestBiomeComponentDefinition.add_type -->
#### `ForestBiomeComponentDefinition:add_type(ter_furn_id, weight)` {#forestbiomecomponentdefinition-add_type}

Perform the add type operation on `ForestBiomeComponentDefinition`.

- **Parameters**
    - `ter_furn_id` (<code>string</code>) — Terrain, furniture, or region terrain furniture id.
    - `weight` (<code>integer</code>) — Positive weight.
- **Returns**
    - [<code>ForestBiomeComponentDefinition</code>](#forestbiomecomponentdefinition) — self

<!-- ccb-lua-function:ForestBiomeComponentDefinition.chance -->
#### `ForestBiomeComponentDefinition:chance(value)` {#forestbiomecomponentdefinition-chance}

Perform the chance operation on `ForestBiomeComponentDefinition`.

- **Parameters**
    - `value` (<code>integer</code>) — Value for value.
- **Returns**
    - [<code>ForestBiomeComponentDefinition</code>](#forestbiomecomponentdefinition) — self

<!-- ccb-lua-function:ForestBiomeComponentDefinition.sequence -->
#### `ForestBiomeComponentDefinition:sequence(value)` {#forestbiomecomponentdefinition-sequence}

Perform the sequence operation on `ForestBiomeComponentDefinition`.

- **Parameters**
    - `value` (<code>integer</code>) — Value for value.
- **Returns**
    - [<code>ForestBiomeComponentDefinition</code>](#forestbiomecomponentdefinition) — self

<!-- ccb-lua-function:ForestBiomeComponentDefinition.type -->
#### `ForestBiomeComponentDefinition:type(ter_furn_id, weight)` {#forestbiomecomponentdefinition-type}

Perform the type operation on `ForestBiomeComponentDefinition`.

- **Parameters**
    - `ter_furn_id` (<code>string</code>) — Terrain, furniture, or region terrain furniture id.
    - `weight` (<code>integer</code>) — Positive weight.
- **Returns**
    - [<code>ForestBiomeComponentDefinition</code>](#forestbiomecomponentdefinition) — self

### `ForestBiomeMapgenDefinition` {#forestbiomemapgendefinition}

<!-- ccb-lua-class:ForestBiomeMapgenDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:6057</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6057)

Data structure for forest biome mapgen definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |

**Functions & Methods (14):**

<!-- ccb-lua-function:ForestBiomeMapgenDefinition.add_component -->
#### `ForestBiomeMapgenDefinition:add_component(value)` {#forestbiomemapgendefinition-add_component}

Perform the add component operation on `ForestBiomeMapgenDefinition`.

- **Parameters**
    - `value` (<code>string</code>) — Value for value.
- **Returns**
    - [<code>ForestBiomeMapgenDefinition</code>](#forestbiomemapgendefinition) — self

<!-- ccb-lua-function:ForestBiomeMapgenDefinition.add_groundcover -->
#### `ForestBiomeMapgenDefinition:add_groundcover(ter_id, weight)` {#forestbiomemapgendefinition-add_groundcover}

Perform the add groundcover operation on `ForestBiomeMapgenDefinition`.

- **Parameters**
    - `ter_id` (<code>string</code>) — Value for ter id.
    - `weight` (<code>integer</code>) — Value for weight.
- **Returns**
    - [<code>ForestBiomeMapgenDefinition</code>](#forestbiomemapgendefinition) — self

<!-- ccb-lua-function:ForestBiomeMapgenDefinition.add_terrain -->
#### `ForestBiomeMapgenDefinition:add_terrain(value)` {#forestbiomemapgendefinition-add_terrain}

Perform the add terrain operation on `ForestBiomeMapgenDefinition`.

- **Parameters**
    - `value` (<code>string</code>) — Value for value.
- **Returns**
    - [<code>ForestBiomeMapgenDefinition</code>](#forestbiomemapgendefinition) — self

<!-- ccb-lua-function:ForestBiomeMapgenDefinition.add_terrain_furniture -->
#### `ForestBiomeMapgenDefinition:add_terrain_furniture(ter_id, chance, furniture_table)` {#forestbiomemapgendefinition-add_terrain_furniture}

Perform the add terrain furniture operation on `ForestBiomeMapgenDefinition`.

- **Parameters**
    - `ter_id` (<code>string</code>) — Value for ter id.
    - `chance` (<code>integer</code>) — Value for chance.
    - `furniture_table` (<code>PlatformWeightedEntry[]</code>) — Value for furniture table.
- **Returns**
    - [<code>ForestBiomeMapgenDefinition</code>](#forestbiomemapgendefinition) — self

<!-- ccb-lua-function:ForestBiomeMapgenDefinition.component -->
#### `ForestBiomeMapgenDefinition:component(value)` {#forestbiomemapgendefinition-component}

Perform the component operation on `ForestBiomeMapgenDefinition`.

- **Parameters**
    - `value` (<code>string</code>) — Value for value.
- **Returns**
    - [<code>ForestBiomeMapgenDefinition</code>](#forestbiomemapgendefinition) — self

<!-- ccb-lua-function:ForestBiomeMapgenDefinition.components -->
#### `ForestBiomeMapgenDefinition:components(table)` {#forestbiomemapgendefinition-components}

Perform the components operation on `ForestBiomeMapgenDefinition`.

- **Parameters**
    - `table` (<code>string[]</code>) — Value for table.
- **Returns**
    - [<code>ForestBiomeMapgenDefinition</code>](#forestbiomemapgendefinition) — self

<!-- ccb-lua-function:ForestBiomeMapgenDefinition.groundcover -->
#### `ForestBiomeMapgenDefinition:groundcover(ter_id, weight)` {#forestbiomemapgendefinition-groundcover}

Perform the groundcover operation on `ForestBiomeMapgenDefinition`.

- **Parameters**
    - `ter_id` (<code>string|PlatformWeightedEntry[]</code>) — Value for ter id.
    - `weight` (<code>integer</code>, optional) — Value for weight.
- **Returns**
    - [<code>ForestBiomeMapgenDefinition</code>](#forestbiomemapgendefinition) — self

<!-- ccb-lua-function:ForestBiomeMapgenDefinition.item_group -->
#### `ForestBiomeMapgenDefinition:item_group(value)` {#forestbiomemapgendefinition-item_group}

Perform the item group operation on `ForestBiomeMapgenDefinition`.

- **Parameters**
    - `value` (<code>string</code>) — Value for value.
- **Returns**
    - [<code>ForestBiomeMapgenDefinition</code>](#forestbiomemapgendefinition) — self

<!-- ccb-lua-function:ForestBiomeMapgenDefinition.item_group_chance -->
#### `ForestBiomeMapgenDefinition:item_group_chance(value)` {#forestbiomemapgendefinition-item_group_chance}

Perform the item group chance operation on `ForestBiomeMapgenDefinition`.

- **Parameters**
    - `value` (<code>integer</code>) — Value for value.
- **Returns**
    - [<code>ForestBiomeMapgenDefinition</code>](#forestbiomemapgendefinition) — self

<!-- ccb-lua-function:ForestBiomeMapgenDefinition.item_spawn_iterations -->
#### `ForestBiomeMapgenDefinition:item_spawn_iterations(value)` {#forestbiomemapgendefinition-item_spawn_iterations}

Perform the item spawn iterations operation on `ForestBiomeMapgenDefinition`.

- **Parameters**
    - `value` (<code>integer</code>) — Value for value.
- **Returns**
    - [<code>ForestBiomeMapgenDefinition</code>](#forestbiomemapgendefinition) — self

<!-- ccb-lua-function:ForestBiomeMapgenDefinition.sparseness_adjacency_factor -->
#### `ForestBiomeMapgenDefinition:sparseness_adjacency_factor(value)` {#forestbiomemapgendefinition-sparseness_adjacency_factor}

Perform the sparseness adjacency factor operation on `ForestBiomeMapgenDefinition`.

- **Parameters**
    - `value` (<code>integer</code>) — Value for value.
- **Returns**
    - [<code>ForestBiomeMapgenDefinition</code>](#forestbiomemapgendefinition) — self

<!-- ccb-lua-function:ForestBiomeMapgenDefinition.terrain -->
#### `ForestBiomeMapgenDefinition:terrain(value)` {#forestbiomemapgendefinition-terrain}

Perform the terrain operation on `ForestBiomeMapgenDefinition`.

- **Parameters**
    - `value` (<code>string</code>) — Value for value.
- **Returns**
    - [<code>ForestBiomeMapgenDefinition</code>](#forestbiomemapgendefinition) — self

<!-- ccb-lua-function:ForestBiomeMapgenDefinition.terrain_furniture -->
#### `ForestBiomeMapgenDefinition:terrain_furniture(ter_id, chance, furniture_table)` {#forestbiomemapgendefinition-terrain_furniture}

Perform the terrain furniture operation on `ForestBiomeMapgenDefinition`.

- **Parameters**
    - `ter_id` (<code>string|table&lt;string, {chance: integer, furniture: PlatformWeightedEntry[]}&gt;</code>) — Value for ter id.
    - `chance` (<code>integer</code>, optional) — Value for chance.
    - `furniture_table` (<code>PlatformWeightedEntry[]</code>, optional) — Value for furniture table.
- **Returns**
    - [<code>ForestBiomeMapgenDefinition</code>](#forestbiomemapgendefinition) — self

<!-- ccb-lua-function:ForestBiomeMapgenDefinition.terrains -->
#### `ForestBiomeMapgenDefinition:terrains(table)` {#forestbiomemapgendefinition-terrains}

Perform the terrains operation on `ForestBiomeMapgenDefinition`.

- **Parameters**
    - `table` (<code>string[]</code>) — Value for table.
- **Returns**
    - [<code>ForestBiomeMapgenDefinition</code>](#forestbiomemapgendefinition) — self

### `FurnitureDefinition` {#furnituredefinition}

<!-- ccb-lua-class:FurnitureDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:4649</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4649)

Data structure for furniture definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |

**Functions & Methods (2):**

<!-- ccb-lua-function:FurnitureDefinition.flag -->
#### `FurnitureDefinition:flag(flag_id)` {#furnituredefinition-flag}

Perform the flag operation on `FurnitureDefinition`.

- **Parameters**
    - `flag_id` (<code>string</code>) — Native furniture flag id.
- **Returns**
    - [<code>FurnitureDefinition</code>](#furnituredefinition) — self

<!-- ccb-lua-function:FurnitureDefinition.on_examine -->
#### `FurnitureDefinition:on_examine(handler_id)` {#furnituredefinition-on_examine}

Perform the on examine operation on `FurnitureDefinition`.

- **Parameters**
    - `handler_id` (<code>string</code>) — Value for handler id.
- **Returns**
    - [<code>FurnitureDefinition</code>](#furnituredefinition) — self

### `GateDefinition` {#gatedefinition}

<!-- ccb-lua-class:GateDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:4710</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4710)

Data structure for gate definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |

**Functions & Methods (1):**

<!-- ccb-lua-function:GateDefinition.wall -->
#### `GateDefinition:wall(terrain_id)` {#gatedefinition-wall}

Perform the wall operation on `GateDefinition`.

- **Parameters**
    - `terrain_id` (<code>string</code>) — Terrain id usable as a gate wall section.
- **Returns**
    - [<code>GateDefinition</code>](#gatedefinition) — self

### `HarvestDefinition` {#harvestdefinition}

<!-- ccb-lua-class:HarvestDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:2396</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2396)

Data structure for harvest definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |

**Functions & Methods (3):**

<!-- ccb-lua-function:HarvestDefinition.drop -->
#### `HarvestDefinition:drop(options)` {#harvestdefinition-drop}

Perform the drop operation on `HarvestDefinition`.

- **Parameters**
    - `options` ([<code>HarvestDropOptions</code>](class-index.md#harvestdropoptions)) — Value for options.
- **Returns**
    - [<code>HarvestDefinition</code>](#harvestdefinition) — self

<!-- ccb-lua-function:HarvestDefinition.item_fault -->
#### `HarvestDefinition:item_fault(output, fault_id)` {#harvestdefinition-item_fault}

Perform the item fault operation on `HarvestDefinition`.

- **Parameters**
    - `output` (<code>string</code>) — Output id staged earlier on this harvest definition.
    - `fault_id` (<code>string</code>) — Existing native item-fault id.
- **Returns**
    - [<code>HarvestDefinition</code>](#harvestdefinition) — self

<!-- ccb-lua-function:HarvestDefinition.item_flag -->
#### `HarvestDefinition:item_flag(output, flag_id)` {#harvestdefinition-item_flag}

Perform the item flag operation on `HarvestDefinition`.

- **Parameters**
    - `output` (<code>string</code>) — Output id staged earlier on this harvest definition.
    - `flag_id` (<code>string</code>) — Existing or same-transaction native item flag id.
- **Returns**
    - [<code>HarvestDefinition</code>](#harvestdefinition) — self

### `HarvestDropTypeDefinition` {#harvestdroptypedefinition}

<!-- ccb-lua-class:HarvestDropTypeDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:2372</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2372)

Data structure for harvest drop type definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |

**Functions & Methods (1):**

<!-- ccb-lua-function:HarvestDropTypeDefinition.skill -->
#### `HarvestDropTypeDefinition:skill(skill_id)` {#harvestdroptypedefinition-skill}

Perform the skill operation on `HarvestDropTypeDefinition`.

- **Parameters**
    - `skill_id` (<code>string</code>) — Native skill used by harvest rolls; the implicit default is `survival` when none are added.
- **Returns**
    - [<code>HarvestDropTypeDefinition</code>](#harvestdroptypedefinition) — self

### `HelpTopicDefinition` {#helptopicdefinition}

<!-- ccb-lua-class:HelpTopicDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:4163</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4163)

Data structure for help topic definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |

**Functions & Methods (1):**

<!-- ccb-lua-function:HelpTopicDefinition.paragraph -->
#### `HelpTopicDefinition:paragraph(text)` {#helptopicdefinition-paragraph}

Perform the paragraph operation on `HelpTopicDefinition`.

- **Parameters**
    - `text` (<code>string|LocalizedText</code>) — Player-facing paragraph; native help tokens remain available and plural text is rejected.
- **Returns**
    - [<code>HelpTopicDefinition</code>](#helptopicdefinition) — self

### `ItemCategoryDefinition` {#itemcategorydefinition}

<!-- ccb-lua-class:ItemCategoryDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:6396</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6396)

Data structure for item category definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |

**Functions & Methods (1):**

<!-- ccb-lua-function:ItemCategoryDefinition.priority_zone -->
#### `ItemCategoryDefinition:priority_zone(zone_id, flags, filthy)` {#itemcategorydefinition-priority_zone}

Perform the priority zone operation on `ItemCategoryDefinition`.

- **Parameters**
    - `zone_id` (<code>string</code>) — Value for zone id.
    - `flags` (<code>string[]</code>) — Dense list of item flags; may be empty when `filthy` is true.
    - `filthy` (<code>boolean</code>, optional) — Whether the rule matches filthy items.
- **Returns**
    - [<code>ItemCategoryDefinition</code>](#itemcategorydefinition) — self

### `ItemGroupDefinition` {#itemgroupdefinition}

<!-- ccb-lua-class:ItemGroupDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:2812</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2812)

Data structure for item group definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |

**Functions & Methods (3):**

<!-- ccb-lua-function:ItemGroupDefinition.entry -->
#### `ItemGroupDefinition:entry(options)` {#itemgroupdefinition-entry}

Perform the entry operation on `ItemGroupDefinition`.

- **Parameters**
    - `options` ([<code>ItemGroupEntryOptions</code>](class-index.md#itemgroupentryoptions)) — Value for options.
- **Returns**
    - [<code>ItemGroupDefinition</code>](#itemgroupdefinition) — self

<!-- ccb-lua-function:ItemGroupDefinition.group -->
#### `ItemGroupDefinition:group(group_id, probability)` {#itemgroupdefinition-group}

Perform the group operation on `ItemGroupDefinition`.

- **Parameters**
    - `group_id` (<code>string</code>) — Existing or same-transaction ItemGroup id.
    - `probability` (<code>integer</code>, optional) — Positive distribution weight or collection percentage.
- **Returns**
    - [<code>ItemGroupDefinition</code>](#itemgroupdefinition) — self

<!-- ccb-lua-function:ItemGroupDefinition.item -->
#### `ItemGroupDefinition:item(item_id, probability, variant)` {#itemgroupdefinition-item}

Perform the item operation on `ItemGroupDefinition`.

- **Parameters**
    - `item_id` (<code>string</code>) — Existing or same-transaction Item id.
    - `probability` (<code>integer</code>, optional) — Positive distribution weight or collection percentage.
    - `variant` (<code>string</code>, optional) — Native item variant id.
- **Returns**
    - [<code>ItemGroupDefinition</code>](#itemgroupdefinition) — self

### `JsonFlagDefinition` {#jsonflagdefinition}

<!-- ccb-lua-class:JsonFlagDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:6248</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6248)

Data structure for json flag definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |

**Functions & Methods (1):**

<!-- ccb-lua-function:JsonFlagDefinition.conflicts_with -->
#### `JsonFlagDefinition:conflicts_with(flag_id)` {#jsonflagdefinition-conflicts_with}

Perform the conflicts with operation on `JsonFlagDefinition`.

- **Parameters**
    - `flag_id` (<code>string</code>) — Value for flag id.
- **Returns**
    - [<code>JsonFlagDefinition</code>](#jsonflagdefinition) — self

### `MagicTypeDefinition` {#magictypedefinition}

<!-- ccb-lua-class:MagicTypeDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:4983</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4983)

Data structure for magic type definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |

**Functions & Methods (7):**

<!-- ccb-lua-function:MagicTypeDefinition.cannot_cast_when -->
#### `MagicTypeDefinition:cannot_cast_when(flag_id)` {#magictypedefinition-cannot_cast_when}

Perform the cannot cast when operation on `MagicTypeDefinition`.

- **Parameters**
    - `flag_id` (<code>string</code>) — Character flag that prevents casting spells of this type.
- **Returns**
    - [<code>MagicTypeDefinition</code>](#magictypedefinition) — self

<!-- ccb-lua-function:MagicTypeDefinition.casting_experience -->
#### `MagicTypeDefinition:casting_experience(handler_id)` {#magictypedefinition-casting_experience}

Perform the casting experience operation on `MagicTypeDefinition`.

- **Parameters**
    - `handler_id` (<code>string</code>) — Named handler returning non-negative casting experience from `{ magic_type_id, spell_id, phase, input, caster }`.
- **Returns**
    - [<code>MagicTypeDefinition</code>](#magictypedefinition) — self

<!-- ccb-lua-function:MagicTypeDefinition.failure_chance -->
#### `MagicTypeDefinition:failure_chance(handler_id)` {#magictypedefinition-failure_chance}

Perform the failure chance operation on `MagicTypeDefinition`.

- **Parameters**
    - `handler_id` (<code>string</code>) — Named handler returning a failure chance from zero through one from `{ magic_type_id, spell_id, phase, input, caster }`.
- **Returns**
    - [<code>MagicTypeDefinition</code>](#magictypedefinition) — self

<!-- ccb-lua-function:MagicTypeDefinition.failure_cost -->
#### `MagicTypeDefinition:failure_cost(handler_id)` {#magictypedefinition-failure_cost}

Perform the failure cost operation on `MagicTypeDefinition`.

- **Parameters**
    - `handler_id` (<code>string</code>) — Named handler returning a non-negative failed-cast cost fraction from `{ magic_type_id, spell_id, phase, input, caster }`.
- **Returns**
    - [<code>MagicTypeDefinition</code>](#magictypedefinition) — self

<!-- ccb-lua-function:MagicTypeDefinition.failure_experience -->
#### `MagicTypeDefinition:failure_experience(handler_id)` {#magictypedefinition-failure_experience}

Perform the failure experience operation on `MagicTypeDefinition`.

- **Parameters**
    - `handler_id` (<code>string</code>) — Named handler returning a non-negative failed-cast experience fraction from `{ magic_type_id, spell_id, phase, input, caster }`.
- **Returns**
    - [<code>MagicTypeDefinition</code>](#magictypedefinition) — self

<!-- ccb-lua-function:MagicTypeDefinition.on_failure -->
#### `MagicTypeDefinition:on_failure(handler_id)` {#magictypedefinition-on_failure}

Perform the on failure operation on `MagicTypeDefinition`.

- **Parameters**
    - `handler_id` (<code>string</code>) — Named side-effect handler receiving `{ magic_type_id, spell_id, caster }` after a cast fails.
- **Returns**
    - [<code>MagicTypeDefinition</code>](#magictypedefinition) — self

<!-- ccb-lua-function:MagicTypeDefinition.progression -->
#### `MagicTypeDefinition:progression(level_for_experience_handler, experience_for_level_handler)` {#magictypedefinition-progression}

Perform the progression operation on `MagicTypeDefinition`.

- **Parameters**
    - `level_for_experience_handler` (<code>string</code>) — Named handler receiving `{ magic_type_id, spell_id, phase, input, experience, caster }` and returning a non-negative level.
    - `experience_for_level_handler` (<code>string</code>) — Named handler receiving `{ magic_type_id, spell_id, phase, input, level, caster }` and returning non-negative required experience.
- **Returns**
    - [<code>MagicTypeDefinition</code>](#magictypedefinition) — self

### `MapExtraCollectionDefinition` {#mapextracollectiondefinition}

<!-- ccb-lua-class:MapExtraCollectionDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:3604</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3604)

Data structure for map extra collection definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |

**Functions & Methods (1):**

<!-- ccb-lua-function:MapExtraCollectionDefinition.extra -->
#### `MapExtraCollectionDefinition:extra(map_extra_id, weight)` {#mapextracollectiondefinition-extra}

Perform the extra operation on `MapExtraCollectionDefinition`.

- **Parameters**
    - `map_extra_id` (<code>string</code>) — Native map-extra id.
    - `weight` (<code>integer</code>) — Positive selection weight.
- **Returns**
    - [<code>MapExtraCollectionDefinition</code>](#mapextracollectiondefinition) — self

### `MapExtraDefinition` {#mapextradefinition}

<!-- ccb-lua-class:MapExtraDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:4841</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4841)

Data structure for map extra definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |

**Functions & Methods (1):**

<!-- ccb-lua-function:MapExtraDefinition.flag -->
#### `MapExtraDefinition:flag(flag_id)` {#mapextradefinition-flag}

Perform the flag operation on `MapExtraDefinition`.

- **Parameters**
    - `flag_id` (<code>string</code>) — Native map-extra flag id.
- **Returns**
    - [<code>MapExtraDefinition</code>](#mapextradefinition) — self

### `MartialArtDefinition` {#martialartdefinition}

<!-- ccb-lua-class:MartialArtDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:4475</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4475)

Data structure for martial art definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |

**Functions & Methods (5):**

<!-- ccb-lua-function:MartialArtDefinition.autolearn -->
#### `MartialArtDefinition:autolearn(skill_id, level)` {#martialartdefinition-autolearn}

Perform the autolearn operation on `MartialArtDefinition`.

- **Parameters**
    - `skill_id` (<code>string</code>) — Native skill id.
    - `level` (<code>integer</code>) — Non-negative skill level at which the style is auto-learned.
- **Returns**
    - [<code>MartialArtDefinition</code>](#martialartdefinition) — self

<!-- ccb-lua-function:MartialArtDefinition.on -->
#### `MartialArtDefinition:on(phase, handler_id)` {#martialartdefinition-on}

Perform the on operation on `MartialArtDefinition`.

- **Parameters**
    - `phase` (<code>CcbMartialArtPhase</code>) — Value for phase.
    - `handler_id` (<code>string</code>) — Named handler receiving CcbMartialArtPhaseContext.
- **Returns**
    - [<code>MartialArtDefinition</code>](#martialartdefinition) — self

<!-- ccb-lua-function:MartialArtDefinition.technique -->
#### `MartialArtDefinition:technique(technique_id)` {#martialartdefinition-technique}

Perform the technique operation on `MartialArtDefinition`.

- **Parameters**
    - `technique_id` (<code>string</code>) — Native technique id available to the style.
- **Returns**
    - [<code>MartialArtDefinition</code>](#martialartdefinition) — self

<!-- ccb-lua-function:MartialArtDefinition.weapon -->
#### `MartialArtDefinition:weapon(item_id)` {#martialartdefinition-weapon}

Perform the weapon operation on `MartialArtDefinition`.

- **Parameters**
    - `item_id` (<code>string</code>) — Native item id usable as a style weapon.
- **Returns**
    - [<code>MartialArtDefinition</code>](#martialartdefinition) — self

<!-- ccb-lua-function:MartialArtDefinition.weapon_category -->
#### `MartialArtDefinition:weapon_category(category_id)` {#martialartdefinition-weapon_category}

Perform the weapon category operation on `MartialArtDefinition`.

- **Parameters**
    - `category_id` (<code>string</code>) — Native weapon-category id usable with the style.
- **Returns**
    - [<code>MartialArtDefinition</code>](#martialartdefinition) — self

### `MaterialDefinition` {#materialdefinition}

<!-- ccb-lua-class:MaterialDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:6332</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6332)

Data structure for material definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |

**Functions & Methods (7):**

<!-- ccb-lua-function:MaterialDefinition.burn -->
#### `MaterialDefinition:burn(intensity, immune, volume_ml_per_turn, fuel, smoke, burned)` {#materialdefinition-burn}

Perform the burn operation on `MaterialDefinition`.

- **Parameters**
    - `intensity` (<code>integer</code>) — One-based fire intensity.
    - `immune` (<code>boolean</code>) — Value for immune.
    - `volume_ml_per_turn` (<code>integer</code>) — Value for volume ml per turn.
    - `fuel` (<code>number</code>) — Value for fuel.
    - `smoke` (<code>number</code>) — Value for smoke.
    - `burned` (<code>number</code>) — Value for burned.
- **Returns**
    - [<code>MaterialDefinition</code>](#materialdefinition) — self

<!-- ccb-lua-function:MaterialDefinition.burn_product -->
#### `MaterialDefinition:burn_product(item_id, efficiency)` {#materialdefinition-burn_product}

Perform the burn product operation on `MaterialDefinition`.

- **Parameters**
    - `item_id` (<code>string</code>) — Value for item id.
    - `efficiency` (<code>number</code>) — Value for efficiency.
- **Returns**
    - [<code>MaterialDefinition</code>](#materialdefinition) — self

<!-- ccb-lua-function:MaterialDefinition.damage_adjective -->
#### `MaterialDefinition:damage_adjective(level, text)` {#materialdefinition-damage_adjective}

Perform the damage adjective operation on `MaterialDefinition`.

- **Parameters**
    - `level` (<code>integer</code>) — One-based damage adjective level.
    - `text` (<code>string|LocalizedText</code>) — Damage adjective; plural text is rejected.
- **Returns**
    - [<code>MaterialDefinition</code>](#materialdefinition) — self

<!-- ccb-lua-function:MaterialDefinition.fuel -->
#### `MaterialDefinition:fuel(energy_kilojoules, pump_terrain, perpetual)` {#materialdefinition-fuel}

Perform the fuel operation on `MaterialDefinition`.

- **Parameters**
    - `energy_kilojoules` (<code>integer</code>) — Value for energy kilojoules.
    - `pump_terrain` (<code>string</code>, optional) — Value for pump terrain.
    - `perpetual` (<code>boolean</code>, optional) — Value for perpetual.
- **Returns**
    - [<code>MaterialDefinition</code>](#materialdefinition) — self

<!-- ccb-lua-function:MaterialDefinition.fuel_explosion -->
#### `MaterialDefinition:fuel_explosion(chance_hot, chance_cold, factor, fiery, size_factor)` {#materialdefinition-fuel_explosion}

Perform the fuel explosion operation on `MaterialDefinition`.

- **Parameters**
    - `chance_hot` (<code>integer</code>) — Value for chance hot.
    - `chance_cold` (<code>integer</code>) — Value for chance cold.
    - `factor` (<code>number</code>) — Value for factor.
    - `fiery` (<code>boolean</code>) — Value for fiery.
    - `size_factor` (<code>number</code>) — Value for size factor.
- **Returns**
    - [<code>MaterialDefinition</code>](#materialdefinition) — self

<!-- ccb-lua-function:MaterialDefinition.resistance -->
#### `MaterialDefinition:resistance(damage_type_id, amount)` {#materialdefinition-resistance}

Perform the resistance operation on `MaterialDefinition`.

- **Parameters**
    - `damage_type_id` (<code>string</code>) — Value for damage type id.
    - `amount` (<code>number</code>) — Value for amount.
- **Returns**
    - [<code>MaterialDefinition</code>](#materialdefinition) — self

<!-- ccb-lua-function:MaterialDefinition.vitamin -->
#### `MaterialDefinition:vitamin(vitamin_id, amount)` {#materialdefinition-vitamin}

Perform the vitamin operation on `MaterialDefinition`.

- **Parameters**
    - `vitamin_id` (<code>string</code>) — Value for vitamin id.
    - `amount` (<code>number</code>) — Value for amount.
- **Returns**
    - [<code>MaterialDefinition</code>](#materialdefinition) — self

### `MissionDefinition` {#missiondefinition}

<!-- ccb-lua-class:MissionDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:6971</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6971)

Data structure for mission definition.

**Fields (7):**

| Field | Type | Description |
| --- | --- | --- |
| <code>complete_when</code> | <code>any</code> | Configuration field for complete when. |
| <code>deadline</code> | <code>any</code> | Configuration field for deadline. |
| <code>dialogue</code> | <code>any</code> | Configuration field for dialogue. |
| <code>dynamic_deadline</code> | <code>any</code> | Configuration field for dynamic deadline. |
| <code>id</code> | <code>any</code> | Configuration field for id. |
| <code>origin</code> | <code>any</code> | Configuration field for origin. |
| <code>place_when</code> | <code>any</code> | Configuration field for place when. |

**Functions & Methods (4):**

<!-- ccb-lua-function:MissionDefinition.fail_with -->
#### `MissionDefinition:fail_with(handler_id)` {#missiondefinition-fail_with}

Perform the fail with operation on `MissionDefinition`.

- **Parameters**
    - `handler_id` (<code>string</code>) — Registered handler receiving MissionPhasePayload when the mission fails.
- **Returns**
    - [<code>MissionDefinition</code>](#missiondefinition) — self

<!-- ccb-lua-function:MissionDefinition.finish_with -->
#### `MissionDefinition:finish_with(handler_id)` {#missiondefinition-finish_with}

Perform the finish with operation on `MissionDefinition`.

- **Parameters**
    - `handler_id` (<code>string</code>) — Registered handler receiving MissionPhasePayload when the mission succeeds.
- **Returns**
    - [<code>MissionDefinition</code>](#missiondefinition) — self

<!-- ccb-lua-function:MissionDefinition.reward -->
#### `MissionDefinition:reward(value, item, quantity_variable)` {#missiondefinition-reward}

Declare reward metadata for the mission UI and queries. The completion handler grants the item.

- **Parameters**
    - `value` (<code>number</code>) — Quantity, or the default quantity when the variable is absent.
    - `item` (<code>string</code>) — Native reward item id.
    - `quantity_variable` (<code>string</code>, optional) — Exact world variable key used as the reward count.
- **Returns**
    - [<code>MissionDefinition</code>](#missiondefinition) — self

<!-- ccb-lua-function:MissionDefinition.start_with -->
#### `MissionDefinition:start_with(handler_id)` {#missiondefinition-start_with}

Perform the start with operation on `MissionDefinition`.

- **Parameters**
    - `handler_id` (<code>string</code>) — Registered handler receiving MissionPhasePayload when the mission starts.
- **Returns**
    - [<code>MissionDefinition</code>](#missiondefinition) — self

### `MonsterAttackDefinition` {#monsterattackdefinition}

<!-- ccb-lua-class:MonsterAttackDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:2493</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2493)

Data structure for monster attack definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |

**Functions & Methods (3):**

<!-- ccb-lua-function:MonsterAttackDefinition.melee -->
#### `MonsterAttackDefinition:melee(options)` {#monsterattackdefinition-melee}

Configure a native melee attack with engine targeting and damage resolution.

- **Parameters**
    - `options` ([<code>MonsterMeleeAttackOptions</code>](class-index.md#monstermeleeattackoptions)) — Value for options.
- **Returns**
    - [<code>MonsterAttackDefinition</code>](#monsterattackdefinition) — self

<!-- ccb-lua-function:MonsterAttackDefinition.on_hit -->
#### `MonsterAttackDefinition:on_hit(handler_id)` {#monsterattackdefinition-on_hit}

Register a named callback for a resolved native melee hit, including hits that dealt zero damage.

- **Parameters**
    - `handler_id` (<code>string</code>) — Handler receiving MonsterAttackResultPayload.
- **Returns**
    - [<code>MonsterAttackDefinition</code>](#monsterattackdefinition) — self

<!-- ccb-lua-function:MonsterAttackDefinition.policy -->
#### `MonsterAttackDefinition:policy(handler_id)` {#monsterattackdefinition-policy}

Perform the policy operation on `MonsterAttackDefinition`.

- **Parameters**
    - `handler_id` (<code>string</code>) — Named handler receiving MonsterAttackPolicyPayload and returning one boolean.
- **Returns**
    - [<code>MonsterAttackDefinition</code>](#monsterattackdefinition) — self

### `MonsterFactionDefinition` {#monsterfactiondefinition}

<!-- ccb-lua-class:MonsterFactionDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:3354</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3354)

Data structure for monster faction definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |

**Functions & Methods (1):**

<!-- ccb-lua-function:MonsterFactionDefinition.attitude -->
#### `MonsterFactionDefinition:attitude(kind, target)` {#monsterfactiondefinition-attitude}

Perform the attitude operation on `MonsterFactionDefinition`.

- **Parameters**
    - `kind` (<code>&#x27;by_mood&#x27;|&#x27;neutral&#x27;|&#x27;friendly&#x27;|&#x27;hate&#x27;</code>) — Direct relation kind.
    - `target` (<code>string</code>) — Native MonsterFaction id receiving the relation.
- **Returns**
    - [<code>MonsterFactionDefinition</code>](#monsterfactiondefinition) — self

### `MonsterGroupDefinition` {#monstergroupdefinition}

<!-- ccb-lua-class:MonsterGroupDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:2312</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2312)

Data structure for monster group definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |

**Functions & Methods (2):**

<!-- ccb-lua-function:MonsterGroupDefinition.group -->
#### `MonsterGroupDefinition:group(group_id, weight, cost_multiplier, pack_minimum, pack_maximum, options)` {#monstergroupdefinition-group}

Perform the group operation on `MonsterGroupDefinition`.

- **Parameters**
    - `group_id` (<code>string</code>) — Native monster-group id referenced by this entry.
    - `weight` (<code>integer</code>) — Non-negative spawn weight.
    - `cost_multiplier` (<code>integer</code>) — Non-negative spawn cost multiplier.
    - `pack_minimum` (<code>integer</code>) — Minimum pack size (0..pack_maximum).
    - `pack_maximum` (<code>integer</code>) — Maximum pack size.
    - `options` ([<code>MonsterGroupSpawnOptions</code>](class-index.md#monstergroupspawnoptions), optional) — Value for options.
- **Returns**
    - [<code>MonsterGroupDefinition</code>](#monstergroupdefinition) — self

<!-- ccb-lua-function:MonsterGroupDefinition.monster -->
#### `MonsterGroupDefinition:monster(monster_id, weight, cost_multiplier, pack_minimum, pack_maximum, options)` {#monstergroupdefinition-monster}

Perform the monster operation on `MonsterGroupDefinition`.

- **Parameters**
    - `monster_id` (<code>string</code>) — Native monster id for this entry.
    - `weight` (<code>integer</code>) — Non-negative spawn weight.
    - `cost_multiplier` (<code>integer</code>) — Non-negative spawn cost multiplier.
    - `pack_minimum` (<code>integer</code>) — Minimum pack size (0..pack_maximum).
    - `pack_maximum` (<code>integer</code>) — Maximum pack size.
    - `options` ([<code>MonsterGroupSpawnOptions</code>](class-index.md#monstergroupspawnoptions), optional) — Value for options.
- **Returns**
    - [<code>MonsterGroupDefinition</code>](#monstergroupdefinition) — self

### `MoodFaceDefinition` {#moodfacedefinition}

<!-- ccb-lua-class:MoodFaceDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:3426</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3426)

Data structure for mood face definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |

**Functions & Methods (1):**

<!-- ccb-lua-function:MoodFaceDefinition.value -->
#### `MoodFaceDefinition:value(score, face)` {#moodfacedefinition-value}

Perform the value operation on `MoodFaceDefinition`.

- **Parameters**
    - `score` (<code>integer</code>) — Morale threshold, within the native integer range.
    - `face` (<code>string</code>) — Player-facing face markup used at or above the threshold.
- **Returns**
    - [<code>MoodFaceDefinition</code>](#moodfacedefinition) — self

### `MovementModeDefinition` {#movementmodedefinition}

<!-- ccb-lua-class:MovementModeDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:5038</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5038)

Data structure for movement mode definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |

**Functions & Methods (1):**

<!-- ccb-lua-function:MovementModeDefinition.messages -->
#### `MovementModeDefinition:messages(steed, options)` {#movementmodedefinition-messages}

Perform the messages operation on `MovementModeDefinition`.

- **Parameters**
    - `steed` (<code>&#x27;none&#x27;|&#x27;animal&#x27;|&#x27;mech&#x27;</code>) — Value for steed.
    - `options` ([<code>MovementModeMessageOptions</code>](class-index.md#movementmodemessageoptions)) — Value for options.
- **Returns**
    - [<code>MovementModeDefinition</code>](#movementmodedefinition) — self

### `NestedRecipeCategoryDefinition` {#nestedrecipecategorydefinition}

<!-- ccb-lua-class:NestedRecipeCategoryDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:2089</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2089)

Data structure for nested recipe category definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |

**Functions & Methods (2):**

<!-- ccb-lua-function:NestedRecipeCategoryDefinition.recipe -->
#### `NestedRecipeCategoryDefinition:recipe(recipe_id, optional)` {#nestedrecipecategorydefinition-recipe}

Perform the recipe operation on `NestedRecipeCategoryDefinition`.

- **Parameters**
    - `recipe_id` (<code>string</code>) — Native, same-transaction recipe, or nested-category id.
    - `optional` (<code>boolean</code>, optional) — Allow the member to be absent after loading the active Mods. Defaults to false.
- **Returns**
    - [<code>NestedRecipeCategoryDefinition</code>](#nestedrecipecategorydefinition) — self

<!-- ccb-lua-function:NestedRecipeCategoryDefinition.requires_skill -->
#### `NestedRecipeCategoryDefinition:requires_skill(skill, level)` {#nestedrecipecategorydefinition-requires_skill}

Perform the requires skill operation on `NestedRecipeCategoryDefinition`.

- **Parameters**
    - `skill` (<code>string</code>) — Native skill id.
    - `level` (<code>integer</code>) — Minimum level used until a member supplies secondary requirements.
- **Returns**
    - [<code>NestedRecipeCategoryDefinition</code>](#nestedrecipecategorydefinition) — self

### `OmtPlaceholderDefinition` {#omtplaceholderdefinition}

<!-- ccb-lua-class:OmtPlaceholderDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:5748</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5748)

Data structure for omt placeholder definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |

**Functions & Methods (1):**

<!-- ccb-lua-function:OmtPlaceholderDefinition.grid -->
#### `OmtPlaceholderDefinition:grid(values)` {#omtplaceholderdefinition-grid}

Perform the grid operation on `OmtPlaceholderDefinition`.

- **Parameters**
    - `values` (<code>string[]</code>) — Exactly 24 strings of 24 binary cells (`0` or `1`).
- **Returns**
    - [<code>OmtPlaceholderDefinition</code>](#omtplaceholderdefinition) — self

### `OptionSliderDefinition` {#optionsliderdefinition}

<!-- ccb-lua-class:OptionSliderDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:5691</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5691)

Data structure for option slider definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |

**Functions & Methods (5):**

<!-- ccb-lua-function:OptionSliderDefinition.context -->
#### `OptionSliderDefinition:context(value)` {#optionsliderdefinition-context}

Perform the context operation on `OptionSliderDefinition`.

- **Parameters**
    - `value` (<code>string</code>) — Value for value.
- **Returns**
    - [<code>OptionSliderDefinition</code>](#optionsliderdefinition) — self

<!-- ccb-lua-function:OptionSliderDefinition.default_level -->
#### `OptionSliderDefinition:default_level(value)` {#optionsliderdefinition-default_level}

Perform the default level operation on `OptionSliderDefinition`.

- **Parameters**
    - `value` (<code>integer</code>) — Value for value.
- **Returns**
    - [<code>OptionSliderDefinition</code>](#optionsliderdefinition) — self

<!-- ccb-lua-function:OptionSliderDefinition.level -->
#### `OptionSliderDefinition:level(value)` {#optionsliderdefinition-level}

Perform the level operation on `OptionSliderDefinition`.

- **Parameters**
    - `value` ([<code>OptionSliderLevel</code>](class-index.md#optionsliderlevel)) — Adds or replaces the matching numeric level.
- **Returns**
    - [<code>OptionSliderDefinition</code>](#optionsliderdefinition) — self

<!-- ccb-lua-function:OptionSliderDefinition.levels -->
#### `OptionSliderDefinition:levels(values)` {#optionsliderdefinition-levels}

Perform the levels operation on `OptionSliderDefinition`.

- **Parameters**
    - `values` (<code>OptionSliderLevel[]</code>) — Value for values.
- **Returns**
    - [<code>OptionSliderDefinition</code>](#optionsliderdefinition) — self

<!-- ccb-lua-function:OptionSliderDefinition.name -->
#### `OptionSliderDefinition:name(value)` {#optionsliderdefinition-name}

Perform the name operation on `OptionSliderDefinition`.

- **Parameters**
    - `value` (<code>string</code>) — Value for value.
- **Returns**
    - [<code>OptionSliderDefinition</code>](#optionsliderdefinition) — self

### `OverlayOrderDefinition` {#overlayorderdefinition}

<!-- ccb-lua-class:OverlayOrderDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:4048</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4048)

Data structure for overlay order definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Always `global`; overlay ordering is an engine-wide singleton. |

**Functions & Methods (1):**

<!-- ccb-lua-function:OverlayOrderDefinition.mutation -->
#### `OverlayOrderDefinition:mutation(mutation_id, order)` {#overlayorderdefinition-mutation}

Perform the mutation operation on `OverlayOrderDefinition`.

- **Parameters**
    - `mutation_id` (<code>string</code>) — Stable mutation or overlay id.
    - `order` (<code>integer</code>) — Signed native display order; lower values render first.
- **Returns**
    - [<code>OverlayOrderDefinition</code>](#overlayorderdefinition) — self

### `OvermapConnectionDefinition` {#overmapconnectiondefinition}

<!-- ccb-lua-class:OvermapConnectionDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:2337</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2337)

Data structure for overmap connection definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |

**Functions & Methods (1):**

<!-- ccb-lua-function:OvermapConnectionDefinition.subtype -->
#### `OvermapConnectionDefinition:subtype(terrain, basic_cost, locations, orthogonal, perpendicular_crossing)` {#overmapconnectiondefinition-subtype}

Perform the subtype operation on `OvermapConnectionDefinition`.

- **Parameters**
    - `terrain` (<code>string</code>) — Native oter-type terrain id for this subtype.
    - `basic_cost` (<code>integer</code>) — Non-negative base pathing cost.
    - `locations` (<code>string[]</code>) — Dense array of overmap-location ids allowed for this subtype.
    - `orthogonal` (<code>boolean</code>) — Whether the subtype only connects orthogonally.
    - `perpendicular_crossing` (<code>boolean</code>) — Whether the subtype supports perpendicular crossings.
- **Returns**
    - [<code>OvermapConnectionDefinition</code>](#overmapconnectiondefinition) — self

### `OvermapLocationDefinition` {#overmaplocationdefinition}

<!-- ccb-lua-class:OvermapLocationDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:3577</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3577)

Data structure for overmap location definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |

**Functions & Methods (2):**

<!-- ccb-lua-function:OvermapLocationDefinition.terrain -->
#### `OvermapLocationDefinition:terrain(terrain_type_id)` {#overmaplocationdefinition-terrain}

Perform the terrain operation on `OvermapLocationDefinition`.

- **Parameters**
    - `terrain_type_id` (<code>string</code>) — Native overmap terrain-type id accepted by this location.
- **Returns**
    - [<code>OvermapLocationDefinition</code>](#overmaplocationdefinition) — self

<!-- ccb-lua-function:OvermapLocationDefinition.terrain_flag -->
#### `OvermapLocationDefinition:terrain_flag(flag)` {#overmaplocationdefinition-terrain_flag}

Perform the terrain flag operation on `OvermapLocationDefinition`.

- **Parameters**
    - `flag` (<code>string</code>) — Native overmap-terrain flag accepted by this location.
- **Returns**
    - [<code>OvermapLocationDefinition</code>](#overmaplocationdefinition) — self

### `OvermapVisionDefinition` {#overmapvisiondefinition}

<!-- ccb-lua-class:OvermapVisionDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:3561</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3561)

Data structure for overmap vision definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |

**Functions & Methods (2):**

<!-- ccb-lua-function:OvermapVisionDefinition.appearance -->
#### `OvermapVisionDefinition:appearance(options)` {#overmapvisiondefinition-appearance}

Perform the appearance operation on `OvermapVisionDefinition`.

- **Parameters**
    - `options` ([<code>OvermapVisionAppearanceOptions</code>](class-index.md#overmapvisionappearanceoptions)) — Value for options.
- **Returns**
    - [<code>OvermapVisionDefinition</code>](#overmapvisiondefinition) — self

<!-- ccb-lua-function:OvermapVisionDefinition.blend_adjacent -->
#### `OvermapVisionDefinition:blend_adjacent()` {#overmapvisiondefinition-blend_adjacent}

Perform the blend adjacent operation on `OvermapVisionDefinition`.

- **Parameters**
    - None
- **Returns**
    - [<code>OvermapVisionDefinition</code>](#overmapvisiondefinition) — self

### `PlaylistDefinition` {#playlistdefinition}

<!-- ccb-lua-class:PlaylistDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:4204</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4204)

Data structure for playlist definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |

**Functions & Methods (1):**

<!-- ccb-lua-function:PlaylistDefinition.track -->
#### `PlaylistDefinition:track(relative_file, volume)` {#playlistdefinition-track}

Perform the track operation on `PlaylistDefinition`.

- **Parameters**
    - `relative_file` (<code>string</code>) — Track path relative to the active soundpack; absolute and parent-traversing paths are rejected.
    - `volume` (<code>integer</code>, optional) — Native volume from 0 through 128; defaults to 100.
- **Returns**
    - [<code>PlaylistDefinition</code>](#playlistdefinition) — self

### `ProfessionGroupDefinition` {#professiongroupdefinition}

<!-- ccb-lua-class:ProfessionGroupDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:3592</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3592)

Data structure for profession group definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |

**Functions & Methods (1):**

<!-- ccb-lua-function:ProfessionGroupDefinition.profession -->
#### `ProfessionGroupDefinition:profession(profession_id)` {#professiongroupdefinition-profession}

Perform the profession operation on `ProfessionGroupDefinition`.

- **Parameters**
    - `profession_id` (<code>string</code>) — Native profession id included once in this group.
- **Returns**
    - [<code>ProfessionGroupDefinition</code>](#professiongroupdefinition) — self

### `ProficiencyDefinition` {#proficiencydefinition}

<!-- ccb-lua-class:ProficiencyDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:6444</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6444)

Data structure for proficiency definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |

**Functions & Methods (2):**

<!-- ccb-lua-function:ProficiencyDefinition.bonus -->
#### `ProficiencyDefinition:bonus(category, attribute, value)` {#proficiencydefinition-bonus}

Perform the bonus operation on `ProficiencyDefinition`.

- **Parameters**
    - `category` (<code>string</code>) — Native bonus category.
    - `attribute` (<code>&#x27;strength&#x27;|&#x27;dexterity&#x27;|&#x27;intelligence&#x27;|&#x27;perception&#x27;|&#x27;stamina&#x27;</code>) — Value for attribute.
    - `value` (<code>number</code>) — Value for value.
- **Returns**
    - [<code>ProficiencyDefinition</code>](#proficiencydefinition) — self

<!-- ccb-lua-function:ProficiencyDefinition.requires -->
#### `ProficiencyDefinition:requires(proficiency_id)` {#proficiencydefinition-requires}

Perform the requires operation on `ProficiencyDefinition`.

- **Parameters**
    - `proficiency_id` (<code>string</code>) — Value for proficiency id.
- **Returns**
    - [<code>ProficiencyDefinition</code>](#proficiencydefinition) — self

### `RecipeCategoryDefinition` {#recipecategorydefinition}

<!-- ccb-lua-class:RecipeCategoryDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:6413</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6413)

Data structure for recipe category definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |

**Functions & Methods (1):**

<!-- ccb-lua-function:RecipeCategoryDefinition.subcategory -->
#### `RecipeCategoryDefinition:subcategory(id)` {#recipecategorydefinition-subcategory}

Perform the subcategory operation on `RecipeCategoryDefinition`.

- **Parameters**
    - `id` (<code>string</code>) — `CSC_ALL` or a subcategory id matching this category.
- **Returns**
    - [<code>RecipeCategoryDefinition</code>](#recipecategorydefinition) — self

### `RecipeGroupDefinition` {#recipegroupdefinition}

<!-- ccb-lua-class:RecipeGroupDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:2161</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2161)

Data structure for recipe group definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |

**Functions & Methods (3):**

<!-- ccb-lua-function:RecipeGroupDefinition.recipe -->
#### `RecipeGroupDefinition:recipe(recipe_id, description)` {#recipegroupdefinition-recipe}

Perform the recipe operation on `RecipeGroupDefinition`.

- **Parameters**
    - `recipe_id` (<code>string</code>) — Value for recipe id.
    - `description` (<code>string|LocalizedText</code>) — Player-facing action description; plural text is rejected.
- **Returns**
    - [<code>RecipeGroupDefinition</code>](#recipegroupdefinition) — self

<!-- ccb-lua-function:RecipeGroupDefinition.terrain -->
#### `RecipeGroupDefinition:terrain(recipe_id, overmap_terrain, match_type)` {#recipegroupdefinition-terrain}

Perform the terrain operation on `RecipeGroupDefinition`.

- **Parameters**
    - `recipe_id` (<code>string</code>) — Recipe entry added earlier to this group.
    - `overmap_terrain` (<code>string</code>) — Overmap terrain matcher or `ANY`.
    - `match_type` (<code>&#x27;EXACT&#x27;|&#x27;TYPE&#x27;|&#x27;SUBTYPE&#x27;|&#x27;PREFIX&#x27;|&#x27;CONTAINS&#x27;</code>) — Value for match type.
- **Returns**
    - [<code>RecipeGroupDefinition</code>](#recipegroupdefinition) — self

<!-- ccb-lua-function:RecipeGroupDefinition.terrain_parameter -->
#### `RecipeGroupDefinition:terrain_parameter(recipe_id, parameter, values)` {#recipegroupdefinition-terrain_parameter}

Perform the terrain parameter operation on `RecipeGroupDefinition`.

- **Parameters**
    - `recipe_id` (<code>string</code>) — Recipe whose most recently added terrain receives the parameter.
    - `parameter` (<code>string</code>) — Mapgen parameter name.
    - `values` (<code>string[]</code>) — Dense accepted-value list.
- **Returns**
    - [<code>RecipeGroupDefinition</code>](#recipegroupdefinition) — self

### `RegionSettingsCityDefinition` {#regionsettingscitydefinition}

<!-- ccb-lua-class:RegionSettingsCityDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:5968</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5968)

Data structure for region settings city definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |

**Functions & Methods (17):**

<!-- ccb-lua-function:RegionSettingsCityDefinition.add_house -->
#### `RegionSettingsCityDefinition:add_house(special_id, weight)` {#regionsettingscitydefinition-add_house}

Perform the add house operation on `RegionSettingsCityDefinition`.

- **Parameters**
    - `special_id` (<code>string</code>) — Value for special id.
    - `weight` (<code>integer</code>) — Value for weight.
- **Returns**
    - [<code>RegionSettingsCityDefinition</code>](#regionsettingscitydefinition) — self

<!-- ccb-lua-function:RegionSettingsCityDefinition.add_park -->
#### `RegionSettingsCityDefinition:add_park(special_id, weight)` {#regionsettingscitydefinition-add_park}

Perform the add park operation on `RegionSettingsCityDefinition`.

- **Parameters**
    - `special_id` (<code>string</code>) — Value for special id.
    - `weight` (<code>integer</code>) — Value for weight.
- **Returns**
    - [<code>RegionSettingsCityDefinition</code>](#regionsettingscitydefinition) — self

<!-- ccb-lua-function:RegionSettingsCityDefinition.add_shop -->
#### `RegionSettingsCityDefinition:add_shop(special_id, weight)` {#regionsettingscitydefinition-add_shop}

Perform the add shop operation on `RegionSettingsCityDefinition`.

- **Parameters**
    - `special_id` (<code>string</code>) — Value for special id.
    - `weight` (<code>integer</code>) — Value for weight.
- **Returns**
    - [<code>RegionSettingsCityDefinition</code>](#regionsettingscitydefinition) — self

<!-- ccb-lua-function:RegionSettingsCityDefinition.city_size -->
#### `RegionSettingsCityDefinition:city_size(value)` {#regionsettingscitydefinition-city_size}

Perform the city size operation on `RegionSettingsCityDefinition`.

- **Parameters**
    - `value` (<code>integer</code>) — Value for value.
- **Returns**
    - [<code>RegionSettingsCityDefinition</code>](#regionsettingscitydefinition) — self

<!-- ccb-lua-function:RegionSettingsCityDefinition.city_spacing -->
#### `RegionSettingsCityDefinition:city_spacing(value)` {#regionsettingscitydefinition-city_spacing}

Perform the city spacing operation on `RegionSettingsCityDefinition`.

- **Parameters**
    - `value` (<code>integer</code>) — Value for value.
- **Returns**
    - [<code>RegionSettingsCityDefinition</code>](#regionsettingscitydefinition) — self

<!-- ccb-lua-function:RegionSettingsCityDefinition.house -->
#### `RegionSettingsCityDefinition:house(special_id, weight)` {#regionsettingscitydefinition-house}

Perform the house operation on `RegionSettingsCityDefinition`.

- **Parameters**
    - `special_id` (<code>string</code>) — Value for special id.
    - `weight` (<code>integer</code>) — Value for weight.
- **Returns**
    - [<code>RegionSettingsCityDefinition</code>](#regionsettingscitydefinition) — self

<!-- ccb-lua-function:RegionSettingsCityDefinition.houses -->
#### `RegionSettingsCityDefinition:houses(table)` {#regionsettingscitydefinition-houses}

Perform the houses operation on `RegionSettingsCityDefinition`.

- **Parameters**
    - `table` (<code>PlatformWeightedEntry[]</code>) — Value for table.
- **Returns**
    - [<code>RegionSettingsCityDefinition</code>](#regionsettingscitydefinition) — self

<!-- ccb-lua-function:RegionSettingsCityDefinition.is_megacity -->
#### `RegionSettingsCityDefinition:is_megacity(value)` {#regionsettingscitydefinition-is_megacity}

Perform the is megacity operation on `RegionSettingsCityDefinition`.

- **Parameters**
    - `value` (<code>boolean</code>) — Value for value.
- **Returns**
    - [<code>RegionSettingsCityDefinition</code>](#regionsettingscitydefinition) — self

<!-- ccb-lua-function:RegionSettingsCityDefinition.name_snippet -->
#### `RegionSettingsCityDefinition:name_snippet(value)` {#regionsettingscitydefinition-name_snippet}

Perform the name snippet operation on `RegionSettingsCityDefinition`.

- **Parameters**
    - `value` (<code>string</code>) — Value for value.
- **Returns**
    - [<code>RegionSettingsCityDefinition</code>](#regionsettingscitydefinition) — self

<!-- ccb-lua-function:RegionSettingsCityDefinition.park -->
#### `RegionSettingsCityDefinition:park(special_id, weight)` {#regionsettingscitydefinition-park}

Perform the park operation on `RegionSettingsCityDefinition`.

- **Parameters**
    - `special_id` (<code>string</code>) — Value for special id.
    - `weight` (<code>integer</code>) — Value for weight.
- **Returns**
    - [<code>RegionSettingsCityDefinition</code>](#regionsettingscitydefinition) — self

<!-- ccb-lua-function:RegionSettingsCityDefinition.park_radius -->
#### `RegionSettingsCityDefinition:park_radius(value)` {#regionsettingscitydefinition-park_radius}

Perform the park radius operation on `RegionSettingsCityDefinition`.

- **Parameters**
    - `value` (<code>integer</code>) — Value for value.
- **Returns**
    - [<code>RegionSettingsCityDefinition</code>](#regionsettingscitydefinition) — self

<!-- ccb-lua-function:RegionSettingsCityDefinition.park_sigma -->
#### `RegionSettingsCityDefinition:park_sigma(value)` {#regionsettingscitydefinition-park_sigma}

Perform the park sigma operation on `RegionSettingsCityDefinition`.

- **Parameters**
    - `value` (<code>integer</code>) — Value for value.
- **Returns**
    - [<code>RegionSettingsCityDefinition</code>](#regionsettingscitydefinition) — self

<!-- ccb-lua-function:RegionSettingsCityDefinition.parks -->
#### `RegionSettingsCityDefinition:parks(table)` {#regionsettingscitydefinition-parks}

Perform the parks operation on `RegionSettingsCityDefinition`.

- **Parameters**
    - `table` (<code>PlatformWeightedEntry[]</code>) — Value for table.
- **Returns**
    - [<code>RegionSettingsCityDefinition</code>](#regionsettingscitydefinition) — self

<!-- ccb-lua-function:RegionSettingsCityDefinition.shop -->
#### `RegionSettingsCityDefinition:shop(special_id, weight)` {#regionsettingscitydefinition-shop}

Perform the shop operation on `RegionSettingsCityDefinition`.

- **Parameters**
    - `special_id` (<code>string</code>) — Value for special id.
    - `weight` (<code>integer</code>) — Value for weight.
- **Returns**
    - [<code>RegionSettingsCityDefinition</code>](#regionsettingscitydefinition) — self

<!-- ccb-lua-function:RegionSettingsCityDefinition.shop_radius -->
#### `RegionSettingsCityDefinition:shop_radius(value)` {#regionsettingscitydefinition-shop_radius}

Perform the shop radius operation on `RegionSettingsCityDefinition`.

- **Parameters**
    - `value` (<code>integer</code>) — Value for value.
- **Returns**
    - [<code>RegionSettingsCityDefinition</code>](#regionsettingscitydefinition) — self

<!-- ccb-lua-function:RegionSettingsCityDefinition.shop_sigma -->
#### `RegionSettingsCityDefinition:shop_sigma(value)` {#regionsettingscitydefinition-shop_sigma}

Perform the shop sigma operation on `RegionSettingsCityDefinition`.

- **Parameters**
    - `value` (<code>integer</code>) — Value for value.
- **Returns**
    - [<code>RegionSettingsCityDefinition</code>](#regionsettingscitydefinition) — self

<!-- ccb-lua-function:RegionSettingsCityDefinition.shops -->
#### `RegionSettingsCityDefinition:shops(table)` {#regionsettingscitydefinition-shops}

Perform the shops operation on `RegionSettingsCityDefinition`.

- **Parameters**
    - `table` (<code>PlatformWeightedEntry[]</code>) — Value for table.
- **Returns**
    - [<code>RegionSettingsCityDefinition</code>](#regionsettingscitydefinition) — self

### `RegionSettingsDefinition` {#regionsettingsdefinition}

<!-- ccb-lua-class:RegionSettingsDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:5542</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5542)

Data structure for region settings definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |

**Functions & Methods (31):**

<!-- ccb-lua-function:RegionSettingsDefinition.cities -->
#### `RegionSettingsDefinition:cities(value)` {#regionsettingsdefinition-cities}

Perform the cities operation on `RegionSettingsDefinition`.

- **Parameters**
    - `value` (<code>string</code>) — Value for value.
- **Returns**
    - [<code>RegionSettingsDefinition</code>](#regionsettingsdefinition) — self

<!-- ccb-lua-function:RegionSettingsDefinition.default_groundcover -->
#### `RegionSettingsDefinition:default_groundcover(values)` {#regionsettingsdefinition-default_groundcover}

Perform the default groundcover operation on `RegionSettingsDefinition`.

- **Parameters**
    - `values` (<code>PlatformWeightedEntry[]</code>) — Value for values.
- **Returns**
    - [<code>RegionSettingsDefinition</code>](#regionsettingsdefinition) — self

<!-- ccb-lua-function:RegionSettingsDefinition.default_oter -->
#### `RegionSettingsDefinition:default_oter(values)` {#regionsettingsdefinition-default_oter}

Perform the default oter operation on `RegionSettingsDefinition`.

- **Parameters**
    - `values` (<code>string[]</code>) — Exactly 21 overmap terrain ids ordered from highest z-level to lowest.
- **Returns**
    - [<code>RegionSettingsDefinition</code>](#regionsettingsdefinition) — self

<!-- ccb-lua-function:RegionSettingsDefinition.feature_blacklisted -->
#### `RegionSettingsDefinition:feature_blacklisted(flag)` {#regionsettingsdefinition-feature_blacklisted}

Perform the feature blacklisted operation on `RegionSettingsDefinition`.

- **Parameters**
    - `flag` (<code>string</code>) — Value for flag.
- **Returns**
    - [<code>RegionSettingsDefinition</code>](#regionsettingsdefinition) — self

<!-- ccb-lua-function:RegionSettingsDefinition.feature_whitelisted -->
#### `RegionSettingsDefinition:feature_whitelisted(flag)` {#regionsettingsdefinition-feature_whitelisted}

Perform the feature whitelisted operation on `RegionSettingsDefinition`.

- **Parameters**
    - `flag` (<code>string</code>) — Value for flag.
- **Returns**
    - [<code>RegionSettingsDefinition</code>](#regionsettingsdefinition) — self

<!-- ccb-lua-function:RegionSettingsDefinition.forest_composition -->
#### `RegionSettingsDefinition:forest_composition(value)` {#regionsettingsdefinition-forest_composition}

Perform the forest composition operation on `RegionSettingsDefinition`.

- **Parameters**
    - `value` (<code>string</code>) — Value for value.
- **Returns**
    - [<code>RegionSettingsDefinition</code>](#regionsettingsdefinition) — self

<!-- ccb-lua-function:RegionSettingsDefinition.forest_trails -->
#### `RegionSettingsDefinition:forest_trails(value)` {#regionsettingsdefinition-forest_trails}

Perform the forest trails operation on `RegionSettingsDefinition`.

- **Parameters**
    - `value` (<code>string|false</code>) — Use false to disable the inherited setting.
- **Returns**
    - [<code>RegionSettingsDefinition</code>](#regionsettingsdefinition) — self

<!-- ccb-lua-function:RegionSettingsDefinition.forests -->
#### `RegionSettingsDefinition:forests(value)` {#regionsettingsdefinition-forests}

Perform the forests operation on `RegionSettingsDefinition`.

- **Parameters**
    - `value` (<code>string|false</code>) — Use false to disable the inherited setting.
- **Returns**
    - [<code>RegionSettingsDefinition</code>](#regionsettingsdefinition) — self

<!-- ccb-lua-function:RegionSettingsDefinition.groundcover -->
#### `RegionSettingsDefinition:groundcover(terrain_id, weight)` {#regionsettingsdefinition-groundcover}

Perform the groundcover operation on `RegionSettingsDefinition`.

- **Parameters**
    - `terrain_id` (<code>string</code>) — Value for terrain id.
    - `weight` (<code>integer</code>) — Value for weight.
- **Returns**
    - [<code>RegionSettingsDefinition</code>](#regionsettingsdefinition) — self

<!-- ccb-lua-function:RegionSettingsDefinition.highways -->
#### `RegionSettingsDefinition:highways(value)` {#regionsettingsdefinition-highways}

Perform the highways operation on `RegionSettingsDefinition`.

- **Parameters**
    - `value` (<code>string|false</code>) — Use false to disable the inherited setting.
- **Returns**
    - [<code>RegionSettingsDefinition</code>](#regionsettingsdefinition) — self

<!-- ccb-lua-function:RegionSettingsDefinition.inter_city_road_connection -->
#### `RegionSettingsDefinition:inter_city_road_connection(value)` {#regionsettingsdefinition-inter_city_road_connection}

Perform the inter city road connection operation on `RegionSettingsDefinition`.

- **Parameters**
    - `value` (<code>string</code>) — Value for value.
- **Returns**
    - [<code>RegionSettingsDefinition</code>](#regionsettingsdefinition) — self

<!-- ccb-lua-function:RegionSettingsDefinition.intra_city_road_connection -->
#### `RegionSettingsDefinition:intra_city_road_connection(value)` {#regionsettingsdefinition-intra_city_road_connection}

Perform the intra city road connection operation on `RegionSettingsDefinition`.

- **Parameters**
    - `value` (<code>string</code>) — Value for value.
- **Returns**
    - [<code>RegionSettingsDefinition</code>](#regionsettingsdefinition) — self

<!-- ccb-lua-function:RegionSettingsDefinition.lakes -->
#### `RegionSettingsDefinition:lakes(value)` {#regionsettingsdefinition-lakes}

Perform the lakes operation on `RegionSettingsDefinition`.

- **Parameters**
    - `value` (<code>string|false</code>) — Use false to disable the inherited setting.
- **Returns**
    - [<code>RegionSettingsDefinition</code>](#regionsettingsdefinition) — self

<!-- ccb-lua-function:RegionSettingsDefinition.map_extras -->
#### `RegionSettingsDefinition:map_extras(value)` {#regionsettingsdefinition-map_extras}

Perform the map extras operation on `RegionSettingsDefinition`.

- **Parameters**
    - `value` (<code>string</code>) — Value for value.
- **Returns**
    - [<code>RegionSettingsDefinition</code>](#regionsettingsdefinition) — self

<!-- ccb-lua-function:RegionSettingsDefinition.max_urbanity -->
#### `RegionSettingsDefinition:max_urbanity(value)` {#regionsettingsdefinition-max_urbanity}

Perform the max urbanity operation on `RegionSettingsDefinition`.

- **Parameters**
    - `value` (<code>number</code>) — Value for value.
- **Returns**
    - [<code>RegionSettingsDefinition</code>](#regionsettingsdefinition) — self

<!-- ccb-lua-function:RegionSettingsDefinition.neighbor_connections -->
#### `RegionSettingsDefinition:neighbor_connections(value)` {#regionsettingsdefinition-neighbor_connections}

Perform the neighbor connections operation on `RegionSettingsDefinition`.

- **Parameters**
    - `value` (<code>boolean</code>) — Value for value.
- **Returns**
    - [<code>RegionSettingsDefinition</code>](#regionsettingsdefinition) — self

<!-- ccb-lua-function:RegionSettingsDefinition.ocean -->
#### `RegionSettingsDefinition:ocean(value)` {#regionsettingsdefinition-ocean}

Perform the ocean operation on `RegionSettingsDefinition`.

- **Parameters**
    - `value` (<code>string|false</code>) — Use false to disable the inherited setting.
- **Returns**
    - [<code>RegionSettingsDefinition</code>](#regionsettingsdefinition) — self

<!-- ccb-lua-function:RegionSettingsDefinition.place_railroads -->
#### `RegionSettingsDefinition:place_railroads(value)` {#regionsettingsdefinition-place_railroads}

Perform the place railroads operation on `RegionSettingsDefinition`.

- **Parameters**
    - `value` (<code>boolean</code>) — Value for value.
- **Returns**
    - [<code>RegionSettingsDefinition</code>](#regionsettingsdefinition) — self

<!-- ccb-lua-function:RegionSettingsDefinition.place_railroads_before_roads -->
#### `RegionSettingsDefinition:place_railroads_before_roads(value)` {#regionsettingsdefinition-place_railroads_before_roads}

Perform the place railroads before roads operation on `RegionSettingsDefinition`.

- **Parameters**
    - `value` (<code>boolean</code>) — Value for value.
- **Returns**
    - [<code>RegionSettingsDefinition</code>](#regionsettingsdefinition) — self

<!-- ccb-lua-function:RegionSettingsDefinition.place_roads -->
#### `RegionSettingsDefinition:place_roads(value)` {#regionsettingsdefinition-place_roads}

Perform the place roads operation on `RegionSettingsDefinition`.

- **Parameters**
    - `value` (<code>boolean</code>) — Value for value.
- **Returns**
    - [<code>RegionSettingsDefinition</code>](#regionsettingsdefinition) — self

<!-- ccb-lua-function:RegionSettingsDefinition.place_specials -->
#### `RegionSettingsDefinition:place_specials(value)` {#regionsettingsdefinition-place_specials}

Perform the place specials operation on `RegionSettingsDefinition`.

- **Parameters**
    - `value` (<code>boolean</code>) — Value for value.
- **Returns**
    - [<code>RegionSettingsDefinition</code>](#regionsettingsdefinition) — self

<!-- ccb-lua-function:RegionSettingsDefinition.place_swamps -->
#### `RegionSettingsDefinition:place_swamps(value)` {#regionsettingsdefinition-place_swamps}

Perform the place swamps operation on `RegionSettingsDefinition`.

- **Parameters**
    - `value` (<code>boolean</code>) — Value for value.
- **Returns**
    - [<code>RegionSettingsDefinition</code>](#regionsettingsdefinition) — self

<!-- ccb-lua-function:RegionSettingsDefinition.rail_connection -->
#### `RegionSettingsDefinition:rail_connection(value)` {#regionsettingsdefinition-rail_connection}

Perform the rail connection operation on `RegionSettingsDefinition`.

- **Parameters**
    - `value` (<code>string</code>) — Value for value.
- **Returns**
    - [<code>RegionSettingsDefinition</code>](#regionsettingsdefinition) — self

<!-- ccb-lua-function:RegionSettingsDefinition.ravines -->
#### `RegionSettingsDefinition:ravines(value)` {#regionsettingsdefinition-ravines}

Perform the ravines operation on `RegionSettingsDefinition`.

- **Parameters**
    - `value` (<code>string|false</code>) — Use false to disable the inherited setting.
- **Returns**
    - [<code>RegionSettingsDefinition</code>](#regionsettingsdefinition) — self

<!-- ccb-lua-function:RegionSettingsDefinition.rivers -->
#### `RegionSettingsDefinition:rivers(value)` {#regionsettingsdefinition-rivers}

Perform the rivers operation on `RegionSettingsDefinition`.

- **Parameters**
    - `value` (<code>string|false</code>) — Use false to disable the inherited setting.
- **Returns**
    - [<code>RegionSettingsDefinition</code>](#regionsettingsdefinition) — self

<!-- ccb-lua-function:RegionSettingsDefinition.sewer_connection -->
#### `RegionSettingsDefinition:sewer_connection(value)` {#regionsettingsdefinition-sewer_connection}

Perform the sewer connection operation on `RegionSettingsDefinition`.

- **Parameters**
    - `value` (<code>string</code>) — Value for value.
- **Returns**
    - [<code>RegionSettingsDefinition</code>](#regionsettingsdefinition) — self

<!-- ccb-lua-function:RegionSettingsDefinition.subway_connection -->
#### `RegionSettingsDefinition:subway_connection(value)` {#regionsettingsdefinition-subway_connection}

Perform the subway connection operation on `RegionSettingsDefinition`.

- **Parameters**
    - `value` (<code>string</code>) — Value for value.
- **Returns**
    - [<code>RegionSettingsDefinition</code>](#regionsettingsdefinition) — self

<!-- ccb-lua-function:RegionSettingsDefinition.terrain_furniture -->
#### `RegionSettingsDefinition:terrain_furniture(value)` {#regionsettingsdefinition-terrain_furniture}

Perform the terrain furniture operation on `RegionSettingsDefinition`.

- **Parameters**
    - `value` (<code>string</code>) — Value for value.
- **Returns**
    - [<code>RegionSettingsDefinition</code>](#regionsettingsdefinition) — self

<!-- ccb-lua-function:RegionSettingsDefinition.trail_connection -->
#### `RegionSettingsDefinition:trail_connection(value)` {#regionsettingsdefinition-trail_connection}

Perform the trail connection operation on `RegionSettingsDefinition`.

- **Parameters**
    - `value` (<code>string</code>) — Value for value.
- **Returns**
    - [<code>RegionSettingsDefinition</code>](#regionsettingsdefinition) — self

<!-- ccb-lua-function:RegionSettingsDefinition.urbanity_increase -->
#### `RegionSettingsDefinition:urbanity_increase(values)` {#regionsettingsdefinition-urbanity_increase}

Perform the urbanity increase operation on `RegionSettingsDefinition`.

- **Parameters**
    - `values` (<code>number[]</code>) — Exactly four north/east/south/west increases.
- **Returns**
    - [<code>RegionSettingsDefinition</code>](#regionsettingsdefinition) — self

<!-- ccb-lua-function:RegionSettingsDefinition.weather -->
#### `RegionSettingsDefinition:weather(value)` {#regionsettingsdefinition-weather}

Perform the weather operation on `RegionSettingsDefinition`.

- **Parameters**
    - `value` (<code>string</code>) — Value for value.
- **Returns**
    - [<code>RegionSettingsDefinition</code>](#regionsettingsdefinition) — self

### `RegionSettingsForestDefinition` {#regionsettingsforestdefinition}

<!-- ccb-lua-class:RegionSettingsForestDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:5201</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5201)

Data structure for region settings forest definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |

**Functions & Methods (8):**

<!-- ccb-lua-function:RegionSettingsForestDefinition.forest_threshold_increase -->
#### `RegionSettingsForestDefinition:forest_threshold_increase(increase)` {#regionsettingsforestdefinition-forest_threshold_increase}

Perform the forest threshold increase operation on `RegionSettingsForestDefinition`.

- **Parameters**
    - `increase` (<code>number[]</code>) — Value for increase.
- **Returns**
    - [<code>RegionSettingsForestDefinition</code>](#regionsettingsforestdefinition) — self

<!-- ccb-lua-function:RegionSettingsForestDefinition.forest_threshold_limit -->
#### `RegionSettingsForestDefinition:forest_threshold_limit(limit)` {#regionsettingsforestdefinition-forest_threshold_limit}

Perform the forest threshold limit operation on `RegionSettingsForestDefinition`.

- **Parameters**
    - `limit` (<code>number</code>) — Value for limit.
- **Returns**
    - [<code>RegionSettingsForestDefinition</code>](#regionsettingsforestdefinition) — self

<!-- ccb-lua-function:RegionSettingsForestDefinition.noise_threshold_forest -->
#### `RegionSettingsForestDefinition:noise_threshold_forest(threshold)` {#regionsettingsforestdefinition-noise_threshold_forest}

Perform the noise threshold forest operation on `RegionSettingsForestDefinition`.

- **Parameters**
    - `threshold` (<code>number</code>) — Value for threshold.
- **Returns**
    - [<code>RegionSettingsForestDefinition</code>](#regionsettingsforestdefinition) — self

<!-- ccb-lua-function:RegionSettingsForestDefinition.noise_threshold_forest_thick -->
#### `RegionSettingsForestDefinition:noise_threshold_forest_thick(threshold)` {#regionsettingsforestdefinition-noise_threshold_forest_thick}

Perform the noise threshold forest thick operation on `RegionSettingsForestDefinition`.

- **Parameters**
    - `threshold` (<code>number</code>) — Value for threshold.
- **Returns**
    - [<code>RegionSettingsForestDefinition</code>](#regionsettingsforestdefinition) — self

<!-- ccb-lua-function:RegionSettingsForestDefinition.noise_threshold_swamp_adjacent_water -->
#### `RegionSettingsForestDefinition:noise_threshold_swamp_adjacent_water(threshold)` {#regionsettingsforestdefinition-noise_threshold_swamp_adjacent_water}

Perform the noise threshold swamp adjacent water operation on `RegionSettingsForestDefinition`.

- **Parameters**
    - `threshold` (<code>number</code>) — Value for threshold.
- **Returns**
    - [<code>RegionSettingsForestDefinition</code>](#regionsettingsforestdefinition) — self

<!-- ccb-lua-function:RegionSettingsForestDefinition.noise_threshold_swamp_isolated -->
#### `RegionSettingsForestDefinition:noise_threshold_swamp_isolated(threshold)` {#regionsettingsforestdefinition-noise_threshold_swamp_isolated}

Perform the noise threshold swamp isolated operation on `RegionSettingsForestDefinition`.

- **Parameters**
    - `threshold` (<code>number</code>) — Value for threshold.
- **Returns**
    - [<code>RegionSettingsForestDefinition</code>](#regionsettingsforestdefinition) — self

<!-- ccb-lua-function:RegionSettingsForestDefinition.river_floodplain_buffer_distance_max -->
#### `RegionSettingsForestDefinition:river_floodplain_buffer_distance_max(distance)` {#regionsettingsforestdefinition-river_floodplain_buffer_distance_max}

Perform the river floodplain buffer distance max operation on `RegionSettingsForestDefinition`.

- **Parameters**
    - `distance` (<code>integer</code>) — Value for distance.
- **Returns**
    - [<code>RegionSettingsForestDefinition</code>](#regionsettingsforestdefinition) — self

<!-- ccb-lua-function:RegionSettingsForestDefinition.river_floodplain_buffer_distance_min -->
#### `RegionSettingsForestDefinition:river_floodplain_buffer_distance_min(distance)` {#regionsettingsforestdefinition-river_floodplain_buffer_distance_min}

Perform the river floodplain buffer distance min operation on `RegionSettingsForestDefinition`.

- **Parameters**
    - `distance` (<code>integer</code>) — Value for distance.
- **Returns**
    - [<code>RegionSettingsForestDefinition</code>](#regionsettingsforestdefinition) — self

### `RegionSettingsForestMapgenDefinition` {#regionsettingsforestmapgendefinition}

<!-- ccb-lua-class:RegionSettingsForestMapgenDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:5273</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5273)

Data structure for region settings forest mapgen definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |

**Functions & Methods (2):**

<!-- ccb-lua-function:RegionSettingsForestMapgenDefinition.biome -->
#### `RegionSettingsForestMapgenDefinition:biome(biome_id)` {#regionsettingsforestmapgendefinition-biome}

Perform the biome operation on `RegionSettingsForestMapgenDefinition`.

- **Parameters**
    - `biome_id` (<code>string</code>) — Value for biome id.
- **Returns**
    - [<code>RegionSettingsForestMapgenDefinition</code>](#regionsettingsforestmapgendefinition) — self

<!-- ccb-lua-function:RegionSettingsForestMapgenDefinition.biomes -->
#### `RegionSettingsForestMapgenDefinition:biomes(biomes)` {#regionsettingsforestmapgendefinition-biomes}

Perform the biomes operation on `RegionSettingsForestMapgenDefinition`.

- **Parameters**
    - `biomes` (<code>string[]</code>) — Value for biomes.
- **Returns**
    - [<code>RegionSettingsForestMapgenDefinition</code>](#regionsettingsforestmapgendefinition) — self

### `RegionSettingsForestTrailDefinition` {#regionsettingsforesttraildefinition}

<!-- ccb-lua-class:RegionSettingsForestTrailDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:5331</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5331)

Data structure for region settings forest trail definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |

**Functions & Methods (10):**

<!-- ccb-lua-function:RegionSettingsForestTrailDefinition.add_trailhead -->
#### `RegionSettingsForestTrailDefinition:add_trailhead(special_id, weight)` {#regionsettingsforesttraildefinition-add_trailhead}

Perform the add trailhead operation on `RegionSettingsForestTrailDefinition`.

- **Parameters**
    - `special_id` (<code>string</code>) — Overmap special id.
    - `weight` (<code>integer</code>) — Positive weight.
- **Returns**
    - [<code>RegionSettingsForestTrailDefinition</code>](#regionsettingsforesttraildefinition) — self

<!-- ccb-lua-function:RegionSettingsForestTrailDefinition.border_point_chance -->
#### `RegionSettingsForestTrailDefinition:border_point_chance(value)` {#regionsettingsforesttraildefinition-border_point_chance}

Perform the border point chance operation on `RegionSettingsForestTrailDefinition`.

- **Parameters**
    - `value` (<code>integer</code>) — Value for value.
- **Returns**
    - [<code>RegionSettingsForestTrailDefinition</code>](#regionsettingsforesttraildefinition) — self

<!-- ccb-lua-function:RegionSettingsForestTrailDefinition.chance -->
#### `RegionSettingsForestTrailDefinition:chance(value)` {#regionsettingsforesttraildefinition-chance}

Perform the chance operation on `RegionSettingsForestTrailDefinition`.

- **Parameters**
    - `value` (<code>integer</code>) — Value for value.
- **Returns**
    - [<code>RegionSettingsForestTrailDefinition</code>](#regionsettingsforesttraildefinition) — self

<!-- ccb-lua-function:RegionSettingsForestTrailDefinition.minimum_forest_size -->
#### `RegionSettingsForestTrailDefinition:minimum_forest_size(value)` {#regionsettingsforesttraildefinition-minimum_forest_size}

Perform the minimum forest size operation on `RegionSettingsForestTrailDefinition`.

- **Parameters**
    - `value` (<code>integer</code>) — Value for value.
- **Returns**
    - [<code>RegionSettingsForestTrailDefinition</code>](#regionsettingsforesttraildefinition) — self

<!-- ccb-lua-function:RegionSettingsForestTrailDefinition.random_point_max -->
#### `RegionSettingsForestTrailDefinition:random_point_max(value)` {#regionsettingsforesttraildefinition-random_point_max}

Perform the random point max operation on `RegionSettingsForestTrailDefinition`.

- **Parameters**
    - `value` (<code>integer</code>) — Value for value.
- **Returns**
    - [<code>RegionSettingsForestTrailDefinition</code>](#regionsettingsforesttraildefinition) — self

<!-- ccb-lua-function:RegionSettingsForestTrailDefinition.random_point_min -->
#### `RegionSettingsForestTrailDefinition:random_point_min(value)` {#regionsettingsforesttraildefinition-random_point_min}

Perform the random point min operation on `RegionSettingsForestTrailDefinition`.

- **Parameters**
    - `value` (<code>integer</code>) — Value for value.
- **Returns**
    - [<code>RegionSettingsForestTrailDefinition</code>](#regionsettingsforesttraildefinition) — self

<!-- ccb-lua-function:RegionSettingsForestTrailDefinition.random_point_size_scalar -->
#### `RegionSettingsForestTrailDefinition:random_point_size_scalar(value)` {#regionsettingsforesttraildefinition-random_point_size_scalar}

Perform the random point size scalar operation on `RegionSettingsForestTrailDefinition`.

- **Parameters**
    - `value` (<code>integer</code>) — Value for value.
- **Returns**
    - [<code>RegionSettingsForestTrailDefinition</code>](#regionsettingsforesttraildefinition) — self

<!-- ccb-lua-function:RegionSettingsForestTrailDefinition.trailhead -->
#### `RegionSettingsForestTrailDefinition:trailhead(special_id, weight)` {#regionsettingsforesttraildefinition-trailhead}

Perform the trailhead operation on `RegionSettingsForestTrailDefinition`.

- **Parameters**
    - `special_id` (<code>string</code>) — Overmap special id.
    - `weight` (<code>integer</code>) — Positive weight.
- **Returns**
    - [<code>RegionSettingsForestTrailDefinition</code>](#regionsettingsforesttraildefinition) — self

<!-- ccb-lua-function:RegionSettingsForestTrailDefinition.trailhead_chance -->
#### `RegionSettingsForestTrailDefinition:trailhead_chance(value)` {#regionsettingsforesttraildefinition-trailhead_chance}

Perform the trailhead chance operation on `RegionSettingsForestTrailDefinition`.

- **Parameters**
    - `value` (<code>integer</code>) — Value for value.
- **Returns**
    - [<code>RegionSettingsForestTrailDefinition</code>](#regionsettingsforesttraildefinition) — self

<!-- ccb-lua-function:RegionSettingsForestTrailDefinition.trailhead_road_distance -->
#### `RegionSettingsForestTrailDefinition:trailhead_road_distance(value)` {#regionsettingsforesttraildefinition-trailhead_road_distance}

Perform the trailhead road distance operation on `RegionSettingsForestTrailDefinition`.

- **Parameters**
    - `value` (<code>integer</code>) — Value for value.
- **Returns**
    - [<code>RegionSettingsForestTrailDefinition</code>](#regionsettingsforesttraildefinition) — self

### `RegionSettingsHighwayDefinition` {#regionsettingshighwaydefinition}

<!-- ccb-lua-class:RegionSettingsHighwayDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:5402</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5402)

Data structure for region settings highway definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |

**Functions & Methods (22):**

<!-- ccb-lua-function:RegionSettingsHighwayDefinition.bend -->
#### `RegionSettingsHighwayDefinition:bend(special_id, weight)` {#regionsettingshighwaydefinition-bend}

Perform the bend operation on `RegionSettingsHighwayDefinition`.

- **Parameters**
    - `special_id` (<code>string</code>) — Overmap special id.
    - `weight` (<code>integer</code>) — Positive weight.
- **Returns**
    - [<code>RegionSettingsHighwayDefinition</code>](#regionsettingshighwaydefinition) — self

<!-- ccb-lua-function:RegionSettingsHighwayDefinition.clockwise_slant_special -->
#### `RegionSettingsHighwayDefinition:clockwise_slant_special(value)` {#regionsettingshighwaydefinition-clockwise_slant_special}

Perform the clockwise slant special operation on `RegionSettingsHighwayDefinition`.

- **Parameters**
    - `value` (<code>string</code>) — Value for value.
- **Returns**
    - [<code>RegionSettingsHighwayDefinition</code>](#regionsettingshighwaydefinition) — self

<!-- ccb-lua-function:RegionSettingsHighwayDefinition.counterclockwise_slant_special -->
#### `RegionSettingsHighwayDefinition:counterclockwise_slant_special(value)` {#regionsettingshighwaydefinition-counterclockwise_slant_special}

Perform the counterclockwise slant special operation on `RegionSettingsHighwayDefinition`.

- **Parameters**
    - `value` (<code>string</code>) — Value for value.
- **Returns**
    - [<code>RegionSettingsHighwayDefinition</code>](#regionsettingshighwaydefinition) — self

<!-- ccb-lua-function:RegionSettingsHighwayDefinition.fallback_bend_special -->
#### `RegionSettingsHighwayDefinition:fallback_bend_special(value)` {#regionsettingshighwaydefinition-fallback_bend_special}

Perform the fallback bend special operation on `RegionSettingsHighwayDefinition`.

- **Parameters**
    - `value` (<code>string</code>) — Value for value.
- **Returns**
    - [<code>RegionSettingsHighwayDefinition</code>](#regionsettingshighwaydefinition) — self

<!-- ccb-lua-function:RegionSettingsHighwayDefinition.fallback_four_way_intersection_special -->
#### `RegionSettingsHighwayDefinition:fallback_four_way_intersection_special(value)` {#regionsettingshighwaydefinition-fallback_four_way_intersection_special}

Perform the fallback four way intersection special operation on `RegionSettingsHighwayDefinition`.

- **Parameters**
    - `value` (<code>string</code>) — Value for value.
- **Returns**
    - [<code>RegionSettingsHighwayDefinition</code>](#regionsettingshighwaydefinition) — self

<!-- ccb-lua-function:RegionSettingsHighwayDefinition.fallback_onramp_special -->
#### `RegionSettingsHighwayDefinition:fallback_onramp_special(value)` {#regionsettingshighwaydefinition-fallback_onramp_special}

Perform the fallback onramp special operation on `RegionSettingsHighwayDefinition`.

- **Parameters**
    - `value` (<code>string</code>) — Value for value.
- **Returns**
    - [<code>RegionSettingsHighwayDefinition</code>](#regionsettingshighwaydefinition) — self

<!-- ccb-lua-function:RegionSettingsHighwayDefinition.fallback_supports -->
#### `RegionSettingsHighwayDefinition:fallback_supports(value)` {#regionsettingshighwaydefinition-fallback_supports}

Perform the fallback supports operation on `RegionSettingsHighwayDefinition`.

- **Parameters**
    - `value` (<code>string</code>) — Value for value.
- **Returns**
    - [<code>RegionSettingsHighwayDefinition</code>](#regionsettingshighwaydefinition) — self

<!-- ccb-lua-function:RegionSettingsHighwayDefinition.fallback_three_way_intersection_special -->
#### `RegionSettingsHighwayDefinition:fallback_three_way_intersection_special(value)` {#regionsettingshighwaydefinition-fallback_three_way_intersection_special}

Perform the fallback three way intersection special operation on `RegionSettingsHighwayDefinition`.

- **Parameters**
    - `value` (<code>string</code>) — Value for value.
- **Returns**
    - [<code>RegionSettingsHighwayDefinition</code>](#regionsettingshighwaydefinition) — self

<!-- ccb-lua-function:RegionSettingsHighwayDefinition.four_way_intersection -->
#### `RegionSettingsHighwayDefinition:four_way_intersection(special_id, weight)` {#regionsettingshighwaydefinition-four_way_intersection}

Perform the four way intersection operation on `RegionSettingsHighwayDefinition`.

- **Parameters**
    - `special_id` (<code>string</code>) — Overmap special id.
    - `weight` (<code>integer</code>) — Positive weight.
- **Returns**
    - [<code>RegionSettingsHighwayDefinition</code>](#regionsettingshighwaydefinition) — self

<!-- ccb-lua-function:RegionSettingsHighwayDefinition.interchange -->
#### `RegionSettingsHighwayDefinition:interchange(special_id, weight)` {#regionsettingshighwaydefinition-interchange}

Perform the interchange operation on `RegionSettingsHighwayDefinition`.

- **Parameters**
    - `special_id` (<code>string</code>) — Overmap special id.
    - `weight` (<code>integer</code>) — Positive weight.
- **Returns**
    - [<code>RegionSettingsHighwayDefinition</code>](#regionsettingshighwaydefinition) — self

<!-- ccb-lua-function:RegionSettingsHighwayDefinition.reserved_terrain_id -->
#### `RegionSettingsHighwayDefinition:reserved_terrain_id(value)` {#regionsettingshighwaydefinition-reserved_terrain_id}

Perform the reserved terrain id operation on `RegionSettingsHighwayDefinition`.

- **Parameters**
    - `value` (<code>string</code>) — Value for value.
- **Returns**
    - [<code>RegionSettingsHighwayDefinition</code>](#regionsettingshighwaydefinition) — self

<!-- ccb-lua-function:RegionSettingsHighwayDefinition.reserved_terrain_water_id -->
#### `RegionSettingsHighwayDefinition:reserved_terrain_water_id(value)` {#regionsettingshighwaydefinition-reserved_terrain_water_id}

Perform the reserved terrain water id operation on `RegionSettingsHighwayDefinition`.

- **Parameters**
    - `value` (<code>string</code>) — Value for value.
- **Returns**
    - [<code>RegionSettingsHighwayDefinition</code>](#regionsettingshighwaydefinition) — self

<!-- ccb-lua-function:RegionSettingsHighwayDefinition.road_connection -->
#### `RegionSettingsHighwayDefinition:road_connection(special_id, weight)` {#regionsettingshighwaydefinition-road_connection}

Perform the road connection operation on `RegionSettingsHighwayDefinition`.

- **Parameters**
    - `special_id` (<code>string</code>) — Overmap special id.
    - `weight` (<code>integer</code>) — Positive weight.
- **Returns**
    - [<code>RegionSettingsHighwayDefinition</code>](#regionsettingshighwaydefinition) — self

<!-- ccb-lua-function:RegionSettingsHighwayDefinition.segment_bridge_special -->
#### `RegionSettingsHighwayDefinition:segment_bridge_special(value)` {#regionsettingshighwaydefinition-segment_bridge_special}

Perform the segment bridge special operation on `RegionSettingsHighwayDefinition`.

- **Parameters**
    - `value` (<code>string</code>) — Value for value.
- **Returns**
    - [<code>RegionSettingsHighwayDefinition</code>](#regionsettingshighwaydefinition) — self

<!-- ccb-lua-function:RegionSettingsHighwayDefinition.segment_bridge_supports_special -->
#### `RegionSettingsHighwayDefinition:segment_bridge_supports_special(value)` {#regionsettingshighwaydefinition-segment_bridge_supports_special}

Perform the segment bridge supports special operation on `RegionSettingsHighwayDefinition`.

- **Parameters**
    - `value` (<code>string</code>) — Value for value.
- **Returns**
    - [<code>RegionSettingsHighwayDefinition</code>](#regionsettingshighwaydefinition) — self

<!-- ccb-lua-function:RegionSettingsHighwayDefinition.segment_flat_special -->
#### `RegionSettingsHighwayDefinition:segment_flat_special(value)` {#regionsettingshighwaydefinition-segment_flat_special}

Perform the segment flat special operation on `RegionSettingsHighwayDefinition`.

- **Parameters**
    - `value` (<code>string</code>) — Value for value.
- **Returns**
    - [<code>RegionSettingsHighwayDefinition</code>](#regionsettingshighwaydefinition) — self

<!-- ccb-lua-function:RegionSettingsHighwayDefinition.segment_overpass_special -->
#### `RegionSettingsHighwayDefinition:segment_overpass_special(value)` {#regionsettingshighwaydefinition-segment_overpass_special}

Perform the segment overpass special operation on `RegionSettingsHighwayDefinition`.

- **Parameters**
    - `value` (<code>string</code>) — Value for value.
- **Returns**
    - [<code>RegionSettingsHighwayDefinition</code>](#regionsettingshighwaydefinition) — self

<!-- ccb-lua-function:RegionSettingsHighwayDefinition.segment_ramp_special -->
#### `RegionSettingsHighwayDefinition:segment_ramp_special(value)` {#regionsettingshighwaydefinition-segment_ramp_special}

Perform the segment ramp special operation on `RegionSettingsHighwayDefinition`.

- **Parameters**
    - `value` (<code>string</code>) — Value for value.
- **Returns**
    - [<code>RegionSettingsHighwayDefinition</code>](#regionsettingshighwaydefinition) — self

<!-- ccb-lua-function:RegionSettingsHighwayDefinition.segment_road_bridge_special -->
#### `RegionSettingsHighwayDefinition:segment_road_bridge_special(value)` {#regionsettingshighwaydefinition-segment_road_bridge_special}

Perform the segment road bridge special operation on `RegionSettingsHighwayDefinition`.

- **Parameters**
    - `value` (<code>string</code>) — Value for value.
- **Returns**
    - [<code>RegionSettingsHighwayDefinition</code>](#regionsettingshighwaydefinition) — self

<!-- ccb-lua-function:RegionSettingsHighwayDefinition.straightness_chance -->
#### `RegionSettingsHighwayDefinition:straightness_chance(value)` {#regionsettingshighwaydefinition-straightness_chance}

Perform the straightness chance operation on `RegionSettingsHighwayDefinition`.

- **Parameters**
    - `value` (<code>number</code>) — Value for value.
- **Returns**
    - [<code>RegionSettingsHighwayDefinition</code>](#regionsettingshighwaydefinition) — self

<!-- ccb-lua-function:RegionSettingsHighwayDefinition.three_way_intersection -->
#### `RegionSettingsHighwayDefinition:three_way_intersection(special_id, weight)` {#regionsettingshighwaydefinition-three_way_intersection}

Perform the three way intersection operation on `RegionSettingsHighwayDefinition`.

- **Parameters**
    - `special_id` (<code>string</code>) — Overmap special id.
    - `weight` (<code>integer</code>) — Positive weight.
- **Returns**
    - [<code>RegionSettingsHighwayDefinition</code>](#regionsettingshighwaydefinition) — self

<!-- ccb-lua-function:RegionSettingsHighwayDefinition.width_of_segments -->
#### `RegionSettingsHighwayDefinition:width_of_segments(value)` {#regionsettingshighwaydefinition-width_of_segments}

Perform the width of segments operation on `RegionSettingsHighwayDefinition`.

- **Parameters**
    - `value` (<code>integer</code>) — Value for value.
- **Returns**
    - [<code>RegionSettingsHighwayDefinition</code>](#regionsettingshighwaydefinition) — self

### `RegionSettingsLakeDefinition` {#regionsettingslakedefinition}

<!-- ccb-lua-class:RegionSettingsLakeDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:5096</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5096)

Data structure for region settings lake definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |

**Functions & Methods (10):**

<!-- ccb-lua-function:RegionSettingsLakeDefinition.bed_ter -->
#### `RegionSettingsLakeDefinition:bed_ter(terrain)` {#regionsettingslakedefinition-bed_ter}

Perform the bed ter operation on `RegionSettingsLakeDefinition`.

- **Parameters**
    - `terrain` (<code>string</code>) — Value for terrain.
- **Returns**
    - [<code>RegionSettingsLakeDefinition</code>](#regionsettingslakedefinition) — self

<!-- ccb-lua-function:RegionSettingsLakeDefinition.interior_ter -->
#### `RegionSettingsLakeDefinition:interior_ter(terrain)` {#regionsettingslakedefinition-interior_ter}

Perform the interior ter operation on `RegionSettingsLakeDefinition`.

- **Parameters**
    - `terrain` (<code>string</code>) — Value for terrain.
- **Returns**
    - [<code>RegionSettingsLakeDefinition</code>](#regionsettingslakedefinition) — self

<!-- ccb-lua-function:RegionSettingsLakeDefinition.invert_lakes -->
#### `RegionSettingsLakeDefinition:invert_lakes(invert)` {#regionsettingslakedefinition-invert_lakes}

Perform the invert lakes operation on `RegionSettingsLakeDefinition`.

- **Parameters**
    - `invert` (<code>boolean</code>) — Value for invert.
- **Returns**
    - [<code>RegionSettingsLakeDefinition</code>](#regionsettingslakedefinition) — self

<!-- ccb-lua-function:RegionSettingsLakeDefinition.lake_depth -->
#### `RegionSettingsLakeDefinition:lake_depth(depth)` {#regionsettingslakedefinition-lake_depth}

Perform the lake depth operation on `RegionSettingsLakeDefinition`.

- **Parameters**
    - `depth` (<code>integer</code>) — Value for depth.
- **Returns**
    - [<code>RegionSettingsLakeDefinition</code>](#regionsettingslakedefinition) — self

<!-- ccb-lua-function:RegionSettingsLakeDefinition.lake_size_min -->
#### `RegionSettingsLakeDefinition:lake_size_min(size)` {#regionsettingslakedefinition-lake_size_min}

Perform the lake size min operation on `RegionSettingsLakeDefinition`.

- **Parameters**
    - `size` (<code>integer</code>) — Value for size.
- **Returns**
    - [<code>RegionSettingsLakeDefinition</code>](#regionsettingslakedefinition) — self

<!-- ccb-lua-function:RegionSettingsLakeDefinition.noise_threshold_lake -->
#### `RegionSettingsLakeDefinition:noise_threshold_lake(threshold)` {#regionsettingslakedefinition-noise_threshold_lake}

Perform the noise threshold lake operation on `RegionSettingsLakeDefinition`.

- **Parameters**
    - `threshold` (<code>number</code>) — Value for threshold.
- **Returns**
    - [<code>RegionSettingsLakeDefinition</code>](#regionsettingslakedefinition) — self

<!-- ccb-lua-function:RegionSettingsLakeDefinition.shore_extendable_alias -->
#### `RegionSettingsLakeDefinition:shore_extendable_alias(options_or_terrain, alias, match_type)` {#regionsettingslakedefinition-shore_extendable_alias}

Perform the shore extendable alias operation on `RegionSettingsLakeDefinition`.

- **Parameters**
    - `options_or_terrain` (<code>RegionSettingsLakeAliasOptions|string</code>) — Alias options, or the source overmap terrain for the positional form.
    - `alias` (<code>string</code>, optional) — Required alias terrain when using the positional form.
    - `match_type` (<code>&#x27;exact&#x27;|&#x27;type&#x27;|&#x27;subtype&#x27;|&#x27;prefix&#x27;|&#x27;contains&#x27;</code>, optional) — Optional positional match type; legacy uppercase spellings are accepted.
- **Returns**
    - [<code>RegionSettingsLakeDefinition</code>](#regionsettingslakedefinition) — self

<!-- ccb-lua-function:RegionSettingsLakeDefinition.shore_extendable_terrain -->
#### `RegionSettingsLakeDefinition:shore_extendable_terrain(terrain)` {#regionsettingslakedefinition-shore_extendable_terrain}

Perform the shore extendable terrain operation on `RegionSettingsLakeDefinition`.

- **Parameters**
    - `terrain` (<code>string</code>) — Value for terrain.
- **Returns**
    - [<code>RegionSettingsLakeDefinition</code>](#regionsettingslakedefinition) — self

<!-- ccb-lua-function:RegionSettingsLakeDefinition.shore_ter -->
#### `RegionSettingsLakeDefinition:shore_ter(terrain)` {#regionsettingslakedefinition-shore_ter}

Perform the shore ter operation on `RegionSettingsLakeDefinition`.

- **Parameters**
    - `terrain` (<code>string</code>) — Value for terrain.
- **Returns**
    - [<code>RegionSettingsLakeDefinition</code>](#regionsettingslakedefinition) — self

<!-- ccb-lua-function:RegionSettingsLakeDefinition.surface_ter -->
#### `RegionSettingsLakeDefinition:surface_ter(terrain)` {#regionsettingslakedefinition-surface_ter}

Perform the surface ter operation on `RegionSettingsLakeDefinition`.

- **Parameters**
    - `terrain` (<code>string</code>) — Value for terrain.
- **Returns**
    - [<code>RegionSettingsLakeDefinition</code>](#regionsettingslakedefinition) — self

### `RegionSettingsMapExtrasDefinition` {#regionsettingsmapextrasdefinition}

<!-- ccb-lua-class:RegionSettingsMapExtrasDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:5289</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5289)

Data structure for region settings map extras definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |

**Functions & Methods (2):**

<!-- ccb-lua-function:RegionSettingsMapExtrasDefinition.extra -->
#### `RegionSettingsMapExtrasDefinition:extra(extra_id)` {#regionsettingsmapextrasdefinition-extra}

Perform the extra operation on `RegionSettingsMapExtrasDefinition`.

- **Parameters**
    - `extra_id` (<code>string</code>) — Value for extra id.
- **Returns**
    - [<code>RegionSettingsMapExtrasDefinition</code>](#regionsettingsmapextrasdefinition) — self

<!-- ccb-lua-function:RegionSettingsMapExtrasDefinition.extras -->
#### `RegionSettingsMapExtrasDefinition:extras(extras)` {#regionsettingsmapextrasdefinition-extras}

Perform the extras operation on `RegionSettingsMapExtrasDefinition`.

- **Parameters**
    - `extras` (<code>string[]</code>) — Value for extras.
- **Returns**
    - [<code>RegionSettingsMapExtrasDefinition</code>](#regionsettingsmapextrasdefinition) — self

### `RegionSettingsOceanDefinition` {#regionsettingsoceandefinition}

<!-- ccb-lua-class:RegionSettingsOceanDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:5153</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5153)

Data structure for region settings ocean definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |

**Functions & Methods (8):**

<!-- ccb-lua-function:RegionSettingsOceanDefinition.noise_threshold_ocean -->
#### `RegionSettingsOceanDefinition:noise_threshold_ocean(threshold)` {#regionsettingsoceandefinition-noise_threshold_ocean}

Perform the noise threshold ocean operation on `RegionSettingsOceanDefinition`.

- **Parameters**
    - `threshold` (<code>number</code>) — Value for threshold.
- **Returns**
    - [<code>RegionSettingsOceanDefinition</code>](#regionsettingsoceandefinition) — self

<!-- ccb-lua-function:RegionSettingsOceanDefinition.ocean_depth -->
#### `RegionSettingsOceanDefinition:ocean_depth(depth)` {#regionsettingsoceandefinition-ocean_depth}

Perform the ocean depth operation on `RegionSettingsOceanDefinition`.

- **Parameters**
    - `depth` (<code>integer</code>) — Value for depth.
- **Returns**
    - [<code>RegionSettingsOceanDefinition</code>](#regionsettingsoceandefinition) — self

<!-- ccb-lua-function:RegionSettingsOceanDefinition.ocean_size_min -->
#### `RegionSettingsOceanDefinition:ocean_size_min(size)` {#regionsettingsoceandefinition-ocean_size_min}

Perform the ocean size min operation on `RegionSettingsOceanDefinition`.

- **Parameters**
    - `size` (<code>integer</code>) — Value for size.
- **Returns**
    - [<code>RegionSettingsOceanDefinition</code>](#regionsettingsoceandefinition) — self

<!-- ccb-lua-function:RegionSettingsOceanDefinition.ocean_start_east -->
#### `RegionSettingsOceanDefinition:ocean_start_east(distance)` {#regionsettingsoceandefinition-ocean_start_east}

Perform the ocean start east operation on `RegionSettingsOceanDefinition`.

- **Parameters**
    - `distance` (<code>integer|nil</code>) — Pass nil to clear the optional distance.
- **Returns**
    - [<code>RegionSettingsOceanDefinition</code>](#regionsettingsoceandefinition) — self

<!-- ccb-lua-function:RegionSettingsOceanDefinition.ocean_start_north -->
#### `RegionSettingsOceanDefinition:ocean_start_north(distance)` {#regionsettingsoceandefinition-ocean_start_north}

Perform the ocean start north operation on `RegionSettingsOceanDefinition`.

- **Parameters**
    - `distance` (<code>integer|nil</code>) — Pass nil to clear the optional distance.
- **Returns**
    - [<code>RegionSettingsOceanDefinition</code>](#regionsettingsoceandefinition) — self

<!-- ccb-lua-function:RegionSettingsOceanDefinition.ocean_start_south -->
#### `RegionSettingsOceanDefinition:ocean_start_south(distance)` {#regionsettingsoceandefinition-ocean_start_south}

Perform the ocean start south operation on `RegionSettingsOceanDefinition`.

- **Parameters**
    - `distance` (<code>integer|nil</code>) — Pass nil to clear the optional distance.
- **Returns**
    - [<code>RegionSettingsOceanDefinition</code>](#regionsettingsoceandefinition) — self

<!-- ccb-lua-function:RegionSettingsOceanDefinition.ocean_start_west -->
#### `RegionSettingsOceanDefinition:ocean_start_west(distance)` {#regionsettingsoceandefinition-ocean_start_west}

Perform the ocean start west operation on `RegionSettingsOceanDefinition`.

- **Parameters**
    - `distance` (<code>integer|nil</code>) — Pass nil to clear the optional distance.
- **Returns**
    - [<code>RegionSettingsOceanDefinition</code>](#regionsettingsoceandefinition) — self

<!-- ccb-lua-function:RegionSettingsOceanDefinition.sandy_beach_width -->
#### `RegionSettingsOceanDefinition:sandy_beach_width(width)` {#regionsettingsoceandefinition-sandy_beach_width}

Perform the sandy beach width operation on `RegionSettingsOceanDefinition`.

- **Parameters**
    - `width` (<code>integer</code>) — Value for width.
- **Returns**
    - [<code>RegionSettingsOceanDefinition</code>](#regionsettingsoceandefinition) — self

### `RegionSettingsRavineDefinition` {#regionsettingsravinedefinition}

<!-- ccb-lua-class:RegionSettingsRavineDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:5054</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5054)

Data structure for region settings ravine definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |

**Functions & Methods (4):**

<!-- ccb-lua-function:RegionSettingsRavineDefinition.num_ravines -->
#### `RegionSettingsRavineDefinition:num_ravines(count)` {#regionsettingsravinedefinition-num_ravines}

Perform the num ravines operation on `RegionSettingsRavineDefinition`.

- **Parameters**
    - `count` (<code>integer</code>) — Value for count.
- **Returns**
    - [<code>RegionSettingsRavineDefinition</code>](#regionsettingsravinedefinition) — self

<!-- ccb-lua-function:RegionSettingsRavineDefinition.ravine_depth -->
#### `RegionSettingsRavineDefinition:ravine_depth(depth)` {#regionsettingsravinedefinition-ravine_depth}

Perform the ravine depth operation on `RegionSettingsRavineDefinition`.

- **Parameters**
    - `depth` (<code>integer</code>) — Value for depth.
- **Returns**
    - [<code>RegionSettingsRavineDefinition</code>](#regionsettingsravinedefinition) — self

<!-- ccb-lua-function:RegionSettingsRavineDefinition.ravine_range -->
#### `RegionSettingsRavineDefinition:ravine_range(range)` {#regionsettingsravinedefinition-ravine_range}

Perform the ravine range operation on `RegionSettingsRavineDefinition`.

- **Parameters**
    - `range` (<code>integer</code>) — Value for range.
- **Returns**
    - [<code>RegionSettingsRavineDefinition</code>](#regionsettingsravinedefinition) — self

<!-- ccb-lua-function:RegionSettingsRavineDefinition.ravine_width -->
#### `RegionSettingsRavineDefinition:ravine_width(width)` {#regionsettingsravinedefinition-ravine_width}

Perform the ravine width operation on `RegionSettingsRavineDefinition`.

- **Parameters**
    - `width` (<code>integer</code>) — Value for width.
- **Returns**
    - [<code>RegionSettingsRavineDefinition</code>](#regionsettingsravinedefinition) — self

### `RegionSettingsRiverDefinition` {#regionsettingsriverdefinition}

<!-- ccb-lua-class:RegionSettingsRiverDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:5245</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5245)

Data structure for region settings river definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |

**Functions & Methods (5):**

<!-- ccb-lua-function:RegionSettingsRiverDefinition.river_branch_chance -->
#### `RegionSettingsRiverDefinition:river_branch_chance(chance)` {#regionsettingsriverdefinition-river_branch_chance}

Perform the river branch chance operation on `RegionSettingsRiverDefinition`.

- **Parameters**
    - `chance` (<code>number</code>) — Value for chance.
- **Returns**
    - [<code>RegionSettingsRiverDefinition</code>](#regionsettingsriverdefinition) — self

<!-- ccb-lua-function:RegionSettingsRiverDefinition.river_branch_remerge_chance -->
#### `RegionSettingsRiverDefinition:river_branch_remerge_chance(chance)` {#regionsettingsriverdefinition-river_branch_remerge_chance}

Perform the river branch remerge chance operation on `RegionSettingsRiverDefinition`.

- **Parameters**
    - `chance` (<code>number</code>) — Value for chance.
- **Returns**
    - [<code>RegionSettingsRiverDefinition</code>](#regionsettingsriverdefinition) — self

<!-- ccb-lua-function:RegionSettingsRiverDefinition.river_branch_scale_decrease -->
#### `RegionSettingsRiverDefinition:river_branch_scale_decrease(decrease)` {#regionsettingsriverdefinition-river_branch_scale_decrease}

Perform the river branch scale decrease operation on `RegionSettingsRiverDefinition`.

- **Parameters**
    - `decrease` (<code>number</code>) — Value for decrease.
- **Returns**
    - [<code>RegionSettingsRiverDefinition</code>](#regionsettingsriverdefinition) — self

<!-- ccb-lua-function:RegionSettingsRiverDefinition.river_frequency -->
#### `RegionSettingsRiverDefinition:river_frequency(frequency)` {#regionsettingsriverdefinition-river_frequency}

Perform the river frequency operation on `RegionSettingsRiverDefinition`.

- **Parameters**
    - `frequency` (<code>number</code>) — Value for frequency.
- **Returns**
    - [<code>RegionSettingsRiverDefinition</code>](#regionsettingsriverdefinition) — self

<!-- ccb-lua-function:RegionSettingsRiverDefinition.river_scale -->
#### `RegionSettingsRiverDefinition:river_scale(scale)` {#regionsettingsriverdefinition-river_scale}

Perform the river scale operation on `RegionSettingsRiverDefinition`.

- **Parameters**
    - `scale` (<code>integer</code>) — Value for scale.
- **Returns**
    - [<code>RegionSettingsRiverDefinition</code>](#regionsettingsriverdefinition) — self

### `RegionSettingsTerrainFurnitureDefinition` {#regionsettingsterrainfurnituredefinition}

<!-- ccb-lua-class:RegionSettingsTerrainFurnitureDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:5305</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5305)

Data structure for region settings terrain furniture definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |

**Functions & Methods (2):**

<!-- ccb-lua-function:RegionSettingsTerrainFurnitureDefinition.ter_furn -->
#### `RegionSettingsTerrainFurnitureDefinition:ter_furn(ter_furn)` {#regionsettingsterrainfurnituredefinition-ter_furn}

Perform the ter furn operation on `RegionSettingsTerrainFurnitureDefinition`.

- **Parameters**
    - `ter_furn` (<code>string[]</code>) — Value for ter furn.
- **Returns**
    - [<code>RegionSettingsTerrainFurnitureDefinition</code>](#regionsettingsterrainfurnituredefinition) — self

<!-- ccb-lua-function:RegionSettingsTerrainFurnitureDefinition.terrain_furniture -->
#### `RegionSettingsTerrainFurnitureDefinition:terrain_furniture(tf_id)` {#regionsettingsterrainfurnituredefinition-terrain_furniture}

Perform the terrain furniture operation on `RegionSettingsTerrainFurnitureDefinition`.

- **Parameters**
    - `tf_id` (<code>string</code>) — Value for tf id.
- **Returns**
    - [<code>RegionSettingsTerrainFurnitureDefinition</code>](#regionsettingsterrainfurnituredefinition) — self

### `RegionTerrainFurnitureDefinition` {#regionterrainfurnituredefinition}

<!-- ccb-lua-class:RegionTerrainFurnitureDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:5763</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5763)

Data structure for region terrain furniture definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |

**Functions & Methods (6):**

<!-- ccb-lua-function:RegionTerrainFurnitureDefinition.furn_id -->
#### `RegionTerrainFurnitureDefinition:furn_id(value)` {#regionterrainfurnituredefinition-furn_id}

Perform the furn id operation on `RegionTerrainFurnitureDefinition`.

- **Parameters**
    - `value` (<code>string</code>) — Value for value.
- **Returns**
    - [<code>RegionTerrainFurnitureDefinition</code>](#regionterrainfurnituredefinition) — self

<!-- ccb-lua-function:RegionTerrainFurnitureDefinition.replace_furniture -->
#### `RegionTerrainFurnitureDefinition:replace_furniture(furniture_id, weight)` {#regionterrainfurnituredefinition-replace_furniture}

Perform the replace furniture operation on `RegionTerrainFurnitureDefinition`.

- **Parameters**
    - `furniture_id` (<code>string</code>) — Furniture id.
    - `weight` (<code>integer</code>) — Positive weight.
- **Returns**
    - [<code>RegionTerrainFurnitureDefinition</code>](#regionterrainfurnituredefinition) — self

<!-- ccb-lua-function:RegionTerrainFurnitureDefinition.replace_terrain -->
#### `RegionTerrainFurnitureDefinition:replace_terrain(terrain_id, weight)` {#regionterrainfurnituredefinition-replace_terrain}

Perform the replace terrain operation on `RegionTerrainFurnitureDefinition`.

- **Parameters**
    - `terrain_id` (<code>string</code>) — Terrain id.
    - `weight` (<code>integer</code>) — Positive weight.
- **Returns**
    - [<code>RegionTerrainFurnitureDefinition</code>](#regionterrainfurnituredefinition) — self

<!-- ccb-lua-function:RegionTerrainFurnitureDefinition.replace_with_furniture -->
#### `RegionTerrainFurnitureDefinition:replace_with_furniture(furniture_id, weight)` {#regionterrainfurnituredefinition-replace_with_furniture}

Perform the replace with furniture operation on `RegionTerrainFurnitureDefinition`.

- **Parameters**
    - `furniture_id` (<code>string</code>) — Furniture id.
    - `weight` (<code>integer</code>) — Positive weight.
- **Returns**
    - [<code>RegionTerrainFurnitureDefinition</code>](#regionterrainfurnituredefinition) — self

<!-- ccb-lua-function:RegionTerrainFurnitureDefinition.replace_with_terrain -->
#### `RegionTerrainFurnitureDefinition:replace_with_terrain(terrain_id, weight)` {#regionterrainfurnituredefinition-replace_with_terrain}

Perform the replace with terrain operation on `RegionTerrainFurnitureDefinition`.

- **Parameters**
    - `terrain_id` (<code>string</code>) — Terrain id.
    - `weight` (<code>integer</code>) — Positive weight.
- **Returns**
    - [<code>RegionTerrainFurnitureDefinition</code>](#regionterrainfurnituredefinition) — self

<!-- ccb-lua-function:RegionTerrainFurnitureDefinition.ter_id -->
#### `RegionTerrainFurnitureDefinition:ter_id(value)` {#regionterrainfurnituredefinition-ter_id}

Perform the ter id operation on `RegionTerrainFurnitureDefinition`.

- **Parameters**
    - `value` (<code>string</code>) — Value for value.
- **Returns**
    - [<code>RegionTerrainFurnitureDefinition</code>](#regionterrainfurnituredefinition) — self

### `RequirementDefinition` {#requirementdefinition}

<!-- ccb-lua-class:RequirementDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:2117</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2117)

Data structure for requirement definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |

**Functions & Methods (7):**

<!-- ccb-lua-function:RequirementDefinition.component -->
#### `RequirementDefinition:component(item_id, count, requirement)` {#requirementdefinition-component}

Perform the component operation on `RequirementDefinition`.

- **Parameters**
    - `item_id` (<code>string</code>) — Value for item id.
    - `count` (<code>integer</code>) — Value for count.
    - `requirement` (<code>boolean</code>, optional) — Treat `item_id` as another native Requirement id.
- **Returns**
    - [<code>RequirementDefinition</code>](#requirementdefinition) — self

<!-- ccb-lua-function:RequirementDefinition.component_any -->
#### `RequirementDefinition:component_any(choices)` {#requirementdefinition-component_any}

Perform the component any operation on `RequirementDefinition`.

- **Parameters**
    - `choices` (<code>RequirementAlternative[]</code>) — Nonempty dense one-based array.
- **Returns**
    - [<code>RequirementDefinition</code>](#requirementdefinition) — self

<!-- ccb-lua-function:RequirementDefinition.quality -->
#### `RequirementDefinition:quality(quality_id, level, count)` {#requirementdefinition-quality}

Perform the quality operation on `RequirementDefinition`.

- **Parameters**
    - `quality_id` (<code>string</code>) — Value for quality id.
    - `level` (<code>integer</code>) — Value for level.
    - `count` (<code>integer</code>) — Value for count.
- **Returns**
    - [<code>RequirementDefinition</code>](#requirementdefinition) — self

<!-- ccb-lua-function:RequirementDefinition.quality_any -->
#### `RequirementDefinition:quality_any(choices)` {#requirementdefinition-quality_any}

Perform the quality any operation on `RequirementDefinition`.

- **Parameters**
    - `choices` (<code>RequirementQualityAlternative[]</code>) — Nonempty dense one-based array.
- **Returns**
    - [<code>RequirementDefinition</code>](#requirementdefinition) — self

<!-- ccb-lua-function:RequirementDefinition.tool -->
#### `RequirementDefinition:tool(item_id, count, requirement)` {#requirementdefinition-tool}

Perform the tool operation on `RequirementDefinition`.

- **Parameters**
    - `item_id` (<code>string</code>) — Value for item id.
    - `count` (<code>integer</code>) — Positive non-consuming instance count.
    - `requirement` (<code>boolean</code>, optional) — Treat `item_id` as another native Requirement id.
- **Returns**
    - [<code>RequirementDefinition</code>](#requirementdefinition) — self

<!-- ccb-lua-function:RequirementDefinition.tool_any -->
#### `RequirementDefinition:tool_any(choices)` {#requirementdefinition-tool_any}

Perform the tool any operation on `RequirementDefinition`.

- **Parameters**
    - `choices` (<code>RecipeToolAlternative[]</code>) — Nonempty dense one-based array.
- **Returns**
    - [<code>RequirementDefinition</code>](#requirementdefinition) — self

<!-- ccb-lua-function:RequirementDefinition.tool_charges -->
#### `RequirementDefinition:tool_charges(item_id, charges, requirement)` {#requirementdefinition-tool_charges}

Perform the tool charges operation on `RequirementDefinition`.

- **Parameters**
    - `item_id` (<code>string</code>) — Value for item id.
    - `charges` (<code>integer</code>) — Positive charge count consumed.
    - `requirement` (<code>boolean</code>, optional) — Treat `item_id` as another native Requirement id.
- **Returns**
    - [<code>RequirementDefinition</code>](#requirementdefinition) — self

### `ScenarioDefinition` {#scenariodefinition}

<!-- ccb-lua-class:ScenarioDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:2243</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2243)

Data structure for scenario definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |

**Functions & Methods (8):**

<!-- ccb-lua-function:ScenarioDefinition.allowed_trait -->
#### `ScenarioDefinition:allowed_trait(trait_id)` {#scenariodefinition-allowed_trait}

Perform the allowed trait operation on `ScenarioDefinition`.

- **Parameters**
    - `trait_id` (<code>string</code>) — Native trait id allowed for this scenario.
- **Returns**
    - [<code>ScenarioDefinition</code>](#scenariodefinition) — self

<!-- ccb-lua-function:ScenarioDefinition.flag -->
#### `ScenarioDefinition:flag(name)` {#scenariodefinition-flag}

Perform the flag operation on `ScenarioDefinition`.

- **Parameters**
    - `name` (<code>string</code>) — Scenario flag name.
- **Returns**
    - [<code>ScenarioDefinition</code>](#scenariodefinition) — self

<!-- ccb-lua-function:ScenarioDefinition.forbidden_trait -->
#### `ScenarioDefinition:forbidden_trait(trait_id)` {#scenariodefinition-forbidden_trait}

Perform the forbidden trait operation on `ScenarioDefinition`.

- **Parameters**
    - `trait_id` (<code>string</code>) — Native trait id forbidden by this scenario.
- **Returns**
    - [<code>ScenarioDefinition</code>](#scenariodefinition) — self

<!-- ccb-lua-function:ScenarioDefinition.forced_trait -->
#### `ScenarioDefinition:forced_trait(trait_id)` {#scenariodefinition-forced_trait}

Perform the forced trait operation on `ScenarioDefinition`.

- **Parameters**
    - `trait_id` (<code>string</code>) — Native trait id forced by this scenario.
- **Returns**
    - [<code>ScenarioDefinition</code>](#scenariodefinition) — self

<!-- ccb-lua-function:ScenarioDefinition.location -->
#### `ScenarioDefinition:location(location_id)` {#scenariodefinition-location}

Perform the location operation on `ScenarioDefinition`.

- **Parameters**
    - `location_id` (<code>string</code>) — Native start-location id.
- **Returns**
    - [<code>ScenarioDefinition</code>](#scenariodefinition) — self

<!-- ccb-lua-function:ScenarioDefinition.on_start -->
#### `ScenarioDefinition:on_start(handler_id)` {#scenariodefinition-on_start}

Perform the on start operation on `ScenarioDefinition`.

- **Parameters**
    - `handler_id` (<code>string</code>) — Value for handler id.
- **Returns**
    - [<code>ScenarioDefinition</code>](#scenariodefinition) — self

<!-- ccb-lua-function:ScenarioDefinition.profession -->
#### `ScenarioDefinition:profession(profession_id)` {#scenariodefinition-profession}

Perform the profession operation on `ScenarioDefinition`.

- **Parameters**
    - `profession_id` (<code>string</code>) — Native profession id.
- **Returns**
    - [<code>ScenarioDefinition</code>](#scenariodefinition) — self

<!-- ccb-lua-function:ScenarioDefinition.requirement -->
#### `ScenarioDefinition:requirement(achievement_id)` {#scenariodefinition-requirement}

Perform the requirement operation on `ScenarioDefinition`.

- **Parameters**
    - `achievement_id` (<code>string</code>) — Native achievement id required to unlock the scenario.
- **Returns**
    - [<code>ScenarioDefinition</code>](#scenariodefinition) — self

### `ScentTypeDefinition` {#scenttypedefinition}

<!-- ccb-lua-class:ScentTypeDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:2185</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2185)

Data structure for scent type definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |

**Functions & Methods (1):**

<!-- ccb-lua-function:ScentTypeDefinition.receptive_species -->
#### `ScentTypeDefinition:receptive_species(species_id)` {#scenttypedefinition-receptive_species}

Perform the receptive species operation on `ScentTypeDefinition`.

- **Parameters**
    - `species_id` (<code>string</code>) — Native monster-species id that can perceive this scent.
- **Returns**
    - [<code>ScentTypeDefinition</code>](#scenttypedefinition) — self

### `ShopkeeperDefinition` {#shopkeeperdefinition}

<!-- ccb-lua-class:ShopkeeperDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:4960</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4960)

Data structure for shopkeeper definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |

**Functions & Methods (1):**

<!-- ccb-lua-function:ShopkeeperDefinition.entry -->
#### `ShopkeeperDefinition:entry(item, category, item_group, message, rate, condition_handler)` {#shopkeeperdefinition-entry}

Perform the entry operation on `ShopkeeperDefinition`.

- **Parameters**
    - `item` (<code>string</code>) — Item id matched by this entry.
    - `category` (<code>string</code>) — Item-category id matched by this entry.
    - `item_group` (<code>string</code>) — Item-group id matched by this entry.
    - `message` (<code>string|LocalizedText</code>) — Message shown when the entry matches.
    - `rate` (<code>integer</code>, optional) — Optional consumption rate override for ShopkeeperConsumptionRates entries.
    - `condition_handler` (<code>string</code>, optional) — Optional predicate receiving CcbNpcShopConditionContext.
- **Returns**
    - [<code>ShopkeeperDefinition</code>](#shopkeeperdefinition) — self

### `SkillDefinition` {#skilldefinition}

<!-- ccb-lua-class:SkillDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:6154</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6154)

Data structure for skill definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |

**Functions & Methods (8):**

<!-- ccb-lua-function:SkillDefinition.attack_time -->
#### `SkillDefinition:attack_time(minimum, base, reduction_per_level)` {#skilldefinition-attack_time}

Perform the attack time operation on `SkillDefinition`.

- **Parameters**
    - `minimum` (<code>integer</code>) — Non-negative absolute minimum attack time.
    - `base` (<code>integer</code>) — Base attack time, no lower than minimum.
    - `reduction_per_level` (<code>integer</code>) — Non-negative reduction per level.
- **Returns**
    - [<code>SkillDefinition</code>](#skilldefinition) — self

<!-- ccb-lua-function:SkillDefinition.companion_practice -->
#### `SkillDefinition:companion_practice(practice_id, weight)` {#skilldefinition-companion_practice}

Perform the companion practice operation on `SkillDefinition`.

- **Parameters**
    - `practice_id` (<code>string</code>) — Companion-practice category.
    - `weight` (<code>integer</code>) — Native weighting value.
- **Returns**
    - [<code>SkillDefinition</code>](#skilldefinition) — self

<!-- ccb-lua-function:SkillDefinition.companion_rank_factors -->
#### `SkillDefinition:companion_rank_factors(combat, survival, industry)` {#skilldefinition-companion_rank_factors}

Perform the companion rank factors operation on `SkillDefinition`.

- **Parameters**
    - `combat` (<code>integer</code>) — Value for combat.
    - `survival` (<code>integer</code>) — Value for survival.
    - `industry` (<code>integer</code>) — Value for industry.
- **Returns**
    - [<code>SkillDefinition</code>](#skilldefinition) — self

<!-- ccb-lua-function:SkillDefinition.level_description -->
#### `SkillDefinition:level_description(level, theory, practice)` {#skilldefinition-level_description}

matching the legacy independent theory/practice maps.

- **Parameters**
    - `level` (<code>integer</code>) — Level from zero through the native skill maximum.
    - `theory` (<code>string|LocalizedText</code>) — Theory-level description; plural text is rejected.
    - `practice` (<code>string|LocalizedText</code>, optional) — Practical-level description; plural text is rejected. Omitted means theory-only,
- **Returns**
    - [<code>SkillDefinition</code>](#skilldefinition) — self

<!-- ccb-lua-function:SkillDefinition.level_description_practice -->
#### `SkillDefinition:level_description_practice(level, practice)` {#skilldefinition-level_description_practice}

Perform the level description practice operation on `SkillDefinition`.

- **Parameters**
    - `level` (<code>integer</code>) — Level from zero through the native skill maximum.
    - `practice` (<code>string|LocalizedText</code>) — Practical-level description for a practice-only level; plural text is rejected.
- **Returns**
    - [<code>SkillDefinition</code>](#skilldefinition) — self

<!-- ccb-lua-function:SkillDefinition.requires_all_trait -->
#### `SkillDefinition:requires_all_trait(trait_id)` {#skilldefinition-requires_all_trait}

Perform the requires all trait operation on `SkillDefinition`.

- **Parameters**
    - `trait_id` (<code>string</code>) — Trait that must be present.
- **Returns**
    - [<code>SkillDefinition</code>](#skilldefinition) — self

<!-- ccb-lua-function:SkillDefinition.requires_any_trait -->
#### `SkillDefinition:requires_any_trait(trait_id)` {#skilldefinition-requires_any_trait}

Perform the requires any trait operation on `SkillDefinition`.

- **Parameters**
    - `trait_id` (<code>string</code>) — One alternative trait that permits use.
- **Returns**
    - [<code>SkillDefinition</code>](#skilldefinition) — self

<!-- ccb-lua-function:SkillDefinition.tag -->
#### `SkillDefinition:tag(tag)` {#skilldefinition-tag}

Perform the tag operation on `SkillDefinition`.

- **Parameters**
    - `tag` (<code>string</code>) — Native skill tag such as `combat_skill` or `contextual_skill`.
- **Returns**
    - [<code>SkillDefinition</code>](#skilldefinition) — self

### `SnippetCategoryDefinition` {#snippetcategorydefinition}

<!-- ccb-lua-class:SnippetCategoryDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:4187</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4187)

Data structure for snippet category definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |

**Functions & Methods (2):**

<!-- ccb-lua-function:SnippetCategoryDefinition.entry -->
#### `SnippetCategoryDefinition:entry(options)` {#snippetcategorydefinition-entry}

Perform the entry operation on `SnippetCategoryDefinition`.

- **Parameters**
    - `options` ([<code>SnippetEntryOptions</code>](class-index.md#snippetentryoptions)) — Value for options.
- **Returns**
    - [<code>SnippetCategoryDefinition</code>](#snippetcategorydefinition) — self

<!-- ccb-lua-function:SnippetCategoryDefinition.text -->
#### `SnippetCategoryDefinition:text(text, weight)` {#snippetcategorydefinition-text}

Perform the text operation on `SnippetCategoryDefinition`.

- **Parameters**
    - `text` (<code>string|LocalizedText</code>) — Player-facing anonymous snippet text. An explicit empty string participates in selection; plural text is rejected.
    - `weight` (<code>integer</code>, optional) — Positive selection weight; defaults to 1.
- **Returns**
    - [<code>SnippetCategoryDefinition</code>](#snippetcategorydefinition) — self

### `SoundEffectDefinition` {#soundeffectdefinition}

<!-- ccb-lua-class:SoundEffectDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:4221</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4221)

Data structure for sound effect definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |

**Functions & Methods (1):**

<!-- ccb-lua-function:SoundEffectDefinition.file -->
#### `SoundEffectDefinition:file(relative_file)` {#soundeffectdefinition-file}

Perform the file operation on `SoundEffectDefinition`.

- **Parameters**
    - `relative_file` (<code>string</code>) — Sound file relative to the active soundpack; absolute and parent-traversing paths are rejected.
- **Returns**
    - [<code>SoundEffectDefinition</code>](#soundeffectdefinition) — self

### `SpeciesDefinition` {#speciesdefinition}

<!-- ccb-lua-class:SpeciesDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:3302</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3302)

Data structure for species definition.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |
| <code>description</code> | <code>fun(self:SpeciesDefinition, text:string&#124;LocalizedText):SpeciesDefinition</code> | Translatable text for description. |
| <code>footsteps</code> | <code>fun(self:SpeciesDefinition, text:string&#124;LocalizedText):SpeciesDefinition</code> | Translatable text for footsteps. |

**Functions & Methods (4):**

<!-- ccb-lua-function:SpeciesDefinition.anger -->
#### `SpeciesDefinition:anger(trigger)` {#speciesdefinition-anger}

Perform the anger operation on `SpeciesDefinition`.

- **Parameters**
    - `trigger` (<code>&#x27;STALK&#x27;|&#x27;PLAYER_WEAK&#x27;|&#x27;PLAYER_CLOSE&#x27;|&#x27;HOSTILE_SEEN&#x27;|&#x27;HURT&#x27;|&#x27;FIRE&#x27;|&#x27;FRIEND_DIED&#x27;|&#x27;FRIEND_ATTACKED&#x27;|&#x27;SOUND&#x27;|&#x27;PLAYER_NEAR_BABY&#x27;|&#x27;MATING_SEASON&#x27;|&#x27;BRIGHT_LIGHT&#x27;</code>) — Value for trigger.
- **Returns**
    - [<code>SpeciesDefinition</code>](#speciesdefinition) — self

<!-- ccb-lua-function:SpeciesDefinition.fear -->
#### `SpeciesDefinition:fear(trigger)` {#speciesdefinition-fear}

Perform the fear operation on `SpeciesDefinition`.

- **Parameters**
    - `trigger` (<code>&#x27;STALK&#x27;|&#x27;PLAYER_WEAK&#x27;|&#x27;PLAYER_CLOSE&#x27;|&#x27;HOSTILE_SEEN&#x27;|&#x27;HURT&#x27;|&#x27;FIRE&#x27;|&#x27;FRIEND_DIED&#x27;|&#x27;FRIEND_ATTACKED&#x27;|&#x27;SOUND&#x27;|&#x27;PLAYER_NEAR_BABY&#x27;|&#x27;MATING_SEASON&#x27;|&#x27;BRIGHT_LIGHT&#x27;</code>) — Value for trigger.
- **Returns**
    - [<code>SpeciesDefinition</code>](#speciesdefinition) — self

<!-- ccb-lua-function:SpeciesDefinition.flag -->
#### `SpeciesDefinition:flag(flag_id)` {#speciesdefinition-flag}

Perform the flag operation on `SpeciesDefinition`.

- **Parameters**
    - `flag_id` (<code>string</code>) — Native MonsterFlag id inherited by every monster in the species.
- **Returns**
    - [<code>SpeciesDefinition</code>](#speciesdefinition) — self

<!-- ccb-lua-function:SpeciesDefinition.placate -->
#### `SpeciesDefinition:placate(trigger)` {#speciesdefinition-placate}

Perform the placate operation on `SpeciesDefinition`.

- **Parameters**
    - `trigger` (<code>&#x27;STALK&#x27;|&#x27;PLAYER_WEAK&#x27;|&#x27;PLAYER_CLOSE&#x27;|&#x27;HOSTILE_SEEN&#x27;|&#x27;HURT&#x27;|&#x27;FIRE&#x27;|&#x27;FRIEND_DIED&#x27;|&#x27;FRIEND_ATTACKED&#x27;|&#x27;SOUND&#x27;|&#x27;PLAYER_NEAR_BABY&#x27;|&#x27;MATING_SEASON&#x27;|&#x27;BRIGHT_LIGHT&#x27;</code>) — Value for trigger.
- **Returns**
    - [<code>SpeciesDefinition</code>](#speciesdefinition) — self

### `SpeechPoolDefinition` {#speechpooldefinition}

<!-- ccb-lua-class:SpeechPoolDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:4072</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4072)

Data structure for speech pool definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |

**Functions & Methods (1):**

<!-- ccb-lua-function:SpeechPoolDefinition.line -->
#### `SpeechPoolDefinition:line(sound, volume)` {#speechpooldefinition-line}

Perform the line operation on `SpeechPoolDefinition`.

- **Parameters**
    - `sound` (<code>string|LocalizedText</code>) — Player-facing speech text or sound description; plural text is rejected.
    - `volume` (<code>integer</code>) — Signed native sound volume.
- **Returns**
    - [<code>SpeechPoolDefinition</code>](#speechpooldefinition) — self

### `SpeedDescriptionDefinition` {#speeddescriptiondefinition}

<!-- ccb-lua-class:SpeedDescriptionDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:2352</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2352)

Data structure for speed description definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |

**Functions & Methods (1):**

<!-- ccb-lua-function:SpeedDescriptionDefinition.value -->
#### `SpeedDescriptionDefinition:value(threshold, descriptions)` {#speeddescriptiondefinition-value}

Perform the value operation on `SpeedDescriptionDefinition`.

- **Parameters**
    - `threshold` (<code>number</code>) — Finite non-negative relative-speed threshold.
    - `descriptions` (<code>string[]</code>) — Dense non-empty list of alternative player-facing descriptions.
- **Returns**
    - [<code>SpeedDescriptionDefinition</code>](#speeddescriptiondefinition) — self

### `StartLocationDefinition` {#startlocationdefinition}

<!-- ccb-lua-class:StartLocationDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:3852</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3852)

Data structure for start location definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |

**Functions & Methods (5):**

<!-- ccb-lua-function:StartLocationDefinition.city_distance -->
#### `StartLocationDefinition:city_distance(minimum, maximum)` {#startlocationdefinition-city_distance}

Perform the city distance operation on `StartLocationDefinition`.

- **Parameters**
    - `minimum` (<code>integer</code>) — Non-negative minimum distance from a city edge.
    - `maximum` (<code>integer</code>) — Maximum distance no smaller than minimum.
- **Returns**
    - [<code>StartLocationDefinition</code>](#startlocationdefinition) — self

<!-- ccb-lua-function:StartLocationDefinition.city_size -->
#### `StartLocationDefinition:city_size(minimum, maximum)` {#startlocationdefinition-city_size}

Perform the city size operation on `StartLocationDefinition`.

- **Parameters**
    - `minimum` (<code>integer</code>) — Non-negative minimum city size.
    - `maximum` (<code>integer</code>) — Maximum city size no smaller than minimum.
- **Returns**
    - [<code>StartLocationDefinition</code>](#startlocationdefinition) — self

<!-- ccb-lua-function:StartLocationDefinition.flag -->
#### `StartLocationDefinition:flag(flag_id)` {#startlocationdefinition-flag}

Perform the flag operation on `StartLocationDefinition`.

- **Parameters**
    - `flag_id` (<code>string</code>) — Native start-placement flag.
- **Returns**
    - [<code>StartLocationDefinition</code>](#startlocationdefinition) — self

<!-- ccb-lua-function:StartLocationDefinition.terrain -->
#### `StartLocationDefinition:terrain(terrain_id, options)` {#startlocationdefinition-terrain}

Perform the terrain operation on `StartLocationDefinition`.

- **Parameters**
    - `terrain_id` (<code>string</code>) — Native overmap terrain or type selector.
    - `options` ([<code>StartLocationTerrainOptions</code>](class-index.md#startlocationterrainoptions), optional) — Value for options.
- **Returns**
    - [<code>StartLocationDefinition</code>](#startlocationdefinition) — self

<!-- ccb-lua-function:StartLocationDefinition.z_levels -->
#### `StartLocationDefinition:z_levels(minimum, maximum)` {#startlocationdefinition-z_levels}

Perform the z levels operation on `StartLocationDefinition`.

- **Parameters**
    - `minimum` (<code>integer</code>) — Minimum native overmap z level.
    - `maximum` (<code>integer</code>) — Maximum native overmap z level.
- **Returns**
    - [<code>StartLocationDefinition</code>](#startlocationdefinition) — self

### `SubBodyPartDefinition` {#subbodypartdefinition}

<!-- ccb-lua-class:SubBodyPartDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:2879</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2879)

Data structure for sub body part definition.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |
| <code>name</code> | <code>fun(self:SubBodyPartDefinition, text:string&#124;LocalizedText):SubBodyPartDefinition</code> | Translatable text for name. |
| <code>plural_name</code> | <code>fun(self:SubBodyPartDefinition, text:string&#124;LocalizedText):SubBodyPartDefinition</code> | Translatable text for plural name. |

**Functions & Methods (2):**

<!-- ccb-lua-function:SubBodyPartDefinition.location_under -->
#### `SubBodyPartDefinition:location_under(sub_body_part_id)` {#subbodypartdefinition-location_under}

Perform the location under operation on `SubBodyPartDefinition`.

- **Parameters**
    - `sub_body_part_id` (<code>string</code>) — Existing or same-transaction lower location.
- **Returns**
    - [<code>SubBodyPartDefinition</code>](#subbodypartdefinition) — self

<!-- ccb-lua-function:SubBodyPartDefinition.unarmed_damage -->
#### `SubBodyPartDefinition:unarmed_damage(damage_type, amount)` {#subbodypartdefinition-unarmed_damage}

Perform the unarmed damage operation on `SubBodyPartDefinition`.

- **Parameters**
    - `damage_type` (<code>string</code>) — Value for damage type.
    - `amount` (<code>number</code>) — Value for amount.
- **Returns**
    - [<code>SubBodyPartDefinition</code>](#subbodypartdefinition) — self

### `TechniqueDefinition` {#techniquedefinition}

<!-- ccb-lua-class:TechniqueDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:4404</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4404)

Data structure for technique definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |

**Functions & Methods (12):**

<!-- ccb-lua-function:TechniqueDefinition.accuracy_bonus -->
#### `TechniqueDefinition:accuracy_bonus(bonus)` {#techniquedefinition-accuracy_bonus}

Perform the accuracy bonus operation on `TechniqueDefinition`.

- **Parameters**
    - `bonus` (<code>number</code>) — Finite accuracy adjustment in [-20, 20].
- **Returns**
    - [<code>TechniqueDefinition</code>](#techniquedefinition) — self

<!-- ccb-lua-function:TechniqueDefinition.active_when -->
#### `TechniqueDefinition:active_when(handler_id)` {#techniquedefinition-active_when}

Perform the active when operation on `TechniqueDefinition`.

- **Parameters**
    - `handler_id` (<code>string</code>) — Named Lua handler that receives a CcbTechniqueConditionPayload and returns one boolean.
- **Returns**
    - [<code>TechniqueDefinition</code>](#techniquedefinition) — self

<!-- ccb-lua-function:TechniqueDefinition.attack_vector -->
#### `TechniqueDefinition:attack_vector(attack_vector_id)` {#techniquedefinition-attack_vector}

Perform the attack vector operation on `TechniqueDefinition`.

- **Parameters**
    - `attack_vector_id` (<code>string</code>) — Native attack-vector id.
- **Returns**
    - [<code>TechniqueDefinition</code>](#techniquedefinition) — self

<!-- ccb-lua-function:TechniqueDefinition.charge_damage -->
#### `TechniqueDefinition:charge_damage(handler_id)` {#techniquedefinition-charge_damage}

Perform the charge damage operation on `TechniqueDefinition`.

- **Parameters**
    - `handler_id` (<code>string</code>) — Named handler receiving CcbMountedChargeDamagePayload and returning one finite number. Invoked before the native mounted-charge melee attack, only after movement with positive mount speed. Other attacks do not invoke it.
- **Returns**
    - [<code>TechniqueDefinition</code>](#techniquedefinition) — self

<!-- ccb-lua-function:TechniqueDefinition.cooldown_duration -->
#### `TechniqueDefinition:cooldown_duration(handler_id)` {#techniquedefinition-cooldown_duration}

Perform the cooldown duration operation on `TechniqueDefinition`.

- **Parameters**
    - `handler_id` (<code>string</code>) — Value for handler id.
- **Returns**
    - [<code>TechniqueDefinition</code>](#techniquedefinition)

<!-- ccb-lua-function:TechniqueDefinition.damage_multiplier -->
#### `TechniqueDefinition:damage_multiplier(damage_type, multiplier)` {#techniquedefinition-damage_multiplier}

Perform the damage multiplier operation on `TechniqueDefinition`.

- **Parameters**
    - `damage_type` (<code>string</code>) — Native damage type id.
    - `multiplier` (<code>number</code>) — Finite value in (0, 10]; replaces the previous multiplier for this damage type.
- **Returns**
    - [<code>TechniqueDefinition</code>](#techniquedefinition) — self

<!-- ccb-lua-function:TechniqueDefinition.flag -->
#### `TechniqueDefinition:flag(flag_id)` {#techniquedefinition-flag}

Perform the flag operation on `TechniqueDefinition`.

- **Parameters**
    - `flag_id` (<code>string</code>) — Native technique flag id.
- **Returns**
    - [<code>TechniqueDefinition</code>](#techniquedefinition) — self

<!-- ccb-lua-function:TechniqueDefinition.move_cost_multiplier -->
#### `TechniqueDefinition:move_cost_multiplier(multiplier)` {#techniquedefinition-move_cost_multiplier}

Perform the move cost multiplier operation on `TechniqueDefinition`.

- **Parameters**
    - `multiplier` (<code>number</code>) — Finite value in (0, 10].
- **Returns**
    - [<code>TechniqueDefinition</code>](#techniquedefinition) — self

<!-- ccb-lua-function:TechniqueDefinition.on_apply -->
#### `TechniqueDefinition:on_apply(handler_id)` {#techniquedefinition-on_apply}

Perform the on apply operation on `TechniqueDefinition`.

- **Parameters**
    - `handler_id` (<code>string</code>) — Named handler receiving CcbTechniqueApplicationContext.
- **Returns**
    - [<code>TechniqueDefinition</code>](#techniquedefinition) — self

<!-- ccb-lua-function:TechniqueDefinition.requires_skill -->
#### `TechniqueDefinition:requires_skill(skill_id, level)` {#techniquedefinition-requires_skill}

Perform the requires skill operation on `TechniqueDefinition`.

- **Parameters**
    - `skill_id` (<code>string</code>) — Native skill id.
    - `level` (<code>integer</code>) — Non-negative minimum skill level.
- **Returns**
    - [<code>TechniqueDefinition</code>](#techniquedefinition) — self

<!-- ccb-lua-function:TechniqueDefinition.style -->
#### `TechniqueDefinition:style(style_id)` {#techniquedefinition-style}

Perform the style operation on `TechniqueDefinition`.

- **Parameters**
    - `style_id` (<code>string</code>) — Existing or locally staged martial-art style. Appends this technique without replacing style buffs or requirements; rolls back with the content transaction.
- **Returns**
    - [<code>TechniqueDefinition</code>](#techniquedefinition) — self

<!-- ccb-lua-function:TechniqueDefinition.weapon_category -->
#### `TechniqueDefinition:weapon_category(category_id)` {#techniquedefinition-weapon_category}

Perform the weapon category operation on `TechniqueDefinition`.

- **Parameters**
    - `category_id` (<code>string</code>) — Native weapon category; multiple categories are alternatives.
- **Returns**
    - [<code>TechniqueDefinition</code>](#techniquedefinition) — self

### `TerrainDefinition` {#terraindefinition}

<!-- ccb-lua-class:TerrainDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:4688</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4688)

Data structure for terrain definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |

**Functions & Methods (2):**

<!-- ccb-lua-function:TerrainDefinition.flag -->
#### `TerrainDefinition:flag(flag_id)` {#terraindefinition-flag}

Perform the flag operation on `TerrainDefinition`.

- **Parameters**
    - `flag_id` (<code>string</code>) — Native terrain flag id.
- **Returns**
    - [<code>TerrainDefinition</code>](#terraindefinition) — self

<!-- ccb-lua-function:TerrainDefinition.on_examine -->
#### `TerrainDefinition:on_examine(handler_id)` {#terraindefinition-on_examine}

Perform the on examine operation on `TerrainDefinition`.

- **Parameters**
    - `handler_id` (<code>string</code>) — Value for handler id.
- **Returns**
    - [<code>TerrainDefinition</code>](#terraindefinition) — self

### `ToolQualityDefinition` {#toolqualitydefinition}

<!-- ccb-lua-class:ToolQualityDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:6127</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6127)

Data structure for tool quality definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |

**Functions & Methods (1):**

<!-- ccb-lua-function:ToolQualityDefinition.usage -->
#### `ToolQualityDefinition:usage(level, text)` {#toolqualitydefinition-usage}

Perform the usage operation on `ToolQualityDefinition`.

- **Parameters**
    - `level` (<code>integer</code>) — Non-negative quality level.
    - `text` (<code>string</code>) — Player-facing usage description.
- **Returns**
    - [<code>ToolQualityDefinition</code>](#toolqualitydefinition) — self

### `TraitGroupDefinition` {#traitgroupdefinition}

<!-- ccb-lua-class:TraitGroupDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:4917</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4917)

Data structure for trait group definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |

**Functions & Methods (2):**

<!-- ccb-lua-function:TraitGroupDefinition.group -->
#### `TraitGroupDefinition:group(group_id, weight)` {#traitgroupdefinition-group}

Perform the group operation on `TraitGroupDefinition`.

- **Parameters**
    - `group_id` (<code>string</code>) — Existing trait-group id.
    - `weight` (<code>integer</code>) — Positive weight.
- **Returns**
    - [<code>TraitGroupDefinition</code>](#traitgroupdefinition) — self

<!-- ccb-lua-function:TraitGroupDefinition.trait -->
#### `TraitGroupDefinition:trait(trait_id, weight, variant)` {#traitgroupdefinition-trait}

Perform the trait operation on `TraitGroupDefinition`.

- **Parameters**
    - `trait_id` (<code>string</code>) — Native trait id weighted by this group.
    - `weight` (<code>integer</code>) — Positive weight.
    - `variant` (<code>string</code>, optional) — Native mutation variant id.
- **Returns**
    - [<code>TraitGroupDefinition</code>](#traitgroupdefinition) — self

### `TrapDefinition` {#trapdefinition}

<!-- ccb-lua-class:TrapDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:4532</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4532)

Data structure for trap definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |

**Functions & Methods (3):**

<!-- ccb-lua-function:TrapDefinition.drop -->
#### `TrapDefinition:drop(item_id, quantity, charges)` {#trapdefinition-drop}

Perform the drop operation on `TrapDefinition`.

- **Parameters**
    - `item_id` (<code>string</code>) — Native item id dropped by disassembly.
    - `quantity` (<code>integer</code>, optional) — Positive quantity; defaults to 1.
    - `charges` (<code>integer</code>, optional) — Positive charges; defaults to 1.
- **Returns**
    - [<code>TrapDefinition</code>](#trapdefinition) — self

<!-- ccb-lua-function:TrapDefinition.flag -->
#### `TrapDefinition:flag(flag_id)` {#trapdefinition-flag}

CONSUME_ON_TRIGGER removes the trap after a handled Lua trigger or a successful native action.

- **Parameters**
    - `flag_id` (<code>string</code>) — Native trap flag id.
- **Returns**
    - [<code>TrapDefinition</code>](#trapdefinition) — self

<!-- ccb-lua-function:TrapDefinition.on_trigger -->
#### `TrapDefinition:on_trigger(handler_id)` {#trapdefinition-on_trigger}

Perform the on trigger operation on `TrapDefinition`.

- **Parameters**
    - `handler_id` (<code>string</code>) — Named handler receiving CcbTrapTriggerContext. Return true to continue with the native action, or false/nil to mark the trigger as handled.
- **Returns**
    - [<code>TrapDefinition</code>](#trapdefinition) — self

### `VehicleColorPaletteDefinition` {#vehiclecolorpalettedefinition}

<!-- ccb-lua-class:VehicleColorPaletteDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:2283</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2283)

Data structure for vehicle color palette definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |

**Functions & Methods (1):**

<!-- ccb-lua-function:VehicleColorPaletteDefinition.group -->
#### `VehicleColorPaletteDefinition:group(fuzzy_ids, colors)` {#vehiclecolorpalettedefinition-group}

Perform the group operation on `VehicleColorPaletteDefinition`.

- **Parameters**
    - `fuzzy_ids` (<code>string[]</code>) — Dense array of fuzzy part-id prefixes mapped to this color group.
    - `colors` (<code>table[]</code>) — Dense array of { color_name, positive_weight } pairs for this group.
- **Returns**
    - [<code>VehicleColorPaletteDefinition</code>](#vehiclecolorpalettedefinition) — self

### `VehicleGroupDefinition` {#vehiclegroupdefinition}

<!-- ccb-lua-class:VehicleGroupDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:3616</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3616)

Data structure for vehicle group definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |

**Functions & Methods (1):**

<!-- ccb-lua-function:VehicleGroupDefinition.vehicle -->
#### `VehicleGroupDefinition:vehicle(vehicle_id, weight)` {#vehiclegroupdefinition-vehicle}

Perform the vehicle operation on `VehicleGroupDefinition`.

- **Parameters**
    - `vehicle_id` (<code>string</code>) — Native vehicle prototype id.
    - `weight` (<code>integer</code>) — Positive selection weight.
- **Returns**
    - [<code>VehicleGroupDefinition</code>](#vehiclegroupdefinition) — self

### `VitaminDefinition` {#vitamindefinition}

<!-- ccb-lua-class:VitaminDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:6209</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6209)

Data structure for vitamin definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |

**Functions & Methods (5):**

<!-- ccb-lua-function:VitaminDefinition.decays_into -->
#### `VitaminDefinition:decays_into(vitamin_id, rate)` {#vitamindefinition-decays_into}

Perform the decays into operation on `VitaminDefinition`.

- **Parameters**
    - `vitamin_id` (<code>string</code>) — Value for vitamin id.
    - `rate` (<code>integer</code>) — Signed native proportion added to the other vitamin during consumption.
- **Returns**
    - [<code>VitaminDefinition</code>](#vitamindefinition) — self

<!-- ccb-lua-function:VitaminDefinition.deficiency_range -->
#### `VitaminDefinition:deficiency_range(start, finish)` {#vitamindefinition-deficiency_range}

Perform the deficiency range operation on `VitaminDefinition`.

- **Parameters**
    - `start` (<code>integer</code>) — Value for start.
    - `finish` (<code>integer</code>) — Value for finish.
- **Returns**
    - [<code>VitaminDefinition</code>](#vitamindefinition) — self

<!-- ccb-lua-function:VitaminDefinition.excess_range -->
#### `VitaminDefinition:excess_range(start, finish)` {#vitamindefinition-excess_range}

Perform the excess range operation on `VitaminDefinition`.

- **Parameters**
    - `start` (<code>integer</code>) — Value for start.
    - `finish` (<code>integer</code>) — Value for finish.
- **Returns**
    - [<code>VitaminDefinition</code>](#vitamindefinition) — self

<!-- ccb-lua-function:VitaminDefinition.flag -->
#### `VitaminDefinition:flag(flag)` {#vitamindefinition-flag}

Perform the flag operation on `VitaminDefinition`.

- **Parameters**
    - `flag` (<code>string</code>) — Value for flag.
- **Returns**
    - [<code>VitaminDefinition</code>](#vitamindefinition) — self

<!-- ccb-lua-function:VitaminDefinition.weight_micrograms -->
#### `VitaminDefinition:weight_micrograms(micrograms)` {#vitamindefinition-weight_micrograms}

Perform the weight micrograms operation on `VitaminDefinition`.

- **Parameters**
    - `micrograms` (<code>integer</code>) — Positive mass per unit.
- **Returns**
    - [<code>VitaminDefinition</code>](#vitamindefinition) — self

### `WeakpointSetDefinition` {#weakpointsetdefinition}

<!-- ccb-lua-class:WeakpointSetDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:2700</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2700)

Data structure for weakpoint set definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |

**Functions & Methods (6):**

<!-- ccb-lua-function:WeakpointSetDefinition.armor_multiplier -->
#### `WeakpointSetDefinition:armor_multiplier(weakpoint_id, damage_type, value)` {#weakpointsetdefinition-armor_multiplier}

Perform the armor multiplier operation on `WeakpointSetDefinition`.

- **Parameters**
    - `weakpoint_id` (<code>string</code>) — Value for weakpoint id.
    - `damage_type` (<code>string</code>) — Value for damage type.
    - `value` (<code>number</code>) — Value for value.
- **Returns**
    - [<code>WeakpointSetDefinition</code>](#weakpointsetdefinition) — self

<!-- ccb-lua-function:WeakpointSetDefinition.armor_penalty -->
#### `WeakpointSetDefinition:armor_penalty(weakpoint_id, damage_type, value)` {#weakpointsetdefinition-armor_penalty}

Perform the armor penalty operation on `WeakpointSetDefinition`.

- **Parameters**
    - `weakpoint_id` (<code>string</code>) — Value for weakpoint id.
    - `damage_type` (<code>string</code>) — Value for damage type.
    - `value` (<code>number</code>) — Value for value.
- **Returns**
    - [<code>WeakpointSetDefinition</code>](#weakpointsetdefinition) — self

<!-- ccb-lua-function:WeakpointSetDefinition.critical_multiplier -->
#### `WeakpointSetDefinition:critical_multiplier(weakpoint_id, damage_type, value)` {#weakpointsetdefinition-critical_multiplier}

Perform the critical multiplier operation on `WeakpointSetDefinition`.

- **Parameters**
    - `weakpoint_id` (<code>string</code>) — Value for weakpoint id.
    - `damage_type` (<code>string</code>) — Value for damage type.
    - `value` (<code>number</code>) — Value for value.
- **Returns**
    - [<code>WeakpointSetDefinition</code>](#weakpointsetdefinition) — self

<!-- ccb-lua-function:WeakpointSetDefinition.damage_multiplier -->
#### `WeakpointSetDefinition:damage_multiplier(weakpoint_id, damage_type, value)` {#weakpointsetdefinition-damage_multiplier}

Perform the damage multiplier operation on `WeakpointSetDefinition`.

- **Parameters**
    - `weakpoint_id` (<code>string</code>) — Value for weakpoint id.
    - `damage_type` (<code>string</code>) — Value for damage type.
    - `value` (<code>number</code>) — Value for value.
- **Returns**
    - [<code>WeakpointSetDefinition</code>](#weakpointsetdefinition) — self

<!-- ccb-lua-function:WeakpointSetDefinition.effect -->
#### `WeakpointSetDefinition:effect(weakpoint_id, options)` {#weakpointsetdefinition-effect}

Perform the effect operation on `WeakpointSetDefinition`.

- **Parameters**
    - `weakpoint_id` (<code>string</code>) — Value for weakpoint id.
    - `options` ([<code>WeakpointEffectOptions</code>](class-index.md#weakpointeffectoptions)) — Value for options.
- **Returns**
    - [<code>WeakpointSetDefinition</code>](#weakpointsetdefinition) — self

<!-- ccb-lua-function:WeakpointSetDefinition.weakpoint -->
#### `WeakpointSetDefinition:weakpoint(options)` {#weakpointsetdefinition-weakpoint}

Perform the weakpoint operation on `WeakpointSetDefinition`.

- **Parameters**
    - `options` ([<code>WeakpointDefinitionOptions</code>](#weakpointdefinitionoptions)) — Value for options.
- **Returns**
    - [<code>WeakpointSetDefinition</code>](#weakpointsetdefinition) — self

### `WeaponCategoryDefinition` {#weaponcategorydefinition}

<!-- ccb-lua-class:WeaponCategoryDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:6462</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6462)

Data structure for weapon category definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |

**Functions & Methods (1):**

<!-- ccb-lua-function:WeaponCategoryDefinition.proficiency -->
#### `WeaponCategoryDefinition:proficiency(proficiency_id)` {#weaponcategorydefinition-proficiency}

Perform the proficiency operation on `WeaponCategoryDefinition`.

- **Parameters**
    - `proficiency_id` (<code>string</code>) — Value for proficiency id.
- **Returns**
    - [<code>WeaponCategoryDefinition</code>](#weaponcategorydefinition) — self

### `WeatherGeneratorDefinition` {#weathergeneratordefinition}

<!-- ccb-lua-class:WeatherGeneratorDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:4868</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4868)

Data structure for weather generator definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |

**Functions & Methods (4):**

<!-- ccb-lua-function:WeatherGeneratorDefinition.blacklisted_weather -->
#### `WeatherGeneratorDefinition:blacklisted_weather(weather_id)` {#weathergeneratordefinition-blacklisted_weather}

Perform the blacklisted weather operation on `WeatherGeneratorDefinition`.

- **Parameters**
    - `weather_id` (<code>string</code>) — Weather type id excluded from this generator.
- **Returns**
    - [<code>WeatherGeneratorDefinition</code>](#weathergeneratordefinition) — self

<!-- ccb-lua-function:WeatherGeneratorDefinition.clear_blacklist -->
#### `WeatherGeneratorDefinition:clear_blacklist()` {#weathergeneratordefinition-clear_blacklist}

Replace the inherited blacklist with an empty list; subsequent blacklisted_weather calls append.

- **Parameters**
    - None
- **Returns**
    - [<code>WeatherGeneratorDefinition</code>](#weathergeneratordefinition) — self

<!-- ccb-lua-function:WeatherGeneratorDefinition.clear_whitelist -->
#### `WeatherGeneratorDefinition:clear_whitelist()` {#weathergeneratordefinition-clear_whitelist}

Replace the inherited whitelist with an empty list; subsequent whitelisted_weather calls append.

- **Parameters**
    - None
- **Returns**
    - [<code>WeatherGeneratorDefinition</code>](#weathergeneratordefinition) — self

<!-- ccb-lua-function:WeatherGeneratorDefinition.whitelisted_weather -->
#### `WeatherGeneratorDefinition:whitelisted_weather(weather_id)` {#weathergeneratordefinition-whitelisted_weather}

Perform the whitelisted weather operation on `WeatherGeneratorDefinition`.

- **Parameters**
    - `weather_id` (<code>string</code>) — Weather type id forced into this generator.
- **Returns**
    - [<code>WeatherGeneratorDefinition</code>](#weathergeneratordefinition) — self

### `WeatherTypeDefinition` {#weathertypedefinition}

<!-- ccb-lua-class:WeatherTypeDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:4003</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4003)

Data structure for weather type definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |

**Functions & Methods (7):**

<!-- ccb-lua-function:WeatherTypeDefinition.animation -->
#### `WeatherTypeDefinition:animation(options)` {#weathertypedefinition-animation}

Perform the animation operation on `WeatherTypeDefinition`.

- **Parameters**
    - `options` ([<code>WeatherAnimationOptions</code>](class-index.md#weatheranimationoptions)) — Value for options.
- **Returns**
    - [<code>WeatherTypeDefinition</code>](#weathertypedefinition) — self

<!-- ccb-lua-function:WeatherTypeDefinition.condition -->
#### `WeatherTypeDefinition:condition(handler_id)` {#weathertypedefinition-condition}

Without a condition callback the weather is unconditional.

- **Parameters**
    - `handler_id` (<code>string</code>) — Named callback registered with ccb.runtime.handler; it must return one boolean.
- **Returns**
    - [<code>WeatherTypeDefinition</code>](#weathertypedefinition) — self

<!-- ccb-lua-function:WeatherTypeDefinition.debug_actions -->
#### `WeatherTypeDefinition:debug_actions(options)` {#weathertypedefinition-debug_actions}

Runs only for explicit selections in the debug weather menu, in leave-then-enter order. Normal weather changes do not invoke these actions. Callback errors are reported without falling through to legacy actions.

- **Parameters**
    - `options` ([<code>WeatherDebugActionsOptions</code>](class-index.md#weatherdebugactionsoptions)) — Value for options.
- **Returns**
    - [<code>WeatherTypeDefinition</code>](#weathertypedefinition) — self

<!-- ccb-lua-function:WeatherTypeDefinition.duration -->
#### `WeatherTypeDefinition:duration(minimum_turns, maximum_turns)` {#weathertypedefinition-duration}

Perform the duration operation on `WeatherTypeDefinition`.

- **Parameters**
    - `minimum_turns` (<code>integer</code>) — Positive minimum duration in game turns.
    - `maximum_turns` (<code>integer</code>) — Maximum duration no shorter than the minimum.
- **Returns**
    - [<code>WeatherTypeDefinition</code>](#weathertypedefinition) — self

<!-- ccb-lua-function:WeatherTypeDefinition.passive_effect -->
#### `WeatherTypeDefinition:passive_effect(options)` {#weathertypedefinition-passive_effect}

Perform the passive effect operation on `WeatherTypeDefinition`.

- **Parameters**
    - `options` ([<code>WeatherPassiveEffectOptions</code>](class-index.md#weatherpassiveeffectoptions)) — Value for options.
- **Returns**
    - [<code>WeatherTypeDefinition</code>](#weathertypedefinition) — self

<!-- ccb-lua-function:WeatherTypeDefinition.requires -->
#### `WeatherTypeDefinition:requires(weather_id)` {#weathertypedefinition-requires}

Perform the requires operation on `WeatherTypeDefinition`.

- **Parameters**
    - `weather_id` (<code>string</code>) — Native or same-transaction prerequisite weather id.
- **Returns**
    - [<code>WeatherTypeDefinition</code>](#weathertypedefinition) — self

<!-- ccb-lua-function:WeatherTypeDefinition.tint -->
#### `WeatherTypeDefinition:tint(options)` {#weathertypedefinition-tint}

Perform the tint operation on `WeatherTypeDefinition`.

- **Parameters**
    - `options` ([<code>WeatherTintOptions</code>](class-index.md#weathertintoptions)) — Value for options.
- **Returns**
    - [<code>WeatherTypeDefinition</code>](#weathertypedefinition) — self

### `WoundDefinition` {#wounddefinition}

<!-- ccb-lua-class:WoundDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:2908</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2908)

Data structure for wound definition.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |
| <code>name</code> | <code>fun(self:WoundDefinition, text:string&#124;LocalizedText):WoundDefinition</code> | Translatable text for name. |
| <code>plural_name</code> | <code>fun(self:WoundDefinition, text:string):WoundDefinition</code> | Callback function for plural name. |
| <code>description</code> | <code>fun(self:WoundDefinition, text:string&#124;LocalizedText):WoundDefinition</code> | Translatable text for description. |

**Functions & Methods (5):**

<!-- ccb-lua-function:WoundDefinition.damage_type -->
#### `WoundDefinition:damage_type(id)` {#wounddefinition-damage_type}

Perform the damage type operation on `WoundDefinition`.

- **Parameters**
    - `id` (<code>string</code>) — Existing or same-transaction DamageType id; each id may be added once.
- **Returns**
    - [<code>WoundDefinition</code>](#wounddefinition) — self

<!-- ccb-lua-function:WoundDefinition.forbid_body_part_type -->
#### `WoundDefinition:forbid_body_part_type(kind)` {#wounddefinition-forbid_body_part_type}

Forbid this body-part type during natural damage-selection candidate filtering.

- **Parameters**
    - `kind` (<code>&#x27;head&#x27;|&#x27;torso&#x27;|&#x27;sensor&#x27;|&#x27;mouth&#x27;|&#x27;arm&#x27;|&#x27;hand&#x27;|&#x27;leg&#x27;|&#x27;foot&#x27;|&#x27;wing&#x27;|&#x27;tail&#x27;|&#x27;other&#x27;</code>) — Value for kind.
- **Returns**
    - [<code>WoundDefinition</code>](#wounddefinition) — self

<!-- ccb-lua-function:WoundDefinition.limb_score -->
#### `WoundDefinition:limb_score(id, penalty)` {#wounddefinition-limb_score}

Perform the limb score operation on `WoundDefinition`.

- **Parameters**
    - `id` (<code>string</code>) — Existing or same-transaction LimbScore id.
    - `penalty` (<code>number</code>) — Finite penalty from zero through one.
- **Returns**
    - [<code>WoundDefinition</code>](#wounddefinition) — self

<!-- ccb-lua-function:WoundDefinition.progression -->
#### `WoundDefinition:progression(id, chance)` {#wounddefinition-progression}

Perform the progression operation on `WoundDefinition`.

- **Parameters**
    - `id` (<code>string</code>) — Existing or same-transaction non-self Wound id.
    - `chance` (<code>integer</code>) — Progression chance from zero through 100.
- **Returns**
    - [<code>WoundDefinition</code>](#wounddefinition) — self

<!-- ccb-lua-function:WoundDefinition.require_body_part_type -->
#### `WoundDefinition:require_body_part_type(kind)` {#wounddefinition-require_body_part_type}

Require this body-part type during natural damage-selection candidate filtering.

- **Parameters**
    - `kind` (<code>&#x27;head&#x27;|&#x27;torso&#x27;|&#x27;sensor&#x27;|&#x27;mouth&#x27;|&#x27;arm&#x27;|&#x27;hand&#x27;|&#x27;leg&#x27;|&#x27;foot&#x27;|&#x27;wing&#x27;|&#x27;tail&#x27;|&#x27;other&#x27;</code>) — Value for kind.
- **Returns**
    - [<code>WoundDefinition</code>](#wounddefinition) — self

### `WoundFixDefinition` {#woundfixdefinition}

<!-- ccb-lua-class:WoundFixDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:3070</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3070)

Data structure for wound fix definition.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |
| <code>name</code> | <code>fun(self:WoundFixDefinition, text:string&#124;LocalizedText):WoundFixDefinition</code> | Translatable text for name. |
| <code>description</code> | <code>fun(self:WoundFixDefinition, text:string&#124;LocalizedText):WoundFixDefinition</code> | Translatable text for description. |
| <code>success_message</code> | <code>fun(self:WoundFixDefinition, text:string&#124;LocalizedText):WoundFixDefinition</code> | Translatable text for success message. |

**Functions & Methods (5):**

<!-- ccb-lua-function:WoundFixDefinition.adds -->
#### `WoundFixDefinition:adds(id)` {#woundfixdefinition-adds}

Perform the adds operation on `WoundFixDefinition`.

- **Parameters**
    - `id` (<code>string</code>) — Existing or same-transaction Wound id added by the treatment.
- **Returns**
    - [<code>WoundFixDefinition</code>](#woundfixdefinition) — self

<!-- ccb-lua-function:WoundFixDefinition.proficiency -->
#### `WoundFixDefinition:proficiency(id, multiplier, mandatory)` {#woundfixdefinition-proficiency}

Perform the proficiency operation on `WoundFixDefinition`.

- **Parameters**
    - `id` (<code>string</code>) — Existing or same-transaction Proficiency id.
    - `multiplier` (<code>number</code>) — Positive finite treatment-time multiplier that remains positive as a native float.
    - `mandatory` (<code>boolean</code>) — Whether the proficiency is required to perform the treatment.
- **Returns**
    - [<code>WoundFixDefinition</code>](#woundfixdefinition) — self

<!-- ccb-lua-function:WoundFixDefinition.removes -->
#### `WoundFixDefinition:removes(id)` {#woundfixdefinition-removes}

Perform the removes operation on `WoundFixDefinition`.

- **Parameters**
    - `id` (<code>string</code>) — Existing or same-transaction Wound id removed by the treatment; at least one removal is required.
- **Returns**
    - [<code>WoundFixDefinition</code>](#woundfixdefinition) — self

<!-- ccb-lua-function:WoundFixDefinition.requires -->
#### `WoundFixDefinition:requires(id, count)` {#woundfixdefinition-requires}

Perform the requires operation on `WoundFixDefinition`.

- **Parameters**
    - `id` (<code>string</code>) — Existing or same-transaction Requirement id.
    - `count` (<code>integer</code>) — Positive native requirement multiplier; multiplied and subsequently consolidated component/tool counts must fit signed native integers.
- **Returns**
    - [<code>WoundFixDefinition</code>](#woundfixdefinition) — self

<!-- ccb-lua-function:WoundFixDefinition.skill -->
#### `WoundFixDefinition:skill(id, level)` {#woundfixdefinition-skill}

Perform the skill operation on `WoundFixDefinition`.

- **Parameters**
    - `id` (<code>string</code>) — Existing or same-transaction Skill id.
    - `level` (<code>integer</code>) — Required level from zero through the native skill maximum.
- **Returns**
    - [<code>WoundFixDefinition</code>](#woundfixdefinition) — self

## Option & Snapshot Tables (229)

#### `SpellDefinition` {#spelldefinition}

<!-- ccb-lua-class:SpellDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:7064</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7064)

Data structure for spell definition.

**Fields (17):**

| Field | Type | Description |
| --- | --- | --- |
| <code>bodypart</code> | <code>any</code> | Configuration field for bodypart. |
| <code>caster_when</code> | <code>fun(self:SpellDefinition, handler:string, failure_message:string&#124;LocalizedText):SpellDefinition</code> | Translatable text for caster when. |
| <code>dynamic_stat</code> | <code>any</code> | Configuration field for dynamic stat. |
| <code>extra_spell</code> | <code>fun(self:SpellDefinition, options:CcbFakeSpellOptions):SpellDefinition</code> | Callback function for extra spell. |
| <code>flag</code> | <code>any</code> | Configuration field for flag. |
| <code>id</code> | <code>any</code> | Configuration field for id. |
| <code>ignore_species</code> | <code>any</code> | Configuration field for ignore species. |
| <code>learn_spell</code> | <code>any</code> | Configuration field for learn spell. |
| <code>lua_effect</code> | <code>any</code> | Configuration field for lua effect. |
| <code>lua_impact</code> | <code>fun(self:SpellDefinition, handler:string):SpellDefinition</code> | Run the handler for each tile accepted by the native spell area. The payload includes the live caster, the bubble position and an optional target_creature. |
| <code>progression</code> | <code>fun(self:SpellDefinition, level_handler:string, experience_handler:string):SpellDefinition</code> | Named handlers overriding level-for-experience and experience-for-level progression. |
| <code>stat</code> | <code>any</code> | Configuration field for stat. |
| <code>stat_range</code> | <code>any</code> | Configuration field for stat range. |
| <code>target</code> | <code>any</code> | Configuration field for target. |
| <code>target_monster</code> | <code>any</code> | Configuration field for target monster. |
| <code>target_species</code> | <code>any</code> | Configuration field for target species. |
| <code>target_when</code> | <code>fun(self:SpellDefinition, handler:string, failure_message:string&#124;LocalizedText):SpellDefinition</code> | Translatable text for target when. |

#### `MutationDefinition` {#mutationdefinition}

<!-- ccb-lua-class:MutationDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:6999</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6999)

Data structure for mutation definition.

**Fields (16):**

| Field | Type | Description |
| --- | --- | --- |
| <code>name</code> | <code>fun(self:MutationDefinition, text:string&#124;LocalizedText):MutationDefinition</code> | Translatable text for name. |
| <code>description</code> | <code>fun(self:MutationDefinition, text:string&#124;LocalizedText):MutationDefinition</code> | Translatable text for description. |
| <code>activation_message</code> | <code>fun(self:MutationDefinition, text:string&#124;LocalizedText):MutationDefinition</code> | Translatable text for activation message. |
| <code>armor</code> | <code>any</code> | Configuration field for armor. |
| <code>attack</code> | <code>fun(self:MutationDefinition, options:CcbMutationAttackOptions):MutationDefinition</code> | Callback function for attack. |
| <code>comfort</code> | <code>fun(self:MutationDefinition, options:CcbMutationComfortOptions):MutationDefinition</code> | Callback function for comfort. |
| <code>decimal_value</code> | <code>any</code> | Configuration field for decimal value. |
| <code>id</code> | <code>any</code> | Configuration field for id. |
| <code>integer_value</code> | <code>any</code> | Configuration field for integer value. |
| <code>personality</code> | <code>any</code> | Configuration field for personality. |
| <code>reflex</code> | <code>fun(self:MutationDefinition, options:CcbMutationReflexOptions&#124;CcbMutationReflexCondition[]):MutationDefinition</code> | Callback function for reflex. |
| <code>relationship</code> | <code>any</code> | Configuration field for relationship. |
| <code>transform</code> | <code>fun(self:MutationDefinition, options:CcbMutationTransformOptions):MutationDefinition</code> | Callback function for transform. |
| <code>variant</code> | <code>fun(self:MutationDefinition, options:CcbMutationVariantOptions):MutationDefinition</code> | Callback function for variant. |
| <code>vitamin_absorption</code> | <code>any</code> | Configuration field for vitamin absorption. |
| <code>wet_protection</code> | <code>any</code> | Configuration field for wet protection. |

#### `BionicDefinition` {#bionicdefinition}

<!-- ccb-lua-class:BionicDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:6872</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6872)

Data structure for bionic definition.

**Fields (22):**

| Field | Type | Description |
| --- | --- | --- |
| <code>activation_spell</code> | <code>fun(self:BionicDefinition, options:CcbFakeSpellOptions):BionicDefinition</code> | Callback function for activation spell. |
| <code>armor</code> | <code>any</code> | Configuration field for armor. |
| <code>auto_deactivate</code> | <code>any</code> | Configuration field for auto deactivate. |
| <code>available_upgrade</code> | <code>any</code> | Configuration field for available upgrade. |
| <code>cancel_mutation</code> | <code>any</code> | Configuration field for cancel mutation. |
| <code>conflict_mutation</code> | <code>any</code> | Configuration field for conflict mutation. |
| <code>enchantment</code> | <code>any</code> | Configuration field for enchantment. |
| <code>encumbers</code> | <code>any</code> | Configuration field for encumbers. |
| <code>environment_protection</code> | <code>any</code> | Configuration field for environment protection. |
| <code>flag</code> | <code>any</code> | Configuration field for flag. |
| <code>fuel</code> | <code>any</code> | Configuration field for fuel. |
| <code>give_mutation_when_removed</code> | <code>any</code> | Configuration field for give mutation when removed. |
| <code>id</code> | <code>any</code> | Configuration field for id. |
| <code>include_bionic</code> | <code>any</code> | Configuration field for include bionic. |
| <code>installable_weapon_flag</code> | <code>any</code> | Configuration field for installable weapon flag. |
| <code>learn_spell</code> | <code>any</code> | Configuration field for learn spell. |
| <code>martial_art</code> | <code>any</code> | Configuration field for martial art. |
| <code>occupies</code> | <code>any</code> | Configuration field for occupies. |
| <code>passive_item</code> | <code>any</code> | Configuration field for passive item. |
| <code>proficiency</code> | <code>any</code> | Configuration field for proficiency. |
| <code>replace_bodypart</code> | <code>any</code> | Configuration field for replace bodypart. |
| <code>toggled_item</code> | <code>any</code> | Configuration field for toggled item. |

#### `VehicleDefinition` {#vehicledefinition}

<!-- ccb-lua-class:VehicleDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:6868</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6868)

Data structure for vehicle definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |

#### `AchievementDefinitionOptions` {#achievementdefinitionoptions}

<!-- ccb-lua-class:AchievementDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:4789</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4789)

Data structure for achievement definition options.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable achievement id. |
| <code>name</code> | <code>string</code> | Player-facing achievement name. |
| <code>description?</code> | <code>string</code> | Achievement description. |
| <code>is_conduct?</code> | <code>boolean</code> | Whether this is a conduct tracked by the legacy conduct UI. |

#### `ActivityTypeDefinitionOptions` {#activitytypedefinitionoptions}

<!-- ccb-lua-class:ActivityTypeDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:4109</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4109)

Data structure for activity type definition options.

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

#### `AddictionTypeDefinitionOptions` {#addictiontypedefinitionoptions}

<!-- ccb-lua-class:AddictionTypeDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:3803</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3803)

Data structure for addiction type definition options.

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

#### `AmmoEffectDefinitionOptions` {#ammoeffectdefinitionoptions}

<!-- ccb-lua-class:AmmoEffectDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:3691</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3691)

Data structure for ammo effect definition options.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable ammunition-effect id. |
| <code>trigger_chance?</code> | <code>integer</code> | Percentage chance, from zero through 100, that the recipe runs on impact. |

#### `AmmunitionTypeDefinition` {#ammunitiontypedefinition}

<!-- ccb-lua-class:AmmunitionTypeDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:6384</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6384)

Data structure for ammunition type definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |

#### `AmmunitionTypeDefinitionOptions` {#ammunitiontypedefinitionoptions}

<!-- ccb-lua-class:AmmunitionTypeDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:6379</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6379)

Data structure for ammunition type definition options.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable ammunition-family id. |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | Display name; defaults to id. Plural text is rejected. |
| <code>default_item?</code> | <code>string</code> | Default ammunition item id. |

#### `AnatomyDefinitionOptions` {#anatomydefinitionoptions}

<!-- ccb-lua-class:AnatomyDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:3096</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3096)

Data structure for anatomy definition options.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable native anatomy id. |

#### `ArmorDefinitionOptions` {#armordefinitionoptions}

<!-- ccb-lua-class:ArmorDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:1436</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L1436)

Data structure for armor definition options.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>warmth?</code> | <code>integer</code> | Native signed-int warmth. Omission inherits; new armor defaults to zero. |
| <code>max_worn?</code> | <code>integer</code> | Native signed-int per-type wear limit. Omission inherits or retains the engine default. |

#### `ArmorPortionDefinitionOptions` {#armorportiondefinitionoptions}

<!-- ccb-lua-class:ArmorPortionDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:1445</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L1445)

Data structure for armor portion definition options.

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

#### `AsciiArtDefinitionOptions` {#asciiartdefinitionoptions}

<!-- ccb-lua-class:AsciiArtDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:3478</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3478)

Data structure for ascii art definition options.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable ASCII-art id. |

#### `AttackVectorDefinitionOptions` {#attackvectordefinitionoptions}

<!-- ccb-lua-class:AttackVectorDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:4236</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4236)

Data structure for attack vector definition options.

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable attack-vector id. |
| <code>weapon?</code> | <code>boolean</code> | Whether this vector represents the wielded weapon. |
| <code>strict_limbs?</code> | <code>boolean</code> | Disable automatic substitution of anatomically similar parts. |
| <code>armor_bonus?</code> | <code>boolean</code> | Include worn unarmed-weapon damage; defaults to true. |
| <code>encumbrance_limit?</code> | <code>integer</code> | Maximum eligible limb encumbrance; defaults to 100. |
| <code>health_percent_limit?</code> | <code>integer</code> | Minimum eligible limb health percentage from zero through 100. |

#### `BashDamageProfileDefinitionOptions` {#bashdamageprofiledefinitionoptions}

<!-- ccb-lua-class:BashDamageProfileDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:3506</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3506)

Data structure for bash damage profile definition options.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable bash-damage profile id. |

#### `BehaviorDefinitionOptions` {#behaviordefinitionoptions}

<!-- ccb-lua-class:BehaviorDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:2414</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2414)

Data structure for behavior definition options.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable native behavior-node id. |
| <code>strategy?</code> | <code>string</code> | Native traversal strategy for a branch node, such as `sequential`, `fallback`, or `utility`. |
| <code>goal?</code> | <code>string</code> | Goal selected by a leaf node; a definition must provide either this field or one or more child() calls, never both. |

#### `BionicDefinitionOptions` {#bionicdefinitionoptions}

<!-- ccb-lua-class:BionicDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:7138</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7138)

Data structure for bionic definition options.

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |
| <code>name</code> | <code>string&#124;LocalizedText</code> | Translatable text for name. |
| <code>description</code> | <code>string&#124;LocalizedText</code> | Translatable text for description. |
| <code>cant_remove_reason?</code> | <code>string&#124;LocalizedText</code> | Translatable text for cant remove reason. |
| <code>activation_spell?</code> | [<code>CcbFakeSpellOptions</code>](services-combat.md#ccbfakespelloptions) | Configuration field for activation spell. |
| <code>[string]</code> | <code>any</code> | Additional extension key/value entries. |

#### `BlacklistDefinitionOptions` {#blacklistdefinitionoptions}

<!-- ccb-lua-class:BlacklistDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:4808</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4808)

Data structure for blacklist definition options.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>kind</code> | <code>&#x27;item&#x27;&#124;&#x27;trait&#x27;&#124;&#x27;monster&#x27;&#124;&#x27;scenario&#x27;&#124;&#x27;profession&#x27;&#124;&#x27;charge_removal&#x27;&#124;&#x27;temperature_removal&#x27;</code> | Native blacklist target kind. |
| <code>whitelist?</code> | <code>boolean</code> | Whether entries are whitelisted instead. |
| <code>exclusive?</code> | <code>boolean</code> | Only for monster whitelists. A populated exclusive whitelist blocks monsters not matched by an entry, category, or species. |

#### `BodyGraphDefinitionOptions` {#bodygraphdefinitionoptions}

<!-- ccb-lua-class:BodyGraphDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:3111</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3111)

Data structure for body graph definition options.

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable native body-graph id. |
| <code>parent_body_part?</code> | <code>string</code> | Existing or same-transaction BodyPart id. |
| <code>mirror?</code> | <code>string</code> | Existing or same-transaction BodyGraph id; mirrored graphs omit rows. |
| <code>label_fill?</code> | <code>string</code> | String or ID for label fill. |
| <code>fill_symbol?</code> | <code>string</code> | Exactly one display-cell glyph. |
| <code>fill_color?</code> | <code>string</code> | Native color name. |

#### `BodyPartDefinitionOptions` {#bodypartdefinitionoptions}

<!-- ccb-lua-class:BodyPartDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:2956</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2956)

Data structure for body part definition options.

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
| <code>side?</code> | <code>&#x27;left&#x27;&#124;&#x27;right&#x27;&#124;&#x27;both&#x27;</code> | Configuration field for side. |
| <code>hit_size?</code> | <code>number</code> | Finite positive targeting size. |
| <code>hit_difficulty?</code> | <code>number</code> | Finite non-negative targeting difficulty. |
| <code>base_health?</code> | <code>integer</code> | Positive base HP. |
| <code>drench_capacity?</code> | <code>integer</code> | Non-negative wetness capacity. |
| <code>limb?</code> | <code>boolean</code> | Boolean flag for limb. |
| <code>vital?</code> | <code>boolean</code> | Boolean flag for vital. |
| <code>smash_message?</code> | <code>string&#124;LocalizedText</code> | Translatable text for smash message. |
| <code>health_scaling?</code> | [<code>BodyPartHealthScaling</code>](class-index.md#bodyparthealthscaling) | Configuration field for health scaling. |
| <code>legacy_id?</code> | <code>string</code> | Native slot for standard parts; omit for modded limbs. |
| <code>similar_body_part?</code> | <code>string</code> | Part whose armor coverage applies to this part. |
| <code>winded_effect?</code> | <code>string</code> | String or ID for winded effect. |
| <code>no_power_effect?</code> | <code>string</code> | String or ID for no power effect. |
| <code>heal_bonus?</code> | <code>integer</code> | Integer value for heal bonus. |
| <code>mend_rate?</code> | <code>number</code> | Numeric value for mend rate. |
| <code>drench_increment?</code> | <code>integer</code> | Integer value for drench increment. |
| <code>drying_rate?</code> | <code>number</code> | Numeric value for drying rate. |
| <code>wet_morale?</code> | <code>integer</code> | Integer value for wet morale. |
| <code>ugliness?</code> | <code>integer</code> | Integer value for ugliness. |
| <code>ugliness_mandatory?</code> | <code>integer</code> | Integer value for ugliness mandatory. |
| <code>environmental_protection?</code> | <code>integer</code> | Integer value for environmental protection. |
| <code>fire_warmth_c?</code> | <code>number</code> | Temperature difference in degrees Celsius. |
| <code>minimum_temperature_c?</code> | <code>number</code> | Intrinsic temperature adjustment in degrees Celsius. |
| <code>maximum_temperature_c?</code> | <code>number</code> | Temperature adjustment in degrees Celsius when not overheated. |
| <code>smash_efficiency?</code> | <code>number</code> | Numeric value for smash efficiency. |
| <code>pain_multiplier?</code> | <code>number</code> | Numeric value for pain multiplier. |
| <code>hot_morale?</code> | <code>number</code> | Numeric value for hot morale. |
| <code>cold_morale?</code> | <code>number</code> | Numeric value for cold morale. |
| <code>feels_discomfort?</code> | <code>boolean</code> | Boolean flag for feels discomfort. |
| <code>squeamish_penalty?</code> | <code>integer</code> | Integer value for squeamish penalty. |
| <code>bionic_slots?</code> | <code>integer</code> | Integer value for bionic slots. |
| <code>encumbrance_threshold?</code> | <code>integer</code> | Integer value for encumbrance threshold. |
| <code>encumbrance_limit?</code> | <code>integer</code> | Integer value for encumbrance limit. |
| <code>health_limit?</code> | <code>integer</code> | Integer value for health limit. |
| <code>technique_encumbrance_limit?</code> | <code>integer</code> | Integer value for technique encumbrance limit. |
| <code>bmi_encumbrance_threshold?</code> | <code>integer</code> | Integer value for bmi encumbrance threshold. |
| <code>bmi_encumbrance_scalar?</code> | <code>number</code> | Numeric value for bmi encumbrance scalar. |
| <code>power_efficiency?</code> | <code>integer</code> | Millijoules per stamina point. |

#### `BookDefinitionOptions` {#bookdefinitionoptions}

<!-- ccb-lua-class:BookDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:1408</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L1408)

Data structure for book definition options.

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

#### `ButcheryRequirementDefinitionOptions` {#butcheryrequirementdefinitionoptions}

<!-- ccb-lua-class:ButcheryRequirementDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:2193</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2193)

Data structure for butchery requirement definition options.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable butchery-requirement id. |

#### `CharacterModifierDefinitionOptions` {#charactermodifierdefinitionoptions}

<!-- ccb-lua-class:CharacterModifierDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:3826</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3826)

Data structure for character modifier definition options.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable character-modifier id. |
| <code>description</code> | <code>string</code> | Player-facing explanation of the modifier. |
| <code>operation?</code> | <code>&#x27;add&#x27;&#124;&#x27;multiply&#x27;&#124;&#x27;none&#x27;</code> | How consumers display and combine the returned value; defaults to multiply. |

#### `CityDefinitionOptions` {#citydefinitionoptions}

<!-- ccb-lua-class:CityDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:5823</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5823)

Data structure for city definition options.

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

#### `ClimbingAidDefinitionOptions` {#climbingaiddefinitionoptions}

<!-- ccb-lua-class:ClimbingAidDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:3880</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3880)

Data structure for climbing aid definition options.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable climbing-aid id. |
| <code>slip_chance_modifier?</code> | <code>integer</code> | Signed modifier applied to native slip chance. |

#### `ClothingModDefinitionOptions` {#clothingmoddefinitionoptions}

<!-- ccb-lua-class:ClothingModDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:3518</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3518)

Data structure for clothing mod definition options.

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable clothing-modification id. |
| <code>flag</code> | <code>string</code> | Item flag applied by the modification. |
| <code>material_item</code> | <code>string</code> | Item consumed to apply the modification. |
| <code>apply_prompt</code> | <code>string</code> | Player-facing action prompt. |
| <code>remove_prompt</code> | <code>string</code> | Player-facing removal prompt. |
| <code>restricted?</code> | <code>boolean</code> | Whether the modification is restricted to compatible armor. |

#### `ComestibleDefinitionOptions` {#comestibledefinitionoptions}

<!-- ccb-lua-class:ComestibleDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:1381</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L1381)

Data structure for comestible definition options.

**Fields (9):**

| Field | Type | Description |
| --- | --- | --- |
| <code>type</code> | <code>&quot;FOOD&quot;&#124;&quot;DRINK&quot;&#124;&quot;MED&quot;</code> | Configuration field for type. |
| <code>calories?</code> | <code>integer</code> | Fixed kilocalories per serving; required for food/drink, defaults to zero for medicine. |
| <code>fun?</code> | <code>integer</code> | Base enjoyment; defaults to zero. |
| <code>healthy?</code> | <code>integer</code> | Health modifier; defaults to zero. |
| <code>quench?</code> | <code>integer</code> | Thirst modifier; defaults to zero. |
| <code>spoils_in_turns?</code> | <code>integer</code> | Non-negative shelf life; zero never spoils. |
| <code>freezing_point_celsius?</code> | <code>number</code> | Finite native-float freezing point in degrees Celsius; defaults to zero. Negative values retain native behavior. |
| <code>charges?</code> | <code>integer</code> | Default serving count; defaults to one for food/drink and zero for medicine. Zero uses the native default for the item type. |
| <code>stack_size?</code> | <code>integer</code> | Servings represented by the volume; defaults to charges. Zero derives the size during native finalization. |

#### `ConductDefinitionOptions` {#conductdefinitionoptions}

<!-- ccb-lua-class:ConductDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:4803</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4803)

Data structure for conduct definition options.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable conduct id. |
| <code>name</code> | <code>string</code> | Player-facing conduct name. |
| <code>description?</code> | <code>string</code> | Conduct description. |

#### `ConnectGroupDefinition` {#connectgroupdefinition}

<!-- ccb-lua-class:ConnectGroupDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:3373</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3373)

Data structure for connect group definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |

#### `ConnectGroupDefinitionOptions` {#connectgroupdefinitionoptions}

<!-- ccb-lua-class:ConnectGroupDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:3370</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3370)

Data structure for connect group definition options.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable terrain/furniture connection-group id. |

#### `ConstructionCategoryDefinition` {#constructioncategorydefinition}

<!-- ccb-lua-class:ConstructionCategoryDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:3400</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3400)

Data structure for construction category definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |

#### `ConstructionCategoryDefinitionOptions` {#constructioncategorydefinitionoptions}

<!-- ccb-lua-class:ConstructionCategoryDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:3396</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3396)

Data structure for construction category definition options.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable construction-category id. |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | Player-facing category name; defaults to id. |

#### `ConstructionDefinitionOptions` {#constructiondefinitionoptions}

<!-- ccb-lua-class:ConstructionDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:4557</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4557)

Data structure for construction definition options.

**Fields (9):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable construction id. |
| <code>group</code> | <code>string</code> | Native construction-group id. |
| <code>category?</code> | <code>string</code> | Native construction-category id. |
| <code>pre_note?</code> | <code>string</code> | Note shown alongside the requirements. |
| <code>post_terrain?</code> | <code>string</code> | Terrain or furniture id created on success. |
| <code>byproducts?</code> | <code>string</code> | Item group spawned on success. |
| <code>requirements?</code> | [<code>RequirementDefinition</code>](#requirementdefinition) | Unnamed builder copied as the construction's inline requirements. |
| <code>duration_moves?</code> | <code>integer</code> | Non-negative base duration in moves. |
| <code>activity_level?</code> | <code>number</code> | Non-negative native exertion multiplier; defaults to 1. |

#### `ConstructionGroupDefinition` {#constructiongroupdefinition}

<!-- ccb-lua-class:ConstructionGroupDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:3408</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3408)

Data structure for construction group definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |

#### `ConstructionGroupDefinitionOptions` {#constructiongroupdefinitionoptions}

<!-- ccb-lua-class:ConstructionGroupDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:3404</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3404)

Data structure for construction group definition options.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable construction-group id. |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | Player-facing group name; defaults to id. |

#### `DamageInfoOrderDefinitionOptions` {#damageinfoorderdefinitionoptions}

<!-- ccb-lua-class:DamageInfoOrderDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:3435</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3435)

Data structure for damage info order definition options.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | DamageType id whose presentation this definition controls. |
| <code>display?</code> | <code>&#x27;none&#x27;&#124;&#x27;basic&#x27;&#124;&#x27;detailed&#x27;</code> | Overall item-info detail level. |
| <code>verb?</code> | <code>string&#124;LocalizedText</code> | Player-facing damage verb; defaults to the damage-type name. |

#### `DamageTypeDefinitionOptions` {#damagetypedefinitionoptions}

<!-- ccb-lua-class:DamageTypeDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:6256</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6256)

Data structure for damage type definition options.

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
| <code>melee_only?</code> | <code>boolean</code> | Boolean flag for melee only. |
| <code>physical?</code> | <code>boolean</code> | Boolean flag for physical. |
| <code>monster_difficulty?</code> | <code>boolean</code> | Boolean flag for monster difficulty. |
| <code>no_resist?</code> | <code>boolean</code> | Boolean flag for no resist. |
| <code>edged?</code> | <code>boolean</code> | Boolean flag for edged. |
| <code>environmental?</code> | <code>boolean</code> | Boolean flag for environmental. |
| <code>material_required?</code> | <code>boolean</code> | Boolean flag for material required. |

#### `DimensionDefinitionOptions` {#dimensiondefinitionoptions}

<!-- ccb-lua-class:DimensionDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:5732</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5732)

Data structure for dimension definition options.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable dimension id. |
| <code>region_layout</code> | <code>string</code> | Dimension region-layout id. |

#### `DimensionRegionLayoutDefinitionOptions` {#dimensionregionlayoutdefinitionoptions}

<!-- ccb-lua-class:DimensionRegionLayoutDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:5715</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5715)

Data structure for dimension region layout definition options.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable dimension region-layout id. |
| <code>generation_mode?</code> | <code>&quot;UNIFORM&quot;</code> | The currently supported native generation mode. |
| <code>uniform_region</code> | <code>string</code> | Region-settings id used by every generated overmap. |

#### `DiseaseTypeDefinitionOptions` {#diseasetypedefinitionoptions}

<!-- ccb-lua-class:DiseaseTypeDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:3272</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3272)

Data structure for disease type definition options.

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

#### `DreamDefinitionOptions` {#dreamdefinitionoptions}

<!-- ccb-lua-class:DreamDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:4778</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4778)

Data structure for dream definition options.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>category</code> | <code>string</code> | Mutation category that triggers the dream. |
| <code>strength?</code> | <code>integer</code> | Non-negative category strength required. |

#### `EffectTypeDefinitionOptions` {#effecttypedefinitionoptions}

<!-- ccb-lua-class:EffectTypeDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:2511</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2511)

Data structure for effect type definition options.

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

#### `EmissionDefinitionOptions` {#emissiondefinitionoptions}

<!-- ccb-lua-class:EmissionDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:3324</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3324)

Data structure for emission definition options.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable field-emission id. |
| <code>field</code> | <code>string</code> | Native field-type id used by the static fallback profile. |
| <code>intensity?</code> | <code>integer</code> | Positive fallback intensity no greater than the field type's maximum; defaults to one. |
| <code>quantity?</code> | <code>integer</code> | Positive fallback field quantity; defaults to one. |
| <code>chance?</code> | <code>integer</code> | Fallback emission chance from one through 100; defaults to 100. |

#### `EnchantmentDefinition` {#enchantmentdefinition}

<!-- ccb-lua-class:EnchantmentDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:6929</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6929)

Data structure for enchantment definition.

**Fields (18):**

| Field | Type | Description |
| --- | --- | --- |
| <code>active_when</code> | <code>any</code> | Configuration field for active when. |
| <code>bodypart_change</code> | <code>any</code> | Configuration field for bodypart change. |
| <code>custom</code> | <code>any</code> | Configuration field for custom. |
| <code>effect</code> | <code>any</code> | Configuration field for effect. |
| <code>encumbrance</code> | <code>any</code> | Configuration field for encumbrance. |
| <code>every</code> | <code>fun(self:EnchantmentDefinition, turns:integer, options:CcbFakeSpellOptions):EnchantmentDefinition</code> | Callback function for every. |
| <code>hit_me</code> | <code>fun(self:EnchantmentDefinition, options:CcbFakeSpellOptions):EnchantmentDefinition</code> | Callback function for hit me. |
| <code>hit_you</code> | <code>fun(self:EnchantmentDefinition, options:CcbFakeSpellOptions):EnchantmentDefinition</code> | Callback function for hit you. |
| <code>id</code> | <code>any</code> | Configuration field for id. |
| <code>incoming_damage</code> | <code>any</code> | Configuration field for incoming damage. |
| <code>limb_score</code> | <code>any</code> | Configuration field for limb score. |
| <code>max_hp</code> | <code>any</code> | Configuration field for max hp. |
| <code>melee_damage</code> | <code>any</code> | Configuration field for melee damage. |
| <code>mutation</code> | <code>any</code> | Configuration field for mutation. |
| <code>post_armor_damage</code> | <code>any</code> | Configuration field for post armor damage. |
| <code>skill</code> | <code>any</code> | Configuration field for skill. |
| <code>value</code> | <code>fun(self:EnchantmentDefinition, value:string, options:CcbEnchantmentValueModifierOptions):EnchantmentDefinition</code> | Callback function for value. |
| <code>vision</code> | <code>fun(self:EnchantmentDefinition, options:CcbEnchantmentVisionOptions):EnchantmentDefinition</code> | Callback function for vision. |

#### `EnchantmentDefinitionOptions` {#enchantmentdefinitionoptions}

<!-- ccb-lua-class:EnchantmentDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:7336</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7336)

Data structure for enchantment definition options.

**Fields (7):**

| Field | Type | Description |
| --- | --- | --- |
| <code>item_instance?</code> | <code>boolean</code> | Store constant modifiers in each relic item instance. Numeric and distance handlers are rejected; activation and vision predicates stay linked across saves. |
| <code>id</code> | <code>string</code> | String or ID for id. |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | Translatable text for name. |
| <code>description?</code> | <code>string&#124;LocalizedText</code> | Translatable text for description. |
| <code>load_character_inputs?</code> | [<code>CcbEnchantmentCharacterInputs</code>](runtime-and-events.md#ccbenchantmentcharacterinputs) | Detached inputs available to activation, modifier and vision callbacks during save reconstruction. |
| <code>native_modifier_order?</code> | <code>boolean</code> | Invoke modifier handlers in the engine’s normal stat and damage slot order. |
| <code>[string]</code> | <code>any</code> | Additional extension key/value entries. |

#### `EndScreenDefinitionOptions` {#endscreendefinitionoptions}

<!-- ccb-lua-class:EndScreenDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:4081</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4081)

Data structure for end screen definition options.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable end-screen id. |
| <code>picture</code> | <code>string</code> | Native ASCII-art id. |
| <code>priority?</code> | <code>integer</code> | Higher priorities are considered first. |
| <code>last_words_label?</code> | <code>string</code> | Optional label for the final text input. |

#### `EventStatisticDefinition` {#eventstatisticdefinition}

<!-- ccb-lua-class:EventStatisticDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:6949</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6949)

Data structure for event statistic definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>any</code> | Configuration field for id. |

#### `EventTransformationDefinition` {#eventtransformationdefinition}

<!-- ccb-lua-class:EventTransformationDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:6952</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6952)

Data structure for event transformation definition.

**Fields (10):**

| Field | Type | Description |
| --- | --- | --- |
| <code>derive</code> | <code>any</code> | Configuration field for derive. |
| <code>drop</code> | <code>any</code> | Configuration field for drop. |
| <code>id</code> | <code>any</code> | Configuration field for id. |
| <code>where_any</code> | <code>any</code> | Configuration field for where any. |
| <code>where_equals</code> | <code>any</code> | Configuration field for where equals. |
| <code>where_gt</code> | <code>any</code> | Configuration field for where gt. |
| <code>where_gte</code> | <code>any</code> | Configuration field for where gte. |
| <code>where_lt</code> | <code>any</code> | Configuration field for where lt. |
| <code>where_lte</code> | <code>any</code> | Configuration field for where lte. |
| <code>where_statistic</code> | <code>any</code> | Configuration field for where statistic. |

#### `ExplosionLightDefinitionOptions` {#explosionlightdefinitionoptions}

<!-- ccb-lua-class:ExplosionLightDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:3637</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3637)

Data structure for explosion light definition options.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable explosion-light recipe id. |

#### `ExternalOptionDefinitionOptions` {#externaloptiondefinitionoptions}

<!-- ccb-lua-class:ExternalOptionDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:7832</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7832)

Data structure for external option definition options.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |
| <code>kind</code> | <code>&quot;bool&quot;&#124;&quot;int&quot;&#124;&quot;float&quot;&#124;&quot;string&quot;&#124;&quot;string_input&quot;</code> | Configuration field for kind. |
| <code>value</code> | <code>boolean&#124;number&#124;string</code> | Configuration field for value. |

#### `FactionDefinition` {#factiondefinition}

<!-- ccb-lua-class:FactionDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:6541</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6541)

Data structure for faction definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |

#### `FactionDefinitionOptions` {#factiondefinitionoptions}

<!-- ccb-lua-class:FactionDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:6520</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6520)

Data structure for faction definition options.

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

#### `FactionMissionDefinitionOptions` {#factionmissiondefinitionoptions}

<!-- ccb-lua-class:FactionMissionDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:5862</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5862)

Data structure for faction mission definition options.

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

#### `FaultDefinitionOptions` {#faultdefinitionoptions}

<!-- ccb-lua-class:FaultDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:4718</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4718)

Data structure for fault definition options.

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

#### `FaultFixDefinitionOptions` {#faultfixdefinitionoptions}

<!-- ccb-lua-class:FaultFixDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:4753</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4753)

Data structure for fault fix definition options.

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable fault-fix id. |
| <code>name</code> | <code>string</code> | Player-facing fix name. |
| <code>success_msg?</code> | <code>string</code> | Message shown on a successful fix. |
| <code>time_seconds?</code> | <code>integer</code> | Non-negative fix duration in seconds. |
| <code>mod_damage?</code> | <code>integer</code> | Damage modifier applied by the fix. |
| <code>mod_degradation?</code> | <code>integer</code> | Degradation modifier applied by the fix. |

#### `FaultGroupDefinitionOptions` {#faultgroupdefinitionoptions}

<!-- ccb-lua-class:FaultGroupDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:3625</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3625)

Data structure for fault group definition options.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable fault-group id. |

#### `FieldTypeDefinitionOptions` {#fieldtypedefinitionoptions}

<!-- ccb-lua-class:FieldTypeDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:2758</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2758)

Data structure for field type definition options.

**Fields (25):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable native field-type id. |
| <code>underwater_age_speedup_turns?</code> | <code>integer</code> | Integer value for underwater age speedup turns. |
| <code>outdoor_age_speedup_turns?</code> | <code>integer</code> | Integer value for outdoor age speedup turns. |
| <code>decay_amount_factor?</code> | <code>integer</code> | Integer value for decay amount factor. |
| <code>percent_spread?</code> | <code>integer</code> | Chance from zero through 100. |
| <code>gas_absorption_turns?</code> | <code>integer</code> | Non-negative absorption duration. |
| <code>priority?</code> | <code>integer</code> | Integer value for priority. |
| <code>half_life_turns?</code> | <code>integer</code> | Non-negative half life. |
| <code>phase?</code> | <code>&#x27;null&#x27;&#124;&#x27;solid&#x27;&#124;&#x27;liquid&#x27;&#124;&#x27;gas&#x27;&#124;&#x27;plasma&#x27;</code> | Configuration field for phase. |
| <code>description_affix?</code> | <code>&#x27;in&#x27;&#124;&#x27;covered_in&#x27;&#124;&#x27;on&#x27;&#124;&#x27;under&#x27;&#124;&#x27;illuminated_by&#x27;</code> | Configuration field for description affix. |
| <code>wandering_field?</code> | <code>string</code> | Existing or same-transaction FieldType id. |
| <code>looks_like?</code> | <code>string</code> | Tileset fallback id. |
| <code>splattering?</code> | <code>boolean</code> | Boolean flag for splattering. |
| <code>has_fire?</code> | <code>boolean</code> | Boolean flag for has fire. |
| <code>has_acid?</code> | <code>boolean</code> | Boolean flag for has acid. |
| <code>has_electricity?</code> | <code>boolean</code> | Boolean flag for has electricity. |
| <code>has_fume?</code> | <code>boolean</code> | Boolean flag for has fume. |
| <code>moppable?</code> | <code>boolean</code> | Boolean flag for moppable. |
| <code>accelerated_decay?</code> | <code>boolean</code> | Boolean flag for accelerated decay. |
| <code>display_items?</code> | <code>boolean</code> | Boolean flag for display items. |
| <code>display_field?</code> | <code>boolean</code> | Boolean flag for display field. |
| <code>linear_half_life?</code> | <code>boolean</code> | Boolean flag for linear half life. |
| <code>indestructible?</code> | <code>boolean</code> | Boolean flag for indestructible. |
| <code>mopsafe?</code> | <code>boolean</code> | Boolean flag for mopsafe. |
| <code>decrease_intensity_on_contact?</code> | <code>boolean</code> | Boolean flag for decrease intensity on contact. |

#### `ForestBiomeComponentDefinitionOptions` {#forestbiomecomponentdefinitionoptions}

<!-- ccb-lua-class:ForestBiomeComponentDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:5795</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5795)

Data structure for forest biome component definition options.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable forest biome component id. |
| <code>chance?</code> | <code>integer</code> | Feature chance; defaults to 0. |
| <code>sequence?</code> | <code>integer</code> | Feature sequence; defaults to 0. |
| <code>types?</code> | <code>PlatformWeightedEntry[]</code> | Component types; duplicate ids replace weights. |

#### `ForestBiomeMapgenDefinitionOptions` {#forestbiomemapgendefinitionoptions}

<!-- ccb-lua-class:ForestBiomeMapgenDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:6046</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6046)

Data structure for forest biome mapgen definition options.

**Fields (9):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable forest biome mapgen id. |
| <code>sparseness_adjacency_factor?</code> | <code>integer</code> | Integer value for sparseness adjacency factor. |
| <code>item_group?</code> | <code>string</code> | String or ID for item group. |
| <code>item_group_chance?</code> | <code>integer</code> | Integer value for item group chance. |
| <code>item_spawn_iterations?</code> | <code>integer</code> | Integer value for item spawn iterations. |
| <code>terrains?</code> | <code>string[]</code> | Array list for terrains. |
| <code>components?</code> | <code>string[]</code> | Array list for components. |
| <code>groundcover?</code> | <code>PlatformWeightedEntry[]</code> | Array list for groundcover. |
| <code>terrain_furniture?</code> | <code>table&lt;string, {chance: integer, furniture: PlatformWeightedEntry[]}&gt;</code> | Mapping table for terrain furniture. |

#### `FurnitureDefinitionOptions` {#furnituredefinitionoptions}

<!-- ccb-lua-class:FurnitureDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:4622</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4622)

Data structure for furniture definition options.

**Fields (25):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable furniture id. |
| <code>name</code> | <code>string&#124;LocalizedText</code> | Player-facing furniture name. |
| <code>description?</code> | <code>string&#124;LocalizedText</code> | Furniture description. |
| <code>color</code> | <code>string</code> | Native color name. |
| <code>color_grading_mask?</code> | [<code>CcbMapColorGradingMask</code>](services-world.md#ccbmapcolorgradingmask) | Type-level sprite recoloring; omitted or nil means no grading in this complete definition. |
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
| <code>bash?</code> | [<code>TileBashOptions</code>](class-index.md#tilebashoptions) | Configuration field for bash. |
| <code>deconstruct_drops?</code> | <code>string</code> | Item group recovered by deconstructing the furniture. |

#### `GateDefinitionOptions` {#gatedefinitionoptions}

<!-- ccb-lua-class:GateDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:4699</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4699)

Data structure for gate definition options.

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

#### `HarvestDefinitionOptions` {#harvestdefinitionoptions}

<!-- ccb-lua-class:HarvestDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:2380</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2380)

Data structure for harvest definition options.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable harvest-list id referenced by monsters or other native content. |
| <code>message?</code> | <code>string</code> | Player-facing message used when this harvest is available. |
| <code>leftovers?</code> | <code>string</code> | Native item id left after butchery; defaults to `ruined_chunks`. |
| <code>butchery_requirements?</code> | <code>string</code> | Native butchery-requirements id; defaults to `default`. |

#### `HarvestDropTypeDefinitionOptions` {#harvestdroptypedefinitionoptions}

<!-- ccb-lua-class:HarvestDropTypeDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:2361</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2361)

Data structure for harvest drop type definition options.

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

#### `HelpTopicDefinitionOptions` {#helptopicdefinitionoptions}

<!-- ccb-lua-class:HelpTopicDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:4158</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4158)

Data structure for help topic definition options.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable Lua-first help-topic id. |
| <code>title</code> | <code>string&#124;LocalizedText</code> | Player-facing topic title; plural text is rejected. |
| <code>order?</code> | <code>integer</code> | Optional global display order; omitted topics append in deterministic Mod load order. |

#### `HitRangeDefinition` {#hitrangedefinition}

<!-- ccb-lua-class:HitRangeDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:3502</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3502)

Data structure for hit range definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>&#x27;global&#x27;</code> | Singleton identity; use `content.replace`. |

#### `HitRangeDefinitionOptions` {#hitrangedefinitionoptions}

<!-- ccb-lua-class:HitRangeDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:3499</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3499)

Data structure for hit range definition options.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>even_good</code> | <code>integer[]</code> | Dense global dispersion table indexed by range. |

#### `ItemActionDefinition` {#itemactiondefinition}

<!-- ccb-lua-class:ItemActionDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:2211</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2211)

Data structure for item action definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |

#### `ItemActionDefinitionOptions` {#itemactiondefinitionoptions}

<!-- ccb-lua-class:ItemActionDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:2207</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2207)

Data structure for item action definition options.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable item-action id. |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | Display name; defaults to the id. Plural text is rejected. |

#### `ItemAmmunitionDefinitionOptions` {#itemammunitiondefinitionoptions}

<!-- ccb-lua-class:ItemAmmunitionDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:1367</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L1367)

Data structure for item ammunition definition options.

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

#### `ItemCategoryDefinitionOptions` {#itemcategorydefinitionoptions}

<!-- ccb-lua-class:ItemCategoryDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:6388</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6388)

Data structure for item category definition options.

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable inventory category id. |
| <code>header?</code> | <code>string&#124;LocalizedText</code> | Inventory header; defaults to id. Plural text is rejected. |
| <code>noun?</code> | <code>string&#124;LocalizedText</code> | Noun used in descriptive text; defaults to header. Plural text is rejected. |
| <code>sort_rank?</code> | <code>integer</code> | Lower ranks sort first. |
| <code>spawn_rate?</code> | <code>number</code> | Non-negative item spawn multiplier. |
| <code>zone?</code> | <code>string</code> | Default zone id. |

#### `ItemDefinitionOptions` {#itemdefinitionoptions}

<!-- ccb-lua-class:ItemDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:1125</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L1125)

Data structure for item definition options.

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
| <code>color_grading_mask?</code> | [<code>CcbColorGradingMask</code>](services-world.md#ccbcolorgradingmask) | Omit to inherit from `copy_from`; `{}` sets an identity mask. |
| <code>category?</code> | <code>string</code> | Native item-category id. |
| <code>looks_like?</code> | <code>string</code> | Tileset key used for presentation fallback; need not identify a registered item. |
| <code>ascii_picture?</code> | <code>string</code> | Native ASCII art id for the item. |
| <code>snippet_category?</code> | <code>string</code> | Snippet category from which the item draws descriptions. |
| <code>variant_kind?</code> | <code>&#x27;generic&#x27;&#124;&#x27;gun&#x27;&#124;&#x27;drug&#x27;</code> | Selects the category of the native item-variant option. |
| <code>melee_to_hit?</code> | <code>integer</code> | Native melee accuracy modifier. |
| <code>melee_accuracy?</code> | [<code>ItemMeleeAccuracyOptions</code>](class-index.md#itemmeleeaccuracyoptions) | Compute to-hit from the native melee profile. Supply either melee_accuracy or melee_to_hit. |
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

#### `ItemGroupDefinitionOptions` {#itemgroupdefinitionoptions}

<!-- ccb-lua-class:ItemGroupDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:2802</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2802)

Data structure for item group definition options.

**Fields (8):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable native item-group id. |
| <code>kind?</code> | <code>&#x27;distribution&#x27;&#124;&#x27;collection&#x27;</code> | Configuration field for kind. |
| <code>with_ammo?</code> | <code>integer</code> | Chance from zero through 100. |
| <code>with_magazine?</code> | <code>integer</code> | Chance from zero through 100. |
| <code>container?</code> | <code>string</code> | Item containing the group's output. |
| <code>container_variant?</code> | <code>string</code> | Variant of the group's container item. |
| <code>overflow?</code> | <code>&#x27;none&#x27;&#124;&#x27;spill&#x27;&#124;&#x27;discard&#x27;</code> | Native overflow behavior for a group with a container. |
| <code>sealed?</code> | <code>boolean</code> | Whether the group's container is sealed. Defaults to true. |

#### `ItemMigrationDefinition` {#itemmigrationdefinition}

<!-- ccb-lua-class:ItemMigrationDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:4911</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4911)

Data structure for item migration definition.

#### `ItemMigrationDefinitionOptions` {#itemmigrationdefinitionoptions}

<!-- ccb-lua-class:ItemMigrationDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:4900</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4900)

Data structure for item migration definition options.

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

#### `ItemVariantDefinitionOptions` {#itemvariantdefinitionoptions}

<!-- ccb-lua-class:ItemVariantDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:1340</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L1340)

Data structure for item variant definition options.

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

#### `JsonFlagDefinitionOptions` {#jsonflagdefinitionoptions}

<!-- ccb-lua-class:JsonFlagDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:6236</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6236)

Data structure for json flag definition options.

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

#### `LimbScoreDefinition` {#limbscoredefinition}

<!-- ccb-lua-class:LimbScoreDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:3495</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3495)

Data structure for limb score definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |

#### `LimbScoreDefinitionOptions` {#limbscoredefinitionoptions}

<!-- ccb-lua-class:LimbScoreDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:3489</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3489)

Data structure for limb score definition options.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable limb-score id. |
| <code>name?</code> | <code>string</code> | Player-facing score name; defaults to id. |
| <code>affected_by_wounds?</code> | <code>boolean</code> | Whether wounds reduce this score. |
| <code>affected_by_encumbrance?</code> | <code>boolean</code> | Whether encumbrance reduces this score. |

#### `MagazineWellDefinitionOptions` {#magazinewelldefinitionoptions}

<!-- ccb-lua-class:MagazineWellDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:1823</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L1823) · **Inherits:** [<code>ItemSizedPocketOptions</code>](class-index.md#itemsizedpocketoptions)

Data structure for magazine well definition options.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>flags?</code> | <code>string[]</code> | Alternative to allowed_flags for magazine wells. |

#### `MagicTypeDefinitionOptions` {#magictypedefinitionoptions}

<!-- ccb-lua-class:MagicTypeDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:4973</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4973)

Data structure for magic type definition options.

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

#### `MapExtraCollectionDefinitionOptions` {#mapextracollectiondefinitionoptions}

<!-- ccb-lua-class:MapExtraCollectionDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:3600</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3600)

Data structure for map extra collection definition options.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable map-extra collection id. |
| <code>chance?</code> | <code>integer</code> | Non-negative collection selection chance; defaults to zero. |

#### `MapExtraDefinitionOptions` {#mapextradefinitionoptions}

<!-- ccb-lua-class:MapExtraDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:4830</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4830)

Data structure for map extra definition options.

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

#### `MapTileToken` {#maptiletoken}

<!-- ccb-lua-class:MapTileToken -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:508</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L508)

Data structure for map tile token.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>position</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | Explicit absolute map-square position captured by this token. |
| <code>runtime_generation</code> | <code>integer</code> | Lua Platform runtime generation bound at issuance. |
| <code>world_generation</code> | <code>integer</code> | World generation bound at issuance. |
| <code>owner_generation</code> | <code>integer</code> | Active map-token owner generation; changes on runtime/world/map reset. |
| <code>is_valid</code> | <code>fun(self: MapTileToken): boolean</code> | False when the owner/runtime/world, z-level, bounds, or loaded bubble no longer match. |

#### `MapgenTransactionFootprint` {#mapgentransactionfootprint}

<!-- ccb-lua-class:MapgenTransactionFootprint -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:13863</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13863)

Data structure for mapgen transaction footprint.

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

#### `MapgenTransactionResult` {#mapgentransactionresult}

<!-- ccb-lua-class:MapgenTransactionResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:13872</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13872)

Data structure for mapgen transaction result.

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>state</code> | <code>&#x27;committed&#x27;</code> | Committed native transaction state; this value is published only after commit. |
| <code>code</code> | <code>&#x27;committed&#x27;</code> | Stable native transaction success code. |
| <code>message</code> | <code>&#x27;&#x27;</code> | Empty native transaction diagnostic on success. |
| <code>footprint</code> | [<code>MapgenTransactionFootprint</code>](#mapgentransactionfootprint) | Exact valid transactional footprint committed by native mapgen. |
| <code>target</code> | [<code>OvermapTileToken</code>](#overmaptiletoken) | Exact target token supplied to the transaction. |
| <code>update</code> | [<code>MapgenUpdateToken</code>](#mapgenupdatetoken) | Exact update token supplied to the transaction. |

#### `MapgenUpdateToken` {#mapgenupdatetoken}

<!-- ccb-lua-class:MapgenUpdateToken -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:13856</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13856)

Data structure for mapgen update token.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | GameId&lt;update_mapgen&gt; Typed identity of the registered update-mapgen definition. |
| <code>runtime_generation</code> | <code>integer</code> | Lua Platform runtime generation bound at issuance. |
| <code>world_generation</code> | <code>integer</code> | World generation bound at issuance. |
| <code>owner_is_current</code> | <code>fun(self: MapgenUpdateToken): boolean</code> | False when the issuing runtime owner is no longer live. |
| <code>is_valid</code> | <code>fun(self: MapgenUpdateToken): boolean</code> | False when the owner, runtime, world, or registered update-mapgen identity is stale. |

#### `MartialArtDefinitionOptions` {#martialartdefinitionoptions}

<!-- ccb-lua-class:MartialArtDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:4455</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4455)

Data structure for martial art definition options.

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

#### `MaterialDefinitionOptions` {#materialdefinitionoptions}

<!-- ccb-lua-class:MaterialDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:6308</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6308)

Data structure for material definition options.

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
| <code>specific_heat_liquid?</code> | <code>number</code> | Numeric value for specific heat liquid. |
| <code>specific_heat_solid?</code> | <code>number</code> | Numeric value for specific heat solid. |
| <code>latent_heat?</code> | <code>number</code> | Numeric value for latent heat. |
| <code>freezing_point?</code> | <code>number</code> | Celsius. |
| <code>rotting?</code> | <code>boolean</code> | Boolean flag for rotting. |
| <code>soft?</code> | <code>boolean</code> | Boolean flag for soft. |
| <code>uncomfortable?</code> | <code>boolean</code> | Boolean flag for uncomfortable. |
| <code>conductive?</code> | <code>boolean</code> | Boolean flag for conductive. |

#### `MigrationDefinition` {#migrationdefinition}

<!-- ccb-lua-class:MigrationDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:4893</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4893)

Data structure for migration definition.

#### `MigrationDefinitionOptions` {#migrationdefinitionoptions}

<!-- ccb-lua-class:MigrationDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:4888</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4888)

Data structure for migration definition options.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>kind</code> | <code>&#x27;bionic&#x27;&#124;&#x27;effect&#x27;&#124;&#x27;field_type&#x27;&#124;&#x27;furniture&#x27;&#124;&#x27;oter&#x27;&#124;&#x27;overmap_special&#x27;&#124;&#x27;proficiency&#x27;&#124;&#x27;terrain&#x27;&#124;&#x27;trap&#x27;&#124;&#x27;var&#x27;&#124;&#x27;vehicle_part&#x27;</code> | Native migration target kind. |
| <code>from</code> | <code>string</code> | Legacy id being migrated. |
| <code>to?</code> | <code>string</code> | New id; empty means removed. |

#### `MissionDefinitionOptions` {#missiondefinitionoptions}

<!-- ccb-lua-class:MissionDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:7415</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7415)

Data structure for mission definition options.

**Fields (10):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |
| <code>name</code> | <code>string&#124;LocalizedText</code> | Translatable text for name. |
| <code>description?</code> | <code>string&#124;LocalizedText</code> | Translatable text for description. |
| <code>goal?</code> | <code>string</code> | Native mission goal enum. |
| <code>difficulty?</code> | <code>integer</code> | Native mission difficulty. |
| <code>value?</code> | <code>integer</code> | Mission reward value. |
| <code>origins?</code> | <code>string[]</code> | Native mission origin enums. |
| <code>item?</code> | <code>string</code> | Item required by find-item goals. |
| <code>item_count?</code> | <code>integer</code> | Required item count; defaults to one. |
| <code>[string]</code> | <code>any</code> | Additional extension key/value entries. |

#### `ModMigrationDefinitionOptions` {#modmigrationdefinitionoptions}

<!-- ccb-lua-class:ModMigrationDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:8101</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L8101)

Data structure for mod migration definition options.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Old Mod ID in a saved world. |
| <code>replace_with?</code> | <code>string</code> | Successor Mod ID. |
| <code>removal_reason?</code> | <code>string&#124;LocalizedText</code> | Shown on removal when there is no successor. |

#### `MonsterAdjustmentDefinition` {#monsteradjustmentdefinition}

<!-- ccb-lua-class:MonsterAdjustmentDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:4929</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4929)

Data structure for monster adjustment definition.

#### `MonsterAdjustmentDefinitionOptions` {#monsteradjustmentdefinitionoptions}

<!-- ccb-lua-class:MonsterAdjustmentDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:4921</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4921)

Data structure for monster adjustment definition options.

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>species</code> | <code>string</code> | Native species id adjusted by this entry. |
| <code>stat?</code> | <code>string</code> | Stat name adjusted (speed, hp, armor...). |
| <code>stat_adjust?</code> | <code>number</code> | Stat multiplier; defaults to 1. |
| <code>flag?</code> | <code>string</code> | Monster flag toggled by this entry. |
| <code>flag_val?</code> | <code>boolean</code> | Flag value; defaults to false. |
| <code>special?</code> | <code>string</code> | Special attack adjusted by this entry. |

#### `MonsterAttackDefinitionOptions` {#monsterattackdefinitionoptions}

<!-- ccb-lua-class:MonsterAttackDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:2455</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2455)

Data structure for monster attack definition options.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable native monster-attack id. |
| <code>cooldown?</code> | <code>number</code> | Finite non-negative default cooldown; defaults to one turn. |
| <code>policy?</code> | <code>string</code> | Named Lua handler returning one boolean. |

#### `MonsterDefenseDefinitionOptions` {#monsterdefensedefinitionoptions}

<!-- ccb-lua-class:MonsterDefenseDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:3130</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3130)

Data structure for monster defense definition options.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Native defense id. |
| <code>chance</code> | <code>integer</code> | Trigger probability from zero through 100. |

#### `MonsterDefinitionOptions` {#monsterdefinitionoptions}

<!-- ccb-lua-class:MonsterDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:3134</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3134)

Data structure for monster definition options.

**Fields (44):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable native monster id. |
| <code>copy_from?</code> | <code>string</code> | Concrete monster or native abstract to inherit before data finalization. |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | Counted name. Omit to keep the inherited name. |
| <code>defense?</code> | [<code>MonsterDefenseDefinitionOptions</code>](#monsterdefensedefinitionoptions) | Native reaction when the monster is struck. |
| <code>plural_name?</code> | <code>string</code> | Player-facing plural name. |
| <code>description?</code> | <code>string&#124;LocalizedText</code> | Player-facing description. |
| <code>symbol?</code> | <code>string</code> | Exactly one display-cell glyph. |
| <code>color?</code> | <code>string</code> | Native color name. |
| <code>color_grading_mask?</code> | [<code>CcbColorGradingMask</code>](services-world.md#ccbcolorgradingmask) | Default sprite mask for instances of this monster type. |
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
| <code>phase?</code> | <code>&#x27;null&#x27;&#124;&#x27;solid&#x27;&#124;&#x27;liquid&#x27;&#124;&#x27;gas&#x27;&#124;&#x27;plasma&#x27;</code> | Configuration field for phase. |
| <code>difficulty_adjustment?</code> | <code>integer</code> | Integer value for difficulty adjustment. |
| <code>hp?</code> | <code>integer</code> | Positive base HP before world scaling. |
| <code>speed?</code> | <code>integer</code> | Non-negative base speed before world scaling. |
| <code>aggression?</code> | <code>integer</code> | Value from -100 through 100. |
| <code>morale?</code> | <code>integer</code> | Integer value for morale. |
| <code>tracking_distance?</code> | <code>integer</code> | At least three tiles. |
| <code>attack_cost?</code> | <code>integer</code> | Non-negative move cost. |
| <code>grab_strength?</code> | <code>integer</code> | Native non-negative grab intensity; defaults to one. |
| <code>melee_skill?</code> | <code>integer</code> | Non-negative melee skill. |
| <code>melee_dice?</code> | <code>integer</code> | Non-negative bonus bash dice. |
| <code>melee_sides?</code> | <code>integer</code> | Non-negative sides per bonus die. |
| <code>melee_armor_penetration?</code> | <code>integer</code> | Integer value for melee armor penetration. |
| <code>dodge?</code> | <code>integer</code> | Non-negative dodge skill. |
| <code>vision_day?</code> | <code>integer</code> | Non-negative daylight vision. |
| <code>vision_night?</code> | <code>integer</code> | Non-negative dark vision. |
| <code>regenerates?</code> | <code>integer</code> | HP regenerated per turn. |
| <code>bleed_rate?</code> | <code>integer</code> | Non-negative percentage. |
| <code>status_chance_multiplier?</code> | <code>number</code> | Finite value from zero through five. |
| <code>luminance?</code> | <code>number</code> | Finite non-negative light emission. |
| <code>regenerates_in_dark?</code> | <code>boolean</code> | Boolean flag for regenerates in dark. |
| <code>regenerates_morale?</code> | <code>boolean</code> | Boolean flag for regenerates morale. |
| <code>aggressive_to_characters?</code> | <code>boolean</code> | Boolean flag for aggressive to characters. |

#### `MonsterFactionDefinitionOptions` {#monsterfactiondefinitionoptions}

<!-- ccb-lua-class:MonsterFactionDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:3350</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3350)

Data structure for monster faction definition options.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable monster-faction id. |
| <code>base?</code> | <code>string</code> | Native MonsterFaction id inherited when no direct relation exists; defaults to the sentinel root. |

#### `MonsterFlagDefinition` {#monsterflagdefinition}

<!-- ccb-lua-class:MonsterFlagDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:3292</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3292)

Data structure for monster flag definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |

#### `MonsterFlagDefinitionOptions` {#monsterflagdefinitionoptions}

<!-- ccb-lua-class:MonsterFlagDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:3289</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3289)

Data structure for monster flag definition options.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable monster-flag id. |

#### `MonsterGroupDefinitionOptions` {#monstergroupdefinitionoptions}

<!-- ccb-lua-class:MonsterGroupDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:2292</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2292)

Data structure for monster group definition options.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable monster-group id. |
| <code>default_monster?</code> | <code>string</code> | Native monster id used when no entry rolls. |
| <code>is_animal?</code> | <code>boolean</code> | Marks the group as animal-only for missions. |
| <code>is_safe?</code> | <code>boolean</code> | Sets the native safe-group flag. |
| <code>load_mode?</code> | <code>&#x27;append&#x27;&#124;&#x27;replace&#x27;</code> | Use with content.add to place a group layer at this Mod's load position. Append creates the group if needed. Replace starts with an empty group. |

#### `MoodFaceDefinitionOptions` {#moodfacedefinitionoptions}

<!-- ccb-lua-class:MoodFaceDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:3423</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3423)

Data structure for mood face definition options.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable mood-face table id. |

#### `MoraleTypeDefinition` {#moraletypedefinition}

<!-- ccb-lua-class:MoraleTypeDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:3267</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3267)

Data structure for morale type definition.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |
| <code>text</code> | <code>fun(self:MoraleTypeDefinition, text:string&#124;LocalizedText):MoraleTypeDefinition</code> | Translatable text for text. |

#### `MoraleTypeDefinitionOptions` {#moraletypedefinitionoptions}

<!-- ccb-lua-class:MoraleTypeDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:3262</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3262)

Data structure for morale type definition options.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable morale-type id. |
| <code>text</code> | <code>string&#124;LocalizedText</code> | Player-facing description; may contain one `%s` item-name placeholder. |
| <code>permanent?</code> | <code>boolean</code> | Whether morale instances of this type are permanent. |

#### `MovementModeDefinitionOptions` {#movementmodedefinitionoptions}

<!-- ccb-lua-class:MovementModeDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:5016</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5016)

Data structure for movement mode definition options.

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

#### `MutationCategoryDefinition` {#mutationcategorydefinition}

<!-- ccb-lua-class:MutationCategoryDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:3390</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3390)

Data structure for mutation category definition.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |
| <code>name</code> | <code>fun(self:MutationCategoryDefinition, text:string&#124;LocalizedText):MutationCategoryDefinition</code> | Translatable text for name. |
| <code>mutagen_message</code> | <code>fun(self:MutationCategoryDefinition, text:string&#124;LocalizedText):MutationCategoryDefinition</code> | Translatable text for mutagen message. |

#### `MutationCategoryDefinitionOptions` {#mutationcategorydefinitionoptions}

<!-- ccb-lua-class:MutationCategoryDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:3377</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3377)

Data structure for mutation category definition options.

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

#### `MutationDefinitionOptions` {#mutationdefinitionoptions}

<!-- ccb-lua-class:MutationDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:7435</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7435)

Data structure for mutation definition options.

**Fields (10):**

| Field | Type | Description |
| --- | --- | --- |
| <code>on_activate?</code> | <code>string</code> | Registered handler called after native activation costs with a MutationActivationPayload. Requires active=true. |
| <code>on_deactivate?</code> | <code>string</code> | Registered handler called after native deactivation and enchantment updates with a MutationActivationPayload, including repeated native deactivation. Requires active=true. |
| <code>activation_stays_on?</code> | <code>boolean</code> | Keep the mutation powered after on_activate. Defaults to false. |
| <code>id</code> | <code>string</code> | String or ID for id. |
| <code>name</code> | <code>string&#124;LocalizedText</code> | Translatable text for name. |
| <code>description</code> | <code>string&#124;LocalizedText</code> | Translatable text for description. |
| <code>activation_message?</code> | <code>string&#124;LocalizedText</code> | Translatable text for activation message. |
| <code>spawn_item_message?</code> | <code>string&#124;LocalizedText</code> | Translatable text for spawn item message. |
| <code>ranged_mutation_message?</code> | <code>string&#124;LocalizedText</code> | Translatable text for ranged mutation message. |
| <code>[string]</code> | <code>any</code> | Additional extension key/value entries. |

#### `MutationTypeDefinition` {#mutationtypedefinition}

<!-- ccb-lua-class:MutationTypeDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:3366</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3366)

Data structure for mutation type definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |

#### `MutationTypeDefinitionOptions` {#mutationtypedefinitionoptions}

<!-- ccb-lua-class:MutationTypeDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:3363</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3363)

Data structure for mutation type definition options.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable mutation-type grouping id. |

#### `NamedColorDefinition` {#namedcolordefinition}

<!-- ccb-lua-class:NamedColorDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:3467</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3467)

Data structure for named color definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>name</code> | <code>string</code> | String or ID for name. |

#### `NamedColorDefinitionOptions` {#namedcolordefinitionoptions}

<!-- ccb-lua-class:NamedColorDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:3460</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3460)

Data structure for named color definition options.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>name</code> | <code>string</code> | Stable player-facing color name. |
| <code>red?</code> | <code>integer</code> | Red channel from 0 through 255. |
| <code>green?</code> | <code>integer</code> | Green channel from 0 through 255. |
| <code>blue?</code> | <code>integer</code> | Blue channel from 0 through 255. |
| <code>alpha?</code> | <code>integer</code> | Alpha channel from 0 through 255; defaults to 255. |

#### `NestedRecipeCategoryDefinitionOptions` {#nestedrecipecategorydefinitionoptions}

<!-- ccb-lua-class:NestedRecipeCategoryDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:2079</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2079)

Data structure for nested recipe category definition options.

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

#### `NpcClassDefinition` {#npcclassdefinition}

<!-- ccb-lua-class:NpcClassDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:6594</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6594)

Data structure for npc class definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |

#### `NpcClassDefinitionOptions` {#npcclassdefinitionoptions}

<!-- ccb-lua-class:NpcClassDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:6573</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6573)

Data structure for npc class definition options.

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
| <code>strength?</code> | [<code>NpcDistribution</code>](class-index.md#npcdistribution) | Configuration field for strength. |
| <code>dexterity?</code> | [<code>NpcDistribution</code>](class-index.md#npcdistribution) | Configuration field for dexterity. |
| <code>intelligence?</code> | [<code>NpcDistribution</code>](class-index.md#npcdistribution) | Configuration field for intelligence. |
| <code>perception?</code> | [<code>NpcDistribution</code>](class-index.md#npcdistribution) | Configuration field for perception. |
| <code>skills?</code> | <code>table&lt;string, number&#124;NpcDistribution&gt;</code> | Base skill distributions keyed by skill id. |
| <code>bonus_skills?</code> | <code>table&lt;string, number&#124;NpcDistribution&gt;</code> | Bonus skill distributions keyed by skill id. |
| <code>shop_groups?</code> | <code>NpcShopGroupOptions[]</code> | Array list for shop groups. |
| <code>price_rules?</code> | <code>NpcPriceRuleOptions[]</code> | Array list for price rules. |

#### `NpcDefinition` {#npcdefinition}

<!-- ccb-lua-class:NpcDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:6619</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6619)

Data structure for npc definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |

#### `NpcDefinitionOptions` {#npcdefinitionoptions}

<!-- ccb-lua-class:NpcDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:6598</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6598)

Data structure for npc definition options.

**Fields (16):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable NPC-template id. |
| <code>unique_name?</code> | <code>string&#124;LocalizedText</code> | Fixed personal name; plural text is rejected. |
| <code>suffix?</code> | <code>string&#124;LocalizedText</code> | Display-name suffix; plural text is rejected. |
| <code>temporary_suffix?</code> | <code>string&#124;LocalizedText</code> | Temporary display-name suffix; plural text is rejected. |
| <code>gender?</code> | <code>&#x27;male&#x27;&#124;&#x27;female&#x27;&#124;&#x27;random&#x27;</code> | Configuration field for gender. |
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

#### `OmtPlaceholderDefinitionOptions` {#omtplaceholderdefinitionoptions}

<!-- ccb-lua-class:OmtPlaceholderDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:5744</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5744)

Data structure for omt placeholder definition options.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable overmap terrain placeholder id. |
| <code>grid</code> | <code>string[]</code> | Exactly 24 strings of 24 binary cells (`0` or `1`). |

#### `OptionSliderDefinitionOptions` {#optionsliderdefinitionoptions}

<!-- ccb-lua-class:OptionSliderDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:5684</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5684)

Data structure for option slider definition options.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable option slider id. |
| <code>name</code> | <code>string</code> | Display name. |
| <code>context?</code> | <code>string</code> | Option-page context. |
| <code>default_level?</code> | <code>integer</code> | Default level; defaults to zero. |
| <code>levels</code> | <code>OptionSliderLevel[]</code> | One or more densely numbered levels. |

#### `OrderedAmmunitionTypeOptions` {#orderedammunitiontypeoptions}

<!-- ccb-lua-class:OrderedAmmunitionTypeOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:7860</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7860)

Data structure for ordered ammunition type options.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | Translatable text for name. |
| <code>default_item</code> | <code>string</code> | String or ID for default item. |

#### `OrderedMagicType` {#orderedmagictype}

<!-- ccb-lua-class:OrderedMagicType -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:8024</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L8024)

Data structure for ordered magic type.

**Fields (14):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id?</code> | <code>string</code> | Set id or abstract. |
| <code>abstract?</code> | <code>string</code> | String or ID for abstract. |
| <code>copy_from?</code> | <code>string</code> | Parent magic type or abstract id. |
| <code>get_level_formula?</code> | <code>string</code> | Named Lua handler receiving `{ magic_type_id, spell_id, phase, input, experience, caster }` (`phase = "level_for_experience"`) and returning a non-negative level, paired with exp_for_level_formula. |
| <code>exp_for_level_formula?</code> | <code>string</code> | Named Lua handler receiving `{ magic_type_id, spell_id, phase, input, level, caster }` (`phase = "experience_for_level"`) and returning non-negative required experience. |
| <code>casting_xp_formula?</code> | <code>string</code> | Named Lua handler receiving `{ magic_type_id, spell_id, phase, input, caster }` (`phase = "casting_experience"`) and returning non-negative casting experience. |
| <code>failure_chance_formula?</code> | <code>string</code> | Named Lua handler receiving `{ magic_type_id, spell_id, phase, input, caster }` (`phase = "failure_chance"`) and returning a failure chance in `0..1`. |
| <code>energy_source?</code> | <code>string&#124;StaticSpellEnergy</code> | Configuration field for energy source. |
| <code>cannot_cast_flags?</code> | <code>string&#124;string[]</code> | Native blocking Character flags, added to inherited flags. |
| <code>cannot_cast_message?</code> | <code>string&#124;LocalizedText</code> | Translatable text for cannot cast message. |
| <code>max_book_level?</code> | <code>integer</code> | Integer value for max book level. |
| <code>failure_cost_fraction?</code> | <code>number</code> | Fraction of the casting cost paid on failure. Defaults to 0. |
| <code>failure_experience_fraction?</code> | <code>number</code> | Fraction of casting experience gained on failure. Defaults to 0.2. |
| <code>on_failure?</code> | <code>string</code> | Handler for a new magic type. Children inherit it with its defining Mod. |

#### `OrderedMapExtraCollectionOptions` {#orderedmapextracollectionoptions}

<!-- ccb-lua-class:OrderedMapExtraCollectionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:8073</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L8073)

Data structure for ordered map extra collection options.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |
| <code>copy_from?</code> | <code>string</code> | String or ID for copy from. |
| <code>chance?</code> | <code>integer</code> | Integer value for chance. |
| <code>extras?</code> | <code>WeightedMapExtra[]</code> | Array list for extras. |
| <code>add_extras?</code> | <code>WeightedMapExtra[]</code> | Array list for add extras. |

#### `OrderedMapExtraGenerator` {#orderedmapextragenerator}

<!-- ccb-lua-class:OrderedMapExtraGenerator -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:7878</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7878)

Data structure for ordered map extra generator.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>method</code> | <code>&quot;null&quot;&#124;&quot;mapgen&quot;&#124;&quot;update_mapgen&quot;&#124;&quot;map_extra_function&quot;</code> | Configuration field for method. |
| <code>id</code> | <code>string</code> | String or ID for id. |

#### `OrderedMapExtraOptions` {#orderedmapextraoptions}

<!-- ccb-lua-class:OrderedMapExtraOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:7882</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7882)

Data structure for ordered map extra options.

**Fields (11):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |
| <code>copy_from?</code> | <code>string</code> | String or ID for copy from. |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | Translatable text for name. |
| <code>description?</code> | <code>string&#124;LocalizedText</code> | Translatable text for description. |
| <code>generator?</code> | [<code>OrderedMapExtraGenerator</code>](#orderedmapextragenerator) | Configuration field for generator. |
| <code>symbol?</code> | <code>string</code> | String or ID for symbol. |
| <code>color?</code> | <code>string</code> | String or ID for color. |
| <code>visibility?</code> | <code>string</code> | String or ID for visibility. |
| <code>z_levels?</code> | <code>[integer, integer]</code> | Configuration field for z levels. |
| <code>flags?</code> | <code>string[]</code> | Array list for flags. |
| <code>add_flags?</code> | <code>string[]</code> | Array list for add flags. |

#### `OrderedRegionSettingsForest` {#orderedregionsettingsforest}

<!-- ccb-lua-class:OrderedRegionSettingsForest -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:7952</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7952)

Data structure for ordered region settings forest.

**Fields (10):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |
| <code>copy_from?</code> | <code>string</code> | Parent id; a matching id overrides the previous definition. |
| <code>noise_threshold_forest?</code> | <code>number</code> | Numeric value for noise threshold forest. |
| <code>noise_threshold_forest_thick?</code> | <code>number</code> | Numeric value for noise threshold forest thick. |
| <code>noise_threshold_swamp_adjacent_water?</code> | <code>number</code> | Numeric value for noise threshold swamp adjacent water. |
| <code>noise_threshold_swamp_isolated?</code> | <code>number</code> | Numeric value for noise threshold swamp isolated. |
| <code>forest_threshold_limit?</code> | <code>number</code> | Numeric value for forest threshold limit. |
| <code>river_floodplain_buffer_distance_min?</code> | <code>integer</code> | Integer value for river floodplain buffer distance min. |
| <code>river_floodplain_buffer_distance_max?</code> | <code>integer</code> | Integer value for river floodplain buffer distance max. |
| <code>forest_threshold_increase?</code> | <code>[number,number,number,number]</code> | North, east, south and west. |

#### `OrderedRegionSettingsForestMapgen` {#orderedregionsettingsforestmapgen}

<!-- ccb-lua-class:OrderedRegionSettingsForestMapgen -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:7983</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7983)

Data structure for ordered region settings forest mapgen.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |
| <code>copy_from?</code> | <code>string</code> | Parent id; a matching id overrides the previous definition. |
| <code>biomes?</code> | <code>string[]</code> | Array list for biomes. |
| <code>add_biomes?</code> | <code>string[]</code> | Array list for add biomes. |

#### `OrderedRegionSettingsForestTrail` {#orderedregionsettingsforesttrail}

<!-- ccb-lua-class:OrderedRegionSettingsForestTrail -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:7967</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7967)

Data structure for ordered region settings forest trail.

**Fields (11):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |
| <code>copy_from?</code> | <code>string</code> | Parent id; a matching id overrides the previous definition. |
| <code>chance?</code> | <code>integer</code> | Integer value for chance. |
| <code>border_point_chance?</code> | <code>integer</code> | Integer value for border point chance. |
| <code>minimum_forest_size?</code> | <code>integer</code> | Integer value for minimum forest size. |
| <code>random_point_min?</code> | <code>integer</code> | Integer value for random point min. |
| <code>random_point_max?</code> | <code>integer</code> | Integer value for random point max. |
| <code>random_point_size_scalar?</code> | <code>integer</code> | Integer value for random point size scalar. |
| <code>trailhead_chance?</code> | <code>integer</code> | Integer value for trailhead chance. |
| <code>trailhead_road_distance?</code> | <code>integer</code> | Integer value for trailhead road distance. |
| <code>trailheads?</code> | <code>RegionWeightedId[]</code> | Array list for trailheads. |

#### `OrderedRegionSettingsLake` {#orderedregionsettingslake}

<!-- ccb-lua-class:OrderedRegionSettingsLake -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:7913</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7913)

Data structure for ordered region settings lake.

**Fields (7):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |
| <code>copy_from?</code> | <code>string</code> | Parent id; a matching id overrides the previous definition. |
| <code>noise_threshold_lake?</code> | <code>number</code> | Numeric value for noise threshold lake. |
| <code>lake_size_min?</code> | <code>integer</code> | Integer value for lake size min. |
| <code>lake_depth?</code> | <code>integer</code> | Integer value for lake depth. |
| <code>shore_terrains?</code> | <code>string[]</code> | Array list for shore terrains. |
| <code>shore_aliases?</code> | <code>{terrain:string,match:string,alias:string}[]</code> | Array list for shore aliases. |

#### `OrderedRegionSettingsMapExtras` {#orderedregionsettingsmapextras}

<!-- ccb-lua-class:OrderedRegionSettingsMapExtras -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:8013</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L8013)

Data structure for ordered region settings map extras.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |
| <code>copy_from?</code> | <code>string</code> | Parent id; a matching id overrides the previous definition. |
| <code>extras?</code> | <code>string[]</code> | Array list for extras. |
| <code>add_extras?</code> | <code>string[]</code> | Array list for add extras. |
| <code>remove_extras?</code> | <code>string[]</code> | Array list for remove extras. |

#### `OrderedRegionSettingsOcean` {#orderedregionsettingsocean}

<!-- ccb-lua-class:OrderedRegionSettingsOcean -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:7925</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7925)

Data structure for ordered region settings ocean.

**Fields (10):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |
| <code>copy_from?</code> | <code>string</code> | Parent id; a matching id overrides the previous definition. |
| <code>noise_threshold_ocean?</code> | <code>number</code> | Numeric value for noise threshold ocean. |
| <code>ocean_size_min?</code> | <code>integer</code> | Integer value for ocean size min. |
| <code>ocean_depth?</code> | <code>integer</code> | Integer value for ocean depth. |
| <code>sandy_beach_width?</code> | <code>integer</code> | Integer value for sandy beach width. |
| <code>ocean_start_north?</code> | <code>integer&#124;false</code> | Pass false to clear the inherited boundary. |
| <code>ocean_start_east?</code> | <code>integer&#124;false</code> | Pass false to clear the inherited boundary. |
| <code>ocean_start_west?</code> | <code>integer&#124;false</code> | Pass false to clear the inherited boundary. |
| <code>ocean_start_south?</code> | <code>integer&#124;false</code> | Pass false to clear the inherited boundary. |

#### `OrderedRegionSettingsRavine` {#orderedregionsettingsravine}

<!-- ccb-lua-class:OrderedRegionSettingsRavine -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:7940</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7940)

Data structure for ordered region settings ravine.

**Fields (7):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |
| <code>copy_from?</code> | <code>string</code> | Parent id; a matching id overrides the previous definition. |
| <code>num_ravines?</code> | <code>integer</code> | Integer value for num ravines. |
| <code>ravine_width?</code> | <code>integer</code> | Integer value for ravine width. |
| <code>ravine_range?</code> | <code>integer</code> | Integer value for ravine range. |
| <code>ravine_depth?</code> | <code>integer</code> | Integer value for ravine depth. |
| <code>bottom_terrain?</code> | <code>string</code> | String or ID for bottom terrain. |

#### `OrderedRegionSettingsRiver` {#orderedregionsettingsriver}

<!-- ccb-lua-class:OrderedRegionSettingsRiver -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:7901</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7901)

Data structure for ordered region settings river.

**Fields (7):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |
| <code>copy_from?</code> | <code>string</code> | Parent id; a matching id overrides the previous definition. |
| <code>river_scale?</code> | <code>integer</code> | Integer value for river scale. |
| <code>river_frequency?</code> | <code>number</code> | Numeric value for river frequency. |
| <code>river_branch_chance?</code> | <code>number</code> | Numeric value for river branch chance. |
| <code>river_branch_remerge_chance?</code> | <code>number</code> | Numeric value for river branch remerge chance. |
| <code>river_branch_scale_decrease?</code> | <code>number</code> | Numeric value for river branch scale decrease. |

#### `OrderedRegionSettingsTerrainFurniture` {#orderedregionsettingsterrainfurniture}

<!-- ccb-lua-class:OrderedRegionSettingsTerrainFurniture -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:7992</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7992)

Data structure for ordered region settings terrain furniture.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |
| <code>copy_from?</code> | <code>string</code> | Parent id; a matching id overrides the previous definition. |
| <code>replacements?</code> | <code>string[]</code> | Array list for replacements. |

#### `OrderedRegionTerrainFurniture` {#orderedregionterrainfurniture}

<!-- ccb-lua-class:OrderedRegionTerrainFurniture -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:8000</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L8000)

Data structure for ordered region terrain furniture.

**Fields (8):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |
| <code>copy_from?</code> | <code>string</code> | Parent id; a matching id overrides the previous definition. |
| <code>terrain?</code> | <code>string</code> | String or ID for terrain. |
| <code>furniture?</code> | <code>string</code> | String or ID for furniture. |
| <code>terrain_choices?</code> | <code>RegionWeightedId[]</code> | Array list for terrain choices. |
| <code>furniture_choices?</code> | <code>RegionWeightedId[]</code> | Array list for furniture choices. |
| <code>add_terrain_choices?</code> | <code>RegionWeightedId[]</code> | Array list for add terrain choices. |
| <code>add_furniture_choices?</code> | <code>RegionWeightedId[]</code> | Array list for add furniture choices. |

#### `OrderedSpellStat` {#orderedspellstat}

<!-- ccb-lua-class:OrderedSpellStat -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:21159</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L21159)

Data structure for ordered spell stat.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>handler</code> | <code>string</code> | Named runtime handler evaluated with the spell's dialogue participants. |
| <code>fallback</code> | <code>number</code> | Value available before world callbacks are ready or if the handler fails. |

#### `OrderedVehiclePartLocationOptions` {#orderedvehiclepartlocationoptions}

<!-- ccb-lua-class:OrderedVehiclePartLocationOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:7868</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7868)

Data structure for ordered vehicle part location options.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |
| <code>name</code> | <code>string&#124;LocalizedText</code> | Translatable text for name. |
| <code>description?</code> | <code>string&#124;LocalizedText</code> | Translatable text for description. |
| <code>z_order?</code> | <code>integer</code> | Integer value for z order. |
| <code>list_order?</code> | <code>integer</code> | Integer value for list order. |

#### `OvermapConnectionDefinitionOptions` {#overmapconnectiondefinitionoptions}

<!-- ccb-lua-class:OvermapConnectionDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:2334</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2334)

Data structure for overmap connection definition options.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable overmap-connection id. |

#### `OvermapLandUseCodeDefinition` {#overmaplandusecodedefinition}

<!-- ccb-lua-class:OvermapLandUseCodeDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:3548</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3548)

Data structure for overmap land use code definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |

#### `OvermapLandUseCodeDefinitionOptions` {#overmaplandusecodedefinitionoptions}

<!-- ccb-lua-class:OvermapLandUseCodeDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:3540</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3540)

Data structure for overmap land use code definition options.

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable overmap land-use id. |
| <code>code?</code> | <code>integer</code> | External numeric classification code; defaults to zero. |
| <code>name?</code> | <code>string</code> | Player-facing name; defaults to id. |
| <code>description?</code> | <code>string</code> | Detailed player-facing definition. |
| <code>symbol</code> | <code>string</code> | Exactly one Unicode codepoint. |
| <code>color?</code> | <code>string</code> | Native color name; defaults to black. |

#### `OvermapLocationDefinitionOptions` {#overmaplocationdefinitionoptions}

<!-- ccb-lua-class:OvermapLocationDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:3572</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3572)

Data structure for overmap location definition options.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable overmap-location predicate id. |
| <code>terrains?</code> | <code>string[]</code> | Native terrain-type IDs accepted by this location. |
| <code>flags?</code> | <code>string[]</code> | Native terrain flags accepted by this location. |

#### `OvermapSpecialDefinition` {#overmapspecialdefinition}

<!-- ccb-lua-class:OvermapSpecialDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:6680</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6680)

Data structure for overmap special definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |

#### `OvermapSpecialDefinitionOptions` {#overmapspecialdefinitionoptions}

<!-- ccb-lua-class:OvermapSpecialDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:6664</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6664)

Data structure for overmap special definition options.

**Fields (14):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable overmap-special id. |
| <code>condition_handler?</code> | <code>string</code> | Optional Platform placement-condition handler. |
| <code>on_place?</code> | <code>string</code> | Platform handler invoked when the special is placed. |
| <code>terrains?</code> | <code>OvermapSpecialTerrainOptions[]</code> | Array list for terrains. |
| <code>mutable_overmaps?</code> | <code>table&lt;string, MutableOvermapSpecialTerrainOptions&gt;</code> | Mutable terrain descriptors keyed by overmap id. |
| <code>overmaps?</code> | <code>table&lt;string, MutableOvermapSpecialTerrainOptions&gt;</code> | Alias for mutable_overmaps. |
| <code>connections?</code> | <code>OvermapSpecialConnectionOptions[]</code> | Array list for connections. |
| <code>locations?</code> | <code>string[]</code> | Default overmap-location ids. |
| <code>flags?</code> | <code>string[]</code> | Native overmap-special flags. |
| <code>city_size?</code> | <code>integer[]</code> | Two-element inclusive city-size interval. |
| <code>city_distance?</code> | <code>integer[]</code> | Two-element inclusive city-distance interval. |
| <code>occurrences?</code> | <code>integer[]</code> | Two-element inclusive occurrence interval. |
| <code>priority?</code> | <code>integer</code> | Placement priority. |
| <code>rotate?</code> | <code>boolean</code> | Whether the special may rotate. |

#### `OvermapTerrainDefinition` {#overmapterraindefinition}

<!-- ccb-lua-class:OvermapTerrainDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:6637</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6637)

Data structure for overmap terrain definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |

#### `OvermapTerrainDefinitionOptions` {#overmapterraindefinitionoptions}

<!-- ccb-lua-class:OvermapTerrainDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:6623</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6623)

Data structure for overmap terrain definition options.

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

#### `OvermapTileToken` {#overmaptiletoken}

<!-- ccb-lua-class:OvermapTileToken -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:515</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L515)

Data structure for overmap tile token.

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>position</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | Explicit absolute overmap-terrain (`abs_omt`) position captured by this token. |
| <code>runtime_generation</code> | <code>integer</code> | Lua Platform runtime generation bound at issuance. |
| <code>world_generation</code> | <code>integer</code> | World generation bound at issuance. |
| <code>owner_generation</code> | <code>integer</code> | Active overmap-token owner generation; changes when overmap token ownership is reset. |
| <code>is_valid</code> | <code>fun(self: OvermapTileToken): boolean</code> | False after the owner/runtime/world or absolute OMT identity is invalidated. |
| <code>__tostring</code> | <code>fun(self: OvermapTileToken): string</code> | Stable `OvermapTileToken<position:runtime:world:owner>` identity string. |

**Operators:** <code>eq(OvermapTileToken): boolean Equality compares the absolute OMT position and runtime/world/owner identity generations.</code>

#### `OvermapVisionDefinitionOptions` {#overmapvisiondefinitionoptions}

<!-- ccb-lua-class:OvermapVisionDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:3552</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3552)

Data structure for overmap vision definition options.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable overmap-vision profile id. |

#### `PlantLifecycleDefinition` {#plantlifecycledefinition}

<!-- ccb-lua-class:PlantLifecycleDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:7017</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7017)

Data structure for plant lifecycle definition.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>any</code> | Configuration field for id. |
| <code>on</code> | <code>any</code> | Configuration field for on. |

#### `PlaylistDefinitionOptions` {#playlistdefinitionoptions}

<!-- ccb-lua-class:PlaylistDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:4200</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4200)

Data structure for playlist definition options.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable playlist id; standard native contexts include `title`, `mp3`, `instrument`, and `sound`. |
| <code>shuffle?</code> | <code>boolean</code> | Randomize track order per playlist cycle. |

#### `PostProcessGeneratorDefinition` {#postprocessgeneratordefinition}

<!-- ccb-lua-class:PostProcessGeneratorDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:7021</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7021)

Data structure for post process generator definition.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>any</code> | Configuration field for id. |
| <code>stage</code> | <code>any</code> | Configuration field for stage. |

#### `ProfessionDefinition` {#professiondefinition}

<!-- ccb-lua-class:ProfessionDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:7025</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7025)

Data structure for profession definition.

**Fields (18):**

| Field | Type | Description |
| --- | --- | --- |
| <code>addiction</code> | <code>any</code> | Configuration field for addiction. |
| <code>cbm</code> | <code>any</code> | Configuration field for cbm. |
| <code>flag</code> | <code>any</code> | Configuration field for flag. |
| <code>forbid_trait</code> | <code>any</code> | Configuration field for forbid trait. |
| <code>hobby</code> | <code>any</code> | Configuration field for hobby. |
| <code>id</code> | <code>any</code> | Configuration field for id. |
| <code>items</code> | <code>any</code> | Configuration field for items. |
| <code>martial_art</code> | <code>any</code> | Configuration field for martial art. |
| <code>martial_art_choice</code> | <code>any</code> | Configuration field for martial art choice. |
| <code>mission</code> | <code>any</code> | Configuration field for mission. |
| <code>on_start</code> | <code>any</code> | Configuration field for on start. |
| <code>pet</code> | <code>any</code> | Configuration field for pet. |
| <code>proficiency</code> | <code>any</code> | Configuration field for proficiency. |
| <code>recipe</code> | <code>any</code> | Configuration field for recipe. |
| <code>requirement</code> | <code>any</code> | Configuration field for requirement. |
| <code>skill</code> | <code>any</code> | Configuration field for skill. |
| <code>spell</code> | <code>any</code> | Configuration field for spell. |
| <code>trait</code> | <code>any</code> | Configuration field for trait. |

#### `ProfessionDefinitionOptions` {#professiondefinitionoptions}

<!-- ccb-lua-class:ProfessionDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:7493</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7493)

Data structure for profession definition options.

**Fields (8):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | Translatable text for name. |
| <code>name_male?</code> | <code>string&#124;LocalizedText</code> | Translatable text for name male. |
| <code>name_female?</code> | <code>string&#124;LocalizedText</code> | Translatable text for name female. |
| <code>description?</code> | <code>string&#124;LocalizedText</code> | Translatable text for description. |
| <code>description_male?</code> | <code>string&#124;LocalizedText</code> | Translatable text for description male. |
| <code>description_female?</code> | <code>string&#124;LocalizedText</code> | Translatable text for description female. |
| <code>[string]</code> | <code>any</code> | Additional extension key/value entries. |

#### `ProfessionGroupDefinitionOptions` {#professiongroupdefinitionoptions}

<!-- ccb-lua-class:ProfessionGroupDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:3589</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3589)

Data structure for profession group definition options.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable profession-group id. |

#### `ProfessionItemBonusDefinition` {#professionitembonusdefinition}

<!-- ccb-lua-class:ProfessionItemBonusDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:7045</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7045)

Data structure for profession item bonus definition.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>any</code> | Configuration field for id. |
| <code>when</code> | <code>any</code> | Configuration field for when. |

#### `ProfessionItemSubstitutionDefinition` {#professionitemsubstitutiondefinition}

<!-- ccb-lua-class:ProfessionItemSubstitutionDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:7049</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7049)

Data structure for profession item substitution definition.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>any</code> | Configuration field for id. |
| <code>when</code> | <code>any</code> | Configuration field for when. |

#### `ProficiencyCategoryDefinition` {#proficiencycategorydefinition}

<!-- ccb-lua-class:ProficiencyCategoryDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:6426</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6426)

Data structure for proficiency category definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |

#### `ProficiencyCategoryDefinitionOptions` {#proficiencycategorydefinitionoptions}

<!-- ccb-lua-class:ProficiencyCategoryDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:6421</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6421)

Data structure for proficiency category definition options.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable proficiency category id. |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | Display name; defaults to id. Plural text is rejected. |
| <code>description</code> | <code>string&#124;LocalizedText</code> | Player-facing description; plural text is rejected. |

#### `ProficiencyDefinitionOptions` {#proficiencydefinitionoptions}

<!-- ccb-lua-class:ProficiencyDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:6430</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6430)

Data structure for proficiency definition options.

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
| <code>weakpoint_bonus?</code> | <code>number</code> | Numeric value for weakpoint bonus. |
| <code>weakpoint_penalty?</code> | <code>number</code> | Numeric value for weakpoint penalty. |
| <code>can_learn?</code> | <code>boolean</code> | Boolean flag for can learn. |
| <code>ignore_focus?</code> | <code>boolean</code> | Boolean flag for ignore focus. |
| <code>teachable?</code> | <code>boolean</code> | Boolean flag for teachable. |

#### `RecipeCategoryDefinitionOptions` {#recipecategorydefinitionoptions}

<!-- ccb-lua-class:RecipeCategoryDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:6406</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6406)

Data structure for recipe category definition options.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable `CC_` crafting category id. |
| <code>hidden?</code> | <code>boolean</code> | Boolean flag for hidden. |
| <code>practice?</code> | <code>boolean</code> | Boolean flag for practice. |
| <code>building?</code> | <code>boolean</code> | Boolean flag for building. |
| <code>wildcard?</code> | <code>boolean</code> | Boolean flag for wildcard. |

#### `RecipeDefinitionOptions` {#recipedefinitionoptions}

<!-- ccb-lua-class:RecipeDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:1850</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L1850)

Data structure for recipe definition options.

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
| <code>character_resources?</code> | [<code>RecipeCharacterResources</code>](class-index.md#recipecharacterresources) | Resources charged through native crafting progress. |
| <code>uncraft?</code> | <code>boolean</code> | Whether this is a disassembly recipe staged into the |
| <code>activity_level?</code> | <code>number</code> | native uncraft dictionary. Positive native exertion multiplier. |
| <code>morale_bonus?</code> | <code>integer</code> | Signed native morale modifier. |
| <code>morale_duration_turns?</code> | <code>integer</code> | Non-negative duration of the recipe morale modifier in turns. |

#### `RecipeGroupDefinitionOptions` {#recipegroupdefinitionoptions}

<!-- ccb-lua-class:RecipeGroupDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:2157</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2157)

Data structure for recipe group definition options.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable recipe-group id. |
| <code>building_type?</code> | <code>string</code> | Native camp/building group; defaults to `NONE`. |

#### `RegionSettingsCityDefinitionOptions` {#regionsettingscitydefinitionoptions}

<!-- ccb-lua-class:RegionSettingsCityDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:5950</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5950)

Data structure for region settings city definition options.

**Fields (16):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable region settings city id. |
| <code>extends?</code> | <code>string</code> | Snapshot an earlier native city profile before applying these fields. |
| <code>is_megacity?</code> | <code>boolean</code> | Boolean flag for is megacity. |
| <code>city_size?</code> | <code>integer</code> | Native city-size bound. Required when there is no parent. |
| <code>city_spacing?</code> | <code>integer</code> | Integer value for city spacing. |
| <code>shop_radius?</code> | <code>integer</code> | Integer value for shop radius. |
| <code>shop_sigma?</code> | <code>integer</code> | Integer value for shop sigma. |
| <code>park_radius?</code> | <code>integer</code> | Integer value for park radius. |
| <code>park_sigma?</code> | <code>integer</code> | Integer value for park sigma. |
| <code>name_snippet?</code> | <code>string</code> | String or ID for name snippet. |
| <code>houses?</code> | <code>PlatformWeightedEntry[]</code> | Replace the inherited building pool. |
| <code>add_houses?</code> | <code>PlatformWeightedEntry[]</code> | Add or reweight buildings in the inherited pool. |
| <code>shops?</code> | <code>PlatformWeightedEntry[]</code> | Replace the inherited building pool. |
| <code>add_shops?</code> | <code>PlatformWeightedEntry[]</code> | Add or reweight buildings in the inherited pool. |
| <code>parks?</code> | <code>PlatformWeightedEntry[]</code> | Replace the inherited building pool. |
| <code>add_parks?</code> | <code>PlatformWeightedEntry[]</code> | Add or reweight buildings in the inherited pool. |

#### `RegionSettingsDefinitionOptions` {#regionsettingsdefinitionoptions}

<!-- ccb-lua-class:RegionSettingsDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:5513</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5513)

Data structure for region settings definition options.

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
| <code>feature_flag_settings?</code> | [<code>RegionSettingsFeatureFlagOptions</code>](class-index.md#regionsettingsfeatureflagoptions) | Configuration field for feature flag settings. |
| <code>connections?</code> | [<code>RegionSettingsConnectionOptions</code>](class-index.md#regionsettingsconnectionoptions) | Configuration field for connections. |
| <code>place_swamps?</code> | <code>boolean</code> | Whether swamp placement is enabled; defaults to true. |
| <code>place_roads?</code> | <code>boolean</code> | Whether road placement is enabled; defaults to true. |
| <code>place_railroads?</code> | <code>boolean</code> | Whether railroad placement is enabled; defaults to false. |
| <code>place_railroads_before_roads?</code> | <code>boolean</code> | Whether railroads are placed before roads; defaults to false. |
| <code>place_specials?</code> | <code>boolean</code> | Whether overmap special placement is enabled; defaults to true. |
| <code>neighbor_connections?</code> | <code>boolean</code> | Whether connections may continue into neighboring overmaps; defaults to true. |
| <code>max_urbanity?</code> | <code>number</code> | Maximum urbanity; defaults to 8. |
| <code>npc_spawn_time?</code> | <code>number</code> | Native NPC spawn time; defaults to 4. |
| <code>urbanity_increase?</code> | <code>number[]</code> | Exactly four north/east/south/west increases. |

#### `RegionSettingsForestDefinitionOptions` {#regionsettingsforestdefinitionoptions}

<!-- ccb-lua-class:RegionSettingsForestDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:5189</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5189)

Data structure for region settings forest definition options.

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

#### `RegionSettingsForestMapgenDefinitionOptions` {#regionsettingsforestmapgendefinitionoptions}

<!-- ccb-lua-class:RegionSettingsForestMapgenDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:5269</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5269)

Data structure for region settings forest mapgen definition options.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable region settings forest mapgen id. |
| <code>biomes?</code> | <code>string[]</code> | Forest biome mapgen ids; defaults to {}. |

#### `RegionSettingsForestTrailDefinitionOptions` {#regionsettingsforesttraildefinitionoptions}

<!-- ccb-lua-class:RegionSettingsForestTrailDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:5319</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5319)

Data structure for region settings forest trail definition options.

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

#### `RegionSettingsHighwayDefinitionOptions` {#regionsettingshighwaydefinitionoptions}

<!-- ccb-lua-class:RegionSettingsHighwayDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:5377</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5377)

Data structure for region settings highway definition options.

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

#### `RegionSettingsLakeDefinitionOptions` {#regionsettingslakedefinitionoptions}

<!-- ccb-lua-class:RegionSettingsLakeDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:5079</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5079)

Data structure for region settings lake definition options.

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

#### `RegionSettingsMapExtrasDefinitionOptions` {#regionsettingsmapextrasdefinitionoptions}

<!-- ccb-lua-class:RegionSettingsMapExtrasDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:5285</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5285)

Data structure for region settings map extras definition options.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable region settings map extras id. |
| <code>extras?</code> | <code>string[]</code> | Map extra collection ids; defaults to {}. |

#### `RegionSettingsOceanDefinitionOptions` {#regionsettingsoceandefinitionoptions}

<!-- ccb-lua-class:RegionSettingsOceanDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:5142</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5142)

Data structure for region settings ocean definition options.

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

#### `RegionSettingsRavineDefinitionOptions` {#regionsettingsravinedefinitionoptions}

<!-- ccb-lua-class:RegionSettingsRavineDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:5047</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5047)

Data structure for region settings ravine definition options.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable region settings ravine id. |
| <code>num_ravines?</code> | <code>integer</code> | Number of ravines; defaults to 0. |
| <code>ravine_range?</code> | <code>integer</code> | Ravine range; defaults to 45. |
| <code>ravine_width?</code> | <code>integer</code> | Ravine width; defaults to 1. |
| <code>ravine_depth?</code> | <code>integer</code> | Ravine depth; defaults to -3. |

#### `RegionSettingsRiverDefinitionOptions` {#regionsettingsriverdefinitionoptions}

<!-- ccb-lua-class:RegionSettingsRiverDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:5237</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5237)

Data structure for region settings river definition options.

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable region settings river id. |
| <code>river_scale?</code> | <code>integer</code> | River scale; defaults to 1. |
| <code>river_frequency?</code> | <code>number</code> | River frequency; defaults to 1.5. |
| <code>river_branch_chance?</code> | <code>number</code> | River branch chance; defaults to 64.0. |
| <code>river_branch_remerge_chance?</code> | <code>number</code> | River branch remerge chance; defaults to 4.0. |
| <code>river_branch_scale_decrease?</code> | <code>number</code> | River branch scale decrease; defaults to 1.0. |

#### `RegionSettingsTerrainFurnitureDefinitionOptions` {#regionsettingsterrainfurnituredefinitionoptions}

<!-- ccb-lua-class:RegionSettingsTerrainFurnitureDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:5301</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5301)

Data structure for region settings terrain furniture definition options.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable region settings terrain furniture id. |
| <code>ter_furn?</code> | <code>string[]</code> | Region terrain furniture ids; defaults to {}. |

#### `RegionTerrainFurnitureDefinitionOptions` {#regionterrainfurnituredefinitionoptions}

<!-- ccb-lua-class:RegionTerrainFurnitureDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:5756</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5756)

Data structure for region terrain furniture definition options.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable region terrain furniture id. |
| <code>ter_id?</code> | <code>string</code> | Target terrain id. |
| <code>furn_id?</code> | <code>string</code> | Target furniture id. |
| <code>replace_with_terrain?</code> | <code>PlatformWeightedEntry[]</code> | Replacement terrains; duplicate ids replace weights. |
| <code>replace_with_furniture?</code> | <code>PlatformWeightedEntry[]</code> | Replacement furniture; duplicate ids replace weights. |

#### `RelicProcgenDefinition` {#relicprocgendefinition}

<!-- ccb-lua-class:RelicProcgenDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:7053</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7053)

Data structure for relic procgen definition.

**Fields (9):**

| Field | Type | Description |
| --- | --- | --- |
| <code>activated_spell</code> | <code>any</code> | Configuration field for activated spell. |
| <code>charge</code> | <code>any</code> | Configuration field for charge. |
| <code>id</code> | <code>any</code> | Configuration field for id. |
| <code>item</code> | <code>any</code> | Configuration field for item. |
| <code>on_hit_me</code> | <code>any</code> | Configuration field for on hit me. |
| <code>on_hit_you</code> | <code>any</code> | Configuration field for on hit you. |
| <code>passive_add</code> | <code>any</code> | Configuration field for passive add. |
| <code>passive_multiplier</code> | <code>any</code> | Configuration field for passive multiplier. |
| <code>type</code> | <code>any</code> | Configuration field for type. |

#### `RequirementDefinitionOptions` {#requirementdefinitionoptions}

<!-- ccb-lua-class:RequirementDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:2103</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2103)

Data structure for requirement definition options.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id?</code> | <code>string</code> | Stable reusable requirement id. Omit for an inline builder. |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | Optional player-facing name; plural text is rejected. |

#### `RotatableSymbolDefinition` {#rotatablesymboldefinition}

<!-- ccb-lua-class:RotatableSymbolDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:3474</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3474)

Data structure for rotatable symbol definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>key</code> | <code>string</code> | First glyph, used as the stable transaction identity. |

#### `RotatableSymbolDefinitionOptions` {#rotatablesymboldefinitionoptions}

<!-- ccb-lua-class:RotatableSymbolDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:3471</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3471)

Data structure for rotatable symbol definition options.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>symbols</code> | <code>string[]</code> | Dense array of two or four distinct, single-codepoint glyphs in clockwise order. |

#### `ScenarioDefinitionOptions` {#scenariodefinitionoptions}

<!-- ccb-lua-class:ScenarioDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:2215</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2215)

Data structure for scenario definition options.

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

#### `ScentTypeDefinitionOptions` {#scenttypedefinitionoptions}

<!-- ccb-lua-class:ScentTypeDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:2182</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2182)

Data structure for scent type definition options.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable scent-type id. |

#### `ScoreDefinition` {#scoredefinition}

<!-- ccb-lua-class:ScoreDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:4044</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4044)

Data structure for score definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |

#### `ScoreDefinitionOptions` {#scoredefinitionoptions}

<!-- ccb-lua-class:ScoreDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:4039</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4039)

Data structure for score definition options.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable score id. |
| <code>statistic</code> | <code>string</code> | Native event-statistic id whose value is displayed. |
| <code>description?</code> | <code>string&#124;LocalizedText</code> | Optional format string receiving the statistic value; plural text is rejected. |

#### `ShopkeeperDefinitionOptions` {#shopkeeperdefinitionoptions}

<!-- ccb-lua-class:ShopkeeperDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:4949</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4949)

Data structure for shopkeeper definition options.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable shopkeeper rule id. |
| <code>message?</code> | <code>string&#124;LocalizedText</code> | Override message shown when entries match. |
| <code>default_rate?</code> | <code>integer</code> | Default consumption rate. |
| <code>junk_threshold_cents?</code> | <code>integer</code> | Minimum item value in cents before a shopkeeper treats it as junk; defaults to 1. |
| <code>predicate?</code> | <code>string</code> | Named boolean handler for a dynamic whitelist; receives a detached ShopkeeperWhitelistPayload. |

#### `SkillDefinitionOptions` {#skilldefinitionoptions}

<!-- ccb-lua-class:SkillDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:6144</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6144)

Data structure for skill definition options.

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

#### `SkillDisplayDefinition` {#skilldisplaydefinition}

<!-- ccb-lua-class:SkillDisplayDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:6140</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6140)

Data structure for skill display definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |

#### `SkillDisplayDefinitionOptions` {#skilldisplaydefinitionoptions}

<!-- ccb-lua-class:SkillDisplayDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:6136</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6136)

Data structure for skill display definition options.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable skill display-category id. |
| <code>label?</code> | <code>string&#124;LocalizedText</code> | Player-facing category label; defaults to id. Plural text is rejected. |

#### `SnippetCategoryDefinitionOptions` {#snippetcategorydefinitionoptions}

<!-- ccb-lua-class:SnippetCategoryDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:4171</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4171)

Data structure for snippet category definition options.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable category/tag, including angle brackets when used by recursive expansion. |

#### `SoundEffectDefinitionOptions` {#soundeffectdefinitionoptions}

<!-- ccb-lua-class:SoundEffectDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:4213</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4213)

Data structure for sound effect definition options.

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable ambient sound id. |
| <code>variant?</code> | <code>string</code> | Sound variant id; defaults to `default`. |
| <code>season?</code> | <code>string</code> | Season filter id; empty means every season. |
| <code>is_indoors?</code> | <code>boolean</code> | Indoor filter; omitted means both indoor and outdoor. |
| <code>is_night?</code> | <code>boolean</code> | Night filter; omitted means both day and night. |
| <code>volume?</code> | <code>integer</code> | Native volume from 0 through 128; defaults to 100. |

#### `SoundEffectPreloadDefinitionOptions` {#soundeffectpreloaddefinitionoptions}

<!-- ccb-lua-class:SoundEffectPreloadDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:4229</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4229)

Data structure for sound effect preload definition options.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable ambient sound id to preload. |
| <code>variant?</code> | <code>string</code> | Sound variant id; defaults to `default`. |
| <code>season?</code> | <code>string</code> | Season filter id; empty means every season. |
| <code>is_indoors?</code> | <code>boolean</code> | Indoor filter; omitted means both indoor and outdoor. |
| <code>is_night?</code> | <code>boolean</code> | Night filter; omitted means both day and night. |

#### `SpeciesDefinitionOptions` {#speciesdefinitionoptions}

<!-- ccb-lua-class:SpeciesDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:3296</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3296)

Data structure for species definition options.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable monster-species id. |
| <code>description?</code> | <code>string&#124;LocalizedText</code> | Player-facing species description. |
| <code>footsteps?</code> | <code>string&#124;LocalizedText</code> | Player-facing footstep description; defaults to `footsteps.`. |
| <code>bleeds?</code> | <code>string</code> | Native field-type id produced by bleeding; defaults to `fd_null`. |

#### `SpeechPoolDefinitionOptions` {#speechpooldefinitionoptions}

<!-- ccb-lua-class:SpeechPoolDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:4069</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4069)

Data structure for speech pool definition options.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable speaker or speech-pool label. |

#### `SpeedDescriptionDefinitionOptions` {#speeddescriptiondefinitionoptions}

<!-- ccb-lua-class:SpeedDescriptionDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:2349</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2349)

Data structure for speed description definition options.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable speed-description id. |

#### `SpellDefinitionOptions` {#spelldefinitionoptions}

<!-- ccb-lua-class:SpellDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:7526</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7526)

Data structure for spell definition options.

**Fields (9):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |
| <code>name</code> | <code>string&#124;LocalizedText</code> | Translatable text for name. |
| <code>description</code> | <code>string&#124;LocalizedText</code> | Translatable text for description. |
| <code>skill?</code> | <code>string</code> | Native casting skill. Defaults to spellcraft, which is accepted in worlds without that skill. |
| <code>message?</code> | <code>string&#124;LocalizedText</code> | Casting message. An explicit empty string suppresses it. |
| <code>sound_description?</code> | <code>string&#124;LocalizedText</code> | Translatable text for sound description. |
| <code>caster_condition_fail_message?</code> | <code>string&#124;LocalizedText</code> | Translatable text for caster condition fail message. |
| <code>target_condition_fail_message?</code> | <code>string&#124;LocalizedText</code> | Translatable text for target condition fail message. |
| <code>[string]</code> | <code>any</code> | Additional extension key/value entries. |

#### `StartLocationDefinitionOptions` {#startlocationdefinitionoptions}

<!-- ccb-lua-class:StartLocationDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:3844</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3844)

Data structure for start location definition options.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable start-location id. |
| <code>name</code> | <code>string&#124;LocalizedText</code> | Player-facing location name. Plain strings remain literal; content.text retains native translation. |

#### `StaticMapgenDefinitionOptions` {#staticmapgendefinitionoptions}

<!-- ccb-lua-class:StaticMapgenDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:11493</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L11493)

Data structure for static mapgen definition options.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>kind</code> | <code>&#x27;overmap&#x27;&#124;&#x27;nested&#x27;&#124;&#x27;update&#x27;</code> | Selects the native mapgen registry. |
| <code>id</code> | <code>string&#124;string[]&#124;string[][]</code> | Single ID, or for overmap mapgen a shared-generator list or a grid in row-major order. |
| <code>layout</code> | [<code>StaticOvermapMapgenLayout</code>](class-index.md#staticovermapmapgenlayout) | Configuration field for layout. |
| <code>weight?</code> | <code>integer&#124;StaticMapgenGlobalWeight</code> | Native selection weight or global variable override for overmap and nested variants. |

#### `StaticWidgetConditions` {#staticwidgetconditions}

<!-- ccb-lua-class:StaticWidgetConditions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:8539</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L8539)

Data structure for static widget conditions.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>compare</code> | <code>fun(reading:WidgetReading, operator:&quot;==&quot;&#124;&quot;!=&quot;&#124;&quot;&gt;&quot;&#124;&quot;&gt;=&quot;&#124;&quot;&lt;&quot;&#124;&quot;&lt;=&quot;, threshold:number, argument?:string):StaticDialoguePredicate</code> | Item radiation takes a flag, vitamins, spells and effects take an ID, and variables take a key. Body-part readings use the displayed body part. |
| <code>test</code> | <code>fun(state:WidgetState, argument?:string):StaticDialoguePredicate</code> | Direction, movement, equipment and terrain checks take their direction, ID or flag. |

#### `SubBodyPartDefinitionOptions` {#subbodypartdefinitionoptions}

<!-- ccb-lua-class:SubBodyPartDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:2867</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2867)

Data structure for sub body part definition options.

**Fields (10):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable native sub-body-part id. |
| <code>name</code> | <code>string&#124;LocalizedText</code> | Player-facing singular name. |
| <code>plural_name?</code> | <code>string&#124;LocalizedText</code> | Pair/plural name; defaults to name. |
| <code>parent</code> | <code>string</code> | Existing or same-transaction BodyPart id. |
| <code>opposite?</code> | <code>string</code> | Existing or same-transaction SubBodyPart id; defaults to self. |
| <code>side?</code> | <code>&#x27;left&#x27;&#124;&#x27;right&#x27;&#124;&#x27;both&#x27;</code> | Configuration field for side. |
| <code>secondary?</code> | <code>boolean</code> | Boolean flag for secondary. |
| <code>maximum_coverage?</code> | <code>integer</code> | Positive percentage no greater than 100. |
| <code>similar_body_part?</code> | <code>string</code> | Existing or same-transaction SubBodyPart id used for armor coverage. |
| <code>locations_under?</code> | <code>string[]</code> | Lower locations in order; defaults to this part. |

#### `TechniqueDefinitionOptions` {#techniquedefinitionoptions}

<!-- ccb-lua-class:TechniqueDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:4269</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4269)

Data structure for technique definition options.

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

#### `TerrainDefinitionOptions` {#terraindefinitionoptions}

<!-- ccb-lua-class:TerrainDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:4660</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4660)

Data structure for terrain definition options.

**Fields (26):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable terrain id. |
| <code>copy_from?</code> | <code>string</code> | Concrete terrain or native abstract to inherit. An earlier Lua terrain may also be inherited. |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | Player-facing terrain name. Required without copy_from. |
| <code>description?</code> | <code>string&#124;LocalizedText</code> | Terrain description. |
| <code>color?</code> | <code>string</code> | Native color name. Required without copy_from. |
| <code>color_grading_mask?</code> | [<code>CcbMapColorGradingMask</code>](services-world.md#ccbmapcolorgradingmask) | Type-level sprite recoloring; omitted or nil means no grading in this complete definition. |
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
| <code>bash?</code> | [<code>TerrainBashOptions</code>](class-index.md#terrainbashoptions) | Replaces the inherited bash behavior. |
| <code>shoot?</code> | [<code>TerrainShootOptions</code>](class-index.md#terrainshootoptions) | Replaces the inherited projectile resistance. |
| <code>open?</code> | <code>string</code> | Terrain id to transform into when opened. |
| <code>close?</code> | <code>string</code> | Terrain id to transform into when closed. |
| <code>transforms_into?</code> | <code>string</code> | Terrain id to transform into. |
| <code>roof?</code> | <code>string</code> | Terrain id acting as this terrain's roof. |
| <code>lockpick_result?</code> | <code>string</code> | Terrain id to transform into when lockpicked. |
| <code>trap?</code> | <code>string</code> | Native trap id embedded in this terrain. |

#### `TerrainTransformDefinition` {#terraintransformdefinition}

<!-- ccb-lua-class:TerrainTransformDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:7091</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7091)

Data structure for terrain transform definition.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>field</code> | <code>fun(self:TerrainTransformDefinition, rule:TerrainTransformRuleOptions):TerrainTransformDefinition</code> | Callback function for field. |
| <code>furniture</code> | <code>fun(self:TerrainTransformDefinition, rule:TerrainTransformRuleOptions):TerrainTransformDefinition</code> | Callback function for furniture. |
| <code>id</code> | <code>any</code> | Configuration field for id. |
| <code>terrain</code> | <code>fun(self:TerrainTransformDefinition, rule:TerrainTransformRuleOptions):TerrainTransformDefinition</code> | Callback function for terrain. |
| <code>trap</code> | <code>fun(self:TerrainTransformDefinition, rule:TerrainTransformRuleOptions):TerrainTransformDefinition</code> | Callback function for trap. |

#### `ToolDefinitionOptions` {#tooldefinitionoptions}

<!-- ccb-lua-class:ToolDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:1807</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L1807)

Data structure for tool definition options.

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

#### `ToolQualityDefinitionOptions` {#toolqualitydefinitionoptions}

<!-- ccb-lua-class:ToolQualityDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:6123</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6123)

Data structure for tool quality definition options.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable tool-quality id. |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | Display name; defaults to id. Plural text is rejected. |

#### `TraitGroupDefinitionOptions` {#traitgroupdefinitionoptions}

<!-- ccb-lua-class:TraitGroupDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:4914</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4914)

Data structure for trait group definition options.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable trait-group id. |

#### `TrapDefinitionOptions` {#trapdefinitionoptions}

<!-- ccb-lua-class:TrapDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:4509</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4509)

Data structure for trap definition options.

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

#### `VehicleColorPaletteDefinitionOptions` {#vehiclecolorpalettedefinitionoptions}

<!-- ccb-lua-class:VehicleColorPaletteDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:2280</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2280)

Data structure for vehicle color palette definition options.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable vehicle color palette id. |

#### `VehicleDefinitionOptions` {#vehicledefinitionoptions}

<!-- ccb-lua-class:VehicleDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:6847</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6847)

Data structure for vehicle definition options.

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
| <code>parts</code> | <code>VehiclePartPlacementOptions[]</code> | Array list for parts. |
| <code>items?</code> | <code>VehicleItemPlacementOptions[]</code> | Array list for items. |
| <code>zones?</code> | <code>VehicleZonePlacementOptions[]</code> | Array list for zones. |
| <code>patch?</code> | [<code>VehicleDefinitionPatch</code>](class-index.md#vehicledefinitionpatch) | Typed extend/delete operations; requires copy_from. |

#### `VehicleGroupDefinitionOptions` {#vehiclegroupdefinitionoptions}

<!-- ccb-lua-class:VehicleGroupDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:3613</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3613)

Data structure for vehicle group definition options.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable vehicle-group id. |

#### `VehiclePartCategoryDefinition` {#vehiclepartcategorydefinition}

<!-- ccb-lua-class:VehiclePartCategoryDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:3456</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3456)

Data structure for vehicle part category definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |

#### `VehiclePartCategoryDefinitionOptions` {#vehiclepartcategorydefinitionoptions}

<!-- ccb-lua-class:VehiclePartCategoryDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:3450</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3450)

Data structure for vehicle part category definition options.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable vehicle-part category id. |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | Player-facing category name; defaults to id. |
| <code>short_name?</code> | <code>string&#124;LocalizedText</code> | Compact player-facing label; defaults to name. |
| <code>priority?</code> | <code>integer</code> | UI tab order. |

#### `VehiclePartDefinition` {#vehiclepartdefinition}

<!-- ccb-lua-class:VehiclePartDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:6815</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6815)

Data structure for vehicle part definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |

#### `VehiclePartDefinitionOptions` {#vehiclepartdefinitionoptions}

<!-- ccb-lua-class:VehiclePartDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:6760</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6760)

Data structure for vehicle part definition options.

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
| <code>wheel?</code> | [<code>VehiclePartWheelOptions</code>](class-index.md#vehiclepartwheeloptions) | Optional wheel slot; replaces inherited wheel data. |
| <code>durability?</code> | <code>integer</code> | Positive durability. |
| <code>hardness?</code> | <code>integer</code> | Structural/material impact hardness rating. |
| <code>sub_size?</code> | <code>[integer, integer]</code> | Physical footprint [length, width] in 0.125-tile units. |
| <code>size_ml?</code> | <code>integer</code> | Cargo size in milliliters. |
| <code>damage_modifier?</code> | <code>integer</code> | Native damage modifier. |
| <code>power_watts?</code> | <code>integer</code> | Mechanical power in watts. |
| <code>epower_watts?</code> | <code>integer</code> | Electrical power in watts. |
| <code>energy_consumption_watts?</code> | <code>integer</code> | Fuel-energy consumption in watts. |
| <code>typical_fuel_economy?</code> | [<code>VehiclePartFuelEconomyOptions</code>](class-index.md#vehiclepartfueleconomyoptions) | Reference consumption for a liquid-fuel road engine. |
| <code>typical_acceleration?</code> | [<code>VehiclePartAccelerationReference</code>](class-index.md#vehiclepartaccelerationreference) | Detached real-world benchmark; never drives physics. |
| <code>transmission?</code> | [<code>VehiclePartTransmissionOptions</code>](class-index.md#vehicleparttransmissionoptions) | Installable transmission metadata replacing the inherited gearbox. |
| <code>shell?</code> | [<code>VehiclePartShellOptions</code>](class-index.md#vehiclepartshelloptions) | Optional aerodynamic/impact shell parameters; also sets VEHICLE_SHELL. |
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
| <code>install?</code> | [<code>VehiclePartRequirementOptions</code>](class-index.md#vehiclepartrequirementoptions) | Configuration field for install. |
| <code>removal?</code> | [<code>VehiclePartRequirementOptions</code>](class-index.md#vehiclepartrequirementoptions) | Configuration field for removal. |
| <code>repair?</code> | [<code>VehiclePartRequirementOptions</code>](class-index.md#vehiclepartrequirementoptions) | Configuration field for repair. |
| <code>control?</code> | [<code>VehiclePartControlOptions</code>](class-index.md#vehiclepartcontroloptions) | Configuration field for control. |
| <code>patch?</code> | [<code>VehiclePartCollectionPatch</code>](class-index.md#vehiclepartcollectionpatch) | Typed extend/delete operations; requires copy_from. |

#### `VehiclePartLocationDefinition` {#vehiclepartlocationdefinition}

<!-- ccb-lua-class:VehiclePartLocationDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:3419</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3419)

Data structure for vehicle part location definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |

#### `VehiclePartLocationDefinitionOptions` {#vehiclepartlocationdefinitionoptions}

<!-- ccb-lua-class:VehiclePartLocationDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:3412</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3412)

Data structure for vehicle part location definition options.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable vehicle-part location id. |
| <code>name?</code> | <code>string</code> | Player-facing location name; defaults to id. |
| <code>description?</code> | <code>string</code> | Player-facing location description. |
| <code>z_order?</code> | <code>integer</code> | Rendering order; higher locations render above lower locations. |
| <code>list_order?</code> | <code>integer</code> | Vehicle-interaction display order; lower locations appear first. |

#### `VehiclePlacementDefinition` {#vehicleplacementdefinition}

<!-- ccb-lua-class:VehiclePlacementDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:7098</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7098)

Data structure for vehicle placement definition.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>any</code> | Configuration field for id. |
| <code>location</code> | <code>any</code> | Configuration field for location. |

#### `VehicleSpawnDefinition` {#vehiclespawndefinition}

<!-- ccb-lua-class:VehicleSpawnDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:7102</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7102)

Data structure for vehicle spawn definition.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>builtin</code> | <code>any</code> | Configuration field for builtin. |
| <code>id</code> | <code>any</code> | Configuration field for id. |
| <code>vehicle</code> | <code>any</code> | Configuration field for vehicle. |

#### `VitaminDefinitionOptions` {#vitamindefinitionoptions}

<!-- ccb-lua-class:VitaminDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:6199</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6199)

Data structure for vitamin definition options.

**Fields (8):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable vitamin id. |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | Display name; defaults to id. Plural text is rejected. |
| <code>kind?</code> | <code>&#x27;vitamin&#x27;&#124;&#x27;toxin&#x27;&#124;&#x27;drug&#x27;&#124;&#x27;counter&#x27;</code> | Configuration field for kind. |
| <code>deficiency?</code> | <code>string</code> | Effect id used for deficiency. |
| <code>excess?</code> | <code>string</code> | Effect id used for excess. |
| <code>minimum?</code> | <code>integer</code> | Lower native accumulation bound. |
| <code>maximum?</code> | <code>integer</code> | Upper native accumulation bound. |
| <code>rate_turns?</code> | <code>integer</code> | Native interval in turns. Positive consumes a unit, negative generates one, zero leaves it unchanged. |

#### `WeakpointDefinitionOptions` {#weakpointdefinitionoptions}

<!-- ccb-lua-class:WeakpointDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:2678</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2678)

Data structure for weakpoint definition options.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Unique weakpoint id within its set. |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | Player-facing weakpoint name. |
| <code>coverage?</code> | <code>number</code> | Finite non-negative selection weight; defaults to 100. |
| <code>good?</code> | <code>boolean</code> | Whether hitting the point is beneficial to the attacker. |
| <code>head?</code> | <code>boolean</code> | Whether this is a head weakpoint. |

#### `WeakpointSetDefinitionOptions` {#weakpointsetdefinitionoptions}

<!-- ccb-lua-class:WeakpointSetDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:2697</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2697)

Data structure for weakpoint set definition options.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable native weakpoint-set id. |

#### `WeaponCategoryDefinitionOptions` {#weaponcategorydefinitionoptions}

<!-- ccb-lua-class:WeaponCategoryDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:6458</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6458)

Data structure for weapon category definition options.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable weapon category id. |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | Display name; defaults to id. Plural text is rejected. |

#### `WeatherGeneratorDefinitionOptions` {#weathergeneratordefinitionoptions}

<!-- ccb-lua-class:WeatherGeneratorDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:4849</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4849)

Data structure for weather generator definition options.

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

#### `WeatherTypeDefinitionOptions` {#weathertypedefinitionoptions}

<!-- ccb-lua-class:WeatherTypeDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:3927</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3927)

Data structure for weather type definition options.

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
| <code>precipitation?</code> | <code>&#x27;none&#x27;&#124;&#x27;very_light&#x27;&#124;&#x27;light&#x27;&#124;&#x27;heavy&#x27;</code> | Configuration field for precipitation. |
| <code>rains?</code> | <code>boolean</code> | Whether precipitation falls as rain. |
| <code>tiles_animation?</code> | <code>string</code> | Tiles animation id; an empty string disables it. |
| <code>sound_category?</code> | <code>&#x27;silent&#x27;&#124;&#x27;drizzle&#x27;&#124;&#x27;rainy&#x27;&#124;&#x27;rainstorm&#x27;&#124;&#x27;thunder&#x27;&#124;&#x27;flurries&#x27;&#124;&#x27;snowstorm&#x27;&#124;&#x27;snow&#x27;&#124;&#x27;portal_storm&#x27;&#124;&#x27;clear&#x27;&#124;&#x27;sunny&#x27;&#124;&#x27;cloudy&#x27;</code> | Configuration field for sound category. |
| <code>priority?</code> | <code>integer</code> | Higher matching priorities replace lower ones. |

#### `WidgetClauseDefinitionOptions` {#widgetclausedefinitionoptions}

<!-- ccb-lua-class:WidgetClauseDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:7107</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7107)

Data structure for widget clause definition options.

**Fields (10):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id?</code> | <code>string</code> | Clause id passed to the condition handler. |
| <code>text?</code> | <code>string&#124;LocalizedText</code> | Text displayed when this clause is selected. |
| <code>symbol?</code> | <code>string</code> | String or ID for symbol. |
| <code>sym?</code> | <code>string</code> | Alias of symbol. |
| <code>color?</code> | <code>string</code> | Native color id. |
| <code>value?</code> | <code>integer</code> | Native threshold. |
| <code>condition?</code> | <code>string</code> | Named handler receiving avatar, widget, clause, and bodypart. Returns a boolean. |
| <code>condition_handler?</code> | <code>string</code> | Alias of condition. |
| <code>parse_tags?</code> | <code>boolean</code> | Boolean flag for parse tags. |
| <code>widgets?</code> | <code>string[]</code> | Child widget ids. |

#### `WidgetDefinition` {#widgetdefinition}

<!-- ccb-lua-class:WidgetDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:7127</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7127)

Data structure for widget definition.

**Fields (9):**

| Field | Type | Description |
| --- | --- | --- |
| <code>bodypart</code> | <code>any</code> | Configuration field for bodypart. |
| <code>break_at</code> | <code>any</code> | Configuration field for break at. |
| <code>child</code> | <code>any</code> | Configuration field for child. |
| <code>clause</code> | <code>fun(self:WidgetDefinition, options:WidgetClauseDefinitionOptions):WidgetDefinition</code> | Callback function for clause. |
| <code>color</code> | <code>any</code> | Configuration field for color. |
| <code>custom_value</code> | <code>any</code> | Configuration field for custom value. |
| <code>default_clause</code> | <code>fun(self:WidgetDefinition, options:WidgetClauseDefinitionOptions):WidgetDefinition</code> | Callback function for default clause. |
| <code>flag</code> | <code>any</code> | Configuration field for flag. |
| <code>id</code> | <code>string</code> | String or ID for id. |

#### `WidgetDefinitionOptions` {#widgetdefinitionoptions}

<!-- ccb-lua-class:WidgetDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:7119</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7119)

Data structure for widget definition options.

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable widget id. |
| <code>label?</code> | <code>string&#124;LocalizedText</code> | Player-facing label; plural text is rejected. |
| <code>clauses?</code> | <code>WidgetClauseDefinitionOptions[]</code> | Array list for clauses. |
| <code>default_clause?</code> | [<code>WidgetClauseDefinitionOptions</code>](#widgetclausedefinitionoptions) | Configuration field for default clause. |
| <code>description?</code> | <code>string</code> | Native widget description. |
| <code>[string]</code> | <code>any</code> | Other accepted native widget options. |

#### `WoundDefinitionOptions` {#wounddefinitionoptions}

<!-- ccb-lua-class:WoundDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:2892</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2892)

Data structure for wound definition options.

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

#### `WoundFixDefinitionOptions` {#woundfixdefinitionoptions}

<!-- ccb-lua-class:WoundFixDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:3062</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3062)

Data structure for wound fix definition options.

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable native wound-fix id. |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | Player-facing action name; defaults to id. |
| <code>description</code> | <code>string&#124;LocalizedText</code> | Non-empty player-facing treatment description. |
| <code>success_message?</code> | <code>string&#124;LocalizedText</code> | Player-facing successful-treatment message. |
| <code>duration_turns?</code> | <code>integer</code> | Non-negative base duration whose move cost fits the native integer range. |
| <code>health_delta?</code> | <code>integer</code> | Signed body-part HP change applied by the treatment. |

#### `ZoneToken` {#zonetoken}

<!-- ccb-lua-class:ZoneToken -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15730</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15730)

Data structure for zone token.

**Fields (12):**

| Field | Type | Description |
| --- | --- | --- |
| <code>faction</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | GameId&lt;faction&gt; Faction owning the zone. |
| <code>type</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | GameId&lt;zone&gt; Zone type identity. |
| <code>name</code> | <code>string</code> | Zone name. |
| <code>start</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | Absolute map-square start; for personal zones this is the current absolute view. |
| <code>end</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | Absolute map-square end; for personal zones this is the current absolute view. |
| <code>relative_start?</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | Relative map-square start for personal zones; use this for `set_position` round-trips. |
| <code>relative_end?</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | Relative map-square end for personal zones; use this for `set_position` round-trips. |
| <code>vehicle</code> | <code>boolean</code> | Whether the zone is vehicle-bound; vehicle zones are read-only loaded-map views. |
| <code>personal</code> | <code>boolean</code> | Whether the zone is a personal avatar-relative zone. |
| <code>kind</code> | <code>&#x27;global&#x27;&#124;&#x27;personal&#x27;&#124;&#x27;vehicle&#x27;</code> | Zone storage and position kind. |
| <code>is_valid</code> | <code>fun(self: ZoneToken): boolean</code> | False after the native zone, runtime, or world identity becomes stale. |
| <code>status</code> | <code>fun(self: ZoneToken): CcbResult</code> | Typed status with a fail-closed error when the token is stale or no longer resolves. |

#### `ZoneTypeDefinition` {#zonetypedefinition}

<!-- ccb-lua-class:ZoneTypeDefinition -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:4065</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4065)

Data structure for zone type definition.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |

#### `ZoneTypeDefinitionOptions` {#zonetypedefinitionoptions}

<!-- ccb-lua-class:ZoneTypeDefinitionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:4057</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4057)

Data structure for zone type definition options.

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Stable native zone-type id. |
| <code>name</code> | <code>string&#124;LocalizedText</code> | Player-facing zone name; plural text is rejected. |
| <code>description?</code> | <code>string&#124;LocalizedText</code> | Player-facing explanation shown by zone UIs; plural text is rejected. |
| <code>display_field</code> | <code>string</code> | Native field type used to display marked tiles. |
| <code>can_be_personal?</code> | <code>boolean</code> | Whether a character may own a personal instance. |
| <code>hidden?</code> | <code>boolean</code> | Whether ordinary zone-type selection hides this definition. |
