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

[Mod API 首页](../index.md) · [常用写法速查](../cheatsheet.md) · [游戏事件列表](../hooks-reference.md) · [全部类与函数索引](class-index.md) · 配套教程: [普通物品、工具与批量配置](../../../../mods/content-data-lua.md) · [武器、枪械与弹药弹匣](../../../../mods/weapons-guns-and-ammo.md) · [修改原版与多语言](../../../../mods/editing-vanilla-and-i18n.md)

<!-- ccb-lua-api-v1-summary: total_classes=1494 total_functions=2098 volume_classes=340 volume_functions=1010 -->

## 本页包含的子模块

| 分组 | 方法数 | 什么时候用 | 常用例子 |
| --- | --- | --- | --- |
| 链式内容构建器（`main.lua`） | 159 | 在 `main.lua` 里用链式写法新建物品、配方、怪物等 | <code>Achievement</code>, <code>ActivityType</code>, <code>AddictionType</code>, <code>AmmoEffect</code>, <code>AmmunitionType</code> |
| `define_*` 静态定义（`.data.lua`） | 70 | 在 `*.data.lua` 静态配置文件里直接定义游戏内容 | <code>define_achievement</code>, <code>define_addiction_type</code>, <code>define_ammunition_type</code>, <code>define_ascii_art</code>, <code>define_camp_migration</code> |
| `edit_*` 修改已有内容 | 121 | 只改你想动的字段，不影响其他内容 | <code>edit_activity_type</code>, <code>edit_addiction_type</code>, <code>edit_ammo_effect</code>, <code>edit_ammunition_type</code>, <code>edit_anatomy</code> |
| `upsert_*` 有则改、无则加 | 10 | 已有同名 ID 就更新，没有就新建一份 | <code>upsert_ammunition_type</code>, <code>upsert_construction_group</code>, <code>upsert_effect_type</code>, <code>upsert_emission</code>, <code>upsert_enchantment</code> |
| 文字翻译与辅助函数 | 22 | 支持多语言翻译的文字、地图补丁与通用注册函数 | <code>add</code>, <code>add_nested_mapgen</code>, <code>add_update_mapgen</code>, <code>append_speech_pool</code>, <code>bind_monster_death</code> |

## 模块与函数详解

### 内容构建总入口 · `ccb.content` {#ccbplatformcontent}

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
-- 创建物品构建器，使用 content.text 标记可翻译名称
local charm = ccb.content.Item {
    id = "my_charm",
    name = ccb.content.text("purification tag"),
    symbol = "*",
}
-- 重量单位为克（50 克），最后调用 content.add 提交到当前 Mod 事务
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
-- define_* 会直接把静态配置表登记进内容库，适合批量写在 .data.lua 中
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
-- 打开原版净水（water_clean），仅把价格改为 250 美分（2.50 美元），其余属性保留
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
-- 若 my_group 已由前置 Mod 定义则原地更新，否则自动新建该建造分组
local cg = ccb.content.upsert_construction_group("my_group")
cg:name(ccb.content.text("Purifier Assembly"))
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

注册一个嵌套局部地图生成器（nested mapgen）变体，在内容加载阶段通过 Lua `build` 回调在 `MapgenPatch` 画布上填充地形、家具与刷怪布局。若目标 `id` 已存在，则会向该嵌套地图池中追加一个新的加权候选变体，而非覆盖原有变体。

- **参数**
    - `options`（[<code>NestedMapgenOptions</code>](class-index.md#nestedmapgenoptions)）— `NestedMapgenOptions` 配置表：必填 `id`（非空且不为 `"null"` 的嵌套 mapgen ID）、`size`（正方形区域边长，单位为地图格，取值范围 `1..24`）和 `build`（接收 `MapgenPatch` 布局对象的构建函数）；可选 `weight`（正整数变体抽取权重，省略时默认为 `1000`）。
- **返回值**
    - 无返回值；将嵌套地图生成器变体登记到当前世界内容加载事务中。

<!-- ccb-lua-function:CcbPlatformContent.add_update_mapgen -->
#### `ccb.content.add_update_mapgen(options)` {#ccbplatformcontent-add_update_mapgen}

注册一个地图增量更新生成器（update mapgen），用于任务、营地建设或事件对单个大地图格（1×1 OMT）应用地图改动。若指定的 `id` 已存在，新的更新步骤会按注册顺序追加到该 ID 下依次生效。

- **参数**
    - `options`（[<code>UpdateMapgenOptions</code>](class-index.md#updatemapgenoptions)）— `UpdateMapgenOptions` 配置表：仅接受必填项 `id`（非空且不为 `"null"` 的 update mapgen ID）和 `build`（在内容加载阶段接收 `MapgenPatch` 布局对象并填充单格大地图改动的 Lua 函数）。
- **返回值**
    - 无返回值；将增量地图更新定义登记到当前世界内容加载事务中。

<!-- ccb-lua-function:CcbPlatformContent.append_speech_pool -->
#### `ccb.content.append_speech_pool(definition)` {#ccbplatformcontent-append_speech_pool}

按当前 Mod 的加载顺序，将 `SpeechPoolDefinition` 构建器中的台词与音效条目追加到已有的语音池中。重复出现的台词文本不会被去重，而是作为独立条目保留，从而等效提高其被随机抽中的概率。

- **参数**
    - `definition`（[<code>SpeechPoolDefinition</code>](#speechpooldefinition)）— 由当前 Mod 通过 `ccb.content.SpeechPool(...)` 创建、且尚未提交过的 `SpeechPoolDefinition` 构建器句柄。
- **返回值**
    - 无返回值；将语音池追加操作提交到当前表现层内容事务中。

<!-- ccb-lua-function:CcbPlatformContent.bind_monster_death -->
#### `ccb.content.bind_monster_death(monster_id, handler_id)` {#ccbplatformcontent-bind_monster_death}

在不重定义原版怪物属性、攻击方式或尸体规则的前提下，为已有怪物类型绑定一个 Lua 死亡回调。注意在同一内容事务内，每种怪物 ID 最多只能绑定一次死亡回调，重复绑定会抛出运行时错误。

- **参数**
    - `monster_id`（<code>string</code>）— 目标怪物类型 ID（字符串），可以是原版已加载的怪物 ID，也可以是当前 Mod 在同一事务中暂存定义的怪物 ID。
    - `handler_id`（<code>string</code>）— 通过 `ccb.runtime.handler` 注册的命名回调函数 ID；怪物死亡时会收到 `CcbMonsterDefinitionDeathPayload` 表（包含 `monster_type_id`、`monster`、`killer`、`position`、`killer_position` 以及读取遗留数值变量的 `get_number(key)` 闭包）。
- **返回值**
    - 无返回值；在当前生物内容事务中登记该怪物的死亡回调绑定。

<!-- ccb-lua-function:CcbPlatformContent.edit -->
#### `ccb.content.edit(definition)` {#ccbplatformcontent-edit}

将当前 Mod 先前通过 `edit_*` 系列方法克隆并修改过的定义句柄重新写回本 Mod 的暂存事务中，就地替换本 Mod 早前在同一事务里暂存的同 ID 定义。不能用于直接修改原版或其他 Mod 注册的内容（修改他方定义请使用 `replace`、`upsert` 或专用的 `patch_*`/`extend_*` 接口）。

- **参数**
    - `definition`（<code>PlatformContentDefinition</code>）— 当前 Mod 通过 `edit_item`、`edit_recipe` 等克隆方法获取、尚未提交的 `PlatformContentDefinition` 定义构建器句柄，其 `id` 必须已在本 Mod 当前事务中暂存过。
- **返回值**
    - 无返回值；更新当前 Mod 事务中已暂存的同 ID 定义记录。

<!-- ccb-lua-function:CcbPlatformContent.extend_item_group -->
#### `ccb.content.extend_item_group(definition)` {#ccbplatformcontent-extend_item_group}

向一个已存在的同类型物品组（`collection` 或 `distribution`）追加掉落条目，同时完整保留先前的既有条目。目标物品组必须已在原版、前置 Mod 或当前事务前序步骤中存在；若事务校验失败，追加内容会随事务一并原子回滚。

- **参数**
    - `definition`（[<code>ItemGroupDefinition</code>](#itemgroupdefinition)）— 由当前 Mod 创建的 `ItemGroupDefinition` 构建器句柄，其 `id` 指向要扩展的既有物品组，内部仅承载本次新增的物品、子组或条目补丁。
- **返回值**
    - 无返回值；在当前物品内容事务中登记物品组增量扩展。

<!-- ccb-lua-function:CcbPlatformContent.extend_monster_group -->
#### `ccb.content.extend_monster_group(definition)` {#ccbplatformcontent-extend_monster_group}

在当前 Mod 的加载顺位上，向一个已存在的怪物刷新组（`MonsterGroup`）追加怪物或子组刷新条目。若传入的构建器显式设置了新的默认怪物（default monster），则会替换该怪物组原有的默认怪物；目标怪物组不存在时会在校验阶段报错。

- **参数**
    - `definition`（[<code>MonsterGroupDefinition</code>](#monstergroupdefinition)）— 由当前 Mod 通过 `ccb.content.MonsterGroup(...)` 创建的 `MonsterGroupDefinition` 构建器句柄，其 `id` 必须对应一个已存在的怪物组。
- **返回值**
    - 无返回值；在当前内容事务中登记怪物组条目追加。

<!-- ccb-lua-function:CcbPlatformContent.extend_overmap_special_flags -->
#### `ccb.content.extend_overmap_special_flags(id, flags)` {#ccbplatformcontent-extend_overmap_special_flags}

在内容引导阶段，为原版已有或当前 Mod 已暂存的大地图特殊地点（`OvermapSpecial` / `CityBuilding`）追加一组标志（flags）。多次对同一 `id` 追加时，新增标志会自动合并去重。

- **参数**
    - `id`（<code>string</code>）— 已存在或同一事务中暂存的大地图特殊地点 ID（非空字符串）。
    - `flags`（<code>string[]</code>）— 非空的紧凑字符串数组（1 起始），列出要追加到该特殊地点上的原生大地图特殊地点标志 ID（元素不可为空字符串）。
- **返回值**
    - 无返回值；在当前世界内容事务中登记大地图特殊地点的附加标志。

<!-- ccb-lua-function:CcbPlatformContent.extend_sidebar -->
#### `ccb.content.extend_sidebar(id, children)` {#ccbplatformcontent-extend_sidebar}

在当前 Mod 的加载顺位上，向指定的侧边栏界面布局追加一组子控件（widget）ID，用于在不重定义整套原版侧边栏的情况下插入自定义状态栏条目。

- **参数**
    - `id`（<code>string</code>）— 目标侧边栏根控件或分组控件的 `widget` ID（字符串）。
    - `children`（<code>string[]</code>）— 非空紧凑字符串数组（`1..4096` 个元素），按期望的显示顺序给出要追加的子 `Widget` ID。
- **返回值**
    - 无返回值；在当前角色与界面内容事务中登记侧边栏子控件扩展。

<!-- ccb-lua-function:CcbPlatformContent.gendered_line -->
#### `ccb.content.gendered_line(text, participants)` {#ccbplatformcontent-gendered_line}

在有序对话定义（`define_dialogue_topic`）中构造一条带参与者性别上下文的静态台词节点。引擎在对话实际显示时，会根据所列参与者的当前性别选择对应的 gettext 性别变体译文。

- **参数**
    - `text`（<code>string</code>）— 待在显示时按性别上下文进行本地化翻译的源语言台词文本字符串。
    - `participants`（<code>StaticDialogueParticipant[]</code>）— `StaticDialogueParticipant` 字符串组成的紧凑数组（最多 2 个元素），每个元素只能是 `'speaker'`（对应对话中的 `u`）或 `'interlocutor'`（对应对话中的 `npc`），用于向原生性别翻译系统指明参与决定语法性别的角色顺序。
- **返回值**
    - 返回形如 `{ gendered = text, participants = participants }` 的 `StaticDialogueGenderedLine` 表，可直接作为有序对话话题中的动态台词（`StaticDialogueLine`）使用。

<!-- ccb-lua-function:CcbPlatformContent.is_mod_active -->
#### `ccb.content.is_mod_active(mod_id)` {#ccbplatformcontent-is_mod_active}

查询指定稳定 ID 的 Mod 是否在当前世界的已选 Mod 列表中处于启用状态（包括纯 JSON 数据 Mod）。该函数在有序数据加载与入口脚本加载阶段均可使用；执行脚本热重载时，仍沿用当前已加载世界选定的 Mod 集合。

- **参数**
    - `mod_id`（<code>string</code>）— 要检测的 Mod 稳定标识符字符串（即 `modinfo.json` 中声明的 Mod `id`）。
- **返回值**
    - 返回布尔值：若该 Mod 在当前世界已启用则返回 `true`，否则返回 `false`。

<!-- ccb-lua-function:CcbPlatformContent.merge_requirement -->
#### `ccb.content.merge_requirement(definition, alternatives)` {#ccbplatformcontent-merge_requirement}

按当前 Mod 的加载顺序新建或合并修改一条可复用的合成需求集（`Requirement`）。主构建器 `definition` 中显式提供的原料（components）、工具（tools）或工具品质（qualities）组会替换原有同名需求中的对应大类，未提供的大类则保持原状；可选的第二个构建器 `alternatives` 用于按组位次向现有需求组中追加可互换的替代选项。

- **参数**
    - `definition`（[<code>RequirementDefinition</code>](#requirementdefinition)）— 当前 Mod 创建的 `RequirementDefinition` 主构建器句柄，必须带有目标需求集的 `id`，用于定义或整组替换原料、工具或品质列表。
    - `alternatives`（[<code>RequirementDefinition</code>](#requirementdefinition)，可选）— 可选的第二个独立 `RequirementDefinition` 构建器句柄（必须由同一 Mod 创建且不得设置 `id` 或 `name`），用于按组下标向既有需求各组追加备选条目；省略时不追加按位替代项。
- **返回值**
    - 无返回值；将合成需求集的新建或分层合并操作登记到当前物品内容事务中。

<!-- ccb-lua-function:CcbPlatformContent.patch_overmap_terrain -->
#### `ccb.content.patch_overmap_terrain(options)` {#ccbplatformcontent-patch_overmap_terrain}

在有序数据加载阶段，按当前 Mod 的原生数据加载位置对一个或多个大地图地形（overmap terrain）批量应用基于继承（`copy_from`）的属性补丁。仅在有序数据加载器（ordered data）上下文中可用。

- **参数**
    - `options`（[<code>OvermapTerrainPatchOptions</code>](class-index.md#overmapterrainpatchoptions)）— `OvermapTerrainPatchOptions` 配置表：必填 `ids`（按数组顺序依次打补丁的大地图地形 ID 列表）和 `copy_from`（作为继承基准的大地图地形 ID）；可选覆盖 `name`（字符串或 `LocalizedText`）、`symbol`、`color`、`see_cost`、`vision_levels` 及 `uniform_terrain`（注意省略 `uniform_terrain` 时会遵循原生大地图继承规则清空原有的统一填充地形）。
- **返回值**
    - 无返回值；在当前 Mod 的有序数据加载位置立即写入大地图地形补丁。

<!-- ccb-lua-function:CcbPlatformContent.patch_profession -->
#### `ccb.content.patch_profession(id, options)` {#ccbplatformcontent-patch_profession}

对已存在的开局职业（`Profession`）进行局部属性修补，无需完整重定义该职业的初始装备、技能或点数。常用于修正男女职业显示名称或移除特定职业标志。

- **参数**
    - `id`（<code>string</code>）— 要修补的既有职业 ID（字符串）。
    - `options`（[<code>ProfessionPatchOptions</code>](class-index.md#professionpatchoptions)）— `ProfessionPatchOptions` 补丁配置表：可选 `name_male`（男性角色显示名，字符串或单数 `LocalizedText`）、`name_female`（女性角色显示名，字符串或单数 `LocalizedText`）以及 `remove_flags`（要从该职业移除的标志字符串数组，最多 `4096` 项）；未提供的项保持原职业原有设置。
- **返回值**
    - 无返回值；将职业局部补丁登记到当前角色内容事务中。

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
  -- 分别指定单数和复数原文（注意：description 说明字段不接受复数文本）
  local name = ccb.content.plural_text("water filter", "water filters")
  ```

<!-- ccb-lua-function:CcbPlatformContent.replace -->
#### `ccb.content.replace(definition)` {#ccbplatformcontent-replace}

在当前 Mod 的加载位置用新定义完整替换一个已存在的同 ID 游戏内容定义。与 `add`（目标已存在时报错）和 `upsert`（不存在则新增、存在则替换）不同，`replace` 要求目标定义在原版或前置加载顺序中必须已经存在，否则校验失败；对于黑名单定义（`BlacklistDefinition`），仅场景黑名单（`kind == "scenario"`）支持通过 `replace` 替换先前的列表。

- **参数**
    - `definition`（<code>PlatformContentDefinition</code>）— 当前 Mod 创建且尚未提交的 `PlatformContentDefinition` 定义构建器句柄，其目标 `id` 必须对应一个已存在的同类型定义。
- **返回值**
    - 无返回值；在当前内容事务中登记对既有定义的显式覆写。

<!-- ccb-lua-function:CcbPlatformContent.retire_recipe -->
#### `ccb.content.retire_recipe(id, result)` {#ccbplatformcontent-retire_recipe}

按正常的 Mod 加载顺序将指定合成配方标记为废弃（`obsolete = true`），使其不再出现在合成菜单或自动学习列表中，但仍保留配方 ID 与产出物品 ID 的关联记录，以兼容旧存档与原生配方查找。

- **参数**
    - `id`（<code>string</code>）— 要废弃的稳定配方 ID（字符串）。
    - `result`（<code>string</code>）— 与该废弃配方关联的产出物品类型 ID（字符串）。
- **返回值**
    - 无返回值；在当前物品内容事务中登记一条废弃态配方覆写记录。

<!-- ccb-lua-function:CcbPlatformContent.set_martial_art_handler -->
#### `ccb.content.set_martial_art_handler(id, phase, handler_id)` {#ccbplatformcontent-set_martial_art_handler}

在有序数据文件中，为一个已加载的武术流派绑定指定生命周期阶段的 Lua 回调。当角色使用该武术触发对应阶段时，引擎会先结算该阶段的原生武术增益与效果，再触发当前 Mod 运行时中的命名处理函数。

- **参数**
    - `id`（<code>string</code>）— 已加载的武术流派稳定 ID（字符串，对应原生 `matype_id`）。
    - `phase`（<code>CcbMartialArtPhase</code>）— 武术触发阶段枚举 `CcbMartialArtPhase`，取值为 `'static'`、`'move'`、`'pause'`、`'hit'`、`'attack'`、`'dodge'`、`'block'`、`'gethit'`、`'miss'`、`'crit'` 或 `'kill'`。
    - `handler_id`（<code>string</code>）— 当前 Mod 通过 `ccb.runtime.handler` 注册的回调函数 ID；触发时会接收 `CcbMartialArtPhaseContext` 表（包含 `martial_art_id`、`phase` 和当前行动角色的 `character` 句柄）。
- **返回值**
    - 无返回值；立即在已加载的武术流派上挂载对应阶段的 Lua 回调。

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
  -- 第二个参数 context 用于区分英文同词不同义的场景
  local label = ccb.content.text("Cleanwater Charm", "item name")
  ```

<!-- ccb-lua-function:CcbPlatformContent.text_without_extraction -->
#### `ccb.content.text_without_extraction(singular, plural, context)` {#ccbplatformcontent-text_without_extraction}

创建一个在运行时仍走原生延迟本地化翻译、但不会被翻译提取工具扫描进 `.pot` 词条目录的 `LocalizedText` 对象。适用于复用主游戏已有译文键、动态对话标签占位符或无需交付译者翻译的内部调试文本。

- **参数**
    - `singular`（<code>string</code>）— 单数形式（或无单复数区分时）的源语言文本字符串。
    - `plural`（<code>string</code>，可选）— 可选的复数形式源语言文本字符串；省略时表示该文本仅为单数形式（注意许多只接受单数文本的接口会拒绝携带 `plural` 的 `LocalizedText`）。
    - `context`（<code>string</code>，可选）— 可选的 gettext 翻译上下文（`msgctxt`）字符串，用于区分同词异义；省略时不附加上下文。
- **返回值**
    - 返回 `LocalizedText` 本地化文本值，在界面显示时按当前语言翻译，但不会在提取翻译模板时生成新词条。

<!-- ccb-lua-function:CcbPlatformContent.upsert -->
#### `ccb.content.upsert(definition)` {#ccbplatformcontent-upsert}

在当前 Mod 的加载位置以“不存在则新增、已存在则替换”语义注册一条内容定义。适合多个可选 Mod 共享同一定义 ID，或不确定前置 Mod 是否已注册该原型的场景。

- **参数**
    - `definition`（<code>PlatformContentDefinition</code>）— 由当前 Mod 创建且尚未提交的 `PlatformContentDefinition` 定义构建器句柄。
- **返回值**
    - 无返回值；在当前内容事务中登记该定义的插入或覆写操作。

### 物品构建器 · `ItemDefinition` {#itemdefinition}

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

为物品挂载原生药物激活行为（`consume_drug`），在角色激活该物品时扣除充能、套用耐受度修正，并按序施加状态效果或按身体部位结算持续伤害与治疗。

- **参数**
    - `options`（[<code>ItemActivationEffectsOptions</code>](class-index.md#itemactivationeffectsoptions)）— `ItemActivationEffectsOptions` 配置表：必填 `effects`（非空紧凑数组，每项含原生效果 `id`，以及可选回合时长 `duration_turns`、强度 `intensity` 和是否永久 `permanent`）；可选 `message`（激活提示单数文本或 `LocalizedText`）、`move_cost`（消耗行动点，默认 `100`）和 `damage_over_time`（持续伤害/负值治疗数组，每项含 `damage_type`、`duration_turns`、`amount` 及非空目标身体部位 ID 数组 `bodyparts`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:ItemDefinition.adjust_measurements -->
#### `ItemDefinition:adjust_measurements(changes)` {#itemdefinition-adjust_measurements}

在执行材质替换（`replace_material`）之前，对继承或显式设定的物品基础度量属性应用比例缩放或整数偏移。按比例缩放后的结果会截断为引擎原生整数单位。

- **参数**
    - `changes`（[<code>ItemMeasurementChanges</code>](class-index.md#itemmeasurementchanges)）— `ItemMeasurementChanges` 配置表：可按需指定 `mass_milligrams`、`volume_ml`、`longest_side_mm`、`price_cents`、`price_postapoc_cents` 和 `melee_to_hit` 中的任意项；每个子表必须在正数乘数 `factor` 与原生单位整数偏移 `offset` 之间二选一（不可同时提供或同时省略）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:ItemDefinition.adjust_melee_damage -->
#### `ItemDefinition:adjust_melee_damage(changes)` {#itemdefinition-adjust_melee_damage}

在所有显式近战伤害（`melee_damage` / `clear_melee_damage`）生效之后，按伤害类型先乘以倍率因子、再叠加固定加成，并遵循原生近战伤害舍入规则计算最终数值。

- **参数**
    - `changes`（[<code>ItemMeleeDamageChanges</code>](class-index.md#itemmeleedamagechanges)）— `ItemMeleeDamageChanges` 配置表：可选 `factors`（以原生伤害类型 ID 为键、有限浮点数倍率为值的表，未列出的类型默认倍率为 `1`）和 `bonuses`（以原生伤害类型 ID 为键、有限浮点数加成为值的表，未列出的类型默认加成为 `0`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:ItemDefinition.adjust_quality -->
#### `ItemDefinition:adjust_quality(id, level_offset)` {#itemdefinition-adjust_quality}

在保留原有工具品质作业速度倍率的前提下，对物品已继承或已暂存的某项工具品质等级进行增减偏移。

- **参数**
    - `id`（<code>string</code>）— 目标工具品质 ID（字符串），必须是该物品已继承或在同一构建过程中已添加的工具品质。
    - `level_offset`（<code>integer</code>）— 有符号整数等级增减量（正数提升等级，负数降低等级，须在原生 32 位整数范围内）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:ItemDefinition.ammo_pocket -->
#### `ItemDefinition:ammo_pocket(ammo_type, capacity)` {#itemdefinition-ammo_pocket}

将指定的弹药类型与容量累加到一个追加的刚性弹药存储口袋（`MAGAZINE` 类型口袋）中，而不会创建或修改物品自身的原生弹匣子类型槽位（`islot_magazine`），也不会清除既有口袋。多次设定会把不同弹药类型合并进同一个追加弹药口袋中。

- **参数**
    - `ammo_type`（<code>string</code>）— 已存在或同一事务中定义的弹药类型 ID（非空字符串）。
    - `capacity`（<code>integer</code>）— 该弹药类型在此口袋中的最大装填容量（正 32 位有符号整数）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:ItemDefinition.ammunition -->
#### `ItemDefinition:ammunition(options)` {#itemdefinition-ammunition}

为物品创建或更新原生弹药槽位（`islot_ammo`），将其定义为可装填发射的弹药；配置表中未显式指定的弹道参数与命中效果会保留继承值。

- **参数**
    - `options`（[<code>ItemAmmunitionDefinitionOptions</code>](#itemammunitiondefinitionoptions)）— `ItemAmmunitionDefinitionOptions` 配置表：必填 `type`（弹药类型 ID，可引用同事务定义的类型）；可选 `count`（正整数默认发数，新建槽位默认 `1`）、`stack_size`（单体积对应的堆叠发数，新建槽位在最终化时由默认发数推导）、`damage`（替换弹药伤害的 `ItemDamageEntry[]` 数组）、`dispersion`（非负散布值）、`loudness`（非负枪声响度，省略则继承或自动计算）和 `recovery_chance`（非负射击后回收概率）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:ItemDefinition.armor -->
#### `ItemDefinition:armor(options)` {#itemdefinition-armor}

开启物品的护甲属性并设置保暖、最大穿戴件数等基础参数。

- **参数**
    - `options`（[<code>ArmorDefinitionOptions</code>](#armordefinitionoptions)，可选）— 可选配置表（`warmth` 默认 `0`）；整个表都可以省略。
- **返回值**
    - 返回自身以便链式调用。
- **常见用法**（开启护甲并设置保暖）

  ```lua
  -- 启用穿戴护甲属性：保暖值 10，最多同时穿戴 1 件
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
  -- 保护躯干部位：累赘度 8，覆盖率 85%，材料厚度 2.0 毫米
  vest:armor_portion {
      covers = { "torso" },
      encumbrance = 8,
      coverage = 85,
      material_thickness = 2.0,
  }
  ```

<!-- ccb-lua-function:ItemDefinition.assemble_ammo_belt -->
#### `ItemDefinition:assemble_ammo_belt(belt)` {#itemdefinition-assemble_ammo_belt}

为物品（通常为散装弹链扣件）挂载原生弹链组装动作（`ammobelt`），使用后可将散装弹药与链节组装并装填成指定的完整弹链物品。

- **参数**
    - `belt`（<code>string</code>）— 组装完成后生成的目标弹链物品类型 ID（非空字符串）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:ItemDefinition.book -->
#### `ItemDefinition:book(options)` {#itemdefinition-book}

为物品设置原生书籍槽位，配置阅读智力要求、技能训练区间、每章阅读耗时、士气增减、武术流派教学以及关联的合成专长加成。注意同一物品不能同时定义为书籍（`book`）和可食用物（`comestible`），否则会抛出错误。

- **参数**
    - `options`（[<code>BookDefinitionOptions</code>](#bookdefinitionoptions)）— `BookDefinitionOptions` 配置表：包含 `required_level`（读懂所需的最低技能等级）、`maximum_level`（本书可训练到的最高技能等级）、`intelligence`（阅读所需智力）、`read_time_turns`（每章阅读回合数，`0` 表示无需阅读耗时）和 `fun`（阅读心情加成）；可选 `skill`（训练的技能 ID，省略则不训练技能）、`martial_art`（教授的武术 ID）、`chapters`（总章数，默认 `0`）、`scannable`（是否可扫描存入电子设备，默认 `false`）、`generic`（是否按单个物品实例追踪已读章数，默认 `false`）及 `proficiencies`（`BookProficiencyOptions[]` 专长加成数组）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:ItemDefinition.capture_creature -->
#### `ItemDefinition:capture_creature(max_size)` {#itemdefinition-capture_creature}

为物品（如兽笼、宠物携行箱）安装原生活体生物捕获与释放动作（`CAPTURE_MONSTER_ACT`），并设定可容纳的最大生物体型上限。

- **参数**
    - `max_size`（<code>&#x27;TINY&#x27;|&#x27;SMALL&#x27;|&#x27;MEDIUM&#x27;|&#x27;LARGE&#x27;|&#x27;HUGE&#x27;</code>）— 允许捕获的最大生物体型枚举字符串，取值必须为 `'TINY'`、`'SMALL'`、`'MEDIUM'`、`'LARGE'` 或 `'HUGE'` 之一。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:ItemDefinition.cast_spell -->
#### `ItemDefinition:cast_spell(options)` {#itemdefinition-cast_spell}

为物品挂载原生主动施法动作（`cast_spell`），使角色在使用该物品时按预设法术等级施放指定法术。

- **参数**
    - `options`（[<code>ItemSpellUseOptions</code>](class-index.md#itemspelluseoptions)）— `ItemSpellUseOptions` 配置表：必填 `spell`（非空原生法术 ID）和 `level`（施放时的法术等级整数）；可选布尔项 `no_fail`（跳过施法失败检定，默认 `false`）、`need_worn`（要求穿戴在身才能激活，默认 `false`）、`need_wielding`（要求手持才能激活，默认 `false`）和 `mundane`（使用凡俗物品式的交互提示文本，默认 `false`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:ItemDefinition.cast_spell_on_expiry -->
#### `ItemDefinition:cast_spell_on_expiry(options)` {#itemdefinition-cast_spell_on_expiry}

配置物品在激活态倒计时归零到期时自动触发原生法术施放（会覆盖该物品原有的倒计时到期动作 `countdown_action`）。

- **参数**
    - `options`（[<code>ItemSpellUseOptions</code>](class-index.md#itemspelluseoptions)）— `ItemSpellUseOptions` 配置表：必填 `spell`（非空原生法术 ID）和 `level`（施放等级整数）；可选布尔项 `no_fail`、`need_worn`、`need_wielding` 与 `mundane`（均默认为 `false`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:ItemDefinition.clear_flags -->
#### `ItemDefinition:clear_flags()` {#itemdefinition-clear_flags}

清空该物品从父模板继承的所有标志以及当前构建器先前通过 `flag` 暂存的全部标志。若需重新赋予标志，可在其后继续链式添加 `flag(id)`。

- **参数**
    - 无需传参
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:ItemDefinition.clear_melee_damage -->
#### `ItemDefinition:clear_melee_damage()` {#itemdefinition-clear_melee_damage}

清空该物品继承的和当前构建器已暂存的全部近战伤害分量。清空后可继续通过 `melee_damage(damage_type, amount)` 设定全新的近战伤害构成。

- **参数**
    - 无需传参
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:ItemDefinition.clear_mounted_charge -->
#### `ItemDefinition:clear_mounted_charge()` {#itemdefinition-clear_mounted_charge}

移除该物品从父模板继承的或当前构建器已设定的骑乘冲锋（mounted charge）伤害加成配置。

- **参数**
    - 无需传参
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:ItemDefinition.clear_tick_actions -->
#### `ItemDefinition:clear_tick_actions()` {#itemdefinition-clear_tick_actions}

清空该物品继承的和当前构建器已暂存的全部激活态每回合（tick）处理动作（包括 `on_tick`、`native_on_tick`、`transform_on_tick`、`sound_on_tick` 与 `music_on_tick`）。主动使用动作（use）、倒计时到期动作（expiry）以及食用钩子（`on_consume`）互不干扰，不会被本方法清除。

- **参数**
    - 无需传参
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:ItemDefinition.clear_use_actions -->
#### `ItemDefinition:clear_use_actions()` {#itemdefinition-clear_use_actions}

移除该物品从父模板继承的所有主动使用（use）动作，并重置当前构建器中已暂存的 `on_use`、变形、提示消息、医疗急救、施法、线缆连接、捕获、部署、生火、布设陷阱、乐器演奏、弹链组装、`native_use`、地图揭示、法术教学和武术秘籍动作。食用回调（`on_consume`）与每回合动作（tick）独立保存，不受影响；清空后可重新通过 `on_use` 等方法安装替换动作。

- **参数**
    - 无需传参
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:ItemDefinition.comestible -->
#### `ItemDefinition:comestible(options)` {#itemdefinition-comestible}

为物品设置原生可食用物/药品槽位（`islot_comestible`），配置食物、饮品或药物的热量、解渴度、享乐值、健康修正、腐败保质期、冰点与默认份数。注意同一物品不能既是可食用物又是书籍（`book`），且必须在配置 `vitamin` 或使 `on_consume` 生效前具备此槽位。

- **参数**
    - `options`（[<code>ComestibleDefinitionOptions</code>](#comestibledefinitionoptions)）— `ComestibleDefinitionOptions` 配置表：必填 `type`（`'FOOD'`、`'DRINK'` 或 `'MED'`）；对于 `'FOOD'`/`'DRINK'` 需提供每份千卡热量 `calories`（`'MED'` 默认 `0`）；可选 `fun`（基础心情修正，默认 `0`）、`healthy`（健康修正，默认 `0`）、`quench`（解渴度，默认 `0`）、`spoils_in_turns`（非负腐败回合数，`0` 为永不腐败）、`freezing_point_celsius`（摄氏冰点，默认 `0.0`）、`charges`（默认份数，饮食默认 `1`、药物默认 `0`）和 `stack_size`（单体积代表的份数，默认等于 `charges`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:ItemDefinition.conditional_names -->
#### `ItemDefinition:conditional_names(rules)` {#itemdefinition-conditional_names}

替换该物品继承的动态条件命名规则列表。引擎在拼装物品显示名称时，会按传入数组的先后顺序依次匹配各条规则并改写名称。

- **参数**
    - `rules`（<code>ItemConditionalName[]</code>）— `ItemConditionalName` 规则组成的紧凑数组（传入空数组则清空继承规则）：每项必填 `kind`（`'flag'`、`'vitamin'`、`'component'`、`'component_substring'`、`'variable'` 或 `'snippet'`）、`key`（对应的标志/维生素/组件/变量键/文本片段类别 ID）和 `name`（匹配成功时套用的名称字符串或 `LocalizedText`，支持用 `%s` 嵌入前一步已拼装的名称）；当 `kind` 为 `'variable'` 或 `'snippet'` 时还必须提供精确匹配值 `value`。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:ItemDefinition.container_pocket -->
#### `ItemDefinition:container_pocket(options)` {#itemdefinition-container_pocket}

给物品缝上一个储物口袋（按调用顺序追加）。

- **参数**
    - `options`（[<code>ItemContainerPocketOptions</code>](class-index.md#itemcontainerpocketoptions)）— 口袋配置表，`max_volume_ml` 与 `max_weight_milligrams` 必填；`moves` 默认 `100`。
- **返回值**
    - 返回自身以便链式调用。
- **常见用法**（给物品缝上密封水囊口袋）

  ```lua
  -- 添加 500 ml / 1 kg 的防水口袋；密封后腐败速度降至 0.25 倍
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

为物品安装原生家用电器部署动作（`deploy_appliance`），使玩家使用该物品时可在相邻格子中将其安置并连接为基于指定物品原型的固定电器电网节点。

- **参数**
    - `base_item`（<code>string</code>）— 原生电器部署动作所使用的基础电器物品类型 ID（非空字符串）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:ItemDefinition.deploy_furniture -->
#### `ItemDefinition:deploy_furniture(furniture_id)` {#itemdefinition-deploy_furniture}

为物品安装原生家具展开部署动作（`deploy_furn`），自动接入引擎的目标方向选择与地面可放置性校验流程。

- **参数**
    - `furniture_id`（<code>string</code>）— 展开后在地图格上生成的原生家具类型 ID（非空字符串）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:ItemDefinition.deploy_monster -->
#### `ItemDefinition:deploy_monster(options)` {#itemdefinition-deploy_monster}

为物品（如收纳状态的炮塔、无人机或机器人）安装原生怪物部署动作（`place_monster`），完整保留相邻落点检查、技能编程难度检定与敌友状态判定。

- **参数**
    - `options`（[<code>ItemMonsterDeploymentOptions</code>](class-index.md#itemmonsterdeploymentoptions)）— `ItemMonsterDeploymentOptions` 配置表：必填 `monster`（部署生成的原生怪物类型 ID，非空且不为 `null`）；可选 `place_randomly`（是否随机挑选可用相邻格，默认 `false`）、`is_pet`（友好时是否标记为宠物，默认 `false`）、`moves`（消耗行动点，默认 `100`）、`difficulty`（编程难度，默认 `0`）、`need_charges`（所需的最低剩余充能，默认 `0`）、`skills`（参与编程检定的技能 ID 数组）、`friendly_message`（编程成功提示）和 `hostile_message`（编程失败变为敌对时的提示）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:ItemDefinition.fault -->
#### `ItemDefinition:fault(id, weight)` {#itemdefinition-fault}

向该物品的潜在故障池中追加一种可能发生的原生故障及其随机抽取权重。

- **参数**
    - `id`（<code>string</code>）— 原生故障类型 ID（非空字符串，对应 `fault_id`）。
    - `weight`（<code>integer</code>）— 该故障在随机受损或生成故障时的抽取权重（非负 32 位整数）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:ItemDefinition.fault_group -->
#### `ItemDefinition:fault_group(id, options)` {#itemdefinition-fault_group}

将一个原生故障组（`FaultGroup`）中的所有候选故障引入该物品，并可统一覆写、偏移或按倍率缩放组内各项故障的抽取权重。

- **参数**
    - `id`（<code>string</code>）— 已注册的原生故障组 ID（非空字符串）。
    - `options`（[<code>ItemFaultGroupOptions</code>](class-index.md#itemfaultgroupoptions)）— `ItemFaultGroupOptions` 配置表：可选 `weight_override`（将组内每项故障的权重统一替换为此非负整数；默认为 `-1`，表示保留各故障原始权重）、`weight_add`（未启用 `weight_override` 时对每项权重叠加的有符号整数偏移，默认 `0`）和 `weight_multiplier`（未启用 `weight_override` 时对各权重乘上的有限浮点数倍率，默认 `1.0`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:ItemDefinition.file_storage_pocket -->
#### `ItemDefinition:file_storage_pocket(options)` {#itemdefinition-file_storage_pocket}

给物品添加一个电子存储口袋。

- **参数**
    - `options`（[<code>ItemFileStoragePocketOptions</code>](class-index.md#itemfilestoragepocketoptions)）— 电子存储表，`memory_kb` 必填且不能为负数。
- **返回值**
    - 返回自身以便链式调用。
- **常见用法**（添加电子存储空间）

  ```lua
  -- 为电子设备配置 4096 KB 的内置文件存储芯片口袋
  device:file_storage_pocket {
      description = "内置固态芯片",
      max_volume_ml = 50,
      max_weight_milligrams = 100000,
      memory_kb = 4096,
  }
  ```

<!-- ccb-lua-function:ItemDefinition.firestarter -->
#### `ItemDefinition:firestarter(options)` {#itemdefinition-firestarter}

为物品（如打火机、打火石、放大镜）安装原生生火动作（`firestarter`）及其目标选格与引火物判定流程。

- **参数**
    - `options`（[<code>ItemFirestarterOptions</code>](class-index.md#itemfirestarteroptions)）— `ItemFirestarterOptions` 配置表：可选 `moves`（在易燃燃料上生火消耗的行动点，默认 `100`）、`moves_slow`（在一般燃料上缓慢生火消耗的行动点，默认 `1000`）、`need_sunlight`（是否要求充足阳光才能生火，默认 `false`）以及 `qualities_needed`（生火所需的工具品质要求表，键为品质 ID 字符串、值为所需整数等级）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:ItemDefinition.flag -->
#### `ItemDefinition:flag(id)` {#itemdefinition-flag}

向该物品追加一个物品标志（JSON flag）。若物品继承了父模板标志，新标志会与继承标志合并；如需放弃所有继承标志，请先使用 `clear_flags()`。

- **参数**
    - `id`（<code>string</code>）— 要赋予该物品的非空标志 ID（字符串）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:ItemDefinition.heal -->
#### `ItemDefinition:heal(options)` {#itemdefinition-heal}

为物品（如绷带、消毒药水、急救包）安装原生急救治疗动作（`heal`），支持部位选择、随急救技能等级成长的治疗/包扎/消毒强度、止血与咬伤/感染清除以及耗尽后的残留物生成。注意配置中必须至少包含一种非零治疗、包扎、止血、消毒、治咬伤或治感染效果。

- **参数**
    - `options`（[<code>ItemHealingOptions</code>](class-index.md#itemhealingoptions)）— `ItemHealingOptions` 配置表：必填非负整数 `move_cost`（施救消耗的行动点）；可选基础与成长项 `limb_power`（四肢基础回血，默认 `0`）、`head_power`（头部回血，默认 `0.8 * limb_power`）、`torso_power`（躯干回血，默认 `1.5 * limb_power`）、`limb_scaling`/`head_scaling`/`torso_scaling`（每级技能额外回血，默认按四肢 `25%` 比例折算）、`bandages_power` 与 `bandages_scaling`（包扎强度及每级默认 `25%` 成长）、`disinfectant_power` 与 `disinfectant_scaling`（消毒强度及每级默认 `25%` 成长）、`bleed`（出血强度削减整数，默认 `0`）、`bite`（清除咬伤概率，默认 `0`）、`infect`（清除感染概率，默认 `0`）以及 `used_up_item`（治疗后留下的副产物或替换工具配置 `ItemUsedUpTreatment`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:ItemDefinition.link_cable -->
#### `ItemDefinition:link_cable(options)` {#itemdefinition-link_cable}

为物品（如跳线电缆、延长线、牵引绳）安装原生线缆连接与收线管理动作（`link_up`）及其双端连接目标选择流程。

- **参数**
    - `options`（[<code>ItemCableLinkOptions</code>](class-index.md#itemcablelinkoptions)）— `ItemCableLinkOptions` 配置表：可选 `cable_length`（最大连接距离格数，默认为 `-1`，即取物品类型的最大充能数）、`charge_milliwatts`（输电功率，单位毫瓦，默认 `0`）、`efficiency`（输电效率浮点数，默认 `0.85`）、`move_cost`（接线消耗行动点，默认 `5`）、`menu_text`（使用菜单标签文本）、`targets`（允许连接的端点类型数组，默认 `{'no_link', 'vehicle_port'}`）、`can_extend`（可串联延长的线缆物品 ID 或标志数组）和 `ammo_scale`（非负充能消耗倍率）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:ItemDefinition.magazine_ammo -->
#### `ItemDefinition:magazine_ammo(ammo_type, capacity)` {#itemdefinition-magazine_ammo}

为物品启用或更新原生弹匣子类型槽位（`islot_magazine`），登记一种可装填的弹药类型及其容量，并替换原有的 `MAGAZINE` 类型口袋。多次设定可在同一弹匣中兼容多种口径或弹药类型；若未显式设置 `magazine_capacity`，弹匣总容量默认取所有已登记弹药容量的最大值。

- **参数**
    - `ammo_type`（<code>string</code>）— 允许装入该弹匣的弹药类型 ID（非空字符串）。
    - `capacity`（<code>integer</code>）— 该弹药类型在此弹匣口袋中的最大装弹发数（正 32 位有符号整数）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:ItemDefinition.magazine_capacity -->
#### `ItemDefinition:magazine_capacity(capacity)` {#itemdefinition-magazine_capacity}

显式设定物品原生弹匣槽位（`islot_magazine`）的总容量数值，覆盖由 `magazine_ammo` 各弹药容量自动取最大值推导出的默认弹匣容量，且独立于单个弹药口袋的按类型限额。

- **参数**
    - `capacity`（<code>integer</code>）— 弹匣基础总容量（正 32 位有符号整数）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:ItemDefinition.magazine_pocket -->
#### `ItemDefinition:magazine_pocket(options)` {#itemdefinition-magazine_pocket}

给物品添加一个弹匣或弹药槽口袋。

- **参数**
    - `options`（[<code>ItemMagazinePocketOptions</code>](class-index.md#itemmagazinepocketoptions)）— 弹匣口袋表，`ammo_capacities` 必填且至少含一种正整数弹药容量。
- **返回值**
    - 返回自身以便链式调用。
- **常见用法**（添加手枪弹匣槽）

  ```lua
  -- 添加硬壳弹匣口袋，最多容纳 15 发 9mm 弹药
  rig:magazine_pocket {
      description = "备用弹匣槽",
      ammo_capacities = { ["9mm"] = 15 },
      rigid = true,
  }
  ```

<!-- ccb-lua-function:ItemDefinition.magazine_well -->
#### `ItemDefinition:magazine_well(options)` {#itemdefinition-magazine_well}

在保留既有口袋顺序的前提下，向武器或工具追加一个原生弹匣井（magazine well）口袋，用于插入兼容的可拆卸弹匣或电池。

- **参数**
    - `options`（[<code>MagazineWellDefinitionOptions</code>](#magazinewelldefinitionoptions)）— `MagazineWellDefinitionOptions` 配置表：支持所有 `ItemSizedPocketOptions` 尺寸与过滤项（如 `allowed_items`、`default_magazine`、`allowed_flags`、`max_volume_ml`、`max_weight_milligrams`、`moves` 等），并额外支持以 `flags` 字符串数组作为 `allowed_flags` 的简写来限定兼容弹匣标志。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:ItemDefinition.martial_arts_manual -->
#### `ItemDefinition:martial_arts_manual()` {#itemdefinition-martial_arts_manual}

为物品安装原生武术秘籍研习动作（`MA_MANUAL`），使角色使用该书籍时可习得其 `book` 槽位中 `martial_art` 属性指定的武术流派。

- **参数**
    - 无需传参
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:ItemDefinition.mass_grams -->
#### `ItemDefinition:mass_grams(grams)` {#itemdefinition-mass_grams}

设置物品重量（单位：克），必须为非负整数。

- **参数**
    - `grams`（<code>integer</code>）— 重量克数（`>= 0`）。
- **返回值**
    - 返回自身以便链式调用。

<!-- ccb-lua-function:ItemDefinition.mass_milligrams -->
#### `ItemDefinition:mass_milligrams(milligrams)` {#itemdefinition-mass_milligrams}

以毫克（mg）为单位精确设定物品的单件质量，支持小于 1 克的极轻物品；设定后会覆盖并清除先前通过 `mass_grams` 暂存的克级质量。

- **参数**
    - `milligrams`（<code>integer</code>）— 非负 64 位有符号整数表示的物品质量（单位：毫克，`1000` 毫克 = `1` 克）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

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

设定或覆盖该物品作为近战武器挥击时某一种伤害类型的基础伤害值。可对不同伤害类型多次配置以组合复合近战伤害。

- **参数**
    - `damage_type`（<code>string</code>）— 原生伤害类型 ID（非空字符串，例如 `'bash'`、`'cut'`、`'stab'` 等）。
    - `amount`（<code>number</code>）— 该伤害类型的近战基础伤害数值（有限浮点数）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:ItemDefinition.message_on_use -->
#### `ItemDefinition:message_on_use(options)` {#itemdefinition-message_on_use}

为物品安装不消耗充能的纯文本提示使用动作（`message`），玩家在使用菜单中触发时仅在消息栏打印指定文本。

- **参数**
    - `options`（[<code>ItemUseMessageOptions</code>](class-index.md#itemusemessageoptions)）— `ItemUseMessageOptions` 配置表：可选 `message`（使用时打印的消息文本，字符串或 `LocalizedText`，支持用 `%s` 代入当前物品名称）和 `menu_text`（在物品使用菜单中显示的动作名称，字符串或 `LocalizedText`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:ItemDefinition.mounted_charge -->
#### `ItemDefinition:mounted_charge(options)` {#itemdefinition-mounted_charge}

为武器配置原生骑乘冲锋（mounted charge）伤害加成曲线，使角色在骑乘高速移动中持握该武器发起近战攻击时按助跑格数放大对应类型的伤害。

- **参数**
    - `options`（[<code>ItemMountedChargeOptions</code>](class-index.md#itemmountedchargeoptions)）— `ItemMountedChargeOptions` 配置表：必填正整数 `max_steps`（计入冲锋加成的最大移动格数）；可选 `damage_type`（受冲锋放大的伤害类型，仅限 `'stab'`、`'cut'` 或 `'bash'`，默认为 `'stab'`）、`multiplier_per_step`（每格移动叠加的伤害倍率增量，范围 `0..0.5`，默认 `0.10`）和 `max_multiplier`（冲锋总伤害倍率上限，范围 `1..2`，默认 `1.5`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:ItemDefinition.music_on_tick -->
#### `ItemDefinition:music_on_tick(options)` {#itemdefinition-music_on_tick}

为处于激活演奏状态的乐器配置每回合（tick）持续发声、士气鼓舞、移速惩罚与周期性演奏描写文本；通常与 `play_instrument()` 配合使用。

- **参数**
    - `options`（[<code>ItemTickMusicOptions</code>](class-index.md#itemtickmusicoptions)）— `ItemTickMusicOptions` 配置表：必填 `volume`（音乐传播音量整数）、`fun`（基础士气加成整数）和正整数 `description_interval_turns`（每隔多少回合打印一次演奏描写）；可选 `fun_bonus`（随感知属性额外缩放的士气加成，默认 `0`）、`speed_penalty`（演奏期间的速度惩罚，默认 `10`）、`player_descriptions`（玩家演奏时轮播的单数文本或 `LocalizedText` 数组）及 `npc_descriptions`（NPC 演奏时轮播的单数文本或 `LocalizedText` 数组）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:ItemDefinition.native_on_expiry -->
#### `ItemDefinition:native_on_expiry(action)` {#itemdefinition-native_on_expiry}

设置在物品激活倒计时结束（expiry）时自动触发的单个无参原生物品动作（会覆盖先前设定的 `cast_spell_on_expiry` 或其他到期动作）。

- **参数**
    - `action`（<code>string</code>）— 已在引擎 `Item_factory` 中注册的无参原生 `iuse` 动作 ID（字符串）；传入未知或需参动作 ID 会立即抛出异常。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:ItemDefinition.native_on_tick -->
#### `ItemDefinition:native_on_tick(action)` {#itemdefinition-native_on_tick}

向物品的激活态每回合（tick）处理列表中挂载一个无需额外参数的原生内置物品动作。

- **参数**
    - `action`（<code>string</code>）— 已在引擎 `Item_factory` 中注册的无参原生 `iuse` 动作 ID（字符串）；传入未知或需参动作 ID 会立即抛出异常。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:ItemDefinition.native_use -->
#### `ItemDefinition:native_use(action)` {#itemdefinition-native_use}

为物品挂载一个无需按物品单独配置参数的原生内置使用动作（例如撬锁、擦干身体等内置 `iuse` 行为）。

- **参数**
    - `action`（<code>string</code>）— 已在引擎 `Item_factory` 中注册的无参原生 `iuse` 动作 ID（字符串）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:ItemDefinition.on_consume -->
#### `ItemDefinition:on_consume(handler_id, label)` {#itemdefinition-on_consume}

为可食用物品（必须已配置或继承 `comestible` 槽位，否则提交校验时会报错）绑定食用或服用完成时触发的 Lua 回调函数。角色吃下或喝下该物品后，回调会收到 `{ item_id, character, item }` 载荷表；该钩子独立于主动使用动作，不会被 `clear_use_actions()` 清除。

- **参数**
    - `handler_id`（<code>string</code>）— 当前 Mod 通过 `ccb.runtime.handler` 注册的非空回调函数 ID。
    - `label`（<code>string</code>，可选）— 类型声明中保留的可选标签字符串参数；由于食用回调直接挂在 `comestible` 槽位上而非生成独立的使用菜单项，底层 C++ 绑定会忽略该参数，通常省略即可。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:ItemDefinition.on_tick -->
#### `ItemDefinition:on_tick(handler_id)` {#itemdefinition-on_tick}

向物品的原生激活态每回合（tick）处理链追加一个命名 Lua 回调。仅当物品处于激活（active）状态并被引擎每回合刷新时触发（无论拿在角色手中还是掉落在地图上）；回调载荷与 `on_use` 相同（包含物品、角色与坐标，未被角色携带时 `character` 为 `nil`），返回 `nil` 或 `0` 表示常规维持激活，返回正整数则交由引擎按原生充能扣减或销毁策略处理。

- **参数**
    - `handler_id`（<code>string</code>）— 当前 Mod 通过 `ccb.runtime.handler` 注册的非空回调函数 ID。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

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
  -- 绑定通过 ccb.runtime.handler 注册的回调 ID 与使用菜单按钮文字
  charm:on_use("use_cleanwater_charm", "听听护身符的声音")
  ```

<!-- ccb-lua-function:ItemDefinition.passive_enchantment -->
#### `ItemDefinition:passive_enchantment(enchantment_id)` {#itemdefinition-passive_enchantment}

向物品追加一个原生被动附魔（relic passive enchantment），同时保留该物品已继承的被动效果以及按物品实例存储（`item_instance = true`）的附魔特性。若物品原本没有遗物数据槽，引擎会自动初始化默认激活开销为 `100` 行动点的遗物槽位。

- **参数**
    - `enchantment_id`（<code>string</code>）— 已存在或同一事务中定义的附魔（`Enchantment`）ID（非空字符串）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:ItemDefinition.place_trap -->
#### `ItemDefinition:place_trap(options)` {#itemdefinition-place_trap}

为物品安装原生陷阱布设动作（`place_trap`），包含常规地形邻接校验、水下与脚下放置限制以及可选的掩埋陷阱交互提问。

- **参数**
    - `options`（[<code>ItemTrapPlacementOptions</code>](class-index.md#itemtrapplacementoptions)）— `ItemTrapPlacementOptions` 配置表：必填 `trap`（布设的原生陷阱 ID，非空且不为 `null`）；可选 `moves`（布设消耗行动点，默认 `100`）、`practice`（获得的陷阱技能练习量，默认 `0`）、`message`（布设完成提示文本）、`allow_underwater`（允许水下布设，默认 `false`）、`allow_under_player`（允许直接布设在角色脚下，默认 `false`）、`needs_solid_neighbor`（要求两侧有坚固地形，默认 `false`）、`needs_neighbor_terrain`（要求相邻存在指定地形 ID）、`outer_layer_trap`（多格陷阱的外圈陷阱 ID），以及必须成对同时提供或同时省略的 `bury_question`（掩埋询问文本）与 `buried`（掩埋后改用的 `ItemTrapPlacementVariant` 陷阱配置）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:ItemDefinition.play_instrument -->
#### `ItemDefinition:play_instrument()` {#itemdefinition-play_instrument}

为物品安装原生乐器开关动作（`play_instrument`），使玩家可通过使用物品开始或停止演奏；演奏期间的音量、士气与描写效果需搭配 `music_on_tick(options)` 配置。

- **参数**
    - 无需传参
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:ItemDefinition.price_cents -->
#### `ItemDefinition:price_cents(cents)` {#itemdefinition-price_cents}

设置物品灾前价格（单位：美分），必须为非负整数。

- **参数**
    - `cents`（<code>integer</code>）— 价格美分数（`>= 0`）。
- **返回值**
    - 返回自身以便链式调用。

<!-- ccb-lua-function:ItemDefinition.price_postapoc_cents -->
#### `ItemDefinition:price_postapoc_cents(cents)` {#itemdefinition-price_postapoc_cents}

以美分（cent）为单位设定物品在大灾变之后的末世易物参考价值（NPC 交易估价优先采用此值）。

- **参数**
    - `cents`（<code>integer</code>）— 非负整数表示的灾后价格（单位：美分，`100` 美分 = `1` 美元，不得超出原生货币数值上限）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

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
  tool:quality("CUT", 3)        -- 3 级切割品质，速度倍率默认 1.0
  tool:quality("SAW_M", 1, 1.2) -- 1 级锯金属品质，作业速度提升至 1.2 倍
  ```

<!-- ccb-lua-function:ItemDefinition.replace_material -->
#### `ItemDefinition:replace_material(original, replacement)` {#itemdefinition-replace_material}

将物品构成中的一种既有材质替换为另一种材质，并根据新旧两种材质的密度比自动换算调整物品质量。多次设定时严格按先后顺序依次替换。

- **参数**
    - `original`（<code>string</code>）— 物品当前拥有的待被替换的源材质 ID（非空字符串，且不能与 `replacement` 相同）。
    - `replacement`（<code>string</code>）— 用于替代的新原生材质 ID（非空字符串，且不能与 `original` 相同）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:ItemDefinition.reveal_map -->
#### `ItemDefinition:reveal_map(options)` {#itemdefinition-reveal_map}

为物品（如纸质旅游地图、区域电子地图）安装原生大地图揭示动作（`reveal_map`），遵循原版阅读光线校验与同一地点不重复揭示规则。

- **参数**
    - `options`（[<code>ItemMapRevealOptions</code>](class-index.md#itemmaprevealoptions)）— `ItemMapRevealOptions` 配置表：必填 `radius`（以大地图格为单位的搜索揭示半径整数）；可选 `atlas_jurisdiction`（地理图册行政辖区代码字符串）、`terrains`（要揭示的大地图地形查询数组，每项含 `id` 及可选匹配模式 `match`，`match` 支持 `'EXACT'`/`'TYPE'`/`'SUBTYPE'`/`'PREFIX'`/`'CONTAINS'`，省略时默认为 `'CONTAINS'`）和 `message`（揭示后显示的消息文本）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:ItemDefinition.sound_on_tick -->
#### `ItemDefinition:sound_on_tick(options)` {#itemdefinition-sound_on_tick}

配置物品在处于激活状态期间，每次每回合（tick）刷新时向周围地图发出一次原生游戏声响（可用于闹钟、诱饵发声器、嗡鸣装置等）。

- **参数**
    - `options`（[<code>ItemTickSoundOptions</code>](class-index.md#itemticksoundoptions)）— `ItemTickSoundOptions` 配置表：可选 `volume`（声响传播音量整数，默认 `0`）、`kind`（原生声音类别枚举名，默认 `'alarm'`）、`message`（随声音发布的提示文本，字符串或 `LocalizedText`）、`sound_id`（音效资源 ID，默认 `'misc'`）和 `sound_variant`（音效变体 ID，默认 `'default'`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:ItemDefinition.teach_spells -->
#### `ItemDefinition:teach_spells(spells)` {#itemdefinition-teach_spells}

为物品（如魔法卷轴、魔导书）安装原生法术研习动作（`learn_spell`），并按传入数组的顺序在学习菜单中列出可供研习的法术。

- **参数**
    - `spells`（<code>string[]</code>）— 非空紧凑字符串数组（1 起始），依次列出该物品可传授的原生法术 ID。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:ItemDefinition.throw_correction -->
#### `ItemDefinition:throw_correction(options)` {#itemdefinition-throw_correction}

设置角色在手持（wield）该物品（如投石索、投矛器）时对兼容投射物提供的完整投掷修正配置；传入 `nil` 或省略参数可显式清除从父模板继承的投掷修正。

- **参数**
    - `options`（[<code>ItemThrowCorrection</code>](class-index.md#itemthrowcorrection)，可选）— 可选的 `ItemThrowCorrection` 配置表：可通过 `required_flags`（二维标志合取子句列表）、`allowed_ammo`、`min_mass_milligrams`、`max_mass_milligrams`、`max_volume_ml`、`max_length_mm` 筛选兼容弹体，并通过 `full_bonus_skill` 及 `damage_multiplier`/`range_multiplier`/`stamina_multiplier`/`dispersion_multiplier`/`speed_multiplier`/`weight_multiplier`（各乘数默认均为 `1`）设定加成曲线；传入 `nil` 则清空继承的投掷修正。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:ItemDefinition.throwing_damage -->
#### `ItemDefinition:throwing_damage(entries)` {#itemdefinition-throwing_damage}

替换该物品被直接投掷出去时的原生投掷伤害配置。若传入空数组 `{}`，则清除显式投掷伤害并恢复由引擎按质量与体积自动推导默认投掷伤害。

- **参数**
    - `entries`（<code>ItemDamageEntry[]</code>）— `ItemDamageEntry` 组成的有序紧凑数组（重复出现的同种伤害类型会按原生规则合并）：每项必填原生伤害类型 `type`，可选 `amount`（基础伤害，默认 `0`）、`armor_penetration`（固定穿甲，默认 `0`）以及 `armor_multiplier`、`damage_multiplier`、`constant_armor_multiplier`、`constant_damage_multiplier`（各乘数默认均为 `1`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:ItemDefinition.tool -->
#### `ItemDefinition:tool(options)` {#itemdefinition-tool}

确保物品具备原生工具槽位（`islot_tool`），用于承载充能、耗电、燃料弹药及合成等效工具子类型；未在参数中指定的工具属性将保留继承值（新建工具则采用引擎默认值）。

- **参数**
    - `options`（[<code>ToolDefinitionOptions</code>](#tooldefinitionoptions)，可选）— 可选的 `ToolDefinitionOptions` 配置表：可指定 `ammo_types`（工具接受的弹药类型 ID 数组，传空数组可清空继承列表）、`charges_per_use`（单次激活所需非负充能门槛）、`max_charges`（最大充能上限）、`initial_charges`（新生成时的初始充能）、`charge_factor`（正整数充能核算倍数）、`turns_per_charge`（激活期间每点充能维持的回合数）、`power_milliwatts`（非负毫瓦耗电功率）、`crafting_subtype`（合成时视作等效的工具物品 ID）和 `revert_message`（耗尽变回其他物品时的单数提示文本）；省略整个参数时仅确保工具槽位存在。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:ItemDefinition.transform_into -->
#### `ItemDefinition:transform_into(result)` {#itemdefinition-transform_into}

为物品设置自动关闭、倒计时到期或工具充能耗尽时的固定变形结果（对应原生 `transform_into` 槽位）。注意此处的自动变形必须指定明确的目标物品 `target`，不支持仅给随机物品组。

- **参数**
    - `result`（[<code>ItemTransformationOptions</code>](class-index.md#itemtransformationoptions)）— `ItemTransformationOptions` 变形结果表：必填明确的 `target`（变形后的目标物品类型 ID）；可选 `container`（外层包装容器物品 ID）、`variant`（目标外观变体 ID，默认 `'<any>'`）、`sealed`（容器是否密封，默认 `true`）、`charges` 或 `random_charges`（固定充能数或至少含两个端点的随机充能区间）、`ammo_type`（填入未包装结果中的弹药 ID）和 `timer_turns`（在结果物品上启动的倒计时回合数）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:ItemDefinition.transform_on_tick -->
#### `ItemDefinition:transform_on_tick(options)` {#itemdefinition-transform_on_tick}

配置物品在处于激活态进行每回合（tick）刷新时触发的原生变形动作。与主动使用变形不同，每回合自动变形不允许设置交互式定时询问或最低存续时间延迟。

- **参数**
    - `options`（[<code>ItemUseTransformationOptions</code>](class-index.md#itemusetransformationoptions)）— `ItemUseTransformationOptions` 配置表：必填 `result`（`ItemTransformationOptions`，指定目标 `target` 或物品组 `target_group` 及充能/容器等），可选 `message`、`moves`、`need_charges`、`ammo_scale`、`chance`（触发百分比，默认 `100`）、`sound_volume` 等条件与提示；禁止设置 `set_timer` 或 `minimum_age_turns`（否则会抛出参数异常）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:ItemDefinition.transform_on_use -->
#### `ItemDefinition:transform_on_use(options)` {#itemdefinition-transform_on_use}

为物品挂载原生主动变形动作（如开关手电筒、点燃引信、开启发酵等）及其激活前置条件；若配置了 `minimum_age_turns`，则会自动安装为需等待物品达到最低存续时间才能激活的延迟变形动作。

- **参数**
    - `options`（[<code>ItemUseTransformationOptions</code>](class-index.md#itemusetransformationoptions)）— `ItemUseTransformationOptions` 配置表：必填 `result`（`ItemTransformationOptions`，指定 `target` 或 `target_group`）；可选 `menu_text`（动作菜单名）、`message`（变形成功消息）、`moves`（消耗行动点）、`need_empty`、`need_wielding`、`need_worn`、`need_fire`（消耗火源充能及缺火提示 `need_fire_message`）、`need_charges`（最低剩余充能及提示 `need_charges_message`）、`damage_failure_message`、`ammo_scale`、`chance`（默认 `100`）、`sound_volume`、`set_timer`（让玩家交互输入倒计时），以及成对使用的 `minimum_age_turns`（最低物品存续回合）与 `not_ready_message`（未满存续时间时的提示）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:ItemDefinition.variants -->
#### `ItemDefinition:variants(variants)` {#itemdefinition-variants}

用传入的外观与文案变体列表完整替换该物品继承的变体定义，并严格保留数组中的条目顺序（传入空数组则清空继承的变体）。

- **参数**
    - `variants`（<code>ItemVariantDefinitionOptions[]</code>）— `ItemVariantDefinitionOptions` 组成的紧凑数组：每项必填稳定变体标识符 `id`；可选 `name`（本地化变体名称，默认沿用基础物品名）、`description`（变体描述，默认沿用基础描述）、`symbol`（地图字符覆盖）、`color`（原生颜色名覆盖）、`ascii_picture`（ASCII 插画 ID 覆盖）、`weight`（非负随机抽取权重，默认 `1`）、`append`（是否将变体描述拼接到基础描述末尾而非覆盖，默认 `false`）及 `expand_snippets`（生成物品时是否展开文本片段标签，默认 `false`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:ItemDefinition.vitamin -->
#### `ItemDefinition:vitamin(vitamin_id, amount)` {#itemdefinition-vitamin}

设定该可食用物品每份（serving）所含某种维生素或毒素的单位数值；设定前必须已在该构建器上通过 `comestible(options)` 初始化可食用槽位，否则会直接抛出运行时错误。

- **参数**
    - `vitamin_id`（<code>string</code>）— 已存在或同一事务中定义的维生素 ID（非空字符串）。
    - `amount`（<code>integer</code>）— 每份提供的维生素单位数量（32 位有符号整数，负值可表示消耗或削减体内该维生素存量）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:ItemDefinition.volume_ml -->
#### `ItemDefinition:volume_ml(milliliters)` {#itemdefinition-volume_ml}

设置物品体积（单位：毫升），必须为非负整数。

- **参数**
    - `milliliters`（<code>integer</code>）— `milliliters`的数值。
- **返回值**
    - 返回自身以便链式调用。

### 配方构建器 · `RecipeDefinition` {#recipedefinition}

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

为配方配置批量合成时间折扣曲线（会覆盖先前设定的批量准备模式 `batch_setup`），使一次制作多份时单件耗时随批量增大逐步递减，直至达到目标批量时的最大折扣比例。

- **参数**
    - `maximum_percent`（<code>number</code>）— 批量合成最多可减免的时间百分比（浮点数，例如 `50` 表示最高节省 50% 的制作时间）。
    - `at_batch`（<code>integer</code>）— 折扣曲线达到上述最大折扣比例时所需的目标批量件数（正整数）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:RecipeDefinition.batch_setup -->
#### `RecipeDefinition:batch_setup(setup_moves, max_batch)` {#recipedefinition-batch_setup}

为配方配置固定准备耗时的批量合成模型（会覆盖先前设定的百分比折扣 `batch_discount`），使同一批次内的多件产出共同分摊一次前期准备工序耗时。

- **参数**
    - `setup_moves`（<code>integer</code>）— 整个批次共同分摊的准备工序工作量（单位：行动点 moves，非负整数）。
    - `max_batch`（<code>integer</code>，可选）— 可选的单次准备最多可覆盖的合成件数上限（正整数）；省略时不限制共享同一准备工序的批量上限。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:RecipeDefinition.book -->
#### `RecipeDefinition:book(item_id, skill_level, options)` {#recipedefinition-book}

登记一本收录了该配方的书籍物品，使角色在持有并达到相应主技能等级时能够从该书中查阅或习得此配方。

- **参数**
    - `item_id`（<code>string</code>）— 收录该配方的既有书籍物品类型 ID（非空字符串）。
    - `skill_level`（<code>integer</code>，可选）— 可选的从该书解锁此配方所需的主技能等级（`0` 到最高技能等级之间的整数，或 `-1`）；省略时采用书籍自身与配方的原生默认等级。
    - `options`（[<code>RecipeBookOptions</code>](class-index.md#recipebookoptions)，可选）— 可选的 `RecipeBookOptions` 配置表：可设置 `name`（该配方在此书中显示的别名，字符串或 `LocalizedText`）和 `hidden`（布尔值，是否在翻阅书籍配方列表时隐藏该条目，默认 `false`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:RecipeDefinition.byproduct -->
#### `RecipeDefinition:byproduct(item_id, count)` {#recipedefinition-byproduct}

为配方添加一种每次合成完成时随主产物一并产出的固定副产物（例如屠宰或烹饪后留下的骨头、空罐）。对同一 `item_id` 多次添加时，产出数量会累加。

- **参数**
    - `item_id`（<code>string</code>）— 副产物的物品类型 ID（非空字符串）。
    - `count`（<code>integer</code>）— 每完成一单位合成所附带产出的该副产物数量（正 32 位有符号整数）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:RecipeDefinition.byproducts_from_group -->
#### `RecipeDefinition:byproducts_from_group(item_group_id)` {#recipedefinition-byproducts_from_group}

指定一个原生物品组作为配方的随机副产物来源（重复设定会覆盖先前的副产物物品组）；每合成一单位产物时，引擎都会从该物品组中随机抽取一次副产物。

- **参数**
    - `item_group_id`（<code>string</code>）— 用于每次合成抽取副产物的原生物品组 ID（非空字符串）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:RecipeDefinition.camp_blueprint -->
#### `RecipeDefinition:camp_blueprint(options)` {#recipedefinition-camp_blueprint}

为配方附加原生派系营地（faction camp）建设升级蓝图，使其关联一个 `update_mapgen` 地图改造与营地能力令牌依赖。配方自身的产出令牌会被自动计入 `provides` 与 `excludes`（防止同一升级重复建造）；注意带 `parameter_labels` 参数化选项的蓝图必须依赖自动需求计算，不能同时手动指定 `needs` 或将 `check_needs` 设为 `false`。

- **参数**
    - `options`（[<code>CampBlueprintOptions</code>](services-npcs.md#campblueprintoptions)）— `CampBlueprintOptions` 配置表：必填 `update`（营地施工应用的原生 update-mapgen ID）；可选 `name`（升级显示名）、`resources`（完工后解锁的营地资源物品 ID 数组）、`provides`/`requires`/`excludes`（分别为完工新增、开工前置与互斥排斥的 `CampBlueprintToken` 数组）、`parameter_labels`（按 mapgen 参数名到候选值标签的嵌套表）、`needs`（显式施工需求 `CampBlueprintNeeds`，省略则由引擎按 mapgen 自动推算）及 `check_needs`（是否启用原生 mapgen 需求计算或校验，默认 `true`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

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
  -- 列表内为“或”关系：1 块废金属 或 1 块钢块均可制作
  recipe:component_any {
      { id = "scrap", count = 1 },
      { id = "steel_chunk", count = 1 },
  }
  ```

<!-- ccb-lua-function:RecipeDefinition.duration_moves -->
#### `RecipeDefinition:duration_moves(moves)` {#recipedefinition-duration_moves}

设置配方在计入技能速度、专长惩罚和批量折扣之前的基础制作耗时（单位为行动点 moves；标准速度下 `100` 行动点等于 `1` 秒/1 回合）。若配方包含 `step` 多阶段工序，最终总耗时将由各阶段推导。

- **参数**
    - `moves`（<code>integer</code>）— 非负整数表示的基础合成耗时（单位：行动点 moves；构造函数未指定时默认为 `100`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:RecipeDefinition.learn_automatically -->
#### `RecipeDefinition:learn_automatically(skill_id, level)` {#recipedefinition-learn_automatically}

为配方开启自动习得（自动将 `autolearn` 设为 `true`），并添加或更新一项自动学会该配方所需的技能等级条件。当角色满足所有已登记的自动习得技能等级时会自动掌握此配方。

- **参数**
    - `skill_id`（<code>string</code>）— 自动习得所需的原生技能 ID（非空字符串）。
    - `level`（<code>integer</code>）— 该技能需达到的最低等级（`0` 到引擎最高技能等级之间的整数）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:RecipeDefinition.learn_by_disassembly -->
#### `RecipeDefinition:learn_by_disassembly(skill_id, level)` {#recipedefinition-learn_by_disassembly}

添加或更新通过拆解目标成品来反推习得本合成配方所需的技能等级门槛。

- **参数**
    - `skill_id`（<code>string</code>）— 拆解领悟该配方时检查的原生技能 ID（非空字符串）。
    - `level`（<code>integer</code>）— 拆解者该项技能需达到的最低等级（`0` 到引擎最高技能等级之间的整数）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:RecipeDefinition.on_complete -->
#### `RecipeDefinition:on_complete(handler_id)` {#recipedefinition-on_complete}

绑定在合成圆满交付并结算完正面士气加成后触发的命名 Lua 完成回调函数。回调会收到 `{ recipe_id, character, batch }` 载荷表（`batch` 为本次实际完成的批量件数）；配合构造函数中的 `scripted_output = true` 可实现无固定产出物品、完全由脚本发放奖励的特殊配方。

- **参数**
    - `handler_id`（<code>string</code>）— 当前 Mod 通过 `ccb.runtime.handler` 注册的非空完成回调函数 ID。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:RecipeDefinition.proficiency -->
#### `RecipeDefinition:proficiency(proficiency_id, options)` {#recipedefinition-proficiency}

向配方追加一项关联的合成专长（proficiency），用于设定缺少该专长是否禁止制作、未掌握时的耗时倍率与技能惩罚，以及制作过程中练习该专长的速度与经验上限。

- **参数**
    - `proficiency_id`（<code>string</code>）— 已存在的原生专长 ID（非空字符串）。
    - `options`（[<code>RecipeProficiencyOptions</code>](class-index.md#recipeproficiencyoptions)，可选）— 可选的 `RecipeProficiencyOptions` 配置表：可指定 `required`（布尔值，为 `true` 时未掌握该专长则无法制作）、`time_multiplier`（缺失专长时的耗时乘数）、`skill_penalty`（缺失专长时的有效技能扣减）、`learning_time_multiplier`（专长熟练度获取速率乘数）及 `max_experience_turns`（通过本配方最多可积累的该专长练习回合上限）；省略时采用该专长定义的原生默认系数。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:RecipeDefinition.quality -->
#### `RecipeDefinition:quality(id, level, count)` {#recipedefinition-quality}

向配方追加一项必需的单一工具品质（tool quality）条件（例如需要 1 件切割等级达到 2 级的工具）。若允许在多种不同品质之间任选其一，请改用 `quality_any(choices)`。

- **参数**
    - `id`（<code>string</code>）— 原生工具品质 ID（非空字符串，例如 `'CUT'`、`'HAMMER'`、`'SCREW'` 等）。
    - `level`（<code>integer</code>）— 所需的最低工具品质等级（正 32 位有符号整数）。
    - `count`（<code>integer</code>）— 需同时提供满足该品质等级的独立工具件数（正 32 位有符号整数，通常为 `1`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:RecipeDefinition.quality_any -->
#### `RecipeDefinition:quality_any(choices)` {#recipedefinition-quality_any}

向配方追加一组可互换的工具品质需求，玩家只需满足传入列表中的任意一项工具品质条件即可通过该组校验。

- **参数**
    - `choices`（<code>RequirementQualityAlternative[]</code>）— `RequirementQualityAlternative` 组成的非空紧凑数组（1 起始）：每个元素必填工具品质 `id`，可选正整数品质等级 `level`（默认为 `1`）和所需工具件数 `count`（默认为 `1`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:RecipeDefinition.remove_result_flag -->
#### `RecipeDefinition:remove_result_flag(flag_id)` {#recipedefinition-remove_result_flag}

登记一个需要在合成产出的成品实例上自动剥离的物品标志（对应原生 `flags_to_delete`，例如为清洗或煮沸配方移除成品原本携带的 `'DIRTY'` 等标志）。

- **参数**
    - `flag_id`（<code>string</code>）— 要在合成产出的物品上移除的原生标志 ID（非空字符串）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:RecipeDefinition.requirement -->
#### `RecipeDefinition:requirement(requirement_id, multiplier)` {#recipedefinition-requirement}

引用一条外部可复用的原生合成需求集（`Requirement`），并按给定的倍数缩放其原料与充能消耗。若对同一 `requirement_id` 重复设定，新的乘数会覆盖先前的乘数。

- **参数**
    - `requirement_id`（<code>string</code>）— 已存在或同一事务中定义的原生 `Requirement` ID（非空字符串）。
    - `multiplier`（<code>integer</code>）— 需求数量与工具充能消耗的缩放倍数（正 32 位整数，例如 `2` 表示消耗双倍该需求集中的原料与工具充能）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:RecipeDefinition.requires_skill -->
#### `RecipeDefinition:requires_skill(id, level)` {#recipedefinition-requires_skill}

为配方添加或更新一项副技能（secondary skill）等级门槛（主技能由 `ccb.content.Recipe({ skill = ..., difficulty = ... })` 指定）。制作者必须同时满足主技能与所有副技能要求。

- **参数**
    - `id`（<code>string</code>）— 所需的原生副技能 ID（非空字符串）。
    - `level`（<code>integer</code>）— 该副技能需达到的最低等级整数。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:RecipeDefinition.requires_stat -->
#### `RecipeDefinition:requires_stat(name, minimum)` {#recipedefinition-requires_stat}

要求制作者的某项基础四维属性必须达到指定下限才能开始制作该配方；将 `minimum` 设为 `0` 可清除先前对该属性设定的要求。

- **参数**
    - `name`（<code>&quot;strength&quot;|&quot;dexterity&quot;|&quot;intelligence&quot;|&quot;perception&quot;</code>）— 原生基础属性名称字符串，仅限 `'strength'`（力量）、`'dexterity'`（敏捷）、`'intelligence'`（智力）或 `'perception'`（感知）。
    - `minimum`（<code>integer</code>）— 所需的最低属性值（非负 32 位整数）；传入 `0` 会移除该属性的门槛限制。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:RecipeDefinition.result_charges -->
#### `RecipeDefinition:result_charges(charges)` {#recipedefinition-result_charges}

显式覆盖单次合成产出的成品充能数或饮食份数（例如一次调配产出 10 发弹药或 4 份汤品），替代成品物品原型自身的默认初始充能。

- **参数**
    - `charges`（<code>integer</code>）— 单次合成产出的充能数或份数（正 32 位有符号整数）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:RecipeDefinition.step -->
#### `RecipeDefinition:step(options)` {#recipedefinition-step}

向多阶段配方按顺序追加一道合成工序（stage）。原料（components）与全局共享需求仍挂在根配方上，而引擎会根据所有已添加的工序自动汇总计算整个配方的总制作时长与体力消耗水平（并支持无人值守静置发酵或熬煮工序）。

- **参数**
    - `options`（[<code>RecipeStepOptions</code>](class-index.md#recipestepoptions)）— `RecipeStepOptions` 工序配置表：必填工序显示名 `name`（字符串或 `LocalizedText`）、批量折扣前的正整数耗时 `duration_moves` 与正浮点数体力强度乘数 `activity_level`；可选 `attention`（`'none'` 或允许离开静置推进的 `'unattended'`，默认 `'none'`）、无人值守截止时间 `max_time_turns` 与宽限期 `grace_period_turns` 及离开提示 `unattended_message`，还有本工序专属的 `batch`（批量折扣或准备耗时）、`tools`、`qualities`、`requirements` 与 `proficiencies`。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:RecipeDefinition.tool -->
#### `RecipeDefinition:tool(id, count, requirement)` {#recipedefinition-tool}

向配方追加一件在制作过程中必须持有或置于附近、但不会消耗充能也不会被销毁的工具需求。若需要消耗工具的电量或燃料充能，请改用 `tool_charges`。

- **参数**
    - `id`（<code>string</code>）— 工具物品类型 ID（当 `requirement` 为 `true` 时则为原生 `Requirement` 需求集 ID），必须为非空字符串。
    - `count`（<code>integer</code>）— 所需同时具备的该工具实例件数（正 32 位有符号整数；工具在制作完成后保留）。
    - `requirement`（<code>boolean</code>，可选）— 可选布尔值：设为 `true` 时将 `id` 作为可复用的原生 `Requirement` ID（按 `LIST` 展开替代工具列表）解析；省略或为 `false` 时按单个物品类型 ID 解析。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:RecipeDefinition.tool_any -->
#### `RecipeDefinition:tool_any(choices)` {#recipedefinition-tool_any}

给配方添加一组“任选其一”的工具选项（`count` 与 `charges` 不能同时填写）。

- **参数**
    - `choices`（<code>RecipeToolAlternative[]</code>）— 工具选项数组，最多 128 项。
- **返回值**
    - 返回自身以便链式调用。
- **常见用法**（任选一种敲击工具）

  ```lua
  -- 拥有锤子或石头其一即可作为工具（count 表示不消耗耐久电量）
  recipe:tool_any {
      { id = "hammer", count = 1 },
      { id = "rock", count = 1 },
  }
  ```

<!-- ccb-lua-function:RecipeDefinition.tool_charges -->
#### `RecipeDefinition:tool_charges(id, charges, requirement)` {#recipedefinition-tool_charges}

向配方追加一项在制作过程中需要实际消耗指定数量充能（如电池电量、焊接燃气、针线线材或火源充能）的工具需求。

- **参数**
    - `id`（<code>string</code>）— 带充能的工具物品类型 ID（当 `requirement` 为 `true` 时则为原生 `Requirement` 需求集 ID），必须为非空字符串。
    - `charges`（<code>integer</code>）— 制作一份配方所消耗的工具充能点数（正 32 位有符号整数）。
    - `requirement`（<code>boolean</code>，可选）— 可选布尔值：设为 `true` 时将 `id` 作为可复用的原生 `Requirement` ID（按 `LIST` 展开并乘算充能）解析；省略或为 `false` 时按单个工具物品类型 ID 解析。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

### 怪物构建器 · `MonsterDefinition` {#monsterdefinition}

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

为该怪物添加一种会激怒它、提升其愤怒值（攻击欲望）的 AI 感知触发条件。重复添加同一触发器会自动去重；若使用了 `copy_from`，新触发器会并入继承的激怒触发集合。

- **参数**
    - `trigger`（<code>&#x27;STALK&#x27;|&#x27;PLAYER_WEAK&#x27;|&#x27;PLAYER_CLOSE&#x27;|&#x27;HOSTILE_SEEN&#x27;|&#x27;HURT&#x27;|&#x27;FIRE&#x27;|&#x27;FRIEND_DIED&#x27;|&#x27;FRIEND_ATTACKED&#x27;|&#x27;SOUND&#x27;|&#x27;PLAYER_NEAR_BABY&#x27;|&#x27;MATING_SEASON&#x27;|&#x27;BRIGHT_LIGHT&#x27;</code>）— 原生怪物情绪触发器枚举字符串，可选值包括 `'STALK'`（潜行跟踪）、`'PLAYER_WEAK'`（发现虚弱敌对目标）、`'PLAYER_CLOSE'`（敌对目标靠近）、`'HOSTILE_SEEN'`（目击敌对目标）、`'HURT'`（自身受伤）、`'FIRE'`（附近有火）、`'FRIEND_DIED'`（同伴死亡）、`'FRIEND_ATTACKED'`（同伴遇袭）、`'SOUND'`（听到声响）、`'PLAYER_NEAR_BABY'`（玩家靠近幼崽）、`'MATING_SEASON'`（发情季节）或 `'BRIGHT_LIGHT'`（处于强光下）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:MonsterDefinition.armor -->
#### `MonsterDefinition:armor(damage_type, amount)` {#monsterdefinition-armor}

设置该怪物对指定伤害类型的基础护甲抗性数值。对同一伤害类型重复设置会覆盖先前的数值；若怪物通过 `copy_from` 继承，只要配置过至少一项 `armor`，就会清空父原型的护甲表并仅保留当前构建器声明的抗性。

- **参数**
    - `damage_type`（<code>string</code>）— 已存在或同一事务中定义的伤害类型（`DamageType`）ID 字符串，不能为空。
    - `amount`（<code>number</code>）— 对应伤害类型的护甲减伤数值，必须为非负有限浮点数（`>= 0`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:MonsterDefinition.attack -->
#### `MonsterDefinition:attack(attack_id, cooldown)` {#monsterdefinition-attack}

按声明顺序为该怪物挂载一项特殊攻击（`MonsterAttack`），同一怪物定义内每个 `attack_id` 只能挂载一次。若怪物通过 `copy_from` 继承，只要挂载了至少一项特殊攻击，就会清空并替换从父原型继承的全部特殊攻击列表。

- **参数**
    - `attack_id`（<code>string</code>）— 已存在或同一事务中定义的怪物特殊攻击（`MonsterAttack`）唯一 ID 字符串，不可在同一怪物上重复添加。
    - `cooldown`（<code>number</code>，可选）— 可选的冷却回合数覆盖值，必须为非负有限数值（`>= 0`）；省略时保留该 `MonsterAttack` 原型自身的默认冷却时间。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:MonsterDefinition.category -->
#### `MonsterDefinition:category(category)` {#monsterdefinition-category}

为该怪物添加一个分类标签（例如 `"CLASSIC"` 或 `"WILDLIFE"`），供世界黑名单按类别过滤怪物或供特定武器效果（如鞭类弹药安抚野生动物）识别。重复标签会自动去重，使用 `copy_from` 时与父原型的分类集合合并。

- **参数**
    - `category`（<code>string</code>）— 非空的原生怪物分类标签字符串（如 `"CLASSIC"`、`"WILDLIFE"`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:MonsterDefinition.emission -->
#### `MonsterDefinition:emission(emission_id, interval_turns)` {#monsterdefinition-emission}

配置该怪物在存活期间按固定回合间隔在周围释放指定场地散发物（`Emission`，如毒雾、酸液或烟尘）。对同一 `emission_id` 重复配置会覆盖其触发间隔；继承父原型时会在原有散发映射上追加或更新。

- **参数**
    - `emission_id`（<code>string</code>）— 已存在或同一事务中定义的散发配置（`Emission`）ID 字符串。
    - `interval_turns`（<code>integer</code>）— 每次触发散发的间隔回合数，必须为原生 32 位正整数（`> 0`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:MonsterDefinition.fear_trigger -->
#### `MonsterDefinition:fear_trigger(trigger)` {#monsterdefinition-fear_trigger}

为该怪物添加一种会引发恐惧、降低士气并促使其逃跑的 AI 感知触发条件。重复添加同一触发器会自动去重；使用 `copy_from` 时会并入父原型原有的恐惧触发集合。

- **参数**
    - `trigger`（<code>&#x27;STALK&#x27;|&#x27;PLAYER_WEAK&#x27;|&#x27;PLAYER_CLOSE&#x27;|&#x27;HOSTILE_SEEN&#x27;|&#x27;HURT&#x27;|&#x27;FIRE&#x27;|&#x27;FRIEND_DIED&#x27;|&#x27;FRIEND_ATTACKED&#x27;|&#x27;SOUND&#x27;|&#x27;PLAYER_NEAR_BABY&#x27;|&#x27;MATING_SEASON&#x27;|&#x27;BRIGHT_LIGHT&#x27;</code>）— 原生怪物情绪触发器枚举字符串，取值范围与 `anger_trigger` 相同（`'STALK'`、`'PLAYER_WEAK'`、`'PLAYER_CLOSE'`、`'HOSTILE_SEEN'`、`'HURT'`、`'FIRE'`、`'FRIEND_DIED'`、`'FRIEND_ATTACKED'`、`'SOUND'`、`'PLAYER_NEAR_BABY'`、`'MATING_SEASON'` 或 `'BRIGHT_LIGHT'`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:MonsterDefinition.flag -->
#### `MonsterDefinition:flag(flag_id)` {#monsterdefinition-flag}

为该怪物添加一个怪物特性标志（`MonsterFlag`），控制感官、移动、免疫或特殊行为。注意：`GEN_DORMANT` 仅在全局数据初次定型阶段生成休眠伪怪物模板，不支持在平台内容事务中动态应用或安全回滚，因此切勿在此传入 `GEN_DORMANT`。

- **参数**
    - `flag_id`（<code>string</code>）— 已存在或同一事务中定义的 `MonsterFlag` ID 字符串（非空，且不可使用非事务安全的 `GEN_DORMANT`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:MonsterDefinition.goal -->
#### `MonsterDefinition:goal(behavior_id)` {#monsterdefinition-goal}

按声明顺序为该怪物的行为树追加一个 AI 行为目标节点（`Behavior`）。同一怪物定义内每个 `behavior_id` 必须唯一，重复添加相同 ID 会抛出错误。

- **参数**
    - `behavior_id`（<code>string</code>）— 已存在或同一事务中定义的行为节点（`Behavior`）ID 字符串，不能为空且在当前怪物中不可重复。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:MonsterDefinition.ignore_scent -->
#### `MonsterDefinition:ignore_scent(scent_id)` {#monsterdefinition-ignore_scent}

将该气味类型加入怪物的忽略列表，使怪物在气味追踪时无视该类气味轨迹。重复 ID 会自动去重，并在 `copy_from` 继承时并入父原型的忽略集合。

- **参数**
    - `scent_id`（<code>string</code>）— 已存在或同一事务中定义的气味类型（`ScentType`）ID 字符串。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:MonsterDefinition.material -->
#### `MonsterDefinition:material(material_id, portions)` {#monsterdefinition-material}

设置构成该怪物躯体的材质及其比重份数。对同一 `material_id` 重复设置会覆盖其份数；若通过 `copy_from` 继承，配置任意材质都会整体替换父原型的材质表；若未继承且未声明任何材质，引擎默认赋予 1 份 `flesh`（血肉）。

- **参数**
    - `material_id`（<code>string</code>）— 已存在或同一事务中定义的材质（`Material`）ID 字符串。
    - `portions`（<code>integer</code>，可选）— 可选的正整数材质占比份数（`> 0`，需在原生 32 位整数范围内）；省略时默认为 `1`。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:MonsterDefinition.melee_damage -->
#### `MonsterDefinition:melee_damage(damage_type, amount, armor_penetration)` {#monsterdefinition-melee_damage}

配置该怪物普通近战攻击附带的指定类型伤害与护甲穿透（叠加在 `melee_dice` / `melee_sides` 基础钝击骰之外）。对同一伤害类型重复设置会覆盖旧值；若通过 `copy_from` 继承，配置任意 `melee_damage` 会清空并替换父原型的附加近战伤害表。

- **参数**
    - `damage_type`（<code>string</code>）— 已存在或同一事务中定义的伤害类型（`DamageType`）ID 字符串。
    - `amount`（<code>number</code>）— 附加的该类型基础伤害值，必须为非负有限数值（`>= 0`）。
    - `armor_penetration`（<code>number</code>，可选）— 可选的固定护甲穿透值，必须为非负有限数值（`>= 0`）；省略时默认为 `0`。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:MonsterDefinition.on_attack -->
#### `MonsterDefinition:on_attack(handler_id)` {#monsterdefinition-on_attack}

为该怪物的特殊攻击绑定成功执行后的 Lua 结果回调，回调函数会收到 `MonsterAttackResultPayload`（近战特殊攻击传入护甲与格挡后的实际 `total_damage`，非近战特殊攻击传入 `-1`）。注意：尽管当前 `.d.lua` 类型声明仅标注了 `handler_id`，底层 C++ `sol2` 绑定签名为 `(attack_id, handler_id)`，实际绑定时需先传入特殊攻击 ID 再传入已注册的处理器名称（或者对近战特殊攻击直接在 `MonsterAttackDefinition:on_hit(handler_id)` 上注册）。

- **参数**
    - `handler_id`（<code>string</code>）— 当前 Mod 运行时中已注册的命名 Lua 回调处理器 ID（接收 `MonsterAttackResultPayload`）；注意底层 C++ 绑定要求在其前面提供对应的特殊攻击 `attack_id` 字符串参数。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:MonsterDefinition.on_death -->
#### `MonsterDefinition:on_death(handler_id)` {#monsterdefinition-on_death}

绑定该怪物死亡时触发的命名 Lua 回调处理器，多次设置会以最后一次为准（也会覆盖构造函数 `options.on_death`）。回调触发时会收到包含怪物类型 ID、死亡坐标、击杀者句柄以及读取遗留数值变量的 `get_number(key)` 闭包的 `CcbMonsterDefinitionDeathPayload`。

- **参数**
    - `handler_id`（<code>string</code>）— 当前 Mod 中已注册的非空命名处理器 ID 字符串，用于接收 `CcbMonsterDefinitionDeathPayload`（回调内死亡怪物本身不可再传给仅接受存活生物的服务接口）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:MonsterDefinition.placate_trigger -->
#### `MonsterDefinition:placate_trigger(trigger)` {#monsterdefinition-placate_trigger}

为该怪物添加一种能够安抚它、降低其愤怒值的 AI 感知触发条件。重复添加同一触发器会自动去重；使用 `copy_from` 时会并入父原型的安抚触发集合。

- **参数**
    - `trigger`（<code>&#x27;STALK&#x27;|&#x27;PLAYER_WEAK&#x27;|&#x27;PLAYER_CLOSE&#x27;|&#x27;HOSTILE_SEEN&#x27;|&#x27;HURT&#x27;|&#x27;FIRE&#x27;|&#x27;FRIEND_DIED&#x27;|&#x27;FRIEND_ATTACKED&#x27;|&#x27;SOUND&#x27;|&#x27;PLAYER_NEAR_BABY&#x27;|&#x27;MATING_SEASON&#x27;|&#x27;BRIGHT_LIGHT&#x27;</code>）— 原生怪物情绪触发器枚举字符串，取值范围与 `anger_trigger` 相同（`'STALK'`、`'PLAYER_WEAK'`、`'PLAYER_CLOSE'`、`'HOSTILE_SEEN'`、`'HURT'`、`'FIRE'`、`'FRIEND_DIED'`、`'FRIEND_ATTACKED'`、`'SOUND'`、`'PLAYER_NEAR_BABY'`、`'MATING_SEASON'` 或 `'BRIGHT_LIGHT'`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:MonsterDefinition.regeneration_modifier -->
#### `MonsterDefinition:regeneration_modifier(effect_id, amount)` {#monsterdefinition-regeneration_modifier}

配置当该怪物身上带有指定状态效果时，对其每回合生命再生量（`regenerates`）施加的加减修正。正数可在特定状态下加速回血，负数可抑制甚至抵消再生（例如着火 `onfire` 时设为负值停止再生，最终每回合实际再生量下限截断为 `0`）；对同一 `effect_id` 重复设置会覆盖旧值。

- **参数**
    - `effect_id`（<code>string</code>）— 已存在或同一事务中定义的状态效果类型（`EffectType`）ID 字符串。
    - `amount`（<code>integer</code>）— 带有该效果时每回合增减的生命值整数（有符号原生 32 位整数，正数为额外回血，负数为扣减再生速率）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:MonsterDefinition.species -->
#### `MonsterDefinition:species(species_id)` {#monsterdefinition-species}

将该怪物归入指定物种（`Species`），使其在定型时自动继承该物种定义的标志、流血场地以及情绪触发器。可多次调用以赋予多重物种身份，重复 ID 自动去重。

- **参数**
    - `species_id`（<code>string</code>）— 已存在或同一事务中定义的物种（`Species`）ID 字符串。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:MonsterDefinition.starting_ammo -->
#### `MonsterDefinition:starting_ammo(item_id, amount)` {#monsterdefinition-starting_ammo}

配置该怪物生成时随身携带的初始弹药种类与数量，供其远程或投射类特殊攻击消耗，并在死亡时按剩余量参与掉落。对同一 `item_id` 重复设置会覆盖先前的数量。

- **参数**
    - `item_id`（<code>string</code>）— 已存在或同一事务中定义的弹药/物品（`Item`）ID 字符串。
    - `amount`（<code>integer</code>）— 生成时携带的初始数量，必须为原生 32 位正整数（`> 0`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:MonsterDefinition.track_scent -->
#### `MonsterDefinition:track_scent(scent_id)` {#monsterdefinition-track_scent}

将该气味类型加入怪物的追踪列表，使具备嗅觉能力的怪物能够循着该类气味云追踪目标。重复 ID 自动去重，使用 `copy_from` 时会并入继承的追踪集合。

- **参数**
    - `scent_id`（<code>string</code>）— 已存在或同一事务中定义的气味类型（`ScentType`）ID 字符串。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:MonsterDefinition.weakpoint_family -->
#### `MonsterDefinition:weakpoint_family(proficiency, options)` {#monsterdefinition-weakpoint_family}

为该怪物关联一个基于解剖/战斗专长（`Proficiency`）的弱点族，使拥有或缺乏对应专长的攻击者在命中弱点时获得修正。若多次使用相同的弱点族 ID（默认等于 `proficiency`），旧条目会被移除并把新配置移至弱点族顺序末尾。

- **参数**
    - `proficiency`（<code>string</code>）— 已存在或同一事务中定义的专长（`Proficiency`）ID 字符串。
    - `options`（[<code>MonsterWeakpointFamilyOptions</code>](class-index.md#monsterweakpointfamilyoptions)，可选）— 可选的 `MonsterWeakpointFamilyOptions` 配置表：可指定 `id`（弱点族唯一标识，默认使用 `proficiency`）、`bonus`（攻击者掌握该专长时的弱点命中加成浮点数，省略则用专长默认值）和 `penalty`（未掌握该专长时的惩罚浮点数，省略则用专长默认值）；整个表省略时全部采用专长默认参数。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:MonsterDefinition.weakpoint_set -->
#### `MonsterDefinition:weakpoint_set(set_id)` {#monsterdefinition-weakpoint_set}

按声明顺序为该怪物挂载一个弱点集合（`WeakpointSet`），用于在受击时按覆盖权重抽取弱点部位与护甲倍率。同一怪物定义内每个 `set_id` 不可重复添加。

- **参数**
    - `set_id`（<code>string</code>）— 已存在或同一事务中定义的弱点集合（`WeakpointSet`）ID 字符串，在当前怪物定义中必须唯一。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

### 状态效果类型构建器 · `EffectTypeDefinition` {#effecttypedefinition}

<!-- ccb-lua-class:EffectTypeDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2542</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2542)

状态效果类型（`effect_type`）的内容定义构建器，由 `content.EffectType(options)` 创建或通过 `content.edit_effect_type(id)` 在同一事务内编辑。Mod 作者可用它按强度等级逐层配置效果名称、常规与受抵抗描述、施加/衰减提示消息、免疫与抗性条件、相互驱散或阻断关系，以及属性修正、维生素代谢、肢体评分、致死判定和附魔。构建完成后通过 `content.add`、`content.upsert` 或支持跨 Mod 按加载顺序覆盖的 `content.upsert_effect_type` 提交注册。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (23):**

<!-- ccb-lua-function:EffectTypeDefinition.apply_message -->
#### `EffectTypeDefinition:apply_message(text, rating)` {#effecttypedefinition-apply_message}

从强度 1 开始，按调用顺序依次追加各强度等级在效果施加时向玩家展示的提示消息与色彩评级。一旦通过该方法追加了至少一条消息，该序列将完全取代构造函数 `options.apply_message` 与 `options.rating` 中的单条配置。

- **参数**
    - `text`（<code>string|LocalizedText</code>）— 面向玩家的施加提示文本，支持普通字符串或 `LocalizedText` 本地化文本对象。
    - `rating`（<code>&#x27;neutral&#x27;|&#x27;good&#x27;|&#x27;bad&#x27;|&#x27;mixed&#x27;</code>）— 消息提示的情感/严重度色彩评级：`'neutral'`（中性提示）、`'good'`（正面增益）、`'bad'`（负面警告）或 `'mixed'`（混合效果）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:EffectTypeDefinition.blocks_effect -->
#### `EffectTypeDefinition:blocks_effect(id)` {#effecttypedefinition-blocks_effect}

声明当目标处于本效果影响下时，阻止指定的另一种状态效果被施加到该目标身上。该引用在事务提交时会校验目标效果必须已存在或在同一事务中定义。

- **参数**
    - `id`（<code>string</code>）— 被阻断的目标状态效果（`EffectType`）ID 字符串，必须是原生已注册或同一事务中定义的效果。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:EffectTypeDefinition.blocks_optional_effect -->
#### `EffectTypeDefinition:blocks_optional_effect(id)` {#effecttypedefinition-blocks_optional_effect}

按可选跨 Mod 引用方式阻断指定的状态效果：若提供该效果的外部可选 Mod 已启用则正常阻止其施加，若该效果在当前世界未定义也不会触发校验报错。适合编写与其他可选 Mod 的软兼容联动。

- **参数**
    - `id`（<code>string</code>）— 目标原生或外部可选 Mod 提供的状态效果 ID 字符串（不能为空；若对应效果未加载则自动忽略）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:EffectTypeDefinition.death_chance -->
#### `EffectTypeDefinition:death_chance(options)` {#effecttypedefinition-death_chance}

从强度 1 开始按顺序追加一个强度层级的常规致死率掷骰配置（对角色与怪物均生效），超出列表长度的高强度等级会复用最后一项。若效果被目标抵抗（`reduced`），引擎改用独立的受抵抗致死序列掷骰；若从未填写受抵抗致死字段，则抵抗状态直接跳过致死判定。不可与 `monster_death_chance` 在同一效果中混用。

- **参数**
    - `options`（[<code>EffectDeathChanceOptions</code>](class-index.md#effectdeathchanceoptions)）— `EffectDeathChanceOptions` 配置表：`numerator` 为致死概率分子（原生 32 位整数，`<= 0` 时禁用该强度的致死掷骰），`denominator` 为正整数概率分母（`> 0`）；可选同时提供 `resisted_numerator` 与 `resisted_denominator`（必须成对提供或同时省略）以向受抵抗致死序列追加条目。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:EffectTypeDefinition.decay_message -->
#### `EffectTypeDefinition:decay_message(text, rating)` {#effecttypedefinition-decay_message}

按强度从 1 递增的顺序，追加当本效果从更高强度自然衰减回落至该强度等级时向玩家显示的提示消息与色彩评级（第 1 次调用对应回落到强度 1，第 2 次对应回落到强度 2，以此类推）。

- **参数**
    - `text`（<code>string|LocalizedText</code>）— 衰减至对应强度时显示的文本，支持普通字符串或 `LocalizedText` 本地化文本对象。
    - `rating`（<code>&#x27;neutral&#x27;|&#x27;good&#x27;|&#x27;bad&#x27;|&#x27;mixed&#x27;</code>）— 消息色彩评级，取值为 `'neutral'`、`'good'`、`'bad'` 或 `'mixed'`。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:EffectTypeDefinition.description -->
#### `EffectTypeDefinition:description(text)` {#effecttypedefinition-description}

向效果描述列表末尾追加一个强度等级的详情描述文本。若构造函数 `options.description` 已提供了强度 1 的描述，则首次调用本方法对应强度 2；若构造函数省略了 `description`，则首次调用对应强度 1（当开启 `part_descriptions = true` 时，文本中的 `%s` 会被替换为受影响身体部位名称）。

- **参数**
    - `text`（<code>string|LocalizedText</code>）— 对应强度等级的状态详情描述，支持普通字符串或 `LocalizedText` 本地化文本对象。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:EffectTypeDefinition.enchantment -->
#### `EffectTypeDefinition:enchantment(id)` {#effecttypedefinition-enchantment}

按声明顺序为本效果追加一个激活期间赋予宿主的附魔（`Enchantment`）。列表保留完整声明顺序且不去重，重复传入同一附魔 ID 会按重复次数生效。

- **参数**
    - `id`（<code>string</code>）— 已存在或同一事务中定义的附魔（`Enchantment`）非空 ID 字符串。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:EffectTypeDefinition.flag -->
#### `EffectTypeDefinition:flag(id)` {#effecttypedefinition-flag}

为本状态效果添加一个原生效果标志（自动去重），用于启用特定的底层结算行为。例如添加 `"EFFECT_LIMB_SCORE_MOD"` 或 `"EFFECT_LIMB_SCORE_MOD_LOCAL"` 可分别让 `limb_score` 修正按全局或受影响肢体局部生效。

- **参数**
    - `id`（<code>string</code>）— 非空的效果标志（JsonFlag / 原生效果标志）ID 字符串。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:EffectTypeDefinition.immune_bodypart_flag -->
#### `EffectTypeDefinition:immune_bodypart_flag(id)` {#effecttypedefinition-immune_bodypart_flag}

添加一个赋予身体部位局部免疫的标志 ID（自动去重）。当本效果尝试施加到具体身体部位时，任何带有该标志的部位都会直接免疫本效果。

- **参数**
    - `id`（<code>string</code>）— 非空的身体部位角色标志（`json_character_flag`）ID 字符串。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:EffectTypeDefinition.immune_character_flag -->
#### `EffectTypeDefinition:immune_character_flag(id)` {#effecttypedefinition-immune_character_flag}

添加一个赋予角色全局免疫的标志 ID（自动去重）。只要目标角色通过突变、生化插件或附魔拥有该标志，就完全无法被施加本效果。

- **参数**
    - `id`（<code>string</code>）— 非空的角色标志（`json_character_flag`）ID 字符串。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:EffectTypeDefinition.limb_score -->
#### `EffectTypeDefinition:limb_score(score_id, options)` {#effecttypedefinition-limb_score}

为本效果追加一条原生肢体能力评分（`LimbScore`，如抓握、平衡、操纵或视觉等）的乘算修正。需配合 `:flag("EFFECT_LIMB_SCORE_MOD")`（对全身肢体全局生效）或 `:flag("EFFECT_LIMB_SCORE_MOD_LOCAL")`（仅对挂载该效果的身体部位局部生效）以启用引擎结算与界面显示。

- **参数**
    - `score_id`（<code>string</code>）— 已存在或同一事务中定义的肢体评分（`LimbScore`）ID 字符串。
    - `options`（[<code>EffectLimbScoreOptions</code>](class-index.md#effectlimbscoreoptions)）— `EffectLimbScoreOptions` 配置表：`multiplier` 为强度 1 时的基础乘数（默认 `1.0`），`per_intensity` 为强度每超过 1 级叠加到乘数上的增量（默认 `0.0`），`resisted_multiplier` 与 `resisted_per_intensity` 为效果被抵抗时的对应值（省略时分别默认继承 `multiplier` 与 `per_intensity`）。所有数值须在原生单精度浮点数有限范围内。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:EffectTypeDefinition.miss_message -->
#### `EffectTypeDefinition:miss_message(text, weight)` {#effecttypedefinition-miss_message}

为本效果追加一条角色在近战攻击失手时可能抽中显示的失手原因文本及其随机权重。

- **参数**
    - `text`（<code>string|LocalizedText</code>）— 近战未命中时展示给玩家的原因文本，支持普通字符串或 `LocalizedText` 本地化文本对象。
    - `weight`（<code>integer</code>）— 抽取该提示的非负原生 32 位整数权重（`>= 0`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:EffectTypeDefinition.modifier -->
#### `EffectTypeDefinition:modifier(kind, action, options)` {#effecttypedefinition-modifier}

配置本效果在指定生理/战斗维度（`kind`）与结算槽位（`action`）上的数值修正公式（包含强度 1 基础值、每级额外强度增量，以及被抵抗时的对应值）。对同一 `(kind, action)` 组合重复配置会覆盖先前的设定。

- **参数**
    - `kind`（<code>&#x27;pain&#x27;|&#x27;cough&#x27;|&#x27;hurt&#x27;|&#x27;strength&#x27;|&#x27;dexterity&#x27;|&#x27;perception&#x27;|&#x27;intelligence&#x27;|&#x27;speed&#x27;|&#x27;health&#x27;|&#x27;health_modifier&#x27;|&#x27;sleepiness&#x27;|&#x27;painkiller&#x27;|&#x27;radiation&#x27;|&#x27;vomiting&#x27;|&#x27;healing&#x27;|&#x27;healing_head&#x27;|&#x27;healing_torso&#x27;|&#x27;dodge&#x27;|&#x27;hit&#x27;|&#x27;bash&#x27;|&#x27;cut&#x27;|&#x27;stamina&#x27;|&#x27;stimulant&#x27;|&#x27;perspiration&#x27;|&#x27;hunger&#x27;|&#x27;thirst&#x27;|&#x27;focus&#x27;|&#x27;sensitivity&#x27;|&#x27;blood_pressure&#x27;|&#x27;heart_rate&#x27;|&#x27;respiratory_rate&#x27;|&#x27;sleep&#x27;|&#x27;size&#x27;</code>）— 受修正的原生属性或生理效应种类，可选值包括基础与战斗属性（`'strength'`、`'dexterity'`、`'perception'`、`'intelligence'`、`'speed'`、`'dodge'`、`'hit'`、`'bash'`、`'cut'`、`'size'`）、治疗速率（`'healing'`、`'healing_head'`、`'healing_torso'`）、突发症状（`'cough'`、`'vomiting'`）以及周期性生理指标（`'pain'`、`'hurt'`、`'health'`、`'health_modifier'`、`'sleepiness'`、`'painkiller'`、`'radiation'`、`'stamina'`、`'stimulant'`、`'perspiration'`、`'hunger'`、`'thirst'`、`'focus'`、`'sensitivity'`、`'blood_pressure'`、`'heart_rate'`、`'respiratory_rate'`、`'sleep'`）。
    - `action`（<code>&#x27;amount&#x27;|&#x27;minimum&#x27;|&#x27;maximum&#x27;|&#x27;minimum_value&#x27;|&#x27;maximum_value&#x27;|&#x27;chance_numerator&#x27;|&#x27;chance_denominator&#x27;|&#x27;tick&#x27;</code>）— 修正作用的结算槽位（`'amount'`、`'minimum'`、`'maximum'`、`'minimum_value'`、`'maximum_value'`、`'chance_numerator'`、`'chance_denominator'` 或 `'tick'`）。注意约束：基础/战斗属性与三类 `healing*` 仅允许 `'amount'`；`'cough'` 与 `'vomiting'` 仅允许 `'chance_numerator'`、`'chance_denominator'` 和 `'tick'`；`'minimum_value'` 仅适用于健康、困倦、兴奋剂、出汗、饥渴、专注、敏感度及心肺血压指标；`'hurt'` 与 `'sleep'` 不支持 `'maximum_value'`。
    - `options`（[<code>EffectModifierOptions</code>](class-index.md#effectmodifieroptions)）— `EffectModifierOptions` 配置表：`base`（强度 1 基础值）、`per_intensity`（每超出强度 1 一级增加的数值）、`resisted_base`（被抵抗时的基础值）与 `resisted_per_intensity`（被抵抗时的每级增量），省略的字段均默认为 `0`，所有数值必须为有限浮点数。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:EffectTypeDefinition.monster_death_chance -->
#### `EffectTypeDefinition:monster_death_chance(numerator, denominator)` {#effecttypedefinition-monster_death_chance}

从强度 1 开始按顺序追加仅对怪物生效的致死率掷骰（超出列表长度的更高强度复用最后一项）。任何角色（玩家与 NPC）以及处于受抵抗状态的怪物都会自动跳过该掷骰；不可与通用致死率 `death_chance` 在同一效果定义中混用。

- **参数**
    - `numerator`（<code>integer</code>）— 致死概率分子，必须为原生 32 位整数（`<= 0` 时该强度不触发致死）。
    - `denominator`（<code>integer</code>）— 致死概率分母，必须为原生 32 位正整数（`> 0`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:EffectTypeDefinition.name -->
#### `EffectTypeDefinition:name(text)` {#effecttypedefinition-name}

向效果名称列表末尾追加一个强度等级的显示名称。若构造函数 `options.name` 已提供了强度 1 的名称，则首次调用本方法对应强度 2；若构造函数未传 `name`，则首次调用对应强度 1（传入空字符串可在界面隐藏该强度的名称条目）。

- **参数**
    - `text`（<code>string|LocalizedText</code>）— 对应强度等级的显示名称，支持普通字符串或 `LocalizedText` 本地化文本对象。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:EffectTypeDefinition.on_hit_effect_duration -->
#### `EffectTypeDefinition:on_hit_effect_duration(effect_id, multiplier, same_body_part)` {#effecttypedefinition-on_hit_effect_duration}

配置当宿主在受击结算中被原生受击逻辑施加指定状态效果（`effect_id`）时，按乘数缩放那次新施加效果的持续时间。若宿主身上同时存在多个匹配的持续时间缩放源，各乘数会累乘计算。

- **参数**
    - `effect_id`（<code>string</code>）— 被缩放持续时间的目标状态效果（`EffectType`）ID 字符串，须已存在或在同一事务中定义。
    - `multiplier`（<code>number</code>）— 持续时间缩放乘数，必须为原生单精度范围内的有限浮点数。
    - `same_body_part`（<code>boolean</code>，可选）— 可选布尔值：设为 `true` 时要求本源效果必须位于正被击中的同一身体部位才生效；省略时默认为 `false`（宿主身上任意部位带有本效果均生效）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:EffectTypeDefinition.reduced_description -->
#### `EffectTypeDefinition:reduced_description(text)` {#effecttypedefinition-reduced_description}

从强度 1 开始按调用顺序追加当目标抵抗本效果（即满足 `resist_trait` 或 `resist_effect`）时展示的受抵抗状态描述。若未通过本方法添加任何受抵抗描述，引擎在受抵抗状态下会自动回退使用常规的 `description` 序列。

- **参数**
    - `text`（<code>string|LocalizedText</code>）— 受抵抗状态下对应强度等级的描述文本，支持普通字符串或 `LocalizedText` 本地化文本对象。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:EffectTypeDefinition.removes_effect -->
#### `EffectTypeDefinition:removes_effect(id)` {#effecttypedefinition-removes_effect}

按声明顺序追加一个会被本效果自动驱散/移除的目标状态效果。事务提交时会严格校验被移除的效果 ID 必须已存在或在同一事务中定义。

- **参数**
    - `id`（<code>string</code>）— 需要驱散的目标状态效果（`EffectType`）ID 字符串，必须是已注册或同事务内定义的效果。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:EffectTypeDefinition.removes_optional_effect -->
#### `EffectTypeDefinition:removes_optional_effect(id)` {#effecttypedefinition-removes_optional_effect}

按声明顺序追加一个可选跨 Mod 驱散的状态效果：当对应效果在当前启用的 Mod 集合中存在时予以移除，不存在时静默跳过而不报校验错误。

- **参数**
    - `id`（<code>string</code>）— 目标原生或外部可选 Mod 提供的状态效果 ID 字符串（不能为空；若对应效果未加载则不产生任何驱散动作）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:EffectTypeDefinition.resist_effect -->
#### `EffectTypeDefinition:resist_effect(id)` {#effecttypedefinition-resist_effect}

声明当目标身上同时带有指定的另一种状态效果时，对本效果获得抵抗状态（自动切换为 `reduced_description` 及各项 `resisted_*` 削弱后数值）。事务提交时会校验该效果 ID 必须存在。

- **参数**
    - `id`（<code>string</code>）— 提供抗性的状态效果（`EffectType`）ID 字符串，须已存在或在同一事务中定义。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:EffectTypeDefinition.resist_optional_effect -->
#### `EffectTypeDefinition:resist_optional_effect(id)` {#effecttypedefinition-resist_optional_effect}

按可选跨 Mod 引用方式声明提供抗性的状态效果：当目标带有该效果时触发抵抗数值；若提供该效果的外部可选 Mod 未启用，不会引发校验失败，也不会赋予抗性。

- **参数**
    - `id`（<code>string</code>）— 原生或外部可选 Mod 提供的状态效果 ID 字符串（不能为空）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:EffectTypeDefinition.resist_trait -->
#### `EffectTypeDefinition:resist_trait(id)` {#effecttypedefinition-resist_trait}

添加一个可抵抗本效果的特质/突变（`Mutation` / `trait`）ID（自动去重）。拥有该特质的目标在承受本效果时会进入受抵抗状态，改用削弱后的 `resisted_*` 修正值与 `reduced_description`。

- **参数**
    - `id`（<code>string</code>）— 非空的原生或 Mod 特质/突变 ID 字符串。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:EffectTypeDefinition.vitamin -->
#### `EffectTypeDefinition:vitamin(vitamin_id, options)` {#effecttypedefinition-vitamin}

为本效果追加一条维生素增减速率与吸收率修正规则；针对同一种维生素多次追加的规则会按声明顺序依次运行。

- **参数**
    - `vitamin_id`（<code>string</code>）— 已存在或同一事务中定义的维生素（`Vitamin`）ID 字符串。
    - `options`（[<code>EffectVitaminOptions</code>](class-index.md#effectvitaminoptions)）— `EffectVitaminOptions` 配置表：`rates` 为各强度每次触发的维生素有符号整数变化区间 `{ minimum, maximum }` 数组，`tick_turns` 为各强度触发间隔的正整数回合数组，`absorption` 为吸收倍率浮点数组。每个序列从强度 1 开始并在更高强度重复末尾元素；省略 `resisted_rates` / `resisted_tick_turns` / `resisted_absorption` 时默认继承对应的非抵抗序列，显式传入空表 `{}` 则禁用对应子项。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

### 建造构建器 · `ConstructionDefinition` {#constructiondefinition}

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

为该建造工序添加一个完工结算行为标志。例如常用的 `"keep_items"` 标志可让建造完成时保留施工格地面上的原有物品，而不是将它们推挤转移到相邻空地上。

- **参数**
    - `flag_id`（<code>string</code>）— 非空的建造完工行为标志字符串（如 `"keep_items"`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:ConstructionDefinition.pre_flag -->
#### `ConstructionDefinition:pre_flag(flag_id, force_terrain)` {#constructiondefinition-pre_flag}

要求目标施工格在动工前必须具备指定的地形或家具标志，多次添加的所有前置标志须同时满足。默认情况下若格子上存在家具，引擎会检查家具是否带有该标志，仅在无家具时检查底层地形；开启 `force_terrain` 可强制始终检查底层地形。

- **参数**
    - `flag_id`（<code>string</code>）— 动工前必须满足的地形/家具标志 ID 字符串（如 `"DIGGABLE"`、`"FLAT"`），不能为空。
    - `force_terrain`（<code>boolean</code>，可选）— 可选布尔值：设为 `true` 时，即使施工格上摆放有家具也强制检查底层地形是否具备 `flag_id`；省略时默认为 `false`（有家具时检查家具，无家具时检查地形）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:ConstructionDefinition.pre_terrain -->
#### `ConstructionDefinition:pre_terrain(terrain_id)` {#constructiondefinition-pre_terrain}

添加一个允许执行本建造工序的前置地形或家具 ID；多次调用可配置多个候选前置格（满足其中任意一个即可动工）。注意：引擎会根据集合中字典序首个 ID 是否以 `"f_"` 开头来判定本工序检查的是家具层还是地形层，因此同一工序内请勿混填 `t_*` 地形 ID 与 `f_*` 家具 ID。

- **参数**
    - `terrain_id`（<code>string</code>）— 允许动工的非空地形 ID（以 `t_` 开头）或家具 ID（以 `f_` 开头）字符串。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:ConstructionDefinition.precheck -->
#### `ConstructionDefinition:precheck(name)` {#constructiondefinition-precheck}

为该建造工序追加一项引擎内置的施工位置前置检查函数，所有追加的检查全部通过时才允许在该格施工（若包含 `"check_deconstruct"`，失败提示还会自动切换为拆解失败说明）。传入未注册的检查名会在应用定义时报错。

- **参数**
    - `name`（<code>string</code>）— 内置建造前置检查名称字符串，例如 `"check_empty"`、`"check_empty_lite"`、`"check_unblocked"`、`"check_support"`、`"check_support_below"`、`"check_single_support"`、`"check_stable"`、`"check_floor_above"`、`"check_nofloor_above"`、`"check_deconstruct"`、`"check_up_OK"`、`"check_down_OK"`、`"check_dig_pit"`、`"check_no_trap"`、`"check_ramp_high"`、`"check_no_wiring"`、`"check_channel"` 等。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:ConstructionDefinition.requires_skill -->
#### `ConstructionDefinition:requires_skill(skill_id, level)` {#constructiondefinition-requires_skill}

为该建造工序添加一项最低技能等级要求（并在完工时据此向施工者及协助 NPC 结算技能练习经验）。可多次调用以要求多种技能，对同一技能重复设置时以最后一次的等级为准。

- **参数**
    - `skill_id`（<code>string</code>）— 已存在或同一事务中定义的技能（`Skill`）ID 字符串。
    - `level`（<code>integer</code>）— 所需的最低技能等级，必须为非负原生 32 位整数（`>= 0`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:ConstructionDefinition.using_requirement -->
#### `ConstructionDefinition:using_requirement(requirement_id, multiplier)` {#constructiondefinition-using_requirement}

引用一个已定义的可复用制作/建造需求模板（`Requirement`），并按指定倍数放大其材料消耗与工具热量需求，最终在全局定型阶段与本工序的内联 `requirements` 合并。

- **参数**
    - `requirement_id`（<code>string</code>）— 已存在或同一事务中定义的需求模板（`Requirement`）ID 字符串。
    - `multiplier`（<code>integer</code>）— 需求数量乘数，必须为原生 32 位正整数（`> 0`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

### 脚本化地图上下文 · `ScriptMapgenContext` {#scriptmapgencontext}

<!-- ccb-lua-class:ScriptMapgenContext -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:13528</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13528)

过程式地图生成回调函数收到的画板上下文，可铺地形、摆家具、刷物品和怪物、放置 NPC 与区域。

**函数与方法 (58):**

<!-- ccb-lua-function:ScriptMapgenContext.above -->
#### `ScriptMapgenContext:above()` {#scriptmapgencontext-above}

查询当前生成格正上方一层（`z + 1`）的大地图地形类型 ID。调用会消耗 `1` 点地图生成操作预算。

- **参数**
    - 无需传参
- **返回值**
    - 返回正上方相邻大地图格的 `GameId`（类型为 `overmap_terrain`）。

<!-- ccb-lua-function:ScriptMapgenContext.add_computer_chat_topic -->
#### `ScriptMapgenContext:add_computer_chat_topic(x, y, topic_id)` {#scriptmapgencontext-add_computer_chat_topic}

向局部坐标 `(x, y)` 处已存在的计算机终端追加一个对话主题 ID。目标格必须先通过 `place_computer`（或前置地图生成）放置有计算机，否则会抛出运行时错误；消耗 `1` 点操作预算。

- **参数**
    - `x`（<code>integer</code>）— 当前 `24x24` 大地图格内的局部 X 坐标，取值范围 `0..23`。
    - `y`（<code>integer</code>）— 当前 `24x24` 大地图格内的局部 Y 坐标，取值范围 `0..23`。
    - `topic_id`（<code>string</code>）— 要挂载到该终端上的对话主题 ID（`1..256` 字节的非空字符串，不含 NUL 字节）。
- **返回值**
    - 无返回值；若上下文已失效、处于只读状态、参数越界或超出 8192 步操作预算，将直接抛出 Lua 运行时错误。

<!-- ccb-lua-function:ScriptMapgenContext.add_computer_failure -->
#### `ScriptMapgenContext:add_computer_failure(x, y, failure)` {#scriptmapgencontext-add_computer_failure}

向局部坐标 `(x, y)` 处已存在的计算机终端添加一条入侵失败惩罚类型。目标格必须已有计算机终端；消耗 `1` 点操作预算。

- **参数**
    - `x`（<code>integer</code>）— 当前 `24x24` 大地图格内的局部 X 坐标，取值范围 `0..23`。
    - `y`（<code>integer</code>）— 当前 `24x24` 大地图格内的局部 Y 坐标，取值范围 `0..23`。
    - `failure`（<code>string</code>）— 原生计算机失败后果枚举名，例如 `"alarm"`、`"damage"`、`"manhacks"`、`"secubots"`、`"shutdown"`、`"pump_explode"`、`"pump_leak"`、`"amigara"`、`"destroy_blood"`、`"destroy_data"` 或 `"null"`。
- **返回值**
    - 无返回值；若上下文已失效、处于只读状态、参数越界或超出 8192 步操作预算，将直接抛出 Lua 运行时错误。

<!-- ccb-lua-function:ScriptMapgenContext.add_computer_option -->
#### `ScriptMapgenContext:add_computer_option(x, y, name, action, security)` {#scriptmapgencontext-add_computer_option}

向局部坐标 `(x, y)` 处已存在的计算机终端添加一个可交互菜单项。目标格必须已有计算机终端，否则会抛出运行时错误；消耗 `1` 点操作预算。

- **参数**
    - `x`（<code>integer</code>）— 当前 `24x24` 大地图格内的局部 X 坐标，取值范围 `0..23`。
    - `y`（<code>integer</code>）— 当前 `24x24` 大地图格内的局部 Y 坐标，取值范围 `0..23`。
    - `name`（<code>string</code>）— 终端界面上显示给玩家的菜单项名称（`1..4096` 字节非空字符串）。
    - `action`（<code>string</code>）— 原生计算机动作枚举名，例如 `"unlock"`、`"unlock_disarm"`、`"elevator_on"`、`"disconnect"`、`"download_software"`、`"blood_anal"`、`"data_anal"` 等。
    - `security`（<code>integer</code>）— 执行该菜单项所需的独立安防/黑客难度等级，取值范围 `-1000000..1000000`。
- **返回值**
    - 无返回值；若上下文已失效、处于只读状态、参数越界或超出 8192 步操作预算，将直接抛出 Lua 运行时错误。

<!-- ccb-lua-function:ScriptMapgenContext.add_field -->
#### `ScriptMapgenContext:add_field(x, y, field_id, intensity, age_turns)` {#scriptmapgencontext-add_field}

在局部坐标 `(x, y)` 处生成或叠加指定类型的地图场地（如火焰、烟雾、血迹、毒气等）。消耗 `1` 点操作预算。

- **参数**
    - `x`（<code>integer</code>）— 当前 `24x24` 大地图格内的局部 X 坐标，取值范围 `0..23`。
    - `y`（<code>integer</code>）— 当前 `24x24` 大地图格内的局部 Y 坐标，取值范围 `0..23`。
    - `field_id`（<code>string</code>）— 已注册的原生场地类型字符串 ID（如 `"fd_fire"`、`"fd_blood"`）。
    - `intensity`（<code>integer</code>）— 场地初始强度等级，必须为 `1..100` 之间的整数（通常原生场地最大强度为 `1..3`）。
    - `age_turns`（<code>integer</code>）— 场地已存在的初始持续回合数，取值范围 `0..1000000000000`（`0` 表示刚生成）。
- **返回值**
    - 返回布尔值：场地成功在该格创建或合并强度时返回 `true`，被地形或既有状态拒绝时返回 `false`。

<!-- ccb-lua-function:ScriptMapgenContext.below -->
#### `ScriptMapgenContext:below()` {#scriptmapgencontext-below}

查询当前生成格正下方一层（`z - 1`）的大地图地形类型 ID。调用会消耗 `1` 点地图生成操作预算。

- **参数**
    - 无需传参
- **返回值**
    - 返回正下方相邻大地图格的 `GameId`（类型为 `overmap_terrain`）。

<!-- ccb-lua-function:ScriptMapgenContext.east -->
#### `ScriptMapgenContext:east()` {#scriptmapgencontext-east}

查询当前生成格正东方相邻大地图格的地形类型 ID（等价于 `get_nesw(1)`）。消耗 `1` 点操作预算。

- **参数**
    - 无需传参
- **返回值**
    - 返回正东方相邻大地图格的 `GameId`（类型为 `overmap_terrain`）。

<!-- ccb-lua-function:ScriptMapgenContext.fill_groundcover -->
#### `ScriptMapgenContext:fill_groundcover()` {#scriptmapgencontext-fill_groundcover}

使用当前区域与地图生成上下文的默认地表覆盖物（如草地、泥土等权重地面）铺满整个 `24x24` 大地图格。固定消耗 `576`（`24 * 24`）点操作预算。

- **参数**
    - 无需传参
- **返回值**
    - 无返回值；若上下文已失效、处于只读状态、参数越界或超出 8192 步操作预算，将直接抛出 Lua 运行时错误。

<!-- ccb-lua-function:ScriptMapgenContext.furniture_at -->
#### `ScriptMapgenContext:furniture_at(x, y)` {#scriptmapgencontext-furniture_at}

读取局部坐标 `(x, y)` 格当前的家具类型 ID。消耗 `1` 点操作预算。

- **参数**
    - `x`（<code>integer</code>）— 当前 `24x24` 大地图格内的局部 X 坐标，取值范围 `0..23`。
    - `y`（<code>integer</code>）— 当前 `24x24` 大地图格内的局部 Y 坐标，取值范围 `0..23`。
- **返回值**
    - 若该格存在家具则返回 `GameId`（类型为 `furniture`）；若为空家具（`f_null`）则返回 `nil`。

<!-- ccb-lua-function:ScriptMapgenContext.get_direction -->
#### `ScriptMapgenContext:get_direction(index)` {#scriptmapgencontext-get_direction}

按八方向索引读取原生 `mapgendata` 上保存的方向因子数值（如道路连通或建筑朝向权重）。消耗 `1` 点操作预算。

- **参数**
    - `index`（<code>integer</code>）— 八方向编号，取值范围 `0..7`：`0` 北、`1` 东、`2` 南、`3` 西、`4` 东北、`5` 东南、`6` 西南、`7` 西北。
- **返回值**
    - 返回对应方向槽位当前记录的整数因子值。

<!-- ccb-lua-function:ScriptMapgenContext.get_nesw -->
#### `ScriptMapgenContext:get_nesw(index)` {#scriptmapgencontext-get_nesw}

按八方向索引查询同一 Z 层周围相邻大地图格的地形类型 ID。消耗 `1` 点操作预算。

- **参数**
    - `index`（<code>integer</code>）— 相邻方向编号，取值范围 `0..7`：`0` 北、`1` 东、`2` 南、`3` 西、`4` 东北、`5` 东南、`6` 西南、`7` 西北；超出范围会抛出越界错误。
- **返回值**
    - 返回对应方向相邻大地图格的 `GameId`（类型为 `overmap_terrain`）。

<!-- ccb-lua-function:ScriptMapgenContext.get_rot_suffix -->
#### `ScriptMapgenContext:get_rot_suffix()` {#scriptmapgencontext-get_rot_suffix}

获取当前大地图格地形朝向对应的标准方向后缀字符串，常用于拼接带方向变体的地形或关联资源 ID。内部会读取一次朝向并消耗 `1` 点操作预算。

- **参数**
    - 无需传参
- **返回值**
    - 返回方向后缀字符串：依旋转角 `0..3` 分别返回 `"_north"`、`"_east"`、`"_south"` 或 `"_west"`。

<!-- ccb-lua-function:ScriptMapgenContext.get_rotation -->
#### `ScriptMapgenContext:get_rotation()` {#scriptmapgencontext-get_rotation}

获取当前大地图格地形的 90 度顺时针旋转步数。消耗 `1` 点操作预算。

- **参数**
    - 无需传参
- **返回值**
    - 返回整数旋转索引（`0` 为北/未旋转，`1` 为东/90°，`2` 为南/180°，`3` 为西/270°）。

<!-- ccb-lua-function:ScriptMapgenContext.id -->
#### `ScriptMapgenContext:id()` {#scriptmapgencontext-id}

查询当前正在生成或后处理的这个大地图格本身的大地图地形类型 ID。消耗 `1` 点操作预算。

- **参数**
    - 无需传参
- **返回值**
    - 返回当前大地图格的 `GameId`（类型为 `overmap_terrain`）。

<!-- ccb-lua-function:ScriptMapgenContext.make_rubble -->
#### `ScriptMapgenContext:make_rubble(x, y, furniture_id, items, floor_terrain_id, overwrite)` {#scriptmapgencontext-make_rubble}

在局部坐标 `(x, y)` 处生成废墟瓦砾家具与底层地面，可选掉落碎块物品并覆盖原有地形与家具。消耗 `1` 点操作预算。

- **参数**
    - `x`（<code>integer</code>）— 当前 `24x24` 大地图格内的局部 X 坐标，取值范围 `0..23`。
    - `y`（<code>integer</code>）— 当前 `24x24` 大地图格内的局部 Y 坐标，取值范围 `0..23`。
    - `furniture_id`（<code>string</code>）— 瓦砾家具字符串 ID；传入空字符串 `""` 时默认使用 `"f_rubble"`。
    - `items`（<code>boolean</code>）— 为 `true` 时在瓦砾格一并生成对应的碎石/残骸掉落物，为 `false` 时仅放置家具。
    - `floor_terrain_id`（<code>string</code>）— 铺设在瓦砾下方的地板地形字符串 ID；传入空字符串 `""` 时默认使用 `"t_dirt"`。
    - `overwrite`（<code>boolean</code>）— 为 `true` 时强制覆盖目标格原有的地形或家具，为 `false` 时遵循原生瓦砾保留检查。
- **返回值**
    - 无返回值；若上下文已失效、处于只读状态、参数越界或超出 8192 步操作预算，将直接抛出 Lua 运行时错误。

<!-- ccb-lua-function:ScriptMapgenContext.neast -->
#### `ScriptMapgenContext:neast()` {#scriptmapgencontext-neast}

查询当前生成格东北方相邻大地图格的地形类型 ID（等价于 `get_nesw(4)`）。消耗 `1` 点操作预算。

- **参数**
    - 无需传参
- **返回值**
    - 返回东北方相邻大地图格的 `GameId`（类型为 `overmap_terrain`）。

<!-- ccb-lua-function:ScriptMapgenContext.north -->
#### `ScriptMapgenContext:north()` {#scriptmapgencontext-north}

查询当前生成格正北方相邻大地图格的地形类型 ID（等价于 `get_nesw(0)`）。消耗 `1` 点操作预算。

- **参数**
    - 无需传参
- **返回值**
    - 返回正北方相邻大地图格的 `GameId`（类型为 `overmap_terrain`）。

<!-- ccb-lua-function:ScriptMapgenContext.nwest -->
#### `ScriptMapgenContext:nwest()` {#scriptmapgencontext-nwest}

查询当前生成格西北方相邻大地图格的地形类型 ID（等价于 `get_nesw(7)`）。消耗 `1` 点操作预算。

- **参数**
    - 无需传参
- **返回值**
    - 返回西北方相邻大地图格的 `GameId`（类型为 `overmap_terrain`）。

<!-- ccb-lua-function:ScriptMapgenContext.operations_remaining -->
#### `ScriptMapgenContext:operations_remaining()` {#scriptmapgencontext-operations_remaining}

查询当前地图生成回调在 `8192` 步总上限内还剩余多少可用操作预算。此查询本身不消耗操作预算。

- **参数**
    - 无需传参
- **返回值**
    - 返回剩余可用操作步数的非负整数（`8192 - operations_used()`）。

<!-- ccb-lua-function:ScriptMapgenContext.operations_used -->
#### `ScriptMapgenContext:operations_used()` {#scriptmapgencontext-operations_used}

查询当前地图生成回调迄今已消耗的操作预算步数。此查询本身不消耗操作预算。

- **参数**
    - 无需传参
- **返回值**
    - 返回当前回调已累计消耗的操作步数整数（`0..8192`）。

<!-- ccb-lua-function:ScriptMapgenContext.place_computer -->
#### `ScriptMapgenContext:place_computer(x, y, name, security, access_denied, mission_target)` {#scriptmapgencontext-place_computer}

将局部坐标 `(x, y)` 处的家具设为终端控制台（`"f_console"`）并创建一台可交互的计算机终端。创建后可继续在同一坐标调用 `add_computer_option`、`add_computer_failure`、`set_computer_access_handler` 等方法；消耗 `1` 点操作预算。

- **参数**
    - `x`（<code>integer</code>）— 当前 `24x24` 大地图格内的局部 X 坐标，取值范围 `0..23`。
    - `y`（<code>integer</code>）— 当前 `24x24` 大地图格内的局部 Y 坐标，取值范围 `0..23`。
    - `name`（<code>string</code>）— 终端界面顶部显示的计算机名称（`1..4096` 字节非空字符串）。
    - `security`（<code>integer</code>）— 终端基础安防等级，取值范围 `-1000000..1000000`。
    - `access_denied`（<code>string</code>）— 权限不足或拒绝访问时显示的提示文本（最多 `4096` 字节）；传入空字符串 `""` 时保留原生默认拒绝提示。
    - `mission_target`（<code>boolean</code>）— 为 `true` 且当前地图生成关联有活跃任务时，将该计算机绑定为任务目标终端。
- **返回值**
    - 返回布尔值：计算机终端成功创建时返回 `true`，底层地图未能分配终端对象时返回 `false`。

<!-- ccb-lua-function:ScriptMapgenContext.place_corpse -->
#### `ScriptMapgenContext:place_corpse(x, y, monster_id, age_days)` {#scriptmapgencontext-place_corpse}

在局部坐标 `(x, y)` 处生成一具指定怪物类型的尸体，并按给定天数回推尸体的死亡时间（最早不会早于大灾变起始时刻）。消耗 `1` 点操作预算。

- **参数**
    - `x`（<code>integer</code>）— 当前 `24x24` 大地图格内的局部 X 坐标，取值范围 `0..23`。
    - `y`（<code>integer</code>）— 当前 `24x24` 大地图格内的局部 Y 坐标，取值范围 `0..23`。
    - `monster_id`（<code>string</code>）— 已定义的原生怪物类型字符串 ID（如 `"mon_zombie"`）。
    - `age_days`（<code>integer</code>）— 尸体已死亡的天数，取值范围 `0..1000000`（`0` 表示刚死亡的新鲜尸体，数值越大腐烂程度越高）。
- **返回值**
    - 无返回值；若上下文已失效、处于只读状态、参数越界或超出 8192 步操作预算，将直接抛出 Lua 运行时错误。

<!-- ccb-lua-function:ScriptMapgenContext.place_corpse_from_group -->
#### `ScriptMapgenContext:place_corpse_from_group(x, y, group_id, age_days)` {#scriptmapgencontext-place_corpse_from_group}

使用当前上下文的确定性随机数从指定怪物组中抽取一种怪物，并在局部坐标 `(x, y)` 处放置该怪物的尸体。若怪物组展开为空则不执行任何放置；正常放置时会消耗 `2` 点操作预算（随机抽取 `1` 点 + 生成尸体 `1` 点）。

- **参数**
    - `x`（<code>integer</code>）— 当前 `24x24` 大地图格内的局部 X 坐标，取值范围 `0..23`。
    - `y`（<code>integer</code>）— 当前 `24x24` 大地图格内的局部 Y 坐标，取值范围 `0..23`。
    - `group_id`（<code>string</code>）— 已定义的原生怪物组字符串 ID（如 `"GROUP_ZOMBIE"`）。
    - `age_days`（<code>integer</code>）— 尸体已死亡的天数，取值范围 `0..1000000`。
- **返回值**
    - 无返回值；若上下文已失效、处于只读状态、参数越界或超出 8192 步操作预算，将直接抛出 Lua 运行时错误。

<!-- ccb-lua-function:ScriptMapgenContext.place_gas_pump -->
#### `ScriptMapgenContext:place_gas_pump(x, y, charges, fuel_id)` {#scriptmapgencontext-place_gas_pump}

清除局部坐标 `(x, y)` 处的原有家具，并在该格放置一台装有指定燃料余量的加油机。消耗 `1` 点操作预算。

- **参数**
    - `x`（<code>integer</code>）— 当前 `24x24` 大地图格内的局部 X 坐标，取值范围 `0..23`。
    - `y`（<code>integer</code>）— 当前 `24x24` 大地图格内的局部 Y 坐标，取值范围 `0..23`。
    - `charges`（<code>integer</code>）— 加油机内的燃料单位数（charges），必须为 `1..1000000000` 之间的正整数。
    - `fuel_id`（<code>string</code>）— 燃料液体物品字符串 ID（如 `"gasoline"`、`"diesel"`）；传入空字符串 `""` 时由原生加油机逻辑按默认燃料类型生成。
- **返回值**
    - 无返回值；若上下文已失效、处于只读状态、参数越界或超出 8192 步操作预算，将直接抛出 Lua 运行时错误。

<!-- ccb-lua-function:ScriptMapgenContext.place_item -->
#### `ScriptMapgenContext:place_item(x, y, item_id, quantity, charges, faction_id)` {#scriptmapgencontext-place_item}

在局部坐标 `(x, y)` 处直接生成指定数量与充能/份数的物品，物品制造时间戳设为大灾变起始时刻。消耗等同于 `quantity` 的操作预算。

- **参数**
    - `x`（<code>integer</code>）— 当前 `24x24` 大地图格内的局部 X 坐标，取值范围 `0..23`。
    - `y`（<code>integer</code>）— 当前 `24x24` 大地图格内的局部 Y 坐标，取值范围 `0..23`。
    - `item_id`（<code>string</code>）— 已定义的物品类型字符串 ID。
    - `quantity`（<code>integer</code>）— 生成件数，必须为 `1..10000` 之间的正整数，每件消耗 `1` 点操作预算。
    - `charges`（<code>integer</code>）— 物品的充能数或按量堆叠份数，必须为非负整数（`0` 表示使用原生默认初始量或空充能）。
    - `faction_id`（<code>string</code>）— 物品归属的派系字符串 ID；传入空字符串 `""` 表示无主物品。
- **返回值**
    - 无返回值；若上下文已失效、处于只读状态、参数越界或超出 8192 步操作预算，将直接抛出 Lua 运行时错误。

<!-- ccb-lua-function:ScriptMapgenContext.place_item_group -->
#### `ScriptMapgenContext:place_item_group(x1, y1, x2, y2, group_id, chance, faction_id)` {#scriptmapgencontext-place_item_group}

在闭合局部矩形 `(x1, y1)..(x2, y2)` 内按给定概率抽样生成原生物品组中的战利品。消耗 `(x2 - x1 + 1) * (y2 - y1 + 1)` 点操作预算。

- **参数**
    - `x1`（<code>integer</code>）— 矩形左上角局部起始 X 坐标，取值范围 `0..23`。
    - `y1`（<code>integer</code>）— 矩形左上角局部起始 Y 坐标，取值范围 `0..23`。
    - `x2`（<code>integer</code>）— 矩形右下角局部结束 X 坐标，必须满足 `x1 <= x2 <= 23`。
    - `y2`（<code>integer</code>）— 矩形右下角局部结束 Y 坐标，必须满足 `y1 <= y2 <= 23`。
    - `group_id`（<code>string</code>）— 已定义的原生物品组字符串 ID。
    - `chance`（<code>integer</code>）— 物品组生成概率百分比，取值范围 `1..100`。
    - `faction_id`（<code>string</code>）— 生成物品归属的派系字符串 ID；传入空字符串 `""` 表示无主物品。
- **返回值**
    - 无返回值；若上下文已失效、处于只读状态、参数越界或超出 8192 步操作预算，将直接抛出 Lua 运行时错误。

<!-- ccb-lua-function:ScriptMapgenContext.place_liquid -->
#### `ScriptMapgenContext:place_liquid(x, y, item_id, charges)` {#scriptmapgencontext-place_liquid}

在局部坐标 `(x, y)` 处放置一份指定剂量（`charges`）的无主液体物品。内部委托给 `place_item`，消耗 `1` 点操作预算。

- **参数**
    - `x`（<code>integer</code>）— 当前 `24x24` 大地图格内的局部 X 坐标，取值范围 `0..23`。
    - `y`（<code>integer</code>）— 当前 `24x24` 大地图格内的局部 Y 坐标，取值范围 `0..23`。
    - `item_id`（<code>string</code>）— 已定义的液体物品类型字符串 ID（如 `"water"`、`"gasoline"`）。
    - `charges`（<code>integer</code>）— 液体的正整数份数（必须 `>= 1`，否则会抛出参数错误）。
- **返回值**
    - 无返回值；若上下文已失效、处于只读状态、参数越界或超出 8192 步操作预算，将直接抛出 Lua 运行时错误。

<!-- ccb-lua-function:ScriptMapgenContext.place_monster -->
#### `ScriptMapgenContext:place_monster(x, y, monster_id, count, friendly, name, mission_target)` {#scriptmapgencontext-place_monster}

在局部坐标 `(x, y)` 处登记指定数量的固定种类怪物出生点。消耗等同于 `count` 的操作预算。

- **参数**
    - `x`（<code>integer</code>）— 当前 `24x24` 大地图格内的局部 X 坐标，取值范围 `0..23`。
    - `y`（<code>integer</code>）— 当前 `24x24` 大地图格内的局部 Y 坐标，取值范围 `0..23`。
    - `monster_id`（<code>string</code>）— 已定义的原生怪物类型字符串 ID。
    - `count`（<code>integer</code>）— 生成的怪物数量，取值范围 `1..10000`，每只消耗 `1` 点操作预算。
    - `friendly`（<code>boolean</code>）— 为 `true` 时生成的怪物对玩家友善，为 `false` 时保持默认敌对状态。
    - `name`（<code>string</code>）— 自定义怪物个体名称（最多 `4096` 字节）；传入空字符串 `""` 时使用怪物原型默认名称。
    - `mission_target`（<code>boolean</code>）— 为 `true` 且当前地图生成关联有活跃任务时，将生成的怪物绑定为该任务的目标生物。
- **返回值**
    - 无返回值；若上下文已失效、处于只读状态、参数越界或超出 8192 步操作预算，将直接抛出 Lua 运行时错误。

<!-- ccb-lua-function:ScriptMapgenContext.place_monster_group -->
#### `ScriptMapgenContext:place_monster_group(x1, y1, x2, y2, group_id, chance, density, individual, friendly, name, mission_target)` {#scriptmapgencontext-place_monster_group}

在闭合局部矩形 `(x1, y1)..(x2, y2)` 内按怪物组规则与刷怪密度放置怪物出生点。消耗 `(x2 - x1 + 1) * (y2 - y1 + 1)` 点操作预算。

- **参数**
    - `x1`（<code>integer</code>）— 矩形左上角局部起始 X 坐标，取值范围 `0..23`。
    - `y1`（<code>integer</code>）— 矩形左上角局部起始 Y 坐标，取值范围 `0..23`。
    - `x2`（<code>integer</code>）— 矩形右下角局部结束 X 坐标，必须满足 `x1 <= x2 <= 23`。
    - `y2`（<code>integer</code>）— 矩形右下角局部结束 Y 坐标，必须满足 `y1 <= y2 <= 23`。
    - `group_id`（<code>string</code>）— 已定义的原生怪物组字符串 ID。
    - `chance`（<code>integer</code>）— 原生怪物组生成检定权重/概率值，必须为 `1..1000000` 之间的整数。
    - `density`（<code>number</code>）— 刷怪密度系数，取值范围 `-1.0..1000000.0`；传入任意负数（如 `-1`）时自动继承当前地图区域的原生 `monster_density`。
    - `individual`（<code>boolean</code>）— 为 `true` 时逐只独立抽取怪物种类，为 `false` 时按整群（pack）抽取。
    - `friendly`（<code>boolean</code>）— 为 `true` 时生成的怪物对玩家友善，为 `false` 时为默认敌对态度。
    - `name`（<code>string</code>）— 赋予生成怪物的自定义名称（最多 `4096` 字节）；传入空字符串 `""` 表示不指定。
    - `mission_target`（<code>boolean</code>）— 为 `true` 且当前地图生成关联有活跃任务时，将生成的怪物绑定为任务目标。
- **返回值**
    - 无返回值；若上下文已失效、处于只读状态、参数越界或超出 8192 步操作预算，将直接抛出 Lua 运行时错误。

<!-- ccb-lua-function:ScriptMapgenContext.place_sealed_item -->
#### `ScriptMapgenContext:place_sealed_item(x, y, furniture_id, item_id, quantity, charges, item_group_name, item_group_chance, faction_id)` {#scriptmapgencontext-place_sealed_item}

先清空局部坐标 `(x, y)` 处的原有家具，在地面生成指定物品和/或物品组（两者至少提供其一），随后用指定容器家具（如封钉木箱、密封罐或农作物家具）封盖该格。消耗 `(item_id 非空时为 quantity，否则为 1) + (item_group_name 非空时为 1，否则为 0)` 点操作预算。

- **参数**
    - `x`（<code>integer</code>）— 当前 `24x24` 大地图格内的局部 X 坐标，取值范围 `0..23`。
    - `y`（<code>integer</code>）— 当前 `24x24` 大地图格内的局部 Y 坐标，取值范围 `0..23`。
    - `furniture_id`（<code>string</code>）— 用于封盖该格的已定义原生家具字符串 ID（如 `"f_crate_c"`）。
    - `item_id`（<code>string</code>）— 要封入的单个物品字符串 ID；若仅通过物品组生成可传空字符串 `""`（此时 `item_group_name` 不能为空）。
    - `quantity`（<code>integer</code>）— 封入 `item_id` 的件数，取值范围 `0..10000`；当 `item_id` 非空时必须 `>= 1`。
    - `charges`（<code>integer</code>）— 封入 `item_id` 的充能数或份数，必须为非负整数。
    - `item_group_name`（<code>string</code>）— 要一并抽样封入的物品组字符串 ID；不使用物品组时传空字符串 `""`。
    - `item_group_chance`（<code>integer</code>）— 物品组抽样概率百分比，无论是否启用物品组均须处于 `1..100` 范围内。
    - `faction_id`（<code>string</code>）— 封入物品的归属派系字符串 ID；无主物品传空字符串 `""`。
- **返回值**
    - 无返回值；若上下文已失效、处于只读状态、参数越界或超出 8192 步操作预算，将直接抛出 Lua 运行时错误。

<!-- ccb-lua-function:ScriptMapgenContext.place_sign -->
#### `ScriptMapgenContext:place_sign(x, y, text, furniture_id)` {#scriptmapgencontext-place_sign}

在局部坐标 `(x, y)` 处放置告示牌家具并写入牌面文字。消耗 `1` 点操作预算。

- **参数**
    - `x`（<code>integer</code>）— 当前 `24x24` 大地图格内的局部 X 坐标，取值范围 `0..23`。
    - `y`（<code>integer</code>）— 当前 `24x24` 大地图格内的局部 Y 坐标，取值范围 `0..23`。
    - `text`（<code>string</code>）— 玩家检视告示牌时显示的文本内容，必须为 `1..4096` 字节的非空字符串（不含 NUL 字节）。
    - `furniture_id`（<code>string</code>）— 承载牌面文字的家具字符串 ID；传入空字符串 `""` 时默认使用 `"f_sign"`。
- **返回值**
    - 无返回值；若上下文已失效、处于只读状态、参数越界或超出 8192 步操作预算，将直接抛出 Lua 运行时错误。

<!-- ccb-lua-function:ScriptMapgenContext.place_toilet -->
#### `ScriptMapgenContext:place_toilet(x, y, charges)` {#scriptmapgencontext-place_toilet}

在局部坐标 `(x, y)` 处放置抽水马桶并初始化其中的存水量。消耗 `1` 点操作预算。

- **参数**
    - `x`（<code>integer</code>）— 当前 `24x24` 大地图格内的局部 X 坐标，取值范围 `0..23`。
    - `y`（<code>integer</code>）— 当前 `24x24` 大地图格内的局部 Y 坐标，取值范围 `0..23`。
    - `charges`（<code>integer</code>）— 马桶内的水份数，必须为非负整数；传入 `0` 时采用原生默认随机存水量，传入正数时精确设置该水量。
- **返回值**
    - 无返回值；若上下文已失效、处于只读状态、参数越界或超出 8192 步操作预算，将直接抛出 Lua 运行时错误。

<!-- ccb-lua-function:ScriptMapgenContext.place_vending_machine -->
#### `ScriptMapgenContext:place_vending_machine(x, y, item_group_id, reinforced, lootable, powered, networked)` {#scriptmapgencontext-place_vending_machine}

清空局部坐标 `(x, y)` 处的原有家具，并在该格放置一台使用指定物品组填充商品的自动售货机。消耗 `1` 点操作预算。

- **参数**
    - `x`（<code>integer</code>）— 当前 `24x24` 大地图格内的局部 X 坐标，取值范围 `0..23`。
    - `y`（<code>integer</code>）— 当前 `24x24` 大地图格内的局部 Y 坐标，取值范围 `0..23`。
    - `item_group_id`（<code>string</code>）— 用于填充售货机货架的已定义原生物品组字符串 ID。
    - `reinforced`（<code>boolean</code>）— 为 `true` 时售货机带有防砸加固玻璃。
    - `lootable`（<code>boolean</code>）— 为 `true` 时允许玩家直接搜刮其中的商品。
    - `powered`（<code>boolean</code>）— 为 `true` 时售货机处于通电可正常购买状态。
    - `networked`（<code>boolean</code>）— 为 `true` 时售货机联网（支持电子支付/破坏时可能触发联网警报）。
- **返回值**
    - 无返回值；若上下文已失效、处于只读状态、参数越界或超出 8192 步操作预算，将直接抛出 Lua 运行时错误。

<!-- ccb-lua-function:ScriptMapgenContext.queue_npc -->
#### `ScriptMapgenContext:queue_npc(x, y, template_id, unique_id)` {#scriptmapgencontext-queue_npc}

在当前地图生成事务中排队登记一个静态 NPC 生成请求，仅在地图事务成功提交、且排队的全局区域（`queue_zone`）发布完毕后才真正实例化。每个上下文最多排队 `128` 名 NPC；若回调失败回滚则所有排队请求作废，发布阶段若同名 `unique_id` 已存在则自动跳过，发布期原生错误仅记录日志而不会回滚已提交的地图；消耗 `1` 点操作预算。

- **参数**
    - `x`（<code>integer</code>）— 当前 `24x24` 大地图格内的局部 X 坐标，取值范围 `0..23`。
    - `y`（<code>integer</code>）— 当前 `24x24` 大地图格内的局部 Y 坐标，取值范围 `0..23`。
    - `template_id`（<code>string</code>）— 已定义的原生 NPC 模板字符串 ID（`1..256` 字节）。
    - `unique_id`（<code>string</code>）— 可选全局唯一 NPC 标识（`1..256` 字节非 NUL 字符串）；不需要唯一去重时传空字符串 `""`。
- **返回值**
    - 无返回值；由于 NPC 在地图事务提交后才延迟实例化，此方法不返回实时 NPC 句柄。

<!-- ccb-lua-function:ScriptMapgenContext.queue_point -->
#### `ScriptMapgenContext:queue_point(name, x, y)` {#scriptmapgencontext-queue_point}

将局部坐标 `(x, y)` 对应的绝对地图格坐标登记为一个命名地图生成锚点，供后续任务或地图更新在事务提交后引用。消耗 `1` 点操作预算。

- **参数**
    - `name`（<code>string</code>）— 命名锚点的标识符（`1..256` 字节非空且不含 NUL 的字符串）。
    - `x`（<code>integer</code>）— 当前 `24x24` 大地图格内的局部 X 坐标，取值范围 `0..23`。
    - `y`（<code>integer</code>）— 当前 `24x24` 大地图格内的局部 Y 坐标，取值范围 `0..23`。
- **返回值**
    - 无返回值；若上下文已失效、处于只读状态、参数越界或超出 8192 步操作预算，将直接抛出 Lua 运行时错误。

<!-- ccb-lua-function:ScriptMapgenContext.queue_zone -->
#### `ScriptMapgenContext:queue_zone(x1, y1, x2, y2, zone_type, faction, name, filter)` {#scriptmapgencontext-queue_zone}

在闭合局部矩形 `(x1, y1)..(x2, y2)` 内排队登记一个派系全局区域（不支持绑定载具或玩家个人区域），在地图事务提交后、且早于 `queue_npc` 发布（以便商店店主 NPC 初始化时能识别货架区域）。每个上下文最多排队 `128` 个区域，回调失败时自动丢弃；消耗 `1` 点操作预算。

- **参数**
    - `x1`（<code>integer</code>）— 区域左上角局部起始 X 坐标，取值范围 `0..23`。
    - `y1`（<code>integer</code>）— 区域左上角局部起始 Y 坐标，取值范围 `0..23`。
    - `x2`（<code>integer</code>）— 区域右下角局部结束 X 坐标，必须满足 `x1 <= x2 <= 23`。
    - `y2`（<code>integer</code>）— 区域右下角局部结束 Y 坐标，必须满足 `y1 <= y2 <= 23`。
    - `zone_type`（<code>string</code>）— 已定义的原生区域类型字符串 ID（如商店货物区或战利品分类区）。
    - `faction`（<code>string</code>）— 拥有该区域的已定义原生派系字符串 ID。
    - `name`（<code>string</code>）— 区域显示名称，最多 `4096` 个非 NUL 字节（可传空字符串 `""`）。
    - `filter`（<code>string</code>）— 自定义战利品过滤表达式，最多 `4096` 个非 NUL 字节；仅当 `zone_type` 为支持过滤器的战利品区域时可传非空字符串，否则必须传 `""`。
- **返回值**
    - 无返回值；若上下文已失效、处于只读状态、参数越界或超出 8192 步操作预算，将直接抛出 Lua 运行时错误。

<!-- ccb-lua-function:ScriptMapgenContext.random_chance -->
#### `ScriptMapgenContext:random_chance(numerator, denominator)` {#scriptmapgencontext-random_chance}

使用当前地图生成上下文绑定的确定性随机数发生器执行 `numerator / denominator` 分数概率检定。消耗 `1` 点操作预算。

- **参数**
    - `numerator`（<code>integer</code>）— 概率分子，必须满足 `0 <= numerator <= denominator`（为 `0` 时恒返回 `false`，等于 `denominator` 时恒返回 `true`）。
    - `denominator`（<code>integer</code>）— 概率分母，必须满足 `1 <= denominator <= 1000000000`。
- **返回值**
    - 返回布尔值：随机检定命中时返回 `true`，未命中时返回 `false`。

<!-- ccb-lua-function:ScriptMapgenContext.random_int -->
#### `ScriptMapgenContext:random_int(minimum, maximum)` {#scriptmapgencontext-random_int}

使用当前地图生成上下文绑定的确定性随机数发生器，在闭区间 `[minimum, maximum]` 内均匀抽取一个随机整数。消耗 `1` 点操作预算。

- **参数**
    - `minimum`（<code>integer</code>）— 随机区间下界（含），必须满足 `-1000000000 <= minimum <= maximum`。
    - `maximum`（<code>integer</code>）— 随机区间上界（含），必须满足 `minimum <= maximum <= 1000000000`。
- **返回值**
    - 返回闭区间 `[minimum, maximum]` 内的均匀随机整数。

<!-- ccb-lua-function:ScriptMapgenContext.remove_field -->
#### `ScriptMapgenContext:remove_field(x, y, field_id)` {#scriptmapgencontext-remove_field}

移除局部坐标 `(x, y)` 处指定类型的地图场地。消耗 `1` 点操作预算。

- **参数**
    - `x`（<code>integer</code>）— 当前 `24x24` 大地图格内的局部 X 坐标，取值范围 `0..23`。
    - `y`（<code>integer</code>）— 当前 `24x24` 大地图格内的局部 Y 坐标，取值范围 `0..23`。
    - `field_id`（<code>string</code>）— 要移除的已定义原生场地类型字符串 ID。
- **返回值**
    - 返回布尔值：移除前该格确实存在该场地时返回 `true`，原本就不存在时返回 `false`。

<!-- ccb-lua-function:ScriptMapgenContext.reset -->
#### `ScriptMapgenContext:reset(terrain_id)` {#scriptmapgencontext-reset}

彻底清空整个 `24x24` 大地图格上每一格的地面物品、场地、陷阱与家具，并将全部 `576` 格地形统一重置为指定地形。固定消耗 `576`（`24 * 24`）点操作预算。

- **参数**
    - `terrain_id`（<code>string</code>）— 用于铺满全图的已定义原生地形字符串 ID（如 `"t_dirt"`、`"t_rock_floor"`）。
- **返回值**
    - 无返回值；若上下文已失效、处于只读状态、参数越界或超出 8192 步操作预算，将直接抛出 Lua 运行时错误。

<!-- ccb-lua-function:ScriptMapgenContext.seast -->
#### `ScriptMapgenContext:seast()` {#scriptmapgencontext-seast}

查询当前生成格东南方相邻大地图格的地形类型 ID（等价于 `get_nesw(5)`）。消耗 `1` 点操作预算。

- **参数**
    - 无需传参
- **返回值**
    - 返回东南方相邻大地图格的 `GameId`（类型为 `overmap_terrain`）。

<!-- ccb-lua-function:ScriptMapgenContext.set_computer_access_handler -->
#### `ScriptMapgenContext:set_computer_access_handler(x, y, handler_id)` {#scriptmapgencontext-set_computer_access_handler}

为局部坐标 `(x, y)` 处已存在的计算机终端绑定一个由当前 Lua-first Mod 注册的自定义访问回调。目标格必须已有计算机终端；消耗 `1` 点操作预算。

- **参数**
    - `x`（<code>integer</code>）— 当前 `24x24` 大地图格内的局部 X 坐标，取值范围 `0..23`。
    - `y`（<code>integer</code>）— 当前 `24x24` 大地图格内的局部 Y 坐标，取值范围 `0..23`。
    - `handler_id`（<code>string</code>）— 预先通过 `ccb.runtime.handler` 在当前 Mod 中注册的计算机访问处理器 ID（`1..256` 字节）。
- **返回值**
    - 无返回值；若上下文已失效、处于只读状态、参数越界或超出 8192 步操作预算，将直接抛出 Lua 运行时错误。

<!-- ccb-lua-function:ScriptMapgenContext.set_dir -->
#### `ScriptMapgenContext:set_dir(index, value)` {#scriptmapgencontext-set_dir}

向原生 `mapgendata` 的八方向因子槽位写入整数值。消耗 `1` 点操作预算。

- **参数**
    - `index`（<code>integer</code>）— 八方向编号，取值范围 `0..7`：`0` 北、`1` 东、`2` 南、`3` 西、`4` 东北、`5` 东南、`6` 西南、`7` 西北。
    - `value`（<code>integer</code>）— 要写入的方向因子整数，取值范围 `-1000000..1000000`。
- **返回值**
    - 无返回值；若上下文已失效、处于只读状态、参数越界或超出 8192 步操作预算，将直接抛出 Lua 运行时错误。

<!-- ccb-lua-function:ScriptMapgenContext.set_furniture -->
#### `ScriptMapgenContext:set_furniture(x, y, id)` {#scriptmapgencontext-set_furniture}

使用强类型 `GameId` 设置或清除局部坐标 `(x, y)` 处的家具。消耗 `1` 点操作预算。

- **参数**
    - `x`（<code>integer</code>）— 当前 `24x24` 大地图格内的局部 X 坐标，取值范围 `0..23`。
    - `y`（<code>integer</code>）— 当前 `24x24` 大地图格内的局部 Y 坐标，取值范围 `0..23`。
    - `id`（<code>GameId|nil</code>）— 目标家具的 `GameId`（种类须为 `furniture`）；传入 `nil` 时清除该格原有家具（置为 `f_null`）。
- **返回值**
    - 返回布尔值：底层地图成功设置或清除该格家具时返回 `true`，否则返回 `false`。

<!-- ccb-lua-function:ScriptMapgenContext.set_furniture_id -->
#### `ScriptMapgenContext:set_furniture_id(x, y, id)` {#scriptmapgencontext-set_furniture_id}

使用字符串 ID 设置或清除局部坐标 `(x, y)` 处的家具。消耗 `1` 点操作预算。

- **参数**
    - `x`（<code>integer</code>）— 当前 `24x24` 大地图格内的局部 X 坐标，取值范围 `0..23`。
    - `y`（<code>integer</code>）— 当前 `24x24` 大地图格内的局部 Y 坐标，取值范围 `0..23`。
    - `id`（<code>string</code>）— 已定义的原生家具字符串 ID；传入空字符串 `""` 时清除该格原有家具（置为 `f_null`）。
- **返回值**
    - 返回布尔值：底层地图成功设置或清除该格家具时返回 `true`，否则返回 `false`。

<!-- ccb-lua-function:ScriptMapgenContext.set_graffiti -->
#### `ScriptMapgenContext:set_graffiti(x, y, text)` {#scriptmapgencontext-set_graffiti}

在局部坐标 `(x, y)` 处写入或清除地面/墙面涂鸦文字。消耗 `1` 点操作预算。

- **参数**
    - `x`（<code>integer</code>）— 当前 `24x24` 大地图格内的局部 X 坐标，取值范围 `0..23`。
    - `y`（<code>integer</code>）— 当前 `24x24` 大地图格内的局部 Y 坐标，取值范围 `0..23`。
    - `text`（<code>string</code>）— 要写入的涂鸦内容（最多 `4096` 个非 NUL 字节）；传入空字符串 `""` 时删除该格已有的涂鸦。
- **返回值**
    - 无返回值；若上下文已失效、处于只读状态、参数越界或超出 8192 步操作预算，将直接抛出 Lua 运行时错误。

<!-- ccb-lua-function:ScriptMapgenContext.set_item_faction -->
#### `ScriptMapgenContext:set_item_faction(x1, y1, x2, y2, faction)` {#scriptmapgencontext-set_item_faction}

将闭合局部矩形 `(x1, y1)..(x2, y2)` 内所有地面物品（及其容器内物品）的所有权设为指定派系，不会修改载具、载具货舱物品、NPC、家具或地形。修改前会一次性预扣“涉及格数 + 顶层地面物品总数”的操作预算；若回调失败，子地图事务会自动恢复原有归属。

- **参数**
    - `x1`（<code>integer</code>）— 矩形左上角局部起始 X 坐标，取值范围 `0..23`。
    - `y1`（<code>integer</code>）— 矩形左上角局部起始 Y 坐标，取值范围 `0..23`。
    - `x2`（<code>integer</code>）— 矩形右下角局部结束 X 坐标，必须满足 `x1 <= x2 <= 23`。
    - `y2`（<code>integer</code>）— 矩形右下角局部结束 Y 坐标，必须满足 `y1 <= y2 <= 23`。
    - `faction`（<code>string</code>）— 已存在的非空派系字符串 ID（`1..256` 字节）。
- **返回值**
    - 无返回值；若上下文已失效、处于只读状态、参数越界或超出 8192 步操作预算，将直接抛出 Lua 运行时错误。

<!-- ccb-lua-function:ScriptMapgenContext.set_terrain -->
#### `ScriptMapgenContext:set_terrain(x, y, id)` {#scriptmapgencontext-set_terrain}

使用强类型 `GameId` 修改局部坐标 `(x, y)` 处的地形。消耗 `1` 点操作预算。

- **参数**
    - `x`（<code>integer</code>）— 当前 `24x24` 大地图格内的局部 X 坐标，取值范围 `0..23`。
    - `y`（<code>integer</code>）— 当前 `24x24` 大地图格内的局部 Y 坐标，取值范围 `0..23`。
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 目标地形的 `GameId`（种类必须为有效的 `terrain`）。
- **返回值**
    - 返回布尔值：底层地图成功更新该格地形时返回 `true`，否则返回 `false`。

<!-- ccb-lua-function:ScriptMapgenContext.set_terrain_id -->
#### `ScriptMapgenContext:set_terrain_id(x, y, id)` {#scriptmapgencontext-set_terrain_id}

使用字符串 ID 修改局部坐标 `(x, y)` 处的地形。消耗 `1` 点操作预算。

- **参数**
    - `x`（<code>integer</code>）— 当前 `24x24` 大地图格内的局部 X 坐标，取值范围 `0..23`。
    - `y`（<code>integer</code>）— 当前 `24x24` 大地图格内的局部 Y 坐标，取值范围 `0..23`。
    - `id`（<code>string</code>）— 已定义的非空原生地形字符串 ID（`1..256` 字节）。
- **返回值**
    - 返回布尔值：底层地图成功更新该格地形时返回 `true`，否则返回 `false`。

<!-- ccb-lua-function:ScriptMapgenContext.set_trap -->
#### `ScriptMapgenContext:set_trap(x, y, id)` {#scriptmapgencontext-set_trap}

使用强类型 `GameId` 在局部坐标 `(x, y)` 处布置或拆除陷阱。消耗 `1` 点操作预算。

- **参数**
    - `x`（<code>integer</code>）— 当前 `24x24` 大地图格内的局部 X 坐标，取值范围 `0..23`。
    - `y`（<code>integer</code>）— 当前 `24x24` 大地图格内的局部 Y 坐标，取值范围 `0..23`。
    - `id`（<code>GameId|nil</code>）— 目标陷阱的 `GameId`（种类须为 `trap`）；传入 `nil` 时清除该格陷阱（置为 `tr_null`）。
- **返回值**
    - 返回布尔值：操作后该格实际陷阱与目标一致时返回 `true`，否则返回 `false`。

<!-- ccb-lua-function:ScriptMapgenContext.set_trap_id -->
#### `ScriptMapgenContext:set_trap_id(x, y, id)` {#scriptmapgencontext-set_trap_id}

使用字符串 ID 在局部坐标 `(x, y)` 处布置或拆除陷阱。消耗 `1` 点操作预算。

- **参数**
    - `x`（<code>integer</code>）— 当前 `24x24` 大地图格内的局部 X 坐标，取值范围 `0..23`。
    - `y`（<code>integer</code>）— 当前 `24x24` 大地图格内的局部 Y 坐标，取值范围 `0..23`。
    - `id`（<code>string</code>）— 已定义的原生陷阱字符串 ID；传入空字符串 `""` 时清除该格陷阱（置为 `tr_null`）。
- **返回值**
    - 返回布尔值：操作后该格实际陷阱与目标一致时返回 `true`，否则返回 `false`。

<!-- ccb-lua-function:ScriptMapgenContext.south -->
#### `ScriptMapgenContext:south()` {#scriptmapgencontext-south}

查询当前生成格正南方相邻大地图格的地形类型 ID（等价于 `get_nesw(2)`）。消耗 `1` 点操作预算。

- **参数**
    - 无需传参
- **返回值**
    - 返回正南方相邻大地图格的 `GameId`（类型为 `overmap_terrain`）。

<!-- ccb-lua-function:ScriptMapgenContext.swest -->
#### `ScriptMapgenContext:swest()` {#scriptmapgencontext-swest}

查询当前生成格西南方相邻大地图格的地形类型 ID（等价于 `get_nesw(6)`）。消耗 `1` 点操作预算。

- **参数**
    - 无需传参
- **返回值**
    - 返回西南方相邻大地图格的 `GameId`（类型为 `overmap_terrain`）。

<!-- ccb-lua-function:ScriptMapgenContext.terrain_at -->
#### `ScriptMapgenContext:terrain_at(x, y)` {#scriptmapgencontext-terrain_at}

读取局部坐标 `(x, y)` 格当前的地形类型 ID。消耗 `1` 点操作预算。

- **参数**
    - `x`（<code>integer</code>）— 当前 `24x24` 大地图格内的局部 X 坐标，取值范围 `0..23`。
    - `y`（<code>integer</code>）— 当前 `24x24` 大地图格内的局部 Y 坐标，取值范围 `0..23`。
- **返回值**
    - 返回该格当前地形的 `GameId`（类型为 `terrain`）。

<!-- ccb-lua-function:ScriptMapgenContext.trap_at -->
#### `ScriptMapgenContext:trap_at(x, y)` {#scriptmapgencontext-trap_at}

读取局部坐标 `(x, y)` 格当前的陷阱类型 ID。消耗 `1` 点操作预算。

- **参数**
    - `x`（<code>integer</code>）— 当前 `24x24` 大地图格内的局部 X 坐标，取值范围 `0..23`。
    - `y`（<code>integer</code>）— 当前 `24x24` 大地图格内的局部 Y 坐标，取值范围 `0..23`。
- **返回值**
    - 若该格布有陷阱则返回 `GameId`（类型为 `trap`）；若无陷阱（`tr_null`）则返回 `nil`。

<!-- ccb-lua-function:ScriptMapgenContext.valid -->
#### `ScriptMapgenContext:valid()` {#scriptmapgencontext-valid}

检查当前地图生成上下文是否仍然处于活跃回调有效期内。回调结束返回后该句柄会自动失效，此后调用除 `valid()` 外的任何方法都会抛出错误；此检查不消耗操作预算。

- **参数**
    - 无需传参
- **返回值**
    - 返回布尔值：上下文仍绑定在当前活跃的地图生成回调事务中时返回 `true`，已失效时返回 `false`。

<!-- ccb-lua-function:ScriptMapgenContext.west -->
#### `ScriptMapgenContext:west()` {#scriptmapgencontext-west}

查询当前生成格正西方相邻大地图格的地形类型 ID（等价于 `get_nesw(3)`）。消耗 `1` 点操作预算。

- **参数**
    - 无需传参
- **返回值**
    - 返回正西方相邻大地图格的 `GameId`（类型为 `overmap_terrain`）。

<!-- ccb-lua-function:ScriptMapgenContext.zlevel -->
#### `ScriptMapgenContext:zlevel()` {#scriptmapgencontext-zlevel}

查询当前正在生成或后处理的大地图格所在的垂直高度层（Z 层）。消耗 `1` 点操作预算。

- **参数**
    - 无需传参
- **返回值**
    - 返回当前大地图格的整数 Z 层坐标（`0` 为地表，正数为高空/楼上，负数为地下）。

### 地图增量补丁 · `MapgenPatch` {#mapgenpatch}

<!-- ccb-lua-class:MapgenPatch -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:13910</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13910)

对现有地图生成方案做局部修改的补丁对象。

**函数与方法 (14):**

<!-- ccb-lua-function:MapgenPatch.clear_items -->
#### `MapgenPatch:clear_items(x1, y1, x2, y2)` {#mapgenpatch-clear_items}

向补丁添加一条按原生阶段执行的区域物品清理指令，移除闭合局部矩形 `(x1, y1)..(x2, y2)` 内的地面物品，并参与原生地图生成的碰撞检查。

- **参数**
    - `x1`（<code>integer</code>）— 清理矩形左上角的局部起始 X 坐标，取值范围 `0..23`。
    - `y1`（<code>integer</code>）— 清理矩形左上角的局部起始 Y 坐标，取值范围 `0..23`。
    - `x2`（<code>integer</code>）— 清理矩形右下角的局部结束 X 坐标，必须满足 `x1 <= x2 <= 23`。
    - `y2`（<code>integer</code>）— 清理矩形右下角的局部结束 Y 坐标，必须满足 `y1 <= y2 <= 23`。
- **返回值**
    - 无返回值；直接在当前 MapgenPatch 对象上原地记录该指令，不支持链式调用。

<!-- ccb-lua-function:MapgenPatch.erase_before_terrain -->
#### `MapgenPatch:erase_before_terrain()` {#mapgenpatch-erase_before_terrain}

开启补丁的“铺设地形前清空地块”模式：凡是本补丁放置新地形的格子，都会先擦除原有的家具、陷阱与物品。与 `preserve_tile_contents()` 互斥，后调用者会覆盖前者的标志。

- **参数**
    - 无需传参
- **返回值**
    - 无返回值；直接在当前 MapgenPatch 对象上原地记录该指令，不支持链式调用。

<!-- ccb-lua-function:MapgenPatch.furniture -->
#### `MapgenPatch:furniture(x, y, id)` {#mapgenpatch-furniture}

在指定局部坐标或矩形区间内声明家具放置规则，支持固定家具 ID 或带正整数权重的候选家具表。

- **参数**
    - `x`（<code>MapgenPatchRange</code>）— 局部 X 坐标（`0..23` 的整数）或递增二元闭区间 `{min_x, max_x}`。
    - `y`（<code>MapgenPatchRange</code>）— 局部 Y 坐标（`0..23` 的整数）或递增二元闭区间 `{min_y, max_y}`。
    - `id`（<code>string|MapgenPatchChoices</code>）— 单个已定义的原生家具字符串 ID，或非空候选列表 `MapgenPatchChoices`（元素可为默认权重 `1` 的字符串 ID，或 `{id, weight}` 二元表，其中 `weight >= 1`）。
- **返回值**
    - 无返回值；直接在当前 MapgenPatch 对象上原地记录该指令，不支持链式调用。

<!-- ccb-lua-function:MapgenPatch.keep_orientation -->
#### `MapgenPatch:keep_orientation()` {#mapgenpatch-keep_orientation}

锁定本补丁的局部坐标朝向（启用 `no_underlying_rotate`），使其在应用到带有旋转方向的目标大地图格时不再随底层大地图格旋转，始终按固定局部坐标落位。

- **参数**
    - 无需传参
- **返回值**
    - 无返回值；直接在当前 MapgenPatch 对象上原地记录该指令，不支持链式调用。

<!-- ccb-lua-function:MapgenPatch.place_item_group -->
#### `MapgenPatch:place_item_group(group, x, y, options)` {#mapgenpatch-place_item_group}

在指定局部坐标或闭合矩形区间内按原生规则抽样放置一个物品组。

- **参数**
    - `group`（<code>string</code>）— 已定义的原生物品组字符串 ID。
    - `x`（<code>MapgenPatchRange</code>）— 局部 X 坐标（`0..23` 的整数）或递增二元闭区间 `{min_x, max_x}`。
    - `y`（<code>MapgenPatchRange</code>）— 局部 Y 坐标（`0..23` 的整数）或递增二元闭区间 `{min_y, max_y}`。
    - `options`（[<code>MapgenPatchItemGroupOptions</code>](class-index.md#mapgenpatchitemgroupoptions)，可选）— 可选 `MapgenPatchItemGroupOptions` 表：支持 `chance`（`1..100` 整数或 `{min, max}` 区间，省略时默认为 `100`）与 `repetitions`（重复抽样次数，`0..32767` 整数或 `{min, max}` 区间，省略时默认为 `1`）。
- **返回值**
    - 无返回值；直接在当前 MapgenPatch 对象上原地记录该指令，不支持链式调用。

<!-- ccb-lua-function:MapgenPatch.preserve_tile_contents -->
#### `MapgenPatch:preserve_tile_contents()` {#mapgenpatch-preserve_tile_contents}

开启补丁的“保留格内既有内容”模式（启用 `allow_terrain_under_other_data`）：本补丁铺设新地形时保留格上原有的家具、陷阱与物品。与 `erase_before_terrain()` 互斥，后调用者会覆盖前者的标志。

- **参数**
    - 无需传参
- **返回值**
    - 无返回值；直接在当前 MapgenPatch 对象上原地记录该指令，不支持链式调用。

<!-- ccb-lua-function:MapgenPatch.remove_npc -->
#### `MapgenPatch:remove_npc(template, unique_id)` {#mapgenpatch-remove_npc}

在目标大地图格内移除同时匹配指定 NPC 模板 ID 与唯一标识（`unique_id`）的存活 NPC。

- **参数**
    - `template`（<code>string</code>）— 有效的原生 NPC 模板字符串 ID。
    - `unique_id`（<code>string</code>）— 目标 NPC 的非空唯一标识符字符串（为空或模板无效时会直接报错）。
- **返回值**
    - 无返回值；直接在当前 MapgenPatch 对象上原地记录该指令，不支持链式调用。

<!-- ccb-lua-function:MapgenPatch.set_faction_owner -->
#### `MapgenPatch:set_faction_owner(faction, x, y)` {#mapgenpatch-set_faction_owner}

将指定局部坐标或闭合矩形区间内的物品与载具归属权统一指派给给定的原生派系。

- **参数**
    - `faction`（<code>string</code>）— 已存在的原生派系字符串 ID。
    - `x`（<code>MapgenPatchRange</code>）— 局部 X 坐标（`0..23` 的整数）或递增二元闭区间 `{min_x, max_x}`。
    - `y`（<code>MapgenPatchRange</code>）— 局部 Y 坐标（`0..23` 的整数）或递增二元闭区间 `{min_y, max_y}`。
- **返回值**
    - 无返回值；直接在当前 MapgenPatch 对象上原地记录该指令，不支持链式调用。

<!-- ccb-lua-function:MapgenPatch.spawn_group -->
#### `MapgenPatch:spawn_group(group, x, y, options)` {#mapgenpatch-spawn_group}

在指定局部坐标或闭合矩形区间内按原生地图生成怪物组抽样与刷怪密度规则生成怪物。

- **参数**
    - `group`（<code>string</code>）— 有效的原生怪物组字符串 ID。
    - `x`（<code>MapgenPatchRange</code>）— 局部 X 坐标（`0..23` 的整数）或递增二元闭区间 `{min_x, max_x}`。
    - `y`（<code>MapgenPatchRange</code>）— 局部 Y 坐标（`0..23` 的整数）或递增二元闭区间 `{min_y, max_y}`。
    - `options`（[<code>MapgenPatchMonsterOptions</code>](class-index.md#mapgenpatchmonsteroptions)，可选）— 可选 `MapgenPatchMonsterOptions` 表：支持 `repetitions`（`0..32767` 整数或区间）、`pack_size`（`1..32767` 整数或区间）、`mission_target`（布尔值，默认 `false`，绑定到 `run_update` 传入的活跃任务）及 `name`（`string&#124;LocalizedText` 生物名称）；同时省略 `repetitions` 与 `pack_size` 时按单只或零只模式放置。
- **返回值**
    - 无返回值；直接在当前 MapgenPatch 对象上原地记录该指令，不支持链式调用。

<!-- ccb-lua-function:MapgenPatch.spawn_monster -->
#### `MapgenPatch:spawn_monster(monster, x, y, options)` {#mapgenpatch-spawn_monster}

在指定局部坐标或闭合矩形区间内添加特定怪物类型的生成指令。

- **参数**
    - `monster`（<code>string</code>）— 有效且非 `null` 的原生怪物类型字符串 ID。
    - `x`（<code>MapgenPatchRange</code>）— 局部 X 坐标（`0..23` 的整数）或递增二元闭区间 `{min_x, max_x}`。
    - `y`（<code>MapgenPatchRange</code>）— 局部 Y 坐标（`0..23` 的整数）或递增二元闭区间 `{min_y, max_y}`。
    - `options`（[<code>MapgenPatchMonsterSpawnOptions</code>](class-index.md#mapgenpatchmonsterspawnoptions)，可选）— 可选 `MapgenPatchMonsterSpawnOptions` 表：支持 `chance`（`1..100` 整数或 `{min, max}` 区间，表示刷怪密度缩放前的基础百分比概率，省略时默认 `100`）与 `repetitions`（`0..32767` 整数或区间；省略时最多生成 `1` 只）。
- **返回值**
    - 无返回值；直接在当前 MapgenPatch 对象上原地记录该指令，不支持链式调用。

<!-- ccb-lua-function:MapgenPatch.spawn_npc -->
#### `MapgenPatch:spawn_npc(template, x, y, options)` {#mapgenpatch-spawn_npc}

在指定局部坐标或闭合矩形区间内按原生 NPC 模板生成一名或多名 NPC。

- **参数**
    - `template`（<code>string</code>）— 有效的原生 NPC 模板字符串 ID。
    - `x`（<code>MapgenPatchRange</code>）— 局部 X 坐标（`0..23` 的整数）或递增二元闭区间 `{min_x, max_x}`。
    - `y`（<code>MapgenPatchRange</code>）— 局部 Y 坐标（`0..23` 的整数）或递增二元闭区间 `{min_y, max_y}`。
    - `options`（[<code>MapgenPatchNpcOptions</code>](class-index.md#mapgenpatchnpcoptions)，可选）— 可选 `MapgenPatchNpcOptions` 表：支持 `repetitions`（`0..32767` 整数或 `{min, max}` 区间，省略时默认 `1`）、`mission_target`（布尔值，默认 `false`，将最后生成的 NPC 绑定为活跃任务目标）及 `unique_id`（全局唯一 NPC 标识，若世界中已存在该 ID 则跳过生成）。
- **返回值**
    - 无返回值；直接在当前 MapgenPatch 对象上原地记录该指令，不支持链式调用。

<!-- ccb-lua-function:MapgenPatch.stamp -->
#### `MapgenPatch:stamp(layout, x, y, options)` {#mapgenpatch-stamp}

对另一个非空的 `MapgenPatch` 立即拍取快照，并安排在原生嵌套放置阶段（nested phase）盖印到指定局部坐标处。调用后对源 `layout` 的后续改动不会影响此处已拍下的快照；放置终点加上子布局尺寸仍须落在单个 `24x24` OMT 内。

- **参数**
    - `layout`（[<code>MapgenPatch</code>](#mapgenpatch)）— 作为子布局模板的另一个 `MapgenPatch` 对象，调用时内部必须至少已包含一条布置或清理指令，否则会报错。
    - `x`（<code>MapgenPatchRange</code>）— 局部起始 X 坐标（`0..23` 的整数）或递增二元闭区间 `{min_x, max_x}`，须保证 `max_x + layout宽 < 24`。
    - `y`（<code>MapgenPatchRange</code>）— 局部起始 Y 坐标（`0..23` 的整数）或递增二元闭区间 `{min_y, max_y}`，须保证 `max_y + layout高 < 24`。
    - `options`（[<code>MapgenPatchStampOptions</code>](class-index.md#mapgenpatchstampoptions)，可选）— 可选 `MapgenPatchStampOptions` 表：支持 `z`（相对当前层的整数 Z 层偏移，省略时默认为 `0`）与 `chance`（`1..100` 的整数盖印百分比概率，省略时默认为 `100`）。
- **返回值**
    - 无返回值；直接在当前 MapgenPatch 对象上原地记录该指令，不支持链式调用。

<!-- ccb-lua-function:MapgenPatch.stamp_named -->
#### `MapgenPatch:stamp_named(id, x, y, z)` {#mapgenpatch-stamp_named}

在原生嵌套放置阶段从已注册的嵌套地图生成（`nested_mapgen`）中选择一个布局并在指定局部坐标处展开其原生权重变体。

- **参数**
    - `id`（<code>string|MapgenPatchChoices</code>）— 已注册的原生 `nested_mapgen` 字符串 ID（或 `"null"` 表示跳过放置），或带正整数权重的候选表 `MapgenPatchChoices`（其中也可包含 `"null"` 作为留空权重项）。
    - `x`（<code>MapgenPatchRange</code>）— 局部起始 X 坐标（`0..23` 的整数）或递增二元闭区间 `{min_x, max_x}`。
    - `y`（<code>MapgenPatchRange</code>）— 局部起始 Y 坐标（`0..23` 的整数）或递增二元闭区间 `{min_y, max_y}`。
    - `z`（<code>integer</code>，可选）— 可选整数 Z 层相对偏移量；省略时默认为 `0`（即当前层）。
- **返回值**
    - 无返回值；直接在当前 MapgenPatch 对象上原地记录该指令，不支持链式调用。

<!-- ccb-lua-function:MapgenPatch.terrain -->
#### `MapgenPatch:terrain(x, y, id)` {#mapgenpatch-terrain}

在指定局部坐标或闭合矩形区间内声明地形放置规则，支持固定地形 ID 或带正整数权重的候选地形表。

- **参数**
    - `x`（<code>MapgenPatchRange</code>）— 局部 X 坐标（`0..23` 的整数）或递增二元闭区间 `{min_x, max_x}`。
    - `y`（<code>MapgenPatchRange</code>）— 局部 Y 坐标（`0..23` 的整数）或递增二元闭区间 `{min_y, max_y}`。
    - `id`（<code>string|MapgenPatchChoices</code>）— 单个已定义的原生地形字符串 ID，或非空候选列表 `MapgenPatchChoices`（元素可为默认权重 `1` 的字符串 ID，或 `{id, weight}` 二元表，其中 `weight >= 1`）。
- **返回值**
    - 无返回值；直接在当前 MapgenPatch 对象上原地记录该指令，不支持链式调用。

### 成就构建器 · `AchievementDefinition` {#achievementdefinition}

<!-- ccb-lua-class:AchievementDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4795</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4795)

成就与行为准则（Conduct）定义构建器，在内容加载阶段通过 `ccb.content.Achievement(options)` 或 `ccb.content.Conduct(options)` 创建并注册。Mod 作者用它声明面向玩家的自定义成就条目及其在成就界面中的前置遮蔽关系。成就定义仅支持新增注册（`add`），不支持编辑（`edit`）或替换（`replace`），所有配置方法均须在提交注册前完成链式调用。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (1):**

<!-- ccb-lua-function:AchievementDefinition.hidden_by -->
#### `AchievementDefinition:hidden_by(achievement_id)` {#achievementdefinition-hidden_by}

为当前成就追加一个前置遮蔽成就 ID：只要指定的另一个成就在界面中处于可见/未解锁遮蔽状态，本成就就会被隐藏。可多次调用以登记多个遮蔽来源。

- **参数**
    - `achievement_id`（<code>string</code>）— 用于遮蔽当前成就的另一个非空成就字符串 ID。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

### 活动类型构建器 · `ActivityTypeDefinition` {#activitytypedefinition}

<!-- ccb-lua-class:ActivityTypeDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4142</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4142)

角色持续活动类型构建器，在内容加载阶段通过 `ccb.content.ActivityType(options)` 创建（或通过 `edit_activity_type` 编辑）。Mod 作者在新增自定义耗时动作（如特殊制作、仪式、检修或交互过程）时，用它配置打断豁免项以及每回合与完成阶段的 Lua 策略回调。绑定的回调需预先通过 `ccb.runtime.handler` 注册，可在运行时返回 `ActivityPolicyResult` 动态延长剩余行动点或取消活动。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (3):**

<!-- ccb-lua-function:ActivityTypeDefinition.ignore -->
#### `ActivityTypeDefinition:ignore(distraction)` {#activitytypedefinition-ignore}

声明角色在执行本活动期间自动忽略的一种外界干扰源，避免因该类事件被迫中断活动。同一活动定义上每个干扰类型只能添加一次，重复或传空字符串会报错。

- **参数**
    - `distraction`（<code>&#x27;noise&#x27;|&#x27;pain&#x27;|&#x27;attacked&#x27;|&#x27;hostile_spotted_far&#x27;|&#x27;hostile_spotted_near&#x27;|&#x27;talked_to&#x27;|&#x27;asthma&#x27;|&#x27;motion_alarm&#x27;|&#x27;weather_change&#x27;|&#x27;portal_storm_popup&#x27;|&#x27;eoc&#x27;|&#x27;dangerous_field&#x27;|&#x27;hunger&#x27;|&#x27;thirst&#x27;|&#x27;temperature&#x27;|&#x27;mutation&#x27;|&#x27;oxygen&#x27;|&#x27;withdrawal&#x27;|&#x27;craft_step_complete&#x27;</code>）— 要豁免打断的原生干扰枚举字符串，可选值包括 `'noise'`、`'pain'`、`'attacked'`、`'hostile_spotted_far'`、`'hostile_spotted_near'`、`'talked_to'`、`'asthma'`、`'motion_alarm'`、`'weather_change'`、`'portal_storm_popup'`、`'eoc'`、`'dangerous_field'`、`'hunger'`、`'thirst'`、`'temperature'`、`'mutation'`、`'oxygen'`、`'withdrawal'` 或 `'craft_step_complete'`。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:ActivityTypeDefinition.on_finish -->
#### `ActivityTypeDefinition:on_finish(handler_id)` {#activitytypedefinition-on_finish}

绑定活动进入完成阶段（`phase = 'completion'`）时触发的 Lua 处理器回调。回调接收 `ActivityPolicyPayload`，返回 `nil` 时正常结束活动；若返回 `ActivityPolicyResult` 表，可通过 `cancel = true` 取消收尾，或返回正数 `moves_left` 让活动继续延长执行。

- **参数**
    - `handler_id`（<code>string</code>）— 预先通过 `ccb.runtime.handler` 注册的非空回调处理器字符串 ID。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:ActivityTypeDefinition.on_turn -->
#### `ActivityTypeDefinition:on_turn(handler_id)` {#activitytypedefinition-on_turn}

绑定活动每回合推进时（`phase = 'do_turn'`）触发的 Lua 处理器回调。回调接收 `ActivityPolicyPayload`，可返回 `nil` 维持原生进度扣减，或返回 `ActivityPolicyResult` 表以中途取消活动（`cancel = true`）或改写 `moves_total`、`moves_left` 等状态快照。

- **参数**
    - `handler_id`（<code>string</code>）— 预先通过 `ccb.runtime.handler` 注册的非空回调处理器字符串 ID。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

### 成瘾类型构建器 · `AddictionTypeDefinition` {#addictiontypedefinition}

<!-- ccb-lua-class:AddictionTypeDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3818</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3818)

成瘾类型定义构建器，在内容加载阶段通过 `ccb.content.AddictionType(options)` 创建并注册。Mod 作者在为自定义药物、食物或特殊物质设计成瘾与戒断机制时使用它，并通过 `:tick_policy(...)` 绑定周期性戒断发作逻辑。绑定的 Lua 回调必须严格返回单个布尔值，用于告知原生引擎本次发作是否产生了可感知的实际效果。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (1):**

<!-- ccb-lua-function:AddictionTypeDefinition.tick_policy -->
#### `AddictionTypeDefinition:tick_policy(handler_id)` {#addictiontypedefinition-tick_policy}

绑定该成瘾类型每次周期性检定发作时调用的 Lua 策略处理器。回调接收 `AddictionTickPolicyPayload`（含 `addiction_type_id`、`intensity`、`sated_turns` 与受影响角色的 `character` 句柄），且必须严格返回单个布尔值（`true` 表示本次检定产生了可感知的戒断或发作效果，`false` 表示无明显效果）。

- **参数**
    - `handler_id`（<code>string</code>）— 预先通过 `ccb.runtime.handler` 注册的成瘾周期回调处理器字符串 ID。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

### 弹药状态效果构建器 · `AmmoEffectDefinition` {#ammoeffectdefinition}

<!-- ccb-lua-class:AmmoEffectDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3753</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3753)

弹药与投射物特效定义构建器，在内容加载阶段通过 `ccb.content.AmmoEffect(options)` 创建并注册。Mod 作者在设计燃烧弹、毒气弹、破片榴弹、闪光弹、EMP 弹、法术附魔弹或带自定义命中逻辑的特殊弹药时使用。注意 `:shrapnel(...)` 必须紧跟在 `:explosion(...)` 之后配置；若需在投射物未命中生物、仅落于地面时仍触发附带法术，可额外开启 `:cast_spells_on_miss(true)`。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (12):**

<!-- ccb-lua-function:AmmoEffectDefinition.area_effect -->
#### `AmmoEffectDefinition:area_effect(options)` {#ammoeffectdefinition-area_effect}

向弹药特效追加一条落点范围状态效果，在投射物命中位置周围水平半径内对生物施加角色状态（`effect`）。可多次调用以叠加多种范围状态。

- **参数**
    - `options`（[<code>AmmoAreaEffectOptions</code>](class-index.md#ammoareaeffectoptions)）— `AmmoAreaEffectOptions` 配置表：必填 `effect`（原生角色状态 ID）；可选 `duration_turns`（持续回合数，默认 `1`）、`intensity_min`（最小强度，默认 `1`）、`intensity_max`（最大强度，默认等于 `intensity_min`）、`chance`（`0..100` 触发百分比，默认 `100`）、`radius`（非负水平半径，默认 `1`）、`hits_min`（最少受影响身体部位数，默认 `1`）、`hits_max`（最多受影响部位数，默认等于 `hits_min`）及 `all_body_parts`（布尔值，默认 `false`，为 `true` 时直接作用于全部身体部位）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:AmmoEffectDefinition.cast_spells_on_miss -->
#### `AmmoEffectDefinition:cast_spells_on_miss(enabled)` {#ammoeffectdefinition-cast_spells_on_miss}

配置当投射物未直接命中任何生物、仅落在地图格上时，是否依然在落点施放由 `:spell(...)` 绑定的附带法术。

- **参数**
    - `enabled`（<code>boolean</code>，可选）— 可选布尔值：为 `true`（或省略该参数）时未命中生物也会在落点触发法术；传入 `false` 时仅在直接命中目标时触发法术。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:AmmoEffectDefinition.emp -->
#### `AmmoEffectDefinition:emp()` {#ammoeffectdefinition-emp}

为该弹药开启电磁脉冲（EMP）落点效果，命中后会对影响范围内的电子设备、机械单位及生化插件目标触发原生 EMP 冲击。

- **参数**
    - 无需传参
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:AmmoEffectDefinition.explosion -->
#### `AmmoEffectDefinition:explosion(options)` {#ammoeffectdefinition-explosion}

为该弹药配置落点爆炸参数（威力、衰减系数、噪音上限、引燃标志与爆炸光效）。若还需附带破片杀伤，须在此方法之后继续调用 `:shrapnel(...)`。

- **参数**
    - `options`（[<code>AmmoExplosionOptions</code>](class-index.md#ammoexplosionoptions)）— `AmmoExplosionOptions` 配置表：含 `power`（非负爆炸威力，未填时为 `0.0`），以及可选 `distance_factor`（`0..1` 距离衰减保持率，默认 `0.8`）、`max_noise`（非负最大声响上限，默认 `90000000`）、`fire`（布尔值，是否引燃爆心区域，默认 `false`）和 `light`（自定义 `ExplosionLight` 光效 ID）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:AmmoEffectDefinition.field_burst -->
#### `AmmoEffectDefinition:field_burst(options)` {#ammoeffectdefinition-field_burst}

向弹药特效追加一条落点场地迸发规则，在命中点周围按三维半径生成火焰、烟雾、酸液或毒云等地图场地。可多次调用以同时迸发多种场地。

- **参数**
    - `options`（[<code>AmmoFieldBurstOptions</code>](class-index.md#ammofieldburstoptions)）— `AmmoFieldBurstOptions` 配置表：必填 `field`（原生场地类型 ID）；可选 `intensity_min`（最小强度，默认 `1`）、`intensity_max`（最大强度，默认等于 `intensity_min`）、`radius`（非负水平半径，默认 `1`）、`height`（非负垂直 Z 层半径，默认 `0`）、`chance`（每格 `0..100` 生成概率，默认 `100`）、`footprint`（供 AI 评估危险范围的非负尺寸提示，默认 `0`）及 `passable_only`（布尔值，默认 `false`，为 `true` 时仅在可通行格生成）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:AmmoEffectDefinition.flashbang -->
#### `AmmoEffectDefinition:flashbang()` {#ammoeffectdefinition-flashbang}

为该弹药开启原生闪光震撼弹（Flashbang）落点效果，对爆心周围生物造成强光致盲与巨响耳鸣干扰。

- **参数**
    - 无需传参
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:AmmoEffectDefinition.foamcrete -->
#### `AmmoEffectDefinition:foamcrete()` {#ammoeffectdefinition-foamcrete}

为该弹药开启原生泡沫混凝土（Foamcrete）凝固效果，使投射物在落点执行泡沫混凝土填充行为。

- **参数**
    - 无需传参
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:AmmoEffectDefinition.impact_policy -->
#### `AmmoEffectDefinition:impact_policy(handler_id)` {#ammoeffectdefinition-impact_policy}

绑定投射物命中结算时触发的自定义 Lua 策略回调。回调接收 `AmmoImpactPolicyPayload`（含 `ammo_effect_id`、`dealt_damage`、可选射击者句柄 `source`、可选受击者句柄 `target`、局部格快照 `position` 与绝对坐标 `absolute_position`），无需返回值。

- **参数**
    - `handler_id`（<code>string</code>）— 预先通过 `ccb.runtime.handler` 注册的命中回调处理器字符串 ID。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:AmmoEffectDefinition.on_hit -->
#### `AmmoEffectDefinition:on_hit(options)` {#ammoeffectdefinition-on_hit}

向弹药特效追加一条直接命中状态效果，当投射物击中生物时为其附加指定角色状态（如中毒、麻痹、流血等）。可多次调用以叠加多种直击状态。

- **参数**
    - `options`（[<code>AmmoOnHitOptions</code>](class-index.md#ammoonhitoptions)）— `AmmoOnHitOptions` 配置表：必填 `effect`（原生角色状态 ID）；可选 `duration_turns`（持续回合数，默认 `1`）、`intensity`（正整数效果强度，默认 `1`）及 `touch_skin`（布尔值，默认 `false`；设为 `true` 时要求投射物接触裸露皮肤或穿透护甲才生效）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:AmmoEffectDefinition.shrapnel -->
#### `AmmoEffectDefinition:shrapnel(options)` {#ammoeffectdefinition-shrapnel}

为弹药的落点爆炸附加破片杀伤与弹片回收参数。必须先调用 `:explosion(...)` 开启爆炸后再调用本方法。

- **参数**
    - `options`（[<code>AmmoShrapnelOptions</code>](class-index.md#ammoshrapneloptions)）— `AmmoShrapnelOptions` 配置表：可选 `casing_mass`（非负弹壳总质量，默认 `0`）、`fragment_mass`（单枚破片正数质量，默认 `0.005`）、`recovery`（`0..100` 可回收弹片百分比，默认 `0`）及 `drop`（回收破片对应的原生物品 ID，默认 `"null"` 表示不掉落物品）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:AmmoEffectDefinition.spell -->
#### `AmmoEffectDefinition:spell(spell_id, options)` {#ammoeffectdefinition-spell}

向弹药特效追加一个命中时自动施放的原生法术。默认仅在命中生物时触发，若希望落空打在地面也施放，请搭配 `:cast_spells_on_miss(true)` 使用。

- **参数**
    - `spell_id`（<code>string</code>）— 已定义的原生法术字符串 ID。
    - `options`（[<code>AmmoSpellOptions</code>](class-index.md#ammospelloptions)，可选）— 可选 `AmmoSpellOptions` 配置表：支持 `level`（非负法术等级，默认 `0`）与 `self`（布尔值，默认 `false`；设为 `true` 时以发射者自身而非落点坐标作为施法目标）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:AmmoEffectDefinition.trail -->
#### `AmmoEffectDefinition:trail(options)` {#ammoeffectdefinition-trail}

向弹药特效追加一条弹道尾迹规则，使投射物在飞行途经的格子上按概率留下指定地图场地（如曳光烟迹、火焰轨迹等）。

- **参数**
    - `options`（[<code>AmmoTrailOptions</code>](class-index.md#ammotrailoptions)）— `AmmoTrailOptions` 配置表：必填 `field`（原生场地类型 ID）；可选 `intensity_min`（最小场地强度，默认 `1`）、`intensity_max`（最大场地强度，默认等于 `intensity_min`）及 `chance`（途经每格的 `0..100` 生成百分比概率，默认 `100`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

### 身体结构构建器 · `AnatomyDefinition` {#anatomydefinition}

<!-- ccb-lua-class:AnatomyDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3098</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3098)

生物解剖结构定义构建器，在内容加载阶段通过 `ccb.content.Anatomy(options)` 创建（或通过 `edit_anatomy` 编辑）。Mod 作者在为新种族、异形怪物或特殊躯体结构组装一套完整的身体部位集合时使用。每个通过 `:part(...)` 加入的 `BodyPart` ID 在同一解剖定义内必须唯一且非空，可引用原生部位或同一事务内新建的部位。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (1):**

<!-- ccb-lua-function:AnatomyDefinition.part -->
#### `AnatomyDefinition:part(body_part_id)` {#anatomydefinition-part}

向当前解剖结构定义中追加一个身体部位 ID。同一解剖结构内不得重复添加相同部位，否则会抛出运行时错误。

- **参数**
    - `body_part_id`（<code>string</code>）— 已存在的原生 `BodyPart` 字符串 ID，或同一内容事务中新建的 `BodyPart` ID（不能为空且不能重复）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

### 字符画艺术构建器 · `AsciiArtDefinition` {#asciiartdefinition}

<!-- ccb-lua-class:AsciiArtDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3481</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3481)

多行字符画（ASCII Art）定义构建器，在内容加载阶段通过 `ccb.content.AsciiArt(options)` 创建（或通过 `edit_ascii_art` 编辑）。Mod 作者在为物品详情面板或检视说明制作带颜色标签的终端字符插画时使用。每行文本在剥离颜色标签后的终端显示宽度不得超过 `41` 个字符格，否则会直接报错。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (1):**

<!-- ccb-lua-function:AsciiArtDefinition.line -->
#### `AsciiArtDefinition:line(text)` {#asciiartdefinition-line}

按从上到下的显示顺序向字符画定义追加一行文本，支持内嵌原生颜色标签（如 `<color_red>...</color>`）。剥离颜色标签后，单行实际终端单元格宽度（`utf8_width`）最多为 `41` 格，超宽会直接报错。

- **参数**
    - `text`（<code>string</code>）— 单行字符画字符串（可为空字符串以表示空行；去除颜色标签后的显示宽度不得超过 `41` 个终端字符格）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

### 攻击向量构建器 · `AttackVectorDefinition` {#attackvectordefinition}

<!-- ccb-lua-class:AttackVectorDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4244</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4244)

近战与武术攻击媒介（Attack Vector）定义构建器，在内容加载阶段通过 `ccb.content.AttackVector(options)` 创建，供武术招式（`TechniqueDefinition:attack_vector`）引用。Mod 作者在定义拳击、踢击、啃咬、尾击、翅膀拍击或特定义体/变异肢体攻击方式时，用它声明可用施力肢体、接触子部位以及健康肢体数量与标志位限制。所有追加的部位 ID 与标志 ID 均不能为空，且所需健康肢体数量必须为正整数。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (5):**

<!-- ccb-lua-function:AttackVectorDefinition.contact -->
#### `AttackVectorDefinition:contact(sub_body_part_id)` {#attackvectordefinition-contact}

向该攻击媒介添加一个作为打击接触面的子身体部位（`SubBodyPart`），用于判定接触护甲、累赘度与受伤结算。可多次调用以登记多个接触面。

- **参数**
    - `sub_body_part_id`（<code>string</code>）— 非空的原生子身体部位（`SubBodyPart`）字符串 ID。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:AttackVectorDefinition.forbids_flag -->
#### `AttackVectorDefinition:forbids_flag(flag_id)` {#attackvectordefinition-forbids_flag}

添加一条肢体禁用标志：若候选部位或角色带有该标志，则不允许使用该肢体施展此攻击媒介。

- **参数**
    - `flag_id`（<code>string</code>）— 非空的原生角色或身体部位标志字符串 ID。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:AttackVectorDefinition.limb -->
#### `AttackVectorDefinition:limb(body_part_id)` {#attackvectordefinition-limb}

向该攻击媒介添加一个允许发力执行此次攻击的身体部位（`BodyPart`）。若构造选项未开启 `strict_limbs`，原生系统还可自动替换解剖学相似部位。

- **参数**
    - `body_part_id`（<code>string</code>）— 非空的原生身体部位（`BodyPart`）字符串 ID。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:AttackVectorDefinition.requires_flag -->
#### `AttackVectorDefinition:requires_flag(flag_id)` {#attackvectordefinition-requires_flag}

添加一条肢体必需标志：候选施力部位（或角色）必须具备该标志才有资格施展此攻击媒介。

- **参数**
    - `flag_id`（<code>string</code>）— 非空的原生角色或身体部位标志字符串 ID。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:AttackVectorDefinition.requires_limb -->
#### `AttackVectorDefinition:requires_limb(kind, count)` {#attackvectordefinition-requires_limb}

添加一条全身解剖学前置条件，要求攻击者至少拥有指定数量的某类健康肢体（例如双腿站立或双翼平衡）才能使用此攻击媒介。

- **参数**
    - `kind`（<code>&#x27;head&#x27;|&#x27;torso&#x27;|&#x27;sensor&#x27;|&#x27;mouth&#x27;|&#x27;arm&#x27;|&#x27;hand&#x27;|&#x27;leg&#x27;|&#x27;foot&#x27;|&#x27;wing&#x27;|&#x27;tail&#x27;|&#x27;other&#x27;</code>）— 原生肢体解剖类别枚举字符串，可选值为 `'head'`、`'torso'`、`'sensor'`、`'mouth'`、`'arm'`、`'hand'`、`'leg'`、`'foot'`、`'wing'`、`'tail'` 或 `'other'`。
    - `count`（<code>integer</code>）— 所需的该类别健康肢体最少数量，必须为大于等于 `1` 的正整数。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

### 钝击伤害配置档案构建器 · `BashDamageProfileDefinition` {#bashdamageprofiledefinition}

<!-- ccb-lua-class:BashDamageProfileDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3509</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3509)

砸击破坏抗性曲线（Bash Damage Profile）定义构建器，在内容加载阶段通过 `ccb.content.BashDamageProfile(options)` 创建（或通过 `edit_bash_damage_profile` 编辑）。Mod 作者在为地形、家具或载具部件定制不同伤害类型在破坏检定中的折算倍率时使用。每个伤害类型对应一个有限非负倍率（`0` 表示该伤害类型无法对其造成砸击破坏，`1.0` 表示按原值结算），重复设置同一伤害类型会覆盖旧倍率。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (1):**

<!-- ccb-lua-function:BashDamageProfileDefinition.factor -->
#### `BashDamageProfileDefinition:factor(damage_type_id, multiplier)` {#bashdamageprofiledefinition-factor}

设置（或覆盖）该砸击破坏抗性曲线对指定伤害类型的敏感倍率，决定该种伤害在砸击地形、家具或载具部件时折算为有效结构破坏力的比例。

- **参数**
    - `damage_type_id`（<code>string</code>）— 非空的原生伤害类型（`DamageType`）字符串 ID。
    - `multiplier`（<code>number</code>）— 有限非负浮点数倍率（`0.0` 表示完全不受该伤害类型的砸击破坏，`1.0` 表示按 `100%` 威力折算，大于 `1.0` 表示易损放大）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

### 行为构建器 · `BehaviorDefinition` {#behaviordefinition}

<!-- ccb-lua-class:BehaviorDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2425</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2425)

AI 行为树节点定义构建器，在内容加载阶段通过 `ccb.content.Behavior(options)` 创建并注册，用于扩展怪物或 NPC 的决策树。分支节点通过 `options.strategy`（如 `sequential`、`fallback`、`utility`）配合 `:child(...)` 组织子节点，叶节点则通过 `options.goal` 指定最终目标；`goal` 与 `:child(...)` 互斥，不可同时设置。节点既可挂载原生 C++ 谓词（`when_native` / `score_native`），也可挂载通过 `ccb.runtime.handler` 注册的 Lua 判定与打分回调（`when` / `score`）。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (5):**

<!-- ccb-lua-function:BehaviorDefinition.child -->
#### `BehaviorDefinition:child(behavior_id)` {#behaviordefinition-child}

向行为树分支节点按遍历顺序追加一个子行为节点 ID。不能与叶节点的 `options.goal` 同时使用，且同一父节点下不允许重复添加相同的子节点 ID。

- **参数**
    - `behavior_id`（<code>string</code>）— 非空且在当前父节点下唯一的子行为节点 ID（可引用已有原生行为节点或同一内容事务中注册的节点）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:BehaviorDefinition.score -->
#### `BehaviorDefinition:score(handler_id, argument)` {#behaviordefinition-score}

为当前行为节点设置用于效用策略（`utility`）排序的自定义 Lua 打分回调。回调接收 `BehaviorPolicyPayload` 并须返回一个有限原生范围数值；重复调用 `:score(...)` 或 `:score_native(...)` 会覆盖节点上原有的打分策略。

- **参数**
    - `handler_id`（<code>string</code>）— 预先通过 `ccb.runtime.handler` 注册的非空打分回调处理器字符串 ID。
    - `argument`（<code>string</code>，可选）— 可选的透传参数字符串，将填入回调载荷的 `payload.argument` 字段；省略时默认为空字符串 `""`。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:BehaviorDefinition.score_native -->
#### `BehaviorDefinition:score_native(predicate_id, argument)` {#behaviordefinition-score_native}

为当前行为节点设置一个内置 C++ 原生行为打分谓词，用于效用策略（`utility`）评估。调用后会覆盖节点上先前设置的任何打分策略。

- **参数**
    - `predicate_id`（<code>string</code>）— 已注册的非空原生行为打分谓词字符串 ID。
    - `argument`（<code>string</code>，可选）— 可选的原生打分谓词附加参数字符串；省略时默认为空字符串 `""`。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:BehaviorDefinition.when -->
#### `BehaviorDefinition:when(handler_id, argument, inverted)` {#behaviordefinition-when}

向当前行为节点追加一条自定义 Lua 前置条件。回调接收 `BehaviorPolicyPayload` 并返回单个布尔值，只有所有前置条件均通过时行为树才会遍历进入该节点。

- **参数**
    - `handler_id`（<code>string</code>）— 预先通过 `ccb.runtime.handler` 注册的非空布尔判定回调处理器字符串 ID。
    - `argument`（<code>string</code>，可选）— 可选的透传参数字符串，将填入回调载荷的 `payload.argument` 字段；省略时默认为空字符串 `""`。
    - `inverted`（<code>boolean</code>，可选）— 可选布尔值：设为 `true` 时在行为树判定前对回调返回的布尔结果取反；省略时默认为 `false`。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:BehaviorDefinition.when_native -->
#### `BehaviorDefinition:when_native(predicate_id, argument, inverted)` {#behaviordefinition-when_native}

向当前行为节点追加一条内置 C++ 原生前置谓词条件，无需跨入 Lua 即可按原生 AI 状态判断是否允许遍历该节点。可多次调用以组合多条前置条件。

- **参数**
    - `predicate_id`（<code>string</code>）— 已注册的非空原生行为判定谓词字符串 ID。
    - `argument`（<code>string</code>，可选）— 可选的原生谓词附加参数字符串；省略时默认为空字符串 `""`。
    - `inverted`（<code>boolean</code>，可选）— 可选布尔值：设为 `true` 时对原生谓词的判定结果取反；省略时默认为 `false`。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

### 黑名单构建器 · `BlacklistDefinition` {#blacklistdefinition}

<!-- ccb-lua-class:BlacklistDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4813</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4813)

内容黑白名单定义构建器，在内容加载阶段通过 `ccb.content.Blacklist(options)` 创建，用于屏蔽或仅保留指定类型的物品、特质、怪物、开局剧本、职业或电量/温度移除规则。当 `options.whitelist = true` 时按白名单生效；其中仅 `kind = 'scenario'` 的名单支持 `replace` 替换注册，其余类型仅支持 `add` 追加注册。`:category(...)` 与 `:species(...)` 仅限在 `kind = 'monster'` 的怪物黑白名单上使用，否则会抛出运行时错误。

**函数与方法 (3):**

<!-- ccb-lua-function:BlacklistDefinition.category -->
#### `BlacklistDefinition:category(category_id)` {#blacklistdefinition-category}

按原生怪物分类（category）整类加入怪物黑名单或白名单。此方法仅限在构造时指定 `kind = 'monster'` 的名单上调用，用于其他名单类型会直接抛出运行时错误。

- **参数**
    - `category_id`（<code>string</code>）— 非空的原生怪物分类字符串 ID（如 `"CLASSIC"`、`"WILDLIFE"`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:BlacklistDefinition.entry -->
#### `BlacklistDefinition:entry(entry_id)` {#blacklistdefinition-entry}

向当前黑名单或白名单追加一个具体目标条目 ID，目标域由构造 `Blacklist` 时的 `options.kind` 决定（如物品、特质、怪物、剧本、职业或电量/温度移除项）。

- **参数**
    - `entry_id`（<code>string</code>）— 对应当前名单 `kind` 类别的非空原生内容字符串 ID。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:BlacklistDefinition.species -->
#### `BlacklistDefinition:species(species_id)` {#blacklistdefinition-species}

按原生怪物物种（species）整族加入怪物黑名单或白名单。此方法仅限在构造时指定 `kind = 'monster'` 的名单上调用，用于其他名单类型会直接抛出运行时错误。

- **参数**
    - `species_id`（<code>string</code>）— 非空的原生怪物物种字符串 ID（如 `"ZOMBIE"`、`"ROBOT"`、`"MUTANT"`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

### 身体图谱构建器 · `BodyGraphDefinition` {#bodygraphdefinition}

<!-- ccb-lua-class:BodyGraphDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3118</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3118)

身体结构图定义构建器（对应原生 `body_graph`），用于配置医疗与肢体状态界面中的字符画身体部位示意图。Mod 作者可通过 `ccb.content.BodyGraph(options)` 创建新定义或用 `ccb.content.edit_body_graph(id)` 克隆本 Mod 先前暂存的定义，再调用 `ccb.content.add`、`replace`、`edit` 或 `upsert` 提交注册。非镜像结构图的所有字符行必须保持相同的显示列宽（1 至 40 列），并将网格中的单字符符号映射到对应的身体部位、子部位或嵌套子图。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (2):**

<!-- ccb-lua-function:BodyGraphDefinition.part -->
#### `BodyGraphDefinition:part(symbol, options)` {#bodygraphdefinition-part}

将字符画行（`row`）中出现的一个唯一单列符号映射为可交互的身体结构图区域，关联对应的身体部位、子部位、嵌套结构图及选中高亮样式。同一结构图内每个 `symbol` 只能注册一次，重复或为空都会抛出错误。

- **参数**
    - `symbol`（<code>string</code>）— 在 `row()` 布局字符串中标识该区域的单个显示宽度字符符号；在同一 `BodyGraphDefinition` 内必须唯一且非空。
    - `options`（[<code>BodyGraphPartOptions</code>](class-index.md#bodygraphpartoptions)）— 区域配置表（`BodyGraphPartOptions`），可包含 `body_parts`（`BodyPart` ID 稠密数组）、`sub_body_parts`（`SubBodyPart` ID 稠密数组）、`nested_graph`（点击展开的子 `BodyGraph` ID）、`selected_color`（选中时的原生颜色名，省略时默认为 `"white"`）与 `display_symbol`（未提供 `fill_row` 时覆盖显示的单个字符）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:BodyGraphDefinition.row -->
#### `BodyGraphDefinition:row(row, fill_row)` {#bodygraphdefinition-row}

按自上而下的顺序向身体结构图追加一行符号网格，以及可选的同宽度视觉填充行。同一结构图的所有行必须具有一致的终端显示列宽（1 至 40 列）；若某一行提供了 `fill_row`，则该图的每一行都必须提供 `fill_row`，不可混用。

- **参数**
    - `row`（<code>string</code>）— 由各部位 `symbol` 与空白组成的单行布局字符串，显示宽度为 1 至 40 个终端字符格，所有行宽度必须一致。
    - `fill_row`（<code>string</code>，可选）— 可选的视觉填充字符行，显示宽度须与 `row` 完全一致，用于在部位完好时绘制实际外观字符或 `label_fill` 占位；要么对所有行都传入，要么全部省略。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

### 身体部件构建器 · `BodyPartDefinition` {#bodypartdefinition}

<!-- ccb-lua-class:BodyPartDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3008</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3008)

身体部位定义构建器（对应原生 `body_part`），用于声明生物与角色解剖结构中的单个肢体或器官，涵盖受击体积、基础生命值、天生护甲、徒手伤害、负重累赘、肢体评分与自带工具品质。可通过 `ccb.content.BodyPart(options)` 创建或用 `ccb.content.edit_body_part(id)` 编辑已暂存定义，并通过 `ccb.content.add`、`replace`、`edit` 或 `upsert` 注册到当前内容事务中。定义完成后可挂载到 `AnatomyDefinition` 与 `SubBodyPartDefinition` 中，所有跨定义引用支持指向引擎已有 ID 或同一事务内注册的新 ID。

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

设置该身体部位针对指定伤害类型的天生基础护甲抗性。若对同一 `damage_type` 多次调用，后设置的值会覆盖先前的护甲值。

- **参数**
    - `damage_type`（<code>string</code>）— 非空的伤害类型 ID（`DamageType`，可为引擎已有或同一事务内注册的 ID）。
    - `amount`（<code>number</code>）— 该部位对该伤害类型的天生护甲数值，必须为有限的非负浮点数。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:BodyPartDefinition.conditional_flag -->
#### `BodyPartDefinition:conditional_flag(id)` {#bodypartdefinition-conditional_flag}

为该身体部位添加一个受肢体状态制约的条件角色标志。仅当该部位当前生命值严格高于 `health_limit` 且最终累赘度严格低于 `encumbrance_limit` 时，拥有该部位的角色才会激活此标志。

- **参数**
    - `id`（<code>string</code>）— 条件生效的角色标志 ID（`JsonFlag`，如飞行、抓握等依赖肢体完好且未过度负重的特性标志）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:BodyPartDefinition.flag -->
#### `BodyPartDefinition:flag(flag_id)` {#bodypartdefinition-flag}

无条件为该身体部位定义附加一个原生 `JsonFlag` 标志（如假肢、机械肢体或特殊穿戴免疫判定标志）。

- **参数**
    - `flag_id`（<code>string</code>）— 非空的标志 ID（`JsonFlag`，可为引擎已有或同一事务内注册的 ID）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:BodyPartDefinition.hit_effect -->
#### `BodyPartDefinition:hit_effect(definition)` {#bodypartdefinition-hit_effect}

向该身体部位追加一条受击附加状态规则：当该部位受到满足类型与伤害阈值的攻击时，按概率与伤害增幅为受击部位或整个角色施加指定状态效果（`EffectType`）。可多次调用以叠加多条不同阈值或不同伤害类型的受击效果。

- **参数**
    - `definition`（[<code>BodyPartHitEffect</code>](class-index.md#bodyparthiteffect)）— 受击效果配置表（`BodyPartHitEffect`）：必填 `id`（施加的 `EffectType` ID）；可选 `global`（为 `true` 时作用于全身而非仅受击部位，默认 `false`）、`damage_type`（限定触发的 `DamageType` ID，省略则任意伤害均可触发）、`damage_threshold`（触发伤害阈值，默认 `1`）、`scale_increment`（每档增幅所需的额外伤害量，默认 `1.0`）、`chance`（基础触发百分比概率，默认 `100`）、`chance_scaling`（每档增幅叠加的概率，默认 `0`）、`intensity` / `intensity_scaling` / `max_intensity`（基础强度默认 `1`、每档强度增幅及上限）与 `duration` / `duration_scaling` / `max_duration`（基础持续回合数默认 `1`、每档回合增幅及上限）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:BodyPartDefinition.limb_score -->
#### `BodyPartDefinition:limb_score(limb_score_id, score, maximum)` {#bodypartdefinition-limb_score}

设置或更新该身体部位对某项肢体功能评分（`LimbScore`，如抓握、行走、平衡、视觉等）的基础贡献值与强化上限。重复传入相同的 `limb_score_id` 会覆盖先前的评分配置。

- **参数**
    - `limb_score_id`（<code>string</code>）— 非空的肢体评分类型 ID（`LimbScore`，可为引擎已有或同一事务内注册的 ID）。
    - `score`（<code>number</code>）— 该身体部位在完好无累赘状态下提供的基础评分支撑值（有限浮点数）。
    - `maximum`（<code>number</code>，可选）— 可选的评分上限（有限浮点数，必须 `>= score`），用于限制生化插件、突变或增益效果能将该部位此项评分提升到的最高值；省略时默认等于 `score`（即不允许超出基础值）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:BodyPartDefinition.limb_type -->
#### `BodyPartDefinition:limb_type(kind, weight)` {#bodypartdefinition-limb_type}

为该身体部位指定所属的肢体解剖分类及分类权重；一个部位可同时拥有多个分类，其中权重最高的分类将作为该部位的主肢体类型（`_primary_limb_type`）。若对同一 `kind` 再次调用，将更新该分类对应的权重。

- **参数**
    - `kind`（<code>&#x27;head&#x27;|&#x27;torso&#x27;|&#x27;sensor&#x27;|&#x27;mouth&#x27;|&#x27;arm&#x27;|&#x27;hand&#x27;|&#x27;leg&#x27;|&#x27;foot&#x27;|&#x27;wing&#x27;|&#x27;tail&#x27;|&#x27;other&#x27;</code>）— 肢体分类枚举字符串，可选值为 `'head'`、`'torso'`、`'sensor'`、`'mouth'`、`'arm'`、`'hand'`、`'leg'`、`'foot'`、`'wing'`、`'tail'` 或 `'other'`。
    - `weight`（<code>number</code>，可选）— 可选的分类权重（有限非负浮点数）；省略时默认为 `1.0`。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:BodyPartDefinition.quality -->
#### `BodyPartDefinition:quality(quality_id, level, disable_fraction)` {#bodypartdefinition-quality}

向该身体部位追加一项天生自带的工具品质（例如利爪提供切割、机械臂提供撬动或扳手品质），供制作与交互检定直接使用。当部位剩余生命值比例低于 `disable_fraction` 时，该自带工具品质会暂时失效。

- **参数**
    - `quality_id`（<code>string</code>）— 工具品质 ID（`ToolQuality`，可为引擎已有或同一事务内注册的 ID）。
    - `level`（<code>integer</code>）— 提供的工具品质整数等级。
    - `disable_fraction`（<code>number</code>，可选）— 可选的失效生命比例阈值，取值范围为 `0.0` 至 `1.0`（要求 `当前HP / 最大HP >= disable_fraction` 品质才保持激活）；省略时默认为 `0.0`。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:BodyPartDefinition.sub_part -->
#### `BodyPartDefinition:sub_part(id)` {#bodypartdefinition-sub_part}

向该身体部位追加一个下属的子身体部位（`SubBodyPart`），用于精细化计算护甲覆盖区域、分层累赘度与受击防护。

- **参数**
    - `id`（<code>string</code>）— 非空的子身体部位 ID（`SubBodyPart`，可为引擎已有或同一事务内注册的 ID）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:BodyPartDefinition.technique -->
#### `BodyPartDefinition:technique(id)` {#bodypartdefinition-technique}

为该身体部位添加一项肢体专属武术攻击招式（如撕咬、尾击、角顶）。战斗中仅当该部位当前生命值高于 `health_limit` 且通过 `technique_encumbrance_limit` 累赘度检定时，该招式才可触发。

- **参数**
    - `id`（<code>string</code>）— 武术招式 ID（原生 `martial_art` technique / `matec_id`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:BodyPartDefinition.unarmed_damage -->
#### `BodyPartDefinition:unarmed_damage(damage_type, amount, armor_penetration)` {#bodypartdefinition-unarmed_damage}

设置或替换该身体部位在徒手攻击时附带的指定类型基础伤害与护甲穿透值。若该部位此前已配置过相同的 `damage_type`，新条目将覆盖旧值。

- **参数**
    - `damage_type`（<code>string</code>）— 非空的伤害类型 ID（`DamageType`）。
    - `amount`（<code>number</code>）— 该伤害类型的基础徒手伤害数值（有限浮点数）。
    - `armor_penetration`（<code>number</code>，可选）— 可选的固定护甲穿透值（有限非负浮点数）；省略时默认为 `0.0`。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:BodyPartDefinition.weight_encumbrance -->
#### `BodyPartDefinition:weight_encumbrance(weight_mg, encumbrance)` {#bodypartdefinition-weight_encumbrance}

配置或更新一条按穿戴负载重量阶梯换算部位累赘度的阈值规则。相同毫克阈值重复调用时会覆盖对应的累赘度数值。

- **参数**
    - `weight_mg`（<code>integer</code>）— 触发该档累赘度的穿戴负载重量阈值，单位为毫克（`mg`，必须为非负整数）。
    - `encumbrance`（<code>integer</code>）— 达到该重量阈值时施加在部位上的整数累赘度。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

### 屠宰材料需求构建器 · `ButcheryRequirementDefinition` {#butcheryrequirementdefinition}

<!-- ccb-lua-class:ButcheryRequirementDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2196</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2196)

屠宰需求表定义构建器（对应原生 `butchery_requirement`），用于按工具速度档位、生物体型与屠宰动作类型配置所需的工具品质或组件需求。Mod 作者在自定义特殊尸体材质（如机械残骸、重甲巨兽）的解剖与屠宰门槛时，可通过 `ccb.content.ButcheryRequirement(options)` 创建定义并由 `HarvestDefinition` 的 `butchery_requirements` 字段引用。注意原生一致性校验要求每个速度档位都必须完整覆盖全部 5 种生物体型与全部 8 种屠宰动作。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (1):**

<!-- ccb-lua-function:ButcheryRequirementDefinition.requirement -->
#### `ButcheryRequirementDefinition:requirement(speed, size, butcher, requirement_id)` {#butcheryrequirementdefinition-requirement}

向屠宰需求表追加一行“速度档位 × 生物体型 × 屠宰动作 → 制作需求 ID”的映射记录。玩家执行屠宰时，引擎会在已满足工具/材料条件的档位中自动挑选 `speed` 最快的一档；一个完整定义下的每个 `speed` 档位都需覆盖全部 5 种体型与 8 种动作。

- **参数**
    - `speed`（<code>number</code>）— 该工具档位对应的屠宰速度倍率（有限非负浮点数，数值越高代表屠宰耗时越短）。
    - `size`（<code>string</code>）— 适用的生物体型枚举名称，必须为 `"TINY"`、`"SMALL"`、`"MEDIUM"`、`"LARGE"` 或 `"HUGE"` 之一。
    - `butcher`（<code>string</code>）— 屠宰处理动作枚举名称，必须为 `"BLEED"`（放血）、`"QUICK"`（快速屠宰）、`"FULL"`（完整屠宰）、`"FIELD_DRESS"`（开膛清理）、`"SKIN"`（剥皮）、`"QUARTER"`（肢解四分）、`"DISMEMBER"`（剁碎肢解）或 `"DISSECT"`（解剖）之一。
    - `requirement_id`（<code>string</code>）— 该组合解析到的原生工具/材料需求 ID（`Requirement`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

### 角色修正值构建器 · `CharacterModifierDefinition` {#charactermodifierdefinition}

<!-- ccb-lua-class:CharacterModifierDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3836</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3836)

角色修正项定义构建器（对应原生 `character_mod`），用于创建由 Lua 回调函数动态计算数值的角色能力或动作修正器。可通过 `ccb.content.CharacterModifier(options)` 创建（`operation` 默认按 `'multiply'` 乘法合成，也可设为 `'add'` 或 `'none'`），或用 `ccb.content.edit_character_modifier(id)` 编辑本 Mod 已暂存的定义。每个修正项都必须通过 `:evaluate_with(handler_id)` 绑定一个已在 `ccb.runtime.handler` 注册的求值回调。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (1):**

<!-- ccb-lua-function:CharacterModifierDefinition.evaluate_with -->
#### `CharacterModifierDefinition:evaluate_with(handler_id)` {#charactermodifierdefinition-evaluate_with}

绑定用于在运行时动态计算该角色修正项数值的 Lua 回调函数。每当引擎查询该修正项时都会调用此回调，传入 `CharacterModifierPayload`（含 `modifier_id`、关联 `skill_id` 及目标 `character` 句柄），并按定义的 `operation` 合成其返回的数值。

- **参数**
    - `handler_id`（<code>string</code>）— 已在 `ccb.runtime.handler` 中注册的具名回调函数 ID；该回调必须返回单个在原生浮点数范围内的有限数值（`number`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

### 城市构建器 · `CityDefinition` {#citydefinition}

<!-- ccb-lua-class:CityDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:5832</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5832)

预置城市定义构建器（对应原生 `city`），用于在自定义世界或固定地图场景中注册具有明确大地图坐标、规模与人口的命名城市记录。Mod 作者可通过 `ccb.content.City(options)` 创建或 `ccb.content.edit_city(id)` 修改本 Mod 已暂存的城市，并通过 `ccb.content.add`、`replace`、`edit` 或 `upsert` 提交。提交校验前必须完整设置 `database_id`、`pos_om`（大地图块坐标）以及 `pos`（大地图地形格坐标），否则事务校验会报错。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (6):**

<!-- ccb-lua-function:CityDefinition.database_id -->
#### `CityDefinition:database_id(value)` {#citydefinition-database_id}

设置该预置城市在引擎城市注册表中的原生整数数据库编号（必填项，提交校验前必须设置）。

- **参数**
    - `value`（<code>integer</code>）— 位于原生 32 位有符号整数范围内的城市数据库 ID。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:CityDefinition.name -->
#### `CityDefinition:name(value)` {#citydefinition-name}

设置该预置城市的显示名称字符串（未设置时默认为空字符串）。

- **参数**
    - `value`（<code>string</code>）— 城市名称字符串。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:CityDefinition.population -->
#### `CityDefinition:population(value)` {#citydefinition-population}

设置该预置城市的人口数量（未设置时默认为 `0`）。

- **参数**
    - `value`（<code>integer</code>）— 非负的原生整数人口值。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:CityDefinition.pos -->
#### `CityDefinition:pos(x, y)` {#citydefinition-pos}

设置城市中心在所属大地图块内部的大地图地形格坐标（`point_om_omt`，必填项）。既支持传入 `(x, y)` 两个整数参数，也支持省略 `y` 并直接传入二维数组 `{ x, y }` 或键值表 `{ x = ..., y = ... }`。

- **参数**
    - `x`（<code>integer|integer[]|{x: integer, y: integer}</code>）— 传入两个参数时为水平大地图地形格整数坐标 `x`；省略 `y` 时可传入包含两个原生整数的稠密数组 `{ x, y }` 或仅含 `x`、`y` 键的坐标表。
    - `y`（<code>integer</code>，可选）— 可选的垂直大地图地形格整数坐标 `y`；当首个参数已经是坐标数组或坐标表时应省略。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:CityDefinition.pos_om -->
#### `CityDefinition:pos_om(x, y)` {#citydefinition-pos_om}

设置该城市所在的大地图块绝对网格坐标（`point_abs_om`，必填项）。既支持传入 `(x, y)` 两个整数参数，也支持省略 `y` 并直接传入二维数组 `{ x, y }` 或键值表 `{ x = ..., y = ... }`。

- **参数**
    - `x`（<code>integer|integer[]|{x: integer, y: integer}</code>）— 传入两个参数时为大地图块水平整数坐标 `x`；省略 `y` 时可传入包含两个原生整数的稠密数组 `{ x, y }` 或仅含 `x`、`y` 键的坐标表。
    - `y`（<code>integer</code>，可选）— 可选的大地图块垂直整数坐标 `y`；当首个参数已经是坐标数组或坐标表时应省略。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:CityDefinition.size -->
#### `CityDefinition:size(value)` {#citydefinition-size}

设置该预置城市的规模半径指标（未设置时默认为 `-1`）。

- **参数**
    - `value`（<code>integer</code>）— 大于或等于 `-1` 的原生整数城市规模值（`-1` 表示未指定规模的原生哨兵值）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

### 攀爬辅助工具构建器 · `ClimbingAidDefinition` {#climbingaiddefinition}

<!-- ccb-lua-class:ClimbingAidDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3907</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3907)

攀爬辅助定义构建器（对应原生 `climbing_aid`），用于配置角色跨越 Z 轴高低差向下攀爬或缓降时的可用条件、最大落差、生理消耗与可选展开家具（如垂挂绳索）。当 Mod 新增钩爪、绳索道具、飞行/攀附突变或可攀爬载具部件时，可通过 `ccb.content.ClimbingAid(options)` 创建并用 `ccb.content.edit_climbing_aid(id)` 编辑。若启用了 `:deploy(furniture_id)` 在落点放置家具，则必须在 `:descent(options)` 中同时提供 `unavailable_text` 与单字节快捷键 `hotkey`。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (4):**

<!-- ccb-lua-function:ClimbingAidDefinition.available_when -->
#### `ClimbingAidDefinition:available_when(options)` {#climbingaiddefinition-available_when}

设置或覆盖该攀爬辅助手段的可用性判定条件，指定它来源于角色特性、突变、携带物品、周围地形家具还是载具部件。

- **参数**
    - `options`（[<code>ClimbingAidAvailabilityOptions</code>](class-index.md#climbingaidavailabilityoptions)）— 可用性配置表（`ClimbingAidAvailabilityOptions`）：必填 `category`（`'special'`、`'terrain_or_furniture'`、`'vehicle'`、`'item'`、`'character'` 或 `'trait'`）与 `flag`（匹配的能力、物品、特性、载具、地形或家具标识）；可选 `uses`（当 `category == 'item'` 时消耗的物品充能数，非负整数，默认 `0`）与 `range`（检测周围地形或家具的半径格数，非负整数，默认 `1`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:ClimbingAidDefinition.cost -->
#### `ClimbingAidDefinition:cost(options)` {#climbingaiddefinition-cost}

设置或覆盖角色使用该攀爬辅助手段完成下降时承受的疼痛、伤害、热量与口渴消耗。

- **参数**
    - `options`（[<code>ClimbingAidCostOptions</code>](class-index.md#climbingaidcostoptions)）— 消耗配置表（`ClimbingAidCostOptions`），包含四个可选的非负整数字段：`pain`（增加疼痛值，默认 `0`）、`damage`（造成伤害值，默认 `0`）、`kilocalories`（消耗千卡热量，默认 `0`）与 `thirst`（增加口渴值，默认 `0`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:ClimbingAidDefinition.deploy -->
#### `ClimbingAidDefinition:deploy(furniture_id)` {#climbingaiddefinition-deploy}

设置角色使用该攀爬辅助下降时在下方落点自动部署的原生家具（例如固定并垂下的长绳）。一旦配置了部署家具，`:descent(options)` 中就必须同时提供 `unavailable_text` 与单字符 `hotkey`。

- **参数**
    - `furniture_id`（<code>string</code>）— 部署在攀爬者下方地图格的原生家具 ID（`Furniture`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:ClimbingAidDefinition.descent -->
#### `ClimbingAidDefinition:descent(options)` {#climbingaiddefinition-descent}

配置该攀爬辅助手段支持的最大下降层数、是否容易原路爬回，以及攀爬菜单中的选项文案、确认提示与前后消息。

- **参数**
    - `options`（[<code>ClimbingAidDescentOptions</code>](class-index.md#climbingaiddescentoptions)）— 下降配置表（`ClimbingAidDescentOptions`）：必填单数文本 `menu_text`（菜单条目名）与 `confirm_text`（确认提示语）；可选 `max_height`（支持下降的最大 Z 层高差，默认 `1`，设为 `-1` 则禁用下降）、`easy_climb_back_up`（可轻松爬回的层高，非负整数，默认 `0`）、`allow_remaining_height`（落差超过 `max_height` 时是否允许只抵消部分坠落高度，默认 `true`）、`unavailable_text`（无法部署时的提示，调用 `deploy()` 时必填）、`hotkey`（0 或 1 字节的菜单快捷键，调用 `deploy()` 时必填）、`before_message`（下降前消息）与 `after_message`（下降后消息）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

### 衣物 Mod构建器 · `ClothingModDefinition` {#clothingmoddefinition}

<!-- ccb-lua-class:ClothingModDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3532</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3532)

衣物改装定义构建器（对应原生 `clothing_mod`），用于定义裁缝系统中消耗指定材料为护甲或衣物附加衬垫、装甲片等改装项的规则。可通过 `ccb.content.ClothingMod(options)` 创建或 `ccb.content.edit_clothing_mod(id)` 编辑，并在注册后允许玩家对兼容衣物执行加装或拆卸操作。每个改装可叠加多条 `:modifier(options)` 属性修正，并支持按衣物厚度（`'thickness'`）与覆盖率（`'coverage'`）比例缩放修正值。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (1):**

<!-- ccb-lua-function:ClothingModDefinition.modifier -->
#### `ClothingModDefinition:modifier(options)` {#clothingmoddefinition-modifier}

向衣物改装定义追加一条属性修正规则，调整加装该改装后衣物的防护值、保暖度或累赘度。可多次调用以让同一改装同时影响多项属性（如提高斩击防护的同时增加累赘度）。

- **参数**
    - `options`（[<code>ClothingModifierOptions</code>](class-index.md#clothingmodifieroptions)）— 衣物属性修正表（`ClothingModifierOptions`）：必填 `stat`（目标属性名，可选 `'acid'`、`'fire'`、`'bash'`、`'cut'`、`'bullet'`、`'encumbrance'` 或 `'warmth'`）与 `amount`（有限浮点数修正量）；可选 `scale`（由 `'thickness'` 和/或 `'coverage'` 组成的稠密数组，按衣物厚度或覆盖率比例乘算修正量）以及 `round_up`（布尔值，缩放结果是否向上取整，默认 `false`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

### 伤害信息顺序构建器 · `DamageInfoOrderDefinition` {#damageinfoorderdefinition}

<!-- ccb-lua-class:DamageInfoOrderDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3440</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3440)

伤害信息展示顺序定义构建器（对应原生 `damage_info_order`），用于控制指定伤害类型（`options.id`）在物品与角色详情界面各面板中的排序位置与显示开关。每当 Mod 新增自定义 `DamageType` 并希望其防护值或近战伤害出现在物品详情面板中时，可通过 `ccb.content.DamageInfoOrder(options)` 创建对应规则。同一定义中每个展示分区（如 `'protection'`、`'melee'` 等）最多只能调用一次 `:section(...)`，重复配置同一分区会抛出错误。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (1):**

<!-- ccb-lua-function:DamageInfoOrderDefinition.section -->
#### `DamageInfoOrderDefinition:section(section, order, show_type)` {#damageinfoorderdefinition-section}

为物品或角色信息界面中的指定展示分区注册该伤害类型的排序权重与显示开关。每个分区名在同一 `DamageInfoOrderDefinition` 上只能声明一次，重复声明同一分区会抛出运行时错误。

- **参数**
    - `section`（<code>&#x27;bionic&#x27;|&#x27;protection&#x27;|&#x27;pet_protection&#x27;|&#x27;melee&#x27;|&#x27;ablative&#x27;</code>）— 目标信息面板分区名称，必须为 `'bionic'`（生化防护）、`'protection'`（护甲防护）、`'pet_protection'`（宠物护甲防护）、`'melee'`（近战伤害）或 `'ablative'`（插板消融防护）之一。
    - `order`（<code>integer</code>）— 该伤害类型在此分区列表中的排序序号（原生 32 位有符号整数）。
    - `show_type`（<code>boolean</code>）— 布尔值；为 `true` 时在该分区展示此伤害类型，为 `false` 时隐藏。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

### 伤害类型构建器 · `DamageTypeDefinition` {#damagetypedefinition}

<!-- ccb-lua-class:DamageTypeDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6274</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6274)

伤害类型定义构建器（对应原生 `damage_type`），用于声明新的战斗或环境伤害属性、近战暴击倍率、抗性派生关系、免疫标志以及命中/受伤阶段的 Lua 回调。可通过 `ccb.content.DamageType(options)` 创建或 `ccb.content.edit_damage_type(id)` 编辑，并通过 `ccb.content.add`、`replace`、`edit` 或 `upsert` 注册。若为新伤害类型配置 `:derived(damage_type_id, factor)`，未单独声明该抗性的既有材质与护甲即可自动按基准伤害抗性乘算派生防护值。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (5):**

<!-- ccb-lua-function:DamageTypeDefinition.derived -->
#### `DamageTypeDefinition:derived(damage_type_id, factor)` {#damagetypedefinition-derived}

配置该伤害类型的派生基准伤害类型与换算系数。当材质或护甲未显式定义针对当前伤害类型的专属抗性时，引擎会自动取其对 `damage_type_id` 的抗性乘以 `factor` 作为派生抗性。

- **参数**
    - `damage_type_id`（<code>string</code>）— 作为抗性换算基准的源伤害类型 ID（非空 `DamageType` ID）。
    - `factor`（<code>number</code>）— 乘算在基准伤害类型抗性上的有限浮点数系数。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:DamageTypeDefinition.immune_character_flag -->
#### `DamageTypeDefinition:immune_character_flag(flag)` {#damagetypedefinition-immune_character_flag}

向该伤害类型的角色免疫集合中添加一个标志；凡是拥有该标志的角色（来自特性、突变、装备或状态）均完全免疫此伤害。

- **参数**
    - `flag`（<code>string</code>）— 非空的角色标志 ID（`JsonFlag` / 角色特性标志字符串）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:DamageTypeDefinition.immune_monster_flag -->
#### `DamageTypeDefinition:immune_monster_flag(flag)` {#damagetypedefinition-immune_monster_flag}

向该伤害类型的怪物免疫集合中添加一个怪物标志；凡是带有该标志的怪物均完全免疫此伤害。

- **参数**
    - `flag`（<code>string</code>）— 非空的怪物标志 ID（`MonsterFlag` 字符串）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:DamageTypeDefinition.on_damage -->
#### `DamageTypeDefinition:on_damage(handler_id)` {#damagetypedefinition-on_damage}

绑定该伤害类型在护甲减免结算完毕并实际造成伤害后（`'on_damage'` 阶段）触发的具名 Lua 回调。回调接收 `PlatformDamageTypePayload`，其中包含攻击者 `source`、受击者 `target`、受击部位 `body_part`、减免前总伤害 `total_damage` 以及实际承受伤害 `damage_taken`。

- **参数**
    - `handler_id`（<code>string</code>）— 已在 `ccb.runtime.handler` 注册的非空具名回调函数 ID。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:DamageTypeDefinition.on_hit -->
#### `DamageTypeDefinition:on_hit(handler_id)` {#damagetypedefinition-on_hit}

绑定该伤害类型在攻击命中目标时（`'on_hit'` 阶段，早于分部位伤害结算）触发的具名 Lua 回调。回调接收 `PlatformDamageTypePayload`（此阶段 `phase` 为 `'on_hit'`，`body_part` 为空字符串）。

- **参数**
    - `handler_id`（<code>string</code>）— 已在 `ccb.runtime.handler` 注册的非空具名回调函数 ID。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

### 维度构建器 · `DimensionDefinition` {#dimensiondefinition}

<!-- ccb-lua-class:DimensionDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:5736</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5736)

维度定义构建器（对应原生 `dimension`），用于注册独立于主世界之外的平行空间或副维度，并为其绑定大地图区域布局方案。Mod 作者在制作异界传送、独立副本空间或多维度世界生成时，可通过 `ccb.content.Dimension(options)` 创建并用 `ccb.content.edit_dimension(id)` 编辑。引用的 `region_layout` 必须是引擎已存在或同一内容事务内注册的有效 `DimensionRegionLayout` ID。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (1):**

<!-- ccb-lua-function:DimensionDefinition.region_layout -->
#### `DimensionDefinition:region_layout(value)` {#dimensiondefinition-region_layout}

设置或更新该维度生成大地图时所采用的维度区域布局定义 ID。

- **参数**
    - `value`（<code>string</code>）— 维度区域布局 ID（`DimensionRegionLayout`，可为引擎已有或同一事务内注册的 ID）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

### 维度区域布局构建器 · `DimensionRegionLayoutDefinition` {#dimensionregionlayoutdefinition}

<!-- ccb-lua-class:DimensionRegionLayoutDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:5720</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5720)

维度区域布局定义构建器（对应原生 `dimension_region_layout`），用于决定某个维度在生成新大地图块时如何选取区域生成配置（`RegionSettings`）。可通过 `ccb.content.DimensionRegionLayout(options)` 创建或 `ccb.content.edit_dimension_region_layout(id)` 修改，并交由 `DimensionDefinition` 引用。当前引擎原生仅支持 `"UNIFORM"` 统一生成模式，即该维度下生成的每一块大地图均采用 `uniform_region` 指定的同一套 `RegionSettings`。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (2):**

<!-- ccb-lua-function:DimensionRegionLayoutDefinition.generation_mode -->
#### `DimensionRegionLayoutDefinition:generation_mode(value)` {#dimensionregionlayoutdefinition-generation_mode}

设置该维度区域布局的大地图生成模式；当前引擎仅支持 `"UNIFORM"`（所有大地图块统一使用同一套区域设置）。

- **参数**
    - `value`（<code>&quot;UNIFORM&quot;</code>）— 生成模式字符串，目前必须为 `"UNIFORM"`。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:DimensionRegionLayoutDefinition.uniform_region -->
#### `DimensionRegionLayoutDefinition:uniform_region(value)` {#dimensionregionlayoutdefinition-uniform_region}

设置在 `"UNIFORM"` 统一生成模式下，该维度内所有新生成大地图块共同使用的区域生成配置（`RegionSettings`）ID。

- **参数**
    - `value`（<code>string</code>）— 区域设置 ID（`RegionSettings`，可为引擎已有或同一事务内注册的 ID）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

### 疾病类型构建器 · `DiseaseTypeDefinition` {#diseasetypedefinition}

<!-- ccb-lua-class:DiseaseTypeDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3281</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3281)

疾病类型定义构建器（对应原生 `disease_type`），用于定义受角色健康值阈值豁免的感染性疾病、症状对应的效果类型（`EffectType`）、持续时间与强度区间。可通过 `ccb.content.DiseaseType(options)` 创建或 `ccb.content.edit_disease_type(id)` 编辑，并通过 `:affected_body_part(body_part_id)` 指定症状作用的身体部位集合。当角色健康值高于构造选项中的 `health_threshold` 时将自动免疫该疾病。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (1):**

<!-- ccb-lua-function:DiseaseTypeDefinition.affected_body_part -->
#### `DiseaseTypeDefinition:affected_body_part(body_part_id)` {#diseasetypedefinition-affected_body_part}

向该疾病受累部位集合中添加一个身体部位 ID，使角色染病时症状效果作用在对应的身体部位上。

- **参数**
    - `body_part_id`（<code>string</code>）— 非空的原生身体部位 ID（`BodyPart`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

### `Dream`构建器 · `DreamDefinition` {#dreamdefinition}

<!-- ccb-lua-class:DreamDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4782</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4782)

梦境定义构建器（对应原生 `dream`），用于为特定突变类别（`options.category`）与突变深度档位（`options.strength`）配置角色睡眠时随机浮现的梦境文本池。Mod 作者在扩展自定义突变树时，可通过 `ccb.content.Dream(options)` 创建梦境定义，并用 `ccb.content.add`、`replace` 或 `upsert` 提交。每条定义必须通过 `:message(text)` 至少添加一条非空梦境文本。

**函数与方法 (1):**

<!-- ccb-lua-function:DreamDefinition.message -->
#### `DreamDefinition:message(text)` {#dreamdefinition-message}

向该突变梦境定义追加一条候选梦境描述文本；角色在睡眠触发此档位梦境时将从已添加的消息中抽取显示。

- **参数**
    - `text`（<code>string</code>）— 非空的面向玩家的梦境消息字符串。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

### 释放物构建器 · `EmissionDefinition` {#emissiondefinition}

<!-- ccb-lua-class:EmissionDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3342</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3342)

场地释放源定义构建器（对应原生 `emit`），用于定义怪物、地形、家具或物品周期性向周围地图格喷发烟雾、毒气、酸液、火焰等场地（`FieldType`）的规则。可通过 `ccb.content.Emission(options)` 创建静态回退参数（场地 ID、强度、数量与触发概率），或用 `ccb.content.edit_emission(id)` 编辑。若额外调用 `:profile(handler_id)` 绑定 Lua 回调，还可在每次释放时根据所在格子位置动态返回自定义释放参数或回退到静态配置。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (1):**

<!-- ccb-lua-function:EmissionDefinition.profile -->
#### `EmissionDefinition:profile(handler_id)` {#emissiondefinition-profile}

为该场地释放源绑定一个动态计算单次释放参数的具名 Lua 回调。每次触发释放时回调接收 `EmissionProfilePayload`（含 `emission_id`、脱离实时引用的地图格坐标 `position` 与静态 `fallback` 表）；返回完整 `EmissionProfile` 表即可覆盖本次释放（`quantity = 0` 停止扩散，`chance = 0` 取消本次释放），返回 `nil` 则沿用静态回退参数。

- **参数**
    - `handler_id`（<code>string</code>）— 已在 `ccb.runtime.handler` 注册的非空具名回调函数 ID；返回的 `EmissionProfile.field` 不可为 `'fd_null'`。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

### 结束 screen构建器 · `EndScreenDefinition` {#endscreendefinition}

<!-- ccb-lua-class:EndScreenDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4095</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4095)

结局画面定义构建器（对应原生 `end_screen`），用于自定义角色死亡、通关或特殊结局时展示的 ASCII 艺术墓碑/插画、附加信息行与遗言输入框标签。可通过 `ccb.content.EndScreen(options)` 创建或 `ccb.content.edit_end_screen(id)` 编辑；结算时引擎按 `priority` 从高到低依次测试各结局画面，采用首个条件返回 `true` 的定义。每个通过 Lua 定义的结局画面都必须通过 `:condition(handler_id)` 绑定一个已在 `ccb.runtime.handler` 注册的布尔判定回调。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (2):**

<!-- ccb-lua-function:EndScreenDefinition.condition -->
#### `EndScreenDefinition:condition(handler_id)` {#endscreendefinition-condition}

设置判断该结局画面是否生效的必填 Lua 回调函数（引擎按 `priority` 降序依次求值，选用首个返回 `true` 的结局画面）。回调接收 `EndScreenConditionPayload`（包含 `end_screen_id`、`character` 句柄、`alive` 存活状态，以及角色当前拥有的 `traits`、`effects`、`items` 布尔集合表），且必须返回单个布尔值。

- **参数**
    - `handler_id`（<code>string</code>）— 已在 `ccb.runtime.handler` 注册的非空具名布尔判定回调函数 ID。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:EndScreenDefinition.info -->
#### `EndScreenDefinition:info(column, row, text)` {#endscreendefinition-info}

在结局画面的 ASCII 艺术图（`picture`）指定行列位置追加一条动态信息文本。渲染时支持颜色标签与原生角色/对话标签解析；注意行号 `row` 从 `1` 开始计数（`1` 对应 ASCII 图的第一行）。

- **参数**
    - `column`（<code>integer</code>）— 文本在等宽字体布局中的水平起始字符列偏移（原生 32 位有符号整数）。
    - `row`（<code>integer</code>）— 文本所在的 ASCII 艺术图行号（原生 32 位有符号整数，以 `1` 为首行；若超出图片总行数则不会绘制）。
    - `text`（<code>string</code>）— 非空的面向玩家的信息模板字符串（支持颜色标记与对话占位标签）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

### 爆炸光照构建器 · `ExplosionLightDefinition` {#explosionlightdefinition}

<!-- ccb-lua-class:ExplosionLightDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3663</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3663)

爆炸光效定义构建器（对应原生 `explosion_light`），用于配置爆炸瞬间的多段 RGBA 色彩波前、动画时长公式、径向冲击波折射扭曲与屏幕震动参数。Mod 作者可通过 `ccb.content.ExplosionLight(options)` 创建光效配方（或用 `ccb.content.edit_explosion_light(id)` 编辑），并在 `AmmoEffectDefinition:explosion({ light = ... })` 等爆炸配置中按 ID 引用。未显式覆盖的波前、时长与冲击波子字段会保留构建器上的当前默认值，而 `:stop(...)` 则按调用顺序依次追加渐变色标。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (5):**

<!-- ccb-lua-function:ExplosionLightDefinition.duration -->
#### `ExplosionLightDefinition:duration(options)` {#explosionlightdefinition-duration}

更新爆炸光效的总动画时长计算参数（单位均为毫秒）。配置表中省略的子字段会保留该构建器当前的既有值（初始默认值为 `base_ms = 120`、`per_tile_ms = 45`、`minimum_ms = 150`、`maximum_ms = 900`）。

- **参数**
    - `options`（[<code>ExplosionLightDurationOptions</code>](class-index.md#explosionlightdurationoptions)）— 时长配置表（`ExplosionLightDurationOptions`），可包含：`base_ms`（非负基础动画毫秒数）、`per_tile_ms`（爆炸半径每增加 1 格附加的非负毫秒数）、`minimum_ms`（正数最小时长下限）与 `maximum_ms`（不小于 `minimum_ms` 的最大时长上限）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:ExplosionLightDefinition.screen_shake -->
#### `ExplosionLightDefinition:screen_shake(magnitude, duration_ms)` {#explosionlightdefinition-screen_shake}

设置该爆炸光效触发时的镜头屏幕震动幅度与持续时间（默认两者均为 `0`，即无震动）。

- **参数**
    - `magnitude`（<code>number</code>）— 非负的屏幕峰值位移强度。
    - `duration_ms`（<code>number</code>）— 非负的屏幕震动持续时间，单位为毫秒（`ms`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:ExplosionLightDefinition.shockwave -->
#### `ExplosionLightDefinition:shockwave(options)` {#explosionlightdefinition-shockwave}

启用或调整爆炸向外扩散的环形折射冲击波视觉效果。调用时若省略 `options.enabled` 默认会将其开启为 `true`；其余省略的数值字段保留构建器当前值（初始默认 `speed = 1.0`、`thickness = 1.5`、`strength = 0.0`）。

- **参数**
    - `options`（[<code>ExplosionLightShockwaveOptions</code>](class-index.md#explosionlightshockwaveoptions)）— 冲击波配置表（`ExplosionLightShockwaveOptions`），可包含：`enabled`（是否启用冲击波，默认 `true`）、`strength`（非负峰值折射扭曲强度）、`speed`（正数扩散速度倍率）与 `thickness`（非负径向半宽）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:ExplosionLightDefinition.stop -->
#### `ExplosionLightDefinition:stop(red, green, blue, alpha)` {#explosionlightdefinition-stop}

按调用先后顺序向爆炸光效的色彩波前序列追加一个 RGBA 颜色渐变色标。

- **参数**
    - `red`（<code>integer</code>）— 红色通道分量，取值范围 `0` 至 `255` 的整数。
    - `green`（<code>integer</code>）— 绿色通道分量，取值范围 `0` 至 `255` 的整数。
    - `blue`（<code>integer</code>）— 蓝色通道分量，取值范围 `0` 至 `255` 的整数。
    - `alpha`（<code>integer</code>）— 不透明度（Alpha）通道分量，取值范围 `0` 至 `255` 的整数。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:ExplosionLightDefinition.waves -->
#### `ExplosionLightDefinition:waves(options)` {#explosionlightdefinition-waves}

更新爆炸光效波前的传播节奏、淡入淡出、随机抖动、明暗闪烁与缓动曲线参数。表内未传入的字段会保留该构建器当前的既有数值。

- **参数**
    - `options`（[<code>ExplosionLightWaveOptions</code>](class-index.md#explosionlightwaveoptions)）— 波前配置表（`ExplosionLightWaveOptions`），可包含非负数值字段 `travel`（归一化波前传播时间，默认 `0.38`）、`gap`（相邻色带间距，默认 `0.25`）、`rise`（Alpha 上升时长，默认 `0.05`）、`fade`（Alpha 衰减时长，默认 `0.1`）、`blend`（色彩混合时长，默认 `0.05`）、`spread_jitter`（波前位置随机扰动，默认 `0.07`）、`color_jitter`（逐格色彩微调扰动，默认 `0.05`）、`flicker`（逐帧亮度闪烁幅度，默认 `0.18`），以及 `easing`（缓动函数名：`'linear'`、`'ease_in'`、`'ease_out'` 或 `'smoothstep'`，默认 `'linear'`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

### 派系任务构建器 · `FactionMissionDefinition` {#factionmissiondefinition}

<!-- ccb-lua-class:FactionMissionDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:5878</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5878)

派系营地任务面板定义构建器（对应原生 `faction_mission`），用于配置基地营地界面中展示的任务名称、说明文本、所需技能、难度与风险评级、体力消耗等级、工位上限及可能产出说明。可通过 `ccb.content.FactionMission(options)` 创建或 `ccb.content.edit_faction_mission(id)` 编辑，并通过 `ccb.content.add`、`replace`、`edit` 或 `upsert` 注册。每条定义都必须提供非空的名称（`name`）与描述（`desc` / `description`），且所有面向玩家的本地化文本字段均拒绝复数形式（plural `LocalizedText`）。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (17):**

<!-- ccb-lua-function:FactionMissionDefinition.activity -->
#### `FactionMissionDefinition:activity(value)` {#factionmissiondefinition-activity}

设置派系营地任务对应的体力消耗活动强度等级枚举名（传入空字符串 `""` 可清除体力等级）。

- **参数**
    - `value`（<code>string</code>）— 原生体力消耗等级名称，可选值为 `"SLEEP_EXERCISE"`、`"NO_EXERCISE"`、`"LIGHT_EXERCISE"`、`"MODERATE_EXERCISE"`、`"BRISK_EXERCISE"`、`"ACTIVE_EXERCISE"`、`"EXTRA_EXERCISE"` 或 `"EXPLOSIVE_EXERCISE"`（或空字符串 `""`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:FactionMissionDefinition.add_effect -->
#### `FactionMissionDefinition:add_effect(value)` {#factionmissiondefinition-add_effect}

向营地任务的“任务效果”说明列表末尾追加一条非空文本（上限 1024 条）。此方法与 `:effect(value)` 功能完全等价。

- **参数**
    - `value`（<code>string|LocalizedText</code>）— 非空的任务效果说明文本（纯字符串或单数 `LocalizedText`，不接受复数文本）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:FactionMissionDefinition.add_items_possibility -->
#### `FactionMissionDefinition:add_items_possibility(value)` {#factionmissiondefinition-add_items_possibility}

向营地任务的“可能产出物品”说明列表末尾追加一条非空文本（上限 1024 条）。此方法与 `:items_possibility(value)` 功能完全等价。

- **参数**
    - `value`（<code>string|LocalizedText</code>）— 非空的可能产出物品名称或说明（纯字符串或单数 `LocalizedText`，不接受复数文本）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:FactionMissionDefinition.desc -->
#### `FactionMissionDefinition:desc(value)` {#factionmissiondefinition-desc}

设置营地任务的必填详情描述文本。与 `:description(value)` 写入同一个底层描述字段，后调用者会覆盖先前的描述。

- **参数**
    - `value`（<code>string|LocalizedText</code>）— 非空的面向玩家的任务描述（纯字符串或单数 `LocalizedText`，不接受复数文本）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:FactionMissionDefinition.description -->
#### `FactionMissionDefinition:description(value)` {#factionmissiondefinition-description}

设置营地任务的必填详情描述文本（`:desc(value)` 的同义别名方法）。

- **参数**
    - `value`（<code>string|LocalizedText</code>）— 非空的面向玩家的任务描述（纯字符串或单数 `LocalizedText`，不接受复数文本）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:FactionMissionDefinition.difficulty -->
#### `FactionMissionDefinition:difficulty(value)` {#factionmissiondefinition-difficulty}

设置营地任务面板上展示的任务难度等级枚举名称（传入空字符串 `""` 表示未指定）。

- **参数**
    - `value`（<code>string</code>）— 难度枚举字符串，必须为 `"NONE"`、`"VERY_LOW"`、`"LOW"`、`"MEDIUM"`、`"HIGH"` 或 `"VERY_HIGH"`（或空字符串 `""`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:FactionMissionDefinition.effect -->
#### `FactionMissionDefinition:effect(value)` {#factionmissiondefinition-effect}

向营地任务的“任务效果”说明列表末尾追加一条非空文本（最多 1024 条；若需整体替换列表请改用 `:effects(table)`）。

- **参数**
    - `value`（<code>string|LocalizedText</code>）— 非空的任务效果说明文本（纯字符串或单数 `LocalizedText`，不接受复数文本）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:FactionMissionDefinition.effects -->
#### `FactionMissionDefinition:effects(table)` {#factionmissiondefinition-effects}

使用给定的文本数组整体替换该营地任务的“任务效果”说明列表（传入空数组 `{}` 可清空已添加的效果说明）。

- **参数**
    - `table`（<code>(string|LocalizedText)[]</code>）— 由非空纯字符串或单数 `LocalizedText` 组成的稠密数组（长度 `0` 至 `1024`，不接受复数文本）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:FactionMissionDefinition.footer -->
#### `FactionMissionDefinition:footer(value)` {#factionmissiondefinition-footer}

设置显示在营地任务信息面板底部的页脚补充说明文本。

- **参数**
    - `value`（<code>string|LocalizedText</code>）— 页脚文本（纯字符串或单数 `LocalizedText`，不接受复数文本）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:FactionMissionDefinition.items_label -->
#### `FactionMissionDefinition:items_label(value)` {#factionmissiondefinition-items_label}

设置营地任务面板中“可能产出物品”列表上方显示的自定义小标题文本。

- **参数**
    - `value`（<code>string|LocalizedText</code>）— 产出列表标题文本（纯字符串或单数 `LocalizedText`，不接受复数文本）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:FactionMissionDefinition.items_possibilities -->
#### `FactionMissionDefinition:items_possibilities(table)` {#factionmissiondefinition-items_possibilities}

使用给定的文本数组整体替换该营地任务的“可能产出物品”列表（传入空数组 `{}` 可清空列表）。

- **参数**
    - `table`（<code>(string|LocalizedText)[]</code>）— 由非空纯字符串或单数 `LocalizedText` 组成的稠密数组（长度 `0` 至 `1024`，不接受复数文本）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:FactionMissionDefinition.items_possibility -->
#### `FactionMissionDefinition:items_possibility(value)` {#factionmissiondefinition-items_possibility}

向营地任务的“可能产出物品”说明列表末尾追加一条非空文本（最多 1024 条；若需整体替换列表请改用 `:items_possibilities(table)`）。

- **参数**
    - `value`（<code>string|LocalizedText</code>）— 非空的可能产出物品名称或说明（纯字符串或单数 `LocalizedText`，不接受复数文本）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:FactionMissionDefinition.name -->
#### `FactionMissionDefinition:name(value)` {#factionmissiondefinition-name}

设置营地任务在列表中展示的必填任务名称。

- **参数**
    - `value`（<code>string|LocalizedText</code>）— 非空的面向玩家的任务名称（纯字符串或单数 `LocalizedText`，不接受复数文本）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:FactionMissionDefinition.positions -->
#### `FactionMissionDefinition:positions(value)` {#factionmissiondefinition-positions}

设置该派系营地任务最多可同时派遣的同伴工位数量。

- **参数**
    - `value`（<code>integer</code>）— 可分配的工位人数上限，取值范围为 `0` 至 `65535` 的整数。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:FactionMissionDefinition.risk -->
#### `FactionMissionDefinition:risk(value)` {#factionmissiondefinition-risk}

设置营地任务面板上展示的任务危险度等级枚举名称（传入空字符串 `""` 表示未指定）。

- **参数**
    - `value`（<code>string</code>）— 风险枚举字符串，必须为 `"NONE"`、`"VERY_LOW"`、`"LOW"`、`"MEDIUM"`、`"HIGH"` 或 `"VERY_HIGH"`（或空字符串 `""`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:FactionMissionDefinition.skill -->
#### `FactionMissionDefinition:skill(value)` {#factionmissiondefinition-skill}

设置执行该营地任务所关联的主要技能 ID（传入空字符串 `""` 表示不关联特定技能）。

- **参数**
    - `value`（<code>string</code>）— 技能 ID（`Skill`，可为引擎已有或同一事务内注册的 ID，或空字符串 `""`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:FactionMissionDefinition.time -->
#### `FactionMissionDefinition:time(value)` {#factionmissiondefinition-time}

设置营地任务面板上展示的预计耗时描述文本。

- **参数**
    - `value`（<code>string|LocalizedText</code>）— 预计耗时文本（纯字符串或单数 `LocalizedText`，不接受复数文本）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

### 故障构建器 · `FaultDefinition` {#faultdefinition}

<!-- ccb-lua-class:FaultDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4737</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4737)

故障定义构建器（对应原生 `fault`），用于声明物品或载具部件可发生的机械/结构故障，包括名称前后缀、价格与劣化影响、累赘/滚阻惩罚、互斥故障及可用维修方案。可通过 `ccb.content.Fault(options)` 创建或 `ccb.content.edit_fault(id)` 编辑，并可加入 `FaultGroupDefinition` 或挂载到收获物与载具损伤流程中。通过 `:fix(fix_id)` 关联维修定义、`:block_fault(fault_id)` 声明互斥故障，即可构建分阶段的损坏与修理链条。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (3):**

<!-- ccb-lua-function:FaultDefinition.block_fault -->
#### `FaultDefinition:block_fault(fault_id)` {#faultdefinition-block_fault}

声明一个被当前故障互斥阻断的故障 ID：当物品或部件上已存在当前故障时，被阻断的故障将不会发生。

- **参数**
    - `fault_id`（<code>string</code>）— 被当前故障阻断的非空故障 ID（`Fault`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:FaultDefinition.fix -->
#### `FaultDefinition:fix(fix_id)` {#faultdefinition-fix}

为当前故障登记一个可用的故障维修方案 ID，允许玩家使用该维修方案处理此故障。

- **参数**
    - `fix_id`（<code>string</code>）— 可用于修复该故障的非空维修方案 ID（`FaultFix`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:FaultDefinition.flag -->
#### `FaultDefinition:flag(flag_id)` {#faultdefinition-flag}

向该故障定义添加一个原生故障功能标志（例如禁用特定载具部件动作、静音失败或影响维修判定等标志）。

- **参数**
    - `flag_id`（<code>string</code>）— 非空的原生故障标志 ID 字符串。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

### 故障 fix构建器 · `FaultFixDefinition` {#faultfixdefinition}

<!-- ccb-lua-class:FaultFixDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4761</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4761)

故障维修方案定义构建器（对应原生 `fault_fix`），用于定义修复物品或载具故障所需的技能等级、耗时、耐久/劣化增减，以及修复后移除或新引入的故障。可通过 `ccb.content.FaultFix(options)` 创建或 `ccb.content.edit_fault_fix(id)` 编辑，并在目标 `FaultDefinition:fix(fix_id)` 中建立关联。结合 `:removes_fault(fault_id)` 与 `:adds_fault(fault_id)`，可实现“将严重故障临时修补为简易拼凑故障”等多步维修机制。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (3):**

<!-- ccb-lua-function:FaultFixDefinition.adds_fault -->
#### `FaultFixDefinition:adds_fault(fault_id)` {#faultfixdefinition-adds_fault}

向该维修方案追加一个修复完成后新附加到目标上的衍生故障 ID（常用于将严重损坏转化为“临时修补”故障）。

- **参数**
    - `fault_id`（<code>string</code>）— 完成该维修后新添加的非空故障 ID（`Fault`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:FaultFixDefinition.removes_fault -->
#### `FaultFixDefinition:removes_fault(fault_id)` {#faultfixdefinition-removes_fault}

向该维修方案追加一个修复成功后会从目标物品或载具部件上一并清除的故障 ID。

- **参数**
    - `fault_id`（<code>string</code>）— 完成该维修后移除的非空故障 ID（`Fault`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:FaultFixDefinition.requires_skill -->
#### `FaultFixDefinition:requires_skill(skill_id, level)` {#faultfixdefinition-requires_skill}

为该故障维修方案追加一项最低技能等级要求；可多次调用以要求同时满足多项技能门槛。

- **参数**
    - `skill_id`（<code>string</code>）— 非空的原生技能 ID（`Skill`）。
    - `level`（<code>integer</code>）— 执行此维修所需的最低技能等级（非负整数）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

### 故障分组构建器 · `FaultGroupDefinition` {#faultgroupdefinition}

<!-- ccb-lua-class:FaultGroupDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3628</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3628)

故障组定义构建器（对应原生 `fault_group`），用于定义带权重的候选故障随机池，供物品损坏或载具部件受损时按权重抽取故障。Mod 作者可通过 `ccb.content.FaultGroup(options)` 创建或 `ccb.content.edit_fault_group(id)` 编辑，并通过 `ccb.content.add`、`replace`、`edit` 或 `upsert` 注册。组内每个条目通过 `:fault(fault_id, weight)` 添加，权重必须为正整数。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (1):**

<!-- ccb-lua-function:FaultGroupDefinition.fault -->
#### `FaultGroupDefinition:fault(fault_id, weight)` {#faultgroupdefinition-fault}

向故障组随机池中追加一个候选故障及其抽取权重。

- **参数**
    - `fault_id`（<code>string</code>）— 非空的原生故障 ID（`Fault`）。
    - `weight`（<code>integer</code>）— 该故障在随机抽取时的正整数权重（必须 `> 0`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

### 场类型构建器 · `FieldTypeDefinition` {#fieldtypedefinition}

<!-- ccb-lua-class:FieldTypeDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2785</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2785)

地图场地类型定义构建器（对应原生 `field_type`），用于定义火焰、毒雾、酸液、电弧、血迹或魔法力场等附着在地图格上的动态环境层。可通过 `ccb.content.FieldType(options)` 创建或 `ccb.content.edit_field_type(id)` 编辑，配置相态、半衰期、扩散率，再按从 1 级到最高级的顺序逐档调用 `:intensity(options)` 添加强度等级。为某一强度档位绑定接触效果时，必须先添加对应的 `:intensity(...)` 档位，再以 1 起始的档位编号调用 `:effect(one_based_intensity, options)`。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (4):**

<!-- ccb-lua-function:FieldTypeDefinition.block_monster -->
#### `FieldTypeDefinition:block_monster(monster_id)` {#fieldtypedefinition-block_monster}

将指定怪物类型加入该场地的寻路阻挡集合（`block_mtypes`），使该类怪物在寻路与移动时拒绝踏入任何含有此场地的地图格。

- **参数**
    - `monster_id`（<code>string</code>）— 非空的怪物类型 ID（`Monster`，可为引擎已有或同一事务内注册的 ID）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:FieldTypeDefinition.effect -->
#### `FieldTypeDefinition:effect(one_based_intensity, options)` {#fieldtypedefinition-effect}

为该场地已定义的某一强度档位追加一条生物接触状态效果规则。调用前必须已通过 `:intensity(options)` 创建了对应的强度档位，否则会因找不到该 1 起始的档位编号而报错。

- **参数**
    - `one_based_intensity`（<code>integer</code>）— 目标强度档位的 1 起始序号（`1` 代表第一次调用 `:intensity(...)` 创建的最低强度档位，不得超过当前已添加的档位总数）。
    - `options`（[<code>FieldEffectOptions</code>](class-index.md#fieldeffectoptions)）— 场地接触效果配置表（`FieldEffectOptions`）：必填 `effect`（施加的 `EffectType` ID，支持已有或同一事务注册 ID）；可选 `duration_min_turns`（非负最短持续回合数，默认 `0`）、`duration_max_turns`（最长持续回合数，默认等于 `duration_min_turns`）、`intensity`（正整数效果强度，默认 `1`）、`body_part`（受影响的 `BodyPart` ID，省略时作用于全身）、`environmental`（是否受环境防护减免，默认 `true`）、`message`（玩家受影响提示文本）与 `npc_message`（NPC 受影响提示文本）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:FieldTypeDefinition.immune_monster -->
#### `FieldTypeDefinition:immune_monster(monster_id)` {#fieldtypedefinition-immune_monster}

将指定怪物类型加入该场地的免疫集合（`immune_mtypes`），使其免受该场地的负面接触效果，并允许穿过因负 `move_cost` 而阻塞普通生物的场地档位（除非同时被 `:block_monster(...)` 显式阻挡）。

- **参数**
    - `monster_id`（<code>string</code>）— 非空的怪物类型 ID（`Monster`，可为引擎已有或同一事务内注册的 ID）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:FieldTypeDefinition.intensity -->
#### `FieldTypeDefinition:intensity(options)` {#fieldtypedefinition-intensity}

按从 1 级（最弱）到最高级的递增顺序，向该场地类型追加一档新的强度等级外观与物理属性定义。

- **参数**
    - `options`（[<code>FieldIntensityOptions</code>](class-index.md#fieldintensityoptions)）— 场地强度配置表（`FieldIntensityOptions`）：必填 `name`（该档位显示名称，字符串或 `LocalizedText`）；可选 `symbol`（占 1 个显示宽度的字符，默认 `"%"`）、`color`（原生颜色名，默认 `"white"`）、`dangerous`（是否视为危险场地以触发寻路规避与活动打断，默认 `false`）、`transparent`（是否透光透视，默认 `true`）、`move_cost`（附加移动耗时，负数表示不可通行，默认 `0`）、`upgrade_chance`（`0..100` 升级百分比概率，默认 `0`）、`upgrade_duration_turns`（非负升级持续回合，默认 `0`）、`light_emitted`（发光强度，默认 `0.0`）、`local_light_override`（局部光照覆盖，默认 `-1.0`）、`translucency`（半透明度，默认 `0.0`）、`concentration`（非负浓度，默认 `1`）、`convection_temperature_modifier`（对流温度修正，默认 `0`）与 `scent_neutralization`（气味中和强度，默认 `0`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

### 森林生物群系材料构建器 · `ForestBiomeComponentDefinition` {#forestbiomecomponentdefinition}

<!-- ccb-lua-class:ForestBiomeComponentDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:5801</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5801)

森林生态群落组件定义构建器（对应原生 `forest_biome_component`），用于定义自然森林或沼泽地图生成中的单层地物生成池（如乔木层、灌木层、枯木或岩石）。可通过 `ccb.content.ForestBiomeComponent(options)` 创建或 `ccb.content.edit_forest_biome_component(id)` 编辑，并由 `ForestBiomeMapgenDefinition` 引用。生成每个地图格时，引擎会按 `sequence` 顺序依次对各组件执行 `1 / chance`（`one_in`）概率检定，首个检定成功的组件将按权重抽取一个地形或家具放置在该格并停止后续组件检定。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (4):**

<!-- ccb-lua-function:ForestBiomeComponentDefinition.add_type -->
#### `ForestBiomeComponentDefinition:add_type(ter_furn_id, weight)` {#forestbiomecomponentdefinition-add_type}

向该森林生态群落组件的候选池中添加或更新一个地形、家具或区域地形家具替换项及其权重（若 ID 已存在则覆盖旧权重）。此方法与 `:type(ter_furn_id, weight)` 功能完全等价。

- **参数**
    - `ter_furn_id`（<code>string</code>）— 非空的候选地形 ID（`Terrain`）、家具 ID（`Furniture`）或区域地形家具 ID（`RegionTerrainFurniture`），支持引擎已有或同一事务内注册的 ID。
    - `weight`（<code>integer</code>）— 从该组件池抽取时的正整数权重（必须 `> 0`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:ForestBiomeComponentDefinition.chance -->
#### `ForestBiomeComponentDefinition:chance(value)` {#forestbiomecomponentdefinition-chance}

设置该组件在每个森林地图格上触发生成检定的 `one_in` 概率分母（即检定成功率为 `1 / value`）。例如设为 `12` 表示轮到该组件检定时每格有 1/12 的概率从其候选池中放置一处地物。

- **参数**
    - `value`（<code>integer</code>）— 原生整数范围内的 `one_in` 检定分母值（未设置时默认为 `0`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:ForestBiomeComponentDefinition.sequence -->
#### `ForestBiomeComponentDefinition:sequence(value)` {#forestbiomecomponentdefinition-sequence}

设置该组件在所属森林生态群落（`ForestBiomeMapgenDefinition`）中的检定先后顺序编号（默认为 `0`）。生成单格地物时各组件按 `sequence` 顺序依次检定，一旦某个组件命中即放置对应地物并跳过后续组件。

- **参数**
    - `value`（<code>integer</code>）— 位于原生 32 位有符号整数范围内的顺序序号。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:ForestBiomeComponentDefinition.type -->
#### `ForestBiomeComponentDefinition:type(ter_furn_id, weight)` {#forestbiomecomponentdefinition-type}

向该森林生态群落组件的候选池中添加或更新一个地形、家具或区域地形家具替换项及其权重；重复传入同一 `ter_furn_id` 会替换其权重。

- **参数**
    - `ter_furn_id`（<code>string</code>）— 非空的候选地形 ID（`Terrain`）、家具 ID（`Furniture`）或区域地形家具 ID（`RegionTerrainFurniture`），支持引擎已有或同一事务内注册的 ID。
    - `weight`（<code>integer</code>）— 从该组件池抽取时的正整数权重（必须 `> 0`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

### 森林生物群系地图生成构建器 · `ForestBiomeMapgenDefinition` {#forestbiomemapgendefinition}

<!-- ccb-lua-class:ForestBiomeMapgenDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6057</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6057)

森林生态群落地图生成定义构建器（对应原生 `forest_biome_mapgen`），用于将大地图森林/湿地地形类型绑定到具体的地表覆盖层、地物组件序列、依附地形生成的家具、边界羽化稀疏度以及随机散落物品组。可通过 `ccb.content.ForestBiomeMapgen(options)` 创建或 `ccb.content.edit_forest_biome_mapgen(id)` 编辑，并在 `RegionSettingsForestMapgen` 中纳入区域森林构成。构建器同时提供增量添加方法（如 `add_terrain`、`add_component`、`add_groundcover`、`add_terrain_furniture`）与整表替换方法（如 `terrains`、`components` 及单表形式的 `groundcover` / `terrain_furniture`）。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (14):**

<!-- ccb-lua-function:ForestBiomeMapgenDefinition.add_component -->
#### `ForestBiomeMapgenDefinition:add_component(value)` {#forestbiomemapgendefinition-add_component}

向该森林生态群落地图生成规则中插入一个地物组件 ID（最多 1024 个，自动去重排序）。此方法与 `:component(value)` 功能完全等价。

- **参数**
    - `value`（<code>string</code>）— 非空的森林生态群落组件 ID（`ForestBiomeComponent`，可为引擎已有或同一事务内注册的 ID）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:ForestBiomeMapgenDefinition.add_groundcover -->
#### `ForestBiomeMapgenDefinition:add_groundcover(ter_id, weight)` {#forestbiomemapgendefinition-add_groundcover}

向该生态群落的地表覆盖层权重池中添加或更新一种基础地面地形及其抽取权重（若 `ter_id` 已存在则覆盖旧权重）。

- **参数**
    - `ter_id`（<code>string</code>）— 非空的地表基础地形 ID（`Terrain`，如草地、苔藓、泥地等）。
    - `weight`（<code>integer</code>）— 抽取该地表覆盖地形时的正整数权重（必须 `> 0`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:ForestBiomeMapgenDefinition.add_terrain -->
#### `ForestBiomeMapgenDefinition:add_terrain(value)` {#forestbiomemapgendefinition-add_terrain}

向适用此森林生态群落规则的大地图地形类型集合中添加一个大地图地形类型 ID（最多 1024 个，自动去重排序）。此方法与 `:terrain(value)` 功能完全等价。

- **参数**
    - `value`（<code>string</code>）— 非空的大地图地形类型 ID（`oter_type_str_id`，如 `"forest"`、`"forest_thick"`、`"forest_water"`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:ForestBiomeMapgenDefinition.add_terrain_furniture -->
#### `ForestBiomeMapgenDefinition:add_terrain_furniture(ter_id, chance, furniture_table)` {#forestbiomemapgendefinition-add_terrain_furniture}

为特定的基底地形 `ter_id` 设置或更新一条依附地形生成的家具覆盖规则：当地图格最终落定为 `ter_id` 时，按 `1 / chance`（`one_in`）概率从 `furniture_table` 权重表中抽取一件家具放置在该格上。

- **参数**
    - `ter_id`（<code>string</code>）— 触发此附加家具检定的非空地面地形 ID（`Terrain`）。
    - `chance`（<code>integer</code>）— 非负的原生整数 `one_in` 概率分母（以 `1 / chance` 的概率在该地形上生成附加家具）。
    - `furniture_table`（<code>PlatformWeightedEntry[]</code>）— 候选家具权重稠密数组（`PlatformWeightedEntry[]`，最多 1024 项；每个元素可为纯家具 ID 字符串［默认权重 `1`］或 `{ 家具ID, 正整数权重 }` 二元数组）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:ForestBiomeMapgenDefinition.component -->
#### `ForestBiomeMapgenDefinition:component(value)` {#forestbiomemapgendefinition-component}

向该森林生态群落地图生成规则中插入一个地物组件 ID（最多 1024 个，自动去重；若需整体替换请使用 `:components(table)`）。

- **参数**
    - `value`（<code>string</code>）— 非空的森林生态群落组件 ID（`ForestBiomeComponent`，可为引擎已有或同一事务内注册的 ID）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:ForestBiomeMapgenDefinition.components -->
#### `ForestBiomeMapgenDefinition:components(table)` {#forestbiomemapgendefinition-components}

使用给定的组件 ID 数组整体替换该森林生态群落引用的全部 `ForestBiomeComponent` 列表。

- **参数**
    - `table`（<code>string[]</code>）— 由非空 `ForestBiomeComponent` ID 字符串组成的稠密数组（长度 `0` 至 `1024`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:ForestBiomeMapgenDefinition.groundcover -->
#### `ForestBiomeMapgenDefinition:groundcover(ter_id, weight)` {#forestbiomemapgendefinition-groundcover}

设置该森林生态群落的地表覆盖地形池，支持单条增量更新与整表替换两种重载形式：传入 `(ter_id, weight)` 时添加或更新单个地形权重；仅传入 `PlatformWeightedEntry[]` 数组表并省略 `weight` 时清空并整体替换地表覆盖池。

- **参数**
    - `ter_id`（<code>string|PlatformWeightedEntry[]</code>）— 双参数调用时为非空地形 ID 字符串（`Terrain`）；单参数整表替换时为 `PlatformWeightedEntry[]` 稠密数组（元素为地形 ID 字符串或 `{ 地形ID, 正整数权重 }`）。
    - `weight`（<code>integer</code>，可选）— 双参数调用时必填的正整数权重（`> 0`）；单参数传入数组表整体替换时应省略。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:ForestBiomeMapgenDefinition.item_group -->
#### `ForestBiomeMapgenDefinition:item_group(value)` {#forestbiomemapgendefinition-item_group}

设置在该森林生态群落地图块生成完毕后用于随机散落地面可拾取物品的物品组 ID（传入空字符串 `""` 表示不生成物品组）。

- **参数**
    - `value`（<code>string</code>）— 物品组 ID（`ItemGroup`，可为引擎已有或同一事务内注册的 ID，或空字符串 `""`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:ForestBiomeMapgenDefinition.item_group_chance -->
#### `ForestBiomeMapgenDefinition:item_group_chance(value)` {#forestbiomemapgendefinition-item_group_chance}

设置每轮地面物品散布迭代（`place_items`）在全图范围内投放 `item_group` 时使用的生成概率参数。

- **参数**
    - `value`（<code>integer</code>）— 非负的原生整数概率值（传递给引擎 `map::place_items` 的 `chance` 参数）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:ForestBiomeMapgenDefinition.item_spawn_iterations -->
#### `ForestBiomeMapgenDefinition:item_spawn_iterations(value)` {#forestbiomemapgendefinition-item_spawn_iterations}

设置生成单个森林大地图格时重复执行 `item_group` 地面物品投放的迭代轮数（设为 `0` 则不投放地面物品）。

- **参数**
    - `value`（<code>integer</code>）— 非负的原生整数迭代次数。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:ForestBiomeMapgenDefinition.sparseness_adjacency_factor -->
#### `ForestBiomeMapgenDefinition:sparseness_adjacency_factor(value)` {#forestbiomemapgendefinition-sparseness_adjacency_factor}

设置该生态群落与相邻大地图格（如疏林、密林、沼泽或平原）交界过渡时的边界羽化密度系数。相对于同区域内最大系数越低的群落，在林缘过渡带越容易保留空白默认地表而非生成密集地物。

- **参数**
    - `value`（<code>integer</code>）— 位于原生 32 位有符号整数范围内的稀疏/邻接羽化系数。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:ForestBiomeMapgenDefinition.terrain -->
#### `ForestBiomeMapgenDefinition:terrain(value)` {#forestbiomemapgendefinition-terrain}

向适用此森林生态群落规则的大地图地形类型集合中添加一个大地图地形类型 ID（最多 1024 个，自动去重；若需整体替换请使用 `:terrains(table)`）。

- **参数**
    - `value`（<code>string</code>）— 非空的大地图地形类型 ID（`oter_type_str_id`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:ForestBiomeMapgenDefinition.terrain_furniture -->
#### `ForestBiomeMapgenDefinition:terrain_furniture(ter_id, chance, furniture_table)` {#forestbiomemapgendefinition-terrain_furniture}

配置依附特定地面地形生成的家具规则，支持两种重载调用：传入 `(ter_id, chance, furniture_table)` 三个参数时新增或替换单个地形的家具规则；仅传入以地形 ID 为键的映射表并省略后两个参数时清空并整体替换全部地形依附家具规则。

- **参数**
    - `ter_id`（<code>string|table&lt;string, {chance: integer, furniture: PlatformWeightedEntry[]}&gt;</code>）— 三参数调用时为目标地面地形 ID 字符串（`Terrain`）；单参数整表替换时为 `table<string, { chance: integer, furniture: PlatformWeightedEntry[] }>` 映射表。
    - `chance`（<code>integer</code>，可选）— 三参数调用时必填的非负整数 `one_in` 概率分母（在单参数映射表中若省略 `chance` 字段则默认为 `0`）；单参数调用时省略。
    - `furniture_table`（<code>PlatformWeightedEntry[]</code>，可选）— 三参数调用时必填的候选家具权重稠密数组（`PlatformWeightedEntry[]`）；单参数调用时省略。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:ForestBiomeMapgenDefinition.terrains -->
#### `ForestBiomeMapgenDefinition:terrains(table)` {#forestbiomemapgendefinition-terrains}

使用给定的大地图地形类型 ID 数组整体替换绑定到该森林生态群落的全部大地图地形类型集合。

- **参数**
    - `table`（<code>string[]</code>）— 由非空大地图地形类型 ID 字符串（`oter_type_str_id`）组成的稠密数组（长度 `0` 至 `1024`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

### 家具构建器 · `FurnitureDefinition` {#furnituredefinition}

<!-- ccb-lua-class:FurnitureDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4649</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4649)

家具定义构建器（对应原生 `furniture`），用于定义可放置在地图格上的桌椅、容器、工作台、医疗舱、路障或可收纳展开设施。可通过 `ccb.content.Furniture(options)` 创建或 `ccb.content.edit_furniture(id)` 编辑，配置显示字符与颜色、移动耗时修正、储物容积、拆解/砸毁产物以及开关门转换目标。调用 `:flag(flag_id)` 可附加原生家具行为标志，调用 `:on_examine(handler_id)` 则可将玩家的调查（examine）交互委托给 Lua 运行时回调处理。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (2):**

<!-- ccb-lua-function:FurnitureDefinition.flag -->
#### `FurnitureDefinition:flag(flag_id)` {#furnituredefinition-flag}

向该家具定义添加一个原生家具/地形特性标志（例如 `"TRANSPARENT"`、`"FLAMMABLE"`、`"CONTAINER"` 或 `"EASY_DECONSTRUCT"`）。

- **参数**
    - `flag_id`（<code>string</code>）— 非空的原生家具标志 ID 字符串。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:FurnitureDefinition.on_examine -->
#### `FurnitureDefinition:on_examine(handler_id)` {#furnituredefinition-on_examine}

绑定角色对该家具执行调查（examine）动作时调用的具名 Lua 回调函数。回调触发时会收到一个上下文表，内含 `target_kind`（`"furniture"`）、`target_id`、`terrain_id`、`furniture_id`、操作者 `character`（`GameHandle`）以及绝对地图格坐标 `position`（`abs_ms`）。

- **参数**
    - `handler_id`（<code>string</code>）— 已在当前 Mod 的 `ccb.runtime.handler` 中注册的非空具名回调函数 ID。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

### `Gate`构建器 · `GateDefinition` {#gatedefinition}

<!-- ccb-lua-class:GateDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4710</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4710)

闸门定义构建器（对应原生 `gate`），用于定义通过绞盘地形联动控制门体与地板地形开闭的多格卷帘门、城门或吊闸。可通过 `ccb.content.Gate(options)` 创建（`options.id` 对应的地形即充当操作绞盘）或 `ccb.content.edit_gate(id)` 编辑，并通过 `:wall(terrain_id)` 登记允许作为门框侧墙的地形类型。注册方式遵循标准内容事务接口（`ccb.content.add`、`replace`、`edit` 或 `upsert`）。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (1):**

<!-- ccb-lua-function:GateDefinition.wall -->
#### `GateDefinition:wall(terrain_id)` {#gatedefinition-wall}

向闸门定义追加一种允许作为闸门门框侧墙的地形 ID；可多次调用以支持多种墙壁材质与该闸门绞盘衔接。

- **参数**
    - `terrain_id`（<code>string</code>）— 可充当闸门墙壁段的非空地形 ID（`Terrain`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

### 收获构建器 · `HarvestDefinition` {#harvestdefinition}

<!-- ccb-lua-class:HarvestDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2396</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2396)

收获物列表定义构建器（对应原生 `harvest`），用于配置怪物尸体在放血、剥皮、粗加工、精细屠宰或解剖时产出的物品与物品组条目。可通过 `ccb.content.Harvest(options)` 创建或 `ccb.content.edit_harvest(id)` 编辑，再由 `MonsterDefinition` 的 `harvest`、`dissect` 或 `decay` 字段按 ID 引用。注意同一收获定义中每条 `:drop(options)` 的 `output` ID 必须唯一，且 `:item_flag(...)` 与 `:item_fault(...)` 只能针对当前定义先前已通过 `:drop(...)` 添加过的 `output` 调用。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (3):**

<!-- ccb-lua-function:HarvestDefinition.drop -->
#### `HarvestDefinition:drop(options)` {#harvestdefinition-drop}

向尸体收获定义追加一条屠宰或解剖产出条目。同一 `HarvestDefinition` 内每条产出的 `options.output` 必须唯一且非空，重复添加相同的 `output` 会抛出错误。

- **参数**
    - `options`（[<code>HarvestDropOptions</code>](class-index.md#harvestdropoptions)）— 收获产出配置表（`HarvestDropOptions`）：必填唯一 `output`（产出物品 `Item` ID；若 `category` 指向标记了 `item_group = true` 的 `HarvestDropType`，则此处填 `ItemGroup` ID）；可选 `category`（关联的 `HarvestDropType` ID，省略时作为普通物品直接掉落）、`base_minimum`（基础最小数量，默认 `1.0`）、`base_maximum`（基础最大数量，默认等于 `base_minimum`）、`skill_minimum`（每级技能附加的最小数量，默认 `0.0`）、`skill_maximum`（每级技能附加的最大数量，默认等于 `skill_minimum`）、`maximum`（单次产出的正整数数量上限，默认 `1000`）以及 `mass_ratio`（按尸体总重量折算产量的质量占比，范围 `0..1`，默认 `0.0`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:HarvestDefinition.item_fault -->
#### `HarvestDefinition:item_fault(output, fault_id)` {#harvestdefinition-item_fault}

为当前收获定义中先前已通过 `:drop(...)` 添加的某个产出条目附加一个初始物品故障（例如解剖回收的受损生化插件自带短路或污损故障）。若指定的 `output` 尚未在当前构建器上通过 `:drop(...)` 登记，则会抛出错误。

- **参数**
    - `output`（<code>string</code>）— 当前 `HarvestDefinition` 上先前已调用 `:drop(...)` 添加过的产出 `output` ID。
    - `fault_id`（<code>string</code>）— 要附加到该产出物品上的已有原生物品故障 ID（`Fault`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:HarvestDefinition.item_flag -->
#### `HarvestDefinition:item_flag(output, flag_id)` {#harvestdefinition-item_flag}

为当前收获定义中先前已通过 `:drop(...)` 添加的某个产出条目附加一个初始物品标志。若指定的 `output` 尚未在当前构建器上通过 `:drop(...)` 登记，则会抛出错误。

- **参数**
    - `output`（<code>string</code>）— 当前 `HarvestDefinition` 上先前已调用 `:drop(...)` 添加过的产出 `output` ID。
    - `flag_id`（<code>string</code>）— 要附加到该产出物品上的非空物品标志 ID（`JsonFlag`，支持引擎已有或同一事务内注册的 ID）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

### 收获丢弃类型构建器 · `HarvestDropTypeDefinition` {#harvestdroptypedefinition}

<!-- ccb-lua-class:HarvestDropTypeDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2372</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2372)

收获掉落类别定义构建器（对应原生 `harvest_drop_type`），用于定义肉类、内脏、毛皮、骨骼或生化插件等屠宰/解剖产出分类及其成功失败提示语片段类别、是否仅限解剖获取、以及是否按物品组解析产出。可通过 `ccb.content.HarvestDropType(options)` 创建或 `ccb.content.edit_harvest_drop_type(id)` 编辑，并在 `HarvestDefinition:drop({ category = ... })` 中引用。可通过 `:skill(skill_id)` 指定计算该类别产出数量加成时使用的技能；若未添加任何技能，引擎默认使用生存技能（`survival`）。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (1):**

<!-- ccb-lua-function:HarvestDropTypeDefinition.skill -->
#### `HarvestDropTypeDefinition:skill(skill_id)` {#harvestdroptypedefinition-skill}

向该收获掉落类别追加一项参与产量检定计算的技能（可多次调用以结合多项技能，例如解剖同时考核急救与电子学）。如果一个 `HarvestDropTypeDefinition` 未添加任何技能，引擎在结算时会隐式默认使用生存技能（`"survival"`）。

- **参数**
    - `skill_id`（<code>string</code>）— 非空的原生技能 ID（`Skill`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

### help 对话主题构建器 · `HelpTopicDefinition` {#helptopicdefinition}

<!-- ccb-lua-class:HelpTopicDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4163</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4163)

帮助主题定义构建器（对应原生帮助菜单的 Lua 扩展主题），用于向游戏内置帮助手册注入 Mod 专属机制说明页。可通过 `ccb.content.HelpTopic(options)` 创建（可设标题 `title` 与全局排序序号 `order`）或 `ccb.content.edit_help_topic(id)` 编辑，并通过 `:paragraph(text)` 按顺序追加正文段落。标题与段落均支持原生帮助按键占位符与颜色标记，但不接受带单复数分支的 `LocalizedText`。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (1):**

<!-- ccb-lua-function:HelpTopicDefinition.paragraph -->
#### `HelpTopicDefinition:paragraph(text)` {#helptopicdefinition-paragraph}

按阅读顺序向该自定义帮助主题追加一个非空正文段落。段落内仍可使用原生帮助系统的按键与颜色占位标记，但不支持带复数分支的 `LocalizedText`。

- **参数**
    - `text`（<code>string|LocalizedText</code>）— 非空的面向玩家的段落正文（纯字符串或单数 `LocalizedText`，传入复数文本会被拒绝）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

### 物品分类构建器 · `ItemCategoryDefinition` {#itemcategorydefinition}

<!-- ccb-lua-class:ItemCategoryDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6396</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6396)

物品分类定义构建器（对应原生 `item_category`），用于定义背包列表中的物品分组标题、显示排序优先级（`sort_rank`）、全局刷新倍率（`spawn_rate`）以及自动分拣区域规则。可通过 `ccb.content.ItemCategory(options)` 创建或 `ccb.content.edit_item_category(id)` 编辑；请注意它用于内容定义阶段，切勿与运行期调整刷新率的 `ccb.item_categories` 服务混淆。调用 `:priority_zone(zone_id, flags, filthy)` 可为带有特定标志或肮脏状态的同类物品配置优先于默认 `zone` 的高优先级分拣区域。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (1):**

<!-- ccb-lua-function:ItemCategoryDefinition.priority_zone -->
#### `ItemCategoryDefinition:priority_zone(zone_id, flags, filthy)` {#itemcategorydefinition-priority_zone}

向该物品分类追加一条高优先级自动分拣区域规则：当该分类下的物品满足指定的物品标志组合或肮脏（filthy）条件时，优先将其分拣至 `zone_id` 而非分类默认的 `zone`。

- **参数**
    - `zone_id`（<code>string</code>）— 匹配该规则时路由到的非空分拣区域类型 ID（`ZoneType`）。
    - `flags`（<code>string[]</code>）— 物品必须携带的标志字符串稠密数组（长度 `0` 至 `128`；当 `filthy` 为 `true` 时允许传入空数组 `{}`，否则至少需包含一个标志）。
    - `filthy`（<code>boolean</code>，可选）— 可选布尔值，指示该优先规则是否专门匹配肮脏（`FILTHY`）物品。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

### 物品分组构建器 · `ItemGroupDefinition` {#itemgroupdefinition}

<!-- ccb-lua-class:ItemGroupDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2812</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2812)

物品组定义构建器（对应原生 `item_group`），用于定义地图搜刮、怪物掉落与商店补货使用的随机战利品池，支持权重抽取（`'distribution'`）与逐项独立百分比判定（`'collection'`）两种模式。可通过 `ccb.content.ItemGroup(options)` 创建或 `ccb.content.edit_item_group(id)` 编辑；除常规 `add`/`replace`/`upsert_item_group` 外，还可用 `ccb.content.extend_item_group(def)` 在不清空既有条目的前提下向已有同类型物品组事务性地追加条目。简单条目可用 `:item(...)` 与 `:group(...)` 快速添加，需要配置弹药装填、容器封装、耐久污损、组件变量或随机遗物词条时则使用 `:entry(options)`。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (3):**

<!-- ccb-lua-function:ItemGroupDefinition.entry -->
#### `ItemGroupDefinition:entry(options)` {#itemgroupdefinition-entry}

向物品组追加一条完整配置的生成条目或内联嵌套子池（`collection` / `distribution`），用于精细控制生成数量、弹药装填、封装容器、损毁与污垢区间、节日限定、物品变量或随机遗物生成。

- **参数**
    - `options`（[<code>ItemGroupEntryOptions</code>](class-index.md#itemgroupentryoptions)）— 物品组条目配置表（`ItemGroupEntryOptions`）：必须在 `item`（物品 ID）、`group`（子物品组 ID）、`collection`（独立判定内联子条目数组）与 `distribution`（加权抽取内联子条目数组）中四选一；可选字段包括 `probability`（正整数权重或百分比）、`count`（二元数量区间 `{min, max}`）、`charges`（二元充能区间 `{min, max}`，`-1` 使用原生默认容量）、`variant`（变体 ID）、`container` / `container_group`（单件容器覆盖，`"null"` 禁用默认包装，二者互斥）、`wrapper` / `wrapper_variant`（整条产出的外层包装容器）、`ammo`（装填弹药物品或组）、`contents`（填入容器的物品/组列表）、`sealed`（是否密封口袋，默认 `true`）、`active`（初始激活状态）、`event`（原生节日限定名）、`components`（记录制作组件 ID 列表）、`flags`（附加物品标志列表）、`variables`（初始物品变量表）、`artifact`（`ItemGroupArtifactOptions` 程序化遗物配置）、`damage`（二元损坏等级区间）与 `dirt`（二元枪械污垢区间）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:ItemGroupDefinition.group -->
#### `ItemGroupDefinition:group(group_id, probability)` {#itemgroupdefinition-group}

向物品组快速追加一条引用其他子物品组的条目。

- **参数**
    - `group_id`（<code>string</code>）— 被引用的子物品组 ID（`ItemGroup`，可为引擎已有或同一事务内注册的 ID）。
    - `probability`（<code>integer</code>，可选）— 可选的正整数概率参数：在 `'distribution'` 模式下作为相对抽取权重，在 `'collection'` 模式下作为生成百分比概率；省略时默认为 `100`。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:ItemGroupDefinition.item -->
#### `ItemGroupDefinition:item(item_id, probability, variant)` {#itemgroupdefinition-item}

向物品组快速追加一条单种物品的生成条目，并可指定抽取权重/概率及外观变体。

- **参数**
    - `item_id`（<code>string</code>）— 要生成的物品 ID（`Item`，可为引擎已有或同一事务内注册的 ID）。
    - `probability`（<code>integer</code>，可选）— 可选的正整数概率参数：在 `'distribution'` 模式下作为相对抽取权重，在 `'collection'` 模式下作为生成百分比概率；省略时默认为 `100`。
    - `variant`（<code>string</code>，可选）— 可选的原生物品变体 ID（`itype_variant_id`）；省略时不强制指定变体，由引擎按物品默认变体规则处理。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

### json 标记构建器 · `JsonFlagDefinition` {#jsonflagdefinition}

<!-- ccb-lua-class:JsonFlagDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6248</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6248)

通用标志定义构建器（对应原生 `json_flag`），用于声明可挂载在物品、角色或身体部位上的共享特性标志，并配置物品详情说明、穿戴限制短语、名称前后缀、食物口味修正及改装/制作继承规则。可通过 `ccb.content.JsonFlag(options)` 创建或 `ccb.content.edit_json_flag(id)` 编辑，并支持使用 `ccb.content.upsert_json_flag(def)` 按 Mod 加载顺序覆盖先前 Mod 的同名标志定义。调用 `:conflicts_with(flag_id)` 可声明与当前标志互斥的其他标志 ID。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (1):**

<!-- ccb-lua-function:JsonFlagDefinition.conflicts_with -->
#### `JsonFlagDefinition:conflicts_with(flag_id)` {#jsonflagdefinition-conflicts_with}

向当前标志的冲突集合中添加一个互斥标志 ID，使带有 `flag_id` 的物品或配件无法与带有当前标志的对象共存或叠装。

- **参数**
    - `flag_id`（<code>string</code>）— 与当前标志互斥的非空标志 ID（`JsonFlag`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

### 魔法类型构建器 · `MagicTypeDefinition` {#magictypedefinition}

<!-- ccb-lua-class:MagicTypeDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4983</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4983)

魔法体系（`magic_type`）内容定义构建器，通过 `ccb.content.MagicType(options)` 创建，或用 `ccb.content.edit_magic_type(id)` 克隆本 Mod 先前暂存的定义。Mod 作者可用它配置某套施法体系的能量资源类型、禁魔角色标志、熟练度升级曲线，以及施法失败概率、代价比例、经验折算和反噬副作用回调。所有命名回调都必须先通过 `ccb.runtime.handler` 注册，且构建完成后需提交给 `ccb.content.add`、`replace`、`edit` 或 `upsert` 才会生效。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (7):**

<!-- ccb-lua-function:MagicTypeDefinition.cannot_cast_when -->
#### `MagicTypeDefinition:cannot_cast_when(flag_id)` {#magictypedefinition-cannot_cast_when}

添加一个禁止施放该体系法术的角色标志（如沉默、束缚或特定装备限制标志）。当施法者身上带有任意已登记的禁魔标志时，将无法施放属于本魔法体系的法术，并向玩家提示 `cannot_cast_message`。

- **参数**
    - `flag_id`（<code>string</code>）— 非空角色/特征标志 ID 字符串；重复添加相同标志会自动去重，传入空字符串会抛出异常。
- **返回值**
    - 返回当前 `MagicTypeDefinition` 构建器对象本身，便于继续链式配置。

<!-- ccb-lua-function:MagicTypeDefinition.casting_experience -->
#### `MagicTypeDefinition:casting_experience(handler_id)` {#magictypedefinition-casting_experience}

绑定用于计算每次成功施法所获法术经验值的命名 Lua 公式回调。回调函数须先通过 `ccb.runtime.handler` 注册，并返回 `0` 到 `INT_MAX` 之间的有限非负数。

- **参数**
    - `handler_id`（<code>string</code>）— 已注册的回调函数 ID；回调接收表 `{ magic_type_id, spell_id, phase = "casting_experience", input, caster }`（其中 `caster` 为施法生物的 `GameHandle` 或 `nil`），并返回本次施法给予的非负经验值。
- **返回值**
    - 返回当前 `MagicTypeDefinition` 构建器对象本身，便于继续链式配置。

<!-- ccb-lua-function:MagicTypeDefinition.failure_chance -->
#### `MagicTypeDefinition:failure_chance(handler_id)` {#magictypedefinition-failure_chance}

绑定用于计算该体系法术施法失败概率的命名 Lua 公式回调。回调函数必须返回 `[0.0, 1.0]` 区间内的有限浮点数（`0` 表示必定成功，`1` 表示必定失败）。

- **参数**
    - `handler_id`（<code>string</code>）— 在 `ccb.runtime.handler` 中注册的回调函数 ID；回调接收 `{ magic_type_id, spell_id, phase = "failure_chance", input, caster }`，并返回 `0.0` 至 `1.0` 之间的失败率。
- **返回值**
    - 返回当前 `MagicTypeDefinition` 构建器对象本身，便于继续链式配置。

<!-- ccb-lua-function:MagicTypeDefinition.failure_cost -->
#### `MagicTypeDefinition:failure_cost(handler_id)` {#magictypedefinition-failure_cost}

绑定施法失败时动态计算能量消耗比例的命名 Lua 公式回调，覆盖静态字段 `failure_cost_fraction`。回调返回的非负比例会乘以法术原本的施法消耗（例如返回 `0.5` 代表失败时仍扣除一半能量，返回 `0` 则不扣能量）。

- **参数**
    - `handler_id`（<code>string</code>）— 在 `ccb.runtime.handler` 中注册的回调函数 ID；回调接收 `{ magic_type_id, spell_id, phase = "failure_cost", input, caster }`，并返回有限的非负消耗倍率。
- **返回值**
    - 返回当前 `MagicTypeDefinition` 构建器对象本身，便于继续链式配置。

<!-- ccb-lua-function:MagicTypeDefinition.failure_experience -->
#### `MagicTypeDefinition:failure_experience(handler_id)` {#magictypedefinition-failure_experience}

绑定施法失败时动态计算经验获取比例的命名 Lua 公式回调，覆盖静态字段 `failure_experience_fraction`（默认 `0.2`）。回调返回的非负比例会与正常施法经验相乘，决定失败后仍能获得的练习经验。

- **参数**
    - `handler_id`（<code>string</code>）— 在 `ccb.runtime.handler` 中注册的回调函数 ID；回调接收 `{ magic_type_id, spell_id, phase = "failure_experience", input, caster }`，并返回有限的非负经验折算比例。
- **返回值**
    - 返回当前 `MagicTypeDefinition` 构建器对象本身，便于继续链式配置。

<!-- ccb-lua-function:MagicTypeDefinition.on_failure -->
#### `MagicTypeDefinition:on_failure(handler_id)` {#magictypedefinition-on_failure}

绑定角色施放本体系法术失败后触发的副作用回调，可用于实现魔力反噬、声光提示或负面状态。该回调仅在游戏世界就绪（`world_ready`）且实际发生施法失败后执行，不需要返回值。

- **参数**
    - `handler_id`（<code>string</code>）— 在 `ccb.runtime.handler` 中注册的副作用回调函数 ID；回调接收 `{ magic_type_id, spell_id, caster }`，其中 `caster` 为施法角色的 `GameHandle`。
- **返回值**
    - 返回当前 `MagicTypeDefinition` 构建器对象本身，便于继续链式配置。

<!-- ccb-lua-function:MagicTypeDefinition.progression -->
#### `MagicTypeDefinition:progression(level_for_experience_handler, experience_for_level_handler)` {#magictypedefinition-progression}

成对设置该魔法体系下「总经验转等级」与「等级转所需总经验」的命名升级曲线回调。两个回调必须同时提供非空 ID（只填其一会导致事务校验报错），且返回值都必须是 `0` 到 `INT_MAX` 之间的有限非负数值。

- **参数**
    - `level_for_experience_handler`（<code>string</code>）— 根据累计经验反推法术等级的回调 ID；接收 `{ magic_type_id, spell_id, phase = "level_for_experience", input, experience, caster }`（`experience` 与 `input` 均为当前经验值），返回对应的非负法术等级。
    - `experience_for_level_handler`（<code>string</code>）— 根据目标等级计算所需累计经验的回调 ID；接收 `{ magic_type_id, spell_id, phase = "experience_for_level", input, level, caster }`（`level` 与 `input` 均为目标等级），返回达到该等级所需的非负总经验。
- **返回值**
    - 返回当前 `MagicTypeDefinition` 构建器对象本身，便于继续链式配置。

### 地图额外 collection构建器 · `MapExtraCollectionDefinition` {#mapextracollectiondefinition}

<!-- ccb-lua-class:MapExtraCollectionDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3604</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3604)

地图附加事件集合（`map_extra_collection`）内容定义构建器，通过 `ccb.content.MapExtraCollection(options)` 创建，或用 `ccb.content.edit_map_extra_collection(id)` 编辑已暂存条目。它用于将多个 `MapExtra` 按正整数权重组合成一个带总触发概率的随机抽取池，供区域地图附加配置（`RegionSettingsMapExtras`）在大地图地形生成时挂载随机遭遇与环境奇观。构建完成后需通过 `ccb.content.add`、`replace`、`edit` 或 `upsert` 注册到当前内容事务。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (1):**

<!-- ccb-lua-function:MapExtraCollectionDefinition.extra -->
#### `MapExtraCollectionDefinition:extra(map_extra_id, weight)` {#mapextracollectiondefinition-extra}

向当前地图附加事件集合中追加一个候选 `MapExtra` 及其抽取权重。当该集合在地图生成阶段命中总触发率后，引擎会按各条目的权重比例随机抽取其中一个地图附加事件执行。

- **参数**
    - `map_extra_id`（<code>string</code>）— 已定义或同事务内注册的非空地图附加事件（`map_extra`）ID。
    - `weight`（<code>integer</code>）— 严格大于 `0` 的正整数抽取权重；传入 `0` 或负数会直接抛出异常。
- **返回值**
    - 返回当前 `MapExtraCollectionDefinition` 构建器对象本身，便于继续链式配置。

### 地图额外构建器 · `MapExtraDefinition` {#mapextradefinition}

<!-- ccb-lua-class:MapExtraDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4841</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4841)

地图附加事件（`map_extra`）内容定义构建器，通过 `ccb.content.MapExtra(options)` 创建。Mod 作者在扩展野外随机遭遇、坠毁现场、异常点等局部地图装饰时使用它，用于声明大地图自动笔记可见性、生成的 Z 层范围、显示符号颜色、底层生成器及特性标志。构建完成后需通过 `ccb.content.add`、`replace` 或 `upsert` 提交到内容注册表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (1):**

<!-- ccb-lua-function:MapExtraDefinition.flag -->
#### `MapExtraDefinition:flag(flag_id)` {#mapextradefinition-flag}

为该地图附加事件添加一个原生地形附加标志（`flag`）。多次添加同一标志会自动去重，传入空字符串会抛出异常。

- **参数**
    - `flag_id`（<code>string</code>）— 非空的原生 `map_extra` 标志 ID 字符串。
- **返回值**
    - 返回当前 `MapExtraDefinition` 构建器对象本身，便于继续链式配置。

### 武术艺术构建器 · `MartialArtDefinition` {#martialartdefinition}

<!-- ccb-lua-class:MartialArtDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4475</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4475)

武术流派（`martialart`）内容定义构建器，通过 `ccb.content.MartialArt(options)` 创建，或用 `ccb.content.edit_martial_art(id)` 编辑本 Mod 已暂存的流派。用于定义近战/徒手流派的格挡属性、自动习得技能门槛、可用招式（`Technique`）、兼容武器与武器分类，以及移动、攻击、闪避、暴击、击杀等战斗阶段触发的 Lua 回调。构建完成后需通过 `ccb.content.add`、`replace`、`edit` 或 `upsert` 注册，阶段回调名称须在 `ccb.runtime.handler` 中存在。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (5):**

<!-- ccb-lua-function:MartialArtDefinition.autolearn -->
#### `MartialArtDefinition:autolearn(skill_id, level)` {#martialartdefinition-autolearn}

为该武术流派添加一条自动习得所需的技能等级门槛。可多次链式添加多门前置技能；当角色满足该流派配置的全部自动习得技能等级时，会自动领悟此流派。

- **参数**
    - `skill_id`（<code>string</code>）— 非空的原生技能 ID（例如 `"unarmed"`、`"melee"` 或 `"cutting"`）。
    - `level`（<code>integer</code>）— 自动习得所需的最低非负整数技能等级（`>= 0`）。
- **返回值**
    - 返回当前 `MartialArtDefinition` 构建器对象本身，便于继续链式配置。

<!-- ccb-lua-function:MartialArtDefinition.on -->
#### `MartialArtDefinition:on(phase, handler_id)` {#martialartdefinition-on}

为武术流派的指定战斗或行动生命周期阶段绑定命名 Lua 回调（如出招、命中、暴击、闪避、格挡、受击、移动、等待或击杀）。对同一 `phase` 重复设置会覆盖先前绑定的回调 ID。

- **参数**
    - `phase`（<code>CcbMartialArtPhase</code>）— 武术触发阶段枚举字符串，取值必须是 `"static"`、`"move"`、`"pause"`、`"hit"`、`"attack"`、`"dodge"`、`"block"`、`"gethit"`、`"miss"`、`"crit"` 或 `"kill"` 之一。
    - `handler_id`（<code>string</code>）— 在 `ccb.runtime.handler` 中注册的非空回调函数 ID；回调接收 `CcbMartialArtPhaseContext`（含 `martial_art_id`、`phase` 与动作执行者 `character` 句柄）。
- **返回值**
    - 返回当前 `MartialArtDefinition` 构建器对象本身，便于继续链式配置。

<!-- ccb-lua-function:MartialArtDefinition.technique -->
#### `MartialArtDefinition:technique(technique_id)` {#martialartdefinition-technique}

将一个战斗招式（`Technique`）加入本武术流派的可用招式列表。角色在使用此流派作战且满足招式自身条件时，即可自动触发或手动施展该招式。

- **参数**
    - `technique_id`（<code>string</code>）— 已定义或同事务内注册的非空武术招式（`ma_technique`）ID。
- **返回值**
    - 返回当前 `MartialArtDefinition` 构建器对象本身，便于继续链式配置。

<!-- ccb-lua-function:MartialArtDefinition.weapon -->
#### `MartialArtDefinition:weapon(item_id)` {#martialartdefinition-weapon}

将指定具体物品加入本武术流派允许配合施展的流派武器白名单。即使该武器不属于已登记的 `weapon_category`，角色手持它时也能正常启用本流派。

- **参数**
    - `item_id`（<code>string</code>）— 非空的原生物品类型（`itype_id`）字符串。
- **返回值**
    - 返回当前 `MartialArtDefinition` 构建器对象本身，便于继续链式配置。

<!-- ccb-lua-function:MartialArtDefinition.weapon_category -->
#### `MartialArtDefinition:weapon_category(category_id)` {#martialartdefinition-weapon_category}

将一个武器分类加入本武术流派的兼容武器类别列表。凡是带有该武器分类的近战武器，均可视作本流派的合法流派武器。

- **参数**
    - `category_id`（<code>string</code>）— 非空的原生武器分类（`weapon_category_id`）字符串，例如 `"KNIVES"` 或 `"POLEARMS"`。
- **返回值**
    - 返回当前 `MartialArtDefinition` 构建器对象本身，便于继续链式配置。

### 材质构建器 · `MaterialDefinition` {#materialdefinition}

<!-- ccb-lua-class:MaterialDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6332</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6332)

材质（`material_type`）内容定义构建器，通过 `ccb.content.Material(options)` 创建（支持 `copy_from` 继承现有材质），或用 `ccb.content.edit_material(id)` 修改已暂存材质。用于配置物品与护甲的基础伤害抗性、受损程度形容词、食用维生素含量、各级火势下的燃烧特性与灰烬产物，以及液体/气体燃料的热值和油箱受击爆炸参数。注意定义受损形容词时必须从第 1 级起连续填写而不能跳级，且一旦添加燃烧档位或燃烧产物便会替换继承来的同名列表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (7):**

<!-- ccb-lua-function:MaterialDefinition.burn -->
#### `MaterialDefinition:burn(intensity, immune, volume_ml_per_turn, fuel, smoke, burned)` {#materialdefinition-burn}

配置该材质在指定火焰强度档位（1 起始）下的燃烧反应参数。一旦通过此方法配置了任何燃烧档位，应用时将整体替换父材质或默认的燃烧数据表。

- **参数**
    - `intensity`（<code>integer</code>）— 从 `1` 开始的火焰强度等级（取值范围 `1..64`，常规火焰通常配置 `1`、`2`、`3` 三档）。
    - `immune`（<code>boolean</code>）— 为 `true` 时表示该材质在此火势强度下完全防火，不会被点燃或烧毁；为 `false` 时按后续参数结算燃烧。
    - `volume_ml_per_turn`（<code>integer</code>）— 每回合燃烧体积折算阈值（单位：毫升 `mL`，非负整数）；设为 `0` 表示不按体积减速，设为正数且小于物品体积时会按比例减缓大件物品的燃烧速度。
    - `fuel`（<code>number</code>）— 燃烧时每刻向火焰地形提供的有限浮点燃料值（负数会抑制火势）。
    - `smoke`（<code>number</code>）— 燃烧时每刻产生的有限浮点烟雾量。
    - `burned`（<code>number</code>）— 燃烧时每刻损毁或消耗的材质损毁速率（有限浮点数）。
- **返回值**
    - 返回当前 `MaterialDefinition` 构建器对象本身，便于继续链式配置。

<!-- ccb-lua-function:MaterialDefinition.burn_product -->
#### `MaterialDefinition:burn_product(item_id, efficiency)` {#materialdefinition-burn_product}

向该材质添加一条物品烧毁后在原地生成的残渣副产物规则（如木头烧成灰烬）。一旦配置了任何燃烧副产物，应用时会替换继承来的副产物列表；若副产物 ID 与被烧毁物品自身相同，运行时会自动跳过以防死循环。

- **参数**
    - `item_id`（<code>string</code>）— 烧尽后生成的残渣物品类型（`itype_id`）字符串，不能为空。
    - `efficiency`（<code>number</code>）— 有限浮点质量转化效率；生成数量按 `floor(efficiency * (被烧毁质量 / 产物单件重量) * 该材质占物品比例)` 计算。
- **返回值**
    - 返回当前 `MaterialDefinition` 构建器对象本身，便于继续链式配置。

<!-- ccb-lua-function:MaterialDefinition.damage_adjective -->
#### `MaterialDefinition:damage_adjective(level, text)` {#materialdefinition-damage_adjective}

设置该材质制成的物品在指定离散受损等级（从 `1` 开始）下显示在名称前的受损程度形容词（如“划伤的”、“破碎的”）。注意受损等级必须从 `1` 依次递增且不能留空中间档位，否则提交应用时会报错；不支持带单复数形式的本地化文本。

- **参数**
    - `level`（<code>integer</code>）— 从 `1` 开始计算的受损等级序号（取值范围 `1..64`，常规物品通常使用 `1` 至 `4` 级）。
    - `text`（<code>string|LocalizedText</code>）— 非空的单数玩家可见形容词字符串，或通过 `ccb.content.text(...)` 构造的单数 `LocalizedText`（传入复数文本会被拒绝）。
- **返回值**
    - 返回当前 `MaterialDefinition` 构建器对象本身，便于继续链式配置。

<!-- ccb-lua-function:MaterialDefinition.fuel -->
#### `MaterialDefinition:fuel(energy_kilojoules, pump_terrain, perpetual)` {#materialdefinition-fuel}

将该材质标记为可用燃料，并设置每升燃料蕴含的能量、可抽取该燃料的油泵地形及永续燃料属性。需配合 `:fuel_explosion(...)` 才能使装载该燃料的载具油箱在受损时具备爆炸特性。

- **参数**
    - `energy_kilojoules`（<code>integer</code>）— 每升燃料提供的非负整数能量值，单位为千焦（`kJ/L`，例如柴油约为 `35800`）。
    - `pump_terrain`（<code>string</code>，可选）— 可选的油泵地形 ID（`ter_str_id`，如 `"t_gas_pump"` 或 `"t_diesel_pump"`）；省略时默认为 `"t_null"`（无法从地图油泵直接抽取）。
    - `perpetual`（<code>boolean</code>，可选）— 可选布尔值，为 `true` 时视作永不耗尽的永续燃料；省略时默认为 `false`。
- **返回值**
    - 返回当前 `MaterialDefinition` 构建器对象本身，便于继续链式配置。

<!-- ccb-lua-function:MaterialDefinition.fuel_explosion -->
#### `MaterialDefinition:fuel_explosion(chance_hot, chance_cold, factor, fiery, size_factor)` {#materialdefinition-fuel_explosion}

配置装载该燃料的载具油箱或容器在受到伤害时的引爆概率与爆炸威力参数。仅在该材质同时通过 `:fuel(...)` 启用了燃料数据时才会写入原生燃料属性。

- **参数**
    - `chance_hot`（<code>integer</code>）— 受到火焰/高温（`heat`）伤害时的引爆概率分母（非负整数，`one_in` 语义：`0` 表示绝不引爆，`5` 表示 1/5 概率，`20` 表示 1/20 概率）。
    - `chance_cold`（<code>integer</code>）— 受到非高温常规伤害时的引爆概率分母（非负整数，`one_in` 语义：`0` 表示绝不引爆，`1000` 表示 1/1000 概率）。
    - `factor`（<code>number</code>）— 有限浮点爆炸威力系数，控制爆炸强度随剩余燃料量逼近上限 `120` 的指数增长斜率。
    - `fiery`（<code>boolean</code>）— 爆炸时是否伴随烈焰（`true` 产生火焰爆炸，`false` 仅产生冲击波与破片爆炸）。
    - `size_factor`（<code>number</code>）— 有限浮点燃料容量缩放系数，与油箱内剩余燃料量相乘后共同决定最终爆炸当量。
- **返回值**
    - 返回当前 `MaterialDefinition` 构建器对象本身，便于继续链式配置。

<!-- ccb-lua-function:MaterialDefinition.resistance -->
#### `MaterialDefinition:resistance(damage_type_id, amount)` {#materialdefinition-resistance}

设置或覆盖该材质对某种伤害类型的单位厚度基础抗性数值。在护甲减伤计算中该值会与物品的材质厚度相乘；设为负数代表对该伤害类型存在额外易伤。

- **参数**
    - `damage_type_id`（<code>string</code>）— 已定义或同事务内注册的非空伤害类型（`damage_type_id`）字符串，如 `"bash"`、`"cut"`、`"bullet"`、`"acid"` 或 `"heat"`。
    - `amount`（<code>number</code>）— 有限浮点抗性值（正数为减伤抗性，负数为易伤）。
- **返回值**
    - 返回当前 `MaterialDefinition` 构建器对象本身，便于继续链式配置。

<!-- ccb-lua-function:MaterialDefinition.vitamin -->
#### `MaterialDefinition:vitamin(vitamin_id, amount)` {#materialdefinition-vitamin}

设置或覆盖角色食用由该材质构成的物品时所摄取的指定维生素含量。对同一 `vitamin_id` 重复设置会覆盖先前的数值。

- **参数**
    - `vitamin_id`（<code>string</code>）— 已定义或同事务内注册的非空维生素（`vitamin_id`）字符串。
    - `amount`（<code>number</code>）— 有限浮点维生素单位含量。
- **返回值**
    - 返回当前 `MaterialDefinition` 构建器对象本身，便于继续链式配置。

### 任务构建器 · `MissionDefinition` {#missiondefinition}

<!-- ccb-lua-class:MissionDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6971</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6971)

任务模板（`mission_type`）内容定义构建器，通过 `ccb.content.Mission(options)` 创建，或用 `ccb.content.edit_mission(id)` 编辑本 Mod 已暂存的任务。Mod 作者可用它配置任务的发放来源、目标条件、截止时限、对话文本、界面奖励预览元数据，以及任务开始、成功完成与失败时执行的 Lua 回调。注意 `:reward(...)` 仅声明供任务界面与查询接口读取的奖励展示信息，实际发放奖励物品需在 `:finish_with(...)` 完成回调或对话效果中执行。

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

绑定任务宣告失败时触发的命名 Lua 回调（用于清理任务生成物、扣除派系好感或写入后续状态）。重复设置会覆盖先前登记的失败回调。

- **参数**
    - `handler_id`（<code>string</code>）— 在 `ccb.runtime.handler` 中注册的回调函数 ID；任务失败时接收 `MissionPhasePayload`（含 `mission` 令牌、`mission_type`、`phase = "failure"`、`character` 及可选的发布者 `giver`）。
- **返回值**
    - 返回当前 `MissionDefinition` 构建器对象本身，便于继续链式配置。

<!-- ccb-lua-function:MissionDefinition.finish_with -->
#### `MissionDefinition:finish_with(handler_id)` {#missiondefinition-finish_with}

绑定任务成功完成时触发的命名 Lua 回调。由于 `:reward(...)` 仅提供界面展示用的预期奖励元数据，实际向玩家发放奖励物品、货币或阵营声望应在完成回调（或对话效果）中落实。

- **参数**
    - `handler_id`（<code>string</code>）— 在 `ccb.runtime.handler` 中注册的回调函数 ID；任务成功结算时接收 `MissionPhasePayload`（其中 `phase = "success"`）。
- **返回值**
    - 返回当前 `MissionDefinition` 构建器对象本身，便于继续链式配置。

<!-- ccb-lua-function:MissionDefinition.reward -->
#### `MissionDefinition:reward(value, item, quantity_variable)` {#missiondefinition-reward}

向任务的预期奖励列表（`likely_rewards`）追加一条供任务界面和脚本查询展示的物品奖励元数据。此方法不会在任务完成时自动刷出物品，实际发奖逻辑须由 `:finish_with(...)` 完成回调负责。

- **参数**
    - `value`（<code>number</code>）— 展示的奖励物品数量；当提供 `quantity_variable` 但对应全局世界变量尚未设置时，也作为回退默认数量。
    - `item`（<code>string</code>）— 作为奖励展示的原生物品类型（`itype_id`）字符串。
    - `quantity_variable`（<code>string</code>，可选）— 可选的精确全局世界变量键名；若提供且运行时存在该变量，界面会优先读取该变量的数值作为奖励数量；省略时固定使用 `value`。
- **返回值**
    - 返回当前 `MissionDefinition` 构建器对象本身，便于继续链式配置。

<!-- ccb-lua-function:MissionDefinition.start_with -->
#### `MissionDefinition:start_with(handler_id)` {#missiondefinition-start_with}

绑定任务开始（接取生效）时触发的命名 Lua 回调，常用于在大地图定位目标点、刷出任务怪物/物品或初始化任务变量。重复设置会覆盖先前登记的启动回调。

- **参数**
    - `handler_id`（<code>string</code>）— 在 `ccb.runtime.handler` 中注册的回调函数 ID；任务启动时接收 `MissionPhasePayload`（其中 `phase = "start"`）。
- **返回值**
    - 返回当前 `MissionDefinition` 构建器对象本身，便于继续链式配置。

### 怪物攻击构建器 · `MonsterAttackDefinition` {#monsterattackdefinition}

<!-- ccb-lua-class:MonsterAttackDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2493</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2493)

怪物特殊攻击（`monster_attack`）内容定义构建器，通过 `ccb.content.MonsterAttack(options)` 创建，或用 `ccb.content.edit_monster_attack(id)` 修改已暂存定义。它既可绑定自定义 Lua 判定策略来控制特殊攻击的释放条件，也能配置由原生引擎结算瞄准、闪避、格挡与护甲减免的近战特殊攻击，并在命中后触发命中回调。构建完成后需提交给 `ccb.content` 注册接口，且引用的回调 ID 均须通过 `ccb.runtime.handler` 注册。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (3):**

<!-- ccb-lua-function:MonsterAttackDefinition.melee -->
#### `MonsterAttackDefinition:melee(options)` {#monsterattackdefinition-melee}

将该怪物特殊攻击配置为由原生引擎驱动的近战特殊攻击，复用原生部位瞄准、闪避/格挡检定与护甲伤害结算流程。重复设置会整体替换该攻击定义的近战参数配置。

- **参数**
    - `options`（[<code>MonsterMeleeAttackOptions</code>](class-index.md#monstermeleeattackoptions)）— `MonsterMeleeAttackOptions` 配置表：可指定 `move_cost`（消耗行动点，默认 `100`）、`minimum_hit_size`（可命中的最小肢体尺寸，默认 `-1` 不限）、`dodgeable`（默认 `true`）、`blockable`（默认 `true`）、`damage`（`MonsterMeleeAttackDamage[]` 伤害分量数组），以及针对玩家或 NPC 命中致伤、未破防零伤与被闪避时的单数提示文本。
- **返回值**
    - 返回当前 `MonsterAttackDefinition` 构建器对象本身，便于继续链式配置。

<!-- ccb-lua-function:MonsterAttackDefinition.on_hit -->
#### `MonsterAttackDefinition:on_hit(handler_id)` {#monsterattackdefinition-on_hit}

绑定原生近战特殊攻击成功命中目标后触发的命名 Lua 回调。只要攻击未被闪避而实际命中，即便被护甲或格挡完全抵消导致结算伤害为 `0`，该回调依然会执行。

- **参数**
    - `handler_id`（<code>string</code>）— 在 `ccb.runtime.handler` 中注册的非空回调函数 ID；回调接收 `MonsterAttackResultPayload`（含 `monster_type_id`、`attack_id`、`attacker`、`target` 以及减免后的整数 `total_damage`）。
- **返回值**
    - 返回当前 `MonsterAttackDefinition` 构建器对象本身，便于继续链式配置。

<!-- ccb-lua-function:MonsterAttackDefinition.policy -->
#### `MonsterAttackDefinition:policy(handler_id)` {#monsterattackdefinition-policy}

设置决定怪物当前是否发动或如何执行该特殊攻击的命名 Lua 策略回调（也可在 `MonsterAttack` 构造选项的 `policy` 字段指定）。回调函数必须返回单个布尔值，用于告知引擎本次特殊攻击是否生效并进入冷却。

- **参数**
    - `handler_id`（<code>string</code>）— 在 `ccb.runtime.handler` 中注册的非空回调函数 ID；回调接收 `MonsterAttackPolicyPayload`（含 `attack_id`、`attacker`、当前 `target` 及双方体型分类 `attacker_size` / `target_size`），并返回布尔值。
- **返回值**
    - 返回当前 `MonsterAttackDefinition` 构建器对象本身，便于继续链式配置。

### 怪物派系构建器 · `MonsterFactionDefinition` {#monsterfactiondefinition}

<!-- ccb-lua-class:MonsterFactionDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3354</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3354)

怪物阵营（`monfaction`）内容定义构建器，通过 `ccb.content.MonsterFaction(options)` 创建，或用 `ccb.content.edit_monster_faction(id)` 编辑已暂存阵营。用于定义怪物物种之间的派系继承关系（`base`）以及对其他怪物阵营的单向敌友态度（敌视、友好、中立或随情绪变化）。构建完成后需通过 `ccb.content.add`、`replace`、`edit` 或 `upsert` 提交到内容事务。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (1):**

<!-- ccb-lua-function:MonsterFactionDefinition.attitude -->
#### `MonsterFactionDefinition:attitude(kind, target)` {#monsterfactiondefinition-attitude}

设置本怪物阵营对目标怪物阵营的直接态度关系。该配置是单向关系，对同一 `target` 重复设置会覆盖先前的态度。

- **参数**
    - `kind`（<code>&#x27;by_mood&#x27;|&#x27;neutral&#x27;|&#x27;friendly&#x27;|&#x27;hate&#x27;</code>）— 态度枚举字符串：`'by_mood'`（按怪物个体当前愤怒度决定敌视或无视）、`'neutral'`（中立，未受挑衅时不主动攻击）、`'friendly'`（友好同盟）或 `'hate'`（死敌，见面即主动攻击）。
    - `target`（<code>string</code>）— 承受该态度关系的非空目标怪物阵营（`MonsterFaction`）ID。
- **返回值**
    - 返回当前 `MonsterFactionDefinition` 构建器对象本身，便于继续链式配置。

### 怪物分组构建器 · `MonsterGroupDefinition` {#monstergroupdefinition}

<!-- ccb-lua-class:MonsterGroupDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2312</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2312)

怪物生成组（`MonsterGroup`）内容定义构建器，通过 `ccb.content.MonsterGroup(options)` 创建。用于配置大地图刷新、地图生成与尸潮引用的加权怪物抽取池，支持添加具体怪物或嵌套引用其他怪物组，并可精细控制群体数量区间、进化出现/退场时间、节假日与初始弹药。可通过 `ccb.content.add`（配合 `load_mode`）、`replace`、`upsert` 或追加专用的 `ccb.content.extend_monster_group` 提交。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (2):**

<!-- ccb-lua-function:MonsterGroupDefinition.group -->
#### `MonsterGroupDefinition:group(group_id, weight, cost_multiplier, pack_minimum, pack_maximum, options)` {#monstergroupdefinition-group}

向当前怪物生成组追加一条嵌套引用其他怪物生成组的抽取条目。当刷新掷骰命中该条目时，引擎会转入被引用的子怪物组继续抽取实际生成的怪物。

- **参数**
    - `group_id`（<code>string</code>）— 被引用的非空怪物生成组（`MonsterGroup`）ID。
    - `weight`（<code>integer</code>）— 非负整数抽取权重（相对于同组其他条目的选中频率）。
    - `cost_multiplier`（<code>integer</code>）— 非负整数刷新预算消耗倍率，决定每刷出一只怪物从区域生成配额中扣除多少点数。
    - `pack_minimum`（<code>integer</code>）— 单次触发生成的最小集群数量，必须满足 `0 <= pack_minimum <= pack_maximum`。
    - `pack_maximum`（<code>integer</code>）— 单次触发生成的最大集群数量，必须不小于 `pack_minimum`。
    - `options`（[<code>MonsterGroupSpawnOptions</code>](class-index.md#monstergroupspawnoptions)，可选）— 可选的 `MonsterGroupSpawnOptions` 表，可限制灾变后解锁时间 `starts`、停止刷新时间 `ends`（`0` 为永不过期）、节假日 `event`、季节/昼夜条件数组 `conditions`、初始弹药区间 `ammo` 以及延迟到全局定型后校验生成 ID 的 `resolve_after_finalization`；省略时不附加额外时段或弹药限制。
- **返回值**
    - 返回当前 `MonsterGroupDefinition` 构建器对象本身，便于继续链式配置。

<!-- ccb-lua-function:MonsterGroupDefinition.monster -->
#### `MonsterGroupDefinition:monster(monster_id, weight, cost_multiplier, pack_minimum, pack_maximum, options)` {#monstergroupdefinition-monster}

向当前怪物生成组追加一条具体怪物类型的刷新条目。可多次链式添加不同怪物或不同时段条件下的同一怪物条目。

- **参数**
    - `monster_id`（<code>string</code>）— 要刷新的非空原生怪物类型（`mtype_id`）字符串。
    - `weight`（<code>integer</code>）— 非负整数抽取权重（相对于同组其他条目的选中频率）。
    - `cost_multiplier`（<code>integer</code>）— 非负整数刷新预算消耗倍率，决定刷出该怪物时消耗的生成预算倍数。
    - `pack_minimum`（<code>integer</code>）— 单次成群刷新的最少只数，取值范围为 `0..pack_maximum`。
    - `pack_maximum`（<code>integer</code>）— 单次成群刷新的最多只数，必须大于或等于 `pack_minimum`。
    - `options`（[<code>MonsterGroupSpawnOptions</code>](class-index.md#monstergroupspawnoptions)，可选）— 可选的 `MonsterGroupSpawnOptions` 表，用于配置进化出现/退场时间窗口（`starts` / `ends`）、节假日限定（`event`）、季节与时段条件（`conditions`）、携带弹药范围（`ammo`）或定型后解析标志（`resolve_after_finalization`）；省略时全天候无附加限制。
- **返回值**
    - 返回当前 `MonsterGroupDefinition` 构建器对象本身，便于继续链式配置。

### 心情 face构建器 · `MoodFaceDefinition` {#moodfacedefinition}

<!-- ccb-lua-class:MoodFaceDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3426</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3426)

心情表情表（`mood_face`）内容定义构建器，通过 `ccb.content.MoodFace(options)` 创建，或用 `ccb.content.edit_mood_face(id)` 编辑已暂存定义。用于配置侧边栏与角色界面在不同士气（Morale）阈值下显示的字符表情包（如默认人类表情或突破变异阈值后的专属表情）。引擎在应用时会自动按士气阈值从高到低排序，并选取不超过当前士气值的最高档位显示。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (1):**

<!-- ccb-lua-function:MoodFaceDefinition.value -->
#### `MoodFaceDefinition:value(score, face)` {#moodfacedefinition-value}

向心情表情表添加一档士气阈值与对应的字符表情。提交应用时所有条目会自动按 `score` 降序排列，界面会匹配小于或等于角色当前士气值的最高阈值表情来渲染。

- **参数**
    - `score`（<code>integer</code>）— 原生 32 位有符号整数范围内的士气（Morale）阈值（如 `100`、`10`、`-50`）。
    - `face`（<code>string</code>）— 角色士气达到或超过 `score` 时显示的非空表情标记文本（支持 `<color_green>:)</color>` 等原生颜色标签）。
- **返回值**
    - 返回当前 `MoodFaceDefinition` 构建器对象本身，便于继续链式配置。

### 移动模式构建器 · `MovementModeDefinition` {#movementmodedefinition}

<!-- ccb-lua-class:MovementModeDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:5038</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5038)

移动姿态模式（`move_mode`）内容定义构建器，通过 `ccb.content.MovementMode(options)` 创建，或用 `ccb.content.edit_movement_mode(id)` 编辑已暂存定义。用于定义匍匐、蹲伏、步行、奔跑等移动模式的面板图标、移速/体力/脚步声倍率、代谢消耗及切换提示文本。校验规则要求每个移动模式必须为徒步（`'none'`）、骑乘动物（`'animal'`）与驾驶机甲（`'mech'`）全部三种坐骑状态各配置一次 `:messages(...)`，缺一或重复都会导致事务校验失败。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (1):**

<!-- ccb-lua-function:MovementModeDefinition.messages -->
#### `MovementModeDefinition:messages(steed, options)` {#movementmodedefinition-messages}

注册角色在特定骑乘状态下切换到本移动模式时显示的准备、成功与失败提示语。每个 `MovementModeDefinition` 在提交前都必须把 `'none'`、`'animal'`、`'mech'` 三种坐骑状态全部各配置一次，遗漏任一状态或重复配置同一状态都会导致事务校验失败。

- **参数**
    - `steed`（<code>&#x27;none&#x27;|&#x27;animal&#x27;|&#x27;mech&#x27;</code>）— 坐骑类别枚举字符串：`'none'`（徒步无坐骑）、`'animal'`（骑乘动物坐骑）或 `'mech'`（驾驶外骨骼机甲）。
    - `options`（[<code>MovementModeMessageOptions</code>](class-index.md#movementmodemessageoptions)）— `MovementModeMessageOptions` 表：`prepare`（准备切换时的提示）与 `success`（切换成功后的提示）为必填非空单数文本；可选字段 `failure`（切换失败提示）省略时默认回退为英文内置兜底文本 `"You feel bugs crawl over your skin."`，因此建议显式提供本地化失败提示。
- **返回值**
    - 返回当前 `MovementModeDefinition` 构建器对象本身，便于继续链式配置。

### nested 配方分类构建器 · `NestedRecipeCategoryDefinition` {#nestedrecipecategorydefinition}

<!-- ccb-lua-class:NestedRecipeCategoryDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2089</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2089)

嵌套配方折叠组（`nested_category`）内容定义构建器，通过 `ccb.content.NestedRecipeCategory(options)` 创建，或用 `ccb.content.edit_nested_recipe_category(id)` 编辑已暂存定义。用于在制作界面中把一组相似配方（或下级嵌套折叠组）收纳进同一个可展开文件夹下，并设置统一的分类页签、名称描述及兜底技能门槛。构建完成后需通过 `ccb.content.add`、`replace`、`edit` 或 `upsert` 提交到配方注册表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (2):**

<!-- ccb-lua-function:NestedRecipeCategoryDefinition.recipe -->
#### `NestedRecipeCategoryDefinition:recipe(recipe_id, optional)` {#nestedrecipecategorydefinition-recipe}

将一个制作配方（或下级嵌套配方折叠组）加入当前折叠组的成员集合。同一折叠组内成员 ID 必须唯一，重复添加同一 `recipe_id` 会直接抛出异常。

- **参数**
    - `recipe_id`（<code>string</code>）— 已存在、同事务内定义或跨可选 Mod 的非空配方 ID 或子嵌套折叠组 ID。
    - `optional`（<code>boolean</code>，可选）— 可选布尔值：设为 `true` 时，若所有激活 Mod 加载完毕后该成员配方不存在则静默忽略；省略时默认为 `false`（目标缺失会导致校验失败）。
- **返回值**
    - 返回当前 `NestedRecipeCategoryDefinition` 构建器对象本身，便于继续链式配置。

<!-- ccb-lua-function:NestedRecipeCategoryDefinition.requires_skill -->
#### `NestedRecipeCategoryDefinition:requires_skill(skill, level)` {#nestedrecipecategorydefinition-requires_skill}

为该嵌套配方折叠组添加一条次要技能等级需求。当组内成员未单独声明次要技能需求时，制作菜单会使用此处设置的技能等级作为该折叠组的基线展示需求。

- **参数**
    - `skill`（<code>string</code>）— 非空的原生技能（`skill_id`）字符串。
    - `level`（<code>integer</code>）— 所需达到的最低整数技能等级（当组内成员配方未单独指定次要技能门槛时，界面显示以此等级为准）。
- **返回值**
    - 返回当前 `NestedRecipeCategoryDefinition` 构建器对象本身，便于继续链式配置。

### `OmtPlaceholder`构建器 · `OmtPlaceholderDefinition` {#omtplaceholderdefinition}

<!-- ccb-lua-class:OmtPlaceholderDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:5748</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5748)

大地图地形通行度占位网格（`map_data_summary`）内容定义构建器，通过 `ccb.content.OmtPlaceholder(options)` 创建，或用 `ccb.content.edit_omt_placeholder(id)` 编辑已暂存定义。用于为尚未实例化具体局部地图的大地图格提供 24×24 子格通行性摘要（供大地图地形 `default_map_data` 引用以加速远距离寻路估算）。每个定义在提交前都必须通过构造参数或 `:grid(...)` 提供完整的 24×24 二进制网格。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (1):**

<!-- ccb-lua-function:OmtPlaceholderDefinition.grid -->
#### `OmtPlaceholderDefinition:grid(values)` {#omtplaceholderdefinition-grid}

设置或替换该大地图占位地形对应的 24×24 局部地图方格通行度位图。若在 `ccb.content.OmtPlaceholder(options)` 构造时未传入 `grid`，则必须在提交前通过本方法补齐。

- **参数**
    - `values`（<code>string[]</code>）— 长度严格为 `24` 的稠密字符串数组（对应单格大地图地形自北向南的 24 行），每行字符串必须恰好包含 24 个 `'0'` 或 `'1'` 字符（`'1'` 代表该地图格可通行，`'0'` 代表不可通行的障碍）。
- **返回值**
    - 返回当前 `OmtPlaceholderDefinition` 构建器对象本身，便于继续链式配置。

### 选项 slider构建器 · `OptionSliderDefinition` {#optionsliderdefinition}

<!-- ccb-lua-class:OptionSliderDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:5691</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5691)

预设选项滑块（`option_slider`）内容定义构建器，通过 `ccb.content.OptionSlider(options)` 创建，或用 `ccb.content.edit_option_slider(id)` 编辑已暂存滑块。用于在世界创建或设置页面（如 `"WORLDGEN"`）提供多档位联动预设滑块，使玩家切换一个档位即可批量设置多个底层引擎选项（如城市规模与城市间距）。滑块的所有档位编号必须是从 `0` 开始的连续非负整数序列（`0..N-1`），且 `default_level` 必须落在该范围内。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (5):**

<!-- ccb-lua-function:OptionSliderDefinition.context -->
#### `OptionSliderDefinition:context(value)` {#optionsliderdefinition-context}

设置该选项滑块所属的设置页面上下文标识，决定滑块出现在哪类配置界面中（例如世界生成选项页面使用 `"WORLDGEN"`）。

- **参数**
    - `value`（<code>string</code>）— 设置页面上下文字符串（如 `"WORLDGEN"`）。
- **返回值**
    - 返回当前 `OptionSliderDefinition` 构建器对象本身，便于继续链式配置。

<!-- ccb-lua-function:OptionSliderDefinition.default_level -->
#### `OptionSliderDefinition:default_level(value)` {#optionsliderdefinition-default_level}

设置滑块的初始默认档位编号。提交校验时，该数值必须对应滑块已定义档位列表中的某个有效 `level`（构造时未指定则默认为 `0`）。

- **参数**
    - `value`（<code>integer</code>）— 从 `0` 开始计数的默认档位整数序号。
- **返回值**
    - 返回当前 `OptionSliderDefinition` 构建器对象本身，便于继续链式配置。

<!-- ccb-lua-function:OptionSliderDefinition.level -->
#### `OptionSliderDefinition:level(value)` {#optionsliderdefinition-level}

向滑块新增一个档位，或按 `value.level` 序号原位替换已有的同名序号档位（最多支持 256 个档位）。常用于在 `edit_option_slider` 后单独微调某一档位的联动选项或追加最高档位；最终提交时所有档位必须构成 `0..N-1` 的连续整数序列。

- **参数**
    - `value`（[<code>OptionSliderLevel</code>](class-index.md#optionsliderlevel)）— `OptionSliderLevel` 表：包含从 `0` 开始的整数序号 `level`、非空显示名称 `name`、可选描述 `description`，以及该档位生效时写入的引擎选项数组 `options`（每项含 `option`、`type` 与 `value`，最多 512 项）。
- **返回值**
    - 返回当前 `OptionSliderDefinition` 构建器对象本身，便于继续链式配置。

<!-- ccb-lua-function:OptionSliderDefinition.levels -->
#### `OptionSliderDefinition:levels(values)` {#optionsliderdefinition-levels}

清空当前滑块原有的全部档位，并用新传入的档位数组整体替换。数组中所有档位的 `level` 字段必须覆盖 `0` 到 `#values - 1` 的完整连续区间且不能重复。

- **参数**
    - `values`（<code>OptionSliderLevel[]</code>）— 包含 `1` 至 `256` 个 `OptionSliderLevel` 表的非空稠密数组。
- **返回值**
    - 返回当前 `OptionSliderDefinition` 构建器对象本身，便于继续链式配置。

<!-- ccb-lua-function:OptionSliderDefinition.name -->
#### `OptionSliderDefinition:name(value)` {#optionsliderdefinition-name}

设置或更新该选项滑块在设置界面中向玩家展示的名称。

- **参数**
    - `value`（<code>string</code>）— 非空的滑块显示名称字符串（提交时若名称为空会校验失败）。
- **返回值**
    - 返回当前 `OptionSliderDefinition` 构建器对象本身，便于继续链式配置。

### overlay 顺序构建器 · `OverlayOrderDefinition` {#overlayorderdefinition}

<!-- ccb-lua-class:OverlayOrderDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4048</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4048)

角色贴图叠加层渲染顺序（`overlay_ordering`）全局单例构建器，通过无参函数 `ccb.content.OverlayOrder()` 创建，或用 `ccb.content.edit_overlay_order()` 克隆本 Mod 先前暂存的单例。它的 `id` 固定为 `"global"`，用于指定各类变异外观与视觉叠加层在角色纸娃娃贴图中的前后绘制层级（数值越小越先绘制在底层）。同一构建器内每个变异或叠加层 ID 只能登记一次，完成后通过 `ccb.content.add`、`replace`、`edit` 或 `upsert` 提交。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (1):**

<!-- ccb-lua-function:OverlayOrderDefinition.mutation -->
#### `OverlayOrderDefinition:mutation(mutation_id, order)` {#overlayorderdefinition-mutation}

在全局角色贴图叠加顺序表中，为指定变异或视觉叠加层分配渲染层级序号。同一 `OverlayOrderDefinition` 构建器内对同一个 `mutation_id` 重复登记会直接抛出异常。

- **参数**
    - `mutation_id`（<code>string</code>）— 非空的变异（`mutation`）或角色贴图叠加层唯一 ID 字符串。
    - `order`（<code>integer</code>）— 有符号原生整数绘制顺序；数值越小越先绘制在底层，数值越大越后绘制在顶层（例如 `500` 在底层，`9999` 在最外层）。
- **返回值**
    - 返回当前 `OverlayOrderDefinition` 构建器对象本身，便于继续链式配置。

### 大地图连接构建器 · `OvermapConnectionDefinition` {#overmapconnectiondefinition}

<!-- ccb-lua-class:OvermapConnectionDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2337</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2337)

大地图线性连接网络（`overmap_connection`）内容定义构建器，通过 `ccb.content.OvermapConnection(options)` 创建。用于定义道路、森林步道、地铁、下水道、铁路等跨大地图格网的自动寻路铺设规则，通过添加若干子类型（`subtype`）指定允许穿过的地形位置、造价以及正交/垂直交叉约束。构建完成后需通过 `ccb.content.add`、`replace` 或 `upsert` 注册，供 `RegionSettings` 或 `OvermapSpecial` 引用。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (1):**

<!-- ccb-lua-function:OvermapConnectionDefinition.subtype -->
#### `OvermapConnectionDefinition:subtype(terrain, basic_cost, locations, orthogonal, perpendicular_crossing)` {#overmapconnectiondefinition-subtype}

为该大地图连接网络追加一条地形铺设子类型规则（例如道路在平地铺柏油路、跨河铺桥梁、穿山挖隧道）。大地图寻路器会根据各子类型允许的 `locations` 与 `basic_cost` 自动择优铺设整条连接路线。

- **参数**
    - `terrain`（<code>string</code>）— 铺设该路段子类型时放置的非空大地图地形类型（`oter_type_str_id`）字符串。
    - `basic_cost`（<code>integer</code>）— 非负整数基础寻路代价（`>= 0`）；`0` 代表无额外开销（如复用已有道路），数值越高越倾向于绕行。
    - `locations`（<code>string[]</code>）— 允许使用该子类型落点的大地图位置谓词（`OvermapLocation`）ID 稠密字符串数组（可为空数组，最多 4096 项）。
    - `orthogonal`（<code>boolean</code>）— 为 `true` 时限制该子类型仅按正交四方向（北/东/南/西）连接；为 `false` 时遵循常规连接转向规则。
    - `perpendicular_crossing`（<code>boolean</code>）— 为 `true` 时允许该子类型垂直横跨其他已有连接线（如高架桥或跨河大桥直穿河流/道路而不并线）。
- **返回值**
    - 返回当前 `OvermapConnectionDefinition` 构建器对象本身，便于继续链式配置。

### 大地图位置构建器 · `OvermapLocationDefinition` {#overmaplocationdefinition}

<!-- ccb-lua-class:OvermapLocationDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3577</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3577)

大地图位置匹配谓词（`overmap_location`）内容定义构建器，通过 `ccb.content.OvermapLocation(options)` 创建，或用 `ccb.content.edit_overmap_location(id)` 编辑已暂存定义。用于把若干大地图地形类型（`oter_type`）或大地图地形标志组合成命名的合法落点集合，供特殊地点（`OvermapSpecial`）和道路连接（`OvermapConnection`）判断某格是否允许生成或穿行。每个定义至少要包含一个地形类型或地形标志选择器，且同一定义内不允许重复添加相同的选择器。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (2):**

<!-- ccb-lua-function:OvermapLocationDefinition.terrain -->
#### `OvermapLocationDefinition:terrain(terrain_type_id)` {#overmaplocationdefinition-terrain}

向该大地图位置谓词添加一个允许匹配的大地图地形类型。只要某格大地图属于此处列出的任一地形类型（或带有 `:terrain_flag(...)` 列出的任一标志），即视为满足该位置条件。

- **参数**
    - `terrain_type_id`（<code>string</code>）— 已定义或同事务内注册的非空大地图地形类型（`oter_type_str_id`）字符串；同一定义内重复添加相同地形会导致校验失败。
- **返回值**
    - 返回当前 `OvermapLocationDefinition` 构建器对象本身，便于继续链式配置。

<!-- ccb-lua-function:OvermapLocationDefinition.terrain_flag -->
#### `OvermapLocationDefinition:terrain_flag(flag)` {#overmaplocationdefinition-terrain_flag}

向该大地图位置谓词添加一个允许匹配的大地图地形标志。凡是带有该原生 `oter_flags` 标志的大地图地形均满足此位置条件。

- **参数**
    - `flag`（<code>string</code>）— 非空且合法的原生地形标志名称（`oter_flags`，例如 `"RIVER"` 或 `"SIDEWALK"`）；传入未知标志或重复添加相同标志会导致校验失败。
- **返回值**
    - 返回当前 `OvermapLocationDefinition` 构建器对象本身，便于继续链式配置。

### 大地图视野构建器 · `OvermapVisionDefinition` {#overmapvisiondefinition}

<!-- ccb-lua-class:OvermapVisionDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3561</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3561)

大地图视野渐进外观（`oter_vision`）内容定义构建器，通过 `ccb.content.OvermapVision(options)` 创建，或用 `ccb.content.edit_overmap_vision(id)` 编辑已暂存定义。用于控制大地图地形在未完全看清的各档模糊视野下（依次对应模糊、轮廓、细节最多 3 个渐进档位；完全看清时直接使用地形自身外观）显示什么名称与符号，或直接融入相邻已知地形。通过按顺序配置最多 3 次 `:appearance(...)` 或 `:blend_adjacent()` 来定义各视野层级的表现，超过 3 层会触发校验错误。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (2):**

<!-- ccb-lua-function:OvermapVisionDefinition.appearance -->
#### `OvermapVisionDefinition:appearance(options)` {#overmapvisiondefinition-appearance}

按视野由模糊到清晰的顺序追加一档显式的大地图远眺外观（依次对应模糊 `vague`、轮廓 `outlines`、细节 `details`）。每个 `OvermapVisionDefinition` 结合 `:blend_adjacent()` 最多只能配置 3 个渐进档位（完全看清档固定显示地形本体）。

- **参数**
    - `options`（[<code>OvermapVisionAppearanceOptions</code>](class-index.md#overmapvisionappearanceoptions)）— `OvermapVisionAppearanceOptions` 表：必填非空描述名称 `name` 与恰好单个 Unicode 码点的符号 `symbol`；可选 `color`（原生颜色名，省略默认为 `"black"`）与图块回退地形 ID `looks_like`。
- **返回值**
    - 返回当前 `OvermapVisionDefinition` 构建器对象本身，便于继续链式配置。

<!-- ccb-lua-function:OvermapVisionDefinition.blend_adjacent -->
#### `OvermapVisionDefinition:blend_adjacent()` {#overmapvisiondefinition-blend_adjacent}

按顺序追加一档「融入相邻地形」的大地图视野层级（与 `:appearance(...)` 合计最多不超过 3 档）。处于该模糊视野等级时，该大地图格不会单独暴露自身图标，而是借用周围邻近格的外观以隐藏小型设施。

- **参数**
    - 无需传参
- **返回值**
    - 返回当前 `OvermapVisionDefinition` 构建器对象本身，便于继续链式配置。

### `Playlist`构建器 · `PlaylistDefinition` {#playlistdefinition}

<!-- ccb-lua-class:PlaylistDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4204</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4204)

音乐与音频播放列表（`playlist`）内容定义构建器，通过 `ccb.content.Playlist(options)` 创建，或用 `ccb.content.edit_playlist(id)` 编辑已暂存播放列表。用于为标题界面（`"title"`）、便携音乐播放器（`"mp3"`）、乐器演奏（`"instrument"`）等音频上下文定义曲目清单、单曲音量及随机乱序策略。所有曲目路径均相对于当前激活的音效包根目录解析，严禁使用绝对路径或包含 `..` 的上级目录跳转。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (1):**

<!-- ccb-lua-function:PlaylistDefinition.track -->
#### `PlaylistDefinition:track(relative_file, volume)` {#playlistdefinition-track}

向当前播放列表末尾追加一首音频曲目及其独立播放音量。路径必须位于当前音效包目录内部，任何绝对路径或包含 `..` 的越界相对路径都会在校验时被拒绝。

- **参数**
    - `relative_file`（<code>string</code>）— 相对于当前激活音效包（soundpack）根目录的非空音频文件相对路径。
    - `volume`（<code>integer</code>，可选）— 可选的原生播放音量整数，取值范围为 `0..128`；省略时默认为 `100`。
- **返回值**
    - 返回当前 `PlaylistDefinition` 构建器对象本身，便于继续链式配置。

### 职业分组构建器 · `ProfessionGroupDefinition` {#professiongroupdefinition}

<!-- ccb-lua-class:ProfessionGroupDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3592</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3592)

职业分组（`profession_group`）内容定义构建器，通过 `ccb.content.ProfessionGroup(options)` 创建，或用 `ccb.content.edit_profession_group(id)` 编辑已暂存分组。用于将多个角色开局职业（`Profession`）归入同一逻辑集合，方便剧本或创角界面按组引用与组织职业列表。构建完成后需通过 `ccb.content.add`、`replace`、`edit` 或 `upsert` 提交到内容事务。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (1):**

<!-- ccb-lua-function:ProfessionGroupDefinition.profession -->
#### `ProfessionGroupDefinition:profession(profession_id)` {#professiongroupdefinition-profession}

将一个角色职业加入当前职业分组。每个职业 ID 在同一分组内只应添加一次。

- **参数**
    - `profession_id`（<code>string</code>）— 已定义或同事务内注册的非空原生职业（`profession_id`）字符串。
- **返回值**
    - 返回当前 `ProfessionGroupDefinition` 构建器对象本身，便于继续链式配置。

### 专长构建器 · `ProficiencyDefinition` {#proficiencydefinition}

<!-- ccb-lua-class:ProficiencyDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6444</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6444)

专长（`proficiency`）内容定义构建器，通过 `ccb.content.Proficiency(options)` 创建，或用 `ccb.content.edit_proficiency(id)` 编辑已暂存专长。用于定义制作工艺、射箭、近战武器技巧或运动骑行等角色专长，包括所属专长分类、习得所需回合数、未掌握时的耗时倍率与技能惩罚、弱点修正、前置专长及掌握后的属性加成。构建完成后需通过 `ccb.content.add`、`replace`、`edit` 或 `upsert` 提交，前置专长不能指向自身 ID。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (2):**

<!-- ccb-lua-function:ProficiencyDefinition.bonus -->
#### `ProficiencyDefinition:bonus(category, attribute, value)` {#proficiencydefinition-bonus}

为该专长添加一条掌握后生效的分类属性或耐力加成。角色习得此专长后，对应子系统在查询该 `category` 与 `attribute` 时会累加此处配置的加成值。

- **参数**
    - `category`（<code>string</code>）— 非空的原生加成类别字符串，需与引擎子系统查询的键名一致（例如 `"archery"` 用于降低弓箭拉开所需力量，`"melee_attack"` 用于调整对应武器分类近战挥击的耐力消耗，`"athlete"` 用于提升人力载具踩踏时的等效力量）。
    - `attribute`（<code>&#x27;strength&#x27;|&#x27;dexterity&#x27;|&#x27;intelligence&#x27;|&#x27;perception&#x27;|&#x27;stamina&#x27;</code>）— 受影响的属性枚举字符串：`'strength'`（力量）、`'dexterity'`（敏捷）、`'intelligence'`（智力）、`'perception'`（感知）或 `'stamina'`（耐力）。
    - `value`（<code>number</code>）— 有限浮点加成数值（例如在 `"archery"` 力量加成中直接抵扣拉弓所需的最低力量要求，在 `"athlete"` 中累加人力载具踩踏的等效力量）。
- **返回值**
    - 返回当前 `ProficiencyDefinition` 构建器对象本身，便于继续链式配置。

<!-- ccb-lua-function:ProficiencyDefinition.requires -->
#### `ProficiencyDefinition:requires(proficiency_id)` {#proficiencydefinition-requires}

为当前专长添加一项必须先行掌握的前置专长。可多次添加多项前置条件；传入空字符串或将专长自身 ID 设为前置都会直接抛出异常。

- **参数**
    - `proficiency_id`（<code>string</code>）— 另一项已定义或同事务内注册的专长（`proficiency_id`）字符串（不能等于当前专长自身的 `id`）。
- **返回值**
    - 返回当前 `ProficiencyDefinition` 构建器对象本身，便于继续链式配置。

### 配方分类构建器 · `RecipeCategoryDefinition` {#recipecategorydefinition}

<!-- ccb-lua-class:RecipeCategoryDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6413</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6413)

制作主分类（`crafting_category`）内容定义构建器，通过 `ccb.content.RecipeCategory(options)` 创建，或用 `ccb.content.edit_recipe_category(id)` 编辑已暂存分类。用于定义制作菜单顶层的 `CC_*` 分类页签（包括隐藏分类、练习分类、营地建筑分类或通配分类属性）及其下属的 `CSC_*` 子分类页签顺序。构建完成后需通过 `ccb.content.add`、`replace`、`edit` 或 `upsert` 提交。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (1):**

<!-- ccb-lua-function:RecipeCategoryDefinition.subcategory -->
#### `RecipeCategoryDefinition:subcategory(id)` {#recipecategorydefinition-subcategory}

按显示顺序向该制作主分类追加一个下属子分类页签（如先添加汇总全部的 `"CSC_ALL"`，再依次添加各细分页签）。

- **参数**
    - `id`（<code>string</code>）— 非空子分类 ID 字符串：可填 `"CSC_ALL"`（显示该主分类下全部配方的总览子页签），或与当前 `CC_*` 主分类前缀匹配的 `CSC_*` 子分类 ID。
- **返回值**
    - 返回当前 `RecipeCategoryDefinition` 构建器对象本身，便于继续链式配置。

### 配方分组构建器 · `RecipeGroupDefinition` {#recipegroupdefinition}

<!-- ccb-lua-class:RecipeGroupDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2161</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2161)

配方组（`recipe_group`）内容定义构建器，通过 `ccb.content.RecipeGroup(options)` 创建，或用 `ccb.content.edit_recipe_group(id)` 编辑已暂存配方组。常用于派系营地升级、基地扩建或特定地点制造菜单，用于将配方与面向玩家的行动描述绑定，并可按大地图地形及局部地图生成（mapgen）参数过滤可用条目。配置地形与地图生成参数时须严格按顺序链式操作：先用 `:recipe(...)` 登记配方，再用 `:terrain(...)` 绑定大地图地形，最后才能用 `:terrain_parameter(...)` 为刚添加的地形附加参数过滤。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (3):**

<!-- ccb-lua-function:RecipeGroupDefinition.recipe -->
#### `RecipeGroupDefinition:recipe(recipe_id, description)` {#recipegroupdefinition-recipe}

向当前配方组追加一条配方及面向玩家展示的操作说明（如派系营地建造菜单中的项目名称）。必须在为该配方配置 `:terrain(...)` 之前先行添加。

- **参数**
    - `recipe_id`（<code>string</code>）— 非空的制作配方 ID 字符串。
    - `description`（<code>string|LocalizedText</code>）— 面向玩家显示的非空单数行动描述文本，或单数 `LocalizedText`（传入带复数形式的文本会被拒绝）。
- **返回值**
    - 返回当前 `RecipeGroupDefinition` 构建器对象本身，便于继续链式配置。

<!-- ccb-lua-function:RecipeGroupDefinition.terrain -->
#### `RecipeGroupDefinition:terrain(recipe_id, overmap_terrain, match_type)` {#recipegroupdefinition-terrain}

为当前配方组中先前已添加的某条 `recipe_id` 附加一条允许施工/使用的大地图地形匹配规则。若组内先前多次添加了同名 `recipe_id`，该地形规则会挂载到最近添加的那一条配方记录上；若 `recipe_id` 尚未添加到本组则会抛出异常。

- **参数**
    - `recipe_id`（<code>string</code>）— 先前已通过 `:recipe(...)` 加入本配方组的配方 ID。
    - `overmap_terrain`（<code>string</code>）— 用于匹配的大地图地形 ID 模式字符串，或填 `"ANY"` 表示不限大地图地形。
    - `match_type`（<code>&#x27;EXACT&#x27;|&#x27;TYPE&#x27;|&#x27;SUBTYPE&#x27;|&#x27;PREFIX&#x27;|&#x27;CONTAINS&#x27;</code>）— 大地图地形 ID 匹配方式枚举：`'EXACT'`（精确匹配）、`'TYPE'`（匹配基础地形类型）、`'SUBTYPE'`（子类型匹配）、`'PREFIX'`（前缀匹配）或 `'CONTAINS'`（子串包含匹配）。
- **返回值**
    - 返回当前 `RecipeGroupDefinition` 构建器对象本身，便于继续链式配置。

<!-- ccb-lua-function:RecipeGroupDefinition.terrain_parameter -->
#### `RecipeGroupDefinition:terrain_parameter(recipe_id, parameter, values)` {#recipegroupdefinition-terrain_parameter}

为指定配方最近一次通过 `:terrain(...)` 添加的大地图地形规则附加局部地图生成（mapgen）参数白名单约束。只有当目标大地图格的指定 mapgen 参数值落在 `values` 列表中时，该配方条目才会在该地形上生效；若该配方尚未添加任何 `:terrain(...)` 规则则会直接报错。

- **参数**
    - `recipe_id`（<code>string</code>）— 本配方组中已添加且已挂载过 `:terrain(...)` 规则的配方 ID。
    - `parameter`（<code>string</code>）— 要检查的非空 mapgen 参数名称字符串。
    - `values`（<code>string[]</code>）— 允许匹配的 mapgen 参数取值列表，必须是包含 `1` 至 `128` 个非空字符串的稠密数组。
- **返回值**
    - 返回当前 `RecipeGroupDefinition` 构建器对象本身，便于继续链式配置。

### 区域设置城市构建器 · `RegionSettingsCityDefinition` {#regionsettingscitydefinition}

<!-- ccb-lua-class:RegionSettingsCityDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:5968</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5968)

区域城市生成配置（`region_settings_city`）内容定义构建器，通过 `ccb.content.RegionSettingsCity(options)` 创建（支持 `extends` 继承已有城市配置），或用 `ccb.content.edit_region_settings_city(id)` 编辑已暂存配置。用于控制区域内城市的基准规模、城市间距、巨型都市模式、城市命名片段、商业区与公园距市中心的正态分布半径，以及住宅、商店与公园三大建筑池中各 `OvermapSpecial` 的抽取权重。注意 `:houses(table)` / `:shops(table)` / `:parks(table)` 会清空并整体替换继承来的对应建筑池，而单条添加方法 `:house` / `:add_house` 等则会在保留继承池的基础上增量新增或改写单个特殊地点的权重。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (17):**

<!-- ccb-lua-function:RegionSettingsCityDefinition.add_house -->
#### `RegionSettingsCityDefinition:add_house(special_id, weight)` {#regionsettingscitydefinition-add_house}

在城市住宅建筑池中增量新增或更新单个住宅 `OvermapSpecial` 的抽取权重（与 `:house(...)` 行为完全一致）。当通过 `extends` 继承父城市配置且未使用 `:houses(table)` 整体覆盖时，会在保留父级住宅池的基础上新增或重设该建筑权重。

- **参数**
    - `special_id`（<code>string</code>）— 作为城市住宅生成的非空大地图特殊地点（`overmap_special_id`）字符串。
    - `weight`（<code>integer</code>）— 严格大于 `0` 的正整数抽取权重。
- **返回值**
    - 返回当前 `RegionSettingsCityDefinition` 构建器对象本身，便于继续链式配置。

<!-- ccb-lua-function:RegionSettingsCityDefinition.add_park -->
#### `RegionSettingsCityDefinition:add_park(special_id, weight)` {#regionsettingscitydefinition-add_park}

在城市公园建筑池中增量新增或更新单个公园 `OvermapSpecial` 的抽取权重（与 `:park(...)` 行为完全一致）。当继承父城市配置且未通过 `:parks(table)` 整体替换时，保留父级公园池并插入或覆写该条目权重。

- **参数**
    - `special_id`（<code>string</code>）— 作为城市公园/绿地生成的非空大地图特殊地点（`overmap_special_id`）字符串。
    - `weight`（<code>integer</code>）— 严格大于 `0` 的正整数抽取权重。
- **返回值**
    - 返回当前 `RegionSettingsCityDefinition` 构建器对象本身，便于继续链式配置。

<!-- ccb-lua-function:RegionSettingsCityDefinition.add_shop -->
#### `RegionSettingsCityDefinition:add_shop(special_id, weight)` {#regionsettingscitydefinition-add_shop}

在城市商店建筑池中增量新增或更新单个商业 `OvermapSpecial` 的抽取权重（与 `:shop(...)` 行为完全一致）。当继承父城市配置且未通过 `:shops(table)` 整体替换时，保留父级商店池并插入或覆写该条目权重。

- **参数**
    - `special_id`（<code>string</code>）— 作为城市商店/商业设施生成的非空大地图特殊地点（`overmap_special_id`）字符串。
    - `weight`（<code>integer</code>）— 严格大于 `0` 的正整数抽取权重。
- **返回值**
    - 返回当前 `RegionSettingsCityDefinition` 构建器对象本身，便于继续链式配置。

<!-- ccb-lua-function:RegionSettingsCityDefinition.city_size -->
#### `RegionSettingsCityDefinition:city_size(value)` {#regionsettingscitydefinition-city_size}

设置该区域城市生成配置的基准城市规模上限（未设置 `extends` 父配置时为必填项，原生默认值为 `8`）。

- **参数**
    - `value`（<code>integer</code>）— 介于 `0` 到 `16` 之间（含边界）的整数城市规模值（`0` 表示无城市，越接近 `16` 城市版图越大）。
- **返回值**
    - 返回当前 `RegionSettingsCityDefinition` 构建器对象本身，便于继续链式配置。

<!-- ccb-lua-function:RegionSettingsCityDefinition.city_spacing -->
#### `RegionSettingsCityDefinition:city_spacing(value)` {#regionsettingscitydefinition-city_spacing}

设置该区域内相邻城市之间的基准间距等级（原生默认值为 `4`）。数值越大，大地图上城市与城市之间的荒野间隔越远。

- **参数**
    - `value`（<code>integer</code>）— 介于 `0` 到 `8` 之间（含边界）的整数城市间距值。
- **返回值**
    - 返回当前 `RegionSettingsCityDefinition` 构建器对象本身，便于继续链式配置。

<!-- ccb-lua-function:RegionSettingsCityDefinition.house -->
#### `RegionSettingsCityDefinition:house(special_id, weight)` {#regionsettingscitydefinition-house}

向城市住宅建筑池新增或更新一个住宅特殊地点及其正整数权重（`:add_house(...)` 的同义方法）。若先前未用 `:houses(table)` 标记整体替换，继承父配置时会增量合并到父级住宅池中；若同一 `special_id` 已存在则更新其权重。

- **参数**
    - `special_id`（<code>string</code>）— 作为住宅生成的非空大地图特殊地点（`overmap_special_id`）字符串。
    - `weight`（<code>integer</code>）— 严格大于 `0` 的正整数抽取权重。
- **返回值**
    - 返回当前 `RegionSettingsCityDefinition` 构建器对象本身，便于继续链式配置。

<!-- ccb-lua-function:RegionSettingsCityDefinition.houses -->
#### `RegionSettingsCityDefinition:houses(table)` {#regionsettingscitydefinition-houses}

清空当前构建器及继承自父配置的全部住宅列表，并用传入的加权条目表整体替换城市住宅建筑池。

- **参数**
    - `table`（<code>PlatformWeightedEntry[]</code>）— `PlatformWeightedEntry[]` 加权条目表，用于完整定义住宅 `OvermapSpecial` ID 与正整数抽取权重的集合。
- **返回值**
    - 返回当前 `RegionSettingsCityDefinition` 构建器对象本身，便于继续链式配置。

<!-- ccb-lua-function:RegionSettingsCityDefinition.is_megacity -->
#### `RegionSettingsCityDefinition:is_megacity(value)` {#regionsettingscitydefinition-is_megacity}

开启或关闭巨型都市（Megacity）连片城市生成模式。

- **参数**
    - `value`（<code>boolean</code>）— 布尔值：`true` 启用巨型都市布局，`false` 使用常规离散城镇布局。
- **返回值**
    - 返回当前 `RegionSettingsCityDefinition` 构建器对象本身，便于继续链式配置。

<!-- ccb-lua-function:RegionSettingsCityDefinition.name_snippet -->
#### `RegionSettingsCityDefinition:name_snippet(value)` {#regionsettingscitydefinition-name_snippet}

设置生成城市随机名称时展开的文本片段标签（原生默认值为 `"<city_name>"`）。

- **参数**
    - `value`（<code>string</code>）— 供文本片段系统展开的城市命名标签字符串（如 `"<city_name>"`）。
- **返回值**
    - 返回当前 `RegionSettingsCityDefinition` 构建器对象本身，便于继续链式配置。

<!-- ccb-lua-function:RegionSettingsCityDefinition.park -->
#### `RegionSettingsCityDefinition:park(special_id, weight)` {#regionsettingscitydefinition-park}

向城市公园建筑池新增或更新一个公园特殊地点及其正整数权重（`:add_park(...)` 的同义方法）。若未使用 `:parks(table)` 标记整体替换，继承父配置时会保留父级公园池并增量新增或重设该条目权重。

- **参数**
    - `special_id`（<code>string</code>）— 作为公园或公共设施生成的非空大地图特殊地点（`overmap_special_id`）字符串。
    - `weight`（<code>integer</code>）— 严格大于 `0` 的正整数抽取权重。
- **返回值**
    - 返回当前 `RegionSettingsCityDefinition` 构建器对象本身，便于继续链式配置。

<!-- ccb-lua-function:RegionSettingsCityDefinition.park_radius -->
#### `RegionSettingsCityDefinition:park_radius(value)` {#regionsettingscitydefinition-park_radius}

设置城市公园区距离市中心的基准分布半径百分比（原生默认等于 `shop_radius`，即 `30`）。城市地块生成时会结合 `park_radius` 与 `park_sigma` 做正态分布掷骰，决定是否在当地块放置公园池建筑。

- **参数**
    - `value`（<code>integer</code>）— 非负原生整数（`>= 0`），表示从市中心向外计算的公园核心半径比例。
- **返回值**
    - 返回当前 `RegionSettingsCityDefinition` 构建器对象本身，便于继续链式配置。

<!-- ccb-lua-function:RegionSettingsCityDefinition.park_sigma -->
#### `RegionSettingsCityDefinition:park_sigma(value)` {#regionsettingscitydefinition-park_sigma}

设置城市公园向外扩散的正态分布标准差（原生默认值为 `70`）。标准差越大，公园越容易散布到市区外围的住宅街区之中。

- **参数**
    - `value`（<code>integer</code>）— 非负原生整数（`>= 0`），控制公园分布范围的离散程度。
- **返回值**
    - 返回当前 `RegionSettingsCityDefinition` 构建器对象本身，便于继续链式配置。

<!-- ccb-lua-function:RegionSettingsCityDefinition.parks -->
#### `RegionSettingsCityDefinition:parks(table)` {#regionsettingscitydefinition-parks}

清空当前构建器及继承自父配置的全部公园列表，并用传入的加权条目表整体替换城市公园建筑池。

- **参数**
    - `table`（<code>PlatformWeightedEntry[]</code>）— `PlatformWeightedEntry[]` 加权条目表，用于完整定义公园 `OvermapSpecial` ID 与正整数抽取权重的集合。
- **返回值**
    - 返回当前 `RegionSettingsCityDefinition` 构建器对象本身，便于继续链式配置。

<!-- ccb-lua-function:RegionSettingsCityDefinition.shop -->
#### `RegionSettingsCityDefinition:shop(special_id, weight)` {#regionsettingscitydefinition-shop}

向城市商业建筑池新增或更新一个商店特殊地点及其正整数权重（`:add_shop(...)` 的同义方法）。若未使用 `:shops(table)` 标记整体替换，继承父配置时会保留父级商店池并增量新增或重设该条目权重。

- **参数**
    - `special_id`（<code>string</code>）— 作为商店生成的非空大地图特殊地点（`overmap_special_id`）字符串。
    - `weight`（<code>integer</code>）— 严格大于 `0` 的正整数抽取权重。
- **返回值**
    - 返回当前 `RegionSettingsCityDefinition` 构建器对象本身，便于继续链式配置。

<!-- ccb-lua-function:RegionSettingsCityDefinition.shop_radius -->
#### `RegionSettingsCityDefinition:shop_radius(value)` {#regionsettingscitydefinition-shop_radius}

设置城市中心商业区占城市半径的基准百分比（原生默认值为 `30`）。越靠近市中心越容易刷出商店，超出该半径比例的地块主要依靠 `shop_sigma` 正态分布向外零星渗透。

- **参数**
    - `value`（<code>integer</code>）— 非负原生整数（`>= 0`），表示商业核心区占城市总半径的基准比例。
- **返回值**
    - 返回当前 `RegionSettingsCityDefinition` 构建器对象本身，便于继续链式配置。

<!-- ccb-lua-function:RegionSettingsCityDefinition.shop_sigma -->
#### `RegionSettingsCityDefinition:shop_sigma(value)` {#regionsettingscitydefinition-shop_sigma}

设置城市商店向商业核心区以外扩散的正态分布标准差（原生默认值为 `20`）。设为 `0` 时商业区边界截然分明，数值越大商店越容易掺杂进外围住宅区。

- **参数**
    - `value`（<code>integer</code>）— 非负原生整数（`>= 0`），控制商业建筑向外扩散的标准差。
- **返回值**
    - 返回当前 `RegionSettingsCityDefinition` 构建器对象本身，便于继续链式配置。

<!-- ccb-lua-function:RegionSettingsCityDefinition.shops -->
#### `RegionSettingsCityDefinition:shops(table)` {#regionsettingscitydefinition-shops}

清空当前构建器及继承自父配置的全部商店列表，并用传入的加权条目表整体替换城市商业建筑池。

- **参数**
    - `table`（<code>PlatformWeightedEntry[]</code>）— `PlatformWeightedEntry[]` 加权条目表，用于完整定义商店 `OvermapSpecial` ID 与正整数抽取权重的集合。
- **返回值**
    - 返回当前 `RegionSettingsCityDefinition` 构建器对象本身，便于继续链式配置。

### 区域设置构建器 · `RegionSettingsDefinition` {#regionsettingsdefinition}

<!-- ccb-lua-class:RegionSettingsDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:5542</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5542)

区域世界生成总配置（`region_settings`）内容定义构建器，通过 `ccb.content.RegionSettings(options)` 创建（支持 `extends` 继承现有区域），或用 `ccb.content.edit_region_settings(id)` 编辑已暂存区域。它汇总了大地图与局部地图生成的全部空间规则：21 层默认大地图地形、默认地表植被权重、天气生成器、城市/森林/河流/湖泊/海洋/高速公路/峡谷子配置、各类道路与地下管网连接器、特殊地点特性黑白名单及四向城市化梯度。当通过 `extends` 继承父区域时，支持传入布尔值 `false` 关闭父区域已启用的森林、步道、河流、湖泊、海洋、高速公路或峡谷子系统。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (31):**

<!-- ccb-lua-function:RegionSettingsDefinition.cities -->
#### `RegionSettingsDefinition:cities(value)` {#regionsettingsdefinition-cities}

指定本区域采用的城市生成子配置（`RegionSettingsCity`）ID。若该区域未通过 `extends` 继承父区域配置，则此项为必填字段。

- **参数**
    - `value`（<code>string</code>）— 已定义或同事务内注册的区域城市配置（`region_settings_city_id`）字符串。
- **返回值**
    - 返回当前 `RegionSettingsDefinition` 构建器对象本身，便于继续链式配置。

<!-- ccb-lua-function:RegionSettingsDefinition.default_groundcover -->
#### `RegionSettingsDefinition:default_groundcover(values)` {#regionsettingsdefinition-default_groundcover}

清空并整体替换该区域局部地图生成时的默认地表覆盖地形加权列表（例如草地与泥土的比例）。会覆盖任何从 `extends` 父区域继承来的默认地表配置。

- **参数**
    - `values`（<code>PlatformWeightedEntry[]</code>）— `PlatformWeightedEntry[]` 加权地形表，每项由有效的局部地形 ID（`ter_str_id`）和正整数权重组成。
- **返回值**
    - 返回当前 `RegionSettingsDefinition` 构建器对象本身，便于继续链式配置。

<!-- ccb-lua-function:RegionSettingsDefinition.default_oter -->
#### `RegionSettingsDefinition:default_oter(values)` {#regionsettingsdefinition-default_oter}

设置本区域在全部 21 个 Z 轴高度层（从最高空 `+10` 层到最深地下 `-10` 层）上的默认基底大地图地形。大地图初始化时会先用这 21 个地形铺满各高度层，再在其上生成河流、森林、城市和特殊地点。

- **参数**
    - `values`（<code>string[]</code>）— 长度严格等于 `21`（`OVERMAP_LAYERS`）的大地图地形 ID（`oter_str_id`）稠密字符串数组，严格按最高 Z 层到最低 Z 层顺序排列（如开阔天空、旷野、地下岩石等）。
- **返回值**
    - 返回当前 `RegionSettingsDefinition` 构建器对象本身，便于继续链式配置。

<!-- ccb-lua-function:RegionSettingsDefinition.feature_blacklisted -->
#### `RegionSettingsDefinition:feature_blacklisted(flag)` {#regionsettingsdefinition-feature_blacklisted}

向该区域的大地图特性黑名单追加一个标志，禁止带有该标志的大地图特殊地点或地形在本区域生成。若构造选项未设置整体替换黑名单，继承父区域时会在父级黑名单基础上增量追加。

- **参数**
    - `flag`（<code>string</code>）— 非空的大地图特性标志字符串；在同一构建器内重复添加已在本次黑名单中的标志会导致校验报错。
- **返回值**
    - 返回当前 `RegionSettingsDefinition` 构建器对象本身，便于继续链式配置。

<!-- ccb-lua-function:RegionSettingsDefinition.feature_whitelisted -->
#### `RegionSettingsDefinition:feature_whitelisted(flag)` {#regionsettingsdefinition-feature_whitelisted}

向该区域的大地图特性白名单追加一个标志，用于限定仅允许匹配白名单标志的特性内容在本区域生成。若构造选项未设置整体替换白名单，继承父区域时会在父级白名单基础上增量追加。

- **参数**
    - `flag`（<code>string</code>）— 非空的大地图特性标志字符串；在同一构建器内重复添加已在本次白名单中的标志会导致校验报错。
- **返回值**
    - 返回当前 `RegionSettingsDefinition` 构建器对象本身，便于继续链式配置。

<!-- ccb-lua-function:RegionSettingsDefinition.forest_composition -->
#### `RegionSettingsDefinition:forest_composition(value)` {#regionsettingsdefinition-forest_composition}

指定本区域用于填充森林与沼泽局部地图生态群落的 `RegionSettingsForestMapgen` 配置 ID。

- **参数**
    - `value`（<code>string</code>）— 已定义或同事务内注册的区域森林地图生成配置（`region_settings_forest_mapgen_id`）字符串。
- **返回值**
    - 返回当前 `RegionSettingsDefinition` 构建器对象本身，便于继续链式配置。

<!-- ccb-lua-function:RegionSettingsDefinition.forest_trails -->
#### `RegionSettingsDefinition:forest_trails(value)` {#regionsettingsdefinition-forest_trails}

绑定本区域的森林步道生成配置（`RegionSettingsForestTrail`），或显式禁用森林步道生成。

- **参数**
    - `value`（<code>string|false</code>）— 区域森林步道配置（`region_settings_forest_trail_id`）字符串；传入 `false`（或空字符串）可关闭森林步道并清除从 `extends` 继承来的设置。
- **返回值**
    - 返回当前 `RegionSettingsDefinition` 构建器对象本身，便于继续链式配置。

<!-- ccb-lua-function:RegionSettingsDefinition.forests -->
#### `RegionSettingsDefinition:forests(value)` {#regionsettingsdefinition-forests}

绑定本区域的大地图森林与沼泽噪声分布配置（`RegionSettingsForest`），或显式禁用大地图森林生成。

- **参数**
    - `value`（<code>string|false</code>）— 区域森林分布配置（`region_settings_forest_id`）字符串；传入 `false` 可禁用森林生成并清除从 `extends` 继承来的设置。
- **返回值**
    - 返回当前 `RegionSettingsDefinition` 构建器对象本身，便于继续链式配置。

<!-- ccb-lua-function:RegionSettingsDefinition.groundcover -->
#### `RegionSettingsDefinition:groundcover(terrain_id, weight)` {#regionsettingsdefinition-groundcover}

向当前构建器的默认地表覆盖列表添加或更新单个局部地形的权重。注意首次使用此方法会将构建器的地表覆盖标记为已显式覆写，应用时会替换而非合并父区域继承来的地表列表。

- **参数**
    - `terrain_id`（<code>string</code>）— 已定义或同事务内注册的非空局部地形（`ter_str_id`）字符串，如 `"t_grass"` 或 `"t_dirt"`。
    - `weight`（<code>integer</code>）— 严格大于 `0` 的正整数抽取权重。
- **返回值**
    - 返回当前 `RegionSettingsDefinition` 构建器对象本身，便于继续链式配置。

<!-- ccb-lua-function:RegionSettingsDefinition.highways -->
#### `RegionSettingsDefinition:highways(value)` {#regionsettingsdefinition-highways}

绑定本区域的州际高速公路网生成配置（`RegionSettingsHighway`），或显式禁用高速公路生成。

- **参数**
    - `value`（<code>string|false</code>）— 区域高速公路配置（`region_settings_highway_id`）字符串；传入 `false` 可禁用高速公路并清除从 `extends` 继承来的设置。
- **返回值**
    - 返回当前 `RegionSettingsDefinition` 构建器对象本身，便于继续链式配置。

<!-- ccb-lua-function:RegionSettingsDefinition.inter_city_road_connection -->
#### `RegionSettingsDefinition:inter_city_road_connection(value)` {#regionsettingsdefinition-inter_city_road_connection}

设置连接不同城市之间城际公路网所使用的大地图连接器（`OvermapConnection`）ID。

- **参数**
    - `value`（<code>string</code>）— 已定义或同事务内注册的大地图连接（`overmap_connection_id`）字符串。
- **返回值**
    - 返回当前 `RegionSettingsDefinition` 构建器对象本身，便于继续链式配置。

<!-- ccb-lua-function:RegionSettingsDefinition.intra_city_road_connection -->
#### `RegionSettingsDefinition:intra_city_road_connection(value)` {#regionsettingsdefinition-intra_city_road_connection}

设置铺设城市内部街道网格所使用的大地图连接器（`OvermapConnection`）ID。

- **参数**
    - `value`（<code>string</code>）— 已定义或同事务内注册的大地图连接（`overmap_connection_id`）字符串。
- **返回值**
    - 返回当前 `RegionSettingsDefinition` 构建器对象本身，便于继续链式配置。

<!-- ccb-lua-function:RegionSettingsDefinition.lakes -->
#### `RegionSettingsDefinition:lakes(value)` {#regionsettingsdefinition-lakes}

绑定本区域的大地图湖泊生成配置（`RegionSettingsLake`），或显式禁用湖泊生成。

- **参数**
    - `value`（<code>string|false</code>）— 区域湖泊配置（`region_settings_lake_id`）字符串；传入 `false` 可禁用湖泊并清除从 `extends` 继承来的设置。
- **返回值**
    - 返回当前 `RegionSettingsDefinition` 构建器对象本身，便于继续链式配置。

<!-- ccb-lua-function:RegionSettingsDefinition.map_extras -->
#### `RegionSettingsDefinition:map_extras(value)` {#regionsettingsdefinition-map_extras}

指定本区域启用的地图附加事件分组配置（`RegionSettingsMapExtras`）ID。

- **参数**
    - `value`（<code>string</code>）— 已定义或同事务内注册的区域地图附加配置（`region_settings_map_extras_id`）字符串。
- **返回值**
    - 返回当前 `RegionSettingsDefinition` 构建器对象本身，便于继续链式配置。

<!-- ccb-lua-function:RegionSettingsDefinition.max_urbanity -->
#### `RegionSettingsDefinition:max_urbanity(value)` {#regionsettingsdefinition-max_urbanity}

设置随大地图坐标向外延伸时城市化程度（Urbanity）增长的上限封顶值（原生默认值为 `8`）。

- **参数**
    - `value`（<code>number</code>）— 原生单精度浮点范围内的有限数值，用于限制 `urbanity_increase` 累加后的最大城市化修正。
- **返回值**
    - 返回当前 `RegionSettingsDefinition` 构建器对象本身，便于继续链式配置。

<!-- ccb-lua-function:RegionSettingsDefinition.neighbor_connections -->
#### `RegionSettingsDefinition:neighbor_connections(value)` {#regionsettingsdefinition-neighbor_connections}

设置生成新大地图时是否与相邻已生成大地图的边缘道路、河流、铁路等线性设施无缝衔接（原生默认为 `true`）。

- **参数**
    - `value`（<code>boolean</code>）— 布尔值：`true` 延续邻接大地图的边缘连接点，`false` 让每张大地图独立生成而不与邻图接驳。
- **返回值**
    - 返回当前 `RegionSettingsDefinition` 构建器对象本身，便于继续链式配置。

<!-- ccb-lua-function:RegionSettingsDefinition.ocean -->
#### `RegionSettingsDefinition:ocean(value)` {#regionsettingsdefinition-ocean}

绑定本区域的大地图海洋与海岸线生成配置（`RegionSettingsOcean`），或显式禁用海洋生成。

- **参数**
    - `value`（<code>string|false</code>）— 区域海洋配置（`region_settings_ocean_id`）字符串；传入 `false` 可禁用海洋并清除从 `extends` 继承来的设置。
- **返回值**
    - 返回当前 `RegionSettingsDefinition` 构建器对象本身，便于继续链式配置。

<!-- ccb-lua-function:RegionSettingsDefinition.place_railroads -->
#### `RegionSettingsDefinition:place_railroads(value)` {#regionsettingsdefinition-place_railroads}

开启或关闭本区域的大地图铁路线铺设（原生默认为 `false`）。注意当开启为 `true` 时，区域的 `rail_connection` 必须指向一个有效的 `OvermapConnection` 定义。

- **参数**
    - `value`（<code>boolean</code>）— 布尔值：`true` 启用铁路线生成，`false` 不生成铁路网。
- **返回值**
    - 返回当前 `RegionSettingsDefinition` 构建器对象本身，便于继续链式配置。

<!-- ccb-lua-function:RegionSettingsDefinition.place_railroads_before_roads -->
#### `RegionSettingsDefinition:place_railroads_before_roads(value)` {#regionsettingsdefinition-place_railroads_before_roads}

控制同时启用公路与铁路时两者的铺设先后顺序（原生默认为 `false`，即先铺公路再铺铁路）。

- **参数**
    - `value`（<code>boolean</code>）— 布尔值：`true` 表示在铺设城际公路之前优先规划并铺设铁路，`false` 表示先铺设公路。
- **返回值**
    - 返回当前 `RegionSettingsDefinition` 构建器对象本身，便于继续链式配置。

<!-- ccb-lua-function:RegionSettingsDefinition.place_roads -->
#### `RegionSettingsDefinition:place_roads(value)` {#regionsettingsdefinition-place_roads}

开启或关闭本区域的大地图城际道路自动铺设（原生默认为 `true`）。

- **参数**
    - `value`（<code>boolean</code>）— 布尔值：`true` 自动连接各城市与道路接入点，`false` 跳过城际道路生成。
- **返回值**
    - 返回当前 `RegionSettingsDefinition` 构建器对象本身，便于继续链式配置。

<!-- ccb-lua-function:RegionSettingsDefinition.place_specials -->
#### `RegionSettingsDefinition:place_specials(value)` {#regionsettingsdefinition-place_specials}

开启或关闭本区域野外大地图特殊地点（`OvermapSpecial`）的随机投放（原生默认为 `true`）。

- **参数**
    - `value`（<code>boolean</code>）— 布尔值：`true` 正常生成各类野外特殊建筑与设施，`false` 跳过特殊地点投放。
- **返回值**
    - 返回当前 `RegionSettingsDefinition` 构建器对象本身，便于继续链式配置。

<!-- ccb-lua-function:RegionSettingsDefinition.place_swamps -->
#### `RegionSettingsDefinition:place_swamps(value)` {#regionsettingsdefinition-place_swamps}

开启或关闭本区域在水域周边及低洼森林中生成大地图沼泽地形（原生默认为 `true`）。

- **参数**
    - `value`（<code>boolean</code>）— 布尔值：`true` 允许生成沼泽湿地，`false` 禁用沼泽生成。
- **返回值**
    - 返回当前 `RegionSettingsDefinition` 构建器对象本身，便于继续链式配置。

<!-- ccb-lua-function:RegionSettingsDefinition.rail_connection -->
#### `RegionSettingsDefinition:rail_connection(value)` {#regionsettingsdefinition-rail_connection}

设置铺设大地图铁路路线所使用的大地图连接器（`OvermapConnection`）ID。

- **参数**
    - `value`（<code>string</code>）— 已定义或同事务内注册的大地图连接（`overmap_connection_id`）字符串。
- **返回值**
    - 返回当前 `RegionSettingsDefinition` 构建器对象本身，便于继续链式配置。

<!-- ccb-lua-function:RegionSettingsDefinition.ravines -->
#### `RegionSettingsDefinition:ravines(value)` {#regionsettingsdefinition-ravines}

绑定本区域的大地图峡谷/裂谷生成配置（`RegionSettingsRavine`），或显式禁用峡谷生成。

- **参数**
    - `value`（<code>string|false</code>）— 区域峡谷配置（`region_settings_ravine_id`）字符串；传入 `false` 可禁用峡谷并清除从 `extends` 继承来的设置。
- **返回值**
    - 返回当前 `RegionSettingsDefinition` 构建器对象本身，便于继续链式配置。

<!-- ccb-lua-function:RegionSettingsDefinition.rivers -->
#### `RegionSettingsDefinition:rivers(value)` {#regionsettingsdefinition-rivers}

绑定本区域的大地图河流生成配置（`RegionSettingsRiver`），或显式禁用河流生成。

- **参数**
    - `value`（<code>string|false</code>）— 区域河流配置（`region_settings_river_id`）字符串；传入 `false` 可禁用河流并清除从 `extends` 继承来的设置。
- **返回值**
    - 返回当前 `RegionSettingsDefinition` 构建器对象本身，便于继续链式配置。

<!-- ccb-lua-function:RegionSettingsDefinition.sewer_connection -->
#### `RegionSettingsDefinition:sewer_connection(value)` {#regionsettingsdefinition-sewer_connection}

设置铺设城市地下排污管网所使用的大地图连接器（`OvermapConnection`）ID。

- **参数**
    - `value`（<code>string</code>）— 已定义或同事务内注册的大地图连接（`overmap_connection_id`）字符串。
- **返回值**
    - 返回当前 `RegionSettingsDefinition` 构建器对象本身，便于继续链式配置。

<!-- ccb-lua-function:RegionSettingsDefinition.subway_connection -->
#### `RegionSettingsDefinition:subway_connection(value)` {#regionsettingsdefinition-subway_connection}

设置连接地下地铁站之间的地铁隧道网络所使用的大地图连接器（`OvermapConnection`）ID。

- **参数**
    - `value`（<code>string</code>）— 已定义或同事务内注册的大地图连接（`overmap_connection_id`）字符串。
- **返回值**
    - 返回当前 `RegionSettingsDefinition` 构建器对象本身，便于继续链式配置。

<!-- ccb-lua-function:RegionSettingsDefinition.terrain_furniture -->
#### `RegionSettingsDefinition:terrain_furniture(value)` {#regionsettingsdefinition-terrain_furniture}

指定本区域用于解析区域伪地形与伪家具替换规则的 `RegionSettingsTerrainFurniture` 配置 ID。

- **参数**
    - `value`（<code>string</code>）— 已定义或同事务内注册的区域地形家具配置（`region_settings_terrain_furniture_id`）字符串。
- **返回值**
    - 返回当前 `RegionSettingsDefinition` 构建器对象本身，便于继续链式配置。

<!-- ccb-lua-function:RegionSettingsDefinition.trail_connection -->
#### `RegionSettingsDefinition:trail_connection(value)` {#regionsettingsdefinition-trail_connection}

设置铺设森林步道所使用的大地图连接器（`OvermapConnection`）ID。

- **参数**
    - `value`（<code>string</code>）— 已定义或同事务内注册的大地图连接（`overmap_connection_id`）字符串。
- **返回值**
    - 返回当前 `RegionSettingsDefinition` 构建器对象本身，便于继续链式配置。

<!-- ccb-lua-function:RegionSettingsDefinition.urbanity_increase -->
#### `RegionSettingsDefinition:urbanity_increase(values)` {#regionsettingsdefinition-urbanity_increase}

设置大地图从原点 `(0, 0)` 向北、东、南、西四个正方向延伸时的城市化程度（Urbanity）递增斜率。每向对应方向推进一张大地图，城市化修正值按 `距离 * 斜率 / 10.0` 递增或递减（受 `max_urbanity` 封顶），可用于塑造越往某个方向越繁华或越荒凉的区域地理梯度。

- **参数**
    - `values`（<code>number[]</code>）— 长度严格为 `4` 的有限浮点数稠密数组 `{ 北, 东, 南, 西 }`（均在原生 `float` 范围内；全为 `0` 时全图城市密度均匀）。
- **返回值**
    - 返回当前 `RegionSettingsDefinition` 构建器对象本身，便于继续链式配置。

<!-- ccb-lua-function:RegionSettingsDefinition.weather -->
#### `RegionSettingsDefinition:weather(value)` {#regionsettingsdefinition-weather}

指定控制本区域温度、湿度、气压、风速与天气概率的天气生成器（`WeatherGenerator`）ID。

- **参数**
    - `value`（<code>string</code>）— 已定义或同事务内注册的天气生成器（`weather_generator_id`）字符串。
- **返回值**
    - 返回当前 `RegionSettingsDefinition` 构建器对象本身，便于继续链式配置。

### 区域设置森林构建器 · `RegionSettingsForestDefinition` {#regionsettingsforestdefinition}

<!-- ccb-lua-class:RegionSettingsForestDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:5201</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5201)

区域森林与沼泽生成配置构建器，通过 `ccb.content.RegionSettingsForest(options)` 创建（或通过 `edit_region_settings_forest(id)` 编辑已暂存定义），完成后交由 `ccb.content.add`、`replace` 或 `upsert` 注册，并在 `RegionSettings` 的 `forests` 属性中引用。Mod 作者在定制大地图植被覆盖率、密林比例、沿河泛滥平原沼泽或内陆孤立沼泽以及随大地图方向递增的森林密度梯度时使用本构建器；所有噪声阈值与递增系数均须为有限浮点数。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (8):**

<!-- ccb-lua-function:RegionSettingsForestDefinition.forest_threshold_increase -->
#### `RegionSettingsForestDefinition:forest_threshold_increase(increase)` {#regionsettingsforestdefinition-forest_threshold_increase}

设置大地图随北、东、南、西四个方向远离世界原点 `(0, 0)` 时，每跨越一张大地图（OM）累加的森林密度增量系数（默认值为 `{ 0, 0, 0, 0 }`）。正值会使对应方向越远的大地图越容易生成森林与密林，最终累加偏移量会被限制在 `forest_threshold_limit - noise_threshold_forest` 以内。

- **参数**
    - `increase`（<code>number[]</code>）— 长度为 4 的 1 起始稠密浮点数数组 `{ 北, 东, 南, 西 }`（对应北、东、南、西四个大地图方向的每 OM 森林偏移增量，所有元素必须为有限数值）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:RegionSettingsForestDefinition.forest_threshold_limit -->
#### `RegionSettingsForestDefinition:forest_threshold_limit(limit)` {#regionsettingsforestdefinition-forest_threshold_limit}

设置方向性森林增长的最高阈值上限（底层对应 `max_forest`，默认值为 `0.395`）。引擎会将大地图的森林密度累加偏移截断在 `limit - noise_threshold_forest`，防止远端森林过度铺满整张大地图而导致城市无法生成（通常超过 `0.4` 后城市生成会明显受阻）。

- **参数**
    - `limit`（<code>number</code>）— 森林密度上限系数，必须为单精度浮点范围内的有限数值（默认 `0.395`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:RegionSettingsForestDefinition.noise_threshold_forest -->
#### `RegionSettingsForestDefinition:noise_threshold_forest(threshold)` {#regionsettingsforestdefinition-noise_threshold_forest}

设置将默认地表大地图地形（如旷野 `field`）转化为普通森林（`forest`）的噪声阈值（默认值为 `0.25`）。当某格叠加区域森林偏移后的森林噪声大于该阈值但未超过密林阈值时生成普通森林；数值越低，森林覆盖面积越大。

- **参数**
    - `threshold`（<code>number</code>）— 普通森林生成的噪声判定阈值，必须为有限浮点数（默认 `0.25`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:RegionSettingsForestDefinition.noise_threshold_forest_thick -->
#### `RegionSettingsForestDefinition:noise_threshold_forest_thick(threshold)` {#regionsettingsforestdefinition-noise_threshold_forest_thick}

设置将默认地表大地图地形转化为密林（`forest_thick`）的噪声阈值（默认值为 `0.3`）。通常应大于 `noise_threshold_forest`，使林区中心噪声更高的区域生成树木更密集的密林；若区域森林偏移本身已超过该阈值，则整张大地图的默认地表都会直接铺满密林。

- **参数**
    - `threshold`（<code>number</code>）— 密林生成的噪声判定阈值，必须为有限浮点数（默认 `0.3`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:RegionSettingsForestDefinition.noise_threshold_swamp_adjacent_water -->
#### `RegionSettingsForestDefinition:noise_threshold_swamp_adjacent_water(threshold)` {#regionsettingsforestdefinition-noise_threshold_swamp_adjacent_water}

设置河流泛滥平原缓冲区内的森林格转化为沼泽（`forest_water`）所需的噪声阈值（默认值为 `0.3`）。仅对已生成为森林且位于河流缓冲半径内、并通过泛滥计数随机检定的大地图格生效；数值越低，沿河湿地沼泽越密集。

- **参数**
    - `threshold`（<code>number</code>）— 临水泛滥平原内森林转化为沼泽的噪声阈值，必须为有限浮点数（默认 `0.3`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:RegionSettingsForestDefinition.noise_threshold_swamp_isolated -->
#### `RegionSettingsForestDefinition:noise_threshold_swamp_isolated(threshold)` {#regionsettingsforestdefinition-noise_threshold_swamp_isolated}

设置不依赖河流缓冲区、在任意森林格直接生成孤立内陆沼泽（`forest_water`）的噪声阈值（默认值为 `0.6`）。只要森林格的泛滥层噪声高于此阈值，即使远离河流也会转化为沼泽；调低该值会显著增加林间孤立沼泽的数量。

- **参数**
    - `threshold`（<code>number</code>）— 内陆孤立沼泽生成的噪声判定阈值，必须为有限浮点数（默认 `0.6`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:RegionSettingsForestDefinition.river_floodplain_buffer_distance_max -->
#### `RegionSettingsForestDefinition:river_floodplain_buffer_distance_max(distance)` {#regionsettingsforestdefinition-river_floodplain_buffer_distance_max}

设置计算河流泛滥平原时的最大随机缓冲半径（默认值为 `15`）。生成沿河沼泽时，引擎会围绕每个河流大地图格在 `[river_floodplain_buffer_distance_min, distance]` 区间随机抽取外扩半径来叠加泛滥权重。

- **参数**
    - `distance`（<code>integer</code>）— 河流泛滥平原的最大外扩距离，单位为大地图地形格（OMT），须在 32 位有符号整数范围内（默认 `15`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:RegionSettingsForestDefinition.river_floodplain_buffer_distance_min -->
#### `RegionSettingsForestDefinition:river_floodplain_buffer_distance_min(distance)` {#regionsettingsforestdefinition-river_floodplain_buffer_distance_min}

设置计算河流泛滥平原时的最小随机缓冲半径（默认值为 `3`）。与 `river_floodplain_buffer_distance_max` 搭配决定沿河沼泽可向两岸森林延伸的最近缓冲距离范围。

- **参数**
    - `distance`（<code>integer</code>）— 河流泛滥平原的最小外扩距离，单位为大地图地形格（OMT），须在 32 位有符号整数范围内（默认 `3`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

### 区域设置森林地图生成构建器 · `RegionSettingsForestMapgenDefinition` {#regionsettingsforestmapgendefinition}

<!-- ccb-lua-class:RegionSettingsForestMapgenDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:5273</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5273)

区域森林群落局部地图生成集合构建器，通过 `ccb.content.RegionSettingsForestMapgen(options)` 创建，并在 `RegionSettings` 的 `forest_composition` 属性中引用。Mod 作者可将多个 `ForestBiomeMapgen` 定义汇总进该集合，为本区域的普通森林、密林、沼泽等大地图地形指定局部地块（Mapgen）的树木、地表与杂物生成规则；集合内不允许出现空字符串或重复的群落 ID，最多容纳 1024 项。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (2):**

<!-- ccb-lua-function:RegionSettingsForestMapgenDefinition.biome -->
#### `RegionSettingsForestMapgenDefinition:biome(biome_id)` {#regionsettingsforestmapgendefinition-biome}

向当前区域森林局部地图生成配置中追加一个 `ForestBiomeMapgen` 群落定义 ID。传入空字符串或当前构建器中已存在的群落 ID 时会直接抛出运行时错误。

- **参数**
    - `biome_id`（<code>string</code>）— 非空且不重复的 `ForestBiomeMapgen` 定义 ID（需对应已注册或同事务内暂存的森林群落生成定义）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:RegionSettingsForestMapgenDefinition.biomes -->
#### `RegionSettingsForestMapgenDefinition:biomes(biomes)` {#regionsettingsforestmapgendefinition-biomes}

批量向当前区域森林局部地图生成配置中追加多个 `ForestBiomeMapgen` 群落定义 ID。注意：该方法是在现有列表末尾逐项去重追加而非清空重置；若数组内含空字符串、重复项或与已添加的 ID 冲突，均会抛出错误（总条目上限为 1024）。

- **参数**
    - `biomes`（<code>string[]</code>）— 由 `ForestBiomeMapgen` 定义 ID 组成的 1 起始稠密字符串数组（可为空表 `{}`，最多 1024 项，元素不得为空或重复）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

### 区域设置森林小径构建器 · `RegionSettingsForestTrailDefinition` {#regionsettingsforesttraildefinition}

<!-- ccb-lua-class:RegionSettingsForestTrailDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:5331</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5331)

区域森林步道与步道入口生成配置构建器，通过 `ccb.content.RegionSettingsForestTrail(options)` 创建，并在 `RegionSettings` 的 `forest_trails` 属性中引用。当大地图上四连通的森林格数量达到最小规模时，引擎会按本定义配置的 `1/N` 概率在林间采样中心点、内部随机路点与四向边缘点来连通林间小径，并在靠近公路的步道尽头按权重放置步道入口（trailhead）大地图特殊地点。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (10):**

<!-- ccb-lua-function:RegionSettingsForestTrailDefinition.add_trailhead -->
#### `RegionSettingsForestTrailDefinition:add_trailhead(special_id, weight)` {#regionsettingsforesttraildefinition-add_trailhead}

向森林步道入口（trailhead）的加权候选池中添加或更新一个大地图特殊地点（与 `trailhead` 方法功能完全相同，互为别名）。若该 `special_id` 已在候选池中存在，则会用新的权重覆盖原有权重。

- **参数**
    - `special_id`（<code>string</code>）— 非空的大地图特殊地点 ID（`OvermapSpecial` ID，或有效的大地图地形类型 ID），用于放置在靠近公路的步道尽头。
    - `weight`（<code>integer</code>）— 正整数抽选权重（必须 `> 0`）；数值越大，生成步道入口时越容易抽中该地点。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:RegionSettingsForestTrailDefinition.border_point_chance -->
#### `RegionSettingsForestTrailDefinition:border_point_chance(value)` {#regionsettingsforesttraildefinition-border_point_chance}

设置连通森林的最北、最南、最西、最东四个边缘极值点各自被纳入步道锚点的 `1/N` 概率分母（默认值为 `2`，即每个方向各有 50% 概率）。被选中的森林边缘点会在林区边界形成步道尽头（`forest_trail_end_*`），从而有机会进一步生成连接外部公路的步道入口。

- **参数**
    - `value`（<code>integer</code>）— `one_in(value)` 随机检定的整数分母（默认 `2`；`1` 表示四个极值边界点 100% 全部连入步道，数值越大越少延伸到林区边缘）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:RegionSettingsForestTrailDefinition.chance -->
#### `RegionSettingsForestTrailDefinition:chance(value)` {#regionsettingsforesttraildefinition-chance}

设置每一片达到最小面积门槛的连通森林生成步道网络的 `1/N` 概率分母（默认值为 `1`，即 100% 生成）。调大该整数可降低大地图林区出现步道系统的频率。

- **参数**
    - `value`（<code>integer</code>）— `one_in(value)` 随机检定的整数分母（默认 `1`；数值越大，单片森林生成步道的概率 `1 / value` 越低）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:RegionSettingsForestTrailDefinition.minimum_forest_size -->
#### `RegionSettingsForestTrailDefinition:minimum_forest_size(value)` {#regionsettingsforesttraildefinition-minimum_forest_size}

设置触发森林步道生成所需的最小四连通森林面积（默认值为 `50`）。统计范围包含 `forest`、`forest_thick` 与 `forest_water` 三种大地图格；面积不足此数值的小树林不会生成步道。

- **参数**
    - `value`（<code>integer</code>）— 连通森林的最少大地图地形格（OMT）数量，32 位整数（默认 `50`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:RegionSettingsForestTrailDefinition.random_point_max -->
#### `RegionSettingsForestTrailDefinition:random_point_max(value)` {#regionsettingsforesttraildefinition-random_point_max}

设置单片连通森林内部随机抽取的步道途经点数量上限（默认值为 `50`）。即使森林面积极大，随机内部路点数也不会超过此上限，用于限制路径连通复杂度。

- **参数**
    - `value`（<code>integer</code>）— 单片森林内最多抽取的随机步道锚点数量，32 位整数（默认 `50`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:RegionSettingsForestTrailDefinition.random_point_min -->
#### `RegionSettingsForestTrailDefinition:random_point_min(value)` {#regionsettingsforesttraildefinition-random_point_min}

设置单片连通森林内部随机抽取的步道途经点基础下限（默认值为 `4`）。实际抽取上限按 `min(random_point_max, random_point_min + 森林总格数 / random_point_size_scalar)` 计算。

- **参数**
    - `value`（<code>integer</code>）— 单片森林内最少抽取的随机步道锚点基础数量，32 位整数（默认 `4`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:RegionSettingsForestTrailDefinition.random_point_size_scalar -->
#### `RegionSettingsForestTrailDefinition:random_point_size_scalar(value)` {#regionsettingsforesttraildefinition-random_point_size_scalar}

设置根据森林总面积换算额外随机步道路点时的面积除数系数（默认值为 `100`，即每增加 100 格森林多抽取 1 个内部路点）。正整数越小，大型森林内部的步道分支越密集（切勿设为 `0` 以免整数除零）。

- **参数**
    - `value`（<code>integer</code>）— 换算额外随机路点的森林格数除数（OMT/每路点），正整数（默认 `100`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:RegionSettingsForestTrailDefinition.trailhead -->
#### `RegionSettingsForestTrailDefinition:trailhead(special_id, weight)` {#regionsettingsforesttraildefinition-trailhead}

向森林步道入口（trailhead）的加权候选池中添加或更新一个大地图特殊地点（`add_trailhead` 为其同名功能别名）。若该 `special_id` 已在候选池中存在，则会直接覆盖其既有权重；候选池最多支持 1024 项。

- **参数**
    - `special_id`（<code>string</code>）— 非空的大地图特殊地点 ID（`OvermapSpecial` ID，或有效的大地图地形类型 ID）。
    - `weight`（<code>integer</code>）— 正整数抽选权重（必须 `> 0`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:RegionSettingsForestTrailDefinition.trailhead_chance -->
#### `RegionSettingsForestTrailDefinition:trailhead_chance(value)` {#regionsettingsforesttraildefinition-trailhead_chance}

设置在每个符合条件的森林步道尽头（`forest_trail_end_*`）尝试放置步道入口特殊地点的 `1/N` 概率分母（默认值为 `1`，即 100% 尝试）。注意：仅当区域启用城市（`city_size > 0`）且该尽头在 `trailhead_road_distance` 距离内存在公路时才会实际放置。

- **参数**
    - `value`（<code>integer</code>）— `one_in(value)` 随机检定的整数分母（默认 `1`；数值越大，生成步道入口的概率越低）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:RegionSettingsForestTrailDefinition.trailhead_road_distance -->
#### `RegionSettingsForestTrailDefinition:trailhead_road_distance(value)` {#regionsettingsforesttraildefinition-trailhead_road_distance}

设置森林步道尽头（`forest_trail_end_*`）生成步道入口时搜索邻近公路的最大距离（默认值为 `6`）。只有在此半径范围内存在名称含 `road` 的大地图道路格时，该步道尽头才有资格放置步道入口特殊地点。

- **参数**
    - `value`（<code>integer</code>）— 检索邻近公路的最大半径，单位为大地图地形格（OMT），32 位整数（默认 `6`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

### 区域设置公路构建器 · `RegionSettingsHighwayDefinition` {#regionsettingshighwaydefinition}

<!-- ccb-lua-class:RegionSettingsHighwayDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:5402</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5402)

区域高速公路网生成配置构建器，通过 `ccb.content.RegionSettingsHighway(options)` 创建，并在 `RegionSettings` 的 `highways` 属性中引用。用于定义跨大地图高速公路的路段宽度、直线保持概率、陆地与水域预留占位地形、平地/匝道/高架桥/立交斜切等大地图特殊地点，以及十字路口、丁字路口、弯道、道路连接口与出入口立交的加权候选池。提交事务校验前必须至少设置 `clockwise_slant_special` 与 `counterclockwise_slant_special` 两个斜切过渡特殊地点。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (22):**

<!-- ccb-lua-function:RegionSettingsHighwayDefinition.bend -->
#### `RegionSettingsHighwayDefinition:bend(special_id, weight)` {#regionsettingshighwaydefinition-bend}

向高速公路直角弯道（`bends`）的加权候选池中添加或更新一个大地图特殊地点。若 `special_id` 已存在则会替换其旧权重；候选池最多容纳 1024 项。

- **参数**
    - `special_id`（<code>string</code>）— 非空的弯道大地图特殊地点 ID（`OvermapSpecial` ID，或大地图地形类型 ID，如 `"Highway Bend"`）。
    - `weight`（<code>integer</code>）— 正整数抽选权重（必须 `> 0`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:RegionSettingsHighwayDefinition.clockwise_slant_special -->
#### `RegionSettingsHighwayDefinition:clockwise_slant_special(value)` {#regionsettingshighwaydefinition-clockwise_slant_special}

设置高速公路顺时针斜向偏移过渡所使用的大地图特殊地点 ID（必填项，校验时为空会报错）。引擎还会读取该特殊地点与逆时针斜切地点的最长边来计算斜切路段跨度。

- **参数**
    - `value`（<code>string</code>）— 非空的大地图特殊地点 ID（`OvermapSpecial` ID，例如 `"Highway Slant Minor Clockwise"`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:RegionSettingsHighwayDefinition.counterclockwise_slant_special -->
#### `RegionSettingsHighwayDefinition:counterclockwise_slant_special(value)` {#regionsettingshighwaydefinition-counterclockwise_slant_special}

设置高速公路逆时针斜向偏移过渡所使用的大地图特殊地点 ID（必填项，校验时为空会报错）。与 `clockwise_slant_special` 配合完成高速公路错位对齐时的斜切平移路段。

- **参数**
    - `value`（<code>string</code>）— 非空的大地图特殊地点 ID（`OvermapSpecial` ID，例如 `"Highway Slant Minor Counterclockwise"`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:RegionSettingsHighwayDefinition.fallback_bend_special -->
#### `RegionSettingsHighwayDefinition:fallback_bend_special(value)` {#regionsettingshighwaydefinition-fallback_bend_special}

设置当加权弯道池（`bends`）中随机抽出的弯道特殊地点无法在当前边界内放下时，作为兜底强制使用的弯道大地图特殊地点 ID。

- **参数**
    - `value`（<code>string</code>）— 兜底弯道的大地图特殊地点 ID（`OvermapSpecial` ID，例如 `"Highway Bend"`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:RegionSettingsHighwayDefinition.fallback_four_way_intersection_special -->
#### `RegionSettingsHighwayDefinition:fallback_four_way_intersection_special(value)` {#regionsettingshighwaydefinition-fallback_four_way_intersection_special}

设置当加权十字立交池（`four_way_intersections`）抽选的大型立交超出大地图允许偏移边界时，退回使用的紧凑型兜底四向交叉口大地图特殊地点 ID。

- **参数**
    - `value`（<code>string</code>）— 兜底四向交叉口的大地图特殊地点 ID（`OvermapSpecial` ID，例如 `"Highway Fallback Four-Way Intersection"`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:RegionSettingsHighwayDefinition.fallback_onramp_special -->
#### `RegionSettingsHighwayDefinition:fallback_onramp_special(value)` {#regionsettingshighwaydefinition-fallback_onramp_special}

设置当某段高速公路斜切或连接点在地形冲突下无法完整铺设时，在断点两端强制放置的兜底上下匝道大地图特殊地点 ID。

- **参数**
    - `value`（<code>string</code>）— 兜底匝道的大地图特殊地点 ID（`OvermapSpecial` ID，例如 `"Highway Fallback Onramp"`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:RegionSettingsHighwayDefinition.fallback_supports -->
#### `RegionSettingsHighwayDefinition:fallback_supports(value)` {#regionsettingshighwaydefinition-fallback_supports}

设置高速公路高架特殊地点内部用于标记桥墩位置的占位大地图地形类型 ID。放置带支撑的高速特殊地点后，引擎会扫描其中地形等于该占位类型的格子，并在对应位置强制叠放 `segment_bridge_supports_special` 桥墩结构。

- **参数**
    - `value`（<code>string</code>）— 大地图地形类型 ID（`oter_type_str_id`，注意不是 `OvermapSpecial` ID，例如 `"hw_fb_supports"`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:RegionSettingsHighwayDefinition.fallback_three_way_intersection_special -->
#### `RegionSettingsHighwayDefinition:fallback_three_way_intersection_special(value)` {#regionsettingshighwaydefinition-fallback_three_way_intersection_special}

设置当加权三向立交池（`three_way_intersections`）中的特殊地点受空间限制无法布置时，退回使用的兜底丁字交叉口大地图特殊地点 ID。

- **参数**
    - `value`（<code>string</code>）— 兜底三向交叉口的大地图特殊地点 ID（`OvermapSpecial` ID，例如 `"Highway Fallback Tee"`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:RegionSettingsHighwayDefinition.four_way_intersection -->
#### `RegionSettingsHighwayDefinition:four_way_intersection(special_id, weight)` {#regionsettingshighwaydefinition-four_way_intersection}

向高速公路四向十字立交桥（`four_way_intersections`）的加权候选池中添加或更新一个大地图特殊地点。重复传入相同的 `special_id` 会覆盖其旧权重；候选池最多容纳 1024 项。

- **参数**
    - `special_id`（<code>string</code>）— 非空的四向立交大地图特殊地点 ID（如苜蓿叶立交 `"Highway Clover Leaf"`）。
    - `weight`（<code>integer</code>）— 正整数抽选权重（必须 `> 0`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:RegionSettingsHighwayDefinition.interchange -->
#### `RegionSettingsHighwayDefinition:interchange(special_id, weight)` {#regionsettingshighwaydefinition-interchange}

向城市外围高速公路互通出入口（`interchanges`）的加权候选池中添加或更新一个大地图特殊地点。重复传入相同的 `special_id` 会覆盖其旧权重；候选池最多容纳 1024 项。

- **参数**
    - `special_id`（<code>string</code>）— 非空的互通立交大地图特殊地点 ID（如菱形立交 `"Highway Diamond Interchange"`）。
    - `weight`（<code>integer</code>）— 正整数抽选权重（必须 `> 0`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:RegionSettingsHighwayDefinition.reserved_terrain_id -->
#### `RegionSettingsHighwayDefinition:reserved_terrain_id(value)` {#regionsettingshighwaydefinition-reserved_terrain_id}

设置高速公路规划阶段在陆地走廊上先行铺设的预留占位大地图地形类型 ID。用于防止后续生成的城市建筑或森林侵占高速路线，待高速定型阶段再替换为具体的路段特殊地点。

- **参数**
    - `value`（<code>string</code>）— 陆地预留占位的大地图地形类型 ID（`oter_type_str_id`，例如 `"hw_reserved"`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:RegionSettingsHighwayDefinition.reserved_terrain_water_id -->
#### `RegionSettingsHighwayDefinition:reserved_terrain_water_id(value)` {#regionsettingshighwaydefinition-reserved_terrain_water_id}

设置高速公路规划阶段跨越河流、湖泊等水体时先行铺设的水上预留占位大地图地形类型 ID。用于标记涉水路段以便后续架设跨水高架桥与桥墩。

- **参数**
    - `value`（<code>string</code>）— 水域预留占位的大地图地形类型 ID（`oter_type_str_id`，例如 `"hw_reserved_water"`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:RegionSettingsHighwayDefinition.road_connection -->
#### `RegionSettingsHighwayDefinition:road_connection(special_id, weight)` {#regionsettingshighwaydefinition-road_connection}

向高速公路与普通地方道路连接点或服务区（`road_connections`）的加权候选池中添加或更新一个大地图特殊地点。重复传入相同的 `special_id` 会覆盖其旧权重；候选池最多容纳 1024 项。

- **参数**
    - `special_id`（<code>string</code>）— 非空的道路连接处或休息区大地图特殊地点 ID（如 `"Highway Rest Area Parking"`）。
    - `weight`（<code>integer</code>）— 正整数抽选权重（必须 `> 0`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:RegionSettingsHighwayDefinition.segment_bridge_special -->
#### `RegionSettingsHighwayDefinition:segment_bridge_special(value)` {#regionsettingshighwaydefinition-segment_bridge_special}

设置高速公路跨水或抬升至高架层（`z + 1`）时铺设的标准桥梁路段大地图特殊地点 ID。

- **参数**
    - `value`（<code>string</code>）— 高架或跨水桥梁路段的大地图特殊地点 ID（`OvermapSpecial` ID，例如 `"highway_segment_bridge"`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:RegionSettingsHighwayDefinition.segment_bridge_supports_special -->
#### `RegionSettingsHighwayDefinition:segment_bridge_supports_special(value)` {#regionsettingshighwaydefinition-segment_bridge_supports_special}

设置用于替换高架特殊地点中 `fallback_supports` 占位格的桥墩支撑结构大地图特殊地点 ID。

- **参数**
    - `value`（<code>string</code>）— 桥墩支撑结构的大地图特殊地点 ID（`OvermapSpecial` ID，例如 `"highway_support_mutable"`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:RegionSettingsHighwayDefinition.segment_flat_special -->
#### `RegionSettingsHighwayDefinition:segment_flat_special(value)` {#regionsettingshighwaydefinition-segment_flat_special}

设置高速公路在地面层（`z = 0`）直线行进时铺设的标准平地路段大地图特殊地点 ID。

- **参数**
    - `value`（<code>string</code>）— 标准平地高速路段的大地图特殊地点 ID（`OvermapSpecial` ID，例如 `"highway_segment_flat"`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:RegionSettingsHighwayDefinition.segment_overpass_special -->
#### `RegionSettingsHighwayDefinition:segment_overpass_special(value)` {#regionsettingshighwaydefinition-segment_overpass_special}

设置高速公路上跨其他道路或障碍物时使用的跨线立交桥段大地图特殊地点 ID。

- **参数**
    - `value`（<code>string</code>）— 跨线桥路段的大地图特殊地点 ID（`OvermapSpecial` ID，例如 `"highway_segment_overpass"`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:RegionSettingsHighwayDefinition.segment_ramp_special -->
#### `RegionSettingsHighwayDefinition:segment_ramp_special(value)` {#regionsettingshighwaydefinition-segment_ramp_special}

设置高速公路在地面层（`z = 0`）与高架桥层（`z + 1`）之间升降过渡时强制放置的坡道大地图特殊地点 ID。

- **参数**
    - `value`（<code>string</code>）— 层间升降坡道的大地图特殊地点 ID（`OvermapSpecial` ID，例如 `"highway_segment_ramp"`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:RegionSettingsHighwayDefinition.segment_road_bridge_special -->
#### `RegionSettingsHighwayDefinition:segment_road_bridge_special(value)` {#regionsettingshighwaydefinition-segment_road_bridge_special}

设置当普通地方公路横跨预留的地面高速路段时，用于替换原平地高速段的地方公路跨线桥大地图特殊地点 ID。

- **参数**
    - `value`（<code>string</code>）— 普通公路跨越高速路段的大地图特殊地点 ID（`OvermapSpecial` ID，例如 `"highway_segment_road_bridge"`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:RegionSettingsHighwayDefinition.straightness_chance -->
#### `RegionSettingsHighwayDefinition:straightness_chance(value)` {#regionsettingshighwaydefinition-straightness_chance}

设置高速公路寻路规划时保持原有朝向继续直行的概率比例（默认值为 `0.6`，按 `[0.0, 1.0]` 与 `1.0` 做比率检定）。数值越接近 `1.0`，生成的高速走廊越笔直；数值越低，路线折弯越频繁。

- **参数**
    - `value`（<code>number</code>）— 直行倾向概率系数，必须为有限浮点数（通常取 `0.0` 到 `1.0`，默认 `0.6`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:RegionSettingsHighwayDefinition.three_way_intersection -->
#### `RegionSettingsHighwayDefinition:three_way_intersection(special_id, weight)` {#regionsettingshighwaydefinition-three_way_intersection}

向高速公路三向（丁字/喇叭形）立交桥（`three_way_intersections`）的加权候选池中添加或更新一个大地图特殊地点。重复传入相同的 `special_id` 会覆盖其旧权重；候选池最多容纳 1024 项。

- **参数**
    - `special_id`（<code>string</code>）— 非空的三向立交大地图特殊地点 ID（如喇叭立交 `"Highway Trumpet Interchange"`）。
    - `weight`（<code>integer</code>）— 正整数抽选权重（必须 `> 0`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:RegionSettingsHighwayDefinition.width_of_segments -->
#### `RegionSettingsHighwayDefinition:width_of_segments(value)` {#regionsettingshighwaydefinition-width_of_segments}

设置单段高速公路标准路幅所占的大地图地形格宽度（默认值为 `2`）。该宽度同时参与城市街道与高速公路周边的退距计算，应与所用路段特殊地点的实际格宽一致。

- **参数**
    - `value`（<code>integer</code>）— 高速路段的宽度，单位为大地图地形格（OMT），32 位整数（默认 `2`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

### 区域设置湖泊构建器 · `RegionSettingsLakeDefinition` {#regionsettingslakedefinition}

<!-- ccb-lua-class:RegionSettingsLakeDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:5096</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5096)

区域湖泊生成配置构建器，通过 `ccb.content.RegionSettingsLake(options)` 创建，并在 `RegionSettings` 的 `lakes` 属性中引用。Mod 作者可用它控制大地图湖泊的噪声阈值、最小成湖格数、水下湖床 Z 层深度、水陆噪声反转模式，以及湖面、湖岸、水体内部和湖床对应的大地图地形 ID，还能配置允许向湖岸陆地侧延伸局部生态（如沿岸森林）的相邻大地图地形白名单与匹配别名。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (10):**

<!-- ccb-lua-function:RegionSettingsLakeDefinition.bed_ter -->
#### `RegionSettingsLakeDefinition:bed_ter(terrain)` {#regionsettingslakedefinition-bed_ter}

设置非岸边湖泊格在湖底最深层（`z = lake_depth`）铺设的湖床大地图地形 ID（默认值为 `"lake_bed"`）。

- **参数**
    - `terrain`（<code>string</code>）— 非空的湖床大地图地形 ID（`oter_str_id`，默认 `"lake_bed"`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:RegionSettingsLakeDefinition.interior_ter -->
#### `RegionSettingsLakeDefinition:interior_ter(terrain)` {#regionsettingslakedefinition-interior_ter}

设置非岸边湖泊格在水面以下、湖床以上各中间地下层（`z = -1` 至 `lake_depth + 1`）填充的水体大地图地形 ID（默认值为 `"lake_water_cube"`）。

- **参数**
    - `terrain`（<code>string</code>）— 非空的水体内部大地图地形 ID（`oter_str_id`，默认 `"lake_water_cube"`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:RegionSettingsLakeDefinition.invert_lakes -->
#### `RegionSettingsLakeDefinition:invert_lakes(invert)` {#regionsettingslakedefinition-invert_lakes}

设置是否对湖泊噪声判定结果取异或反转（默认值为 `false`）。设为 `true` 时，原本低于噪声阈值的陆地区域会反转为大面积水域，而高于阈值的区域则保留为陆地岛屿，适合构建群岛或水世界区域。

- **参数**
    - `invert`（<code>boolean</code>）— 为 `true` 时反转湖泊与陆地的噪声判定结果；为 `false` 时仅在噪声高于 `noise_threshold_lake` 处生成湖泊。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:RegionSettingsLakeDefinition.lake_depth -->
#### `RegionSettingsLakeDefinition:lake_depth(depth)` {#regionsettingslakedefinition-lake_depth}

设置湖泊底部所在的负 Z 层高度（默认值为 `-5`）。对于非湖岸的湖心格，引擎会在 `z = -1` 到 `depth + 1` 逐层放置 `interior_ter`，并在 `z = depth` 放置 `bed_ter`。

- **参数**
    - `depth`（<code>integer</code>）— 湖床所在的 Z 轴层数，通常为负整数（地表为 `0`，默认 `-5`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:RegionSettingsLakeDefinition.lake_size_min -->
#### `RegionSettingsLakeDefinition:lake_size_min(size)` {#regionsettingslakedefinition-lake_size_min}

设置连通湖泊水体能够实际生成在大地图上的最小格数门槛（默认值为 `20`）。四连通水体格数低于此值的细碎噪声水洼会被直接忽略，不会生成湖泊。

- **参数**
    - `size`（<code>integer</code>）— 成湖所需的最少四连通大地图地形格（OMT）数量，32 位整数（默认 `20`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:RegionSettingsLakeDefinition.noise_threshold_lake -->
#### `RegionSettingsLakeDefinition:noise_threshold_lake(threshold)` {#regionsettingslakedefinition-noise_threshold_lake}

设置判定大地图格属于湖泊水域的噪声阈值（默认值为 `0.25`）。未开启 `invert_lakes` 时，湖泊噪声层输出大于此阈值的格点会参与四连通湖泊聚类；数值越低，湖泊越多且面积越大。

- **参数**
    - `threshold`（<code>number</code>）— 湖泊噪声判定阈值，必须为有限浮点数（默认 `0.25`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:RegionSettingsLakeDefinition.shore_extendable_alias -->
#### `RegionSettingsLakeDefinition:shore_extendable_alias(options_or_terrain, alias, match_type)` {#regionsettingslakedefinition-shore_extendable_alias}

追加一条岸边地形延伸匹配别名规则（上限 1024 条）：在生成湖岸或海岸局部地块时，若四邻大地图格按指定匹配方式命中源地形模式，则将其视为对应的 `alias` 大地图地形来统计并延伸岸边风貌。支持传入配置表 `{ om_terrain = ..., alias = ..., om_terrain_match_type = ... }` 或按位置依次传入 `(terrain, alias, match_type)` 两种写法。

- **参数**
    - `options_or_terrain`（<code>RegionSettingsLakeAliasOptions|string</code>）— 采用表形式调用时为 `RegionSettingsLakeAliasOptions` 配置表（含必填非空 `om_terrain`、`alias` 及可选 `om_terrain_match_type`/`match_type`）；采用位置参数调用时为非空的源大地图地形匹配字符串。
    - `alias`（<code>string</code>，可选）— 仅在位置参数形式下必填：命中后映射到的目标非空大地图地形 ID（`oter_str_id`，通常须包含在 `shore_extendable_terrain` 白名单中）；采用表形式调用时省略。
    - `match_type`（<code>&#x27;exact&#x27;|&#x27;type&#x27;|&#x27;subtype&#x27;|&#x27;prefix&#x27;|&#x27;contains&#x27;</code>，可选）— 仅在位置参数形式下使用的可选匹配模式，取值 `'exact'`、`'type'`、`'subtype'`、`'prefix'` 或 `'contains'`（也兼容旧版大写拼写）；省略时默认为 `'exact'`。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:RegionSettingsLakeDefinition.shore_extendable_terrain -->
#### `RegionSettingsLakeDefinition:shore_extendable_terrain(terrain)` {#regionsettingslakedefinition-shore_extendable_terrain}

向允许延伸至岸边陆地侧的大地图地形白名单中追加一个地形 ID（上限 1024 项）。当湖岸或海岸格的四邻中存在白名单内地形（经 `shore_extendable_alias` 归并后统计出现次数最多者）时，局部地图生成会先运行该相邻地形的生成器（如森林或沼泽）并清空掉落物，从而使岸线自然衔接周边树林，而非仅铺设普通草地。

- **参数**
    - `terrain`（<code>string</code>）— 允许向水岸延伸局部地貌的非空大地图地形 ID（`oter_str_id`，如 `"forest"`、`"forest_thick"`、`"forest_water"`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:RegionSettingsLakeDefinition.shore_ter -->
#### `RegionSettingsLakeDefinition:shore_ter(terrain)` {#regionsettingslakedefinition-shore_ter}

设置湖泊边缘（八邻域内至少有一格不属于湖泊或相连河流）在地表层（`z = 0`）铺设的湖岸大地图地形 ID（默认值为 `"lake_shore"`）。湖岸格仅替换地表层，不会在下方挖掘水下层。

- **参数**
    - `terrain`（<code>string</code>）— 非空的湖岸大地图地形 ID（`oter_str_id`，默认 `"lake_shore"`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:RegionSettingsLakeDefinition.surface_ter -->
#### `RegionSettingsLakeDefinition:surface_ter(terrain)` {#regionsettingslakedefinition-surface_ter}

设置八邻域全部被水域包围的湖泊内部格在地表层（`z = 0`）铺设的湖面大地图地形 ID（默认值为 `"lake_surface"`）。

- **参数**
    - `terrain`（<code>string</code>）— 非空的湖面大地图地形 ID（`oter_str_id`，默认 `"lake_surface"`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

### 区域设置地图额外内容构建器 · `RegionSettingsMapExtrasDefinition` {#regionsettingsmapextrasdefinition}

<!-- ccb-lua-class:RegionSettingsMapExtrasDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:5289</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5289)

区域地图奇遇（Map Extra）集合组构建器，通过 `ccb.content.RegionSettingsMapExtras(options)` 创建，并在 `RegionSettings` 的 `map_extras` 属性中引用。用于将多个 `MapExtraCollection` ID 汇总绑定到同一区域配置，使该区域在生成大地图与局部地块时启用对应的随机路边事件、遗迹或环境点缀集合；集合中的 ID 不得为空或重复，上限为 1024 项。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (2):**

<!-- ccb-lua-function:RegionSettingsMapExtrasDefinition.extra -->
#### `RegionSettingsMapExtrasDefinition:extra(extra_id)` {#regionsettingsmapextrasdefinition-extra}

向当前区域的地图奇遇配置中追加一个 `MapExtraCollection` 集合 ID。若传入空字符串或该集合 ID 已存在于当前构建器中，会抛出运行时错误。

- **参数**
    - `extra_id`（<code>string</code>）— 非空且不重复的 `MapExtraCollection` 定义 ID。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:RegionSettingsMapExtrasDefinition.extras -->
#### `RegionSettingsMapExtrasDefinition:extras(extras)` {#regionsettingsmapextrasdefinition-extras}

批量向当前区域的地图奇遇配置中追加多个 `MapExtraCollection` 集合 ID。注意：该方法在现有列表后逐项去重追加而非覆盖清空；遇到空字符串或重复 ID 时会抛出错误（总条目上限 1024 项）。

- **参数**
    - `extras`（<code>string[]</code>）— 由 `MapExtraCollection` 定义 ID 组成的 1 起始稠密字符串数组（可为空表 `{}`，最多 1024 项，元素不得为空或重复）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

### 区域设置海洋构建器 · `RegionSettingsOceanDefinition` {#regionsettingsoceandefinition}

<!-- ccb-lua-class:RegionSettingsOceanDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:5153</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5153)

区域海洋与海岸线生成配置构建器，通过 `ccb.content.RegionSettingsOcean(options)` 创建，并在 `RegionSettings` 的 `ocean` 属性中引用。用于控制海洋噪声阈值、最小海洋连通面积、海底 Z 层深度、海岸沙滩宽度，以及从世界原点 `(0, 0)` 向北、东、西、南四个方向延伸多少张大地图（OM）后开始出现海洋梯度。注意：若北、东、西、南四个起始距离全部为 `nil`（未设置），该区域的海洋生成将完全停用。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (8):**

<!-- ccb-lua-function:RegionSettingsOceanDefinition.noise_threshold_ocean -->
#### `RegionSettingsOceanDefinition:noise_threshold_ocean(threshold)` {#regionsettingsoceandefinition-noise_threshold_ocean}

设置大地图格判定为海洋的噪声阈值（默认值为 `0.25`）。只有当某大地图已进入任一方向的海洋起始边界、且 `海洋基础噪声 + 距离梯度增量 > threshold` 时，该格才会归入海洋水体。

- **参数**
    - `threshold`（<code>number</code>）— 海洋生成的噪声判定阈值，必须为有限浮点数（默认 `0.25`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:RegionSettingsOceanDefinition.ocean_depth -->
#### `RegionSettingsOceanDefinition:ocean_depth(depth)` {#regionsettingsoceandefinition-ocean_depth}

设置海底所在的负 Z 层高度（默认值为 `-9`）。非海岸线的深海格会在 `z = -1` 至 `depth + 1` 填充 `ocean_water_cube`，并在 `z = depth` 放置 `ocean_bed`。

- **参数**
    - `depth`（<code>integer</code>）— 海底所在的 Z 轴层数，通常为负整数（地表为 `0`，默认 `-9`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:RegionSettingsOceanDefinition.ocean_size_min -->
#### `RegionSettingsOceanDefinition:ocean_size_min(size)` {#regionsettingsoceandefinition-ocean_size_min}

设置四连通海洋水体得以实际放置的最小大地图格数门槛（默认值为 `100`）。面积小于此数值的零散边缘水块会被丢弃。

- **参数**
    - `size`（<code>integer</code>）— 生成海洋所需的最少四连通大地图地形格（OMT）数量，32 位整数（默认 `100`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:RegionSettingsOceanDefinition.ocean_start_east -->
#### `RegionSettingsOceanDefinition:ocean_start_east(distance)` {#regionsettingsoceandefinition-ocean_start_east}

设置从世界原点大地图 `(0, 0)` 向东跨越多少张大地图（当大地图坐标 `om.x >= distance`）后开始叠加东侧海洋梯度。传入 `nil` 可清除东侧海洋边界；若北、东、西、南四个方向均未设置距离，则海洋完全不生成。

- **参数**
    - `distance`（<code>integer|nil</code>）— 东侧海洋起始的大地图（OM）坐标距离（32 位整数，如 `0` 表示从原点大地图开始向东入海）；传入 `nil` 表示不在东侧生成海洋。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:RegionSettingsOceanDefinition.ocean_start_north -->
#### `RegionSettingsOceanDefinition:ocean_start_north(distance)` {#regionsettingsoceandefinition-ocean_start_north}

设置从世界原点大地图 `(0, 0)` 向北跨越多少张大地图（当大地图坐标 `om.y <= -distance`）后开始叠加北侧海洋梯度。传入 `nil` 可清除北侧海洋边界。

- **参数**
    - `distance`（<code>integer|nil</code>）— 北侧海洋起始的大地图（OM）坐标距离（32 位整数）；传入 `nil` 表示不在北侧生成海洋。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:RegionSettingsOceanDefinition.ocean_start_south -->
#### `RegionSettingsOceanDefinition:ocean_start_south(distance)` {#regionsettingsoceandefinition-ocean_start_south}

设置从世界原点大地图 `(0, 0)` 向南跨越多少张大地图（当大地图坐标 `om.y >= distance`）后开始叠加南侧海洋梯度。传入 `nil` 可清除南侧海洋边界。

- **参数**
    - `distance`（<code>integer|nil</code>）— 南侧海洋起始的大地图（OM）坐标距离（32 位整数）；传入 `nil` 表示不在南侧生成海洋。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:RegionSettingsOceanDefinition.ocean_start_west -->
#### `RegionSettingsOceanDefinition:ocean_start_west(distance)` {#regionsettingsoceandefinition-ocean_start_west}

设置从世界原点大地图 `(0, 0)` 向西跨越多少张大地图（当大地图坐标 `om.x <= -distance`）后开始叠加西侧海洋梯度。传入 `nil` 可清除西侧海洋边界。

- **参数**
    - `distance`（<code>integer|nil</code>）— 西侧海洋起始的大地图（OM）坐标距离（32 位整数）；传入 `nil` 表示不在西侧生成海洋。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:RegionSettingsOceanDefinition.sandy_beach_width -->
#### `RegionSettingsOceanDefinition:sandy_beach_width(width)` {#regionsettingsoceandefinition-sandy_beach_width}

设置生成海岸线（`ocean_shore`）局部地块时沿水陆交界线铺设的沙滩带宽度（默认值为 `2`）。局部地图生成器会取 `width / 2`（整数除法）作为沙滩边缘留白半径。

- **参数**
    - `width`（<code>integer</code>）— 海岸沙滩带的局部地图格（tile）宽度，32 位整数（默认 `2`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

### 区域设置 ravine构建器 · `RegionSettingsRavineDefinition` {#regionsettingsravinedefinition}

<!-- ccb-lua-class:RegionSettingsRavineDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:5054</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5054)

区域峡谷/裂谷生成配置构建器，通过 `ccb.content.RegionSettingsRavine(options)` 创建，并在 `RegionSettings` 的 `ravines` 属性中引用。用于在每张大地图上随机寻路雕刻蜿蜒的下切峡谷地貌，可调节每张大地图尝试生成的峡谷条数、起止偏移跨度、横向拓宽半径以及谷底所在的负 Z 层深度；当条数设为 `0` 时不生成峡谷。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (4):**

<!-- ccb-lua-function:RegionSettingsRavineDefinition.num_ravines -->
#### `RegionSettingsRavineDefinition:num_ravines(count)` {#regionsettingsravinedefinition-num_ravines}

设置每张大地图尝试随机寻路生成的峡谷路径条数（默认值为 `0`）。当设为 `0` 时完全跳过峡谷生成；若某条随机生成的终点过近大地图边缘（距边界不足 `ravine_width * 3`），该条尝试会被自动跳过。

- **参数**
    - `count`（<code>integer</code>）— 每张大地图尝试生成的峡谷数量，32 位整数（默认 `0`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:RegionSettingsRavineDefinition.ravine_depth -->
#### `RegionSettingsRavineDefinition:ravine_depth(depth)` {#regionsettingsravinedefinition-ravine_depth}

设置峡谷向下切入地下的谷底负 Z 层高度（默认值为 `-3`）。

- **参数**
    - `depth`（<code>integer</code>）— 峡谷底部所在的 Z 轴层数，通常为负整数（地表为 `0`，默认 `-3`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:RegionSettingsRavineDefinition.ravine_range -->
#### `RegionSettingsRavineDefinition:ravine_range(range)` {#regionsettingsravinedefinition-ravine_range}

设置每条峡谷终点相对于随机起点的 X/Y 最大随机偏移半径（默认值为 `45`）。引擎会在 `[-range, range]` 区间内分别随机生成横向与纵向跨度；数值越大，单条峡谷横跨大地图的长度上限越长。

- **参数**
    - `range`（<code>integer</code>）— 峡谷起止点在 X/Y 方向上的最大随机偏移范围，单位为大地图地形格（OMT），32 位整数（默认 `45`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:RegionSettingsRavineDefinition.ravine_width -->
#### `RegionSettingsRavineDefinition:ravine_width(width)` {#regionsettingsravinedefinition-ravine_width}

设置沿峡谷路径中心线向四周拓宽的格数等级（默认值为 `1`）。路径上的每个节点会覆盖边长为 `2 * width - 1` 的正方形区域（`1` 表示单格宽，`2` 表示 `3x3` 格宽，以此类推）。

- **参数**
    - `width`（<code>integer</code>）— 峡谷横向拓宽半径等级，单位为大地图地形格（OMT），32 位正整数（默认 `1`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

### 区域设置 river构建器 · `RegionSettingsRiverDefinition` {#regionsettingsriverdefinition}

<!-- ccb-lua-class:RegionSettingsRiverDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:5245</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5245)

区域河流与支流生成配置构建器，通过 `ccb.content.RegionSettingsRiver(options)` 创建，并在 `RegionSettings` 的 `rivers` 属性中引用。用于配置大地图贝塞尔曲线主干河流的河道宽度等级、新独立水系的指数衰减频率，以及沿途派生支流的触发概率、回流汇合概率和河宽递减量；当 `river_scale` 设为 `0` 时停用河流生成。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (5):**

<!-- ccb-lua-function:RegionSettingsRiverDefinition.river_branch_chance -->
#### `RegionSettingsRiverDefinition:river_branch_chance(chance)` {#regionsettingsriverdefinition-river_branch_chance}

设置河流贝塞尔曲线上的每个采样节点向外分叉生成支流的 `1/N` 概率分母（默认值为 `64.0`）。数值越小，主河道沿途派生的支流越密集；数值越大，支流越罕见。

- **参数**
    - `chance`（<code>number</code>）— 触发支流生成的概率分母，必须为有限浮点数（默认 `64.0`，按约 `1 / chance` 的概率触发）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:RegionSettingsRiverDefinition.river_branch_remerge_chance -->
#### `RegionSettingsRiverDefinition:river_branch_remerge_chance(chance)` {#regionsettingsriverdefinition-river_branch_remerge_chance}

设置新生成的河流支流在下游重新汇回母河道（形成河心岛/汊流）而非流向远处的 `1/N` 概率分母（默认值为 `4.0`，即约 25% 概率回流汇合）。

- **参数**
    - `chance`（<code>number</code>）— 支流回流并入母河道的概率分母，必须为有限浮点数（默认 `4.0`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:RegionSettingsRiverDefinition.river_branch_scale_decrease -->
#### `RegionSettingsRiverDefinition:river_branch_scale_decrease(decrease)` {#regionsettingsriverdefinition-river_branch_scale_decrease}

设置每次从母河道派生支流时扣减的河道宽度等级（默认值为 `1.0`）。支流会以 `当前河宽 - decrease` 递归生成，一旦扣减后的宽度等级 `<= 0`，便不再继续生成更细的次级支流。

- **参数**
    - `decrease`（<code>number</code>）— 每次分叉时递减的河宽等级数值，必须为有限浮点数（默认 `1.0`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:RegionSettingsRiverDefinition.river_frequency -->
#### `RegionSettingsRiverDefinition:river_frequency(frequency)` {#regionsettingsriverdefinition-river_frequency}

设置当相邻已生成大地图没有延伸过来的河流时，在当前大地图新开辟独立主干河系的指数衰减底数（默认值为 `1.5`）。世界中已存在 `k` 条独立主干河时，新生成独立主干河的概率为 `1 / (frequency ^ k)`；设为 `1.0` 时不随已有河流数衰减，数值越大则新水系越稀少。

- **参数**
    - `frequency`（<code>number</code>）— 独立主干河生成概率的指数衰减底数，必须为有限浮点数（默认 `1.5`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:RegionSettingsRiverDefinition.river_scale -->
#### `RegionSettingsRiverDefinition:river_scale(scale)` {#regionsettingsriverdefinition-river_scale}

设置区域主干河流的基础河道宽度等级（默认值为 `1`）。设为 `0` 时完全停用该区域的河流生成；正整数在放置主干河时会换算为 `1 + max(1, scale)` 格圆形刷子半径来绘制河道。

- **参数**
    - `scale`（<code>integer</code>）— 主干河流基础宽度等级，单位为大地图地形格（OMT）半径基数，32 位整数（默认 `1`，`0` 表示禁用河流）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

### 区域设置地形家具构建器 · `RegionSettingsTerrainFurnitureDefinition` {#regionsettingsterrainfurnituredefinition}

<!-- ccb-lua-class:RegionSettingsTerrainFurnitureDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:5305</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5305)

区域抽象地形与家具解析集合构建器，通过 `ccb.content.RegionSettingsTerrainFurniture(options)` 创建，并在 `RegionSettings` 的 `terrain_furniture` 属性中引用。用于将该区域启用的多条 `RegionTerrainFurniture` 映射规则打包关联到区域设置中，使局部地图生成时能把 `t_region_groundcover`、`f_region_flower` 等区域占位符解析为具体的本地地形和家具；条目 ID 不得为空或重复，最多可收录 1024 条规则。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (2):**

<!-- ccb-lua-function:RegionSettingsTerrainFurnitureDefinition.ter_furn -->
#### `RegionSettingsTerrainFurnitureDefinition:ter_furn(ter_furn)` {#regionsettingsterrainfurnituredefinition-ter_furn}

批量向当前区域的地形/家具解析集合中追加多条 `RegionTerrainFurniture` 规则 ID。注意：该方法是在既有列表后逐项去重追加而非覆盖清空；若数组含空字符串或重复规则 ID 会直接抛出错误（总上限 1024 项）。

- **参数**
    - `ter_furn`（<code>string[]</code>）— 由 `RegionTerrainFurniture` 定义 ID 组成的 1 起始稠密字符串数组（可为空表 `{}`，最多 1024 项，元素不得为空或重复）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:RegionSettingsTerrainFurnitureDefinition.terrain_furniture -->
#### `RegionSettingsTerrainFurnitureDefinition:terrain_furniture(tf_id)` {#regionsettingsterrainfurnituredefinition-terrain_furniture}

向当前区域的地形/家具解析集合中追加单条 `RegionTerrainFurniture` 规则 ID。若传入空字符串或该规则 ID 已存在于当前构建器中，会抛出运行时错误。

- **参数**
    - `tf_id`（<code>string</code>）— 非空且不重复的 `RegionTerrainFurniture` 替换规则定义 ID。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

### 区域地形家具构建器 · `RegionTerrainFurnitureDefinition` {#regionterrainfurnituredefinition}

<!-- ccb-lua-class:RegionTerrainFurnitureDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:5763</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5763)

单条区域抽象地形/家具替换规则构建器，通过 `ccb.content.RegionTerrainFurniture(options)` 创建，供 `RegionSettingsTerrainFurniture` 或 `ForestBiomeComponent` 引用。Mod 作者可用它将某个抽象区域地形 ID（如 `t_region_tree`）或抽象家具 ID（如 `f_region_shrub`）映射为一组带权重的具体地形或家具候选池；向候选池重复添加相同目标 ID 时会直接覆盖其既有权重。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (6):**

<!-- ccb-lua-function:RegionTerrainFurnitureDefinition.furn_id -->
#### `RegionTerrainFurnitureDefinition:furn_id(value)` {#regionterrainfurnituredefinition-furn_id}

设置本条区域替换规则所要匹配并替换的目标抽象家具 ID（如 `"f_region_flower"` 或 `"f_region_weed"`）。传入空字符串 `""` 表示本规则不针对家具做匹配替换。

- **参数**
    - `value`（<code>string</code>）— 待替换的目标家具 ID（`furn_str_id`，须对应已注册或同事务内暂存的家具定义；传 `""` 可清空）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:RegionTerrainFurnitureDefinition.replace_furniture -->
#### `RegionTerrainFurnitureDefinition:replace_furniture(furniture_id, weight)` {#regionterrainfurnituredefinition-replace_furniture}

向本规则的替换家具加权候选池中添加或更新一种具体家具（与 `replace_with_furniture` 功能完全相同，互为别名）。若 `furniture_id` 已在候选池中存在，则会用新的权重覆盖旧权重；候选池最多支持 1024 项。

- **参数**
    - `furniture_id`（<code>string</code>）— 替换后的具体目标家具 ID（非空 `furn_str_id`，也可传入 `"f_null"` 表示按权重留空不放置家具）。
    - `weight`（<code>integer</code>）— 正整数抽选权重（必须 `> 0`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:RegionTerrainFurnitureDefinition.replace_terrain -->
#### `RegionTerrainFurnitureDefinition:replace_terrain(terrain_id, weight)` {#regionterrainfurnituredefinition-replace_terrain}

向本规则的替换地形加权候选池中添加或更新一种具体地形（与 `replace_with_terrain` 功能完全相同，互为别名）。若 `terrain_id` 已在候选池中存在，则会用新的权重覆盖旧权重；候选池最多支持 1024 项。

- **参数**
    - `terrain_id`（<code>string</code>）— 替换后的具体目标地形 ID（非空 `ter_str_id`，如 `"t_grass"`、`"t_dirt"`）。
    - `weight`（<code>integer</code>）— 正整数抽选权重（必须 `> 0`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:RegionTerrainFurnitureDefinition.replace_with_furniture -->
#### `RegionTerrainFurnitureDefinition:replace_with_furniture(furniture_id, weight)` {#regionterrainfurnituredefinition-replace_with_furniture}

向本规则的替换家具加权候选池中添加或更新一种具体家具（`replace_furniture` 为其同名功能别名）。重复添加相同的 `furniture_id` 会覆盖原有权重；候选池最多支持 1024 项。

- **参数**
    - `furniture_id`（<code>string</code>）— 替换后的具体目标家具 ID（非空 `furn_str_id`）。
    - `weight`（<code>integer</code>）— 正整数抽选权重（必须 `> 0`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:RegionTerrainFurnitureDefinition.replace_with_terrain -->
#### `RegionTerrainFurnitureDefinition:replace_with_terrain(terrain_id, weight)` {#regionterrainfurnituredefinition-replace_with_terrain}

向本规则的替换地形加权候选池中添加或更新一种具体地形（`replace_terrain` 为其同名功能别名）。重复添加相同的 `terrain_id` 会覆盖原有权重；候选池最多支持 1024 项。

- **参数**
    - `terrain_id`（<code>string</code>）— 替换后的具体目标地形 ID（非空 `ter_str_id`）。
    - `weight`（<code>integer</code>）— 正整数抽选权重（必须 `> 0`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:RegionTerrainFurnitureDefinition.ter_id -->
#### `RegionTerrainFurnitureDefinition:ter_id(value)` {#regionterrainfurnituredefinition-ter_id}

设置本条区域替换规则所要匹配并替换的目标抽象地形 ID（如 `"t_region_groundcover"` 或 `"t_region_tree"`）。传入空字符串 `""` 表示本规则不针对地形做匹配替换。

- **参数**
    - `value`（<code>string</code>）— 待替换的目标地形 ID（`ter_str_id`，须对应已注册或同事务内暂存的地形定义；传 `""` 可清空）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

### 材料需求构建器 · `RequirementDefinition` {#requirementdefinition}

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

向需求清单中追加一个必选消耗材料槽位（在制作或建造完成时消耗指定数量的该材料）。每次调用都会新增一个与其他槽位并列（`AND`）的独立耗材要求。

- **参数**
    - `item_id`（<code>string</code>）— 非空的材料物品类型 ID（`itype_id`）；当 `requirement` 设为 `true` 时，改为填写另一条原生 `Requirement` 定义 ID。
    - `count`（<code>integer</code>）— 需要消耗的材料数量（或引用子需求时的倍率），必须为 32 位正整数（`> 0`）。
    - `requirement`（<code>boolean</code>，可选）— 可选布尔值；设为 `true` 时按 `LIST` 语义将 `item_id` 作为另一条可复用 `Requirement` ID 展开，省略时默认为 `false`（按普通物品 ID 处理）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:RequirementDefinition.component_any -->
#### `RequirementDefinition:component_any(choices)` {#requirementdefinition-component_any}

向需求清单中追加一个包含多种可互换替代材料的耗材槽位（槽位内各候选项为 `OR` 关系，满足其中任意一项即可）。

- **参数**
    - `choices`（<code>RequirementAlternative[]</code>）— 非空 1 起始稠密数组，元素为 `RequirementAlternative` 表 `{ id = string, count = integer?, requirement = boolean? }`；其中 `id` 必填非空，`count` 为正整数消耗量（省略默认 `1`），`requirement` 省略默认 `false`。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:RequirementDefinition.quality -->
#### `RequirementDefinition:quality(quality_id, level, count)` {#requirementdefinition-quality}

向需求清单中追加一个必选工具品质槽位，要求角色身边或背包中具备指定数量、且某项工具品质达到指定等级的工具（不消耗工具本身）。

- **参数**
    - `quality_id`（<code>string</code>）— 非空的原生工具品质 ID（`ToolQuality` ID，例如 `"CUT"`、`"HAMMER"`、`"SCREW"`）。
    - `level`（<code>integer</code>）— 所需的最低工具品质等级，必须为 32 位正整数（`> 0`）。
    - `count`（<code>integer</code>）— 需同时满足该品质等级的独立工具件数，必须为 32 位正整数（`> 0`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:RequirementDefinition.quality_any -->
#### `RequirementDefinition:quality_any(choices)` {#requirementdefinition-quality_any}

向需求清单中追加一个可互换工具品质槽位（槽位内各品质要求为 `OR` 关系，满足其中任意一种工具品质条件即可）。

- **参数**
    - `choices`（<code>RequirementQualityAlternative[]</code>）— 非空 1 起始稠密数组，元素为 `RequirementQualityAlternative` 表 `{ id = string, level = integer?, count = integer? }`；其中 `id` 为非空 `ToolQuality` ID，`level`（最低品质等级）与 `count`（所需工具件数）均为正整数，省略时均默认为 `1`。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:RequirementDefinition.tool -->
#### `RequirementDefinition:tool(item_id, count, requirement)` {#requirementdefinition-tool}

向需求清单中追加一个非消耗型工具槽位，仅要求现场或身上拥有指定件数的该工具，操作完成后不会销毁工具也不会扣除电量/充能。

- **参数**
    - `item_id`（<code>string</code>）— 非空的工具物品类型 ID（`itype_id`）；当 `requirement` 为 `true` 时，改为填写另一条原生 `Requirement` 定义 ID。
    - `count`（<code>integer</code>）— 需同时持有的非消耗工具件数，必须为 32 位正整数（`> 0`）。
    - `requirement`（<code>boolean</code>，可选）— 可选布尔值；设为 `true` 时按 `LIST` 语义将 `item_id` 视为另一条 `Requirement` ID 展开，省略时默认为 `false`。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:RequirementDefinition.tool_any -->
#### `RequirementDefinition:tool_any(choices)` {#requirementdefinition-tool_any}

向需求清单中追加一个包含多种可互换工具的槽位（槽位内各候选项为 `OR` 关系，既可混合不耗能工具也可混合耗能工具）。注意：同一个候选项内不能同时提供 `count` 与 `charges`，否则会直接抛出运行时错误。

- **参数**
    - `choices`（<code>RecipeToolAlternative[]</code>）— 非空 1 起始稠密数组，元素为 `RecipeToolAlternative` 表 `{ id = string, count = integer?, charges = integer?, requirement = boolean? }`；提供 `charges`（正整数）表示消耗对应充能，否则使用 `count`（正整数，省略默认 `1`）表示仅需持有对应件数而不消耗；`requirement` 省略默认 `false`。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:RequirementDefinition.tool_charges -->
#### `RequirementDefinition:tool_charges(item_id, charges, requirement)` {#requirementdefinition-tool_charges}

向需求清单中追加一个耗能型工具槽位，要求拥有该工具并在制作或操作时扣除指定数量的充能（如焊枪电量、打火机燃料或炭火充能）。

- **参数**
    - `item_id`（<code>string</code>）— 非空的耗能工具物品类型 ID（`itype_id`）；当 `requirement` 为 `true` 时，改为填写另一条原生 `Requirement` 定义 ID。
    - `charges`（<code>integer</code>）— 需要消耗的工具充能点数，必须为 32 位正整数（`> 0`）。
    - `requirement`（<code>boolean</code>，可选）— 可选布尔值；设为 `true` 时按 `LIST` 语义将 `item_id` 视为另一条 `Requirement` ID 展开，省略时默认为 `false`。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

### 开局场景构建器 · `ScenarioDefinition` {#scenariodefinition}

<!-- ccb-lua-class:ScenarioDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2243</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2243)

角色创建开局剧本定义构建器，通过 `ccb.content.Scenario(options)` 创建，并交由 `ccb.content.add`、`replace`、`upsert` 或 `edit` 注册。用于配置开局可选出生点、职业白名单/黑名单、可选/强制/禁用特性、剧本标志、解锁所需成就以及角色落地时的 Lua 启动回调。注意：调用任何列表追加方法（如 `location`、`profession`、`allowed_trait` 等）都会开启该列表的替换模式——即使设置了 `inherits` 继承父剧本，也会以当前构建器新写入的列表整体替换父剧本对应列表，且最终剧本必须至少保留一个有效出生点。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (8):**

<!-- ccb-lua-function:ScenarioDefinition.allowed_trait -->
#### `ScenarioDefinition:allowed_trait(trait_id)` {#scenariodefinition-allowed_trait}

向剧本的可选特性替换列表中追加一个允许玩家在捏人时选用的特性或变异 ID。若当前剧本通过 `inherits` 继承自父剧本，首次调用本方法会清空从父剧本继承的可选特性集合，改以当前构建器追加的列表为准。

- **参数**
    - `trait_id`（<code>string</code>）— 非空的原生特性/变异 ID（`trait_id`），用于解锁平时在创角界面不可选的剧本专属特性。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:ScenarioDefinition.flag -->
#### `ScenarioDefinition:flag(name)` {#scenariodefinition-flag}

向剧本的标志替换列表中追加一个原生剧本行为标志（例如 `"CHALLENGE"`、`"CITY_START"`、`"LONE_START"`、`"FIRE_START"` 等）。若当前剧本继承自父剧本，调用本方法会开启标志列表替换模式，不再保留父剧本原有的标志集合。

- **参数**
    - `name`（<code>string</code>）— 非空的原生剧本标志名称字符串。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:ScenarioDefinition.forbidden_trait -->
#### `ScenarioDefinition:forbidden_trait(trait_id)` {#scenariodefinition-forbidden_trait}

向剧本的禁用特性替换列表中追加一个禁止玩家在该剧本下选用的特性或变异 ID。若当前剧本继承自父剧本，调用本方法会以当前构建器新构建的禁用列表整体替换父剧本的禁用集合。

- **参数**
    - `trait_id`（<code>string</code>）— 非空的原生特性/变异 ID（`trait_id`），创角选择本剧本时将无法挑选该特性。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:ScenarioDefinition.forced_trait -->
#### `ScenarioDefinition:forced_trait(trait_id)` {#scenariodefinition-forced_trait}

向剧本的强制特性替换列表中追加一个开局自动赋予且不可移除的特性或变异 ID（例如感染开局或特定变异体开局）。若当前剧本继承自父剧本，调用本方法会以当前构建器新构建的强制特性列表整体替换父剧本列表。

- **参数**
    - `trait_id`（<code>string</code>）— 非空的原生特性/变异 ID（`trait_id`），选择该剧本的角色会自动锁定拥有此特性。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:ScenarioDefinition.location -->
#### `ScenarioDefinition:location(location_id)` {#scenariodefinition-location}

向剧本的出生点替换列表中追加一个有效开局出生点 ID（`StartLocation` ID）。即使继承自父剧本，调用本方法也会开启出生点替换模式；每个注册生效的剧本最终必须至少包含一个出生点。

- **参数**
    - `location_id`（<code>string</code>）— 非空的原生开局出生点 ID（如 `"evac_center"`、`"shelter"` 等已注册的 `StartLocation` ID）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:ScenarioDefinition.on_start -->
#### `ScenarioDefinition:on_start(handler_id)` {#scenariodefinition-on_start}

绑定角色以本剧本正式开局落地时触发的 Lua 处理器 ID（需事先通过 `ccb.runtime.handler(handler_id, fn)` 在当前 Mod 中注册）。回调触发时会收到表参数 `{ kind = "scenario", definition_id, character, is_avatar, profession_id, scenario_id }`。

- **参数**
    - `handler_id`（<code>string</code>）— 非空的已注册运行时处理器名称（注意：此方法不允许传空字符串；若需在继承父剧本时清除父级回调，请在 `content.Scenario { on_start = "" }` 构造选项中指定）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:ScenarioDefinition.profession -->
#### `ScenarioDefinition:profession(profession_id)` {#scenariodefinition-profession}

向剧本关联的职业替换列表中追加一个原生职业 ID（`Profession` ID）。该列表默认作为允许选用的职业白名单生效；若构造选项设置了 `blacklist = true` 则变为职业黑名单，若设置了 `extra_professions = true` 则在默认职业集基础上额外追加。

- **参数**
    - `profession_id`（<code>string</code>）— 非空的原生职业定义 ID。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:ScenarioDefinition.requirement -->
#### `ScenarioDefinition:requirement(achievement_id)` {#scenariodefinition-requirement}

设置解锁本剧本所需的原生成就 ID；未达成该成就时剧本会在创角界面处于锁定状态。若构造选项中同时启用了 `hard_requirement = true`，则即使玩家关闭跨档成就解锁限制，该前置成就要求依然强制生效。

- **参数**
    - `achievement_id`（<code>string</code>）— 非空的原生成就定义 ID（`Achievement` ID；若需在继承父剧本时移除解锁限制，请在构造选项中传 `requirement = ""`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

### 气味类型构建器 · `ScentTypeDefinition` {#scenttypedefinition}

<!-- ccb-lua-class:ScentTypeDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2185</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2185)

气味类型定义构建器，通过 `ccb.content.ScentType(options)` 创建（或通过 `edit_scent_type(id)` 编辑），并交由 `ccb.content.add`、`replace` 或 `upsert` 注册。用于定义散播到世界气味图（`scent_map`）中的特定气味类别，并声明哪些怪物物种能够感知和追踪该气味，适用于自定义特殊体质气味、信息素或特定猎手怪物的嗅觉追踪机制。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (1):**

<!-- ccb-lua-function:ScentTypeDefinition.receptive_species -->
#### `ScentTypeDefinition:receptive_species(species_id)` {#scenttypedefinition-receptive_species}

将一个原生怪物物种 ID 加入该气味类型的可感知物种集合中。凡是所属物种与该集合存在交集的怪物，在 AI 寻路与觅食追踪时都能嗅到并追踪散播在气味图中的此类气味；重复添加同一物种会自动去重。

- **参数**
    - `species_id`（<code>string</code>）— 非空的原生怪物物种 ID（`Species` ID，例如 `"ZOMBIE"`、`"MAMMAL"`、`"MUTANT"`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

### 店主构建器 · `ShopkeeperDefinition` {#shopkeeperdefinition}

<!-- ccb-lua-class:ShopkeeperDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4960</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4960)

NPC 店主交易过滤与库存消化规则构建器，由 `ccb.content.ShopkeeperBlacklist(options)`（拒收黑名单）、`ccb.content.ShopkeeperWhitelist(options)`（收购白名单）或 `ccb.content.ShopkeeperConsumptionRates(options)`（店主每日消化速率表）创建，注册后在 `NpcClass` 中通过 ID 引用。每条规则可按物品 ID、物品分类、物品组及可选的动态 Lua 条件谓词匹配商品；其中黑名单与白名单按添加先后顺序正向匹配，而消化速率表按从后往前的逆序匹配（后添加的规则优先）。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (1):**

<!-- ccb-lua-function:ShopkeeperDefinition.entry -->
#### `ShopkeeperDefinition:entry(item, category, item_group, message, rate, condition_handler)` {#shopkeeperdefinition-entry}

向当前店主黑名单、白名单或库存消化速率表中追加一条商品匹配规则。所有非空的物品、分类与物品组筛选条件必须同时满足（`AND`）才算命中；在黑名单与白名单中按添加顺序从前向后取首条命中规则，而在 `ShopkeeperConsumptionRates` 消化速率表中则从后向前逆序查找（后追加的规则优先覆盖前面的通用规则）。

- **参数**
    - `item`（<code>string</code>）— 要精确匹配的物品类型 ID（`itype_id`）；不按单个物品筛选时传空字符串 `""`（指定了 `item` 时通常无需再同时指定 `category` 或 `item_group`）。
    - `category`（<code>string</code>）— 要匹配的物品分类 ID（`item_category_id`，如 `"clothing"`、`"currency"`）；不按分类筛选时传空字符串 `""`。
    - `item_group`（<code>string</code>）— 要匹配的物品组 ID（`item_group_id`）；不按物品组筛选时传空字符串 `""`。
    - `message`（<code>string|LocalizedText</code>）— 黑名单拒收或白名单命中时向玩家展示的单数文本（`string` 或 `LocalizedText`，不支持复数文本对象）；无需单独提示或用于消化速率表时传空字符串 `""`。
    - `rate`（<code>integer</code>，可选）— 可选整数，仅在 `ShopkeeperConsumptionRates` 规则下生效，表示店主补货结算时每种命中物品每天自动消化移除的件数（按 `rate * 经过天数` 计算）：省略或设为 `0` 表示永不消化保留原样，正整数表示每日消化上限，负整数（如 `-1`）表示无上限全部消化清除。
    - `condition_handler`（<code>string</code>，可选）— 可选的动态条件谓词处理器 ID（需通过 `ccb.runtime.handler` 注册），运行时接收 `CcbNpcShopConditionContext` 并返回布尔值；省略或传空字符串 `""` 时不附加动态脚本条件。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

### 技能构建器 · `SkillDefinition` {#skilldefinition}

<!-- ccb-lua-class:SkillDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6154</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6154)

角色技能定义构建器，通过 `ccb.content.Skill(options)` 创建（或通过 `edit_skill(id)` 编辑），并交由 `ccb.content.add`、`replace` 或 `upsert` 注册。用于定义新技能或改写既有技能的分类标签、各等级理论与实践描述文本、角色使用该技能所需的特性前提、使用该技能射击时的攻击耗时公式，以及据点同伴任务中的技能练习权重与战力/生存/工业评级系数。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (8):**

<!-- ccb-lua-function:SkillDefinition.attack_time -->
#### `SkillDefinition:attack_time(minimum, base, reduction_per_level)` {#skilldefinition-attack_time}

设置使用以本技能为主技能的远程枪械开火时的基础动作耗时参数（单位为行动点 `moves`，标准速度 100 下 `100` 行动点等于 1 秒；未调用时默认值为 `minimum = 50`、`base = 220`、`reduction_per_level = 25`）。实际开火耗时按 `max(minimum, round(base - reduction_per_level * 技能等级))` 计算。

- **参数**
    - `minimum`（<code>integer</code>）— 开火动作耗时的绝对下限（行动点 `moves`），必须为非负 32 位整数（`>= 0`）。
    - `base`（<code>integer</code>）— 0 级技能时的基础开火动作耗时（行动点 `moves`），必须为不小于 `minimum` 的 32 位整数。
    - `reduction_per_level`（<code>integer</code>）— 该技能每提升 1 级所缩短的开火动作耗时（行动点 `moves`），必须为非负 32 位整数（`>= 0`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:SkillDefinition.companion_practice -->
#### `SkillDefinition:companion_practice(practice_id, weight)` {#skilldefinition-companion_practice}

配置派系营地 NPC 同伴在执行某类训练/外派任务（`practice_id`）时抽选练习本技能的整数权重。对同一个 `practice_id` 重复调用会覆盖先前的权重。

- **参数**
    - `practice_id`（<code>string</code>）— 同伴训练类别名称（如 `"combat"` 或其他自定义任务训练键；兼容传入空字符串 `""` 表示缺省自练映射）。
    - `weight`（<code>integer</code>）— 32 位整数抽选权重；在同伴任务结算技能经验时按权重随机抽取待提升的技能。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:SkillDefinition.companion_rank_factors -->
#### `SkillDefinition:companion_rank_factors(combat, survival, industry)` {#skilldefinition-companion_rank_factors}

设置本技能在评估派系营地 NPC 同伴的战斗、生存与工业三项综合能力评级时每级技能所贡献的加权系数（默认均为 `0`）。计算同伴评级时，NPC 在本技能上的当前等级会分别乘以这三个系数并计入对应维度的基础分。

- **参数**
    - `combat`（<code>integer</code>）— 每级技能为同伴战斗能力评级提供的 32 位整数加成系数。
    - `survival`（<code>integer</code>）— 每级技能为同伴生存能力评级提供的 32 位整数加成系数。
    - `industry`（<code>integer</code>）— 每级技能为同伴工业劳作评级提供的 32 位整数加成系数。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:SkillDefinition.level_description -->
#### `SkillDefinition:level_description(level, theory, practice)` {#skilldefinition-level_description}

为指定技能等级设置玩家在角色面板查看时显示的理论知识描述文本，并可同时设置对应的实践熟练度描述文本。界面查询描述时会向下匹配不超过当前等级的最高已配置档位；所有文本均不接受带单复数形式的 `LocalizedText`。

- **参数**
    - `level`（<code>integer</code>）— 技能等级档位整数，取值范围为 `0` 至引擎技能上限 `MAX_SKILL`（`10`）。
    - `theory`（<code>string|LocalizedText</code>）— 非空的理论知识等级描述（`string` 或单数 `LocalizedText`）。
    - `practice`（<code>string|LocalizedText</code>，可选）— 可选的非空实践技能等级描述（`string` 或单数 `LocalizedText`）；省略时仅写入该等级的理论描述，不改动实践描述映射表。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:SkillDefinition.level_description_practice -->
#### `SkillDefinition:level_description_practice(level, practice)` {#skilldefinition-level_description_practice}

仅为指定技能等级设置实践熟练度描述文本，而不改动理论知识描述映射表。适用于理论档位与实践档位分段不一致、需要单独补充某一实践等级说明的场景。

- **参数**
    - `level`（<code>integer</code>）— 技能等级档位整数，取值范围为 `0` 至引擎技能上限 `MAX_SKILL`（`10`）。
    - `practice`（<code>string|LocalizedText</code>）— 非空的实践技能等级描述（`string` 或单数 `LocalizedText`，不支持复数文本对象）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:SkillDefinition.requires_all_trait -->
#### `SkillDefinition:requires_all_trait(trait_id)` {#skilldefinition-requires_all_trait}

向使用该技能的必选特性前提集合（`AND` 关系）中添加一个特性或变异 ID。角色必须同时拥有通过本方法添加的全部特性，该技能才会在角色界面显示并允许使用。

- **参数**
    - `trait_id`（<code>string</code>）— 角色必须具备的非空原生特性/变异 ID（`trait_id`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:SkillDefinition.requires_any_trait -->
#### `SkillDefinition:requires_any_trait(trait_id)` {#skilldefinition-requires_any_trait}

向使用该技能的任选特性前提集合（`OR` 关系）中添加一个特性或变异 ID。一旦通过本方法添加了至少一个特性，角色除满足全部 `requires_all_trait` 外，还必须至少拥有本集合中的任意一个特性才能显示和使用该技能。

- **参数**
    - `trait_id`（<code>string</code>）— 允许启用该技能的任一候选非空原生特性/变异 ID（`trait_id`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:SkillDefinition.tag -->
#### `SkillDefinition:tag(tag)` {#skilldefinition-tag}

向当前技能添加一个原生行为分类标签（重复添加会自动去重）。常用原生标签包括 `"combat_skill"`（标记为战斗技能，受和平主义者等特性与最优战斗技能检索影响）以及 `"contextual_skill"`（标记为不直接显示在常规技能列表中的上下文虚拟技能）。

- **参数**
    - `tag`（<code>string</code>）— 非空的原生技能标签字符串（如 `"combat_skill"` 或 `"contextual_skill"`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

### 文本片段分类构建器 · `SnippetCategoryDefinition` {#snippetcategorydefinition}

<!-- ccb-lua-class:SnippetCategoryDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4187</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4187)

文本片段分类（Snippet Category）的内容构建器，用于定义随机描述文本池、书信摘录或可按尖括号标签（如 `<tag>`）递归展开的文本类别。Mod 作者在内容加载阶段通过 `ccb.content.SnippetCategory(options)` 创建该对象（或用 `ccb.content.edit_snippet_category(id)` 编辑当前 Mod 先前暂存的定义），添加匿名或具名片段后交由 `ccb.content.add` 或 `ccb.content.upsert` 提交；分类内所有面向玩家的文本均不支持复数形式（plural text）。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (2):**

<!-- ccb-lua-function:SnippetCategoryDefinition.entry -->
#### `SnippetCategoryDefinition:entry(options)` {#snippetcategorydefinition-entry}

向当前文本片段分类追加一条具名片段条目，可附带简短显示名称以及玩家在物品说明中检视到该片段时触发的 Lua 回调。具名条目的 `id` 与 `text` 均必须非空，且不会存储旧版 EOC。

- **参数**
    - `options`（[<code>SnippetEntryOptions</code>](class-index.md#snippetentryoptions)）— `SnippetEntryOptions` 配置表：必填非空的稳定片段 `id` 与面向玩家的单数文本 `text`（`string` 或 `LocalizedText`，拒绝复数形式）；可选填单数短名称 `name`、正整数抽取权重 `weight`（省略时默认为 `1`）以及通过 `ccb.runtime.handler` 注册的检视回调名 `on_examine`（触发时接收 `SnippetExaminePayload`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:SnippetCategoryDefinition.text -->
#### `SnippetCategoryDefinition:text(text, weight)` {#snippetcategorydefinition-text}

向当前文本片段分类追加一条无独立 ID 的匿名候选文本，按权重参与随机抽取。显式传入空字符串 `""` 也会作为有效候选项参与抽取（常用于实现一定概率不附加描述），但传入 `nil` 或复数本地化文本会报错。

- **参数**
    - `text`（<code>string|LocalizedText</code>）— 面向玩家的匿名片段文本（`string` 或单数 `LocalizedText`，允许显式空字符串 `""`，拒绝 `nil` 与复数文本）。
    - `weight`（<code>integer</code>，可选）— 可选的正整数随机抽取权重；省略时默认为 `1`。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

### 音效状态效果构建器 · `SoundEffectDefinition` {#soundeffectdefinition}

<!-- ccb-lua-class:SoundEffectDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4221</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4221)

环境与动作音效资源的内容构建器，用于将当前音效包内的相对音频文件绑定到特定音效 ID、变体以及季节、昼夜与室内外过滤条件。Mod 作者通过 `ccb.content.SoundEffect(options)`（或仅声明预加载项的 `ccb.content.SoundEffectPreload(options)`）创建该对象并交由 `ccb.content.add` 等接口提交；音效定义不支持通过 `edit` 二次修改。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (1):**

<!-- ccb-lua-function:SoundEffectDefinition.file -->
#### `SoundEffectDefinition:file(relative_file)` {#soundeffectdefinition-file}

向当前音效定义追加一个候选音频文件相对路径；若同一音效定义追加了多个文件，播放该音效变体时可从中选取。若对 `SoundEffectPreload` 创建的实例追加了文件，提交时会转为按完整音效定义而非纯预加载记录注册。

- **参数**
    - `relative_file`（<code>string</code>）— 相对于当前激活音效包（soundpack）根目录的非空音频文件路径；绝对路径和包含 `..` 的上级目录跳转路径均会被拒绝。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

### 物种构建器 · `SpeciesDefinition` {#speciesdefinition}

<!-- ccb-lua-class:SpeciesDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3302</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3302)

怪物物种（Species）的内容构建器，用于集中定义同一物种怪物的描述、脚步声文本、流血场地类型以及全物种共享的怪物标志和情绪触发条件。Mod 作者在内容加载阶段通过 `ccb.content.Species(options)` 创建（或用 `ccb.content.edit_species(id)` 编辑当前 Mod 已暂存的定义），并通过 `ccb.content.add` 或 `ccb.content.upsert` 注册；归属该物种的所有怪物都会自动继承这些标志与触发器。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>description</code> | <code>fun(self:SpeciesDefinition, text:string&#124;LocalizedText):SpeciesDefinition</code> | 可读说明文字。 |
| <code>footsteps</code> | <code>fun(self:SpeciesDefinition, text:string&#124;LocalizedText):SpeciesDefinition</code> | `footsteps`回调函数。 |

**函数与方法 (4):**

<!-- ccb-lua-function:SpeciesDefinition.anger -->
#### `SpeciesDefinition:anger(trigger)` {#speciesdefinition-anger}

为该物种添加一个激怒触发条件（anger trigger），使归属该物种的所有怪物在遇到对应刺激时提升怒气或转入敌对攻击状态。重复添加同一触发器会自动去重。

- **参数**
    - `trigger`（<code>&#x27;STALK&#x27;|&#x27;PLAYER_WEAK&#x27;|&#x27;PLAYER_CLOSE&#x27;|&#x27;HOSTILE_SEEN&#x27;|&#x27;HURT&#x27;|&#x27;FIRE&#x27;|&#x27;FRIEND_DIED&#x27;|&#x27;FRIEND_ATTACKED&#x27;|&#x27;SOUND&#x27;|&#x27;PLAYER_NEAR_BABY&#x27;|&#x27;MATING_SEASON&#x27;|&#x27;BRIGHT_LIGHT&#x27;</code>）— 原生怪物情绪触发器枚举字符串，可选值为 `'STALK'`、`'PLAYER_WEAK'`、`'PLAYER_CLOSE'`、`'HOSTILE_SEEN'`、`'HURT'`、`'FIRE'`、`'FRIEND_DIED'`、`'FRIEND_ATTACKED'`、`'SOUND'`、`'PLAYER_NEAR_BABY'`、`'MATING_SEASON'` 或 `'BRIGHT_LIGHT'`。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:SpeciesDefinition.fear -->
#### `SpeciesDefinition:fear(trigger)` {#speciesdefinition-fear}

为该物种添加一个恐惧触发条件（fear trigger），使归属该物种的所有怪物在遇到对应情境时降低士气或倾向逃离。重复添加同一触发器会自动去重。

- **参数**
    - `trigger`（<code>&#x27;STALK&#x27;|&#x27;PLAYER_WEAK&#x27;|&#x27;PLAYER_CLOSE&#x27;|&#x27;HOSTILE_SEEN&#x27;|&#x27;HURT&#x27;|&#x27;FIRE&#x27;|&#x27;FRIEND_DIED&#x27;|&#x27;FRIEND_ATTACKED&#x27;|&#x27;SOUND&#x27;|&#x27;PLAYER_NEAR_BABY&#x27;|&#x27;MATING_SEASON&#x27;|&#x27;BRIGHT_LIGHT&#x27;</code>）— 原生怪物情绪触发器枚举字符串，可选值与 `anger` 相同（如 `'HURT'`、`'FIRE'`、`'FRIEND_DIED'`、`'FRIEND_ATTACKED'`、`'SOUND'`、`'BRIGHT_LIGHT'` 等）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:SpeciesDefinition.flag -->
#### `SpeciesDefinition:flag(flag_id)` {#speciesdefinition-flag}

为该物种添加一个原生怪物标志，使每一个属于该物种的怪物默认继承该标志属性。重复添加同一标志会自动去重。

- **参数**
    - `flag_id`（<code>string</code>）— 非空的原生怪物标志（`MonsterFlag`）ID 字符串。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:SpeciesDefinition.placate -->
#### `SpeciesDefinition:placate(trigger)` {#speciesdefinition-placate}

为该物种添加一个安抚触发条件（placate trigger），使归属该物种的所有怪物在对应条件下平息敌意或降低攻击欲望。重复添加同一触发器会自动去重。

- **参数**
    - `trigger`（<code>&#x27;STALK&#x27;|&#x27;PLAYER_WEAK&#x27;|&#x27;PLAYER_CLOSE&#x27;|&#x27;HOSTILE_SEEN&#x27;|&#x27;HURT&#x27;|&#x27;FIRE&#x27;|&#x27;FRIEND_DIED&#x27;|&#x27;FRIEND_ATTACKED&#x27;|&#x27;SOUND&#x27;|&#x27;PLAYER_NEAR_BABY&#x27;|&#x27;MATING_SEASON&#x27;|&#x27;BRIGHT_LIGHT&#x27;</code>）— 原生怪物情绪触发器枚举字符串，可选值与 `anger` 相同（如 `'PLAYER_WEAK'`、`'HOSTILE_SEEN'`、`'SOUND'` 等）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

### `SpeechPool`构建器 · `SpeechPoolDefinition` {#speechpooldefinition}

<!-- ccb-lua-class:SpeechPoolDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4072</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4072)

语音台词池（Speech Pool）的内容构建器，用于为特定说话者标签配置带传播音量的台词或发声描述列表。Mod 作者通过 `ccb.content.SpeechPool(options)` 创建（或用 `ccb.content.edit_speech_pool(id)` 编辑本 Mod 已暂存定义），既可用 `ccb.content.add` / `ccb.content.upsert` 注册完整池，也可用 `ccb.content.append_speech_pool(def)` 按 Mod 加载顺序向既有台词池追加新台词。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (1):**

<!-- ccb-lua-function:SpeechPoolDefinition.line -->
#### `SpeechPoolDefinition:line(sound, volume)` {#speechpooldefinition-line}

按声明顺序向当前语音台词池追加一条台词或发声描述及其传播音量；即使文本完全相同，重复追加也会作为独立候选条目保留。

- **参数**
    - `sound`（<code>string|LocalizedText</code>）— 面向玩家的非空台词文本或声音描述（`string` 或单数 `LocalizedText`；拒绝空文本和复数形式文本）。
    - `volume`（<code>integer</code>）— 原生有符号整数音量值，决定该声音在地图上的听觉传播距离。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

### 速度说明构建器 · `SpeedDescriptionDefinition` {#speeddescriptiondefinition}

<!-- ccb-lua-class:SpeedDescriptionDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2352</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2352)

怪物相对速度描述表（Speed Description）的内容构建器，用于配置检视怪物时根据“怪物速度与玩家速度之比”分档显示的自然语言描述。Mod 作者通过 `ccb.content.SpeedDescription(options)` 创建（或用 `ccb.content.edit_speed_description(id)` 编辑已暂存定义），提交时引擎会自动对各速度阈值排序，供 `MonsterDefinitionOptions.speed_description` 引用。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (1):**

<!-- ccb-lua-function:SpeedDescriptionDefinition.value -->
#### `SpeedDescriptionDefinition:value(threshold, descriptions)` {#speeddescriptiondefinition-value}

向当前速度描述表追加一个相对速度比值档位及其候选玩家可见描述文本列表。提交定义时引擎会自动按阈值排序各个档位。

- **参数**
    - `threshold`（<code>number</code>）— 有限的非负浮点数，表示匹配该描述档位所需的怪物相对速度阈值。
    - `descriptions`（<code>string[]</code>）— 包含 1 至 128 个非空字符串的稠密数组（`string[]`），提供该档位下可供随机选用的一组面向玩家的速度描述。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

### 开始位置构建器 · `StartLocationDefinition` {#startlocationdefinition}

<!-- ccb-lua-class:StartLocationDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3852</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3852)

角色开局出生地点（Start Location）的内容构建器，用于设定开局剧本可选出生点所匹配的大地图地形、城市规模与边缘距离范围、Z 轴层高区间及放置标志。Mod 作者通过 `ccb.content.StartLocation(options)` 创建（注意纯字符串名称按字面量保留，如需本地化翻译请传入 `ccb.content.text(...)`），并通过 `ccb.content.add` 或 `ccb.content.upsert` 提交供剧本引用。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (5):**

<!-- ccb-lua-function:StartLocationDefinition.city_distance -->
#### `StartLocationDefinition:city_distance(minimum, maximum)` {#startlocationdefinition-city_distance}

设置候选出生点大地图格距离城市边缘的最小与最大距离约束；再次设置会覆盖当前构建器先前的城市距离区间。

- **参数**
    - `minimum`（<code>integer</code>）— 非负整数，表示距离城市边缘的最小大地图格距离。
    - `maximum`（<code>integer</code>）— 不小于 `minimum` 的整数，表示距离城市边缘的最大大地图格距离。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:StartLocationDefinition.city_size -->
#### `StartLocationDefinition:city_size(minimum, maximum)` {#startlocationdefinition-city_size}

限制候选出生点所在或关联城市的规模范围；再次设置会覆盖当前构建器先前的城市规模区间。

- **参数**
    - `minimum`（<code>integer</code>）— 非负整数，表示允许匹配的最小城市规模。
    - `maximum`（<code>integer</code>）— 不小于 `minimum` 的整数，表示允许匹配的最大城市规模。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:StartLocationDefinition.flag -->
#### `StartLocationDefinition:flag(flag_id)` {#startlocationdefinition-flag}

为该出生地点添加一个原生开局放置标志（控制室内外落点等特殊出生规则）。同一出生地点中每个标志只能添加一次，重复添加会抛出错误。

- **参数**
    - `flag_id`（<code>string</code>）— 非空且在当前出生地点定义内唯一的原生开局放置标志 ID 字符串。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:StartLocationDefinition.terrain -->
#### `StartLocationDefinition:terrain(terrain_id, options)` {#startlocationdefinition-terrain}

向该出生地点追加一条允许作为出生目标的大地图地形匹配规则；可连续追加多条规则以提供多种备选地形。

- **参数**
    - `terrain_id`（<code>string</code>）— 原生大地图地形（overmap terrain）ID 或地形类型选择器字符串。
    - `options`（[<code>StartLocationTerrainOptions</code>](class-index.md#startlocationterrainoptions)，可选）— 可选的 `StartLocationTerrainOptions` 配置表：可指定 `match`（匹配模式，可选 `'exact'`、`'type'`、`'subtype'`、`'prefix'`、`'contains'`，省略时默认为 `'type'`）和 `parameters`（选定地形后应用的 `table<string, string>` 地图生成参数键值对）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:StartLocationDefinition.z_levels -->
#### `StartLocationDefinition:z_levels(minimum, maximum)` {#startlocationdefinition-z_levels}

限制搜索该出生地点时允许的大地图 Z 轴高度层范围（支持地下负层与地上正层）；再次设置会覆盖先前的层高范围。

- **参数**
    - `minimum`（<code>integer</code>）— 允许匹配的最低原生大地图 Z 层整数（可为负数）。
    - `maximum`（<code>integer</code>）— 不小于 `minimum` 的最高原生大地图 Z 层整数。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

### 子身体部件构建器 · `SubBodyPartDefinition` {#subbodypartdefinition}

<!-- ccb-lua-class:SubBodyPartDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2879</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2879)

子身体部位（Sub-Body-Part）的内容构建器，用于为主身体部位划分更精细的护甲覆盖子区域与徒手打击接触面（如上臂、前臂、手掌、指节）。Mod 作者通过 `ccb.content.SubBodyPart(options)` 创建（或用 `ccb.content.edit_sub_body_part(id)` 编辑已暂存定义），提交后可通过 `BodyPartDefinition:sub_part(id)` 关联到父级身体部位。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name</code> | <code>fun(self:SubBodyPartDefinition, text:string&#124;LocalizedText):SubBodyPartDefinition</code> | 显示名称（或稳定名称）。 |
| <code>plural_name</code> | <code>fun(self:SubBodyPartDefinition, text:string&#124;LocalizedText):SubBodyPartDefinition</code> | plural 名称回调函数。 |

**函数与方法 (2):**

<!-- ccb-lua-function:SubBodyPartDefinition.location_under -->
#### `SubBodyPartDefinition:location_under(sub_body_part_id)` {#subbodypartdefinition-location_under}

按声明顺序向该子身体部位追加一个位于其内层/下层的子身体部位 ID。若构造选项未提供 `locations_under` 且未设置过下层部位，引擎默认以该子部位自身作为底层位置。

- **参数**
    - `sub_body_part_id`（<code>string</code>）— 非空的已存在或同一内容事务中定义的下层 `SubBodyPart` ID 字符串。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:SubBodyPartDefinition.unarmed_damage -->
#### `SubBodyPartDefinition:unarmed_damage(damage_type, amount)` {#subbodypartdefinition-unarmed_damage}

设置以该子身体部位作为徒手攻击接触面时附带的指定类型基础伤害；对同一伤害类型重复设置会覆盖先前的数值。

- **参数**
    - `damage_type`（<code>string</code>）— 非空的原生伤害类型（`DamageType`）ID 字符串。
    - `amount`（<code>number</code>）— 有限的浮点数，表示该伤害类型的徒手基础伤害值。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

### 招式构建器 · `TechniqueDefinition` {#techniquedefinition}

<!-- ccb-lua-class:TechniqueDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4404</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4404)

武术与近战招式（Technique）的内容构建器，用于定义自动触发或主动施放的近战战技、擒拿动作、相邻格破坏招式及骑乘冲锋伤害加成。Mod 作者通过 `ccb.content.Technique(options)` 创建（或用 `ccb.content.edit_technique(id)` 编辑已暂存招式），配置武器限制、伤害与耗时倍率及 Lua 条件/结算回调后，通过 `ccb.content.add` 或 `ccb.content.upsert` 提交。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (12):**

<!-- ccb-lua-function:TechniqueDefinition.accuracy_bonus -->
#### `TechniqueDefinition:accuracy_bonus(bonus)` {#techniquedefinition-accuracy_bonus}

设置触发或施展该招式时的近战命中加值（或负向减值）；重复设置会覆盖先前的命中修正。

- **参数**
    - `bonus`（<code>number</code>）— 区间在 `[-20, 20]` 内的有限浮点数命中修正值，超出范围会抛出运行时错误。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:TechniqueDefinition.active_when -->
#### `TechniqueDefinition:active_when(handler_id)` {#techniquedefinition-active_when}

绑定判定该招式在菜单展示、起手、持续或目标校验阶段是否可用的 Lua 条件回调；与构造选项中的 `active_when` 共用同一槽位，后设置的回调名称会覆盖前者。

- **参数**
    - `handler_id`（<code>string</code>）— 通过 `ccb.runtime.handler` 注册的非空回调名称；回调接收 `CcbTechniqueConditionPayload` 状态快照表，并须返回单个布尔值表示招式当前是否可用。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:TechniqueDefinition.attack_vector -->
#### `TechniqueDefinition:attack_vector(attack_vector_id)` {#techniquedefinition-attack_vector}

按顺序为该招式追加一个允许用于发招的原生攻击载体（Attack Vector，如持握武器或指定肢体接触面）。

- **参数**
    - `attack_vector_id`（<code>string</code>）— 非空的原生攻击载体（`AttackVector`）ID 字符串。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:TechniqueDefinition.charge_damage -->
#### `TechniqueDefinition:charge_damage(handler_id)` {#techniquedefinition-charge_damage}

绑定骑乘冲锋近战攻击的自定义伤害倍率回调（覆盖先前的设置）。该回调仅在角色处于骑乘状态、坐骑速度为正且完成移动后的冲锋近战攻击前触发，其他攻击不会触发；返回值会被原生逻辑钳制到 `[1, max_multiplier]`，若回调无效或报错则回退至原生速度冲锋公式。

- **参数**
    - `handler_id`（<code>string</code>）— 通过 `ccb.runtime.handler` 注册的非空回调名称；回调接收 `CcbMountedChargeDamagePayload` 并返回单个有限数字作为冲锋伤害倍率。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:TechniqueDefinition.cooldown_duration -->
#### `TechniqueDefinition:cooldown_duration(handler_id)` {#techniquedefinition-cooldown_duration}

绑定主动招式的动态冷却时长计算回调（覆盖先前的设置）。该回调仅在角色实际尝试施放招式时运行，绘制 UI 或查询招式可用状态时不会触发，因此应保持无副作用；若返回值无效或回调报错，引擎自动回退到定义上的基础冷却时间。

- **参数**
    - `handler_id`（<code>string</code>）— 通过 `ccb.runtime.handler` 注册的非空回调名称；回调接收 `CcbTechniqueCooldownPayload`，并须返回 `0..86400` 游戏秒范围内的单个有限数字（向上取整到整秒）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:TechniqueDefinition.damage_multiplier -->
#### `TechniqueDefinition:damage_multiplier(damage_type, multiplier)` {#techniquedefinition-damage_multiplier}

设置该招式对指定伤害类型的伤害倍率；若此前已为同一伤害类型配置过倍率，新倍率会替换旧值。

- **参数**
    - `damage_type`（<code>string</code>）— 非空的原生伤害类型（`DamageType`）ID 字符串。
    - `multiplier`（<code>number</code>）— 区间在 `(0, 10]` 内（严格大于 `0` 且不超过 `10`）的有限浮点数伤害倍率。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:TechniqueDefinition.flag -->
#### `TechniqueDefinition:flag(flag_id)` {#techniquedefinition-flag}

为该招式添加一个原生招式标志；重复添加同一标志会自动去重。

- **参数**
    - `flag_id`（<code>string</code>）— 非空的原生招式标志 ID 字符串。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:TechniqueDefinition.move_cost_multiplier -->
#### `TechniqueDefinition:move_cost_multiplier(multiplier)` {#techniquedefinition-move_cost_multiplier}

设置施展该招式时的行动点（move cost）耗时倍率；重复设置会覆盖先前的倍率。

- **参数**
    - `multiplier`（<code>number</code>）— 区间在 `(0, 10]` 内（严格大于 `0` 且不超过 `10`）的有限浮点数行动耗时倍率。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:TechniqueDefinition.on_apply -->
#### `TechniqueDefinition:on_apply(handler_id)` {#techniquedefinition-on_apply}

绑定招式命中并在每次重复打击（repetition）完成原生效果结算后运行的自定义 Lua 应用回调；注意该回调与针对相邻地形格的 `position_plan` 互斥。

- **参数**
    - `handler_id`（<code>string</code>）— 通过 `ccb.runtime.handler` 注册的非空回调名称；回调接收包含攻击者、受击目标、当前连击序号及调整后总伤害的 `CcbTechniqueApplicationContext`。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:TechniqueDefinition.requires_skill -->
#### `TechniqueDefinition:requires_skill(skill_id, level)` {#techniquedefinition-requires_skill}

为该招式追加一项发动所需的最低技能等级要求；可多次追加以要求多个技能同时达标。

- **参数**
    - `skill_id`（<code>string</code>）— 非空的原生技能（`Skill`）ID 字符串。
    - `level`（<code>integer</code>）— 非负整数，表示施展该招式所需的最低技能等级。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:TechniqueDefinition.style -->
#### `TechniqueDefinition:style(style_id)` {#techniquedefinition-style}

将当前招式直接追加到指定武术流派（Martial Art Style）的招式列表中，不会替换该流派原有的增益效果或习得条件，且随当前内容事务一同提交或回滚。

- **参数**
    - `style_id`（<code>string</code>）— 非空的已存在或当前内容事务中已暂存的武术流派（`MartialArt`）ID 字符串。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:TechniqueDefinition.weapon_category -->
#### `TechniqueDefinition:weapon_category(category_id)` {#techniquedefinition-weapon_category}

为该招式添加一个允许使用的武器类别；添加多个武器类别时按“或”关系匹配（持握其中任意一类武器即可施展）。

- **参数**
    - `category_id`（<code>string</code>）— 非空的原生武器类别（`WeaponCategory`）ID 字符串。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

### 地形构建器 · `TerrainDefinition` {#terraindefinition}

<!-- ccb-lua-class:TerrainDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4688</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4688)

地图格地形（Terrain）的内容构建器，用于新建或通过 `copy_from` 继承地表、墙体、门窗等地形的外观、移动耗时、透光性、破坏与射击抗性及交互变换目标。Mod 作者在内容加载阶段通过 `ccb.content.Terrain(options)` 创建该对象，配置地形标志与检视回调后通过 `ccb.content.add` 或 `ccb.content.upsert` 提交。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (2):**

<!-- ccb-lua-function:TerrainDefinition.flag -->
#### `TerrainDefinition:flag(flag_id)` {#terraindefinition-flag}

向当前地形定义添加一个原生地形标志（如 `TRANSPARENT`、`DOOR`、`FLAMMABLE` 等）；重复添加同一标志会自动去重。

- **参数**
    - `flag_id`（<code>string</code>）— 非空的原生地形标志 ID 字符串。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:TerrainDefinition.on_examine -->
#### `TerrainDefinition:on_examine(handler_id)` {#terraindefinition-on_examine}

绑定角色在地图上检视（examine）该地形格时触发的自定义 Lua 回调；再次绑定会覆盖先前设置的检视回调。触发时回调接收包含 `target_kind`（`"terrain"`）、`target_id`、`terrain_id`、`furniture_id`、`character`（检视者 `GameHandle`）及 `position`（`abs_ms` 绝对地图格坐标表）的载荷表。

- **参数**
    - `handler_id`（<code>string</code>）— 通过 `ccb.runtime.handler` 在当前 Mod 中注册的非空检视回调函数名称。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

### 工具工具品质构建器 · `ToolQualityDefinition` {#toolqualitydefinition}

<!-- ccb-lua-class:ToolQualityDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6127</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6127)

工具品质（Tool Quality，如撬动、切割、拧螺丝等能力指标）的内容构建器，用于注册新的工具品质类型及其各等级的用途提示。Mod 作者通过 `ccb.content.ToolQuality(options)` 创建（或用 `ccb.content.edit_tool_quality(id)` 编辑已暂存定义）并提交后，即可在物品、制作配方、拆解要求与肢体自带品质中引用该品质 ID。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (1):**

<!-- ccb-lua-function:ToolQualityDefinition.usage -->
#### `ToolQualityDefinition:usage(level, text)` {#toolqualitydefinition-usage}

为该工具品质追加一条在指定品质等级下展示给玩家的常见用途说明文本（用于物品详情与工具品质界面提示）。

- **参数**
    - `level`（<code>integer</code>）— 非负原生整数（`0..INT_MAX`），表示该用途说明对应的工具品质等级。
    - `text`（<code>string</code>）— 面向玩家的非空用途描述字符串。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

### 特性分组构建器 · `TraitGroupDefinition` {#traitgroupdefinition}

<!-- ccb-lua-class:TraitGroupDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4917</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4917)

特性与变异随机组（Trait Group）的内容构建器，用于配置按权重随机抽取单个特性、特定变异变体或嵌套子特性组的候选池（常用于 NPC 随机生成、剧本初始特性或变异池）。Mod 作者通过 `ccb.content.TraitGroup(options)` 创建并添加权重条目，随后通过 `ccb.content.add` 或 `ccb.content.upsert` 注册。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (2):**

<!-- ccb-lua-function:TraitGroupDefinition.group -->
#### `TraitGroupDefinition:group(group_id, weight)` {#traitgroupdefinition-group}

向当前特性随机组追加一个对既有子特性组的嵌套权重引用；随机抽中该项时将继续从被引用的子特性组中抽取。

- **参数**
    - `group_id`（<code>string</code>）— 非空的已存在特性组（`TraitGroup`）ID 字符串。
    - `weight`（<code>integer</code>）— 正整数（严格大于 `0`），表示该子特性组在当前组内的相对抽取权重。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:TraitGroupDefinition.trait -->
#### `TraitGroupDefinition:trait(trait_id, weight, variant)` {#traitgroupdefinition-trait}

向当前特性随机组追加一个具体的原生特性或变异条目及其抽取权重，并可选择指定赋予该变异时采用的变异变体。

- **参数**
    - `trait_id`（<code>string</code>）— 非空的原生特性/变异（`Mutation`）ID 字符串。
    - `weight`（<code>integer</code>）— 正整数（严格大于 `0`），表示该特性在当前组内的相对抽取权重。
    - `variant`（<code>string</code>，可选）— 可选的原生变异变体（mutation variant）ID 字符串；省略时不锁定特定变体。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

### 陷阱构建器 · `TrapDefinition` {#trapdefinition}

<!-- ccb-lua-class:TrapDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4532</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4532)

地图陷阱与地面装置（Trap，如尖刺坑、捕兽夹、集水漏斗、睡垫等）的内容构建器，用于定义陷阱的发现与闪避难度、拆除难度与回收掉落物、原生触发动作及 Lua 触发拦截回调。Mod 作者通过 `ccb.content.Trap(options)` 创建该对象，并通过 `ccb.content.add` 或 `ccb.content.upsert` 提交。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (3):**

<!-- ccb-lua-function:TrapDefinition.drop -->
#### `TrapDefinition:drop(item_id, quantity, charges)` {#trapdefinition-drop}

向陷阱成功拆除后的回收掉落物列表中追加一种物品条目；可多次追加以配置拆解后掉落的多种组件。

- **参数**
    - `item_id`（<code>string</code>）— 非空的原生物品（`Item`）ID 字符串，表示拆除陷阱时产出的物品类型。
    - `quantity`（<code>integer</code>，可选）— 可选的正整数掉落件数；省略时默认为 `1`。
    - `charges`（<code>integer</code>，可选）— 可选的正整数单件充能数或按充能计数物品的数量；省略时默认为 `1`。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:TrapDefinition.flag -->
#### `TrapDefinition:flag(flag_id)` {#trapdefinition-flag}

为该陷阱添加一个原生陷阱标志；例如添加 `CONSUME_ON_TRIGGER` 后，只要 Lua 触发回调判定为已处理或原生陷阱动作成功完成，引擎就会移除该地面陷阱。

- **参数**
    - `flag_id`（<code>string</code>）— 非空的原生陷阱标志 ID 字符串（如 `'CONSUME_ON_TRIGGER'` 等）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:TrapDefinition.on_trigger -->
#### `TrapDefinition:on_trigger(handler_id)` {#trapdefinition-on_trigger}

绑定生物踩踏、投掷物落入或环境因素触发该陷阱时运行的自定义 Lua 回调（后设置的回调会覆盖前者）。回调返回 `true` 时引擎继续执行陷阱定义的原生 `action`；返回 `false` 或 `nil` 则标记本次触发已被 Lua 接管处理而不执行原生动作。

- **参数**
    - `handler_id`（<code>string</code>）— 通过 `ccb.runtime.handler` 注册的非空回调名称；回调接收 `CcbTrapTriggerContext`（含 `trap_id`、`abs_ms` 绝对坐标表 `position`、可选生物句柄 `creature` 及 `'creature'&#124;'item'&#124;'environment'` 类型的 `trigger_kind`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

### 载具颜色调色板构建器 · `VehicleColorPaletteDefinition` {#vehiclecolorpalettedefinition}

<!-- ccb-lua-class:VehicleColorPaletteDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2283</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2283)

载具配色调色板（Vehicle Color Palette）的内容构建器，用于在生成载具时将部件按 ID 模糊前缀归组，并按权重随机抽取协调的外观涂装颜色。Mod 作者通过 `ccb.content.VehicleColorPalette(options)` 创建该对象，配置一个或多个部件配色组后交由 `ccb.content.add` 或 `ccb.content.upsert` 注册。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (1):**

<!-- ccb-lua-function:VehicleColorPaletteDefinition.group -->
#### `VehicleColorPaletteDefinition:group(fuzzy_ids, colors)` {#vehiclecolorpalettedefinition-group}

向当前载具配色调色板追加一个部件颜色组：生成载具时，匹配组内任一模糊部件 ID 前缀的部件将按权重从该组颜色池中选取涂装颜色。

- **参数**
    - `fuzzy_ids`（<code>string[]</code>）— 包含 1 至 4096 个非空字符串的稠密数组（`string[]`），指定映射到该颜色组的载具部件 ID 模糊前缀列表。
    - `colors`（<code>table[]</code>）— 包含 1 至 4096 个二元表的稠密数组（`table[]`），每项格式必须为 `{ color_name, positive_weight }`（非空原生颜色名与大于 `0` 的整数抽取权重）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

### 载具分组构建器 · `VehicleGroupDefinition` {#vehiclegroupdefinition}

<!-- ccb-lua-class:VehicleGroupDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3616</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3616)

载具随机组（Vehicle Group）的内容构建器，用于定义地图生成与道路、车库刷车点按权重随机抽取具体载具原型的候选列表。Mod 作者通过 `ccb.content.VehicleGroup(options)` 创建（或用 `ccb.content.edit_vehicle_group(id)` 编辑已暂存定义），并通过 `ccb.content.add` 或 `ccb.content.upsert` 注册。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (1):**

<!-- ccb-lua-function:VehicleGroupDefinition.vehicle -->
#### `VehicleGroupDefinition:vehicle(vehicle_id, weight)` {#vehiclegroupdefinition-vehicle}

向当前载具随机组追加一种候选载具原型及其随机抽取权重。

- **参数**
    - `vehicle_id`（<code>string</code>）— 非空的原生载具原型（`Vehicle`）ID 字符串。
    - `weight`（<code>integer</code>）— 正整数（严格大于 `0`），表示该载具原型在当前组中的相对抽取权重。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

### 维生素构建器 · `VitaminDefinition` {#vitamindefinition}

<!-- ccb-lua-class:VitaminDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6209</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6209)

维生素、毒素、药物代谢物及生理计数器（Vitamin）的内容构建器，用于定义角色体内微量物质的累积上下限、按回合自然消耗或生成速率、缺乏症与过量症强度区间及代谢转化产物。Mod 作者通过 `ccb.content.Vitamin(options)` 创建（或用 `ccb.content.edit_vitamin(id)` 编辑已暂存定义），配置完成后通过 `ccb.content.add` 或 `ccb.content.upsert` 提交。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (5):**

<!-- ccb-lua-function:VitaminDefinition.decays_into -->
#### `VitaminDefinition:decays_into(vitamin_id, rate)` {#vitamindefinition-decays_into}

配置该维生素在按时间自然消耗或代谢时，同步按给定比例转化为另一种目标维生素（或毒素、计数器）的规则；可多次添加以同时转化为多种物质。

- **参数**
    - `vitamin_id`（<code>string</code>）— 非空的已存在或同一内容事务中定义的目标 `Vitamin` ID 字符串。
    - `rate`（<code>integer</code>）— 原生有符号整数（`INT_MIN..INT_MAX`），表示每消耗 1 单位当前物质时向目标物质累加的原生比例量。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:VitaminDefinition.deficiency_range -->
#### `VitaminDefinition:deficiency_range(start, finish)` {#vitamindefinition-deficiency_range}

按效果强度递增顺序（第 1 次对应强度 1，第 2 次对应强度 2，依此类推）追加一段触发缺乏症效果（由构造选项 `deficiency` 指定）的体内含量闭区间。

- **参数**
    - `start`（<code>integer</code>）— 原生有符号整数，表示该强度等级缺乏症含量闭区间的起始端点。
    - `finish`（<code>integer</code>）— 原生有符号整数，表示该强度等级缺乏症含量闭区间的结束端点（引擎对正序或逆序端点均按闭区间包含判定）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:VitaminDefinition.excess_range -->
#### `VitaminDefinition:excess_range(start, finish)` {#vitamindefinition-excess_range}

按效果强度递增顺序（第 1 次对应强度 1，第 2 次对应强度 2，依此类推）追加一段触发过量症效果（由构造选项 `excess` 指定）的体内含量闭区间。

- **参数**
    - `start`（<code>integer</code>）— 原生有符号整数，表示该强度等级过量症含量闭区间的起始端点。
    - `finish`（<code>integer</code>）— 原生有符号整数，表示该强度等级过量症含量闭区间的结束端点（引擎对正序或逆序端点均按闭区间包含判定）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:VitaminDefinition.flag -->
#### `VitaminDefinition:flag(flag)` {#vitamindefinition-flag}

为该维生素定义添加一个原生维生素标志；重复添加同一标志会自动去重。

- **参数**
    - `flag`（<code>string</code>）— 非空的原生维生素标志字符串。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:VitaminDefinition.weight_micrograms -->
#### `VitaminDefinition:weight_micrograms(micrograms)` {#vitamindefinition-weight_micrograms}

设置每 1 单位该维生素对应的物理质量（微克），用于食物营养成分换算与剂量展示；重复设置会覆盖先前的值。

- **参数**
    - `micrograms`（<code>integer</code>）— 正原生整数（`1..INT_MAX`），表示每单位该物质所含的微克（μg）质量。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

### 弱点设置构建器 · `WeakpointSetDefinition` {#weakpointsetdefinition}

<!-- ccb-lua-class:WeakpointSetDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2700</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2700)

怪物弱点集（Weakpoint Set）的内容构建器，用于定义护甲缝隙、关节与要害部位的命中覆盖权重、分伤害类型的护甲/伤害/暴击修正及命中弱点附加效果。Mod 作者通过 `ccb.content.WeakpointSet(options)` 创建后，必须先用 `:weakpoint(options)` 声明弱点条目，再按 `weakpoint_id` 配置对应的倍率与效果；提交时引擎会按 `coverage` 升序排列弱点。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (6):**

<!-- ccb-lua-function:WeakpointSetDefinition.armor_multiplier -->
#### `WeakpointSetDefinition:armor_multiplier(weakpoint_id, damage_type, value)` {#weakpointsetdefinition-armor_multiplier}

为当前弱点集中已声明的指定弱点设置针对某种伤害类型的目标有效护甲倍率（如小于 `1.0` 表示削减有效护甲）；对同一弱点与伤害类型重复设置会覆盖旧值。

- **参数**
    - `weakpoint_id`（<code>string</code>）— 当前构建器上已通过 `:weakpoint(options)` 先行声明的弱点 ID 字符串（未声明会直接报错）。
    - `damage_type`（<code>string</code>）— 非空的原生伤害类型（`DamageType`）ID 字符串。
    - `value`（<code>number</code>）— 有限的浮点数，表示命中该弱点时目标对应类型护甲所乘的系数。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:WeakpointSetDefinition.armor_penalty -->
#### `WeakpointSetDefinition:armor_penalty(weakpoint_id, damage_type, value)` {#weakpointsetdefinition-armor_penalty}

为当前弱点集中已声明的指定弱点设置针对某种伤害类型的固定护甲减值（flat armor penalty）；对同一弱点与伤害类型重复设置会覆盖旧值。

- **参数**
    - `weakpoint_id`（<code>string</code>）— 当前构建器上已通过 `:weakpoint(options)` 先行声明的弱点 ID 字符串。
    - `damage_type`（<code>string</code>）— 非空的原生伤害类型（`DamageType`）ID 字符串。
    - `value`（<code>number</code>）— 有限的浮点数，表示命中该弱点时从目标对应伤害类型护甲中扣减的数值。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:WeakpointSetDefinition.critical_multiplier -->
#### `WeakpointSetDefinition:critical_multiplier(weakpoint_id, damage_type, value)` {#weakpointsetdefinition-critical_multiplier}

为当前弱点集中已声明的指定弱点设置暴击命中时针对某种伤害类型的伤害倍率；对同一弱点与伤害类型重复设置会覆盖旧值。

- **参数**
    - `weakpoint_id`（<code>string</code>）— 当前构建器上已通过 `:weakpoint(options)` 先行声明的弱点 ID 字符串。
    - `damage_type`（<code>string</code>）— 非空的原生伤害类型（`DamageType`）ID 字符串。
    - `value`（<code>number</code>）— 有限的浮点数，表示暴击命中该弱点时对应伤害类型的伤害乘数。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:WeakpointSetDefinition.damage_multiplier -->
#### `WeakpointSetDefinition:damage_multiplier(weakpoint_id, damage_type, value)` {#weakpointsetdefinition-damage_multiplier}

为当前弱点集中已声明的指定弱点设置普通命中时针对某种伤害类型的伤害倍率；对同一弱点与伤害类型重复设置会覆盖旧值。

- **参数**
    - `weakpoint_id`（<code>string</code>）— 当前构建器上已通过 `:weakpoint(options)` 先行声明的弱点 ID 字符串。
    - `damage_type`（<code>string</code>）— 非空的原生伤害类型（`DamageType`）ID 字符串。
    - `value`（<code>number</code>）— 有限的浮点数，表示普通命中该弱点时对应伤害类型的伤害乘数。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:WeakpointSetDefinition.effect -->
#### `WeakpointSetDefinition:effect(weakpoint_id, options)` {#weakpointsetdefinition-effect}

为当前弱点集中已声明的指定弱点追加一条命中时概率施加的状态效果规则；同一弱点可追加多条独立效果。

- **参数**
    - `weakpoint_id`（<code>string</code>）— 当前构建器上已通过 `:weakpoint(options)` 先行声明的弱点 ID 字符串。
    - `options`（[<code>WeakpointEffectOptions</code>](class-index.md#weakpointeffectoptions)）— `WeakpointEffectOptions` 配置表：必填 `effect`（已存在或同事务定义的 `EffectType` ID）；可选填 `chance`（`0..100` 触发百分比概率，默认 `100`）、`permanent`（是否永久生效，默认 `false`）、`duration_min_turns` / `duration_max_turns`（持续回合范围，默认 `0`）、`intensity_min` / `intensity_max`（强度范围，默认 `1`）、`damage_required_min` / `damage_required_max`（所需伤害百分比区间，默认 `0..100`）和 `message`（命中提示消息）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:WeakpointSetDefinition.weakpoint -->
#### `WeakpointSetDefinition:weakpoint(options)` {#weakpointsetdefinition-weakpoint}

在当前弱点集中声明并追加一个新的弱点部位条目；`id` 在当前集合内必须非空且唯一，且必须在为其配置护甲/伤害倍率或附加效果之前先行声明。

- **参数**
    - `options`（[<code>WeakpointDefinitionOptions</code>](#weakpointdefinitionoptions)）— `WeakpointDefinitionOptions` 配置表：必填集内唯一的非空弱点 `id`；可选填 `name`（面向玩家的弱点名称）、`coverage`（非负有限浮点数命中抽取权重，默认 `100`）、`good`（命中该点是否有利于攻击者，默认 `true`）及 `head`（是否为头部弱点，默认 `false`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

### 武器分类构建器 · `WeaponCategoryDefinition` {#weaponcategorydefinition}

<!-- ccb-lua-class:WeaponCategoryDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6462</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6462)

武器类别（Weapon Category，如长剑、短刀、长柄武器等）的内容构建器，用于定义供武术流派、招式限制和战斗熟练度关联的武器分类标签。Mod 作者通过 `ccb.content.WeaponCategory(options)` 创建（或用 `ccb.content.edit_weapon_category(id)` 编辑已暂存定义），并通过 `ccb.content.add` 或 `ccb.content.upsert` 提交。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (1):**

<!-- ccb-lua-function:WeaponCategoryDefinition.proficiency -->
#### `WeaponCategoryDefinition:proficiency(proficiency_id)` {#weaponcategorydefinition-proficiency}

为当前武器类别追加一项关联的战斗或武器熟练度（Proficiency），使角色使用该类别武器战斗时应用并训练对应的熟练度。

- **参数**
    - `proficiency_id`（<code>string</code>）— 非空的已存在或同一内容事务中定义的熟练度（`Proficiency`）ID 字符串。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

### 天气生成器构建器 · `WeatherGeneratorDefinition` {#weathergeneratordefinition}

<!-- ccb-lua-class:WeatherGeneratorDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4868</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4868)

区域天气生成器（Weather Generator）的内容构建器，用于配置维度或区域的气象站气候、基础温湿度与风力气压参数，以及排除或强制纳入的天气黑白名单。Mod 作者通过 `ccb.content.WeatherGenerator(options)` 创建（支持用 `inherits` 继承已有或同事务在先定义的生成器），并通过 `ccb.content.add` 或 `ccb.content.upsert` 提交。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (4):**

<!-- ccb-lua-function:WeatherGeneratorDefinition.blacklisted_weather -->
#### `WeatherGeneratorDefinition:blacklisted_weather(weather_id)` {#weathergeneratordefinition-blacklisted_weather}

将指定天气类型加入该天气生成器的排除黑名单，阻止其生成此天气。若生成器通过 `inherits` 继承了父定义，首次添加将启用当前定义的黑名单并按序追加。

- **参数**
    - `weather_id`（<code>string</code>）— 非空的被排除天气类型（`WeatherType`）ID 字符串。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:WeatherGeneratorDefinition.clear_blacklist -->
#### `WeatherGeneratorDefinition:clear_blacklist()` {#weathergeneratordefinition-clear_blacklist}

将当前天气生成器的黑名单显式重置为空列表（用于清空从父生成器继承来的黑名单）；此后再通过 `:blacklisted_weather(weather_id)` 添加条目时会在空列表基础上重新追加。

- **参数**
    - 无需传参
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:WeatherGeneratorDefinition.clear_whitelist -->
#### `WeatherGeneratorDefinition:clear_whitelist()` {#weathergeneratordefinition-clear_whitelist}

将当前天气生成器的白名单显式重置为空列表（用于清空从父生成器继承来的强制白名单）；此后再通过 `:whitelisted_weather(weather_id)` 添加条目时会在空列表基础上重新追加。

- **参数**
    - 无需传参
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:WeatherGeneratorDefinition.whitelisted_weather -->
#### `WeatherGeneratorDefinition:whitelisted_weather(weather_id)` {#weathergeneratordefinition-whitelisted_weather}

将指定天气类型强制加入当前天气生成器的候选白名单；可连续追加多种天气类型。

- **参数**
    - `weather_id`（<code>string</code>）— 非空的强制纳入天气类型（`WeatherType`）ID 字符串。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

### 天气类型构建器 · `WeatherTypeDefinition` {#weathertypedefinition}

<!-- ccb-lua-class:WeatherTypeDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4003</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4003)

天气类型（Weather Type）的内容构建器，用于定义具体天气的视野/射程/光照/温度修正、降水与音效类别、粒子动画与屏幕色调、暴露被动效果及自定义气象条件回调。Mod 作者通过 `ccb.content.WeatherType(options)` 创建（或用 `ccb.content.edit_weather_type(id)` 编辑已暂存定义），并通过 `ccb.content.add` 或 `ccb.content.upsert` 提交。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (7):**

<!-- ccb-lua-function:WeatherTypeDefinition.animation -->
#### `WeatherTypeDefinition:animation(options)` {#weathertypedefinition-animation}

设置处于该天气时地图界面绘制的雨雪或粒子动画参数；重复设置会覆盖先前的动画配置。

- **参数**
    - `options`（[<code>WeatherAnimationOptions</code>](class-index.md#weatheranimationoptions)）— `WeatherAnimationOptions` 配置表，包含 `factor`（非负粒子密度系数）、`color`（原生颜色名）与 `symbol`（单个 Unicode 码位字符）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:WeatherTypeDefinition.condition -->
#### `WeatherTypeDefinition:condition(handler_id)` {#weathertypedefinition-condition}

绑定根据实时采样温湿度、气压、风力、昼夜与所在维度判断该天气是否允许出现的 Lua 条件回调；若未绑定条件回调，该天气在满足前置天气要求时视为无条件可用。

- **参数**
    - `handler_id`（<code>string</code>）— 通过 `ccb.runtime.handler` 注册的具名回调 ID；回调接收 `WeatherConditionPayload` 气象采样表，且必须返回单个布尔值。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:WeatherTypeDefinition.debug_actions -->
#### `WeatherTypeDefinition:debug_actions(options)` {#weathertypedefinition-debug_actions}

配置仅在调试天气菜单（debug weather menu）中手动选中切换天气时按“先离开旧天气、后进入新天气”顺序运行的调试回调。常规天气自然演变不会触发这些回调，且回调报错会直接报告而不会回退至旧版动作。

- **参数**
    - `options`（[<code>WeatherDebugActionsOptions</code>](class-index.md#weatherdebugactionsoptions)）— `WeatherDebugActionsOptions` 配置表，可选填 `enter_handler`（调试菜单切入该天气前触发的回调名）和 `leave_handler`（调试菜单离开该天气前触发的回调名）；回调均接收 `WeatherDebugActionPayload`。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:WeatherTypeDefinition.duration -->
#### `WeatherTypeDefinition:duration(minimum_turns, maximum_turns)` {#weathertypedefinition-duration}

设置该天气每次出现时持续的游戏回合数随机区间；重复设置会覆盖先前的持续时间范围。

- **参数**
    - `minimum_turns`（<code>integer</code>）— 正整数，表示该天气最短持续的游戏回合数。
    - `maximum_turns`（<code>integer</code>）— 不小于 `minimum_turns` 的整数，表示该天气最长持续的游戏回合数。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:WeatherTypeDefinition.passive_effect -->
#### `WeatherTypeDefinition:passive_effect(options)` {#weathertypedefinition-passive_effect}

向该天气追加一条对暴露在天气中的角色周期性判定的被动状态效果（如潮湿、酸雨灼伤、辐射或异常天气侵蚀）；可多次追加多条效果。

- **参数**
    - `options`（[<code>WeatherPassiveEffectOptions</code>](class-index.md#weatherpassiveeffectoptions)）— `WeatherPassiveEffectOptions` 配置表：必填 `effect`（原生角色效果 ID）；可选填 `minimum_duration_turns`（默认 `1`）、`maximum_duration_turns`（默认同最小回合）、`intensity`（正整数强度，默认 `1`）、`body_part`（目标身体部位 ID，留空则作用于全身）、`environmental`（是否受环境防护减免，默认 `true`）、载具内外免疫与触发百分比概率（`immune_*` / `chance_*`）、`message` / `npc_message` 提示文本以及 `environmental_resistance`（部位类型到环境防护阈值的映射表）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:WeatherTypeDefinition.requires -->
#### `WeatherTypeDefinition:requires(weather_id)` {#weathertypedefinition-requires}

为该天气追加一项前置天气要求，限制仅当当前激活天气匹配所列前置天气时才允许过渡到本天气。

- **参数**
    - `weather_id`（<code>string</code>）— 原生已存在或同一内容事务中定义的前置 `WeatherType` ID 字符串。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:WeatherTypeDefinition.tint -->
#### `WeatherTypeDefinition:tint(options)` {#weathertypedefinition-tint}

设置该天气生效时的全局画面染色（RGB 色调与混合强度）；重复设置会覆盖先前的染色配置。

- **参数**
    - `options`（[<code>WeatherTintOptions</code>](class-index.md#weathertintoptions)）— `WeatherTintOptions` 配置表，包含 `0..255` 的整数通道 `red`、`green`、`blue`，以及可选的 `0..1` 混合强度 `strength`（省略时默认为 `1.0`）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

### 伤口构建器 · `WoundDefinition` {#wounddefinition}

<!-- ccb-lua-class:WoundDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2908</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2908)

创伤类型（Wound，如擦伤、割裂、瘀伤、骨折等）的内容构建器，用于定义伤口的疼痛与愈合回合范围、自然受创候选筛选规则（伤害类型、伤害区间、部位类型）、肢体功能评分惩罚及恶化演进概率。Mod 作者通过 `ccb.content.Wound(options)` 创建（或用 `ccb.content.edit_wound(id)` 编辑已暂存定义），并通过 `ccb.content.add` 或 `ccb.content.upsert` 提交。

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

添加一种在自然受创结算时可产生该创伤的伤害类型；同一创伤定义内每种伤害类型只能添加一次，重复添加会报错。

- **参数**
    - `id`（<code>string</code>）— 已存在或同一内容事务中定义的 `DamageType` ID 字符串（在当前创伤内必须唯一）。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:WoundDefinition.forbid_body_part_type -->
#### `WoundDefinition:forbid_body_part_type(kind)` {#wounddefinition-forbid_body_part_type}

在自然受创候选筛选中禁止该创伤出现在指定解剖学类型的身体部位上；同一部位类型不能重复添加，也不能与 `require_body_part_type` 声明的类型重叠。

- **参数**
    - `kind`（<code>&#x27;head&#x27;|&#x27;torso&#x27;|&#x27;sensor&#x27;|&#x27;mouth&#x27;|&#x27;arm&#x27;|&#x27;hand&#x27;|&#x27;leg&#x27;|&#x27;foot&#x27;|&#x27;wing&#x27;|&#x27;tail&#x27;|&#x27;other&#x27;</code>）— 原生解剖学部位类型枚举字符串，可选值为 `'head'`、`'torso'`、`'sensor'`、`'mouth'`、`'arm'`、`'hand'`、`'leg'`、`'foot'`、`'wing'`、`'tail'` 或 `'other'`。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:WoundDefinition.limb_score -->
#### `WoundDefinition:limb_score(id, penalty)` {#wounddefinition-limb_score}

为该创伤添加一项对所在部位肢体功能评分（Limb Score，如抓握、操纵、移动、视觉等）的惩罚比例；同一创伤内每个 `LimbScore` ID 只能配置一次。

- **参数**
    - `id`（<code>string</code>）— 已存在或同一内容事务中定义的 `LimbScore` ID 字符串（在当前创伤内必须唯一）。
    - `penalty`（<code>number</code>）— 区间在 `[0.0, 1.0]` 内的有限浮点数惩罚系数。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:WoundDefinition.progression -->
#### `WoundDefinition:progression(id, chance)` {#wounddefinition-progression}

添加一条创伤恶化或演进规则，使该伤口在演进判定时按给定百分比概率转化为另一种目标创伤；目标创伤不可为自身，且同一目标创伤 ID 不可重复添加。

- **参数**
    - `id`（<code>string</code>）— 已存在或同一内容事务中定义的非自身 `Wound` ID 字符串。
    - `chance`（<code>integer</code>）— 区间在 `0..100` 内的整数百分比演进概率。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:WoundDefinition.require_body_part_type -->
#### `WoundDefinition:require_body_part_type(kind)` {#wounddefinition-require_body_part_type}

在自然受创候选筛选中要求受击部位必须属于指定的解剖学部位类型；不可重复添加同一类型，也不可与 `forbid_body_part_type` 冲突。

- **参数**
    - `kind`（<code>&#x27;head&#x27;|&#x27;torso&#x27;|&#x27;sensor&#x27;|&#x27;mouth&#x27;|&#x27;arm&#x27;|&#x27;hand&#x27;|&#x27;leg&#x27;|&#x27;foot&#x27;|&#x27;wing&#x27;|&#x27;tail&#x27;|&#x27;other&#x27;</code>）— 原生解剖学部位类型枚举字符串，可选值为 `'head'`、`'torso'`、`'sensor'`、`'mouth'`、`'arm'`、`'hand'`、`'leg'`、`'foot'`、`'wing'`、`'tail'` 或 `'other'`。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

### 伤口 fix构建器 · `WoundFixDefinition` {#woundfixdefinition}

<!-- ccb-lua-class:WoundFixDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3070</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3070)

创伤治疗方案（Wound Fix，如包扎、夹板固定、清创缝合等）的内容构建器，用于定义治愈特定伤口所需的物资/工具需求组、最低技能等级、熟练度耗时修正及治疗后移除或新添的伤口。Mod 作者通过 `ccb.content.WoundFix(options)` 创建（或用 `ccb.content.edit_wound_fix(id)` 编辑已暂存定义），每个方案必须至少指定一条 `:removes(id)` 记录，再交由 `ccb.content.add` 或 `ccb.content.upsert` 提交。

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

添加一种在实施该治疗方案后附加到目标部位上的后续创伤（例如将重度裂口缝合为待愈合缝合口）；同一创伤 ID 不能重复添加。

- **参数**
    - `id`（<code>string</code>）— 已存在或同一内容事务中定义的 `Wound` ID 字符串，表示治疗后新增的创伤类型。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:WoundFixDefinition.proficiency -->
#### `WoundFixDefinition:proficiency(id, multiplier, mandatory)` {#woundfixdefinition-proficiency}

为该治疗方案绑定一项关联的医疗熟练度（Proficiency），指定其对治疗耗时的乘数影响以及是否为硬性前置要求；同一熟练度 ID 只能添加一次。

- **参数**
    - `id`（<code>string</code>）— 已存在或同一内容事务中定义的 `Proficiency` ID 字符串（在当前治疗方案内必须唯一）。
    - `multiplier`（<code>number</code>）— 严格大于 `0` 且转为原生单精度浮点数（`float`）后仍为正有限数的治疗耗时倍率。
    - `mandatory`（<code>boolean</code>）— 布尔值：为 `true` 时角色必须具备该熟练度才能进行治疗；为 `false` 时未掌握仍可治疗但应用耗时倍率。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:WoundFixDefinition.removes -->
#### `WoundFixDefinition:removes(id)` {#woundfixdefinition-removes}

添加一种可由该治疗方案治愈并消除的目标创伤；每个 `WoundFixDefinition` 在提交前必须至少包含一条 `removes` 记录，且同一创伤 ID 不可重复添加。

- **参数**
    - `id`（<code>string</code>）— 已存在或同一内容事务中定义的待移除 `Wound` ID 字符串。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:WoundFixDefinition.requires -->
#### `WoundFixDefinition:requires(id, count)` {#woundfixdefinition-requires}

为该治疗方案添加一组材料与工具需求（`Requirement`）及其消耗倍数；同一 `Requirement` ID 不可重复添加，且乘算并合并后的组件与工具数量必须落在原生有符号整数范围内。

- **参数**
    - `id`（<code>string</code>）— 已存在或同一内容事务中定义的 `Requirement` ID 字符串（在当前治疗方案内必须唯一）。
    - `count`（<code>integer</code>）— 正原生整数（`1..INT_MAX`），表示应用该需求组时的数量倍数。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

<!-- ccb-lua-function:WoundFixDefinition.skill -->
#### `WoundFixDefinition:skill(id, level)` {#woundfixdefinition-skill}

为实施该治疗方案添加一项最低技能等级要求；同一技能 ID 在当前治疗方案中只能添加一次。

- **参数**
    - `id`（<code>string</code>）— 已存在或同一内容事务中定义的 `Skill` ID 字符串（在当前治疗方案内必须唯一）。
    - `level`（<code>integer</code>）— `0` 至原生技能等级上限（`MAX_SKILL`）之间的整数，表示所需的最低技能等级。
- **返回值**
    - 返回当前构建器对象本身，可继续链式调用。

## 参数与返回值结构表 (229)

#### `SpellDefinition` {#spelldefinition}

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

#### `MutationDefinition` {#mutationdefinition}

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

#### `BionicDefinition` {#bionicdefinition}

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

#### `VehicleDefinition` {#vehicledefinition}

<!-- ccb-lua-class:VehicleDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6868</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6868)

载具构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

#### `AchievementDefinitionOptions` {#achievementdefinitionoptions}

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

#### `ActivityTypeDefinitionOptions` {#activitytypedefinitionoptions}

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

#### `AddictionTypeDefinitionOptions` {#addictiontypedefinitionoptions}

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

#### `AmmoEffectDefinitionOptions` {#ammoeffectdefinitionoptions}

<!-- ccb-lua-class:AmmoEffectDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3691</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3691)

配置弹药状态效果定义时传入的选项表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>trigger_chance?</code> | <code>integer</code> | 触发概率的数值。 |

#### `AmmunitionTypeDefinition` {#ammunitiontypedefinition}

<!-- ccb-lua-class:AmmunitionTypeDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6384</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6384)

弹药类型构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

#### `AmmunitionTypeDefinitionOptions` {#ammunitiontypedefinitionoptions}

<!-- ccb-lua-class:AmmunitionTypeDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6379</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6379)

配置弹药类型定义时传入的选项表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | 显示名称（或稳定名称）。 |
| <code>default_item?</code> | <code>string</code> | 默认物品的名称或 ID。 |

#### `AnatomyDefinitionOptions` {#anatomydefinitionoptions}

<!-- ccb-lua-class:AnatomyDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3096</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3096)

配置身体结构定义时传入的选项表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

#### `ArmorDefinitionOptions` {#armordefinitionoptions}

<!-- ccb-lua-class:ArmorDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:1436</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L1436)

配置护甲定义时传入的选项表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>warmth?</code> | <code>integer</code> | 保暖值（数值）。 |
| <code>max_worn?</code> | <code>integer</code> | 最大 worn的数值。 |

#### `ArmorPortionDefinitionOptions` {#armorportiondefinitionoptions}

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

#### `AsciiArtDefinitionOptions` {#asciiartdefinitionoptions}

<!-- ccb-lua-class:AsciiArtDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3478</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3478)

配置字符画艺术定义时传入的选项表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

#### `AttackVectorDefinitionOptions` {#attackvectordefinitionoptions}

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

#### `BashDamageProfileDefinitionOptions` {#bashdamageprofiledefinitionoptions}

<!-- ccb-lua-class:BashDamageProfileDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3506</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3506)

配置钝击伤害配置档案定义时传入的选项表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

#### `BehaviorDefinitionOptions` {#behaviordefinitionoptions}

<!-- ccb-lua-class:BehaviorDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2414</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2414)

配置行为定义时传入的选项表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>strategy?</code> | <code>string</code> | 策略的名称或 ID。 |
| <code>goal?</code> | <code>string</code> | 目标的名称或 ID。 |

#### `BionicDefinitionOptions` {#bionicdefinitionoptions}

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

#### `BlacklistDefinitionOptions` {#blacklistdefinitionoptions}

<!-- ccb-lua-class:BlacklistDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4808</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4808)

配置黑名单定义时传入的选项表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>kind</code> | <code>&#x27;item&#x27;&#124;&#x27;trait&#x27;&#124;&#x27;monster&#x27;&#124;&#x27;scenario&#x27;&#124;&#x27;profession&#x27;&#124;&#x27;charge_removal&#x27;&#124;&#x27;temperature_removal&#x27;</code> | 对应类型的配置项。 |
| <code>whitelist?</code> | <code>boolean</code> | 是否开启白名单。 |
| <code>exclusive?</code> | <code>boolean</code> | 是否开启`exclusive`。 |

#### `BodyGraphDefinitionOptions` {#bodygraphdefinitionoptions}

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

#### `BodyPartDefinitionOptions` {#bodypartdefinitionoptions}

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

#### `BookDefinitionOptions` {#bookdefinitionoptions}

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

#### `ButcheryRequirementDefinitionOptions` {#butcheryrequirementdefinitionoptions}

<!-- ccb-lua-class:ButcheryRequirementDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2193</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2193)

配置屠宰材料需求定义时传入的选项表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

#### `CharacterModifierDefinitionOptions` {#charactermodifierdefinitionoptions}

<!-- ccb-lua-class:CharacterModifierDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3826</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3826)

配置角色修正值定义时传入的选项表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>description</code> | <code>string</code> | 可读说明文字。 |
| <code>operation?</code> | <code>&#x27;add&#x27;&#124;&#x27;multiply&#x27;&#124;&#x27;none&#x27;</code> | 对应操作的配置项。 |

#### `CityDefinitionOptions` {#citydefinitionoptions}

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

#### `ClimbingAidDefinitionOptions` {#climbingaiddefinitionoptions}

<!-- ccb-lua-class:ClimbingAidDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3880</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3880)

配置攀爬辅助工具定义时传入的选项表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>slip_chance_modifier?</code> | <code>integer</code> | slip 概率修正值（数值）。 |

#### `ClothingModDefinitionOptions` {#clothingmoddefinitionoptions}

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

#### `ComestibleDefinitionOptions` {#comestibledefinitionoptions}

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

#### `ConductDefinitionOptions` {#conductdefinitionoptions}

<!-- ccb-lua-class:ConductDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4803</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4803)

配置行为准则定义时传入的选项表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name</code> | <code>string</code> | 显示名称（或稳定名称）。 |
| <code>description?</code> | <code>string</code> | 可读说明文字。 |

#### `ConnectGroupDefinition` {#connectgroupdefinition}

<!-- ccb-lua-class:ConnectGroupDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3373</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3373)

连接分组构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

#### `ConnectGroupDefinitionOptions` {#connectgroupdefinitionoptions}

<!-- ccb-lua-class:ConnectGroupDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3370</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3370)

配置连接分组定义时传入的选项表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

#### `ConstructionCategoryDefinition` {#constructioncategorydefinition}

<!-- ccb-lua-class:ConstructionCategoryDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3400</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3400)

建造分类构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

#### `ConstructionCategoryDefinitionOptions` {#constructioncategorydefinitionoptions}

<!-- ccb-lua-class:ConstructionCategoryDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3396</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3396)

配置建造分类定义时传入的选项表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | 显示名称（或稳定名称）。 |

#### `ConstructionDefinitionOptions` {#constructiondefinitionoptions}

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

#### `ConstructionGroupDefinition` {#constructiongroupdefinition}

<!-- ccb-lua-class:ConstructionGroupDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3408</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3408)

建造菜单分组构建器，多个 Mod 共享同一分组时建议用 `upsert_construction_group` 提交。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

#### `ConstructionGroupDefinitionOptions` {#constructiongroupdefinitionoptions}

<!-- ccb-lua-class:ConstructionGroupDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3404</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3404)

配置建造分组定义时传入的选项表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | 显示名称（或稳定名称）。 |

#### `DamageInfoOrderDefinitionOptions` {#damageinfoorderdefinitionoptions}

<!-- ccb-lua-class:DamageInfoOrderDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3435</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3435)

配置伤害信息顺序定义时传入的选项表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>display?</code> | <code>&#x27;none&#x27;&#124;&#x27;basic&#x27;&#124;&#x27;detailed&#x27;</code> | 对应显示的配置项。 |
| <code>verb?</code> | <code>string&#124;LocalizedText</code> | `verb`（支持多语言翻译）。 |

#### `DamageTypeDefinitionOptions` {#damagetypedefinitionoptions}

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

#### `DimensionDefinitionOptions` {#dimensiondefinitionoptions}

<!-- ccb-lua-class:DimensionDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:5732</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5732)

配置维度定义时传入的选项表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>region_layout</code> | <code>string</code> | 区域布局的名称或 ID。 |

#### `DimensionRegionLayoutDefinitionOptions` {#dimensionregionlayoutdefinitionoptions}

<!-- ccb-lua-class:DimensionRegionLayoutDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:5715</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5715)

配置维度区域布局定义时传入的选项表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>generation_mode?</code> | <code>&quot;UNIFORM&quot;</code> | 对应世代模式的配置项。 |
| <code>uniform_region</code> | <code>string</code> | uniform 区域的名称或 ID。 |

#### `DiseaseTypeDefinitionOptions` {#diseasetypedefinitionoptions}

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

#### `DreamDefinitionOptions` {#dreamdefinitionoptions}

<!-- ccb-lua-class:DreamDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4778</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4778)

配置dream 定义时传入的选项表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>category</code> | <code>string</code> | 分类的名称或 ID。 |
| <code>strength?</code> | <code>integer</code> | 强度的数值。 |

#### `EffectTypeDefinitionOptions` {#effecttypedefinitionoptions}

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

#### `EmissionDefinitionOptions` {#emissiondefinitionoptions}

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

#### `EnchantmentDefinition` {#enchantmentdefinition}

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

#### `EnchantmentDefinitionOptions` {#enchantmentdefinitionoptions}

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

#### `EndScreenDefinitionOptions` {#endscreendefinitionoptions}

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

#### `EventStatisticDefinition` {#eventstatisticdefinition}

<!-- ccb-lua-class:EventStatisticDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6949</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6949)

事件 statistic构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>any</code> | 唯一标识 ID。 |

#### `EventTransformationDefinition` {#eventtransformationdefinition}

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

#### `ExplosionLightDefinitionOptions` {#explosionlightdefinitionoptions}

<!-- ccb-lua-class:ExplosionLightDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3637</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3637)

配置爆炸光照定义时传入的选项表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

#### `ExternalOptionDefinitionOptions` {#externaloptiondefinitionoptions}

<!-- ccb-lua-class:ExternalOptionDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7832</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7832)

配置external 选项定义时传入的选项表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>kind</code> | <code>&quot;bool&quot;&#124;&quot;int&quot;&#124;&quot;float&quot;&#124;&quot;string&quot;&#124;&quot;string_input&quot;</code> | 对应类型的配置项。 |
| <code>value</code> | <code>boolean&#124;number&#124;string</code> | 操作成功时返回的具体结果数据。 |

#### `FactionDefinition` {#factiondefinition}

<!-- ccb-lua-class:FactionDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6541</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6541)

派系构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

#### `FactionDefinitionOptions` {#factiondefinitionoptions}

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

#### `FactionMissionDefinitionOptions` {#factionmissiondefinitionoptions}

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

#### `FaultDefinitionOptions` {#faultdefinitionoptions}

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

#### `FaultFixDefinitionOptions` {#faultfixdefinitionoptions}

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

#### `FaultGroupDefinitionOptions` {#faultgroupdefinitionoptions}

<!-- ccb-lua-class:FaultGroupDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3625</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3625)

配置故障分组定义时传入的选项表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

#### `FieldTypeDefinitionOptions` {#fieldtypedefinitionoptions}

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

#### `ForestBiomeComponentDefinitionOptions` {#forestbiomecomponentdefinitionoptions}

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

#### `ForestBiomeMapgenDefinitionOptions` {#forestbiomemapgendefinitionoptions}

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

#### `FurnitureDefinitionOptions` {#furnituredefinitionoptions}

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

#### `GateDefinitionOptions` {#gatedefinitionoptions}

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

#### `HarvestDefinitionOptions` {#harvestdefinitionoptions}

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

#### `HarvestDropTypeDefinitionOptions` {#harvestdroptypedefinitionoptions}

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

#### `HelpTopicDefinitionOptions` {#helptopicdefinitionoptions}

<!-- ccb-lua-class:HelpTopicDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4158</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4158)

配置help 对话主题定义时传入的选项表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>title</code> | <code>string&#124;LocalizedText</code> | 标题（支持多语言翻译）。 |
| <code>order?</code> | <code>integer</code> | 顺序的数值。 |

#### `HitRangeDefinition` {#hitrangedefinition}

<!-- ccb-lua-class:HitRangeDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3502</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3502)

命中范围构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>&#x27;global&#x27;</code> | 唯一标识 ID。 |

#### `HitRangeDefinitionOptions` {#hitrangedefinitionoptions}

<!-- ccb-lua-class:HitRangeDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3499</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3499)

配置命中范围定义时传入的选项表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>even_good</code> | <code>integer[]</code> | `even_good`列表。 |

#### `ItemActionDefinition` {#itemactiondefinition}

<!-- ccb-lua-class:ItemActionDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2211</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2211)

物品动作构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

#### `ItemActionDefinitionOptions` {#itemactiondefinitionoptions}

<!-- ccb-lua-class:ItemActionDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2207</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2207)

配置物品动作定义时传入的选项表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | 显示名称（或稳定名称）。 |

#### `ItemAmmunitionDefinitionOptions` {#itemammunitiondefinitionoptions}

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

#### `ItemCategoryDefinitionOptions` {#itemcategorydefinitionoptions}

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

#### `ItemDefinitionOptions` {#itemdefinitionoptions}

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

#### `ItemGroupDefinitionOptions` {#itemgroupdefinitionoptions}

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

#### `ItemMigrationDefinition` {#itemmigrationdefinition}

<!-- ccb-lua-class:ItemMigrationDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4911</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4911)

物品迁移构建器，可继续链式设置属性。

#### `ItemMigrationDefinitionOptions` {#itemmigrationdefinitionoptions}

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

#### `ItemVariantDefinitionOptions` {#itemvariantdefinitionoptions}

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

#### `JsonFlagDefinitionOptions` {#jsonflagdefinitionoptions}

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

#### `LimbScoreDefinition` {#limbscoredefinition}

<!-- ccb-lua-class:LimbScoreDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3495</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3495)

limb 得分构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

#### `LimbScoreDefinitionOptions` {#limbscoredefinitionoptions}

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

#### `MagazineWellDefinitionOptions` {#magazinewelldefinitionoptions}

<!-- ccb-lua-class:MagazineWellDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:1823</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L1823) · **继承:** [<code>ItemSizedPocketOptions</code>](class-index.md#itemsizedpocketoptions)

配置弹匣 well 定义时传入的选项表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>flags?</code> | <code>string[]</code> | 标志列表。 |

#### `MagicTypeDefinitionOptions` {#magictypedefinitionoptions}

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

#### `MapExtraCollectionDefinitionOptions` {#mapextracollectiondefinitionoptions}

<!-- ccb-lua-class:MapExtraCollectionDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3600</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3600)

配置地图额外 collection 定义时传入的选项表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>chance?</code> | <code>integer</code> | 概率的数值。 |

#### `MapExtraDefinitionOptions` {#mapextradefinitionoptions}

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

#### `MapTileToken` {#maptiletoken}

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

#### `MapgenTransactionFootprint` {#mapgentransactionfootprint}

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

#### `MapgenTransactionResult` {#mapgentransactionresult}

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

#### `MapgenUpdateToken` {#mapgenupdatetoken}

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

#### `MartialArtDefinitionOptions` {#martialartdefinitionoptions}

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

#### `MaterialDefinitionOptions` {#materialdefinitionoptions}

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

#### `MigrationDefinition` {#migrationdefinition}

<!-- ccb-lua-class:MigrationDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4893</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4893)

迁移构建器，可继续链式设置属性。

#### `MigrationDefinitionOptions` {#migrationdefinitionoptions}

<!-- ccb-lua-class:MigrationDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4888</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4888)

配置迁移定义时传入的选项表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>kind</code> | <code>&#x27;bionic&#x27;&#124;&#x27;effect&#x27;&#124;&#x27;field_type&#x27;&#124;&#x27;furniture&#x27;&#124;&#x27;oter&#x27;&#124;&#x27;overmap_special&#x27;&#124;&#x27;proficiency&#x27;&#124;&#x27;terrain&#x27;&#124;&#x27;trap&#x27;&#124;&#x27;var&#x27;&#124;&#x27;vehicle_part&#x27;</code> | 对应类型的配置项。 |
| <code>from</code> | <code>string</code> | 起始的名称或 ID。 |
| <code>to?</code> | <code>string</code> | 到的名称或 ID。 |

#### `MissionDefinitionOptions` {#missiondefinitionoptions}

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

#### `ModMigrationDefinitionOptions` {#modmigrationdefinitionoptions}

<!-- ccb-lua-class:ModMigrationDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:8101</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L8101)

配置Mod 迁移定义时传入的选项表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>replace_with?</code> | <code>string</code> | 替换带的名称或 ID。 |
| <code>removal_reason?</code> | <code>string&#124;LocalizedText</code> | removal 原因（支持多语言翻译）。 |

#### `MonsterAdjustmentDefinition` {#monsteradjustmentdefinition}

<!-- ccb-lua-class:MonsterAdjustmentDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4929</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4929)

怪物调整构建器，可继续链式设置属性。

#### `MonsterAdjustmentDefinitionOptions` {#monsteradjustmentdefinitionoptions}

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

#### `MonsterAttackDefinitionOptions` {#monsterattackdefinitionoptions}

<!-- ccb-lua-class:MonsterAttackDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2455</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2455)

配置怪物攻击定义时传入的选项表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>cooldown?</code> | <code>number</code> | 冷却的数值。 |
| <code>policy?</code> | <code>string</code> | 策略的名称或 ID。 |

#### `MonsterDefenseDefinitionOptions` {#monsterdefensedefinitionoptions}

<!-- ccb-lua-class:MonsterDefenseDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3130</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3130)

配置怪物防御定义时传入的选项表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>chance</code> | <code>integer</code> | 概率的数值。 |

#### `MonsterDefinitionOptions` {#monsterdefinitionoptions}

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

#### `MonsterFactionDefinitionOptions` {#monsterfactiondefinitionoptions}

<!-- ccb-lua-class:MonsterFactionDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3350</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3350)

配置怪物派系定义时传入的选项表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>base?</code> | <code>string</code> | 基础的名称或 ID。 |

#### `MonsterFlagDefinition` {#monsterflagdefinition}

<!-- ccb-lua-class:MonsterFlagDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3292</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3292)

怪物标记构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

#### `MonsterFlagDefinitionOptions` {#monsterflagdefinitionoptions}

<!-- ccb-lua-class:MonsterFlagDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3289</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3289)

配置怪物标记定义时传入的选项表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

#### `MonsterGroupDefinitionOptions` {#monstergroupdefinitionoptions}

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

#### `MoodFaceDefinitionOptions` {#moodfacedefinitionoptions}

<!-- ccb-lua-class:MoodFaceDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3423</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3423)

配置心情 face 定义时传入的选项表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

#### `MoraleTypeDefinition` {#moraletypedefinition}

<!-- ccb-lua-class:MoraleTypeDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3267</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3267)

士气类型构建器，可继续链式设置属性。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>text</code> | <code>fun(self:MoraleTypeDefinition, text:string&#124;LocalizedText):MoraleTypeDefinition</code> | 文本回调函数。 |

#### `MoraleTypeDefinitionOptions` {#moraletypedefinitionoptions}

<!-- ccb-lua-class:MoraleTypeDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3262</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3262)

配置士气类型定义时传入的选项表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>text</code> | <code>string&#124;LocalizedText</code> | 文本（支持多语言翻译）。 |
| <code>permanent?</code> | <code>boolean</code> | 是否开启永久。 |

#### `MovementModeDefinitionOptions` {#movementmodedefinitionoptions}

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

#### `MutationCategoryDefinition` {#mutationcategorydefinition}

<!-- ccb-lua-class:MutationCategoryDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3390</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3390)

突变分类构建器，可继续链式设置属性。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name</code> | <code>fun(self:MutationCategoryDefinition, text:string&#124;LocalizedText):MutationCategoryDefinition</code> | 显示名称（或稳定名称）。 |
| <code>mutagen_message</code> | <code>fun(self:MutationCategoryDefinition, text:string&#124;LocalizedText):MutationCategoryDefinition</code> | mutagen 消息回调函数。 |

#### `MutationCategoryDefinitionOptions` {#mutationcategorydefinitionoptions}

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

#### `MutationDefinitionOptions` {#mutationdefinitionoptions}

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

#### `MutationTypeDefinition` {#mutationtypedefinition}

<!-- ccb-lua-class:MutationTypeDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3366</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3366)

突变类型构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

#### `MutationTypeDefinitionOptions` {#mutationtypedefinitionoptions}

<!-- ccb-lua-class:MutationTypeDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3363</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3363)

配置突变类型定义时传入的选项表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

#### `NamedColorDefinition` {#namedcolordefinition}

<!-- ccb-lua-class:NamedColorDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3467</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3467)

named 颜色构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>name</code> | <code>string</code> | 显示名称（或稳定名称）。 |

#### `NamedColorDefinitionOptions` {#namedcolordefinitionoptions}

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

#### `NestedRecipeCategoryDefinitionOptions` {#nestedrecipecategorydefinitionoptions}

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

#### `NpcClassDefinition` {#npcclassdefinition}

<!-- ccb-lua-class:NpcClassDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6594</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6594)

NPC 类别构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

#### `NpcClassDefinitionOptions` {#npcclassdefinitionoptions}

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

#### `NpcDefinition` {#npcdefinition}

<!-- ccb-lua-class:NpcDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6619</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6619)

`Npc`构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

#### `NpcDefinitionOptions` {#npcdefinitionoptions}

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

#### `OmtPlaceholderDefinitionOptions` {#omtplaceholderdefinitionoptions}

<!-- ccb-lua-class:OmtPlaceholderDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:5744</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5744)

配置omt placeholder 定义时传入的选项表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>grid</code> | <code>string[]</code> | 网格列表。 |

#### `OptionSliderDefinitionOptions` {#optionsliderdefinitionoptions}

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

#### `OrderedAmmunitionTypeOptions` {#orderedammunitiontypeoptions}

<!-- ccb-lua-class:OrderedAmmunitionTypeOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7860</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7860)

配置有序弹药类型时传入的选项表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | 显示名称（或稳定名称）。 |
| <code>default_item</code> | <code>string</code> | 默认物品的名称或 ID。 |

#### `OrderedMagicType` {#orderedmagictype}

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

#### `OrderedMapExtraCollectionOptions` {#orderedmapextracollectionoptions}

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

#### `OrderedMapExtraGenerator` {#orderedmapextragenerator}

<!-- ccb-lua-class:OrderedMapExtraGenerator -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7878</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7878)

用于描述地图额外生成器的有序数据定义。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>method</code> | <code>&quot;null&quot;&#124;&quot;mapgen&quot;&#124;&quot;update_mapgen&quot;&#124;&quot;map_extra_function&quot;</code> | 对应方法的配置项。 |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

#### `OrderedMapExtraOptions` {#orderedmapextraoptions}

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

#### `OrderedRegionSettingsForest` {#orderedregionsettingsforest}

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

#### `OrderedRegionSettingsForestMapgen` {#orderedregionsettingsforestmapgen}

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

#### `OrderedRegionSettingsForestTrail` {#orderedregionsettingsforesttrail}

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

#### `OrderedRegionSettingsLake` {#orderedregionsettingslake}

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

#### `OrderedRegionSettingsMapExtras` {#orderedregionsettingsmapextras}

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

#### `OrderedRegionSettingsOcean` {#orderedregionsettingsocean}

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

#### `OrderedRegionSettingsRavine` {#orderedregionsettingsravine}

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

#### `OrderedRegionSettingsRiver` {#orderedregionsettingsriver}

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

#### `OrderedRegionSettingsTerrainFurniture` {#orderedregionsettingsterrainfurniture}

<!-- ccb-lua-class:OrderedRegionSettingsTerrainFurniture -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7992</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7992)

用于描述区域设置地形家具的有序数据定义。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>copy_from?</code> | <code>string</code> | 复制起始的名称或 ID。 |
| <code>replacements?</code> | <code>string[]</code> | `replacements`列表。 |

#### `OrderedRegionTerrainFurniture` {#orderedregionterrainfurniture}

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

#### `OrderedSpellStat` {#orderedspellstat}

<!-- ccb-lua-class:OrderedSpellStat -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:21159</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L21159)

用于描述法术属性的有序数据定义。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>handler</code> | <code>string</code> | 回调的名称或 ID。 |
| <code>fallback</code> | <code>number</code> | 默认值（数值）。 |

#### `OrderedVehiclePartLocationOptions` {#orderedvehiclepartlocationoptions}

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

#### `OvermapConnectionDefinitionOptions` {#overmapconnectiondefinitionoptions}

<!-- ccb-lua-class:OvermapConnectionDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2334</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2334)

配置大地图连接定义时传入的选项表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

#### `OvermapLandUseCodeDefinition` {#overmaplandusecodedefinition}

<!-- ccb-lua-class:OvermapLandUseCodeDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3548</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3548)

大地图 land 使用代码构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

#### `OvermapLandUseCodeDefinitionOptions` {#overmaplandusecodedefinitionoptions}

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

#### `OvermapLocationDefinitionOptions` {#overmaplocationdefinitionoptions}

<!-- ccb-lua-class:OvermapLocationDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3572</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3572)

配置大地图位置定义时传入的选项表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>terrains?</code> | <code>string[]</code> | 地形列表。 |
| <code>flags?</code> | <code>string[]</code> | 标志列表。 |

#### `OvermapSpecialDefinition` {#overmapspecialdefinition}

<!-- ccb-lua-class:OvermapSpecialDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6680</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6680)

大地图特殊构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

#### `OvermapSpecialDefinitionOptions` {#overmapspecialdefinitionoptions}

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

#### `OvermapTerrainDefinition` {#overmapterraindefinition}

<!-- ccb-lua-class:OvermapTerrainDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6637</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6637)

大地图地形构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

#### `OvermapTerrainDefinitionOptions` {#overmapterraindefinitionoptions}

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

#### `OvermapTileToken` {#overmaptiletoken}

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

#### `OvermapVisionDefinitionOptions` {#overmapvisiondefinitionoptions}

<!-- ccb-lua-class:OvermapVisionDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3552</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3552)

配置大地图视野定义时传入的选项表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

#### `PlantLifecycleDefinition` {#plantlifecycledefinition}

<!-- ccb-lua-class:PlantLifecycleDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7017</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7017)

`PlantLifecycle`构建器，可继续链式设置属性。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>any</code> | 唯一标识 ID。 |
| <code>on</code> | <code>any</code> | 对应在的配置项。 |

#### `PlaylistDefinitionOptions` {#playlistdefinitionoptions}

<!-- ccb-lua-class:PlaylistDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4200</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4200)

配置playlist 定义时传入的选项表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>shuffle?</code> | <code>boolean</code> | 是否开启`shuffle`。 |

#### `PostProcessGeneratorDefinition` {#postprocessgeneratordefinition}

<!-- ccb-lua-class:PostProcessGeneratorDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7021</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7021)

后置 process 生成器构建器，可继续链式设置属性。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>any</code> | 唯一标识 ID。 |
| <code>stage</code> | <code>any</code> | 对应`stage`的配置项。 |

#### `ProfessionDefinition` {#professiondefinition}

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

#### `ProfessionDefinitionOptions` {#professiondefinitionoptions}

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

#### `ProfessionGroupDefinitionOptions` {#professiongroupdefinitionoptions}

<!-- ccb-lua-class:ProfessionGroupDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3589</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3589)

配置职业分组定义时传入的选项表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

#### `ProfessionItemBonusDefinition` {#professionitembonusdefinition}

<!-- ccb-lua-class:ProfessionItemBonusDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7045</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7045)

职业物品加成构建器，可继续链式设置属性。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>any</code> | 唯一标识 ID。 |
| <code>when</code> | <code>any</code> | 对应条件的配置项。 |

#### `ProfessionItemSubstitutionDefinition` {#professionitemsubstitutiondefinition}

<!-- ccb-lua-class:ProfessionItemSubstitutionDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7049</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7049)

职业物品 substitution构建器，可继续链式设置属性。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>any</code> | 唯一标识 ID。 |
| <code>when</code> | <code>any</code> | 对应条件的配置项。 |

#### `ProficiencyCategoryDefinition` {#proficiencycategorydefinition}

<!-- ccb-lua-class:ProficiencyCategoryDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6426</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6426)

专长分类构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

#### `ProficiencyCategoryDefinitionOptions` {#proficiencycategorydefinitionoptions}

<!-- ccb-lua-class:ProficiencyCategoryDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6421</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6421)

配置专长分类定义时传入的选项表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | 显示名称（或稳定名称）。 |
| <code>description</code> | <code>string&#124;LocalizedText</code> | 可读说明文字。 |

#### `ProficiencyDefinitionOptions` {#proficiencydefinitionoptions}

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

#### `RecipeCategoryDefinitionOptions` {#recipecategorydefinitionoptions}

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

#### `RecipeDefinitionOptions` {#recipedefinitionoptions}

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

#### `RecipeGroupDefinitionOptions` {#recipegroupdefinitionoptions}

<!-- ccb-lua-class:RecipeGroupDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2157</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2157)

配置配方分组定义时传入的选项表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>building_type?</code> | <code>string</code> | 建筑类型的名称或 ID。 |

#### `RegionSettingsCityDefinitionOptions` {#regionsettingscitydefinitionoptions}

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

#### `RegionSettingsDefinitionOptions` {#regionsettingsdefinitionoptions}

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

#### `RegionSettingsForestDefinitionOptions` {#regionsettingsforestdefinitionoptions}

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

#### `RegionSettingsForestMapgenDefinitionOptions` {#regionsettingsforestmapgendefinitionoptions}

<!-- ccb-lua-class:RegionSettingsForestMapgenDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:5269</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5269)

配置区域设置森林地图生成定义时传入的选项表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>biomes?</code> | <code>string[]</code> | `biomes`列表。 |

#### `RegionSettingsForestTrailDefinitionOptions` {#regionsettingsforesttraildefinitionoptions}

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

#### `RegionSettingsHighwayDefinitionOptions` {#regionsettingshighwaydefinitionoptions}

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

#### `RegionSettingsLakeDefinitionOptions` {#regionsettingslakedefinitionoptions}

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

#### `RegionSettingsMapExtrasDefinitionOptions` {#regionsettingsmapextrasdefinitionoptions}

<!-- ccb-lua-class:RegionSettingsMapExtrasDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:5285</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5285)

配置区域设置地图额外内容定义时传入的选项表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>extras?</code> | <code>string[]</code> | 额外内容列表。 |

#### `RegionSettingsOceanDefinitionOptions` {#regionsettingsoceandefinitionoptions}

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

#### `RegionSettingsRavineDefinitionOptions` {#regionsettingsravinedefinitionoptions}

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

#### `RegionSettingsRiverDefinitionOptions` {#regionsettingsriverdefinitionoptions}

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

#### `RegionSettingsTerrainFurnitureDefinitionOptions` {#regionsettingsterrainfurnituredefinitionoptions}

<!-- ccb-lua-class:RegionSettingsTerrainFurnitureDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:5301</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5301)

配置区域设置地形家具定义时传入的选项表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>ter_furn?</code> | <code>string[]</code> | 地形家具列表。 |

#### `RegionTerrainFurnitureDefinitionOptions` {#regionterrainfurnituredefinitionoptions}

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

#### `RelicProcgenDefinition` {#relicprocgendefinition}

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

#### `RequirementDefinitionOptions` {#requirementdefinitionoptions}

<!-- ccb-lua-class:RequirementDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2103</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2103)

配置材料需求定义时传入的选项表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id?</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | 显示名称（或稳定名称）。 |

#### `RotatableSymbolDefinition` {#rotatablesymboldefinition}

<!-- ccb-lua-class:RotatableSymbolDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3474</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3474)

rotatable 符号构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>key</code> | <code>string</code> | 键的名称或 ID。 |

#### `RotatableSymbolDefinitionOptions` {#rotatablesymboldefinitionoptions}

<!-- ccb-lua-class:RotatableSymbolDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3471</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3471)

配置rotatable 符号定义时传入的选项表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>symbols</code> | <code>string[]</code> | `symbols`列表。 |

#### `ScenarioDefinitionOptions` {#scenariodefinitionoptions}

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

#### `ScentTypeDefinitionOptions` {#scenttypedefinitionoptions}

<!-- ccb-lua-class:ScentTypeDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2182</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2182)

配置气味类型定义时传入的选项表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

#### `ScoreDefinition` {#scoredefinition}

<!-- ccb-lua-class:ScoreDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4044</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4044)

得分构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

#### `ScoreDefinitionOptions` {#scoredefinitionoptions}

<!-- ccb-lua-class:ScoreDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4039</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4039)

配置得分定义时传入的选项表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>statistic</code> | <code>string</code> | `statistic`的名称或 ID。 |
| <code>description?</code> | <code>string&#124;LocalizedText</code> | 可读说明文字。 |

#### `ShopkeeperDefinitionOptions` {#shopkeeperdefinitionoptions}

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

#### `SkillDefinitionOptions` {#skilldefinitionoptions}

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

#### `SkillDisplayDefinition` {#skilldisplaydefinition}

<!-- ccb-lua-class:SkillDisplayDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6140</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6140)

技能显示构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

#### `SkillDisplayDefinitionOptions` {#skilldisplaydefinitionoptions}

<!-- ccb-lua-class:SkillDisplayDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6136</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6136)

配置技能显示定义时传入的选项表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>label?</code> | <code>string&#124;LocalizedText</code> | 界面上显示的按钮或选项文字。 |

#### `SnippetCategoryDefinitionOptions` {#snippetcategorydefinitionoptions}

<!-- ccb-lua-class:SnippetCategoryDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4171</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4171)

配置文本片段分类定义时传入的选项表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

#### `SoundEffectDefinitionOptions` {#soundeffectdefinitionoptions}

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

#### `SoundEffectPreloadDefinitionOptions` {#soundeffectpreloaddefinitionoptions}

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

#### `SpeciesDefinitionOptions` {#speciesdefinitionoptions}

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

#### `SpeechPoolDefinitionOptions` {#speechpooldefinitionoptions}

<!-- ccb-lua-class:SpeechPoolDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4069</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4069)

配置speech pool 定义时传入的选项表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

#### `SpeedDescriptionDefinitionOptions` {#speeddescriptiondefinitionoptions}

<!-- ccb-lua-class:SpeedDescriptionDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2349</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2349)

配置速度说明定义时传入的选项表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

#### `SpellDefinitionOptions` {#spelldefinitionoptions}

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

#### `StartLocationDefinitionOptions` {#startlocationdefinitionoptions}

<!-- ccb-lua-class:StartLocationDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3844</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3844)

配置开始位置定义时传入的选项表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name</code> | <code>string&#124;LocalizedText</code> | 显示名称（或稳定名称）。 |

#### `StaticMapgenDefinitionOptions` {#staticmapgendefinitionoptions}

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

#### `StaticWidgetConditions` {#staticwidgetconditions}

<!-- ccb-lua-class:StaticWidgetConditions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:8539</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L8539)

用于描述界面组件条件的静态配置表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>compare</code> | <code>fun(reading:WidgetReading, operator:&quot;==&quot;&#124;&quot;!=&quot;&#124;&quot;&gt;&quot;&#124;&quot;&gt;=&quot;&#124;&quot;&lt;&quot;&#124;&quot;&lt;=&quot;, threshold:number, argument?:string):StaticDialoguePredicate</code> | 比较回调函数。 |
| <code>test</code> | <code>fun(state:WidgetState, argument?:string):StaticDialoguePredicate</code> | `test`回调函数。 |

#### `SubBodyPartDefinitionOptions` {#subbodypartdefinitionoptions}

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

#### `TechniqueDefinitionOptions` {#techniquedefinitionoptions}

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

#### `TerrainDefinitionOptions` {#terraindefinitionoptions}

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

#### `TerrainTransformDefinition` {#terraintransformdefinition}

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

#### `ToolDefinitionOptions` {#tooldefinitionoptions}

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

#### `ToolQualityDefinitionOptions` {#toolqualitydefinitionoptions}

<!-- ccb-lua-class:ToolQualityDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6123</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6123)

配置工具工具品质定义时传入的选项表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | 显示名称（或稳定名称）。 |

#### `TraitGroupDefinitionOptions` {#traitgroupdefinitionoptions}

<!-- ccb-lua-class:TraitGroupDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4914</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4914)

配置特性分组定义时传入的选项表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

#### `TrapDefinitionOptions` {#trapdefinitionoptions}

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

#### `VehicleColorPaletteDefinitionOptions` {#vehiclecolorpalettedefinitionoptions}

<!-- ccb-lua-class:VehicleColorPaletteDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2280</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2280)

配置载具颜色调色板定义时传入的选项表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

#### `VehicleDefinitionOptions` {#vehicledefinitionoptions}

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

#### `VehicleGroupDefinitionOptions` {#vehiclegroupdefinitionoptions}

<!-- ccb-lua-class:VehicleGroupDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3613</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3613)

配置载具分组定义时传入的选项表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

#### `VehiclePartCategoryDefinition` {#vehiclepartcategorydefinition}

<!-- ccb-lua-class:VehiclePartCategoryDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3456</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3456)

载具部件分类构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

#### `VehiclePartCategoryDefinitionOptions` {#vehiclepartcategorydefinitionoptions}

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

#### `VehiclePartDefinition` {#vehiclepartdefinition}

<!-- ccb-lua-class:VehiclePartDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6815</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6815)

载具部件构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

#### `VehiclePartDefinitionOptions` {#vehiclepartdefinitionoptions}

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

#### `VehiclePartLocationDefinition` {#vehiclepartlocationdefinition}

<!-- ccb-lua-class:VehiclePartLocationDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3419</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3419)

载具部件位置构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

#### `VehiclePartLocationDefinitionOptions` {#vehiclepartlocationdefinitionoptions}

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

#### `VehiclePlacementDefinition` {#vehicleplacementdefinition}

<!-- ccb-lua-class:VehiclePlacementDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7098</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7098)

载具 placement构建器，可继续链式设置属性。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>any</code> | 唯一标识 ID。 |
| <code>location</code> | <code>any</code> | 对应位置的配置项。 |

#### `VehicleSpawnDefinition` {#vehiclespawndefinition}

<!-- ccb-lua-class:VehicleSpawnDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7102</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7102)

载具生成构建器，可继续链式设置属性。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>builtin</code> | <code>any</code> | 对应`builtin`的配置项。 |
| <code>id</code> | <code>any</code> | 唯一标识 ID。 |
| <code>vehicle</code> | <code>any</code> | 对应载具的配置项。 |

#### `VitaminDefinitionOptions` {#vitamindefinitionoptions}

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

#### `WeakpointDefinitionOptions` {#weakpointdefinitionoptions}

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

#### `WeakpointSetDefinitionOptions` {#weakpointsetdefinitionoptions}

<!-- ccb-lua-class:WeakpointSetDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2697</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2697)

配置弱点设置定义时传入的选项表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

#### `WeaponCategoryDefinitionOptions` {#weaponcategorydefinitionoptions}

<!-- ccb-lua-class:WeaponCategoryDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6458</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6458)

配置武器分类定义时传入的选项表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | 显示名称（或稳定名称）。 |

#### `WeatherGeneratorDefinitionOptions` {#weathergeneratordefinitionoptions}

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

#### `WeatherTypeDefinitionOptions` {#weathertypedefinitionoptions}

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

#### `WidgetClauseDefinitionOptions` {#widgetclausedefinitionoptions}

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

#### `WidgetDefinition` {#widgetdefinition}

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

#### `WidgetDefinitionOptions` {#widgetdefinitionoptions}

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

#### `WoundDefinitionOptions` {#wounddefinitionoptions}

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

#### `WoundFixDefinitionOptions` {#woundfixdefinitionoptions}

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

#### `ZoneToken` {#zonetoken}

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

#### `ZoneTypeDefinition` {#zonetypedefinition}

<!-- ccb-lua-class:ZoneTypeDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4065</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4065)

区域类型构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

#### `ZoneTypeDefinitionOptions` {#zonetypedefinitionoptions}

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
