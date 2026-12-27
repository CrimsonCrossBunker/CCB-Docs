---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: api.lua.v1.reference.content
title: 定义游戏内容
language: zh_CN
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
translation_source_fingerprint: a24b5f4852c02f16ccf8e0482e9d5ffa49a327f0e861769dbdc73e4a9898391e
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/reference/content/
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
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28api.lua.v1.reference.content%29%3A+&body=Document+ID%3A+api.lua.v1.reference.content%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# 定义游戏内容

本页收录 `ccb.content` 下的全部接口：新建物品/怪物、修改原版内容、编写地图补丁。规律一致的构建器与 `define_*` / `edit_*` / `upsert_*` 已按组打包成紧凑表格，常用辅助函数附完整说明和例子。

[Mod API 首页](../index.md) · [常用写法速查](../cheatsheet.md) · [游戏事件列表](../hooks-reference.md) · [全部类与函数索引](class-index.md) · 配套教程: [添加物品、配方与怪物](../../../../mods/content-data-lua.md) · [NPC 对话与地图生成](../../../../mods/dialogue-and-mapgen.md)

<!-- ccb-lua-api-v1-summary: total_classes=1494 total_functions=2098 volume_classes=340 volume_functions=1010 -->

## 本页包含的子模块

| 分组 | 方法数 | 什么时候用 | 常用例子 |
| --- | --- | --- | --- |
| 链式内容构建器（`main.lua`） | 159 | 在 `main.lua` 里用链式写法新建物品、配方、怪物等 | <code>Achievement</code>, <code>ActivityType</code>, <code>AddictionType</code>, <code>AmmoEffect</code>, <code>AmmunitionType</code> |
| `define_*` 静态定义（`.data.lua`） | 70 | 在 `*.data.lua` 静态配置文件里直接定义游戏内容 | <code>define_achievement</code>, <code>define_addiction_type</code>, <code>define_ammunition_type</code>, <code>define_ascii_art</code>, <code>define_camp_migration</code> |
| `edit_*` 修改已有内容 | 121 | 只改你想动的字段，不影响其他内容 | <code>edit_activity_type</code>, <code>edit_addiction_type</code>, <code>edit_ammo_effect</code>, <code>edit_ammunition_type</code>, <code>edit_anatomy</code> |
| `upsert_*` 有则改、无则加 | 10 | 已有同名 ID 就更新，没有就新建一份 | <code>upsert_ammunition_type</code>, <code>upsert_construction_group</code>, <code>upsert_effect_type</code>, <code>upsert_emission</code>, <code>upsert_enchantment</code> |
| 文字翻译与辅助函数 | 22 | 支持多语言翻译的文字、地图补丁与通用注册函数 | <code>add</code>, <code>add_nested_mapgen</code>, <code>add_update_mapgen</code>, <code>append_speech_pool</code>, <code>bind_monster_death</code> |

## 类型与函数详情

### CcbPlatformContent

<!-- ccb-lua-class:CcbPlatformContent -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7148</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7148)

内容构建与定义入口：在 `.data.lua` 中调用 `define_*`，在 `main.lua` 中用首字母大写构建器配 `add(...)`，也支持 `edit_*` 和 `upsert_*`。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>widget_conditions</code> | [<code>StaticWidgetConditions</code>](#staticwidgetconditions) | 对应界面组件条件的配置项。 |
| <code>dialogue_predicates</code> | [<code>StaticDialoguePredicates</code>](dialogue.md#staticdialoguepredicates) | 对应对话条件的配置项。 |
| <code>dialogue_actions</code> | [<code>StaticDialogueActions</code>](dialogue.md#staticdialogueactions) | 对应对话动作的配置项。 |

#### 链式内容构建器（`main.lua`） (159)

在 `main.lua` 里调用首字母大写构建器，最后交给 `ccb.content.add(...)` 生效：

```lua
local ccb = require("ccb")
local charm = ccb.content.Item {
    id = "my_charm",
    name = "净水铭牌",
    symbol = "*",
}
charm:mass_grams(50)
ccb.content.add(charm)
```

| 函数 | 传入配置表 | 说明 |
| --- | --- | --- |
| <a id="ccbplatformcontent-achievement"></a><!-- ccb-lua-function:CcbPlatformContent.Achievement --><code>ccb.content.Achievement(options)</code> | [<code>AchievementDefinitionOptions</code>](#achievementdefinitionoptions) | 新建成就构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-activitytype"></a><!-- ccb-lua-function:CcbPlatformContent.ActivityType --><code>ccb.content.ActivityType(options)</code> | [<code>ActivityTypeDefinitionOptions</code>](#activitytypedefinitionoptions) | 新建活动类型构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-addictiontype"></a><!-- ccb-lua-function:CcbPlatformContent.AddictionType --><code>ccb.content.AddictionType(options)</code> | [<code>AddictionTypeDefinitionOptions</code>](#addictiontypedefinitionoptions) | 新建成瘾类型构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-ammoeffect"></a><!-- ccb-lua-function:CcbPlatformContent.AmmoEffect --><code>ccb.content.AmmoEffect(options)</code> | [<code>AmmoEffectDefinitionOptions</code>](#ammoeffectdefinitionoptions) | 新建弹药状态效果构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-ammunitiontype"></a><!-- ccb-lua-function:CcbPlatformContent.AmmunitionType --><code>ccb.content.AmmunitionType(options)</code> | [<code>AmmunitionTypeDefinitionOptions</code>](#ammunitiontypedefinitionoptions) | 新建弹药类型构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-anatomy"></a><!-- ccb-lua-function:CcbPlatformContent.Anatomy --><code>ccb.content.Anatomy(options)</code> | [<code>AnatomyDefinitionOptions</code>](#anatomydefinitionoptions) | 新建身体结构构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-asciiart"></a><!-- ccb-lua-function:CcbPlatformContent.AsciiArt --><code>ccb.content.AsciiArt(options)</code> | [<code>AsciiArtDefinitionOptions</code>](#asciiartdefinitionoptions) | 新建字符画艺术构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-attackvector"></a><!-- ccb-lua-function:CcbPlatformContent.AttackVector --><code>ccb.content.AttackVector(options)</code> | [<code>AttackVectorDefinitionOptions</code>](#attackvectordefinitionoptions) | 新建攻击向量构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-bashdamageprofile"></a><!-- ccb-lua-function:CcbPlatformContent.BashDamageProfile --><code>ccb.content.BashDamageProfile(options)</code> | [<code>BashDamageProfileDefinitionOptions</code>](#bashdamageprofiledefinitionoptions) | 新建钝击伤害配置档案构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-behavior"></a><!-- ccb-lua-function:CcbPlatformContent.Behavior --><code>ccb.content.Behavior(options)</code> | [<code>BehaviorDefinitionOptions</code>](#behaviordefinitionoptions) | 新建行为构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-bionic"></a><!-- ccb-lua-function:CcbPlatformContent.Bionic --><code>ccb.content.Bionic(options)</code> | [<code>BionicDefinitionOptions</code>](#bionicdefinitionoptions) | 新建仿生插件构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-blacklist"></a><!-- ccb-lua-function:CcbPlatformContent.Blacklist --><code>ccb.content.Blacklist(options)</code> | [<code>BlacklistDefinitionOptions</code>](#blacklistdefinitionoptions) | 新建黑名单构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-bodygraph"></a><!-- ccb-lua-function:CcbPlatformContent.BodyGraph --><code>ccb.content.BodyGraph(options)</code> | [<code>BodyGraphDefinitionOptions</code>](#bodygraphdefinitionoptions) | 新建身体图谱构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-bodypart"></a><!-- ccb-lua-function:CcbPlatformContent.BodyPart --><code>ccb.content.BodyPart(options)</code> | [<code>BodyPartDefinitionOptions</code>](#bodypartdefinitionoptions) | 新建身体部件构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-butcheryrequirement"></a><!-- ccb-lua-function:CcbPlatformContent.ButcheryRequirement --><code>ccb.content.ButcheryRequirement(options)</code> | [<code>ButcheryRequirementDefinitionOptions</code>](#butcheryrequirementdefinitionoptions) | 新建屠宰材料需求构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-charactermodifier"></a><!-- ccb-lua-function:CcbPlatformContent.CharacterModifier --><code>ccb.content.CharacterModifier(options)</code> | [<code>CharacterModifierDefinitionOptions</code>](#charactermodifierdefinitionoptions) | 新建角色修正值构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-city"></a><!-- ccb-lua-function:CcbPlatformContent.City --><code>ccb.content.City(options)</code> | [<code>CityDefinitionOptions</code>](#citydefinitionoptions) | 新建城市构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-citybuilding"></a><!-- ccb-lua-function:CcbPlatformContent.CityBuilding --><code>ccb.content.CityBuilding(options)</code> | <code>CcbLuaValue</code> | 新建城市建筑构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-climbingaid"></a><!-- ccb-lua-function:CcbPlatformContent.ClimbingAid --><code>ccb.content.ClimbingAid(options)</code> | [<code>ClimbingAidDefinitionOptions</code>](#climbingaiddefinitionoptions) | 新建攀爬辅助工具构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-clothingmod"></a><!-- ccb-lua-function:CcbPlatformContent.ClothingMod --><code>ccb.content.ClothingMod(options)</code> | [<code>ClothingModDefinitionOptions</code>](#clothingmoddefinitionoptions) | 新建衣物 Mod构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-conduct"></a><!-- ccb-lua-function:CcbPlatformContent.Conduct --><code>ccb.content.Conduct(options)</code> | [<code>ConductDefinitionOptions</code>](#conductdefinitionoptions) | 新建行为准则构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-connectgroup"></a><!-- ccb-lua-function:CcbPlatformContent.ConnectGroup --><code>ccb.content.ConnectGroup(options)</code> | [<code>ConnectGroupDefinitionOptions</code>](#connectgroupdefinitionoptions) | 新建连接分组构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-construction"></a><!-- ccb-lua-function:CcbPlatformContent.Construction --><code>ccb.content.Construction(options)</code> | [<code>ConstructionDefinitionOptions</code>](#constructiondefinitionoptions) | 创建一个建造蓝图构建器（`duration_moves` 默认 `0`，`activity_level` 默认 `1.0`）。 |
| <a id="ccbplatformcontent-constructioncategory"></a><!-- ccb-lua-function:CcbPlatformContent.ConstructionCategory --><code>ccb.content.ConstructionCategory(options)</code> | [<code>ConstructionCategoryDefinitionOptions</code>](#constructioncategorydefinitionoptions) | 新建建造分类构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-constructiongroup"></a><!-- ccb-lua-function:CcbPlatformContent.ConstructionGroup --><code>ccb.content.ConstructionGroup(options)</code> | [<code>ConstructionGroupDefinitionOptions</code>](#constructiongroupdefinitionoptions) | 创建一个建造菜单分组。多个 Mod 往同一个组加建造项时，建议用 `upsert_construction_group` 提交。 |
| <a id="ccbplatformcontent-damageinfoorder"></a><!-- ccb-lua-function:CcbPlatformContent.DamageInfoOrder --><code>ccb.content.DamageInfoOrder(options)</code> | [<code>DamageInfoOrderDefinitionOptions</code>](#damageinfoorderdefinitionoptions) | 新建伤害信息顺序构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-damagetype"></a><!-- ccb-lua-function:CcbPlatformContent.DamageType --><code>ccb.content.DamageType(options)</code> | [<code>DamageTypeDefinitionOptions</code>](#damagetypedefinitionoptions) | 新建伤害类型构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-dimension"></a><!-- ccb-lua-function:CcbPlatformContent.Dimension --><code>ccb.content.Dimension(options)</code> | [<code>DimensionDefinitionOptions</code>](#dimensiondefinitionoptions) | 新建维度构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-dimensionregionlayout"></a><!-- ccb-lua-function:CcbPlatformContent.DimensionRegionLayout --><code>ccb.content.DimensionRegionLayout(options)</code> | [<code>DimensionRegionLayoutDefinitionOptions</code>](#dimensionregionlayoutdefinitionoptions) | 新建维度区域布局构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-diseasetype"></a><!-- ccb-lua-function:CcbPlatformContent.DiseaseType --><code>ccb.content.DiseaseType(options)</code> | [<code>DiseaseTypeDefinitionOptions</code>](#diseasetypedefinitionoptions) | 新建疾病类型构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-dream"></a><!-- ccb-lua-function:CcbPlatformContent.Dream --><code>ccb.content.Dream(options)</code> | [<code>DreamDefinitionOptions</code>](#dreamdefinitionoptions) | 新建`Dream`构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-effecttype"></a><!-- ccb-lua-function:CcbPlatformContent.EffectType --><code>ccb.content.EffectType(options)</code> | [<code>EffectTypeDefinitionOptions</code>](#effecttypedefinitionoptions) | 创建一个状态效果（Buff/负面状态）构建器。 |
| <a id="ccbplatformcontent-emission"></a><!-- ccb-lua-function:CcbPlatformContent.Emission --><code>ccb.content.Emission(options)</code> | [<code>EmissionDefinitionOptions</code>](#emissiondefinitionoptions) | 新建释放物构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-enchantment"></a><!-- ccb-lua-function:CcbPlatformContent.Enchantment --><code>ccb.content.Enchantment(options)</code> | [<code>EnchantmentDefinitionOptions</code>](#enchantmentdefinitionoptions) | 新建附魔构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-endscreen"></a><!-- ccb-lua-function:CcbPlatformContent.EndScreen --><code>ccb.content.EndScreen(options)</code> | [<code>EndScreenDefinitionOptions</code>](#endscreendefinitionoptions) | 新建结束 screen构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-eventstatistic"></a><!-- ccb-lua-function:CcbPlatformContent.EventStatistic --><code>ccb.content.EventStatistic(options)</code> | <code>CcbLuaValue</code> | 新建事件 statistic构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-eventtransformation"></a><!-- ccb-lua-function:CcbPlatformContent.EventTransformation --><code>ccb.content.EventTransformation(options)</code> | <code>CcbLuaValue</code> | 新建事件变形构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-explosionlight"></a><!-- ccb-lua-function:CcbPlatformContent.ExplosionLight --><code>ccb.content.ExplosionLight(options)</code> | [<code>ExplosionLightDefinitionOptions</code>](#explosionlightdefinitionoptions) | 新建爆炸光照构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-faction"></a><!-- ccb-lua-function:CcbPlatformContent.Faction --><code>ccb.content.Faction(options)</code> | [<code>FactionDefinitionOptions</code>](#factiondefinitionoptions) | 新建派系构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-factionmission"></a><!-- ccb-lua-function:CcbPlatformContent.FactionMission --><code>ccb.content.FactionMission(options)</code> | [<code>FactionMissionDefinitionOptions</code>](#factionmissiondefinitionoptions) | 新建派系任务构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-fault"></a><!-- ccb-lua-function:CcbPlatformContent.Fault --><code>ccb.content.Fault(options)</code> | [<code>FaultDefinitionOptions</code>](#faultdefinitionoptions) | 新建故障构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-faultfix"></a><!-- ccb-lua-function:CcbPlatformContent.FaultFix --><code>ccb.content.FaultFix(options)</code> | [<code>FaultFixDefinitionOptions</code>](#faultfixdefinitionoptions) | 新建故障 fix构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-faultgroup"></a><!-- ccb-lua-function:CcbPlatformContent.FaultGroup --><code>ccb.content.FaultGroup(options)</code> | [<code>FaultGroupDefinitionOptions</code>](#faultgroupdefinitionoptions) | 新建故障分组构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-fieldtype"></a><!-- ccb-lua-function:CcbPlatformContent.FieldType --><code>ccb.content.FieldType(options)</code> | [<code>FieldTypeDefinitionOptions</code>](#fieldtypedefinitionoptions) | 新建场类型构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-forestbiomecomponent"></a><!-- ccb-lua-function:CcbPlatformContent.ForestBiomeComponent --><code>ccb.content.ForestBiomeComponent(options)</code> | [<code>ForestBiomeComponentDefinitionOptions</code>](#forestbiomecomponentdefinitionoptions) | 新建森林生物群系材料构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-forestbiomemapgen"></a><!-- ccb-lua-function:CcbPlatformContent.ForestBiomeMapgen --><code>ccb.content.ForestBiomeMapgen(options)</code> | [<code>ForestBiomeMapgenDefinitionOptions</code>](#forestbiomemapgendefinitionoptions) | 新建森林生物群系地图生成构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-furniture"></a><!-- ccb-lua-function:CcbPlatformContent.Furniture --><code>ccb.content.Furniture(options)</code> | [<code>FurnitureDefinitionOptions</code>](#furnituredefinitionoptions) | 新建家具构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-gate"></a><!-- ccb-lua-function:CcbPlatformContent.Gate --><code>ccb.content.Gate(options)</code> | [<code>GateDefinitionOptions</code>](#gatedefinitionoptions) | 新建`Gate`构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-harvest"></a><!-- ccb-lua-function:CcbPlatformContent.Harvest --><code>ccb.content.Harvest(options)</code> | [<code>HarvestDefinitionOptions</code>](#harvestdefinitionoptions) | 新建收获构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-harvestdroptype"></a><!-- ccb-lua-function:CcbPlatformContent.HarvestDropType --><code>ccb.content.HarvestDropType(options)</code> | [<code>HarvestDropTypeDefinitionOptions</code>](#harvestdroptypedefinitionoptions) | 新建收获丢弃类型构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-helptopic"></a><!-- ccb-lua-function:CcbPlatformContent.HelpTopic --><code>ccb.content.HelpTopic(options)</code> | [<code>HelpTopicDefinitionOptions</code>](#helptopicdefinitionoptions) | 新建help 对话主题构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-hitrange"></a><!-- ccb-lua-function:CcbPlatformContent.HitRange --><code>ccb.content.HitRange(options)</code> | [<code>HitRangeDefinitionOptions</code>](#hitrangedefinitionoptions) | 新建命中范围构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-item"></a><!-- ccb-lua-function:CcbPlatformContent.Item --><code>ccb.content.Item(options)</code> | [<code>ItemDefinitionOptions</code>](#itemdefinitionoptions) | 创建一个物品构建器（在 `main.lua` 中使用）；继续链式配置属性后再调用 `ccb.content.add(...)` 放进游戏。 |
| <a id="ccbplatformcontent-itemaction"></a><!-- ccb-lua-function:CcbPlatformContent.ItemAction --><code>ccb.content.ItemAction(options)</code> | [<code>ItemActionDefinitionOptions</code>](#itemactiondefinitionoptions) | 新建物品动作构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-itemcategory"></a><!-- ccb-lua-function:CcbPlatformContent.ItemCategory --><code>ccb.content.ItemCategory(options)</code> | [<code>ItemCategoryDefinitionOptions</code>](#itemcategorydefinitionoptions) | 新建物品分类构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-itemgroup"></a><!-- ccb-lua-function:CcbPlatformContent.ItemGroup --><code>ccb.content.ItemGroup(options)</code> | [<code>ItemGroupDefinitionOptions</code>](#itemgroupdefinitionoptions) | 新建物品分组构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-itemmigration"></a><!-- ccb-lua-function:CcbPlatformContent.ItemMigration --><code>ccb.content.ItemMigration(options)</code> | [<code>ItemMigrationDefinitionOptions</code>](#itemmigrationdefinitionoptions) | 新建物品迁移构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-jsonflag"></a><!-- ccb-lua-function:CcbPlatformContent.JsonFlag --><code>ccb.content.JsonFlag(options)</code> | [<code>JsonFlagDefinitionOptions</code>](#jsonflagdefinitionoptions) | 新建json 标记构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-limbscore"></a><!-- ccb-lua-function:CcbPlatformContent.LimbScore --><code>ccb.content.LimbScore(options)</code> | [<code>LimbScoreDefinitionOptions</code>](#limbscoredefinitionoptions) | 新建limb 得分构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-magictype"></a><!-- ccb-lua-function:CcbPlatformContent.MagicType --><code>ccb.content.MagicType(options)</code> | [<code>MagicTypeDefinitionOptions</code>](#magictypedefinitionoptions) | 新建魔法类型构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-mapextra"></a><!-- ccb-lua-function:CcbPlatformContent.MapExtra --><code>ccb.content.MapExtra(options)</code> | [<code>MapExtraDefinitionOptions</code>](#mapextradefinitionoptions) | 新建地图额外构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-mapextracollection"></a><!-- ccb-lua-function:CcbPlatformContent.MapExtraCollection --><code>ccb.content.MapExtraCollection(options)</code> | [<code>MapExtraCollectionDefinitionOptions</code>](#mapextracollectiondefinitionoptions) | 新建地图额外 collection构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-martialart"></a><!-- ccb-lua-function:CcbPlatformContent.MartialArt --><code>ccb.content.MartialArt(options)</code> | [<code>MartialArtDefinitionOptions</code>](#martialartdefinitionoptions) | 新建武术艺术构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-material"></a><!-- ccb-lua-function:CcbPlatformContent.Material --><code>ccb.content.Material(options)</code> | [<code>MaterialDefinitionOptions</code>](#materialdefinitionoptions) | 新建材质构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-migration"></a><!-- ccb-lua-function:CcbPlatformContent.Migration --><code>ccb.content.Migration(options)</code> | [<code>MigrationDefinitionOptions</code>](#migrationdefinitionoptions) | 新建迁移构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-mission"></a><!-- ccb-lua-function:CcbPlatformContent.Mission --><code>ccb.content.Mission(options)</code> | [<code>MissionDefinitionOptions</code>](#missiondefinitionoptions) | 新建任务构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-monster"></a><!-- ccb-lua-function:CcbPlatformContent.Monster --><code>ccb.content.Monster(options)</code> | [<code>MonsterDefinitionOptions</code>](#monsterdefinitionoptions) | 创建一个怪物构建器（在 `main.lua` 中使用），配置完后传给 `ccb.content.add(...)`。 |
| <a id="ccbplatformcontent-monsteradjustment"></a><!-- ccb-lua-function:CcbPlatformContent.MonsterAdjustment --><code>ccb.content.MonsterAdjustment(options)</code> | [<code>MonsterAdjustmentDefinitionOptions</code>](#monsteradjustmentdefinitionoptions) | 新建怪物调整构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-monsterattack"></a><!-- ccb-lua-function:CcbPlatformContent.MonsterAttack --><code>ccb.content.MonsterAttack(options)</code> | [<code>MonsterAttackDefinitionOptions</code>](#monsterattackdefinitionoptions) | 新建怪物攻击构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-monsterfaction"></a><!-- ccb-lua-function:CcbPlatformContent.MonsterFaction --><code>ccb.content.MonsterFaction(options)</code> | [<code>MonsterFactionDefinitionOptions</code>](#monsterfactiondefinitionoptions) | 新建怪物派系构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-monsterflag"></a><!-- ccb-lua-function:CcbPlatformContent.MonsterFlag --><code>ccb.content.MonsterFlag(options)</code> | [<code>MonsterFlagDefinitionOptions</code>](#monsterflagdefinitionoptions) | 新建怪物标记构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-monstergroup"></a><!-- ccb-lua-function:CcbPlatformContent.MonsterGroup --><code>ccb.content.MonsterGroup(options)</code> | [<code>MonsterGroupDefinitionOptions</code>](#monstergroupdefinitionoptions) | 新建怪物分组构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-moodface"></a><!-- ccb-lua-function:CcbPlatformContent.MoodFace --><code>ccb.content.MoodFace(options)</code> | [<code>MoodFaceDefinitionOptions</code>](#moodfacedefinitionoptions) | 新建心情 face构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-moraletype"></a><!-- ccb-lua-function:CcbPlatformContent.MoraleType --><code>ccb.content.MoraleType(options)</code> | [<code>MoraleTypeDefinitionOptions</code>](#moraletypedefinitionoptions) | 新建士气类型构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-movementmode"></a><!-- ccb-lua-function:CcbPlatformContent.MovementMode --><code>ccb.content.MovementMode(options)</code> | [<code>MovementModeDefinitionOptions</code>](#movementmodedefinitionoptions) | 新建移动模式构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-mutation"></a><!-- ccb-lua-function:CcbPlatformContent.Mutation --><code>ccb.content.Mutation(options)</code> | [<code>MutationDefinitionOptions</code>](#mutationdefinitionoptions) | 创建一个突变或角色特性构建器。 |
| <a id="ccbplatformcontent-mutationcategory"></a><!-- ccb-lua-function:CcbPlatformContent.MutationCategory --><code>ccb.content.MutationCategory(options)</code> | [<code>MutationCategoryDefinitionOptions</code>](#mutationcategorydefinitionoptions) | 新建突变分类构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-mutationtype"></a><!-- ccb-lua-function:CcbPlatformContent.MutationType --><code>ccb.content.MutationType(options)</code> | [<code>MutationTypeDefinitionOptions</code>](#mutationtypedefinitionoptions) | 新建突变类型构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-namedcolor"></a><!-- ccb-lua-function:CcbPlatformContent.NamedColor --><code>ccb.content.NamedColor(options)</code> | [<code>NamedColorDefinitionOptions</code>](#namedcolordefinitionoptions) | 新建named 颜色构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-nestedrecipecategory"></a><!-- ccb-lua-function:CcbPlatformContent.NestedRecipeCategory --><code>ccb.content.NestedRecipeCategory(options)</code> | [<code>NestedRecipeCategoryDefinitionOptions</code>](#nestedrecipecategorydefinitionoptions) | 新建nested 配方分类构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-npc"></a><!-- ccb-lua-function:CcbPlatformContent.Npc --><code>ccb.content.Npc(options)</code> | [<code>NpcDefinitionOptions</code>](#npcdefinitionoptions) | 新建`Npc`构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-npcclass"></a><!-- ccb-lua-function:CcbPlatformContent.NpcClass --><code>ccb.content.NpcClass(options)</code> | [<code>NpcClassDefinitionOptions</code>](#npcclassdefinitionoptions) | 新建NPC 类别构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-omtplaceholder"></a><!-- ccb-lua-function:CcbPlatformContent.OmtPlaceholder --><code>ccb.content.OmtPlaceholder(options)</code> | [<code>OmtPlaceholderDefinitionOptions</code>](#omtplaceholderdefinitionoptions) | 新建`OmtPlaceholder`构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-optionslider"></a><!-- ccb-lua-function:CcbPlatformContent.OptionSlider --><code>ccb.content.OptionSlider(options)</code> | [<code>OptionSliderDefinitionOptions</code>](#optionsliderdefinitionoptions) | 新建选项 slider构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-overlayorder"></a><!-- ccb-lua-function:CcbPlatformContent.OverlayOrder --><code>ccb.content.OverlayOrder()</code> | — | 新建overlay 顺序构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-overmapconnection"></a><!-- ccb-lua-function:CcbPlatformContent.OvermapConnection --><code>ccb.content.OvermapConnection(options)</code> | [<code>OvermapConnectionDefinitionOptions</code>](#overmapconnectiondefinitionoptions) | 新建大地图连接构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-overmaplandusecode"></a><!-- ccb-lua-function:CcbPlatformContent.OvermapLandUseCode --><code>ccb.content.OvermapLandUseCode(options)</code> | [<code>OvermapLandUseCodeDefinitionOptions</code>](#overmaplandusecodedefinitionoptions) | 新建大地图 land 使用代码构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-overmaplocation"></a><!-- ccb-lua-function:CcbPlatformContent.OvermapLocation --><code>ccb.content.OvermapLocation(options)</code> | [<code>OvermapLocationDefinitionOptions</code>](#overmaplocationdefinitionoptions) | 新建大地图位置构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-overmapspecial"></a><!-- ccb-lua-function:CcbPlatformContent.OvermapSpecial --><code>ccb.content.OvermapSpecial(options)</code> | [<code>OvermapSpecialDefinitionOptions</code>](#overmapspecialdefinitionoptions) | 新建大地图特殊构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-overmapterrain"></a><!-- ccb-lua-function:CcbPlatformContent.OvermapTerrain --><code>ccb.content.OvermapTerrain(options)</code> | [<code>OvermapTerrainDefinitionOptions</code>](#overmapterraindefinitionoptions) | 新建大地图地形构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-overmapvision"></a><!-- ccb-lua-function:CcbPlatformContent.OvermapVision --><code>ccb.content.OvermapVision(options)</code> | [<code>OvermapVisionDefinitionOptions</code>](#overmapvisiondefinitionoptions) | 新建大地图视野构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-plantlifecycle"></a><!-- ccb-lua-function:CcbPlatformContent.PlantLifecycle --><code>ccb.content.PlantLifecycle(options)</code> | <code>CcbLuaValue</code> | 新建`PlantLifecycle`构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-playlist"></a><!-- ccb-lua-function:CcbPlatformContent.Playlist --><code>ccb.content.Playlist(options)</code> | [<code>PlaylistDefinitionOptions</code>](#playlistdefinitionoptions) | 新建`Playlist`构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-postprocessgenerator"></a><!-- ccb-lua-function:CcbPlatformContent.PostProcessGenerator --><code>ccb.content.PostProcessGenerator(options)</code> | <code>CcbLuaValue</code> | 新建后置 process 生成器构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-profession"></a><!-- ccb-lua-function:CcbPlatformContent.Profession --><code>ccb.content.Profession(options)</code> | [<code>ProfessionDefinitionOptions</code>](#professiondefinitionoptions) | 新建职业构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-professiongroup"></a><!-- ccb-lua-function:CcbPlatformContent.ProfessionGroup --><code>ccb.content.ProfessionGroup(options)</code> | [<code>ProfessionGroupDefinitionOptions</code>](#professiongroupdefinitionoptions) | 新建职业分组构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-professionitembonus"></a><!-- ccb-lua-function:CcbPlatformContent.ProfessionItemBonus --><code>ccb.content.ProfessionItemBonus(options)</code> | <code>CcbLuaValue</code> | 新建职业物品加成构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-professionitemsubstitution"></a><!-- ccb-lua-function:CcbPlatformContent.ProfessionItemSubstitution --><code>ccb.content.ProfessionItemSubstitution(options)</code> | <code>CcbLuaValue</code> | 新建职业物品 substitution构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-proficiency"></a><!-- ccb-lua-function:CcbPlatformContent.Proficiency --><code>ccb.content.Proficiency(options)</code> | [<code>ProficiencyDefinitionOptions</code>](#proficiencydefinitionoptions) | 新建专长构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-proficiencycategory"></a><!-- ccb-lua-function:CcbPlatformContent.ProficiencyCategory --><code>ccb.content.ProficiencyCategory(options)</code> | [<code>ProficiencyCategoryDefinitionOptions</code>](#proficiencycategorydefinitionoptions) | 新建专长分类构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-recipe"></a><!-- ccb-lua-function:CcbPlatformContent.Recipe --><code>ccb.content.Recipe(options)</code> | [<code>RecipeDefinitionOptions</code>](#recipedefinitionoptions) | 创建一个合成或拆解配方构建器（注意：没有 `define_recipe`，配方统一用它配合 `content.add` 提交）。 |
| <a id="ccbplatformcontent-recipecategory"></a><!-- ccb-lua-function:CcbPlatformContent.RecipeCategory --><code>ccb.content.RecipeCategory(options)</code> | [<code>RecipeCategoryDefinitionOptions</code>](#recipecategorydefinitionoptions) | 新建配方分类构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-recipegroup"></a><!-- ccb-lua-function:CcbPlatformContent.RecipeGroup --><code>ccb.content.RecipeGroup(options)</code> | [<code>RecipeGroupDefinitionOptions</code>](#recipegroupdefinitionoptions) | 新建配方分组构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-regionsettings"></a><!-- ccb-lua-function:CcbPlatformContent.RegionSettings --><code>ccb.content.RegionSettings(options)</code> | [<code>RegionSettingsDefinitionOptions</code>](#regionsettingsdefinitionoptions) | 新建区域设置构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-regionsettingscity"></a><!-- ccb-lua-function:CcbPlatformContent.RegionSettingsCity --><code>ccb.content.RegionSettingsCity(options)</code> | [<code>RegionSettingsCityDefinitionOptions</code>](#regionsettingscitydefinitionoptions) | 新建区域设置城市构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-regionsettingsforest"></a><!-- ccb-lua-function:CcbPlatformContent.RegionSettingsForest --><code>ccb.content.RegionSettingsForest(options)</code> | [<code>RegionSettingsForestDefinitionOptions</code>](#regionsettingsforestdefinitionoptions) | 新建区域设置森林构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-regionsettingsforestmapgen"></a><!-- ccb-lua-function:CcbPlatformContent.RegionSettingsForestMapgen --><code>ccb.content.RegionSettingsForestMapgen(options)</code> | [<code>RegionSettingsForestMapgenDefinitionOptions</code>](#regionsettingsforestmapgendefinitionoptions) | 新建区域设置森林地图生成构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-regionsettingsforesttrail"></a><!-- ccb-lua-function:CcbPlatformContent.RegionSettingsForestTrail --><code>ccb.content.RegionSettingsForestTrail(options)</code> | [<code>RegionSettingsForestTrailDefinitionOptions</code>](#regionsettingsforesttraildefinitionoptions) | 新建区域设置森林小径构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-regionsettingshighway"></a><!-- ccb-lua-function:CcbPlatformContent.RegionSettingsHighway --><code>ccb.content.RegionSettingsHighway(options)</code> | [<code>RegionSettingsHighwayDefinitionOptions</code>](#regionsettingshighwaydefinitionoptions) | 新建区域设置公路构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-regionsettingslake"></a><!-- ccb-lua-function:CcbPlatformContent.RegionSettingsLake --><code>ccb.content.RegionSettingsLake(options)</code> | [<code>RegionSettingsLakeDefinitionOptions</code>](#regionsettingslakedefinitionoptions) | 新建区域设置湖泊构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-regionsettingsmapextras"></a><!-- ccb-lua-function:CcbPlatformContent.RegionSettingsMapExtras --><code>ccb.content.RegionSettingsMapExtras(options)</code> | [<code>RegionSettingsMapExtrasDefinitionOptions</code>](#regionsettingsmapextrasdefinitionoptions) | 新建区域设置地图额外内容构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-regionsettingsocean"></a><!-- ccb-lua-function:CcbPlatformContent.RegionSettingsOcean --><code>ccb.content.RegionSettingsOcean(options)</code> | [<code>RegionSettingsOceanDefinitionOptions</code>](#regionsettingsoceandefinitionoptions) | 新建区域设置海洋构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-regionsettingsravine"></a><!-- ccb-lua-function:CcbPlatformContent.RegionSettingsRavine --><code>ccb.content.RegionSettingsRavine(options)</code> | [<code>RegionSettingsRavineDefinitionOptions</code>](#regionsettingsravinedefinitionoptions) | 新建区域设置 ravine构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-regionsettingsriver"></a><!-- ccb-lua-function:CcbPlatformContent.RegionSettingsRiver --><code>ccb.content.RegionSettingsRiver(options)</code> | [<code>RegionSettingsRiverDefinitionOptions</code>](#regionsettingsriverdefinitionoptions) | 新建区域设置 river构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-regionsettingsterrainfurniture"></a><!-- ccb-lua-function:CcbPlatformContent.RegionSettingsTerrainFurniture --><code>ccb.content.RegionSettingsTerrainFurniture(options)</code> | [<code>RegionSettingsTerrainFurnitureDefinitionOptions</code>](#regionsettingsterrainfurnituredefinitionoptions) | 新建区域设置地形家具构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-regionterrainfurniture"></a><!-- ccb-lua-function:CcbPlatformContent.RegionTerrainFurniture --><code>ccb.content.RegionTerrainFurniture(options)</code> | [<code>RegionTerrainFurnitureDefinitionOptions</code>](#regionterrainfurnituredefinitionoptions) | 新建区域地形家具构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-relicprocgen"></a><!-- ccb-lua-function:CcbPlatformContent.RelicProcgen --><code>ccb.content.RelicProcgen(options)</code> | <code>CcbLuaValue</code> | 新建`RelicProcgen`构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-requirement"></a><!-- ccb-lua-function:CcbPlatformContent.Requirement --><code>ccb.content.Requirement(options)</code> | [<code>RequirementDefinitionOptions</code>](#requirementdefinitionoptions) | 创建一个可复用的材料/工具需求包构建器，避免在多个配方里重复写同一组材料。 |
| <a id="ccbplatformcontent-rotatablesymbol"></a><!-- ccb-lua-function:CcbPlatformContent.RotatableSymbol --><code>ccb.content.RotatableSymbol(options)</code> | [<code>RotatableSymbolDefinitionOptions</code>](#rotatablesymboldefinitionoptions) | 新建rotatable 符号构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-scenario"></a><!-- ccb-lua-function:CcbPlatformContent.Scenario --><code>ccb.content.Scenario(options)</code> | [<code>ScenarioDefinitionOptions</code>](#scenariodefinitionoptions) | 新建开局场景构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-scenttype"></a><!-- ccb-lua-function:CcbPlatformContent.ScentType --><code>ccb.content.ScentType(options)</code> | [<code>ScentTypeDefinitionOptions</code>](#scenttypedefinitionoptions) | 新建气味类型构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-score"></a><!-- ccb-lua-function:CcbPlatformContent.Score --><code>ccb.content.Score(options)</code> | [<code>ScoreDefinitionOptions</code>](#scoredefinitionoptions) | 新建得分构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-shopkeeperblacklist"></a><!-- ccb-lua-function:CcbPlatformContent.ShopkeeperBlacklist --><code>ccb.content.ShopkeeperBlacklist(options)</code> | [<code>ShopkeeperDefinitionOptions</code>](#shopkeeperdefinitionoptions) | 新建店主黑名单构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-shopkeeperconsumptionrates"></a><!-- ccb-lua-function:CcbPlatformContent.ShopkeeperConsumptionRates --><code>ccb.content.ShopkeeperConsumptionRates(options)</code> | [<code>ShopkeeperDefinitionOptions</code>](#shopkeeperdefinitionoptions) | 新建店主 consumption rates构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-shopkeeperwhitelist"></a><!-- ccb-lua-function:CcbPlatformContent.ShopkeeperWhitelist --><code>ccb.content.ShopkeeperWhitelist(options)</code> | [<code>ShopkeeperDefinitionOptions</code>](#shopkeeperdefinitionoptions) | 新建店主白名单构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-skill"></a><!-- ccb-lua-function:CcbPlatformContent.Skill --><code>ccb.content.Skill(options)</code> | [<code>SkillDefinitionOptions</code>](#skilldefinitionoptions) | 新建技能构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-skilldisplay"></a><!-- ccb-lua-function:CcbPlatformContent.SkillDisplay --><code>ccb.content.SkillDisplay(options)</code> | [<code>SkillDisplayDefinitionOptions</code>](#skilldisplaydefinitionoptions) | 新建技能显示构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-snippetcategory"></a><!-- ccb-lua-function:CcbPlatformContent.SnippetCategory --><code>ccb.content.SnippetCategory(options)</code> | [<code>SnippetCategoryDefinitionOptions</code>](#snippetcategorydefinitionoptions) | 新建文本片段分类构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-soundeffect"></a><!-- ccb-lua-function:CcbPlatformContent.SoundEffect --><code>ccb.content.SoundEffect(options)</code> | [<code>SoundEffectDefinitionOptions</code>](#soundeffectdefinitionoptions) | 新建音效状态效果构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-soundeffectpreload"></a><!-- ccb-lua-function:CcbPlatformContent.SoundEffectPreload --><code>ccb.content.SoundEffectPreload(options)</code> | [<code>SoundEffectPreloadDefinitionOptions</code>](#soundeffectpreloaddefinitionoptions) | 新建音效状态效果 preload构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-species"></a><!-- ccb-lua-function:CcbPlatformContent.Species --><code>ccb.content.Species(options)</code> | [<code>SpeciesDefinitionOptions</code>](#speciesdefinitionoptions) | 新建物种构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-speechpool"></a><!-- ccb-lua-function:CcbPlatformContent.SpeechPool --><code>ccb.content.SpeechPool(options)</code> | [<code>SpeechPoolDefinitionOptions</code>](#speechpooldefinitionoptions) | 新建`SpeechPool`构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-speeddescription"></a><!-- ccb-lua-function:CcbPlatformContent.SpeedDescription --><code>ccb.content.SpeedDescription(options)</code> | [<code>SpeedDescriptionDefinitionOptions</code>](#speeddescriptiondefinitionoptions) | 新建速度说明构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-spell"></a><!-- ccb-lua-function:CcbPlatformContent.Spell --><code>ccb.content.Spell(options)</code> | [<code>SpellDefinitionOptions</code>](#spelldefinitionoptions) | 创建一个法术构建器。 |
| <a id="ccbplatformcontent-startlocation"></a><!-- ccb-lua-function:CcbPlatformContent.StartLocation --><code>ccb.content.StartLocation(options)</code> | [<code>StartLocationDefinitionOptions</code>](#startlocationdefinitionoptions) | 新建开始位置构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-subbodypart"></a><!-- ccb-lua-function:CcbPlatformContent.SubBodyPart --><code>ccb.content.SubBodyPart(options)</code> | [<code>SubBodyPartDefinitionOptions</code>](#subbodypartdefinitionoptions) | 新建子身体部件构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-technique"></a><!-- ccb-lua-function:CcbPlatformContent.Technique --><code>ccb.content.Technique(options)</code> | [<code>TechniqueDefinitionOptions</code>](#techniquedefinitionoptions) | 新建招式构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-terrain"></a><!-- ccb-lua-function:CcbPlatformContent.Terrain --><code>ccb.content.Terrain(options)</code> | [<code>TerrainDefinitionOptions</code>](#terraindefinitionoptions) | 新建地形构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-terraintransform"></a><!-- ccb-lua-function:CcbPlatformContent.TerrainTransform --><code>ccb.content.TerrainTransform(options)</code> | <code>CcbLuaValue</code> | 新建地形变形构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-toolquality"></a><!-- ccb-lua-function:CcbPlatformContent.ToolQuality --><code>ccb.content.ToolQuality(options)</code> | [<code>ToolQualityDefinitionOptions</code>](#toolqualitydefinitionoptions) | 新建工具工具品质构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-traitgroup"></a><!-- ccb-lua-function:CcbPlatformContent.TraitGroup --><code>ccb.content.TraitGroup(options)</code> | [<code>TraitGroupDefinitionOptions</code>](#traitgroupdefinitionoptions) | 新建特性分组构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-trap"></a><!-- ccb-lua-function:CcbPlatformContent.Trap --><code>ccb.content.Trap(options)</code> | [<code>TrapDefinitionOptions</code>](#trapdefinitionoptions) | 新建陷阱构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-vehicle"></a><!-- ccb-lua-function:CcbPlatformContent.Vehicle --><code>ccb.content.Vehicle(options)</code> | [<code>VehicleDefinitionOptions</code>](#vehicledefinitionoptions) | 新建载具构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-vehiclecolorpalette"></a><!-- ccb-lua-function:CcbPlatformContent.VehicleColorPalette --><code>ccb.content.VehicleColorPalette(options)</code> | [<code>VehicleColorPaletteDefinitionOptions</code>](#vehiclecolorpalettedefinitionoptions) | 新建载具颜色调色板构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-vehiclegroup"></a><!-- ccb-lua-function:CcbPlatformContent.VehicleGroup --><code>ccb.content.VehicleGroup(options)</code> | [<code>VehicleGroupDefinitionOptions</code>](#vehiclegroupdefinitionoptions) | 新建载具分组构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-vehiclepart"></a><!-- ccb-lua-function:CcbPlatformContent.VehiclePart --><code>ccb.content.VehiclePart(options)</code> | [<code>VehiclePartDefinitionOptions</code>](#vehiclepartdefinitionoptions) | 新建载具部件构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-vehiclepartcategory"></a><!-- ccb-lua-function:CcbPlatformContent.VehiclePartCategory --><code>ccb.content.VehiclePartCategory(options)</code> | [<code>VehiclePartCategoryDefinitionOptions</code>](#vehiclepartcategorydefinitionoptions) | 新建载具部件分类构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-vehiclepartlocation"></a><!-- ccb-lua-function:CcbPlatformContent.VehiclePartLocation --><code>ccb.content.VehiclePartLocation(options)</code> | [<code>VehiclePartLocationDefinitionOptions</code>](#vehiclepartlocationdefinitionoptions) | 新建载具部件位置构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-vehicleplacement"></a><!-- ccb-lua-function:CcbPlatformContent.VehiclePlacement --><code>ccb.content.VehiclePlacement(options)</code> | <code>CcbLuaValue</code> | 新建载具 placement构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-vehiclespawn"></a><!-- ccb-lua-function:CcbPlatformContent.VehicleSpawn --><code>ccb.content.VehicleSpawn(options)</code> | <code>CcbLuaValue</code> | 新建载具生成构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-vitamin"></a><!-- ccb-lua-function:CcbPlatformContent.Vitamin --><code>ccb.content.Vitamin(options)</code> | [<code>VitaminDefinitionOptions</code>](#vitamindefinitionoptions) | 新建维生素构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-weakpointset"></a><!-- ccb-lua-function:CcbPlatformContent.WeakpointSet --><code>ccb.content.WeakpointSet(options)</code> | [<code>WeakpointSetDefinitionOptions</code>](#weakpointsetdefinitionoptions) | 新建弱点设置构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-weaponcategory"></a><!-- ccb-lua-function:CcbPlatformContent.WeaponCategory --><code>ccb.content.WeaponCategory(options)</code> | [<code>WeaponCategoryDefinitionOptions</code>](#weaponcategorydefinitionoptions) | 新建武器分类构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-weathergenerator"></a><!-- ccb-lua-function:CcbPlatformContent.WeatherGenerator --><code>ccb.content.WeatherGenerator(options)</code> | [<code>WeatherGeneratorDefinitionOptions</code>](#weathergeneratordefinitionoptions) | 新建天气生成器构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-weathertype"></a><!-- ccb-lua-function:CcbPlatformContent.WeatherType --><code>ccb.content.WeatherType(options)</code> | [<code>WeatherTypeDefinitionOptions</code>](#weathertypedefinitionoptions) | 新建天气类型构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-widget"></a><!-- ccb-lua-function:CcbPlatformContent.Widget --><code>ccb.content.Widget(options)</code> | [<code>WidgetDefinitionOptions</code>](#widgetdefinitionoptions) | 新建界面组件构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-wound"></a><!-- ccb-lua-function:CcbPlatformContent.Wound --><code>ccb.content.Wound(options)</code> | [<code>WoundDefinitionOptions</code>](#wounddefinitionoptions) | 新建伤口构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-woundfix"></a><!-- ccb-lua-function:CcbPlatformContent.WoundFix --><code>ccb.content.WoundFix(options)</code> | [<code>WoundFixDefinitionOptions</code>](#woundfixdefinitionoptions) | 新建伤口 fix构建器，配好后调用 `ccb.content.add(...)` 提交。 |
| <a id="ccbplatformcontent-zonetype"></a><!-- ccb-lua-function:CcbPlatformContent.ZoneType --><code>ccb.content.ZoneType(options)</code> | [<code>ZoneTypeDefinitionOptions</code>](#zonetypedefinitionoptions) | 新建区域类型构建器，配好后调用 `ccb.content.add(...)` 提交。 |

#### `define_*` 静态定义（`.data.lua`） (70)

在 `*.data.lua` 静态配置文件里直接调用 `define_*`，无需再调用 `add(...)`：

```lua
local ccb = require("ccb")
ccb.content.define_ascii_art {
    id = "my_badge",
    lines = { "<color_c_light_blue>[CCB]</color>" },
}
```

| 函数 | 传入配置表 | 说明 |
| --- | --- | --- |
| <a id="ccbplatformcontent-define_achievement"></a><!-- ccb-lua-function:CcbPlatformContent.define_achievement --><code>ccb.content.define_achievement(options)</code> | [<code>StaticAchievementOptions</code>](class-index.md#staticachievementoptions) | 在 `*.data.lua` 里直接定义成就。 |
| <a id="ccbplatformcontent-define_addiction_type"></a><!-- ccb-lua-function:CcbPlatformContent.define_addiction_type --><code>ccb.content.define_addiction_type(options)</code> | [<code>StaticAddictionTypeOptions</code>](class-index.md#staticaddictiontypeoptions) | 在 `*.data.lua` 里直接定义成瘾类型。 |
| <a id="ccbplatformcontent-define_ammunition_type"></a><!-- ccb-lua-function:CcbPlatformContent.define_ammunition_type --><code>ccb.content.define_ammunition_type(options)</code> | [<code>OrderedAmmunitionTypeOptions</code>](#orderedammunitiontypeoptions) | 在 `*.data.lua` 里直接定义弹药类型。 |
| <a id="ccbplatformcontent-define_ascii_art"></a><!-- ccb-lua-function:CcbPlatformContent.define_ascii_art --><code>ccb.content.define_ascii_art(options)</code> | [<code>StaticAsciiArtOptions</code>](class-index.md#staticasciiartoptions) | 在 `*.data.lua` 里直接定义字符画艺术。 |
| <a id="ccbplatformcontent-define_camp_migration"></a><!-- ccb-lua-function:CcbPlatformContent.define_camp_migration --><code>ccb.content.define_camp_migration(options)</code> | [<code>CampMigrationOptions</code>](services-npcs.md#campmigrationoptions) | 在 `*.data.lua` 里直接定义营地迁移。 |
| <a id="ccbplatformcontent-define_character_modifier"></a><!-- ccb-lua-function:CcbPlatformContent.define_character_modifier --><code>ccb.content.define_character_modifier(options)</code> | [<code>NativeCharacterModifierOptions</code>](class-index.md#nativecharactermodifieroptions) | 在 `*.data.lua` 里直接定义角色修正值。 |
| <a id="ccbplatformcontent-define_city_building"></a><!-- ccb-lua-function:CcbPlatformContent.define_city_building --><code>ccb.content.define_city_building(options)</code> | [<code>StaticCityBuildingOptions</code>](class-index.md#staticcitybuildingoptions) | 在 `*.data.lua` 里直接定义城市建筑。 |
| <a id="ccbplatformcontent-define_climate_station"></a><!-- ccb-lua-function:CcbPlatformContent.define_climate_station --><code>ccb.content.define_climate_station(options)</code> | [<code>ClimateStationOptions</code>](class-index.md#climatestationoptions) | 在 `*.data.lua` 里直接定义气候 station。 |
| <a id="ccbplatformcontent-define_conduct"></a><!-- ccb-lua-function:CcbPlatformContent.define_conduct --><code>ccb.content.define_conduct(options)</code> | [<code>StaticAchievementOptions</code>](class-index.md#staticachievementoptions) | 在 `*.data.lua` 里直接定义行为准则。 |
| <a id="ccbplatformcontent-define_construction"></a><!-- ccb-lua-function:CcbPlatformContent.define_construction --><code>ccb.content.define_construction(options)</code> | [<code>StaticConstructionOptions</code>](class-index.md#staticconstructionoptions) | 在 `*.data.lua` 静态配置文件里直接定义一项建造蓝图。 |
| <a id="ccbplatformcontent-define_dialogue_topic"></a><!-- ccb-lua-function:CcbPlatformContent.define_dialogue_topic --><code>ccb.content.define_dialogue_topic(options)</code> | [<code>StaticDialogueTopicOptions</code>](dialogue.md#staticdialoguetopicoptions) | 在 `*.data.lua` 静态配置文件里定义一个 NPC 对话节点。 |
| <a id="ccbplatformcontent-define_external_option"></a><!-- ccb-lua-function:CcbPlatformContent.define_external_option --><code>ccb.content.define_external_option(options)</code> | [<code>ExternalOptionDefinitionOptions</code>](#externaloptiondefinitionoptions) | 在 `*.data.lua` 里直接定义external 选项。 |
| <a id="ccbplatformcontent-define_fault"></a><!-- ccb-lua-function:CcbPlatformContent.define_fault --><code>ccb.content.define_fault(options)</code> | [<code>StaticFaultOptions</code>](class-index.md#staticfaultoptions) | 在 `*.data.lua` 里直接定义故障。 |
| <a id="ccbplatformcontent-define_fault_fix"></a><!-- ccb-lua-function:CcbPlatformContent.define_fault_fix --><code>ccb.content.define_fault_fix(options)</code> | [<code>StaticFaultFixOptions</code>](class-index.md#staticfaultfixoptions) | 在 `*.data.lua` 里直接定义故障 fix。 |
| <a id="ccbplatformcontent-define_field_type"></a><!-- ccb-lua-function:CcbPlatformContent.define_field_type --><code>ccb.content.define_field_type(options)</code> | [<code>StaticFieldTypeOptions</code>](class-index.md#staticfieldtypeoptions) | 在 `*.data.lua` 里直接定义场类型。 |
| <a id="ccbplatformcontent-define_fixed_overmap_special"></a><!-- ccb-lua-function:CcbPlatformContent.define_fixed_overmap_special --><code>ccb.content.define_fixed_overmap_special(options)</code> | [<code>StaticFixedOvermapSpecialOptions</code>](class-index.md#staticfixedovermapspecialoptions) | 在 `*.data.lua` 里直接定义fixed 大地图特殊。 |
| <a id="ccbplatformcontent-define_forest_biome_component"></a><!-- ccb-lua-function:CcbPlatformContent.define_forest_biome_component --><code>ccb.content.define_forest_biome_component(options)</code> | [<code>StaticForestBiomeComponent</code>](class-index.md#staticforestbiomecomponent) | 在 `*.data.lua` 里直接定义森林生物群系材料。 |
| <a id="ccbplatformcontent-define_forest_biome_mapgen"></a><!-- ccb-lua-function:CcbPlatformContent.define_forest_biome_mapgen --><code>ccb.content.define_forest_biome_mapgen(options)</code> | [<code>StaticForestBiomeMapgen</code>](class-index.md#staticforestbiomemapgen) | 在 `*.data.lua` 里直接定义森林生物群系地图生成。 |
| <a id="ccbplatformcontent-define_furniture"></a><!-- ccb-lua-function:CcbPlatformContent.define_furniture --><code>ccb.content.define_furniture(options)</code> | [<code>StaticFurnitureOptions</code>](class-index.md#staticfurnitureoptions) | 在 `*.data.lua` 里直接定义家具。 |
| <a id="ccbplatformcontent-define_harvest"></a><!-- ccb-lua-function:CcbPlatformContent.define_harvest --><code>ccb.content.define_harvest(options)</code> | [<code>StaticHarvestOptions</code>](class-index.md#staticharvestoptions) | 在 `*.data.lua` 里直接定义收获。 |
| <a id="ccbplatformcontent-define_item"></a><!-- ccb-lua-function:CcbPlatformContent.define_item --><code>ccb.content.define_item(options)</code> | [<code>StaticItemOptions</code>](class-index.md#staticitemoptions) | 在 `*.data.lua` 静态配置文件里直接定义一件新物品。 |
| <a id="ccbplatformcontent-define_item_action"></a><!-- ccb-lua-function:CcbPlatformContent.define_item_action --><code>ccb.content.define_item_action(options)</code> | [<code>ItemActionDefinitionOptions</code>](#itemactiondefinitionoptions) | 在 `*.data.lua` 里直接定义物品动作。 |
| <a id="ccbplatformcontent-define_magic_type"></a><!-- ccb-lua-function:CcbPlatformContent.define_magic_type --><code>ccb.content.define_magic_type(options)</code> | [<code>OrderedMagicType</code>](#orderedmagictype) | 在 `*.data.lua` 里直接定义魔法类型。 |
| <a id="ccbplatformcontent-define_map_extra"></a><!-- ccb-lua-function:CcbPlatformContent.define_map_extra --><code>ccb.content.define_map_extra(options)</code> | [<code>OrderedMapExtraOptions</code>](#orderedmapextraoptions) | 在 `*.data.lua` 里直接定义地图额外。 |
| <a id="ccbplatformcontent-define_map_extra_collection"></a><!-- ccb-lua-function:CcbPlatformContent.define_map_extra_collection --><code>ccb.content.define_map_extra_collection(options)</code> | [<code>OrderedMapExtraCollectionOptions</code>](#orderedmapextracollectionoptions) | 在 `*.data.lua` 里直接定义地图额外 collection。 |
| <a id="ccbplatformcontent-define_mapgen"></a><!-- ccb-lua-function:CcbPlatformContent.define_mapgen --><code>ccb.content.define_mapgen(options)</code> | [<code>StaticMapgenDefinitionOptions</code>](#staticmapgendefinitionoptions) | 在 `*.data.lua` 里直接定义地图生成。 |
| <a id="ccbplatformcontent-define_mapgen_palette"></a><!-- ccb-lua-function:CcbPlatformContent.define_mapgen_palette --><code>ccb.content.define_mapgen_palette(options)</code> | [<code>StaticMapgenPaletteOptions</code>](class-index.md#staticmapgenpaletteoptions) | 在 `*.data.lua` 里直接定义地图生成调色板。 |
| <a id="ccbplatformcontent-define_martial_art"></a><!-- ccb-lua-function:CcbPlatformContent.define_martial_art --><code>ccb.content.define_martial_art(options)</code> | [<code>StaticMartialArtOptions</code>](class-index.md#staticmartialartoptions) | 在 `*.data.lua` 里直接定义武术艺术。 |
| <a id="ccbplatformcontent-define_mission"></a><!-- ccb-lua-function:CcbPlatformContent.define_mission --><code>ccb.content.define_mission(options)</code> | [<code>StaticMissionOptions</code>](class-index.md#staticmissionoptions) | 在 `*.data.lua` 里直接定义任务。 |
| <a id="ccbplatformcontent-define_mod_migration"></a><!-- ccb-lua-function:CcbPlatformContent.define_mod_migration --><code>ccb.content.define_mod_migration(options)</code> | [<code>ModMigrationDefinitionOptions</code>](#modmigrationdefinitionoptions) | 在 `*.data.lua` 里直接定义Mod 迁移。 |
| <a id="ccbplatformcontent-define_monster"></a><!-- ccb-lua-function:CcbPlatformContent.define_monster --><code>ccb.content.define_monster(options)</code> | [<code>StaticMonsterOptions</code>](class-index.md#staticmonsteroptions) | 在 `*.data.lua` 静态配置文件里直接定义一种新怪物。 |
| <a id="ccbplatformcontent-define_monster_attack"></a><!-- ccb-lua-function:CcbPlatformContent.define_monster_attack --><code>ccb.content.define_monster_attack(options)</code> | [<code>StaticMonsterAttackOverride</code>](class-index.md#staticmonsterattackoverride) | 在 `*.data.lua` 里直接定义怪物攻击。 |
| <a id="ccbplatformcontent-define_monster_faction"></a><!-- ccb-lua-function:CcbPlatformContent.define_monster_faction --><code>ccb.content.define_monster_faction(options)</code> | [<code>StaticMonsterFactionOptions</code>](class-index.md#staticmonsterfactionoptions) | 在 `*.data.lua` 里直接定义怪物派系。 |
| <a id="ccbplatformcontent-define_mutable_overmap_special"></a><!-- ccb-lua-function:CcbPlatformContent.define_mutable_overmap_special --><code>ccb.content.define_mutable_overmap_special(options)</code> | [<code>StaticMutableOvermapSpecialOptions</code>](class-index.md#staticmutableovermapspecialoptions) | 在 `*.data.lua` 里直接定义mutable 大地图特殊。 |
| <a id="ccbplatformcontent-define_mutation"></a><!-- ccb-lua-function:CcbPlatformContent.define_mutation --><code>ccb.content.define_mutation(options)</code> | [<code>StaticMutationOptions</code>](class-index.md#staticmutationoptions) | 在 `*.data.lua` 里直接定义突变。 |
| <a id="ccbplatformcontent-define_mutation_type"></a><!-- ccb-lua-function:CcbPlatformContent.define_mutation_type --><code>ccb.content.define_mutation_type(options)</code> | [<code>StaticMutationTypeOptions</code>](class-index.md#staticmutationtypeoptions) | 在 `*.data.lua` 里直接定义突变类型。 |
| <a id="ccbplatformcontent-define_npc"></a><!-- ccb-lua-function:CcbPlatformContent.define_npc --><code>ccb.content.define_npc(options)</code> | [<code>StaticNpcOptions</code>](class-index.md#staticnpcoptions) | 在 `*.data.lua` 里直接定义`npc`。 |
| <a id="ccbplatformcontent-define_npc_class"></a><!-- ccb-lua-function:CcbPlatformContent.define_npc_class --><code>ccb.content.define_npc_class(options)</code> | [<code>StaticNpcClassOptions</code>](class-index.md#staticnpcclassoptions) | 在 `*.data.lua` 里直接定义NPC 类别。 |
| <a id="ccbplatformcontent-define_overmap_terrain"></a><!-- ccb-lua-function:CcbPlatformContent.define_overmap_terrain --><code>ccb.content.define_overmap_terrain(options)</code> | [<code>StaticOvermapTerrainOptions</code>](class-index.md#staticovermapterrainoptions) | 在 `*.data.lua` 里直接定义大地图地形。 |
| <a id="ccbplatformcontent-define_pet_slot"></a><!-- ccb-lua-function:CcbPlatformContent.define_pet_slot --><code>ccb.content.define_pet_slot(options)</code> | [<code>StaticPetSlotOptions</code>](class-index.md#staticpetslotoptions) | 在 `*.data.lua` 里直接定义宠物槽位。 |
| <a id="ccbplatformcontent-define_profession"></a><!-- ccb-lua-function:CcbPlatformContent.define_profession --><code>ccb.content.define_profession(options)</code> | [<code>StaticProfessionOptions</code>](class-index.md#staticprofessionoptions) | 在 `*.data.lua` 里直接定义职业。 |
| <a id="ccbplatformcontent-define_proficiency"></a><!-- ccb-lua-function:CcbPlatformContent.define_proficiency --><code>ccb.content.define_proficiency(options)</code> | [<code>StaticProficiencyOptions</code>](class-index.md#staticproficiencyoptions) | 在 `*.data.lua` 里直接定义专长。 |
| <a id="ccbplatformcontent-define_proficiency_category"></a><!-- ccb-lua-function:CcbPlatformContent.define_proficiency_category --><code>ccb.content.define_proficiency_category(options)</code> | [<code>StaticProficiencyCategoryOptions</code>](class-index.md#staticproficiencycategoryoptions) | 在 `*.data.lua` 里直接定义专长分类。 |
| <a id="ccbplatformcontent-define_recipe_category"></a><!-- ccb-lua-function:CcbPlatformContent.define_recipe_category --><code>ccb.content.define_recipe_category(options)</code> | [<code>StaticRecipeCategoryOptions</code>](class-index.md#staticrecipecategoryoptions) | 在 `*.data.lua` 里直接定义配方分类。 |
| <a id="ccbplatformcontent-define_region_settings_forest"></a><!-- ccb-lua-function:CcbPlatformContent.define_region_settings_forest --><code>ccb.content.define_region_settings_forest(options)</code> | [<code>OrderedRegionSettingsForest</code>](#orderedregionsettingsforest) | 在 `*.data.lua` 里直接定义区域设置森林。 |
| <a id="ccbplatformcontent-define_region_settings_forest_mapgen"></a><!-- ccb-lua-function:CcbPlatformContent.define_region_settings_forest_mapgen --><code>ccb.content.define_region_settings_forest_mapgen(options)</code> | [<code>OrderedRegionSettingsForestMapgen</code>](#orderedregionsettingsforestmapgen) | 在 `*.data.lua` 里直接定义区域设置森林地图生成。 |
| <a id="ccbplatformcontent-define_region_settings_forest_trail"></a><!-- ccb-lua-function:CcbPlatformContent.define_region_settings_forest_trail --><code>ccb.content.define_region_settings_forest_trail(options)</code> | [<code>OrderedRegionSettingsForestTrail</code>](#orderedregionsettingsforesttrail) | 在 `*.data.lua` 里直接定义区域设置森林小径。 |
| <a id="ccbplatformcontent-define_region_settings_lake"></a><!-- ccb-lua-function:CcbPlatformContent.define_region_settings_lake --><code>ccb.content.define_region_settings_lake(options)</code> | [<code>OrderedRegionSettingsLake</code>](#orderedregionsettingslake) | 在 `*.data.lua` 里直接定义区域设置湖泊。 |
| <a id="ccbplatformcontent-define_region_settings_map_extras"></a><!-- ccb-lua-function:CcbPlatformContent.define_region_settings_map_extras --><code>ccb.content.define_region_settings_map_extras(options)</code> | [<code>OrderedRegionSettingsMapExtras</code>](#orderedregionsettingsmapextras) | 在 `*.data.lua` 里直接定义区域设置地图额外内容。 |
| <a id="ccbplatformcontent-define_region_settings_ocean"></a><!-- ccb-lua-function:CcbPlatformContent.define_region_settings_ocean --><code>ccb.content.define_region_settings_ocean(options)</code> | [<code>OrderedRegionSettingsOcean</code>](#orderedregionsettingsocean) | 在 `*.data.lua` 里直接定义区域设置海洋。 |
| <a id="ccbplatformcontent-define_region_settings_ravine"></a><!-- ccb-lua-function:CcbPlatformContent.define_region_settings_ravine --><code>ccb.content.define_region_settings_ravine(options)</code> | [<code>OrderedRegionSettingsRavine</code>](#orderedregionsettingsravine) | 在 `*.data.lua` 里直接定义区域设置 ravine。 |
| <a id="ccbplatformcontent-define_region_settings_river"></a><!-- ccb-lua-function:CcbPlatformContent.define_region_settings_river --><code>ccb.content.define_region_settings_river(options)</code> | [<code>OrderedRegionSettingsRiver</code>](#orderedregionsettingsriver) | 在 `*.data.lua` 里直接定义区域设置 river。 |
| <a id="ccbplatformcontent-define_region_settings_terrain_furniture"></a><!-- ccb-lua-function:CcbPlatformContent.define_region_settings_terrain_furniture --><code>ccb.content.define_region_settings_terrain_furniture(options)</code> | [<code>OrderedRegionSettingsTerrainFurniture</code>](#orderedregionsettingsterrainfurniture) | 在 `*.data.lua` 里直接定义区域设置地形家具。 |
| <a id="ccbplatformcontent-define_region_terrain_furniture"></a><!-- ccb-lua-function:CcbPlatformContent.define_region_terrain_furniture --><code>ccb.content.define_region_terrain_furniture(options)</code> | [<code>OrderedRegionTerrainFurniture</code>](#orderedregionterrainfurniture) | 在 `*.data.lua` 里直接定义区域地形家具。 |
| <a id="ccbplatformcontent-define_riding_config"></a><!-- ccb-lua-function:CcbPlatformContent.define_riding_config --><code>ccb.content.define_riding_config(options)</code> | [<code>StaticRidingConfigOptions</code>](class-index.md#staticridingconfigoptions) | 在 `*.data.lua` 里直接定义骑乘配置。 |
| <a id="ccbplatformcontent-define_scenario"></a><!-- ccb-lua-function:CcbPlatformContent.define_scenario --><code>ccb.content.define_scenario(options)</code> | [<code>StaticScenarioOptions</code>](class-index.md#staticscenariooptions) | 在 `*.data.lua` 里直接定义开局场景。 |
| <a id="ccbplatformcontent-define_spell"></a><!-- ccb-lua-function:CcbPlatformContent.define_spell --><code>ccb.content.define_spell(options)</code> | [<code>StaticSpellOptions</code>](class-index.md#staticspelloptions) | 在 `*.data.lua` 里直接定义法术。 |
| <a id="ccbplatformcontent-define_start_location"></a><!-- ccb-lua-function:CcbPlatformContent.define_start_location --><code>ccb.content.define_start_location(options)</code> | [<code>StaticStartLocationOptions</code>](class-index.md#staticstartlocationoptions) | 在 `*.data.lua` 里直接定义开始位置。 |
| <a id="ccbplatformcontent-define_technique"></a><!-- ccb-lua-function:CcbPlatformContent.define_technique --><code>ccb.content.define_technique(options)</code> | [<code>StaticTechniqueOptions</code>](class-index.md#statictechniqueoptions) | 在 `*.data.lua` 里直接定义招式。 |
| <a id="ccbplatformcontent-define_ter_furn_migration"></a><!-- ccb-lua-function:CcbPlatformContent.define_ter_furn_migration --><code>ccb.content.define_ter_furn_migration(options)</code> | [<code>StaticTerFurnMigrationOptions</code>](class-index.md#staticterfurnmigrationoptions) | 在 `*.data.lua` 里直接定义地形家具迁移。 |
| <a id="ccbplatformcontent-define_terrain"></a><!-- ccb-lua-function:CcbPlatformContent.define_terrain --><code>ccb.content.define_terrain(options)</code> | [<code>StaticTerrainOptions</code>](class-index.md#staticterrainoptions) | 在 `*.data.lua` 里直接定义地形。 |
| <a id="ccbplatformcontent-define_trait_group"></a><!-- ccb-lua-function:CcbPlatformContent.define_trait_group --><code>ccb.content.define_trait_group(options)</code> | [<code>StaticTraitGroupOptions</code>](class-index.md#statictraitgroupoptions) | 在 `*.data.lua` 里直接定义特性分组。 |
| <a id="ccbplatformcontent-define_trait_migration"></a><!-- ccb-lua-function:CcbPlatformContent.define_trait_migration --><code>ccb.content.define_trait_migration(options)</code> | [<code>TraitMigrationOptions</code>](class-index.md#traitmigrationoptions) | 在 `*.data.lua` 里直接定义特性迁移。 |
| <a id="ccbplatformcontent-define_trap"></a><!-- ccb-lua-function:CcbPlatformContent.define_trap --><code>ccb.content.define_trap(options)</code> | [<code>StaticTrapOptions</code>](class-index.md#statictrapoptions) | 在 `*.data.lua` 里直接定义陷阱。 |
| <a id="ccbplatformcontent-define_vehicle"></a><!-- ccb-lua-function:CcbPlatformContent.define_vehicle --><code>ccb.content.define_vehicle(options)</code> | [<code>StaticVehicleOptions</code>](class-index.md#staticvehicleoptions) | 在 `*.data.lua` 里直接定义载具。 |
| <a id="ccbplatformcontent-define_vehicle_group"></a><!-- ccb-lua-function:CcbPlatformContent.define_vehicle_group --><code>ccb.content.define_vehicle_group(options)</code> | [<code>StaticVehicleGroupOptions</code>](class-index.md#staticvehiclegroupoptions) | 在 `*.data.lua` 里直接定义载具分组。 |
| <a id="ccbplatformcontent-define_vehicle_part"></a><!-- ccb-lua-function:CcbPlatformContent.define_vehicle_part --><code>ccb.content.define_vehicle_part(options)</code> | [<code>StaticVehiclePartOptions</code>](class-index.md#staticvehiclepartoptions) | 在 `*.data.lua` 里直接定义载具部件。 |
| <a id="ccbplatformcontent-define_vehicle_part_location"></a><!-- ccb-lua-function:CcbPlatformContent.define_vehicle_part_location --><code>ccb.content.define_vehicle_part_location(options)</code> | [<code>OrderedVehiclePartLocationOptions</code>](#orderedvehiclepartlocationoptions) | 在 `*.data.lua` 里直接定义载具部件位置。 |
| <a id="ccbplatformcontent-define_weakpoint_set"></a><!-- ccb-lua-function:CcbPlatformContent.define_weakpoint_set --><code>ccb.content.define_weakpoint_set(options)</code> | [<code>StaticWeakpointSetOptions</code>](class-index.md#staticweakpointsetoptions) | 在 `*.data.lua` 里直接定义弱点设置。 |
| <a id="ccbplatformcontent-define_widget"></a><!-- ccb-lua-function:CcbPlatformContent.define_widget --><code>ccb.content.define_widget(options)</code> | [<code>StaticWidgetOptions</code>](class-index.md#staticwidgetoptions) | 在 `*.data.lua` 里直接定义界面组件。 |

#### `edit_*` 修改已有内容 (121)

用 `edit_*` 打开已有条目，只改动你想修改的字段：

```lua
local ccb = require("ccb")
local patch = ccb.content.edit_item("water_clean")
patch:price_cents(250)
ccb.content.edit(patch)
```

| 函数 | 传入配置表 | 说明 |
| --- | --- | --- |
| <a id="ccbplatformcontent-edit_activity_type"></a><!-- ccb-lua-function:CcbPlatformContent.edit_activity_type --><code>ccb.content.edit_activity_type(id)</code> | <code>string</code> | 打开已有的活动类型进行局部修改。 |
| <a id="ccbplatformcontent-edit_addiction_type"></a><!-- ccb-lua-function:CcbPlatformContent.edit_addiction_type --><code>ccb.content.edit_addiction_type(id)</code> | <code>string</code> | 打开已有的成瘾类型进行局部修改。 |
| <a id="ccbplatformcontent-edit_ammo_effect"></a><!-- ccb-lua-function:CcbPlatformContent.edit_ammo_effect --><code>ccb.content.edit_ammo_effect(id)</code> | <code>string</code> | 打开已有的弹药状态效果进行局部修改。 |
| <a id="ccbplatformcontent-edit_ammunition_type"></a><!-- ccb-lua-function:CcbPlatformContent.edit_ammunition_type --><code>ccb.content.edit_ammunition_type(id)</code> | <code>string</code> | 打开已有的弹药类型进行局部修改。 |
| <a id="ccbplatformcontent-edit_anatomy"></a><!-- ccb-lua-function:CcbPlatformContent.edit_anatomy --><code>ccb.content.edit_anatomy(id)</code> | <code>string</code> | 打开已有的身体结构进行局部修改。 |
| <a id="ccbplatformcontent-edit_ascii_art"></a><!-- ccb-lua-function:CcbPlatformContent.edit_ascii_art --><code>ccb.content.edit_ascii_art(id)</code> | <code>string</code> | 打开已有的字符画艺术进行局部修改。 |
| <a id="ccbplatformcontent-edit_attack_vector"></a><!-- ccb-lua-function:CcbPlatformContent.edit_attack_vector --><code>ccb.content.edit_attack_vector(id)</code> | <code>string</code> | 打开已有的攻击向量进行局部修改。 |
| <a id="ccbplatformcontent-edit_bash_damage_profile"></a><!-- ccb-lua-function:CcbPlatformContent.edit_bash_damage_profile --><code>ccb.content.edit_bash_damage_profile(id)</code> | <code>string</code> | 打开已有的钝击伤害配置档案进行局部修改。 |
| <a id="ccbplatformcontent-edit_behavior"></a><!-- ccb-lua-function:CcbPlatformContent.edit_behavior --><code>ccb.content.edit_behavior(id)</code> | <code>string</code> | 打开已有的行为进行局部修改。 |
| <a id="ccbplatformcontent-edit_bionic"></a><!-- ccb-lua-function:CcbPlatformContent.edit_bionic --><code>ccb.content.edit_bionic(id)</code> | <code>string</code> | 打开已有的仿生插件进行局部修改。 |
| <a id="ccbplatformcontent-edit_body_graph"></a><!-- ccb-lua-function:CcbPlatformContent.edit_body_graph --><code>ccb.content.edit_body_graph(id)</code> | <code>string</code> | 打开已有的身体图谱进行局部修改。 |
| <a id="ccbplatformcontent-edit_body_part"></a><!-- ccb-lua-function:CcbPlatformContent.edit_body_part --><code>ccb.content.edit_body_part(id)</code> | <code>string</code> | 打开已有的身体部件进行局部修改。 |
| <a id="ccbplatformcontent-edit_character_modifier"></a><!-- ccb-lua-function:CcbPlatformContent.edit_character_modifier --><code>ccb.content.edit_character_modifier(id)</code> | <code>string</code> | 打开已有的角色修正值进行局部修改。 |
| <a id="ccbplatformcontent-edit_city"></a><!-- ccb-lua-function:CcbPlatformContent.edit_city --><code>ccb.content.edit_city(id)</code> | <code>string</code> | 打开已有的城市进行局部修改。 |
| <a id="ccbplatformcontent-edit_climbing_aid"></a><!-- ccb-lua-function:CcbPlatformContent.edit_climbing_aid --><code>ccb.content.edit_climbing_aid(id)</code> | <code>string</code> | 打开已有的攀爬辅助工具进行局部修改。 |
| <a id="ccbplatformcontent-edit_clothing_mod"></a><!-- ccb-lua-function:CcbPlatformContent.edit_clothing_mod --><code>ccb.content.edit_clothing_mod(id)</code> | <code>string</code> | 打开已有的衣物 Mod进行局部修改。 |
| <a id="ccbplatformcontent-edit_connect_group"></a><!-- ccb-lua-function:CcbPlatformContent.edit_connect_group --><code>ccb.content.edit_connect_group(id)</code> | <code>string</code> | 打开已有的连接分组进行局部修改。 |
| <a id="ccbplatformcontent-edit_construction_category"></a><!-- ccb-lua-function:CcbPlatformContent.edit_construction_category --><code>ccb.content.edit_construction_category(id)</code> | <code>string</code> | 打开已有的建造分类进行局部修改。 |
| <a id="ccbplatformcontent-edit_construction_group"></a><!-- ccb-lua-function:CcbPlatformContent.edit_construction_group --><code>ccb.content.edit_construction_group(id)</code> | <code>string</code> | 打开已有的建造分组进行局部修改。 |
| <a id="ccbplatformcontent-edit_damage_info_order"></a><!-- ccb-lua-function:CcbPlatformContent.edit_damage_info_order --><code>ccb.content.edit_damage_info_order(id)</code> | <code>string</code> | 打开已有的伤害信息顺序进行局部修改。 |
| <a id="ccbplatformcontent-edit_damage_type"></a><!-- ccb-lua-function:CcbPlatformContent.edit_damage_type --><code>ccb.content.edit_damage_type(id)</code> | <code>string</code> | 打开已有的伤害类型进行局部修改。 |
| <a id="ccbplatformcontent-edit_dimension"></a><!-- ccb-lua-function:CcbPlatformContent.edit_dimension --><code>ccb.content.edit_dimension(id)</code> | <code>string</code> | 打开已有的维度进行局部修改。 |
| <a id="ccbplatformcontent-edit_dimension_region_layout"></a><!-- ccb-lua-function:CcbPlatformContent.edit_dimension_region_layout --><code>ccb.content.edit_dimension_region_layout(id)</code> | <code>string</code> | 打开已有的维度区域布局进行局部修改。 |
| <a id="ccbplatformcontent-edit_disease_type"></a><!-- ccb-lua-function:CcbPlatformContent.edit_disease_type --><code>ccb.content.edit_disease_type(id)</code> | <code>string</code> | 打开已有的疾病类型进行局部修改。 |
| <a id="ccbplatformcontent-edit_effect_type"></a><!-- ccb-lua-function:CcbPlatformContent.edit_effect_type --><code>ccb.content.edit_effect_type(id)</code> | <code>string</code> | 打开已有的状态效果类型进行局部修改。 |
| <a id="ccbplatformcontent-edit_emission"></a><!-- ccb-lua-function:CcbPlatformContent.edit_emission --><code>ccb.content.edit_emission(id)</code> | <code>string</code> | 打开已有的释放物进行局部修改。 |
| <a id="ccbplatformcontent-edit_enchantment"></a><!-- ccb-lua-function:CcbPlatformContent.edit_enchantment --><code>ccb.content.edit_enchantment(id)</code> | <code>string</code> | 打开已有的附魔进行局部修改。 |
| <a id="ccbplatformcontent-edit_end_screen"></a><!-- ccb-lua-function:CcbPlatformContent.edit_end_screen --><code>ccb.content.edit_end_screen(id)</code> | <code>string</code> | 打开已有的结束 screen进行局部修改。 |
| <a id="ccbplatformcontent-edit_event_statistic"></a><!-- ccb-lua-function:CcbPlatformContent.edit_event_statistic --><code>ccb.content.edit_event_statistic(id)</code> | <code>string</code> | 打开已有的事件 statistic进行局部修改。 |
| <a id="ccbplatformcontent-edit_event_transformation"></a><!-- ccb-lua-function:CcbPlatformContent.edit_event_transformation --><code>ccb.content.edit_event_transformation(id)</code> | <code>string</code> | 打开已有的事件变形进行局部修改。 |
| <a id="ccbplatformcontent-edit_explosion_light"></a><!-- ccb-lua-function:CcbPlatformContent.edit_explosion_light --><code>ccb.content.edit_explosion_light(id)</code> | <code>string</code> | 打开已有的爆炸光照进行局部修改。 |
| <a id="ccbplatformcontent-edit_faction_mission"></a><!-- ccb-lua-function:CcbPlatformContent.edit_faction_mission --><code>ccb.content.edit_faction_mission(id)</code> | <code>string</code> | 打开已有的派系任务进行局部修改。 |
| <a id="ccbplatformcontent-edit_fault_group"></a><!-- ccb-lua-function:CcbPlatformContent.edit_fault_group --><code>ccb.content.edit_fault_group(id)</code> | <code>string</code> | 打开已有的故障分组进行局部修改。 |
| <a id="ccbplatformcontent-edit_field_type"></a><!-- ccb-lua-function:CcbPlatformContent.edit_field_type --><code>ccb.content.edit_field_type(id)</code> | <code>string</code> | 打开已有的场类型进行局部修改。 |
| <a id="ccbplatformcontent-edit_forest_biome_component"></a><!-- ccb-lua-function:CcbPlatformContent.edit_forest_biome_component --><code>ccb.content.edit_forest_biome_component(id)</code> | <code>string</code> | 打开已有的森林生物群系材料进行局部修改。 |
| <a id="ccbplatformcontent-edit_forest_biome_mapgen"></a><!-- ccb-lua-function:CcbPlatformContent.edit_forest_biome_mapgen --><code>ccb.content.edit_forest_biome_mapgen(id)</code> | <code>string</code> | 打开已有的森林生物群系地图生成进行局部修改。 |
| <a id="ccbplatformcontent-edit_harvest"></a><!-- ccb-lua-function:CcbPlatformContent.edit_harvest --><code>ccb.content.edit_harvest(id)</code> | <code>string</code> | 打开已有的收获进行局部修改。 |
| <a id="ccbplatformcontent-edit_harvest_drop_type"></a><!-- ccb-lua-function:CcbPlatformContent.edit_harvest_drop_type --><code>ccb.content.edit_harvest_drop_type(id)</code> | <code>string</code> | 打开已有的收获丢弃类型进行局部修改。 |
| <a id="ccbplatformcontent-edit_help_topic"></a><!-- ccb-lua-function:CcbPlatformContent.edit_help_topic --><code>ccb.content.edit_help_topic(id)</code> | <code>string</code> | 打开已有的help 对话主题进行局部修改。 |
| <a id="ccbplatformcontent-edit_item"></a><!-- ccb-lua-function:CcbPlatformContent.edit_item --><code>ccb.content.edit_item(id)</code> | <code>string</code> | 打开一件已有物品（原版或其他 Mod 定义的）进行局部修改，不覆盖你没提到的属性。 |
| <a id="ccbplatformcontent-edit_item_category"></a><!-- ccb-lua-function:CcbPlatformContent.edit_item_category --><code>ccb.content.edit_item_category(id)</code> | <code>string</code> | 打开已有的物品分类进行局部修改。 |
| <a id="ccbplatformcontent-edit_item_group"></a><!-- ccb-lua-function:CcbPlatformContent.edit_item_group --><code>ccb.content.edit_item_group(id)</code> | <code>string</code> | 打开已有的物品分组进行局部修改。 |
| <a id="ccbplatformcontent-edit_json_flag"></a><!-- ccb-lua-function:CcbPlatformContent.edit_json_flag --><code>ccb.content.edit_json_flag(id)</code> | <code>string</code> | 打开已有的json 标记进行局部修改。 |
| <a id="ccbplatformcontent-edit_limb_score"></a><!-- ccb-lua-function:CcbPlatformContent.edit_limb_score --><code>ccb.content.edit_limb_score(id)</code> | <code>string</code> | 打开已有的limb 得分进行局部修改。 |
| <a id="ccbplatformcontent-edit_magic_type"></a><!-- ccb-lua-function:CcbPlatformContent.edit_magic_type --><code>ccb.content.edit_magic_type(id)</code> | <code>string</code> | 打开已有的魔法类型进行局部修改。 |
| <a id="ccbplatformcontent-edit_map_extra_collection"></a><!-- ccb-lua-function:CcbPlatformContent.edit_map_extra_collection --><code>ccb.content.edit_map_extra_collection(id)</code> | <code>string</code> | 打开已有的地图额外 collection进行局部修改。 |
| <a id="ccbplatformcontent-edit_martial_art"></a><!-- ccb-lua-function:CcbPlatformContent.edit_martial_art --><code>ccb.content.edit_martial_art(id)</code> | <code>string</code> | 打开已有的武术艺术进行局部修改。 |
| <a id="ccbplatformcontent-edit_material"></a><!-- ccb-lua-function:CcbPlatformContent.edit_material --><code>ccb.content.edit_material(id)</code> | <code>string</code> | 打开已有的材质进行局部修改。 |
| <a id="ccbplatformcontent-edit_mission"></a><!-- ccb-lua-function:CcbPlatformContent.edit_mission --><code>ccb.content.edit_mission(id)</code> | <code>string</code> | 打开已有的任务进行局部修改。 |
| <a id="ccbplatformcontent-edit_monster"></a><!-- ccb-lua-function:CcbPlatformContent.edit_monster --><code>ccb.content.edit_monster(id)</code> | <code>string</code> | 打开已有的怪物进行局部修改。 |
| <a id="ccbplatformcontent-edit_monster_attack"></a><!-- ccb-lua-function:CcbPlatformContent.edit_monster_attack --><code>ccb.content.edit_monster_attack(id)</code> | <code>string</code> | 打开已有的怪物攻击进行局部修改。 |
| <a id="ccbplatformcontent-edit_monster_faction"></a><!-- ccb-lua-function:CcbPlatformContent.edit_monster_faction --><code>ccb.content.edit_monster_faction(id)</code> | <code>string</code> | 打开已有的怪物派系进行局部修改。 |
| <a id="ccbplatformcontent-edit_monster_flag"></a><!-- ccb-lua-function:CcbPlatformContent.edit_monster_flag --><code>ccb.content.edit_monster_flag(id)</code> | <code>string</code> | 打开已有的怪物标记进行局部修改。 |
| <a id="ccbplatformcontent-edit_mood_face"></a><!-- ccb-lua-function:CcbPlatformContent.edit_mood_face --><code>ccb.content.edit_mood_face(id)</code> | <code>string</code> | 打开已有的心情 face进行局部修改。 |
| <a id="ccbplatformcontent-edit_morale_type"></a><!-- ccb-lua-function:CcbPlatformContent.edit_morale_type --><code>ccb.content.edit_morale_type(id)</code> | <code>string</code> | 打开已有的士气类型进行局部修改。 |
| <a id="ccbplatformcontent-edit_movement_mode"></a><!-- ccb-lua-function:CcbPlatformContent.edit_movement_mode --><code>ccb.content.edit_movement_mode(id)</code> | <code>string</code> | 打开已有的移动模式进行局部修改。 |
| <a id="ccbplatformcontent-edit_mutation"></a><!-- ccb-lua-function:CcbPlatformContent.edit_mutation --><code>ccb.content.edit_mutation(id)</code> | <code>string</code> | 打开已有的突变进行局部修改。 |
| <a id="ccbplatformcontent-edit_mutation_category"></a><!-- ccb-lua-function:CcbPlatformContent.edit_mutation_category --><code>ccb.content.edit_mutation_category(id)</code> | <code>string</code> | 打开已有的突变分类进行局部修改。 |
| <a id="ccbplatformcontent-edit_mutation_type"></a><!-- ccb-lua-function:CcbPlatformContent.edit_mutation_type --><code>ccb.content.edit_mutation_type(id)</code> | <code>string</code> | 打开已有的突变类型进行局部修改。 |
| <a id="ccbplatformcontent-edit_named_color"></a><!-- ccb-lua-function:CcbPlatformContent.edit_named_color --><code>ccb.content.edit_named_color(name)</code> | <code>string</code> | 打开已有的named 颜色进行局部修改。 |
| <a id="ccbplatformcontent-edit_nested_recipe_category"></a><!-- ccb-lua-function:CcbPlatformContent.edit_nested_recipe_category --><code>ccb.content.edit_nested_recipe_category(id)</code> | <code>string</code> | 打开已有的nested 配方分类进行局部修改。 |
| <a id="ccbplatformcontent-edit_omt_placeholder"></a><!-- ccb-lua-function:CcbPlatformContent.edit_omt_placeholder --><code>ccb.content.edit_omt_placeholder(id)</code> | <code>string</code> | 打开已有的`omt_placeholder`进行局部修改。 |
| <a id="ccbplatformcontent-edit_option_slider"></a><!-- ccb-lua-function:CcbPlatformContent.edit_option_slider --><code>ccb.content.edit_option_slider(id)</code> | <code>string</code> | 打开已有的选项 slider进行局部修改。 |
| <a id="ccbplatformcontent-edit_overlay_order"></a><!-- ccb-lua-function:CcbPlatformContent.edit_overlay_order --><code>ccb.content.edit_overlay_order()</code> | — | 打开已有的overlay 顺序进行局部修改。 |
| <a id="ccbplatformcontent-edit_overmap_land_use_code"></a><!-- ccb-lua-function:CcbPlatformContent.edit_overmap_land_use_code --><code>ccb.content.edit_overmap_land_use_code(id)</code> | <code>string</code> | 打开已有的大地图 land 使用代码进行局部修改。 |
| <a id="ccbplatformcontent-edit_overmap_location"></a><!-- ccb-lua-function:CcbPlatformContent.edit_overmap_location --><code>ccb.content.edit_overmap_location(id)</code> | <code>string</code> | 打开已有的大地图位置进行局部修改。 |
| <a id="ccbplatformcontent-edit_overmap_vision"></a><!-- ccb-lua-function:CcbPlatformContent.edit_overmap_vision --><code>ccb.content.edit_overmap_vision(id)</code> | <code>string</code> | 打开已有的大地图视野进行局部修改。 |
| <a id="ccbplatformcontent-edit_playlist"></a><!-- ccb-lua-function:CcbPlatformContent.edit_playlist --><code>ccb.content.edit_playlist(id)</code> | <code>string</code> | 打开已有的`playlist`进行局部修改。 |
| <a id="ccbplatformcontent-edit_post_process_generator"></a><!-- ccb-lua-function:CcbPlatformContent.edit_post_process_generator --><code>ccb.content.edit_post_process_generator(id)</code> | <code>string</code> | 打开已有的后置 process 生成器进行局部修改。 |
| <a id="ccbplatformcontent-edit_profession"></a><!-- ccb-lua-function:CcbPlatformContent.edit_profession --><code>ccb.content.edit_profession(id)</code> | <code>string</code> | 打开已有的职业进行局部修改。 |
| <a id="ccbplatformcontent-edit_profession_group"></a><!-- ccb-lua-function:CcbPlatformContent.edit_profession_group --><code>ccb.content.edit_profession_group(id)</code> | <code>string</code> | 打开已有的职业分组进行局部修改。 |
| <a id="ccbplatformcontent-edit_profession_item_bonus"></a><!-- ccb-lua-function:CcbPlatformContent.edit_profession_item_bonus --><code>ccb.content.edit_profession_item_bonus(id)</code> | <code>string</code> | 打开已有的职业物品加成进行局部修改。 |
| <a id="ccbplatformcontent-edit_profession_item_substitution"></a><!-- ccb-lua-function:CcbPlatformContent.edit_profession_item_substitution --><code>ccb.content.edit_profession_item_substitution(id)</code> | <code>string</code> | 打开已有的职业物品 substitution进行局部修改。 |
| <a id="ccbplatformcontent-edit_proficiency"></a><!-- ccb-lua-function:CcbPlatformContent.edit_proficiency --><code>ccb.content.edit_proficiency(id)</code> | <code>string</code> | 打开已有的专长进行局部修改。 |
| <a id="ccbplatformcontent-edit_proficiency_category"></a><!-- ccb-lua-function:CcbPlatformContent.edit_proficiency_category --><code>ccb.content.edit_proficiency_category(id)</code> | <code>string</code> | 打开已有的专长分类进行局部修改。 |
| <a id="ccbplatformcontent-edit_recipe"></a><!-- ccb-lua-function:CcbPlatformContent.edit_recipe --><code>ccb.content.edit_recipe(id)</code> | <code>string</code> | 打开已有的配方进行局部修改。 |
| <a id="ccbplatformcontent-edit_recipe_category"></a><!-- ccb-lua-function:CcbPlatformContent.edit_recipe_category --><code>ccb.content.edit_recipe_category(id)</code> | <code>string</code> | 打开已有的配方分类进行局部修改。 |
| <a id="ccbplatformcontent-edit_recipe_group"></a><!-- ccb-lua-function:CcbPlatformContent.edit_recipe_group --><code>ccb.content.edit_recipe_group(id)</code> | <code>string</code> | 打开已有的配方分组进行局部修改。 |
| <a id="ccbplatformcontent-edit_region_settings"></a><!-- ccb-lua-function:CcbPlatformContent.edit_region_settings --><code>ccb.content.edit_region_settings(id)</code> | <code>string</code> | 打开已有的区域设置进行局部修改。 |
| <a id="ccbplatformcontent-edit_region_settings_city"></a><!-- ccb-lua-function:CcbPlatformContent.edit_region_settings_city --><code>ccb.content.edit_region_settings_city(id)</code> | <code>string</code> | 打开已有的区域设置城市进行局部修改。 |
| <a id="ccbplatformcontent-edit_region_settings_forest"></a><!-- ccb-lua-function:CcbPlatformContent.edit_region_settings_forest --><code>ccb.content.edit_region_settings_forest(id)</code> | <code>string</code> | 打开已有的区域设置森林进行局部修改。 |
| <a id="ccbplatformcontent-edit_region_settings_forest_mapgen"></a><!-- ccb-lua-function:CcbPlatformContent.edit_region_settings_forest_mapgen --><code>ccb.content.edit_region_settings_forest_mapgen(id)</code> | <code>string</code> | 打开已有的区域设置森林地图生成进行局部修改。 |
| <a id="ccbplatformcontent-edit_region_settings_forest_trail"></a><!-- ccb-lua-function:CcbPlatformContent.edit_region_settings_forest_trail --><code>ccb.content.edit_region_settings_forest_trail(id)</code> | <code>string</code> | 打开已有的区域设置森林小径进行局部修改。 |
| <a id="ccbplatformcontent-edit_region_settings_highway"></a><!-- ccb-lua-function:CcbPlatformContent.edit_region_settings_highway --><code>ccb.content.edit_region_settings_highway(id)</code> | <code>string</code> | 打开已有的区域设置公路进行局部修改。 |
| <a id="ccbplatformcontent-edit_region_settings_lake"></a><!-- ccb-lua-function:CcbPlatformContent.edit_region_settings_lake --><code>ccb.content.edit_region_settings_lake(id)</code> | <code>string</code> | 打开已有的区域设置湖泊进行局部修改。 |
| <a id="ccbplatformcontent-edit_region_settings_map_extras"></a><!-- ccb-lua-function:CcbPlatformContent.edit_region_settings_map_extras --><code>ccb.content.edit_region_settings_map_extras(id)</code> | <code>string</code> | 打开已有的区域设置地图额外内容进行局部修改。 |
| <a id="ccbplatformcontent-edit_region_settings_ocean"></a><!-- ccb-lua-function:CcbPlatformContent.edit_region_settings_ocean --><code>ccb.content.edit_region_settings_ocean(id)</code> | <code>string</code> | 打开已有的区域设置海洋进行局部修改。 |
| <a id="ccbplatformcontent-edit_region_settings_ravine"></a><!-- ccb-lua-function:CcbPlatformContent.edit_region_settings_ravine --><code>ccb.content.edit_region_settings_ravine(id)</code> | <code>string</code> | 打开已有的区域设置 ravine进行局部修改。 |
| <a id="ccbplatformcontent-edit_region_settings_river"></a><!-- ccb-lua-function:CcbPlatformContent.edit_region_settings_river --><code>ccb.content.edit_region_settings_river(id)</code> | <code>string</code> | 打开已有的区域设置 river进行局部修改。 |
| <a id="ccbplatformcontent-edit_region_settings_terrain_furniture"></a><!-- ccb-lua-function:CcbPlatformContent.edit_region_settings_terrain_furniture --><code>ccb.content.edit_region_settings_terrain_furniture(id)</code> | <code>string</code> | 打开已有的区域设置地形家具进行局部修改。 |
| <a id="ccbplatformcontent-edit_region_terrain_furniture"></a><!-- ccb-lua-function:CcbPlatformContent.edit_region_terrain_furniture --><code>ccb.content.edit_region_terrain_furniture(id)</code> | <code>string</code> | 打开已有的区域地形家具进行局部修改。 |
| <a id="ccbplatformcontent-edit_relic_procgen"></a><!-- ccb-lua-function:CcbPlatformContent.edit_relic_procgen --><code>ccb.content.edit_relic_procgen(id)</code> | <code>string</code> | 打开已有的`relic_procgen`进行局部修改。 |
| <a id="ccbplatformcontent-edit_requirement"></a><!-- ccb-lua-function:CcbPlatformContent.edit_requirement --><code>ccb.content.edit_requirement(id)</code> | <code>string</code> | 打开已有的材料需求进行局部修改。 |
| <a id="ccbplatformcontent-edit_rotatable_symbol"></a><!-- ccb-lua-function:CcbPlatformContent.edit_rotatable_symbol --><code>ccb.content.edit_rotatable_symbol(key)</code> | <code>string</code> | 打开已有的rotatable 符号进行局部修改。 |
| <a id="ccbplatformcontent-edit_scent_type"></a><!-- ccb-lua-function:CcbPlatformContent.edit_scent_type --><code>ccb.content.edit_scent_type(id)</code> | <code>string</code> | 打开已有的气味类型进行局部修改。 |
| <a id="ccbplatformcontent-edit_score"></a><!-- ccb-lua-function:CcbPlatformContent.edit_score --><code>ccb.content.edit_score(id)</code> | <code>string</code> | 打开已有的得分进行局部修改。 |
| <a id="ccbplatformcontent-edit_skill"></a><!-- ccb-lua-function:CcbPlatformContent.edit_skill --><code>ccb.content.edit_skill(id)</code> | <code>string</code> | 打开已有的技能进行局部修改。 |
| <a id="ccbplatformcontent-edit_skill_display"></a><!-- ccb-lua-function:CcbPlatformContent.edit_skill_display --><code>ccb.content.edit_skill_display(id)</code> | <code>string</code> | 打开已有的技能显示进行局部修改。 |
| <a id="ccbplatformcontent-edit_snippet_category"></a><!-- ccb-lua-function:CcbPlatformContent.edit_snippet_category --><code>ccb.content.edit_snippet_category(id)</code> | <code>string</code> | 打开已有的文本片段分类进行局部修改。 |
| <a id="ccbplatformcontent-edit_species"></a><!-- ccb-lua-function:CcbPlatformContent.edit_species --><code>ccb.content.edit_species(id)</code> | <code>string</code> | 打开已有的物种进行局部修改。 |
| <a id="ccbplatformcontent-edit_speech_pool"></a><!-- ccb-lua-function:CcbPlatformContent.edit_speech_pool --><code>ccb.content.edit_speech_pool(id)</code> | <code>string</code> | 打开已有的`speech_pool`进行局部修改。 |
| <a id="ccbplatformcontent-edit_speed_description"></a><!-- ccb-lua-function:CcbPlatformContent.edit_speed_description --><code>ccb.content.edit_speed_description(id)</code> | <code>string</code> | 打开已有的速度说明进行局部修改。 |
| <a id="ccbplatformcontent-edit_spell"></a><!-- ccb-lua-function:CcbPlatformContent.edit_spell --><code>ccb.content.edit_spell(id)</code> | <code>string</code> | 打开已有的法术进行局部修改。 |
| <a id="ccbplatformcontent-edit_start_location"></a><!-- ccb-lua-function:CcbPlatformContent.edit_start_location --><code>ccb.content.edit_start_location(id)</code> | <code>string</code> | 打开已有的开始位置进行局部修改。 |
| <a id="ccbplatformcontent-edit_sub_body_part"></a><!-- ccb-lua-function:CcbPlatformContent.edit_sub_body_part --><code>ccb.content.edit_sub_body_part(id)</code> | <code>string</code> | 打开已有的子身体部件进行局部修改。 |
| <a id="ccbplatformcontent-edit_technique"></a><!-- ccb-lua-function:CcbPlatformContent.edit_technique --><code>ccb.content.edit_technique(id)</code> | <code>string</code> | 打开已有的招式进行局部修改。 |
| <a id="ccbplatformcontent-edit_terrain_transform"></a><!-- ccb-lua-function:CcbPlatformContent.edit_terrain_transform --><code>ccb.content.edit_terrain_transform(id)</code> | <code>string</code> | 打开已有的地形变形进行局部修改。 |
| <a id="ccbplatformcontent-edit_tool_quality"></a><!-- ccb-lua-function:CcbPlatformContent.edit_tool_quality --><code>ccb.content.edit_tool_quality(id)</code> | <code>string</code> | 打开已有的工具工具品质进行局部修改。 |
| <a id="ccbplatformcontent-edit_vehicle_group"></a><!-- ccb-lua-function:CcbPlatformContent.edit_vehicle_group --><code>ccb.content.edit_vehicle_group(id)</code> | <code>string</code> | 打开已有的载具分组进行局部修改。 |
| <a id="ccbplatformcontent-edit_vehicle_part_category"></a><!-- ccb-lua-function:CcbPlatformContent.edit_vehicle_part_category --><code>ccb.content.edit_vehicle_part_category(id)</code> | <code>string</code> | 打开已有的载具部件分类进行局部修改。 |
| <a id="ccbplatformcontent-edit_vehicle_part_location"></a><!-- ccb-lua-function:CcbPlatformContent.edit_vehicle_part_location --><code>ccb.content.edit_vehicle_part_location(id)</code> | <code>string</code> | 打开已有的载具部件位置进行局部修改。 |
| <a id="ccbplatformcontent-edit_vehicle_placement"></a><!-- ccb-lua-function:CcbPlatformContent.edit_vehicle_placement --><code>ccb.content.edit_vehicle_placement(id)</code> | <code>string</code> | 打开已有的载具 placement进行局部修改。 |
| <a id="ccbplatformcontent-edit_vehicle_spawn"></a><!-- ccb-lua-function:CcbPlatformContent.edit_vehicle_spawn --><code>ccb.content.edit_vehicle_spawn(id)</code> | <code>string</code> | 打开已有的载具生成进行局部修改。 |
| <a id="ccbplatformcontent-edit_vitamin"></a><!-- ccb-lua-function:CcbPlatformContent.edit_vitamin --><code>ccb.content.edit_vitamin(id)</code> | <code>string</code> | 打开已有的维生素进行局部修改。 |
| <a id="ccbplatformcontent-edit_weakpoint_set"></a><!-- ccb-lua-function:CcbPlatformContent.edit_weakpoint_set --><code>ccb.content.edit_weakpoint_set(id)</code> | <code>string</code> | 打开已有的弱点设置进行局部修改。 |
| <a id="ccbplatformcontent-edit_weapon_category"></a><!-- ccb-lua-function:CcbPlatformContent.edit_weapon_category --><code>ccb.content.edit_weapon_category(id)</code> | <code>string</code> | 打开已有的武器分类进行局部修改。 |
| <a id="ccbplatformcontent-edit_weather_type"></a><!-- ccb-lua-function:CcbPlatformContent.edit_weather_type --><code>ccb.content.edit_weather_type(id)</code> | <code>string</code> | 打开已有的天气类型进行局部修改。 |
| <a id="ccbplatformcontent-edit_widget"></a><!-- ccb-lua-function:CcbPlatformContent.edit_widget --><code>ccb.content.edit_widget(id)</code> | <code>string</code> | 打开已有的界面组件进行局部修改。 |
| <a id="ccbplatformcontent-edit_wound"></a><!-- ccb-lua-function:CcbPlatformContent.edit_wound --><code>ccb.content.edit_wound(id)</code> | <code>string</code> | 打开已有的伤口进行局部修改。 |
| <a id="ccbplatformcontent-edit_wound_fix"></a><!-- ccb-lua-function:CcbPlatformContent.edit_wound_fix --><code>ccb.content.edit_wound_fix(id)</code> | <code>string</code> | 打开已有的伤口 fix进行局部修改。 |
| <a id="ccbplatformcontent-edit_zone_type"></a><!-- ccb-lua-function:CcbPlatformContent.edit_zone_type --><code>ccb.content.edit_zone_type(id)</code> | <code>string</code> | 打开已有的区域类型进行局部修改。 |

#### `upsert_*` 有则改、无则加 (10)

用 `upsert_*` 声明条目：已有同名 ID 就更新，没有就新建一份：

```lua
local ccb = require("ccb")
local cg = ccb.content.upsert_construction_group("my_group")
ccb.content.upsert(cg)
```

| 函数 | 传入配置表 | 说明 |
| --- | --- | --- |
| <a id="ccbplatformcontent-upsert_ammunition_type"></a><!-- ccb-lua-function:CcbPlatformContent.upsert_ammunition_type --><code>ccb.content.upsert_ammunition_type(definition)</code> | [<code>AmmunitionTypeDefinition</code>](#ammunitiontypedefinition) | 更新或新建弹药类型（有则改、无则加）。 |
| <a id="ccbplatformcontent-upsert_construction_group"></a><!-- ccb-lua-function:CcbPlatformContent.upsert_construction_group --><code>ccb.content.upsert_construction_group(definition)</code> | [<code>ConstructionGroupDefinition</code>](#constructiongroupdefinition) | 新增建造分组；如果同名分组已存在则直接更新它，避免多 Mod 冲突。 |
| <a id="ccbplatformcontent-upsert_effect_type"></a><!-- ccb-lua-function:CcbPlatformContent.upsert_effect_type --><code>ccb.content.upsert_effect_type(definition)</code> | [<code>EffectTypeDefinition</code>](#effecttypedefinition) | 更新或新建状态效果类型（有则改、无则加）。 |
| <a id="ccbplatformcontent-upsert_emission"></a><!-- ccb-lua-function:CcbPlatformContent.upsert_emission --><code>ccb.content.upsert_emission(definition)</code> | [<code>EmissionDefinition</code>](#emissiondefinition) | 更新或新建释放物（有则改、无则加）。 |
| <a id="ccbplatformcontent-upsert_enchantment"></a><!-- ccb-lua-function:CcbPlatformContent.upsert_enchantment --><code>ccb.content.upsert_enchantment(definition)</code> | [<code>EnchantmentDefinition</code>](#enchantmentdefinition) | 更新或新建附魔（有则改、无则加）。 |
| <a id="ccbplatformcontent-upsert_item"></a><!-- ccb-lua-function:CcbPlatformContent.upsert_item --><code>ccb.content.upsert_item(definition)</code> | [<code>ItemDefinition</code>](#itemdefinition) | 更新或新建物品（有则改、无则加）。 |
| <a id="ccbplatformcontent-upsert_item_group"></a><!-- ccb-lua-function:CcbPlatformContent.upsert_item_group --><code>ccb.content.upsert_item_group(definition)</code> | [<code>ItemGroupDefinition</code>](#itemgroupdefinition) | 更新或新建物品分组（有则改、无则加）。 |
| <a id="ccbplatformcontent-upsert_json_flag"></a><!-- ccb-lua-function:CcbPlatformContent.upsert_json_flag --><code>ccb.content.upsert_json_flag(definition)</code> | [<code>JsonFlagDefinition</code>](#jsonflagdefinition) | 更新或新建json 标记（有则改、无则加）。 |
| <a id="ccbplatformcontent-upsert_spell"></a><!-- ccb-lua-function:CcbPlatformContent.upsert_spell --><code>ccb.content.upsert_spell(definition)</code> | [<code>SpellDefinition</code>](#spelldefinition) | 更新或新建法术（有则改、无则加）。 |
| <a id="ccbplatformcontent-upsert_uncraft"></a><!-- ccb-lua-function:CcbPlatformContent.upsert_uncraft --><code>ccb.content.upsert_uncraft(definition)</code> | [<code>RecipeDefinition</code>](#recipedefinition) | 新增或覆盖一条拆解配方（适合多个 Mod 协作调整同一件物品的拆解产物）。 |

#### 文字翻译与辅助函数 (22)

<!-- ccb-lua-function:CcbPlatformContent.add -->
#### `ccb.content.add(definition)` {#ccbplatformcontent-add}

把构建器对象（如物品、配方、怪物、建造）提交进当前 Mod 的加载事务；若有任何校验失败会整批回滚。

- **参数**
    - `definition`（<code>PlatformContentDefinition</code>）— 由 `Item`、`Recipe`、`Monster` 等构造出来的构建器对象。
- **返回值**
    - 无返回值（出错时直接抛出清晰错误）。

<!-- ccb-lua-function:CcbPlatformContent.add_nested_mapgen -->
#### `ccb.content.add_nested_mapgen(options)` {#ccbplatformcontent-add_nested_mapgen}

添加nested 地图生成。

- **参数**
    - `options`（[<code>NestedMapgenOptions</code>](class-index.md#nestedmapgenoptions)）— 配置选项表。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbPlatformContent.add_update_mapgen -->
#### `ccb.content.add_update_mapgen(options)` {#ccbplatformcontent-add_update_mapgen}

添加更新地图生成。

- **参数**
    - `options`（[<code>UpdateMapgenOptions</code>](class-index.md#updatemapgenoptions)）— 配置选项表。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbPlatformContent.append_speech_pool -->
#### `ccb.content.append_speech_pool(definition)` {#ccbplatformcontent-append_speech_pool}

调用追加 speech pool。

- **参数**
    - `definition`（[<code>SpeechPoolDefinition</code>](#speechpooldefinition)）— 由 `ccb.content.*` 创建的构建器对象。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbPlatformContent.bind_monster_death -->
#### `ccb.content.bind_monster_death(monster_id, handler_id)` {#ccbplatformcontent-bind_monster_death}

调用bind 怪物死亡。

- **参数**
    - `monster_id`（<code>string</code>）— 怪物 ID。
    - `handler_id`（<code>string</code>）— 通过 `ccb.runtime.handler` 注册的回调名。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbPlatformContent.edit -->
#### `ccb.content.edit(definition)` {#ccbplatformcontent-edit}

调用修改。

- **参数**
    - `definition`（<code>PlatformContentDefinition</code>）— 由 `ccb.content.*` 创建的构建器对象。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbPlatformContent.extend_item_group -->
#### `ccb.content.extend_item_group(definition)` {#ccbplatformcontent-extend_item_group}

给已有的物品分组追加新内容。

- **参数**
    - `definition`（[<code>ItemGroupDefinition</code>](#itemgroupdefinition)）— 由 `ccb.content.*` 创建的构建器对象。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbPlatformContent.extend_monster_group -->
#### `ccb.content.extend_monster_group(definition)` {#ccbplatformcontent-extend_monster_group}

给已有的怪物分组追加新内容。

- **参数**
    - `definition`（[<code>MonsterGroupDefinition</code>](#monstergroupdefinition)）— 由 `ccb.content.*` 创建的构建器对象。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbPlatformContent.extend_overmap_special_flags -->
#### `ccb.content.extend_overmap_special_flags(id, flags)` {#ccbplatformcontent-extend_overmap_special_flags}

给已有的大地图特殊标记追加新内容。

- **参数**
    - `id`（<code>string</code>）— 唯一 ID。
    - `flags`（<code>string[]</code>）— 标志名列表。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbPlatformContent.extend_sidebar -->
#### `ccb.content.extend_sidebar(id, children)` {#ccbplatformcontent-extend_sidebar}

给已有的`sidebar`追加新内容。

- **参数**
    - `id`（<code>string</code>）— 唯一 ID。
    - `children`（<code>string[]</code>）— 要追加的子项列表。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbPlatformContent.gendered_line -->
#### `ccb.content.gendered_line(text, participants)` {#ccbplatformcontent-gendered_line}

调用性别化连线。

- **参数**
    - `text`（<code>string</code>）— 要显示或处理的文本。
    - `participants`（<code>StaticDialogueParticipant[]</code>）— 参与对话的角色说明。
- **返回值**
    - 返回 [<code>StaticDialogueGenderedLine</code>](dialogue.md#staticdialoguegenderedline)。

<!-- ccb-lua-function:CcbPlatformContent.is_mod_active -->
#### `ccb.content.is_mod_active(mod_id)` {#ccbplatformcontent-is_mod_active}

检查是否处于Mod 启用状态。

- **参数**
    - `mod_id`（<code>string</code>）— 目标 Mod 的 ID。
- **返回值**
    - 返回布尔值（`true` / `false`）。

<!-- ccb-lua-function:CcbPlatformContent.merge_requirement -->
#### `ccb.content.merge_requirement(definition, alternatives)` {#ccbplatformcontent-merge_requirement}

调用合并材料需求。

- **参数**
    - `definition`（[<code>RequirementDefinition</code>](#requirementdefinition)）— 由 `ccb.content.*` 创建的构建器对象。
    - `alternatives`（[<code>RequirementDefinition</code>](#requirementdefinition)，可选）— 可选的替代材料方案。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbPlatformContent.patch_overmap_terrain -->
#### `ccb.content.patch_overmap_terrain(options)` {#ccbplatformcontent-patch_overmap_terrain}

调用补丁大地图地形。

- **参数**
    - `options`（[<code>OvermapTerrainPatchOptions</code>](class-index.md#overmapterrainpatchoptions)）— 配置选项表。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbPlatformContent.patch_profession -->
#### `ccb.content.patch_profession(id, options)` {#ccbplatformcontent-patch_profession}

调用补丁职业。

- **参数**
    - `id`（<code>string</code>）— 唯一 ID。
    - `options`（[<code>ProfessionPatchOptions</code>](class-index.md#professionpatchoptions)）— 配置选项表。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbPlatformContent.plural_text -->
#### `ccb.content.plural_text(singular, plural, context)` {#ccbplatformcontent-plural_text}

创建带单复数形式的翻译文本（注意：部分 `description` 字段不接受复数文本）。

- **参数**
    - `singular`（<code>string</code>）— 单数形式文本。
    - `plural`（<code>string</code>）— 复数形式文本。
    - `context`（<code>string</code>，可选）— 可选的翻译语境说明。
- **返回值**
    - 返回支持单复数的 `LocalizedText` 对象。
- **常见用法**（创建带单复数的翻译文本）

  ```lua
  local ccb = require("ccb")
  local name = ccb.content.plural_text("water filter", "water filters")
  ```

<!-- ccb-lua-function:CcbPlatformContent.replace -->
#### `ccb.content.replace(definition)` {#ccbplatformcontent-replace}

调用替换。

- **参数**
    - `definition`（<code>PlatformContentDefinition</code>）— 由 `ccb.content.*` 创建的构建器对象。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbPlatformContent.retire_recipe -->
#### `ccb.content.retire_recipe(id, result)` {#ccbplatformcontent-retire_recipe}

调用retire 配方。

- **参数**
    - `id`（<code>string</code>）— 唯一 ID。
    - `result`（<code>string</code>）— 配方产出结果或返回值。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbPlatformContent.set_martial_art_handler -->
#### `ccb.content.set_martial_art_handler(id, phase, handler_id)` {#ccbplatformcontent-set_martial_art_handler}

设置武术艺术回调。

- **参数**
    - `id`（<code>string</code>）— 唯一 ID。
    - `phase`（<code>CcbMartialArtPhase</code>）— 触发阶段名。
    - `handler_id`（<code>string</code>）— 通过 `ccb.runtime.handler` 注册的回调名。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbPlatformContent.text -->
#### `ccb.content.text(text, context)` {#ccbplatformcontent-text}

把一段普通字符串包装成支持多语言翻译的文本对象（`LocalizedText`）。

- **参数**
    - `text`（<code>string</code>）— 默认语言（通常是英文）源文本。
    - `context`（<code>string</code>，可选）— 可选的翻译语境说明，用来区分同词不同义。
- **返回值**
    - 返回不可变的 `LocalizedText` 对象。
- **常见用法**（创建可翻译的单数文本）

  ```lua
  local ccb = require("ccb")
  local label = ccb.content.text("Cleanwater Charm", "item name")
  ```

<!-- ccb-lua-function:CcbPlatformContent.text_without_extraction -->
#### `ccb.content.text_without_extraction(singular, plural, context)` {#ccbplatformcontent-text_without_extraction}

调用文本 without extraction。

- **参数**
    - `singular`（<code>string</code>）— 单数形式的英文原文。
    - `plural`（<code>string</code>，可选）— 复数形式的英文原文。
    - `context`（<code>string</code>，可选）— 翻译上下文标签，用于区分同词不同义。
- **返回值**
    - 返回 [<code>LocalizedText</code>](entrypoint-and-core.md#localizedtext)。

<!-- ccb-lua-function:CcbPlatformContent.upsert -->
#### `ccb.content.upsert(definition)` {#ccbplatformcontent-upsert}

调用更新或新建。

- **参数**
    - `definition`（<code>PlatformContentDefinition</code>）— 由 `ccb.content.*` 创建的构建器对象。
- **返回值**
    - 无返回值（仅执行操作）

### ItemDefinition

<!-- ccb-lua-class:ItemDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:1175</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L1175)

物品链式构建器，可继续设置重量、体积、护甲、口袋、工具品质和使用回调，最后传给 `ccb.content.add(...)`。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (68):**

<!-- ccb-lua-function:ItemDefinition.activate_effects -->
#### `ItemDefinition:activate_effects(options)` {#itemdefinition-activate_effects}

设置激活状态效果属性，并返回构建器本身以便链式调用。

- **参数**
    - `options`（[<code>ItemActivationEffectsOptions</code>](class-index.md#itemactivationeffectsoptions)）— 配置选项表。
- **返回值**
    - 返回 [<code>ItemDefinition</code>](#itemdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:ItemDefinition.adjust_measurements -->
#### `ItemDefinition:adjust_measurements(changes)` {#itemdefinition-adjust_measurements}

设置调整 measurements属性，并返回构建器本身以便链式调用。

- **参数**
    - `changes`（[<code>ItemMeasurementChanges</code>](class-index.md#itemmeasurementchanges)）— 指定变更内容。
- **返回值**
    - 返回 [<code>ItemDefinition</code>](#itemdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:ItemDefinition.adjust_melee_damage -->
#### `ItemDefinition:adjust_melee_damage(changes)` {#itemdefinition-adjust_melee_damage}

设置调整近战伤害属性，并返回构建器本身以便链式调用。

- **参数**
    - `changes`（[<code>ItemMeleeDamageChanges</code>](class-index.md#itemmeleedamagechanges)）— 指定变更内容。
- **返回值**
    - 返回 [<code>ItemDefinition</code>](#itemdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:ItemDefinition.adjust_quality -->
#### `ItemDefinition:adjust_quality(id, level_offset)` {#itemdefinition-adjust_quality}

设置调整工具品质属性，并返回构建器本身以便链式调用。

- **参数**
    - `id`（<code>string</code>）— 唯一 ID。
    - `level_offset`（<code>integer</code>）— 等级偏移的数值。
- **返回值**
    - 返回 [<code>ItemDefinition</code>](#itemdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:ItemDefinition.ammo_pocket -->
#### `ItemDefinition:ammo_pocket(ammo_type, capacity)` {#itemdefinition-ammo_pocket}

设置弹药口袋属性，并返回构建器本身以便链式调用。

- **参数**
    - `ammo_type`（<code>string</code>）— 弹药类型的名称或 ID。
    - `capacity`（<code>integer</code>）— 容量（数值）。
- **返回值**
    - 返回 [<code>ItemDefinition</code>](#itemdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:ItemDefinition.ammunition -->
#### `ItemDefinition:ammunition(options)` {#itemdefinition-ammunition}

设置弹药属性，并返回构建器本身以便链式调用。

- **参数**
    - `options`（[<code>ItemAmmunitionDefinitionOptions</code>](#itemammunitiondefinitionoptions)）— 配置选项表。
- **返回值**
    - 返回 [<code>ItemDefinition</code>](#itemdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:ItemDefinition.armor -->
#### `ItemDefinition:armor(options)` {#itemdefinition-armor}

开启物品的护甲属性并设置保暖、最大穿戴件数等基础参数。

- **参数**
    - `options`（[<code>ArmorDefinitionOptions</code>](#armordefinitionoptions)，可选）— 可选配置表（`warmth` 默认 `0`）；整个表都可以省略。
- **返回值**
    - 返回自身以便链式调用。
- **常见用法**（开启护甲并设置保暖）

  ```lua
  vest:armor { warmth = 10, max_worn = 1 }
  ```

<!-- ccb-lua-function:ItemDefinition.armor_portion -->
#### `ItemDefinition:armor_portion(options)` {#itemdefinition-armor_portion}

为护甲添加一组身体部位的防护参数（会自动开启护甲标记，可多次调用）。

- **参数**
    - `options`（[<code>ArmorPortionDefinitionOptions</code>](#armorportiondefinitionoptions)）— 部位防护表，`covers` 必填；累赘度、覆盖率、厚度和环境防护不填默认 `0`。
- **返回值**
    - 返回自身以便链式调用。
- **常见用法**（配置躯干部位防护参数）

  ```lua
  vest:armor_portion {
      covers = { "torso" },
      encumbrance = 8,
      coverage = 85,
      material_thickness = 2.0,
  }
  ```

<!-- ccb-lua-function:ItemDefinition.assemble_ammo_belt -->
#### `ItemDefinition:assemble_ammo_belt(belt)` {#itemdefinition-assemble_ammo_belt}

设置assemble 弹药 belt属性，并返回构建器本身以便链式调用。

- **参数**
    - `belt`（<code>string</code>）— `belt`的名称或 ID。
- **返回值**
    - 返回 [<code>ItemDefinition</code>](#itemdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:ItemDefinition.book -->
#### `ItemDefinition:book(options)` {#itemdefinition-book}

设置书籍属性，并返回构建器本身以便链式调用。

- **参数**
    - `options`（[<code>BookDefinitionOptions</code>](#bookdefinitionoptions)）— 配置选项表。
- **返回值**
    - 返回 [<code>ItemDefinition</code>](#itemdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:ItemDefinition.capture_creature -->
#### `ItemDefinition:capture_creature(max_size)` {#itemdefinition-capture_creature}

设置capture 生物属性，并返回构建器本身以便链式调用。

- **参数**
    - `max_size`（<code>&#x27;TINY&#x27;|&#x27;SMALL&#x27;|&#x27;MEDIUM&#x27;|&#x27;LARGE&#x27;|&#x27;HUGE&#x27;</code>）— 指定最大大小。
- **返回值**
    - 返回 [<code>ItemDefinition</code>](#itemdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:ItemDefinition.cast_spell -->
#### `ItemDefinition:cast_spell(options)` {#itemdefinition-cast_spell}

设置施放法术属性，并返回构建器本身以便链式调用。

- **参数**
    - `options`（[<code>ItemSpellUseOptions</code>](class-index.md#itemspelluseoptions)）— 配置选项表。
- **返回值**
    - 返回 [<code>ItemDefinition</code>](#itemdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:ItemDefinition.cast_spell_on_expiry -->
#### `ItemDefinition:cast_spell_on_expiry(options)` {#itemdefinition-cast_spell_on_expiry}

设置施放法术在 expiry属性，并返回构建器本身以便链式调用。

- **参数**
    - `options`（[<code>ItemSpellUseOptions</code>](class-index.md#itemspelluseoptions)）— 配置选项表。
- **返回值**
    - 返回 [<code>ItemDefinition</code>](#itemdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:ItemDefinition.clear_flags -->
#### `ItemDefinition:clear_flags()` {#itemdefinition-clear_flags}

设置清除标记属性，并返回构建器本身以便链式调用。

- **参数**
    - 无需传参
- **返回值**
    - 返回 [<code>ItemDefinition</code>](#itemdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:ItemDefinition.clear_melee_damage -->
#### `ItemDefinition:clear_melee_damage()` {#itemdefinition-clear_melee_damage}

设置清除近战伤害属性，并返回构建器本身以便链式调用。

- **参数**
    - 无需传参
- **返回值**
    - 返回 [<code>ItemDefinition</code>](#itemdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:ItemDefinition.clear_mounted_charge -->
#### `ItemDefinition:clear_mounted_charge()` {#itemdefinition-clear_mounted_charge}

设置清除骑乘中充能属性，并返回构建器本身以便链式调用。

- **参数**
    - 无需传参
- **返回值**
    - 返回 [<code>ItemDefinition</code>](#itemdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:ItemDefinition.clear_tick_actions -->
#### `ItemDefinition:clear_tick_actions()` {#itemdefinition-clear_tick_actions}

设置清除结算动作属性，并返回构建器本身以便链式调用。

- **参数**
    - 无需传参
- **返回值**
    - 返回 [<code>ItemDefinition</code>](#itemdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:ItemDefinition.clear_use_actions -->
#### `ItemDefinition:clear_use_actions()` {#itemdefinition-clear_use_actions}

设置清除使用动作属性，并返回构建器本身以便链式调用。

- **参数**
    - 无需传参
- **返回值**
    - 返回 [<code>ItemDefinition</code>](#itemdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:ItemDefinition.comestible -->
#### `ItemDefinition:comestible(options)` {#itemdefinition-comestible}

设置食品属性，并返回构建器本身以便链式调用。

- **参数**
    - `options`（[<code>ComestibleDefinitionOptions</code>](#comestibledefinitionoptions)）— 配置选项表。
- **返回值**
    - 返回 [<code>ItemDefinition</code>](#itemdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:ItemDefinition.conditional_names -->
#### `ItemDefinition:conditional_names(rules)` {#itemdefinition-conditional_names}

设置条件 names属性，并返回构建器本身以便链式调用。

- **参数**
    - `rules`（<code>ItemConditionalName[]</code>）— 规则列表。
- **返回值**
    - 返回 [<code>ItemDefinition</code>](#itemdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:ItemDefinition.container_pocket -->
#### `ItemDefinition:container_pocket(options)` {#itemdefinition-container_pocket}

给物品缝上一个储物口袋（按调用顺序追加）。

- **参数**
    - `options`（[<code>ItemContainerPocketOptions</code>](class-index.md#itemcontainerpocketoptions)）— 口袋配置表，`max_volume_ml` 与 `max_weight_milligrams` 必填；`moves` 默认 `100`。
- **返回值**
    - 返回自身以便链式调用。
- **常见用法**（给物品缝上密封水囊口袋）

  ```lua
  pack:container_pocket {
      description = "密封水囊",
      max_volume_ml = 500,
      max_weight_milligrams = 1000000,
      watertight = true,
      sealed_spoil_multiplier = 0.25,
  }
  ```

<!-- ccb-lua-function:ItemDefinition.deploy_appliance -->
#### `ItemDefinition:deploy_appliance(base_item)` {#itemdefinition-deploy_appliance}

设置`deploy_appliance`属性，并返回构建器本身以便链式调用。

- **参数**
    - `base_item`（<code>string</code>）— 基础物品的名称或 ID。
- **返回值**
    - 返回 [<code>ItemDefinition</code>](#itemdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:ItemDefinition.deploy_furniture -->
#### `ItemDefinition:deploy_furniture(furniture_id)` {#itemdefinition-deploy_furniture}

设置deploy 家具属性，并返回构建器本身以便链式调用。

- **参数**
    - `furniture_id`（<code>string</code>）— 家具 ID。
- **返回值**
    - 返回 [<code>ItemDefinition</code>](#itemdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:ItemDefinition.deploy_monster -->
#### `ItemDefinition:deploy_monster(options)` {#itemdefinition-deploy_monster}

设置deploy 怪物属性，并返回构建器本身以便链式调用。

- **参数**
    - `options`（[<code>ItemMonsterDeploymentOptions</code>](class-index.md#itemmonsterdeploymentoptions)）— 配置选项表。
- **返回值**
    - 返回 [<code>ItemDefinition</code>](#itemdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:ItemDefinition.fault -->
#### `ItemDefinition:fault(id, weight)` {#itemdefinition-fault}

设置故障属性，并返回构建器本身以便链式调用。

- **参数**
    - `id`（<code>string</code>）— 唯一 ID。
    - `weight`（<code>integer</code>）— 重量（数值）。
- **返回值**
    - 返回 [<code>ItemDefinition</code>](#itemdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:ItemDefinition.fault_group -->
#### `ItemDefinition:fault_group(id, options)` {#itemdefinition-fault_group}

设置故障分组属性，并返回构建器本身以便链式调用。

- **参数**
    - `id`（<code>string</code>）— 唯一 ID。
    - `options`（[<code>ItemFaultGroupOptions</code>](class-index.md#itemfaultgroupoptions)）— 配置选项表。
- **返回值**
    - 返回 [<code>ItemDefinition</code>](#itemdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:ItemDefinition.file_storage_pocket -->
#### `ItemDefinition:file_storage_pocket(options)` {#itemdefinition-file_storage_pocket}

给物品添加一个电子存储口袋。

- **参数**
    - `options`（[<code>ItemFileStoragePocketOptions</code>](class-index.md#itemfilestoragepocketoptions)）— 电子存储表，`memory_kb` 必填且不能为负数。
- **返回值**
    - 返回自身以便链式调用。
- **常见用法**（添加电子存储空间）

  ```lua
  device:file_storage_pocket {
      description = "内置固态芯片",
      max_volume_ml = 50,
      max_weight_milligrams = 100000,
      memory_kb = 4096,
  }
  ```

<!-- ccb-lua-function:ItemDefinition.firestarter -->
#### `ItemDefinition:firestarter(options)` {#itemdefinition-firestarter}

设置`firestarter`属性，并返回构建器本身以便链式调用。

- **参数**
    - `options`（[<code>ItemFirestarterOptions</code>](class-index.md#itemfirestarteroptions)）— 配置选项表。
- **返回值**
    - 返回 [<code>ItemDefinition</code>](#itemdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:ItemDefinition.flag -->
#### `ItemDefinition:flag(id)` {#itemdefinition-flag}

设置标记属性，并返回构建器本身以便链式调用。

- **参数**
    - `id`（<code>string</code>）— 唯一 ID。
- **返回值**
    - 返回 [<code>ItemDefinition</code>](#itemdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:ItemDefinition.heal -->
#### `ItemDefinition:heal(options)` {#itemdefinition-heal}

设置治疗属性，并返回构建器本身以便链式调用。

- **参数**
    - `options`（[<code>ItemHealingOptions</code>](class-index.md#itemhealingoptions)）— 配置选项表。
- **返回值**
    - 返回 [<code>ItemDefinition</code>](#itemdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:ItemDefinition.link_cable -->
#### `ItemDefinition:link_cable(options)` {#itemdefinition-link_cable}

设置`link_cable`属性，并返回构建器本身以便链式调用。

- **参数**
    - `options`（[<code>ItemCableLinkOptions</code>](class-index.md#itemcablelinkoptions)）— 配置选项表。
- **返回值**
    - 返回 [<code>ItemDefinition</code>](#itemdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:ItemDefinition.magazine_ammo -->
#### `ItemDefinition:magazine_ammo(ammo_type, capacity)` {#itemdefinition-magazine_ammo}

设置弹匣弹药属性，并返回构建器本身以便链式调用。

- **参数**
    - `ammo_type`（<code>string</code>）— 弹药类型的名称或 ID。
    - `capacity`（<code>integer</code>）— 容量（数值）。
- **返回值**
    - 返回 [<code>ItemDefinition</code>](#itemdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:ItemDefinition.magazine_capacity -->
#### `ItemDefinition:magazine_capacity(capacity)` {#itemdefinition-magazine_capacity}

设置弹匣容量属性，并返回构建器本身以便链式调用。

- **参数**
    - `capacity`（<code>integer</code>）— 容量（数值）。
- **返回值**
    - 返回 [<code>ItemDefinition</code>](#itemdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:ItemDefinition.magazine_pocket -->
#### `ItemDefinition:magazine_pocket(options)` {#itemdefinition-magazine_pocket}

给物品添加一个弹匣或弹药槽口袋。

- **参数**
    - `options`（[<code>ItemMagazinePocketOptions</code>](class-index.md#itemmagazinepocketoptions)）— 弹匣口袋表，`ammo_capacities` 必填且至少含一种正整数弹药容量。
- **返回值**
    - 返回自身以便链式调用。
- **常见用法**（添加手枪弹匣槽）

  ```lua
  rig:magazine_pocket {
      description = "备用弹匣槽",
      ammo_capacities = { ["9mm"] = 15 },
      rigid = true,
  }
  ```

<!-- ccb-lua-function:ItemDefinition.magazine_well -->
#### `ItemDefinition:magazine_well(options)` {#itemdefinition-magazine_well}

设置弹匣 well属性，并返回构建器本身以便链式调用。

- **参数**
    - `options`（[<code>MagazineWellDefinitionOptions</code>](#magazinewelldefinitionoptions)）— 配置选项表。
- **返回值**
    - 返回 [<code>ItemDefinition</code>](#itemdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:ItemDefinition.martial_arts_manual -->
#### `ItemDefinition:martial_arts_manual()` {#itemdefinition-martial_arts_manual}

设置武术流派 manual属性，并返回构建器本身以便链式调用。

- **参数**
    - 无需传参
- **返回值**
    - 返回 [<code>ItemDefinition</code>](#itemdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:ItemDefinition.mass_grams -->
#### `ItemDefinition:mass_grams(grams)` {#itemdefinition-mass_grams}

设置物品重量（单位：克），必须为非负整数。

- **参数**
    - `grams`（<code>integer</code>）— 重量克数（`>= 0`）。
- **返回值**
    - 返回自身以便链式调用。

<!-- ccb-lua-function:ItemDefinition.mass_milligrams -->
#### `ItemDefinition:mass_milligrams(milligrams)` {#itemdefinition-mass_milligrams}

设置重量毫克属性，并返回构建器本身以便链式调用。

- **参数**
    - `milligrams`（<code>integer</code>）— 毫克的数值。
- **返回值**
    - 返回 [<code>ItemDefinition</code>](#itemdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:ItemDefinition.material -->
#### `ItemDefinition:material(id, portions)` {#itemdefinition-material}

给物品添加一种材质及份数（可多次调用叠加复合材质）。

- **参数**
    - `id`（<code>string</code>）— 材质 ID（如 `"steel"`、`"cotton"`）。
    - `portions`（<code>integer</code>）— 材质份数（正整数）。
- **返回值**
    - 返回自身以便链式调用。

<!-- ccb-lua-function:ItemDefinition.melee_damage -->
#### `ItemDefinition:melee_damage(damage_type, amount)` {#itemdefinition-melee_damage}

设置近战伤害属性，并返回构建器本身以便链式调用。

- **参数**
    - `damage_type`（<code>string</code>）— 伤害类型的名称或 ID。
    - `amount`（<code>number</code>）— 数量或数值。
- **返回值**
    - 返回 [<code>ItemDefinition</code>](#itemdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:ItemDefinition.message_on_use -->
#### `ItemDefinition:message_on_use(options)` {#itemdefinition-message_on_use}

设置消息在使用属性，并返回构建器本身以便链式调用。

- **参数**
    - `options`（[<code>ItemUseMessageOptions</code>](class-index.md#itemusemessageoptions)）— 配置选项表。
- **返回值**
    - 返回 [<code>ItemDefinition</code>](#itemdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:ItemDefinition.mounted_charge -->
#### `ItemDefinition:mounted_charge(options)` {#itemdefinition-mounted_charge}

设置骑乘中充能属性，并返回构建器本身以便链式调用。

- **参数**
    - `options`（[<code>ItemMountedChargeOptions</code>](class-index.md#itemmountedchargeoptions)）— 配置选项表。
- **返回值**
    - 返回 [<code>ItemDefinition</code>](#itemdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:ItemDefinition.music_on_tick -->
#### `ItemDefinition:music_on_tick(options)` {#itemdefinition-music_on_tick}

设置音乐在结算属性，并返回构建器本身以便链式调用。

- **参数**
    - `options`（[<code>ItemTickMusicOptions</code>](class-index.md#itemtickmusicoptions)）— 配置选项表。
- **返回值**
    - 返回 [<code>ItemDefinition</code>](#itemdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:ItemDefinition.native_on_expiry -->
#### `ItemDefinition:native_on_expiry(action)` {#itemdefinition-native_on_expiry}

设置原生在 expiry属性，并返回构建器本身以便链式调用。

- **参数**
    - `action`（<code>string</code>）— 动作的名称或 ID。
- **返回值**
    - 返回 [<code>ItemDefinition</code>](#itemdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:ItemDefinition.native_on_tick -->
#### `ItemDefinition:native_on_tick(action)` {#itemdefinition-native_on_tick}

设置原生在结算属性，并返回构建器本身以便链式调用。

- **参数**
    - `action`（<code>string</code>）— 动作的名称或 ID。
- **返回值**
    - 返回 [<code>ItemDefinition</code>](#itemdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:ItemDefinition.native_use -->
#### `ItemDefinition:native_use(action)` {#itemdefinition-native_use}

设置原生使用属性，并返回构建器本身以便链式调用。

- **参数**
    - `action`（<code>string</code>）— 动作的名称或 ID。
- **返回值**
    - 返回 [<code>ItemDefinition</code>](#itemdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:ItemDefinition.on_consume -->
#### `ItemDefinition:on_consume(handler_id, label)` {#itemdefinition-on_consume}

设置在消耗属性，并返回构建器本身以便链式调用。

- **参数**
    - `handler_id`（<code>string</code>）— 通过 `ccb.runtime.handler` 注册的回调名。
    - `label`（<code>string</code>，可选）— 标签的名称或 ID。
- **返回值**
    - 返回 [<code>ItemDefinition</code>](#itemdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:ItemDefinition.on_tick -->
#### `ItemDefinition:on_tick(handler_id)` {#itemdefinition-on_tick}

设置在结算属性，并返回构建器本身以便链式调用。

- **参数**
    - `handler_id`（<code>string</code>）— 通过 `ccb.runtime.handler` 注册的回调名。
- **返回值**
    - 返回 [<code>ItemDefinition</code>](#itemdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:ItemDefinition.on_use -->
#### `ItemDefinition:on_use(handler_id, label, description, options)` {#itemdefinition-on_use}

绑定玩家使用该物品时执行的 Lua 回调函数。

- **参数**
    - `handler_id`（<code>string</code>）— 已通过 `ccb.runtime.handler` 注册的回调 ID，不能为空字符串。
    - `label`（<code>string|LocalizedText</code>，可选）— 动作菜单里显示的按钮文字；不填时默认直接显示 `handler_id`。
    - `description`（<code>string|LocalizedText</code>，可选）— 可选的动作说明文字。
    - `options`（[<code>ItemUseActionOptions</code>](class-index.md#itemuseactionoptions)，可选）— 可选扩展选项表（例如自定义动作 ID）。
- **返回值**
    - 返回当前 `ItemDefinition` 自身，方便继续链式调用。
- **常见用法**（给物品绑定点击使用回调）

  ```lua
  charm:on_use("use_cleanwater_charm", "听听护身符的声音")
  ```

<!-- ccb-lua-function:ItemDefinition.passive_enchantment -->
#### `ItemDefinition:passive_enchantment(enchantment_id)` {#itemdefinition-passive_enchantment}

设置passive 附魔属性，并返回构建器本身以便链式调用。

- **参数**
    - `enchantment_id`（<code>string</code>）— 附魔 ID。
- **返回值**
    - 返回 [<code>ItemDefinition</code>](#itemdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:ItemDefinition.place_trap -->
#### `ItemDefinition:place_trap(options)` {#itemdefinition-place_trap}

设置地点陷阱属性，并返回构建器本身以便链式调用。

- **参数**
    - `options`（[<code>ItemTrapPlacementOptions</code>](class-index.md#itemtrapplacementoptions)）— 配置选项表。
- **返回值**
    - 返回 [<code>ItemDefinition</code>](#itemdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:ItemDefinition.play_instrument -->
#### `ItemDefinition:play_instrument()` {#itemdefinition-play_instrument}

设置播放 instrument属性，并返回构建器本身以便链式调用。

- **参数**
    - 无需传参
- **返回值**
    - 返回 [<code>ItemDefinition</code>](#itemdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:ItemDefinition.price_cents -->
#### `ItemDefinition:price_cents(cents)` {#itemdefinition-price_cents}

设置物品灾前价格（单位：美分），必须为非负整数。

- **参数**
    - `cents`（<code>integer</code>）— 价格美分数（`>= 0`）。
- **返回值**
    - 返回自身以便链式调用。

<!-- ccb-lua-function:ItemDefinition.price_postapoc_cents -->
#### `ItemDefinition:price_postapoc_cents(cents)` {#itemdefinition-price_postapoc_cents}

设置价格 postapoc cents属性，并返回构建器本身以便链式调用。

- **参数**
    - `cents`（<code>integer</code>）— `cents`的数值。
- **返回值**
    - 返回 [<code>ItemDefinition</code>](#itemdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:ItemDefinition.quality -->
#### `ItemDefinition:quality(id, level, speed)` {#itemdefinition-quality}

给物品赋予工具品质（例如 3 级切割 `"CUT"`）。

- **参数**
    - `id`（<code>string</code>）— 工具品质 ID。
    - `level`（<code>integer</code>）— 品质等级整数。
    - `speed`（<code>number</code>，可选）— 可选的作业速度倍率，不填时默认 `1.0`。
- **返回值**
    - 返回自身以便链式调用。
- **常见用法**（赋予物品 3 级切割工具品质）

  ```lua
  tool:quality("CUT", 3)      -- speed 默认 1.0
  tool:quality("SAW_M", 1, 1.2)
  ```

<!-- ccb-lua-function:ItemDefinition.replace_material -->
#### `ItemDefinition:replace_material(original, replacement)` {#itemdefinition-replace_material}

设置替换材质属性，并返回构建器本身以便链式调用。

- **参数**
    - `original`（<code>string</code>）— `original`的名称或 ID。
    - `replacement`（<code>string</code>）— `replacement`的名称或 ID。
- **返回值**
    - 返回 [<code>ItemDefinition</code>](#itemdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:ItemDefinition.reveal_map -->
#### `ItemDefinition:reveal_map(options)` {#itemdefinition-reveal_map}

设置reveal 地图属性，并返回构建器本身以便链式调用。

- **参数**
    - `options`（[<code>ItemMapRevealOptions</code>](class-index.md#itemmaprevealoptions)）— 配置选项表。
- **返回值**
    - 返回 [<code>ItemDefinition</code>](#itemdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:ItemDefinition.sound_on_tick -->
#### `ItemDefinition:sound_on_tick(options)` {#itemdefinition-sound_on_tick}

设置音效在结算属性，并返回构建器本身以便链式调用。

- **参数**
    - `options`（[<code>ItemTickSoundOptions</code>](class-index.md#itemticksoundoptions)）— 配置选项表。
- **返回值**
    - 返回 [<code>ItemDefinition</code>](#itemdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:ItemDefinition.teach_spells -->
#### `ItemDefinition:teach_spells(spells)` {#itemdefinition-teach_spells}

设置teach 法术属性，并返回构建器本身以便链式调用。

- **参数**
    - `spells`（<code>string[]</code>）— 法术列表。
- **返回值**
    - 返回 [<code>ItemDefinition</code>](#itemdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:ItemDefinition.throw_correction -->
#### `ItemDefinition:throw_correction(options)` {#itemdefinition-throw_correction}

设置投掷 correction属性，并返回构建器本身以便链式调用。

- **参数**
    - `options`（[<code>ItemThrowCorrection</code>](class-index.md#itemthrowcorrection)，可选）— 配置选项表。
- **返回值**
    - 返回 [<code>ItemDefinition</code>](#itemdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:ItemDefinition.throwing_damage -->
#### `ItemDefinition:throwing_damage(entries)` {#itemdefinition-throwing_damage}

设置throwing 伤害属性，并返回构建器本身以便链式调用。

- **参数**
    - `entries`（<code>ItemDamageEntry[]</code>）— 条目列表。
- **返回值**
    - 返回 [<code>ItemDefinition</code>](#itemdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:ItemDefinition.tool -->
#### `ItemDefinition:tool(options)` {#itemdefinition-tool}

设置工具属性，并返回构建器本身以便链式调用。

- **参数**
    - `options`（[<code>ToolDefinitionOptions</code>](#tooldefinitionoptions)，可选）— 配置选项表。
- **返回值**
    - 返回 [<code>ItemDefinition</code>](#itemdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:ItemDefinition.transform_into -->
#### `ItemDefinition:transform_into(result)` {#itemdefinition-transform_into}

设置变形转为属性，并返回构建器本身以便链式调用。

- **参数**
    - `result`（[<code>ItemTransformationOptions</code>](class-index.md#itemtransformationoptions)）— 配方产出结果或返回值。
- **返回值**
    - 返回 [<code>ItemDefinition</code>](#itemdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:ItemDefinition.transform_on_tick -->
#### `ItemDefinition:transform_on_tick(options)` {#itemdefinition-transform_on_tick}

设置变形在结算属性，并返回构建器本身以便链式调用。

- **参数**
    - `options`（[<code>ItemUseTransformationOptions</code>](class-index.md#itemusetransformationoptions)）— 配置选项表。
- **返回值**
    - 返回 [<code>ItemDefinition</code>](#itemdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:ItemDefinition.transform_on_use -->
#### `ItemDefinition:transform_on_use(options)` {#itemdefinition-transform_on_use}

设置变形在使用属性，并返回构建器本身以便链式调用。

- **参数**
    - `options`（[<code>ItemUseTransformationOptions</code>](class-index.md#itemusetransformationoptions)）— 配置选项表。
- **返回值**
    - 返回 [<code>ItemDefinition</code>](#itemdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:ItemDefinition.variants -->
#### `ItemDefinition:variants(variants)` {#itemdefinition-variants}

设置变体属性，并返回构建器本身以便链式调用。

- **参数**
    - `variants`（<code>ItemVariantDefinitionOptions[]</code>）— 变体列表。
- **返回值**
    - 返回 [<code>ItemDefinition</code>](#itemdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:ItemDefinition.vitamin -->
#### `ItemDefinition:vitamin(vitamin_id, amount)` {#itemdefinition-vitamin}

设置维生素属性，并返回构建器本身以便链式调用。

- **参数**
    - `vitamin_id`（<code>string</code>）— 维生素 ID。
    - `amount`（<code>integer</code>）— 数量或数值。
- **返回值**
    - 返回 [<code>ItemDefinition</code>](#itemdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:ItemDefinition.volume_ml -->
#### `ItemDefinition:volume_ml(milliliters)` {#itemdefinition-volume_ml}

设置物品体积（单位：毫升），必须为非负整数。

- **参数**
    - `milliliters`（<code>integer</code>）— `milliliters`的数值。
- **返回值**
    - 返回自身以便链式调用。

### RecipeDefinition

<!-- ccb-lua-class:RecipeDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:1887</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L1887)

配方链式构建器，用来添加材料、工具、专长、副产物与完成回调，最后传给 `ccb.content.add(...)`。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (24):**

<!-- ccb-lua-function:RecipeDefinition.batch_discount -->
#### `RecipeDefinition:batch_discount(maximum_percent, at_batch)` {#recipedefinition-batch_discount}

设置批量折扣属性，并返回构建器本身以便链式调用。

- **参数**
    - `maximum_percent`（<code>number</code>）— 最大百分比的数值。
    - `at_batch`（<code>integer</code>）— 位置批量（数值）。
- **返回值**
    - 返回 [<code>RecipeDefinition</code>](#recipedefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RecipeDefinition.batch_setup -->
#### `RecipeDefinition:batch_setup(setup_moves, max_batch)` {#recipedefinition-batch_setup}

设置批量初始化属性，并返回构建器本身以便链式调用。

- **参数**
    - `setup_moves`（<code>integer</code>）— 初始化耗时的数值。
    - `max_batch`（<code>integer</code>，可选）— 最大批量（数值）。
- **返回值**
    - 返回 [<code>RecipeDefinition</code>](#recipedefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RecipeDefinition.book -->
#### `RecipeDefinition:book(item_id, skill_level, options)` {#recipedefinition-book}

设置书籍属性，并返回构建器本身以便链式调用。

- **参数**
    - `item_id`（<code>string</code>）— 物品 ID。
    - `skill_level`（<code>integer</code>，可选）— 技能等级的数值。
    - `options`（[<code>RecipeBookOptions</code>](class-index.md#recipebookoptions)，可选）— 配置选项表。
- **返回值**
    - 返回 [<code>RecipeDefinition</code>](#recipedefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RecipeDefinition.byproduct -->
#### `RecipeDefinition:byproduct(item_id, count)` {#recipedefinition-byproduct}

设置副产物属性，并返回构建器本身以便链式调用。

- **参数**
    - `item_id`（<code>string</code>）— 物品 ID。
    - `count`（<code>integer</code>）— 用于决定单复数或循环次数。
- **返回值**
    - 返回 [<code>RecipeDefinition</code>](#recipedefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RecipeDefinition.byproducts_from_group -->
#### `RecipeDefinition:byproducts_from_group(item_group_id)` {#recipedefinition-byproducts_from_group}

设置副产物起始分组属性，并返回构建器本身以便链式调用。

- **参数**
    - `item_group_id`（<code>string</code>）— 物品分组 ID。
- **返回值**
    - 返回 [<code>RecipeDefinition</code>](#recipedefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RecipeDefinition.camp_blueprint -->
#### `RecipeDefinition:camp_blueprint(options)` {#recipedefinition-camp_blueprint}

设置营地蓝图属性，并返回构建器本身以便链式调用。

- **参数**
    - `options`（[<code>CampBlueprintOptions</code>](services-npcs.md#campblueprintoptions)）— 配置选项表。
- **返回值**
    - 返回 [<code>RecipeDefinition</code>](#recipedefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RecipeDefinition.component -->
#### `RecipeDefinition:component(id, count, requirement, recoverable)` {#recipedefinition-component}

给配方添加一项必选材料（若想让玩家“几选一”，用 `:component_any`）。

- **参数**
    - `id`（<code>string</code>）— 材料物品 ID 或材料需求包 ID。
    - `count`（<code>integer</code>）— 所需数量。
    - `requirement`（<code>boolean</code>，可选）— 可选，为 `true` 时表示 `id` 指向 `Requirement` 需求包。
    - `recoverable`（<code>boolean</code>，可选）— 可选，拆解时能否回收此材料，默认 `true`。
- **返回值**
    - 返回自身以便链式调用。

<!-- ccb-lua-function:RecipeDefinition.component_any -->
#### `RecipeDefinition:component_any(choices)` {#recipedefinition-component_any}

给配方添加一组“满足其中任意一项即可”的材料选项（最多 128 项）。

- **参数**
    - `choices`（<code>RecipeComponentAlternative[]</code>）— 选项数组，每项含 `id`、可选 `count`（默认 `1`）与可选 `recoverable`（默认 `true`）。
- **返回值**
    - 返回自身以便链式调用。
- **常见用法**（任选一种金属材料）

  ```lua
  recipe:component_any {
      { id = "scrap", count = 1 },
      { id = "steel_chunk", count = 1 },
  }
  ```

<!-- ccb-lua-function:RecipeDefinition.duration_moves -->
#### `RecipeDefinition:duration_moves(moves)` {#recipedefinition-duration_moves}

设置时长耗时属性，并返回构建器本身以便链式调用。

- **参数**
    - `moves`（<code>integer</code>）— 耗时的数值。
- **返回值**
    - 返回 [<code>RecipeDefinition</code>](#recipedefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RecipeDefinition.learn_automatically -->
#### `RecipeDefinition:learn_automatically(skill_id, level)` {#recipedefinition-learn_automatically}

设置学习 automatically属性，并返回构建器本身以便链式调用。

- **参数**
    - `skill_id`（<code>string</code>）— 技能 ID。
    - `level`（<code>integer</code>）— 等级的数值。
- **返回值**
    - 返回 [<code>RecipeDefinition</code>](#recipedefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RecipeDefinition.learn_by_disassembly -->
#### `RecipeDefinition:learn_by_disassembly(skill_id, level)` {#recipedefinition-learn_by_disassembly}

设置学习按拆解属性，并返回构建器本身以便链式调用。

- **参数**
    - `skill_id`（<code>string</code>）— 技能 ID。
    - `level`（<code>integer</code>）— 等级的数值。
- **返回值**
    - 返回 [<code>RecipeDefinition</code>](#recipedefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RecipeDefinition.on_complete -->
#### `RecipeDefinition:on_complete(handler_id)` {#recipedefinition-on_complete}

设置在完成属性，并返回构建器本身以便链式调用。

- **参数**
    - `handler_id`（<code>string</code>）— 通过 `ccb.runtime.handler` 注册的回调名。
- **返回值**
    - 返回 [<code>RecipeDefinition</code>](#recipedefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RecipeDefinition.proficiency -->
#### `RecipeDefinition:proficiency(proficiency_id, options)` {#recipedefinition-proficiency}

设置专长属性，并返回构建器本身以便链式调用。

- **参数**
    - `proficiency_id`（<code>string</code>）— 专长 ID。
    - `options`（[<code>RecipeProficiencyOptions</code>](class-index.md#recipeproficiencyoptions)，可选）— 配置选项表。
- **返回值**
    - 返回 [<code>RecipeDefinition</code>](#recipedefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RecipeDefinition.quality -->
#### `RecipeDefinition:quality(id, level, count)` {#recipedefinition-quality}

设置工具品质属性，并返回构建器本身以便链式调用。

- **参数**
    - `id`（<code>string</code>）— 唯一 ID。
    - `level`（<code>integer</code>）— 等级的数值。
    - `count`（<code>integer</code>）— 用于决定单复数或循环次数。
- **返回值**
    - 返回 [<code>RecipeDefinition</code>](#recipedefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RecipeDefinition.quality_any -->
#### `RecipeDefinition:quality_any(choices)` {#recipedefinition-quality_any}

设置工具品质任意属性，并返回构建器本身以便链式调用。

- **参数**
    - `choices`（<code>RequirementQualityAlternative[]</code>）— 选项列表。
- **返回值**
    - 返回 [<code>RecipeDefinition</code>](#recipedefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RecipeDefinition.remove_result_flag -->
#### `RecipeDefinition:remove_result_flag(flag_id)` {#recipedefinition-remove_result_flag}

设置移除结果标记属性，并返回构建器本身以便链式调用。

- **参数**
    - `flag_id`（<code>string</code>）— 标记 ID。
- **返回值**
    - 返回 [<code>RecipeDefinition</code>](#recipedefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RecipeDefinition.requirement -->
#### `RecipeDefinition:requirement(requirement_id, multiplier)` {#recipedefinition-requirement}

设置材料需求属性，并返回构建器本身以便链式调用。

- **参数**
    - `requirement_id`（<code>string</code>）— 材料需求 ID。
    - `multiplier`（<code>integer</code>）— 倍率的数值。
- **返回值**
    - 返回 [<code>RecipeDefinition</code>](#recipedefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RecipeDefinition.requires_skill -->
#### `RecipeDefinition:requires_skill(id, level)` {#recipedefinition-requires_skill}

设置需要技能属性，并返回构建器本身以便链式调用。

- **参数**
    - `id`（<code>string</code>）— 唯一 ID。
    - `level`（<code>integer</code>）— 等级的数值。
- **返回值**
    - 返回 [<code>RecipeDefinition</code>](#recipedefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RecipeDefinition.requires_stat -->
#### `RecipeDefinition:requires_stat(name, minimum)` {#recipedefinition-requires_stat}

设置需要属性属性，并返回构建器本身以便链式调用。

- **参数**
    - `name`（<code>&quot;strength&quot;|&quot;dexterity&quot;|&quot;intelligence&quot;|&quot;perception&quot;</code>）— 名称。
    - `minimum`（<code>integer</code>）— 最小的数值。
- **返回值**
    - 返回 [<code>RecipeDefinition</code>](#recipedefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RecipeDefinition.result_charges -->
#### `RecipeDefinition:result_charges(charges)` {#recipedefinition-result_charges}

设置结果充能次数属性，并返回构建器本身以便链式调用。

- **参数**
    - `charges`（<code>integer</code>）— 充能次数（数值）。
- **返回值**
    - 返回 [<code>RecipeDefinition</code>](#recipedefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RecipeDefinition.step -->
#### `RecipeDefinition:step(options)` {#recipedefinition-step}

设置步骤属性，并返回构建器本身以便链式调用。

- **参数**
    - `options`（[<code>RecipeStepOptions</code>](class-index.md#recipestepoptions)）— 配置选项表。
- **返回值**
    - 返回 [<code>RecipeDefinition</code>](#recipedefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RecipeDefinition.tool -->
#### `RecipeDefinition:tool(id, count, requirement)` {#recipedefinition-tool}

设置工具属性，并返回构建器本身以便链式调用。

- **参数**
    - `id`（<code>string</code>）— 唯一 ID。
    - `count`（<code>integer</code>）— 用于决定单复数或循环次数。
    - `requirement`（<code>boolean</code>，可选）— 是否开启材料需求。
- **返回值**
    - 返回 [<code>RecipeDefinition</code>](#recipedefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RecipeDefinition.tool_any -->
#### `RecipeDefinition:tool_any(choices)` {#recipedefinition-tool_any}

给配方添加一组“任选其一”的工具选项（`count` 与 `charges` 不能同时填写）。

- **参数**
    - `choices`（<code>RecipeToolAlternative[]</code>）— 工具选项数组，最多 128 项。
- **返回值**
    - 返回自身以便链式调用。
- **常见用法**（任选一种敲击工具）

  ```lua
  recipe:tool_any {
      { id = "hammer", count = 1 },
      { id = "rock", count = 1 },
  }
  ```

<!-- ccb-lua-function:RecipeDefinition.tool_charges -->
#### `RecipeDefinition:tool_charges(id, charges, requirement)` {#recipedefinition-tool_charges}

设置工具充能次数属性，并返回构建器本身以便链式调用。

- **参数**
    - `id`（<code>string</code>）— 唯一 ID。
    - `charges`（<code>integer</code>）— 充能次数（数值）。
    - `requirement`（<code>boolean</code>，可选）— 是否开启材料需求。
- **返回值**
    - 返回 [<code>RecipeDefinition</code>](#recipedefinition) 构建器，可继续链式设置属性。

### MonsterDefinition

<!-- ccb-lua-class:MonsterDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3180</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3180)

怪物链式构建器，可配置血量、攻击、速度、掉落组、行为树和特殊能力。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name</code> | <code>fun(self:MonsterDefinition, text:string&#124;LocalizedText):MonsterDefinition</code> | 显示名称（或稳定名称）。 |
| <code>plural_name</code> | <code>fun(self:MonsterDefinition, text:string):MonsterDefinition</code> | plural 名称回调函数。 |
| <code>description</code> | <code>fun(self:MonsterDefinition, text:string&#124;LocalizedText):MonsterDefinition</code> | 可读说明文字。 |

**函数与方法 (20):**

<!-- ccb-lua-function:MonsterDefinition.anger_trigger -->
#### `MonsterDefinition:anger_trigger(trigger)` {#monsterdefinition-anger_trigger}

设置愤怒触发属性，并返回构建器本身以便链式调用。

- **参数**
    - `trigger`（<code>&#x27;STALK&#x27;|&#x27;PLAYER_WEAK&#x27;|&#x27;PLAYER_CLOSE&#x27;|&#x27;HOSTILE_SEEN&#x27;|&#x27;HURT&#x27;|&#x27;FIRE&#x27;|&#x27;FRIEND_DIED&#x27;|&#x27;FRIEND_ATTACKED&#x27;|&#x27;SOUND&#x27;|&#x27;PLAYER_NEAR_BABY&#x27;|&#x27;MATING_SEASON&#x27;|&#x27;BRIGHT_LIGHT&#x27;</code>）— 指定触发。
- **返回值**
    - 返回 [<code>MonsterDefinition</code>](#monsterdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:MonsterDefinition.armor -->
#### `MonsterDefinition:armor(damage_type, amount)` {#monsterdefinition-armor}

设置护甲属性，并返回构建器本身以便链式调用。

- **参数**
    - `damage_type`（<code>string</code>）— 伤害类型的名称或 ID。
    - `amount`（<code>number</code>）— 数量或数值。
- **返回值**
    - 返回 [<code>MonsterDefinition</code>](#monsterdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:MonsterDefinition.attack -->
#### `MonsterDefinition:attack(attack_id, cooldown)` {#monsterdefinition-attack}

设置攻击属性，并返回构建器本身以便链式调用。

- **参数**
    - `attack_id`（<code>string</code>）— 攻击 ID。
    - `cooldown`（<code>number</code>，可选）— 冷却的数值。
- **返回值**
    - 返回 [<code>MonsterDefinition</code>](#monsterdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:MonsterDefinition.category -->
#### `MonsterDefinition:category(category)` {#monsterdefinition-category}

设置分类属性，并返回构建器本身以便链式调用。

- **参数**
    - `category`（<code>string</code>）— 分类的名称或 ID。
- **返回值**
    - 返回 [<code>MonsterDefinition</code>](#monsterdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:MonsterDefinition.emission -->
#### `MonsterDefinition:emission(emission_id, interval_turns)` {#monsterdefinition-emission}

设置释放物属性，并返回构建器本身以便链式调用。

- **参数**
    - `emission_id`（<code>string</code>）— 释放物 ID。
    - `interval_turns`（<code>integer</code>）— 间隔回合数（数值）。
- **返回值**
    - 返回 [<code>MonsterDefinition</code>](#monsterdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:MonsterDefinition.fear_trigger -->
#### `MonsterDefinition:fear_trigger(trigger)` {#monsterdefinition-fear_trigger}

设置恐惧触发属性，并返回构建器本身以便链式调用。

- **参数**
    - `trigger`（<code>&#x27;STALK&#x27;|&#x27;PLAYER_WEAK&#x27;|&#x27;PLAYER_CLOSE&#x27;|&#x27;HOSTILE_SEEN&#x27;|&#x27;HURT&#x27;|&#x27;FIRE&#x27;|&#x27;FRIEND_DIED&#x27;|&#x27;FRIEND_ATTACKED&#x27;|&#x27;SOUND&#x27;|&#x27;PLAYER_NEAR_BABY&#x27;|&#x27;MATING_SEASON&#x27;|&#x27;BRIGHT_LIGHT&#x27;</code>）— 指定触发。
- **返回值**
    - 返回 [<code>MonsterDefinition</code>](#monsterdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:MonsterDefinition.flag -->
#### `MonsterDefinition:flag(flag_id)` {#monsterdefinition-flag}

设置标记属性，并返回构建器本身以便链式调用。

- **参数**
    - `flag_id`（<code>string</code>）— 标记 ID。
- **返回值**
    - 返回 [<code>MonsterDefinition</code>](#monsterdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:MonsterDefinition.goal -->
#### `MonsterDefinition:goal(behavior_id)` {#monsterdefinition-goal}

设置目标属性，并返回构建器本身以便链式调用。

- **参数**
    - `behavior_id`（<code>string</code>）— 行为 ID。
- **返回值**
    - 返回 [<code>MonsterDefinition</code>](#monsterdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:MonsterDefinition.ignore_scent -->
#### `MonsterDefinition:ignore_scent(scent_id)` {#monsterdefinition-ignore_scent}

设置ignore 气味属性，并返回构建器本身以便链式调用。

- **参数**
    - `scent_id`（<code>string</code>）— 气味 ID。
- **返回值**
    - 返回 [<code>MonsterDefinition</code>](#monsterdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:MonsterDefinition.material -->
#### `MonsterDefinition:material(material_id, portions)` {#monsterdefinition-material}

设置材质属性，并返回构建器本身以便链式调用。

- **参数**
    - `material_id`（<code>string</code>）— 材质 ID。
    - `portions`（<code>integer</code>，可选）— `portions`的数值。
- **返回值**
    - 返回 [<code>MonsterDefinition</code>](#monsterdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:MonsterDefinition.melee_damage -->
#### `MonsterDefinition:melee_damage(damage_type, amount, armor_penetration)` {#monsterdefinition-melee_damage}

设置近战伤害属性，并返回构建器本身以便链式调用。

- **参数**
    - `damage_type`（<code>string</code>）— 伤害类型的名称或 ID。
    - `amount`（<code>number</code>）— 数量或数值。
    - `armor_penetration`（<code>number</code>，可选）— 护甲 penetration的数值。
- **返回值**
    - 返回 [<code>MonsterDefinition</code>](#monsterdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:MonsterDefinition.on_attack -->
#### `MonsterDefinition:on_attack(handler_id)` {#monsterdefinition-on_attack}

设置在攻击属性，并返回构建器本身以便链式调用。

- **参数**
    - `handler_id`（<code>string</code>）— 通过 `ccb.runtime.handler` 注册的回调名。
- **返回值**
    - 返回 [<code>MonsterDefinition</code>](#monsterdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:MonsterDefinition.on_death -->
#### `MonsterDefinition:on_death(handler_id)` {#monsterdefinition-on_death}

设置在死亡属性，并返回构建器本身以便链式调用。

- **参数**
    - `handler_id`（<code>string</code>）— 通过 `ccb.runtime.handler` 注册的回调名。
- **返回值**
    - 返回 [<code>MonsterDefinition</code>](#monsterdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:MonsterDefinition.placate_trigger -->
#### `MonsterDefinition:placate_trigger(trigger)` {#monsterdefinition-placate_trigger}

设置placate 触发属性，并返回构建器本身以便链式调用。

- **参数**
    - `trigger`（<code>&#x27;STALK&#x27;|&#x27;PLAYER_WEAK&#x27;|&#x27;PLAYER_CLOSE&#x27;|&#x27;HOSTILE_SEEN&#x27;|&#x27;HURT&#x27;|&#x27;FIRE&#x27;|&#x27;FRIEND_DIED&#x27;|&#x27;FRIEND_ATTACKED&#x27;|&#x27;SOUND&#x27;|&#x27;PLAYER_NEAR_BABY&#x27;|&#x27;MATING_SEASON&#x27;|&#x27;BRIGHT_LIGHT&#x27;</code>）— 指定触发。
- **返回值**
    - 返回 [<code>MonsterDefinition</code>](#monsterdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:MonsterDefinition.regeneration_modifier -->
#### `MonsterDefinition:regeneration_modifier(effect_id, amount)` {#monsterdefinition-regeneration_modifier}

设置regeneration 修正值属性，并返回构建器本身以便链式调用。

- **参数**
    - `effect_id`（<code>string</code>）— 状态效果 ID。
    - `amount`（<code>integer</code>）— 数量或数值。
- **返回值**
    - 返回 [<code>MonsterDefinition</code>](#monsterdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:MonsterDefinition.species -->
#### `MonsterDefinition:species(species_id)` {#monsterdefinition-species}

设置物种属性，并返回构建器本身以便链式调用。

- **参数**
    - `species_id`（<code>string</code>）— 物种 ID。
- **返回值**
    - 返回 [<code>MonsterDefinition</code>](#monsterdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:MonsterDefinition.starting_ammo -->
#### `MonsterDefinition:starting_ammo(item_id, amount)` {#monsterdefinition-starting_ammo}

设置starting 弹药属性，并返回构建器本身以便链式调用。

- **参数**
    - `item_id`（<code>string</code>）— 物品 ID。
    - `amount`（<code>integer</code>）— 数量或数值。
- **返回值**
    - 返回 [<code>MonsterDefinition</code>](#monsterdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:MonsterDefinition.track_scent -->
#### `MonsterDefinition:track_scent(scent_id)` {#monsterdefinition-track_scent}

设置track 气味属性，并返回构建器本身以便链式调用。

- **参数**
    - `scent_id`（<code>string</code>）— 气味 ID。
- **返回值**
    - 返回 [<code>MonsterDefinition</code>](#monsterdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:MonsterDefinition.weakpoint_family -->
#### `MonsterDefinition:weakpoint_family(proficiency, options)` {#monsterdefinition-weakpoint_family}

设置弱点 family属性，并返回构建器本身以便链式调用。

- **参数**
    - `proficiency`（<code>string</code>）— 专长的名称或 ID。
    - `options`（[<code>MonsterWeakpointFamilyOptions</code>](class-index.md#monsterweakpointfamilyoptions)，可选）— 配置选项表。
- **返回值**
    - 返回 [<code>MonsterDefinition</code>](#monsterdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:MonsterDefinition.weakpoint_set -->
#### `MonsterDefinition:weakpoint_set(set_id)` {#monsterdefinition-weakpoint_set}

设置弱点设置属性，并返回构建器本身以便链式调用。

- **参数**
    - `set_id`（<code>string</code>）— 设置 ID。
- **返回值**
    - 返回 [<code>MonsterDefinition</code>](#monsterdefinition) 构建器，可继续链式设置属性。

### EffectTypeDefinition

<!-- ccb-lua-class:EffectTypeDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2542</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2542)

状态效果类型构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (23):**

<!-- ccb-lua-function:EffectTypeDefinition.apply_message -->
#### `EffectTypeDefinition:apply_message(text, rating)` {#effecttypedefinition-apply_message}

设置应用消息属性，并返回构建器本身以便链式调用。

- **参数**
    - `text`（<code>string|LocalizedText</code>）— 要显示或处理的文本。
    - `rating`（<code>&#x27;neutral&#x27;|&#x27;good&#x27;|&#x27;bad&#x27;|&#x27;mixed&#x27;</code>）— 指定评分。
- **返回值**
    - 返回 [<code>EffectTypeDefinition</code>](#effecttypedefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:EffectTypeDefinition.blocks_effect -->
#### `EffectTypeDefinition:blocks_effect(id)` {#effecttypedefinition-blocks_effect}

设置blocks 状态效果属性，并返回构建器本身以便链式调用。

- **参数**
    - `id`（<code>string</code>）— 唯一 ID。
- **返回值**
    - 返回 [<code>EffectTypeDefinition</code>](#effecttypedefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:EffectTypeDefinition.blocks_optional_effect -->
#### `EffectTypeDefinition:blocks_optional_effect(id)` {#effecttypedefinition-blocks_optional_effect}

设置blocks 可选状态效果属性，并返回构建器本身以便链式调用。

- **参数**
    - `id`（<code>string</code>）— 唯一 ID。
- **返回值**
    - 返回 [<code>EffectTypeDefinition</code>](#effecttypedefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:EffectTypeDefinition.death_chance -->
#### `EffectTypeDefinition:death_chance(options)` {#effecttypedefinition-death_chance}

设置死亡概率属性，并返回构建器本身以便链式调用。

- **参数**
    - `options`（[<code>EffectDeathChanceOptions</code>](class-index.md#effectdeathchanceoptions)）— 配置选项表。
- **返回值**
    - 返回 [<code>EffectTypeDefinition</code>](#effecttypedefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:EffectTypeDefinition.decay_message -->
#### `EffectTypeDefinition:decay_message(text, rating)` {#effecttypedefinition-decay_message}

设置decay 消息属性，并返回构建器本身以便链式调用。

- **参数**
    - `text`（<code>string|LocalizedText</code>）— 要显示或处理的文本。
    - `rating`（<code>&#x27;neutral&#x27;|&#x27;good&#x27;|&#x27;bad&#x27;|&#x27;mixed&#x27;</code>）— 指定评分。
- **返回值**
    - 返回 [<code>EffectTypeDefinition</code>](#effecttypedefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:EffectTypeDefinition.description -->
#### `EffectTypeDefinition:description(text)` {#effecttypedefinition-description}

设置说明属性，并返回构建器本身以便链式调用。

- **参数**
    - `text`（<code>string|LocalizedText</code>）— 要显示或处理的文本。
- **返回值**
    - 返回 [<code>EffectTypeDefinition</code>](#effecttypedefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:EffectTypeDefinition.enchantment -->
#### `EffectTypeDefinition:enchantment(id)` {#effecttypedefinition-enchantment}

设置附魔属性，并返回构建器本身以便链式调用。

- **参数**
    - `id`（<code>string</code>）— 唯一 ID。
- **返回值**
    - 返回 [<code>EffectTypeDefinition</code>](#effecttypedefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:EffectTypeDefinition.flag -->
#### `EffectTypeDefinition:flag(id)` {#effecttypedefinition-flag}

设置标记属性，并返回构建器本身以便链式调用。

- **参数**
    - `id`（<code>string</code>）— 唯一 ID。
- **返回值**
    - 返回 [<code>EffectTypeDefinition</code>](#effecttypedefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:EffectTypeDefinition.immune_bodypart_flag -->
#### `EffectTypeDefinition:immune_bodypart_flag(id)` {#effecttypedefinition-immune_bodypart_flag}

设置immune 身体部位标记属性，并返回构建器本身以便链式调用。

- **参数**
    - `id`（<code>string</code>）— 唯一 ID。
- **返回值**
    - 返回 [<code>EffectTypeDefinition</code>](#effecttypedefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:EffectTypeDefinition.immune_character_flag -->
#### `EffectTypeDefinition:immune_character_flag(id)` {#effecttypedefinition-immune_character_flag}

设置immune 角色标记属性，并返回构建器本身以便链式调用。

- **参数**
    - `id`（<code>string</code>）— 唯一 ID。
- **返回值**
    - 返回 [<code>EffectTypeDefinition</code>](#effecttypedefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:EffectTypeDefinition.limb_score -->
#### `EffectTypeDefinition:limb_score(score_id, options)` {#effecttypedefinition-limb_score}

设置limb 得分属性，并返回构建器本身以便链式调用。

- **参数**
    - `score_id`（<code>string</code>）— 得分 ID。
    - `options`（[<code>EffectLimbScoreOptions</code>](class-index.md#effectlimbscoreoptions)）— 配置选项表。
- **返回值**
    - 返回 [<code>EffectTypeDefinition</code>](#effecttypedefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:EffectTypeDefinition.miss_message -->
#### `EffectTypeDefinition:miss_message(text, weight)` {#effecttypedefinition-miss_message}

设置miss 消息属性，并返回构建器本身以便链式调用。

- **参数**
    - `text`（<code>string|LocalizedText</code>）— 要显示或处理的文本。
    - `weight`（<code>integer</code>）— 重量（数值）。
- **返回值**
    - 返回 [<code>EffectTypeDefinition</code>](#effecttypedefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:EffectTypeDefinition.modifier -->
#### `EffectTypeDefinition:modifier(kind, action, options)` {#effecttypedefinition-modifier}

设置修正值属性，并返回构建器本身以便链式调用。

- **参数**
    - `kind`（<code>&#x27;pain&#x27;|&#x27;cough&#x27;|&#x27;hurt&#x27;|&#x27;strength&#x27;|&#x27;dexterity&#x27;|&#x27;perception&#x27;|&#x27;intelligence&#x27;|&#x27;speed&#x27;|&#x27;health&#x27;|&#x27;health_modifier&#x27;|&#x27;sleepiness&#x27;|&#x27;painkiller&#x27;|&#x27;radiation&#x27;|&#x27;vomiting&#x27;|&#x27;healing&#x27;|&#x27;healing_head&#x27;|&#x27;healing_torso&#x27;|&#x27;dodge&#x27;|&#x27;hit&#x27;|&#x27;bash&#x27;|&#x27;cut&#x27;|&#x27;stamina&#x27;|&#x27;stimulant&#x27;|&#x27;perspiration&#x27;|&#x27;hunger&#x27;|&#x27;thirst&#x27;|&#x27;focus&#x27;|&#x27;sensitivity&#x27;|&#x27;blood_pressure&#x27;|&#x27;heart_rate&#x27;|&#x27;respiratory_rate&#x27;|&#x27;sleep&#x27;|&#x27;size&#x27;</code>）— 指定类型。
    - `action`（<code>&#x27;amount&#x27;|&#x27;minimum&#x27;|&#x27;maximum&#x27;|&#x27;minimum_value&#x27;|&#x27;maximum_value&#x27;|&#x27;chance_numerator&#x27;|&#x27;chance_denominator&#x27;|&#x27;tick&#x27;</code>）— 指定动作。
    - `options`（[<code>EffectModifierOptions</code>](class-index.md#effectmodifieroptions)）— 配置选项表。
- **返回值**
    - 返回 [<code>EffectTypeDefinition</code>](#effecttypedefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:EffectTypeDefinition.monster_death_chance -->
#### `EffectTypeDefinition:monster_death_chance(numerator, denominator)` {#effecttypedefinition-monster_death_chance}

设置怪物死亡概率属性，并返回构建器本身以便链式调用。

- **参数**
    - `numerator`（<code>integer</code>）— 分子的数值。
    - `denominator`（<code>integer</code>）— 分母的数值。
- **返回值**
    - 返回 [<code>EffectTypeDefinition</code>](#effecttypedefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:EffectTypeDefinition.name -->
#### `EffectTypeDefinition:name(text)` {#effecttypedefinition-name}

设置名称属性，并返回构建器本身以便链式调用。

- **参数**
    - `text`（<code>string|LocalizedText</code>）— 要显示或处理的文本。
- **返回值**
    - 返回 [<code>EffectTypeDefinition</code>](#effecttypedefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:EffectTypeDefinition.on_hit_effect_duration -->
#### `EffectTypeDefinition:on_hit_effect_duration(effect_id, multiplier, same_body_part)` {#effecttypedefinition-on_hit_effect_duration}

设置在命中状态效果时长属性，并返回构建器本身以便链式调用。

- **参数**
    - `effect_id`（<code>string</code>）— 状态效果 ID。
    - `multiplier`（<code>number</code>）— 倍率的数值。
    - `same_body_part`（<code>boolean</code>，可选）— 是否开启same 身体部件。
- **返回值**
    - 返回 [<code>EffectTypeDefinition</code>](#effecttypedefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:EffectTypeDefinition.reduced_description -->
#### `EffectTypeDefinition:reduced_description(text)` {#effecttypedefinition-reduced_description}

设置reduced 说明属性，并返回构建器本身以便链式调用。

- **参数**
    - `text`（<code>string|LocalizedText</code>）— 要显示或处理的文本。
- **返回值**
    - 返回 [<code>EffectTypeDefinition</code>](#effecttypedefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:EffectTypeDefinition.removes_effect -->
#### `EffectTypeDefinition:removes_effect(id)` {#effecttypedefinition-removes_effect}

设置removes 状态效果属性，并返回构建器本身以便链式调用。

- **参数**
    - `id`（<code>string</code>）— 唯一 ID。
- **返回值**
    - 返回 [<code>EffectTypeDefinition</code>](#effecttypedefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:EffectTypeDefinition.removes_optional_effect -->
#### `EffectTypeDefinition:removes_optional_effect(id)` {#effecttypedefinition-removes_optional_effect}

设置removes 可选状态效果属性，并返回构建器本身以便链式调用。

- **参数**
    - `id`（<code>string</code>）— 唯一 ID。
- **返回值**
    - 返回 [<code>EffectTypeDefinition</code>](#effecttypedefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:EffectTypeDefinition.resist_effect -->
#### `EffectTypeDefinition:resist_effect(id)` {#effecttypedefinition-resist_effect}

设置resist 状态效果属性，并返回构建器本身以便链式调用。

- **参数**
    - `id`（<code>string</code>）— 唯一 ID。
- **返回值**
    - 返回 [<code>EffectTypeDefinition</code>](#effecttypedefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:EffectTypeDefinition.resist_optional_effect -->
#### `EffectTypeDefinition:resist_optional_effect(id)` {#effecttypedefinition-resist_optional_effect}

设置resist 可选状态效果属性，并返回构建器本身以便链式调用。

- **参数**
    - `id`（<code>string</code>）— 唯一 ID。
- **返回值**
    - 返回 [<code>EffectTypeDefinition</code>](#effecttypedefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:EffectTypeDefinition.resist_trait -->
#### `EffectTypeDefinition:resist_trait(id)` {#effecttypedefinition-resist_trait}

设置resist 特性属性，并返回构建器本身以便链式调用。

- **参数**
    - `id`（<code>string</code>）— 唯一 ID。
- **返回值**
    - 返回 [<code>EffectTypeDefinition</code>](#effecttypedefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:EffectTypeDefinition.vitamin -->
#### `EffectTypeDefinition:vitamin(vitamin_id, options)` {#effecttypedefinition-vitamin}

设置维生素属性，并返回构建器本身以便链式调用。

- **参数**
    - `vitamin_id`（<code>string</code>）— 维生素 ID。
    - `options`（[<code>EffectVitaminOptions</code>](class-index.md#effectvitaminoptions)）— 配置选项表。
- **返回值**
    - 返回 [<code>EffectTypeDefinition</code>](#effecttypedefinition) 构建器，可继续链式设置属性。

### SpellDefinition

<!-- ccb-lua-class:SpellDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7064</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7064)

法术构建器，可继续链式设置属性。

**字段 (17):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>bodypart</code> | <code>any</code> | 对应身体部位的配置项。 |
| <code>caster_when</code> | <code>fun(self:SpellDefinition, handler:string, failure_message:string&#124;LocalizedText):SpellDefinition</code> | caster 条件回调函数。 |
| <code>dynamic_stat</code> | <code>any</code> | 对应动态属性的配置项。 |
| <code>extra_spell</code> | <code>fun(self:SpellDefinition, options:CcbFakeSpellOptions):SpellDefinition</code> | 额外法术回调函数。 |
| <code>flag</code> | <code>any</code> | 对应标记的配置项。 |
| <code>id</code> | <code>any</code> | 唯一标识 ID。 |
| <code>ignore_species</code> | <code>any</code> | 对应ignore 物种的配置项。 |
| <code>learn_spell</code> | <code>any</code> | 对应学习法术的配置项。 |
| <code>lua_effect</code> | <code>any</code> | 对应lua 状态效果的配置项。 |
| <code>lua_impact</code> | <code>fun(self:SpellDefinition, handler:string):SpellDefinition</code> | `lua_impact`回调函数。 |
| <code>progression</code> | <code>fun(self:SpellDefinition, level_handler:string, experience_handler:string):SpellDefinition</code> | 进度回调函数。 |
| <code>stat</code> | <code>any</code> | 对应属性的配置项。 |
| <code>stat_range</code> | <code>any</code> | 对应属性范围的配置项。 |
| <code>target</code> | <code>any</code> | 对应目标的配置项。 |
| <code>target_monster</code> | <code>any</code> | 对应目标怪物的配置项。 |
| <code>target_species</code> | <code>any</code> | 对应目标物种的配置项。 |
| <code>target_when</code> | <code>fun(self:SpellDefinition, handler:string, failure_message:string&#124;LocalizedText):SpellDefinition</code> | 目标条件回调函数。 |

### MutationDefinition

<!-- ccb-lua-class:MutationDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6999</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6999)

突变构建器，可继续链式设置属性。

**字段 (16):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>name</code> | <code>fun(self:MutationDefinition, text:string&#124;LocalizedText):MutationDefinition</code> | 显示名称（或稳定名称）。 |
| <code>description</code> | <code>fun(self:MutationDefinition, text:string&#124;LocalizedText):MutationDefinition</code> | 可读说明文字。 |
| <code>activation_message</code> | <code>fun(self:MutationDefinition, text:string&#124;LocalizedText):MutationDefinition</code> | 激活消息回调函数。 |
| <code>armor</code> | <code>any</code> | 对应护甲的配置项。 |
| <code>attack</code> | <code>fun(self:MutationDefinition, options:CcbMutationAttackOptions):MutationDefinition</code> | 攻击回调函数。 |
| <code>comfort</code> | <code>fun(self:MutationDefinition, options:CcbMutationComfortOptions):MutationDefinition</code> | 舒适度回调函数。 |
| <code>decimal_value</code> | <code>any</code> | 对应decimal 值的配置项。 |
| <code>id</code> | <code>any</code> | 唯一标识 ID。 |
| <code>integer_value</code> | <code>any</code> | 对应integer 值的配置项。 |
| <code>personality</code> | <code>any</code> | 对应`personality`的配置项。 |
| <code>reflex</code> | <code>fun(self:MutationDefinition, options:CcbMutationReflexOptions&#124;CcbMutationReflexCondition[]):MutationDefinition</code> | `reflex`回调函数。 |
| <code>relationship</code> | <code>any</code> | 对应关系的配置项。 |
| <code>transform</code> | <code>fun(self:MutationDefinition, options:CcbMutationTransformOptions):MutationDefinition</code> | 变形回调函数。 |
| <code>variant</code> | <code>fun(self:MutationDefinition, options:CcbMutationVariantOptions):MutationDefinition</code> | 变体回调函数。 |
| <code>vitamin_absorption</code> | <code>any</code> | 对应维生素 absorption的配置项。 |
| <code>wet_protection</code> | <code>any</code> | 对应潮湿 protection的配置项。 |

### BionicDefinition

<!-- ccb-lua-class:BionicDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6872</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6872)

仿生插件构建器，可继续链式设置属性。

**字段 (22):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>activation_spell</code> | <code>fun(self:BionicDefinition, options:CcbFakeSpellOptions):BionicDefinition</code> | 激活法术回调函数。 |
| <code>armor</code> | <code>any</code> | 对应护甲的配置项。 |
| <code>auto_deactivate</code> | <code>any</code> | 对应自动停用的配置项。 |
| <code>available_upgrade</code> | <code>any</code> | 对应可用升级的配置项。 |
| <code>cancel_mutation</code> | <code>any</code> | 对应取消突变的配置项。 |
| <code>conflict_mutation</code> | <code>any</code> | 对应conflict 突变的配置项。 |
| <code>enchantment</code> | <code>any</code> | 对应附魔的配置项。 |
| <code>encumbers</code> | <code>any</code> | 对应`encumbers`的配置项。 |
| <code>environment_protection</code> | <code>any</code> | 对应环境 protection的配置项。 |
| <code>flag</code> | <code>any</code> | 对应标记的配置项。 |
| <code>fuel</code> | <code>any</code> | 对应燃料的配置项。 |
| <code>give_mutation_when_removed</code> | <code>any</code> | 对应给予突变条件已移除的配置项。 |
| <code>id</code> | <code>any</code> | 唯一标识 ID。 |
| <code>include_bionic</code> | <code>any</code> | 对应包含仿生插件的配置项。 |
| <code>installable_weapon_flag</code> | <code>any</code> | 对应installable 武器标记的配置项。 |
| <code>learn_spell</code> | <code>any</code> | 对应学习法术的配置项。 |
| <code>martial_art</code> | <code>any</code> | 对应武术艺术的配置项。 |
| <code>occupies</code> | <code>any</code> | 对应`occupies`的配置项。 |
| <code>passive_item</code> | <code>any</code> | 对应passive 物品的配置项。 |
| <code>proficiency</code> | <code>any</code> | 对应专长的配置项。 |
| <code>replace_bodypart</code> | <code>any</code> | 对应替换身体部位的配置项。 |
| <code>toggled_item</code> | <code>any</code> | 对应toggled 物品的配置项。 |

### VehicleDefinition

<!-- ccb-lua-class:VehicleDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6868</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6868)

载具构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

### ConstructionDefinition

<!-- ccb-lua-class:ConstructionDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4568</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4568)

建造蓝图构建器，可配置耗时（默认 `0`）、体力消耗倍率（默认 `1.0`）、前置地形与材料。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (6):**

<!-- ccb-lua-function:ConstructionDefinition.post_flag -->
#### `ConstructionDefinition:post_flag(flag_id)` {#constructiondefinition-post_flag}

设置后置标记属性，并返回构建器本身以便链式调用。

- **参数**
    - `flag_id`（<code>string</code>）— 标记 ID。
- **返回值**
    - 返回 [<code>ConstructionDefinition</code>](#constructiondefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:ConstructionDefinition.pre_flag -->
#### `ConstructionDefinition:pre_flag(flag_id, force_terrain)` {#constructiondefinition-pre_flag}

设置前置标记属性，并返回构建器本身以便链式调用。

- **参数**
    - `flag_id`（<code>string</code>）— 标记 ID。
    - `force_terrain`（<code>boolean</code>，可选）— 是否开启强制地形。
- **返回值**
    - 返回 [<code>ConstructionDefinition</code>](#constructiondefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:ConstructionDefinition.pre_terrain -->
#### `ConstructionDefinition:pre_terrain(terrain_id)` {#constructiondefinition-pre_terrain}

设置前置地形属性，并返回构建器本身以便链式调用。

- **参数**
    - `terrain_id`（<code>string</code>）— 地形 ID。
- **返回值**
    - 返回 [<code>ConstructionDefinition</code>](#constructiondefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:ConstructionDefinition.precheck -->
#### `ConstructionDefinition:precheck(name)` {#constructiondefinition-precheck}

设置前置检查属性，并返回构建器本身以便链式调用。

- **参数**
    - `name`（<code>string</code>）— 名称。
- **返回值**
    - 返回 [<code>ConstructionDefinition</code>](#constructiondefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:ConstructionDefinition.requires_skill -->
#### `ConstructionDefinition:requires_skill(skill_id, level)` {#constructiondefinition-requires_skill}

设置需要技能属性，并返回构建器本身以便链式调用。

- **参数**
    - `skill_id`（<code>string</code>）— 技能 ID。
    - `level`（<code>integer</code>）— 等级的数值。
- **返回值**
    - 返回 [<code>ConstructionDefinition</code>](#constructiondefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:ConstructionDefinition.using_requirement -->
#### `ConstructionDefinition:using_requirement(requirement_id, multiplier)` {#constructiondefinition-using_requirement}

设置使用材料需求属性，并返回构建器本身以便链式调用。

- **参数**
    - `requirement_id`（<code>string</code>）— 材料需求 ID。
    - `multiplier`（<code>integer</code>）— 倍率的数值。
- **返回值**
    - 返回 [<code>ConstructionDefinition</code>](#constructiondefinition) 构建器，可继续链式设置属性。

### ScriptMapgenContext

<!-- ccb-lua-class:ScriptMapgenContext -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:13528</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13528)

过程式地图生成回调函数收到的画板上下文，可铺地形、摆家具、刷物品和怪物、放置 NPC 与区域。

**函数与方法 (58):**

<!-- ccb-lua-function:ScriptMapgenContext.above -->
#### `ScriptMapgenContext:above()` {#scriptmapgencontext-above}

调用`above`。

- **参数**
    - 无需传参
- **返回值**
    - 返回 [<code>GameId</code>](entrypoint-and-core.md#gameid)。

<!-- ccb-lua-function:ScriptMapgenContext.add_computer_chat_topic -->
#### `ScriptMapgenContext:add_computer_chat_topic(x, y, topic_id)` {#scriptmapgencontext-add_computer_chat_topic}

添加电脑闲聊对话主题。

- **参数**
    - `x`（<code>integer</code>）— 横坐标 X的数值。
    - `y`（<code>integer</code>）— 纵坐标 Y的数值。
    - `topic_id`（<code>string</code>）— 对话主题 ID。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:ScriptMapgenContext.add_computer_failure -->
#### `ScriptMapgenContext:add_computer_failure(x, y, failure)` {#scriptmapgencontext-add_computer_failure}

添加电脑失败。

- **参数**
    - `x`（<code>integer</code>）— 横坐标 X的数值。
    - `y`（<code>integer</code>）— 纵坐标 Y的数值。
    - `failure`（<code>string</code>）— 失败的名称或 ID。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:ScriptMapgenContext.add_computer_option -->
#### `ScriptMapgenContext:add_computer_option(x, y, name, action, security)` {#scriptmapgencontext-add_computer_option}

添加电脑选项。

- **参数**
    - `x`（<code>integer</code>）— 横坐标 X的数值。
    - `y`（<code>integer</code>）— 纵坐标 Y的数值。
    - `name`（<code>string</code>）— 名称。
    - `action`（<code>string</code>）— 动作的名称或 ID。
    - `security`（<code>integer</code>）— `security`的数值。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:ScriptMapgenContext.add_field -->
#### `ScriptMapgenContext:add_field(x, y, field_id, intensity, age_turns)` {#scriptmapgencontext-add_field}

添加场。

- **参数**
    - `x`（<code>integer</code>）— 横坐标 X的数值。
    - `y`（<code>integer</code>）— 纵坐标 Y的数值。
    - `field_id`（<code>string</code>）— 场 ID。
    - `intensity`（<code>integer</code>）— 强度的数值。
    - `age_turns`（<code>integer</code>）— 年龄回合数（数值）。
- **返回值**
    - 返回布尔值（`true` / `false`）。

<!-- ccb-lua-function:ScriptMapgenContext.below -->
#### `ScriptMapgenContext:below()` {#scriptmapgencontext-below}

调用`below`。

- **参数**
    - 无需传参
- **返回值**
    - 返回 [<code>GameId</code>](entrypoint-and-core.md#gameid)。

<!-- ccb-lua-function:ScriptMapgenContext.east -->
#### `ScriptMapgenContext:east()` {#scriptmapgencontext-east}

调用`east`。

- **参数**
    - 无需传参
- **返回值**
    - 返回 [<code>GameId</code>](entrypoint-and-core.md#gameid)。

<!-- ccb-lua-function:ScriptMapgenContext.fill_groundcover -->
#### `ScriptMapgenContext:fill_groundcover()` {#scriptmapgencontext-fill_groundcover}

调用`fill_groundcover`。

- **参数**
    - 无需传参
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:ScriptMapgenContext.furniture_at -->
#### `ScriptMapgenContext:furniture_at(x, y)` {#scriptmapgencontext-furniture_at}

调用家具位置。

- **参数**
    - `x`（<code>integer</code>）— 横坐标 X的数值。
    - `y`（<code>integer</code>）— 纵坐标 Y的数值。
- **返回值**
    - 返回 枚举取值。

<!-- ccb-lua-function:ScriptMapgenContext.get_direction -->
#### `ScriptMapgenContext:get_direction(index)` {#scriptmapgencontext-get_direction}

读取方向。

- **参数**
    - `index`（<code>integer</code>）— 索引的数值。
- **返回值**
    - 返回整数。

<!-- ccb-lua-function:ScriptMapgenContext.get_nesw -->
#### `ScriptMapgenContext:get_nesw(index)` {#scriptmapgencontext-get_nesw}

读取`nesw`。

- **参数**
    - `index`（<code>integer</code>）— 索引的数值。
- **返回值**
    - 返回 [<code>GameId</code>](entrypoint-and-core.md#gameid)。

<!-- ccb-lua-function:ScriptMapgenContext.get_rot_suffix -->
#### `ScriptMapgenContext:get_rot_suffix()` {#scriptmapgencontext-get_rot_suffix}

读取`rot_suffix`。

- **参数**
    - 无需传参
- **返回值**
    - 返回字符串。

<!-- ccb-lua-function:ScriptMapgenContext.get_rotation -->
#### `ScriptMapgenContext:get_rotation()` {#scriptmapgencontext-get_rotation}

读取旋转角度。

- **参数**
    - 无需传参
- **返回值**
    - 返回整数。

<!-- ccb-lua-function:ScriptMapgenContext.id -->
#### `ScriptMapgenContext:id()` {#scriptmapgencontext-id}

调用`id`。

- **参数**
    - 无需传参
- **返回值**
    - 返回 [<code>GameId</code>](entrypoint-and-core.md#gameid)。

<!-- ccb-lua-function:ScriptMapgenContext.make_rubble -->
#### `ScriptMapgenContext:make_rubble(x, y, furniture_id, items, floor_terrain_id, overwrite)` {#scriptmapgencontext-make_rubble}

调用`make_rubble`。

- **参数**
    - `x`（<code>integer</code>）— 横坐标 X的数值。
    - `y`（<code>integer</code>）— 纵坐标 Y的数值。
    - `furniture_id`（<code>string</code>）— 家具 ID。
    - `items`（<code>boolean</code>）— 是否开启物品。
    - `floor_terrain_id`（<code>string</code>）— floor 地形 ID。
    - `overwrite`（<code>boolean</code>）— 是否开启`overwrite`。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:ScriptMapgenContext.neast -->
#### `ScriptMapgenContext:neast()` {#scriptmapgencontext-neast}

调用`neast`。

- **参数**
    - 无需传参
- **返回值**
    - 返回 [<code>GameId</code>](entrypoint-and-core.md#gameid)。

<!-- ccb-lua-function:ScriptMapgenContext.north -->
#### `ScriptMapgenContext:north()` {#scriptmapgencontext-north}

调用`north`。

- **参数**
    - 无需传参
- **返回值**
    - 返回 [<code>GameId</code>](entrypoint-and-core.md#gameid)。

<!-- ccb-lua-function:ScriptMapgenContext.nwest -->
#### `ScriptMapgenContext:nwest()` {#scriptmapgencontext-nwest}

调用`nwest`。

- **参数**
    - 无需传参
- **返回值**
    - 返回 [<code>GameId</code>](entrypoint-and-core.md#gameid)。

<!-- ccb-lua-function:ScriptMapgenContext.operations_remaining -->
#### `ScriptMapgenContext:operations_remaining()` {#scriptmapgencontext-operations_remaining}

调用operations 剩余。

- **参数**
    - 无需传参
- **返回值**
    - 返回整数。

<!-- ccb-lua-function:ScriptMapgenContext.operations_used -->
#### `ScriptMapgenContext:operations_used()` {#scriptmapgencontext-operations_used}

调用operations 已使用。

- **参数**
    - 无需传参
- **返回值**
    - 返回整数。

<!-- ccb-lua-function:ScriptMapgenContext.place_computer -->
#### `ScriptMapgenContext:place_computer(x, y, name, security, access_denied, mission_target)` {#scriptmapgencontext-place_computer}

调用地点电脑。

- **参数**
    - `x`（<code>integer</code>）— 横坐标 X的数值。
    - `y`（<code>integer</code>）— 纵坐标 Y的数值。
    - `name`（<code>string</code>）— 名称。
    - `security`（<code>integer</code>）— `security`的数值。
    - `access_denied`（<code>string</code>）— 访问 denied的名称或 ID。
    - `mission_target`（<code>boolean</code>）— 是否开启任务目标。
- **返回值**
    - 返回布尔值（`true` / `false`）。

<!-- ccb-lua-function:ScriptMapgenContext.place_corpse -->
#### `ScriptMapgenContext:place_corpse(x, y, monster_id, age_days)` {#scriptmapgencontext-place_corpse}

调用地点 corpse。

- **参数**
    - `x`（<code>integer</code>）— 横坐标 X的数值。
    - `y`（<code>integer</code>）— 纵坐标 Y的数值。
    - `monster_id`（<code>string</code>）— 怪物 ID。
    - `age_days`（<code>integer</code>）— 年龄天数（数值）。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:ScriptMapgenContext.place_corpse_from_group -->
#### `ScriptMapgenContext:place_corpse_from_group(x, y, group_id, age_days)` {#scriptmapgencontext-place_corpse_from_group}

调用地点 corpse 起始分组。

- **参数**
    - `x`（<code>integer</code>）— 横坐标 X的数值。
    - `y`（<code>integer</code>）— 纵坐标 Y的数值。
    - `group_id`（<code>string</code>）— 分组 ID。
    - `age_days`（<code>integer</code>）— 年龄天数（数值）。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:ScriptMapgenContext.place_gas_pump -->
#### `ScriptMapgenContext:place_gas_pump(x, y, charges, fuel_id)` {#scriptmapgencontext-place_gas_pump}

调用地点 gas pump。

- **参数**
    - `x`（<code>integer</code>）— 横坐标 X的数值。
    - `y`（<code>integer</code>）— 纵坐标 Y的数值。
    - `charges`（<code>integer</code>）— 充能次数（数值）。
    - `fuel_id`（<code>string</code>）— 燃料 ID。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:ScriptMapgenContext.place_item -->
#### `ScriptMapgenContext:place_item(x, y, item_id, quantity, charges, faction_id)` {#scriptmapgencontext-place_item}

调用地点物品。

- **参数**
    - `x`（<code>integer</code>）— 横坐标 X的数值。
    - `y`（<code>integer</code>）— 纵坐标 Y的数值。
    - `item_id`（<code>string</code>）— 物品 ID。
    - `quantity`（<code>integer</code>）— 数量（数值）。
    - `charges`（<code>integer</code>）— 充能次数（数值）。
    - `faction_id`（<code>string</code>）— 派系 ID。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:ScriptMapgenContext.place_item_group -->
#### `ScriptMapgenContext:place_item_group(x1, y1, x2, y2, group_id, chance, faction_id)` {#scriptmapgencontext-place_item_group}

调用地点物品分组。

- **参数**
    - `x1`（<code>integer</code>）— `x1`的数值。
    - `y1`（<code>integer</code>）— `y1`的数值。
    - `x2`（<code>integer</code>）— `x2`的数值。
    - `y2`（<code>integer</code>）— `y2`的数值。
    - `group_id`（<code>string</code>）— 分组 ID。
    - `chance`（<code>integer</code>）— 概率的数值。
    - `faction_id`（<code>string</code>）— 派系 ID。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:ScriptMapgenContext.place_liquid -->
#### `ScriptMapgenContext:place_liquid(x, y, item_id, charges)` {#scriptmapgencontext-place_liquid}

调用地点 liquid。

- **参数**
    - `x`（<code>integer</code>）— 横坐标 X的数值。
    - `y`（<code>integer</code>）— 纵坐标 Y的数值。
    - `item_id`（<code>string</code>）— 物品 ID。
    - `charges`（<code>integer</code>）— 充能次数（数值）。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:ScriptMapgenContext.place_monster -->
#### `ScriptMapgenContext:place_monster(x, y, monster_id, count, friendly, name, mission_target)` {#scriptmapgencontext-place_monster}

调用地点怪物。

- **参数**
    - `x`（<code>integer</code>）— 横坐标 X的数值。
    - `y`（<code>integer</code>）— 纵坐标 Y的数值。
    - `monster_id`（<code>string</code>）— 怪物 ID。
    - `count`（<code>integer</code>）— 用于决定单复数或循环次数。
    - `friendly`（<code>boolean</code>）— 是否开启友好。
    - `name`（<code>string</code>）— 名称。
    - `mission_target`（<code>boolean</code>）— 是否开启任务目标。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:ScriptMapgenContext.place_monster_group -->
#### `ScriptMapgenContext:place_monster_group(x1, y1, x2, y2, group_id, chance, density, individual, friendly, name, mission_target)` {#scriptmapgencontext-place_monster_group}

调用地点怪物分组。

- **参数**
    - `x1`（<code>integer</code>）— `x1`的数值。
    - `y1`（<code>integer</code>）— `y1`的数值。
    - `x2`（<code>integer</code>）— `x2`的数值。
    - `y2`（<code>integer</code>）— `y2`的数值。
    - `group_id`（<code>string</code>）— 分组 ID。
    - `chance`（<code>integer</code>）— 概率的数值。
    - `density`（<code>number</code>）— `density`的数值。
    - `individual`（<code>boolean</code>）— 是否开启`individual`。
    - `friendly`（<code>boolean</code>）— 是否开启友好。
    - `name`（<code>string</code>）— 名称。
    - `mission_target`（<code>boolean</code>）— 是否开启任务目标。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:ScriptMapgenContext.place_sealed_item -->
#### `ScriptMapgenContext:place_sealed_item(x, y, furniture_id, item_id, quantity, charges, item_group_name, item_group_chance, faction_id)` {#scriptmapgencontext-place_sealed_item}

调用地点密封物品。

- **参数**
    - `x`（<code>integer</code>）— 横坐标 X的数值。
    - `y`（<code>integer</code>）— 纵坐标 Y的数值。
    - `furniture_id`（<code>string</code>）— 家具 ID。
    - `item_id`（<code>string</code>）— 物品 ID。
    - `quantity`（<code>integer</code>）— 数量（数值）。
    - `charges`（<code>integer</code>）— 充能次数（数值）。
    - `item_group_name`（<code>string</code>）— 物品分组名称。
    - `item_group_chance`（<code>integer</code>）— 物品分组概率的数值。
    - `faction_id`（<code>string</code>）— 派系 ID。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:ScriptMapgenContext.place_sign -->
#### `ScriptMapgenContext:place_sign(x, y, text, furniture_id)` {#scriptmapgencontext-place_sign}

调用地点 sign。

- **参数**
    - `x`（<code>integer</code>）— 横坐标 X的数值。
    - `y`（<code>integer</code>）— 纵坐标 Y的数值。
    - `text`（<code>string</code>）— 要显示或处理的文本。
    - `furniture_id`（<code>string</code>）— 家具 ID。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:ScriptMapgenContext.place_toilet -->
#### `ScriptMapgenContext:place_toilet(x, y, charges)` {#scriptmapgencontext-place_toilet}

调用地点 toilet。

- **参数**
    - `x`（<code>integer</code>）— 横坐标 X的数值。
    - `y`（<code>integer</code>）— 纵坐标 Y的数值。
    - `charges`（<code>integer</code>）— 充能次数（数值）。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:ScriptMapgenContext.place_vending_machine -->
#### `ScriptMapgenContext:place_vending_machine(x, y, item_group_id, reinforced, lootable, powered, networked)` {#scriptmapgencontext-place_vending_machine}

调用地点 vending machine。

- **参数**
    - `x`（<code>integer</code>）— 横坐标 X的数值。
    - `y`（<code>integer</code>）— 纵坐标 Y的数值。
    - `item_group_id`（<code>string</code>）— 物品分组 ID。
    - `reinforced`（<code>boolean</code>）— 是否开启`reinforced`。
    - `lootable`（<code>boolean</code>）— 是否开启`lootable`。
    - `powered`（<code>boolean</code>）— 是否开启`powered`。
    - `networked`（<code>boolean</code>）— 是否开启`networked`。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:ScriptMapgenContext.queue_npc -->
#### `ScriptMapgenContext:queue_npc(x, y, template_id, unique_id)` {#scriptmapgencontext-queue_npc}

调用`queue_npc`。

- **参数**
    - `x`（<code>integer</code>）— 横坐标 X的数值。
    - `y`（<code>integer</code>）— 纵坐标 Y的数值。
    - `template_id`（<code>string</code>）— 模板 ID。
    - `unique_id`（<code>string</code>）— 唯一 ID。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:ScriptMapgenContext.queue_point -->
#### `ScriptMapgenContext:queue_point(name, x, y)` {#scriptmapgencontext-queue_point}

调用queue 点。

- **参数**
    - `name`（<code>string</code>）— 名称。
    - `x`（<code>integer</code>）— 横坐标 X的数值。
    - `y`（<code>integer</code>）— 纵坐标 Y的数值。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:ScriptMapgenContext.queue_zone -->
#### `ScriptMapgenContext:queue_zone(x1, y1, x2, y2, zone_type, faction, name, filter)` {#scriptmapgencontext-queue_zone}

调用queue 区域。

- **参数**
    - `x1`（<code>integer</code>）— `x1`的数值。
    - `y1`（<code>integer</code>）— `y1`的数值。
    - `x2`（<code>integer</code>）— `x2`的数值。
    - `y2`（<code>integer</code>）— `y2`的数值。
    - `zone_type`（<code>string</code>）— 区域类型的名称或 ID。
    - `faction`（<code>string</code>）— 派系 ID。
    - `name`（<code>string</code>）— 名称。
    - `filter`（<code>string</code>）— 筛选的名称或 ID。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:ScriptMapgenContext.random_chance -->
#### `ScriptMapgenContext:random_chance(numerator, denominator)` {#scriptmapgencontext-random_chance}

调用随机概率。

- **参数**
    - `numerator`（<code>integer</code>）— 分子的数值。
    - `denominator`（<code>integer</code>）— 分母的数值。
- **返回值**
    - 返回布尔值（`true` / `false`）。

<!-- ccb-lua-function:ScriptMapgenContext.random_int -->
#### `ScriptMapgenContext:random_int(minimum, maximum)` {#scriptmapgencontext-random_int}

调用随机 int。

- **参数**
    - `minimum`（<code>integer</code>）— 最小的数值。
    - `maximum`（<code>integer</code>）— 最大的数值。
- **返回值**
    - 返回整数。

<!-- ccb-lua-function:ScriptMapgenContext.remove_field -->
#### `ScriptMapgenContext:remove_field(x, y, field_id)` {#scriptmapgencontext-remove_field}

移除或清除场。

- **参数**
    - `x`（<code>integer</code>）— 横坐标 X的数值。
    - `y`（<code>integer</code>）— 纵坐标 Y的数值。
    - `field_id`（<code>string</code>）— 场 ID。
- **返回值**
    - 返回布尔值（`true` / `false`）。

<!-- ccb-lua-function:ScriptMapgenContext.reset -->
#### `ScriptMapgenContext:reset(terrain_id)` {#scriptmapgencontext-reset}

调用重置。

- **参数**
    - `terrain_id`（<code>string</code>）— 地形 ID。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:ScriptMapgenContext.seast -->
#### `ScriptMapgenContext:seast()` {#scriptmapgencontext-seast}

调用`seast`。

- **参数**
    - 无需传参
- **返回值**
    - 返回 [<code>GameId</code>](entrypoint-and-core.md#gameid)。

<!-- ccb-lua-function:ScriptMapgenContext.set_computer_access_handler -->
#### `ScriptMapgenContext:set_computer_access_handler(x, y, handler_id)` {#scriptmapgencontext-set_computer_access_handler}

设置电脑访问回调。

- **参数**
    - `x`（<code>integer</code>）— 横坐标 X的数值。
    - `y`（<code>integer</code>）— 纵坐标 Y的数值。
    - `handler_id`（<code>string</code>）— 通过 `ccb.runtime.handler` 注册的回调名。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:ScriptMapgenContext.set_dir -->
#### `ScriptMapgenContext:set_dir(index, value)` {#scriptmapgencontext-set_dir}

设置方向。

- **参数**
    - `index`（<code>integer</code>）— 索引的数值。
    - `value`（<code>integer</code>）— 要写入的值。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:ScriptMapgenContext.set_furniture -->
#### `ScriptMapgenContext:set_furniture(x, y, id)` {#scriptmapgencontext-set_furniture}

设置家具。

- **参数**
    - `x`（<code>integer</code>）— 横坐标 X的数值。
    - `y`（<code>integer</code>）— 纵坐标 Y的数值。
    - `id`（<code>GameId|nil</code>）— 唯一 ID。
- **返回值**
    - 返回布尔值（`true` / `false`）。

<!-- ccb-lua-function:ScriptMapgenContext.set_furniture_id -->
#### `ScriptMapgenContext:set_furniture_id(x, y, id)` {#scriptmapgencontext-set_furniture_id}

设置家具 ID。

- **参数**
    - `x`（<code>integer</code>）— 横坐标 X的数值。
    - `y`（<code>integer</code>）— 纵坐标 Y的数值。
    - `id`（<code>string</code>）— 唯一 ID。
- **返回值**
    - 返回布尔值（`true` / `false`）。

<!-- ccb-lua-function:ScriptMapgenContext.set_graffiti -->
#### `ScriptMapgenContext:set_graffiti(x, y, text)` {#scriptmapgencontext-set_graffiti}

设置`graffiti`。

- **参数**
    - `x`（<code>integer</code>）— 横坐标 X的数值。
    - `y`（<code>integer</code>）— 纵坐标 Y的数值。
    - `text`（<code>string</code>）— 要显示或处理的文本。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:ScriptMapgenContext.set_item_faction -->
#### `ScriptMapgenContext:set_item_faction(x1, y1, x2, y2, faction)` {#scriptmapgencontext-set_item_faction}

设置物品派系。

- **参数**
    - `x1`（<code>integer</code>）— `x1`的数值。
    - `y1`（<code>integer</code>）— `y1`的数值。
    - `x2`（<code>integer</code>）— `x2`的数值。
    - `y2`（<code>integer</code>）— `y2`的数值。
    - `faction`（<code>string</code>）— 派系 ID。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:ScriptMapgenContext.set_terrain -->
#### `ScriptMapgenContext:set_terrain(x, y, id)` {#scriptmapgencontext-set_terrain}

设置地形。

- **参数**
    - `x`（<code>integer</code>）— 横坐标 X的数值。
    - `y`（<code>integer</code>）— 纵坐标 Y的数值。
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 唯一 ID。
- **返回值**
    - 返回布尔值（`true` / `false`）。

<!-- ccb-lua-function:ScriptMapgenContext.set_terrain_id -->
#### `ScriptMapgenContext:set_terrain_id(x, y, id)` {#scriptmapgencontext-set_terrain_id}

设置地形 ID。

- **参数**
    - `x`（<code>integer</code>）— 横坐标 X的数值。
    - `y`（<code>integer</code>）— 纵坐标 Y的数值。
    - `id`（<code>string</code>）— 唯一 ID。
- **返回值**
    - 返回布尔值（`true` / `false`）。

<!-- ccb-lua-function:ScriptMapgenContext.set_trap -->
#### `ScriptMapgenContext:set_trap(x, y, id)` {#scriptmapgencontext-set_trap}

设置陷阱。

- **参数**
    - `x`（<code>integer</code>）— 横坐标 X的数值。
    - `y`（<code>integer</code>）— 纵坐标 Y的数值。
    - `id`（<code>GameId|nil</code>）— 唯一 ID。
- **返回值**
    - 返回布尔值（`true` / `false`）。

<!-- ccb-lua-function:ScriptMapgenContext.set_trap_id -->
#### `ScriptMapgenContext:set_trap_id(x, y, id)` {#scriptmapgencontext-set_trap_id}

设置陷阱 ID。

- **参数**
    - `x`（<code>integer</code>）— 横坐标 X的数值。
    - `y`（<code>integer</code>）— 纵坐标 Y的数值。
    - `id`（<code>string</code>）— 唯一 ID。
- **返回值**
    - 返回布尔值（`true` / `false`）。

<!-- ccb-lua-function:ScriptMapgenContext.south -->
#### `ScriptMapgenContext:south()` {#scriptmapgencontext-south}

调用`south`。

- **参数**
    - 无需传参
- **返回值**
    - 返回 [<code>GameId</code>](entrypoint-and-core.md#gameid)。

<!-- ccb-lua-function:ScriptMapgenContext.swest -->
#### `ScriptMapgenContext:swest()` {#scriptmapgencontext-swest}

调用`swest`。

- **参数**
    - 无需传参
- **返回值**
    - 返回 [<code>GameId</code>](entrypoint-and-core.md#gameid)。

<!-- ccb-lua-function:ScriptMapgenContext.terrain_at -->
#### `ScriptMapgenContext:terrain_at(x, y)` {#scriptmapgencontext-terrain_at}

调用地形位置。

- **参数**
    - `x`（<code>integer</code>）— 横坐标 X的数值。
    - `y`（<code>integer</code>）— 纵坐标 Y的数值。
- **返回值**
    - 返回 [<code>GameId</code>](entrypoint-and-core.md#gameid)。

<!-- ccb-lua-function:ScriptMapgenContext.trap_at -->
#### `ScriptMapgenContext:trap_at(x, y)` {#scriptmapgencontext-trap_at}

调用陷阱位置。

- **参数**
    - `x`（<code>integer</code>）— 横坐标 X的数值。
    - `y`（<code>integer</code>）— 纵坐标 Y的数值。
- **返回值**
    - 返回 枚举取值。

<!-- ccb-lua-function:ScriptMapgenContext.valid -->
#### `ScriptMapgenContext:valid()` {#scriptmapgencontext-valid}

调用是否有效。

- **参数**
    - 无需传参
- **返回值**
    - 返回布尔值（`true` / `false`）。

<!-- ccb-lua-function:ScriptMapgenContext.west -->
#### `ScriptMapgenContext:west()` {#scriptmapgencontext-west}

调用`west`。

- **参数**
    - 无需传参
- **返回值**
    - 返回 [<code>GameId</code>](entrypoint-and-core.md#gameid)。

<!-- ccb-lua-function:ScriptMapgenContext.zlevel -->
#### `ScriptMapgenContext:zlevel()` {#scriptmapgencontext-zlevel}

调用`zlevel`。

- **参数**
    - 无需传参
- **返回值**
    - 返回整数。

### MapgenPatch

<!-- ccb-lua-class:MapgenPatch -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:13910</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13910)

对现有地图生成方案做局部修改的补丁对象。

**函数与方法 (14):**

<!-- ccb-lua-function:MapgenPatch.clear_items -->
#### `MapgenPatch:clear_items(x1, y1, x2, y2)` {#mapgenpatch-clear_items}

移除或清除物品。

- **参数**
    - `x1`（<code>integer</code>）— `x1`的数值。
    - `y1`（<code>integer</code>）— `y1`的数值。
    - `x2`（<code>integer</code>）— `x2`的数值。
    - `y2`（<code>integer</code>）— `y2`的数值。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:MapgenPatch.erase_before_terrain -->
#### `MapgenPatch:erase_before_terrain()` {#mapgenpatch-erase_before_terrain}

移除或清除之前地形。

- **参数**
    - 无需传参
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:MapgenPatch.furniture -->
#### `MapgenPatch:furniture(x, y, id)` {#mapgenpatch-furniture}

调用家具。

- **参数**
    - `x`（<code>MapgenPatchRange</code>）— 指定横坐标 X。
    - `y`（<code>MapgenPatchRange</code>）— 指定纵坐标 Y。
    - `id`（<code>string|MapgenPatchChoices</code>）— 唯一 ID。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:MapgenPatch.keep_orientation -->
#### `MapgenPatch:keep_orientation()` {#mapgenpatch-keep_orientation}

调用`keep_orientation`。

- **参数**
    - 无需传参
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:MapgenPatch.place_item_group -->
#### `MapgenPatch:place_item_group(group, x, y, options)` {#mapgenpatch-place_item_group}

调用地点物品分组。

- **参数**
    - `group`（<code>string</code>）— 分组的名称或 ID。
    - `x`（<code>MapgenPatchRange</code>）— 指定横坐标 X。
    - `y`（<code>MapgenPatchRange</code>）— 指定纵坐标 Y。
    - `options`（[<code>MapgenPatchItemGroupOptions</code>](class-index.md#mapgenpatchitemgroupoptions)，可选）— 配置选项表。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:MapgenPatch.preserve_tile_contents -->
#### `MapgenPatch:preserve_tile_contents()` {#mapgenpatch-preserve_tile_contents}

调用preserve 方格内容。

- **参数**
    - 无需传参
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:MapgenPatch.remove_npc -->
#### `MapgenPatch:remove_npc(template, unique_id)` {#mapgenpatch-remove_npc}

移除或清除`npc`。

- **参数**
    - `template`（<code>string</code>）— 模板的名称或 ID。
    - `unique_id`（<code>string</code>）— 唯一 ID。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:MapgenPatch.set_faction_owner -->
#### `MapgenPatch:set_faction_owner(faction, x, y)` {#mapgenpatch-set_faction_owner}

设置派系所属方。

- **参数**
    - `faction`（<code>string</code>）— 派系 ID。
    - `x`（<code>MapgenPatchRange</code>）— 指定横坐标 X。
    - `y`（<code>MapgenPatchRange</code>）— 指定纵坐标 Y。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:MapgenPatch.spawn_group -->
#### `MapgenPatch:spawn_group(group, x, y, options)` {#mapgenpatch-spawn_group}

调用生成分组。

- **参数**
    - `group`（<code>string</code>）— 分组的名称或 ID。
    - `x`（<code>MapgenPatchRange</code>）— 指定横坐标 X。
    - `y`（<code>MapgenPatchRange</code>）— 指定纵坐标 Y。
    - `options`（[<code>MapgenPatchMonsterOptions</code>](class-index.md#mapgenpatchmonsteroptions)，可选）— 配置选项表。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:MapgenPatch.spawn_monster -->
#### `MapgenPatch:spawn_monster(monster, x, y, options)` {#mapgenpatch-spawn_monster}

调用生成怪物。

- **参数**
    - `monster`（<code>string</code>）— 目标怪物句柄。
    - `x`（<code>MapgenPatchRange</code>）— 指定横坐标 X。
    - `y`（<code>MapgenPatchRange</code>）— 指定纵坐标 Y。
    - `options`（[<code>MapgenPatchMonsterSpawnOptions</code>](class-index.md#mapgenpatchmonsterspawnoptions)，可选）— 配置选项表。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:MapgenPatch.spawn_npc -->
#### `MapgenPatch:spawn_npc(template, x, y, options)` {#mapgenpatch-spawn_npc}

调用生成 NPC。

- **参数**
    - `template`（<code>string</code>）— 模板的名称或 ID。
    - `x`（<code>MapgenPatchRange</code>）— 指定横坐标 X。
    - `y`（<code>MapgenPatchRange</code>）— 指定纵坐标 Y。
    - `options`（[<code>MapgenPatchNpcOptions</code>](class-index.md#mapgenpatchnpcoptions)，可选）— 配置选项表。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:MapgenPatch.stamp -->
#### `MapgenPatch:stamp(layout, x, y, options)` {#mapgenpatch-stamp}

调用`stamp`。

- **参数**
    - `layout`（[<code>MapgenPatch</code>](#mapgenpatch)）— 指定布局。
    - `x`（<code>MapgenPatchRange</code>）— 指定横坐标 X。
    - `y`（<code>MapgenPatchRange</code>）— 指定纵坐标 Y。
    - `options`（[<code>MapgenPatchStampOptions</code>](class-index.md#mapgenpatchstampoptions)，可选）— 配置选项表。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:MapgenPatch.stamp_named -->
#### `MapgenPatch:stamp_named(id, x, y, z)` {#mapgenpatch-stamp_named}

调用`stamp_named`。

- **参数**
    - `id`（<code>string|MapgenPatchChoices</code>）— 唯一 ID。
    - `x`（<code>MapgenPatchRange</code>）— 指定横坐标 X。
    - `y`（<code>MapgenPatchRange</code>）— 指定纵坐标 Y。
    - `z`（<code>integer</code>，可选）— 楼层 Z的数值。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:MapgenPatch.terrain -->
#### `MapgenPatch:terrain(x, y, id)` {#mapgenpatch-terrain}

调用地形。

- **参数**
    - `x`（<code>MapgenPatchRange</code>）— 指定横坐标 X。
    - `y`（<code>MapgenPatchRange</code>）— 指定纵坐标 Y。
    - `id`（<code>string|MapgenPatchChoices</code>）— 唯一 ID。
- **返回值**
    - 无返回值（仅执行操作）

### AchievementDefinition

<!-- ccb-lua-class:AchievementDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4795</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4795)

成就构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (1):**

<!-- ccb-lua-function:AchievementDefinition.hidden_by -->
#### `AchievementDefinition:hidden_by(achievement_id)` {#achievementdefinition-hidden_by}

设置hidden 按属性，并返回构建器本身以便链式调用。

- **参数**
    - `achievement_id`（<code>string</code>）— 成就 ID。
- **返回值**
    - 返回 [<code>AchievementDefinition</code>](#achievementdefinition) 构建器，可继续链式设置属性。

### AchievementDefinitionOptions

<!-- ccb-lua-class:AchievementDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4789</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4789)

配置成就定义时传入的选项表。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name</code> | <code>string</code> | 显示名称（或稳定名称）。 |
| <code>description?</code> | <code>string</code> | 可读说明文字。 |
| <code>is_conduct?</code> | <code>boolean</code> | 控制是否行为准则。 |

### ActivityTypeDefinition

<!-- ccb-lua-class:ActivityTypeDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4142</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4142)

活动类型构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (3):**

<!-- ccb-lua-function:ActivityTypeDefinition.ignore -->
#### `ActivityTypeDefinition:ignore(distraction)` {#activitytypedefinition-ignore}

设置`ignore`属性，并返回构建器本身以便链式调用。

- **参数**
    - `distraction`（<code>&#x27;noise&#x27;|&#x27;pain&#x27;|&#x27;attacked&#x27;|&#x27;hostile_spotted_far&#x27;|&#x27;hostile_spotted_near&#x27;|&#x27;talked_to&#x27;|&#x27;asthma&#x27;|&#x27;motion_alarm&#x27;|&#x27;weather_change&#x27;|&#x27;portal_storm_popup&#x27;|&#x27;eoc&#x27;|&#x27;dangerous_field&#x27;|&#x27;hunger&#x27;|&#x27;thirst&#x27;|&#x27;temperature&#x27;|&#x27;mutation&#x27;|&#x27;oxygen&#x27;|&#x27;withdrawal&#x27;|&#x27;craft_step_complete&#x27;</code>）— 指定`distraction`。
- **返回值**
    - 返回 [<code>ActivityTypeDefinition</code>](#activitytypedefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:ActivityTypeDefinition.on_finish -->
#### `ActivityTypeDefinition:on_finish(handler_id)` {#activitytypedefinition-on_finish}

设置在完成属性，并返回构建器本身以便链式调用。

- **参数**
    - `handler_id`（<code>string</code>）— 通过 `ccb.runtime.handler` 注册的回调名。
- **返回值**
    - 返回 [<code>ActivityTypeDefinition</code>](#activitytypedefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:ActivityTypeDefinition.on_turn -->
#### `ActivityTypeDefinition:on_turn(handler_id)` {#activitytypedefinition-on_turn}

设置在回合属性，并返回构建器本身以便链式调用。

- **参数**
    - `handler_id`（<code>string</code>）— 通过 `ccb.runtime.handler` 注册的回调名。
- **返回值**
    - 返回 [<code>ActivityTypeDefinition</code>](#activitytypedefinition) 构建器，可继续链式设置属性。

### ActivityTypeDefinitionOptions

<!-- ccb-lua-class:ActivityTypeDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4109</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4109)

配置活动类型定义时传入的选项表。

**字段 (13):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>verb</code> | <code>string&#124;LocalizedText</code> | `verb`（支持多语言翻译）。 |
| <code>rooted?</code> | <code>boolean</code> | 是否开启`rooted`。 |
| <code>interruptable?</code> | <code>boolean</code> | 是否开启`interruptable`。 |
| <code>interruptable_with_keyboard?</code> | <code>boolean</code> | 是否开启interruptable 带 keyboard。 |
| <code>based_on?</code> | <code>&#x27;time&#x27;&#124;&#x27;speed&#x27;&#124;&#x27;neither&#x27;</code> | 对应based 在的配置项。 |
| <code>can_resume?</code> | <code>boolean</code> | 控制是否能 resume。 |
| <code>multi_activity?</code> | <code>boolean</code> | 是否开启multi 活动。 |
| <code>fetch_items_to_zone?</code> | <code>boolean</code> | 是否开启fetch 物品到区域。 |
| <code>refuel_fires?</code> | <code>boolean</code> | 是否开启`refuel_fires`。 |
| <code>auto_needs?</code> | <code>boolean</code> | 是否开启自动生理需求。 |
| <code>mute_npc_completion?</code> | <code>boolean</code> | 是否开启`mute_npc_completion`。 |
| <code>activity_level?</code> | <code>number</code> | 活动等级的数值。 |

### AddictionTypeDefinition

<!-- ccb-lua-class:AddictionTypeDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3818</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3818)

成瘾类型构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (1):**

<!-- ccb-lua-function:AddictionTypeDefinition.tick_policy -->
#### `AddictionTypeDefinition:tick_policy(handler_id)` {#addictiontypedefinition-tick_policy}

设置结算策略属性，并返回构建器本身以便链式调用。

- **参数**
    - `handler_id`（<code>string</code>）— 通过 `ccb.runtime.handler` 注册的回调名。
- **返回值**
    - 返回 [<code>AddictionTypeDefinition</code>](#addictiontypedefinition) 构建器，可继续链式设置属性。

### AddictionTypeDefinitionOptions

<!-- ccb-lua-class:AddictionTypeDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3803</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3803)

配置成瘾类型定义时传入的选项表。

**字段 (7):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name</code> | <code>string</code> | 显示名称（或稳定名称）。 |
| <code>type_name</code> | <code>string</code> | 类型名称。 |
| <code>description</code> | <code>string</code> | 可读说明文字。 |
| <code>craving_morale?</code> | <code>string</code> | craving 士气的名称或 ID。 |
| <code>sated_turns?</code> | <code>integer</code> | sated 回合数（数值）。 |
| <code>satisfying_effects?</code> | <code>string[]</code> | satisfying 状态效果列表。 |

### AmmoEffectDefinition

<!-- ccb-lua-class:AmmoEffectDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3753</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3753)

弹药状态效果构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (12):**

<!-- ccb-lua-function:AmmoEffectDefinition.area_effect -->
#### `AmmoEffectDefinition:area_effect(options)` {#ammoeffectdefinition-area_effect}

设置区域状态效果属性，并返回构建器本身以便链式调用。

- **参数**
    - `options`（[<code>AmmoAreaEffectOptions</code>](class-index.md#ammoareaeffectoptions)）— 配置选项表。
- **返回值**
    - 返回 [<code>AmmoEffectDefinition</code>](#ammoeffectdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:AmmoEffectDefinition.cast_spells_on_miss -->
#### `AmmoEffectDefinition:cast_spells_on_miss(enabled)` {#ammoeffectdefinition-cast_spells_on_miss}

设置施放法术在 miss属性，并返回构建器本身以便链式调用。

- **参数**
    - `enabled`（<code>boolean</code>，可选）— 是否启用。
- **返回值**
    - 返回 [<code>AmmoEffectDefinition</code>](#ammoeffectdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:AmmoEffectDefinition.emp -->
#### `AmmoEffectDefinition:emp()` {#ammoeffectdefinition-emp}

设置`emp`属性，并返回构建器本身以便链式调用。

- **参数**
    - 无需传参
- **返回值**
    - 返回 [<code>AmmoEffectDefinition</code>](#ammoeffectdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:AmmoEffectDefinition.explosion -->
#### `AmmoEffectDefinition:explosion(options)` {#ammoeffectdefinition-explosion}

设置爆炸属性，并返回构建器本身以便链式调用。

- **参数**
    - `options`（[<code>AmmoExplosionOptions</code>](class-index.md#ammoexplosionoptions)）— 配置选项表。
- **返回值**
    - 返回 [<code>AmmoEffectDefinition</code>](#ammoeffectdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:AmmoEffectDefinition.field_burst -->
#### `AmmoEffectDefinition:field_burst(options)` {#ammoeffectdefinition-field_burst}

设置场 burst属性，并返回构建器本身以便链式调用。

- **参数**
    - `options`（[<code>AmmoFieldBurstOptions</code>](class-index.md#ammofieldburstoptions)）— 配置选项表。
- **返回值**
    - 返回 [<code>AmmoEffectDefinition</code>](#ammoeffectdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:AmmoEffectDefinition.flashbang -->
#### `AmmoEffectDefinition:flashbang()` {#ammoeffectdefinition-flashbang}

设置`flashbang`属性，并返回构建器本身以便链式调用。

- **参数**
    - 无需传参
- **返回值**
    - 返回 [<code>AmmoEffectDefinition</code>](#ammoeffectdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:AmmoEffectDefinition.foamcrete -->
#### `AmmoEffectDefinition:foamcrete()` {#ammoeffectdefinition-foamcrete}

设置`foamcrete`属性，并返回构建器本身以便链式调用。

- **参数**
    - 无需传参
- **返回值**
    - 返回 [<code>AmmoEffectDefinition</code>](#ammoeffectdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:AmmoEffectDefinition.impact_policy -->
#### `AmmoEffectDefinition:impact_policy(handler_id)` {#ammoeffectdefinition-impact_policy}

设置impact 策略属性，并返回构建器本身以便链式调用。

- **参数**
    - `handler_id`（<code>string</code>）— 通过 `ccb.runtime.handler` 注册的回调名。
- **返回值**
    - 返回 [<code>AmmoEffectDefinition</code>](#ammoeffectdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:AmmoEffectDefinition.on_hit -->
#### `AmmoEffectDefinition:on_hit(options)` {#ammoeffectdefinition-on_hit}

设置在命中属性，并返回构建器本身以便链式调用。

- **参数**
    - `options`（[<code>AmmoOnHitOptions</code>](class-index.md#ammoonhitoptions)）— 配置选项表。
- **返回值**
    - 返回 [<code>AmmoEffectDefinition</code>](#ammoeffectdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:AmmoEffectDefinition.shrapnel -->
#### `AmmoEffectDefinition:shrapnel(options)` {#ammoeffectdefinition-shrapnel}

设置`shrapnel`属性，并返回构建器本身以便链式调用。

- **参数**
    - `options`（[<code>AmmoShrapnelOptions</code>](class-index.md#ammoshrapneloptions)）— 配置选项表。
- **返回值**
    - 返回 [<code>AmmoEffectDefinition</code>](#ammoeffectdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:AmmoEffectDefinition.spell -->
#### `AmmoEffectDefinition:spell(spell_id, options)` {#ammoeffectdefinition-spell}

设置法术属性，并返回构建器本身以便链式调用。

- **参数**
    - `spell_id`（<code>string</code>）— 法术 ID。
    - `options`（[<code>AmmoSpellOptions</code>](class-index.md#ammospelloptions)，可选）— 配置选项表。
- **返回值**
    - 返回 [<code>AmmoEffectDefinition</code>](#ammoeffectdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:AmmoEffectDefinition.trail -->
#### `AmmoEffectDefinition:trail(options)` {#ammoeffectdefinition-trail}

设置小径属性，并返回构建器本身以便链式调用。

- **参数**
    - `options`（[<code>AmmoTrailOptions</code>](class-index.md#ammotrailoptions)）— 配置选项表。
- **返回值**
    - 返回 [<code>AmmoEffectDefinition</code>](#ammoeffectdefinition) 构建器，可继续链式设置属性。

### AmmoEffectDefinitionOptions

<!-- ccb-lua-class:AmmoEffectDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3691</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3691)

配置弹药状态效果定义时传入的选项表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>trigger_chance?</code> | <code>integer</code> | 触发概率的数值。 |

### AmmunitionTypeDefinition

<!-- ccb-lua-class:AmmunitionTypeDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6384</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6384)

弹药类型构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

### AmmunitionTypeDefinitionOptions

<!-- ccb-lua-class:AmmunitionTypeDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6379</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6379)

配置弹药类型定义时传入的选项表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | 显示名称（或稳定名称）。 |
| <code>default_item?</code> | <code>string</code> | 默认物品的名称或 ID。 |

### AnatomyDefinition

<!-- ccb-lua-class:AnatomyDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3098</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3098)

身体结构构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (1):**

<!-- ccb-lua-function:AnatomyDefinition.part -->
#### `AnatomyDefinition:part(body_part_id)` {#anatomydefinition-part}

设置部件属性，并返回构建器本身以便链式调用。

- **参数**
    - `body_part_id`（<code>string</code>）— 身体部件 ID。
- **返回值**
    - 返回 [<code>AnatomyDefinition</code>](#anatomydefinition) 构建器，可继续链式设置属性。

### AnatomyDefinitionOptions

<!-- ccb-lua-class:AnatomyDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3096</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3096)

配置身体结构定义时传入的选项表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

### ArmorDefinitionOptions

<!-- ccb-lua-class:ArmorDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:1436</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L1436)

配置护甲定义时传入的选项表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>warmth?</code> | <code>integer</code> | 保暖值（数值）。 |
| <code>max_worn?</code> | <code>integer</code> | 最大 worn的数值。 |

### ArmorPortionDefinitionOptions

<!-- ccb-lua-class:ArmorPortionDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:1445</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L1445)

配置护甲部位防护定义时传入的选项表。

**字段 (7):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>covers</code> | <code>string[]</code> | 覆盖部位列表。 |
| <code>sub_parts?</code> | <code>string[]</code> | 子部件列表。 |
| <code>encumbrance?</code> | <code>integer</code> | 累赘度的数值。 |
| <code>coverage?</code> | <code>integer</code> | 覆盖率的数值。 |
| <code>materials?</code> | <code>string[]</code> | 材质列表。 |
| <code>material_thickness?</code> | <code>number</code> | 材质厚度的数值。 |
| <code>environmental_protection?</code> | <code>integer</code> | 环境 protection的数值。 |

### AsciiArtDefinition

<!-- ccb-lua-class:AsciiArtDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3481</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3481)

字符画艺术构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (1):**

<!-- ccb-lua-function:AsciiArtDefinition.line -->
#### `AsciiArtDefinition:line(text)` {#asciiartdefinition-line}

设置连线属性，并返回构建器本身以便链式调用。

- **参数**
    - `text`（<code>string</code>）— 要显示或处理的文本。
- **返回值**
    - 返回 [<code>AsciiArtDefinition</code>](#asciiartdefinition) 构建器，可继续链式设置属性。

### AsciiArtDefinitionOptions

<!-- ccb-lua-class:AsciiArtDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3478</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3478)

配置字符画艺术定义时传入的选项表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

### AttackVectorDefinition

<!-- ccb-lua-class:AttackVectorDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4244</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4244)

攻击向量构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (5):**

<!-- ccb-lua-function:AttackVectorDefinition.contact -->
#### `AttackVectorDefinition:contact(sub_body_part_id)` {#attackvectordefinition-contact}

设置接触属性，并返回构建器本身以便链式调用。

- **参数**
    - `sub_body_part_id`（<code>string</code>）— 子身体部件 ID。
- **返回值**
    - 返回 [<code>AttackVectorDefinition</code>](#attackvectordefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:AttackVectorDefinition.forbids_flag -->
#### `AttackVectorDefinition:forbids_flag(flag_id)` {#attackvectordefinition-forbids_flag}

设置forbids 标记属性，并返回构建器本身以便链式调用。

- **参数**
    - `flag_id`（<code>string</code>）— 标记 ID。
- **返回值**
    - 返回 [<code>AttackVectorDefinition</code>](#attackvectordefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:AttackVectorDefinition.limb -->
#### `AttackVectorDefinition:limb(body_part_id)` {#attackvectordefinition-limb}

设置`limb`属性，并返回构建器本身以便链式调用。

- **参数**
    - `body_part_id`（<code>string</code>）— 身体部件 ID。
- **返回值**
    - 返回 [<code>AttackVectorDefinition</code>](#attackvectordefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:AttackVectorDefinition.requires_flag -->
#### `AttackVectorDefinition:requires_flag(flag_id)` {#attackvectordefinition-requires_flag}

设置需要标记属性，并返回构建器本身以便链式调用。

- **参数**
    - `flag_id`（<code>string</code>）— 标记 ID。
- **返回值**
    - 返回 [<code>AttackVectorDefinition</code>](#attackvectordefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:AttackVectorDefinition.requires_limb -->
#### `AttackVectorDefinition:requires_limb(kind, count)` {#attackvectordefinition-requires_limb}

设置需要 limb属性，并返回构建器本身以便链式调用。

- **参数**
    - `kind`（<code>&#x27;head&#x27;|&#x27;torso&#x27;|&#x27;sensor&#x27;|&#x27;mouth&#x27;|&#x27;arm&#x27;|&#x27;hand&#x27;|&#x27;leg&#x27;|&#x27;foot&#x27;|&#x27;wing&#x27;|&#x27;tail&#x27;|&#x27;other&#x27;</code>）— 指定类型。
    - `count`（<code>integer</code>）— 用于决定单复数或循环次数。
- **返回值**
    - 返回 [<code>AttackVectorDefinition</code>](#attackvectordefinition) 构建器，可继续链式设置属性。

### AttackVectorDefinitionOptions

<!-- ccb-lua-class:AttackVectorDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4236</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4236)

配置攻击向量定义时传入的选项表。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>weapon?</code> | <code>boolean</code> | 是否开启武器。 |
| <code>strict_limbs?</code> | <code>boolean</code> | 是否开启严格模式 limbs。 |
| <code>armor_bonus?</code> | <code>boolean</code> | 是否开启护甲加成。 |
| <code>encumbrance_limit?</code> | <code>integer</code> | 累赘度上限（数值）。 |
| <code>health_percent_limit?</code> | <code>integer</code> | 健康百分比上限（数值）。 |

### BashDamageProfileDefinition

<!-- ccb-lua-class:BashDamageProfileDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3509</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3509)

钝击伤害配置档案构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (1):**

<!-- ccb-lua-function:BashDamageProfileDefinition.factor -->
#### `BashDamageProfileDefinition:factor(damage_type_id, multiplier)` {#bashdamageprofiledefinition-factor}

设置系数属性，并返回构建器本身以便链式调用。

- **参数**
    - `damage_type_id`（<code>string</code>）— 伤害类型 ID。
    - `multiplier`（<code>number</code>）— 倍率的数值。
- **返回值**
    - 返回 [<code>BashDamageProfileDefinition</code>](#bashdamageprofiledefinition) 构建器，可继续链式设置属性。

### BashDamageProfileDefinitionOptions

<!-- ccb-lua-class:BashDamageProfileDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3506</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3506)

配置钝击伤害配置档案定义时传入的选项表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

### BehaviorDefinition

<!-- ccb-lua-class:BehaviorDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2425</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2425)

行为构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (5):**

<!-- ccb-lua-function:BehaviorDefinition.child -->
#### `BehaviorDefinition:child(behavior_id)` {#behaviordefinition-child}

设置`child`属性，并返回构建器本身以便链式调用。

- **参数**
    - `behavior_id`（<code>string</code>）— 行为 ID。
- **返回值**
    - 返回 [<code>BehaviorDefinition</code>](#behaviordefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:BehaviorDefinition.score -->
#### `BehaviorDefinition:score(handler_id, argument)` {#behaviordefinition-score}

设置得分属性，并返回构建器本身以便链式调用。

- **参数**
    - `handler_id`（<code>string</code>）— 通过 `ccb.runtime.handler` 注册的回调名。
    - `argument`（<code>string</code>，可选）— 参数的名称或 ID。
- **返回值**
    - 返回 [<code>BehaviorDefinition</code>](#behaviordefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:BehaviorDefinition.score_native -->
#### `BehaviorDefinition:score_native(predicate_id, argument)` {#behaviordefinition-score_native}

设置得分原生属性，并返回构建器本身以便链式调用。

- **参数**
    - `predicate_id`（<code>string</code>）— 条件 ID。
    - `argument`（<code>string</code>，可选）— 参数的名称或 ID。
- **返回值**
    - 返回 [<code>BehaviorDefinition</code>](#behaviordefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:BehaviorDefinition.when -->
#### `BehaviorDefinition:when(handler_id, argument, inverted)` {#behaviordefinition-when}

设置条件属性，并返回构建器本身以便链式调用。

- **参数**
    - `handler_id`（<code>string</code>）— 通过 `ccb.runtime.handler` 注册的回调名。
    - `argument`（<code>string</code>，可选）— 参数的名称或 ID。
    - `inverted`（<code>boolean</code>，可选）— 是否开启`inverted`。
- **返回值**
    - 返回 [<code>BehaviorDefinition</code>](#behaviordefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:BehaviorDefinition.when_native -->
#### `BehaviorDefinition:when_native(predicate_id, argument, inverted)` {#behaviordefinition-when_native}

设置条件原生属性，并返回构建器本身以便链式调用。

- **参数**
    - `predicate_id`（<code>string</code>）— 条件 ID。
    - `argument`（<code>string</code>，可选）— 参数的名称或 ID。
    - `inverted`（<code>boolean</code>，可选）— 是否开启`inverted`。
- **返回值**
    - 返回 [<code>BehaviorDefinition</code>](#behaviordefinition) 构建器，可继续链式设置属性。

### BehaviorDefinitionOptions

<!-- ccb-lua-class:BehaviorDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2414</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2414)

配置行为定义时传入的选项表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>strategy?</code> | <code>string</code> | 策略的名称或 ID。 |
| <code>goal?</code> | <code>string</code> | 目标的名称或 ID。 |

### BionicDefinitionOptions

<!-- ccb-lua-class:BionicDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7138</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7138)

配置仿生插件定义时传入的选项表。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name</code> | <code>string&#124;LocalizedText</code> | 显示名称（或稳定名称）。 |
| <code>description</code> | <code>string&#124;LocalizedText</code> | 可读说明文字。 |
| <code>cant_remove_reason?</code> | <code>string&#124;LocalizedText</code> | cant 移除原因（支持多语言翻译）。 |
| <code>activation_spell?</code> | [<code>CcbFakeSpellOptions</code>](services-combat.md#ccbfakespelloptions) | 对应激活法术的配置项。 |
| <code>[string]</code> | <code>any</code> | 允许附带的其他扩展键值。 |

### BlacklistDefinition

<!-- ccb-lua-class:BlacklistDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4813</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4813)

黑名单构建器，可继续链式设置属性。

**函数与方法 (3):**

<!-- ccb-lua-function:BlacklistDefinition.category -->
#### `BlacklistDefinition:category(category_id)` {#blacklistdefinition-category}

设置分类属性，并返回构建器本身以便链式调用。

- **参数**
    - `category_id`（<code>string</code>）— 分类 ID。
- **返回值**
    - 返回 [<code>BlacklistDefinition</code>](#blacklistdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:BlacklistDefinition.entry -->
#### `BlacklistDefinition:entry(entry_id)` {#blacklistdefinition-entry}

设置条目属性，并返回构建器本身以便链式调用。

- **参数**
    - `entry_id`（<code>string</code>）— 条目 ID。
- **返回值**
    - 返回 [<code>BlacklistDefinition</code>](#blacklistdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:BlacklistDefinition.species -->
#### `BlacklistDefinition:species(species_id)` {#blacklistdefinition-species}

设置物种属性，并返回构建器本身以便链式调用。

- **参数**
    - `species_id`（<code>string</code>）— 物种 ID。
- **返回值**
    - 返回 [<code>BlacklistDefinition</code>](#blacklistdefinition) 构建器，可继续链式设置属性。

### BlacklistDefinitionOptions

<!-- ccb-lua-class:BlacklistDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4808</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4808)

配置黑名单定义时传入的选项表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>kind</code> | <code>&#x27;item&#x27;&#124;&#x27;trait&#x27;&#124;&#x27;monster&#x27;&#124;&#x27;scenario&#x27;&#124;&#x27;profession&#x27;&#124;&#x27;charge_removal&#x27;&#124;&#x27;temperature_removal&#x27;</code> | 对应类型的配置项。 |
| <code>whitelist?</code> | <code>boolean</code> | 是否开启白名单。 |
| <code>exclusive?</code> | <code>boolean</code> | 是否开启`exclusive`。 |

### BodyGraphDefinition

<!-- ccb-lua-class:BodyGraphDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3118</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3118)

身体图谱构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (2):**

<!-- ccb-lua-function:BodyGraphDefinition.part -->
#### `BodyGraphDefinition:part(symbol, options)` {#bodygraphdefinition-part}

设置部件属性，并返回构建器本身以便链式调用。

- **参数**
    - `symbol`（<code>string</code>）— 符号的名称或 ID。
    - `options`（[<code>BodyGraphPartOptions</code>](class-index.md#bodygraphpartoptions)）— 配置选项表。
- **返回值**
    - 返回 [<code>BodyGraphDefinition</code>](#bodygraphdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:BodyGraphDefinition.row -->
#### `BodyGraphDefinition:row(row, fill_row)` {#bodygraphdefinition-row}

设置`row`属性，并返回构建器本身以便链式调用。

- **参数**
    - `row`（<code>string</code>）— `row`的名称或 ID。
    - `fill_row`（<code>string</code>，可选）— `fill_row`的名称或 ID。
- **返回值**
    - 返回 [<code>BodyGraphDefinition</code>](#bodygraphdefinition) 构建器，可继续链式设置属性。

### BodyGraphDefinitionOptions

<!-- ccb-lua-class:BodyGraphDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3111</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3111)

配置身体图谱定义时传入的选项表。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>parent_body_part?</code> | <code>string</code> | parent 身体部件的名称或 ID。 |
| <code>mirror?</code> | <code>string</code> | 镜像的名称或 ID。 |
| <code>label_fill?</code> | <code>string</code> | 标签 fill的名称或 ID。 |
| <code>fill_symbol?</code> | <code>string</code> | fill 符号的名称或 ID。 |
| <code>fill_color?</code> | <code>string</code> | fill 颜色的名称或 ID。 |

### BodyPartDefinition

<!-- ccb-lua-class:BodyPartDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3008</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3008)

身体部件构建器，可继续链式设置属性。

**字段 (9):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name</code> | <code>fun(self:BodyPartDefinition, text:string&#124;LocalizedText):BodyPartDefinition</code> | 显示名称（或稳定名称）。 |
| <code>plural_name</code> | <code>fun(self:BodyPartDefinition, text:string&#124;LocalizedText):BodyPartDefinition</code> | plural 名称回调函数。 |
| <code>accusative</code> | <code>fun(self:BodyPartDefinition, text:string&#124;LocalizedText):BodyPartDefinition</code> | `accusative`回调函数。 |
| <code>plural_accusative</code> | <code>fun(self:BodyPartDefinition, text:string&#124;LocalizedText):BodyPartDefinition</code> | `plural_accusative`回调函数。 |
| <code>heading</code> | <code>fun(self:BodyPartDefinition, text:string&#124;LocalizedText):BodyPartDefinition</code> | `heading`回调函数。 |
| <code>plural_heading</code> | <code>fun(self:BodyPartDefinition, text:string&#124;LocalizedText):BodyPartDefinition</code> | `plural_heading`回调函数。 |
| <code>encumbrance_text</code> | <code>fun(self:BodyPartDefinition, text:string&#124;LocalizedText):BodyPartDefinition</code> | 累赘度文本回调函数。 |
| <code>hp_bar_text</code> | <code>fun(self:BodyPartDefinition, text:string&#124;LocalizedText):BodyPartDefinition</code> | 生命值 bar 文本回调函数。 |

**函数与方法 (11):**

<!-- ccb-lua-function:BodyPartDefinition.armor -->
#### `BodyPartDefinition:armor(damage_type, amount)` {#bodypartdefinition-armor}

设置护甲属性，并返回构建器本身以便链式调用。

- **参数**
    - `damage_type`（<code>string</code>）— 伤害类型的名称或 ID。
    - `amount`（<code>number</code>）— 数量或数值。
- **返回值**
    - 返回 [<code>BodyPartDefinition</code>](#bodypartdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:BodyPartDefinition.conditional_flag -->
#### `BodyPartDefinition:conditional_flag(id)` {#bodypartdefinition-conditional_flag}

设置条件标记属性，并返回构建器本身以便链式调用。

- **参数**
    - `id`（<code>string</code>）— 唯一 ID。
- **返回值**
    - 返回 [<code>BodyPartDefinition</code>](#bodypartdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:BodyPartDefinition.flag -->
#### `BodyPartDefinition:flag(flag_id)` {#bodypartdefinition-flag}

设置标记属性，并返回构建器本身以便链式调用。

- **参数**
    - `flag_id`（<code>string</code>）— 标记 ID。
- **返回值**
    - 返回 [<code>BodyPartDefinition</code>](#bodypartdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:BodyPartDefinition.hit_effect -->
#### `BodyPartDefinition:hit_effect(definition)` {#bodypartdefinition-hit_effect}

设置命中状态效果属性，并返回构建器本身以便链式调用。

- **参数**
    - `definition`（[<code>BodyPartHitEffect</code>](class-index.md#bodyparthiteffect)）— 由 `ccb.content.*` 创建的构建器对象。
- **返回值**
    - 返回 [<code>BodyPartDefinition</code>](#bodypartdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:BodyPartDefinition.limb_score -->
#### `BodyPartDefinition:limb_score(limb_score_id, score, maximum)` {#bodypartdefinition-limb_score}

设置limb 得分属性，并返回构建器本身以便链式调用。

- **参数**
    - `limb_score_id`（<code>string</code>）— limb 得分 ID。
    - `score`（<code>number</code>）— 得分的数值。
    - `maximum`（<code>number</code>，可选）— 最大的数值。
- **返回值**
    - 返回 [<code>BodyPartDefinition</code>](#bodypartdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:BodyPartDefinition.limb_type -->
#### `BodyPartDefinition:limb_type(kind, weight)` {#bodypartdefinition-limb_type}

设置limb 类型属性，并返回构建器本身以便链式调用。

- **参数**
    - `kind`（<code>&#x27;head&#x27;|&#x27;torso&#x27;|&#x27;sensor&#x27;|&#x27;mouth&#x27;|&#x27;arm&#x27;|&#x27;hand&#x27;|&#x27;leg&#x27;|&#x27;foot&#x27;|&#x27;wing&#x27;|&#x27;tail&#x27;|&#x27;other&#x27;</code>）— 指定类型。
    - `weight`（<code>number</code>，可选）— 重量（数值）。
- **返回值**
    - 返回 [<code>BodyPartDefinition</code>](#bodypartdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:BodyPartDefinition.quality -->
#### `BodyPartDefinition:quality(quality_id, level, disable_fraction)` {#bodypartdefinition-quality}

设置工具品质属性，并返回构建器本身以便链式调用。

- **参数**
    - `quality_id`（<code>string</code>）— 工具品质 ID。
    - `level`（<code>integer</code>）— 等级的数值。
    - `disable_fraction`（<code>number</code>，可选）— 禁用 fraction的数值。
- **返回值**
    - 返回 [<code>BodyPartDefinition</code>](#bodypartdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:BodyPartDefinition.sub_part -->
#### `BodyPartDefinition:sub_part(id)` {#bodypartdefinition-sub_part}

设置子部件属性，并返回构建器本身以便链式调用。

- **参数**
    - `id`（<code>string</code>）— 唯一 ID。
- **返回值**
    - 返回 [<code>BodyPartDefinition</code>](#bodypartdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:BodyPartDefinition.technique -->
#### `BodyPartDefinition:technique(id)` {#bodypartdefinition-technique}

设置招式属性，并返回构建器本身以便链式调用。

- **参数**
    - `id`（<code>string</code>）— 唯一 ID。
- **返回值**
    - 返回 [<code>BodyPartDefinition</code>](#bodypartdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:BodyPartDefinition.unarmed_damage -->
#### `BodyPartDefinition:unarmed_damage(damage_type, amount, armor_penetration)` {#bodypartdefinition-unarmed_damage}

设置unarmed 伤害属性，并返回构建器本身以便链式调用。

- **参数**
    - `damage_type`（<code>string</code>）— 伤害类型的名称或 ID。
    - `amount`（<code>number</code>）— 数量或数值。
    - `armor_penetration`（<code>number</code>，可选）— 护甲 penetration的数值。
- **返回值**
    - 返回 [<code>BodyPartDefinition</code>](#bodypartdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:BodyPartDefinition.weight_encumbrance -->
#### `BodyPartDefinition:weight_encumbrance(weight_mg, encumbrance)` {#bodypartdefinition-weight_encumbrance}

设置重量累赘度属性，并返回构建器本身以便链式调用。

- **参数**
    - `weight_mg`（<code>integer</code>）— 重量 mg的数值。
    - `encumbrance`（<code>integer</code>）— 累赘度的数值。
- **返回值**
    - 返回 [<code>BodyPartDefinition</code>](#bodypartdefinition) 构建器，可继续链式设置属性。

### BodyPartDefinitionOptions

<!-- ccb-lua-class:BodyPartDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2956</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2956)

配置身体部件定义时传入的选项表。

**字段 (50):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name</code> | <code>string&#124;LocalizedText</code> | 显示名称（或稳定名称）。 |
| <code>plural_name?</code> | <code>string&#124;LocalizedText</code> | plural 名称（支持多语言翻译）。 |
| <code>accusative?</code> | <code>string&#124;LocalizedText</code> | `accusative`（支持多语言翻译）。 |
| <code>plural_accusative?</code> | <code>string&#124;LocalizedText</code> | `plural_accusative`（支持多语言翻译）。 |
| <code>heading?</code> | <code>string&#124;LocalizedText</code> | `heading`（支持多语言翻译）。 |
| <code>plural_heading?</code> | <code>string&#124;LocalizedText</code> | `plural_heading`（支持多语言翻译）。 |
| <code>encumbrance_text?</code> | <code>string&#124;LocalizedText</code> | 累赘度文本（支持多语言翻译）。 |
| <code>hp_bar_text?</code> | <code>string&#124;LocalizedText</code> | 生命值 bar 文本（支持多语言翻译）。 |
| <code>main_part?</code> | <code>string</code> | main 部件的名称或 ID。 |
| <code>connected_to?</code> | <code>string</code> | connected 到的名称或 ID。 |
| <code>opposite?</code> | <code>string</code> | `opposite`的名称或 ID。 |
| <code>side?</code> | <code>&#x27;left&#x27;&#124;&#x27;right&#x27;&#124;&#x27;both&#x27;</code> | 对应`side`的配置项。 |
| <code>hit_size?</code> | <code>number</code> | 命中大小的数值。 |
| <code>hit_difficulty?</code> | <code>number</code> | 命中难度的数值。 |
| <code>base_health?</code> | <code>integer</code> | 基础健康的数值。 |
| <code>drench_capacity?</code> | <code>integer</code> | drench 容量（数值）。 |
| <code>limb?</code> | <code>boolean</code> | 是否开启`limb`。 |
| <code>vital?</code> | <code>boolean</code> | 是否开启`vital`。 |
| <code>smash_message?</code> | <code>string&#124;LocalizedText</code> | smash 消息（支持多语言翻译）。 |
| <code>health_scaling?</code> | [<code>BodyPartHealthScaling</code>](class-index.md#bodyparthealthscaling) | 对应健康缩放系数的配置项。 |
| <code>legacy_id?</code> | <code>string</code> | 旧版 ID。 |
| <code>similar_body_part?</code> | <code>string</code> | similar 身体部件的名称或 ID。 |
| <code>winded_effect?</code> | <code>string</code> | winded 状态效果的名称或 ID。 |
| <code>no_power_effect?</code> | <code>string</code> | no 威力状态效果的名称或 ID。 |
| <code>heal_bonus?</code> | <code>integer</code> | 治疗加成的数值。 |
| <code>mend_rate?</code> | <code>number</code> | mend 倍率的数值。 |
| <code>drench_increment?</code> | <code>integer</code> | `drench_increment`的数值。 |
| <code>drying_rate?</code> | <code>number</code> | drying 倍率的数值。 |
| <code>wet_morale?</code> | <code>integer</code> | 潮湿士气的数值。 |
| <code>ugliness?</code> | <code>integer</code> | `ugliness`的数值。 |
| <code>ugliness_mandatory?</code> | <code>integer</code> | `ugliness_mandatory`的数值。 |
| <code>environmental_protection?</code> | <code>integer</code> | 环境 protection的数值。 |
| <code>fire_warmth_c?</code> | <code>number</code> | 火焰保暖值 c的数值。 |
| <code>minimum_temperature_c?</code> | <code>number</code> | 最小温度 c的数值。 |
| <code>maximum_temperature_c?</code> | <code>number</code> | 最大温度 c的数值。 |
| <code>smash_efficiency?</code> | <code>number</code> | smash 效率的数值。 |
| <code>pain_multiplier?</code> | <code>number</code> | 疼痛倍率的数值。 |
| <code>hot_morale?</code> | <code>number</code> | hot 士气的数值。 |
| <code>cold_morale?</code> | <code>number</code> | cold 士气的数值。 |
| <code>feels_discomfort?</code> | <code>boolean</code> | 是否开启`feels_discomfort`。 |
| <code>squeamish_penalty?</code> | <code>integer</code> | squeamish 惩罚的数值。 |
| <code>bionic_slots?</code> | <code>integer</code> | 仿生插件 slots的数值。 |
| <code>encumbrance_threshold?</code> | <code>integer</code> | 累赘度阈值（数值）。 |
| <code>encumbrance_limit?</code> | <code>integer</code> | 累赘度上限（数值）。 |
| <code>health_limit?</code> | <code>integer</code> | 健康上限（数值）。 |
| <code>technique_encumbrance_limit?</code> | <code>integer</code> | 招式累赘度上限（数值）。 |
| <code>bmi_encumbrance_threshold?</code> | <code>integer</code> | bmi 累赘度阈值（数值）。 |
| <code>bmi_encumbrance_scalar?</code> | <code>number</code> | bmi 累赘度 scalar的数值。 |
| <code>power_efficiency?</code> | <code>integer</code> | 威力效率的数值。 |

### BookDefinitionOptions

<!-- ccb-lua-class:BookDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:1408</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L1408)

配置书籍定义时传入的选项表。

**字段 (11):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>skill?</code> | <code>string</code> | 技能的名称或 ID。 |
| <code>martial_art?</code> | <code>string</code> | 武术艺术的名称或 ID。 |
| <code>required_level</code> | <code>integer</code> | 必填等级的数值。 |
| <code>maximum_level</code> | <code>integer</code> | 最大等级的数值。 |
| <code>intelligence</code> | <code>integer</code> | 智力的数值。 |
| <code>read_time_turns</code> | <code>integer</code> | 读取时间回合数（数值）。 |
| <code>fun</code> | <code>integer</code> | 愉悦度的数值。 |
| <code>chapters?</code> | <code>integer</code> | `chapters`的数值。 |
| <code>scannable?</code> | <code>boolean</code> | 是否开启`scannable`。 |
| <code>generic?</code> | <code>boolean</code> | 是否开启`generic`。 |
| <code>proficiencies?</code> | <code>BookProficiencyOptions[]</code> | 专长列表。 |

### ButcheryRequirementDefinition

<!-- ccb-lua-class:ButcheryRequirementDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2196</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2196)

屠宰材料需求构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (1):**

<!-- ccb-lua-function:ButcheryRequirementDefinition.requirement -->
#### `ButcheryRequirementDefinition:requirement(speed, size, butcher, requirement_id)` {#butcheryrequirementdefinition-requirement}

设置材料需求属性，并返回构建器本身以便链式调用。

- **参数**
    - `speed`（<code>number</code>）— 速度的数值。
    - `size`（<code>string</code>）— 大小的名称或 ID。
    - `butcher`（<code>string</code>）— `butcher`的名称或 ID。
    - `requirement_id`（<code>string</code>）— 材料需求 ID。
- **返回值**
    - 返回 [<code>ButcheryRequirementDefinition</code>](#butcheryrequirementdefinition) 构建器，可继续链式设置属性。

### ButcheryRequirementDefinitionOptions

<!-- ccb-lua-class:ButcheryRequirementDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2193</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2193)

配置屠宰材料需求定义时传入的选项表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

### CharacterModifierDefinition

<!-- ccb-lua-class:CharacterModifierDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3836</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3836)

角色修正值构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (1):**

<!-- ccb-lua-function:CharacterModifierDefinition.evaluate_with -->
#### `CharacterModifierDefinition:evaluate_with(handler_id)` {#charactermodifierdefinition-evaluate_with}

设置求值带属性，并返回构建器本身以便链式调用。

- **参数**
    - `handler_id`（<code>string</code>）— 通过 `ccb.runtime.handler` 注册的回调名。
- **返回值**
    - 返回 [<code>CharacterModifierDefinition</code>](#charactermodifierdefinition) 构建器，可继续链式设置属性。

### CharacterModifierDefinitionOptions

<!-- ccb-lua-class:CharacterModifierDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3826</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3826)

配置角色修正值定义时传入的选项表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>description</code> | <code>string</code> | 可读说明文字。 |
| <code>operation?</code> | <code>&#x27;add&#x27;&#124;&#x27;multiply&#x27;&#124;&#x27;none&#x27;</code> | 对应操作的配置项。 |

### CityDefinition

<!-- ccb-lua-class:CityDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:5832</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5832)

城市构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (6):**

<!-- ccb-lua-function:CityDefinition.database_id -->
#### `CityDefinition:database_id(value)` {#citydefinition-database_id}

设置`database_id`属性，并返回构建器本身以便链式调用。

- **参数**
    - `value`（<code>integer</code>）— 要写入的值。
- **返回值**
    - 返回 [<code>CityDefinition</code>](#citydefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:CityDefinition.name -->
#### `CityDefinition:name(value)` {#citydefinition-name}

设置名称属性，并返回构建器本身以便链式调用。

- **参数**
    - `value`（<code>string</code>）— 要写入的值。
- **返回值**
    - 返回 [<code>CityDefinition</code>](#citydefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:CityDefinition.population -->
#### `CityDefinition:population(value)` {#citydefinition-population}

设置种群数量属性，并返回构建器本身以便链式调用。

- **参数**
    - `value`（<code>integer</code>）— 要写入的值。
- **返回值**
    - 返回 [<code>CityDefinition</code>](#citydefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:CityDefinition.pos -->
#### `CityDefinition:pos(x, y)` {#citydefinition-pos}

设置位置属性，并返回构建器本身以便链式调用。

- **参数**
    - `x`（<code>integer|integer[]|{x: integer, y: integer}</code>）— 指定横坐标 X。
    - `y`（<code>integer</code>，可选）— 纵坐标 Y的数值。
- **返回值**
    - 返回 [<code>CityDefinition</code>](#citydefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:CityDefinition.pos_om -->
#### `CityDefinition:pos_om(x, y)` {#citydefinition-pos_om}

设置位置 om属性，并返回构建器本身以便链式调用。

- **参数**
    - `x`（<code>integer|integer[]|{x: integer, y: integer}</code>）— 指定横坐标 X。
    - `y`（<code>integer</code>，可选）— 纵坐标 Y的数值。
- **返回值**
    - 返回 [<code>CityDefinition</code>](#citydefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:CityDefinition.size -->
#### `CityDefinition:size(value)` {#citydefinition-size}

设置大小属性，并返回构建器本身以便链式调用。

- **参数**
    - `value`（<code>integer</code>）— 要写入的值。
- **返回值**
    - 返回 [<code>CityDefinition</code>](#citydefinition) 构建器，可继续链式设置属性。

### CityDefinitionOptions

<!-- ccb-lua-class:CityDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:5823</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5823)

配置城市定义时传入的选项表。

**字段 (7):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>database_id</code> | <code>integer</code> | `database_id`的数值。 |
| <code>name?</code> | <code>string</code> | 显示名称（或稳定名称）。 |
| <code>population?</code> | <code>integer</code> | 种群数量（数值）。 |
| <code>size?</code> | <code>integer</code> | 大小的数值。 |
| <code>pos_om</code> | <code>integer[]&#124;{x: integer, y: integer}</code> | 对应位置 om的配置项。 |
| <code>pos</code> | <code>integer[]&#124;{x: integer, y: integer}</code> | 对应位置的配置项。 |

### ClimbingAidDefinition

<!-- ccb-lua-class:ClimbingAidDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3907</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3907)

攀爬辅助工具构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (4):**

<!-- ccb-lua-function:ClimbingAidDefinition.available_when -->
#### `ClimbingAidDefinition:available_when(options)` {#climbingaiddefinition-available_when}

设置可用条件属性，并返回构建器本身以便链式调用。

- **参数**
    - `options`（[<code>ClimbingAidAvailabilityOptions</code>](class-index.md#climbingaidavailabilityoptions)）— 配置选项表。
- **返回值**
    - 返回 [<code>ClimbingAidDefinition</code>](#climbingaiddefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:ClimbingAidDefinition.cost -->
#### `ClimbingAidDefinition:cost(options)` {#climbingaiddefinition-cost}

设置消耗属性，并返回构建器本身以便链式调用。

- **参数**
    - `options`（[<code>ClimbingAidCostOptions</code>](class-index.md#climbingaidcostoptions)）— 配置选项表。
- **返回值**
    - 返回 [<code>ClimbingAidDefinition</code>](#climbingaiddefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:ClimbingAidDefinition.deploy -->
#### `ClimbingAidDefinition:deploy(furniture_id)` {#climbingaiddefinition-deploy}

设置`deploy`属性，并返回构建器本身以便链式调用。

- **参数**
    - `furniture_id`（<code>string</code>）— 家具 ID。
- **返回值**
    - 返回 [<code>ClimbingAidDefinition</code>](#climbingaiddefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:ClimbingAidDefinition.descent -->
#### `ClimbingAidDefinition:descent(options)` {#climbingaiddefinition-descent}

设置`descent`属性，并返回构建器本身以便链式调用。

- **参数**
    - `options`（[<code>ClimbingAidDescentOptions</code>](class-index.md#climbingaiddescentoptions)）— 配置选项表。
- **返回值**
    - 返回 [<code>ClimbingAidDefinition</code>](#climbingaiddefinition) 构建器，可继续链式设置属性。

### ClimbingAidDefinitionOptions

<!-- ccb-lua-class:ClimbingAidDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3880</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3880)

配置攀爬辅助工具定义时传入的选项表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>slip_chance_modifier?</code> | <code>integer</code> | slip 概率修正值（数值）。 |

### ClothingModDefinition

<!-- ccb-lua-class:ClothingModDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3532</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3532)

衣物 Mod构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (1):**

<!-- ccb-lua-function:ClothingModDefinition.modifier -->
#### `ClothingModDefinition:modifier(options)` {#clothingmoddefinition-modifier}

设置修正值属性，并返回构建器本身以便链式调用。

- **参数**
    - `options`（[<code>ClothingModifierOptions</code>](class-index.md#clothingmodifieroptions)）— 配置选项表。
- **返回值**
    - 返回 [<code>ClothingModDefinition</code>](#clothingmoddefinition) 构建器，可继续链式设置属性。

### ClothingModDefinitionOptions

<!-- ccb-lua-class:ClothingModDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3518</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3518)

配置衣物 Mod 定义时传入的选项表。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>flag</code> | <code>string</code> | 标记的名称或 ID。 |
| <code>material_item</code> | <code>string</code> | 材质物品的名称或 ID。 |
| <code>apply_prompt</code> | <code>string</code> | 应用提示语的名称或 ID。 |
| <code>remove_prompt</code> | <code>string</code> | 移除提示语的名称或 ID。 |
| <code>restricted?</code> | <code>boolean</code> | 是否开启`restricted`。 |

### ComestibleDefinitionOptions

<!-- ccb-lua-class:ComestibleDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:1381</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L1381)

配置食品定义时传入的选项表。

**字段 (9):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>type</code> | <code>&quot;FOOD&quot;&#124;&quot;DRINK&quot;&#124;&quot;MED&quot;</code> | 对应类型的配置项。 |
| <code>calories?</code> | <code>integer</code> | 热量（数值）。 |
| <code>fun?</code> | <code>integer</code> | 愉悦度的数值。 |
| <code>healthy?</code> | <code>integer</code> | 健康的数值。 |
| <code>quench?</code> | <code>integer</code> | `quench`的数值。 |
| <code>spoils_in_turns?</code> | <code>integer</code> | spoils 内回合数（数值）。 |
| <code>freezing_point_celsius?</code> | <code>number</code> | freezing 点 celsius的数值。 |
| <code>charges?</code> | <code>integer</code> | 充能次数（数值）。 |
| <code>stack_size?</code> | <code>integer</code> | stack 大小的数值。 |

### ConductDefinitionOptions

<!-- ccb-lua-class:ConductDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4803</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4803)

配置行为准则定义时传入的选项表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name</code> | <code>string</code> | 显示名称（或稳定名称）。 |
| <code>description?</code> | <code>string</code> | 可读说明文字。 |

### ConnectGroupDefinition

<!-- ccb-lua-class:ConnectGroupDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3373</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3373)

连接分组构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

### ConnectGroupDefinitionOptions

<!-- ccb-lua-class:ConnectGroupDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3370</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3370)

配置连接分组定义时传入的选项表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

### ConstructionCategoryDefinition

<!-- ccb-lua-class:ConstructionCategoryDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3400</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3400)

建造分类构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

### ConstructionCategoryDefinitionOptions

<!-- ccb-lua-class:ConstructionCategoryDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3396</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3396)

配置建造分类定义时传入的选项表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | 显示名称（或稳定名称）。 |

### ConstructionDefinitionOptions

<!-- ccb-lua-class:ConstructionDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4557</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4557)

配置建造定义时传入的选项表。

**字段 (9):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>group</code> | <code>string</code> | 分组的名称或 ID。 |
| <code>category?</code> | <code>string</code> | 分类的名称或 ID。 |
| <code>pre_note?</code> | <code>string</code> | 前置备注的名称或 ID。 |
| <code>post_terrain?</code> | <code>string</code> | 后置地形的名称或 ID。 |
| <code>byproducts?</code> | <code>string</code> | 副产物的名称或 ID。 |
| <code>requirements?</code> | [<code>RequirementDefinition</code>](#requirementdefinition) | 对应材料需求的配置项。 |
| <code>duration_moves?</code> | <code>integer</code> | 时长耗时的数值。 |
| <code>activity_level?</code> | <code>number</code> | 活动等级的数值。 |

### ConstructionGroupDefinition

<!-- ccb-lua-class:ConstructionGroupDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3408</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3408)

建造菜单分组构建器，多个 Mod 共享同一分组时建议用 `upsert_construction_group` 提交。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

### ConstructionGroupDefinitionOptions

<!-- ccb-lua-class:ConstructionGroupDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3404</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3404)

配置建造分组定义时传入的选项表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | 显示名称（或稳定名称）。 |

### DamageInfoOrderDefinition

<!-- ccb-lua-class:DamageInfoOrderDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3440</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3440)

伤害信息顺序构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (1):**

<!-- ccb-lua-function:DamageInfoOrderDefinition.section -->
#### `DamageInfoOrderDefinition:section(section, order, show_type)` {#damageinfoorderdefinition-section}

设置`section`属性，并返回构建器本身以便链式调用。

- **参数**
    - `section`（<code>&#x27;bionic&#x27;|&#x27;protection&#x27;|&#x27;pet_protection&#x27;|&#x27;melee&#x27;|&#x27;ablative&#x27;</code>）— 指定`section`。
    - `order`（<code>integer</code>）— 顺序的数值。
    - `show_type`（<code>boolean</code>）— 是否开启show 类型。
- **返回值**
    - 返回 [<code>DamageInfoOrderDefinition</code>](#damageinfoorderdefinition) 构建器，可继续链式设置属性。

### DamageInfoOrderDefinitionOptions

<!-- ccb-lua-class:DamageInfoOrderDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3435</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3435)

配置伤害信息顺序定义时传入的选项表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>display?</code> | <code>&#x27;none&#x27;&#124;&#x27;basic&#x27;&#124;&#x27;detailed&#x27;</code> | 对应显示的配置项。 |
| <code>verb?</code> | <code>string&#124;LocalizedText</code> | `verb`（支持多语言翻译）。 |

### DamageTypeDefinition

<!-- ccb-lua-class:DamageTypeDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6274</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6274)

伤害类型构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (5):**

<!-- ccb-lua-function:DamageTypeDefinition.derived -->
#### `DamageTypeDefinition:derived(damage_type_id, factor)` {#damagetypedefinition-derived}

设置`derived`属性，并返回构建器本身以便链式调用。

- **参数**
    - `damage_type_id`（<code>string</code>）— 伤害类型 ID。
    - `factor`（<code>number</code>）— 系数（数值）。
- **返回值**
    - 返回 [<code>DamageTypeDefinition</code>](#damagetypedefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:DamageTypeDefinition.immune_character_flag -->
#### `DamageTypeDefinition:immune_character_flag(flag)` {#damagetypedefinition-immune_character_flag}

设置immune 角色标记属性，并返回构建器本身以便链式调用。

- **参数**
    - `flag`（<code>string</code>）— 标志名。
- **返回值**
    - 返回 [<code>DamageTypeDefinition</code>](#damagetypedefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:DamageTypeDefinition.immune_monster_flag -->
#### `DamageTypeDefinition:immune_monster_flag(flag)` {#damagetypedefinition-immune_monster_flag}

设置immune 怪物标记属性，并返回构建器本身以便链式调用。

- **参数**
    - `flag`（<code>string</code>）— 标志名。
- **返回值**
    - 返回 [<code>DamageTypeDefinition</code>](#damagetypedefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:DamageTypeDefinition.on_damage -->
#### `DamageTypeDefinition:on_damage(handler_id)` {#damagetypedefinition-on_damage}

设置在伤害属性，并返回构建器本身以便链式调用。

- **参数**
    - `handler_id`（<code>string</code>）— 通过 `ccb.runtime.handler` 注册的回调名。
- **返回值**
    - 返回 [<code>DamageTypeDefinition</code>](#damagetypedefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:DamageTypeDefinition.on_hit -->
#### `DamageTypeDefinition:on_hit(handler_id)` {#damagetypedefinition-on_hit}

设置在命中属性，并返回构建器本身以便链式调用。

- **参数**
    - `handler_id`（<code>string</code>）— 通过 `ccb.runtime.handler` 注册的回调名。
- **返回值**
    - 返回 [<code>DamageTypeDefinition</code>](#damagetypedefinition) 构建器，可继续链式设置属性。

### DamageTypeDefinitionOptions

<!-- ccb-lua-class:DamageTypeDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6256</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6256)

配置伤害类型定义时传入的选项表。

**字段 (16):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | 显示名称（或稳定名称）。 |
| <code>skill?</code> | <code>string</code> | 技能的名称或 ID。 |
| <code>magic_color?</code> | <code>string</code> | 魔法颜色的名称或 ID。 |
| <code>bash_conversion_factor?</code> | <code>number</code> | 钝击 conversion 系数（数值）。 |
| <code>melee_crit_dmg_mult?</code> | <code>number</code> | 近战 crit dmg mult的数值。 |
| <code>melee_crit_dmg_mult_per_skill?</code> | <code>number</code> | 近战 crit dmg mult per 技能的数值。 |
| <code>melee_crit_armor_mult?</code> | <code>number</code> | 近战 crit 护甲 mult的数值。 |
| <code>melee_crit_armor_penetration?</code> | <code>number</code> | 近战 crit 护甲 penetration的数值。 |
| <code>melee_only?</code> | <code>boolean</code> | 是否开启近战仅。 |
| <code>physical?</code> | <code>boolean</code> | 是否开启`physical`。 |
| <code>monster_difficulty?</code> | <code>boolean</code> | 是否开启怪物难度。 |
| <code>no_resist?</code> | <code>boolean</code> | 是否开启`no_resist`。 |
| <code>edged?</code> | <code>boolean</code> | 是否开启`edged`。 |
| <code>environmental?</code> | <code>boolean</code> | 是否开启环境。 |
| <code>material_required?</code> | <code>boolean</code> | 是否开启材质必填。 |

### DimensionDefinition

<!-- ccb-lua-class:DimensionDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:5736</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5736)

维度构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (1):**

<!-- ccb-lua-function:DimensionDefinition.region_layout -->
#### `DimensionDefinition:region_layout(value)` {#dimensiondefinition-region_layout}

设置区域布局属性，并返回构建器本身以便链式调用。

- **参数**
    - `value`（<code>string</code>）— 要写入的值。
- **返回值**
    - 返回 [<code>DimensionDefinition</code>](#dimensiondefinition) 构建器，可继续链式设置属性。

### DimensionDefinitionOptions

<!-- ccb-lua-class:DimensionDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:5732</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5732)

配置维度定义时传入的选项表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>region_layout</code> | <code>string</code> | 区域布局的名称或 ID。 |

### DimensionRegionLayoutDefinition

<!-- ccb-lua-class:DimensionRegionLayoutDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:5720</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5720)

维度区域布局构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (2):**

<!-- ccb-lua-function:DimensionRegionLayoutDefinition.generation_mode -->
#### `DimensionRegionLayoutDefinition:generation_mode(value)` {#dimensionregionlayoutdefinition-generation_mode}

设置世代模式属性，并返回构建器本身以便链式调用。

- **参数**
    - `value`（<code>&quot;UNIFORM&quot;</code>）— 要写入的值。
- **返回值**
    - 返回 [<code>DimensionRegionLayoutDefinition</code>](#dimensionregionlayoutdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:DimensionRegionLayoutDefinition.uniform_region -->
#### `DimensionRegionLayoutDefinition:uniform_region(value)` {#dimensionregionlayoutdefinition-uniform_region}

设置uniform 区域属性，并返回构建器本身以便链式调用。

- **参数**
    - `value`（<code>string</code>）— 要写入的值。
- **返回值**
    - 返回 [<code>DimensionRegionLayoutDefinition</code>](#dimensionregionlayoutdefinition) 构建器，可继续链式设置属性。

### DimensionRegionLayoutDefinitionOptions

<!-- ccb-lua-class:DimensionRegionLayoutDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:5715</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5715)

配置维度区域布局定义时传入的选项表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>generation_mode?</code> | <code>&quot;UNIFORM&quot;</code> | 对应世代模式的配置项。 |
| <code>uniform_region</code> | <code>string</code> | uniform 区域的名称或 ID。 |

### DiseaseTypeDefinition

<!-- ccb-lua-class:DiseaseTypeDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3281</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3281)

疾病类型构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (1):**

<!-- ccb-lua-function:DiseaseTypeDefinition.affected_body_part -->
#### `DiseaseTypeDefinition:affected_body_part(body_part_id)` {#diseasetypedefinition-affected_body_part}

设置affected 身体部件属性，并返回构建器本身以便链式调用。

- **参数**
    - `body_part_id`（<code>string</code>）— 身体部件 ID。
- **返回值**
    - 返回 [<code>DiseaseTypeDefinition</code>](#diseasetypedefinition) 构建器，可继续链式设置属性。

### DiseaseTypeDefinitionOptions

<!-- ccb-lua-class:DiseaseTypeDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3272</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3272)

配置疾病类型定义时传入的选项表。

**字段 (7):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>symptoms</code> | <code>string</code> | `symptoms`的名称或 ID。 |
| <code>minimum_duration_turns?</code> | <code>integer</code> | 最小时长回合数（数值）。 |
| <code>maximum_duration_turns?</code> | <code>integer</code> | 最大时长回合数（数值）。 |
| <code>minimum_intensity?</code> | <code>integer</code> | 最小强度的数值。 |
| <code>maximum_intensity?</code> | <code>integer</code> | 最大强度的数值。 |
| <code>health_threshold?</code> | <code>integer</code> | 健康阈值（数值）。 |

### DreamDefinition

<!-- ccb-lua-class:DreamDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4782</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4782)

`Dream`构建器，可继续链式设置属性。

**函数与方法 (1):**

<!-- ccb-lua-function:DreamDefinition.message -->
#### `DreamDefinition:message(text)` {#dreamdefinition-message}

设置消息属性，并返回构建器本身以便链式调用。

- **参数**
    - `text`（<code>string</code>）— 要显示或处理的文本。
- **返回值**
    - 返回 [<code>DreamDefinition</code>](#dreamdefinition) 构建器，可继续链式设置属性。

### DreamDefinitionOptions

<!-- ccb-lua-class:DreamDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4778</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4778)

配置dream 定义时传入的选项表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>category</code> | <code>string</code> | 分类的名称或 ID。 |
| <code>strength?</code> | <code>integer</code> | 强度的数值。 |

### EffectTypeDefinitionOptions

<!-- ccb-lua-class:EffectTypeDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2511</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2511)

配置状态效果类型定义时传入的选项表。

**字段 (29):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | 显示名称（或稳定名称）。 |
| <code>speed_name?</code> | <code>string&#124;LocalizedText</code> | 速度名称（支持多语言翻译）。 |
| <code>description?</code> | <code>string&#124;LocalizedText</code> | 可读说明文字。 |
| <code>remove_message?</code> | <code>string&#124;LocalizedText</code> | 移除消息（支持多语言翻译）。 |
| <code>apply_message?</code> | <code>string&#124;LocalizedText</code> | 应用消息（支持多语言翻译）。 |
| <code>rating?</code> | <code>&#x27;neutral&#x27;&#124;&#x27;good&#x27;&#124;&#x27;bad&#x27;&#124;&#x27;mixed&#x27;</code> | 对应评分的配置项。 |
| <code>death_message?</code> | <code>string&#124;LocalizedText</code> | 死亡消息（支持多语言翻译）。 |
| <code>death_event?</code> | <code>string</code> | 死亡事件的名称或 ID。 |
| <code>harmful_cough?</code> | <code>boolean</code> | 是否开启`harmful_cough`。 |
| <code>apply_memorial_log?</code> | <code>string</code> | 应用纪念记录日志的名称或 ID。 |
| <code>remove_memorial_log?</code> | <code>string</code> | 移除纪念记录日志的名称或 ID。 |
| <code>blood_analysis_description?</code> | <code>string&#124;LocalizedText</code> | blood analysis 说明（支持多语言翻译）。 |
| <code>maximum_intensity?</code> | <code>integer</code> | 最大强度的数值。 |
| <code>maximum_effective_intensity?</code> | <code>integer</code> | 最大 effective 强度的数值。 |
| <code>maximum_duration_turns?</code> | <code>integer</code> | 最大时长回合数（数值）。 |
| <code>intensity_duration_turns?</code> | <code>integer</code> | 强度时长回合数（数值）。 |
| <code>duration_add_percent?</code> | <code>integer</code> | 时长添加百分比的数值。 |
| <code>intensity_add_value?</code> | <code>integer</code> | 强度添加值（数值）。 |
| <code>intensity_decay_step?</code> | <code>integer</code> | 强度 decay 步骤的数值。 |
| <code>intensity_decay_tick?</code> | <code>integer</code> | 强度 decay 结算的数值。 |
| <code>intensity_decay_removes?</code> | <code>boolean</code> | 是否开启强度 decay removes。 |
| <code>main_parts_only?</code> | <code>boolean</code> | 是否开启main 部件仅。 |
| <code>pain_sizing?</code> | <code>boolean</code> | 是否开启疼痛 sizing。 |
| <code>hurt_sizing?</code> | <code>boolean</code> | 是否开启`hurt_sizing`。 |
| <code>painkiller_addiction_reduces?</code> | <code>boolean</code> | 是否开启painkiller 成瘾 reduces。 |
| <code>show_in_info?</code> | <code>boolean</code> | 是否开启show 内信息。 |
| <code>show_intensity?</code> | <code>boolean</code> | 是否开启show 强度。 |
| <code>part_descriptions?</code> | <code>boolean</code> | 是否开启部件 descriptions。 |

### EmissionDefinition

<!-- ccb-lua-class:EmissionDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3342</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3342)

释放物构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (1):**

<!-- ccb-lua-function:EmissionDefinition.profile -->
#### `EmissionDefinition:profile(handler_id)` {#emissiondefinition-profile}

设置配置档案属性，并返回构建器本身以便链式调用。

- **参数**
    - `handler_id`（<code>string</code>）— 通过 `ccb.runtime.handler` 注册的回调名。
- **返回值**
    - 返回 [<code>EmissionDefinition</code>](#emissiondefinition) 构建器，可继续链式设置属性。

### EmissionDefinitionOptions

<!-- ccb-lua-class:EmissionDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3324</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3324)

配置释放物定义时传入的选项表。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>field</code> | <code>string</code> | 场的名称或 ID。 |
| <code>intensity?</code> | <code>integer</code> | 强度的数值。 |
| <code>quantity?</code> | <code>integer</code> | 数量（数值）。 |
| <code>chance?</code> | <code>integer</code> | 概率的数值。 |

### EnchantmentDefinition

<!-- ccb-lua-class:EnchantmentDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6929</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6929)

附魔构建器，可继续链式设置属性。

**字段 (18):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>active_when</code> | <code>any</code> | 对应启用条件的配置项。 |
| <code>bodypart_change</code> | <code>any</code> | 对应身体部位变更的配置项。 |
| <code>custom</code> | <code>any</code> | 对应自定义的配置项。 |
| <code>effect</code> | <code>any</code> | 对应状态效果的配置项。 |
| <code>encumbrance</code> | <code>any</code> | 对应累赘度的配置项。 |
| <code>every</code> | <code>fun(self:EnchantmentDefinition, turns:integer, options:CcbFakeSpellOptions):EnchantmentDefinition</code> | 周期执行回调函数。 |
| <code>hit_me</code> | <code>fun(self:EnchantmentDefinition, options:CcbFakeSpellOptions):EnchantmentDefinition</code> | 命中 me回调函数。 |
| <code>hit_you</code> | <code>fun(self:EnchantmentDefinition, options:CcbFakeSpellOptions):EnchantmentDefinition</code> | 命中 you回调函数。 |
| <code>id</code> | <code>any</code> | 唯一标识 ID。 |
| <code>incoming_damage</code> | <code>any</code> | 对应incoming 伤害的配置项。 |
| <code>limb_score</code> | <code>any</code> | 对应limb 得分的配置项。 |
| <code>max_hp</code> | <code>any</code> | 对应最大生命值的配置项。 |
| <code>melee_damage</code> | <code>any</code> | 对应近战伤害的配置项。 |
| <code>mutation</code> | <code>any</code> | 对应突变的配置项。 |
| <code>post_armor_damage</code> | <code>any</code> | 对应后置护甲伤害的配置项。 |
| <code>skill</code> | <code>any</code> | 对应技能的配置项。 |
| <code>value</code> | <code>fun(self:EnchantmentDefinition, value:string, options:CcbEnchantmentValueModifierOptions):EnchantmentDefinition</code> | 操作成功时返回的具体结果数据。 |
| <code>vision</code> | <code>fun(self:EnchantmentDefinition, options:CcbEnchantmentVisionOptions):EnchantmentDefinition</code> | 视野回调函数。 |

### EnchantmentDefinitionOptions

<!-- ccb-lua-class:EnchantmentDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7336</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7336)

配置附魔定义时传入的选项表。

**字段 (7):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>item_instance?</code> | <code>boolean</code> | 是否开启物品 instance。 |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | 显示名称（或稳定名称）。 |
| <code>description?</code> | <code>string&#124;LocalizedText</code> | 可读说明文字。 |
| <code>load_character_inputs?</code> | [<code>CcbEnchantmentCharacterInputs</code>](runtime-and-events.md#ccbenchantmentcharacterinputs) | 对应加载角色 inputs的配置项。 |
| <code>native_modifier_order?</code> | <code>boolean</code> | 是否开启原生修正值顺序。 |
| <code>[string]</code> | <code>any</code> | 允许附带的其他扩展键值。 |

### EndScreenDefinition

<!-- ccb-lua-class:EndScreenDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4095</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4095)

结束 screen构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (2):**

<!-- ccb-lua-function:EndScreenDefinition.condition -->
#### `EndScreenDefinition:condition(handler_id)` {#endscreendefinition-condition}

设置条件属性，并返回构建器本身以便链式调用。

- **参数**
    - `handler_id`（<code>string</code>）— 通过 `ccb.runtime.handler` 注册的回调名。
- **返回值**
    - 返回 [<code>EndScreenDefinition</code>](#endscreendefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:EndScreenDefinition.info -->
#### `EndScreenDefinition:info(column, row, text)` {#endscreendefinition-info}

设置信息属性，并返回构建器本身以便链式调用。

- **参数**
    - `column`（<code>integer</code>）— `column`的数值。
    - `row`（<code>integer</code>）— `row`的数值。
    - `text`（<code>string</code>）— 要显示或处理的文本。
- **返回值**
    - 返回 [<code>EndScreenDefinition</code>](#endscreendefinition) 构建器，可继续链式设置属性。

### EndScreenDefinitionOptions

<!-- ccb-lua-class:EndScreenDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4081</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4081)

配置结束 screen 定义时传入的选项表。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>picture</code> | <code>string</code> | `picture`的名称或 ID。 |
| <code>priority?</code> | <code>integer</code> | 优先级的数值。 |
| <code>last_words_label?</code> | <code>string</code> | 最后 words 标签的名称或 ID。 |

### EventStatisticDefinition

<!-- ccb-lua-class:EventStatisticDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6949</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6949)

事件 statistic构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>any</code> | 唯一标识 ID。 |

### EventTransformationDefinition

<!-- ccb-lua-class:EventTransformationDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6952</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6952)

事件变形构建器，可继续链式设置属性。

**字段 (10):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>derive</code> | <code>any</code> | 对应`derive`的配置项。 |
| <code>drop</code> | <code>any</code> | 对应丢弃的配置项。 |
| <code>id</code> | <code>any</code> | 唯一标识 ID。 |
| <code>where_any</code> | <code>any</code> | 对应条件任意的配置项。 |
| <code>where_equals</code> | <code>any</code> | 对应条件 equals的配置项。 |
| <code>where_gt</code> | <code>any</code> | 对应条件 gt的配置项。 |
| <code>where_gte</code> | <code>any</code> | 对应条件 gte的配置项。 |
| <code>where_lt</code> | <code>any</code> | 对应条件 lt的配置项。 |
| <code>where_lte</code> | <code>any</code> | 对应条件 lte的配置项。 |
| <code>where_statistic</code> | <code>any</code> | 对应条件 statistic的配置项。 |

### ExplosionLightDefinition

<!-- ccb-lua-class:ExplosionLightDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3663</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3663)

爆炸光照构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (5):**

<!-- ccb-lua-function:ExplosionLightDefinition.duration -->
#### `ExplosionLightDefinition:duration(options)` {#explosionlightdefinition-duration}

设置时长属性，并返回构建器本身以便链式调用。

- **参数**
    - `options`（[<code>ExplosionLightDurationOptions</code>](class-index.md#explosionlightdurationoptions)）— 配置选项表。
- **返回值**
    - 返回 [<code>ExplosionLightDefinition</code>](#explosionlightdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:ExplosionLightDefinition.screen_shake -->
#### `ExplosionLightDefinition:screen_shake(magnitude, duration_ms)` {#explosionlightdefinition-screen_shake}

设置`screen_shake`属性，并返回构建器本身以便链式调用。

- **参数**
    - `magnitude`（<code>number</code>）— `magnitude`的数值。
    - `duration_ms`（<code>number</code>）— 时长 ms的数值。
- **返回值**
    - 返回 [<code>ExplosionLightDefinition</code>](#explosionlightdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:ExplosionLightDefinition.shockwave -->
#### `ExplosionLightDefinition:shockwave(options)` {#explosionlightdefinition-shockwave}

设置`shockwave`属性，并返回构建器本身以便链式调用。

- **参数**
    - `options`（[<code>ExplosionLightShockwaveOptions</code>](class-index.md#explosionlightshockwaveoptions)）— 配置选项表。
- **返回值**
    - 返回 [<code>ExplosionLightDefinition</code>](#explosionlightdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:ExplosionLightDefinition.stop -->
#### `ExplosionLightDefinition:stop(red, green, blue, alpha)` {#explosionlightdefinition-stop}

设置`stop`属性，并返回构建器本身以便链式调用。

- **参数**
    - `red`（<code>integer</code>）— `red`的数值。
    - `green`（<code>integer</code>）— `green`的数值。
    - `blue`（<code>integer</code>）— `blue`的数值。
    - `alpha`（<code>integer</code>）— `alpha`的数值。
- **返回值**
    - 返回 [<code>ExplosionLightDefinition</code>](#explosionlightdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:ExplosionLightDefinition.waves -->
#### `ExplosionLightDefinition:waves(options)` {#explosionlightdefinition-waves}

设置`waves`属性，并返回构建器本身以便链式调用。

- **参数**
    - `options`（[<code>ExplosionLightWaveOptions</code>](class-index.md#explosionlightwaveoptions)）— 配置选项表。
- **返回值**
    - 返回 [<code>ExplosionLightDefinition</code>](#explosionlightdefinition) 构建器，可继续链式设置属性。

### ExplosionLightDefinitionOptions

<!-- ccb-lua-class:ExplosionLightDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3637</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3637)

配置爆炸光照定义时传入的选项表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

### ExternalOptionDefinitionOptions

<!-- ccb-lua-class:ExternalOptionDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7832</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7832)

配置external 选项定义时传入的选项表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>kind</code> | <code>&quot;bool&quot;&#124;&quot;int&quot;&#124;&quot;float&quot;&#124;&quot;string&quot;&#124;&quot;string_input&quot;</code> | 对应类型的配置项。 |
| <code>value</code> | <code>boolean&#124;number&#124;string</code> | 操作成功时返回的具体结果数据。 |

### FactionDefinition

<!-- ccb-lua-class:FactionDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6541</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6541)

派系构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

### FactionDefinitionOptions

<!-- ccb-lua-class:FactionDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6520</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6520)

配置派系定义时传入的选项表。

**字段 (19):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | 显示名称（或稳定名称）。 |
| <code>description?</code> | <code>string&#124;LocalizedText</code> | 可读说明文字。 |
| <code>likes?</code> | <code>integer</code> | `likes`的数值。 |
| <code>respects?</code> | <code>integer</code> | `respects`的数值。 |
| <code>trusts?</code> | <code>integer</code> | `trusts`的数值。 |
| <code>known?</code> | <code>boolean</code> | 是否开启已知。 |
| <code>size?</code> | <code>integer</code> | 大小的数值。 |
| <code>power?</code> | <code>integer</code> | 威力的数值。 |
| <code>wealth?</code> | <code>integer</code> | `wealth`的数值。 |
| <code>food_calories?</code> | <code>integer</code> | 食物热量（数值）。 |
| <code>food_vitamins?</code> | <code>table&lt;string, integer&gt;</code> | 食物维生素键值表。 |
| <code>consumes_food?</code> | <code>boolean</code> | 是否开启consumes 食物。 |
| <code>lone_wolf?</code> | <code>boolean</code> | 是否开启`lone_wolf`。 |
| <code>limited_area?</code> | <code>boolean</code> | 是否开启limited 区域。 |
| <code>currency?</code> | <code>string</code> | 货币的名称或 ID。 |
| <code>monster_faction?</code> | <code>string</code> | 怪物派系的名称或 ID。 |
| <code>relations?</code> | <code>table&lt;string, string[]&gt;</code> | `relations`键值表。 |
| <code>price_rules?</code> | <code>NpcPriceRuleOptions[]</code> | 价格规则列表。 |

### FactionMissionDefinition

<!-- ccb-lua-class:FactionMissionDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:5878</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5878)

派系任务构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (17):**

<!-- ccb-lua-function:FactionMissionDefinition.activity -->
#### `FactionMissionDefinition:activity(value)` {#factionmissiondefinition-activity}

设置活动属性，并返回构建器本身以便链式调用。

- **参数**
    - `value`（<code>string</code>）— 要写入的值。
- **返回值**
    - 返回 [<code>FactionMissionDefinition</code>](#factionmissiondefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:FactionMissionDefinition.add_effect -->
#### `FactionMissionDefinition:add_effect(value)` {#factionmissiondefinition-add_effect}

设置添加状态效果属性，并返回构建器本身以便链式调用。

- **参数**
    - `value`（<code>string|LocalizedText</code>）— 要写入的值。
- **返回值**
    - 返回 [<code>FactionMissionDefinition</code>](#factionmissiondefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:FactionMissionDefinition.add_items_possibility -->
#### `FactionMissionDefinition:add_items_possibility(value)` {#factionmissiondefinition-add_items_possibility}

设置添加物品 possibility属性，并返回构建器本身以便链式调用。

- **参数**
    - `value`（<code>string|LocalizedText</code>）— 要写入的值。
- **返回值**
    - 返回 [<code>FactionMissionDefinition</code>](#factionmissiondefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:FactionMissionDefinition.desc -->
#### `FactionMissionDefinition:desc(value)` {#factionmissiondefinition-desc}

设置`desc`属性，并返回构建器本身以便链式调用。

- **参数**
    - `value`（<code>string|LocalizedText</code>）— 要写入的值。
- **返回值**
    - 返回 [<code>FactionMissionDefinition</code>](#factionmissiondefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:FactionMissionDefinition.description -->
#### `FactionMissionDefinition:description(value)` {#factionmissiondefinition-description}

设置说明属性，并返回构建器本身以便链式调用。

- **参数**
    - `value`（<code>string|LocalizedText</code>）— 要写入的值。
- **返回值**
    - 返回 [<code>FactionMissionDefinition</code>](#factionmissiondefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:FactionMissionDefinition.difficulty -->
#### `FactionMissionDefinition:difficulty(value)` {#factionmissiondefinition-difficulty}

设置难度属性，并返回构建器本身以便链式调用。

- **参数**
    - `value`（<code>string</code>）— 要写入的值。
- **返回值**
    - 返回 [<code>FactionMissionDefinition</code>](#factionmissiondefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:FactionMissionDefinition.effect -->
#### `FactionMissionDefinition:effect(value)` {#factionmissiondefinition-effect}

设置状态效果属性，并返回构建器本身以便链式调用。

- **参数**
    - `value`（<code>string|LocalizedText</code>）— 要写入的值。
- **返回值**
    - 返回 [<code>FactionMissionDefinition</code>](#factionmissiondefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:FactionMissionDefinition.effects -->
#### `FactionMissionDefinition:effects(table)` {#factionmissiondefinition-effects}

设置状态效果属性，并返回构建器本身以便链式调用。

- **参数**
    - `table`（<code>(string|LocalizedText)[]</code>）— 表列表。
- **返回值**
    - 返回 [<code>FactionMissionDefinition</code>](#factionmissiondefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:FactionMissionDefinition.footer -->
#### `FactionMissionDefinition:footer(value)` {#factionmissiondefinition-footer}

设置`footer`属性，并返回构建器本身以便链式调用。

- **参数**
    - `value`（<code>string|LocalizedText</code>）— 要写入的值。
- **返回值**
    - 返回 [<code>FactionMissionDefinition</code>](#factionmissiondefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:FactionMissionDefinition.items_label -->
#### `FactionMissionDefinition:items_label(value)` {#factionmissiondefinition-items_label}

设置物品标签属性，并返回构建器本身以便链式调用。

- **参数**
    - `value`（<code>string|LocalizedText</code>）— 要写入的值。
- **返回值**
    - 返回 [<code>FactionMissionDefinition</code>](#factionmissiondefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:FactionMissionDefinition.items_possibilities -->
#### `FactionMissionDefinition:items_possibilities(table)` {#factionmissiondefinition-items_possibilities}

设置物品 possibilities属性，并返回构建器本身以便链式调用。

- **参数**
    - `table`（<code>(string|LocalizedText)[]</code>）— 表列表。
- **返回值**
    - 返回 [<code>FactionMissionDefinition</code>](#factionmissiondefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:FactionMissionDefinition.items_possibility -->
#### `FactionMissionDefinition:items_possibility(value)` {#factionmissiondefinition-items_possibility}

设置物品 possibility属性，并返回构建器本身以便链式调用。

- **参数**
    - `value`（<code>string|LocalizedText</code>）— 要写入的值。
- **返回值**
    - 返回 [<code>FactionMissionDefinition</code>](#factionmissiondefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:FactionMissionDefinition.name -->
#### `FactionMissionDefinition:name(value)` {#factionmissiondefinition-name}

设置名称属性，并返回构建器本身以便链式调用。

- **参数**
    - `value`（<code>string|LocalizedText</code>）— 要写入的值。
- **返回值**
    - 返回 [<code>FactionMissionDefinition</code>](#factionmissiondefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:FactionMissionDefinition.positions -->
#### `FactionMissionDefinition:positions(value)` {#factionmissiondefinition-positions}

设置`positions`属性，并返回构建器本身以便链式调用。

- **参数**
    - `value`（<code>integer</code>）— 要写入的值。
- **返回值**
    - 返回 [<code>FactionMissionDefinition</code>](#factionmissiondefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:FactionMissionDefinition.risk -->
#### `FactionMissionDefinition:risk(value)` {#factionmissiondefinition-risk}

设置`risk`属性，并返回构建器本身以便链式调用。

- **参数**
    - `value`（<code>string</code>）— 要写入的值。
- **返回值**
    - 返回 [<code>FactionMissionDefinition</code>](#factionmissiondefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:FactionMissionDefinition.skill -->
#### `FactionMissionDefinition:skill(value)` {#factionmissiondefinition-skill}

设置技能属性，并返回构建器本身以便链式调用。

- **参数**
    - `value`（<code>string</code>）— 要写入的值。
- **返回值**
    - 返回 [<code>FactionMissionDefinition</code>](#factionmissiondefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:FactionMissionDefinition.time -->
#### `FactionMissionDefinition:time(value)` {#factionmissiondefinition-time}

设置时间属性，并返回构建器本身以便链式调用。

- **参数**
    - `value`（<code>string|LocalizedText</code>）— 要写入的值。
- **返回值**
    - 返回 [<code>FactionMissionDefinition</code>](#factionmissiondefinition) 构建器，可继续链式设置属性。

### FactionMissionDefinitionOptions

<!-- ccb-lua-class:FactionMissionDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:5862</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5862)

配置派系任务定义时传入的选项表。

**字段 (14):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name</code> | <code>string&#124;LocalizedText</code> | 显示名称（或稳定名称）。 |
| <code>desc</code> | <code>string&#124;LocalizedText</code> | `desc`（支持多语言翻译）。 |
| <code>description?</code> | <code>string&#124;LocalizedText</code> | 可读说明文字。 |
| <code>skill?</code> | <code>string</code> | 技能的名称或 ID。 |
| <code>difficulty?</code> | <code>string</code> | 难度的名称或 ID。 |
| <code>risk?</code> | <code>string</code> | `risk`的名称或 ID。 |
| <code>activity?</code> | <code>string</code> | 活动的名称或 ID。 |
| <code>time?</code> | <code>string&#124;LocalizedText</code> | 时间（支持多语言翻译）。 |
| <code>positions?</code> | <code>integer</code> | `positions`的数值。 |
| <code>items_label?</code> | <code>string&#124;LocalizedText</code> | 物品标签（支持多语言翻译）。 |
| <code>items_possibilities?</code> | <code>(string&#124;LocalizedText)[]</code> | 物品 possibilities列表。 |
| <code>effects?</code> | <code>(string&#124;LocalizedText)[]</code> | 状态效果列表。 |
| <code>footer?</code> | <code>string&#124;LocalizedText</code> | `footer`（支持多语言翻译）。 |

### FaultDefinition

<!-- ccb-lua-class:FaultDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4737</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4737)

故障构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (3):**

<!-- ccb-lua-function:FaultDefinition.block_fault -->
#### `FaultDefinition:block_fault(fault_id)` {#faultdefinition-block_fault}

设置格挡故障属性，并返回构建器本身以便链式调用。

- **参数**
    - `fault_id`（<code>string</code>）— 故障 ID。
- **返回值**
    - 返回 [<code>FaultDefinition</code>](#faultdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:FaultDefinition.fix -->
#### `FaultDefinition:fix(fix_id)` {#faultdefinition-fix}

设置`fix`属性，并返回构建器本身以便链式调用。

- **参数**
    - `fix_id`（<code>string</code>）— `fix_id`的名称或 ID。
- **返回值**
    - 返回 [<code>FaultDefinition</code>](#faultdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:FaultDefinition.flag -->
#### `FaultDefinition:flag(flag_id)` {#faultdefinition-flag}

设置标记属性，并返回构建器本身以便链式调用。

- **参数**
    - `flag_id`（<code>string</code>）— 标记 ID。
- **返回值**
    - 返回 [<code>FaultDefinition</code>](#faultdefinition) 构建器，可继续链式设置属性。

### FaultDefinitionOptions

<!-- ccb-lua-class:FaultDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4718</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4718)

配置故障定义时传入的选项表。

**字段 (17):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>fault_type</code> | <code>string</code> | 故障类型的名称或 ID。 |
| <code>name</code> | <code>string</code> | 显示名称（或稳定名称）。 |
| <code>description?</code> | <code>string</code> | 可读说明文字。 |
| <code>item_prefix?</code> | <code>string</code> | 物品前缀的名称或 ID。 |
| <code>item_suffix?</code> | <code>string</code> | 物品 suffix的名称或 ID。 |
| <code>message?</code> | <code>string</code> | 面向读者的说明文字。 |
| <code>color?</code> | <code>string</code> | 显示颜色名。 |
| <code>price_modifier?</code> | <code>number</code> | 价格修正值（数值）。 |
| <code>degradation_mod?</code> | <code>integer</code> | 衰减 Mod的数值。 |
| <code>instant_damage?</code> | <code>integer</code> | instant 伤害的数值。 |
| <code>contact_area_mod?</code> | <code>number</code> | 接触区域 Mod的数值。 |
| <code>rolling_resistance_mod?</code> | <code>number</code> | rolling 抗性 Mod的数值。 |
| <code>vehicle_move_penalty_mod?</code> | <code>integer</code> | 载具移动惩罚 Mod的数值。 |
| <code>encumbrance_mod_flat?</code> | <code>integer</code> | 累赘度 Mod flat的数值。 |
| <code>encumbrance_mod_mult?</code> | <code>number</code> | 累赘度 Mod mult的数值。 |
| <code>affected_by_degradation?</code> | <code>boolean</code> | 是否开启affected 按衰减。 |

### FaultFixDefinition

<!-- ccb-lua-class:FaultFixDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4761</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4761)

故障 fix构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (3):**

<!-- ccb-lua-function:FaultFixDefinition.adds_fault -->
#### `FaultFixDefinition:adds_fault(fault_id)` {#faultfixdefinition-adds_fault}

设置adds 故障属性，并返回构建器本身以便链式调用。

- **参数**
    - `fault_id`（<code>string</code>）— 故障 ID。
- **返回值**
    - 返回 [<code>FaultFixDefinition</code>](#faultfixdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:FaultFixDefinition.removes_fault -->
#### `FaultFixDefinition:removes_fault(fault_id)` {#faultfixdefinition-removes_fault}

设置removes 故障属性，并返回构建器本身以便链式调用。

- **参数**
    - `fault_id`（<code>string</code>）— 故障 ID。
- **返回值**
    - 返回 [<code>FaultFixDefinition</code>](#faultfixdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:FaultFixDefinition.requires_skill -->
#### `FaultFixDefinition:requires_skill(skill_id, level)` {#faultfixdefinition-requires_skill}

设置需要技能属性，并返回构建器本身以便链式调用。

- **参数**
    - `skill_id`（<code>string</code>）— 技能 ID。
    - `level`（<code>integer</code>）— 等级的数值。
- **返回值**
    - 返回 [<code>FaultFixDefinition</code>](#faultfixdefinition) 构建器，可继续链式设置属性。

### FaultFixDefinitionOptions

<!-- ccb-lua-class:FaultFixDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4753</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4753)

配置故障 fix 定义时传入的选项表。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name</code> | <code>string</code> | 显示名称（或稳定名称）。 |
| <code>success_msg?</code> | <code>string</code> | 成功消息的名称或 ID。 |
| <code>time_seconds?</code> | <code>integer</code> | 时间 seconds的数值。 |
| <code>mod_damage?</code> | <code>integer</code> | Mod 伤害的数值。 |
| <code>mod_degradation?</code> | <code>integer</code> | Mod 衰减的数值。 |

### FaultGroupDefinition

<!-- ccb-lua-class:FaultGroupDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3628</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3628)

故障分组构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (1):**

<!-- ccb-lua-function:FaultGroupDefinition.fault -->
#### `FaultGroupDefinition:fault(fault_id, weight)` {#faultgroupdefinition-fault}

设置故障属性，并返回构建器本身以便链式调用。

- **参数**
    - `fault_id`（<code>string</code>）— 故障 ID。
    - `weight`（<code>integer</code>）— 重量（数值）。
- **返回值**
    - 返回 [<code>FaultGroupDefinition</code>](#faultgroupdefinition) 构建器，可继续链式设置属性。

### FaultGroupDefinitionOptions

<!-- ccb-lua-class:FaultGroupDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3625</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3625)

配置故障分组定义时传入的选项表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

### FieldTypeDefinition

<!-- ccb-lua-class:FieldTypeDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2785</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2785)

场类型构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (4):**

<!-- ccb-lua-function:FieldTypeDefinition.block_monster -->
#### `FieldTypeDefinition:block_monster(monster_id)` {#fieldtypedefinition-block_monster}

设置格挡怪物属性，并返回构建器本身以便链式调用。

- **参数**
    - `monster_id`（<code>string</code>）— 怪物 ID。
- **返回值**
    - 返回 [<code>FieldTypeDefinition</code>](#fieldtypedefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:FieldTypeDefinition.effect -->
#### `FieldTypeDefinition:effect(one_based_intensity, options)` {#fieldtypedefinition-effect}

设置状态效果属性，并返回构建器本身以便链式调用。

- **参数**
    - `one_based_intensity`（<code>integer</code>）— one based 强度的数值。
    - `options`（[<code>FieldEffectOptions</code>](class-index.md#fieldeffectoptions)）— 配置选项表。
- **返回值**
    - 返回 [<code>FieldTypeDefinition</code>](#fieldtypedefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:FieldTypeDefinition.immune_monster -->
#### `FieldTypeDefinition:immune_monster(monster_id)` {#fieldtypedefinition-immune_monster}

设置immune 怪物属性，并返回构建器本身以便链式调用。

- **参数**
    - `monster_id`（<code>string</code>）— 怪物 ID。
- **返回值**
    - 返回 [<code>FieldTypeDefinition</code>](#fieldtypedefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:FieldTypeDefinition.intensity -->
#### `FieldTypeDefinition:intensity(options)` {#fieldtypedefinition-intensity}

设置强度属性，并返回构建器本身以便链式调用。

- **参数**
    - `options`（[<code>FieldIntensityOptions</code>](class-index.md#fieldintensityoptions)）— 配置选项表。
- **返回值**
    - 返回 [<code>FieldTypeDefinition</code>](#fieldtypedefinition) 构建器，可继续链式设置属性。

### FieldTypeDefinitionOptions

<!-- ccb-lua-class:FieldTypeDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2758</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2758)

配置场类型定义时传入的选项表。

**字段 (25):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>underwater_age_speedup_turns?</code> | <code>integer</code> | underwater 年龄 speedup 回合数（数值）。 |
| <code>outdoor_age_speedup_turns?</code> | <code>integer</code> | outdoor 年龄 speedup 回合数（数值）。 |
| <code>decay_amount_factor?</code> | <code>integer</code> | decay 数量系数（数值）。 |
| <code>percent_spread?</code> | <code>integer</code> | 百分比扩散的数值。 |
| <code>gas_absorption_turns?</code> | <code>integer</code> | gas absorption 回合数（数值）。 |
| <code>priority?</code> | <code>integer</code> | 优先级的数值。 |
| <code>half_life_turns?</code> | <code>integer</code> | half life 回合数（数值）。 |
| <code>phase?</code> | <code>&#x27;null&#x27;&#124;&#x27;solid&#x27;&#124;&#x27;liquid&#x27;&#124;&#x27;gas&#x27;&#124;&#x27;plasma&#x27;</code> | 对应阶段的配置项。 |
| <code>description_affix?</code> | <code>&#x27;in&#x27;&#124;&#x27;covered_in&#x27;&#124;&#x27;on&#x27;&#124;&#x27;under&#x27;&#124;&#x27;illuminated_by&#x27;</code> | 对应说明 affix的配置项。 |
| <code>wandering_field?</code> | <code>string</code> | wandering 场的名称或 ID。 |
| <code>looks_like?</code> | <code>string</code> | 外观类似的名称或 ID。 |
| <code>splattering?</code> | <code>boolean</code> | 是否开启`splattering`。 |
| <code>has_fire?</code> | <code>boolean</code> | 控制是否拥有火焰。 |
| <code>has_acid?</code> | <code>boolean</code> | 控制是否拥有 acid。 |
| <code>has_electricity?</code> | <code>boolean</code> | 控制是否拥有 electricity。 |
| <code>has_fume?</code> | <code>boolean</code> | 控制是否拥有 fume。 |
| <code>moppable?</code> | <code>boolean</code> | 是否开启`moppable`。 |
| <code>accelerated_decay?</code> | <code>boolean</code> | 是否开启`accelerated_decay`。 |
| <code>display_items?</code> | <code>boolean</code> | 是否开启显示物品。 |
| <code>display_field?</code> | <code>boolean</code> | 是否开启显示场。 |
| <code>linear_half_life?</code> | <code>boolean</code> | 是否开启`linear_half_life`。 |
| <code>indestructible?</code> | <code>boolean</code> | 是否开启`indestructible`。 |
| <code>mopsafe?</code> | <code>boolean</code> | 是否开启`mopsafe`。 |
| <code>decrease_intensity_on_contact?</code> | <code>boolean</code> | 是否开启decrease 强度在接触。 |

### ForestBiomeComponentDefinition

<!-- ccb-lua-class:ForestBiomeComponentDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:5801</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5801)

森林生物群系材料构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (4):**

<!-- ccb-lua-function:ForestBiomeComponentDefinition.add_type -->
#### `ForestBiomeComponentDefinition:add_type(ter_furn_id, weight)` {#forestbiomecomponentdefinition-add_type}

设置添加类型属性，并返回构建器本身以便链式调用。

- **参数**
    - `ter_furn_id`（<code>string</code>）— 地形家具 ID。
    - `weight`（<code>integer</code>）— 重量（数值）。
- **返回值**
    - 返回 [<code>ForestBiomeComponentDefinition</code>](#forestbiomecomponentdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:ForestBiomeComponentDefinition.chance -->
#### `ForestBiomeComponentDefinition:chance(value)` {#forestbiomecomponentdefinition-chance}

设置概率属性，并返回构建器本身以便链式调用。

- **参数**
    - `value`（<code>integer</code>）— 要写入的值。
- **返回值**
    - 返回 [<code>ForestBiomeComponentDefinition</code>](#forestbiomecomponentdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:ForestBiomeComponentDefinition.sequence -->
#### `ForestBiomeComponentDefinition:sequence(value)` {#forestbiomecomponentdefinition-sequence}

设置`sequence`属性，并返回构建器本身以便链式调用。

- **参数**
    - `value`（<code>integer</code>）— 要写入的值。
- **返回值**
    - 返回 [<code>ForestBiomeComponentDefinition</code>](#forestbiomecomponentdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:ForestBiomeComponentDefinition.type -->
#### `ForestBiomeComponentDefinition:type(ter_furn_id, weight)` {#forestbiomecomponentdefinition-type}

设置类型属性，并返回构建器本身以便链式调用。

- **参数**
    - `ter_furn_id`（<code>string</code>）— 地形家具 ID。
    - `weight`（<code>integer</code>）— 重量（数值）。
- **返回值**
    - 返回 [<code>ForestBiomeComponentDefinition</code>](#forestbiomecomponentdefinition) 构建器，可继续链式设置属性。

### ForestBiomeComponentDefinitionOptions

<!-- ccb-lua-class:ForestBiomeComponentDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:5795</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5795)

配置森林生物群系材料定义时传入的选项表。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>chance?</code> | <code>integer</code> | 概率的数值。 |
| <code>sequence?</code> | <code>integer</code> | `sequence`的数值。 |
| <code>types?</code> | <code>PlatformWeightedEntry[]</code> | 类型列表。 |

### ForestBiomeMapgenDefinition

<!-- ccb-lua-class:ForestBiomeMapgenDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6057</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6057)

森林生物群系地图生成构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (14):**

<!-- ccb-lua-function:ForestBiomeMapgenDefinition.add_component -->
#### `ForestBiomeMapgenDefinition:add_component(value)` {#forestbiomemapgendefinition-add_component}

设置添加材料属性，并返回构建器本身以便链式调用。

- **参数**
    - `value`（<code>string</code>）— 要写入的值。
- **返回值**
    - 返回 [<code>ForestBiomeMapgenDefinition</code>](#forestbiomemapgendefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:ForestBiomeMapgenDefinition.add_groundcover -->
#### `ForestBiomeMapgenDefinition:add_groundcover(ter_id, weight)` {#forestbiomemapgendefinition-add_groundcover}

设置添加 groundcover属性，并返回构建器本身以便链式调用。

- **参数**
    - `ter_id`（<code>string</code>）— 地形 ID。
    - `weight`（<code>integer</code>）— 重量（数值）。
- **返回值**
    - 返回 [<code>ForestBiomeMapgenDefinition</code>](#forestbiomemapgendefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:ForestBiomeMapgenDefinition.add_terrain -->
#### `ForestBiomeMapgenDefinition:add_terrain(value)` {#forestbiomemapgendefinition-add_terrain}

设置添加地形属性，并返回构建器本身以便链式调用。

- **参数**
    - `value`（<code>string</code>）— 要写入的值。
- **返回值**
    - 返回 [<code>ForestBiomeMapgenDefinition</code>](#forestbiomemapgendefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:ForestBiomeMapgenDefinition.add_terrain_furniture -->
#### `ForestBiomeMapgenDefinition:add_terrain_furniture(ter_id, chance, furniture_table)` {#forestbiomemapgendefinition-add_terrain_furniture}

设置添加地形家具属性，并返回构建器本身以便链式调用。

- **参数**
    - `ter_id`（<code>string</code>）— 地形 ID。
    - `chance`（<code>integer</code>）— 概率的数值。
    - `furniture_table`（<code>PlatformWeightedEntry[]</code>）— 家具表列表。
- **返回值**
    - 返回 [<code>ForestBiomeMapgenDefinition</code>](#forestbiomemapgendefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:ForestBiomeMapgenDefinition.component -->
#### `ForestBiomeMapgenDefinition:component(value)` {#forestbiomemapgendefinition-component}

设置材料属性，并返回构建器本身以便链式调用。

- **参数**
    - `value`（<code>string</code>）— 要写入的值。
- **返回值**
    - 返回 [<code>ForestBiomeMapgenDefinition</code>](#forestbiomemapgendefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:ForestBiomeMapgenDefinition.components -->
#### `ForestBiomeMapgenDefinition:components(table)` {#forestbiomemapgendefinition-components}

设置材料属性，并返回构建器本身以便链式调用。

- **参数**
    - `table`（<code>string[]</code>）— 表列表。
- **返回值**
    - 返回 [<code>ForestBiomeMapgenDefinition</code>](#forestbiomemapgendefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:ForestBiomeMapgenDefinition.groundcover -->
#### `ForestBiomeMapgenDefinition:groundcover(ter_id, weight)` {#forestbiomemapgendefinition-groundcover}

设置`groundcover`属性，并返回构建器本身以便链式调用。

- **参数**
    - `ter_id`（<code>string|PlatformWeightedEntry[]</code>）— 地形 ID列表。
    - `weight`（<code>integer</code>，可选）— 重量（数值）。
- **返回值**
    - 返回 [<code>ForestBiomeMapgenDefinition</code>](#forestbiomemapgendefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:ForestBiomeMapgenDefinition.item_group -->
#### `ForestBiomeMapgenDefinition:item_group(value)` {#forestbiomemapgendefinition-item_group}

设置物品分组属性，并返回构建器本身以便链式调用。

- **参数**
    - `value`（<code>string</code>）— 要写入的值。
- **返回值**
    - 返回 [<code>ForestBiomeMapgenDefinition</code>](#forestbiomemapgendefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:ForestBiomeMapgenDefinition.item_group_chance -->
#### `ForestBiomeMapgenDefinition:item_group_chance(value)` {#forestbiomemapgendefinition-item_group_chance}

设置物品分组概率属性，并返回构建器本身以便链式调用。

- **参数**
    - `value`（<code>integer</code>）— 要写入的值。
- **返回值**
    - 返回 [<code>ForestBiomeMapgenDefinition</code>](#forestbiomemapgendefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:ForestBiomeMapgenDefinition.item_spawn_iterations -->
#### `ForestBiomeMapgenDefinition:item_spawn_iterations(value)` {#forestbiomemapgendefinition-item_spawn_iterations}

设置物品生成 iterations属性，并返回构建器本身以便链式调用。

- **参数**
    - `value`（<code>integer</code>）— 要写入的值。
- **返回值**
    - 返回 [<code>ForestBiomeMapgenDefinition</code>](#forestbiomemapgendefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:ForestBiomeMapgenDefinition.sparseness_adjacency_factor -->
#### `ForestBiomeMapgenDefinition:sparseness_adjacency_factor(value)` {#forestbiomemapgendefinition-sparseness_adjacency_factor}

设置sparseness adjacency 系数属性，并返回构建器本身以便链式调用。

- **参数**
    - `value`（<code>integer</code>）— 要写入的值。
- **返回值**
    - 返回 [<code>ForestBiomeMapgenDefinition</code>](#forestbiomemapgendefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:ForestBiomeMapgenDefinition.terrain -->
#### `ForestBiomeMapgenDefinition:terrain(value)` {#forestbiomemapgendefinition-terrain}

设置地形属性，并返回构建器本身以便链式调用。

- **参数**
    - `value`（<code>string</code>）— 要写入的值。
- **返回值**
    - 返回 [<code>ForestBiomeMapgenDefinition</code>](#forestbiomemapgendefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:ForestBiomeMapgenDefinition.terrain_furniture -->
#### `ForestBiomeMapgenDefinition:terrain_furniture(ter_id, chance, furniture_table)` {#forestbiomemapgendefinition-terrain_furniture}

设置地形家具属性，并返回构建器本身以便链式调用。

- **参数**
    - `ter_id`（<code>string|table&lt;string, {chance: integer, furniture: PlatformWeightedEntry[]}&gt;</code>）— 指定地形 ID。
    - `chance`（<code>integer</code>，可选）— 概率的数值。
    - `furniture_table`（<code>PlatformWeightedEntry[]</code>，可选）— 家具表列表。
- **返回值**
    - 返回 [<code>ForestBiomeMapgenDefinition</code>](#forestbiomemapgendefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:ForestBiomeMapgenDefinition.terrains -->
#### `ForestBiomeMapgenDefinition:terrains(table)` {#forestbiomemapgendefinition-terrains}

设置地形属性，并返回构建器本身以便链式调用。

- **参数**
    - `table`（<code>string[]</code>）— 表列表。
- **返回值**
    - 返回 [<code>ForestBiomeMapgenDefinition</code>](#forestbiomemapgendefinition) 构建器，可继续链式设置属性。

### ForestBiomeMapgenDefinitionOptions

<!-- ccb-lua-class:ForestBiomeMapgenDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6046</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6046)

配置森林生物群系地图生成定义时传入的选项表。

**字段 (9):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>sparseness_adjacency_factor?</code> | <code>integer</code> | sparseness adjacency 系数（数值）。 |
| <code>item_group?</code> | <code>string</code> | 物品分组的名称或 ID。 |
| <code>item_group_chance?</code> | <code>integer</code> | 物品分组概率的数值。 |
| <code>item_spawn_iterations?</code> | <code>integer</code> | 物品生成 iterations的数值。 |
| <code>terrains?</code> | <code>string[]</code> | 地形列表。 |
| <code>components?</code> | <code>string[]</code> | 材料列表。 |
| <code>groundcover?</code> | <code>PlatformWeightedEntry[]</code> | `groundcover`列表。 |
| <code>terrain_furniture?</code> | <code>table&lt;string, {chance: integer, furniture: PlatformWeightedEntry[]}&gt;</code> | 地形家具键值表。 |

### FurnitureDefinition

<!-- ccb-lua-class:FurnitureDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4649</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4649)

家具构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (2):**

<!-- ccb-lua-function:FurnitureDefinition.flag -->
#### `FurnitureDefinition:flag(flag_id)` {#furnituredefinition-flag}

设置标记属性，并返回构建器本身以便链式调用。

- **参数**
    - `flag_id`（<code>string</code>）— 标记 ID。
- **返回值**
    - 返回 [<code>FurnitureDefinition</code>](#furnituredefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:FurnitureDefinition.on_examine -->
#### `FurnitureDefinition:on_examine(handler_id)` {#furnituredefinition-on_examine}

设置在查看属性，并返回构建器本身以便链式调用。

- **参数**
    - `handler_id`（<code>string</code>）— 通过 `ccb.runtime.handler` 注册的回调名。
- **返回值**
    - 返回 [<code>FurnitureDefinition</code>](#furnituredefinition) 构建器，可继续链式设置属性。

### FurnitureDefinitionOptions

<!-- ccb-lua-class:FurnitureDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4622</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4622)

配置家具定义时传入的选项表。

**字段 (25):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name</code> | <code>string&#124;LocalizedText</code> | 显示名称（或稳定名称）。 |
| <code>description?</code> | <code>string&#124;LocalizedText</code> | 可读说明文字。 |
| <code>color</code> | <code>string</code> | 显示颜色名。 |
| <code>color_grading_mask?</code> | [<code>CcbMapColorGradingMask</code>](services-world.md#ccbmapcolorgradingmask) | 对应颜色分级遮罩的配置项。 |
| <code>symbol</code> | <code>string</code> | 在地图或列表中显示的单个字符符号（物品未填时默认 `?`）。 |
| <code>looks_like?</code> | <code>string</code> | 外观类似的名称或 ID。 |
| <code>coverage?</code> | <code>integer</code> | 覆盖率的数值。 |
| <code>move_cost_mod?</code> | <code>integer</code> | 移动消耗 Mod的数值。 |
| <code>required_str?</code> | <code>integer</code> | 必填字符串的数值。 |
| <code>light_emitted?</code> | <code>integer</code> | 光照 emitted的数值。 |
| <code>comfort?</code> | <code>integer</code> | 舒适度的数值。 |
| <code>max_volume_ml?</code> | <code>integer</code> | 最大体积毫升的数值。 |
| <code>mass_grams?</code> | <code>integer</code> | 重量 grams的数值。 |
| <code>keg_capacity_ml?</code> | <code>integer</code> | keg 容量毫升的数值。 |
| <code>transparent?</code> | <code>boolean</code> | 是否开启透明。 |
| <code>open?</code> | <code>string</code> | 打开的名称或 ID。 |
| <code>close?</code> | <code>string</code> | 关闭的名称或 ID。 |
| <code>lockpick_result?</code> | <code>string</code> | lockpick 结果的名称或 ID。 |
| <code>crafting_pseudo_item?</code> | <code>string</code> | 制作 pseudo 物品的名称或 ID。 |
| <code>deployed_item?</code> | <code>string</code> | deployed 物品的名称或 ID。 |
| <code>builtin_examine?</code> | <code>string</code> | builtin 查看的名称或 ID。 |
| <code>surgery_skill_multiplier?</code> | <code>number</code> | surgery 技能倍率的数值。 |
| <code>bash?</code> | [<code>TileBashOptions</code>](class-index.md#tilebashoptions) | 对应钝击的配置项。 |
| <code>deconstruct_drops?</code> | <code>string</code> | deconstruct 掉落的名称或 ID。 |

### GateDefinition

<!-- ccb-lua-class:GateDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4710</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4710)

`Gate`构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (1):**

<!-- ccb-lua-function:GateDefinition.wall -->
#### `GateDefinition:wall(terrain_id)` {#gatedefinition-wall}

设置墙体属性，并返回构建器本身以便链式调用。

- **参数**
    - `terrain_id`（<code>string</code>）— 地形 ID。
- **返回值**
    - 返回 [<code>GateDefinition</code>](#gatedefinition) 构建器，可继续链式设置属性。

### GateDefinitionOptions

<!-- ccb-lua-class:GateDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4699</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4699)

配置gate 定义时传入的选项表。

**字段 (9):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>door</code> | <code>string</code> | `door`的名称或 ID。 |
| <code>floor</code> | <code>string</code> | `floor`的名称或 ID。 |
| <code>pull_message?</code> | <code>string</code> | pull 消息的名称或 ID。 |
| <code>open_message?</code> | <code>string</code> | 打开消息的名称或 ID。 |
| <code>close_message?</code> | <code>string</code> | 关闭消息的名称或 ID。 |
| <code>fail_message?</code> | <code>string</code> | 失败消息的名称或 ID。 |
| <code>moves?</code> | <code>integer</code> | 耗时的数值。 |
| <code>bashing_damage?</code> | <code>integer</code> | bashing 伤害的数值。 |

### HarvestDefinition

<!-- ccb-lua-class:HarvestDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2396</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2396)

收获构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (3):**

<!-- ccb-lua-function:HarvestDefinition.drop -->
#### `HarvestDefinition:drop(options)` {#harvestdefinition-drop}

设置丢弃属性，并返回构建器本身以便链式调用。

- **参数**
    - `options`（[<code>HarvestDropOptions</code>](class-index.md#harvestdropoptions)）— 配置选项表。
- **返回值**
    - 返回 [<code>HarvestDefinition</code>](#harvestdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:HarvestDefinition.item_fault -->
#### `HarvestDefinition:item_fault(output, fault_id)` {#harvestdefinition-item_fault}

设置物品故障属性，并返回构建器本身以便链式调用。

- **参数**
    - `output`（<code>string</code>）— 输出的名称或 ID。
    - `fault_id`（<code>string</code>）— 故障 ID。
- **返回值**
    - 返回 [<code>HarvestDefinition</code>](#harvestdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:HarvestDefinition.item_flag -->
#### `HarvestDefinition:item_flag(output, flag_id)` {#harvestdefinition-item_flag}

设置物品标记属性，并返回构建器本身以便链式调用。

- **参数**
    - `output`（<code>string</code>）— 输出的名称或 ID。
    - `flag_id`（<code>string</code>）— 标记 ID。
- **返回值**
    - 返回 [<code>HarvestDefinition</code>](#harvestdefinition) 构建器，可继续链式设置属性。

### HarvestDefinitionOptions

<!-- ccb-lua-class:HarvestDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2380</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2380)

配置收获定义时传入的选项表。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>message?</code> | <code>string</code> | 面向读者的说明文字。 |
| <code>leftovers?</code> | <code>string</code> | `leftovers`的名称或 ID。 |
| <code>butchery_requirements?</code> | <code>string</code> | 屠宰材料需求的名称或 ID。 |

### HarvestDropTypeDefinition

<!-- ccb-lua-class:HarvestDropTypeDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2372</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2372)

收获丢弃类型构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (1):**

<!-- ccb-lua-function:HarvestDropTypeDefinition.skill -->
#### `HarvestDropTypeDefinition:skill(skill_id)` {#harvestdroptypedefinition-skill}

设置技能属性，并返回构建器本身以便链式调用。

- **参数**
    - `skill_id`（<code>string</code>）— 技能 ID。
- **返回值**
    - 返回 [<code>HarvestDropTypeDefinition</code>](#harvestdroptypedefinition) 构建器，可继续链式设置属性。

### HarvestDropTypeDefinitionOptions

<!-- ccb-lua-class:HarvestDropTypeDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2361</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2361)

配置收获丢弃类型定义时传入的选项表。

**字段 (9):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>field_dress_success?</code> | <code>string</code> | 场 dress 成功的名称或 ID。 |
| <code>field_dress_failure?</code> | <code>string</code> | 场 dress 失败的名称或 ID。 |
| <code>butcher_success?</code> | <code>string</code> | butcher 成功的名称或 ID。 |
| <code>butcher_failure?</code> | <code>string</code> | butcher 失败的名称或 ID。 |
| <code>dissect_success?</code> | <code>string</code> | dissect 成功的名称或 ID。 |
| <code>dissect_failure?</code> | <code>string</code> | dissect 失败的名称或 ID。 |
| <code>item_group?</code> | <code>boolean</code> | 是否开启物品分组。 |
| <code>dissect_only?</code> | <code>boolean</code> | 是否开启dissect 仅。 |

### HelpTopicDefinition

<!-- ccb-lua-class:HelpTopicDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4163</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4163)

help 对话主题构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (1):**

<!-- ccb-lua-function:HelpTopicDefinition.paragraph -->
#### `HelpTopicDefinition:paragraph(text)` {#helptopicdefinition-paragraph}

设置`paragraph`属性，并返回构建器本身以便链式调用。

- **参数**
    - `text`（<code>string|LocalizedText</code>）— 要显示或处理的文本。
- **返回值**
    - 返回 [<code>HelpTopicDefinition</code>](#helptopicdefinition) 构建器，可继续链式设置属性。

### HelpTopicDefinitionOptions

<!-- ccb-lua-class:HelpTopicDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4158</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4158)

配置help 对话主题定义时传入的选项表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>title</code> | <code>string&#124;LocalizedText</code> | 标题（支持多语言翻译）。 |
| <code>order?</code> | <code>integer</code> | 顺序的数值。 |

### HitRangeDefinition

<!-- ccb-lua-class:HitRangeDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3502</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3502)

命中范围构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>&#x27;global&#x27;</code> | 唯一标识 ID。 |

### HitRangeDefinitionOptions

<!-- ccb-lua-class:HitRangeDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3499</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3499)

配置命中范围定义时传入的选项表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>even_good</code> | <code>integer[]</code> | `even_good`列表。 |

### ItemActionDefinition

<!-- ccb-lua-class:ItemActionDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2211</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2211)

物品动作构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

### ItemActionDefinitionOptions

<!-- ccb-lua-class:ItemActionDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2207</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2207)

配置物品动作定义时传入的选项表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | 显示名称（或稳定名称）。 |

### ItemAmmunitionDefinitionOptions

<!-- ccb-lua-class:ItemAmmunitionDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:1367</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L1367)

配置物品弹药定义时传入的选项表。

**字段 (7):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>type</code> | <code>string</code> | 类型的名称或 ID。 |
| <code>count?</code> | <code>integer</code> | 数量。 |
| <code>stack_size?</code> | <code>integer</code> | stack 大小的数值。 |
| <code>damage?</code> | <code>ItemDamageEntry[]</code> | 伤害列表。 |
| <code>dispersion?</code> | <code>integer</code> | 散布的数值。 |
| <code>loudness?</code> | <code>integer</code> | `loudness`的数值。 |
| <code>recovery_chance?</code> | <code>integer</code> | recovery 概率的数值。 |

### ItemCategoryDefinition

<!-- ccb-lua-class:ItemCategoryDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6396</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6396)

物品分类构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (1):**

<!-- ccb-lua-function:ItemCategoryDefinition.priority_zone -->
#### `ItemCategoryDefinition:priority_zone(zone_id, flags, filthy)` {#itemcategorydefinition-priority_zone}

设置优先级区域属性，并返回构建器本身以便链式调用。

- **参数**
    - `zone_id`（<code>string</code>）— 区域 ID。
    - `flags`（<code>string[]</code>）— 标志名列表。
    - `filthy`（<code>boolean</code>，可选）— 是否开启`filthy`。
- **返回值**
    - 返回 [<code>ItemCategoryDefinition</code>](#itemcategorydefinition) 构建器，可继续链式设置属性。

### ItemCategoryDefinitionOptions

<!-- ccb-lua-class:ItemCategoryDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6388</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6388)

配置物品分类定义时传入的选项表。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>header?</code> | <code>string&#124;LocalizedText</code> | `header`（支持多语言翻译）。 |
| <code>noun?</code> | <code>string&#124;LocalizedText</code> | `noun`（支持多语言翻译）。 |
| <code>sort_rank?</code> | <code>integer</code> | `sort_rank`的数值。 |
| <code>spawn_rate?</code> | <code>number</code> | 生成倍率的数值。 |
| <code>zone?</code> | <code>string</code> | 区域的名称或 ID。 |

### ItemDefinitionOptions

<!-- ccb-lua-class:ItemDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:1125</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L1125)

新建物品时的基础配置表（`id` 必填，`symbol` 默认 `?`，`name` 省略时取 `id`）。

**字段 (48):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>abstract?</code> | <code>boolean</code> | 是否开启抽象基类。 |
| <code>copy_from?</code> | <code>string</code> | 复制起始的名称或 ID。 |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | 显示名称（或稳定名称）。 |
| <code>description?</code> | <code>string&#124;LocalizedText</code> | 可读说明文字。 |
| <code>symbol?</code> | <code>string</code> | 在地图或列表中显示的单个字符符号（物品未填时默认 `?`）。 |
| <code>color?</code> | <code>string</code> | 显示颜色名。 |
| <code>color_grading_mask?</code> | [<code>CcbColorGradingMask</code>](services-world.md#ccbcolorgradingmask) | 对应颜色分级遮罩的配置项。 |
| <code>category?</code> | <code>string</code> | 分类的名称或 ID。 |
| <code>looks_like?</code> | <code>string</code> | 外观类似的名称或 ID。 |
| <code>ascii_picture?</code> | <code>string</code> | 字符画 picture的名称或 ID。 |
| <code>snippet_category?</code> | <code>string</code> | 文本片段分类的名称或 ID。 |
| <code>variant_kind?</code> | <code>&#x27;generic&#x27;&#124;&#x27;gun&#x27;&#124;&#x27;drug&#x27;</code> | 对应变体类型的配置项。 |
| <code>melee_to_hit?</code> | <code>integer</code> | 近战到命中的数值。 |
| <code>melee_accuracy?</code> | [<code>ItemMeleeAccuracyOptions</code>](class-index.md#itemmeleeaccuracyoptions) | 对应近战 accuracy的配置项。 |
| <code>electronic_size_kb?</code> | <code>integer</code> | electronic 大小 kb的数值。 |
| <code>countdown_turns?</code> | <code>integer</code> | countdown 回合数（数值）。 |
| <code>stackable?</code> | <code>boolean</code> | 是否开启`stackable`。 |
| <code>stack_size?</code> | <code>integer</code> | stack 大小的数值。 |
| <code>light?</code> | <code>integer</code> | 光照的数值。 |
| <code>max_worn?</code> | <code>integer</code> | 最大 worn的数值。 |
| <code>insulation?</code> | <code>number</code> | 隔热的数值。 |
| <code>display_type?</code> | <code>&#x27;DEFAULT&#x27;&#124;&#x27;BY_WEIGHT&#x27;&#124;&#x27;BY_VOLUME&#x27;&#124;&#x27;BY_LENGTH&#x27;</code> | 对应显示类型的配置项。 |
| <code>phase?</code> | <code>&#x27;null&#x27;&#124;&#x27;solid&#x27;&#124;&#x27;liquid&#x27;&#124;&#x27;gas&#x27;&#124;&#x27;plasma&#x27;</code> | 对应阶段的配置项。 |
| <code>fall_damage_reduction?</code> | <code>integer</code> | fall 伤害 reduction的数值。 |
| <code>repair_like?</code> | <code>string</code> | 修理类似的名称或 ID。 |
| <code>source_monster?</code> | <code>string</code> | 来源怪物的名称或 ID。 |
| <code>capture_capacity?</code> | <code>&#x27;TINY&#x27;&#124;&#x27;SMALL&#x27;&#124;&#x27;MEDIUM&#x27;&#124;&#x27;LARGE&#x27;&#124;&#x27;HUGE&#x27;</code> | 对应capture 容量的配置项。 |
| <code>field_emissions?</code> | <code>string[]</code> | 场 emissions列表。 |
| <code>repair_materials?</code> | <code>string[]</code> | 修理材质列表。 |
| <code>expand_snippets?</code> | <code>boolean</code> | 是否开启展开文本片段。 |
| <code>techniques?</code> | <code>string[]</code> | `techniques`列表。 |
| <code>remove_techniques?</code> | <code>string[]</code> | 移除 techniques列表。 |
| <code>weapon_categories?</code> | <code>string[]</code> | 武器分类列表。 |
| <code>replace_qualities?</code> | <code>boolean</code> | 是否开启替换工具品质。 |
| <code>charged_qualities?</code> | <code>ItemChargedQualityOptions[]</code> | charged 工具品质列表。 |
| <code>remove_qualities?</code> | <code>string[]</code> | 移除工具品质列表。 |
| <code>replace_pockets?</code> | <code>boolean</code> | 是否开启替换 pockets。 |
| <code>minimum_skills?</code> | <code>table&lt;string, integer&gt;</code> | 最小技能键值表。 |
| <code>throwing_recovery_chance?</code> | <code>integer</code> | throwing recovery 概率的数值。 |
| <code>default_container?</code> | <code>string</code> | 默认容器的名称或 ID。 |
| <code>mass_grams?</code> | <code>integer</code> | 重量 grams的数值。 |
| <code>mass_milligrams?</code> | <code>integer</code> | 重量毫克的数值。 |
| <code>volume_ml?</code> | <code>integer</code> | 体积毫升的数值。 |
| <code>longest_side_mm?</code> | <code>integer</code> | longest side 毫米的数值。 |
| <code>price_cents?</code> | <code>integer</code> | 价格 cents的数值。 |
| <code>price_postapoc_cents?</code> | <code>integer</code> | 价格 postapoc cents的数值。 |
| <code>magazine_capacity?</code> | <code>integer</code> | 弹匣容量（数值）。 |

### ItemGroupDefinition

<!-- ccb-lua-class:ItemGroupDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2812</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2812)

物品分组构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (3):**

<!-- ccb-lua-function:ItemGroupDefinition.entry -->
#### `ItemGroupDefinition:entry(options)` {#itemgroupdefinition-entry}

设置条目属性，并返回构建器本身以便链式调用。

- **参数**
    - `options`（[<code>ItemGroupEntryOptions</code>](class-index.md#itemgroupentryoptions)）— 配置选项表。
- **返回值**
    - 返回 [<code>ItemGroupDefinition</code>](#itemgroupdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:ItemGroupDefinition.group -->
#### `ItemGroupDefinition:group(group_id, probability)` {#itemgroupdefinition-group}

设置分组属性，并返回构建器本身以便链式调用。

- **参数**
    - `group_id`（<code>string</code>）— 分组 ID。
    - `probability`（<code>integer</code>，可选）— 概率的数值。
- **返回值**
    - 返回 [<code>ItemGroupDefinition</code>](#itemgroupdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:ItemGroupDefinition.item -->
#### `ItemGroupDefinition:item(item_id, probability, variant)` {#itemgroupdefinition-item}

设置物品属性，并返回构建器本身以便链式调用。

- **参数**
    - `item_id`（<code>string</code>）— 物品 ID。
    - `probability`（<code>integer</code>，可选）— 概率的数值。
    - `variant`（<code>string</code>，可选）— 变体的名称或 ID。
- **返回值**
    - 返回 [<code>ItemGroupDefinition</code>](#itemgroupdefinition) 构建器，可继续链式设置属性。

### ItemGroupDefinitionOptions

<!-- ccb-lua-class:ItemGroupDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2802</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2802)

配置物品分组定义时传入的选项表。

**字段 (8):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>kind?</code> | <code>&#x27;distribution&#x27;&#124;&#x27;collection&#x27;</code> | 对应类型的配置项。 |
| <code>with_ammo?</code> | <code>integer</code> | 带弹药的数值。 |
| <code>with_magazine?</code> | <code>integer</code> | 带弹匣的数值。 |
| <code>container?</code> | <code>string</code> | 容器的名称或 ID。 |
| <code>container_variant?</code> | <code>string</code> | 容器变体的名称或 ID。 |
| <code>overflow?</code> | <code>&#x27;none&#x27;&#124;&#x27;spill&#x27;&#124;&#x27;discard&#x27;</code> | 对应溢出的配置项。 |
| <code>sealed?</code> | <code>boolean</code> | 是否开启密封。 |

### ItemMigrationDefinition

<!-- ccb-lua-class:ItemMigrationDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4911</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4911)

物品迁移构建器，可继续链式设置属性。

### ItemMigrationDefinitionOptions

<!-- ccb-lua-class:ItemMigrationDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4900</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4900)

配置物品迁移定义时传入的选项表。

**字段 (9):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>from</code> | <code>string&#124;string[]</code> | 起始列表。 |
| <code>to</code> | <code>string</code> | 到的名称或 ID。 |
| <code>from_variant?</code> | <code>string</code> | 起始变体的名称或 ID。 |
| <code>variant?</code> | <code>string</code> | 变体的名称或 ID。 |
| <code>flags?</code> | <code>string[]</code> | 标志列表。 |
| <code>charges?</code> | <code>integer</code> | 充能次数（数值）。 |
| <code>contents?</code> | <code>ItemMigrationContentOptions[]</code> | 内容列表。 |
| <code>sealed?</code> | <code>boolean</code> | 是否开启密封。 |
| <code>reset_item_vars?</code> | <code>boolean</code> | 是否开启重置物品 vars。 |

### ItemVariantDefinitionOptions

<!-- ccb-lua-class:ItemVariantDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:1340</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L1340)

配置物品变体定义时传入的选项表。

**字段 (9):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | 显示名称（或稳定名称）。 |
| <code>description?</code> | <code>string&#124;LocalizedText</code> | 可读说明文字。 |
| <code>symbol?</code> | <code>string</code> | 在地图或列表中显示的单个字符符号（物品未填时默认 `?`）。 |
| <code>color?</code> | <code>string</code> | 显示颜色名。 |
| <code>ascii_picture?</code> | <code>string</code> | 字符画 picture的名称或 ID。 |
| <code>weight?</code> | <code>integer</code> | 重量。 |
| <code>append?</code> | <code>boolean</code> | 是否开启追加。 |
| <code>expand_snippets?</code> | <code>boolean</code> | 是否开启展开文本片段。 |

### JsonFlagDefinition

<!-- ccb-lua-class:JsonFlagDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6248</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6248)

json 标记构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (1):**

<!-- ccb-lua-function:JsonFlagDefinition.conflicts_with -->
#### `JsonFlagDefinition:conflicts_with(flag_id)` {#jsonflagdefinition-conflicts_with}

设置conflicts 带属性，并返回构建器本身以便链式调用。

- **参数**
    - `flag_id`（<code>string</code>）— 标记 ID。
- **返回值**
    - 返回 [<code>JsonFlagDefinition</code>](#jsonflagdefinition) 构建器，可继续链式设置属性。

### JsonFlagDefinitionOptions

<!-- ccb-lua-class:JsonFlagDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6236</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6236)

配置json 标记定义时传入的选项表。

**字段 (10):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>info?</code> | <code>string&#124;LocalizedText</code> | 信息（支持多语言翻译）。 |
| <code>restriction?</code> | <code>string&#124;LocalizedText</code> | `restriction`（支持多语言翻译）。 |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | 显示名称（或稳定名称）。 |
| <code>item_prefix?</code> | <code>string&#124;LocalizedText</code> | 物品前缀（支持多语言翻译）。 |
| <code>item_suffix?</code> | <code>string&#124;LocalizedText</code> | 物品 suffix（支持多语言翻译）。 |
| <code>requires_flag?</code> | <code>string</code> | 需要标记的名称或 ID。 |
| <code>taste_modifier?</code> | <code>integer</code> | taste 修正值（数值）。 |
| <code>inherit?</code> | <code>boolean</code> | 是否开启`inherit`。 |
| <code>craft_inherit?</code> | <code>boolean</code> | 是否开启制作 inherit。 |

### LimbScoreDefinition

<!-- ccb-lua-class:LimbScoreDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3495</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3495)

limb 得分构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

### LimbScoreDefinitionOptions

<!-- ccb-lua-class:LimbScoreDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3489</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3489)

配置limb 得分定义时传入的选项表。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name?</code> | <code>string</code> | 显示名称（或稳定名称）。 |
| <code>affected_by_wounds?</code> | <code>boolean</code> | 是否开启affected 按伤口。 |
| <code>affected_by_encumbrance?</code> | <code>boolean</code> | 是否开启affected 按累赘度。 |

### MagazineWellDefinitionOptions

<!-- ccb-lua-class:MagazineWellDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:1823</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L1823) · **继承:** [<code>ItemSizedPocketOptions</code>](class-index.md#itemsizedpocketoptions)

配置弹匣 well 定义时传入的选项表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>flags?</code> | <code>string[]</code> | 标志列表。 |

### MagicTypeDefinition

<!-- ccb-lua-class:MagicTypeDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4983</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4983)

魔法类型构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (7):**

<!-- ccb-lua-function:MagicTypeDefinition.cannot_cast_when -->
#### `MagicTypeDefinition:cannot_cast_when(flag_id)` {#magictypedefinition-cannot_cast_when}

设置cannot 施放条件属性，并返回构建器本身以便链式调用。

- **参数**
    - `flag_id`（<code>string</code>）— 标记 ID。
- **返回值**
    - 返回 [<code>MagicTypeDefinition</code>](#magictypedefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:MagicTypeDefinition.casting_experience -->
#### `MagicTypeDefinition:casting_experience(handler_id)` {#magictypedefinition-casting_experience}

设置casting 经验属性，并返回构建器本身以便链式调用。

- **参数**
    - `handler_id`（<code>string</code>）— 通过 `ccb.runtime.handler` 注册的回调名。
- **返回值**
    - 返回 [<code>MagicTypeDefinition</code>](#magictypedefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:MagicTypeDefinition.failure_chance -->
#### `MagicTypeDefinition:failure_chance(handler_id)` {#magictypedefinition-failure_chance}

设置失败概率属性，并返回构建器本身以便链式调用。

- **参数**
    - `handler_id`（<code>string</code>）— 通过 `ccb.runtime.handler` 注册的回调名。
- **返回值**
    - 返回 [<code>MagicTypeDefinition</code>](#magictypedefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:MagicTypeDefinition.failure_cost -->
#### `MagicTypeDefinition:failure_cost(handler_id)` {#magictypedefinition-failure_cost}

设置失败消耗属性，并返回构建器本身以便链式调用。

- **参数**
    - `handler_id`（<code>string</code>）— 通过 `ccb.runtime.handler` 注册的回调名。
- **返回值**
    - 返回 [<code>MagicTypeDefinition</code>](#magictypedefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:MagicTypeDefinition.failure_experience -->
#### `MagicTypeDefinition:failure_experience(handler_id)` {#magictypedefinition-failure_experience}

设置失败经验属性，并返回构建器本身以便链式调用。

- **参数**
    - `handler_id`（<code>string</code>）— 通过 `ccb.runtime.handler` 注册的回调名。
- **返回值**
    - 返回 [<code>MagicTypeDefinition</code>](#magictypedefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:MagicTypeDefinition.on_failure -->
#### `MagicTypeDefinition:on_failure(handler_id)` {#magictypedefinition-on_failure}

设置在失败属性，并返回构建器本身以便链式调用。

- **参数**
    - `handler_id`（<code>string</code>）— 通过 `ccb.runtime.handler` 注册的回调名。
- **返回值**
    - 返回 [<code>MagicTypeDefinition</code>](#magictypedefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:MagicTypeDefinition.progression -->
#### `MagicTypeDefinition:progression(level_for_experience_handler, experience_for_level_handler)` {#magictypedefinition-progression}

设置进度属性，并返回构建器本身以便链式调用。

- **参数**
    - `level_for_experience_handler`（<code>string</code>）— 等级对应经验回调的名称或 ID。
    - `experience_for_level_handler`（<code>string</code>）— 经验对应等级回调的名称或 ID。
- **返回值**
    - 返回 [<code>MagicTypeDefinition</code>](#magictypedefinition) 构建器，可继续链式设置属性。

### MagicTypeDefinitionOptions

<!-- ccb-lua-class:MagicTypeDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4973</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4973)

配置魔法类型定义时传入的选项表。

**字段 (8):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>energy?</code> | <code>&#x27;hp&#x27;&#124;&#x27;mana&#x27;&#124;&#x27;stamina&#x27;&#124;&#x27;bionic&#x27;&#124;&#x27;vitamin&#x27;&#124;&#x27;none&#x27;</code> | 对应能量的配置项。 |
| <code>vitamin?</code> | <code>string</code> | 维生素的名称或 ID。 |
| <code>energy_color?</code> | <code>string</code> | 能量颜色的名称或 ID。 |
| <code>cannot_cast_message?</code> | <code>string</code> | cannot 施放消息的名称或 ID。 |
| <code>max_book_level?</code> | <code>integer</code> | 最大书籍等级的数值。 |
| <code>failure_cost_fraction?</code> | <code>number</code> | 失败消耗 fraction的数值。 |
| <code>failure_experience_fraction?</code> | <code>number</code> | 失败经验 fraction的数值。 |

### MapExtraCollectionDefinition

<!-- ccb-lua-class:MapExtraCollectionDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3604</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3604)

地图额外 collection构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (1):**

<!-- ccb-lua-function:MapExtraCollectionDefinition.extra -->
#### `MapExtraCollectionDefinition:extra(map_extra_id, weight)` {#mapextracollectiondefinition-extra}

设置额外属性，并返回构建器本身以便链式调用。

- **参数**
    - `map_extra_id`（<code>string</code>）— 地图额外 ID。
    - `weight`（<code>integer</code>）— 重量（数值）。
- **返回值**
    - 返回 [<code>MapExtraCollectionDefinition</code>](#mapextracollectiondefinition) 构建器，可继续链式设置属性。

### MapExtraCollectionDefinitionOptions

<!-- ccb-lua-class:MapExtraCollectionDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3600</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3600)

配置地图额外 collection 定义时传入的选项表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>chance?</code> | <code>integer</code> | 概率的数值。 |

### MapExtraDefinition

<!-- ccb-lua-class:MapExtraDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4841</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4841)

地图额外构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (1):**

<!-- ccb-lua-function:MapExtraDefinition.flag -->
#### `MapExtraDefinition:flag(flag_id)` {#mapextradefinition-flag}

设置标记属性，并返回构建器本身以便链式调用。

- **参数**
    - `flag_id`（<code>string</code>）— 标记 ID。
- **返回值**
    - 返回 [<code>MapExtraDefinition</code>](#mapextradefinition) 构建器，可继续链式设置属性。

### MapExtraDefinitionOptions

<!-- ccb-lua-class:MapExtraDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4830</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4830)

配置地图额外定义时传入的选项表。

**字段 (9):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name</code> | <code>string&#124;LocalizedText</code> | 显示名称（或稳定名称）。 |
| <code>description?</code> | <code>string&#124;LocalizedText</code> | 可读说明文字。 |
| <code>generator_id?</code> | <code>string</code> | 生成器 ID。 |
| <code>generator_method?</code> | <code>&#x27;null&#x27;&#124;&#x27;map_extra_function&#x27;&#124;&#x27;mapgen&#x27;&#124;&#x27;update_mapgen&#x27;</code> | 对应生成器方法的配置项。 |
| <code>autonote_visibility?</code> | <code>&#x27;none&#x27;&#124;&#x27;always&#x27;&#124;&#x27;vague&#x27;&#124;&#x27;outlines&#x27;&#124;&#x27;details&#x27;&#124;&#x27;full&#x27;&#124;&#x27;same_tile&#x27;</code> | 对应autonote 可见度的配置项。 |
| <code>z_levels?</code> | <code>integer[]</code> | 楼层 Z等级列表。 |
| <code>symbol?</code> | <code>string</code> | 在地图或列表中显示的单个字符符号（物品未填时默认 `?`）。 |
| <code>color?</code> | <code>string</code> | 显示颜色名。 |

### MapTileToken

<!-- ccb-lua-class:MapTileToken -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:508</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L508)

用于描述方格令牌的地图相关类型。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>position</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | 坐标。 |
| <code>runtime_generation</code> | <code>integer</code> | 运行时世代的数值。 |
| <code>world_generation</code> | <code>integer</code> | 世界世代的数值。 |
| <code>owner_generation</code> | <code>integer</code> | 所属方世代的数值。 |
| <code>is_valid</code> | <code>fun(self: MapTileToken): boolean</code> | 是否是否有效回调函数。 |

### MapgenTransactionFootprint

<!-- ccb-lua-class:MapgenTransactionFootprint -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:13863</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13863)

用于描述`genTransactionFootprint`的地图相关类型。

**字段 (7):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>min_submap_x</code> | <code>integer</code> | 最小 submap 横坐标 X的数值。 |
| <code>max_submap_x</code> | <code>integer</code> | 最大 submap 横坐标 X的数值。 |
| <code>min_submap_y</code> | <code>integer</code> | 最小 submap 纵坐标 Y的数值。 |
| <code>max_submap_y</code> | <code>integer</code> | 最大 submap 纵坐标 Y的数值。 |
| <code>min_z</code> | <code>integer</code> | 最小楼层 Z的数值。 |
| <code>max_z</code> | <code>integer</code> | 最大楼层 Z的数值。 |
| <code>complete_omt_z_stack</code> | <code>boolean</code> | 是否开启完成 omt 楼层 Z stack。 |

### MapgenTransactionResult

<!-- ccb-lua-class:MapgenTransactionResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:13872</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13872)

地图生成 transaction的返回结果表。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>state</code> | <code>&#x27;committed&#x27;</code> | 对应状态的配置项。 |
| <code>code</code> | <code>&#x27;committed&#x27;</code> | 机器可识别的错误代码或状态代码。 |
| <code>message</code> | <code>&#x27;&#x27;</code> | 面向读者的说明文字。 |
| <code>footprint</code> | [<code>MapgenTransactionFootprint</code>](#mapgentransactionfootprint) | 对应`footprint`的配置项。 |
| <code>target</code> | [<code>OvermapTileToken</code>](#overmaptiletoken) | 对应目标的配置项。 |
| <code>update</code> | [<code>MapgenUpdateToken</code>](#mapgenupdatetoken) | 对应更新的配置项。 |

### MapgenUpdateToken

<!-- ccb-lua-class:MapgenUpdateToken -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:13856</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13856)

用于描述gen 更新令牌的地图相关类型。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 唯一标识 ID。 |
| <code>runtime_generation</code> | <code>integer</code> | 运行时世代的数值。 |
| <code>world_generation</code> | <code>integer</code> | 世界世代的数值。 |
| <code>owner_is_current</code> | <code>fun(self: MapgenUpdateToken): boolean</code> | 所属方是否当前回调函数。 |
| <code>is_valid</code> | <code>fun(self: MapgenUpdateToken): boolean</code> | 是否是否有效回调函数。 |

### MartialArtDefinition

<!-- ccb-lua-class:MartialArtDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4475</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4475)

武术艺术构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (5):**

<!-- ccb-lua-function:MartialArtDefinition.autolearn -->
#### `MartialArtDefinition:autolearn(skill_id, level)` {#martialartdefinition-autolearn}

设置自动学会属性，并返回构建器本身以便链式调用。

- **参数**
    - `skill_id`（<code>string</code>）— 技能 ID。
    - `level`（<code>integer</code>）— 等级的数值。
- **返回值**
    - 返回 [<code>MartialArtDefinition</code>](#martialartdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:MartialArtDefinition.on -->
#### `MartialArtDefinition:on(phase, handler_id)` {#martialartdefinition-on}

设置在属性，并返回构建器本身以便链式调用。

- **参数**
    - `phase`（<code>CcbMartialArtPhase</code>）— 触发阶段名。
    - `handler_id`（<code>string</code>）— 通过 `ccb.runtime.handler` 注册的回调名。
- **返回值**
    - 返回 [<code>MartialArtDefinition</code>](#martialartdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:MartialArtDefinition.technique -->
#### `MartialArtDefinition:technique(technique_id)` {#martialartdefinition-technique}

设置招式属性，并返回构建器本身以便链式调用。

- **参数**
    - `technique_id`（<code>string</code>）— 招式 ID。
- **返回值**
    - 返回 [<code>MartialArtDefinition</code>](#martialartdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:MartialArtDefinition.weapon -->
#### `MartialArtDefinition:weapon(item_id)` {#martialartdefinition-weapon}

设置武器属性，并返回构建器本身以便链式调用。

- **参数**
    - `item_id`（<code>string</code>）— 物品 ID。
- **返回值**
    - 返回 [<code>MartialArtDefinition</code>](#martialartdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:MartialArtDefinition.weapon_category -->
#### `MartialArtDefinition:weapon_category(category_id)` {#martialartdefinition-weapon_category}

设置武器分类属性，并返回构建器本身以便链式调用。

- **参数**
    - `category_id`（<code>string</code>）— 分类 ID。
- **返回值**
    - 返回 [<code>MartialArtDefinition</code>](#martialartdefinition) 构建器，可继续链式设置属性。

### MartialArtDefinitionOptions

<!-- ccb-lua-class:MartialArtDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4455</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4455)

配置武术艺术定义时传入的选项表。

**字段 (18):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name</code> | <code>string&#124;LocalizedText</code> | 显示名称（或稳定名称）。 |
| <code>description?</code> | <code>string&#124;LocalizedText</code> | 可读说明文字。 |
| <code>initiate_avatar?</code> | <code>string&#124;LocalizedText</code> | initiate 主角（支持多语言翻译）。 |
| <code>initiate_npc?</code> | <code>string&#124;LocalizedText</code> | `initiate_npc`（支持多语言翻译）。 |
| <code>priority?</code> | <code>integer</code> | 优先级的数值。 |
| <code>primary_skill?</code> | <code>string</code> | primary 技能的名称或 ID。 |
| <code>learn_difficulty?</code> | <code>integer</code> | 学习难度的数值。 |
| <code>teachable?</code> | <code>boolean</code> | 是否开启可传授。 |
| <code>arm_block?</code> | <code>integer</code> | arm 格挡的数值。 |
| <code>leg_block?</code> | <code>integer</code> | leg 格挡的数值。 |
| <code>arm_block_with_bio_armor_arms?</code> | <code>boolean</code> | 是否开启arm 格挡带 bio 护甲 arms。 |
| <code>leg_block_with_bio_armor_legs?</code> | <code>boolean</code> | 是否开启leg 格挡带 bio 护甲 legs。 |
| <code>strictly_unarmed?</code> | <code>boolean</code> | 是否开启`strictly_unarmed`。 |
| <code>strictly_melee?</code> | <code>boolean</code> | 是否开启strictly 近战。 |
| <code>allow_all_weapons?</code> | <code>boolean</code> | 控制允许全部 weapons。 |
| <code>force_unarmed?</code> | <code>boolean</code> | 是否开启强制 unarmed。 |
| <code>prevent_weapon_blocking?</code> | <code>boolean</code> | 是否开启prevent 武器 blocking。 |

### MaterialDefinition

<!-- ccb-lua-class:MaterialDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6332</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6332)

材质构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (7):**

<!-- ccb-lua-function:MaterialDefinition.burn -->
#### `MaterialDefinition:burn(intensity, immune, volume_ml_per_turn, fuel, smoke, burned)` {#materialdefinition-burn}

设置`burn`属性，并返回构建器本身以便链式调用。

- **参数**
    - `intensity`（<code>integer</code>）— 强度的数值。
    - `immune`（<code>boolean</code>）— 是否开启`immune`。
    - `volume_ml_per_turn`（<code>integer</code>）— 体积毫升 per 回合的数值。
    - `fuel`（<code>number</code>）— 燃料的数值。
    - `smoke`（<code>number</code>）— `smoke`的数值。
    - `burned`（<code>number</code>）— `burned`的数值。
- **返回值**
    - 返回 [<code>MaterialDefinition</code>](#materialdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:MaterialDefinition.burn_product -->
#### `MaterialDefinition:burn_product(item_id, efficiency)` {#materialdefinition-burn_product}

设置`burn_product`属性，并返回构建器本身以便链式调用。

- **参数**
    - `item_id`（<code>string</code>）— 物品 ID。
    - `efficiency`（<code>number</code>）— 效率的数值。
- **返回值**
    - 返回 [<code>MaterialDefinition</code>](#materialdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:MaterialDefinition.damage_adjective -->
#### `MaterialDefinition:damage_adjective(level, text)` {#materialdefinition-damage_adjective}

设置伤害 adjective属性，并返回构建器本身以便链式调用。

- **参数**
    - `level`（<code>integer</code>）— 等级的数值。
    - `text`（<code>string|LocalizedText</code>）— 要显示或处理的文本。
- **返回值**
    - 返回 [<code>MaterialDefinition</code>](#materialdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:MaterialDefinition.fuel -->
#### `MaterialDefinition:fuel(energy_kilojoules, pump_terrain, perpetual)` {#materialdefinition-fuel}

设置燃料属性，并返回构建器本身以便链式调用。

- **参数**
    - `energy_kilojoules`（<code>integer</code>）— 能量 kilojoules的数值。
    - `pump_terrain`（<code>string</code>，可选）— pump 地形的名称或 ID。
    - `perpetual`（<code>boolean</code>，可选）— 是否开启`perpetual`。
- **返回值**
    - 返回 [<code>MaterialDefinition</code>](#materialdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:MaterialDefinition.fuel_explosion -->
#### `MaterialDefinition:fuel_explosion(chance_hot, chance_cold, factor, fiery, size_factor)` {#materialdefinition-fuel_explosion}

设置燃料爆炸属性，并返回构建器本身以便链式调用。

- **参数**
    - `chance_hot`（<code>integer</code>）— 概率 hot的数值。
    - `chance_cold`（<code>integer</code>）— 概率 cold的数值。
    - `factor`（<code>number</code>）— 系数（数值）。
    - `fiery`（<code>boolean</code>）— 是否开启`fiery`。
    - `size_factor`（<code>number</code>）— 大小系数（数值）。
- **返回值**
    - 返回 [<code>MaterialDefinition</code>](#materialdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:MaterialDefinition.resistance -->
#### `MaterialDefinition:resistance(damage_type_id, amount)` {#materialdefinition-resistance}

设置抗性属性，并返回构建器本身以便链式调用。

- **参数**
    - `damage_type_id`（<code>string</code>）— 伤害类型 ID。
    - `amount`（<code>number</code>）— 数量或数值。
- **返回值**
    - 返回 [<code>MaterialDefinition</code>](#materialdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:MaterialDefinition.vitamin -->
#### `MaterialDefinition:vitamin(vitamin_id, amount)` {#materialdefinition-vitamin}

设置维生素属性，并返回构建器本身以便链式调用。

- **参数**
    - `vitamin_id`（<code>string</code>）— 维生素 ID。
    - `amount`（<code>number</code>）— 数量或数值。
- **返回值**
    - 返回 [<code>MaterialDefinition</code>](#materialdefinition) 构建器，可继续链式设置属性。

### MaterialDefinitionOptions

<!-- ccb-lua-class:MaterialDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6308</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6308)

配置材质定义时传入的选项表。

**字段 (22):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>copy_from?</code> | <code>string</code> | 复制起始的名称或 ID。 |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | 显示名称（或稳定名称）。 |
| <code>salvaged_into?</code> | <code>string</code> | salvaged 转为的名称或 ID。 |
| <code>repaired_with?</code> | <code>string&#124;string[]</code> | repaired 带列表。 |
| <code>repaired_with_name?</code> | <code>string&#124;LocalizedText</code> | repaired 带名称（支持多语言翻译）。 |
| <code>bash_damage_verb?</code> | <code>string&#124;LocalizedText</code> | 钝击伤害 verb（支持多语言翻译）。 |
| <code>cut_damage_verb?</code> | <code>string&#124;LocalizedText</code> | 切割伤害 verb（支持多语言翻译）。 |
| <code>chip_resistance?</code> | <code>integer</code> | chip 抗性的数值。 |
| <code>breathability?</code> | <code>integer</code> | 透气度的数值。 |
| <code>repair_difficulty?</code> | <code>integer</code> | 修理难度的数值。 |
| <code>wind_resistance?</code> | <code>integer</code> | 风力抗性的数值。 |
| <code>density?</code> | <code>number</code> | `density`的数值。 |
| <code>sheet_thickness?</code> | <code>number</code> | sheet 厚度的数值。 |
| <code>specific_heat_liquid?</code> | <code>number</code> | `specific_heat_liquid`的数值。 |
| <code>specific_heat_solid?</code> | <code>number</code> | `specific_heat_solid`的数值。 |
| <code>latent_heat?</code> | <code>number</code> | `latent_heat`的数值。 |
| <code>freezing_point?</code> | <code>number</code> | freezing 点的数值。 |
| <code>rotting?</code> | <code>boolean</code> | 是否开启`rotting`。 |
| <code>soft?</code> | <code>boolean</code> | 是否开启`soft`。 |
| <code>uncomfortable?</code> | <code>boolean</code> | 是否开启`uncomfortable`。 |
| <code>conductive?</code> | <code>boolean</code> | 是否开启`conductive`。 |

### MigrationDefinition

<!-- ccb-lua-class:MigrationDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4893</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4893)

迁移构建器，可继续链式设置属性。

### MigrationDefinitionOptions

<!-- ccb-lua-class:MigrationDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4888</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4888)

配置迁移定义时传入的选项表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>kind</code> | <code>&#x27;bionic&#x27;&#124;&#x27;effect&#x27;&#124;&#x27;field_type&#x27;&#124;&#x27;furniture&#x27;&#124;&#x27;oter&#x27;&#124;&#x27;overmap_special&#x27;&#124;&#x27;proficiency&#x27;&#124;&#x27;terrain&#x27;&#124;&#x27;trap&#x27;&#124;&#x27;var&#x27;&#124;&#x27;vehicle_part&#x27;</code> | 对应类型的配置项。 |
| <code>from</code> | <code>string</code> | 起始的名称或 ID。 |
| <code>to?</code> | <code>string</code> | 到的名称或 ID。 |

### MissionDefinition

<!-- ccb-lua-class:MissionDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6971</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6971)

任务构建器，可继续链式设置属性。

**字段 (7):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>complete_when</code> | <code>any</code> | 对应完成条件的配置项。 |
| <code>deadline</code> | <code>any</code> | 对应截止时间的配置项。 |
| <code>dialogue</code> | <code>any</code> | 对应对话的配置项。 |
| <code>dynamic_deadline</code> | <code>any</code> | 对应动态截止时间的配置项。 |
| <code>id</code> | <code>any</code> | 唯一标识 ID。 |
| <code>origin</code> | <code>any</code> | 对应原点的配置项。 |
| <code>place_when</code> | <code>any</code> | 对应地点条件的配置项。 |

**函数与方法 (4):**

<!-- ccb-lua-function:MissionDefinition.fail_with -->
#### `MissionDefinition:fail_with(handler_id)` {#missiondefinition-fail_with}

设置失败带属性，并返回构建器本身以便链式调用。

- **参数**
    - `handler_id`（<code>string</code>）— 通过 `ccb.runtime.handler` 注册的回调名。
- **返回值**
    - 返回 [<code>MissionDefinition</code>](#missiondefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:MissionDefinition.finish_with -->
#### `MissionDefinition:finish_with(handler_id)` {#missiondefinition-finish_with}

设置完成带属性，并返回构建器本身以便链式调用。

- **参数**
    - `handler_id`（<code>string</code>）— 通过 `ccb.runtime.handler` 注册的回调名。
- **返回值**
    - 返回 [<code>MissionDefinition</code>](#missiondefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:MissionDefinition.reward -->
#### `MissionDefinition:reward(value, item, quantity_variable)` {#missiondefinition-reward}

设置`reward`属性，并返回构建器本身以便链式调用。

- **参数**
    - `value`（<code>number</code>）— 要写入的值。
    - `item`（<code>string</code>）— 目标物品或物品 ID。
    - `quantity_variable`（<code>string</code>，可选）— 数量变量的名称或 ID。
- **返回值**
    - 返回 [<code>MissionDefinition</code>](#missiondefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:MissionDefinition.start_with -->
#### `MissionDefinition:start_with(handler_id)` {#missiondefinition-start_with}

设置开始带属性，并返回构建器本身以便链式调用。

- **参数**
    - `handler_id`（<code>string</code>）— 通过 `ccb.runtime.handler` 注册的回调名。
- **返回值**
    - 返回 [<code>MissionDefinition</code>](#missiondefinition) 构建器，可继续链式设置属性。

### MissionDefinitionOptions

<!-- ccb-lua-class:MissionDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7415</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7415)

配置任务定义时传入的选项表。

**字段 (10):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name</code> | <code>string&#124;LocalizedText</code> | 显示名称（或稳定名称）。 |
| <code>description?</code> | <code>string&#124;LocalizedText</code> | 可读说明文字。 |
| <code>goal?</code> | <code>string</code> | 目标的名称或 ID。 |
| <code>difficulty?</code> | <code>integer</code> | 难度的数值。 |
| <code>value?</code> | <code>integer</code> | 操作成功时返回的具体结果数据。 |
| <code>origins?</code> | <code>string[]</code> | `origins`列表。 |
| <code>item?</code> | <code>string</code> | 物品的名称或 ID。 |
| <code>item_count?</code> | <code>integer</code> | 物品数量（数值）。 |
| <code>[string]</code> | <code>any</code> | 允许附带的其他扩展键值。 |

### ModMigrationDefinitionOptions

<!-- ccb-lua-class:ModMigrationDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:8101</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L8101)

配置Mod 迁移定义时传入的选项表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>replace_with?</code> | <code>string</code> | 替换带的名称或 ID。 |
| <code>removal_reason?</code> | <code>string&#124;LocalizedText</code> | removal 原因（支持多语言翻译）。 |

### MonsterAdjustmentDefinition

<!-- ccb-lua-class:MonsterAdjustmentDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4929</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4929)

怪物调整构建器，可继续链式设置属性。

### MonsterAdjustmentDefinitionOptions

<!-- ccb-lua-class:MonsterAdjustmentDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4921</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4921)

配置怪物调整定义时传入的选项表。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>species</code> | <code>string</code> | 物种的名称或 ID。 |
| <code>stat?</code> | <code>string</code> | 属性的名称或 ID。 |
| <code>stat_adjust?</code> | <code>number</code> | 属性调整的数值。 |
| <code>flag?</code> | <code>string</code> | 标记的名称或 ID。 |
| <code>flag_val?</code> | <code>boolean</code> | 是否开启标记 val。 |
| <code>special?</code> | <code>string</code> | 特殊的名称或 ID。 |

### MonsterAttackDefinition

<!-- ccb-lua-class:MonsterAttackDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2493</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2493)

怪物攻击构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (3):**

<!-- ccb-lua-function:MonsterAttackDefinition.melee -->
#### `MonsterAttackDefinition:melee(options)` {#monsterattackdefinition-melee}

设置近战属性，并返回构建器本身以便链式调用。

- **参数**
    - `options`（[<code>MonsterMeleeAttackOptions</code>](class-index.md#monstermeleeattackoptions)）— 配置选项表。
- **返回值**
    - 返回 [<code>MonsterAttackDefinition</code>](#monsterattackdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:MonsterAttackDefinition.on_hit -->
#### `MonsterAttackDefinition:on_hit(handler_id)` {#monsterattackdefinition-on_hit}

设置在命中属性，并返回构建器本身以便链式调用。

- **参数**
    - `handler_id`（<code>string</code>）— 通过 `ccb.runtime.handler` 注册的回调名。
- **返回值**
    - 返回 [<code>MonsterAttackDefinition</code>](#monsterattackdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:MonsterAttackDefinition.policy -->
#### `MonsterAttackDefinition:policy(handler_id)` {#monsterattackdefinition-policy}

设置策略属性，并返回构建器本身以便链式调用。

- **参数**
    - `handler_id`（<code>string</code>）— 通过 `ccb.runtime.handler` 注册的回调名。
- **返回值**
    - 返回 [<code>MonsterAttackDefinition</code>](#monsterattackdefinition) 构建器，可继续链式设置属性。

### MonsterAttackDefinitionOptions

<!-- ccb-lua-class:MonsterAttackDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2455</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2455)

配置怪物攻击定义时传入的选项表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>cooldown?</code> | <code>number</code> | 冷却的数值。 |
| <code>policy?</code> | <code>string</code> | 策略的名称或 ID。 |

### MonsterDefenseDefinitionOptions

<!-- ccb-lua-class:MonsterDefenseDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3130</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3130)

配置怪物防御定义时传入的选项表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>chance</code> | <code>integer</code> | 概率的数值。 |

### MonsterDefinitionOptions

<!-- ccb-lua-class:MonsterDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3134</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3134)

配置怪物定义时传入的选项表。

**字段 (44):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>copy_from?</code> | <code>string</code> | 复制起始的名称或 ID。 |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | 显示名称（或稳定名称）。 |
| <code>defense?</code> | [<code>MonsterDefenseDefinitionOptions</code>](#monsterdefensedefinitionoptions) | 对应防御的配置项。 |
| <code>plural_name?</code> | <code>string</code> | plural 名称。 |
| <code>description?</code> | <code>string&#124;LocalizedText</code> | 可读说明文字。 |
| <code>symbol?</code> | <code>string</code> | 在地图或列表中显示的单个字符符号（物品未填时默认 `?`）。 |
| <code>color?</code> | <code>string</code> | 显示颜色名。 |
| <code>color_grading_mask?</code> | [<code>CcbColorGradingMask</code>](services-world.md#ccbcolorgradingmask) | 对应颜色分级遮罩的配置项。 |
| <code>looks_like?</code> | <code>string</code> | 外观类似的名称或 ID。 |
| <code>body_type?</code> | <code>string</code> | 身体类型的名称或 ID。 |
| <code>default_faction?</code> | <code>string</code> | 默认派系的名称或 ID。 |
| <code>harvest?</code> | <code>string</code> | 收获的名称或 ID。 |
| <code>dissect?</code> | <code>string</code> | `dissect`的名称或 ID。 |
| <code>decay?</code> | <code>string</code> | `decay`的名称或 ID。 |
| <code>speed_description?</code> | <code>string</code> | 速度说明的名称或 ID。 |
| <code>death_drops?</code> | <code>string</code> | 死亡掉落的名称或 ID。 |
| <code>death_corpse_type?</code> | <code>&#x27;NORMAL&#x27;&#124;&#x27;SPLATTER&#x27;&#124;&#x27;BROKEN&#x27;&#124;&#x27;NO_CORPSE&#x27;</code> | 对应死亡 corpse 类型的配置项。 |
| <code>death_message?</code> | <code>string&#124;LocalizedText</code> | 死亡消息（支持多语言翻译）。 |
| <code>volume_ml?</code> | <code>integer</code> | 体积毫升的数值。 |
| <code>weight_grams?</code> | <code>integer</code> | 重量 grams的数值。 |
| <code>phase?</code> | <code>&#x27;null&#x27;&#124;&#x27;solid&#x27;&#124;&#x27;liquid&#x27;&#124;&#x27;gas&#x27;&#124;&#x27;plasma&#x27;</code> | 对应阶段的配置项。 |
| <code>difficulty_adjustment?</code> | <code>integer</code> | 难度调整的数值。 |
| <code>hp?</code> | <code>integer</code> | 生命值（数值）。 |
| <code>speed?</code> | <code>integer</code> | 速度的数值。 |
| <code>aggression?</code> | <code>integer</code> | `aggression`的数值。 |
| <code>morale?</code> | <code>integer</code> | 士气的数值。 |
| <code>tracking_distance?</code> | <code>integer</code> | tracking 距离的数值。 |
| <code>attack_cost?</code> | <code>integer</code> | 攻击消耗的数值。 |
| <code>grab_strength?</code> | <code>integer</code> | grab 强度的数值。 |
| <code>melee_skill?</code> | <code>integer</code> | 近战技能的数值。 |
| <code>melee_dice?</code> | <code>integer</code> | 近战 dice的数值。 |
| <code>melee_sides?</code> | <code>integer</code> | 近战 sides的数值。 |
| <code>melee_armor_penetration?</code> | <code>integer</code> | 近战护甲 penetration的数值。 |
| <code>dodge?</code> | <code>integer</code> | 闪避的数值。 |
| <code>vision_day?</code> | <code>integer</code> | 视野白天的数值。 |
| <code>vision_night?</code> | <code>integer</code> | 视野夜晚的数值。 |
| <code>regenerates?</code> | <code>integer</code> | `regenerates`的数值。 |
| <code>bleed_rate?</code> | <code>integer</code> | bleed 倍率的数值。 |
| <code>status_chance_multiplier?</code> | <code>number</code> | 状态概率倍率的数值。 |
| <code>luminance?</code> | <code>number</code> | `luminance`的数值。 |
| <code>regenerates_in_dark?</code> | <code>boolean</code> | 是否开启regenerates 内 dark。 |
| <code>regenerates_morale?</code> | <code>boolean</code> | 是否开启regenerates 士气。 |
| <code>aggressive_to_characters?</code> | <code>boolean</code> | 是否开启aggressive 到角色。 |

### MonsterFactionDefinition

<!-- ccb-lua-class:MonsterFactionDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3354</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3354)

怪物派系构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (1):**

<!-- ccb-lua-function:MonsterFactionDefinition.attitude -->
#### `MonsterFactionDefinition:attitude(kind, target)` {#monsterfactiondefinition-attitude}

设置态度属性，并返回构建器本身以便链式调用。

- **参数**
    - `kind`（<code>&#x27;by_mood&#x27;|&#x27;neutral&#x27;|&#x27;friendly&#x27;|&#x27;hate&#x27;</code>）— 指定类型。
    - `target`（<code>string</code>）— 目标对象或位置。
- **返回值**
    - 返回 [<code>MonsterFactionDefinition</code>](#monsterfactiondefinition) 构建器，可继续链式设置属性。

### MonsterFactionDefinitionOptions

<!-- ccb-lua-class:MonsterFactionDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3350</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3350)

配置怪物派系定义时传入的选项表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>base?</code> | <code>string</code> | 基础的名称或 ID。 |

### MonsterFlagDefinition

<!-- ccb-lua-class:MonsterFlagDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3292</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3292)

怪物标记构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

### MonsterFlagDefinitionOptions

<!-- ccb-lua-class:MonsterFlagDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3289</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3289)

配置怪物标记定义时传入的选项表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

### MonsterGroupDefinition

<!-- ccb-lua-class:MonsterGroupDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2312</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2312)

怪物分组构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (2):**

<!-- ccb-lua-function:MonsterGroupDefinition.group -->
#### `MonsterGroupDefinition:group(group_id, weight, cost_multiplier, pack_minimum, pack_maximum, options)` {#monstergroupdefinition-group}

设置分组属性，并返回构建器本身以便链式调用。

- **参数**
    - `group_id`（<code>string</code>）— 分组 ID。
    - `weight`（<code>integer</code>）— 重量（数值）。
    - `cost_multiplier`（<code>integer</code>）— 消耗倍率的数值。
    - `pack_minimum`（<code>integer</code>）— 包最小的数值。
    - `pack_maximum`（<code>integer</code>）— 包最大的数值。
    - `options`（[<code>MonsterGroupSpawnOptions</code>](class-index.md#monstergroupspawnoptions)，可选）— 配置选项表。
- **返回值**
    - 返回 [<code>MonsterGroupDefinition</code>](#monstergroupdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:MonsterGroupDefinition.monster -->
#### `MonsterGroupDefinition:monster(monster_id, weight, cost_multiplier, pack_minimum, pack_maximum, options)` {#monstergroupdefinition-monster}

设置怪物属性，并返回构建器本身以便链式调用。

- **参数**
    - `monster_id`（<code>string</code>）— 怪物 ID。
    - `weight`（<code>integer</code>）— 重量（数值）。
    - `cost_multiplier`（<code>integer</code>）— 消耗倍率的数值。
    - `pack_minimum`（<code>integer</code>）— 包最小的数值。
    - `pack_maximum`（<code>integer</code>）— 包最大的数值。
    - `options`（[<code>MonsterGroupSpawnOptions</code>](class-index.md#monstergroupspawnoptions)，可选）— 配置选项表。
- **返回值**
    - 返回 [<code>MonsterGroupDefinition</code>](#monstergroupdefinition) 构建器，可继续链式设置属性。

### MonsterGroupDefinitionOptions

<!-- ccb-lua-class:MonsterGroupDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2292</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2292)

配置怪物分组定义时传入的选项表。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>default_monster?</code> | <code>string</code> | 默认怪物的名称或 ID。 |
| <code>is_animal?</code> | <code>boolean</code> | 控制是否 animal。 |
| <code>is_safe?</code> | <code>boolean</code> | 控制是否安全。 |
| <code>load_mode?</code> | <code>&#x27;append&#x27;&#124;&#x27;replace&#x27;</code> | 对应加载模式的配置项。 |

### MoodFaceDefinition

<!-- ccb-lua-class:MoodFaceDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3426</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3426)

心情 face构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (1):**

<!-- ccb-lua-function:MoodFaceDefinition.value -->
#### `MoodFaceDefinition:value(score, face)` {#moodfacedefinition-value}

设置值属性，并返回构建器本身以便链式调用。

- **参数**
    - `score`（<code>integer</code>）— 得分的数值。
    - `face`（<code>string</code>）— `face`的名称或 ID。
- **返回值**
    - 返回 [<code>MoodFaceDefinition</code>](#moodfacedefinition) 构建器，可继续链式设置属性。

### MoodFaceDefinitionOptions

<!-- ccb-lua-class:MoodFaceDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3423</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3423)

配置心情 face 定义时传入的选项表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

### MoraleTypeDefinition

<!-- ccb-lua-class:MoraleTypeDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3267</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3267)

士气类型构建器，可继续链式设置属性。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>text</code> | <code>fun(self:MoraleTypeDefinition, text:string&#124;LocalizedText):MoraleTypeDefinition</code> | 文本回调函数。 |

### MoraleTypeDefinitionOptions

<!-- ccb-lua-class:MoraleTypeDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3262</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3262)

配置士气类型定义时传入的选项表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>text</code> | <code>string&#124;LocalizedText</code> | 文本（支持多语言翻译）。 |
| <code>permanent?</code> | <code>boolean</code> | 是否开启永久。 |

### MovementModeDefinition

<!-- ccb-lua-class:MovementModeDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:5038</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5038)

移动模式构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (1):**

<!-- ccb-lua-function:MovementModeDefinition.messages -->
#### `MovementModeDefinition:messages(steed, options)` {#movementmodedefinition-messages}

设置消息属性，并返回构建器本身以便链式调用。

- **参数**
    - `steed`（<code>&#x27;none&#x27;|&#x27;animal&#x27;|&#x27;mech&#x27;</code>）— 指定`steed`。
    - `options`（[<code>MovementModeMessageOptions</code>](class-index.md#movementmodemessageoptions)）— 配置选项表。
- **返回值**
    - 返回 [<code>MovementModeDefinition</code>](#movementmodedefinition) 构建器，可继续链式设置属性。

### MovementModeDefinitionOptions

<!-- ccb-lua-class:MovementModeDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:5016</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5016)

配置移动模式定义时传入的选项表。

**字段 (15):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | 显示名称（或稳定名称）。 |
| <code>kind?</code> | <code>&#x27;prone&#x27;&#124;&#x27;crouching&#x27;&#124;&#x27;walking&#x27;&#124;&#x27;running&#x27;</code> | 对应类型的配置项。 |
| <code>character_symbol</code> | <code>string</code> | 角色符号的名称或 ID。 |
| <code>panel_symbol</code> | <code>string</code> | panel 符号的名称或 ID。 |
| <code>panel_color?</code> | <code>string</code> | panel 颜色的名称或 ID。 |
| <code>symbol_color?</code> | <code>string</code> | 符号颜色的名称或 ID。 |
| <code>exertion?</code> | <code>number</code> | `exertion`的数值。 |
| <code>riding_exertion?</code> | <code>number</code> | 骑乘 exertion的数值。 |
| <code>stamina_multiplier?</code> | <code>number</code> | 耐力倍率的数值。 |
| <code>sound_multiplier?</code> | <code>number</code> | 音效倍率的数值。 |
| <code>speed_multiplier?</code> | <code>number</code> | 速度倍率的数值。 |
| <code>mech_power_kilojoules?</code> | <code>integer</code> | mech 威力 kilojoules的数值。 |
| <code>swim_speed_modifier?</code> | <code>integer</code> | swim 速度修正值（数值）。 |
| <code>stop_hauling?</code> | <code>boolean</code> | 是否开启`stop_hauling`。 |

### MutationCategoryDefinition

<!-- ccb-lua-class:MutationCategoryDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3390</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3390)

突变分类构建器，可继续链式设置属性。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name</code> | <code>fun(self:MutationCategoryDefinition, text:string&#124;LocalizedText):MutationCategoryDefinition</code> | 显示名称（或稳定名称）。 |
| <code>mutagen_message</code> | <code>fun(self:MutationCategoryDefinition, text:string&#124;LocalizedText):MutationCategoryDefinition</code> | mutagen 消息回调函数。 |

### MutationCategoryDefinitionOptions

<!-- ccb-lua-class:MutationCategoryDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3377</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3377)

配置突变分类定义时传入的选项表。

**字段 (11):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | 显示名称（或稳定名称）。 |
| <code>threshold_mutation?</code> | <code>string</code> | 阈值突变的名称或 ID。 |
| <code>mutagen_message</code> | <code>string&#124;LocalizedText</code> | mutagen 消息（支持多语言翻译）。 |
| <code>memorial_message?</code> | <code>string</code> | 纪念记录消息的名称或 ID。 |
| <code>vitamin?</code> | <code>string</code> | 维生素的名称或 ID。 |
| <code>threshold_minimum?</code> | <code>integer</code> | 阈值最小的数值。 |
| <code>base_removal_chance?</code> | <code>integer</code> | 基础 removal 概率的数值。 |
| <code>base_removal_cost_multiplier?</code> | <code>number</code> | 基础 removal 消耗倍率的数值。 |
| <code>work_in_progress?</code> | <code>boolean</code> | 是否开启work 内进度。 |
| <code>skip_consistency_test?</code> | <code>boolean</code> | 是否开启`skip_consistency_test`。 |

### MutationDefinitionOptions

<!-- ccb-lua-class:MutationDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7435</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7435)

配置突变定义时传入的选项表。

**字段 (10):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>on_activate?</code> | <code>string</code> | 在激活的名称或 ID。 |
| <code>on_deactivate?</code> | <code>string</code> | 在停用的名称或 ID。 |
| <code>activation_stays_on?</code> | <code>boolean</code> | 是否开启激活 stays 在。 |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name</code> | <code>string&#124;LocalizedText</code> | 显示名称（或稳定名称）。 |
| <code>description</code> | <code>string&#124;LocalizedText</code> | 可读说明文字。 |
| <code>activation_message?</code> | <code>string&#124;LocalizedText</code> | 激活消息（支持多语言翻译）。 |
| <code>spawn_item_message?</code> | <code>string&#124;LocalizedText</code> | 生成物品消息（支持多语言翻译）。 |
| <code>ranged_mutation_message?</code> | <code>string&#124;LocalizedText</code> | ranged 突变消息（支持多语言翻译）。 |
| <code>[string]</code> | <code>any</code> | 允许附带的其他扩展键值。 |

### MutationTypeDefinition

<!-- ccb-lua-class:MutationTypeDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3366</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3366)

突变类型构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

### MutationTypeDefinitionOptions

<!-- ccb-lua-class:MutationTypeDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3363</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3363)

配置突变类型定义时传入的选项表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

### NamedColorDefinition

<!-- ccb-lua-class:NamedColorDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3467</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3467)

named 颜色构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>name</code> | <code>string</code> | 显示名称（或稳定名称）。 |

### NamedColorDefinitionOptions

<!-- ccb-lua-class:NamedColorDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3460</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3460)

配置named 颜色定义时传入的选项表。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>name</code> | <code>string</code> | 显示名称（或稳定名称）。 |
| <code>red?</code> | <code>integer</code> | `red`的数值。 |
| <code>green?</code> | <code>integer</code> | `green`的数值。 |
| <code>blue?</code> | <code>integer</code> | `blue`的数值。 |
| <code>alpha?</code> | <code>integer</code> | `alpha`的数值。 |

### NestedRecipeCategoryDefinition

<!-- ccb-lua-class:NestedRecipeCategoryDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2089</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2089)

nested 配方分类构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (2):**

<!-- ccb-lua-function:NestedRecipeCategoryDefinition.recipe -->
#### `NestedRecipeCategoryDefinition:recipe(recipe_id, optional)` {#nestedrecipecategorydefinition-recipe}

设置配方属性，并返回构建器本身以便链式调用。

- **参数**
    - `recipe_id`（<code>string</code>）— 配方 ID。
    - `optional`（<code>boolean</code>，可选）— 是否开启可选。
- **返回值**
    - 返回 [<code>NestedRecipeCategoryDefinition</code>](#nestedrecipecategorydefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:NestedRecipeCategoryDefinition.requires_skill -->
#### `NestedRecipeCategoryDefinition:requires_skill(skill, level)` {#nestedrecipecategorydefinition-requires_skill}

设置需要技能属性，并返回构建器本身以便链式调用。

- **参数**
    - `skill`（<code>string</code>）— 技能 ID。
    - `level`（<code>integer</code>）— 等级的数值。
- **返回值**
    - 返回 [<code>NestedRecipeCategoryDefinition</code>](#nestedrecipecategorydefinition) 构建器，可继续链式设置属性。

### NestedRecipeCategoryDefinitionOptions

<!-- ccb-lua-class:NestedRecipeCategoryDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2079</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2079)

配置nested 配方分类定义时传入的选项表。

**字段 (8):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name</code> | <code>string&#124;LocalizedText</code> | 显示名称（或稳定名称）。 |
| <code>description?</code> | <code>string&#124;LocalizedText</code> | 可读说明文字。 |
| <code>category</code> | <code>string</code> | 分类的名称或 ID。 |
| <code>subcategory</code> | <code>string</code> | 子分类的名称或 ID。 |
| <code>activity_level?</code> | <code>number</code> | 活动等级的数值。 |
| <code>skill?</code> | <code>string</code> | 技能的名称或 ID。 |
| <code>difficulty?</code> | <code>integer</code> | 难度的数值。 |

### NpcClassDefinition

<!-- ccb-lua-class:NpcClassDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6594</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6594)

NPC 类别构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

### NpcClassDefinitionOptions

<!-- ccb-lua-class:NpcClassDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6573</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6573)

配置NPC 类别定义时传入的选项表。

**字段 (19):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | 显示名称（或稳定名称）。 |
| <code>job_description?</code> | <code>string&#124;LocalizedText</code> | job 说明（支持多语言翻译）。 |
| <code>common?</code> | <code>boolean</code> | 是否开启`common`。 |
| <code>sells_belongings?</code> | <code>boolean</code> | 是否开启`sells_belongings`。 |
| <code>worn?</code> | <code>string</code> | `worn`的名称或 ID。 |
| <code>carry?</code> | <code>string</code> | `carry`的名称或 ID。 |
| <code>weapon?</code> | <code>string</code> | 武器的名称或 ID。 |
| <code>traits?</code> | <code>string</code> | 特性的名称或 ID。 |
| <code>consumption_rates?</code> | <code>string</code> | `consumption_rates`的名称或 ID。 |
| <code>whitelist?</code> | <code>string</code> | 白名单的名称或 ID。 |
| <code>strength?</code> | [<code>NpcDistribution</code>](class-index.md#npcdistribution) | 对应强度的配置项。 |
| <code>dexterity?</code> | [<code>NpcDistribution</code>](class-index.md#npcdistribution) | 对应敏捷的配置项。 |
| <code>intelligence?</code> | [<code>NpcDistribution</code>](class-index.md#npcdistribution) | 对应智力的配置项。 |
| <code>perception?</code> | [<code>NpcDistribution</code>](class-index.md#npcdistribution) | 对应感知的配置项。 |
| <code>skills?</code> | <code>table&lt;string, number&#124;NpcDistribution&gt;</code> | 技能键值表。 |
| <code>bonus_skills?</code> | <code>table&lt;string, number&#124;NpcDistribution&gt;</code> | 加成技能键值表。 |
| <code>shop_groups?</code> | <code>NpcShopGroupOptions[]</code> | 商店分组列表。 |
| <code>price_rules?</code> | <code>NpcPriceRuleOptions[]</code> | 价格规则列表。 |

### NpcDefinition

<!-- ccb-lua-class:NpcDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6619</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6619)

`Npc`构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

### NpcDefinitionOptions

<!-- ccb-lua-class:NpcDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6598</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6598)

配置NPC 定义时传入的选项表。

**字段 (16):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>unique_name?</code> | <code>string&#124;LocalizedText</code> | 唯一名称（支持多语言翻译）。 |
| <code>suffix?</code> | <code>string&#124;LocalizedText</code> | `suffix`（支持多语言翻译）。 |
| <code>temporary_suffix?</code> | <code>string&#124;LocalizedText</code> | `temporary_suffix`（支持多语言翻译）。 |
| <code>gender?</code> | <code>&#x27;male&#x27;&#124;&#x27;female&#x27;&#124;&#x27;random&#x27;</code> | 对应性别的配置项。 |
| <code>class</code> | <code>string</code> | 类别的名称或 ID。 |
| <code>faction?</code> | <code>string</code> | 派系的名称或 ID。 |
| <code>attitude?</code> | <code>integer</code> | 态度的数值。 |
| <code>mission?</code> | <code>string</code> | 任务的名称或 ID。 |
| <code>chat?</code> | <code>string</code> | 闲聊的名称或 ID。 |
| <code>stole_item_chat?</code> | <code>string</code> | stole 物品闲聊的名称或 ID。 |
| <code>snippets?</code> | <code>table&lt;string, string&#124;LocalizedText&gt;</code> | 文本片段键值表。 |
| <code>personality?</code> | <code>{aggression: integer, bravery: integer, collector: integer, altruism: integer}</code> | 对应`personality`的配置项。 |
| <code>age?</code> | <code>integer</code> | 年龄的数值。 |
| <code>height?</code> | <code>integer</code> | 高度。 |
| <code>on_death?</code> | <code>string</code> | 在死亡的名称或 ID。 |

### OmtPlaceholderDefinition

<!-- ccb-lua-class:OmtPlaceholderDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:5748</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5748)

`OmtPlaceholder`构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (1):**

<!-- ccb-lua-function:OmtPlaceholderDefinition.grid -->
#### `OmtPlaceholderDefinition:grid(values)` {#omtplaceholderdefinition-grid}

设置网格属性，并返回构建器本身以便链式调用。

- **参数**
    - `values`（<code>string[]</code>）— 数值列表。
- **返回值**
    - 返回 [<code>OmtPlaceholderDefinition</code>](#omtplaceholderdefinition) 构建器，可继续链式设置属性。

### OmtPlaceholderDefinitionOptions

<!-- ccb-lua-class:OmtPlaceholderDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:5744</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5744)

配置omt placeholder 定义时传入的选项表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>grid</code> | <code>string[]</code> | 网格列表。 |

### OptionSliderDefinition

<!-- ccb-lua-class:OptionSliderDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:5691</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5691)

选项 slider构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (5):**

<!-- ccb-lua-function:OptionSliderDefinition.context -->
#### `OptionSliderDefinition:context(value)` {#optionsliderdefinition-context}

设置上下文属性，并返回构建器本身以便链式调用。

- **参数**
    - `value`（<code>string</code>）— 要写入的值。
- **返回值**
    - 返回 [<code>OptionSliderDefinition</code>](#optionsliderdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:OptionSliderDefinition.default_level -->
#### `OptionSliderDefinition:default_level(value)` {#optionsliderdefinition-default_level}

设置默认等级属性，并返回构建器本身以便链式调用。

- **参数**
    - `value`（<code>integer</code>）— 要写入的值。
- **返回值**
    - 返回 [<code>OptionSliderDefinition</code>](#optionsliderdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:OptionSliderDefinition.level -->
#### `OptionSliderDefinition:level(value)` {#optionsliderdefinition-level}

设置等级属性，并返回构建器本身以便链式调用。

- **参数**
    - `value`（[<code>OptionSliderLevel</code>](class-index.md#optionsliderlevel)）— 要写入的值。
- **返回值**
    - 返回 [<code>OptionSliderDefinition</code>](#optionsliderdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:OptionSliderDefinition.levels -->
#### `OptionSliderDefinition:levels(values)` {#optionsliderdefinition-levels}

设置等级属性，并返回构建器本身以便链式调用。

- **参数**
    - `values`（<code>OptionSliderLevel[]</code>）— 数值列表。
- **返回值**
    - 返回 [<code>OptionSliderDefinition</code>](#optionsliderdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:OptionSliderDefinition.name -->
#### `OptionSliderDefinition:name(value)` {#optionsliderdefinition-name}

设置名称属性，并返回构建器本身以便链式调用。

- **参数**
    - `value`（<code>string</code>）— 要写入的值。
- **返回值**
    - 返回 [<code>OptionSliderDefinition</code>](#optionsliderdefinition) 构建器，可继续链式设置属性。

### OptionSliderDefinitionOptions

<!-- ccb-lua-class:OptionSliderDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:5684</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5684)

配置选项 slider 定义时传入的选项表。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name</code> | <code>string</code> | 显示名称（或稳定名称）。 |
| <code>context?</code> | <code>string</code> | 上下文的名称或 ID。 |
| <code>default_level?</code> | <code>integer</code> | 默认等级的数值。 |
| <code>levels</code> | <code>OptionSliderLevel[]</code> | 等级列表。 |

### OrderedAmmunitionTypeOptions

<!-- ccb-lua-class:OrderedAmmunitionTypeOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7860</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7860)

配置有序弹药类型时传入的选项表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | 显示名称（或稳定名称）。 |
| <code>default_item</code> | <code>string</code> | 默认物品的名称或 ID。 |

### OrderedMagicType

<!-- ccb-lua-class:OrderedMagicType -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:8024</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L8024)

用于描述魔法类型的有序数据定义。

**字段 (14):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id?</code> | <code>string</code> | 唯一标识 ID。 |
| <code>abstract?</code> | <code>string</code> | 抽象基类的名称或 ID。 |
| <code>copy_from?</code> | <code>string</code> | 复制起始的名称或 ID。 |
| <code>get_level_formula?</code> | <code>string</code> | 读取等级 formula的名称或 ID。 |
| <code>exp_for_level_formula?</code> | <code>string</code> | 经验值对应等级 formula的名称或 ID。 |
| <code>casting_xp_formula?</code> | <code>string</code> | `casting_xp_formula`的名称或 ID。 |
| <code>failure_chance_formula?</code> | <code>string</code> | 失败概率 formula的名称或 ID。 |
| <code>energy_source?</code> | <code>string&#124;StaticSpellEnergy</code> | 对应能量来源的配置项。 |
| <code>cannot_cast_flags?</code> | <code>string&#124;string[]</code> | cannot 施放标记列表。 |
| <code>cannot_cast_message?</code> | <code>string&#124;LocalizedText</code> | cannot 施放消息（支持多语言翻译）。 |
| <code>max_book_level?</code> | <code>integer</code> | 最大书籍等级的数值。 |
| <code>failure_cost_fraction?</code> | <code>number</code> | 失败消耗 fraction的数值。 |
| <code>failure_experience_fraction?</code> | <code>number</code> | 失败经验 fraction的数值。 |
| <code>on_failure?</code> | <code>string</code> | 在失败的名称或 ID。 |

### OrderedMapExtraCollectionOptions

<!-- ccb-lua-class:OrderedMapExtraCollectionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:8073</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L8073)

配置有序地图额外 collection时传入的选项表。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>copy_from?</code> | <code>string</code> | 复制起始的名称或 ID。 |
| <code>chance?</code> | <code>integer</code> | 概率的数值。 |
| <code>extras?</code> | <code>WeightedMapExtra[]</code> | 额外内容列表。 |
| <code>add_extras?</code> | <code>WeightedMapExtra[]</code> | 添加额外内容列表。 |

### OrderedMapExtraGenerator

<!-- ccb-lua-class:OrderedMapExtraGenerator -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7878</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7878)

用于描述地图额外生成器的有序数据定义。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>method</code> | <code>&quot;null&quot;&#124;&quot;mapgen&quot;&#124;&quot;update_mapgen&quot;&#124;&quot;map_extra_function&quot;</code> | 对应方法的配置项。 |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

### OrderedMapExtraOptions

<!-- ccb-lua-class:OrderedMapExtraOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7882</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7882)

配置有序地图额外时传入的选项表。

**字段 (11):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>copy_from?</code> | <code>string</code> | 复制起始的名称或 ID。 |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | 显示名称（或稳定名称）。 |
| <code>description?</code> | <code>string&#124;LocalizedText</code> | 可读说明文字。 |
| <code>generator?</code> | [<code>OrderedMapExtraGenerator</code>](#orderedmapextragenerator) | 对应生成器的配置项。 |
| <code>symbol?</code> | <code>string</code> | 在地图或列表中显示的单个字符符号（物品未填时默认 `?`）。 |
| <code>color?</code> | <code>string</code> | 显示颜色名。 |
| <code>visibility?</code> | <code>string</code> | 可见度的名称或 ID。 |
| <code>z_levels?</code> | <code>[integer, integer]</code> | 对应楼层 Z等级的配置项。 |
| <code>flags?</code> | <code>string[]</code> | 标志列表。 |
| <code>add_flags?</code> | <code>string[]</code> | 添加标记列表。 |

### OrderedRegionSettingsForest

<!-- ccb-lua-class:OrderedRegionSettingsForest -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7952</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7952)

用于描述区域设置森林的有序数据定义。

**字段 (10):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>copy_from?</code> | <code>string</code> | 复制起始的名称或 ID。 |
| <code>noise_threshold_forest?</code> | <code>number</code> | noise 阈值森林的数值。 |
| <code>noise_threshold_forest_thick?</code> | <code>number</code> | noise 阈值森林 thick的数值。 |
| <code>noise_threshold_swamp_adjacent_water?</code> | <code>number</code> | noise 阈值 swamp 相邻水的数值。 |
| <code>noise_threshold_swamp_isolated?</code> | <code>number</code> | noise 阈值 swamp isolated的数值。 |
| <code>forest_threshold_limit?</code> | <code>number</code> | 森林阈值上限（数值）。 |
| <code>river_floodplain_buffer_distance_min?</code> | <code>integer</code> | river floodplain buffer 距离最小的数值。 |
| <code>river_floodplain_buffer_distance_max?</code> | <code>integer</code> | river floodplain buffer 距离最大的数值。 |
| <code>forest_threshold_increase?</code> | <code>[number,number,number,number]</code> | 对应森林阈值 increase的配置项。 |

### OrderedRegionSettingsForestMapgen

<!-- ccb-lua-class:OrderedRegionSettingsForestMapgen -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7983</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7983)

用于描述区域设置森林地图生成的有序数据定义。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>copy_from?</code> | <code>string</code> | 复制起始的名称或 ID。 |
| <code>biomes?</code> | <code>string[]</code> | `biomes`列表。 |
| <code>add_biomes?</code> | <code>string[]</code> | 添加 biomes列表。 |

### OrderedRegionSettingsForestTrail

<!-- ccb-lua-class:OrderedRegionSettingsForestTrail -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7967</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7967)

用于描述区域设置森林小径的有序数据定义。

**字段 (11):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>copy_from?</code> | <code>string</code> | 复制起始的名称或 ID。 |
| <code>chance?</code> | <code>integer</code> | 概率的数值。 |
| <code>border_point_chance?</code> | <code>integer</code> | border 点概率的数值。 |
| <code>minimum_forest_size?</code> | <code>integer</code> | 最小森林大小的数值。 |
| <code>random_point_min?</code> | <code>integer</code> | 随机点最小的数值。 |
| <code>random_point_max?</code> | <code>integer</code> | 随机点最大的数值。 |
| <code>random_point_size_scalar?</code> | <code>integer</code> | 随机点大小 scalar的数值。 |
| <code>trailhead_chance?</code> | <code>integer</code> | trailhead 概率的数值。 |
| <code>trailhead_road_distance?</code> | <code>integer</code> | trailhead road 距离的数值。 |
| <code>trailheads?</code> | <code>RegionWeightedId[]</code> | `trailheads`列表。 |

### OrderedRegionSettingsLake

<!-- ccb-lua-class:OrderedRegionSettingsLake -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7913</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7913)

用于描述区域设置湖泊的有序数据定义。

**字段 (7):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>copy_from?</code> | <code>string</code> | 复制起始的名称或 ID。 |
| <code>noise_threshold_lake?</code> | <code>number</code> | noise 阈值湖泊的数值。 |
| <code>lake_size_min?</code> | <code>integer</code> | 湖泊大小最小的数值。 |
| <code>lake_depth?</code> | <code>integer</code> | 湖泊深度的数值。 |
| <code>shore_terrains?</code> | <code>string[]</code> | 岸边地形列表。 |
| <code>shore_aliases?</code> | <code>{terrain:string,match:string,alias:string}[]</code> | 岸边 aliases列表。 |

### OrderedRegionSettingsMapExtras

<!-- ccb-lua-class:OrderedRegionSettingsMapExtras -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:8013</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L8013)

用于描述区域设置地图额外内容的有序数据定义。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>copy_from?</code> | <code>string</code> | 复制起始的名称或 ID。 |
| <code>extras?</code> | <code>string[]</code> | 额外内容列表。 |
| <code>add_extras?</code> | <code>string[]</code> | 添加额外内容列表。 |
| <code>remove_extras?</code> | <code>string[]</code> | 移除额外内容列表。 |

### OrderedRegionSettingsOcean

<!-- ccb-lua-class:OrderedRegionSettingsOcean -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7925</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7925)

用于描述区域设置海洋的有序数据定义。

**字段 (10):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>copy_from?</code> | <code>string</code> | 复制起始的名称或 ID。 |
| <code>noise_threshold_ocean?</code> | <code>number</code> | noise 阈值海洋的数值。 |
| <code>ocean_size_min?</code> | <code>integer</code> | 海洋大小最小的数值。 |
| <code>ocean_depth?</code> | <code>integer</code> | 海洋深度的数值。 |
| <code>sandy_beach_width?</code> | <code>integer</code> | sandy beach 宽度的数值。 |
| <code>ocean_start_north?</code> | <code>integer&#124;false</code> | 对应海洋开始 north的配置项。 |
| <code>ocean_start_east?</code> | <code>integer&#124;false</code> | 对应海洋开始 east的配置项。 |
| <code>ocean_start_west?</code> | <code>integer&#124;false</code> | 对应海洋开始 west的配置项。 |
| <code>ocean_start_south?</code> | <code>integer&#124;false</code> | 对应海洋开始 south的配置项。 |

### OrderedRegionSettingsRavine

<!-- ccb-lua-class:OrderedRegionSettingsRavine -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7940</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7940)

用于描述区域设置 ravine的有序数据定义。

**字段 (7):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>copy_from?</code> | <code>string</code> | 复制起始的名称或 ID。 |
| <code>num_ravines?</code> | <code>integer</code> | 数值 ravines的数值。 |
| <code>ravine_width?</code> | <code>integer</code> | ravine 宽度的数值。 |
| <code>ravine_range?</code> | <code>integer</code> | ravine 范围的数值。 |
| <code>ravine_depth?</code> | <code>integer</code> | ravine 深度的数值。 |
| <code>bottom_terrain?</code> | <code>string</code> | bottom 地形的名称或 ID。 |

### OrderedRegionSettingsRiver

<!-- ccb-lua-class:OrderedRegionSettingsRiver -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7901</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7901)

用于描述区域设置 river的有序数据定义。

**字段 (7):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>copy_from?</code> | <code>string</code> | 复制起始的名称或 ID。 |
| <code>river_scale?</code> | <code>integer</code> | river 比例尺的数值。 |
| <code>river_frequency?</code> | <code>number</code> | river 频率的数值。 |
| <code>river_branch_chance?</code> | <code>number</code> | river branch 概率的数值。 |
| <code>river_branch_remerge_chance?</code> | <code>number</code> | river branch remerge 概率的数值。 |
| <code>river_branch_scale_decrease?</code> | <code>number</code> | river branch 比例尺 decrease的数值。 |

### OrderedRegionSettingsTerrainFurniture

<!-- ccb-lua-class:OrderedRegionSettingsTerrainFurniture -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7992</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7992)

用于描述区域设置地形家具的有序数据定义。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>copy_from?</code> | <code>string</code> | 复制起始的名称或 ID。 |
| <code>replacements?</code> | <code>string[]</code> | `replacements`列表。 |

### OrderedRegionTerrainFurniture

<!-- ccb-lua-class:OrderedRegionTerrainFurniture -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:8000</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L8000)

用于描述区域地形家具的有序数据定义。

**字段 (8):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>copy_from?</code> | <code>string</code> | 复制起始的名称或 ID。 |
| <code>terrain?</code> | <code>string</code> | 地形的名称或 ID。 |
| <code>furniture?</code> | <code>string</code> | 家具的名称或 ID。 |
| <code>terrain_choices?</code> | <code>RegionWeightedId[]</code> | 地形选项列表。 |
| <code>furniture_choices?</code> | <code>RegionWeightedId[]</code> | 家具选项列表。 |
| <code>add_terrain_choices?</code> | <code>RegionWeightedId[]</code> | 添加地形选项列表。 |
| <code>add_furniture_choices?</code> | <code>RegionWeightedId[]</code> | 添加家具选项列表。 |

### OrderedSpellStat

<!-- ccb-lua-class:OrderedSpellStat -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:21159</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L21159)

用于描述法术属性的有序数据定义。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>handler</code> | <code>string</code> | 回调的名称或 ID。 |
| <code>fallback</code> | <code>number</code> | 默认值（数值）。 |

### OrderedVehiclePartLocationOptions

<!-- ccb-lua-class:OrderedVehiclePartLocationOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7868</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7868)

配置有序载具部件位置时传入的选项表。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name</code> | <code>string&#124;LocalizedText</code> | 显示名称（或稳定名称）。 |
| <code>description?</code> | <code>string&#124;LocalizedText</code> | 可读说明文字。 |
| <code>z_order?</code> | <code>integer</code> | 楼层 Z顺序的数值。 |
| <code>list_order?</code> | <code>integer</code> | 列表顺序的数值。 |

### OverlayOrderDefinition

<!-- ccb-lua-class:OverlayOrderDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4048</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4048)

overlay 顺序构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (1):**

<!-- ccb-lua-function:OverlayOrderDefinition.mutation -->
#### `OverlayOrderDefinition:mutation(mutation_id, order)` {#overlayorderdefinition-mutation}

设置突变属性，并返回构建器本身以便链式调用。

- **参数**
    - `mutation_id`（<code>string</code>）— 突变 ID。
    - `order`（<code>integer</code>）— 顺序的数值。
- **返回值**
    - 返回 [<code>OverlayOrderDefinition</code>](#overlayorderdefinition) 构建器，可继续链式设置属性。

### OvermapConnectionDefinition

<!-- ccb-lua-class:OvermapConnectionDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2337</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2337)

大地图连接构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (1):**

<!-- ccb-lua-function:OvermapConnectionDefinition.subtype -->
#### `OvermapConnectionDefinition:subtype(terrain, basic_cost, locations, orthogonal, perpendicular_crossing)` {#overmapconnectiondefinition-subtype}

设置`subtype`属性，并返回构建器本身以便链式调用。

- **参数**
    - `terrain`（<code>string</code>）— 地形的名称或 ID。
    - `basic_cost`（<code>integer</code>）— basic 消耗的数值。
    - `locations`（<code>string[]</code>）— 地点列表。
    - `orthogonal`（<code>boolean</code>）— 是否开启`orthogonal`。
    - `perpendicular_crossing`（<code>boolean</code>）— 是否开启`perpendicular_crossing`。
- **返回值**
    - 返回 [<code>OvermapConnectionDefinition</code>](#overmapconnectiondefinition) 构建器，可继续链式设置属性。

### OvermapConnectionDefinitionOptions

<!-- ccb-lua-class:OvermapConnectionDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2334</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2334)

配置大地图连接定义时传入的选项表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

### OvermapLandUseCodeDefinition

<!-- ccb-lua-class:OvermapLandUseCodeDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3548</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3548)

大地图 land 使用代码构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

### OvermapLandUseCodeDefinitionOptions

<!-- ccb-lua-class:OvermapLandUseCodeDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3540</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3540)

配置大地图 land 使用代码定义时传入的选项表。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>code?</code> | <code>integer</code> | 机器可识别的错误代码或状态代码。 |
| <code>name?</code> | <code>string</code> | 显示名称（或稳定名称）。 |
| <code>description?</code> | <code>string</code> | 可读说明文字。 |
| <code>symbol</code> | <code>string</code> | 在地图或列表中显示的单个字符符号（物品未填时默认 `?`）。 |
| <code>color?</code> | <code>string</code> | 显示颜色名。 |

### OvermapLocationDefinition

<!-- ccb-lua-class:OvermapLocationDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3577</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3577)

大地图位置构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (2):**

<!-- ccb-lua-function:OvermapLocationDefinition.terrain -->
#### `OvermapLocationDefinition:terrain(terrain_type_id)` {#overmaplocationdefinition-terrain}

设置地形属性，并返回构建器本身以便链式调用。

- **参数**
    - `terrain_type_id`（<code>string</code>）— 地形类型 ID。
- **返回值**
    - 返回 [<code>OvermapLocationDefinition</code>](#overmaplocationdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:OvermapLocationDefinition.terrain_flag -->
#### `OvermapLocationDefinition:terrain_flag(flag)` {#overmaplocationdefinition-terrain_flag}

设置地形标记属性，并返回构建器本身以便链式调用。

- **参数**
    - `flag`（<code>string</code>）— 标志名。
- **返回值**
    - 返回 [<code>OvermapLocationDefinition</code>](#overmaplocationdefinition) 构建器，可继续链式设置属性。

### OvermapLocationDefinitionOptions

<!-- ccb-lua-class:OvermapLocationDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3572</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3572)

配置大地图位置定义时传入的选项表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>terrains?</code> | <code>string[]</code> | 地形列表。 |
| <code>flags?</code> | <code>string[]</code> | 标志列表。 |

### OvermapSpecialDefinition

<!-- ccb-lua-class:OvermapSpecialDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6680</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6680)

大地图特殊构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

### OvermapSpecialDefinitionOptions

<!-- ccb-lua-class:OvermapSpecialDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6664</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6664)

配置大地图特殊定义时传入的选项表。

**字段 (14):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>condition_handler?</code> | <code>string</code> | 条件回调的名称或 ID。 |
| <code>on_place?</code> | <code>string</code> | 在地点的名称或 ID。 |
| <code>terrains?</code> | <code>OvermapSpecialTerrainOptions[]</code> | 地形列表。 |
| <code>mutable_overmaps?</code> | <code>table&lt;string, MutableOvermapSpecialTerrainOptions&gt;</code> | mutable 大地图键值表。 |
| <code>overmaps?</code> | <code>table&lt;string, MutableOvermapSpecialTerrainOptions&gt;</code> | 大地图键值表。 |
| <code>connections?</code> | <code>OvermapSpecialConnectionOptions[]</code> | 连接列表。 |
| <code>locations?</code> | <code>string[]</code> | 地点列表。 |
| <code>flags?</code> | <code>string[]</code> | 标志列表。 |
| <code>city_size?</code> | <code>integer[]</code> | 城市大小列表。 |
| <code>city_distance?</code> | <code>integer[]</code> | 城市距离列表。 |
| <code>occurrences?</code> | <code>integer[]</code> | `occurrences`列表。 |
| <code>priority?</code> | <code>integer</code> | 优先级的数值。 |
| <code>rotate?</code> | <code>boolean</code> | 是否开启`rotate`。 |

### OvermapTerrainDefinition

<!-- ccb-lua-class:OvermapTerrainDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6637</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6637)

大地图地形构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

### OvermapTerrainDefinitionOptions

<!-- ccb-lua-class:OvermapTerrainDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6623</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6623)

配置大地图地形定义时传入的选项表。

**字段 (12):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | 显示名称（或稳定名称）。 |
| <code>symbol?</code> | <code>string</code> | 在地图或列表中显示的单个字符符号（物品未填时默认 `?`）。 |
| <code>color?</code> | <code>string</code> | 显示颜色名。 |
| <code>see_cost?</code> | <code>string</code> | 看见消耗的名称或 ID。 |
| <code>travel_cost?</code> | <code>string</code> | travel 消耗的名称或 ID。 |
| <code>on_entry?</code> | <code>string</code> | 在条目的名称或 ID。 |
| <code>on_exit?</code> | <code>string</code> | 在 exit的名称或 ID。 |
| <code>default_map_data?</code> | <code>string</code> | 默认地图数据的名称或 ID。 |
| <code>vision_levels?</code> | <code>string</code> | 视野等级的名称或 ID。 |
| <code>monster_density?</code> | <code>integer</code> | 怪物 density的数值。 |
| <code>flags?</code> | <code>string[]</code> | 标志列表。 |

### OvermapTileToken

<!-- ccb-lua-class:OvermapTileToken -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:515</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L515)

用于描述方格令牌的大地图相关类型。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>position</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | 坐标。 |
| <code>runtime_generation</code> | <code>integer</code> | 运行时世代的数值。 |
| <code>world_generation</code> | <code>integer</code> | 世界世代的数值。 |
| <code>owner_generation</code> | <code>integer</code> | 所属方世代的数值。 |
| <code>is_valid</code> | <code>fun(self: OvermapTileToken): boolean</code> | 是否是否有效回调函数。 |
| <code>__tostring</code> | <code>fun(self: OvermapTileToken): string</code> | `__tostring`回调函数。 |

**运算符:** <code>eq(OvermapTileToken): boolean Equality compares the absolute OMT position and runtime/world/owner identity generations.</code>

### OvermapVisionDefinition

<!-- ccb-lua-class:OvermapVisionDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3561</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3561)

大地图视野构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (2):**

<!-- ccb-lua-function:OvermapVisionDefinition.appearance -->
#### `OvermapVisionDefinition:appearance(options)` {#overmapvisiondefinition-appearance}

设置`appearance`属性，并返回构建器本身以便链式调用。

- **参数**
    - `options`（[<code>OvermapVisionAppearanceOptions</code>](class-index.md#overmapvisionappearanceoptions)）— 配置选项表。
- **返回值**
    - 返回 [<code>OvermapVisionDefinition</code>](#overmapvisiondefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:OvermapVisionDefinition.blend_adjacent -->
#### `OvermapVisionDefinition:blend_adjacent()` {#overmapvisiondefinition-blend_adjacent}

设置blend 相邻属性，并返回构建器本身以便链式调用。

- **参数**
    - 无需传参
- **返回值**
    - 返回 [<code>OvermapVisionDefinition</code>](#overmapvisiondefinition) 构建器，可继续链式设置属性。

### OvermapVisionDefinitionOptions

<!-- ccb-lua-class:OvermapVisionDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3552</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3552)

配置大地图视野定义时传入的选项表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

### PlantLifecycleDefinition

<!-- ccb-lua-class:PlantLifecycleDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7017</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7017)

`PlantLifecycle`构建器，可继续链式设置属性。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>any</code> | 唯一标识 ID。 |
| <code>on</code> | <code>any</code> | 对应在的配置项。 |

### PlaylistDefinition

<!-- ccb-lua-class:PlaylistDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4204</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4204)

`Playlist`构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (1):**

<!-- ccb-lua-function:PlaylistDefinition.track -->
#### `PlaylistDefinition:track(relative_file, volume)` {#playlistdefinition-track}

设置`track`属性，并返回构建器本身以便链式调用。

- **参数**
    - `relative_file`（<code>string</code>）— relative 文件的名称或 ID。
    - `volume`（<code>integer</code>，可选）— 体积的数值。
- **返回值**
    - 返回 [<code>PlaylistDefinition</code>](#playlistdefinition) 构建器，可继续链式设置属性。

### PlaylistDefinitionOptions

<!-- ccb-lua-class:PlaylistDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4200</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4200)

配置playlist 定义时传入的选项表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>shuffle?</code> | <code>boolean</code> | 是否开启`shuffle`。 |

### PostProcessGeneratorDefinition

<!-- ccb-lua-class:PostProcessGeneratorDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7021</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7021)

后置 process 生成器构建器，可继续链式设置属性。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>any</code> | 唯一标识 ID。 |
| <code>stage</code> | <code>any</code> | 对应`stage`的配置项。 |

### ProfessionDefinition

<!-- ccb-lua-class:ProfessionDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7025</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7025)

职业构建器，可继续链式设置属性。

**字段 (18):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>addiction</code> | <code>any</code> | 对应成瘾的配置项。 |
| <code>cbm</code> | <code>any</code> | 对应`cbm`的配置项。 |
| <code>flag</code> | <code>any</code> | 对应标记的配置项。 |
| <code>forbid_trait</code> | <code>any</code> | 对应forbid 特性的配置项。 |
| <code>hobby</code> | <code>any</code> | 对应`hobby`的配置项。 |
| <code>id</code> | <code>any</code> | 唯一标识 ID。 |
| <code>items</code> | <code>any</code> | 当前页返回的结果数组。 |
| <code>martial_art</code> | <code>any</code> | 对应武术艺术的配置项。 |
| <code>martial_art_choice</code> | <code>any</code> | 对应武术艺术选项的配置项。 |
| <code>mission</code> | <code>any</code> | 对应任务的配置项。 |
| <code>on_start</code> | <code>any</code> | 对应在开始的配置项。 |
| <code>pet</code> | <code>any</code> | 对应宠物的配置项。 |
| <code>proficiency</code> | <code>any</code> | 对应专长的配置项。 |
| <code>recipe</code> | <code>any</code> | 对应配方的配置项。 |
| <code>requirement</code> | <code>any</code> | 对应材料需求的配置项。 |
| <code>skill</code> | <code>any</code> | 对应技能的配置项。 |
| <code>spell</code> | <code>any</code> | 对应法术的配置项。 |
| <code>trait</code> | <code>any</code> | 对应特性的配置项。 |

### ProfessionDefinitionOptions

<!-- ccb-lua-class:ProfessionDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7493</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7493)

配置职业定义时传入的选项表。

**字段 (8):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | 显示名称（或稳定名称）。 |
| <code>name_male?</code> | <code>string&#124;LocalizedText</code> | 名称男性（支持多语言翻译）。 |
| <code>name_female?</code> | <code>string&#124;LocalizedText</code> | 名称 female（支持多语言翻译）。 |
| <code>description?</code> | <code>string&#124;LocalizedText</code> | 可读说明文字。 |
| <code>description_male?</code> | <code>string&#124;LocalizedText</code> | 说明男性（支持多语言翻译）。 |
| <code>description_female?</code> | <code>string&#124;LocalizedText</code> | 说明 female（支持多语言翻译）。 |
| <code>[string]</code> | <code>any</code> | 允许附带的其他扩展键值。 |

### ProfessionGroupDefinition

<!-- ccb-lua-class:ProfessionGroupDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3592</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3592)

职业分组构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (1):**

<!-- ccb-lua-function:ProfessionGroupDefinition.profession -->
#### `ProfessionGroupDefinition:profession(profession_id)` {#professiongroupdefinition-profession}

设置职业属性，并返回构建器本身以便链式调用。

- **参数**
    - `profession_id`（<code>string</code>）— 职业 ID。
- **返回值**
    - 返回 [<code>ProfessionGroupDefinition</code>](#professiongroupdefinition) 构建器，可继续链式设置属性。

### ProfessionGroupDefinitionOptions

<!-- ccb-lua-class:ProfessionGroupDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3589</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3589)

配置职业分组定义时传入的选项表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

### ProfessionItemBonusDefinition

<!-- ccb-lua-class:ProfessionItemBonusDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7045</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7045)

职业物品加成构建器，可继续链式设置属性。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>any</code> | 唯一标识 ID。 |
| <code>when</code> | <code>any</code> | 对应条件的配置项。 |

### ProfessionItemSubstitutionDefinition

<!-- ccb-lua-class:ProfessionItemSubstitutionDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7049</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7049)

职业物品 substitution构建器，可继续链式设置属性。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>any</code> | 唯一标识 ID。 |
| <code>when</code> | <code>any</code> | 对应条件的配置项。 |

### ProficiencyCategoryDefinition

<!-- ccb-lua-class:ProficiencyCategoryDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6426</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6426)

专长分类构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

### ProficiencyCategoryDefinitionOptions

<!-- ccb-lua-class:ProficiencyCategoryDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6421</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6421)

配置专长分类定义时传入的选项表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | 显示名称（或稳定名称）。 |
| <code>description</code> | <code>string&#124;LocalizedText</code> | 可读说明文字。 |

### ProficiencyDefinition

<!-- ccb-lua-class:ProficiencyDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6444</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6444)

专长构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (2):**

<!-- ccb-lua-function:ProficiencyDefinition.bonus -->
#### `ProficiencyDefinition:bonus(category, attribute, value)` {#proficiencydefinition-bonus}

设置加成属性，并返回构建器本身以便链式调用。

- **参数**
    - `category`（<code>string</code>）— 分类的名称或 ID。
    - `attribute`（<code>&#x27;strength&#x27;|&#x27;dexterity&#x27;|&#x27;intelligence&#x27;|&#x27;perception&#x27;|&#x27;stamina&#x27;</code>）— 指定属性。
    - `value`（<code>number</code>）— 要写入的值。
- **返回值**
    - 返回 [<code>ProficiencyDefinition</code>](#proficiencydefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:ProficiencyDefinition.requires -->
#### `ProficiencyDefinition:requires(proficiency_id)` {#proficiencydefinition-requires}

设置需要属性，并返回构建器本身以便链式调用。

- **参数**
    - `proficiency_id`（<code>string</code>）— 专长 ID。
- **返回值**
    - 返回 [<code>ProficiencyDefinition</code>](#proficiencydefinition) 构建器，可继续链式设置属性。

### ProficiencyDefinitionOptions

<!-- ccb-lua-class:ProficiencyDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6430</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6430)

配置专长定义时传入的选项表。

**字段 (12):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | 显示名称（或稳定名称）。 |
| <code>description</code> | <code>string&#124;LocalizedText</code> | 可读说明文字。 |
| <code>category</code> | <code>string</code> | 分类的名称或 ID。 |
| <code>time_to_learn_turns?</code> | <code>integer</code> | 时间到学习回合数（数值）。 |
| <code>time_multiplier?</code> | <code>number</code> | 时间倍率的数值。 |
| <code>skill_penalty?</code> | <code>number</code> | 技能惩罚的数值。 |
| <code>weakpoint_bonus?</code> | <code>number</code> | 弱点加成的数值。 |
| <code>weakpoint_penalty?</code> | <code>number</code> | 弱点惩罚的数值。 |
| <code>can_learn?</code> | <code>boolean</code> | 控制是否能学习。 |
| <code>ignore_focus?</code> | <code>boolean</code> | 是否开启ignore 专注。 |
| <code>teachable?</code> | <code>boolean</code> | 是否开启可传授。 |

### RecipeCategoryDefinition

<!-- ccb-lua-class:RecipeCategoryDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6413</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6413)

配方分类构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (1):**

<!-- ccb-lua-function:RecipeCategoryDefinition.subcategory -->
#### `RecipeCategoryDefinition:subcategory(id)` {#recipecategorydefinition-subcategory}

设置子分类属性，并返回构建器本身以便链式调用。

- **参数**
    - `id`（<code>string</code>）— 唯一 ID。
- **返回值**
    - 返回 [<code>RecipeCategoryDefinition</code>](#recipecategorydefinition) 构建器，可继续链式设置属性。

### RecipeCategoryDefinitionOptions

<!-- ccb-lua-class:RecipeCategoryDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6406</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6406)

配置配方分类定义时传入的选项表。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>hidden?</code> | <code>boolean</code> | 是否开启`hidden`。 |
| <code>practice?</code> | <code>boolean</code> | 是否开启练习。 |
| <code>building?</code> | <code>boolean</code> | 是否开启建筑。 |
| <code>wildcard?</code> | <code>boolean</code> | 是否开启`wildcard`。 |

### RecipeDefinitionOptions

<!-- ccb-lua-class:RecipeDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:1850</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L1850)

新建合成或拆解配方时的配置表（普通配方默认分类 `CC_OTHER`/`CSC_OTHER_OTHER` 且 `autolearn = true`）。

**字段 (28):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>obsolete?</code> | <code>boolean</code> | 是否开启已弃用。 |
| <code>result_multiplier?</code> | <code>integer</code> | 结果倍率的数值。 |
| <code>result?</code> | <code>string</code> | 结果的名称或 ID。 |
| <code>scripted_output?</code> | <code>boolean</code> | 是否开启scripted 输出。 |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | 显示名称（或稳定名称）。 |
| <code>description?</code> | <code>string&#124;LocalizedText</code> | 可读说明文字。 |
| <code>flags?</code> | <code>string[]</code> | 标志列表。 |
| <code>category?</code> | <code>string</code> | 分类的名称或 ID。 |
| <code>subcategory?</code> | <code>string</code> | 子分类的名称或 ID。 |
| <code>skill?</code> | <code>string</code> | 技能的名称或 ID。 |
| <code>difficulty?</code> | <code>integer</code> | 难度的数值。 |
| <code>duration_moves?</code> | <code>integer</code> | 时长耗时的数值。 |
| <code>autolearn?</code> | <code>boolean</code> | 是否开启自动学会。 |
| <code>never_learn?</code> | <code>boolean</code> | 是否开启never 学习。 |
| <code>reversible?</code> | <code>boolean</code> | 是否开启可拆解。 |
| <code>disassembly_moves?</code> | <code>integer</code> | 拆解耗时的数值。 |
| <code>variant?</code> | <code>string</code> | 变体的名称或 ID。 |
| <code>contained?</code> | <code>boolean</code> | 是否开启`contained`。 |
| <code>container?</code> | <code>string</code> | 容器的名称或 ID。 |
| <code>container_variant?</code> | <code>string</code> | 容器变体的名称或 ID。 |
| <code>sealed?</code> | <code>boolean</code> | 是否开启密封。 |
| <code>practice?</code> | <code>boolean&#124;RecipePracticeOptions</code> | 对应练习的配置项。 |
| <code>character_resources?</code> | [<code>RecipeCharacterResources</code>](class-index.md#recipecharacterresources) | 对应角色资源的配置项。 |
| <code>uncraft?</code> | <code>boolean</code> | 是否开启拆解。 |
| <code>activity_level?</code> | <code>number</code> | 活动等级的数值。 |
| <code>morale_bonus?</code> | <code>integer</code> | 士气加成的数值。 |
| <code>morale_duration_turns?</code> | <code>integer</code> | 士气时长回合数（数值）。 |

### RecipeGroupDefinition

<!-- ccb-lua-class:RecipeGroupDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2161</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2161)

配方分组构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (3):**

<!-- ccb-lua-function:RecipeGroupDefinition.recipe -->
#### `RecipeGroupDefinition:recipe(recipe_id, description)` {#recipegroupdefinition-recipe}

设置配方属性，并返回构建器本身以便链式调用。

- **参数**
    - `recipe_id`（<code>string</code>）— 配方 ID。
    - `description`（<code>string|LocalizedText</code>）— 说明（支持多语言翻译）。
- **返回值**
    - 返回 [<code>RecipeGroupDefinition</code>](#recipegroupdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RecipeGroupDefinition.terrain -->
#### `RecipeGroupDefinition:terrain(recipe_id, overmap_terrain, match_type)` {#recipegroupdefinition-terrain}

设置地形属性，并返回构建器本身以便链式调用。

- **参数**
    - `recipe_id`（<code>string</code>）— 配方 ID。
    - `overmap_terrain`（<code>string</code>）— 大地图地形的名称或 ID。
    - `match_type`（<code>&#x27;EXACT&#x27;|&#x27;TYPE&#x27;|&#x27;SUBTYPE&#x27;|&#x27;PREFIX&#x27;|&#x27;CONTAINS&#x27;</code>）— 指定匹配类型。
- **返回值**
    - 返回 [<code>RecipeGroupDefinition</code>](#recipegroupdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RecipeGroupDefinition.terrain_parameter -->
#### `RecipeGroupDefinition:terrain_parameter(recipe_id, parameter, values)` {#recipegroupdefinition-terrain_parameter}

设置地形 parameter属性，并返回构建器本身以便链式调用。

- **参数**
    - `recipe_id`（<code>string</code>）— 配方 ID。
    - `parameter`（<code>string</code>）— `parameter`的名称或 ID。
    - `values`（<code>string[]</code>）— 数值列表。
- **返回值**
    - 返回 [<code>RecipeGroupDefinition</code>](#recipegroupdefinition) 构建器，可继续链式设置属性。

### RecipeGroupDefinitionOptions

<!-- ccb-lua-class:RecipeGroupDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2157</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2157)

配置配方分组定义时传入的选项表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>building_type?</code> | <code>string</code> | 建筑类型的名称或 ID。 |

### RegionSettingsCityDefinition

<!-- ccb-lua-class:RegionSettingsCityDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:5968</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5968)

区域设置城市构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (17):**

<!-- ccb-lua-function:RegionSettingsCityDefinition.add_house -->
#### `RegionSettingsCityDefinition:add_house(special_id, weight)` {#regionsettingscitydefinition-add_house}

设置添加 house属性，并返回构建器本身以便链式调用。

- **参数**
    - `special_id`（<code>string</code>）— 特殊 ID。
    - `weight`（<code>integer</code>）— 重量（数值）。
- **返回值**
    - 返回 [<code>RegionSettingsCityDefinition</code>](#regionsettingscitydefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RegionSettingsCityDefinition.add_park -->
#### `RegionSettingsCityDefinition:add_park(special_id, weight)` {#regionsettingscitydefinition-add_park}

设置添加 park属性，并返回构建器本身以便链式调用。

- **参数**
    - `special_id`（<code>string</code>）— 特殊 ID。
    - `weight`（<code>integer</code>）— 重量（数值）。
- **返回值**
    - 返回 [<code>RegionSettingsCityDefinition</code>](#regionsettingscitydefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RegionSettingsCityDefinition.add_shop -->
#### `RegionSettingsCityDefinition:add_shop(special_id, weight)` {#regionsettingscitydefinition-add_shop}

设置添加商店属性，并返回构建器本身以便链式调用。

- **参数**
    - `special_id`（<code>string</code>）— 特殊 ID。
    - `weight`（<code>integer</code>）— 重量（数值）。
- **返回值**
    - 返回 [<code>RegionSettingsCityDefinition</code>](#regionsettingscitydefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RegionSettingsCityDefinition.city_size -->
#### `RegionSettingsCityDefinition:city_size(value)` {#regionsettingscitydefinition-city_size}

设置城市大小属性，并返回构建器本身以便链式调用。

- **参数**
    - `value`（<code>integer</code>）— 要写入的值。
- **返回值**
    - 返回 [<code>RegionSettingsCityDefinition</code>](#regionsettingscitydefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RegionSettingsCityDefinition.city_spacing -->
#### `RegionSettingsCityDefinition:city_spacing(value)` {#regionsettingscitydefinition-city_spacing}

设置城市 spacing属性，并返回构建器本身以便链式调用。

- **参数**
    - `value`（<code>integer</code>）— 要写入的值。
- **返回值**
    - 返回 [<code>RegionSettingsCityDefinition</code>](#regionsettingscitydefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RegionSettingsCityDefinition.house -->
#### `RegionSettingsCityDefinition:house(special_id, weight)` {#regionsettingscitydefinition-house}

设置`house`属性，并返回构建器本身以便链式调用。

- **参数**
    - `special_id`（<code>string</code>）— 特殊 ID。
    - `weight`（<code>integer</code>）— 重量（数值）。
- **返回值**
    - 返回 [<code>RegionSettingsCityDefinition</code>](#regionsettingscitydefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RegionSettingsCityDefinition.houses -->
#### `RegionSettingsCityDefinition:houses(table)` {#regionsettingscitydefinition-houses}

设置`houses`属性，并返回构建器本身以便链式调用。

- **参数**
    - `table`（<code>PlatformWeightedEntry[]</code>）— 表列表。
- **返回值**
    - 返回 [<code>RegionSettingsCityDefinition</code>](#regionsettingscitydefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RegionSettingsCityDefinition.is_megacity -->
#### `RegionSettingsCityDefinition:is_megacity(value)` {#regionsettingscitydefinition-is_megacity}

判断是否设置了`megacity`。

- **参数**
    - `value`（<code>boolean</code>）— 要写入的值。
- **返回值**
    - 返回 [<code>RegionSettingsCityDefinition</code>](#regionsettingscitydefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RegionSettingsCityDefinition.name_snippet -->
#### `RegionSettingsCityDefinition:name_snippet(value)` {#regionsettingscitydefinition-name_snippet}

设置名称文本片段属性，并返回构建器本身以便链式调用。

- **参数**
    - `value`（<code>string</code>）— 要写入的值。
- **返回值**
    - 返回 [<code>RegionSettingsCityDefinition</code>](#regionsettingscitydefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RegionSettingsCityDefinition.park -->
#### `RegionSettingsCityDefinition:park(special_id, weight)` {#regionsettingscitydefinition-park}

设置`park`属性，并返回构建器本身以便链式调用。

- **参数**
    - `special_id`（<code>string</code>）— 特殊 ID。
    - `weight`（<code>integer</code>）— 重量（数值）。
- **返回值**
    - 返回 [<code>RegionSettingsCityDefinition</code>](#regionsettingscitydefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RegionSettingsCityDefinition.park_radius -->
#### `RegionSettingsCityDefinition:park_radius(value)` {#regionsettingscitydefinition-park_radius}

设置park 半径属性，并返回构建器本身以便链式调用。

- **参数**
    - `value`（<code>integer</code>）— 要写入的值。
- **返回值**
    - 返回 [<code>RegionSettingsCityDefinition</code>](#regionsettingscitydefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RegionSettingsCityDefinition.park_sigma -->
#### `RegionSettingsCityDefinition:park_sigma(value)` {#regionsettingscitydefinition-park_sigma}

设置`park_sigma`属性，并返回构建器本身以便链式调用。

- **参数**
    - `value`（<code>integer</code>）— 要写入的值。
- **返回值**
    - 返回 [<code>RegionSettingsCityDefinition</code>](#regionsettingscitydefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RegionSettingsCityDefinition.parks -->
#### `RegionSettingsCityDefinition:parks(table)` {#regionsettingscitydefinition-parks}

设置`parks`属性，并返回构建器本身以便链式调用。

- **参数**
    - `table`（<code>PlatformWeightedEntry[]</code>）— 表列表。
- **返回值**
    - 返回 [<code>RegionSettingsCityDefinition</code>](#regionsettingscitydefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RegionSettingsCityDefinition.shop -->
#### `RegionSettingsCityDefinition:shop(special_id, weight)` {#regionsettingscitydefinition-shop}

设置商店属性，并返回构建器本身以便链式调用。

- **参数**
    - `special_id`（<code>string</code>）— 特殊 ID。
    - `weight`（<code>integer</code>）— 重量（数值）。
- **返回值**
    - 返回 [<code>RegionSettingsCityDefinition</code>](#regionsettingscitydefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RegionSettingsCityDefinition.shop_radius -->
#### `RegionSettingsCityDefinition:shop_radius(value)` {#regionsettingscitydefinition-shop_radius}

设置商店半径属性，并返回构建器本身以便链式调用。

- **参数**
    - `value`（<code>integer</code>）— 要写入的值。
- **返回值**
    - 返回 [<code>RegionSettingsCityDefinition</code>](#regionsettingscitydefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RegionSettingsCityDefinition.shop_sigma -->
#### `RegionSettingsCityDefinition:shop_sigma(value)` {#regionsettingscitydefinition-shop_sigma}

设置商店 sigma属性，并返回构建器本身以便链式调用。

- **参数**
    - `value`（<code>integer</code>）— 要写入的值。
- **返回值**
    - 返回 [<code>RegionSettingsCityDefinition</code>](#regionsettingscitydefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RegionSettingsCityDefinition.shops -->
#### `RegionSettingsCityDefinition:shops(table)` {#regionsettingscitydefinition-shops}

设置`shops`属性，并返回构建器本身以便链式调用。

- **参数**
    - `table`（<code>PlatformWeightedEntry[]</code>）— 表列表。
- **返回值**
    - 返回 [<code>RegionSettingsCityDefinition</code>](#regionsettingscitydefinition) 构建器，可继续链式设置属性。

### RegionSettingsCityDefinitionOptions

<!-- ccb-lua-class:RegionSettingsCityDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:5950</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5950)

配置区域设置城市定义时传入的选项表。

**字段 (16):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>extends?</code> | <code>string</code> | `extends`的名称或 ID。 |
| <code>is_megacity?</code> | <code>boolean</code> | 控制是否 megacity。 |
| <code>city_size?</code> | <code>integer</code> | 城市大小的数值。 |
| <code>city_spacing?</code> | <code>integer</code> | 城市 spacing的数值。 |
| <code>shop_radius?</code> | <code>integer</code> | 商店半径的数值。 |
| <code>shop_sigma?</code> | <code>integer</code> | 商店 sigma的数值。 |
| <code>park_radius?</code> | <code>integer</code> | park 半径的数值。 |
| <code>park_sigma?</code> | <code>integer</code> | `park_sigma`的数值。 |
| <code>name_snippet?</code> | <code>string</code> | 名称文本片段的名称或 ID。 |
| <code>houses?</code> | <code>PlatformWeightedEntry[]</code> | `houses`列表。 |
| <code>add_houses?</code> | <code>PlatformWeightedEntry[]</code> | 添加 houses列表。 |
| <code>shops?</code> | <code>PlatformWeightedEntry[]</code> | `shops`列表。 |
| <code>add_shops?</code> | <code>PlatformWeightedEntry[]</code> | 添加 shops列表。 |
| <code>parks?</code> | <code>PlatformWeightedEntry[]</code> | `parks`列表。 |
| <code>add_parks?</code> | <code>PlatformWeightedEntry[]</code> | 添加 parks列表。 |

### RegionSettingsDefinition

<!-- ccb-lua-class:RegionSettingsDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:5542</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5542)

区域设置构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (31):**

<!-- ccb-lua-function:RegionSettingsDefinition.cities -->
#### `RegionSettingsDefinition:cities(value)` {#regionsettingsdefinition-cities}

设置`cities`属性，并返回构建器本身以便链式调用。

- **参数**
    - `value`（<code>string</code>）— 要写入的值。
- **返回值**
    - 返回 [<code>RegionSettingsDefinition</code>](#regionsettingsdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RegionSettingsDefinition.default_groundcover -->
#### `RegionSettingsDefinition:default_groundcover(values)` {#regionsettingsdefinition-default_groundcover}

设置默认 groundcover属性，并返回构建器本身以便链式调用。

- **参数**
    - `values`（<code>PlatformWeightedEntry[]</code>）— 数值列表。
- **返回值**
    - 返回 [<code>RegionSettingsDefinition</code>](#regionsettingsdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RegionSettingsDefinition.default_oter -->
#### `RegionSettingsDefinition:default_oter(values)` {#regionsettingsdefinition-default_oter}

设置默认 oter属性，并返回构建器本身以便链式调用。

- **参数**
    - `values`（<code>string[]</code>）— 数值列表。
- **返回值**
    - 返回 [<code>RegionSettingsDefinition</code>](#regionsettingsdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RegionSettingsDefinition.feature_blacklisted -->
#### `RegionSettingsDefinition:feature_blacklisted(flag)` {#regionsettingsdefinition-feature_blacklisted}

设置`feature_blacklisted`属性，并返回构建器本身以便链式调用。

- **参数**
    - `flag`（<code>string</code>）— 标志名。
- **返回值**
    - 返回 [<code>RegionSettingsDefinition</code>](#regionsettingsdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RegionSettingsDefinition.feature_whitelisted -->
#### `RegionSettingsDefinition:feature_whitelisted(flag)` {#regionsettingsdefinition-feature_whitelisted}

设置`feature_whitelisted`属性，并返回构建器本身以便链式调用。

- **参数**
    - `flag`（<code>string</code>）— 标志名。
- **返回值**
    - 返回 [<code>RegionSettingsDefinition</code>](#regionsettingsdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RegionSettingsDefinition.forest_composition -->
#### `RegionSettingsDefinition:forest_composition(value)` {#regionsettingsdefinition-forest_composition}

设置森林 composition属性，并返回构建器本身以便链式调用。

- **参数**
    - `value`（<code>string</code>）— 要写入的值。
- **返回值**
    - 返回 [<code>RegionSettingsDefinition</code>](#regionsettingsdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RegionSettingsDefinition.forest_trails -->
#### `RegionSettingsDefinition:forest_trails(value)` {#regionsettingsdefinition-forest_trails}

设置森林 trails属性，并返回构建器本身以便链式调用。

- **参数**
    - `value`（<code>string|false</code>）— 要写入的值。
- **返回值**
    - 返回 [<code>RegionSettingsDefinition</code>](#regionsettingsdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RegionSettingsDefinition.forests -->
#### `RegionSettingsDefinition:forests(value)` {#regionsettingsdefinition-forests}

设置`forests`属性，并返回构建器本身以便链式调用。

- **参数**
    - `value`（<code>string|false</code>）— 要写入的值。
- **返回值**
    - 返回 [<code>RegionSettingsDefinition</code>](#regionsettingsdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RegionSettingsDefinition.groundcover -->
#### `RegionSettingsDefinition:groundcover(terrain_id, weight)` {#regionsettingsdefinition-groundcover}

设置`groundcover`属性，并返回构建器本身以便链式调用。

- **参数**
    - `terrain_id`（<code>string</code>）— 地形 ID。
    - `weight`（<code>integer</code>）— 重量（数值）。
- **返回值**
    - 返回 [<code>RegionSettingsDefinition</code>](#regionsettingsdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RegionSettingsDefinition.highways -->
#### `RegionSettingsDefinition:highways(value)` {#regionsettingsdefinition-highways}

设置`highways`属性，并返回构建器本身以便链式调用。

- **参数**
    - `value`（<code>string|false</code>）— 要写入的值。
- **返回值**
    - 返回 [<code>RegionSettingsDefinition</code>](#regionsettingsdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RegionSettingsDefinition.inter_city_road_connection -->
#### `RegionSettingsDefinition:inter_city_road_connection(value)` {#regionsettingsdefinition-inter_city_road_connection}

设置inter 城市 road 连接属性，并返回构建器本身以便链式调用。

- **参数**
    - `value`（<code>string</code>）— 要写入的值。
- **返回值**
    - 返回 [<code>RegionSettingsDefinition</code>](#regionsettingsdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RegionSettingsDefinition.intra_city_road_connection -->
#### `RegionSettingsDefinition:intra_city_road_connection(value)` {#regionsettingsdefinition-intra_city_road_connection}

设置intra 城市 road 连接属性，并返回构建器本身以便链式调用。

- **参数**
    - `value`（<code>string</code>）— 要写入的值。
- **返回值**
    - 返回 [<code>RegionSettingsDefinition</code>](#regionsettingsdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RegionSettingsDefinition.lakes -->
#### `RegionSettingsDefinition:lakes(value)` {#regionsettingsdefinition-lakes}

设置`lakes`属性，并返回构建器本身以便链式调用。

- **参数**
    - `value`（<code>string|false</code>）— 要写入的值。
- **返回值**
    - 返回 [<code>RegionSettingsDefinition</code>](#regionsettingsdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RegionSettingsDefinition.map_extras -->
#### `RegionSettingsDefinition:map_extras(value)` {#regionsettingsdefinition-map_extras}

设置地图额外内容属性，并返回构建器本身以便链式调用。

- **参数**
    - `value`（<code>string</code>）— 要写入的值。
- **返回值**
    - 返回 [<code>RegionSettingsDefinition</code>](#regionsettingsdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RegionSettingsDefinition.max_urbanity -->
#### `RegionSettingsDefinition:max_urbanity(value)` {#regionsettingsdefinition-max_urbanity}

设置最大 urbanity属性，并返回构建器本身以便链式调用。

- **参数**
    - `value`（<code>number</code>）— 要写入的值。
- **返回值**
    - 返回 [<code>RegionSettingsDefinition</code>](#regionsettingsdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RegionSettingsDefinition.neighbor_connections -->
#### `RegionSettingsDefinition:neighbor_connections(value)` {#regionsettingsdefinition-neighbor_connections}

设置neighbor 连接属性，并返回构建器本身以便链式调用。

- **参数**
    - `value`（<code>boolean</code>）— 要写入的值。
- **返回值**
    - 返回 [<code>RegionSettingsDefinition</code>](#regionsettingsdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RegionSettingsDefinition.ocean -->
#### `RegionSettingsDefinition:ocean(value)` {#regionsettingsdefinition-ocean}

设置海洋属性，并返回构建器本身以便链式调用。

- **参数**
    - `value`（<code>string|false</code>）— 要写入的值。
- **返回值**
    - 返回 [<code>RegionSettingsDefinition</code>](#regionsettingsdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RegionSettingsDefinition.place_railroads -->
#### `RegionSettingsDefinition:place_railroads(value)` {#regionsettingsdefinition-place_railroads}

设置地点 railroads属性，并返回构建器本身以便链式调用。

- **参数**
    - `value`（<code>boolean</code>）— 要写入的值。
- **返回值**
    - 返回 [<code>RegionSettingsDefinition</code>](#regionsettingsdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RegionSettingsDefinition.place_railroads_before_roads -->
#### `RegionSettingsDefinition:place_railroads_before_roads(value)` {#regionsettingsdefinition-place_railroads_before_roads}

设置地点 railroads 之前 roads属性，并返回构建器本身以便链式调用。

- **参数**
    - `value`（<code>boolean</code>）— 要写入的值。
- **返回值**
    - 返回 [<code>RegionSettingsDefinition</code>](#regionsettingsdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RegionSettingsDefinition.place_roads -->
#### `RegionSettingsDefinition:place_roads(value)` {#regionsettingsdefinition-place_roads}

设置地点 roads属性，并返回构建器本身以便链式调用。

- **参数**
    - `value`（<code>boolean</code>）— 要写入的值。
- **返回值**
    - 返回 [<code>RegionSettingsDefinition</code>](#regionsettingsdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RegionSettingsDefinition.place_specials -->
#### `RegionSettingsDefinition:place_specials(value)` {#regionsettingsdefinition-place_specials}

设置地点 specials属性，并返回构建器本身以便链式调用。

- **参数**
    - `value`（<code>boolean</code>）— 要写入的值。
- **返回值**
    - 返回 [<code>RegionSettingsDefinition</code>](#regionsettingsdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RegionSettingsDefinition.place_swamps -->
#### `RegionSettingsDefinition:place_swamps(value)` {#regionsettingsdefinition-place_swamps}

设置地点 swamps属性，并返回构建器本身以便链式调用。

- **参数**
    - `value`（<code>boolean</code>）— 要写入的值。
- **返回值**
    - 返回 [<code>RegionSettingsDefinition</code>](#regionsettingsdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RegionSettingsDefinition.rail_connection -->
#### `RegionSettingsDefinition:rail_connection(value)` {#regionsettingsdefinition-rail_connection}

设置rail 连接属性，并返回构建器本身以便链式调用。

- **参数**
    - `value`（<code>string</code>）— 要写入的值。
- **返回值**
    - 返回 [<code>RegionSettingsDefinition</code>](#regionsettingsdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RegionSettingsDefinition.ravines -->
#### `RegionSettingsDefinition:ravines(value)` {#regionsettingsdefinition-ravines}

设置`ravines`属性，并返回构建器本身以便链式调用。

- **参数**
    - `value`（<code>string|false</code>）— 要写入的值。
- **返回值**
    - 返回 [<code>RegionSettingsDefinition</code>](#regionsettingsdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RegionSettingsDefinition.rivers -->
#### `RegionSettingsDefinition:rivers(value)` {#regionsettingsdefinition-rivers}

设置`rivers`属性，并返回构建器本身以便链式调用。

- **参数**
    - `value`（<code>string|false</code>）— 要写入的值。
- **返回值**
    - 返回 [<code>RegionSettingsDefinition</code>](#regionsettingsdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RegionSettingsDefinition.sewer_connection -->
#### `RegionSettingsDefinition:sewer_connection(value)` {#regionsettingsdefinition-sewer_connection}

设置sewer 连接属性，并返回构建器本身以便链式调用。

- **参数**
    - `value`（<code>string</code>）— 要写入的值。
- **返回值**
    - 返回 [<code>RegionSettingsDefinition</code>](#regionsettingsdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RegionSettingsDefinition.subway_connection -->
#### `RegionSettingsDefinition:subway_connection(value)` {#regionsettingsdefinition-subway_connection}

设置subway 连接属性，并返回构建器本身以便链式调用。

- **参数**
    - `value`（<code>string</code>）— 要写入的值。
- **返回值**
    - 返回 [<code>RegionSettingsDefinition</code>](#regionsettingsdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RegionSettingsDefinition.terrain_furniture -->
#### `RegionSettingsDefinition:terrain_furniture(value)` {#regionsettingsdefinition-terrain_furniture}

设置地形家具属性，并返回构建器本身以便链式调用。

- **参数**
    - `value`（<code>string</code>）— 要写入的值。
- **返回值**
    - 返回 [<code>RegionSettingsDefinition</code>](#regionsettingsdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RegionSettingsDefinition.trail_connection -->
#### `RegionSettingsDefinition:trail_connection(value)` {#regionsettingsdefinition-trail_connection}

设置小径连接属性，并返回构建器本身以便链式调用。

- **参数**
    - `value`（<code>string</code>）— 要写入的值。
- **返回值**
    - 返回 [<code>RegionSettingsDefinition</code>](#regionsettingsdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RegionSettingsDefinition.urbanity_increase -->
#### `RegionSettingsDefinition:urbanity_increase(values)` {#regionsettingsdefinition-urbanity_increase}

设置`urbanity_increase`属性，并返回构建器本身以便链式调用。

- **参数**
    - `values`（<code>number[]</code>）— 数值列表。
- **返回值**
    - 返回 [<code>RegionSettingsDefinition</code>](#regionsettingsdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RegionSettingsDefinition.weather -->
#### `RegionSettingsDefinition:weather(value)` {#regionsettingsdefinition-weather}

设置天气属性，并返回构建器本身以便链式调用。

- **参数**
    - `value`（<code>string</code>）— 要写入的值。
- **返回值**
    - 返回 [<code>RegionSettingsDefinition</code>](#regionsettingsdefinition) 构建器，可继续链式设置属性。

### RegionSettingsDefinitionOptions

<!-- ccb-lua-class:RegionSettingsDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:5513</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5513)

配置区域设置定义时传入的选项表。

**字段 (27):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>extends?</code> | <code>string</code> | `extends`的名称或 ID。 |
| <code>default_oter?</code> | <code>string[]</code> | 默认 oter列表。 |
| <code>default_groundcover?</code> | <code>PlatformWeightedEntry[]</code> | 默认 groundcover列表。 |
| <code>cities?</code> | <code>string</code> | `cities`的名称或 ID。 |
| <code>forest_composition?</code> | <code>string</code> | 森林 composition的名称或 ID。 |
| <code>forest_trails?</code> | <code>string&#124;false</code> | 对应森林 trails的配置项。 |
| <code>weather?</code> | <code>string</code> | 天气的名称或 ID。 |
| <code>forests?</code> | <code>string&#124;false</code> | 对应`forests`的配置项。 |
| <code>rivers?</code> | <code>string&#124;false</code> | 对应`rivers`的配置项。 |
| <code>lakes?</code> | <code>string&#124;false</code> | 对应`lakes`的配置项。 |
| <code>ocean?</code> | <code>string&#124;false</code> | 对应海洋的配置项。 |
| <code>highways?</code> | <code>string&#124;false</code> | 对应`highways`的配置项。 |
| <code>ravines?</code> | <code>string&#124;false</code> | 对应`ravines`的配置项。 |
| <code>map_extras?</code> | <code>string</code> | 地图额外内容的名称或 ID。 |
| <code>terrain_furniture?</code> | <code>string</code> | 地形家具的名称或 ID。 |
| <code>feature_flag_settings?</code> | [<code>RegionSettingsFeatureFlagOptions</code>](class-index.md#regionsettingsfeatureflagoptions) | 对应feature 标记设置的配置项。 |
| <code>connections?</code> | [<code>RegionSettingsConnectionOptions</code>](class-index.md#regionsettingsconnectionoptions) | 对应连接的配置项。 |
| <code>place_swamps?</code> | <code>boolean</code> | 是否开启地点 swamps。 |
| <code>place_roads?</code> | <code>boolean</code> | 是否开启地点 roads。 |
| <code>place_railroads?</code> | <code>boolean</code> | 是否开启地点 railroads。 |
| <code>place_railroads_before_roads?</code> | <code>boolean</code> | 是否开启地点 railroads 之前 roads。 |
| <code>place_specials?</code> | <code>boolean</code> | 是否开启地点 specials。 |
| <code>neighbor_connections?</code> | <code>boolean</code> | 是否开启neighbor 连接。 |
| <code>max_urbanity?</code> | <code>number</code> | 最大 urbanity的数值。 |
| <code>npc_spawn_time?</code> | <code>number</code> | NPC 生成时间的数值。 |
| <code>urbanity_increase?</code> | <code>number[]</code> | `urbanity_increase`列表。 |

### RegionSettingsForestDefinition

<!-- ccb-lua-class:RegionSettingsForestDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:5201</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5201)

区域设置森林构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (8):**

<!-- ccb-lua-function:RegionSettingsForestDefinition.forest_threshold_increase -->
#### `RegionSettingsForestDefinition:forest_threshold_increase(increase)` {#regionsettingsforestdefinition-forest_threshold_increase}

设置森林阈值 increase属性，并返回构建器本身以便链式调用。

- **参数**
    - `increase`（<code>number[]</code>）— `increase`列表。
- **返回值**
    - 返回 [<code>RegionSettingsForestDefinition</code>](#regionsettingsforestdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RegionSettingsForestDefinition.forest_threshold_limit -->
#### `RegionSettingsForestDefinition:forest_threshold_limit(limit)` {#regionsettingsforestdefinition-forest_threshold_limit}

设置森林阈值上限属性，并返回构建器本身以便链式调用。

- **参数**
    - `limit`（<code>number</code>）— 单次最多返回的条数，不填则用默认值。
- **返回值**
    - 返回 [<code>RegionSettingsForestDefinition</code>](#regionsettingsforestdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RegionSettingsForestDefinition.noise_threshold_forest -->
#### `RegionSettingsForestDefinition:noise_threshold_forest(threshold)` {#regionsettingsforestdefinition-noise_threshold_forest}

设置noise 阈值森林属性，并返回构建器本身以便链式调用。

- **参数**
    - `threshold`（<code>number</code>）— 阈值（数值）。
- **返回值**
    - 返回 [<code>RegionSettingsForestDefinition</code>](#regionsettingsforestdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RegionSettingsForestDefinition.noise_threshold_forest_thick -->
#### `RegionSettingsForestDefinition:noise_threshold_forest_thick(threshold)` {#regionsettingsforestdefinition-noise_threshold_forest_thick}

设置noise 阈值森林 thick属性，并返回构建器本身以便链式调用。

- **参数**
    - `threshold`（<code>number</code>）— 阈值（数值）。
- **返回值**
    - 返回 [<code>RegionSettingsForestDefinition</code>](#regionsettingsforestdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RegionSettingsForestDefinition.noise_threshold_swamp_adjacent_water -->
#### `RegionSettingsForestDefinition:noise_threshold_swamp_adjacent_water(threshold)` {#regionsettingsforestdefinition-noise_threshold_swamp_adjacent_water}

设置noise 阈值 swamp 相邻水属性，并返回构建器本身以便链式调用。

- **参数**
    - `threshold`（<code>number</code>）— 阈值（数值）。
- **返回值**
    - 返回 [<code>RegionSettingsForestDefinition</code>](#regionsettingsforestdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RegionSettingsForestDefinition.noise_threshold_swamp_isolated -->
#### `RegionSettingsForestDefinition:noise_threshold_swamp_isolated(threshold)` {#regionsettingsforestdefinition-noise_threshold_swamp_isolated}

设置noise 阈值 swamp isolated属性，并返回构建器本身以便链式调用。

- **参数**
    - `threshold`（<code>number</code>）— 阈值（数值）。
- **返回值**
    - 返回 [<code>RegionSettingsForestDefinition</code>](#regionsettingsforestdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RegionSettingsForestDefinition.river_floodplain_buffer_distance_max -->
#### `RegionSettingsForestDefinition:river_floodplain_buffer_distance_max(distance)` {#regionsettingsforestdefinition-river_floodplain_buffer_distance_max}

设置river floodplain buffer 距离最大属性，并返回构建器本身以便链式调用。

- **参数**
    - `distance`（<code>integer</code>）— 距离的数值。
- **返回值**
    - 返回 [<code>RegionSettingsForestDefinition</code>](#regionsettingsforestdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RegionSettingsForestDefinition.river_floodplain_buffer_distance_min -->
#### `RegionSettingsForestDefinition:river_floodplain_buffer_distance_min(distance)` {#regionsettingsforestdefinition-river_floodplain_buffer_distance_min}

设置river floodplain buffer 距离最小属性，并返回构建器本身以便链式调用。

- **参数**
    - `distance`（<code>integer</code>）— 距离的数值。
- **返回值**
    - 返回 [<code>RegionSettingsForestDefinition</code>](#regionsettingsforestdefinition) 构建器，可继续链式设置属性。

### RegionSettingsForestDefinitionOptions

<!-- ccb-lua-class:RegionSettingsForestDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:5189</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5189)

配置区域设置森林定义时传入的选项表。

**字段 (10):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>noise_threshold_forest?</code> | <code>number</code> | noise 阈值森林的数值。 |
| <code>noise_threshold_forest_thick?</code> | <code>number</code> | noise 阈值森林 thick的数值。 |
| <code>noise_threshold_swamp_adjacent_water?</code> | <code>number</code> | noise 阈值 swamp 相邻水的数值。 |
| <code>noise_threshold_swamp_isolated?</code> | <code>number</code> | noise 阈值 swamp isolated的数值。 |
| <code>river_floodplain_buffer_distance_min?</code> | <code>integer</code> | river floodplain buffer 距离最小的数值。 |
| <code>river_floodplain_buffer_distance_max?</code> | <code>integer</code> | river floodplain buffer 距离最大的数值。 |
| <code>forest_threshold_limit?</code> | <code>number</code> | 森林阈值上限（数值）。 |
| <code>max_forest?</code> | <code>number</code> | 最大森林的数值。 |
| <code>forest_threshold_increase?</code> | <code>number[]</code> | 森林阈值 increase列表。 |

### RegionSettingsForestMapgenDefinition

<!-- ccb-lua-class:RegionSettingsForestMapgenDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:5273</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5273)

区域设置森林地图生成构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (2):**

<!-- ccb-lua-function:RegionSettingsForestMapgenDefinition.biome -->
#### `RegionSettingsForestMapgenDefinition:biome(biome_id)` {#regionsettingsforestmapgendefinition-biome}

设置生物群系属性，并返回构建器本身以便链式调用。

- **参数**
    - `biome_id`（<code>string</code>）— 生物群系 ID。
- **返回值**
    - 返回 [<code>RegionSettingsForestMapgenDefinition</code>](#regionsettingsforestmapgendefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RegionSettingsForestMapgenDefinition.biomes -->
#### `RegionSettingsForestMapgenDefinition:biomes(biomes)` {#regionsettingsforestmapgendefinition-biomes}

设置`biomes`属性，并返回构建器本身以便链式调用。

- **参数**
    - `biomes`（<code>string[]</code>）— `biomes`列表。
- **返回值**
    - 返回 [<code>RegionSettingsForestMapgenDefinition</code>](#regionsettingsforestmapgendefinition) 构建器，可继续链式设置属性。

### RegionSettingsForestMapgenDefinitionOptions

<!-- ccb-lua-class:RegionSettingsForestMapgenDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:5269</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5269)

配置区域设置森林地图生成定义时传入的选项表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>biomes?</code> | <code>string[]</code> | `biomes`列表。 |

### RegionSettingsForestTrailDefinition

<!-- ccb-lua-class:RegionSettingsForestTrailDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:5331</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5331)

区域设置森林小径构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (10):**

<!-- ccb-lua-function:RegionSettingsForestTrailDefinition.add_trailhead -->
#### `RegionSettingsForestTrailDefinition:add_trailhead(special_id, weight)` {#regionsettingsforesttraildefinition-add_trailhead}

设置添加 trailhead属性，并返回构建器本身以便链式调用。

- **参数**
    - `special_id`（<code>string</code>）— 特殊 ID。
    - `weight`（<code>integer</code>）— 重量（数值）。
- **返回值**
    - 返回 [<code>RegionSettingsForestTrailDefinition</code>](#regionsettingsforesttraildefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RegionSettingsForestTrailDefinition.border_point_chance -->
#### `RegionSettingsForestTrailDefinition:border_point_chance(value)` {#regionsettingsforesttraildefinition-border_point_chance}

设置border 点概率属性，并返回构建器本身以便链式调用。

- **参数**
    - `value`（<code>integer</code>）— 要写入的值。
- **返回值**
    - 返回 [<code>RegionSettingsForestTrailDefinition</code>](#regionsettingsforesttraildefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RegionSettingsForestTrailDefinition.chance -->
#### `RegionSettingsForestTrailDefinition:chance(value)` {#regionsettingsforesttraildefinition-chance}

设置概率属性，并返回构建器本身以便链式调用。

- **参数**
    - `value`（<code>integer</code>）— 要写入的值。
- **返回值**
    - 返回 [<code>RegionSettingsForestTrailDefinition</code>](#regionsettingsforesttraildefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RegionSettingsForestTrailDefinition.minimum_forest_size -->
#### `RegionSettingsForestTrailDefinition:minimum_forest_size(value)` {#regionsettingsforesttraildefinition-minimum_forest_size}

设置最小森林大小属性，并返回构建器本身以便链式调用。

- **参数**
    - `value`（<code>integer</code>）— 要写入的值。
- **返回值**
    - 返回 [<code>RegionSettingsForestTrailDefinition</code>](#regionsettingsforesttraildefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RegionSettingsForestTrailDefinition.random_point_max -->
#### `RegionSettingsForestTrailDefinition:random_point_max(value)` {#regionsettingsforesttraildefinition-random_point_max}

设置随机点最大属性，并返回构建器本身以便链式调用。

- **参数**
    - `value`（<code>integer</code>）— 要写入的值。
- **返回值**
    - 返回 [<code>RegionSettingsForestTrailDefinition</code>](#regionsettingsforesttraildefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RegionSettingsForestTrailDefinition.random_point_min -->
#### `RegionSettingsForestTrailDefinition:random_point_min(value)` {#regionsettingsforesttraildefinition-random_point_min}

设置随机点最小属性，并返回构建器本身以便链式调用。

- **参数**
    - `value`（<code>integer</code>）— 要写入的值。
- **返回值**
    - 返回 [<code>RegionSettingsForestTrailDefinition</code>](#regionsettingsforesttraildefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RegionSettingsForestTrailDefinition.random_point_size_scalar -->
#### `RegionSettingsForestTrailDefinition:random_point_size_scalar(value)` {#regionsettingsforesttraildefinition-random_point_size_scalar}

设置随机点大小 scalar属性，并返回构建器本身以便链式调用。

- **参数**
    - `value`（<code>integer</code>）— 要写入的值。
- **返回值**
    - 返回 [<code>RegionSettingsForestTrailDefinition</code>](#regionsettingsforesttraildefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RegionSettingsForestTrailDefinition.trailhead -->
#### `RegionSettingsForestTrailDefinition:trailhead(special_id, weight)` {#regionsettingsforesttraildefinition-trailhead}

设置`trailhead`属性，并返回构建器本身以便链式调用。

- **参数**
    - `special_id`（<code>string</code>）— 特殊 ID。
    - `weight`（<code>integer</code>）— 重量（数值）。
- **返回值**
    - 返回 [<code>RegionSettingsForestTrailDefinition</code>](#regionsettingsforesttraildefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RegionSettingsForestTrailDefinition.trailhead_chance -->
#### `RegionSettingsForestTrailDefinition:trailhead_chance(value)` {#regionsettingsforesttraildefinition-trailhead_chance}

设置trailhead 概率属性，并返回构建器本身以便链式调用。

- **参数**
    - `value`（<code>integer</code>）— 要写入的值。
- **返回值**
    - 返回 [<code>RegionSettingsForestTrailDefinition</code>](#regionsettingsforesttraildefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RegionSettingsForestTrailDefinition.trailhead_road_distance -->
#### `RegionSettingsForestTrailDefinition:trailhead_road_distance(value)` {#regionsettingsforesttraildefinition-trailhead_road_distance}

设置trailhead road 距离属性，并返回构建器本身以便链式调用。

- **参数**
    - `value`（<code>integer</code>）— 要写入的值。
- **返回值**
    - 返回 [<code>RegionSettingsForestTrailDefinition</code>](#regionsettingsforesttraildefinition) 构建器，可继续链式设置属性。

### RegionSettingsForestTrailDefinitionOptions

<!-- ccb-lua-class:RegionSettingsForestTrailDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:5319</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5319)

配置区域设置森林小径定义时传入的选项表。

**字段 (10):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>chance?</code> | <code>integer</code> | 概率的数值。 |
| <code>border_point_chance?</code> | <code>integer</code> | border 点概率的数值。 |
| <code>minimum_forest_size?</code> | <code>integer</code> | 最小森林大小的数值。 |
| <code>random_point_min?</code> | <code>integer</code> | 随机点最小的数值。 |
| <code>random_point_max?</code> | <code>integer</code> | 随机点最大的数值。 |
| <code>random_point_size_scalar?</code> | <code>integer</code> | 随机点大小 scalar的数值。 |
| <code>trailhead_chance?</code> | <code>integer</code> | trailhead 概率的数值。 |
| <code>trailhead_road_distance?</code> | <code>integer</code> | trailhead road 距离的数值。 |
| <code>trailheads?</code> | <code>PlatformWeightedEntry[]</code> | `trailheads`列表。 |

### RegionSettingsHighwayDefinition

<!-- ccb-lua-class:RegionSettingsHighwayDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:5402</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5402)

区域设置公路构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (22):**

<!-- ccb-lua-function:RegionSettingsHighwayDefinition.bend -->
#### `RegionSettingsHighwayDefinition:bend(special_id, weight)` {#regionsettingshighwaydefinition-bend}

设置`bend`属性，并返回构建器本身以便链式调用。

- **参数**
    - `special_id`（<code>string</code>）— 特殊 ID。
    - `weight`（<code>integer</code>）— 重量（数值）。
- **返回值**
    - 返回 [<code>RegionSettingsHighwayDefinition</code>](#regionsettingshighwaydefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RegionSettingsHighwayDefinition.clockwise_slant_special -->
#### `RegionSettingsHighwayDefinition:clockwise_slant_special(value)` {#regionsettingshighwaydefinition-clockwise_slant_special}

设置clockwise slant 特殊属性，并返回构建器本身以便链式调用。

- **参数**
    - `value`（<code>string</code>）— 要写入的值。
- **返回值**
    - 返回 [<code>RegionSettingsHighwayDefinition</code>](#regionsettingshighwaydefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RegionSettingsHighwayDefinition.counterclockwise_slant_special -->
#### `RegionSettingsHighwayDefinition:counterclockwise_slant_special(value)` {#regionsettingshighwaydefinition-counterclockwise_slant_special}

设置counterclockwise slant 特殊属性，并返回构建器本身以便链式调用。

- **参数**
    - `value`（<code>string</code>）— 要写入的值。
- **返回值**
    - 返回 [<code>RegionSettingsHighwayDefinition</code>](#regionsettingshighwaydefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RegionSettingsHighwayDefinition.fallback_bend_special -->
#### `RegionSettingsHighwayDefinition:fallback_bend_special(value)` {#regionsettingshighwaydefinition-fallback_bend_special}

设置默认值 bend 特殊属性，并返回构建器本身以便链式调用。

- **参数**
    - `value`（<code>string</code>）— 要写入的值。
- **返回值**
    - 返回 [<code>RegionSettingsHighwayDefinition</code>](#regionsettingshighwaydefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RegionSettingsHighwayDefinition.fallback_four_way_intersection_special -->
#### `RegionSettingsHighwayDefinition:fallback_four_way_intersection_special(value)` {#regionsettingshighwaydefinition-fallback_four_way_intersection_special}

设置默认值 four way intersection 特殊属性，并返回构建器本身以便链式调用。

- **参数**
    - `value`（<code>string</code>）— 要写入的值。
- **返回值**
    - 返回 [<code>RegionSettingsHighwayDefinition</code>](#regionsettingshighwaydefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RegionSettingsHighwayDefinition.fallback_onramp_special -->
#### `RegionSettingsHighwayDefinition:fallback_onramp_special(value)` {#regionsettingshighwaydefinition-fallback_onramp_special}

设置默认值 onramp 特殊属性，并返回构建器本身以便链式调用。

- **参数**
    - `value`（<code>string</code>）— 要写入的值。
- **返回值**
    - 返回 [<code>RegionSettingsHighwayDefinition</code>](#regionsettingshighwaydefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RegionSettingsHighwayDefinition.fallback_supports -->
#### `RegionSettingsHighwayDefinition:fallback_supports(value)` {#regionsettingshighwaydefinition-fallback_supports}

设置默认值 supports属性，并返回构建器本身以便链式调用。

- **参数**
    - `value`（<code>string</code>）— 要写入的值。
- **返回值**
    - 返回 [<code>RegionSettingsHighwayDefinition</code>](#regionsettingshighwaydefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RegionSettingsHighwayDefinition.fallback_three_way_intersection_special -->
#### `RegionSettingsHighwayDefinition:fallback_three_way_intersection_special(value)` {#regionsettingshighwaydefinition-fallback_three_way_intersection_special}

设置默认值 three way intersection 特殊属性，并返回构建器本身以便链式调用。

- **参数**
    - `value`（<code>string</code>）— 要写入的值。
- **返回值**
    - 返回 [<code>RegionSettingsHighwayDefinition</code>](#regionsettingshighwaydefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RegionSettingsHighwayDefinition.four_way_intersection -->
#### `RegionSettingsHighwayDefinition:four_way_intersection(special_id, weight)` {#regionsettingshighwaydefinition-four_way_intersection}

设置`four_way_intersection`属性，并返回构建器本身以便链式调用。

- **参数**
    - `special_id`（<code>string</code>）— 特殊 ID。
    - `weight`（<code>integer</code>）— 重量（数值）。
- **返回值**
    - 返回 [<code>RegionSettingsHighwayDefinition</code>](#regionsettingshighwaydefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RegionSettingsHighwayDefinition.interchange -->
#### `RegionSettingsHighwayDefinition:interchange(special_id, weight)` {#regionsettingshighwaydefinition-interchange}

设置`interchange`属性，并返回构建器本身以便链式调用。

- **参数**
    - `special_id`（<code>string</code>）— 特殊 ID。
    - `weight`（<code>integer</code>）— 重量（数值）。
- **返回值**
    - 返回 [<code>RegionSettingsHighwayDefinition</code>](#regionsettingshighwaydefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RegionSettingsHighwayDefinition.reserved_terrain_id -->
#### `RegionSettingsHighwayDefinition:reserved_terrain_id(value)` {#regionsettingshighwaydefinition-reserved_terrain_id}

设置reserved 地形 ID属性，并返回构建器本身以便链式调用。

- **参数**
    - `value`（<code>string</code>）— 要写入的值。
- **返回值**
    - 返回 [<code>RegionSettingsHighwayDefinition</code>](#regionsettingshighwaydefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RegionSettingsHighwayDefinition.reserved_terrain_water_id -->
#### `RegionSettingsHighwayDefinition:reserved_terrain_water_id(value)` {#regionsettingshighwaydefinition-reserved_terrain_water_id}

设置reserved 地形水 ID属性，并返回构建器本身以便链式调用。

- **参数**
    - `value`（<code>string</code>）— 要写入的值。
- **返回值**
    - 返回 [<code>RegionSettingsHighwayDefinition</code>](#regionsettingshighwaydefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RegionSettingsHighwayDefinition.road_connection -->
#### `RegionSettingsHighwayDefinition:road_connection(special_id, weight)` {#regionsettingshighwaydefinition-road_connection}

设置road 连接属性，并返回构建器本身以便链式调用。

- **参数**
    - `special_id`（<code>string</code>）— 特殊 ID。
    - `weight`（<code>integer</code>）— 重量（数值）。
- **返回值**
    - 返回 [<code>RegionSettingsHighwayDefinition</code>](#regionsettingshighwaydefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RegionSettingsHighwayDefinition.segment_bridge_special -->
#### `RegionSettingsHighwayDefinition:segment_bridge_special(value)` {#regionsettingshighwaydefinition-segment_bridge_special}

设置segment bridge 特殊属性，并返回构建器本身以便链式调用。

- **参数**
    - `value`（<code>string</code>）— 要写入的值。
- **返回值**
    - 返回 [<code>RegionSettingsHighwayDefinition</code>](#regionsettingshighwaydefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RegionSettingsHighwayDefinition.segment_bridge_supports_special -->
#### `RegionSettingsHighwayDefinition:segment_bridge_supports_special(value)` {#regionsettingshighwaydefinition-segment_bridge_supports_special}

设置segment bridge supports 特殊属性，并返回构建器本身以便链式调用。

- **参数**
    - `value`（<code>string</code>）— 要写入的值。
- **返回值**
    - 返回 [<code>RegionSettingsHighwayDefinition</code>](#regionsettingshighwaydefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RegionSettingsHighwayDefinition.segment_flat_special -->
#### `RegionSettingsHighwayDefinition:segment_flat_special(value)` {#regionsettingshighwaydefinition-segment_flat_special}

设置segment flat 特殊属性，并返回构建器本身以便链式调用。

- **参数**
    - `value`（<code>string</code>）— 要写入的值。
- **返回值**
    - 返回 [<code>RegionSettingsHighwayDefinition</code>](#regionsettingshighwaydefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RegionSettingsHighwayDefinition.segment_overpass_special -->
#### `RegionSettingsHighwayDefinition:segment_overpass_special(value)` {#regionsettingshighwaydefinition-segment_overpass_special}

设置segment overpass 特殊属性，并返回构建器本身以便链式调用。

- **参数**
    - `value`（<code>string</code>）— 要写入的值。
- **返回值**
    - 返回 [<code>RegionSettingsHighwayDefinition</code>](#regionsettingshighwaydefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RegionSettingsHighwayDefinition.segment_ramp_special -->
#### `RegionSettingsHighwayDefinition:segment_ramp_special(value)` {#regionsettingshighwaydefinition-segment_ramp_special}

设置segment 斜坡特殊属性，并返回构建器本身以便链式调用。

- **参数**
    - `value`（<code>string</code>）— 要写入的值。
- **返回值**
    - 返回 [<code>RegionSettingsHighwayDefinition</code>](#regionsettingshighwaydefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RegionSettingsHighwayDefinition.segment_road_bridge_special -->
#### `RegionSettingsHighwayDefinition:segment_road_bridge_special(value)` {#regionsettingshighwaydefinition-segment_road_bridge_special}

设置segment road bridge 特殊属性，并返回构建器本身以便链式调用。

- **参数**
    - `value`（<code>string</code>）— 要写入的值。
- **返回值**
    - 返回 [<code>RegionSettingsHighwayDefinition</code>](#regionsettingshighwaydefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RegionSettingsHighwayDefinition.straightness_chance -->
#### `RegionSettingsHighwayDefinition:straightness_chance(value)` {#regionsettingshighwaydefinition-straightness_chance}

设置straightness 概率属性，并返回构建器本身以便链式调用。

- **参数**
    - `value`（<code>number</code>）— 要写入的值。
- **返回值**
    - 返回 [<code>RegionSettingsHighwayDefinition</code>](#regionsettingshighwaydefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RegionSettingsHighwayDefinition.three_way_intersection -->
#### `RegionSettingsHighwayDefinition:three_way_intersection(special_id, weight)` {#regionsettingshighwaydefinition-three_way_intersection}

设置`three_way_intersection`属性，并返回构建器本身以便链式调用。

- **参数**
    - `special_id`（<code>string</code>）— 特殊 ID。
    - `weight`（<code>integer</code>）— 重量（数值）。
- **返回值**
    - 返回 [<code>RegionSettingsHighwayDefinition</code>](#regionsettingshighwaydefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RegionSettingsHighwayDefinition.width_of_segments -->
#### `RegionSettingsHighwayDefinition:width_of_segments(value)` {#regionsettingshighwaydefinition-width_of_segments}

设置宽度的 segments属性，并返回构建器本身以便链式调用。

- **参数**
    - `value`（<code>integer</code>）— 要写入的值。
- **返回值**
    - 返回 [<code>RegionSettingsHighwayDefinition</code>](#regionsettingshighwaydefinition) 构建器，可继续链式设置属性。

### RegionSettingsHighwayDefinitionOptions

<!-- ccb-lua-class:RegionSettingsHighwayDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:5377</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5377)

配置区域设置公路定义时传入的选项表。

**字段 (23):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>width_of_segments?</code> | <code>integer</code> | 宽度的 segments的数值。 |
| <code>straightness_chance?</code> | <code>number</code> | straightness 概率的数值。 |
| <code>reserved_terrain_id?</code> | <code>string</code> | reserved 地形 ID。 |
| <code>reserved_terrain_water_id?</code> | <code>string</code> | reserved 地形水 ID。 |
| <code>segment_flat_special?</code> | <code>string</code> | segment flat 特殊的名称或 ID。 |
| <code>segment_ramp_special?</code> | <code>string</code> | segment 斜坡特殊的名称或 ID。 |
| <code>segment_road_bridge_special?</code> | <code>string</code> | segment road bridge 特殊的名称或 ID。 |
| <code>segment_bridge_special?</code> | <code>string</code> | segment bridge 特殊的名称或 ID。 |
| <code>segment_bridge_supports_special?</code> | <code>string</code> | segment bridge supports 特殊的名称或 ID。 |
| <code>segment_overpass_special?</code> | <code>string</code> | segment overpass 特殊的名称或 ID。 |
| <code>clockwise_slant_special?</code> | <code>string</code> | clockwise slant 特殊的名称或 ID。 |
| <code>counterclockwise_slant_special?</code> | <code>string</code> | counterclockwise slant 特殊的名称或 ID。 |
| <code>fallback_onramp_special?</code> | <code>string</code> | 默认值 onramp 特殊的名称或 ID。 |
| <code>fallback_bend_special?</code> | <code>string</code> | 默认值 bend 特殊的名称或 ID。 |
| <code>fallback_three_way_intersection_special?</code> | <code>string</code> | 默认值 three way intersection 特殊的名称或 ID。 |
| <code>fallback_four_way_intersection_special?</code> | <code>string</code> | 默认值 four way intersection 特殊的名称或 ID。 |
| <code>fallback_supports?</code> | <code>string</code> | 默认值 supports的名称或 ID。 |
| <code>four_way_intersections?</code> | <code>PlatformWeightedEntry[]</code> | `four_way_intersections`列表。 |
| <code>three_way_intersections?</code> | <code>PlatformWeightedEntry[]</code> | `three_way_intersections`列表。 |
| <code>bends?</code> | <code>PlatformWeightedEntry[]</code> | `bends`列表。 |
| <code>road_connections?</code> | <code>PlatformWeightedEntry[]</code> | road 连接列表。 |
| <code>interchanges?</code> | <code>PlatformWeightedEntry[]</code> | `interchanges`列表。 |

### RegionSettingsLakeDefinition

<!-- ccb-lua-class:RegionSettingsLakeDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:5096</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5096)

区域设置湖泊构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (10):**

<!-- ccb-lua-function:RegionSettingsLakeDefinition.bed_ter -->
#### `RegionSettingsLakeDefinition:bed_ter(terrain)` {#regionsettingslakedefinition-bed_ter}

设置bed 地形属性，并返回构建器本身以便链式调用。

- **参数**
    - `terrain`（<code>string</code>）— 地形的名称或 ID。
- **返回值**
    - 返回 [<code>RegionSettingsLakeDefinition</code>](#regionsettingslakedefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RegionSettingsLakeDefinition.interior_ter -->
#### `RegionSettingsLakeDefinition:interior_ter(terrain)` {#regionsettingslakedefinition-interior_ter}

设置interior 地形属性，并返回构建器本身以便链式调用。

- **参数**
    - `terrain`（<code>string</code>）— 地形的名称或 ID。
- **返回值**
    - 返回 [<code>RegionSettingsLakeDefinition</code>](#regionsettingslakedefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RegionSettingsLakeDefinition.invert_lakes -->
#### `RegionSettingsLakeDefinition:invert_lakes(invert)` {#regionsettingslakedefinition-invert_lakes}

设置反转 lakes属性，并返回构建器本身以便链式调用。

- **参数**
    - `invert`（<code>boolean</code>）— 是否开启反转。
- **返回值**
    - 返回 [<code>RegionSettingsLakeDefinition</code>](#regionsettingslakedefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RegionSettingsLakeDefinition.lake_depth -->
#### `RegionSettingsLakeDefinition:lake_depth(depth)` {#regionsettingslakedefinition-lake_depth}

设置湖泊深度属性，并返回构建器本身以便链式调用。

- **参数**
    - `depth`（<code>integer</code>）— 深度的数值。
- **返回值**
    - 返回 [<code>RegionSettingsLakeDefinition</code>](#regionsettingslakedefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RegionSettingsLakeDefinition.lake_size_min -->
#### `RegionSettingsLakeDefinition:lake_size_min(size)` {#regionsettingslakedefinition-lake_size_min}

设置湖泊大小最小属性，并返回构建器本身以便链式调用。

- **参数**
    - `size`（<code>integer</code>）— 大小的数值。
- **返回值**
    - 返回 [<code>RegionSettingsLakeDefinition</code>](#regionsettingslakedefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RegionSettingsLakeDefinition.noise_threshold_lake -->
#### `RegionSettingsLakeDefinition:noise_threshold_lake(threshold)` {#regionsettingslakedefinition-noise_threshold_lake}

设置noise 阈值湖泊属性，并返回构建器本身以便链式调用。

- **参数**
    - `threshold`（<code>number</code>）— 阈值（数值）。
- **返回值**
    - 返回 [<code>RegionSettingsLakeDefinition</code>](#regionsettingslakedefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RegionSettingsLakeDefinition.shore_extendable_alias -->
#### `RegionSettingsLakeDefinition:shore_extendable_alias(options_or_terrain, alias, match_type)` {#regionsettingslakedefinition-shore_extendable_alias}

设置岸边 extendable alias属性，并返回构建器本身以便链式调用。

- **参数**
    - `options_or_terrain`（<code>RegionSettingsLakeAliasOptions|string</code>）— 指定选项 or 地形。
    - `alias`（<code>string</code>，可选）— `alias`的名称或 ID。
    - `match_type`（<code>&#x27;exact&#x27;|&#x27;type&#x27;|&#x27;subtype&#x27;|&#x27;prefix&#x27;|&#x27;contains&#x27;</code>，可选）— 指定匹配类型。
- **返回值**
    - 返回 [<code>RegionSettingsLakeDefinition</code>](#regionsettingslakedefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RegionSettingsLakeDefinition.shore_extendable_terrain -->
#### `RegionSettingsLakeDefinition:shore_extendable_terrain(terrain)` {#regionsettingslakedefinition-shore_extendable_terrain}

设置岸边 extendable 地形属性，并返回构建器本身以便链式调用。

- **参数**
    - `terrain`（<code>string</code>）— 地形的名称或 ID。
- **返回值**
    - 返回 [<code>RegionSettingsLakeDefinition</code>](#regionsettingslakedefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RegionSettingsLakeDefinition.shore_ter -->
#### `RegionSettingsLakeDefinition:shore_ter(terrain)` {#regionsettingslakedefinition-shore_ter}

设置岸边地形属性，并返回构建器本身以便链式调用。

- **参数**
    - `terrain`（<code>string</code>）— 地形的名称或 ID。
- **返回值**
    - 返回 [<code>RegionSettingsLakeDefinition</code>](#regionsettingslakedefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RegionSettingsLakeDefinition.surface_ter -->
#### `RegionSettingsLakeDefinition:surface_ter(terrain)` {#regionsettingslakedefinition-surface_ter}

设置surface 地形属性，并返回构建器本身以便链式调用。

- **参数**
    - `terrain`（<code>string</code>）— 地形的名称或 ID。
- **返回值**
    - 返回 [<code>RegionSettingsLakeDefinition</code>](#regionsettingslakedefinition) 构建器，可继续链式设置属性。

### RegionSettingsLakeDefinitionOptions

<!-- ccb-lua-class:RegionSettingsLakeDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:5079</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5079)

配置区域设置湖泊定义时传入的选项表。

**字段 (15):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>noise_threshold_lake?</code> | <code>number</code> | noise 阈值湖泊的数值。 |
| <code>lake_size_min?</code> | <code>integer</code> | 湖泊大小最小的数值。 |
| <code>lake_depth?</code> | <code>integer</code> | 湖泊深度的数值。 |
| <code>invert_lakes?</code> | <code>boolean</code> | 是否开启反转 lakes。 |
| <code>surface?</code> | <code>string</code> | `surface`的名称或 ID。 |
| <code>surface_ter?</code> | <code>string</code> | surface 地形的名称或 ID。 |
| <code>shore?</code> | <code>string</code> | 岸边的名称或 ID。 |
| <code>shore_ter?</code> | <code>string</code> | 岸边地形的名称或 ID。 |
| <code>interior?</code> | <code>string</code> | `interior`的名称或 ID。 |
| <code>interior_ter?</code> | <code>string</code> | interior 地形的名称或 ID。 |
| <code>bed?</code> | <code>string</code> | `bed`的名称或 ID。 |
| <code>bed_ter?</code> | <code>string</code> | bed 地形的名称或 ID。 |
| <code>shore_extendable_overmap_terrain?</code> | <code>string[]</code> | 岸边 extendable 大地图地形列表。 |
| <code>shore_extendable_overmap_terrain_aliases?</code> | <code>RegionSettingsLakeAliasOptions[]</code> | 岸边 extendable 大地图地形 aliases列表。 |

### RegionSettingsMapExtrasDefinition

<!-- ccb-lua-class:RegionSettingsMapExtrasDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:5289</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5289)

区域设置地图额外内容构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (2):**

<!-- ccb-lua-function:RegionSettingsMapExtrasDefinition.extra -->
#### `RegionSettingsMapExtrasDefinition:extra(extra_id)` {#regionsettingsmapextrasdefinition-extra}

设置额外属性，并返回构建器本身以便链式调用。

- **参数**
    - `extra_id`（<code>string</code>）— 额外 ID。
- **返回值**
    - 返回 [<code>RegionSettingsMapExtrasDefinition</code>](#regionsettingsmapextrasdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RegionSettingsMapExtrasDefinition.extras -->
#### `RegionSettingsMapExtrasDefinition:extras(extras)` {#regionsettingsmapextrasdefinition-extras}

设置额外内容属性，并返回构建器本身以便链式调用。

- **参数**
    - `extras`（<code>string[]</code>）— 额外内容列表。
- **返回值**
    - 返回 [<code>RegionSettingsMapExtrasDefinition</code>](#regionsettingsmapextrasdefinition) 构建器，可继续链式设置属性。

### RegionSettingsMapExtrasDefinitionOptions

<!-- ccb-lua-class:RegionSettingsMapExtrasDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:5285</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5285)

配置区域设置地图额外内容定义时传入的选项表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>extras?</code> | <code>string[]</code> | 额外内容列表。 |

### RegionSettingsOceanDefinition

<!-- ccb-lua-class:RegionSettingsOceanDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:5153</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5153)

区域设置海洋构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (8):**

<!-- ccb-lua-function:RegionSettingsOceanDefinition.noise_threshold_ocean -->
#### `RegionSettingsOceanDefinition:noise_threshold_ocean(threshold)` {#regionsettingsoceandefinition-noise_threshold_ocean}

设置noise 阈值海洋属性，并返回构建器本身以便链式调用。

- **参数**
    - `threshold`（<code>number</code>）— 阈值（数值）。
- **返回值**
    - 返回 [<code>RegionSettingsOceanDefinition</code>](#regionsettingsoceandefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RegionSettingsOceanDefinition.ocean_depth -->
#### `RegionSettingsOceanDefinition:ocean_depth(depth)` {#regionsettingsoceandefinition-ocean_depth}

设置海洋深度属性，并返回构建器本身以便链式调用。

- **参数**
    - `depth`（<code>integer</code>）— 深度的数值。
- **返回值**
    - 返回 [<code>RegionSettingsOceanDefinition</code>](#regionsettingsoceandefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RegionSettingsOceanDefinition.ocean_size_min -->
#### `RegionSettingsOceanDefinition:ocean_size_min(size)` {#regionsettingsoceandefinition-ocean_size_min}

设置海洋大小最小属性，并返回构建器本身以便链式调用。

- **参数**
    - `size`（<code>integer</code>）— 大小的数值。
- **返回值**
    - 返回 [<code>RegionSettingsOceanDefinition</code>](#regionsettingsoceandefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RegionSettingsOceanDefinition.ocean_start_east -->
#### `RegionSettingsOceanDefinition:ocean_start_east(distance)` {#regionsettingsoceandefinition-ocean_start_east}

设置海洋开始 east属性，并返回构建器本身以便链式调用。

- **参数**
    - `distance`（<code>integer|nil</code>）— 指定距离。
- **返回值**
    - 返回 [<code>RegionSettingsOceanDefinition</code>](#regionsettingsoceandefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RegionSettingsOceanDefinition.ocean_start_north -->
#### `RegionSettingsOceanDefinition:ocean_start_north(distance)` {#regionsettingsoceandefinition-ocean_start_north}

设置海洋开始 north属性，并返回构建器本身以便链式调用。

- **参数**
    - `distance`（<code>integer|nil</code>）— 指定距离。
- **返回值**
    - 返回 [<code>RegionSettingsOceanDefinition</code>](#regionsettingsoceandefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RegionSettingsOceanDefinition.ocean_start_south -->
#### `RegionSettingsOceanDefinition:ocean_start_south(distance)` {#regionsettingsoceandefinition-ocean_start_south}

设置海洋开始 south属性，并返回构建器本身以便链式调用。

- **参数**
    - `distance`（<code>integer|nil</code>）— 指定距离。
- **返回值**
    - 返回 [<code>RegionSettingsOceanDefinition</code>](#regionsettingsoceandefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RegionSettingsOceanDefinition.ocean_start_west -->
#### `RegionSettingsOceanDefinition:ocean_start_west(distance)` {#regionsettingsoceandefinition-ocean_start_west}

设置海洋开始 west属性，并返回构建器本身以便链式调用。

- **参数**
    - `distance`（<code>integer|nil</code>）— 指定距离。
- **返回值**
    - 返回 [<code>RegionSettingsOceanDefinition</code>](#regionsettingsoceandefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RegionSettingsOceanDefinition.sandy_beach_width -->
#### `RegionSettingsOceanDefinition:sandy_beach_width(width)` {#regionsettingsoceandefinition-sandy_beach_width}

设置sandy beach 宽度属性，并返回构建器本身以便链式调用。

- **参数**
    - `width`（<code>integer</code>）— 宽度的数值。
- **返回值**
    - 返回 [<code>RegionSettingsOceanDefinition</code>](#regionsettingsoceandefinition) 构建器，可继续链式设置属性。

### RegionSettingsOceanDefinitionOptions

<!-- ccb-lua-class:RegionSettingsOceanDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:5142</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5142)

配置区域设置海洋定义时传入的选项表。

**字段 (9):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>noise_threshold_ocean?</code> | <code>number</code> | noise 阈值海洋的数值。 |
| <code>ocean_size_min?</code> | <code>integer</code> | 海洋大小最小的数值。 |
| <code>ocean_depth?</code> | <code>integer</code> | 海洋深度的数值。 |
| <code>ocean_start_north?</code> | <code>integer</code> | 海洋开始 north的数值。 |
| <code>ocean_start_east?</code> | <code>integer</code> | 海洋开始 east的数值。 |
| <code>ocean_start_west?</code> | <code>integer</code> | 海洋开始 west的数值。 |
| <code>ocean_start_south?</code> | <code>integer</code> | 海洋开始 south的数值。 |
| <code>sandy_beach_width?</code> | <code>integer</code> | sandy beach 宽度的数值。 |

### RegionSettingsRavineDefinition

<!-- ccb-lua-class:RegionSettingsRavineDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:5054</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5054)

区域设置 ravine构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (4):**

<!-- ccb-lua-function:RegionSettingsRavineDefinition.num_ravines -->
#### `RegionSettingsRavineDefinition:num_ravines(count)` {#regionsettingsravinedefinition-num_ravines}

设置数值 ravines属性，并返回构建器本身以便链式调用。

- **参数**
    - `count`（<code>integer</code>）— 用于决定单复数或循环次数。
- **返回值**
    - 返回 [<code>RegionSettingsRavineDefinition</code>](#regionsettingsravinedefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RegionSettingsRavineDefinition.ravine_depth -->
#### `RegionSettingsRavineDefinition:ravine_depth(depth)` {#regionsettingsravinedefinition-ravine_depth}

设置ravine 深度属性，并返回构建器本身以便链式调用。

- **参数**
    - `depth`（<code>integer</code>）— 深度的数值。
- **返回值**
    - 返回 [<code>RegionSettingsRavineDefinition</code>](#regionsettingsravinedefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RegionSettingsRavineDefinition.ravine_range -->
#### `RegionSettingsRavineDefinition:ravine_range(range)` {#regionsettingsravinedefinition-ravine_range}

设置ravine 范围属性，并返回构建器本身以便链式调用。

- **参数**
    - `range`（<code>integer</code>）— 范围的数值。
- **返回值**
    - 返回 [<code>RegionSettingsRavineDefinition</code>](#regionsettingsravinedefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RegionSettingsRavineDefinition.ravine_width -->
#### `RegionSettingsRavineDefinition:ravine_width(width)` {#regionsettingsravinedefinition-ravine_width}

设置ravine 宽度属性，并返回构建器本身以便链式调用。

- **参数**
    - `width`（<code>integer</code>）— 宽度的数值。
- **返回值**
    - 返回 [<code>RegionSettingsRavineDefinition</code>](#regionsettingsravinedefinition) 构建器，可继续链式设置属性。

### RegionSettingsRavineDefinitionOptions

<!-- ccb-lua-class:RegionSettingsRavineDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:5047</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5047)

配置区域设置 ravine 定义时传入的选项表。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>num_ravines?</code> | <code>integer</code> | 数值 ravines的数值。 |
| <code>ravine_range?</code> | <code>integer</code> | ravine 范围的数值。 |
| <code>ravine_width?</code> | <code>integer</code> | ravine 宽度的数值。 |
| <code>ravine_depth?</code> | <code>integer</code> | ravine 深度的数值。 |

### RegionSettingsRiverDefinition

<!-- ccb-lua-class:RegionSettingsRiverDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:5245</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5245)

区域设置 river构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (5):**

<!-- ccb-lua-function:RegionSettingsRiverDefinition.river_branch_chance -->
#### `RegionSettingsRiverDefinition:river_branch_chance(chance)` {#regionsettingsriverdefinition-river_branch_chance}

设置river branch 概率属性，并返回构建器本身以便链式调用。

- **参数**
    - `chance`（<code>number</code>）— 概率的数值。
- **返回值**
    - 返回 [<code>RegionSettingsRiverDefinition</code>](#regionsettingsriverdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RegionSettingsRiverDefinition.river_branch_remerge_chance -->
#### `RegionSettingsRiverDefinition:river_branch_remerge_chance(chance)` {#regionsettingsriverdefinition-river_branch_remerge_chance}

设置river branch remerge 概率属性，并返回构建器本身以便链式调用。

- **参数**
    - `chance`（<code>number</code>）— 概率的数值。
- **返回值**
    - 返回 [<code>RegionSettingsRiverDefinition</code>](#regionsettingsriverdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RegionSettingsRiverDefinition.river_branch_scale_decrease -->
#### `RegionSettingsRiverDefinition:river_branch_scale_decrease(decrease)` {#regionsettingsriverdefinition-river_branch_scale_decrease}

设置river branch 比例尺 decrease属性，并返回构建器本身以便链式调用。

- **参数**
    - `decrease`（<code>number</code>）— `decrease`的数值。
- **返回值**
    - 返回 [<code>RegionSettingsRiverDefinition</code>](#regionsettingsriverdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RegionSettingsRiverDefinition.river_frequency -->
#### `RegionSettingsRiverDefinition:river_frequency(frequency)` {#regionsettingsriverdefinition-river_frequency}

设置river 频率属性，并返回构建器本身以便链式调用。

- **参数**
    - `frequency`（<code>number</code>）— 频率的数值。
- **返回值**
    - 返回 [<code>RegionSettingsRiverDefinition</code>](#regionsettingsriverdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RegionSettingsRiverDefinition.river_scale -->
#### `RegionSettingsRiverDefinition:river_scale(scale)` {#regionsettingsriverdefinition-river_scale}

设置river 比例尺属性，并返回构建器本身以便链式调用。

- **参数**
    - `scale`（<code>integer</code>）— 比例尺的数值。
- **返回值**
    - 返回 [<code>RegionSettingsRiverDefinition</code>](#regionsettingsriverdefinition) 构建器，可继续链式设置属性。

### RegionSettingsRiverDefinitionOptions

<!-- ccb-lua-class:RegionSettingsRiverDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:5237</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5237)

配置区域设置 river 定义时传入的选项表。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>river_scale?</code> | <code>integer</code> | river 比例尺的数值。 |
| <code>river_frequency?</code> | <code>number</code> | river 频率的数值。 |
| <code>river_branch_chance?</code> | <code>number</code> | river branch 概率的数值。 |
| <code>river_branch_remerge_chance?</code> | <code>number</code> | river branch remerge 概率的数值。 |
| <code>river_branch_scale_decrease?</code> | <code>number</code> | river branch 比例尺 decrease的数值。 |

### RegionSettingsTerrainFurnitureDefinition

<!-- ccb-lua-class:RegionSettingsTerrainFurnitureDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:5305</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5305)

区域设置地形家具构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (2):**

<!-- ccb-lua-function:RegionSettingsTerrainFurnitureDefinition.ter_furn -->
#### `RegionSettingsTerrainFurnitureDefinition:ter_furn(ter_furn)` {#regionsettingsterrainfurnituredefinition-ter_furn}

设置地形家具属性，并返回构建器本身以便链式调用。

- **参数**
    - `ter_furn`（<code>string[]</code>）— 地形家具列表。
- **返回值**
    - 返回 [<code>RegionSettingsTerrainFurnitureDefinition</code>](#regionsettingsterrainfurnituredefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RegionSettingsTerrainFurnitureDefinition.terrain_furniture -->
#### `RegionSettingsTerrainFurnitureDefinition:terrain_furniture(tf_id)` {#regionsettingsterrainfurnituredefinition-terrain_furniture}

设置地形家具属性，并返回构建器本身以便链式调用。

- **参数**
    - `tf_id`（<code>string</code>）— `tf_id`的名称或 ID。
- **返回值**
    - 返回 [<code>RegionSettingsTerrainFurnitureDefinition</code>](#regionsettingsterrainfurnituredefinition) 构建器，可继续链式设置属性。

### RegionSettingsTerrainFurnitureDefinitionOptions

<!-- ccb-lua-class:RegionSettingsTerrainFurnitureDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:5301</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5301)

配置区域设置地形家具定义时传入的选项表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>ter_furn?</code> | <code>string[]</code> | 地形家具列表。 |

### RegionTerrainFurnitureDefinition

<!-- ccb-lua-class:RegionTerrainFurnitureDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:5763</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5763)

区域地形家具构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (6):**

<!-- ccb-lua-function:RegionTerrainFurnitureDefinition.furn_id -->
#### `RegionTerrainFurnitureDefinition:furn_id(value)` {#regionterrainfurnituredefinition-furn_id}

设置家具 ID属性，并返回构建器本身以便链式调用。

- **参数**
    - `value`（<code>string</code>）— 要写入的值。
- **返回值**
    - 返回 [<code>RegionTerrainFurnitureDefinition</code>](#regionterrainfurnituredefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RegionTerrainFurnitureDefinition.replace_furniture -->
#### `RegionTerrainFurnitureDefinition:replace_furniture(furniture_id, weight)` {#regionterrainfurnituredefinition-replace_furniture}

设置替换家具属性，并返回构建器本身以便链式调用。

- **参数**
    - `furniture_id`（<code>string</code>）— 家具 ID。
    - `weight`（<code>integer</code>）— 重量（数值）。
- **返回值**
    - 返回 [<code>RegionTerrainFurnitureDefinition</code>](#regionterrainfurnituredefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RegionTerrainFurnitureDefinition.replace_terrain -->
#### `RegionTerrainFurnitureDefinition:replace_terrain(terrain_id, weight)` {#regionterrainfurnituredefinition-replace_terrain}

设置替换地形属性，并返回构建器本身以便链式调用。

- **参数**
    - `terrain_id`（<code>string</code>）— 地形 ID。
    - `weight`（<code>integer</code>）— 重量（数值）。
- **返回值**
    - 返回 [<code>RegionTerrainFurnitureDefinition</code>](#regionterrainfurnituredefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RegionTerrainFurnitureDefinition.replace_with_furniture -->
#### `RegionTerrainFurnitureDefinition:replace_with_furniture(furniture_id, weight)` {#regionterrainfurnituredefinition-replace_with_furniture}

设置替换带家具属性，并返回构建器本身以便链式调用。

- **参数**
    - `furniture_id`（<code>string</code>）— 家具 ID。
    - `weight`（<code>integer</code>）— 重量（数值）。
- **返回值**
    - 返回 [<code>RegionTerrainFurnitureDefinition</code>](#regionterrainfurnituredefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RegionTerrainFurnitureDefinition.replace_with_terrain -->
#### `RegionTerrainFurnitureDefinition:replace_with_terrain(terrain_id, weight)` {#regionterrainfurnituredefinition-replace_with_terrain}

设置替换带地形属性，并返回构建器本身以便链式调用。

- **参数**
    - `terrain_id`（<code>string</code>）— 地形 ID。
    - `weight`（<code>integer</code>）— 重量（数值）。
- **返回值**
    - 返回 [<code>RegionTerrainFurnitureDefinition</code>](#regionterrainfurnituredefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RegionTerrainFurnitureDefinition.ter_id -->
#### `RegionTerrainFurnitureDefinition:ter_id(value)` {#regionterrainfurnituredefinition-ter_id}

设置地形 ID属性，并返回构建器本身以便链式调用。

- **参数**
    - `value`（<code>string</code>）— 要写入的值。
- **返回值**
    - 返回 [<code>RegionTerrainFurnitureDefinition</code>](#regionterrainfurnituredefinition) 构建器，可继续链式设置属性。

### RegionTerrainFurnitureDefinitionOptions

<!-- ccb-lua-class:RegionTerrainFurnitureDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:5756</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5756)

配置区域地形家具定义时传入的选项表。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>ter_id?</code> | <code>string</code> | 地形 ID。 |
| <code>furn_id?</code> | <code>string</code> | 家具 ID。 |
| <code>replace_with_terrain?</code> | <code>PlatformWeightedEntry[]</code> | 替换带地形列表。 |
| <code>replace_with_furniture?</code> | <code>PlatformWeightedEntry[]</code> | 替换带家具列表。 |

### RelicProcgenDefinition

<!-- ccb-lua-class:RelicProcgenDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7053</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7053)

`RelicProcgen`构建器，可继续链式设置属性。

**字段 (9):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>activated_spell</code> | <code>any</code> | 对应激活法术的配置项。 |
| <code>charge</code> | <code>any</code> | 对应充能的配置项。 |
| <code>id</code> | <code>any</code> | 唯一标识 ID。 |
| <code>item</code> | <code>any</code> | 对应物品的配置项。 |
| <code>on_hit_me</code> | <code>any</code> | 对应在命中 me的配置项。 |
| <code>on_hit_you</code> | <code>any</code> | 对应在命中 you的配置项。 |
| <code>passive_add</code> | <code>any</code> | 对应passive 添加的配置项。 |
| <code>passive_multiplier</code> | <code>any</code> | 对应passive 倍率的配置项。 |
| <code>type</code> | <code>any</code> | 对应类型的配置项。 |

### RequirementDefinition

<!-- ccb-lua-class:RequirementDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2117</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2117)

可复用的材料与工具清单构建器，供多个配方或建造蓝图共享。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (7):**

<!-- ccb-lua-function:RequirementDefinition.component -->
#### `RequirementDefinition:component(item_id, count, requirement)` {#requirementdefinition-component}

设置材料属性，并返回构建器本身以便链式调用。

- **参数**
    - `item_id`（<code>string</code>）— 物品 ID。
    - `count`（<code>integer</code>）— 用于决定单复数或循环次数。
    - `requirement`（<code>boolean</code>，可选）— 是否开启材料需求。
- **返回值**
    - 返回 [<code>RequirementDefinition</code>](#requirementdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RequirementDefinition.component_any -->
#### `RequirementDefinition:component_any(choices)` {#requirementdefinition-component_any}

设置材料任意属性，并返回构建器本身以便链式调用。

- **参数**
    - `choices`（<code>RequirementAlternative[]</code>）— 选项列表。
- **返回值**
    - 返回 [<code>RequirementDefinition</code>](#requirementdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RequirementDefinition.quality -->
#### `RequirementDefinition:quality(quality_id, level, count)` {#requirementdefinition-quality}

设置工具品质属性，并返回构建器本身以便链式调用。

- **参数**
    - `quality_id`（<code>string</code>）— 工具品质 ID。
    - `level`（<code>integer</code>）— 等级的数值。
    - `count`（<code>integer</code>）— 用于决定单复数或循环次数。
- **返回值**
    - 返回 [<code>RequirementDefinition</code>](#requirementdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RequirementDefinition.quality_any -->
#### `RequirementDefinition:quality_any(choices)` {#requirementdefinition-quality_any}

设置工具品质任意属性，并返回构建器本身以便链式调用。

- **参数**
    - `choices`（<code>RequirementQualityAlternative[]</code>）— 选项列表。
- **返回值**
    - 返回 [<code>RequirementDefinition</code>](#requirementdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RequirementDefinition.tool -->
#### `RequirementDefinition:tool(item_id, count, requirement)` {#requirementdefinition-tool}

设置工具属性，并返回构建器本身以便链式调用。

- **参数**
    - `item_id`（<code>string</code>）— 物品 ID。
    - `count`（<code>integer</code>）— 用于决定单复数或循环次数。
    - `requirement`（<code>boolean</code>，可选）— 是否开启材料需求。
- **返回值**
    - 返回 [<code>RequirementDefinition</code>](#requirementdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RequirementDefinition.tool_any -->
#### `RequirementDefinition:tool_any(choices)` {#requirementdefinition-tool_any}

设置工具任意属性，并返回构建器本身以便链式调用。

- **参数**
    - `choices`（<code>RecipeToolAlternative[]</code>）— 选项列表。
- **返回值**
    - 返回 [<code>RequirementDefinition</code>](#requirementdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:RequirementDefinition.tool_charges -->
#### `RequirementDefinition:tool_charges(item_id, charges, requirement)` {#requirementdefinition-tool_charges}

设置工具充能次数属性，并返回构建器本身以便链式调用。

- **参数**
    - `item_id`（<code>string</code>）— 物品 ID。
    - `charges`（<code>integer</code>）— 充能次数（数值）。
    - `requirement`（<code>boolean</code>，可选）— 是否开启材料需求。
- **返回值**
    - 返回 [<code>RequirementDefinition</code>](#requirementdefinition) 构建器，可继续链式设置属性。

### RequirementDefinitionOptions

<!-- ccb-lua-class:RequirementDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2103</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2103)

配置材料需求定义时传入的选项表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id?</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | 显示名称（或稳定名称）。 |

### RotatableSymbolDefinition

<!-- ccb-lua-class:RotatableSymbolDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3474</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3474)

rotatable 符号构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>key</code> | <code>string</code> | 键的名称或 ID。 |

### RotatableSymbolDefinitionOptions

<!-- ccb-lua-class:RotatableSymbolDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3471</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3471)

配置rotatable 符号定义时传入的选项表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>symbols</code> | <code>string[]</code> | `symbols`列表。 |

### ScenarioDefinition

<!-- ccb-lua-class:ScenarioDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2243</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2243)

开局场景构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (8):**

<!-- ccb-lua-function:ScenarioDefinition.allowed_trait -->
#### `ScenarioDefinition:allowed_trait(trait_id)` {#scenariodefinition-allowed_trait}

设置允许特性属性，并返回构建器本身以便链式调用。

- **参数**
    - `trait_id`（<code>string</code>）— 特性 ID。
- **返回值**
    - 返回 [<code>ScenarioDefinition</code>](#scenariodefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:ScenarioDefinition.flag -->
#### `ScenarioDefinition:flag(name)` {#scenariodefinition-flag}

设置标记属性，并返回构建器本身以便链式调用。

- **参数**
    - `name`（<code>string</code>）— 名称。
- **返回值**
    - 返回 [<code>ScenarioDefinition</code>](#scenariodefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:ScenarioDefinition.forbidden_trait -->
#### `ScenarioDefinition:forbidden_trait(trait_id)` {#scenariodefinition-forbidden_trait}

设置禁止的特性属性，并返回构建器本身以便链式调用。

- **参数**
    - `trait_id`（<code>string</code>）— 特性 ID。
- **返回值**
    - 返回 [<code>ScenarioDefinition</code>](#scenariodefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:ScenarioDefinition.forced_trait -->
#### `ScenarioDefinition:forced_trait(trait_id)` {#scenariodefinition-forced_trait}

设置forced 特性属性，并返回构建器本身以便链式调用。

- **参数**
    - `trait_id`（<code>string</code>）— 特性 ID。
- **返回值**
    - 返回 [<code>ScenarioDefinition</code>](#scenariodefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:ScenarioDefinition.location -->
#### `ScenarioDefinition:location(location_id)` {#scenariodefinition-location}

设置位置属性，并返回构建器本身以便链式调用。

- **参数**
    - `location_id`（<code>string</code>）— 位置 ID。
- **返回值**
    - 返回 [<code>ScenarioDefinition</code>](#scenariodefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:ScenarioDefinition.on_start -->
#### `ScenarioDefinition:on_start(handler_id)` {#scenariodefinition-on_start}

设置在开始属性，并返回构建器本身以便链式调用。

- **参数**
    - `handler_id`（<code>string</code>）— 通过 `ccb.runtime.handler` 注册的回调名。
- **返回值**
    - 返回 [<code>ScenarioDefinition</code>](#scenariodefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:ScenarioDefinition.profession -->
#### `ScenarioDefinition:profession(profession_id)` {#scenariodefinition-profession}

设置职业属性，并返回构建器本身以便链式调用。

- **参数**
    - `profession_id`（<code>string</code>）— 职业 ID。
- **返回值**
    - 返回 [<code>ScenarioDefinition</code>](#scenariodefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:ScenarioDefinition.requirement -->
#### `ScenarioDefinition:requirement(achievement_id)` {#scenariodefinition-requirement}

设置材料需求属性，并返回构建器本身以便链式调用。

- **参数**
    - `achievement_id`（<code>string</code>）— 成就 ID。
- **返回值**
    - 返回 [<code>ScenarioDefinition</code>](#scenariodefinition) 构建器，可继续链式设置属性。

### ScenarioDefinitionOptions

<!-- ccb-lua-class:ScenarioDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2215</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2215)

配置开局场景定义时传入的选项表。

**字段 (24):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>inherits?</code> | <code>string</code> | `inherits`的名称或 ID。 |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | 显示名称（或稳定名称）。 |
| <code>female_name?</code> | <code>string&#124;LocalizedText</code> | female 名称（支持多语言翻译）。 |
| <code>description?</code> | <code>string&#124;LocalizedText</code> | 可读说明文字。 |
| <code>female_description?</code> | <code>string&#124;LocalizedText</code> | female 说明（支持多语言翻译）。 |
| <code>start_name?</code> | <code>string&#124;LocalizedText</code> | 开始名称（支持多语言翻译）。 |
| <code>points?</code> | <code>integer</code> | 点列表的数值。 |
| <code>blacklist?</code> | <code>boolean</code> | 是否开启黑名单。 |
| <code>extra_professions?</code> | <code>boolean</code> | 是否开启额外 professions。 |
| <code>whitelist_hobbies?</code> | <code>boolean</code> | 是否开启白名单 hobbies。 |
| <code>reveal_locale?</code> | <code>boolean</code> | 是否开启`reveal_locale`。 |
| <code>hard_requirement?</code> | <code>boolean</code> | 是否开启hard 材料需求。 |
| <code>distance_initial_visibility?</code> | <code>integer</code> | 距离初始可见度的数值。 |
| <code>map_extra?</code> | <code>string</code> | 地图额外的名称或 ID。 |
| <code>requirement?</code> | <code>string</code> | 材料需求的名称或 ID。 |
| <code>on_start?</code> | <code>string</code> | 在开始的名称或 ID。 |
| <code>locations?</code> | <code>string[]</code> | 地点列表。 |
| <code>professions?</code> | <code>string[]</code> | `professions`列表。 |
| <code>hobbies?</code> | <code>string[]</code> | `hobbies`列表。 |
| <code>allowed_traits?</code> | <code>string[]</code> | 允许特性列表。 |
| <code>forced_traits?</code> | <code>string[]</code> | forced 特性列表。 |
| <code>forbidden_traits?</code> | <code>string[]</code> | 禁止的特性列表。 |
| <code>flags?</code> | <code>string[]</code> | 标志列表。 |

### ScentTypeDefinition

<!-- ccb-lua-class:ScentTypeDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2185</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2185)

气味类型构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (1):**

<!-- ccb-lua-function:ScentTypeDefinition.receptive_species -->
#### `ScentTypeDefinition:receptive_species(species_id)` {#scenttypedefinition-receptive_species}

设置receptive 物种属性，并返回构建器本身以便链式调用。

- **参数**
    - `species_id`（<code>string</code>）— 物种 ID。
- **返回值**
    - 返回 [<code>ScentTypeDefinition</code>](#scenttypedefinition) 构建器，可继续链式设置属性。

### ScentTypeDefinitionOptions

<!-- ccb-lua-class:ScentTypeDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2182</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2182)

配置气味类型定义时传入的选项表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

### ScoreDefinition

<!-- ccb-lua-class:ScoreDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4044</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4044)

得分构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

### ScoreDefinitionOptions

<!-- ccb-lua-class:ScoreDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4039</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4039)

配置得分定义时传入的选项表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>statistic</code> | <code>string</code> | `statistic`的名称或 ID。 |
| <code>description?</code> | <code>string&#124;LocalizedText</code> | 可读说明文字。 |

### ShopkeeperDefinition

<!-- ccb-lua-class:ShopkeeperDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4960</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4960)

店主构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (1):**

<!-- ccb-lua-function:ShopkeeperDefinition.entry -->
#### `ShopkeeperDefinition:entry(item, category, item_group, message, rate, condition_handler)` {#shopkeeperdefinition-entry}

设置条目属性，并返回构建器本身以便链式调用。

- **参数**
    - `item`（<code>string</code>）— 目标物品或物品 ID。
    - `category`（<code>string</code>）— 分类的名称或 ID。
    - `item_group`（<code>string</code>）— 物品分组的名称或 ID。
    - `message`（<code>string|LocalizedText</code>）— 提示文本。
    - `rate`（<code>integer</code>，可选）— 倍率的数值。
    - `condition_handler`（<code>string</code>，可选）— 条件回调的名称或 ID。
- **返回值**
    - 返回 [<code>ShopkeeperDefinition</code>](#shopkeeperdefinition) 构建器，可继续链式设置属性。

### ShopkeeperDefinitionOptions

<!-- ccb-lua-class:ShopkeeperDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4949</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4949)

配置店主定义时传入的选项表。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>message?</code> | <code>string&#124;LocalizedText</code> | 面向读者的说明文字。 |
| <code>default_rate?</code> | <code>integer</code> | 默认倍率的数值。 |
| <code>junk_threshold_cents?</code> | <code>integer</code> | junk 阈值 cents的数值。 |
| <code>predicate?</code> | <code>string</code> | 条件的名称或 ID。 |

### SkillDefinition

<!-- ccb-lua-class:SkillDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6154</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6154)

技能构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (8):**

<!-- ccb-lua-function:SkillDefinition.attack_time -->
#### `SkillDefinition:attack_time(minimum, base, reduction_per_level)` {#skilldefinition-attack_time}

设置攻击时间属性，并返回构建器本身以便链式调用。

- **参数**
    - `minimum`（<code>integer</code>）— 最小的数值。
    - `base`（<code>integer</code>）— 基础的数值。
    - `reduction_per_level`（<code>integer</code>）— reduction per 等级的数值。
- **返回值**
    - 返回 [<code>SkillDefinition</code>](#skilldefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:SkillDefinition.companion_practice -->
#### `SkillDefinition:companion_practice(practice_id, weight)` {#skilldefinition-companion_practice}

设置companion 练习属性，并返回构建器本身以便链式调用。

- **参数**
    - `practice_id`（<code>string</code>）— 练习 ID。
    - `weight`（<code>integer</code>）— 重量（数值）。
- **返回值**
    - 返回 [<code>SkillDefinition</code>](#skilldefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:SkillDefinition.companion_rank_factors -->
#### `SkillDefinition:companion_rank_factors(combat, survival, industry)` {#skilldefinition-companion_rank_factors}

设置`companion_rank_factors`属性，并返回构建器本身以便链式调用。

- **参数**
    - `combat`（<code>integer</code>）— 战斗的数值。
    - `survival`（<code>integer</code>）— `survival`的数值。
    - `industry`（<code>integer</code>）— `industry`的数值。
- **返回值**
    - 返回 [<code>SkillDefinition</code>](#skilldefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:SkillDefinition.level_description -->
#### `SkillDefinition:level_description(level, theory, practice)` {#skilldefinition-level_description}

设置等级说明属性，并返回构建器本身以便链式调用。

- **参数**
    - `level`（<code>integer</code>）— 等级的数值。
    - `theory`（<code>string|LocalizedText</code>）— `theory`（支持多语言翻译）。
    - `practice`（<code>string|LocalizedText</code>，可选）— 练习（支持多语言翻译）。
- **返回值**
    - 返回 [<code>SkillDefinition</code>](#skilldefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:SkillDefinition.level_description_practice -->
#### `SkillDefinition:level_description_practice(level, practice)` {#skilldefinition-level_description_practice}

设置等级说明练习属性，并返回构建器本身以便链式调用。

- **参数**
    - `level`（<code>integer</code>）— 等级的数值。
    - `practice`（<code>string|LocalizedText</code>）— 练习（支持多语言翻译）。
- **返回值**
    - 返回 [<code>SkillDefinition</code>](#skilldefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:SkillDefinition.requires_all_trait -->
#### `SkillDefinition:requires_all_trait(trait_id)` {#skilldefinition-requires_all_trait}

设置需要全部特性属性，并返回构建器本身以便链式调用。

- **参数**
    - `trait_id`（<code>string</code>）— 特性 ID。
- **返回值**
    - 返回 [<code>SkillDefinition</code>](#skilldefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:SkillDefinition.requires_any_trait -->
#### `SkillDefinition:requires_any_trait(trait_id)` {#skilldefinition-requires_any_trait}

设置需要任意特性属性，并返回构建器本身以便链式调用。

- **参数**
    - `trait_id`（<code>string</code>）— 特性 ID。
- **返回值**
    - 返回 [<code>SkillDefinition</code>](#skilldefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:SkillDefinition.tag -->
#### `SkillDefinition:tag(tag)` {#skilldefinition-tag}

设置标签属性，并返回构建器本身以便链式调用。

- **参数**
    - `tag`（<code>string</code>）— 标签的名称或 ID。
- **返回值**
    - 返回 [<code>SkillDefinition</code>](#skilldefinition) 构建器，可继续链式设置属性。

### SkillDefinitionOptions

<!-- ccb-lua-class:SkillDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6144</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6144)

配置技能定义时传入的选项表。

**字段 (8):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | 显示名称（或稳定名称）。 |
| <code>description</code> | <code>string&#124;LocalizedText</code> | 可读说明文字。 |
| <code>display_category?</code> | <code>string</code> | 显示分类的名称或 ID。 |
| <code>sort_rank?</code> | <code>integer</code> | `sort_rank`的数值。 |
| <code>teachable?</code> | <code>boolean</code> | 是否开启可传授。 |
| <code>obsolete?</code> | <code>boolean</code> | 是否开启已弃用。 |
| <code>consumes_focus?</code> | <code>boolean</code> | 是否开启consumes 专注。 |

### SkillDisplayDefinition

<!-- ccb-lua-class:SkillDisplayDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6140</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6140)

技能显示构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

### SkillDisplayDefinitionOptions

<!-- ccb-lua-class:SkillDisplayDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6136</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6136)

配置技能显示定义时传入的选项表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>label?</code> | <code>string&#124;LocalizedText</code> | 界面上显示的按钮或选项文字。 |

### SnippetCategoryDefinition

<!-- ccb-lua-class:SnippetCategoryDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4187</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4187)

文本片段分类构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (2):**

<!-- ccb-lua-function:SnippetCategoryDefinition.entry -->
#### `SnippetCategoryDefinition:entry(options)` {#snippetcategorydefinition-entry}

设置条目属性，并返回构建器本身以便链式调用。

- **参数**
    - `options`（[<code>SnippetEntryOptions</code>](class-index.md#snippetentryoptions)）— 配置选项表。
- **返回值**
    - 返回 [<code>SnippetCategoryDefinition</code>](#snippetcategorydefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:SnippetCategoryDefinition.text -->
#### `SnippetCategoryDefinition:text(text, weight)` {#snippetcategorydefinition-text}

设置文本属性，并返回构建器本身以便链式调用。

- **参数**
    - `text`（<code>string|LocalizedText</code>）— 要显示或处理的文本。
    - `weight`（<code>integer</code>，可选）— 重量（数值）。
- **返回值**
    - 返回 [<code>SnippetCategoryDefinition</code>](#snippetcategorydefinition) 构建器，可继续链式设置属性。

### SnippetCategoryDefinitionOptions

<!-- ccb-lua-class:SnippetCategoryDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4171</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4171)

配置文本片段分类定义时传入的选项表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

### SoundEffectDefinition

<!-- ccb-lua-class:SoundEffectDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4221</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4221)

音效状态效果构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (1):**

<!-- ccb-lua-function:SoundEffectDefinition.file -->
#### `SoundEffectDefinition:file(relative_file)` {#soundeffectdefinition-file}

设置文件属性，并返回构建器本身以便链式调用。

- **参数**
    - `relative_file`（<code>string</code>）— relative 文件的名称或 ID。
- **返回值**
    - 返回 [<code>SoundEffectDefinition</code>](#soundeffectdefinition) 构建器，可继续链式设置属性。

### SoundEffectDefinitionOptions

<!-- ccb-lua-class:SoundEffectDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4213</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4213)

配置音效状态效果定义时传入的选项表。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>variant?</code> | <code>string</code> | 变体的名称或 ID。 |
| <code>season?</code> | <code>string</code> | 季节的名称或 ID。 |
| <code>is_indoors?</code> | <code>boolean</code> | 控制是否 indoors。 |
| <code>is_night?</code> | <code>boolean</code> | 控制是否夜晚。 |
| <code>volume?</code> | <code>integer</code> | 体积。 |

### SoundEffectPreloadDefinitionOptions

<!-- ccb-lua-class:SoundEffectPreloadDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4229</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4229)

配置音效状态效果 preload 定义时传入的选项表。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>variant?</code> | <code>string</code> | 变体的名称或 ID。 |
| <code>season?</code> | <code>string</code> | 季节的名称或 ID。 |
| <code>is_indoors?</code> | <code>boolean</code> | 控制是否 indoors。 |
| <code>is_night?</code> | <code>boolean</code> | 控制是否夜晚。 |

### SpeciesDefinition

<!-- ccb-lua-class:SpeciesDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3302</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3302)

物种构建器，可继续链式设置属性。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>description</code> | <code>fun(self:SpeciesDefinition, text:string&#124;LocalizedText):SpeciesDefinition</code> | 可读说明文字。 |
| <code>footsteps</code> | <code>fun(self:SpeciesDefinition, text:string&#124;LocalizedText):SpeciesDefinition</code> | `footsteps`回调函数。 |

**函数与方法 (4):**

<!-- ccb-lua-function:SpeciesDefinition.anger -->
#### `SpeciesDefinition:anger(trigger)` {#speciesdefinition-anger}

设置愤怒属性，并返回构建器本身以便链式调用。

- **参数**
    - `trigger`（<code>&#x27;STALK&#x27;|&#x27;PLAYER_WEAK&#x27;|&#x27;PLAYER_CLOSE&#x27;|&#x27;HOSTILE_SEEN&#x27;|&#x27;HURT&#x27;|&#x27;FIRE&#x27;|&#x27;FRIEND_DIED&#x27;|&#x27;FRIEND_ATTACKED&#x27;|&#x27;SOUND&#x27;|&#x27;PLAYER_NEAR_BABY&#x27;|&#x27;MATING_SEASON&#x27;|&#x27;BRIGHT_LIGHT&#x27;</code>）— 指定触发。
- **返回值**
    - 返回 [<code>SpeciesDefinition</code>](#speciesdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:SpeciesDefinition.fear -->
#### `SpeciesDefinition:fear(trigger)` {#speciesdefinition-fear}

设置恐惧属性，并返回构建器本身以便链式调用。

- **参数**
    - `trigger`（<code>&#x27;STALK&#x27;|&#x27;PLAYER_WEAK&#x27;|&#x27;PLAYER_CLOSE&#x27;|&#x27;HOSTILE_SEEN&#x27;|&#x27;HURT&#x27;|&#x27;FIRE&#x27;|&#x27;FRIEND_DIED&#x27;|&#x27;FRIEND_ATTACKED&#x27;|&#x27;SOUND&#x27;|&#x27;PLAYER_NEAR_BABY&#x27;|&#x27;MATING_SEASON&#x27;|&#x27;BRIGHT_LIGHT&#x27;</code>）— 指定触发。
- **返回值**
    - 返回 [<code>SpeciesDefinition</code>](#speciesdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:SpeciesDefinition.flag -->
#### `SpeciesDefinition:flag(flag_id)` {#speciesdefinition-flag}

设置标记属性，并返回构建器本身以便链式调用。

- **参数**
    - `flag_id`（<code>string</code>）— 标记 ID。
- **返回值**
    - 返回 [<code>SpeciesDefinition</code>](#speciesdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:SpeciesDefinition.placate -->
#### `SpeciesDefinition:placate(trigger)` {#speciesdefinition-placate}

设置`placate`属性，并返回构建器本身以便链式调用。

- **参数**
    - `trigger`（<code>&#x27;STALK&#x27;|&#x27;PLAYER_WEAK&#x27;|&#x27;PLAYER_CLOSE&#x27;|&#x27;HOSTILE_SEEN&#x27;|&#x27;HURT&#x27;|&#x27;FIRE&#x27;|&#x27;FRIEND_DIED&#x27;|&#x27;FRIEND_ATTACKED&#x27;|&#x27;SOUND&#x27;|&#x27;PLAYER_NEAR_BABY&#x27;|&#x27;MATING_SEASON&#x27;|&#x27;BRIGHT_LIGHT&#x27;</code>）— 指定触发。
- **返回值**
    - 返回 [<code>SpeciesDefinition</code>](#speciesdefinition) 构建器，可继续链式设置属性。

### SpeciesDefinitionOptions

<!-- ccb-lua-class:SpeciesDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3296</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3296)

配置物种定义时传入的选项表。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>description?</code> | <code>string&#124;LocalizedText</code> | 可读说明文字。 |
| <code>footsteps?</code> | <code>string&#124;LocalizedText</code> | `footsteps`（支持多语言翻译）。 |
| <code>bleeds?</code> | <code>string</code> | `bleeds`的名称或 ID。 |

### SpeechPoolDefinition

<!-- ccb-lua-class:SpeechPoolDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4072</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4072)

`SpeechPool`构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (1):**

<!-- ccb-lua-function:SpeechPoolDefinition.line -->
#### `SpeechPoolDefinition:line(sound, volume)` {#speechpooldefinition-line}

设置连线属性，并返回构建器本身以便链式调用。

- **参数**
    - `sound`（<code>string|LocalizedText</code>）— 音效（支持多语言翻译）。
    - `volume`（<code>integer</code>）— 体积的数值。
- **返回值**
    - 返回 [<code>SpeechPoolDefinition</code>](#speechpooldefinition) 构建器，可继续链式设置属性。

### SpeechPoolDefinitionOptions

<!-- ccb-lua-class:SpeechPoolDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4069</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4069)

配置speech pool 定义时传入的选项表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

### SpeedDescriptionDefinition

<!-- ccb-lua-class:SpeedDescriptionDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2352</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2352)

速度说明构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (1):**

<!-- ccb-lua-function:SpeedDescriptionDefinition.value -->
#### `SpeedDescriptionDefinition:value(threshold, descriptions)` {#speeddescriptiondefinition-value}

设置值属性，并返回构建器本身以便链式调用。

- **参数**
    - `threshold`（<code>number</code>）— 阈值（数值）。
    - `descriptions`（<code>string[]</code>）— `descriptions`列表。
- **返回值**
    - 返回 [<code>SpeedDescriptionDefinition</code>](#speeddescriptiondefinition) 构建器，可继续链式设置属性。

### SpeedDescriptionDefinitionOptions

<!-- ccb-lua-class:SpeedDescriptionDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2349</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2349)

配置速度说明定义时传入的选项表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

### SpellDefinitionOptions

<!-- ccb-lua-class:SpellDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7526</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7526)

配置法术定义时传入的选项表。

**字段 (9):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name</code> | <code>string&#124;LocalizedText</code> | 显示名称（或稳定名称）。 |
| <code>description</code> | <code>string&#124;LocalizedText</code> | 可读说明文字。 |
| <code>skill?</code> | <code>string</code> | 技能的名称或 ID。 |
| <code>message?</code> | <code>string&#124;LocalizedText</code> | 面向读者的说明文字。 |
| <code>sound_description?</code> | <code>string&#124;LocalizedText</code> | 音效说明（支持多语言翻译）。 |
| <code>caster_condition_fail_message?</code> | <code>string&#124;LocalizedText</code> | caster 条件失败消息（支持多语言翻译）。 |
| <code>target_condition_fail_message?</code> | <code>string&#124;LocalizedText</code> | 目标条件失败消息（支持多语言翻译）。 |
| <code>[string]</code> | <code>any</code> | 允许附带的其他扩展键值。 |

### StartLocationDefinition

<!-- ccb-lua-class:StartLocationDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3852</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3852)

开始位置构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (5):**

<!-- ccb-lua-function:StartLocationDefinition.city_distance -->
#### `StartLocationDefinition:city_distance(minimum, maximum)` {#startlocationdefinition-city_distance}

设置城市距离属性，并返回构建器本身以便链式调用。

- **参数**
    - `minimum`（<code>integer</code>）— 最小的数值。
    - `maximum`（<code>integer</code>）— 最大的数值。
- **返回值**
    - 返回 [<code>StartLocationDefinition</code>](#startlocationdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:StartLocationDefinition.city_size -->
#### `StartLocationDefinition:city_size(minimum, maximum)` {#startlocationdefinition-city_size}

设置城市大小属性，并返回构建器本身以便链式调用。

- **参数**
    - `minimum`（<code>integer</code>）— 最小的数值。
    - `maximum`（<code>integer</code>）— 最大的数值。
- **返回值**
    - 返回 [<code>StartLocationDefinition</code>](#startlocationdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:StartLocationDefinition.flag -->
#### `StartLocationDefinition:flag(flag_id)` {#startlocationdefinition-flag}

设置标记属性，并返回构建器本身以便链式调用。

- **参数**
    - `flag_id`（<code>string</code>）— 标记 ID。
- **返回值**
    - 返回 [<code>StartLocationDefinition</code>](#startlocationdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:StartLocationDefinition.terrain -->
#### `StartLocationDefinition:terrain(terrain_id, options)` {#startlocationdefinition-terrain}

设置地形属性，并返回构建器本身以便链式调用。

- **参数**
    - `terrain_id`（<code>string</code>）— 地形 ID。
    - `options`（[<code>StartLocationTerrainOptions</code>](class-index.md#startlocationterrainoptions)，可选）— 配置选项表。
- **返回值**
    - 返回 [<code>StartLocationDefinition</code>](#startlocationdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:StartLocationDefinition.z_levels -->
#### `StartLocationDefinition:z_levels(minimum, maximum)` {#startlocationdefinition-z_levels}

设置楼层 Z等级属性，并返回构建器本身以便链式调用。

- **参数**
    - `minimum`（<code>integer</code>）— 最小的数值。
    - `maximum`（<code>integer</code>）— 最大的数值。
- **返回值**
    - 返回 [<code>StartLocationDefinition</code>](#startlocationdefinition) 构建器，可继续链式设置属性。

### StartLocationDefinitionOptions

<!-- ccb-lua-class:StartLocationDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3844</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3844)

配置开始位置定义时传入的选项表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name</code> | <code>string&#124;LocalizedText</code> | 显示名称（或稳定名称）。 |

### StaticMapgenDefinitionOptions

<!-- ccb-lua-class:StaticMapgenDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:11493</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L11493)

配置静态地图生成定义时传入的选项表。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>kind</code> | <code>&#x27;overmap&#x27;&#124;&#x27;nested&#x27;&#124;&#x27;update&#x27;</code> | 对应类型的配置项。 |
| <code>id</code> | <code>string&#124;string[]&#124;string[][]</code> | 唯一标识 ID。 |
| <code>layout</code> | [<code>StaticOvermapMapgenLayout</code>](class-index.md#staticovermapmapgenlayout) | 对应布局的配置项。 |
| <code>weight?</code> | <code>integer&#124;StaticMapgenGlobalWeight</code> | 重量。 |

### StaticWidgetConditions

<!-- ccb-lua-class:StaticWidgetConditions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:8539</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L8539)

用于描述界面组件条件的静态配置表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>compare</code> | <code>fun(reading:WidgetReading, operator:&quot;==&quot;&#124;&quot;!=&quot;&#124;&quot;&gt;&quot;&#124;&quot;&gt;=&quot;&#124;&quot;&lt;&quot;&#124;&quot;&lt;=&quot;, threshold:number, argument?:string):StaticDialoguePredicate</code> | 比较回调函数。 |
| <code>test</code> | <code>fun(state:WidgetState, argument?:string):StaticDialoguePredicate</code> | `test`回调函数。 |

### SubBodyPartDefinition

<!-- ccb-lua-class:SubBodyPartDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2879</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2879)

子身体部件构建器，可继续链式设置属性。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name</code> | <code>fun(self:SubBodyPartDefinition, text:string&#124;LocalizedText):SubBodyPartDefinition</code> | 显示名称（或稳定名称）。 |
| <code>plural_name</code> | <code>fun(self:SubBodyPartDefinition, text:string&#124;LocalizedText):SubBodyPartDefinition</code> | plural 名称回调函数。 |

**函数与方法 (2):**

<!-- ccb-lua-function:SubBodyPartDefinition.location_under -->
#### `SubBodyPartDefinition:location_under(sub_body_part_id)` {#subbodypartdefinition-location_under}

设置位置 under属性，并返回构建器本身以便链式调用。

- **参数**
    - `sub_body_part_id`（<code>string</code>）— 子身体部件 ID。
- **返回值**
    - 返回 [<code>SubBodyPartDefinition</code>](#subbodypartdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:SubBodyPartDefinition.unarmed_damage -->
#### `SubBodyPartDefinition:unarmed_damage(damage_type, amount)` {#subbodypartdefinition-unarmed_damage}

设置unarmed 伤害属性，并返回构建器本身以便链式调用。

- **参数**
    - `damage_type`（<code>string</code>）— 伤害类型的名称或 ID。
    - `amount`（<code>number</code>）— 数量或数值。
- **返回值**
    - 返回 [<code>SubBodyPartDefinition</code>](#subbodypartdefinition) 构建器，可继续链式设置属性。

### SubBodyPartDefinitionOptions

<!-- ccb-lua-class:SubBodyPartDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2867</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2867)

配置子身体部件定义时传入的选项表。

**字段 (10):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name</code> | <code>string&#124;LocalizedText</code> | 显示名称（或稳定名称）。 |
| <code>plural_name?</code> | <code>string&#124;LocalizedText</code> | plural 名称（支持多语言翻译）。 |
| <code>parent</code> | <code>string</code> | `parent`的名称或 ID。 |
| <code>opposite?</code> | <code>string</code> | `opposite`的名称或 ID。 |
| <code>side?</code> | <code>&#x27;left&#x27;&#124;&#x27;right&#x27;&#124;&#x27;both&#x27;</code> | 对应`side`的配置项。 |
| <code>secondary?</code> | <code>boolean</code> | 是否开启`secondary`。 |
| <code>maximum_coverage?</code> | <code>integer</code> | 最大覆盖率的数值。 |
| <code>similar_body_part?</code> | <code>string</code> | similar 身体部件的名称或 ID。 |
| <code>locations_under?</code> | <code>string[]</code> | 地点 under列表。 |

### TechniqueDefinition

<!-- ccb-lua-class:TechniqueDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4404</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4404)

招式构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (12):**

<!-- ccb-lua-function:TechniqueDefinition.accuracy_bonus -->
#### `TechniqueDefinition:accuracy_bonus(bonus)` {#techniquedefinition-accuracy_bonus}

设置accuracy 加成属性，并返回构建器本身以便链式调用。

- **参数**
    - `bonus`（<code>number</code>）— 加成的数值。
- **返回值**
    - 返回 [<code>TechniqueDefinition</code>](#techniquedefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:TechniqueDefinition.active_when -->
#### `TechniqueDefinition:active_when(handler_id)` {#techniquedefinition-active_when}

设置启用条件属性，并返回构建器本身以便链式调用。

- **参数**
    - `handler_id`（<code>string</code>）— 通过 `ccb.runtime.handler` 注册的回调名。
- **返回值**
    - 返回 [<code>TechniqueDefinition</code>](#techniquedefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:TechniqueDefinition.attack_vector -->
#### `TechniqueDefinition:attack_vector(attack_vector_id)` {#techniquedefinition-attack_vector}

设置攻击向量属性，并返回构建器本身以便链式调用。

- **参数**
    - `attack_vector_id`（<code>string</code>）— 攻击向量 ID。
- **返回值**
    - 返回 [<code>TechniqueDefinition</code>](#techniquedefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:TechniqueDefinition.charge_damage -->
#### `TechniqueDefinition:charge_damage(handler_id)` {#techniquedefinition-charge_damage}

设置充能伤害属性，并返回构建器本身以便链式调用。

- **参数**
    - `handler_id`（<code>string</code>）— 通过 `ccb.runtime.handler` 注册的回调名。
- **返回值**
    - 返回 [<code>TechniqueDefinition</code>](#techniquedefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:TechniqueDefinition.cooldown_duration -->
#### `TechniqueDefinition:cooldown_duration(handler_id)` {#techniquedefinition-cooldown_duration}

设置冷却时长属性，并返回构建器本身以便链式调用。

- **参数**
    - `handler_id`（<code>string</code>）— 通过 `ccb.runtime.handler` 注册的回调名。
- **返回值**
    - 返回 [<code>TechniqueDefinition</code>](#techniquedefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:TechniqueDefinition.damage_multiplier -->
#### `TechniqueDefinition:damage_multiplier(damage_type, multiplier)` {#techniquedefinition-damage_multiplier}

设置伤害倍率属性，并返回构建器本身以便链式调用。

- **参数**
    - `damage_type`（<code>string</code>）— 伤害类型的名称或 ID。
    - `multiplier`（<code>number</code>）— 倍率的数值。
- **返回值**
    - 返回 [<code>TechniqueDefinition</code>](#techniquedefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:TechniqueDefinition.flag -->
#### `TechniqueDefinition:flag(flag_id)` {#techniquedefinition-flag}

设置标记属性，并返回构建器本身以便链式调用。

- **参数**
    - `flag_id`（<code>string</code>）— 标记 ID。
- **返回值**
    - 返回 [<code>TechniqueDefinition</code>](#techniquedefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:TechniqueDefinition.move_cost_multiplier -->
#### `TechniqueDefinition:move_cost_multiplier(multiplier)` {#techniquedefinition-move_cost_multiplier}

设置移动消耗倍率属性，并返回构建器本身以便链式调用。

- **参数**
    - `multiplier`（<code>number</code>）— 倍率的数值。
- **返回值**
    - 返回 [<code>TechniqueDefinition</code>](#techniquedefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:TechniqueDefinition.on_apply -->
#### `TechniqueDefinition:on_apply(handler_id)` {#techniquedefinition-on_apply}

设置在应用属性，并返回构建器本身以便链式调用。

- **参数**
    - `handler_id`（<code>string</code>）— 通过 `ccb.runtime.handler` 注册的回调名。
- **返回值**
    - 返回 [<code>TechniqueDefinition</code>](#techniquedefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:TechniqueDefinition.requires_skill -->
#### `TechniqueDefinition:requires_skill(skill_id, level)` {#techniquedefinition-requires_skill}

设置需要技能属性，并返回构建器本身以便链式调用。

- **参数**
    - `skill_id`（<code>string</code>）— 技能 ID。
    - `level`（<code>integer</code>）— 等级的数值。
- **返回值**
    - 返回 [<code>TechniqueDefinition</code>](#techniquedefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:TechniqueDefinition.style -->
#### `TechniqueDefinition:style(style_id)` {#techniquedefinition-style}

设置`style`属性，并返回构建器本身以便链式调用。

- **参数**
    - `style_id`（<code>string</code>）— `style_id`的名称或 ID。
- **返回值**
    - 返回 [<code>TechniqueDefinition</code>](#techniquedefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:TechniqueDefinition.weapon_category -->
#### `TechniqueDefinition:weapon_category(category_id)` {#techniquedefinition-weapon_category}

设置武器分类属性，并返回构建器本身以便链式调用。

- **参数**
    - `category_id`（<code>string</code>）— 分类 ID。
- **返回值**
    - 返回 [<code>TechniqueDefinition</code>](#techniquedefinition) 构建器，可继续链式设置属性。

### TechniqueDefinitionOptions

<!-- ccb-lua-class:TechniqueDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4269</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4269)

配置招式定义时传入的选项表。

**字段 (44):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name</code> | <code>string&#124;LocalizedText</code> | 显示名称（或稳定名称）。 |
| <code>description?</code> | <code>string&#124;LocalizedText</code> | 可读说明文字。 |
| <code>avatar_message?</code> | <code>string&#124;LocalizedText</code> | 主角消息（支持多语言翻译）。 |
| <code>npc_message?</code> | <code>string&#124;LocalizedText</code> | NPC 消息（支持多语言翻译）。 |
| <code>crit_tec?</code> | <code>boolean</code> | 是否开启`crit_tec`。 |
| <code>crit_ok?</code> | <code>boolean</code> | 是否开启crit 成功标志。 |
| <code>wall_adjacent?</code> | <code>boolean</code> | 是否开启墙体相邻。 |
| <code>reach_tec?</code> | <code>boolean</code> | 是否开启`reach_tec`。 |
| <code>reach_ok?</code> | <code>boolean</code> | 是否开启reach 成功标志。 |
| <code>needs_ammo?</code> | <code>boolean</code> | 是否开启生理需求弹药。 |
| <code>defensive?</code> | <code>boolean</code> | 是否开启`defensive`。 |
| <code>disarms?</code> | <code>boolean</code> | 是否开启`disarms`。 |
| <code>take_weapon?</code> | <code>boolean</code> | 是否开启take 武器。 |
| <code>side_switch?</code> | <code>boolean</code> | 是否开启`side_switch`。 |
| <code>dummy?</code> | <code>boolean</code> | 是否开启`dummy`。 |
| <code>dodge_counter?</code> | <code>boolean</code> | 是否开启闪避 counter。 |
| <code>block_counter?</code> | <code>boolean</code> | 是否开启格挡 counter。 |
| <code>miss_recovery?</code> | <code>boolean</code> | 是否开启`miss_recovery`。 |
| <code>grab_break?</code> | <code>boolean</code> | 是否开启`grab_break`。 |
| <code>weighting?</code> | <code>integer</code> | `weighting`的数值。 |
| <code>repeat_min?</code> | <code>integer</code> | repeat 最小的数值。 |
| <code>repeat_max?</code> | <code>integer</code> | repeat 最大的数值。 |
| <code>down_dur?</code> | <code>integer</code> | `down_dur`的数值。 |
| <code>stun_dur?</code> | <code>integer</code> | `stun_dur`的数值。 |
| <code>knockback_dist?</code> | <code>integer</code> | 击退 dist的数值。 |
| <code>knockback_spread?</code> | <code>number</code> | 击退扩散的数值。 |
| <code>knockback_follow?</code> | <code>boolean</code> | 是否开启击退跟随。 |
| <code>aoe?</code> | <code>string</code> | `aoe`的名称或 ID。 |
| <code>unarmed_allowed?</code> | <code>boolean</code> | 是否开启unarmed 允许。 |
| <code>melee_allowed?</code> | <code>boolean</code> | 是否开启近战允许。 |
| <code>strictly_unarmed?</code> | <code>boolean</code> | 是否开启`strictly_unarmed`。 |
| <code>manual_activation?</code> | <code>boolean</code> | 是否开启manual 激活。 |
| <code>active_when?</code> | <code>string</code> | 启用条件的名称或 ID。 |
| <code>cooldown_seconds?</code> | <code>number</code> | 冷却 seconds的数值。 |
| <code>cooldown_duration?</code> | <code>string</code> | 冷却时长的名称或 ID。 |
| <code>charge_damage?</code> | <code>string</code> | 充能伤害的名称或 ID。 |
| <code>cooldown_turns?</code> | <code>integer</code> | 冷却回合数（数值）。 |
| <code>grapple_action?</code> | <code>&#x27;hold&#x27;&#124;&#x27;drag&#x27;&#124;&#x27;throw&#x27;</code> | 对应擒抱动作的配置项。 |
| <code>grapple_power?</code> | <code>integer</code> | 擒抱威力的数值。 |
| <code>grapple_stamina?</code> | <code>integer</code> | 擒抱耐力的数值。 |
| <code>grapple_cooldown_turns?</code> | <code>integer</code> | 擒抱冷却回合数（数值）。 |
| <code>grapple_plan?</code> | <code>string</code> | 擒抱规划的名称或 ID。 |
| <code>position_plan?</code> | <code>string</code> | 坐标规划的名称或 ID。 |

### TerrainDefinition

<!-- ccb-lua-class:TerrainDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4688</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4688)

地形构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (2):**

<!-- ccb-lua-function:TerrainDefinition.flag -->
#### `TerrainDefinition:flag(flag_id)` {#terraindefinition-flag}

设置标记属性，并返回构建器本身以便链式调用。

- **参数**
    - `flag_id`（<code>string</code>）— 标记 ID。
- **返回值**
    - 返回 [<code>TerrainDefinition</code>](#terraindefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:TerrainDefinition.on_examine -->
#### `TerrainDefinition:on_examine(handler_id)` {#terraindefinition-on_examine}

设置在查看属性，并返回构建器本身以便链式调用。

- **参数**
    - `handler_id`（<code>string</code>）— 通过 `ccb.runtime.handler` 注册的回调名。
- **返回值**
    - 返回 [<code>TerrainDefinition</code>](#terraindefinition) 构建器，可继续链式设置属性。

### TerrainDefinitionOptions

<!-- ccb-lua-class:TerrainDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4660</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4660)

配置地形定义时传入的选项表。

**字段 (26):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>copy_from?</code> | <code>string</code> | 复制起始的名称或 ID。 |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | 显示名称（或稳定名称）。 |
| <code>description?</code> | <code>string&#124;LocalizedText</code> | 可读说明文字。 |
| <code>color?</code> | <code>string</code> | 显示颜色名。 |
| <code>color_grading_mask?</code> | [<code>CcbMapColorGradingMask</code>](services-world.md#ccbmapcolorgradingmask) | 对应颜色分级遮罩的配置项。 |
| <code>symbol?</code> | <code>string</code> | 在地图或列表中显示的单个字符符号（物品未填时默认 `?`）。 |
| <code>looks_like?</code> | <code>string</code> | 外观类似的名称或 ID。 |
| <code>move_cost?</code> | <code>integer</code> | 移动消耗的数值。 |
| <code>coverage?</code> | <code>integer</code> | 覆盖率的数值。 |
| <code>light_emitted?</code> | <code>integer</code> | 光照 emitted的数值。 |
| <code>light_color?</code> | <code>integer[]</code> | 光照颜色列表。 |
| <code>comfort?</code> | <code>integer</code> | 舒适度的数值。 |
| <code>max_volume_ml?</code> | <code>integer</code> | 最大体积毫升的数值。 |
| <code>heat_radiation?</code> | <code>integer</code> | heat 辐射的数值。 |
| <code>transparent?</code> | <code>boolean</code> | 是否开启透明。 |
| <code>connect_groups?</code> | <code>string[]</code> | 连接分组列表。 |
| <code>connects_to?</code> | <code>string[]</code> | connects 到列表。 |
| <code>bash?</code> | [<code>TerrainBashOptions</code>](class-index.md#terrainbashoptions) | 对应钝击的配置项。 |
| <code>shoot?</code> | [<code>TerrainShootOptions</code>](class-index.md#terrainshootoptions) | 对应射击的配置项。 |
| <code>open?</code> | <code>string</code> | 打开的名称或 ID。 |
| <code>close?</code> | <code>string</code> | 关闭的名称或 ID。 |
| <code>transforms_into?</code> | <code>string</code> | transforms 转为的名称或 ID。 |
| <code>roof?</code> | <code>string</code> | `roof`的名称或 ID。 |
| <code>lockpick_result?</code> | <code>string</code> | lockpick 结果的名称或 ID。 |
| <code>trap?</code> | <code>string</code> | 陷阱的名称或 ID。 |

### TerrainTransformDefinition

<!-- ccb-lua-class:TerrainTransformDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7091</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7091)

地形变形构建器，可继续链式设置属性。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>field</code> | <code>fun(self:TerrainTransformDefinition, rule:TerrainTransformRuleOptions):TerrainTransformDefinition</code> | 场回调函数。 |
| <code>furniture</code> | <code>fun(self:TerrainTransformDefinition, rule:TerrainTransformRuleOptions):TerrainTransformDefinition</code> | 家具回调函数。 |
| <code>id</code> | <code>any</code> | 唯一标识 ID。 |
| <code>terrain</code> | <code>fun(self:TerrainTransformDefinition, rule:TerrainTransformRuleOptions):TerrainTransformDefinition</code> | 地形回调函数。 |
| <code>trap</code> | <code>fun(self:TerrainTransformDefinition, rule:TerrainTransformRuleOptions):TerrainTransformDefinition</code> | 陷阱回调函数。 |

### ToolDefinitionOptions

<!-- ccb-lua-class:ToolDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:1807</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L1807)

配置工具定义时传入的选项表。

**字段 (9):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>ammo_types?</code> | <code>string[]</code> | 弹药类型列表。 |
| <code>charges_per_use?</code> | <code>integer</code> | 充能次数 per 使用的数值。 |
| <code>max_charges?</code> | <code>integer</code> | 最大充能次数（数值）。 |
| <code>initial_charges?</code> | <code>integer</code> | 初始充能次数（数值）。 |
| <code>charge_factor?</code> | <code>integer</code> | 充能系数（数值）。 |
| <code>turns_per_charge?</code> | <code>integer</code> | 回合数 per 充能的数值。 |
| <code>power_milliwatts?</code> | <code>integer</code> | 威力 milliwatts的数值。 |
| <code>crafting_subtype?</code> | <code>string</code> | 制作 subtype的名称或 ID。 |
| <code>revert_message?</code> | <code>string&#124;LocalizedText</code> | revert 消息（支持多语言翻译）。 |

### ToolQualityDefinition

<!-- ccb-lua-class:ToolQualityDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6127</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6127)

工具工具品质构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (1):**

<!-- ccb-lua-function:ToolQualityDefinition.usage -->
#### `ToolQualityDefinition:usage(level, text)` {#toolqualitydefinition-usage}

设置`usage`属性，并返回构建器本身以便链式调用。

- **参数**
    - `level`（<code>integer</code>）— 等级的数值。
    - `text`（<code>string</code>）— 要显示或处理的文本。
- **返回值**
    - 返回 [<code>ToolQualityDefinition</code>](#toolqualitydefinition) 构建器，可继续链式设置属性。

### ToolQualityDefinitionOptions

<!-- ccb-lua-class:ToolQualityDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6123</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6123)

配置工具工具品质定义时传入的选项表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | 显示名称（或稳定名称）。 |

### TraitGroupDefinition

<!-- ccb-lua-class:TraitGroupDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4917</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4917)

特性分组构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (2):**

<!-- ccb-lua-function:TraitGroupDefinition.group -->
#### `TraitGroupDefinition:group(group_id, weight)` {#traitgroupdefinition-group}

设置分组属性，并返回构建器本身以便链式调用。

- **参数**
    - `group_id`（<code>string</code>）— 分组 ID。
    - `weight`（<code>integer</code>）— 重量（数值）。
- **返回值**
    - 返回 [<code>TraitGroupDefinition</code>](#traitgroupdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:TraitGroupDefinition.trait -->
#### `TraitGroupDefinition:trait(trait_id, weight, variant)` {#traitgroupdefinition-trait}

设置特性属性，并返回构建器本身以便链式调用。

- **参数**
    - `trait_id`（<code>string</code>）— 特性 ID。
    - `weight`（<code>integer</code>）— 重量（数值）。
    - `variant`（<code>string</code>，可选）— 变体的名称或 ID。
- **返回值**
    - 返回 [<code>TraitGroupDefinition</code>](#traitgroupdefinition) 构建器，可继续链式设置属性。

### TraitGroupDefinitionOptions

<!-- ccb-lua-class:TraitGroupDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4914</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4914)

配置特性分组定义时传入的选项表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

### TrapDefinition

<!-- ccb-lua-class:TrapDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4532</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4532)

陷阱构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (3):**

<!-- ccb-lua-function:TrapDefinition.drop -->
#### `TrapDefinition:drop(item_id, quantity, charges)` {#trapdefinition-drop}

设置丢弃属性，并返回构建器本身以便链式调用。

- **参数**
    - `item_id`（<code>string</code>）— 物品 ID。
    - `quantity`（<code>integer</code>，可选）— 数量（数值）。
    - `charges`（<code>integer</code>，可选）— 充能次数（数值）。
- **返回值**
    - 返回 [<code>TrapDefinition</code>](#trapdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:TrapDefinition.flag -->
#### `TrapDefinition:flag(flag_id)` {#trapdefinition-flag}

设置标记属性，并返回构建器本身以便链式调用。

- **参数**
    - `flag_id`（<code>string</code>）— 标记 ID。
- **返回值**
    - 返回 [<code>TrapDefinition</code>](#trapdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:TrapDefinition.on_trigger -->
#### `TrapDefinition:on_trigger(handler_id)` {#trapdefinition-on_trigger}

设置在触发属性，并返回构建器本身以便链式调用。

- **参数**
    - `handler_id`（<code>string</code>）— 通过 `ccb.runtime.handler` 注册的回调名。
- **返回值**
    - 返回 [<code>TrapDefinition</code>](#trapdefinition) 构建器，可继续链式设置属性。

### TrapDefinitionOptions

<!-- ccb-lua-class:TrapDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4509</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4509)

配置陷阱定义时传入的选项表。

**字段 (21):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name</code> | <code>string&#124;LocalizedText</code> | 显示名称（或稳定名称）。 |
| <code>color</code> | <code>string</code> | 显示颜色名。 |
| <code>symbol</code> | <code>string</code> | 在地图或列表中显示的单个字符符号（物品未填时默认 `?`）。 |
| <code>visibility?</code> | <code>integer</code> | 可见度的数值。 |
| <code>avoidance?</code> | <code>integer</code> | `avoidance`的数值。 |
| <code>difficulty?</code> | <code>integer</code> | 难度的数值。 |
| <code>action</code> | <code>string</code> | 动作的名称或 ID。 |
| <code>spell?</code> | <code>string</code> | 法术的名称或 ID。 |
| <code>memorial_male?</code> | <code>string&#124;LocalizedText</code> | 纪念记录男性（支持多语言翻译）。 |
| <code>memorial_female?</code> | <code>string&#124;LocalizedText</code> | 纪念记录 female（支持多语言翻译）。 |
| <code>trigger_message_u?</code> | <code>string&#124;LocalizedText</code> | 触发消息 u（支持多语言翻译）。 |
| <code>trigger_message_npc?</code> | <code>string&#124;LocalizedText</code> | 触发消息 NPC（支持多语言翻译）。 |
| <code>trap_radius?</code> | <code>integer</code> | 陷阱半径的数值。 |
| <code>benign?</code> | <code>boolean</code> | 是否开启`benign`。 |
| <code>always_invisible?</code> | <code>boolean</code> | 是否开启`always_invisible`。 |
| <code>funnel_radius?</code> | <code>integer</code> | funnel 半径的数值。 |
| <code>comfort?</code> | <code>integer</code> | 舒适度的数值。 |
| <code>trigger_weight_grams?</code> | <code>integer</code> | 触发重量 grams的数值。 |
| <code>sound_threshold_min?</code> | <code>integer</code> | 音效阈值最小的数值。 |
| <code>sound_threshold_max?</code> | <code>integer</code> | 音效阈值最大的数值。 |

### VehicleColorPaletteDefinition

<!-- ccb-lua-class:VehicleColorPaletteDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2283</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2283)

载具颜色调色板构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (1):**

<!-- ccb-lua-function:VehicleColorPaletteDefinition.group -->
#### `VehicleColorPaletteDefinition:group(fuzzy_ids, colors)` {#vehiclecolorpalettedefinition-group}

设置分组属性，并返回构建器本身以便链式调用。

- **参数**
    - `fuzzy_ids`（<code>string[]</code>）— fuzzy ID 列表。
    - `colors`（<code>table[]</code>）— `colors`列表。
- **返回值**
    - 返回 [<code>VehicleColorPaletteDefinition</code>](#vehiclecolorpalettedefinition) 构建器，可继续链式设置属性。

### VehicleColorPaletteDefinitionOptions

<!-- ccb-lua-class:VehicleColorPaletteDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2280</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2280)

配置载具颜色调色板定义时传入的选项表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

### VehicleDefinitionOptions

<!-- ccb-lua-class:VehicleDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6847</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6847)

配置载具定义时传入的选项表。

**字段 (15):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>copy_from?</code> | <code>string</code> | 复制起始的名称或 ID。 |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | 显示名称（或稳定名称）。 |
| <code>grid_scale?</code> | <code>integer</code> | 网格比例尺的数值。 |
| <code>curb_mass_grams?</code> | <code>integer</code> | curb 重量 grams的数值。 |
| <code>color_palette?</code> | <code>string</code> | 颜色调色板的名称或 ID。 |
| <code>drive_layout?</code> | <code>&quot;FWD&quot;&#124;&quot;RWD&quot;&#124;&quot;AWD&quot;&#124;&quot;&quot;</code> | 对应drive 布局的配置项。 |
| <code>engine_orientation?</code> | <code>&quot;longitudinal&quot;&#124;&quot;transverse&quot;&#124;&quot;&quot;</code> | 对应引擎 orientation的配置项。 |
| <code>gear_selector?</code> | <code>&quot;floor&quot;&#124;&quot;column&quot;&#124;&quot;&quot;</code> | 对应gear 选择器的配置项。 |
| <code>front_tire?</code> | <code>string</code> | front 轮胎的名称或 ID。 |
| <code>rear_tire?</code> | <code>string</code> | rear 轮胎的名称或 ID。 |
| <code>parts</code> | <code>VehiclePartPlacementOptions[]</code> | 部件列表。 |
| <code>items?</code> | <code>VehicleItemPlacementOptions[]</code> | 当前页返回的结果数组。 |
| <code>zones?</code> | <code>VehicleZonePlacementOptions[]</code> | 区域列表。 |
| <code>patch?</code> | [<code>VehicleDefinitionPatch</code>](class-index.md#vehicledefinitionpatch) | 对应补丁的配置项。 |

### VehicleGroupDefinition

<!-- ccb-lua-class:VehicleGroupDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3616</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3616)

载具分组构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (1):**

<!-- ccb-lua-function:VehicleGroupDefinition.vehicle -->
#### `VehicleGroupDefinition:vehicle(vehicle_id, weight)` {#vehiclegroupdefinition-vehicle}

设置载具属性，并返回构建器本身以便链式调用。

- **参数**
    - `vehicle_id`（<code>string</code>）— 载具 ID。
    - `weight`（<code>integer</code>）— 重量（数值）。
- **返回值**
    - 返回 [<code>VehicleGroupDefinition</code>](#vehiclegroupdefinition) 构建器，可继续链式设置属性。

### VehicleGroupDefinitionOptions

<!-- ccb-lua-class:VehicleGroupDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3613</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3613)

配置载具分组定义时传入的选项表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

### VehiclePartCategoryDefinition

<!-- ccb-lua-class:VehiclePartCategoryDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3456</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3456)

载具部件分类构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

### VehiclePartCategoryDefinitionOptions

<!-- ccb-lua-class:VehiclePartCategoryDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3450</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3450)

配置载具部件分类定义时传入的选项表。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | 显示名称（或稳定名称）。 |
| <code>short_name?</code> | <code>string&#124;LocalizedText</code> | short 名称（支持多语言翻译）。 |
| <code>priority?</code> | <code>integer</code> | 优先级的数值。 |

### VehiclePartDefinition

<!-- ccb-lua-class:VehiclePartDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6815</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6815)

载具部件构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

### VehiclePartDefinitionOptions

<!-- ccb-lua-class:VehiclePartDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6760</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6760)

配置载具部件定义时传入的选项表。

**字段 (53):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>copy_from?</code> | <code>string</code> | 复制起始的名称或 ID。 |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | 显示名称（或稳定名称）。 |
| <code>description?</code> | <code>string&#124;LocalizedText</code> | 可读说明文字。 |
| <code>item?</code> | <code>string</code> | 物品的名称或 ID。 |
| <code>location?</code> | <code>string</code> | 位置的名称或 ID。 |
| <code>looks_like?</code> | <code>string</code> | 外观类似的名称或 ID。 |
| <code>color?</code> | <code>string</code> | 显示颜色名。 |
| <code>broken_color?</code> | <code>string</code> | broken 颜色的名称或 ID。 |
| <code>fuel_type?</code> | <code>string</code> | 燃料类型的名称或 ID。 |
| <code>wheel?</code> | [<code>VehiclePartWheelOptions</code>](class-index.md#vehiclepartwheeloptions) | 对应`wheel`的配置项。 |
| <code>durability?</code> | <code>integer</code> | `durability`的数值。 |
| <code>hardness?</code> | <code>integer</code> | `hardness`的数值。 |
| <code>sub_size?</code> | <code>[integer, integer]</code> | 对应子大小的配置项。 |
| <code>size_ml?</code> | <code>integer</code> | 大小毫升的数值。 |
| <code>damage_modifier?</code> | <code>integer</code> | 伤害修正值（数值）。 |
| <code>power_watts?</code> | <code>integer</code> | 威力 watts的数值。 |
| <code>epower_watts?</code> | <code>integer</code> | `epower_watts`的数值。 |
| <code>energy_consumption_watts?</code> | <code>integer</code> | 能量 consumption watts的数值。 |
| <code>typical_fuel_economy?</code> | [<code>VehiclePartFuelEconomyOptions</code>](class-index.md#vehiclepartfueleconomyoptions) | 对应typical 燃料 economy的配置项。 |
| <code>typical_acceleration?</code> | [<code>VehiclePartAccelerationReference</code>](class-index.md#vehiclepartaccelerationreference) | 对应`typical_acceleration`的配置项。 |
| <code>transmission?</code> | [<code>VehiclePartTransmissionOptions</code>](class-index.md#vehicleparttransmissionoptions) | 对应`transmission`的配置项。 |
| <code>shell?</code> | [<code>VehiclePartShellOptions</code>](class-index.md#vehiclepartshelloptions) | 对应`shell`的配置项。 |
| <code>displacement_ml?</code> | <code>integer</code> | displacement 毫升的数值。 |
| <code>rated_rpm?</code> | <code>integer</code> | rated 转速的数值。 |
| <code>idle_rpm?</code> | <code>integer</code> | idle 转速的数值。 |
| <code>redline_rpm?</code> | <code>integer</code> | redline 转速的数值。 |
| <code>continuous_rpm?</code> | <code>integer</code> | continuous 转速的数值。 |
| <code>peak_torque_nm?</code> | <code>integer</code> | 峰值 torque nm的数值。 |
| <code>peak_torque_rpm?</code> | <code>integer</code> | 峰值 torque 转速的数值。 |
| <code>altitude_compensation_m?</code> | <code>integer</code> | 高度 compensation m的数值。 |
| <code>fuel_model_turbine?</code> | <code>boolean</code> | 是否开启燃料 model turbine。 |
| <code>max_flight_altitude_m?</code> | <code>integer</code> | 最大 flight 高度 m的数值。 |
| <code>balloon_height?</code> | <code>number</code> | balloon 高度的数值。 |
| <code>backfire_threshold?</code> | <code>number</code> | backfire 阈值（数值）。 |
| <code>backfire_frequency?</code> | <code>integer</code> | backfire 频率的数值。 |
| <code>damaged_power_factor?</code> | <code>number</code> | damaged 威力系数（数值）。 |
| <code>noise_factor?</code> | <code>integer</code> | noise 系数（数值）。 |
| <code>m2c?</code> | <code>integer</code> | `m2c`的数值。 |
| <code>categories?</code> | <code>string[]</code> | 分类列表。 |
| <code>flags?</code> | <code>string[]</code> | 标志列表。 |
| <code>variants?</code> | <code>VehiclePartVariantOptions[]</code> | 变体列表。 |
| <code>fuel_options?</code> | <code>string[]</code> | 燃料选项列表。 |
| <code>engine_exclusions?</code> | <code>string[]</code> | 引擎 exclusions列表。 |
| <code>variant_bases?</code> | <code>VehiclePartVariantOptions[]</code> | 变体 bases列表。 |
| <code>on_activate?</code> | <code>string</code> | 在激活的名称或 ID。 |
| <code>damage_reduction?</code> | <code>table&lt;string, number&gt;</code> | 伤害 reduction键值表。 |
| <code>breaks_into?</code> | <code>string</code> | breaks 转为的名称或 ID。 |
| <code>install?</code> | [<code>VehiclePartRequirementOptions</code>](class-index.md#vehiclepartrequirementoptions) | 对应安装的配置项。 |
| <code>removal?</code> | [<code>VehiclePartRequirementOptions</code>](class-index.md#vehiclepartrequirementoptions) | 对应`removal`的配置项。 |
| <code>repair?</code> | [<code>VehiclePartRequirementOptions</code>](class-index.md#vehiclepartrequirementoptions) | 对应修理的配置项。 |
| <code>control?</code> | [<code>VehiclePartControlOptions</code>](class-index.md#vehiclepartcontroloptions) | 对应控制的配置项。 |
| <code>patch?</code> | [<code>VehiclePartCollectionPatch</code>](class-index.md#vehiclepartcollectionpatch) | 对应补丁的配置项。 |

### VehiclePartLocationDefinition

<!-- ccb-lua-class:VehiclePartLocationDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3419</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3419)

载具部件位置构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

### VehiclePartLocationDefinitionOptions

<!-- ccb-lua-class:VehiclePartLocationDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3412</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3412)

配置载具部件位置定义时传入的选项表。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name?</code> | <code>string</code> | 显示名称（或稳定名称）。 |
| <code>description?</code> | <code>string</code> | 可读说明文字。 |
| <code>z_order?</code> | <code>integer</code> | 楼层 Z顺序的数值。 |
| <code>list_order?</code> | <code>integer</code> | 列表顺序的数值。 |

### VehiclePlacementDefinition

<!-- ccb-lua-class:VehiclePlacementDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7098</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7098)

载具 placement构建器，可继续链式设置属性。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>any</code> | 唯一标识 ID。 |
| <code>location</code> | <code>any</code> | 对应位置的配置项。 |

### VehicleSpawnDefinition

<!-- ccb-lua-class:VehicleSpawnDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7102</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7102)

载具生成构建器，可继续链式设置属性。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>builtin</code> | <code>any</code> | 对应`builtin`的配置项。 |
| <code>id</code> | <code>any</code> | 唯一标识 ID。 |
| <code>vehicle</code> | <code>any</code> | 对应载具的配置项。 |

### VitaminDefinition

<!-- ccb-lua-class:VitaminDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6209</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6209)

维生素构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (5):**

<!-- ccb-lua-function:VitaminDefinition.decays_into -->
#### `VitaminDefinition:decays_into(vitamin_id, rate)` {#vitamindefinition-decays_into}

设置decays 转为属性，并返回构建器本身以便链式调用。

- **参数**
    - `vitamin_id`（<code>string</code>）— 维生素 ID。
    - `rate`（<code>integer</code>）— 倍率的数值。
- **返回值**
    - 返回 [<code>VitaminDefinition</code>](#vitamindefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:VitaminDefinition.deficiency_range -->
#### `VitaminDefinition:deficiency_range(start, finish)` {#vitamindefinition-deficiency_range}

设置deficiency 范围属性，并返回构建器本身以便链式调用。

- **参数**
    - `start`（<code>integer</code>）— 开始的数值。
    - `finish`（<code>integer</code>）— 完成的数值。
- **返回值**
    - 返回 [<code>VitaminDefinition</code>](#vitamindefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:VitaminDefinition.excess_range -->
#### `VitaminDefinition:excess_range(start, finish)` {#vitamindefinition-excess_range}

设置excess 范围属性，并返回构建器本身以便链式调用。

- **参数**
    - `start`（<code>integer</code>）— 开始的数值。
    - `finish`（<code>integer</code>）— 完成的数值。
- **返回值**
    - 返回 [<code>VitaminDefinition</code>](#vitamindefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:VitaminDefinition.flag -->
#### `VitaminDefinition:flag(flag)` {#vitamindefinition-flag}

设置标记属性，并返回构建器本身以便链式调用。

- **参数**
    - `flag`（<code>string</code>）— 标志名。
- **返回值**
    - 返回 [<code>VitaminDefinition</code>](#vitamindefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:VitaminDefinition.weight_micrograms -->
#### `VitaminDefinition:weight_micrograms(micrograms)` {#vitamindefinition-weight_micrograms}

设置重量 micrograms属性，并返回构建器本身以便链式调用。

- **参数**
    - `micrograms`（<code>integer</code>）— `micrograms`的数值。
- **返回值**
    - 返回 [<code>VitaminDefinition</code>](#vitamindefinition) 构建器，可继续链式设置属性。

### VitaminDefinitionOptions

<!-- ccb-lua-class:VitaminDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6199</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6199)

配置维生素定义时传入的选项表。

**字段 (8):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | 显示名称（或稳定名称）。 |
| <code>kind?</code> | <code>&#x27;vitamin&#x27;&#124;&#x27;toxin&#x27;&#124;&#x27;drug&#x27;&#124;&#x27;counter&#x27;</code> | 对应类型的配置项。 |
| <code>deficiency?</code> | <code>string</code> | `deficiency`的名称或 ID。 |
| <code>excess?</code> | <code>string</code> | `excess`的名称或 ID。 |
| <code>minimum?</code> | <code>integer</code> | 最小的数值。 |
| <code>maximum?</code> | <code>integer</code> | 最大的数值。 |
| <code>rate_turns?</code> | <code>integer</code> | 倍率回合数（数值）。 |

### WeakpointDefinitionOptions

<!-- ccb-lua-class:WeakpointDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2678</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2678)

配置弱点定义时传入的选项表。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | 显示名称（或稳定名称）。 |
| <code>coverage?</code> | <code>number</code> | 覆盖率的数值。 |
| <code>good?</code> | <code>boolean</code> | 是否开启`good`。 |
| <code>head?</code> | <code>boolean</code> | 是否开启`head`。 |

### WeakpointSetDefinition

<!-- ccb-lua-class:WeakpointSetDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2700</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2700)

弱点设置构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (6):**

<!-- ccb-lua-function:WeakpointSetDefinition.armor_multiplier -->
#### `WeakpointSetDefinition:armor_multiplier(weakpoint_id, damage_type, value)` {#weakpointsetdefinition-armor_multiplier}

设置护甲倍率属性，并返回构建器本身以便链式调用。

- **参数**
    - `weakpoint_id`（<code>string</code>）— 弱点 ID。
    - `damage_type`（<code>string</code>）— 伤害类型的名称或 ID。
    - `value`（<code>number</code>）— 要写入的值。
- **返回值**
    - 返回 [<code>WeakpointSetDefinition</code>](#weakpointsetdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:WeakpointSetDefinition.armor_penalty -->
#### `WeakpointSetDefinition:armor_penalty(weakpoint_id, damage_type, value)` {#weakpointsetdefinition-armor_penalty}

设置护甲惩罚属性，并返回构建器本身以便链式调用。

- **参数**
    - `weakpoint_id`（<code>string</code>）— 弱点 ID。
    - `damage_type`（<code>string</code>）— 伤害类型的名称或 ID。
    - `value`（<code>number</code>）— 要写入的值。
- **返回值**
    - 返回 [<code>WeakpointSetDefinition</code>](#weakpointsetdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:WeakpointSetDefinition.critical_multiplier -->
#### `WeakpointSetDefinition:critical_multiplier(weakpoint_id, damage_type, value)` {#weakpointsetdefinition-critical_multiplier}

设置critical 倍率属性，并返回构建器本身以便链式调用。

- **参数**
    - `weakpoint_id`（<code>string</code>）— 弱点 ID。
    - `damage_type`（<code>string</code>）— 伤害类型的名称或 ID。
    - `value`（<code>number</code>）— 要写入的值。
- **返回值**
    - 返回 [<code>WeakpointSetDefinition</code>](#weakpointsetdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:WeakpointSetDefinition.damage_multiplier -->
#### `WeakpointSetDefinition:damage_multiplier(weakpoint_id, damage_type, value)` {#weakpointsetdefinition-damage_multiplier}

设置伤害倍率属性，并返回构建器本身以便链式调用。

- **参数**
    - `weakpoint_id`（<code>string</code>）— 弱点 ID。
    - `damage_type`（<code>string</code>）— 伤害类型的名称或 ID。
    - `value`（<code>number</code>）— 要写入的值。
- **返回值**
    - 返回 [<code>WeakpointSetDefinition</code>](#weakpointsetdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:WeakpointSetDefinition.effect -->
#### `WeakpointSetDefinition:effect(weakpoint_id, options)` {#weakpointsetdefinition-effect}

设置状态效果属性，并返回构建器本身以便链式调用。

- **参数**
    - `weakpoint_id`（<code>string</code>）— 弱点 ID。
    - `options`（[<code>WeakpointEffectOptions</code>](class-index.md#weakpointeffectoptions)）— 配置选项表。
- **返回值**
    - 返回 [<code>WeakpointSetDefinition</code>](#weakpointsetdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:WeakpointSetDefinition.weakpoint -->
#### `WeakpointSetDefinition:weakpoint(options)` {#weakpointsetdefinition-weakpoint}

设置弱点属性，并返回构建器本身以便链式调用。

- **参数**
    - `options`（[<code>WeakpointDefinitionOptions</code>](#weakpointdefinitionoptions)）— 配置选项表。
- **返回值**
    - 返回 [<code>WeakpointSetDefinition</code>](#weakpointsetdefinition) 构建器，可继续链式设置属性。

### WeakpointSetDefinitionOptions

<!-- ccb-lua-class:WeakpointSetDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2697</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2697)

配置弱点设置定义时传入的选项表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

### WeaponCategoryDefinition

<!-- ccb-lua-class:WeaponCategoryDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6462</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6462)

武器分类构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (1):**

<!-- ccb-lua-function:WeaponCategoryDefinition.proficiency -->
#### `WeaponCategoryDefinition:proficiency(proficiency_id)` {#weaponcategorydefinition-proficiency}

设置专长属性，并返回构建器本身以便链式调用。

- **参数**
    - `proficiency_id`（<code>string</code>）— 专长 ID。
- **返回值**
    - 返回 [<code>WeaponCategoryDefinition</code>](#weaponcategorydefinition) 构建器，可继续链式设置属性。

### WeaponCategoryDefinitionOptions

<!-- ccb-lua-class:WeaponCategoryDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6458</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6458)

配置武器分类定义时传入的选项表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | 显示名称（或稳定名称）。 |

### WeatherGeneratorDefinition

<!-- ccb-lua-class:WeatherGeneratorDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4868</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4868)

天气生成器构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (4):**

<!-- ccb-lua-function:WeatherGeneratorDefinition.blacklisted_weather -->
#### `WeatherGeneratorDefinition:blacklisted_weather(weather_id)` {#weathergeneratordefinition-blacklisted_weather}

设置blacklisted 天气属性，并返回构建器本身以便链式调用。

- **参数**
    - `weather_id`（<code>string</code>）— 天气 ID。
- **返回值**
    - 返回 [<code>WeatherGeneratorDefinition</code>](#weathergeneratordefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:WeatherGeneratorDefinition.clear_blacklist -->
#### `WeatherGeneratorDefinition:clear_blacklist()` {#weathergeneratordefinition-clear_blacklist}

设置清除黑名单属性，并返回构建器本身以便链式调用。

- **参数**
    - 无需传参
- **返回值**
    - 返回 [<code>WeatherGeneratorDefinition</code>](#weathergeneratordefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:WeatherGeneratorDefinition.clear_whitelist -->
#### `WeatherGeneratorDefinition:clear_whitelist()` {#weathergeneratordefinition-clear_whitelist}

设置清除白名单属性，并返回构建器本身以便链式调用。

- **参数**
    - 无需传参
- **返回值**
    - 返回 [<code>WeatherGeneratorDefinition</code>](#weathergeneratordefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:WeatherGeneratorDefinition.whitelisted_weather -->
#### `WeatherGeneratorDefinition:whitelisted_weather(weather_id)` {#weathergeneratordefinition-whitelisted_weather}

设置whitelisted 天气属性，并返回构建器本身以便链式调用。

- **参数**
    - `weather_id`（<code>string</code>）— 天气 ID。
- **返回值**
    - 返回 [<code>WeatherGeneratorDefinition</code>](#weathergeneratordefinition) 构建器，可继续链式设置属性。

### WeatherGeneratorDefinitionOptions

<!-- ccb-lua-class:WeatherGeneratorDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4849</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4849)

配置天气生成器定义时传入的选项表。

**字段 (17):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>inherits?</code> | <code>string</code> | `inherits`的名称或 ID。 |
| <code>climate_station?</code> | <code>string</code> | 气候 station的名称或 ID。 |
| <code>base_temperature?</code> | <code>number</code> | 基础温度的数值。 |
| <code>base_humidity?</code> | <code>number</code> | 基础湿度的数值。 |
| <code>base_pressure?</code> | <code>number</code> | 基础压力的数值。 |
| <code>base_wind?</code> | <code>number</code> | 基础风力的数值。 |
| <code>base_wind_distrib_peaks?</code> | <code>integer</code> | 基础风力 distrib peaks的数值。 |
| <code>base_wind_season_variation?</code> | <code>integer</code> | 基础风力季节 variation的数值。 |
| <code>summer_temp_manual_mod?</code> | <code>integer</code> | summer 温度 manual Mod的数值。 |
| <code>spring_temp_manual_mod?</code> | <code>integer</code> | spring 温度 manual Mod的数值。 |
| <code>autumn_temp_manual_mod?</code> | <code>integer</code> | autumn 温度 manual Mod的数值。 |
| <code>winter_temp_manual_mod?</code> | <code>integer</code> | winter 温度 manual Mod的数值。 |
| <code>spring_humidity_manual_mod?</code> | <code>integer</code> | spring 湿度 manual Mod的数值。 |
| <code>summer_humidity_manual_mod?</code> | <code>integer</code> | summer 湿度 manual Mod的数值。 |
| <code>autumn_humidity_manual_mod?</code> | <code>integer</code> | autumn 湿度 manual Mod的数值。 |
| <code>winter_humidity_manual_mod?</code> | <code>integer</code> | winter 湿度 manual Mod的数值。 |

### WeatherTypeDefinition

<!-- ccb-lua-class:WeatherTypeDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4003</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4003)

天气类型构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (7):**

<!-- ccb-lua-function:WeatherTypeDefinition.animation -->
#### `WeatherTypeDefinition:animation(options)` {#weathertypedefinition-animation}

设置`animation`属性，并返回构建器本身以便链式调用。

- **参数**
    - `options`（[<code>WeatherAnimationOptions</code>](class-index.md#weatheranimationoptions)）— 配置选项表。
- **返回值**
    - 返回 [<code>WeatherTypeDefinition</code>](#weathertypedefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:WeatherTypeDefinition.condition -->
#### `WeatherTypeDefinition:condition(handler_id)` {#weathertypedefinition-condition}

设置条件属性，并返回构建器本身以便链式调用。

- **参数**
    - `handler_id`（<code>string</code>）— 通过 `ccb.runtime.handler` 注册的回调名。
- **返回值**
    - 返回 [<code>WeatherTypeDefinition</code>](#weathertypedefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:WeatherTypeDefinition.debug_actions -->
#### `WeatherTypeDefinition:debug_actions(options)` {#weathertypedefinition-debug_actions}

设置调试动作属性，并返回构建器本身以便链式调用。

- **参数**
    - `options`（[<code>WeatherDebugActionsOptions</code>](class-index.md#weatherdebugactionsoptions)）— 配置选项表。
- **返回值**
    - 返回 [<code>WeatherTypeDefinition</code>](#weathertypedefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:WeatherTypeDefinition.duration -->
#### `WeatherTypeDefinition:duration(minimum_turns, maximum_turns)` {#weathertypedefinition-duration}

设置时长属性，并返回构建器本身以便链式调用。

- **参数**
    - `minimum_turns`（<code>integer</code>）— 最小回合数（数值）。
    - `maximum_turns`（<code>integer</code>）— 最大回合数（数值）。
- **返回值**
    - 返回 [<code>WeatherTypeDefinition</code>](#weathertypedefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:WeatherTypeDefinition.passive_effect -->
#### `WeatherTypeDefinition:passive_effect(options)` {#weathertypedefinition-passive_effect}

设置passive 状态效果属性，并返回构建器本身以便链式调用。

- **参数**
    - `options`（[<code>WeatherPassiveEffectOptions</code>](class-index.md#weatherpassiveeffectoptions)）— 配置选项表。
- **返回值**
    - 返回 [<code>WeatherTypeDefinition</code>](#weathertypedefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:WeatherTypeDefinition.requires -->
#### `WeatherTypeDefinition:requires(weather_id)` {#weathertypedefinition-requires}

设置需要属性，并返回构建器本身以便链式调用。

- **参数**
    - `weather_id`（<code>string</code>）— 天气 ID。
- **返回值**
    - 返回 [<code>WeatherTypeDefinition</code>](#weathertypedefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:WeatherTypeDefinition.tint -->
#### `WeatherTypeDefinition:tint(options)` {#weathertypedefinition-tint}

设置`tint`属性，并返回构建器本身以便链式调用。

- **参数**
    - `options`（[<code>WeatherTintOptions</code>](class-index.md#weathertintoptions)）— 配置选项表。
- **返回值**
    - 返回 [<code>WeatherTypeDefinition</code>](#weathertypedefinition) 构建器，可继续链式设置属性。

### WeatherTypeDefinitionOptions

<!-- ccb-lua-class:WeatherTypeDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3927</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3927)

配置天气类型定义时传入的选项表。

**字段 (19):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name</code> | <code>string&#124;LocalizedText</code> | 显示名称（或稳定名称）。 |
| <code>color?</code> | <code>string</code> | 显示颜色名。 |
| <code>map_color?</code> | <code>string</code> | 地图颜色的名称或 ID。 |
| <code>symbol?</code> | <code>string</code> | 在地图或列表中显示的单个字符符号（物品未填时默认 `?`）。 |
| <code>sun_symbol?</code> | <code>string</code> | sun 符号的名称或 ID。 |
| <code>ranged_penalty?</code> | <code>integer</code> | ranged 惩罚的数值。 |
| <code>sight_penalty?</code> | <code>number</code> | 视线惩罚的数值。 |
| <code>light_modifier?</code> | <code>integer</code> | 光照修正值（数值）。 |
| <code>temperature_delta_kelvin?</code> | <code>number</code> | 温度变化量 kelvin的数值。 |
| <code>light_multiplier?</code> | <code>number</code> | 光照倍率的数值。 |
| <code>sun_multiplier?</code> | <code>number</code> | sun 倍率的数值。 |
| <code>sound_attenuation?</code> | <code>integer</code> | 音效 attenuation的数值。 |
| <code>dangerous?</code> | <code>boolean</code> | 是否开启危险。 |
| <code>precipitation?</code> | <code>&#x27;none&#x27;&#124;&#x27;very_light&#x27;&#124;&#x27;light&#x27;&#124;&#x27;heavy&#x27;</code> | 对应`precipitation`的配置项。 |
| <code>rains?</code> | <code>boolean</code> | 是否开启`rains`。 |
| <code>tiles_animation?</code> | <code>string</code> | 方格 animation的名称或 ID。 |
| <code>sound_category?</code> | <code>&#x27;silent&#x27;&#124;&#x27;drizzle&#x27;&#124;&#x27;rainy&#x27;&#124;&#x27;rainstorm&#x27;&#124;&#x27;thunder&#x27;&#124;&#x27;flurries&#x27;&#124;&#x27;snowstorm&#x27;&#124;&#x27;snow&#x27;&#124;&#x27;portal_storm&#x27;&#124;&#x27;clear&#x27;&#124;&#x27;sunny&#x27;&#124;&#x27;cloudy&#x27;</code> | 对应音效分类的配置项。 |
| <code>priority?</code> | <code>integer</code> | 优先级的数值。 |

### WidgetClauseDefinitionOptions

<!-- ccb-lua-class:WidgetClauseDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7107</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7107)

配置界面组件 clause 定义时传入的选项表。

**字段 (10):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id?</code> | <code>string</code> | 唯一标识 ID。 |
| <code>text?</code> | <code>string&#124;LocalizedText</code> | 文本（支持多语言翻译）。 |
| <code>symbol?</code> | <code>string</code> | 在地图或列表中显示的单个字符符号（物品未填时默认 `?`）。 |
| <code>sym?</code> | <code>string</code> | `sym`的名称或 ID。 |
| <code>color?</code> | <code>string</code> | 显示颜色名。 |
| <code>value?</code> | <code>integer</code> | 操作成功时返回的具体结果数据。 |
| <code>condition?</code> | <code>string</code> | 条件的名称或 ID。 |
| <code>condition_handler?</code> | <code>string</code> | 条件回调的名称或 ID。 |
| <code>parse_tags?</code> | <code>boolean</code> | 是否开启`parse_tags`。 |
| <code>widgets?</code> | <code>string[]</code> | `widgets`列表。 |

### WidgetDefinition

<!-- ccb-lua-class:WidgetDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7127</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7127)

界面组件构建器，可继续链式设置属性。

**字段 (9):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>bodypart</code> | <code>any</code> | 对应身体部位的配置项。 |
| <code>break_at</code> | <code>any</code> | 对应break 位置的配置项。 |
| <code>child</code> | <code>any</code> | 对应`child`的配置项。 |
| <code>clause</code> | <code>fun(self:WidgetDefinition, options:WidgetClauseDefinitionOptions):WidgetDefinition</code> | `clause`回调函数。 |
| <code>color</code> | <code>any</code> | 显示颜色名。 |
| <code>custom_value</code> | <code>any</code> | 对应自定义值的配置项。 |
| <code>default_clause</code> | <code>fun(self:WidgetDefinition, options:WidgetClauseDefinitionOptions):WidgetDefinition</code> | 默认 clause回调函数。 |
| <code>flag</code> | <code>any</code> | 对应标记的配置项。 |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

### WidgetDefinitionOptions

<!-- ccb-lua-class:WidgetDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7119</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7119)

配置界面组件定义时传入的选项表。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>label?</code> | <code>string&#124;LocalizedText</code> | 界面上显示的按钮或选项文字。 |
| <code>clauses?</code> | <code>WidgetClauseDefinitionOptions[]</code> | `clauses`列表。 |
| <code>default_clause?</code> | [<code>WidgetClauseDefinitionOptions</code>](#widgetclausedefinitionoptions) | 对应默认 clause的配置项。 |
| <code>description?</code> | <code>string</code> | 可读说明文字。 |
| <code>[string]</code> | <code>any</code> | 允许附带的其他扩展键值。 |

### WoundDefinition

<!-- ccb-lua-class:WoundDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2908</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2908)

伤口构建器，可继续链式设置属性。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name</code> | <code>fun(self:WoundDefinition, text:string&#124;LocalizedText):WoundDefinition</code> | 显示名称（或稳定名称）。 |
| <code>plural_name</code> | <code>fun(self:WoundDefinition, text:string):WoundDefinition</code> | plural 名称回调函数。 |
| <code>description</code> | <code>fun(self:WoundDefinition, text:string&#124;LocalizedText):WoundDefinition</code> | 可读说明文字。 |

**函数与方法 (5):**

<!-- ccb-lua-function:WoundDefinition.damage_type -->
#### `WoundDefinition:damage_type(id)` {#wounddefinition-damage_type}

设置伤害类型属性，并返回构建器本身以便链式调用。

- **参数**
    - `id`（<code>string</code>）— 唯一 ID。
- **返回值**
    - 返回 [<code>WoundDefinition</code>](#wounddefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:WoundDefinition.forbid_body_part_type -->
#### `WoundDefinition:forbid_body_part_type(kind)` {#wounddefinition-forbid_body_part_type}

设置forbid 身体部件类型属性，并返回构建器本身以便链式调用。

- **参数**
    - `kind`（<code>&#x27;head&#x27;|&#x27;torso&#x27;|&#x27;sensor&#x27;|&#x27;mouth&#x27;|&#x27;arm&#x27;|&#x27;hand&#x27;|&#x27;leg&#x27;|&#x27;foot&#x27;|&#x27;wing&#x27;|&#x27;tail&#x27;|&#x27;other&#x27;</code>）— 指定类型。
- **返回值**
    - 返回 [<code>WoundDefinition</code>](#wounddefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:WoundDefinition.limb_score -->
#### `WoundDefinition:limb_score(id, penalty)` {#wounddefinition-limb_score}

设置limb 得分属性，并返回构建器本身以便链式调用。

- **参数**
    - `id`（<code>string</code>）— 唯一 ID。
    - `penalty`（<code>number</code>）— 惩罚的数值。
- **返回值**
    - 返回 [<code>WoundDefinition</code>](#wounddefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:WoundDefinition.progression -->
#### `WoundDefinition:progression(id, chance)` {#wounddefinition-progression}

设置进度属性，并返回构建器本身以便链式调用。

- **参数**
    - `id`（<code>string</code>）— 唯一 ID。
    - `chance`（<code>integer</code>）— 概率的数值。
- **返回值**
    - 返回 [<code>WoundDefinition</code>](#wounddefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:WoundDefinition.require_body_part_type -->
#### `WoundDefinition:require_body_part_type(kind)` {#wounddefinition-require_body_part_type}

设置要求身体部件类型属性，并返回构建器本身以便链式调用。

- **参数**
    - `kind`（<code>&#x27;head&#x27;|&#x27;torso&#x27;|&#x27;sensor&#x27;|&#x27;mouth&#x27;|&#x27;arm&#x27;|&#x27;hand&#x27;|&#x27;leg&#x27;|&#x27;foot&#x27;|&#x27;wing&#x27;|&#x27;tail&#x27;|&#x27;other&#x27;</code>）— 指定类型。
- **返回值**
    - 返回 [<code>WoundDefinition</code>](#wounddefinition) 构建器，可继续链式设置属性。

### WoundDefinitionOptions

<!-- ccb-lua-class:WoundDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2892</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2892)

配置伤口定义时传入的选项表。

**字段 (14):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | 显示名称（或稳定名称）。 |
| <code>plural_name?</code> | <code>string</code> | plural 名称。 |
| <code>description</code> | <code>string&#124;LocalizedText</code> | 可读说明文字。 |
| <code>pain_min?</code> | <code>integer</code> | 疼痛最小的数值。 |
| <code>pain_max?</code> | <code>integer</code> | 疼痛最大的数值。 |
| <code>healing_min_turns?</code> | <code>integer</code> | 治疗最小回合数（数值）。 |
| <code>healing_max_turns?</code> | <code>integer</code> | 治疗最大回合数（数值）。 |
| <code>damage_min?</code> | <code>integer</code> | 伤害最小的数值。 |
| <code>damage_max?</code> | <code>integer</code> | 伤害最大的数值。 |
| <code>weight?</code> | <code>integer</code> | 重量。 |
| <code>per_part_limit?</code> | <code>integer</code> | per 部件上限（数值）。 |
| <code>required_body_part_flag?</code> | <code>string</code> | 必填身体部件标记的名称或 ID。 |
| <code>forbidden_body_part_flag?</code> | <code>string</code> | 禁止的身体部件标记的名称或 ID。 |

### WoundFixDefinition

<!-- ccb-lua-class:WoundFixDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3070</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3070)

伤口 fix构建器，可继续链式设置属性。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name</code> | <code>fun(self:WoundFixDefinition, text:string&#124;LocalizedText):WoundFixDefinition</code> | 显示名称（或稳定名称）。 |
| <code>description</code> | <code>fun(self:WoundFixDefinition, text:string&#124;LocalizedText):WoundFixDefinition</code> | 可读说明文字。 |
| <code>success_message</code> | <code>fun(self:WoundFixDefinition, text:string&#124;LocalizedText):WoundFixDefinition</code> | 成功消息回调函数。 |

**函数与方法 (5):**

<!-- ccb-lua-function:WoundFixDefinition.adds -->
#### `WoundFixDefinition:adds(id)` {#woundfixdefinition-adds}

设置`adds`属性，并返回构建器本身以便链式调用。

- **参数**
    - `id`（<code>string</code>）— 唯一 ID。
- **返回值**
    - 返回 [<code>WoundFixDefinition</code>](#woundfixdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:WoundFixDefinition.proficiency -->
#### `WoundFixDefinition:proficiency(id, multiplier, mandatory)` {#woundfixdefinition-proficiency}

设置专长属性，并返回构建器本身以便链式调用。

- **参数**
    - `id`（<code>string</code>）— 唯一 ID。
    - `multiplier`（<code>number</code>）— 倍率的数值。
    - `mandatory`（<code>boolean</code>）— 是否开启`mandatory`。
- **返回值**
    - 返回 [<code>WoundFixDefinition</code>](#woundfixdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:WoundFixDefinition.removes -->
#### `WoundFixDefinition:removes(id)` {#woundfixdefinition-removes}

设置`removes`属性，并返回构建器本身以便链式调用。

- **参数**
    - `id`（<code>string</code>）— 唯一 ID。
- **返回值**
    - 返回 [<code>WoundFixDefinition</code>](#woundfixdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:WoundFixDefinition.requires -->
#### `WoundFixDefinition:requires(id, count)` {#woundfixdefinition-requires}

设置需要属性，并返回构建器本身以便链式调用。

- **参数**
    - `id`（<code>string</code>）— 唯一 ID。
    - `count`（<code>integer</code>）— 用于决定单复数或循环次数。
- **返回值**
    - 返回 [<code>WoundFixDefinition</code>](#woundfixdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:WoundFixDefinition.skill -->
#### `WoundFixDefinition:skill(id, level)` {#woundfixdefinition-skill}

设置技能属性，并返回构建器本身以便链式调用。

- **参数**
    - `id`（<code>string</code>）— 唯一 ID。
    - `level`（<code>integer</code>）— 等级的数值。
- **返回值**
    - 返回 [<code>WoundFixDefinition</code>](#woundfixdefinition) 构建器，可继续链式设置属性。

### WoundFixDefinitionOptions

<!-- ccb-lua-class:WoundFixDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3062</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3062)

配置伤口 fix 定义时传入的选项表。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | 显示名称（或稳定名称）。 |
| <code>description</code> | <code>string&#124;LocalizedText</code> | 可读说明文字。 |
| <code>success_message?</code> | <code>string&#124;LocalizedText</code> | 成功消息（支持多语言翻译）。 |
| <code>duration_turns?</code> | <code>integer</code> | 时长回合数（数值）。 |
| <code>health_delta?</code> | <code>integer</code> | 健康变化量（数值）。 |

### ZoneToken

<!-- ccb-lua-class:ZoneToken -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15730</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15730)

区域令牌相关数据结构。

**字段 (12):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>faction</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 派系的游戏 ID。 |
| <code>type</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 类型的游戏 ID。 |
| <code>name</code> | <code>string</code> | 显示名称（或稳定名称）。 |
| <code>start</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | 开始的地图坐标。 |
| <code>end</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | 结束的地图坐标。 |
| <code>relative_start?</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | relative 开始的地图坐标。 |
| <code>relative_end?</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | relative 结束的地图坐标。 |
| <code>vehicle</code> | <code>boolean</code> | 是否开启载具。 |
| <code>personal</code> | <code>boolean</code> | 是否开启`personal`。 |
| <code>kind</code> | <code>&#x27;global&#x27;&#124;&#x27;personal&#x27;&#124;&#x27;vehicle&#x27;</code> | 对应类型的配置项。 |
| <code>is_valid</code> | <code>fun(self: ZoneToken): boolean</code> | 是否是否有效回调函数。 |
| <code>status</code> | <code>fun(self: ZoneToken): CcbResult</code> | 状态回调函数。 |

### ZoneTypeDefinition

<!-- ccb-lua-class:ZoneTypeDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4065</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4065)

区域类型构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

### ZoneTypeDefinitionOptions

<!-- ccb-lua-class:ZoneTypeDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4057</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4057)

配置区域类型定义时传入的选项表。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name</code> | <code>string&#124;LocalizedText</code> | 显示名称（或稳定名称）。 |
| <code>description?</code> | <code>string&#124;LocalizedText</code> | 可读说明文字。 |
| <code>display_field</code> | <code>string</code> | 显示场的名称或 ID。 |
| <code>can_be_personal?</code> | <code>boolean</code> | 控制是否能 be personal。 |
| <code>hidden?</code> | <code>boolean</code> | 是否开启`hidden`。 |
