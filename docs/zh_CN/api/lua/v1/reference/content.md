---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: api.lua.v1.reference.content
title: 内容定义与构建器 (ccb.content)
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
translation_source_fingerprint: d8f8ba65c8fe82e85ee6039d68f62174298133c746efbaf1a8b4f2f18727f113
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

# 内容定义与构建器 (ccb.content)

本卷收录 `ccb.content` 下的全部接口：在 `.data.lua` 静态配置里新增物品和怪物、在 `main.lua` 里用链式写法加配方、修改已有内容，以及编写地图生成补丁。

[Mod API 字典首页](../index.md) · [快速速查表](../cheatsheet.md) · [游戏事件与钩子字典](../hooks-reference.md) · [入门总览](../overview.md) · [按 A–Z 查全部](class-index.md) · 配套教程: [声明式内容 (.data.lua)](../../../../mods/content-data-lua.md) · [对话与过程式地图生成](../../../../mods/dialogue-and-mapgen.md)

<!-- ccb-lua-api-v1-summary: total_classes=1494 total_functions=2098 volume_classes=340 volume_functions=1010 -->
**字典分卷:** [入口与核心类型](entrypoint-and-core.md) · **内容定义与构建器 (ccb.content)** · [运行时与事件载荷 (ccb.runtime)](runtime-and-events.md) · [领域服务接口 (ccb.services)](services.md) · [NPC 对话系统 (ccb.dialogue)](dialogue.md) · [状态、任务与界面表现](state-tasks-presentation.md) · [完整类、函数与 A–Z 索引](class-index.md)

## 快速一览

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
| <code>widget_conditions</code> | <code>StaticWidgetConditions</code> | 字段：设置或读取「界面组件条件」。 |
| <code>dialogue_predicates</code> | <code>StaticDialoguePredicates</code> | 字段：设置或读取「对话条件」。 |
| <code>dialogue_actions</code> | <code>StaticDialogueActions</code> | 字段：设置或读取「对话动作」。 |

#### 链式内容构建器（`main.lua`） (159)

<!-- ccb-lua-function:CcbPlatformContent.Achievement -->
#### `ccb.content.Achievement(options)` {#ccbplatformcontent-achievement}

创建「成就」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`AchievementDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `AchievementDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.ActivityType -->
#### `ccb.content.ActivityType(options)` {#ccbplatformcontent-activitytype}

创建「活动类型」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`ActivityTypeDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `ActivityTypeDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.AddictionType -->
#### `ccb.content.AddictionType(options)` {#ccbplatformcontent-addictiontype}

创建「成瘾类型」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`AddictionTypeDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `AddictionTypeDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.AmmoEffect -->
#### `ccb.content.AmmoEffect(options)` {#ccbplatformcontent-ammoeffect}

创建「弹药状态效果」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`AmmoEffectDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `AmmoEffectDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.AmmunitionType -->
#### `ccb.content.AmmunitionType(options)` {#ccbplatformcontent-ammunitiontype}

创建「弹药类型」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`AmmunitionTypeDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `AmmunitionTypeDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.Anatomy -->
#### `ccb.content.Anatomy(options)` {#ccbplatformcontent-anatomy}

创建「身体结构」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`AnatomyDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `AnatomyDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.AsciiArt -->
#### `ccb.content.AsciiArt(options)` {#ccbplatformcontent-asciiart}

创建「字符画 art」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`AsciiArtDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `AsciiArtDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.AttackVector -->
#### `ccb.content.AttackVector(options)` {#ccbplatformcontent-attackvector}

创建「攻击 vector」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`AttackVectorDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `AttackVectorDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.BashDamageProfile -->
#### `ccb.content.BashDamageProfile(options)` {#ccbplatformcontent-bashdamageprofile}

创建「钝击伤害配置档案」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`BashDamageProfileDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `BashDamageProfileDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.Behavior -->
#### `ccb.content.Behavior(options)` {#ccbplatformcontent-behavior}

创建「行为」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`BehaviorDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `BehaviorDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.Bionic -->
#### `ccb.content.Bionic(options)` {#ccbplatformcontent-bionic}

创建「仿生插件」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`BionicDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `BionicDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.Blacklist -->
#### `ccb.content.Blacklist(options)` {#ccbplatformcontent-blacklist}

创建「黑名单」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`BlacklistDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `BlacklistDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.BodyGraph -->
#### `ccb.content.BodyGraph(options)` {#ccbplatformcontent-bodygraph}

创建「身体 graph」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`BodyGraphDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `BodyGraphDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.BodyPart -->
#### `ccb.content.BodyPart(options)` {#ccbplatformcontent-bodypart}

创建「身体部件」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`BodyPartDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `BodyPartDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.ButcheryRequirement -->
#### `ccb.content.ButcheryRequirement(options)` {#ccbplatformcontent-butcheryrequirement}

创建「屠宰材料需求」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`ButcheryRequirementDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `ButcheryRequirementDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.CharacterModifier -->
#### `ccb.content.CharacterModifier(options)` {#ccbplatformcontent-charactermodifier}

创建「角色修正值」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`CharacterModifierDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `CharacterModifierDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.City -->
#### `ccb.content.City(options)` {#ccbplatformcontent-city}

创建「城市」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`CityDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `CityDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.CityBuilding -->
#### `ccb.content.CityBuilding(options)` {#ccbplatformcontent-citybuilding}

创建「城市建筑」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`CcbLuaValue`，**必填**）：字段：「选项」。
- **返回值**
    - `any`：字段。

<!-- ccb-lua-function:CcbPlatformContent.ClimbingAid -->
#### `ccb.content.ClimbingAid(options)` {#ccbplatformcontent-climbingaid}

创建「攀爬 aid」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`ClimbingAidDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `ClimbingAidDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.ClothingMod -->
#### `ccb.content.ClothingMod(options)` {#ccbplatformcontent-clothingmod}

创建「衣物 Mod」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`ClothingModDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `ClothingModDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.Conduct -->
#### `ccb.content.Conduct(options)` {#ccbplatformcontent-conduct}

创建「行为准则」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`ConductDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `AchievementDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.ConnectGroup -->
#### `ccb.content.ConnectGroup(options)` {#ccbplatformcontent-connectgroup}

创建「连接分组」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`ConnectGroupDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `ConnectGroupDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.Construction -->
#### `ccb.content.Construction(options)` {#ccbplatformcontent-construction}

创建一个建造蓝图构建器（`duration_moves` 默认 `0`，`activity_level` 默认 `1.0`）。

- **参数**
    - `options`（`ConstructionDefinitionOptions`，**必填**）：建造蓝图基础配置表。
- **返回值**
    - 返回 `ConstructionDefinition` 构建器，可链式添加前置地形、技能与材料。
- **常见用法**（添加一条建造蓝图）

  ```lua
  local ccb = require("ccb")
  local build = ccb.content.Construction {
      id = "my_constr_beacon",
      group = "my_build_beacon",
      category = "UTILITY",
      post_terrain = "t_concrete",
      duration_moves = 2000,
  }
  build:requires_skill("fabrication", 2)
  ccb.content.add(build)
  ```

<!-- ccb-lua-function:CcbPlatformContent.ConstructionCategory -->
#### `ccb.content.ConstructionCategory(options)` {#ccbplatformcontent-constructioncategory}

创建「建造分类」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`ConstructionCategoryDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `ConstructionCategoryDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.ConstructionGroup -->
#### `ccb.content.ConstructionGroup(options)` {#ccbplatformcontent-constructiongroup}

创建一个建造菜单分组。多个 Mod 往同一个组加建造项时，建议用 `upsert_construction_group` 提交。

- **参数**
    - `options`（`ConstructionGroupDefinitionOptions`，**必填**）：分组配置表，`id` 必填，`name` 省略时默认取 `id`。
- **返回值**
    - 返回 `ConstructionGroupDefinition` 构建器。
- **常见用法**（创建共享建造分组）

  ```lua
  local ccb = require("ccb")
  local group = ccb.content.ConstructionGroup {
      id = "my_build_beacon",
      name = "搭建净水信标",
  }
  ccb.content.upsert_construction_group(group)
  ```

<!-- ccb-lua-function:CcbPlatformContent.DamageInfoOrder -->
#### `ccb.content.DamageInfoOrder(options)` {#ccbplatformcontent-damageinfoorder}

创建「伤害信息顺序」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`DamageInfoOrderDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `DamageInfoOrderDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.DamageType -->
#### `ccb.content.DamageType(options)` {#ccbplatformcontent-damagetype}

创建「伤害类型」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`DamageTypeDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `DamageTypeDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.Dimension -->
#### `ccb.content.Dimension(options)` {#ccbplatformcontent-dimension}

创建「维度」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`DimensionDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `DimensionDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.DimensionRegionLayout -->
#### `ccb.content.DimensionRegionLayout(options)` {#ccbplatformcontent-dimensionregionlayout}

创建「维度区域布局」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`DimensionRegionLayoutDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `DimensionRegionLayoutDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.DiseaseType -->
#### `ccb.content.DiseaseType(options)` {#ccbplatformcontent-diseasetype}

创建「疾病类型」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`DiseaseTypeDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `DiseaseTypeDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.Dream -->
#### `ccb.content.Dream(options)` {#ccbplatformcontent-dream}

创建「dream」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`DreamDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `DreamDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.EffectType -->
#### `ccb.content.EffectType(options)` {#ccbplatformcontent-effecttype}

创建一个状态效果（Buff/负面状态）构建器。

- **参数**
    - `options`（`EffectTypeDefinitionOptions`，**必填**）：效果类型配置表，至少填唯一 `id`。
- **返回值**
    - 返回 `EffectTypeDefinition` 构建器。

<!-- ccb-lua-function:CcbPlatformContent.Emission -->
#### `ccb.content.Emission(options)` {#ccbplatformcontent-emission}

创建「释放物」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`EmissionDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `EmissionDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.Enchantment -->
#### `ccb.content.Enchantment(options)` {#ccbplatformcontent-enchantment}

创建「附魔」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`EnchantmentDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `EnchantmentDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.EndScreen -->
#### `ccb.content.EndScreen(options)` {#ccbplatformcontent-endscreen}

创建「结束 screen」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`EndScreenDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `EndScreenDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.EventStatistic -->
#### `ccb.content.EventStatistic(options)` {#ccbplatformcontent-eventstatistic}

创建「事件 statistic」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`CcbLuaValue`，**必填**）：字段：「选项」。
- **返回值**
    - `any`：字段。

<!-- ccb-lua-function:CcbPlatformContent.EventTransformation -->
#### `ccb.content.EventTransformation(options)` {#ccbplatformcontent-eventtransformation}

创建「事件变形」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`CcbLuaValue`，**必填**）：字段：「选项」。
- **返回值**
    - `any`：字段。

<!-- ccb-lua-function:CcbPlatformContent.ExplosionLight -->
#### `ccb.content.ExplosionLight(options)` {#ccbplatformcontent-explosionlight}

创建「爆炸光照」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`ExplosionLightDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `ExplosionLightDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.Faction -->
#### `ccb.content.Faction(options)` {#ccbplatformcontent-faction}

创建「派系」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`FactionDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `FactionDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.FactionMission -->
#### `ccb.content.FactionMission(options)` {#ccbplatformcontent-factionmission}

创建「派系任务」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`FactionMissionDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `FactionMissionDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.Fault -->
#### `ccb.content.Fault(options)` {#ccbplatformcontent-fault}

创建「故障」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`FaultDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `FaultDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.FaultFix -->
#### `ccb.content.FaultFix(options)` {#ccbplatformcontent-faultfix}

创建「故障 fix」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`FaultFixDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `FaultFixDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.FaultGroup -->
#### `ccb.content.FaultGroup(options)` {#ccbplatformcontent-faultgroup}

创建「故障分组」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`FaultGroupDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `FaultGroupDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.FieldType -->
#### `ccb.content.FieldType(options)` {#ccbplatformcontent-fieldtype}

创建「场类型」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`FieldTypeDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `FieldTypeDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.ForestBiomeComponent -->
#### `ccb.content.ForestBiomeComponent(options)` {#ccbplatformcontent-forestbiomecomponent}

创建「森林生物群系材料」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`ForestBiomeComponentDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `ForestBiomeComponentDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.ForestBiomeMapgen -->
#### `ccb.content.ForestBiomeMapgen(options)` {#ccbplatformcontent-forestbiomemapgen}

创建「森林生物群系地图生成」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`ForestBiomeMapgenDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `ForestBiomeMapgenDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.Furniture -->
#### `ccb.content.Furniture(options)` {#ccbplatformcontent-furniture}

创建「家具」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`FurnitureDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `FurnitureDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.Gate -->
#### `ccb.content.Gate(options)` {#ccbplatformcontent-gate}

创建「gate」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`GateDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `GateDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.Harvest -->
#### `ccb.content.Harvest(options)` {#ccbplatformcontent-harvest}

创建「收获」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`HarvestDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `HarvestDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.HarvestDropType -->
#### `ccb.content.HarvestDropType(options)` {#ccbplatformcontent-harvestdroptype}

创建「收获丢弃类型」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`HarvestDropTypeDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `HarvestDropTypeDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.HelpTopic -->
#### `ccb.content.HelpTopic(options)` {#ccbplatformcontent-helptopic}

创建「help 对话主题」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`HelpTopicDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `HelpTopicDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.HitRange -->
#### `ccb.content.HitRange(options)` {#ccbplatformcontent-hitrange}

创建「hit 范围」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`HitRangeDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `HitRangeDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.Item -->
#### `ccb.content.Item(options)` {#ccbplatformcontent-item}

创建一个物品构建器（在 `main.lua` 中使用）；继续链式配置属性后再调用 `ccb.content.add(...)` 放进游戏。

- **参数**
    - `options`（`ItemDefinitionOptions`，**必填**）：物品基础配置表，至少填唯一的 `id`（`symbol` 默认 `?`，`name` 省略取 `id`）。
- **返回值**
    - 返回 `ItemDefinition` 构建器，可继续调用 `:mass_grams()`、`:armor()`、`:on_use()` 等方法。
- **常见用法**（新建并提交一件最简物品）

  ```lua
  local ccb = require("ccb")
  local charm = ccb.content.Item {
      id = "my_mod_charm",
      name = "净水护身符",
      symbol = "*",
  }
  ccb.content.add(charm)
  ```

<!-- ccb-lua-function:CcbPlatformContent.ItemAction -->
#### `ccb.content.ItemAction(options)` {#ccbplatformcontent-itemaction}

创建「物品动作」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`ItemActionDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `ItemActionDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.ItemCategory -->
#### `ccb.content.ItemCategory(options)` {#ccbplatformcontent-itemcategory}

创建「物品分类」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`ItemCategoryDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `ItemCategoryDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.ItemGroup -->
#### `ccb.content.ItemGroup(options)` {#ccbplatformcontent-itemgroup}

创建「物品分组」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`ItemGroupDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `ItemGroupDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.ItemMigration -->
#### `ccb.content.ItemMigration(options)` {#ccbplatformcontent-itemmigration}

创建「物品迁移」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`ItemMigrationDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `ItemMigrationDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.JsonFlag -->
#### `ccb.content.JsonFlag(options)` {#ccbplatformcontent-jsonflag}

创建「json 标记」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`JsonFlagDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `JsonFlagDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.LimbScore -->
#### `ccb.content.LimbScore(options)` {#ccbplatformcontent-limbscore}

创建「limb 得分」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`LimbScoreDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `LimbScoreDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.MagicType -->
#### `ccb.content.MagicType(options)` {#ccbplatformcontent-magictype}

创建「魔法类型」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`MagicTypeDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `MagicTypeDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.MapExtra -->
#### `ccb.content.MapExtra(options)` {#ccbplatformcontent-mapextra}

创建「地图额外」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`MapExtraDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `MapExtraDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.MapExtraCollection -->
#### `ccb.content.MapExtraCollection(options)` {#ccbplatformcontent-mapextracollection}

创建「地图额外 collection」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`MapExtraCollectionDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `MapExtraCollectionDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.MartialArt -->
#### `ccb.content.MartialArt(options)` {#ccbplatformcontent-martialart}

创建「武术 art」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`MartialArtDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `MartialArtDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.Material -->
#### `ccb.content.Material(options)` {#ccbplatformcontent-material}

创建「材质」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`MaterialDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `MaterialDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.Migration -->
#### `ccb.content.Migration(options)` {#ccbplatformcontent-migration}

创建「迁移」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`MigrationDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `MigrationDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.Mission -->
#### `ccb.content.Mission(options)` {#ccbplatformcontent-mission}

创建「任务」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`MissionDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `MissionDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.Monster -->
#### `ccb.content.Monster(options)` {#ccbplatformcontent-monster}

创建一个怪物构建器（在 `main.lua` 中使用），配置完后传给 `ccb.content.add(...)`。

- **参数**
    - `options`（`MonsterDefinitionOptions`，**必填**）：怪物基础配置表，至少填唯一 `id`。
- **返回值**
    - 返回 `MonsterDefinition` 构建器，可继续设置血量、攻击、掉落组和行为。
- **常见用法**（用构建器创建一种新怪物）

  ```lua
  local ccb = require("ccb")
  local bot = ccb.content.Monster {
      id = "my_scout_bot",
      name = "巡逻小机器人",
      symbol = "r",
      color = "light_blue",
  }
  ccb.content.add(bot)
  ```

<!-- ccb-lua-function:CcbPlatformContent.MonsterAdjustment -->
#### `ccb.content.MonsterAdjustment(options)` {#ccbplatformcontent-monsteradjustment}

创建「怪物调整」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`MonsterAdjustmentDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `MonsterAdjustmentDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.MonsterAttack -->
#### `ccb.content.MonsterAttack(options)` {#ccbplatformcontent-monsterattack}

创建「怪物攻击」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`MonsterAttackDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `MonsterAttackDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.MonsterFaction -->
#### `ccb.content.MonsterFaction(options)` {#ccbplatformcontent-monsterfaction}

创建「怪物派系」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`MonsterFactionDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `MonsterFactionDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.MonsterFlag -->
#### `ccb.content.MonsterFlag(options)` {#ccbplatformcontent-monsterflag}

创建「怪物标记」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`MonsterFlagDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `MonsterFlagDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.MonsterGroup -->
#### `ccb.content.MonsterGroup(options)` {#ccbplatformcontent-monstergroup}

创建「怪物分组」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`MonsterGroupDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `MonsterGroupDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.MoodFace -->
#### `ccb.content.MoodFace(options)` {#ccbplatformcontent-moodface}

创建「心情 face」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`MoodFaceDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `MoodFaceDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.MoraleType -->
#### `ccb.content.MoraleType(options)` {#ccbplatformcontent-moraletype}

创建「士气类型」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`MoraleTypeDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `MoraleTypeDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.MovementMode -->
#### `ccb.content.MovementMode(options)` {#ccbplatformcontent-movementmode}

创建「移动模式」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`MovementModeDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `MovementModeDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.Mutation -->
#### `ccb.content.Mutation(options)` {#ccbplatformcontent-mutation}

创建一个突变或角色特性构建器。

- **参数**
    - `options`（`MutationDefinitionOptions`，**必填**）：突变配置表，至少填唯一 `id`。
- **返回值**
    - 返回 `MutationDefinition` 构建器。

<!-- ccb-lua-function:CcbPlatformContent.MutationCategory -->
#### `ccb.content.MutationCategory(options)` {#ccbplatformcontent-mutationcategory}

创建「突变分类」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`MutationCategoryDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `MutationCategoryDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.MutationType -->
#### `ccb.content.MutationType(options)` {#ccbplatformcontent-mutationtype}

创建「突变类型」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`MutationTypeDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `MutationTypeDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.NamedColor -->
#### `ccb.content.NamedColor(options)` {#ccbplatformcontent-namedcolor}

创建「named 颜色」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`NamedColorDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `NamedColorDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.NestedRecipeCategory -->
#### `ccb.content.NestedRecipeCategory(options)` {#ccbplatformcontent-nestedrecipecategory}

创建「nested 配方分类」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`NestedRecipeCategoryDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `NestedRecipeCategoryDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.Npc -->
#### `ccb.content.Npc(options)` {#ccbplatformcontent-npc}

创建「NPC」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`NpcDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `NpcDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.NpcClass -->
#### `ccb.content.NpcClass(options)` {#ccbplatformcontent-npcclass}

创建「NPC 类别」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`NpcClassDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `NpcClassDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.OmtPlaceholder -->
#### `ccb.content.OmtPlaceholder(options)` {#ccbplatformcontent-omtplaceholder}

创建「omt placeholder」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`OmtPlaceholderDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `OmtPlaceholderDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.OptionSlider -->
#### `ccb.content.OptionSlider(options)` {#ccbplatformcontent-optionslider}

创建「选项 slider」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`OptionSliderDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `OptionSliderDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.OverlayOrder -->
#### `ccb.content.OverlayOrder()` {#ccbplatformcontent-overlayorder}

创建「overlay 顺序」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - 无需传参
- **返回值**
    - `OverlayOrderDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.OvermapConnection -->
#### `ccb.content.OvermapConnection(options)` {#ccbplatformcontent-overmapconnection}

创建「大地图 connection」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`OvermapConnectionDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `OvermapConnectionDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.OvermapLandUseCode -->
#### `ccb.content.OvermapLandUseCode(options)` {#ccbplatformcontent-overmaplandusecode}

创建「大地图 land 使用代码」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`OvermapLandUseCodeDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `OvermapLandUseCodeDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.OvermapLocation -->
#### `ccb.content.OvermapLocation(options)` {#ccbplatformcontent-overmaplocation}

创建「大地图位置」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`OvermapLocationDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `OvermapLocationDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.OvermapSpecial -->
#### `ccb.content.OvermapSpecial(options)` {#ccbplatformcontent-overmapspecial}

创建「大地图特殊」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`OvermapSpecialDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `OvermapSpecialDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.OvermapTerrain -->
#### `ccb.content.OvermapTerrain(options)` {#ccbplatformcontent-overmapterrain}

创建「大地图地形」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`OvermapTerrainDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `OvermapTerrainDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.OvermapVision -->
#### `ccb.content.OvermapVision(options)` {#ccbplatformcontent-overmapvision}

创建「大地图 vision」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`OvermapVisionDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `OvermapVisionDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.PlantLifecycle -->
#### `ccb.content.PlantLifecycle(options)` {#ccbplatformcontent-plantlifecycle}

创建「plant lifecycle」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`CcbLuaValue`，**必填**）：字段：「选项」。
- **返回值**
    - `any`：字段。

<!-- ccb-lua-function:CcbPlatformContent.Playlist -->
#### `ccb.content.Playlist(options)` {#ccbplatformcontent-playlist}

创建「playlist」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`PlaylistDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `PlaylistDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.PostProcessGenerator -->
#### `ccb.content.PostProcessGenerator(options)` {#ccbplatformcontent-postprocessgenerator}

创建「后置 process 生成器」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`CcbLuaValue`，**必填**）：字段：「选项」。
- **返回值**
    - `any`：字段。

<!-- ccb-lua-function:CcbPlatformContent.Profession -->
#### `ccb.content.Profession(options)` {#ccbplatformcontent-profession}

创建「职业」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`ProfessionDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `ProfessionDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.ProfessionGroup -->
#### `ccb.content.ProfessionGroup(options)` {#ccbplatformcontent-professiongroup}

创建「职业分组」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`ProfessionGroupDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `ProfessionGroupDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.ProfessionItemBonus -->
#### `ccb.content.ProfessionItemBonus(options)` {#ccbplatformcontent-professionitembonus}

创建「职业物品加成」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`CcbLuaValue`，**必填**）：字段：「选项」。
- **返回值**
    - `any`：字段。

<!-- ccb-lua-function:CcbPlatformContent.ProfessionItemSubstitution -->
#### `ccb.content.ProfessionItemSubstitution(options)` {#ccbplatformcontent-professionitemsubstitution}

创建「职业物品 substitution」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`CcbLuaValue`，**必填**）：字段：「选项」。
- **返回值**
    - `any`：字段。

<!-- ccb-lua-function:CcbPlatformContent.Proficiency -->
#### `ccb.content.Proficiency(options)` {#ccbplatformcontent-proficiency}

创建「专长」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`ProficiencyDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `ProficiencyDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.ProficiencyCategory -->
#### `ccb.content.ProficiencyCategory(options)` {#ccbplatformcontent-proficiencycategory}

创建「专长分类」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`ProficiencyCategoryDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `ProficiencyCategoryDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.Recipe -->
#### `ccb.content.Recipe(options)` {#ccbplatformcontent-recipe}

创建一个合成或拆解配方构建器（注意：没有 `define_recipe`，配方统一用它配合 `content.add` 提交）。

- **参数**
    - `options`（`RecipeDefinitionOptions`，**必填**）：配方基础配置表。普通配方默认 `CC_OTHER`/`CSC_OTHER_OTHER` 且 `autolearn = true`；`uncraft = true` 表示拆解配方。
- **返回值**
    - 返回 `RecipeDefinition` 构建器，可继续添加材料、工具、专长和副产物。
- **常见用法**（新建一条最简合成配方）

  ```lua
  local ccb = require("ccb")
  local recipe = ccb.content.Recipe {
      id = "my_mod_charm",
      result = "my_mod_charm",
      skill = "fabrication",
      difficulty = 1,
      duration_moves = 500,
  }
  recipe:component("scrap", 1)
  ccb.content.add(recipe)
  ```

<!-- ccb-lua-function:CcbPlatformContent.RecipeCategory -->
#### `ccb.content.RecipeCategory(options)` {#ccbplatformcontent-recipecategory}

创建「配方分类」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`RecipeCategoryDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `RecipeCategoryDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.RecipeGroup -->
#### `ccb.content.RecipeGroup(options)` {#ccbplatformcontent-recipegroup}

创建「配方分组」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`RecipeGroupDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `RecipeGroupDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.RegionSettings -->
#### `ccb.content.RegionSettings(options)` {#ccbplatformcontent-regionsettings}

创建「区域设置」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`RegionSettingsDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `RegionSettingsDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.RegionSettingsCity -->
#### `ccb.content.RegionSettingsCity(options)` {#ccbplatformcontent-regionsettingscity}

创建「区域设置城市」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`RegionSettingsCityDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `RegionSettingsCityDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.RegionSettingsForest -->
#### `ccb.content.RegionSettingsForest(options)` {#ccbplatformcontent-regionsettingsforest}

创建「区域设置森林」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`RegionSettingsForestDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `RegionSettingsForestDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.RegionSettingsForestMapgen -->
#### `ccb.content.RegionSettingsForestMapgen(options)` {#ccbplatformcontent-regionsettingsforestmapgen}

创建「区域设置森林地图生成」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`RegionSettingsForestMapgenDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `RegionSettingsForestMapgenDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.RegionSettingsForestTrail -->
#### `ccb.content.RegionSettingsForestTrail(options)` {#ccbplatformcontent-regionsettingsforesttrail}

创建「区域设置森林小径」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`RegionSettingsForestTrailDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `RegionSettingsForestTrailDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.RegionSettingsHighway -->
#### `ccb.content.RegionSettingsHighway(options)` {#ccbplatformcontent-regionsettingshighway}

创建「区域设置公路」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`RegionSettingsHighwayDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `RegionSettingsHighwayDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.RegionSettingsLake -->
#### `ccb.content.RegionSettingsLake(options)` {#ccbplatformcontent-regionsettingslake}

创建「区域设置湖泊」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`RegionSettingsLakeDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `RegionSettingsLakeDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.RegionSettingsMapExtras -->
#### `ccb.content.RegionSettingsMapExtras(options)` {#ccbplatformcontent-regionsettingsmapextras}

创建「区域设置地图 extras」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`RegionSettingsMapExtrasDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `RegionSettingsMapExtrasDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.RegionSettingsOcean -->
#### `ccb.content.RegionSettingsOcean(options)` {#ccbplatformcontent-regionsettingsocean}

创建「区域设置海洋」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`RegionSettingsOceanDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `RegionSettingsOceanDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.RegionSettingsRavine -->
#### `ccb.content.RegionSettingsRavine(options)` {#ccbplatformcontent-regionsettingsravine}

创建「区域设置 ravine」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`RegionSettingsRavineDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `RegionSettingsRavineDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.RegionSettingsRiver -->
#### `ccb.content.RegionSettingsRiver(options)` {#ccbplatformcontent-regionsettingsriver}

创建「区域设置 river」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`RegionSettingsRiverDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `RegionSettingsRiverDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.RegionSettingsTerrainFurniture -->
#### `ccb.content.RegionSettingsTerrainFurniture(options)` {#ccbplatformcontent-regionsettingsterrainfurniture}

创建「区域设置地形家具」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`RegionSettingsTerrainFurnitureDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `RegionSettingsTerrainFurnitureDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.RegionTerrainFurniture -->
#### `ccb.content.RegionTerrainFurniture(options)` {#ccbplatformcontent-regionterrainfurniture}

创建「区域地形家具」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`RegionTerrainFurnitureDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `RegionTerrainFurnitureDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.RelicProcgen -->
#### `ccb.content.RelicProcgen(options)` {#ccbplatformcontent-relicprocgen}

创建「relic procgen」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`CcbLuaValue`，**必填**）：字段：「选项」。
- **返回值**
    - `any`：字段。

<!-- ccb-lua-function:CcbPlatformContent.Requirement -->
#### `ccb.content.Requirement(options)` {#ccbplatformcontent-requirement}

创建一个可复用的材料/工具需求包构建器，避免在多个配方里重复写同一组材料。

- **参数**
    - `options`（`RequirementDefinitionOptions`，**必填**）：需求包配置表，至少填唯一 `id`。
- **返回值**
    - 返回 `RequirementDefinition` 构建器，可链式调用 `:component_any(...)` 与 `:tool_any(...)`。
- **常见用法**（抽出一份可复用的材料清单）

  ```lua
  local ccb = require("ccb")
  local req = ccb.content.Requirement { id = "my_req_wire", name = "基础布线" }
  req:component_any {
      { id = "wire", count = 4 },
      { id = "cable", count = 4 },
  }
  ccb.content.add(req)
  ```

<!-- ccb-lua-function:CcbPlatformContent.RotatableSymbol -->
#### `ccb.content.RotatableSymbol(options)` {#ccbplatformcontent-rotatablesymbol}

创建「rotatable 符号」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`RotatableSymbolDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `RotatableSymbolDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.Scenario -->
#### `ccb.content.Scenario(options)` {#ccbplatformcontent-scenario}

创建「开局场景」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`ScenarioDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `ScenarioDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.ScentType -->
#### `ccb.content.ScentType(options)` {#ccbplatformcontent-scenttype}

创建「scent 类型」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`ScentTypeDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `ScentTypeDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.Score -->
#### `ccb.content.Score(options)` {#ccbplatformcontent-score}

创建「得分」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`ScoreDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `ScoreDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.ShopkeeperBlacklist -->
#### `ccb.content.ShopkeeperBlacklist(options)` {#ccbplatformcontent-shopkeeperblacklist}

创建「店主黑名单」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`ShopkeeperDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `ShopkeeperDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.ShopkeeperConsumptionRates -->
#### `ccb.content.ShopkeeperConsumptionRates(options)` {#ccbplatformcontent-shopkeeperconsumptionrates}

创建「店主 consumption rates」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`ShopkeeperDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `ShopkeeperDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.ShopkeeperWhitelist -->
#### `ccb.content.ShopkeeperWhitelist(options)` {#ccbplatformcontent-shopkeeperwhitelist}

创建「店主白名单」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`ShopkeeperDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `ShopkeeperDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.Skill -->
#### `ccb.content.Skill(options)` {#ccbplatformcontent-skill}

创建「技能」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`SkillDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `SkillDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.SkillDisplay -->
#### `ccb.content.SkillDisplay(options)` {#ccbplatformcontent-skilldisplay}

创建「技能显示」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`SkillDisplayDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `SkillDisplayDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.SnippetCategory -->
#### `ccb.content.SnippetCategory(options)` {#ccbplatformcontent-snippetcategory}

创建「文本片段分类」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`SnippetCategoryDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `SnippetCategoryDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.SoundEffect -->
#### `ccb.content.SoundEffect(options)` {#ccbplatformcontent-soundeffect}

创建「音效状态效果」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`SoundEffectDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `SoundEffectDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.SoundEffectPreload -->
#### `ccb.content.SoundEffectPreload(options)` {#ccbplatformcontent-soundeffectpreload}

创建「音效状态效果 preload」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`SoundEffectPreloadDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `SoundEffectDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.Species -->
#### `ccb.content.Species(options)` {#ccbplatformcontent-species}

创建「物种」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`SpeciesDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `SpeciesDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.SpeechPool -->
#### `ccb.content.SpeechPool(options)` {#ccbplatformcontent-speechpool}

创建「speech pool」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`SpeechPoolDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `SpeechPoolDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.SpeedDescription -->
#### `ccb.content.SpeedDescription(options)` {#ccbplatformcontent-speeddescription}

创建「速度说明」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`SpeedDescriptionDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `SpeedDescriptionDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.Spell -->
#### `ccb.content.Spell(options)` {#ccbplatformcontent-spell}

创建一个法术构建器。

- **参数**
    - `options`（`SpellDefinitionOptions`，**必填**）：法术配置表，至少填唯一 `id`。
- **返回值**
    - 返回 `SpellDefinition` 构建器。

<!-- ccb-lua-function:CcbPlatformContent.StartLocation -->
#### `ccb.content.StartLocation(options)` {#ccbplatformcontent-startlocation}

创建「开始位置」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`StartLocationDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `StartLocationDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.SubBodyPart -->
#### `ccb.content.SubBodyPart(options)` {#ccbplatformcontent-subbodypart}

创建「子身体部件」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`SubBodyPartDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `SubBodyPartDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.Technique -->
#### `ccb.content.Technique(options)` {#ccbplatformcontent-technique}

创建「招式」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`TechniqueDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `TechniqueDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.Terrain -->
#### `ccb.content.Terrain(options)` {#ccbplatformcontent-terrain}

创建「地形」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`TerrainDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `TerrainDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.TerrainTransform -->
#### `ccb.content.TerrainTransform(options)` {#ccbplatformcontent-terraintransform}

创建「地形变形」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`CcbLuaValue`，**必填**）：字段：「选项」。
- **返回值**
    - `any`：字段。

<!-- ccb-lua-function:CcbPlatformContent.ToolQuality -->
#### `ccb.content.ToolQuality(options)` {#ccbplatformcontent-toolquality}

创建「工具工具品质」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`ToolQualityDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `ToolQualityDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.TraitGroup -->
#### `ccb.content.TraitGroup(options)` {#ccbplatformcontent-traitgroup}

创建「特性分组」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`TraitGroupDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `TraitGroupDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.Trap -->
#### `ccb.content.Trap(options)` {#ccbplatformcontent-trap}

创建「陷阱」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`TrapDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `TrapDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.Vehicle -->
#### `ccb.content.Vehicle(options)` {#ccbplatformcontent-vehicle}

创建「载具」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`VehicleDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `VehicleDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.VehicleColorPalette -->
#### `ccb.content.VehicleColorPalette(options)` {#ccbplatformcontent-vehiclecolorpalette}

创建「载具颜色调色板」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`VehicleColorPaletteDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `VehicleColorPaletteDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.VehicleGroup -->
#### `ccb.content.VehicleGroup(options)` {#ccbplatformcontent-vehiclegroup}

创建「载具分组」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`VehicleGroupDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `VehicleGroupDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.VehiclePart -->
#### `ccb.content.VehiclePart(options)` {#ccbplatformcontent-vehiclepart}

创建「载具部件」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`VehiclePartDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `VehiclePartDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.VehiclePartCategory -->
#### `ccb.content.VehiclePartCategory(options)` {#ccbplatformcontent-vehiclepartcategory}

创建「载具部件分类」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`VehiclePartCategoryDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `VehiclePartCategoryDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.VehiclePartLocation -->
#### `ccb.content.VehiclePartLocation(options)` {#ccbplatformcontent-vehiclepartlocation}

创建「载具部件位置」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`VehiclePartLocationDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `VehiclePartLocationDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.VehiclePlacement -->
#### `ccb.content.VehiclePlacement(options)` {#ccbplatformcontent-vehicleplacement}

创建「载具 placement」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`CcbLuaValue`，**必填**）：字段：「选项」。
- **返回值**
    - `any`：字段。

<!-- ccb-lua-function:CcbPlatformContent.VehicleSpawn -->
#### `ccb.content.VehicleSpawn(options)` {#ccbplatformcontent-vehiclespawn}

创建「载具生成」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`CcbLuaValue`，**必填**）：字段：「选项」。
- **返回值**
    - `any`：字段。

<!-- ccb-lua-function:CcbPlatformContent.Vitamin -->
#### `ccb.content.Vitamin(options)` {#ccbplatformcontent-vitamin}

创建「维生素」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`VitaminDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `VitaminDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.WeakpointSet -->
#### `ccb.content.WeakpointSet(options)` {#ccbplatformcontent-weakpointset}

创建「weakpoint 设置」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`WeakpointSetDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `WeakpointSetDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.WeaponCategory -->
#### `ccb.content.WeaponCategory(options)` {#ccbplatformcontent-weaponcategory}

创建「武器分类」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`WeaponCategoryDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `WeaponCategoryDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.WeatherGenerator -->
#### `ccb.content.WeatherGenerator(options)` {#ccbplatformcontent-weathergenerator}

创建「天气生成器」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`WeatherGeneratorDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `WeatherGeneratorDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.WeatherType -->
#### `ccb.content.WeatherType(options)` {#ccbplatformcontent-weathertype}

创建「天气类型」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`WeatherTypeDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `WeatherTypeDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.Widget -->
#### `ccb.content.Widget(options)` {#ccbplatformcontent-widget}

创建「界面组件」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`WidgetDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `WidgetDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.Wound -->
#### `ccb.content.Wound(options)` {#ccbplatformcontent-wound}

创建「伤口」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`WoundDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `WoundDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.WoundFix -->
#### `ccb.content.WoundFix(options)` {#ccbplatformcontent-woundfix}

创建「伤口 fix」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`WoundFixDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `WoundFixDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.ZoneType -->
#### `ccb.content.ZoneType(options)` {#ccbplatformcontent-zonetype}

创建「区域类型」构建器（配置完成后需调用 `ccb.content.add(...)` 提交）。

- **参数**
    - `options`（`ZoneTypeDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `ZoneTypeDefinition`：字段。

#### `define_*` 静态定义（`.data.lua`） (70)

<!-- ccb-lua-function:CcbPlatformContent.define_achievement -->
#### `ccb.content.define_achievement(options)` {#ccbplatformcontent-define_achievement}

在 `*.data.lua` 静态配置文件中定义「成就」。

- **参数**
    - `options`（`StaticAchievementOptions`，**必填**）：字段：「选项」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbPlatformContent.define_addiction_type -->
#### `ccb.content.define_addiction_type(options)` {#ccbplatformcontent-define_addiction_type}

在 `*.data.lua` 静态配置文件中定义「成瘾类型」。

- **参数**
    - `options`（`StaticAddictionTypeOptions`，**必填**）：字段：「选项」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbPlatformContent.define_ammunition_type -->
#### `ccb.content.define_ammunition_type(options)` {#ccbplatformcontent-define_ammunition_type}

在 `*.data.lua` 静态配置文件中定义「弹药类型」。

- **参数**
    - `options`（`OrderedAmmunitionTypeOptions`，**必填**）：字段：「选项」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbPlatformContent.define_ascii_art -->
#### `ccb.content.define_ascii_art(options)` {#ccbplatformcontent-define_ascii_art}

在 `*.data.lua` 静态配置文件中定义「字符画 art」。

- **参数**
    - `options`（`StaticAsciiArtOptions`，**必填**）：字段：「选项」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbPlatformContent.define_camp_migration -->
#### `ccb.content.define_camp_migration(options)` {#ccbplatformcontent-define_camp_migration}

在 `*.data.lua` 静态配置文件中定义「营地迁移」。

- **参数**
    - `options`（`CampMigrationOptions`，**必填**）：字段：「选项」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbPlatformContent.define_character_modifier -->
#### `ccb.content.define_character_modifier(options)` {#ccbplatformcontent-define_character_modifier}

在 `*.data.lua` 静态配置文件中定义「角色修正值」。

- **参数**
    - `options`（`NativeCharacterModifierOptions`，**必填**）：字段：「选项」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbPlatformContent.define_city_building -->
#### `ccb.content.define_city_building(options)` {#ccbplatformcontent-define_city_building}

在 `*.data.lua` 静态配置文件中定义「城市建筑」。

- **参数**
    - `options`（`StaticCityBuildingOptions`，**必填**）：字段：「选项」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbPlatformContent.define_climate_station -->
#### `ccb.content.define_climate_station(options)` {#ccbplatformcontent-define_climate_station}

在 `*.data.lua` 静态配置文件中定义「气候 station」。

- **参数**
    - `options`（`ClimateStationOptions`，**必填**）：字段：「选项」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbPlatformContent.define_conduct -->
#### `ccb.content.define_conduct(options)` {#ccbplatformcontent-define_conduct}

在 `*.data.lua` 静态配置文件中定义「行为准则」。

- **参数**
    - `options`（`StaticAchievementOptions`，**必填**）：字段：「选项」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbPlatformContent.define_construction -->
#### `ccb.content.define_construction(options)` {#ccbplatformcontent-define_construction}

在 `*.data.lua` 静态配置文件里直接定义一项建造蓝图。

- **参数**
    - `options`（`StaticConstructionOptions`，**必填**）：建造静态配置表（见 `StaticConstructionOptions`）。
- **返回值**
    - 无返回值。
- **常见用法**（在 .data.lua 静态定义建造蓝图）

  ```lua
  local ccb = require("ccb")
  ccb.content.define_construction {
      id = "my_static_pad",
      group = "my_build_beacon",
      category = "UTILITY",
      post_terrain = "t_concrete",
  }
  ```

<!-- ccb-lua-function:CcbPlatformContent.define_dialogue_topic -->
#### `ccb.content.define_dialogue_topic(options)` {#ccbplatformcontent-define_dialogue_topic}

在 `*.data.lua` 静态配置文件里定义一个 NPC 对话节点。

- **参数**
    - `options`（`StaticDialogueTopicOptions`，**必填**）：对话节点配置表（含 `id`、台词 `line` 和选项 `replies`）。
- **返回值**
    - 无返回值。
- **常见用法**（在 .data.lua 静态定义对话节点）

  ```lua
  local ccb = require("ccb")
  ccb.content.define_dialogue_topic {
      id = "TALK_MY_GUIDE",
      line = ccb.content.text("Need a hand?"),
      replies = {
          { text = ccb.content.text("Goodbye"), success = { topic = "TALK_DONE" } },
      },
  }
  ```

<!-- ccb-lua-function:CcbPlatformContent.define_external_option -->
#### `ccb.content.define_external_option(options)` {#ccbplatformcontent-define_external_option}

在 `*.data.lua` 静态配置文件中定义「external 选项」。

- **参数**
    - `options`（`ExternalOptionDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbPlatformContent.define_fault -->
#### `ccb.content.define_fault(options)` {#ccbplatformcontent-define_fault}

在 `*.data.lua` 静态配置文件中定义「故障」。

- **参数**
    - `options`（`StaticFaultOptions`，**必填**）：字段：「选项」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbPlatformContent.define_fault_fix -->
#### `ccb.content.define_fault_fix(options)` {#ccbplatformcontent-define_fault_fix}

在 `*.data.lua` 静态配置文件中定义「故障 fix」。

- **参数**
    - `options`（`StaticFaultFixOptions`，**必填**）：字段：「选项」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbPlatformContent.define_field_type -->
#### `ccb.content.define_field_type(options)` {#ccbplatformcontent-define_field_type}

在 `*.data.lua` 静态配置文件中定义「场类型」。

- **参数**
    - `options`（`StaticFieldTypeOptions`，**必填**）：字段：「选项」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbPlatformContent.define_fixed_overmap_special -->
#### `ccb.content.define_fixed_overmap_special(options)` {#ccbplatformcontent-define_fixed_overmap_special}

在 `*.data.lua` 静态配置文件中定义「fixed 大地图特殊」。

- **参数**
    - `options`（`StaticFixedOvermapSpecialOptions`，**必填**）：字段：「选项」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbPlatformContent.define_forest_biome_component -->
#### `ccb.content.define_forest_biome_component(options)` {#ccbplatformcontent-define_forest_biome_component}

在 `*.data.lua` 静态配置文件中定义「森林生物群系材料」。

- **参数**
    - `options`（`StaticForestBiomeComponent`，**必填**）：字段：「选项」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbPlatformContent.define_forest_biome_mapgen -->
#### `ccb.content.define_forest_biome_mapgen(options)` {#ccbplatformcontent-define_forest_biome_mapgen}

在 `*.data.lua` 静态配置文件中定义「森林生物群系地图生成」。

- **参数**
    - `options`（`StaticForestBiomeMapgen`，**必填**）：字段：「选项」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbPlatformContent.define_furniture -->
#### `ccb.content.define_furniture(options)` {#ccbplatformcontent-define_furniture}

在 `*.data.lua` 静态配置文件中定义「家具」。

- **参数**
    - `options`（`StaticFurnitureOptions`，**必填**）：字段：「选项」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbPlatformContent.define_harvest -->
#### `ccb.content.define_harvest(options)` {#ccbplatformcontent-define_harvest}

在 `*.data.lua` 静态配置文件中定义「收获」。

- **参数**
    - `options`（`StaticHarvestOptions`，**必填**）：字段：「选项」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbPlatformContent.define_item -->
#### `ccb.content.define_item(options)` {#ccbplatformcontent-define_item}

在 `*.data.lua` 静态配置文件里直接定义一件新物品。

- **参数**
    - `options`（`StaticItemOptions`，**必填**）：物品静态配置表（见 `StaticItemOptions`）。
- **返回值**
    - 无返回值（立即登记到静态内容表）。
- **常见用法**（在 .data.lua 静态定义物品）

  ```lua
  local ccb = require("ccb")
  ccb.content.define_item {
      id = "my_sensor",
      category = "tools",
      name = ccb.content.text("pocket water sensor"),
      symbol = "?",
      mass = "120 g",
      volume = "100 ml",
  }
  ```

<!-- ccb-lua-function:CcbPlatformContent.define_item_action -->
#### `ccb.content.define_item_action(options)` {#ccbplatformcontent-define_item_action}

在 `*.data.lua` 静态配置文件中定义「物品动作」。

- **参数**
    - `options`（`ItemActionDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbPlatformContent.define_magic_type -->
#### `ccb.content.define_magic_type(options)` {#ccbplatformcontent-define_magic_type}

在 `*.data.lua` 静态配置文件中定义「魔法类型」。

- **参数**
    - `options`（`OrderedMagicType`，**必填**）：字段：「选项」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbPlatformContent.define_map_extra -->
#### `ccb.content.define_map_extra(options)` {#ccbplatformcontent-define_map_extra}

在 `*.data.lua` 静态配置文件中定义「地图额外」。

- **参数**
    - `options`（`OrderedMapExtraOptions`，**必填**）：字段：「选项」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbPlatformContent.define_map_extra_collection -->
#### `ccb.content.define_map_extra_collection(options)` {#ccbplatformcontent-define_map_extra_collection}

在 `*.data.lua` 静态配置文件中定义「地图额外 collection」。

- **参数**
    - `options`（`OrderedMapExtraCollectionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbPlatformContent.define_mapgen -->
#### `ccb.content.define_mapgen(options)` {#ccbplatformcontent-define_mapgen}

在 `*.data.lua` 静态配置文件中定义「地图生成」。

- **参数**
    - `options`（`StaticMapgenDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbPlatformContent.define_mapgen_palette -->
#### `ccb.content.define_mapgen_palette(options)` {#ccbplatformcontent-define_mapgen_palette}

在 `*.data.lua` 静态配置文件中定义「地图生成调色板」。

- **参数**
    - `options`（`StaticMapgenPaletteOptions`，**必填**）：字段：「选项」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbPlatformContent.define_martial_art -->
#### `ccb.content.define_martial_art(options)` {#ccbplatformcontent-define_martial_art}

在 `*.data.lua` 静态配置文件中定义「武术 art」。

- **参数**
    - `options`（`StaticMartialArtOptions`，**必填**）：字段：「选项」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbPlatformContent.define_mission -->
#### `ccb.content.define_mission(options)` {#ccbplatformcontent-define_mission}

在 `*.data.lua` 静态配置文件中定义「任务」。

- **参数**
    - `options`（`StaticMissionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbPlatformContent.define_mod_migration -->
#### `ccb.content.define_mod_migration(options)` {#ccbplatformcontent-define_mod_migration}

在 `*.data.lua` 静态配置文件中定义「Mod 迁移」。

- **参数**
    - `options`（`ModMigrationDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbPlatformContent.define_monster -->
#### `ccb.content.define_monster(options)` {#ccbplatformcontent-define_monster}

在 `*.data.lua` 静态配置文件里直接定义一种新怪物。

- **参数**
    - `options`（`StaticMonsterOptions`，**必填**）：怪物静态配置表（见 `StaticMonsterOptions`）。
- **返回值**
    - 无返回值（立即登记到静态内容表）。
- **常见用法**（在 .data.lua 静态定义怪物）

  ```lua
  local ccb = require("ccb")
  ccb.content.define_monster {
      id = "my_scout_bot",
      name = ccb.content.text("camp scout bot"),
      symbol = "r",
      color = "light_blue",
      hp = 40,
  }
  ```

<!-- ccb-lua-function:CcbPlatformContent.define_monster_attack -->
#### `ccb.content.define_monster_attack(options)` {#ccbplatformcontent-define_monster_attack}

在 `*.data.lua` 静态配置文件中定义「怪物攻击」。

- **参数**
    - `options`（`StaticMonsterAttackOverride`，**必填**）：字段：「选项」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbPlatformContent.define_monster_faction -->
#### `ccb.content.define_monster_faction(options)` {#ccbplatformcontent-define_monster_faction}

在 `*.data.lua` 静态配置文件中定义「怪物派系」。

- **参数**
    - `options`（`StaticMonsterFactionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbPlatformContent.define_mutable_overmap_special -->
#### `ccb.content.define_mutable_overmap_special(options)` {#ccbplatformcontent-define_mutable_overmap_special}

在 `*.data.lua` 静态配置文件中定义「mutable 大地图特殊」。

- **参数**
    - `options`（`StaticMutableOvermapSpecialOptions`，**必填**）：字段：「选项」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbPlatformContent.define_mutation -->
#### `ccb.content.define_mutation(options)` {#ccbplatformcontent-define_mutation}

在 `*.data.lua` 静态配置文件中定义「突变」。

- **参数**
    - `options`（`StaticMutationOptions`，**必填**）：字段：「选项」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbPlatformContent.define_mutation_type -->
#### `ccb.content.define_mutation_type(options)` {#ccbplatformcontent-define_mutation_type}

在 `*.data.lua` 静态配置文件中定义「突变类型」。

- **参数**
    - `options`（`StaticMutationTypeOptions`，**必填**）：字段：「选项」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbPlatformContent.define_npc -->
#### `ccb.content.define_npc(options)` {#ccbplatformcontent-define_npc}

在 `*.data.lua` 静态配置文件中定义「NPC」。

- **参数**
    - `options`（`StaticNpcOptions`，**必填**）：字段：「选项」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbPlatformContent.define_npc_class -->
#### `ccb.content.define_npc_class(options)` {#ccbplatformcontent-define_npc_class}

在 `*.data.lua` 静态配置文件中定义「NPC 类别」。

- **参数**
    - `options`（`StaticNpcClassOptions`，**必填**）：字段：「选项」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbPlatformContent.define_overmap_terrain -->
#### `ccb.content.define_overmap_terrain(options)` {#ccbplatformcontent-define_overmap_terrain}

在 `*.data.lua` 静态配置文件中定义「大地图地形」。

- **参数**
    - `options`（`StaticOvermapTerrainOptions`，**必填**）：字段：「选项」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbPlatformContent.define_pet_slot -->
#### `ccb.content.define_pet_slot(options)` {#ccbplatformcontent-define_pet_slot}

在 `*.data.lua` 静态配置文件中定义「宠物槽位」。

- **参数**
    - `options`（`StaticPetSlotOptions`，**必填**）：字段：「选项」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbPlatformContent.define_profession -->
#### `ccb.content.define_profession(options)` {#ccbplatformcontent-define_profession}

在 `*.data.lua` 静态配置文件中定义「职业」。

- **参数**
    - `options`（`StaticProfessionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbPlatformContent.define_proficiency -->
#### `ccb.content.define_proficiency(options)` {#ccbplatformcontent-define_proficiency}

在 `*.data.lua` 静态配置文件中定义「专长」。

- **参数**
    - `options`（`StaticProficiencyOptions`，**必填**）：字段：「选项」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbPlatformContent.define_proficiency_category -->
#### `ccb.content.define_proficiency_category(options)` {#ccbplatformcontent-define_proficiency_category}

在 `*.data.lua` 静态配置文件中定义「专长分类」。

- **参数**
    - `options`（`StaticProficiencyCategoryOptions`，**必填**）：字段：「选项」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbPlatformContent.define_recipe_category -->
#### `ccb.content.define_recipe_category(options)` {#ccbplatformcontent-define_recipe_category}

在 `*.data.lua` 静态配置文件中定义「配方分类」。

- **参数**
    - `options`（`StaticRecipeCategoryOptions`，**必填**）：字段：「选项」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbPlatformContent.define_region_settings_forest -->
#### `ccb.content.define_region_settings_forest(options)` {#ccbplatformcontent-define_region_settings_forest}

在 `*.data.lua` 静态配置文件中定义「区域设置森林」。

- **参数**
    - `options`（`OrderedRegionSettingsForest`，**必填**）：字段：「选项」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbPlatformContent.define_region_settings_forest_mapgen -->
#### `ccb.content.define_region_settings_forest_mapgen(options)` {#ccbplatformcontent-define_region_settings_forest_mapgen}

在 `*.data.lua` 静态配置文件中定义「区域设置森林地图生成」。

- **参数**
    - `options`（`OrderedRegionSettingsForestMapgen`，**必填**）：字段：「选项」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbPlatformContent.define_region_settings_forest_trail -->
#### `ccb.content.define_region_settings_forest_trail(options)` {#ccbplatformcontent-define_region_settings_forest_trail}

在 `*.data.lua` 静态配置文件中定义「区域设置森林小径」。

- **参数**
    - `options`（`OrderedRegionSettingsForestTrail`，**必填**）：字段：「选项」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbPlatformContent.define_region_settings_lake -->
#### `ccb.content.define_region_settings_lake(options)` {#ccbplatformcontent-define_region_settings_lake}

在 `*.data.lua` 静态配置文件中定义「区域设置湖泊」。

- **参数**
    - `options`（`OrderedRegionSettingsLake`，**必填**）：字段：「选项」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbPlatformContent.define_region_settings_map_extras -->
#### `ccb.content.define_region_settings_map_extras(options)` {#ccbplatformcontent-define_region_settings_map_extras}

在 `*.data.lua` 静态配置文件中定义「区域设置地图 extras」。

- **参数**
    - `options`（`OrderedRegionSettingsMapExtras`，**必填**）：字段：「选项」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbPlatformContent.define_region_settings_ocean -->
#### `ccb.content.define_region_settings_ocean(options)` {#ccbplatformcontent-define_region_settings_ocean}

在 `*.data.lua` 静态配置文件中定义「区域设置海洋」。

- **参数**
    - `options`（`OrderedRegionSettingsOcean`，**必填**）：字段：「选项」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbPlatformContent.define_region_settings_ravine -->
#### `ccb.content.define_region_settings_ravine(options)` {#ccbplatformcontent-define_region_settings_ravine}

在 `*.data.lua` 静态配置文件中定义「区域设置 ravine」。

- **参数**
    - `options`（`OrderedRegionSettingsRavine`，**必填**）：字段：「选项」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbPlatformContent.define_region_settings_river -->
#### `ccb.content.define_region_settings_river(options)` {#ccbplatformcontent-define_region_settings_river}

在 `*.data.lua` 静态配置文件中定义「区域设置 river」。

- **参数**
    - `options`（`OrderedRegionSettingsRiver`，**必填**）：字段：「选项」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbPlatformContent.define_region_settings_terrain_furniture -->
#### `ccb.content.define_region_settings_terrain_furniture(options)` {#ccbplatformcontent-define_region_settings_terrain_furniture}

在 `*.data.lua` 静态配置文件中定义「区域设置地形家具」。

- **参数**
    - `options`（`OrderedRegionSettingsTerrainFurniture`，**必填**）：字段：「选项」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbPlatformContent.define_region_terrain_furniture -->
#### `ccb.content.define_region_terrain_furniture(options)` {#ccbplatformcontent-define_region_terrain_furniture}

在 `*.data.lua` 静态配置文件中定义「区域地形家具」。

- **参数**
    - `options`（`OrderedRegionTerrainFurniture`，**必填**）：字段：「选项」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbPlatformContent.define_riding_config -->
#### `ccb.content.define_riding_config(options)` {#ccbplatformcontent-define_riding_config}

在 `*.data.lua` 静态配置文件中定义「骑乘配置」。

- **参数**
    - `options`（`StaticRidingConfigOptions`，**必填**）：字段：「选项」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbPlatformContent.define_scenario -->
#### `ccb.content.define_scenario(options)` {#ccbplatformcontent-define_scenario}

在 `*.data.lua` 静态配置文件中定义「开局场景」。

- **参数**
    - `options`（`StaticScenarioOptions`，**必填**）：字段：「选项」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbPlatformContent.define_spell -->
#### `ccb.content.define_spell(options)` {#ccbplatformcontent-define_spell}

在 `*.data.lua` 静态配置文件中定义「法术」。

- **参数**
    - `options`（`StaticSpellOptions`，**必填**）：字段：「选项」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbPlatformContent.define_start_location -->
#### `ccb.content.define_start_location(options)` {#ccbplatformcontent-define_start_location}

在 `*.data.lua` 静态配置文件中定义「开始位置」。

- **参数**
    - `options`（`StaticStartLocationOptions`，**必填**）：字段：「选项」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbPlatformContent.define_technique -->
#### `ccb.content.define_technique(options)` {#ccbplatformcontent-define_technique}

在 `*.data.lua` 静态配置文件中定义「招式」。

- **参数**
    - `options`（`StaticTechniqueOptions`，**必填**）：字段：「选项」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbPlatformContent.define_ter_furn_migration -->
#### `ccb.content.define_ter_furn_migration(options)` {#ccbplatformcontent-define_ter_furn_migration}

在 `*.data.lua` 静态配置文件中定义「ter furn 迁移」。

- **参数**
    - `options`（`StaticTerFurnMigrationOptions`，**必填**）：字段：「选项」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbPlatformContent.define_terrain -->
#### `ccb.content.define_terrain(options)` {#ccbplatformcontent-define_terrain}

在 `*.data.lua` 静态配置文件中定义「地形」。

- **参数**
    - `options`（`StaticTerrainOptions`，**必填**）：字段：「选项」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbPlatformContent.define_trait_group -->
#### `ccb.content.define_trait_group(options)` {#ccbplatformcontent-define_trait_group}

在 `*.data.lua` 静态配置文件中定义「特性分组」。

- **参数**
    - `options`（`StaticTraitGroupOptions`，**必填**）：字段：「选项」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbPlatformContent.define_trait_migration -->
#### `ccb.content.define_trait_migration(options)` {#ccbplatformcontent-define_trait_migration}

在 `*.data.lua` 静态配置文件中定义「特性迁移」。

- **参数**
    - `options`（`TraitMigrationOptions`，**必填**）：字段：「选项」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbPlatformContent.define_trap -->
#### `ccb.content.define_trap(options)` {#ccbplatformcontent-define_trap}

在 `*.data.lua` 静态配置文件中定义「陷阱」。

- **参数**
    - `options`（`StaticTrapOptions`，**必填**）：字段：「选项」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbPlatformContent.define_vehicle -->
#### `ccb.content.define_vehicle(options)` {#ccbplatformcontent-define_vehicle}

在 `*.data.lua` 静态配置文件中定义「载具」。

- **参数**
    - `options`（`StaticVehicleOptions`，**必填**）：字段：「选项」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbPlatformContent.define_vehicle_group -->
#### `ccb.content.define_vehicle_group(options)` {#ccbplatformcontent-define_vehicle_group}

在 `*.data.lua` 静态配置文件中定义「载具分组」。

- **参数**
    - `options`（`StaticVehicleGroupOptions`，**必填**）：字段：「选项」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbPlatformContent.define_vehicle_part -->
#### `ccb.content.define_vehicle_part(options)` {#ccbplatformcontent-define_vehicle_part}

在 `*.data.lua` 静态配置文件中定义「载具部件」。

- **参数**
    - `options`（`StaticVehiclePartOptions`，**必填**）：字段：「选项」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbPlatformContent.define_vehicle_part_location -->
#### `ccb.content.define_vehicle_part_location(options)` {#ccbplatformcontent-define_vehicle_part_location}

在 `*.data.lua` 静态配置文件中定义「载具部件位置」。

- **参数**
    - `options`（`OrderedVehiclePartLocationOptions`，**必填**）：字段：「选项」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbPlatformContent.define_weakpoint_set -->
#### `ccb.content.define_weakpoint_set(options)` {#ccbplatformcontent-define_weakpoint_set}

在 `*.data.lua` 静态配置文件中定义「weakpoint 设置」。

- **参数**
    - `options`（`StaticWeakpointSetOptions`，**必填**）：字段：「选项」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbPlatformContent.define_widget -->
#### `ccb.content.define_widget(options)` {#ccbplatformcontent-define_widget}

在 `*.data.lua` 静态配置文件中定义「界面组件」。

- **参数**
    - `options`（`StaticWidgetOptions`，**必填**）：字段：「选项」。
- **返回值**
    - 无返回值（仅执行操作）

#### `edit_*` 修改已有内容 (121)

<!-- ccb-lua-function:CcbPlatformContent.edit_activity_type -->
#### `ccb.content.edit_activity_type(id)` {#ccbplatformcontent-edit_activity_type}

打开已有的「活动类型」进行局部修改。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `ActivityTypeDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.edit_addiction_type -->
#### `ccb.content.edit_addiction_type(id)` {#ccbplatformcontent-edit_addiction_type}

打开已有的「成瘾类型」进行局部修改。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `AddictionTypeDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.edit_ammo_effect -->
#### `ccb.content.edit_ammo_effect(id)` {#ccbplatformcontent-edit_ammo_effect}

打开已有的「弹药状态效果」进行局部修改。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `AmmoEffectDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.edit_ammunition_type -->
#### `ccb.content.edit_ammunition_type(id)` {#ccbplatformcontent-edit_ammunition_type}

打开已有的「弹药类型」进行局部修改。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `AmmunitionTypeDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.edit_anatomy -->
#### `ccb.content.edit_anatomy(id)` {#ccbplatformcontent-edit_anatomy}

打开已有的「身体结构」进行局部修改。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `AnatomyDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.edit_ascii_art -->
#### `ccb.content.edit_ascii_art(id)` {#ccbplatformcontent-edit_ascii_art}

打开已有的「字符画 art」进行局部修改。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `AsciiArtDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.edit_attack_vector -->
#### `ccb.content.edit_attack_vector(id)` {#ccbplatformcontent-edit_attack_vector}

打开已有的「攻击 vector」进行局部修改。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `AttackVectorDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.edit_bash_damage_profile -->
#### `ccb.content.edit_bash_damage_profile(id)` {#ccbplatformcontent-edit_bash_damage_profile}

打开已有的「钝击伤害配置档案」进行局部修改。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `BashDamageProfileDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.edit_behavior -->
#### `ccb.content.edit_behavior(id)` {#ccbplatformcontent-edit_behavior}

打开已有的「行为」进行局部修改。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `BehaviorDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.edit_bionic -->
#### `ccb.content.edit_bionic(id)` {#ccbplatformcontent-edit_bionic}

打开已有的「仿生插件」进行局部修改。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `any`：字段。

<!-- ccb-lua-function:CcbPlatformContent.edit_body_graph -->
#### `ccb.content.edit_body_graph(id)` {#ccbplatformcontent-edit_body_graph}

打开已有的「身体 graph」进行局部修改。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `BodyGraphDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.edit_body_part -->
#### `ccb.content.edit_body_part(id)` {#ccbplatformcontent-edit_body_part}

打开已有的「身体部件」进行局部修改。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `BodyPartDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.edit_character_modifier -->
#### `ccb.content.edit_character_modifier(id)` {#ccbplatformcontent-edit_character_modifier}

打开已有的「角色修正值」进行局部修改。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `CharacterModifierDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.edit_city -->
#### `ccb.content.edit_city(id)` {#ccbplatformcontent-edit_city}

打开已有的「城市」进行局部修改。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `CityDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.edit_climbing_aid -->
#### `ccb.content.edit_climbing_aid(id)` {#ccbplatformcontent-edit_climbing_aid}

打开已有的「攀爬 aid」进行局部修改。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `ClimbingAidDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.edit_clothing_mod -->
#### `ccb.content.edit_clothing_mod(id)` {#ccbplatformcontent-edit_clothing_mod}

打开已有的「衣物 Mod」进行局部修改。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `ClothingModDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.edit_connect_group -->
#### `ccb.content.edit_connect_group(id)` {#ccbplatformcontent-edit_connect_group}

打开已有的「连接分组」进行局部修改。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `ConnectGroupDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.edit_construction_category -->
#### `ccb.content.edit_construction_category(id)` {#ccbplatformcontent-edit_construction_category}

打开已有的「建造分类」进行局部修改。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `ConstructionCategoryDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.edit_construction_group -->
#### `ccb.content.edit_construction_group(id)` {#ccbplatformcontent-edit_construction_group}

打开已有的「建造分组」进行局部修改。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `ConstructionGroupDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.edit_damage_info_order -->
#### `ccb.content.edit_damage_info_order(id)` {#ccbplatformcontent-edit_damage_info_order}

打开已有的「伤害信息顺序」进行局部修改。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `DamageInfoOrderDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.edit_damage_type -->
#### `ccb.content.edit_damage_type(id)` {#ccbplatformcontent-edit_damage_type}

打开已有的「伤害类型」进行局部修改。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `DamageTypeDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.edit_dimension -->
#### `ccb.content.edit_dimension(id)` {#ccbplatformcontent-edit_dimension}

打开已有的「维度」进行局部修改。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `DimensionDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.edit_dimension_region_layout -->
#### `ccb.content.edit_dimension_region_layout(id)` {#ccbplatformcontent-edit_dimension_region_layout}

打开已有的「维度区域布局」进行局部修改。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `DimensionRegionLayoutDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.edit_disease_type -->
#### `ccb.content.edit_disease_type(id)` {#ccbplatformcontent-edit_disease_type}

打开已有的「疾病类型」进行局部修改。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `DiseaseTypeDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.edit_effect_type -->
#### `ccb.content.edit_effect_type(id)` {#ccbplatformcontent-edit_effect_type}

打开已有的「状态效果类型」进行局部修改。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `EffectTypeDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.edit_emission -->
#### `ccb.content.edit_emission(id)` {#ccbplatformcontent-edit_emission}

打开已有的「释放物」进行局部修改。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `EmissionDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.edit_enchantment -->
#### `ccb.content.edit_enchantment(id)` {#ccbplatformcontent-edit_enchantment}

打开已有的「附魔」进行局部修改。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `any`：字段。

<!-- ccb-lua-function:CcbPlatformContent.edit_end_screen -->
#### `ccb.content.edit_end_screen(id)` {#ccbplatformcontent-edit_end_screen}

打开已有的「结束 screen」进行局部修改。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `EndScreenDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.edit_event_statistic -->
#### `ccb.content.edit_event_statistic(id)` {#ccbplatformcontent-edit_event_statistic}

打开已有的「事件 statistic」进行局部修改。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `any`：字段。

<!-- ccb-lua-function:CcbPlatformContent.edit_event_transformation -->
#### `ccb.content.edit_event_transformation(id)` {#ccbplatformcontent-edit_event_transformation}

打开已有的「事件变形」进行局部修改。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `any`：字段。

<!-- ccb-lua-function:CcbPlatformContent.edit_explosion_light -->
#### `ccb.content.edit_explosion_light(id)` {#ccbplatformcontent-edit_explosion_light}

打开已有的「爆炸光照」进行局部修改。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `ExplosionLightDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.edit_faction_mission -->
#### `ccb.content.edit_faction_mission(id)` {#ccbplatformcontent-edit_faction_mission}

打开已有的「派系任务」进行局部修改。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `FactionMissionDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.edit_fault_group -->
#### `ccb.content.edit_fault_group(id)` {#ccbplatformcontent-edit_fault_group}

打开已有的「故障分组」进行局部修改。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `FaultGroupDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.edit_field_type -->
#### `ccb.content.edit_field_type(id)` {#ccbplatformcontent-edit_field_type}

打开已有的「场类型」进行局部修改。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `FieldTypeDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.edit_forest_biome_component -->
#### `ccb.content.edit_forest_biome_component(id)` {#ccbplatformcontent-edit_forest_biome_component}

打开已有的「森林生物群系材料」进行局部修改。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `ForestBiomeComponentDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.edit_forest_biome_mapgen -->
#### `ccb.content.edit_forest_biome_mapgen(id)` {#ccbplatformcontent-edit_forest_biome_mapgen}

打开已有的「森林生物群系地图生成」进行局部修改。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `ForestBiomeMapgenDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.edit_harvest -->
#### `ccb.content.edit_harvest(id)` {#ccbplatformcontent-edit_harvest}

打开已有的「收获」进行局部修改。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `HarvestDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.edit_harvest_drop_type -->
#### `ccb.content.edit_harvest_drop_type(id)` {#ccbplatformcontent-edit_harvest_drop_type}

打开已有的「收获丢弃类型」进行局部修改。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `HarvestDropTypeDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.edit_help_topic -->
#### `ccb.content.edit_help_topic(id)` {#ccbplatformcontent-edit_help_topic}

打开已有的「help 对话主题」进行局部修改。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `HelpTopicDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.edit_item -->
#### `ccb.content.edit_item(id)` {#ccbplatformcontent-edit_item}

打开一件已有物品（原版或其他 Mod 定义的）进行局部修改，不覆盖你没提到的属性。

- **参数**
    - `id`（`string`，**必填**）：要修改的物品 ID。
- **返回值**
    - 返回 `ItemDefinition` 修改构建器，修改后同样调用 `ccb.content.add(...)` 提交。
- **常见用法**（只修改原版物品的个别字段）

  ```lua
  local ccb = require("ccb")
  local edited = ccb.content.edit_item("crowbar")
  edited:flag("DURABLE_MELEE")
  ccb.content.add(edited)
  ```

<!-- ccb-lua-function:CcbPlatformContent.edit_item_category -->
#### `ccb.content.edit_item_category(id)` {#ccbplatformcontent-edit_item_category}

打开已有的「物品分类」进行局部修改。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `ItemCategoryDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.edit_item_group -->
#### `ccb.content.edit_item_group(id)` {#ccbplatformcontent-edit_item_group}

打开已有的「物品分组」进行局部修改。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `ItemGroupDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.edit_json_flag -->
#### `ccb.content.edit_json_flag(id)` {#ccbplatformcontent-edit_json_flag}

打开已有的「json 标记」进行局部修改。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `JsonFlagDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.edit_limb_score -->
#### `ccb.content.edit_limb_score(id)` {#ccbplatformcontent-edit_limb_score}

打开已有的「limb 得分」进行局部修改。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `LimbScoreDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.edit_magic_type -->
#### `ccb.content.edit_magic_type(id)` {#ccbplatformcontent-edit_magic_type}

打开已有的「魔法类型」进行局部修改。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `MagicTypeDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.edit_map_extra_collection -->
#### `ccb.content.edit_map_extra_collection(id)` {#ccbplatformcontent-edit_map_extra_collection}

打开已有的「地图额外 collection」进行局部修改。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `MapExtraCollectionDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.edit_martial_art -->
#### `ccb.content.edit_martial_art(id)` {#ccbplatformcontent-edit_martial_art}

打开已有的「武术 art」进行局部修改。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `MartialArtDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.edit_material -->
#### `ccb.content.edit_material(id)` {#ccbplatformcontent-edit_material}

打开已有的「材质」进行局部修改。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `MaterialDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.edit_mission -->
#### `ccb.content.edit_mission(id)` {#ccbplatformcontent-edit_mission}

打开已有的「任务」进行局部修改。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `any`：字段。

<!-- ccb-lua-function:CcbPlatformContent.edit_monster -->
#### `ccb.content.edit_monster(id)` {#ccbplatformcontent-edit_monster}

打开已有的「怪物」进行局部修改。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `MonsterDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.edit_monster_attack -->
#### `ccb.content.edit_monster_attack(id)` {#ccbplatformcontent-edit_monster_attack}

打开已有的「怪物攻击」进行局部修改。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `MonsterAttackDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.edit_monster_faction -->
#### `ccb.content.edit_monster_faction(id)` {#ccbplatformcontent-edit_monster_faction}

打开已有的「怪物派系」进行局部修改。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `MonsterFactionDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.edit_monster_flag -->
#### `ccb.content.edit_monster_flag(id)` {#ccbplatformcontent-edit_monster_flag}

打开已有的「怪物标记」进行局部修改。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `MonsterFlagDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.edit_mood_face -->
#### `ccb.content.edit_mood_face(id)` {#ccbplatformcontent-edit_mood_face}

打开已有的「心情 face」进行局部修改。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `MoodFaceDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.edit_morale_type -->
#### `ccb.content.edit_morale_type(id)` {#ccbplatformcontent-edit_morale_type}

打开已有的「士气类型」进行局部修改。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `MoraleTypeDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.edit_movement_mode -->
#### `ccb.content.edit_movement_mode(id)` {#ccbplatformcontent-edit_movement_mode}

打开已有的「移动模式」进行局部修改。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `MovementModeDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.edit_mutation -->
#### `ccb.content.edit_mutation(id)` {#ccbplatformcontent-edit_mutation}

打开已有的「突变」进行局部修改。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `any`：字段。

<!-- ccb-lua-function:CcbPlatformContent.edit_mutation_category -->
#### `ccb.content.edit_mutation_category(id)` {#ccbplatformcontent-edit_mutation_category}

打开已有的「突变分类」进行局部修改。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `MutationCategoryDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.edit_mutation_type -->
#### `ccb.content.edit_mutation_type(id)` {#ccbplatformcontent-edit_mutation_type}

打开已有的「突变类型」进行局部修改。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `MutationTypeDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.edit_named_color -->
#### `ccb.content.edit_named_color(name)` {#ccbplatformcontent-edit_named_color}

打开已有的「named 颜色」进行局部修改。

- **参数**
    - `name`（`string`，**必填**）：文本或 ID：「名称」。
- **返回值**
    - `NamedColorDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.edit_nested_recipe_category -->
#### `ccb.content.edit_nested_recipe_category(id)` {#ccbplatformcontent-edit_nested_recipe_category}

打开已有的「nested 配方分类」进行局部修改。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `NestedRecipeCategoryDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.edit_omt_placeholder -->
#### `ccb.content.edit_omt_placeholder(id)` {#ccbplatformcontent-edit_omt_placeholder}

打开已有的「omt placeholder」进行局部修改。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `OmtPlaceholderDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.edit_option_slider -->
#### `ccb.content.edit_option_slider(id)` {#ccbplatformcontent-edit_option_slider}

打开已有的「选项 slider」进行局部修改。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `OptionSliderDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.edit_overlay_order -->
#### `ccb.content.edit_overlay_order()` {#ccbplatformcontent-edit_overlay_order}

打开已有的「overlay 顺序」进行局部修改。

- **参数**
    - 无需传参
- **返回值**
    - `OverlayOrderDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.edit_overmap_land_use_code -->
#### `ccb.content.edit_overmap_land_use_code(id)` {#ccbplatformcontent-edit_overmap_land_use_code}

打开已有的「大地图 land 使用代码」进行局部修改。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `OvermapLandUseCodeDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.edit_overmap_location -->
#### `ccb.content.edit_overmap_location(id)` {#ccbplatformcontent-edit_overmap_location}

打开已有的「大地图位置」进行局部修改。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `OvermapLocationDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.edit_overmap_vision -->
#### `ccb.content.edit_overmap_vision(id)` {#ccbplatformcontent-edit_overmap_vision}

打开已有的「大地图 vision」进行局部修改。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `OvermapVisionDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.edit_playlist -->
#### `ccb.content.edit_playlist(id)` {#ccbplatformcontent-edit_playlist}

打开已有的「playlist」进行局部修改。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `PlaylistDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.edit_post_process_generator -->
#### `ccb.content.edit_post_process_generator(id)` {#ccbplatformcontent-edit_post_process_generator}

打开已有的「后置 process 生成器」进行局部修改。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `any`：字段。

<!-- ccb-lua-function:CcbPlatformContent.edit_profession -->
#### `ccb.content.edit_profession(id)` {#ccbplatformcontent-edit_profession}

打开已有的「职业」进行局部修改。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `any`：字段。

<!-- ccb-lua-function:CcbPlatformContent.edit_profession_group -->
#### `ccb.content.edit_profession_group(id)` {#ccbplatformcontent-edit_profession_group}

打开已有的「职业分组」进行局部修改。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `ProfessionGroupDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.edit_profession_item_bonus -->
#### `ccb.content.edit_profession_item_bonus(id)` {#ccbplatformcontent-edit_profession_item_bonus}

打开已有的「职业物品加成」进行局部修改。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `any`：字段。

<!-- ccb-lua-function:CcbPlatformContent.edit_profession_item_substitution -->
#### `ccb.content.edit_profession_item_substitution(id)` {#ccbplatformcontent-edit_profession_item_substitution}

打开已有的「职业物品 substitution」进行局部修改。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `any`：字段。

<!-- ccb-lua-function:CcbPlatformContent.edit_proficiency -->
#### `ccb.content.edit_proficiency(id)` {#ccbplatformcontent-edit_proficiency}

打开已有的「专长」进行局部修改。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `ProficiencyDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.edit_proficiency_category -->
#### `ccb.content.edit_proficiency_category(id)` {#ccbplatformcontent-edit_proficiency_category}

打开已有的「专长分类」进行局部修改。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `ProficiencyCategoryDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.edit_recipe -->
#### `ccb.content.edit_recipe(id)` {#ccbplatformcontent-edit_recipe}

打开已有的「配方」进行局部修改。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `RecipeDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.edit_recipe_category -->
#### `ccb.content.edit_recipe_category(id)` {#ccbplatformcontent-edit_recipe_category}

打开已有的「配方分类」进行局部修改。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `RecipeCategoryDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.edit_recipe_group -->
#### `ccb.content.edit_recipe_group(id)` {#ccbplatformcontent-edit_recipe_group}

打开已有的「配方分组」进行局部修改。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `RecipeGroupDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.edit_region_settings -->
#### `ccb.content.edit_region_settings(id)` {#ccbplatformcontent-edit_region_settings}

打开已有的「区域设置」进行局部修改。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `RegionSettingsDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.edit_region_settings_city -->
#### `ccb.content.edit_region_settings_city(id)` {#ccbplatformcontent-edit_region_settings_city}

打开已有的「区域设置城市」进行局部修改。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `RegionSettingsCityDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.edit_region_settings_forest -->
#### `ccb.content.edit_region_settings_forest(id)` {#ccbplatformcontent-edit_region_settings_forest}

打开已有的「区域设置森林」进行局部修改。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `RegionSettingsForestDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.edit_region_settings_forest_mapgen -->
#### `ccb.content.edit_region_settings_forest_mapgen(id)` {#ccbplatformcontent-edit_region_settings_forest_mapgen}

打开已有的「区域设置森林地图生成」进行局部修改。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `RegionSettingsForestMapgenDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.edit_region_settings_forest_trail -->
#### `ccb.content.edit_region_settings_forest_trail(id)` {#ccbplatformcontent-edit_region_settings_forest_trail}

打开已有的「区域设置森林小径」进行局部修改。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `RegionSettingsForestTrailDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.edit_region_settings_highway -->
#### `ccb.content.edit_region_settings_highway(id)` {#ccbplatformcontent-edit_region_settings_highway}

打开已有的「区域设置公路」进行局部修改。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `RegionSettingsHighwayDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.edit_region_settings_lake -->
#### `ccb.content.edit_region_settings_lake(id)` {#ccbplatformcontent-edit_region_settings_lake}

打开已有的「区域设置湖泊」进行局部修改。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `RegionSettingsLakeDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.edit_region_settings_map_extras -->
#### `ccb.content.edit_region_settings_map_extras(id)` {#ccbplatformcontent-edit_region_settings_map_extras}

打开已有的「区域设置地图 extras」进行局部修改。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `RegionSettingsMapExtrasDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.edit_region_settings_ocean -->
#### `ccb.content.edit_region_settings_ocean(id)` {#ccbplatformcontent-edit_region_settings_ocean}

打开已有的「区域设置海洋」进行局部修改。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `RegionSettingsOceanDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.edit_region_settings_ravine -->
#### `ccb.content.edit_region_settings_ravine(id)` {#ccbplatformcontent-edit_region_settings_ravine}

打开已有的「区域设置 ravine」进行局部修改。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `RegionSettingsRavineDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.edit_region_settings_river -->
#### `ccb.content.edit_region_settings_river(id)` {#ccbplatformcontent-edit_region_settings_river}

打开已有的「区域设置 river」进行局部修改。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `RegionSettingsRiverDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.edit_region_settings_terrain_furniture -->
#### `ccb.content.edit_region_settings_terrain_furniture(id)` {#ccbplatformcontent-edit_region_settings_terrain_furniture}

打开已有的「区域设置地形家具」进行局部修改。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `RegionSettingsTerrainFurnitureDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.edit_region_terrain_furniture -->
#### `ccb.content.edit_region_terrain_furniture(id)` {#ccbplatformcontent-edit_region_terrain_furniture}

打开已有的「区域地形家具」进行局部修改。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `RegionTerrainFurnitureDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.edit_relic_procgen -->
#### `ccb.content.edit_relic_procgen(id)` {#ccbplatformcontent-edit_relic_procgen}

打开已有的「relic procgen」进行局部修改。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `any`：字段。

<!-- ccb-lua-function:CcbPlatformContent.edit_requirement -->
#### `ccb.content.edit_requirement(id)` {#ccbplatformcontent-edit_requirement}

打开已有的「材料需求」进行局部修改。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `RequirementDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.edit_rotatable_symbol -->
#### `ccb.content.edit_rotatable_symbol(key)` {#ccbplatformcontent-edit_rotatable_symbol}

打开已有的「rotatable 符号」进行局部修改。

- **参数**
    - `key`（`string`，**必填**）：文本或 ID：「键」。
- **返回值**
    - `RotatableSymbolDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.edit_scent_type -->
#### `ccb.content.edit_scent_type(id)` {#ccbplatformcontent-edit_scent_type}

打开已有的「scent 类型」进行局部修改。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `ScentTypeDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.edit_score -->
#### `ccb.content.edit_score(id)` {#ccbplatformcontent-edit_score}

打开已有的「得分」进行局部修改。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `ScoreDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.edit_skill -->
#### `ccb.content.edit_skill(id)` {#ccbplatformcontent-edit_skill}

打开已有的「技能」进行局部修改。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `SkillDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.edit_skill_display -->
#### `ccb.content.edit_skill_display(id)` {#ccbplatformcontent-edit_skill_display}

打开已有的「技能显示」进行局部修改。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `SkillDisplayDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.edit_snippet_category -->
#### `ccb.content.edit_snippet_category(id)` {#ccbplatformcontent-edit_snippet_category}

打开已有的「文本片段分类」进行局部修改。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `SnippetCategoryDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.edit_species -->
#### `ccb.content.edit_species(id)` {#ccbplatformcontent-edit_species}

打开已有的「物种」进行局部修改。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `SpeciesDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.edit_speech_pool -->
#### `ccb.content.edit_speech_pool(id)` {#ccbplatformcontent-edit_speech_pool}

打开已有的「speech pool」进行局部修改。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `SpeechPoolDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.edit_speed_description -->
#### `ccb.content.edit_speed_description(id)` {#ccbplatformcontent-edit_speed_description}

打开已有的「速度说明」进行局部修改。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `SpeedDescriptionDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.edit_spell -->
#### `ccb.content.edit_spell(id)` {#ccbplatformcontent-edit_spell}

打开已有的「法术」进行局部修改。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `any`：字段。

<!-- ccb-lua-function:CcbPlatformContent.edit_start_location -->
#### `ccb.content.edit_start_location(id)` {#ccbplatformcontent-edit_start_location}

打开已有的「开始位置」进行局部修改。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `StartLocationDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.edit_sub_body_part -->
#### `ccb.content.edit_sub_body_part(id)` {#ccbplatformcontent-edit_sub_body_part}

打开已有的「子身体部件」进行局部修改。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `SubBodyPartDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.edit_technique -->
#### `ccb.content.edit_technique(id)` {#ccbplatformcontent-edit_technique}

打开已有的「招式」进行局部修改。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `TechniqueDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.edit_terrain_transform -->
#### `ccb.content.edit_terrain_transform(id)` {#ccbplatformcontent-edit_terrain_transform}

打开已有的「地形变形」进行局部修改。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `any`：字段。

<!-- ccb-lua-function:CcbPlatformContent.edit_tool_quality -->
#### `ccb.content.edit_tool_quality(id)` {#ccbplatformcontent-edit_tool_quality}

打开已有的「工具工具品质」进行局部修改。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `ToolQualityDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.edit_vehicle_group -->
#### `ccb.content.edit_vehicle_group(id)` {#ccbplatformcontent-edit_vehicle_group}

打开已有的「载具分组」进行局部修改。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `VehicleGroupDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.edit_vehicle_part_category -->
#### `ccb.content.edit_vehicle_part_category(id)` {#ccbplatformcontent-edit_vehicle_part_category}

打开已有的「载具部件分类」进行局部修改。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `VehiclePartCategoryDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.edit_vehicle_part_location -->
#### `ccb.content.edit_vehicle_part_location(id)` {#ccbplatformcontent-edit_vehicle_part_location}

打开已有的「载具部件位置」进行局部修改。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `VehiclePartLocationDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.edit_vehicle_placement -->
#### `ccb.content.edit_vehicle_placement(id)` {#ccbplatformcontent-edit_vehicle_placement}

打开已有的「载具 placement」进行局部修改。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `any`：字段。

<!-- ccb-lua-function:CcbPlatformContent.edit_vehicle_spawn -->
#### `ccb.content.edit_vehicle_spawn(id)` {#ccbplatformcontent-edit_vehicle_spawn}

打开已有的「载具生成」进行局部修改。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `any`：字段。

<!-- ccb-lua-function:CcbPlatformContent.edit_vitamin -->
#### `ccb.content.edit_vitamin(id)` {#ccbplatformcontent-edit_vitamin}

打开已有的「维生素」进行局部修改。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `VitaminDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.edit_weakpoint_set -->
#### `ccb.content.edit_weakpoint_set(id)` {#ccbplatformcontent-edit_weakpoint_set}

打开已有的「weakpoint 设置」进行局部修改。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `WeakpointSetDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.edit_weapon_category -->
#### `ccb.content.edit_weapon_category(id)` {#ccbplatformcontent-edit_weapon_category}

打开已有的「武器分类」进行局部修改。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `WeaponCategoryDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.edit_weather_type -->
#### `ccb.content.edit_weather_type(id)` {#ccbplatformcontent-edit_weather_type}

打开已有的「天气类型」进行局部修改。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `WeatherTypeDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.edit_widget -->
#### `ccb.content.edit_widget(id)` {#ccbplatformcontent-edit_widget}

打开已有的「界面组件」进行局部修改。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `any`：字段。

<!-- ccb-lua-function:CcbPlatformContent.edit_wound -->
#### `ccb.content.edit_wound(id)` {#ccbplatformcontent-edit_wound}

打开已有的「伤口」进行局部修改。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `WoundDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.edit_wound_fix -->
#### `ccb.content.edit_wound_fix(id)` {#ccbplatformcontent-edit_wound_fix}

打开已有的「伤口 fix」进行局部修改。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `WoundFixDefinition`：字段。

<!-- ccb-lua-function:CcbPlatformContent.edit_zone_type -->
#### `ccb.content.edit_zone_type(id)` {#ccbplatformcontent-edit_zone_type}

打开已有的「区域类型」进行局部修改。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `ZoneTypeDefinition`：字段。

#### `upsert_*` 有则改、无则加 (10)

<!-- ccb-lua-function:CcbPlatformContent.upsert_ammunition_type -->
#### `ccb.content.upsert_ammunition_type(definition)` {#ccbplatformcontent-upsert_ammunition_type}

更新或新建「弹药类型」（有则改、无则加）。

- **参数**
    - `definition`（`AmmunitionTypeDefinition`，**必填**）：字段：「定义」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbPlatformContent.upsert_construction_group -->
#### `ccb.content.upsert_construction_group(definition)` {#ccbplatformcontent-upsert_construction_group}

新增建造分组；如果同名分组已存在则直接更新它，避免多 Mod 冲突。

- **参数**
    - `definition`（`ConstructionGroupDefinition`，**必填**）：由 `ccb.content.ConstructionGroup` 创建的分组对象。
- **返回值**
    - 无返回值。

<!-- ccb-lua-function:CcbPlatformContent.upsert_effect_type -->
#### `ccb.content.upsert_effect_type(definition)` {#ccbplatformcontent-upsert_effect_type}

更新或新建「状态效果类型」（有则改、无则加）。

- **参数**
    - `definition`（`EffectTypeDefinition`，**必填**）：字段：「定义」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbPlatformContent.upsert_emission -->
#### `ccb.content.upsert_emission(definition)` {#ccbplatformcontent-upsert_emission}

更新或新建「释放物」（有则改、无则加）。

- **参数**
    - `definition`（`EmissionDefinition`，**必填**）：字段：「定义」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbPlatformContent.upsert_enchantment -->
#### `ccb.content.upsert_enchantment(definition)` {#ccbplatformcontent-upsert_enchantment}

更新或新建「附魔」（有则改、无则加）。

- **参数**
    - `definition`（`EnchantmentDefinition`，**必填**）：字段：「定义」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbPlatformContent.upsert_item -->
#### `ccb.content.upsert_item(definition)` {#ccbplatformcontent-upsert_item}

更新或新建「物品」（有则改、无则加）。

- **参数**
    - `definition`（`ItemDefinition`，**必填**）：字段：「定义」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbPlatformContent.upsert_item_group -->
#### `ccb.content.upsert_item_group(definition)` {#ccbplatformcontent-upsert_item_group}

更新或新建「物品分组」（有则改、无则加）。

- **参数**
    - `definition`（`ItemGroupDefinition`，**必填**）：字段：「定义」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbPlatformContent.upsert_json_flag -->
#### `ccb.content.upsert_json_flag(definition)` {#ccbplatformcontent-upsert_json_flag}

更新或新建「json 标记」（有则改、无则加）。

- **参数**
    - `definition`（`JsonFlagDefinition`，**必填**）：字段：「定义」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbPlatformContent.upsert_spell -->
#### `ccb.content.upsert_spell(definition)` {#ccbplatformcontent-upsert_spell}

更新或新建「法术」（有则改、无则加）。

- **参数**
    - `definition`（`SpellDefinition`，**必填**）：字段：「定义」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbPlatformContent.upsert_uncraft -->
#### `ccb.content.upsert_uncraft(definition)` {#ccbplatformcontent-upsert_uncraft}

新增或覆盖一条拆解配方（适合多个 Mod 协作调整同一件物品的拆解产物）。

- **参数**
    - `definition`（`RecipeDefinition`，**必填**）：将 `uncraft = true` 设为真的 `RecipeDefinition` 对象。
- **返回值**
    - 无返回值。

#### 文字翻译与辅助函数 (22)

<!-- ccb-lua-function:CcbPlatformContent.add -->
#### `ccb.content.add(definition)` {#ccbplatformcontent-add}

把构建器对象（如物品、配方、怪物、建造）提交进当前 Mod 的加载事务；若有任何校验失败会整批回滚。

- **参数**
    - `definition`（`PlatformContentDefinition`，**必填**）：由 `Item`、`Recipe`、`Monster` 等构造出来的构建器对象。
- **返回值**
    - 无返回值（出错时直接抛出清晰错误）。

<!-- ccb-lua-function:CcbPlatformContent.add_nested_mapgen -->
#### `ccb.content.add_nested_mapgen(options)` {#ccbplatformcontent-add_nested_mapgen}

添加「nested 地图生成」。

- **参数**
    - `options`（`NestedMapgenOptions`，**必填**）：字段：「选项」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbPlatformContent.add_update_mapgen -->
#### `ccb.content.add_update_mapgen(options)` {#ccbplatformcontent-add_update_mapgen}

添加「更新地图生成」。

- **参数**
    - `options`（`UpdateMapgenOptions`，**必填**）：字段：「选项」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbPlatformContent.append_speech_pool -->
#### `ccb.content.append_speech_pool(definition)` {#ccbplatformcontent-append_speech_pool}

执行「追加 speech pool」操作。

- **参数**
    - `definition`（`SpeechPoolDefinition`，**必填**）：字段：「定义」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbPlatformContent.bind_monster_death -->
#### `ccb.content.bind_monster_death(monster_id, handler_id)` {#ccbplatformcontent-bind_monster_death}

执行「bind 怪物死亡」操作。

- **参数**
    - `monster_id`（`string`，**必填**）：文本或 ID：「怪物 ID」。
    - `handler_id`（`string`，**必填**）：文本或 ID：「回调 ID」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbPlatformContent.edit -->
#### `ccb.content.edit(definition)` {#ccbplatformcontent-edit}

执行「修改」操作。

- **参数**
    - `definition`（`PlatformContentDefinition`，**必填**）：字段：「定义」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbPlatformContent.extend_item_group -->
#### `ccb.content.extend_item_group(definition)` {#ccbplatformcontent-extend_item_group}

扩展「物品分组」。

- **参数**
    - `definition`（`ItemGroupDefinition`，**必填**）：字段：「定义」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbPlatformContent.extend_monster_group -->
#### `ccb.content.extend_monster_group(definition)` {#ccbplatformcontent-extend_monster_group}

扩展「怪物分组」。

- **参数**
    - `definition`（`MonsterGroupDefinition`，**必填**）：字段：「定义」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbPlatformContent.extend_overmap_special_flags -->
#### `ccb.content.extend_overmap_special_flags(id, flags)` {#ccbplatformcontent-extend_overmap_special_flags}

扩展「大地图特殊标记」。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
    - `flags`（`string[]`，**必填**）：列表数组：「标记」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbPlatformContent.extend_sidebar -->
#### `ccb.content.extend_sidebar(id, children)` {#ccbplatformcontent-extend_sidebar}

扩展「sidebar」。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
    - `children`（`string[]`，**必填**）：列表数组：「children」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbPlatformContent.gendered_line -->
#### `ccb.content.gendered_line(text, participants)` {#ccbplatformcontent-gendered_line}

执行「性别化连线」操作。

- **参数**
    - `text`（`string`，**必填**）：文本或 ID：「文本」。
    - `participants`（`StaticDialogueParticipant[]`，**必填**）：列表数组：「参与者」。
- **返回值**
    - `StaticDialogueGenderedLine`：字段。

<!-- ccb-lua-function:CcbPlatformContent.is_mod_active -->
#### `ccb.content.is_mod_active(mod_id)` {#ccbplatformcontent-is_mod_active}

检查是否满足「Mod 启用」。

- **参数**
    - `mod_id`（`string`，**必填**）：文本或 ID：「Mod ID」。
- **返回值**
    - `boolean`：布尔开关。

<!-- ccb-lua-function:CcbPlatformContent.merge_requirement -->
#### `ccb.content.merge_requirement(definition, alternatives)` {#ccbplatformcontent-merge_requirement}

执行「合并材料需求」操作。

- **参数**
    - `definition`（`RequirementDefinition`，**必填**）：字段：「定义」。
    - `alternatives`（`RequirementDefinition`，可选）：字段：「alternatives」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbPlatformContent.patch_overmap_terrain -->
#### `ccb.content.patch_overmap_terrain(options)` {#ccbplatformcontent-patch_overmap_terrain}

执行「补丁大地图地形」操作。

- **参数**
    - `options`（`OvermapTerrainPatchOptions`，**必填**）：字段：「选项」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbPlatformContent.patch_profession -->
#### `ccb.content.patch_profession(id, options)` {#ccbplatformcontent-patch_profession}

执行「补丁职业」操作。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
    - `options`（`ProfessionPatchOptions`，**必填**）：字段：「选项」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbPlatformContent.plural_text -->
#### `ccb.content.plural_text(singular, plural, context)` {#ccbplatformcontent-plural_text}

创建带单复数形式的翻译文本（注意：部分 `description` 字段不接受复数文本）。

- **参数**
    - `singular`（`string`，**必填**）：单数形式文本。
    - `plural`（`string`，**必填**）：复数形式文本。
    - `context`（`string`，可选）：可选的翻译语境说明。
- **返回值**
    - 返回支持单复数的 `LocalizedText` 对象。
- **常见用法**（创建带单复数的翻译文本）

  ```lua
  local ccb = require("ccb")
  local name = ccb.content.plural_text("water filter", "water filters")
  ```

<!-- ccb-lua-function:CcbPlatformContent.replace -->
#### `ccb.content.replace(definition)` {#ccbplatformcontent-replace}

执行「替换」操作。

- **参数**
    - `definition`（`PlatformContentDefinition`，**必填**）：字段：「定义」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbPlatformContent.retire_recipe -->
#### `ccb.content.retire_recipe(id, result)` {#ccbplatformcontent-retire_recipe}

执行「retire 配方」操作。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
    - `result`（`string`，**必填**）：文本或 ID：「结果」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbPlatformContent.set_martial_art_handler -->
#### `ccb.content.set_martial_art_handler(id, phase, handler_id)` {#ccbplatformcontent-set_martial_art_handler}

设置「武术 art 回调」。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
    - `phase`（`CcbMartialArtPhase`，**必填**）：字段：「阶段」。
    - `handler_id`（`string`，**必填**）：文本或 ID：「回调 ID」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbPlatformContent.text -->
#### `ccb.content.text(text, context)` {#ccbplatformcontent-text}

把一段普通字符串包装成支持多语言翻译的文本对象（`LocalizedText`）。

- **参数**
    - `text`（`string`，**必填**）：默认语言（通常是英文）源文本。
    - `context`（`string`，可选）：可选的翻译语境说明，用来区分同词不同义。
- **返回值**
    - 返回不可变的 `LocalizedText` 对象。
- **常见用法**（创建可翻译的单数文本）

  ```lua
  local ccb = require("ccb")
  local label = ccb.content.text("Cleanwater Charm", "item name")
  ```

<!-- ccb-lua-function:CcbPlatformContent.text_without_extraction -->
#### `ccb.content.text_without_extraction(singular, plural, context)` {#ccbplatformcontent-text_without_extraction}

执行「文本 without extraction」操作。

- **参数**
    - `singular`（`string`，**必填**）：文本或 ID：「singular」。
    - `plural`（`string`，可选）：文本或 ID：「plural」。
    - `context`（`string`，可选）：文本或 ID：「上下文」。
- **返回值**
    - `LocalizedText`：可翻译文本。

<!-- ccb-lua-function:CcbPlatformContent.upsert -->
#### `ccb.content.upsert(definition)` {#ccbplatformcontent-upsert}

执行「更新或新建」操作。

- **参数**
    - `definition`（`PlatformContentDefinition`，**必填**）：字段：「定义」。
- **返回值**
    - 无返回值（仅执行操作）

### ScriptMapgenContext

<!-- ccb-lua-class:ScriptMapgenContext -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:13528</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13528)

过程式地图生成回调函数收到的画板上下文，可铺地形、摆家具、刷物品和怪物、放置 NPC 与区域。

**函数与方法 (58):**

<!-- ccb-lua-function:ScriptMapgenContext.above -->
#### `ScriptMapgenContext:above()` {#scriptmapgencontext-above}

执行「above」操作。

- **参数**
    - 无需传参
- **返回值**
    - `GameId`：强类型游戏 ID。

<!-- ccb-lua-function:ScriptMapgenContext.add_computer_chat_topic -->
#### `ScriptMapgenContext:add_computer_chat_topic(x, y, topic_id)` {#scriptmapgencontext-add_computer_chat_topic}

添加「电脑 chat 对话主题」。

- **参数**
    - `x`（`integer`，**必填**）：数值配置：「x」。
    - `y`（`integer`，**必填**）：数值配置：「y」。
    - `topic_id`（`string`，**必填**）：文本或 ID：「对话主题 ID」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:ScriptMapgenContext.add_computer_failure -->
#### `ScriptMapgenContext:add_computer_failure(x, y, failure)` {#scriptmapgencontext-add_computer_failure}

添加「电脑 failure」。

- **参数**
    - `x`（`integer`，**必填**）：数值配置：「x」。
    - `y`（`integer`，**必填**）：数值配置：「y」。
    - `failure`（`string`，**必填**）：文本或 ID：「failure」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:ScriptMapgenContext.add_computer_option -->
#### `ScriptMapgenContext:add_computer_option(x, y, name, action, security)` {#scriptmapgencontext-add_computer_option}

添加「电脑选项」。

- **参数**
    - `x`（`integer`，**必填**）：数值配置：「x」。
    - `y`（`integer`，**必填**）：数值配置：「y」。
    - `name`（`string`，**必填**）：文本或 ID：「名称」。
    - `action`（`string`，**必填**）：文本或 ID：「动作」。
    - `security`（`integer`，**必填**）：数值配置：「security」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:ScriptMapgenContext.add_field -->
#### `ScriptMapgenContext:add_field(x, y, field_id, intensity, age_turns)` {#scriptmapgencontext-add_field}

添加「场」。

- **参数**
    - `x`（`integer`，**必填**）：数值配置：「x」。
    - `y`（`integer`，**必填**）：数值配置：「y」。
    - `field_id`（`string`，**必填**）：文本或 ID：「场 ID」。
    - `intensity`（`integer`，**必填**）：数值配置：「强度」。
    - `age_turns`（`integer`，**必填**）：数值配置：「年龄回合数」。
- **返回值**
    - `boolean`：布尔开关。

<!-- ccb-lua-function:ScriptMapgenContext.below -->
#### `ScriptMapgenContext:below()` {#scriptmapgencontext-below}

执行「below」操作。

- **参数**
    - 无需传参
- **返回值**
    - `GameId`：强类型游戏 ID。

<!-- ccb-lua-function:ScriptMapgenContext.east -->
#### `ScriptMapgenContext:east()` {#scriptmapgencontext-east}

执行「east」操作。

- **参数**
    - 无需传参
- **返回值**
    - `GameId`：强类型游戏 ID。

<!-- ccb-lua-function:ScriptMapgenContext.fill_groundcover -->
#### `ScriptMapgenContext:fill_groundcover()` {#scriptmapgencontext-fill_groundcover}

执行「fill groundcover」操作。

- **参数**
    - 无需传参
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:ScriptMapgenContext.furniture_at -->
#### `ScriptMapgenContext:furniture_at(x, y)` {#scriptmapgencontext-furniture_at}

执行「家具 at」操作。

- **参数**
    - `x`（`integer`，**必填**）：数值配置：「x」。
    - `y`（`integer`，**必填**）：数值配置：「y」。
- **返回值**
    - `GameId|nil`：选项取值。

<!-- ccb-lua-function:ScriptMapgenContext.get_direction -->
#### `ScriptMapgenContext:get_direction(index)` {#scriptmapgencontext-get_direction}

读取「方向」。

- **参数**
    - `index`（`integer`，**必填**）：数值配置：「索引」。
- **返回值**
    - `integer`：数值配置。

<!-- ccb-lua-function:ScriptMapgenContext.get_nesw -->
#### `ScriptMapgenContext:get_nesw(index)` {#scriptmapgencontext-get_nesw}

读取「nesw」。

- **参数**
    - `index`（`integer`，**必填**）：数值配置：「索引」。
- **返回值**
    - `GameId`：强类型游戏 ID。

<!-- ccb-lua-function:ScriptMapgenContext.get_rot_suffix -->
#### `ScriptMapgenContext:get_rot_suffix()` {#scriptmapgencontext-get_rot_suffix}

读取「rot suffix」。

- **参数**
    - 无需传参
- **返回值**
    - `string`：文本或 ID。

<!-- ccb-lua-function:ScriptMapgenContext.get_rotation -->
#### `ScriptMapgenContext:get_rotation()` {#scriptmapgencontext-get_rotation}

读取「rotation」。

- **参数**
    - 无需传参
- **返回值**
    - `integer`：数值配置。

<!-- ccb-lua-function:ScriptMapgenContext.id -->
#### `ScriptMapgenContext:id()` {#scriptmapgencontext-id}

执行「ID」操作。

- **参数**
    - 无需传参
- **返回值**
    - `GameId`：强类型游戏 ID。

<!-- ccb-lua-function:ScriptMapgenContext.make_rubble -->
#### `ScriptMapgenContext:make_rubble(x, y, furniture_id, items, floor_terrain_id, overwrite)` {#scriptmapgencontext-make_rubble}

执行「make rubble」操作。

- **参数**
    - `x`（`integer`，**必填**）：数值配置：「x」。
    - `y`（`integer`，**必填**）：数值配置：「y」。
    - `furniture_id`（`string`，**必填**）：文本或 ID：「家具 ID」。
    - `items`（`boolean`，**必填**）：布尔开关：「物品」。
    - `floor_terrain_id`（`string`，**必填**）：文本或 ID：「floor 地形 ID」。
    - `overwrite`（`boolean`，**必填**）：布尔开关：「overwrite」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:ScriptMapgenContext.neast -->
#### `ScriptMapgenContext:neast()` {#scriptmapgencontext-neast}

执行「neast」操作。

- **参数**
    - 无需传参
- **返回值**
    - `GameId`：强类型游戏 ID。

<!-- ccb-lua-function:ScriptMapgenContext.north -->
#### `ScriptMapgenContext:north()` {#scriptmapgencontext-north}

执行「north」操作。

- **参数**
    - 无需传参
- **返回值**
    - `GameId`：强类型游戏 ID。

<!-- ccb-lua-function:ScriptMapgenContext.nwest -->
#### `ScriptMapgenContext:nwest()` {#scriptmapgencontext-nwest}

执行「nwest」操作。

- **参数**
    - 无需传参
- **返回值**
    - `GameId`：强类型游戏 ID。

<!-- ccb-lua-function:ScriptMapgenContext.operations_remaining -->
#### `ScriptMapgenContext:operations_remaining()` {#scriptmapgencontext-operations_remaining}

执行「operations 剩余」操作。

- **参数**
    - 无需传参
- **返回值**
    - `integer`：数值配置。

<!-- ccb-lua-function:ScriptMapgenContext.operations_used -->
#### `ScriptMapgenContext:operations_used()` {#scriptmapgencontext-operations_used}

执行「operations 已使用」操作。

- **参数**
    - 无需传参
- **返回值**
    - `integer`：数值配置。

<!-- ccb-lua-function:ScriptMapgenContext.place_computer -->
#### `ScriptMapgenContext:place_computer(x, y, name, security, access_denied, mission_target)` {#scriptmapgencontext-place_computer}

执行「地点电脑」操作。

- **参数**
    - `x`（`integer`，**必填**）：数值配置：「x」。
    - `y`（`integer`，**必填**）：数值配置：「y」。
    - `name`（`string`，**必填**）：文本或 ID：「名称」。
    - `security`（`integer`，**必填**）：数值配置：「security」。
    - `access_denied`（`string`，**必填**）：文本或 ID：「访问 denied」。
    - `mission_target`（`boolean`，**必填**）：布尔开关：「任务目标」。
- **返回值**
    - `boolean`：布尔开关。

<!-- ccb-lua-function:ScriptMapgenContext.place_corpse -->
#### `ScriptMapgenContext:place_corpse(x, y, monster_id, age_days)` {#scriptmapgencontext-place_corpse}

执行「地点 corpse」操作。

- **参数**
    - `x`（`integer`，**必填**）：数值配置：「x」。
    - `y`（`integer`，**必填**）：数值配置：「y」。
    - `monster_id`（`string`，**必填**）：文本或 ID：「怪物 ID」。
    - `age_days`（`integer`，**必填**）：数值配置：「年龄 days」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:ScriptMapgenContext.place_corpse_from_group -->
#### `ScriptMapgenContext:place_corpse_from_group(x, y, group_id, age_days)` {#scriptmapgencontext-place_corpse_from_group}

执行「地点 corpse 起始分组」操作。

- **参数**
    - `x`（`integer`，**必填**）：数值配置：「x」。
    - `y`（`integer`，**必填**）：数值配置：「y」。
    - `group_id`（`string`，**必填**）：文本或 ID：「分组 ID」。
    - `age_days`（`integer`，**必填**）：数值配置：「年龄 days」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:ScriptMapgenContext.place_gas_pump -->
#### `ScriptMapgenContext:place_gas_pump(x, y, charges, fuel_id)` {#scriptmapgencontext-place_gas_pump}

执行「地点 gas pump」操作。

- **参数**
    - `x`（`integer`，**必填**）：数值配置：「x」。
    - `y`（`integer`，**必填**）：数值配置：「y」。
    - `charges`（`integer`，**必填**）：数值配置：「充能次数」。
    - `fuel_id`（`string`，**必填**）：文本或 ID：「燃料 ID」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:ScriptMapgenContext.place_item -->
#### `ScriptMapgenContext:place_item(x, y, item_id, quantity, charges, faction_id)` {#scriptmapgencontext-place_item}

执行「地点物品」操作。

- **参数**
    - `x`（`integer`，**必填**）：数值配置：「x」。
    - `y`（`integer`，**必填**）：数值配置：「y」。
    - `item_id`（`string`，**必填**）：文本或 ID：「物品 ID」。
    - `quantity`（`integer`，**必填**）：数值配置：「数量」。
    - `charges`（`integer`，**必填**）：数值配置：「充能次数」。
    - `faction_id`（`string`，**必填**）：文本或 ID：「派系 ID」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:ScriptMapgenContext.place_item_group -->
#### `ScriptMapgenContext:place_item_group(x1, y1, x2, y2, group_id, chance, faction_id)` {#scriptmapgencontext-place_item_group}

执行「地点物品分组」操作。

- **参数**
    - `x1`（`integer`，**必填**）：数值配置：「x1」。
    - `y1`（`integer`，**必填**）：数值配置：「y1」。
    - `x2`（`integer`，**必填**）：数值配置：「x2」。
    - `y2`（`integer`，**必填**）：数值配置：「y2」。
    - `group_id`（`string`，**必填**）：文本或 ID：「分组 ID」。
    - `chance`（`integer`，**必填**）：数值配置：「概率」。
    - `faction_id`（`string`，**必填**）：文本或 ID：「派系 ID」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:ScriptMapgenContext.place_liquid -->
#### `ScriptMapgenContext:place_liquid(x, y, item_id, charges)` {#scriptmapgencontext-place_liquid}

执行「地点 liquid」操作。

- **参数**
    - `x`（`integer`，**必填**）：数值配置：「x」。
    - `y`（`integer`，**必填**）：数值配置：「y」。
    - `item_id`（`string`，**必填**）：文本或 ID：「物品 ID」。
    - `charges`（`integer`，**必填**）：数值配置：「充能次数」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:ScriptMapgenContext.place_monster -->
#### `ScriptMapgenContext:place_monster(x, y, monster_id, count, friendly, name, mission_target)` {#scriptmapgencontext-place_monster}

执行「地点怪物」操作。

- **参数**
    - `x`（`integer`，**必填**）：数值配置：「x」。
    - `y`（`integer`，**必填**）：数值配置：「y」。
    - `monster_id`（`string`，**必填**）：文本或 ID：「怪物 ID」。
    - `count`（`integer`，**必填**）：数值配置：「数量」。
    - `friendly`（`boolean`，**必填**）：布尔开关：「友好」。
    - `name`（`string`，**必填**）：文本或 ID：「名称」。
    - `mission_target`（`boolean`，**必填**）：布尔开关：「任务目标」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:ScriptMapgenContext.place_monster_group -->
#### `ScriptMapgenContext:place_monster_group(x1, y1, x2, y2, group_id, chance, density, individual, friendly, name, mission_target)` {#scriptmapgencontext-place_monster_group}

执行「地点怪物分组」操作。

- **参数**
    - `x1`（`integer`，**必填**）：数值配置：「x1」。
    - `y1`（`integer`，**必填**）：数值配置：「y1」。
    - `x2`（`integer`，**必填**）：数值配置：「x2」。
    - `y2`（`integer`，**必填**）：数值配置：「y2」。
    - `group_id`（`string`，**必填**）：文本或 ID：「分组 ID」。
    - `chance`（`integer`，**必填**）：数值配置：「概率」。
    - `density`（`number`，**必填**）：数值配置：「density」。
    - `individual`（`boolean`，**必填**）：布尔开关：「individual」。
    - `friendly`（`boolean`，**必填**）：布尔开关：「友好」。
    - `name`（`string`，**必填**）：文本或 ID：「名称」。
    - `mission_target`（`boolean`，**必填**）：布尔开关：「任务目标」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:ScriptMapgenContext.place_sealed_item -->
#### `ScriptMapgenContext:place_sealed_item(x, y, furniture_id, item_id, quantity, charges, item_group_name, item_group_chance, faction_id)` {#scriptmapgencontext-place_sealed_item}

执行「地点密封物品」操作。

- **参数**
    - `x`（`integer`，**必填**）：数值配置：「x」。
    - `y`（`integer`，**必填**）：数值配置：「y」。
    - `furniture_id`（`string`，**必填**）：文本或 ID：「家具 ID」。
    - `item_id`（`string`，**必填**）：文本或 ID：「物品 ID」。
    - `quantity`（`integer`，**必填**）：数值配置：「数量」。
    - `charges`（`integer`，**必填**）：数值配置：「充能次数」。
    - `item_group_name`（`string`，**必填**）：文本或 ID：「物品分组名称」。
    - `item_group_chance`（`integer`，**必填**）：数值配置：「物品分组概率」。
    - `faction_id`（`string`，**必填**）：文本或 ID：「派系 ID」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:ScriptMapgenContext.place_sign -->
#### `ScriptMapgenContext:place_sign(x, y, text, furniture_id)` {#scriptmapgencontext-place_sign}

执行「地点 sign」操作。

- **参数**
    - `x`（`integer`，**必填**）：数值配置：「x」。
    - `y`（`integer`，**必填**）：数值配置：「y」。
    - `text`（`string`，**必填**）：文本或 ID：「文本」。
    - `furniture_id`（`string`，**必填**）：文本或 ID：「家具 ID」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:ScriptMapgenContext.place_toilet -->
#### `ScriptMapgenContext:place_toilet(x, y, charges)` {#scriptmapgencontext-place_toilet}

执行「地点 toilet」操作。

- **参数**
    - `x`（`integer`，**必填**）：数值配置：「x」。
    - `y`（`integer`，**必填**）：数值配置：「y」。
    - `charges`（`integer`，**必填**）：数值配置：「充能次数」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:ScriptMapgenContext.place_vending_machine -->
#### `ScriptMapgenContext:place_vending_machine(x, y, item_group_id, reinforced, lootable, powered, networked)` {#scriptmapgencontext-place_vending_machine}

执行「地点 vending machine」操作。

- **参数**
    - `x`（`integer`，**必填**）：数值配置：「x」。
    - `y`（`integer`，**必填**）：数值配置：「y」。
    - `item_group_id`（`string`，**必填**）：文本或 ID：「物品分组 ID」。
    - `reinforced`（`boolean`，**必填**）：布尔开关：「reinforced」。
    - `lootable`（`boolean`，**必填**）：布尔开关：「lootable」。
    - `powered`（`boolean`，**必填**）：布尔开关：「powered」。
    - `networked`（`boolean`，**必填**）：布尔开关：「networked」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:ScriptMapgenContext.queue_npc -->
#### `ScriptMapgenContext:queue_npc(x, y, template_id, unique_id)` {#scriptmapgencontext-queue_npc}

执行「queue NPC」操作。

- **参数**
    - `x`（`integer`，**必填**）：数值配置：「x」。
    - `y`（`integer`，**必填**）：数值配置：「y」。
    - `template_id`（`string`，**必填**）：文本或 ID：「template ID」。
    - `unique_id`（`string`，**必填**）：文本或 ID：「unique ID」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:ScriptMapgenContext.queue_point -->
#### `ScriptMapgenContext:queue_point(name, x, y)` {#scriptmapgencontext-queue_point}

执行「queue 点」操作。

- **参数**
    - `name`（`string`，**必填**）：文本或 ID：「名称」。
    - `x`（`integer`，**必填**）：数值配置：「x」。
    - `y`（`integer`，**必填**）：数值配置：「y」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:ScriptMapgenContext.queue_zone -->
#### `ScriptMapgenContext:queue_zone(x1, y1, x2, y2, zone_type, faction, name, filter)` {#scriptmapgencontext-queue_zone}

执行「queue 区域」操作。

- **参数**
    - `x1`（`integer`，**必填**）：数值配置：「x1」。
    - `y1`（`integer`，**必填**）：数值配置：「y1」。
    - `x2`（`integer`，**必填**）：数值配置：「x2」。
    - `y2`（`integer`，**必填**）：数值配置：「y2」。
    - `zone_type`（`string`，**必填**）：文本或 ID：「区域类型」。
    - `faction`（`string`，**必填**）：文本或 ID：「派系」。
    - `name`（`string`，**必填**）：文本或 ID：「名称」。
    - `filter`（`string`，**必填**）：文本或 ID：「筛选」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:ScriptMapgenContext.random_chance -->
#### `ScriptMapgenContext:random_chance(numerator, denominator)` {#scriptmapgencontext-random_chance}

执行「随机概率」操作。

- **参数**
    - `numerator`（`integer`，**必填**）：数值配置：「numerator」。
    - `denominator`（`integer`，**必填**）：数值配置：「denominator」。
- **返回值**
    - `boolean`：布尔开关。

<!-- ccb-lua-function:ScriptMapgenContext.random_int -->
#### `ScriptMapgenContext:random_int(minimum, maximum)` {#scriptmapgencontext-random_int}

执行「随机 int」操作。

- **参数**
    - `minimum`（`integer`，**必填**）：数值配置：「最小」。
    - `maximum`（`integer`，**必填**）：数值配置：「最大」。
- **返回值**
    - `integer`：数值配置。

<!-- ccb-lua-function:ScriptMapgenContext.remove_field -->
#### `ScriptMapgenContext:remove_field(x, y, field_id)` {#scriptmapgencontext-remove_field}

移除或清除「场」。

- **参数**
    - `x`（`integer`，**必填**）：数值配置：「x」。
    - `y`（`integer`，**必填**）：数值配置：「y」。
    - `field_id`（`string`，**必填**）：文本或 ID：「场 ID」。
- **返回值**
    - `boolean`：布尔开关。

<!-- ccb-lua-function:ScriptMapgenContext.reset -->
#### `ScriptMapgenContext:reset(terrain_id)` {#scriptmapgencontext-reset}

执行「重置」操作。

- **参数**
    - `terrain_id`（`string`，**必填**）：文本或 ID：「地形 ID」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:ScriptMapgenContext.seast -->
#### `ScriptMapgenContext:seast()` {#scriptmapgencontext-seast}

执行「seast」操作。

- **参数**
    - 无需传参
- **返回值**
    - `GameId`：强类型游戏 ID。

<!-- ccb-lua-function:ScriptMapgenContext.set_computer_access_handler -->
#### `ScriptMapgenContext:set_computer_access_handler(x, y, handler_id)` {#scriptmapgencontext-set_computer_access_handler}

设置「电脑访问回调」。

- **参数**
    - `x`（`integer`，**必填**）：数值配置：「x」。
    - `y`（`integer`，**必填**）：数值配置：「y」。
    - `handler_id`（`string`，**必填**）：文本或 ID：「回调 ID」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:ScriptMapgenContext.set_dir -->
#### `ScriptMapgenContext:set_dir(index, value)` {#scriptmapgencontext-set_dir}

设置「方向」。

- **参数**
    - `index`（`integer`，**必填**）：数值配置：「索引」。
    - `value`（`integer`，**必填**）：数值配置：「值」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:ScriptMapgenContext.set_furniture -->
#### `ScriptMapgenContext:set_furniture(x, y, id)` {#scriptmapgencontext-set_furniture}

设置「家具」。

- **参数**
    - `x`（`integer`，**必填**）：数值配置：「x」。
    - `y`（`integer`，**必填**）：数值配置：「y」。
    - `id`（`GameId|nil`，**必填**）：选项取值：「ID」。
- **返回值**
    - `boolean`：布尔开关。

<!-- ccb-lua-function:ScriptMapgenContext.set_furniture_id -->
#### `ScriptMapgenContext:set_furniture_id(x, y, id)` {#scriptmapgencontext-set_furniture_id}

设置「家具 ID」。

- **参数**
    - `x`（`integer`，**必填**）：数值配置：「x」。
    - `y`（`integer`，**必填**）：数值配置：「y」。
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `boolean`：布尔开关。

<!-- ccb-lua-function:ScriptMapgenContext.set_graffiti -->
#### `ScriptMapgenContext:set_graffiti(x, y, text)` {#scriptmapgencontext-set_graffiti}

设置「graffiti」。

- **参数**
    - `x`（`integer`，**必填**）：数值配置：「x」。
    - `y`（`integer`，**必填**）：数值配置：「y」。
    - `text`（`string`，**必填**）：文本或 ID：「文本」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:ScriptMapgenContext.set_item_faction -->
#### `ScriptMapgenContext:set_item_faction(x1, y1, x2, y2, faction)` {#scriptmapgencontext-set_item_faction}

设置「物品派系」。

- **参数**
    - `x1`（`integer`，**必填**）：数值配置：「x1」。
    - `y1`（`integer`，**必填**）：数值配置：「y1」。
    - `x2`（`integer`，**必填**）：数值配置：「x2」。
    - `y2`（`integer`，**必填**）：数值配置：「y2」。
    - `faction`（`string`，**必填**）：文本或 ID：「派系」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:ScriptMapgenContext.set_terrain -->
#### `ScriptMapgenContext:set_terrain(x, y, id)` {#scriptmapgencontext-set_terrain}

设置「地形」。

- **参数**
    - `x`（`integer`，**必填**）：数值配置：「x」。
    - `y`（`integer`，**必填**）：数值配置：「y」。
    - `id`（`GameId`，**必填**）：强类型游戏 ID：「ID」。
- **返回值**
    - `boolean`：布尔开关。

<!-- ccb-lua-function:ScriptMapgenContext.set_terrain_id -->
#### `ScriptMapgenContext:set_terrain_id(x, y, id)` {#scriptmapgencontext-set_terrain_id}

设置「地形 ID」。

- **参数**
    - `x`（`integer`，**必填**）：数值配置：「x」。
    - `y`（`integer`，**必填**）：数值配置：「y」。
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `boolean`：布尔开关。

<!-- ccb-lua-function:ScriptMapgenContext.set_trap -->
#### `ScriptMapgenContext:set_trap(x, y, id)` {#scriptmapgencontext-set_trap}

设置「陷阱」。

- **参数**
    - `x`（`integer`，**必填**）：数值配置：「x」。
    - `y`（`integer`，**必填**）：数值配置：「y」。
    - `id`（`GameId|nil`，**必填**）：选项取值：「ID」。
- **返回值**
    - `boolean`：布尔开关。

<!-- ccb-lua-function:ScriptMapgenContext.set_trap_id -->
#### `ScriptMapgenContext:set_trap_id(x, y, id)` {#scriptmapgencontext-set_trap_id}

设置「陷阱 ID」。

- **参数**
    - `x`（`integer`，**必填**）：数值配置：「x」。
    - `y`（`integer`，**必填**）：数值配置：「y」。
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `boolean`：布尔开关。

<!-- ccb-lua-function:ScriptMapgenContext.south -->
#### `ScriptMapgenContext:south()` {#scriptmapgencontext-south}

执行「south」操作。

- **参数**
    - 无需传参
- **返回值**
    - `GameId`：强类型游戏 ID。

<!-- ccb-lua-function:ScriptMapgenContext.swest -->
#### `ScriptMapgenContext:swest()` {#scriptmapgencontext-swest}

执行「swest」操作。

- **参数**
    - 无需传参
- **返回值**
    - `GameId`：强类型游戏 ID。

<!-- ccb-lua-function:ScriptMapgenContext.terrain_at -->
#### `ScriptMapgenContext:terrain_at(x, y)` {#scriptmapgencontext-terrain_at}

执行「地形 at」操作。

- **参数**
    - `x`（`integer`，**必填**）：数值配置：「x」。
    - `y`（`integer`，**必填**）：数值配置：「y」。
- **返回值**
    - `GameId`：强类型游戏 ID。

<!-- ccb-lua-function:ScriptMapgenContext.trap_at -->
#### `ScriptMapgenContext:trap_at(x, y)` {#scriptmapgencontext-trap_at}

执行「陷阱 at」操作。

- **参数**
    - `x`（`integer`，**必填**）：数值配置：「x」。
    - `y`（`integer`，**必填**）：数值配置：「y」。
- **返回值**
    - `GameId|nil`：选项取值。

<!-- ccb-lua-function:ScriptMapgenContext.valid -->
#### `ScriptMapgenContext:valid()` {#scriptmapgencontext-valid}

执行「是否有效」操作。

- **参数**
    - 无需传参
- **返回值**
    - `boolean`：布尔开关。

<!-- ccb-lua-function:ScriptMapgenContext.west -->
#### `ScriptMapgenContext:west()` {#scriptmapgencontext-west}

执行「west」操作。

- **参数**
    - 无需传参
- **返回值**
    - `GameId`：强类型游戏 ID。

<!-- ccb-lua-function:ScriptMapgenContext.zlevel -->
#### `ScriptMapgenContext:zlevel()` {#scriptmapgencontext-zlevel}

执行「zlevel」操作。

- **参数**
    - 无需传参
- **返回值**
    - `integer`：数值配置。

### MapgenPatch

<!-- ccb-lua-class:MapgenPatch -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:13910</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13910)

对现有地图生成方案做局部修改的补丁对象。

**函数与方法 (14):**

<!-- ccb-lua-function:MapgenPatch.clear_items -->
#### `MapgenPatch:clear_items(x1, y1, x2, y2)` {#mapgenpatch-clear_items}

移除或清除「物品」。

- **参数**
    - `x1`（`integer`，**必填**）：数值配置：「x1」。
    - `y1`（`integer`，**必填**）：数值配置：「y1」。
    - `x2`（`integer`，**必填**）：数值配置：「x2」。
    - `y2`（`integer`，**必填**）：数值配置：「y2」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:MapgenPatch.erase_before_terrain -->
#### `MapgenPatch:erase_before_terrain()` {#mapgenpatch-erase_before_terrain}

移除或清除「之前地形」。

- **参数**
    - 无需传参
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:MapgenPatch.furniture -->
#### `MapgenPatch:furniture(x, y, id)` {#mapgenpatch-furniture}

执行「家具」操作。

- **参数**
    - `x`（`MapgenPatchRange`，**必填**）：字段：「x」。
    - `y`（`MapgenPatchRange`，**必填**）：字段：「y」。
    - `id`（`string|MapgenPatchChoices`，**必填**）：选项取值：「ID」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:MapgenPatch.keep_orientation -->
#### `MapgenPatch:keep_orientation()` {#mapgenpatch-keep_orientation}

执行「keep orientation」操作。

- **参数**
    - 无需传参
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:MapgenPatch.place_item_group -->
#### `MapgenPatch:place_item_group(group, x, y, options)` {#mapgenpatch-place_item_group}

执行「地点物品分组」操作。

- **参数**
    - `group`（`string`，**必填**）：文本或 ID：「分组」。
    - `x`（`MapgenPatchRange`，**必填**）：字段：「x」。
    - `y`（`MapgenPatchRange`，**必填**）：字段：「y」。
    - `options`（`MapgenPatchItemGroupOptions`，可选）：字段：「选项」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:MapgenPatch.preserve_tile_contents -->
#### `MapgenPatch:preserve_tile_contents()` {#mapgenpatch-preserve_tile_contents}

执行「preserve 方格内容」操作。

- **参数**
    - 无需传参
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:MapgenPatch.remove_npc -->
#### `MapgenPatch:remove_npc(template, unique_id)` {#mapgenpatch-remove_npc}

移除或清除「NPC」。

- **参数**
    - `template`（`string`，**必填**）：文本或 ID：「template」。
    - `unique_id`（`string`，**必填**）：文本或 ID：「unique ID」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:MapgenPatch.set_faction_owner -->
#### `MapgenPatch:set_faction_owner(faction, x, y)` {#mapgenpatch-set_faction_owner}

设置「派系所属方」。

- **参数**
    - `faction`（`string`，**必填**）：文本或 ID：「派系」。
    - `x`（`MapgenPatchRange`，**必填**）：字段：「x」。
    - `y`（`MapgenPatchRange`，**必填**）：字段：「y」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:MapgenPatch.spawn_group -->
#### `MapgenPatch:spawn_group(group, x, y, options)` {#mapgenpatch-spawn_group}

执行「生成分组」操作。

- **参数**
    - `group`（`string`，**必填**）：文本或 ID：「分组」。
    - `x`（`MapgenPatchRange`，**必填**）：字段：「x」。
    - `y`（`MapgenPatchRange`，**必填**）：字段：「y」。
    - `options`（`MapgenPatchMonsterOptions`，可选）：字段：「选项」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:MapgenPatch.spawn_monster -->
#### `MapgenPatch:spawn_monster(monster, x, y, options)` {#mapgenpatch-spawn_monster}

执行「生成怪物」操作。

- **参数**
    - `monster`（`string`，**必填**）：文本或 ID：「怪物」。
    - `x`（`MapgenPatchRange`，**必填**）：字段：「x」。
    - `y`（`MapgenPatchRange`，**必填**）：字段：「y」。
    - `options`（`MapgenPatchMonsterSpawnOptions`，可选）：字段：「选项」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:MapgenPatch.spawn_npc -->
#### `MapgenPatch:spawn_npc(template, x, y, options)` {#mapgenpatch-spawn_npc}

执行「生成 NPC」操作。

- **参数**
    - `template`（`string`，**必填**）：文本或 ID：「template」。
    - `x`（`MapgenPatchRange`，**必填**）：字段：「x」。
    - `y`（`MapgenPatchRange`，**必填**）：字段：「y」。
    - `options`（`MapgenPatchNpcOptions`，可选）：字段：「选项」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:MapgenPatch.stamp -->
#### `MapgenPatch:stamp(layout, x, y, options)` {#mapgenpatch-stamp}

执行「stamp」操作。

- **参数**
    - `layout`（`MapgenPatch`，**必填**）：字段：「布局」。
    - `x`（`MapgenPatchRange`，**必填**）：字段：「x」。
    - `y`（`MapgenPatchRange`，**必填**）：字段：「y」。
    - `options`（`MapgenPatchStampOptions`，可选）：字段：「选项」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:MapgenPatch.stamp_named -->
#### `MapgenPatch:stamp_named(id, x, y, z)` {#mapgenpatch-stamp_named}

执行「stamp named」操作。

- **参数**
    - `id`（`string|MapgenPatchChoices`，**必填**）：选项取值：「ID」。
    - `x`（`MapgenPatchRange`，**必填**）：字段：「x」。
    - `y`（`MapgenPatchRange`，**必填**）：字段：「y」。
    - `z`（`integer`，可选）：数值配置：「z」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:MapgenPatch.terrain -->
#### `MapgenPatch:terrain(x, y, id)` {#mapgenpatch-terrain}

执行「地形」操作。

- **参数**
    - `x`（`MapgenPatchRange`，**必填**）：字段：「x」。
    - `y`（`MapgenPatchRange`，**必填**）：字段：「y」。
    - `id`（`string|MapgenPatchChoices`，**必填**）：选项取值：「ID」。
- **返回值**
    - 无返回值（仅执行操作）

### AchievementDefinition

<!-- ccb-lua-class:AchievementDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4795</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4795)

「成就」的链式构建器对象。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (1):**

<!-- ccb-lua-function:AchievementDefinition.hidden_by -->
#### `AchievementDefinition:hidden_by(achievement_id)` {#achievementdefinition-hidden_by}

配置当前构建器的「hidden 按」属性，并返回自身以便链式调用。

- **参数**
    - `achievement_id`（`string`，**必填**）：文本或 ID：「成就 ID」。
- **返回值**
    - `AchievementDefinition`：字段。

### AchievementDefinitionOptions

<!-- ccb-lua-class:AchievementDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4789</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4789)

配置「成就定义」时传入的选项表。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name</code> | <code>string</code> | 显示名称（或稳定名称）。 |
| <code>description?</code> | <code>string</code> | 可读说明文字。 |
| <code>is_conduct?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「是否行为准则」。 |

### ActivityTypeDefinition

<!-- ccb-lua-class:ActivityTypeDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4142</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4142)

「活动类型」的链式构建器对象。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (3):**

<!-- ccb-lua-function:ActivityTypeDefinition.ignore -->
#### `ActivityTypeDefinition:ignore(distraction)` {#activitytypedefinition-ignore}

配置当前构建器的「ignore」属性，并返回自身以便链式调用。

- **参数**
    - `distraction`（`'noise'|'pain'|'attacked'|'hostile_spotted_far'|'hostile_spotted_near'|'talked_to'|'asthma'|'motion_alarm'|'weather_change'|'portal_storm_popup'|'eoc'|'dangerous_field'|'hunger'|'thirst'|'temperature'|'mutation'|'oxygen'|'withdrawal'|'craft_step_complete'`，**必填**）：选项取值：「distraction」。
- **返回值**
    - `ActivityTypeDefinition`：字段。

<!-- ccb-lua-function:ActivityTypeDefinition.on_finish -->
#### `ActivityTypeDefinition:on_finish(handler_id)` {#activitytypedefinition-on_finish}

配置当前构建器的「在完成」属性，并返回自身以便链式调用。

- **参数**
    - `handler_id`（`string`，**必填**）：文本或 ID：「回调 ID」。
- **返回值**
    - `ActivityTypeDefinition`：字段。

<!-- ccb-lua-function:ActivityTypeDefinition.on_turn -->
#### `ActivityTypeDefinition:on_turn(handler_id)` {#activitytypedefinition-on_turn}

配置当前构建器的「在回合」属性，并返回自身以便链式调用。

- **参数**
    - `handler_id`（`string`，**必填**）：文本或 ID：「回调 ID」。
- **返回值**
    - `ActivityTypeDefinition`：字段。

### ActivityTypeDefinitionOptions

<!-- ccb-lua-class:ActivityTypeDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4109</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4109)

配置「活动类型定义」时传入的选项表。

**字段 (13):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>verb</code> | <code>string&#124;LocalizedText</code> | 可翻译文本：设置或读取「verb」。 |
| <code>rooted?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「rooted」。 |
| <code>interruptable?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「interruptable」。 |
| <code>interruptable_with_keyboard?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「interruptable 带 keyboard」。 |
| <code>based_on?</code> | <code>&#x27;time&#x27;&#124;&#x27;speed&#x27;&#124;&#x27;neither&#x27;</code> | 选项取值（可选）：设置或读取「based 在」。 |
| <code>can_resume?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「是否能 resume」。 |
| <code>multi_activity?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「multi 活动」。 |
| <code>fetch_items_to_zone?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「fetch 物品到区域」。 |
| <code>refuel_fires?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「refuel fires」。 |
| <code>auto_needs?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「自动生理需求」。 |
| <code>mute_npc_completion?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「mute NPC completion」。 |
| <code>activity_level?</code> | <code>number</code> | 数值配置（可选）：设置或读取「活动等级」。 |

### AddictionTypeDefinition

<!-- ccb-lua-class:AddictionTypeDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3818</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3818)

「成瘾类型」的链式构建器对象。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (1):**

<!-- ccb-lua-function:AddictionTypeDefinition.tick_policy -->
#### `AddictionTypeDefinition:tick_policy(handler_id)` {#addictiontypedefinition-tick_policy}

配置当前构建器的「结算策略」属性，并返回自身以便链式调用。

- **参数**
    - `handler_id`（`string`，**必填**）：文本或 ID：「回调 ID」。
- **返回值**
    - `AddictionTypeDefinition`：字段。

### AddictionTypeDefinitionOptions

<!-- ccb-lua-class:AddictionTypeDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3803</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3803)

配置「成瘾类型定义」时传入的选项表。

**字段 (7):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name</code> | <code>string</code> | 显示名称（或稳定名称）。 |
| <code>type_name</code> | <code>string</code> | 文本或 ID：设置或读取「类型名称」。 |
| <code>description</code> | <code>string</code> | 可读说明文字。 |
| <code>craving_morale?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「craving 士气」。 |
| <code>sated_turns?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「sated 回合数」。 |
| <code>satisfying_effects?</code> | <code>string[]</code> | 列表数组（可选）：设置或读取「satisfying 状态效果」。 |

### AmmoEffectDefinition

<!-- ccb-lua-class:AmmoEffectDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3753</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3753)

用于描述「状态效果定义」的弹药相关类型。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (12):**

<!-- ccb-lua-function:AmmoEffectDefinition.area_effect -->
#### `AmmoEffectDefinition:area_effect(options)` {#ammoeffectdefinition-area_effect}

配置当前构建器的「区域状态效果」属性，并返回自身以便链式调用。

- **参数**
    - `options`（`AmmoAreaEffectOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `AmmoEffectDefinition`：字段。

<!-- ccb-lua-function:AmmoEffectDefinition.cast_spells_on_miss -->
#### `AmmoEffectDefinition:cast_spells_on_miss(enabled)` {#ammoeffectdefinition-cast_spells_on_miss}

配置当前构建器的「施放法术在 miss」属性，并返回自身以便链式调用。

- **参数**
    - `enabled`（`boolean`，可选）：布尔开关：「已启用」。
- **返回值**
    - `AmmoEffectDefinition`：字段。

<!-- ccb-lua-function:AmmoEffectDefinition.emp -->
#### `AmmoEffectDefinition:emp()` {#ammoeffectdefinition-emp}

配置当前构建器的「emp」属性，并返回自身以便链式调用。

- **参数**
    - 无需传参
- **返回值**
    - `AmmoEffectDefinition`：字段。

<!-- ccb-lua-function:AmmoEffectDefinition.explosion -->
#### `AmmoEffectDefinition:explosion(options)` {#ammoeffectdefinition-explosion}

配置当前构建器的「爆炸」属性，并返回自身以便链式调用。

- **参数**
    - `options`（`AmmoExplosionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `AmmoEffectDefinition`：字段。

<!-- ccb-lua-function:AmmoEffectDefinition.field_burst -->
#### `AmmoEffectDefinition:field_burst(options)` {#ammoeffectdefinition-field_burst}

配置当前构建器的「场 burst」属性，并返回自身以便链式调用。

- **参数**
    - `options`（`AmmoFieldBurstOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `AmmoEffectDefinition`：字段。

<!-- ccb-lua-function:AmmoEffectDefinition.flashbang -->
#### `AmmoEffectDefinition:flashbang()` {#ammoeffectdefinition-flashbang}

配置当前构建器的「flashbang」属性，并返回自身以便链式调用。

- **参数**
    - 无需传参
- **返回值**
    - `AmmoEffectDefinition`：字段。

<!-- ccb-lua-function:AmmoEffectDefinition.foamcrete -->
#### `AmmoEffectDefinition:foamcrete()` {#ammoeffectdefinition-foamcrete}

配置当前构建器的「foamcrete」属性，并返回自身以便链式调用。

- **参数**
    - 无需传参
- **返回值**
    - `AmmoEffectDefinition`：字段。

<!-- ccb-lua-function:AmmoEffectDefinition.impact_policy -->
#### `AmmoEffectDefinition:impact_policy(handler_id)` {#ammoeffectdefinition-impact_policy}

配置当前构建器的「impact 策略」属性，并返回自身以便链式调用。

- **参数**
    - `handler_id`（`string`，**必填**）：文本或 ID：「回调 ID」。
- **返回值**
    - `AmmoEffectDefinition`：字段。

<!-- ccb-lua-function:AmmoEffectDefinition.on_hit -->
#### `AmmoEffectDefinition:on_hit(options)` {#ammoeffectdefinition-on_hit}

配置当前构建器的「在 hit」属性，并返回自身以便链式调用。

- **参数**
    - `options`（`AmmoOnHitOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `AmmoEffectDefinition`：字段。

<!-- ccb-lua-function:AmmoEffectDefinition.shrapnel -->
#### `AmmoEffectDefinition:shrapnel(options)` {#ammoeffectdefinition-shrapnel}

配置当前构建器的「shrapnel」属性，并返回自身以便链式调用。

- **参数**
    - `options`（`AmmoShrapnelOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `AmmoEffectDefinition`：字段。

<!-- ccb-lua-function:AmmoEffectDefinition.spell -->
#### `AmmoEffectDefinition:spell(spell_id, options)` {#ammoeffectdefinition-spell}

配置当前构建器的「法术」属性，并返回自身以便链式调用。

- **参数**
    - `spell_id`（`string`，**必填**）：文本或 ID：「法术 ID」。
    - `options`（`AmmoSpellOptions`，可选）：字段：「选项」。
- **返回值**
    - `AmmoEffectDefinition`：字段。

<!-- ccb-lua-function:AmmoEffectDefinition.trail -->
#### `AmmoEffectDefinition:trail(options)` {#ammoeffectdefinition-trail}

配置当前构建器的「小径」属性，并返回自身以便链式调用。

- **参数**
    - `options`（`AmmoTrailOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `AmmoEffectDefinition`：字段。

### AmmoEffectDefinitionOptions

<!-- ccb-lua-class:AmmoEffectDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3691</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3691)

用于描述「状态效果定义选项」的弹药相关类型。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>trigger_chance?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「触发概率」。 |

### AmmunitionTypeDefinition

<!-- ccb-lua-class:AmmunitionTypeDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6384</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6384)

「弹药类型」的链式构建器对象。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

### AmmunitionTypeDefinitionOptions

<!-- ccb-lua-class:AmmunitionTypeDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6379</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6379)

配置「弹药类型定义」时传入的选项表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | 显示名称（或稳定名称）。 |
| <code>default_item?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「默认物品」。 |

### AnatomyDefinition

<!-- ccb-lua-class:AnatomyDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3098</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3098)

「身体结构」的链式构建器对象。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (1):**

<!-- ccb-lua-function:AnatomyDefinition.part -->
#### `AnatomyDefinition:part(body_part_id)` {#anatomydefinition-part}

配置当前构建器的「部件」属性，并返回自身以便链式调用。

- **参数**
    - `body_part_id`（`string`，**必填**）：文本或 ID：「身体部件 ID」。
- **返回值**
    - `AnatomyDefinition`：字段。

### AnatomyDefinitionOptions

<!-- ccb-lua-class:AnatomyDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3096</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3096)

配置「身体结构定义」时传入的选项表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

### ArmorDefinitionOptions

<!-- ccb-lua-class:ArmorDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:1436</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L1436)

配置「护甲定义」时传入的选项表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>warmth?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「保暖值」。 |
| <code>max_worn?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「最大 worn」。 |

### ArmorPortionDefinitionOptions

<!-- ccb-lua-class:ArmorPortionDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:1445</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L1445)

配置「护甲部位防护定义」时传入的选项表。

**字段 (7):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>covers</code> | <code>string[]</code> | 列表数组：设置或读取「覆盖部位」。 |
| <code>sub_parts?</code> | <code>string[]</code> | 列表数组（可选）：设置或读取「子部件」。 |
| <code>encumbrance?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「累赘度」。 |
| <code>coverage?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「覆盖率」。 |
| <code>materials?</code> | <code>string[]</code> | 列表数组（可选）：设置或读取「材质」。 |
| <code>material_thickness?</code> | <code>number</code> | 数值配置（可选）：设置或读取「材质厚度」。 |
| <code>environmental_protection?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「环境 protection」。 |

### AsciiArtDefinition

<!-- ccb-lua-class:AsciiArtDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3481</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3481)

「字符画 art」的链式构建器对象。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (1):**

<!-- ccb-lua-function:AsciiArtDefinition.line -->
#### `AsciiArtDefinition:line(text)` {#asciiartdefinition-line}

配置当前构建器的「连线」属性，并返回自身以便链式调用。

- **参数**
    - `text`（`string`，**必填**）：文本或 ID：「文本」。
- **返回值**
    - `AsciiArtDefinition`：字段。

### AsciiArtDefinitionOptions

<!-- ccb-lua-class:AsciiArtDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3478</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3478)

配置「字符画 art 定义」时传入的选项表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

### AttackVectorDefinition

<!-- ccb-lua-class:AttackVectorDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4244</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4244)

「攻击 vector」的链式构建器对象。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (5):**

<!-- ccb-lua-function:AttackVectorDefinition.contact -->
#### `AttackVectorDefinition:contact(sub_body_part_id)` {#attackvectordefinition-contact}

配置当前构建器的「接触」属性，并返回自身以便链式调用。

- **参数**
    - `sub_body_part_id`（`string`，**必填**）：文本或 ID：「子身体部件 ID」。
- **返回值**
    - `AttackVectorDefinition`：字段。

<!-- ccb-lua-function:AttackVectorDefinition.forbids_flag -->
#### `AttackVectorDefinition:forbids_flag(flag_id)` {#attackvectordefinition-forbids_flag}

配置当前构建器的「forbids 标记」属性，并返回自身以便链式调用。

- **参数**
    - `flag_id`（`string`，**必填**）：文本或 ID：「标记 ID」。
- **返回值**
    - `AttackVectorDefinition`：字段。

<!-- ccb-lua-function:AttackVectorDefinition.limb -->
#### `AttackVectorDefinition:limb(body_part_id)` {#attackvectordefinition-limb}

配置当前构建器的「limb」属性，并返回自身以便链式调用。

- **参数**
    - `body_part_id`（`string`，**必填**）：文本或 ID：「身体部件 ID」。
- **返回值**
    - `AttackVectorDefinition`：字段。

<!-- ccb-lua-function:AttackVectorDefinition.requires_flag -->
#### `AttackVectorDefinition:requires_flag(flag_id)` {#attackvectordefinition-requires_flag}

配置当前构建器的「需要标记」属性，并返回自身以便链式调用。

- **参数**
    - `flag_id`（`string`，**必填**）：文本或 ID：「标记 ID」。
- **返回值**
    - `AttackVectorDefinition`：字段。

<!-- ccb-lua-function:AttackVectorDefinition.requires_limb -->
#### `AttackVectorDefinition:requires_limb(kind, count)` {#attackvectordefinition-requires_limb}

配置当前构建器的「需要 limb」属性，并返回自身以便链式调用。

- **参数**
    - `kind`（`'head'|'torso'|'sensor'|'mouth'|'arm'|'hand'|'leg'|'foot'|'wing'|'tail'|'other'`，**必填**）：选项取值：「类型」。
    - `count`（`integer`，**必填**）：数值配置：「数量」。
- **返回值**
    - `AttackVectorDefinition`：字段。

### AttackVectorDefinitionOptions

<!-- ccb-lua-class:AttackVectorDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4236</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4236)

配置「攻击 vector 定义」时传入的选项表。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>weapon?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「武器」。 |
| <code>strict_limbs?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「strict limbs」。 |
| <code>armor_bonus?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「护甲加成」。 |
| <code>encumbrance_limit?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「累赘度上限」。 |
| <code>health_percent_limit?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「健康 percent 上限」。 |

### BashDamageProfileDefinition

<!-- ccb-lua-class:BashDamageProfileDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3509</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3509)

「钝击伤害配置档案」的链式构建器对象。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (1):**

<!-- ccb-lua-function:BashDamageProfileDefinition.factor -->
#### `BashDamageProfileDefinition:factor(damage_type_id, multiplier)` {#bashdamageprofiledefinition-factor}

配置当前构建器的「系数」属性，并返回自身以便链式调用。

- **参数**
    - `damage_type_id`（`string`，**必填**）：文本或 ID：「伤害类型 ID」。
    - `multiplier`（`number`，**必填**）：数值配置：「倍率」。
- **返回值**
    - `BashDamageProfileDefinition`：字段。

### BashDamageProfileDefinitionOptions

<!-- ccb-lua-class:BashDamageProfileDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3506</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3506)

配置「钝击伤害配置档案定义」时传入的选项表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

### BehaviorDefinition

<!-- ccb-lua-class:BehaviorDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2425</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2425)

「行为」的链式构建器对象。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (5):**

<!-- ccb-lua-function:BehaviorDefinition.child -->
#### `BehaviorDefinition:child(behavior_id)` {#behaviordefinition-child}

配置当前构建器的「child」属性，并返回自身以便链式调用。

- **参数**
    - `behavior_id`（`string`，**必填**）：文本或 ID：「行为 ID」。
- **返回值**
    - `BehaviorDefinition`：字段。

<!-- ccb-lua-function:BehaviorDefinition.score -->
#### `BehaviorDefinition:score(handler_id, argument)` {#behaviordefinition-score}

配置当前构建器的「得分」属性，并返回自身以便链式调用。

- **参数**
    - `handler_id`（`string`，**必填**）：文本或 ID：「回调 ID」。
    - `argument`（`string`，可选）：文本或 ID：「参数」。
- **返回值**
    - `BehaviorDefinition`：字段。

<!-- ccb-lua-function:BehaviorDefinition.score_native -->
#### `BehaviorDefinition:score_native(predicate_id, argument)` {#behaviordefinition-score_native}

配置当前构建器的「得分原生」属性，并返回自身以便链式调用。

- **参数**
    - `predicate_id`（`string`，**必填**）：文本或 ID：「条件 ID」。
    - `argument`（`string`，可选）：文本或 ID：「参数」。
- **返回值**
    - `BehaviorDefinition`：字段。

<!-- ccb-lua-function:BehaviorDefinition.when -->
#### `BehaviorDefinition:when(handler_id, argument, inverted)` {#behaviordefinition-when}

配置当前构建器的「条件」属性，并返回自身以便链式调用。

- **参数**
    - `handler_id`（`string`，**必填**）：文本或 ID：「回调 ID」。
    - `argument`（`string`，可选）：文本或 ID：「参数」。
    - `inverted`（`boolean`，可选）：布尔开关：「inverted」。
- **返回值**
    - `BehaviorDefinition`：字段。

<!-- ccb-lua-function:BehaviorDefinition.when_native -->
#### `BehaviorDefinition:when_native(predicate_id, argument, inverted)` {#behaviordefinition-when_native}

配置当前构建器的「条件原生」属性，并返回自身以便链式调用。

- **参数**
    - `predicate_id`（`string`，**必填**）：文本或 ID：「条件 ID」。
    - `argument`（`string`，可选）：文本或 ID：「参数」。
    - `inverted`（`boolean`，可选）：布尔开关：「inverted」。
- **返回值**
    - `BehaviorDefinition`：字段。

### BehaviorDefinitionOptions

<!-- ccb-lua-class:BehaviorDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2414</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2414)

配置「行为定义」时传入的选项表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>strategy?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「strategy」。 |
| <code>goal?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「goal」。 |

### BionicDefinition

<!-- ccb-lua-class:BionicDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6872</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6872)

用于描述「定义」的仿生插件相关类型。

**字段 (22):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>activation_spell</code> | <code>fun(self:BionicDefinition, options:CcbFakeSpellOptions):BionicDefinition</code> | 回调函数：设置或读取「激活法术」。 |
| <code>armor</code> | <code>any</code> | 字段：设置或读取「护甲」。 |
| <code>auto_deactivate</code> | <code>any</code> | 字段：设置或读取「自动停用」。 |
| <code>available_upgrade</code> | <code>any</code> | 字段：设置或读取「可用升级」。 |
| <code>cancel_mutation</code> | <code>any</code> | 字段：设置或读取「取消突变」。 |
| <code>conflict_mutation</code> | <code>any</code> | 字段：设置或读取「conflict 突变」。 |
| <code>enchantment</code> | <code>any</code> | 字段：设置或读取「附魔」。 |
| <code>encumbers</code> | <code>any</code> | 字段：设置或读取「encumbers」。 |
| <code>environment_protection</code> | <code>any</code> | 字段：设置或读取「环境 protection」。 |
| <code>flag</code> | <code>any</code> | 字段：设置或读取「标记」。 |
| <code>fuel</code> | <code>any</code> | 字段：设置或读取「燃料」。 |
| <code>give_mutation_when_removed</code> | <code>any</code> | 字段：设置或读取「给予突变条件 removed」。 |
| <code>id</code> | <code>any</code> | 唯一标识 ID。 |
| <code>include_bionic</code> | <code>any</code> | 字段：设置或读取「include 仿生插件」。 |
| <code>installable_weapon_flag</code> | <code>any</code> | 字段：设置或读取「installable 武器标记」。 |
| <code>learn_spell</code> | <code>any</code> | 字段：设置或读取「学习法术」。 |
| <code>martial_art</code> | <code>any</code> | 字段：设置或读取「武术 art」。 |
| <code>occupies</code> | <code>any</code> | 字段：设置或读取「occupies」。 |
| <code>passive_item</code> | <code>any</code> | 字段：设置或读取「passive 物品」。 |
| <code>proficiency</code> | <code>any</code> | 字段：设置或读取「专长」。 |
| <code>replace_bodypart</code> | <code>any</code> | 字段：设置或读取「替换身体部位」。 |
| <code>toggled_item</code> | <code>any</code> | 字段：设置或读取「toggled 物品」。 |

### BionicDefinitionOptions

<!-- ccb-lua-class:BionicDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7138</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7138)

用于描述「定义选项」的仿生插件相关类型。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name</code> | <code>string&#124;LocalizedText</code> | 显示名称（或稳定名称）。 |
| <code>description</code> | <code>string&#124;LocalizedText</code> | 可读说明文字。 |
| <code>cant_remove_reason?</code> | <code>string&#124;LocalizedText</code> | 可翻译文本（可选）：设置或读取「cant 移除原因」。 |
| <code>activation_spell?</code> | <code>CcbFakeSpellOptions</code> | 字段（可选）：设置或读取「激活法术」。 |
| <code>[string]</code> | <code>any</code> | 允许附带的其他扩展键值。 |

### BlacklistDefinition

<!-- ccb-lua-class:BlacklistDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4813</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4813)

「黑名单」的链式构建器对象。

**函数与方法 (3):**

<!-- ccb-lua-function:BlacklistDefinition.category -->
#### `BlacklistDefinition:category(category_id)` {#blacklistdefinition-category}

配置当前构建器的「分类」属性，并返回自身以便链式调用。

- **参数**
    - `category_id`（`string`，**必填**）：文本或 ID：「分类 ID」。
- **返回值**
    - `BlacklistDefinition`：字段。

<!-- ccb-lua-function:BlacklistDefinition.entry -->
#### `BlacklistDefinition:entry(entry_id)` {#blacklistdefinition-entry}

配置当前构建器的「条目」属性，并返回自身以便链式调用。

- **参数**
    - `entry_id`（`string`，**必填**）：文本或 ID：「条目 ID」。
- **返回值**
    - `BlacklistDefinition`：字段。

<!-- ccb-lua-function:BlacklistDefinition.species -->
#### `BlacklistDefinition:species(species_id)` {#blacklistdefinition-species}

配置当前构建器的「物种」属性，并返回自身以便链式调用。

- **参数**
    - `species_id`（`string`，**必填**）：文本或 ID：「物种 ID」。
- **返回值**
    - `BlacklistDefinition`：字段。

### BlacklistDefinitionOptions

<!-- ccb-lua-class:BlacklistDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4808</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4808)

配置「黑名单定义」时传入的选项表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>kind</code> | <code>&#x27;item&#x27;&#124;&#x27;trait&#x27;&#124;&#x27;monster&#x27;&#124;&#x27;scenario&#x27;&#124;&#x27;profession&#x27;&#124;&#x27;charge_removal&#x27;&#124;&#x27;temperature_removal&#x27;</code> | 选项取值：设置或读取「类型」。 |
| <code>whitelist?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「白名单」。 |
| <code>exclusive?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「exclusive」。 |

### BodyGraphDefinition

<!-- ccb-lua-class:BodyGraphDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3118</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3118)

「身体 graph」的链式构建器对象。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (2):**

<!-- ccb-lua-function:BodyGraphDefinition.part -->
#### `BodyGraphDefinition:part(symbol, options)` {#bodygraphdefinition-part}

配置当前构建器的「部件」属性，并返回自身以便链式调用。

- **参数**
    - `symbol`（`string`，**必填**）：文本或 ID：「符号」。
    - `options`（`BodyGraphPartOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `BodyGraphDefinition`：字段。

<!-- ccb-lua-function:BodyGraphDefinition.row -->
#### `BodyGraphDefinition:row(row, fill_row)` {#bodygraphdefinition-row}

配置当前构建器的「row」属性，并返回自身以便链式调用。

- **参数**
    - `row`（`string`，**必填**）：文本或 ID：「row」。
    - `fill_row`（`string`，可选）：文本或 ID：「fill row」。
- **返回值**
    - `BodyGraphDefinition`：字段。

### BodyGraphDefinitionOptions

<!-- ccb-lua-class:BodyGraphDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3111</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3111)

配置「身体 graph 定义」时传入的选项表。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>parent_body_part?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「parent 身体部件」。 |
| <code>mirror?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「镜像」。 |
| <code>label_fill?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「标签 fill」。 |
| <code>fill_symbol?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「fill 符号」。 |
| <code>fill_color?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「fill 颜色」。 |

### BodyPartDefinition

<!-- ccb-lua-class:BodyPartDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3008</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3008)

「身体部件」的链式构建器对象。

**字段 (9):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name</code> | <code>fun(self:BodyPartDefinition, text:string&#124;LocalizedText):BodyPartDefinition</code> | 显示名称（或稳定名称）。 |
| <code>plural_name</code> | <code>fun(self:BodyPartDefinition, text:string&#124;LocalizedText):BodyPartDefinition</code> | 可翻译文本：设置或读取「plural 名称」。 |
| <code>accusative</code> | <code>fun(self:BodyPartDefinition, text:string&#124;LocalizedText):BodyPartDefinition</code> | 可翻译文本：设置或读取「accusative」。 |
| <code>plural_accusative</code> | <code>fun(self:BodyPartDefinition, text:string&#124;LocalizedText):BodyPartDefinition</code> | 可翻译文本：设置或读取「plural accusative」。 |
| <code>heading</code> | <code>fun(self:BodyPartDefinition, text:string&#124;LocalizedText):BodyPartDefinition</code> | 可翻译文本：设置或读取「heading」。 |
| <code>plural_heading</code> | <code>fun(self:BodyPartDefinition, text:string&#124;LocalizedText):BodyPartDefinition</code> | 可翻译文本：设置或读取「plural heading」。 |
| <code>encumbrance_text</code> | <code>fun(self:BodyPartDefinition, text:string&#124;LocalizedText):BodyPartDefinition</code> | 可翻译文本：设置或读取「累赘度文本」。 |
| <code>hp_bar_text</code> | <code>fun(self:BodyPartDefinition, text:string&#124;LocalizedText):BodyPartDefinition</code> | 可翻译文本：设置或读取「生命值 bar 文本」。 |

**函数与方法 (11):**

<!-- ccb-lua-function:BodyPartDefinition.armor -->
#### `BodyPartDefinition:armor(damage_type, amount)` {#bodypartdefinition-armor}

配置当前构建器的「护甲」属性，并返回自身以便链式调用。

- **参数**
    - `damage_type`（`string`，**必填**）：文本或 ID：「伤害类型」。
    - `amount`（`number`，**必填**）：数值配置：「数量」。
- **返回值**
    - `BodyPartDefinition`：字段。

<!-- ccb-lua-function:BodyPartDefinition.conditional_flag -->
#### `BodyPartDefinition:conditional_flag(id)` {#bodypartdefinition-conditional_flag}

配置当前构建器的「条件标记」属性，并返回自身以便链式调用。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `BodyPartDefinition`：字段。

<!-- ccb-lua-function:BodyPartDefinition.flag -->
#### `BodyPartDefinition:flag(flag_id)` {#bodypartdefinition-flag}

配置当前构建器的「标记」属性，并返回自身以便链式调用。

- **参数**
    - `flag_id`（`string`，**必填**）：文本或 ID：「标记 ID」。
- **返回值**
    - `BodyPartDefinition`：字段。

<!-- ccb-lua-function:BodyPartDefinition.hit_effect -->
#### `BodyPartDefinition:hit_effect(definition)` {#bodypartdefinition-hit_effect}

配置当前构建器的「hit 状态效果」属性，并返回自身以便链式调用。

- **参数**
    - `definition`（`BodyPartHitEffect`，**必填**）：字段：「定义」。
- **返回值**
    - `BodyPartDefinition`：字段。

<!-- ccb-lua-function:BodyPartDefinition.limb_score -->
#### `BodyPartDefinition:limb_score(limb_score_id, score, maximum)` {#bodypartdefinition-limb_score}

配置当前构建器的「limb 得分」属性，并返回自身以便链式调用。

- **参数**
    - `limb_score_id`（`string`，**必填**）：文本或 ID：「limb 得分 ID」。
    - `score`（`number`，**必填**）：数值配置：「得分」。
    - `maximum`（`number`，可选）：数值配置：「最大」。
- **返回值**
    - `BodyPartDefinition`：字段。

<!-- ccb-lua-function:BodyPartDefinition.limb_type -->
#### `BodyPartDefinition:limb_type(kind, weight)` {#bodypartdefinition-limb_type}

配置当前构建器的「limb 类型」属性，并返回自身以便链式调用。

- **参数**
    - `kind`（`'head'|'torso'|'sensor'|'mouth'|'arm'|'hand'|'leg'|'foot'|'wing'|'tail'|'other'`，**必填**）：选项取值：「类型」。
    - `weight`（`number`，可选）：数值配置：「重量」。
- **返回值**
    - `BodyPartDefinition`：字段。

<!-- ccb-lua-function:BodyPartDefinition.quality -->
#### `BodyPartDefinition:quality(quality_id, level, disable_fraction)` {#bodypartdefinition-quality}

配置当前构建器的「工具品质」属性，并返回自身以便链式调用。

- **参数**
    - `quality_id`（`string`，**必填**）：文本或 ID：「工具品质 ID」。
    - `level`（`integer`，**必填**）：数值配置：「等级」。
    - `disable_fraction`（`number`，可选）：数值配置：「禁用 fraction」。
- **返回值**
    - `BodyPartDefinition`：字段。

<!-- ccb-lua-function:BodyPartDefinition.sub_part -->
#### `BodyPartDefinition:sub_part(id)` {#bodypartdefinition-sub_part}

配置当前构建器的「子部件」属性，并返回自身以便链式调用。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `BodyPartDefinition`：字段。

<!-- ccb-lua-function:BodyPartDefinition.technique -->
#### `BodyPartDefinition:technique(id)` {#bodypartdefinition-technique}

配置当前构建器的「招式」属性，并返回自身以便链式调用。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `BodyPartDefinition`：字段。

<!-- ccb-lua-function:BodyPartDefinition.unarmed_damage -->
#### `BodyPartDefinition:unarmed_damage(damage_type, amount, armor_penetration)` {#bodypartdefinition-unarmed_damage}

配置当前构建器的「unarmed 伤害」属性，并返回自身以便链式调用。

- **参数**
    - `damage_type`（`string`，**必填**）：文本或 ID：「伤害类型」。
    - `amount`（`number`，**必填**）：数值配置：「数量」。
    - `armor_penetration`（`number`，可选）：数值配置：「护甲 penetration」。
- **返回值**
    - `BodyPartDefinition`：字段。

<!-- ccb-lua-function:BodyPartDefinition.weight_encumbrance -->
#### `BodyPartDefinition:weight_encumbrance(weight_mg, encumbrance)` {#bodypartdefinition-weight_encumbrance}

配置当前构建器的「重量累赘度」属性，并返回自身以便链式调用。

- **参数**
    - `weight_mg`（`integer`，**必填**）：数值配置：「重量 mg」。
    - `encumbrance`（`integer`，**必填**）：数值配置：「累赘度」。
- **返回值**
    - `BodyPartDefinition`：字段。

### BodyPartDefinitionOptions

<!-- ccb-lua-class:BodyPartDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2956</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2956)

配置「身体部件定义」时传入的选项表。

**字段 (50):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name</code> | <code>string&#124;LocalizedText</code> | 显示名称（或稳定名称）。 |
| <code>plural_name?</code> | <code>string&#124;LocalizedText</code> | 可翻译文本（可选）：设置或读取「plural 名称」。 |
| <code>accusative?</code> | <code>string&#124;LocalizedText</code> | 可翻译文本（可选）：设置或读取「accusative」。 |
| <code>plural_accusative?</code> | <code>string&#124;LocalizedText</code> | 可翻译文本（可选）：设置或读取「plural accusative」。 |
| <code>heading?</code> | <code>string&#124;LocalizedText</code> | 可翻译文本（可选）：设置或读取「heading」。 |
| <code>plural_heading?</code> | <code>string&#124;LocalizedText</code> | 可翻译文本（可选）：设置或读取「plural heading」。 |
| <code>encumbrance_text?</code> | <code>string&#124;LocalizedText</code> | 可翻译文本（可选）：设置或读取「累赘度文本」。 |
| <code>hp_bar_text?</code> | <code>string&#124;LocalizedText</code> | 可翻译文本（可选）：设置或读取「生命值 bar 文本」。 |
| <code>main_part?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「main 部件」。 |
| <code>connected_to?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「connected 到」。 |
| <code>opposite?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「opposite」。 |
| <code>side?</code> | <code>&#x27;left&#x27;&#124;&#x27;right&#x27;&#124;&#x27;both&#x27;</code> | 选项取值（可选）：设置或读取「side」。 |
| <code>hit_size?</code> | <code>number</code> | 数值配置（可选）：设置或读取「hit 大小」。 |
| <code>hit_difficulty?</code> | <code>number</code> | 数值配置（可选）：设置或读取「hit 难度」。 |
| <code>base_health?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「基础健康」。 |
| <code>drench_capacity?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「drench 容量」。 |
| <code>limb?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「limb」。 |
| <code>vital?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「vital」。 |
| <code>smash_message?</code> | <code>string&#124;LocalizedText</code> | 可翻译文本（可选）：设置或读取「smash 消息」。 |
| <code>health_scaling?</code> | <code>BodyPartHealthScaling</code> | 字段（可选）：设置或读取「健康 scaling」。 |
| <code>legacy_id?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「旧版 ID」。 |
| <code>similar_body_part?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「similar 身体部件」。 |
| <code>winded_effect?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「winded 状态效果」。 |
| <code>no_power_effect?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「no 威力状态效果」。 |
| <code>heal_bonus?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「治疗加成」。 |
| <code>mend_rate?</code> | <code>number</code> | 数值配置（可选）：设置或读取「mend rate」。 |
| <code>drench_increment?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「drench increment」。 |
| <code>drying_rate?</code> | <code>number</code> | 数值配置（可选）：设置或读取「drying rate」。 |
| <code>wet_morale?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「潮湿士气」。 |
| <code>ugliness?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「ugliness」。 |
| <code>ugliness_mandatory?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「ugliness mandatory」。 |
| <code>environmental_protection?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「环境 protection」。 |
| <code>fire_warmth_c?</code> | <code>number</code> | 数值配置（可选）：设置或读取「火焰保暖值 c」。 |
| <code>minimum_temperature_c?</code> | <code>number</code> | 数值配置（可选）：设置或读取「最小温度 c」。 |
| <code>maximum_temperature_c?</code> | <code>number</code> | 数值配置（可选）：设置或读取「最大温度 c」。 |
| <code>smash_efficiency?</code> | <code>number</code> | 数值配置（可选）：设置或读取「smash efficiency」。 |
| <code>pain_multiplier?</code> | <code>number</code> | 数值配置（可选）：设置或读取「疼痛倍率」。 |
| <code>hot_morale?</code> | <code>number</code> | 数值配置（可选）：设置或读取「hot 士气」。 |
| <code>cold_morale?</code> | <code>number</code> | 数值配置（可选）：设置或读取「cold 士气」。 |
| <code>feels_discomfort?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「feels discomfort」。 |
| <code>squeamish_penalty?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「squeamish penalty」。 |
| <code>bionic_slots?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「仿生插件 slots」。 |
| <code>encumbrance_threshold?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「累赘度阈值」。 |
| <code>encumbrance_limit?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「累赘度上限」。 |
| <code>health_limit?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「健康上限」。 |
| <code>technique_encumbrance_limit?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「招式累赘度上限」。 |
| <code>bmi_encumbrance_threshold?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「bmi 累赘度阈值」。 |
| <code>bmi_encumbrance_scalar?</code> | <code>number</code> | 数值配置（可选）：设置或读取「bmi 累赘度 scalar」。 |
| <code>power_efficiency?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「威力 efficiency」。 |

### BookDefinitionOptions

<!-- ccb-lua-class:BookDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:1408</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L1408)

配置「书籍定义」时传入的选项表。

**字段 (11):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>skill?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「技能」。 |
| <code>martial_art?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「武术 art」。 |
| <code>required_level</code> | <code>integer</code> | 数值配置：设置或读取「必填等级」。 |
| <code>maximum_level</code> | <code>integer</code> | 数值配置：设置或读取「最大等级」。 |
| <code>intelligence</code> | <code>integer</code> | 数值配置：设置或读取「intelligence」。 |
| <code>read_time_turns</code> | <code>integer</code> | 数值配置：设置或读取「读取时间回合数」。 |
| <code>fun</code> | <code>integer</code> | 数值配置：设置或读取「愉悦度」。 |
| <code>chapters?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「chapters」。 |
| <code>scannable?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「scannable」。 |
| <code>generic?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「generic」。 |
| <code>proficiencies?</code> | <code>BookProficiencyOptions[]</code> | 列表数组（可选）：设置或读取「专长」。 |

### ButcheryRequirementDefinition

<!-- ccb-lua-class:ButcheryRequirementDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2196</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2196)

「屠宰材料需求」的链式构建器对象。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (1):**

<!-- ccb-lua-function:ButcheryRequirementDefinition.requirement -->
#### `ButcheryRequirementDefinition:requirement(speed, size, butcher, requirement_id)` {#butcheryrequirementdefinition-requirement}

配置当前构建器的「材料需求」属性，并返回自身以便链式调用。

- **参数**
    - `speed`（`number`，**必填**）：数值配置：「速度」。
    - `size`（`string`，**必填**）：文本或 ID：「大小」。
    - `butcher`（`string`，**必填**）：文本或 ID：「butcher」。
    - `requirement_id`（`string`，**必填**）：文本或 ID：「材料需求 ID」。
- **返回值**
    - `ButcheryRequirementDefinition`：字段。

### ButcheryRequirementDefinitionOptions

<!-- ccb-lua-class:ButcheryRequirementDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2193</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2193)

配置「屠宰材料需求定义」时传入的选项表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

### CharacterModifierDefinition

<!-- ccb-lua-class:CharacterModifierDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3836</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3836)

「角色修正值」的链式构建器对象。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (1):**

<!-- ccb-lua-function:CharacterModifierDefinition.evaluate_with -->
#### `CharacterModifierDefinition:evaluate_with(handler_id)` {#charactermodifierdefinition-evaluate_with}

配置当前构建器的「求值带」属性，并返回自身以便链式调用。

- **参数**
    - `handler_id`（`string`，**必填**）：文本或 ID：「回调 ID」。
- **返回值**
    - `CharacterModifierDefinition`：字段。

### CharacterModifierDefinitionOptions

<!-- ccb-lua-class:CharacterModifierDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3826</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3826)

配置「角色修正值定义」时传入的选项表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>description</code> | <code>string</code> | 可读说明文字。 |
| <code>operation?</code> | <code>&#x27;add&#x27;&#124;&#x27;multiply&#x27;&#124;&#x27;none&#x27;</code> | 选项取值（可选）：设置或读取「operation」。 |

### CityDefinition

<!-- ccb-lua-class:CityDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:5832</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5832)

「城市」的链式构建器对象。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (6):**

<!-- ccb-lua-function:CityDefinition.database_id -->
#### `CityDefinition:database_id(value)` {#citydefinition-database_id}

配置当前构建器的「database ID」属性，并返回自身以便链式调用。

- **参数**
    - `value`（`integer`，**必填**）：数值配置：「值」。
- **返回值**
    - `CityDefinition`：字段。

<!-- ccb-lua-function:CityDefinition.name -->
#### `CityDefinition:name(value)` {#citydefinition-name}

配置当前构建器的「名称」属性，并返回自身以便链式调用。

- **参数**
    - `value`（`string`，**必填**）：文本或 ID：「值」。
- **返回值**
    - `CityDefinition`：字段。

<!-- ccb-lua-function:CityDefinition.population -->
#### `CityDefinition:population(value)` {#citydefinition-population}

配置当前构建器的「population」属性，并返回自身以便链式调用。

- **参数**
    - `value`（`integer`，**必填**）：数值配置：「值」。
- **返回值**
    - `CityDefinition`：字段。

<!-- ccb-lua-function:CityDefinition.pos -->
#### `CityDefinition:pos(x, y)` {#citydefinition-pos}

配置当前构建器的「位置」属性，并返回自身以便链式调用。

- **参数**
    - `x`（`integer|integer[]|{x: integer, y: integer}`，**必填**）：选项取值：「x」。
    - `y`（`integer`，可选）：数值配置：「y」。
- **返回值**
    - `CityDefinition`：字段。

<!-- ccb-lua-function:CityDefinition.pos_om -->
#### `CityDefinition:pos_om(x, y)` {#citydefinition-pos_om}

配置当前构建器的「位置 om」属性，并返回自身以便链式调用。

- **参数**
    - `x`（`integer|integer[]|{x: integer, y: integer}`，**必填**）：选项取值：「x」。
    - `y`（`integer`，可选）：数值配置：「y」。
- **返回值**
    - `CityDefinition`：字段。

<!-- ccb-lua-function:CityDefinition.size -->
#### `CityDefinition:size(value)` {#citydefinition-size}

配置当前构建器的「大小」属性，并返回自身以便链式调用。

- **参数**
    - `value`（`integer`，**必填**）：数值配置：「值」。
- **返回值**
    - `CityDefinition`：字段。

### CityDefinitionOptions

<!-- ccb-lua-class:CityDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:5823</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5823)

配置「城市定义」时传入的选项表。

**字段 (7):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>database_id</code> | <code>integer</code> | 数值配置：设置或读取「database ID」。 |
| <code>name?</code> | <code>string</code> | 显示名称（或稳定名称）。 |
| <code>population?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「population」。 |
| <code>size?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「大小」。 |
| <code>pos_om</code> | <code>integer[]&#124;{x: integer, y: integer}</code> | 选项取值：设置或读取「位置 om」。 |
| <code>pos</code> | <code>integer[]&#124;{x: integer, y: integer}</code> | 选项取值：设置或读取「位置」。 |

### ClimbingAidDefinition

<!-- ccb-lua-class:ClimbingAidDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3907</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3907)

「攀爬 aid」的链式构建器对象。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (4):**

<!-- ccb-lua-function:ClimbingAidDefinition.available_when -->
#### `ClimbingAidDefinition:available_when(options)` {#climbingaiddefinition-available_when}

配置当前构建器的「可用条件」属性，并返回自身以便链式调用。

- **参数**
    - `options`（`ClimbingAidAvailabilityOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `ClimbingAidDefinition`：字段。

<!-- ccb-lua-function:ClimbingAidDefinition.cost -->
#### `ClimbingAidDefinition:cost(options)` {#climbingaiddefinition-cost}

配置当前构建器的「消耗」属性，并返回自身以便链式调用。

- **参数**
    - `options`（`ClimbingAidCostOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `ClimbingAidDefinition`：字段。

<!-- ccb-lua-function:ClimbingAidDefinition.deploy -->
#### `ClimbingAidDefinition:deploy(furniture_id)` {#climbingaiddefinition-deploy}

配置当前构建器的「deploy」属性，并返回自身以便链式调用。

- **参数**
    - `furniture_id`（`string`，**必填**）：文本或 ID：「家具 ID」。
- **返回值**
    - `ClimbingAidDefinition`：字段。

<!-- ccb-lua-function:ClimbingAidDefinition.descent -->
#### `ClimbingAidDefinition:descent(options)` {#climbingaiddefinition-descent}

配置当前构建器的「descent」属性，并返回自身以便链式调用。

- **参数**
    - `options`（`ClimbingAidDescentOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `ClimbingAidDefinition`：字段。

### ClimbingAidDefinitionOptions

<!-- ccb-lua-class:ClimbingAidDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3880</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3880)

配置「攀爬 aid 定义」时传入的选项表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>slip_chance_modifier?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「slip 概率修正值」。 |

### ClothingModDefinition

<!-- ccb-lua-class:ClothingModDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3532</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3532)

「衣物 Mod」的链式构建器对象。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (1):**

<!-- ccb-lua-function:ClothingModDefinition.modifier -->
#### `ClothingModDefinition:modifier(options)` {#clothingmoddefinition-modifier}

配置当前构建器的「修正值」属性，并返回自身以便链式调用。

- **参数**
    - `options`（`ClothingModifierOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `ClothingModDefinition`：字段。

### ClothingModDefinitionOptions

<!-- ccb-lua-class:ClothingModDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3518</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3518)

配置「衣物 Mod 定义」时传入的选项表。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>flag</code> | <code>string</code> | 文本或 ID：设置或读取「标记」。 |
| <code>material_item</code> | <code>string</code> | 文本或 ID：设置或读取「材质物品」。 |
| <code>apply_prompt</code> | <code>string</code> | 文本或 ID：设置或读取「应用提示语」。 |
| <code>remove_prompt</code> | <code>string</code> | 文本或 ID：设置或读取「移除提示语」。 |
| <code>restricted?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「restricted」。 |

### ComestibleDefinitionOptions

<!-- ccb-lua-class:ComestibleDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:1381</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L1381)

配置「食品定义」时传入的选项表。

**字段 (9):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>type</code> | <code>&quot;FOOD&quot;&#124;&quot;DRINK&quot;&#124;&quot;MED&quot;</code> | 选项取值：设置或读取「类型」。 |
| <code>calories?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「热量」。 |
| <code>fun?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「愉悦度」。 |
| <code>healthy?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「healthy」。 |
| <code>quench?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「quench」。 |
| <code>spoils_in_turns?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「spoils 内回合数」。 |
| <code>freezing_point_celsius?</code> | <code>number</code> | 数值配置（可选）：设置或读取「freezing 点 celsius」。 |
| <code>charges?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「充能次数」。 |
| <code>stack_size?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「stack 大小」。 |

### ConductDefinitionOptions

<!-- ccb-lua-class:ConductDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4803</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4803)

配置「行为准则定义」时传入的选项表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name</code> | <code>string</code> | 显示名称（或稳定名称）。 |
| <code>description?</code> | <code>string</code> | 可读说明文字。 |

### ConnectGroupDefinition

<!-- ccb-lua-class:ConnectGroupDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3373</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3373)

「连接分组」的链式构建器对象。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

### ConnectGroupDefinitionOptions

<!-- ccb-lua-class:ConnectGroupDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3370</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3370)

配置「连接分组定义」时传入的选项表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

### ConstructionCategoryDefinition

<!-- ccb-lua-class:ConstructionCategoryDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3400</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3400)

「建造分类」的链式构建器对象。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

### ConstructionCategoryDefinitionOptions

<!-- ccb-lua-class:ConstructionCategoryDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3396</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3396)

配置「建造分类定义」时传入的选项表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | 显示名称（或稳定名称）。 |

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

配置当前构建器的「后置标记」属性，并返回自身以便链式调用。

- **参数**
    - `flag_id`（`string`，**必填**）：文本或 ID：「标记 ID」。
- **返回值**
    - `ConstructionDefinition`：字段。

<!-- ccb-lua-function:ConstructionDefinition.pre_flag -->
#### `ConstructionDefinition:pre_flag(flag_id, force_terrain)` {#constructiondefinition-pre_flag}

配置当前构建器的「前置标记」属性，并返回自身以便链式调用。

- **参数**
    - `flag_id`（`string`，**必填**）：文本或 ID：「标记 ID」。
    - `force_terrain`（`boolean`，可选）：布尔开关：「强制地形」。
- **返回值**
    - `ConstructionDefinition`：字段。

<!-- ccb-lua-function:ConstructionDefinition.pre_terrain -->
#### `ConstructionDefinition:pre_terrain(terrain_id)` {#constructiondefinition-pre_terrain}

配置当前构建器的「前置地形」属性，并返回自身以便链式调用。

- **参数**
    - `terrain_id`（`string`，**必填**）：文本或 ID：「地形 ID」。
- **返回值**
    - `ConstructionDefinition`：字段。

<!-- ccb-lua-function:ConstructionDefinition.precheck -->
#### `ConstructionDefinition:precheck(name)` {#constructiondefinition-precheck}

配置当前构建器的「前置检查」属性，并返回自身以便链式调用。

- **参数**
    - `name`（`string`，**必填**）：文本或 ID：「名称」。
- **返回值**
    - `ConstructionDefinition`：字段。

<!-- ccb-lua-function:ConstructionDefinition.requires_skill -->
#### `ConstructionDefinition:requires_skill(skill_id, level)` {#constructiondefinition-requires_skill}

配置当前构建器的「需要技能」属性，并返回自身以便链式调用。

- **参数**
    - `skill_id`（`string`，**必填**）：文本或 ID：「技能 ID」。
    - `level`（`integer`，**必填**）：数值配置：「等级」。
- **返回值**
    - `ConstructionDefinition`：字段。

<!-- ccb-lua-function:ConstructionDefinition.using_requirement -->
#### `ConstructionDefinition:using_requirement(requirement_id, multiplier)` {#constructiondefinition-using_requirement}

配置当前构建器的「使用材料需求」属性，并返回自身以便链式调用。

- **参数**
    - `requirement_id`（`string`，**必填**）：文本或 ID：「材料需求 ID」。
    - `multiplier`（`integer`，**必填**）：数值配置：「倍率」。
- **返回值**
    - `ConstructionDefinition`：字段。

### ConstructionDefinitionOptions

<!-- ccb-lua-class:ConstructionDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4557</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4557)

配置「建造定义」时传入的选项表。

**字段 (9):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>group</code> | <code>string</code> | 文本或 ID：设置或读取「分组」。 |
| <code>category?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「分类」。 |
| <code>pre_note?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「前置备注」。 |
| <code>post_terrain?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「后置地形」。 |
| <code>byproducts?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「副产物」。 |
| <code>requirements?</code> | <code>RequirementDefinition</code> | 字段（可选）：设置或读取「材料需求」。 |
| <code>duration_moves?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「时长耗时」。 |
| <code>activity_level?</code> | <code>number</code> | 数值配置（可选）：设置或读取「活动等级」。 |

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

配置「建造分组定义」时传入的选项表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | 显示名称（或稳定名称）。 |

### DamageInfoOrderDefinition

<!-- ccb-lua-class:DamageInfoOrderDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3440</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3440)

「伤害信息顺序」的链式构建器对象。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (1):**

<!-- ccb-lua-function:DamageInfoOrderDefinition.section -->
#### `DamageInfoOrderDefinition:section(section, order, show_type)` {#damageinfoorderdefinition-section}

配置当前构建器的「section」属性，并返回自身以便链式调用。

- **参数**
    - `section`（`'bionic'|'protection'|'pet_protection'|'melee'|'ablative'`，**必填**）：选项取值：「section」。
    - `order`（`integer`，**必填**）：数值配置：「顺序」。
    - `show_type`（`boolean`，**必填**）：布尔开关：「show 类型」。
- **返回值**
    - `DamageInfoOrderDefinition`：字段。

### DamageInfoOrderDefinitionOptions

<!-- ccb-lua-class:DamageInfoOrderDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3435</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3435)

配置「伤害信息顺序定义」时传入的选项表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>display?</code> | <code>&#x27;none&#x27;&#124;&#x27;basic&#x27;&#124;&#x27;detailed&#x27;</code> | 选项取值（可选）：设置或读取「显示」。 |
| <code>verb?</code> | <code>string&#124;LocalizedText</code> | 可翻译文本（可选）：设置或读取「verb」。 |

### DamageTypeDefinition

<!-- ccb-lua-class:DamageTypeDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6274</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6274)

「伤害类型」的链式构建器对象。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (5):**

<!-- ccb-lua-function:DamageTypeDefinition.derived -->
#### `DamageTypeDefinition:derived(damage_type_id, factor)` {#damagetypedefinition-derived}

配置当前构建器的「derived」属性，并返回自身以便链式调用。

- **参数**
    - `damage_type_id`（`string`，**必填**）：文本或 ID：「伤害类型 ID」。
    - `factor`（`number`，**必填**）：数值配置：「系数」。
- **返回值**
    - `DamageTypeDefinition`：字段。

<!-- ccb-lua-function:DamageTypeDefinition.immune_character_flag -->
#### `DamageTypeDefinition:immune_character_flag(flag)` {#damagetypedefinition-immune_character_flag}

配置当前构建器的「immune 角色标记」属性，并返回自身以便链式调用。

- **参数**
    - `flag`（`string`，**必填**）：文本或 ID：「标记」。
- **返回值**
    - `DamageTypeDefinition`：字段。

<!-- ccb-lua-function:DamageTypeDefinition.immune_monster_flag -->
#### `DamageTypeDefinition:immune_monster_flag(flag)` {#damagetypedefinition-immune_monster_flag}

配置当前构建器的「immune 怪物标记」属性，并返回自身以便链式调用。

- **参数**
    - `flag`（`string`，**必填**）：文本或 ID：「标记」。
- **返回值**
    - `DamageTypeDefinition`：字段。

<!-- ccb-lua-function:DamageTypeDefinition.on_damage -->
#### `DamageTypeDefinition:on_damage(handler_id)` {#damagetypedefinition-on_damage}

配置当前构建器的「在伤害」属性，并返回自身以便链式调用。

- **参数**
    - `handler_id`（`string`，**必填**）：文本或 ID：「回调 ID」。
- **返回值**
    - `DamageTypeDefinition`：字段。

<!-- ccb-lua-function:DamageTypeDefinition.on_hit -->
#### `DamageTypeDefinition:on_hit(handler_id)` {#damagetypedefinition-on_hit}

配置当前构建器的「在 hit」属性，并返回自身以便链式调用。

- **参数**
    - `handler_id`（`string`，**必填**）：文本或 ID：「回调 ID」。
- **返回值**
    - `DamageTypeDefinition`：字段。

### DamageTypeDefinitionOptions

<!-- ccb-lua-class:DamageTypeDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6256</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6256)

配置「伤害类型定义」时传入的选项表。

**字段 (16):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | 显示名称（或稳定名称）。 |
| <code>skill?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「技能」。 |
| <code>magic_color?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「魔法颜色」。 |
| <code>bash_conversion_factor?</code> | <code>number</code> | 数值配置（可选）：设置或读取「钝击 conversion 系数」。 |
| <code>melee_crit_dmg_mult?</code> | <code>number</code> | 数值配置（可选）：设置或读取「近战 crit dmg mult」。 |
| <code>melee_crit_dmg_mult_per_skill?</code> | <code>number</code> | 数值配置（可选）：设置或读取「近战 crit dmg mult per 技能」。 |
| <code>melee_crit_armor_mult?</code> | <code>number</code> | 数值配置（可选）：设置或读取「近战 crit 护甲 mult」。 |
| <code>melee_crit_armor_penetration?</code> | <code>number</code> | 数值配置（可选）：设置或读取「近战 crit 护甲 penetration」。 |
| <code>melee_only?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「近战仅」。 |
| <code>physical?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「physical」。 |
| <code>monster_difficulty?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「怪物难度」。 |
| <code>no_resist?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「no resist」。 |
| <code>edged?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「edged」。 |
| <code>environmental?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「环境」。 |
| <code>material_required?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「材质必填」。 |

### DimensionDefinition

<!-- ccb-lua-class:DimensionDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:5736</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5736)

「维度」的链式构建器对象。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (1):**

<!-- ccb-lua-function:DimensionDefinition.region_layout -->
#### `DimensionDefinition:region_layout(value)` {#dimensiondefinition-region_layout}

配置当前构建器的「区域布局」属性，并返回自身以便链式调用。

- **参数**
    - `value`（`string`，**必填**）：文本或 ID：「值」。
- **返回值**
    - `DimensionDefinition`：字段。

### DimensionDefinitionOptions

<!-- ccb-lua-class:DimensionDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:5732</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5732)

配置「维度定义」时传入的选项表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>region_layout</code> | <code>string</code> | 文本或 ID：设置或读取「区域布局」。 |

### DimensionRegionLayoutDefinition

<!-- ccb-lua-class:DimensionRegionLayoutDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:5720</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5720)

「维度区域布局」的链式构建器对象。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (2):**

<!-- ccb-lua-function:DimensionRegionLayoutDefinition.generation_mode -->
#### `DimensionRegionLayoutDefinition:generation_mode(value)` {#dimensionregionlayoutdefinition-generation_mode}

配置当前构建器的「世代模式」属性，并返回自身以便链式调用。

- **参数**
    - `value`（`"UNIFORM"`，**必填**）：字段：「值」。
- **返回值**
    - `DimensionRegionLayoutDefinition`：字段。

<!-- ccb-lua-function:DimensionRegionLayoutDefinition.uniform_region -->
#### `DimensionRegionLayoutDefinition:uniform_region(value)` {#dimensionregionlayoutdefinition-uniform_region}

配置当前构建器的「uniform 区域」属性，并返回自身以便链式调用。

- **参数**
    - `value`（`string`，**必填**）：文本或 ID：「值」。
- **返回值**
    - `DimensionRegionLayoutDefinition`：字段。

### DimensionRegionLayoutDefinitionOptions

<!-- ccb-lua-class:DimensionRegionLayoutDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:5715</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5715)

配置「维度区域布局定义」时传入的选项表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>generation_mode?</code> | <code>&quot;UNIFORM&quot;</code> | 字段（可选）：设置或读取「世代模式」。 |
| <code>uniform_region</code> | <code>string</code> | 文本或 ID：设置或读取「uniform 区域」。 |

### DiseaseTypeDefinition

<!-- ccb-lua-class:DiseaseTypeDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3281</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3281)

「疾病类型」的链式构建器对象。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (1):**

<!-- ccb-lua-function:DiseaseTypeDefinition.affected_body_part -->
#### `DiseaseTypeDefinition:affected_body_part(body_part_id)` {#diseasetypedefinition-affected_body_part}

配置当前构建器的「affected 身体部件」属性，并返回自身以便链式调用。

- **参数**
    - `body_part_id`（`string`，**必填**）：文本或 ID：「身体部件 ID」。
- **返回值**
    - `DiseaseTypeDefinition`：字段。

### DiseaseTypeDefinitionOptions

<!-- ccb-lua-class:DiseaseTypeDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3272</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3272)

配置「疾病类型定义」时传入的选项表。

**字段 (7):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>symptoms</code> | <code>string</code> | 文本或 ID：设置或读取「symptoms」。 |
| <code>minimum_duration_turns?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「最小时长回合数」。 |
| <code>maximum_duration_turns?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「最大时长回合数」。 |
| <code>minimum_intensity?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「最小强度」。 |
| <code>maximum_intensity?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「最大强度」。 |
| <code>health_threshold?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「健康阈值」。 |

### DreamDefinition

<!-- ccb-lua-class:DreamDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4782</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4782)

「dream」的链式构建器对象。

**函数与方法 (1):**

<!-- ccb-lua-function:DreamDefinition.message -->
#### `DreamDefinition:message(text)` {#dreamdefinition-message}

配置当前构建器的「消息」属性，并返回自身以便链式调用。

- **参数**
    - `text`（`string`，**必填**）：文本或 ID：「文本」。
- **返回值**
    - `DreamDefinition`：字段。

### DreamDefinitionOptions

<!-- ccb-lua-class:DreamDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4778</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4778)

配置「dream 定义」时传入的选项表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>category</code> | <code>string</code> | 文本或 ID：设置或读取「分类」。 |
| <code>strength?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「强度」。 |

### EffectTypeDefinition

<!-- ccb-lua-class:EffectTypeDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2542</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2542)

用于描述「类型定义」的状态效果相关类型。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (23):**

<!-- ccb-lua-function:EffectTypeDefinition.apply_message -->
#### `EffectTypeDefinition:apply_message(text, rating)` {#effecttypedefinition-apply_message}

配置当前构建器的「应用消息」属性，并返回自身以便链式调用。

- **参数**
    - `text`（`string|LocalizedText`，**必填**）：可翻译文本：「文本」。
    - `rating`（`'neutral'|'good'|'bad'|'mixed'`，**必填**）：选项取值：「rating」。
- **返回值**
    - `EffectTypeDefinition`：字段。

<!-- ccb-lua-function:EffectTypeDefinition.blocks_effect -->
#### `EffectTypeDefinition:blocks_effect(id)` {#effecttypedefinition-blocks_effect}

配置当前构建器的「blocks 状态效果」属性，并返回自身以便链式调用。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `EffectTypeDefinition`：字段。

<!-- ccb-lua-function:EffectTypeDefinition.blocks_optional_effect -->
#### `EffectTypeDefinition:blocks_optional_effect(id)` {#effecttypedefinition-blocks_optional_effect}

配置当前构建器的「blocks 可选状态效果」属性，并返回自身以便链式调用。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `EffectTypeDefinition`：字段。

<!-- ccb-lua-function:EffectTypeDefinition.death_chance -->
#### `EffectTypeDefinition:death_chance(options)` {#effecttypedefinition-death_chance}

配置当前构建器的「死亡概率」属性，并返回自身以便链式调用。

- **参数**
    - `options`（`EffectDeathChanceOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `EffectTypeDefinition`：字段。

<!-- ccb-lua-function:EffectTypeDefinition.decay_message -->
#### `EffectTypeDefinition:decay_message(text, rating)` {#effecttypedefinition-decay_message}

配置当前构建器的「decay 消息」属性，并返回自身以便链式调用。

- **参数**
    - `text`（`string|LocalizedText`，**必填**）：可翻译文本：「文本」。
    - `rating`（`'neutral'|'good'|'bad'|'mixed'`，**必填**）：选项取值：「rating」。
- **返回值**
    - `EffectTypeDefinition`：字段。

<!-- ccb-lua-function:EffectTypeDefinition.description -->
#### `EffectTypeDefinition:description(text)` {#effecttypedefinition-description}

配置当前构建器的「说明」属性，并返回自身以便链式调用。

- **参数**
    - `text`（`string|LocalizedText`，**必填**）：可翻译文本：「文本」。
- **返回值**
    - `EffectTypeDefinition`：字段。

<!-- ccb-lua-function:EffectTypeDefinition.enchantment -->
#### `EffectTypeDefinition:enchantment(id)` {#effecttypedefinition-enchantment}

配置当前构建器的「附魔」属性，并返回自身以便链式调用。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `EffectTypeDefinition`：字段。

<!-- ccb-lua-function:EffectTypeDefinition.flag -->
#### `EffectTypeDefinition:flag(id)` {#effecttypedefinition-flag}

配置当前构建器的「标记」属性，并返回自身以便链式调用。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `EffectTypeDefinition`：字段。

<!-- ccb-lua-function:EffectTypeDefinition.immune_bodypart_flag -->
#### `EffectTypeDefinition:immune_bodypart_flag(id)` {#effecttypedefinition-immune_bodypart_flag}

配置当前构建器的「immune 身体部位标记」属性，并返回自身以便链式调用。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `EffectTypeDefinition`：字段。

<!-- ccb-lua-function:EffectTypeDefinition.immune_character_flag -->
#### `EffectTypeDefinition:immune_character_flag(id)` {#effecttypedefinition-immune_character_flag}

配置当前构建器的「immune 角色标记」属性，并返回自身以便链式调用。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `EffectTypeDefinition`：字段。

<!-- ccb-lua-function:EffectTypeDefinition.limb_score -->
#### `EffectTypeDefinition:limb_score(score_id, options)` {#effecttypedefinition-limb_score}

配置当前构建器的「limb 得分」属性，并返回自身以便链式调用。

- **参数**
    - `score_id`（`string`，**必填**）：文本或 ID：「得分 ID」。
    - `options`（`EffectLimbScoreOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `EffectTypeDefinition`：字段。

<!-- ccb-lua-function:EffectTypeDefinition.miss_message -->
#### `EffectTypeDefinition:miss_message(text, weight)` {#effecttypedefinition-miss_message}

配置当前构建器的「miss 消息」属性，并返回自身以便链式调用。

- **参数**
    - `text`（`string|LocalizedText`，**必填**）：可翻译文本：「文本」。
    - `weight`（`integer`，**必填**）：数值配置：「重量」。
- **返回值**
    - `EffectTypeDefinition`：字段。

<!-- ccb-lua-function:EffectTypeDefinition.modifier -->
#### `EffectTypeDefinition:modifier(kind, action, options)` {#effecttypedefinition-modifier}

配置当前构建器的「修正值」属性，并返回自身以便链式调用。

- **参数**
    - `kind`（`'pain'|'cough'|'hurt'|'strength'|'dexterity'|'perception'|'intelligence'|'speed'|'health'|'health_modifier'|'sleepiness'|'painkiller'|'radiation'|'vomiting'|'healing'|'healing_head'|'healing_torso'|'dodge'|'hit'|'bash'|'cut'|'stamina'|'stimulant'|'perspiration'|'hunger'|'thirst'|'focus'|'sensitivity'|'blood_pressure'|'heart_rate'|'respiratory_rate'|'sleep'|'size'`，**必填**）：选项取值：「类型」。
    - `action`（`'amount'|'minimum'|'maximum'|'minimum_value'|'maximum_value'|'chance_numerator'|'chance_denominator'|'tick'`，**必填**）：选项取值：「动作」。
    - `options`（`EffectModifierOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `EffectTypeDefinition`：字段。

<!-- ccb-lua-function:EffectTypeDefinition.monster_death_chance -->
#### `EffectTypeDefinition:monster_death_chance(numerator, denominator)` {#effecttypedefinition-monster_death_chance}

配置当前构建器的「怪物死亡概率」属性，并返回自身以便链式调用。

- **参数**
    - `numerator`（`integer`，**必填**）：数值配置：「numerator」。
    - `denominator`（`integer`，**必填**）：数值配置：「denominator」。
- **返回值**
    - `EffectTypeDefinition`：字段。

<!-- ccb-lua-function:EffectTypeDefinition.name -->
#### `EffectTypeDefinition:name(text)` {#effecttypedefinition-name}

配置当前构建器的「名称」属性，并返回自身以便链式调用。

- **参数**
    - `text`（`string|LocalizedText`，**必填**）：可翻译文本：「文本」。
- **返回值**
    - `EffectTypeDefinition`：字段。

<!-- ccb-lua-function:EffectTypeDefinition.on_hit_effect_duration -->
#### `EffectTypeDefinition:on_hit_effect_duration(effect_id, multiplier, same_body_part)` {#effecttypedefinition-on_hit_effect_duration}

配置当前构建器的「在 hit 状态效果时长」属性，并返回自身以便链式调用。

- **参数**
    - `effect_id`（`string`，**必填**）：文本或 ID：「状态效果 ID」。
    - `multiplier`（`number`，**必填**）：数值配置：「倍率」。
    - `same_body_part`（`boolean`，可选）：布尔开关：「same 身体部件」。
- **返回值**
    - `EffectTypeDefinition`：字段。

<!-- ccb-lua-function:EffectTypeDefinition.reduced_description -->
#### `EffectTypeDefinition:reduced_description(text)` {#effecttypedefinition-reduced_description}

配置当前构建器的「reduced 说明」属性，并返回自身以便链式调用。

- **参数**
    - `text`（`string|LocalizedText`，**必填**）：可翻译文本：「文本」。
- **返回值**
    - `EffectTypeDefinition`：字段。

<!-- ccb-lua-function:EffectTypeDefinition.removes_effect -->
#### `EffectTypeDefinition:removes_effect(id)` {#effecttypedefinition-removes_effect}

配置当前构建器的「removes 状态效果」属性，并返回自身以便链式调用。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `EffectTypeDefinition`：字段。

<!-- ccb-lua-function:EffectTypeDefinition.removes_optional_effect -->
#### `EffectTypeDefinition:removes_optional_effect(id)` {#effecttypedefinition-removes_optional_effect}

配置当前构建器的「removes 可选状态效果」属性，并返回自身以便链式调用。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `EffectTypeDefinition`：字段。

<!-- ccb-lua-function:EffectTypeDefinition.resist_effect -->
#### `EffectTypeDefinition:resist_effect(id)` {#effecttypedefinition-resist_effect}

配置当前构建器的「resist 状态效果」属性，并返回自身以便链式调用。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `EffectTypeDefinition`：字段。

<!-- ccb-lua-function:EffectTypeDefinition.resist_optional_effect -->
#### `EffectTypeDefinition:resist_optional_effect(id)` {#effecttypedefinition-resist_optional_effect}

配置当前构建器的「resist 可选状态效果」属性，并返回自身以便链式调用。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `EffectTypeDefinition`：字段。

<!-- ccb-lua-function:EffectTypeDefinition.resist_trait -->
#### `EffectTypeDefinition:resist_trait(id)` {#effecttypedefinition-resist_trait}

配置当前构建器的「resist 特性」属性，并返回自身以便链式调用。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `EffectTypeDefinition`：字段。

<!-- ccb-lua-function:EffectTypeDefinition.vitamin -->
#### `EffectTypeDefinition:vitamin(vitamin_id, options)` {#effecttypedefinition-vitamin}

配置当前构建器的「维生素」属性，并返回自身以便链式调用。

- **参数**
    - `vitamin_id`（`string`，**必填**）：文本或 ID：「维生素 ID」。
    - `options`（`EffectVitaminOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `EffectTypeDefinition`：字段。

### EffectTypeDefinitionOptions

<!-- ccb-lua-class:EffectTypeDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2511</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2511)

用于描述「类型定义选项」的状态效果相关类型。

**字段 (29):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | 显示名称（或稳定名称）。 |
| <code>speed_name?</code> | <code>string&#124;LocalizedText</code> | 可翻译文本（可选）：设置或读取「速度名称」。 |
| <code>description?</code> | <code>string&#124;LocalizedText</code> | 可读说明文字。 |
| <code>remove_message?</code> | <code>string&#124;LocalizedText</code> | 可翻译文本（可选）：设置或读取「移除消息」。 |
| <code>apply_message?</code> | <code>string&#124;LocalizedText</code> | 可翻译文本（可选）：设置或读取「应用消息」。 |
| <code>rating?</code> | <code>&#x27;neutral&#x27;&#124;&#x27;good&#x27;&#124;&#x27;bad&#x27;&#124;&#x27;mixed&#x27;</code> | 选项取值（可选）：设置或读取「rating」。 |
| <code>death_message?</code> | <code>string&#124;LocalizedText</code> | 可翻译文本（可选）：设置或读取「死亡消息」。 |
| <code>death_event?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「死亡事件」。 |
| <code>harmful_cough?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「harmful cough」。 |
| <code>apply_memorial_log?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「应用纪念记录日志」。 |
| <code>remove_memorial_log?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「移除纪念记录日志」。 |
| <code>blood_analysis_description?</code> | <code>string&#124;LocalizedText</code> | 可翻译文本（可选）：设置或读取「blood analysis 说明」。 |
| <code>maximum_intensity?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「最大强度」。 |
| <code>maximum_effective_intensity?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「最大 effective 强度」。 |
| <code>maximum_duration_turns?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「最大时长回合数」。 |
| <code>intensity_duration_turns?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「强度时长回合数」。 |
| <code>duration_add_percent?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「时长添加 percent」。 |
| <code>intensity_add_value?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「强度添加值」。 |
| <code>intensity_decay_step?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「强度 decay 步骤」。 |
| <code>intensity_decay_tick?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「强度 decay 结算」。 |
| <code>intensity_decay_removes?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「强度 decay removes」。 |
| <code>main_parts_only?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「main 部件仅」。 |
| <code>pain_sizing?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「疼痛 sizing」。 |
| <code>hurt_sizing?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「hurt sizing」。 |
| <code>painkiller_addiction_reduces?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「painkiller 成瘾 reduces」。 |
| <code>show_in_info?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「show 内信息」。 |
| <code>show_intensity?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「show 强度」。 |
| <code>part_descriptions?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「部件 descriptions」。 |

### EmissionDefinition

<!-- ccb-lua-class:EmissionDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3342</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3342)

「释放物」的链式构建器对象。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (1):**

<!-- ccb-lua-function:EmissionDefinition.profile -->
#### `EmissionDefinition:profile(handler_id)` {#emissiondefinition-profile}

配置当前构建器的「配置档案」属性，并返回自身以便链式调用。

- **参数**
    - `handler_id`（`string`，**必填**）：文本或 ID：「回调 ID」。
- **返回值**
    - `EmissionDefinition`：字段。

### EmissionDefinitionOptions

<!-- ccb-lua-class:EmissionDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3324</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3324)

配置「释放物定义」时传入的选项表。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>field</code> | <code>string</code> | 文本或 ID：设置或读取「场」。 |
| <code>intensity?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「强度」。 |
| <code>quantity?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「数量」。 |
| <code>chance?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「概率」。 |

### EnchantmentDefinition

<!-- ccb-lua-class:EnchantmentDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6929</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6929)

「附魔」的链式构建器对象。

**字段 (18):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>active_when</code> | <code>any</code> | 字段：设置或读取「启用条件」。 |
| <code>bodypart_change</code> | <code>any</code> | 字段：设置或读取「身体部位变更」。 |
| <code>custom</code> | <code>any</code> | 字段：设置或读取「自定义」。 |
| <code>effect</code> | <code>any</code> | 字段：设置或读取「状态效果」。 |
| <code>encumbrance</code> | <code>any</code> | 字段：设置或读取「累赘度」。 |
| <code>every</code> | <code>fun(self:EnchantmentDefinition, turns:integer, options:CcbFakeSpellOptions):EnchantmentDefinition</code> | 回调函数：设置或读取「周期执行」。 |
| <code>hit_me</code> | <code>fun(self:EnchantmentDefinition, options:CcbFakeSpellOptions):EnchantmentDefinition</code> | 回调函数：设置或读取「hit me」。 |
| <code>hit_you</code> | <code>fun(self:EnchantmentDefinition, options:CcbFakeSpellOptions):EnchantmentDefinition</code> | 回调函数：设置或读取「hit you」。 |
| <code>id</code> | <code>any</code> | 唯一标识 ID。 |
| <code>incoming_damage</code> | <code>any</code> | 字段：设置或读取「incoming 伤害」。 |
| <code>limb_score</code> | <code>any</code> | 字段：设置或读取「limb 得分」。 |
| <code>max_hp</code> | <code>any</code> | 字段：设置或读取「最大生命值」。 |
| <code>melee_damage</code> | <code>any</code> | 字段：设置或读取「近战伤害」。 |
| <code>mutation</code> | <code>any</code> | 字段：设置或读取「突变」。 |
| <code>post_armor_damage</code> | <code>any</code> | 字段：设置或读取「后置护甲伤害」。 |
| <code>skill</code> | <code>any</code> | 字段：设置或读取「技能」。 |
| <code>value</code> | <code>fun(self:EnchantmentDefinition, value:string, options:CcbEnchantmentValueModifierOptions):EnchantmentDefinition</code> | 操作成功时返回的具体结果数据。 |
| <code>vision</code> | <code>fun(self:EnchantmentDefinition, options:CcbEnchantmentVisionOptions):EnchantmentDefinition</code> | 回调函数：设置或读取「vision」。 |

### EnchantmentDefinitionOptions

<!-- ccb-lua-class:EnchantmentDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7336</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7336)

配置「附魔定义」时传入的选项表。

**字段 (7):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>item_instance?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「物品 instance」。 |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | 显示名称（或稳定名称）。 |
| <code>description?</code> | <code>string&#124;LocalizedText</code> | 可读说明文字。 |
| <code>load_character_inputs?</code> | <code>CcbEnchantmentCharacterInputs</code> | 字段（可选）：设置或读取「加载角色 inputs」。 |
| <code>native_modifier_order?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「原生修正值顺序」。 |
| <code>[string]</code> | <code>any</code> | 允许附带的其他扩展键值。 |

### EndScreenDefinition

<!-- ccb-lua-class:EndScreenDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4095</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4095)

「结束 screen」的链式构建器对象。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (2):**

<!-- ccb-lua-function:EndScreenDefinition.condition -->
#### `EndScreenDefinition:condition(handler_id)` {#endscreendefinition-condition}

配置当前构建器的「条件」属性，并返回自身以便链式调用。

- **参数**
    - `handler_id`（`string`，**必填**）：文本或 ID：「回调 ID」。
- **返回值**
    - `EndScreenDefinition`：字段。

<!-- ccb-lua-function:EndScreenDefinition.info -->
#### `EndScreenDefinition:info(column, row, text)` {#endscreendefinition-info}

配置当前构建器的「信息」属性，并返回自身以便链式调用。

- **参数**
    - `column`（`integer`，**必填**）：数值配置：「column」。
    - `row`（`integer`，**必填**）：数值配置：「row」。
    - `text`（`string`，**必填**）：文本或 ID：「文本」。
- **返回值**
    - `EndScreenDefinition`：字段。

### EndScreenDefinitionOptions

<!-- ccb-lua-class:EndScreenDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4081</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4081)

配置「结束 screen 定义」时传入的选项表。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>picture</code> | <code>string</code> | 文本或 ID：设置或读取「picture」。 |
| <code>priority?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「优先级」。 |
| <code>last_words_label?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「最后 words 标签」。 |

### EventStatisticDefinition

<!-- ccb-lua-class:EventStatisticDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6949</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6949)

「事件 statistic」的链式构建器对象。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>any</code> | 唯一标识 ID。 |

### EventTransformationDefinition

<!-- ccb-lua-class:EventTransformationDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6952</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6952)

「事件变形」的链式构建器对象。

**字段 (10):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>derive</code> | <code>any</code> | 字段：设置或读取「derive」。 |
| <code>drop</code> | <code>any</code> | 字段：设置或读取「丢弃」。 |
| <code>id</code> | <code>any</code> | 唯一标识 ID。 |
| <code>where_any</code> | <code>any</code> | 字段：设置或读取「where any」。 |
| <code>where_equals</code> | <code>any</code> | 字段：设置或读取「where equals」。 |
| <code>where_gt</code> | <code>any</code> | 字段：设置或读取「where gt」。 |
| <code>where_gte</code> | <code>any</code> | 字段：设置或读取「where gte」。 |
| <code>where_lt</code> | <code>any</code> | 字段：设置或读取「where lt」。 |
| <code>where_lte</code> | <code>any</code> | 字段：设置或读取「where lte」。 |
| <code>where_statistic</code> | <code>any</code> | 字段：设置或读取「where statistic」。 |

### ExplosionLightDefinition

<!-- ccb-lua-class:ExplosionLightDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3663</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3663)

「爆炸光照」的链式构建器对象。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (5):**

<!-- ccb-lua-function:ExplosionLightDefinition.duration -->
#### `ExplosionLightDefinition:duration(options)` {#explosionlightdefinition-duration}

配置当前构建器的「时长」属性，并返回自身以便链式调用。

- **参数**
    - `options`（`ExplosionLightDurationOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `ExplosionLightDefinition`：字段。

<!-- ccb-lua-function:ExplosionLightDefinition.screen_shake -->
#### `ExplosionLightDefinition:screen_shake(magnitude, duration_ms)` {#explosionlightdefinition-screen_shake}

配置当前构建器的「screen shake」属性，并返回自身以便链式调用。

- **参数**
    - `magnitude`（`number`，**必填**）：数值配置：「magnitude」。
    - `duration_ms`（`number`，**必填**）：数值配置：「时长 ms」。
- **返回值**
    - `ExplosionLightDefinition`：字段。

<!-- ccb-lua-function:ExplosionLightDefinition.shockwave -->
#### `ExplosionLightDefinition:shockwave(options)` {#explosionlightdefinition-shockwave}

配置当前构建器的「shockwave」属性，并返回自身以便链式调用。

- **参数**
    - `options`（`ExplosionLightShockwaveOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `ExplosionLightDefinition`：字段。

<!-- ccb-lua-function:ExplosionLightDefinition.stop -->
#### `ExplosionLightDefinition:stop(red, green, blue, alpha)` {#explosionlightdefinition-stop}

配置当前构建器的「stop」属性，并返回自身以便链式调用。

- **参数**
    - `red`（`integer`，**必填**）：数值配置：「red」。
    - `green`（`integer`，**必填**）：数值配置：「green」。
    - `blue`（`integer`，**必填**）：数值配置：「blue」。
    - `alpha`（`integer`，**必填**）：数值配置：「alpha」。
- **返回值**
    - `ExplosionLightDefinition`：字段。

<!-- ccb-lua-function:ExplosionLightDefinition.waves -->
#### `ExplosionLightDefinition:waves(options)` {#explosionlightdefinition-waves}

配置当前构建器的「waves」属性，并返回自身以便链式调用。

- **参数**
    - `options`（`ExplosionLightWaveOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `ExplosionLightDefinition`：字段。

### ExplosionLightDefinitionOptions

<!-- ccb-lua-class:ExplosionLightDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3637</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3637)

配置「爆炸光照定义」时传入的选项表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

### ExternalOptionDefinitionOptions

<!-- ccb-lua-class:ExternalOptionDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7832</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7832)

配置「external 选项定义」时传入的选项表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>kind</code> | <code>&quot;bool&quot;&#124;&quot;int&quot;&#124;&quot;float&quot;&#124;&quot;string&quot;&#124;&quot;string_input&quot;</code> | 选项取值：设置或读取「类型」。 |
| <code>value</code> | <code>boolean&#124;number&#124;string</code> | 操作成功时返回的具体结果数据。 |

### FactionDefinition

<!-- ccb-lua-class:FactionDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6541</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6541)

用于描述「定义」的派系相关类型。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

### FactionDefinitionOptions

<!-- ccb-lua-class:FactionDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6520</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6520)

用于描述「定义选项」的派系相关类型。

**字段 (19):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | 显示名称（或稳定名称）。 |
| <code>description?</code> | <code>string&#124;LocalizedText</code> | 可读说明文字。 |
| <code>likes?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「likes」。 |
| <code>respects?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「respects」。 |
| <code>trusts?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「trusts」。 |
| <code>known?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「已知」。 |
| <code>size?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「大小」。 |
| <code>power?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「威力」。 |
| <code>wealth?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「wealth」。 |
| <code>food_calories?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「食物热量」。 |
| <code>food_vitamins?</code> | <code>table&lt;string, integer&gt;</code> | 映射配置表（可选）：设置或读取「食物维生素」。 |
| <code>consumes_food?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「consumes 食物」。 |
| <code>lone_wolf?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「lone wolf」。 |
| <code>limited_area?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「limited 区域」。 |
| <code>currency?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「currency」。 |
| <code>monster_faction?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「怪物派系」。 |
| <code>relations?</code> | <code>table&lt;string, string[]&gt;</code> | 映射配置表（可选）：设置或读取「relations」。 |
| <code>price_rules?</code> | <code>NpcPriceRuleOptions[]</code> | 列表数组（可选）：设置或读取「价格规则」。 |

### FactionMissionDefinition

<!-- ccb-lua-class:FactionMissionDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:5878</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5878)

用于描述「任务定义」的派系相关类型。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (17):**

<!-- ccb-lua-function:FactionMissionDefinition.activity -->
#### `FactionMissionDefinition:activity(value)` {#factionmissiondefinition-activity}

配置当前构建器的「活动」属性，并返回自身以便链式调用。

- **参数**
    - `value`（`string`，**必填**）：文本或 ID：「值」。
- **返回值**
    - `FactionMissionDefinition`：字段。

<!-- ccb-lua-function:FactionMissionDefinition.add_effect -->
#### `FactionMissionDefinition:add_effect(value)` {#factionmissiondefinition-add_effect}

配置当前构建器的「添加状态效果」属性，并返回自身以便链式调用。

- **参数**
    - `value`（`string|LocalizedText`，**必填**）：可翻译文本：「值」。
- **返回值**
    - `FactionMissionDefinition`：字段。

<!-- ccb-lua-function:FactionMissionDefinition.add_items_possibility -->
#### `FactionMissionDefinition:add_items_possibility(value)` {#factionmissiondefinition-add_items_possibility}

配置当前构建器的「添加物品 possibility」属性，并返回自身以便链式调用。

- **参数**
    - `value`（`string|LocalizedText`，**必填**）：可翻译文本：「值」。
- **返回值**
    - `FactionMissionDefinition`：字段。

<!-- ccb-lua-function:FactionMissionDefinition.desc -->
#### `FactionMissionDefinition:desc(value)` {#factionmissiondefinition-desc}

配置当前构建器的「desc」属性，并返回自身以便链式调用。

- **参数**
    - `value`（`string|LocalizedText`，**必填**）：可翻译文本：「值」。
- **返回值**
    - `FactionMissionDefinition`：字段。

<!-- ccb-lua-function:FactionMissionDefinition.description -->
#### `FactionMissionDefinition:description(value)` {#factionmissiondefinition-description}

配置当前构建器的「说明」属性，并返回自身以便链式调用。

- **参数**
    - `value`（`string|LocalizedText`，**必填**）：可翻译文本：「值」。
- **返回值**
    - `FactionMissionDefinition`：字段。

<!-- ccb-lua-function:FactionMissionDefinition.difficulty -->
#### `FactionMissionDefinition:difficulty(value)` {#factionmissiondefinition-difficulty}

配置当前构建器的「难度」属性，并返回自身以便链式调用。

- **参数**
    - `value`（`string`，**必填**）：文本或 ID：「值」。
- **返回值**
    - `FactionMissionDefinition`：字段。

<!-- ccb-lua-function:FactionMissionDefinition.effect -->
#### `FactionMissionDefinition:effect(value)` {#factionmissiondefinition-effect}

配置当前构建器的「状态效果」属性，并返回自身以便链式调用。

- **参数**
    - `value`（`string|LocalizedText`，**必填**）：可翻译文本：「值」。
- **返回值**
    - `FactionMissionDefinition`：字段。

<!-- ccb-lua-function:FactionMissionDefinition.effects -->
#### `FactionMissionDefinition:effects(table)` {#factionmissiondefinition-effects}

配置当前构建器的「状态效果」属性，并返回自身以便链式调用。

- **参数**
    - `table`（`(string|LocalizedText)[]`，**必填**）：可翻译文本：「表」。
- **返回值**
    - `FactionMissionDefinition`：字段。

<!-- ccb-lua-function:FactionMissionDefinition.footer -->
#### `FactionMissionDefinition:footer(value)` {#factionmissiondefinition-footer}

配置当前构建器的「footer」属性，并返回自身以便链式调用。

- **参数**
    - `value`（`string|LocalizedText`，**必填**）：可翻译文本：「值」。
- **返回值**
    - `FactionMissionDefinition`：字段。

<!-- ccb-lua-function:FactionMissionDefinition.items_label -->
#### `FactionMissionDefinition:items_label(value)` {#factionmissiondefinition-items_label}

配置当前构建器的「物品标签」属性，并返回自身以便链式调用。

- **参数**
    - `value`（`string|LocalizedText`，**必填**）：可翻译文本：「值」。
- **返回值**
    - `FactionMissionDefinition`：字段。

<!-- ccb-lua-function:FactionMissionDefinition.items_possibilities -->
#### `FactionMissionDefinition:items_possibilities(table)` {#factionmissiondefinition-items_possibilities}

配置当前构建器的「物品 possibilities」属性，并返回自身以便链式调用。

- **参数**
    - `table`（`(string|LocalizedText)[]`，**必填**）：可翻译文本：「表」。
- **返回值**
    - `FactionMissionDefinition`：字段。

<!-- ccb-lua-function:FactionMissionDefinition.items_possibility -->
#### `FactionMissionDefinition:items_possibility(value)` {#factionmissiondefinition-items_possibility}

配置当前构建器的「物品 possibility」属性，并返回自身以便链式调用。

- **参数**
    - `value`（`string|LocalizedText`，**必填**）：可翻译文本：「值」。
- **返回值**
    - `FactionMissionDefinition`：字段。

<!-- ccb-lua-function:FactionMissionDefinition.name -->
#### `FactionMissionDefinition:name(value)` {#factionmissiondefinition-name}

配置当前构建器的「名称」属性，并返回自身以便链式调用。

- **参数**
    - `value`（`string|LocalizedText`，**必填**）：可翻译文本：「值」。
- **返回值**
    - `FactionMissionDefinition`：字段。

<!-- ccb-lua-function:FactionMissionDefinition.positions -->
#### `FactionMissionDefinition:positions(value)` {#factionmissiondefinition-positions}

配置当前构建器的「positions」属性，并返回自身以便链式调用。

- **参数**
    - `value`（`integer`，**必填**）：数值配置：「值」。
- **返回值**
    - `FactionMissionDefinition`：字段。

<!-- ccb-lua-function:FactionMissionDefinition.risk -->
#### `FactionMissionDefinition:risk(value)` {#factionmissiondefinition-risk}

配置当前构建器的「risk」属性，并返回自身以便链式调用。

- **参数**
    - `value`（`string`，**必填**）：文本或 ID：「值」。
- **返回值**
    - `FactionMissionDefinition`：字段。

<!-- ccb-lua-function:FactionMissionDefinition.skill -->
#### `FactionMissionDefinition:skill(value)` {#factionmissiondefinition-skill}

配置当前构建器的「技能」属性，并返回自身以便链式调用。

- **参数**
    - `value`（`string`，**必填**）：文本或 ID：「值」。
- **返回值**
    - `FactionMissionDefinition`：字段。

<!-- ccb-lua-function:FactionMissionDefinition.time -->
#### `FactionMissionDefinition:time(value)` {#factionmissiondefinition-time}

配置当前构建器的「时间」属性，并返回自身以便链式调用。

- **参数**
    - `value`（`string|LocalizedText`，**必填**）：可翻译文本：「值」。
- **返回值**
    - `FactionMissionDefinition`：字段。

### FactionMissionDefinitionOptions

<!-- ccb-lua-class:FactionMissionDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:5862</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5862)

用于描述「任务定义选项」的派系相关类型。

**字段 (14):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name</code> | <code>string&#124;LocalizedText</code> | 显示名称（或稳定名称）。 |
| <code>desc</code> | <code>string&#124;LocalizedText</code> | 可翻译文本：设置或读取「desc」。 |
| <code>description?</code> | <code>string&#124;LocalizedText</code> | 可读说明文字。 |
| <code>skill?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「技能」。 |
| <code>difficulty?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「难度」。 |
| <code>risk?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「risk」。 |
| <code>activity?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「活动」。 |
| <code>time?</code> | <code>string&#124;LocalizedText</code> | 可翻译文本（可选）：设置或读取「时间」。 |
| <code>positions?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「positions」。 |
| <code>items_label?</code> | <code>string&#124;LocalizedText</code> | 可翻译文本（可选）：设置或读取「物品标签」。 |
| <code>items_possibilities?</code> | <code>(string&#124;LocalizedText)[]</code> | 可翻译文本（可选）：设置或读取「物品 possibilities」。 |
| <code>effects?</code> | <code>(string&#124;LocalizedText)[]</code> | 可翻译文本（可选）：设置或读取「状态效果」。 |
| <code>footer?</code> | <code>string&#124;LocalizedText</code> | 可翻译文本（可选）：设置或读取「footer」。 |

### FaultDefinition

<!-- ccb-lua-class:FaultDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4737</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4737)

「故障」的链式构建器对象。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (3):**

<!-- ccb-lua-function:FaultDefinition.block_fault -->
#### `FaultDefinition:block_fault(fault_id)` {#faultdefinition-block_fault}

配置当前构建器的「格挡故障」属性，并返回自身以便链式调用。

- **参数**
    - `fault_id`（`string`，**必填**）：文本或 ID：「故障 ID」。
- **返回值**
    - `FaultDefinition`：字段。

<!-- ccb-lua-function:FaultDefinition.fix -->
#### `FaultDefinition:fix(fix_id)` {#faultdefinition-fix}

配置当前构建器的「fix」属性，并返回自身以便链式调用。

- **参数**
    - `fix_id`（`string`，**必填**）：文本或 ID：「fix ID」。
- **返回值**
    - `FaultDefinition`：字段。

<!-- ccb-lua-function:FaultDefinition.flag -->
#### `FaultDefinition:flag(flag_id)` {#faultdefinition-flag}

配置当前构建器的「标记」属性，并返回自身以便链式调用。

- **参数**
    - `flag_id`（`string`，**必填**）：文本或 ID：「标记 ID」。
- **返回值**
    - `FaultDefinition`：字段。

### FaultDefinitionOptions

<!-- ccb-lua-class:FaultDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4718</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4718)

配置「故障定义」时传入的选项表。

**字段 (17):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>fault_type</code> | <code>string</code> | 文本或 ID：设置或读取「故障类型」。 |
| <code>name</code> | <code>string</code> | 显示名称（或稳定名称）。 |
| <code>description?</code> | <code>string</code> | 可读说明文字。 |
| <code>item_prefix?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「物品前缀」。 |
| <code>item_suffix?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「物品 suffix」。 |
| <code>message?</code> | <code>string</code> | 面向读者的说明文字。 |
| <code>color?</code> | <code>string</code> | 显示颜色名。 |
| <code>price_modifier?</code> | <code>number</code> | 数值配置（可选）：设置或读取「价格修正值」。 |
| <code>degradation_mod?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「degradation Mod」。 |
| <code>instant_damage?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「instant 伤害」。 |
| <code>contact_area_mod?</code> | <code>number</code> | 数值配置（可选）：设置或读取「接触区域 Mod」。 |
| <code>rolling_resistance_mod?</code> | <code>number</code> | 数值配置（可选）：设置或读取「rolling 抗性 Mod」。 |
| <code>vehicle_move_penalty_mod?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「载具移动 penalty Mod」。 |
| <code>encumbrance_mod_flat?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「累赘度 Mod flat」。 |
| <code>encumbrance_mod_mult?</code> | <code>number</code> | 数值配置（可选）：设置或读取「累赘度 Mod mult」。 |
| <code>affected_by_degradation?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「affected 按 degradation」。 |

### FaultFixDefinition

<!-- ccb-lua-class:FaultFixDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4761</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4761)

「故障 fix」的链式构建器对象。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (3):**

<!-- ccb-lua-function:FaultFixDefinition.adds_fault -->
#### `FaultFixDefinition:adds_fault(fault_id)` {#faultfixdefinition-adds_fault}

配置当前构建器的「adds 故障」属性，并返回自身以便链式调用。

- **参数**
    - `fault_id`（`string`，**必填**）：文本或 ID：「故障 ID」。
- **返回值**
    - `FaultFixDefinition`：字段。

<!-- ccb-lua-function:FaultFixDefinition.removes_fault -->
#### `FaultFixDefinition:removes_fault(fault_id)` {#faultfixdefinition-removes_fault}

配置当前构建器的「removes 故障」属性，并返回自身以便链式调用。

- **参数**
    - `fault_id`（`string`，**必填**）：文本或 ID：「故障 ID」。
- **返回值**
    - `FaultFixDefinition`：字段。

<!-- ccb-lua-function:FaultFixDefinition.requires_skill -->
#### `FaultFixDefinition:requires_skill(skill_id, level)` {#faultfixdefinition-requires_skill}

配置当前构建器的「需要技能」属性，并返回自身以便链式调用。

- **参数**
    - `skill_id`（`string`，**必填**）：文本或 ID：「技能 ID」。
    - `level`（`integer`，**必填**）：数值配置：「等级」。
- **返回值**
    - `FaultFixDefinition`：字段。

### FaultFixDefinitionOptions

<!-- ccb-lua-class:FaultFixDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4753</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4753)

配置「故障 fix 定义」时传入的选项表。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name</code> | <code>string</code> | 显示名称（或稳定名称）。 |
| <code>success_msg?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「成功消息」。 |
| <code>time_seconds?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「时间 seconds」。 |
| <code>mod_damage?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「Mod 伤害」。 |
| <code>mod_degradation?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「Mod degradation」。 |

### FaultGroupDefinition

<!-- ccb-lua-class:FaultGroupDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3628</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3628)

「故障分组」的链式构建器对象。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (1):**

<!-- ccb-lua-function:FaultGroupDefinition.fault -->
#### `FaultGroupDefinition:fault(fault_id, weight)` {#faultgroupdefinition-fault}

配置当前构建器的「故障」属性，并返回自身以便链式调用。

- **参数**
    - `fault_id`（`string`，**必填**）：文本或 ID：「故障 ID」。
    - `weight`（`integer`，**必填**）：数值配置：「重量」。
- **返回值**
    - `FaultGroupDefinition`：字段。

### FaultGroupDefinitionOptions

<!-- ccb-lua-class:FaultGroupDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3625</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3625)

配置「故障分组定义」时传入的选项表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

### FieldTypeDefinition

<!-- ccb-lua-class:FieldTypeDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2785</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2785)

「场类型」的链式构建器对象。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (4):**

<!-- ccb-lua-function:FieldTypeDefinition.block_monster -->
#### `FieldTypeDefinition:block_monster(monster_id)` {#fieldtypedefinition-block_monster}

配置当前构建器的「格挡怪物」属性，并返回自身以便链式调用。

- **参数**
    - `monster_id`（`string`，**必填**）：文本或 ID：「怪物 ID」。
- **返回值**
    - `FieldTypeDefinition`：字段。

<!-- ccb-lua-function:FieldTypeDefinition.effect -->
#### `FieldTypeDefinition:effect(one_based_intensity, options)` {#fieldtypedefinition-effect}

配置当前构建器的「状态效果」属性，并返回自身以便链式调用。

- **参数**
    - `one_based_intensity`（`integer`，**必填**）：数值配置：「one based 强度」。
    - `options`（`FieldEffectOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `FieldTypeDefinition`：字段。

<!-- ccb-lua-function:FieldTypeDefinition.immune_monster -->
#### `FieldTypeDefinition:immune_monster(monster_id)` {#fieldtypedefinition-immune_monster}

配置当前构建器的「immune 怪物」属性，并返回自身以便链式调用。

- **参数**
    - `monster_id`（`string`，**必填**）：文本或 ID：「怪物 ID」。
- **返回值**
    - `FieldTypeDefinition`：字段。

<!-- ccb-lua-function:FieldTypeDefinition.intensity -->
#### `FieldTypeDefinition:intensity(options)` {#fieldtypedefinition-intensity}

配置当前构建器的「强度」属性，并返回自身以便链式调用。

- **参数**
    - `options`（`FieldIntensityOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `FieldTypeDefinition`：字段。

### FieldTypeDefinitionOptions

<!-- ccb-lua-class:FieldTypeDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2758</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2758)

配置「场类型定义」时传入的选项表。

**字段 (25):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>underwater_age_speedup_turns?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「underwater 年龄 speedup 回合数」。 |
| <code>outdoor_age_speedup_turns?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「outdoor 年龄 speedup 回合数」。 |
| <code>decay_amount_factor?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「decay 数量系数」。 |
| <code>percent_spread?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「percent spread」。 |
| <code>gas_absorption_turns?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「gas absorption 回合数」。 |
| <code>priority?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「优先级」。 |
| <code>half_life_turns?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「half life 回合数」。 |
| <code>phase?</code> | <code>&#x27;null&#x27;&#124;&#x27;solid&#x27;&#124;&#x27;liquid&#x27;&#124;&#x27;gas&#x27;&#124;&#x27;plasma&#x27;</code> | 选项取值（可选）：设置或读取「阶段」。 |
| <code>description_affix?</code> | <code>&#x27;in&#x27;&#124;&#x27;covered_in&#x27;&#124;&#x27;on&#x27;&#124;&#x27;under&#x27;&#124;&#x27;illuminated_by&#x27;</code> | 选项取值（可选）：设置或读取「说明 affix」。 |
| <code>wandering_field?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「wandering 场」。 |
| <code>looks_like?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「looks like」。 |
| <code>splattering?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「splattering」。 |
| <code>has_fire?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「是否拥有火焰」。 |
| <code>has_acid?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「是否拥有 acid」。 |
| <code>has_electricity?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「是否拥有 electricity」。 |
| <code>has_fume?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「是否拥有 fume」。 |
| <code>moppable?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「moppable」。 |
| <code>accelerated_decay?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「accelerated decay」。 |
| <code>display_items?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「显示物品」。 |
| <code>display_field?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「显示场」。 |
| <code>linear_half_life?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「linear half life」。 |
| <code>indestructible?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「indestructible」。 |
| <code>mopsafe?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「mopsafe」。 |
| <code>decrease_intensity_on_contact?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「decrease 强度在接触」。 |

### ForestBiomeComponentDefinition

<!-- ccb-lua-class:ForestBiomeComponentDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:5801</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5801)

「森林生物群系材料」的链式构建器对象。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (4):**

<!-- ccb-lua-function:ForestBiomeComponentDefinition.add_type -->
#### `ForestBiomeComponentDefinition:add_type(ter_furn_id, weight)` {#forestbiomecomponentdefinition-add_type}

配置当前构建器的「添加类型」属性，并返回自身以便链式调用。

- **参数**
    - `ter_furn_id`（`string`，**必填**）：文本或 ID：「ter furn ID」。
    - `weight`（`integer`，**必填**）：数值配置：「重量」。
- **返回值**
    - `ForestBiomeComponentDefinition`：字段。

<!-- ccb-lua-function:ForestBiomeComponentDefinition.chance -->
#### `ForestBiomeComponentDefinition:chance(value)` {#forestbiomecomponentdefinition-chance}

配置当前构建器的「概率」属性，并返回自身以便链式调用。

- **参数**
    - `value`（`integer`，**必填**）：数值配置：「值」。
- **返回值**
    - `ForestBiomeComponentDefinition`：字段。

<!-- ccb-lua-function:ForestBiomeComponentDefinition.sequence -->
#### `ForestBiomeComponentDefinition:sequence(value)` {#forestbiomecomponentdefinition-sequence}

配置当前构建器的「sequence」属性，并返回自身以便链式调用。

- **参数**
    - `value`（`integer`，**必填**）：数值配置：「值」。
- **返回值**
    - `ForestBiomeComponentDefinition`：字段。

<!-- ccb-lua-function:ForestBiomeComponentDefinition.type -->
#### `ForestBiomeComponentDefinition:type(ter_furn_id, weight)` {#forestbiomecomponentdefinition-type}

配置当前构建器的「类型」属性，并返回自身以便链式调用。

- **参数**
    - `ter_furn_id`（`string`，**必填**）：文本或 ID：「ter furn ID」。
    - `weight`（`integer`，**必填**）：数值配置：「重量」。
- **返回值**
    - `ForestBiomeComponentDefinition`：字段。

### ForestBiomeComponentDefinitionOptions

<!-- ccb-lua-class:ForestBiomeComponentDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:5795</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5795)

配置「森林生物群系材料定义」时传入的选项表。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>chance?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「概率」。 |
| <code>sequence?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「sequence」。 |
| <code>types?</code> | <code>PlatformWeightedEntry[]</code> | 列表数组（可选）：设置或读取「类型」。 |

### ForestBiomeMapgenDefinition

<!-- ccb-lua-class:ForestBiomeMapgenDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6057</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6057)

「森林生物群系地图生成」的链式构建器对象。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (14):**

<!-- ccb-lua-function:ForestBiomeMapgenDefinition.add_component -->
#### `ForestBiomeMapgenDefinition:add_component(value)` {#forestbiomemapgendefinition-add_component}

配置当前构建器的「添加材料」属性，并返回自身以便链式调用。

- **参数**
    - `value`（`string`，**必填**）：文本或 ID：「值」。
- **返回值**
    - `ForestBiomeMapgenDefinition`：字段。

<!-- ccb-lua-function:ForestBiomeMapgenDefinition.add_groundcover -->
#### `ForestBiomeMapgenDefinition:add_groundcover(ter_id, weight)` {#forestbiomemapgendefinition-add_groundcover}

配置当前构建器的「添加 groundcover」属性，并返回自身以便链式调用。

- **参数**
    - `ter_id`（`string`，**必填**）：文本或 ID：「ter ID」。
    - `weight`（`integer`，**必填**）：数值配置：「重量」。
- **返回值**
    - `ForestBiomeMapgenDefinition`：字段。

<!-- ccb-lua-function:ForestBiomeMapgenDefinition.add_terrain -->
#### `ForestBiomeMapgenDefinition:add_terrain(value)` {#forestbiomemapgendefinition-add_terrain}

配置当前构建器的「添加地形」属性，并返回自身以便链式调用。

- **参数**
    - `value`（`string`，**必填**）：文本或 ID：「值」。
- **返回值**
    - `ForestBiomeMapgenDefinition`：字段。

<!-- ccb-lua-function:ForestBiomeMapgenDefinition.add_terrain_furniture -->
#### `ForestBiomeMapgenDefinition:add_terrain_furniture(ter_id, chance, furniture_table)` {#forestbiomemapgendefinition-add_terrain_furniture}

配置当前构建器的「添加地形家具」属性，并返回自身以便链式调用。

- **参数**
    - `ter_id`（`string`，**必填**）：文本或 ID：「ter ID」。
    - `chance`（`integer`，**必填**）：数值配置：「概率」。
    - `furniture_table`（`PlatformWeightedEntry[]`，**必填**）：列表数组：「家具表」。
- **返回值**
    - `ForestBiomeMapgenDefinition`：字段。

<!-- ccb-lua-function:ForestBiomeMapgenDefinition.component -->
#### `ForestBiomeMapgenDefinition:component(value)` {#forestbiomemapgendefinition-component}

配置当前构建器的「材料」属性，并返回自身以便链式调用。

- **参数**
    - `value`（`string`，**必填**）：文本或 ID：「值」。
- **返回值**
    - `ForestBiomeMapgenDefinition`：字段。

<!-- ccb-lua-function:ForestBiomeMapgenDefinition.components -->
#### `ForestBiomeMapgenDefinition:components(table)` {#forestbiomemapgendefinition-components}

配置当前构建器的「材料」属性，并返回自身以便链式调用。

- **参数**
    - `table`（`string[]`，**必填**）：列表数组：「表」。
- **返回值**
    - `ForestBiomeMapgenDefinition`：字段。

<!-- ccb-lua-function:ForestBiomeMapgenDefinition.groundcover -->
#### `ForestBiomeMapgenDefinition:groundcover(ter_id, weight)` {#forestbiomemapgendefinition-groundcover}

配置当前构建器的「groundcover」属性，并返回自身以便链式调用。

- **参数**
    - `ter_id`（`string|PlatformWeightedEntry[]`，**必填**）：列表数组：「ter ID」。
    - `weight`（`integer`，可选）：数值配置：「重量」。
- **返回值**
    - `ForestBiomeMapgenDefinition`：字段。

<!-- ccb-lua-function:ForestBiomeMapgenDefinition.item_group -->
#### `ForestBiomeMapgenDefinition:item_group(value)` {#forestbiomemapgendefinition-item_group}

配置当前构建器的「物品分组」属性，并返回自身以便链式调用。

- **参数**
    - `value`（`string`，**必填**）：文本或 ID：「值」。
- **返回值**
    - `ForestBiomeMapgenDefinition`：字段。

<!-- ccb-lua-function:ForestBiomeMapgenDefinition.item_group_chance -->
#### `ForestBiomeMapgenDefinition:item_group_chance(value)` {#forestbiomemapgendefinition-item_group_chance}

配置当前构建器的「物品分组概率」属性，并返回自身以便链式调用。

- **参数**
    - `value`（`integer`，**必填**）：数值配置：「值」。
- **返回值**
    - `ForestBiomeMapgenDefinition`：字段。

<!-- ccb-lua-function:ForestBiomeMapgenDefinition.item_spawn_iterations -->
#### `ForestBiomeMapgenDefinition:item_spawn_iterations(value)` {#forestbiomemapgendefinition-item_spawn_iterations}

配置当前构建器的「物品生成 iterations」属性，并返回自身以便链式调用。

- **参数**
    - `value`（`integer`，**必填**）：数值配置：「值」。
- **返回值**
    - `ForestBiomeMapgenDefinition`：字段。

<!-- ccb-lua-function:ForestBiomeMapgenDefinition.sparseness_adjacency_factor -->
#### `ForestBiomeMapgenDefinition:sparseness_adjacency_factor(value)` {#forestbiomemapgendefinition-sparseness_adjacency_factor}

配置当前构建器的「sparseness adjacency 系数」属性，并返回自身以便链式调用。

- **参数**
    - `value`（`integer`，**必填**）：数值配置：「值」。
- **返回值**
    - `ForestBiomeMapgenDefinition`：字段。

<!-- ccb-lua-function:ForestBiomeMapgenDefinition.terrain -->
#### `ForestBiomeMapgenDefinition:terrain(value)` {#forestbiomemapgendefinition-terrain}

配置当前构建器的「地形」属性，并返回自身以便链式调用。

- **参数**
    - `value`（`string`，**必填**）：文本或 ID：「值」。
- **返回值**
    - `ForestBiomeMapgenDefinition`：字段。

<!-- ccb-lua-function:ForestBiomeMapgenDefinition.terrain_furniture -->
#### `ForestBiomeMapgenDefinition:terrain_furniture(ter_id, chance, furniture_table)` {#forestbiomemapgendefinition-terrain_furniture}

配置当前构建器的「地形家具」属性，并返回自身以便链式调用。

- **参数**
    - `ter_id`（`string|table<string, {chance: integer, furniture: PlatformWeightedEntry[]}>`，**必填**）：选项取值：「ter ID」。
    - `chance`（`integer`，可选）：数值配置：「概率」。
    - `furniture_table`（`PlatformWeightedEntry[]`，可选）：列表数组：「家具表」。
- **返回值**
    - `ForestBiomeMapgenDefinition`：字段。

<!-- ccb-lua-function:ForestBiomeMapgenDefinition.terrains -->
#### `ForestBiomeMapgenDefinition:terrains(table)` {#forestbiomemapgendefinition-terrains}

配置当前构建器的「terrains」属性，并返回自身以便链式调用。

- **参数**
    - `table`（`string[]`，**必填**）：列表数组：「表」。
- **返回值**
    - `ForestBiomeMapgenDefinition`：字段。

### ForestBiomeMapgenDefinitionOptions

<!-- ccb-lua-class:ForestBiomeMapgenDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6046</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6046)

配置「森林生物群系地图生成定义」时传入的选项表。

**字段 (9):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>sparseness_adjacency_factor?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「sparseness adjacency 系数」。 |
| <code>item_group?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「物品分组」。 |
| <code>item_group_chance?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「物品分组概率」。 |
| <code>item_spawn_iterations?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「物品生成 iterations」。 |
| <code>terrains?</code> | <code>string[]</code> | 列表数组（可选）：设置或读取「terrains」。 |
| <code>components?</code> | <code>string[]</code> | 列表数组（可选）：设置或读取「材料」。 |
| <code>groundcover?</code> | <code>PlatformWeightedEntry[]</code> | 列表数组（可选）：设置或读取「groundcover」。 |
| <code>terrain_furniture?</code> | <code>table&lt;string, {chance: integer, furniture: PlatformWeightedEntry[]}&gt;</code> | 映射配置表（可选）：设置或读取「地形家具」。 |

### FurnitureDefinition

<!-- ccb-lua-class:FurnitureDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4649</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4649)

「家具」的链式构建器对象。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (2):**

<!-- ccb-lua-function:FurnitureDefinition.flag -->
#### `FurnitureDefinition:flag(flag_id)` {#furnituredefinition-flag}

配置当前构建器的「标记」属性，并返回自身以便链式调用。

- **参数**
    - `flag_id`（`string`，**必填**）：文本或 ID：「标记 ID」。
- **返回值**
    - `FurnitureDefinition`：字段。

<!-- ccb-lua-function:FurnitureDefinition.on_examine -->
#### `FurnitureDefinition:on_examine(handler_id)` {#furnituredefinition-on_examine}

配置当前构建器的「在查看」属性，并返回自身以便链式调用。

- **参数**
    - `handler_id`（`string`，**必填**）：文本或 ID：「回调 ID」。
- **返回值**
    - `FurnitureDefinition`：字段。

### FurnitureDefinitionOptions

<!-- ccb-lua-class:FurnitureDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4622</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4622)

配置「家具定义」时传入的选项表。

**字段 (25):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name</code> | <code>string&#124;LocalizedText</code> | 显示名称（或稳定名称）。 |
| <code>description?</code> | <code>string&#124;LocalizedText</code> | 可读说明文字。 |
| <code>color</code> | <code>string</code> | 显示颜色名。 |
| <code>color_grading_mask?</code> | <code>CcbMapColorGradingMask</code> | 字段（可选）：设置或读取「颜色分级遮罩」。 |
| <code>symbol</code> | <code>string</code> | 在地图或列表中显示的单个字符符号（物品未填时默认 `?`）。 |
| <code>looks_like?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「looks like」。 |
| <code>coverage?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「覆盖率」。 |
| <code>move_cost_mod?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「移动消耗 Mod」。 |
| <code>required_str?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「必填字符串」。 |
| <code>light_emitted?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「光照 emitted」。 |
| <code>comfort?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「comfort」。 |
| <code>max_volume_ml?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「最大体积毫升」。 |
| <code>mass_grams?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「重量 grams」。 |
| <code>keg_capacity_ml?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「keg 容量毫升」。 |
| <code>transparent?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「透明」。 |
| <code>open?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「打开」。 |
| <code>close?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「关闭」。 |
| <code>lockpick_result?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「lockpick 结果」。 |
| <code>crafting_pseudo_item?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「制作 pseudo 物品」。 |
| <code>deployed_item?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「deployed 物品」。 |
| <code>builtin_examine?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「builtin 查看」。 |
| <code>surgery_skill_multiplier?</code> | <code>number</code> | 数值配置（可选）：设置或读取「surgery 技能倍率」。 |
| <code>bash?</code> | <code>TileBashOptions</code> | 字段（可选）：设置或读取「钝击」。 |
| <code>deconstruct_drops?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「deconstruct drops」。 |

### GateDefinition

<!-- ccb-lua-class:GateDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4710</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4710)

「gate」的链式构建器对象。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (1):**

<!-- ccb-lua-function:GateDefinition.wall -->
#### `GateDefinition:wall(terrain_id)` {#gatedefinition-wall}

配置当前构建器的「wall」属性，并返回自身以便链式调用。

- **参数**
    - `terrain_id`（`string`，**必填**）：文本或 ID：「地形 ID」。
- **返回值**
    - `GateDefinition`：字段。

### GateDefinitionOptions

<!-- ccb-lua-class:GateDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4699</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4699)

配置「gate 定义」时传入的选项表。

**字段 (9):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>door</code> | <code>string</code> | 文本或 ID：设置或读取「door」。 |
| <code>floor</code> | <code>string</code> | 文本或 ID：设置或读取「floor」。 |
| <code>pull_message?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「pull 消息」。 |
| <code>open_message?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「打开消息」。 |
| <code>close_message?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「关闭消息」。 |
| <code>fail_message?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「失败消息」。 |
| <code>moves?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「耗时」。 |
| <code>bashing_damage?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「bashing 伤害」。 |

### HarvestDefinition

<!-- ccb-lua-class:HarvestDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2396</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2396)

「收获」的链式构建器对象。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (3):**

<!-- ccb-lua-function:HarvestDefinition.drop -->
#### `HarvestDefinition:drop(options)` {#harvestdefinition-drop}

配置当前构建器的「丢弃」属性，并返回自身以便链式调用。

- **参数**
    - `options`（`HarvestDropOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `HarvestDefinition`：字段。

<!-- ccb-lua-function:HarvestDefinition.item_fault -->
#### `HarvestDefinition:item_fault(output, fault_id)` {#harvestdefinition-item_fault}

配置当前构建器的「物品故障」属性，并返回自身以便链式调用。

- **参数**
    - `output`（`string`，**必填**）：文本或 ID：「输出」。
    - `fault_id`（`string`，**必填**）：文本或 ID：「故障 ID」。
- **返回值**
    - `HarvestDefinition`：字段。

<!-- ccb-lua-function:HarvestDefinition.item_flag -->
#### `HarvestDefinition:item_flag(output, flag_id)` {#harvestdefinition-item_flag}

配置当前构建器的「物品标记」属性，并返回自身以便链式调用。

- **参数**
    - `output`（`string`，**必填**）：文本或 ID：「输出」。
    - `flag_id`（`string`，**必填**）：文本或 ID：「标记 ID」。
- **返回值**
    - `HarvestDefinition`：字段。

### HarvestDefinitionOptions

<!-- ccb-lua-class:HarvestDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2380</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2380)

配置「收获定义」时传入的选项表。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>message?</code> | <code>string</code> | 面向读者的说明文字。 |
| <code>leftovers?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「leftovers」。 |
| <code>butchery_requirements?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「屠宰材料需求」。 |

### HarvestDropTypeDefinition

<!-- ccb-lua-class:HarvestDropTypeDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2372</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2372)

「收获丢弃类型」的链式构建器对象。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (1):**

<!-- ccb-lua-function:HarvestDropTypeDefinition.skill -->
#### `HarvestDropTypeDefinition:skill(skill_id)` {#harvestdroptypedefinition-skill}

配置当前构建器的「技能」属性，并返回自身以便链式调用。

- **参数**
    - `skill_id`（`string`，**必填**）：文本或 ID：「技能 ID」。
- **返回值**
    - `HarvestDropTypeDefinition`：字段。

### HarvestDropTypeDefinitionOptions

<!-- ccb-lua-class:HarvestDropTypeDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2361</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2361)

配置「收获丢弃类型定义」时传入的选项表。

**字段 (9):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>field_dress_success?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「场 dress 成功」。 |
| <code>field_dress_failure?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「场 dress failure」。 |
| <code>butcher_success?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「butcher 成功」。 |
| <code>butcher_failure?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「butcher failure」。 |
| <code>dissect_success?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「dissect 成功」。 |
| <code>dissect_failure?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「dissect failure」。 |
| <code>item_group?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「物品分组」。 |
| <code>dissect_only?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「dissect 仅」。 |

### HelpTopicDefinition

<!-- ccb-lua-class:HelpTopicDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4163</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4163)

「help 对话主题」的链式构建器对象。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (1):**

<!-- ccb-lua-function:HelpTopicDefinition.paragraph -->
#### `HelpTopicDefinition:paragraph(text)` {#helptopicdefinition-paragraph}

配置当前构建器的「paragraph」属性，并返回自身以便链式调用。

- **参数**
    - `text`（`string|LocalizedText`，**必填**）：可翻译文本：「文本」。
- **返回值**
    - `HelpTopicDefinition`：字段。

### HelpTopicDefinitionOptions

<!-- ccb-lua-class:HelpTopicDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4158</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4158)

配置「help 对话主题定义」时传入的选项表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>title</code> | <code>string&#124;LocalizedText</code> | 可翻译文本：设置或读取「标题」。 |
| <code>order?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「顺序」。 |

### HitRangeDefinition

<!-- ccb-lua-class:HitRangeDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3502</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3502)

「hit 范围」的链式构建器对象。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>&#x27;global&#x27;</code> | 唯一标识 ID。 |

### HitRangeDefinitionOptions

<!-- ccb-lua-class:HitRangeDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3499</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3499)

配置「hit 范围定义」时传入的选项表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>even_good</code> | <code>integer[]</code> | 列表数组：设置或读取「even good」。 |

### ItemActionDefinition

<!-- ccb-lua-class:ItemActionDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2211</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2211)

用于描述「动作定义」的物品相关类型。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

### ItemActionDefinitionOptions

<!-- ccb-lua-class:ItemActionDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2207</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2207)

用于描述「动作定义选项」的物品相关类型。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | 显示名称（或稳定名称）。 |

### ItemAmmunitionDefinitionOptions

<!-- ccb-lua-class:ItemAmmunitionDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:1367</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L1367)

用于描述「弹药定义选项」的物品相关类型。

**字段 (7):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>type</code> | <code>string</code> | 文本或 ID：设置或读取「类型」。 |
| <code>count?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「数量」。 |
| <code>stack_size?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「stack 大小」。 |
| <code>damage?</code> | <code>ItemDamageEntry[]</code> | 列表数组（可选）：设置或读取「伤害」。 |
| <code>dispersion?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「dispersion」。 |
| <code>loudness?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「loudness」。 |
| <code>recovery_chance?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「recovery 概率」。 |

### ItemCategoryDefinition

<!-- ccb-lua-class:ItemCategoryDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6396</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6396)

用于描述「分类定义」的物品相关类型。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (1):**

<!-- ccb-lua-function:ItemCategoryDefinition.priority_zone -->
#### `ItemCategoryDefinition:priority_zone(zone_id, flags, filthy)` {#itemcategorydefinition-priority_zone}

配置当前构建器的「优先级区域」属性，并返回自身以便链式调用。

- **参数**
    - `zone_id`（`string`，**必填**）：文本或 ID：「区域 ID」。
    - `flags`（`string[]`，**必填**）：列表数组：「标记」。
    - `filthy`（`boolean`，可选）：布尔开关：「filthy」。
- **返回值**
    - `ItemCategoryDefinition`：字段。

### ItemCategoryDefinitionOptions

<!-- ccb-lua-class:ItemCategoryDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6388</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6388)

用于描述「分类定义选项」的物品相关类型。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>header?</code> | <code>string&#124;LocalizedText</code> | 可翻译文本（可选）：设置或读取「header」。 |
| <code>noun?</code> | <code>string&#124;LocalizedText</code> | 可翻译文本（可选）：设置或读取「noun」。 |
| <code>sort_rank?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「sort rank」。 |
| <code>spawn_rate?</code> | <code>number</code> | 数值配置（可选）：设置或读取「生成 rate」。 |
| <code>zone?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「区域」。 |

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

配置当前构建器的「激活状态效果」属性，并返回自身以便链式调用。

- **参数**
    - `options`（`ItemActivationEffectsOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `ItemDefinition`：字段。

<!-- ccb-lua-function:ItemDefinition.adjust_measurements -->
#### `ItemDefinition:adjust_measurements(changes)` {#itemdefinition-adjust_measurements}

配置当前构建器的「调整 measurements」属性，并返回自身以便链式调用。

- **参数**
    - `changes`（`ItemMeasurementChanges`，**必填**）：字段：「变更内容」。
- **返回值**
    - `ItemDefinition`：字段。

<!-- ccb-lua-function:ItemDefinition.adjust_melee_damage -->
#### `ItemDefinition:adjust_melee_damage(changes)` {#itemdefinition-adjust_melee_damage}

配置当前构建器的「调整近战伤害」属性，并返回自身以便链式调用。

- **参数**
    - `changes`（`ItemMeleeDamageChanges`，**必填**）：字段：「变更内容」。
- **返回值**
    - `ItemDefinition`：字段。

<!-- ccb-lua-function:ItemDefinition.adjust_quality -->
#### `ItemDefinition:adjust_quality(id, level_offset)` {#itemdefinition-adjust_quality}

配置当前构建器的「调整工具品质」属性，并返回自身以便链式调用。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
    - `level_offset`（`integer`，**必填**）：数值配置：「等级偏移」。
- **返回值**
    - `ItemDefinition`：字段。

<!-- ccb-lua-function:ItemDefinition.ammo_pocket -->
#### `ItemDefinition:ammo_pocket(ammo_type, capacity)` {#itemdefinition-ammo_pocket}

配置当前构建器的「弹药口袋」属性，并返回自身以便链式调用。

- **参数**
    - `ammo_type`（`string`，**必填**）：文本或 ID：「弹药类型」。
    - `capacity`（`integer`，**必填**）：数值配置：「容量」。
- **返回值**
    - `ItemDefinition`：字段。

<!-- ccb-lua-function:ItemDefinition.ammunition -->
#### `ItemDefinition:ammunition(options)` {#itemdefinition-ammunition}

配置当前构建器的「弹药」属性，并返回自身以便链式调用。

- **参数**
    - `options`（`ItemAmmunitionDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `ItemDefinition`：字段。

<!-- ccb-lua-function:ItemDefinition.armor -->
#### `ItemDefinition:armor(options)` {#itemdefinition-armor}

开启物品的护甲属性并设置保暖、最大穿戴件数等基础参数。

- **参数**
    - `options`（`ArmorDefinitionOptions`，可选）：可选配置表（`warmth` 默认 `0`）；整个表都可以省略。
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
    - `options`（`ArmorPortionDefinitionOptions`，**必填**）：部位防护表，`covers` 必填；累赘度、覆盖率、厚度和环境防护不填默认 `0`。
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

配置当前构建器的「assemble 弹药 belt」属性，并返回自身以便链式调用。

- **参数**
    - `belt`（`string`，**必填**）：文本或 ID：「belt」。
- **返回值**
    - `ItemDefinition`：字段。

<!-- ccb-lua-function:ItemDefinition.book -->
#### `ItemDefinition:book(options)` {#itemdefinition-book}

配置当前构建器的「书籍」属性，并返回自身以便链式调用。

- **参数**
    - `options`（`BookDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `ItemDefinition`：字段。

<!-- ccb-lua-function:ItemDefinition.capture_creature -->
#### `ItemDefinition:capture_creature(max_size)` {#itemdefinition-capture_creature}

配置当前构建器的「capture 生物」属性，并返回自身以便链式调用。

- **参数**
    - `max_size`（`'TINY'|'SMALL'|'MEDIUM'|'LARGE'|'HUGE'`，**必填**）：选项取值：「最大大小」。
- **返回值**
    - `ItemDefinition`：字段。

<!-- ccb-lua-function:ItemDefinition.cast_spell -->
#### `ItemDefinition:cast_spell(options)` {#itemdefinition-cast_spell}

配置当前构建器的「施放法术」属性，并返回自身以便链式调用。

- **参数**
    - `options`（`ItemSpellUseOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `ItemDefinition`：字段。

<!-- ccb-lua-function:ItemDefinition.cast_spell_on_expiry -->
#### `ItemDefinition:cast_spell_on_expiry(options)` {#itemdefinition-cast_spell_on_expiry}

配置当前构建器的「施放法术在 expiry」属性，并返回自身以便链式调用。

- **参数**
    - `options`（`ItemSpellUseOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `ItemDefinition`：字段。

<!-- ccb-lua-function:ItemDefinition.clear_flags -->
#### `ItemDefinition:clear_flags()` {#itemdefinition-clear_flags}

配置当前构建器的「清除标记」属性，并返回自身以便链式调用。

- **参数**
    - 无需传参
- **返回值**
    - `ItemDefinition`：字段。

<!-- ccb-lua-function:ItemDefinition.clear_melee_damage -->
#### `ItemDefinition:clear_melee_damage()` {#itemdefinition-clear_melee_damage}

配置当前构建器的「清除近战伤害」属性，并返回自身以便链式调用。

- **参数**
    - 无需传参
- **返回值**
    - `ItemDefinition`：字段。

<!-- ccb-lua-function:ItemDefinition.clear_mounted_charge -->
#### `ItemDefinition:clear_mounted_charge()` {#itemdefinition-clear_mounted_charge}

配置当前构建器的「清除骑乘中充能」属性，并返回自身以便链式调用。

- **参数**
    - 无需传参
- **返回值**
    - `ItemDefinition`：字段。

<!-- ccb-lua-function:ItemDefinition.clear_tick_actions -->
#### `ItemDefinition:clear_tick_actions()` {#itemdefinition-clear_tick_actions}

配置当前构建器的「清除结算动作」属性，并返回自身以便链式调用。

- **参数**
    - 无需传参
- **返回值**
    - `ItemDefinition`：字段。

<!-- ccb-lua-function:ItemDefinition.clear_use_actions -->
#### `ItemDefinition:clear_use_actions()` {#itemdefinition-clear_use_actions}

配置当前构建器的「清除使用动作」属性，并返回自身以便链式调用。

- **参数**
    - 无需传参
- **返回值**
    - `ItemDefinition`：字段。

<!-- ccb-lua-function:ItemDefinition.comestible -->
#### `ItemDefinition:comestible(options)` {#itemdefinition-comestible}

配置当前构建器的「食品」属性，并返回自身以便链式调用。

- **参数**
    - `options`（`ComestibleDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `ItemDefinition`：字段。

<!-- ccb-lua-function:ItemDefinition.conditional_names -->
#### `ItemDefinition:conditional_names(rules)` {#itemdefinition-conditional_names}

配置当前构建器的「条件 names」属性，并返回自身以便链式调用。

- **参数**
    - `rules`（`ItemConditionalName[]`，**必填**）：列表数组：「规则」。
- **返回值**
    - `ItemDefinition`：字段。

<!-- ccb-lua-function:ItemDefinition.container_pocket -->
#### `ItemDefinition:container_pocket(options)` {#itemdefinition-container_pocket}

给物品缝上一个储物口袋（按调用顺序追加）。

- **参数**
    - `options`（`ItemContainerPocketOptions`，**必填**）：口袋配置表，`max_volume_ml` 与 `max_weight_milligrams` 必填；`moves` 默认 `100`。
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

配置当前构建器的「deploy appliance」属性，并返回自身以便链式调用。

- **参数**
    - `base_item`（`string`，**必填**）：文本或 ID：「基础物品」。
- **返回值**
    - `ItemDefinition`：字段。

<!-- ccb-lua-function:ItemDefinition.deploy_furniture -->
#### `ItemDefinition:deploy_furniture(furniture_id)` {#itemdefinition-deploy_furniture}

配置当前构建器的「deploy 家具」属性，并返回自身以便链式调用。

- **参数**
    - `furniture_id`（`string`，**必填**）：文本或 ID：「家具 ID」。
- **返回值**
    - `ItemDefinition`：字段。

<!-- ccb-lua-function:ItemDefinition.deploy_monster -->
#### `ItemDefinition:deploy_monster(options)` {#itemdefinition-deploy_monster}

配置当前构建器的「deploy 怪物」属性，并返回自身以便链式调用。

- **参数**
    - `options`（`ItemMonsterDeploymentOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `ItemDefinition`：字段。

<!-- ccb-lua-function:ItemDefinition.fault -->
#### `ItemDefinition:fault(id, weight)` {#itemdefinition-fault}

配置当前构建器的「故障」属性，并返回自身以便链式调用。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
    - `weight`（`integer`，**必填**）：数值配置：「重量」。
- **返回值**
    - `ItemDefinition`：字段。

<!-- ccb-lua-function:ItemDefinition.fault_group -->
#### `ItemDefinition:fault_group(id, options)` {#itemdefinition-fault_group}

配置当前构建器的「故障分组」属性，并返回自身以便链式调用。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
    - `options`（`ItemFaultGroupOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `ItemDefinition`：字段。

<!-- ccb-lua-function:ItemDefinition.file_storage_pocket -->
#### `ItemDefinition:file_storage_pocket(options)` {#itemdefinition-file_storage_pocket}

给物品添加一个电子存储口袋。

- **参数**
    - `options`（`ItemFileStoragePocketOptions`，**必填**）：电子存储表，`memory_kb` 必填且不能为负数。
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

配置当前构建器的「firestarter」属性，并返回自身以便链式调用。

- **参数**
    - `options`（`ItemFirestarterOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `ItemDefinition`：字段。

<!-- ccb-lua-function:ItemDefinition.flag -->
#### `ItemDefinition:flag(id)` {#itemdefinition-flag}

配置当前构建器的「标记」属性，并返回自身以便链式调用。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `ItemDefinition`：字段。

<!-- ccb-lua-function:ItemDefinition.heal -->
#### `ItemDefinition:heal(options)` {#itemdefinition-heal}

配置当前构建器的「治疗」属性，并返回自身以便链式调用。

- **参数**
    - `options`（`ItemHealingOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `ItemDefinition`：字段。

<!-- ccb-lua-function:ItemDefinition.link_cable -->
#### `ItemDefinition:link_cable(options)` {#itemdefinition-link_cable}

配置当前构建器的「link cable」属性，并返回自身以便链式调用。

- **参数**
    - `options`（`ItemCableLinkOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `ItemDefinition`：字段。

<!-- ccb-lua-function:ItemDefinition.magazine_ammo -->
#### `ItemDefinition:magazine_ammo(ammo_type, capacity)` {#itemdefinition-magazine_ammo}

配置当前构建器的「弹匣弹药」属性，并返回自身以便链式调用。

- **参数**
    - `ammo_type`（`string`，**必填**）：文本或 ID：「弹药类型」。
    - `capacity`（`integer`，**必填**）：数值配置：「容量」。
- **返回值**
    - `ItemDefinition`：字段。

<!-- ccb-lua-function:ItemDefinition.magazine_capacity -->
#### `ItemDefinition:magazine_capacity(capacity)` {#itemdefinition-magazine_capacity}

配置当前构建器的「弹匣容量」属性，并返回自身以便链式调用。

- **参数**
    - `capacity`（`integer`，**必填**）：数值配置：「容量」。
- **返回值**
    - `ItemDefinition`：字段。

<!-- ccb-lua-function:ItemDefinition.magazine_pocket -->
#### `ItemDefinition:magazine_pocket(options)` {#itemdefinition-magazine_pocket}

给物品添加一个弹匣或弹药槽口袋。

- **参数**
    - `options`（`ItemMagazinePocketOptions`，**必填**）：弹匣口袋表，`ammo_capacities` 必填且至少含一种正整数弹药容量。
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

配置当前构建器的「弹匣 well」属性，并返回自身以便链式调用。

- **参数**
    - `options`（`MagazineWellDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `ItemDefinition`：字段。

<!-- ccb-lua-function:ItemDefinition.martial_arts_manual -->
#### `ItemDefinition:martial_arts_manual()` {#itemdefinition-martial_arts_manual}

配置当前构建器的「武术 arts manual」属性，并返回自身以便链式调用。

- **参数**
    - 无需传参
- **返回值**
    - `ItemDefinition`：字段。

<!-- ccb-lua-function:ItemDefinition.mass_grams -->
#### `ItemDefinition:mass_grams(grams)` {#itemdefinition-mass_grams}

设置物品重量（单位：克），必须为非负整数。

- **参数**
    - `grams`（`integer`，**必填**）：重量克数（`>= 0`）。
- **返回值**
    - 返回自身以便链式调用。

<!-- ccb-lua-function:ItemDefinition.mass_milligrams -->
#### `ItemDefinition:mass_milligrams(milligrams)` {#itemdefinition-mass_milligrams}

配置当前构建器的「重量毫克」属性，并返回自身以便链式调用。

- **参数**
    - `milligrams`（`integer`，**必填**）：数值配置：「毫克」。
- **返回值**
    - `ItemDefinition`：字段。

<!-- ccb-lua-function:ItemDefinition.material -->
#### `ItemDefinition:material(id, portions)` {#itemdefinition-material}

给物品添加一种材质及份数（可多次调用叠加复合材质）。

- **参数**
    - `id`（`string`，**必填**）：材质 ID（如 `"steel"`、`"cotton"`）。
    - `portions`（`integer`，**必填**）：材质份数（正整数）。
- **返回值**
    - 返回自身以便链式调用。

<!-- ccb-lua-function:ItemDefinition.melee_damage -->
#### `ItemDefinition:melee_damage(damage_type, amount)` {#itemdefinition-melee_damage}

配置当前构建器的「近战伤害」属性，并返回自身以便链式调用。

- **参数**
    - `damage_type`（`string`，**必填**）：文本或 ID：「伤害类型」。
    - `amount`（`number`，**必填**）：数值配置：「数量」。
- **返回值**
    - `ItemDefinition`：字段。

<!-- ccb-lua-function:ItemDefinition.message_on_use -->
#### `ItemDefinition:message_on_use(options)` {#itemdefinition-message_on_use}

配置当前构建器的「消息在使用」属性，并返回自身以便链式调用。

- **参数**
    - `options`（`ItemUseMessageOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `ItemDefinition`：字段。

<!-- ccb-lua-function:ItemDefinition.mounted_charge -->
#### `ItemDefinition:mounted_charge(options)` {#itemdefinition-mounted_charge}

配置当前构建器的「骑乘中充能」属性，并返回自身以便链式调用。

- **参数**
    - `options`（`ItemMountedChargeOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `ItemDefinition`：字段。

<!-- ccb-lua-function:ItemDefinition.music_on_tick -->
#### `ItemDefinition:music_on_tick(options)` {#itemdefinition-music_on_tick}

配置当前构建器的「音乐在结算」属性，并返回自身以便链式调用。

- **参数**
    - `options`（`ItemTickMusicOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `ItemDefinition`：字段。

<!-- ccb-lua-function:ItemDefinition.native_on_expiry -->
#### `ItemDefinition:native_on_expiry(action)` {#itemdefinition-native_on_expiry}

配置当前构建器的「原生在 expiry」属性，并返回自身以便链式调用。

- **参数**
    - `action`（`string`，**必填**）：文本或 ID：「动作」。
- **返回值**
    - `ItemDefinition`：字段。

<!-- ccb-lua-function:ItemDefinition.native_on_tick -->
#### `ItemDefinition:native_on_tick(action)` {#itemdefinition-native_on_tick}

配置当前构建器的「原生在结算」属性，并返回自身以便链式调用。

- **参数**
    - `action`（`string`，**必填**）：文本或 ID：「动作」。
- **返回值**
    - `ItemDefinition`：字段。

<!-- ccb-lua-function:ItemDefinition.native_use -->
#### `ItemDefinition:native_use(action)` {#itemdefinition-native_use}

配置当前构建器的「原生使用」属性，并返回自身以便链式调用。

- **参数**
    - `action`（`string`，**必填**）：文本或 ID：「动作」。
- **返回值**
    - `ItemDefinition`：字段。

<!-- ccb-lua-function:ItemDefinition.on_consume -->
#### `ItemDefinition:on_consume(handler_id, label)` {#itemdefinition-on_consume}

配置当前构建器的「在消耗」属性，并返回自身以便链式调用。

- **参数**
    - `handler_id`（`string`，**必填**）：文本或 ID：「回调 ID」。
    - `label`（`string`，可选）：文本或 ID：「标签」。
- **返回值**
    - `ItemDefinition`：字段。

<!-- ccb-lua-function:ItemDefinition.on_tick -->
#### `ItemDefinition:on_tick(handler_id)` {#itemdefinition-on_tick}

配置当前构建器的「在结算」属性，并返回自身以便链式调用。

- **参数**
    - `handler_id`（`string`，**必填**）：文本或 ID：「回调 ID」。
- **返回值**
    - `ItemDefinition`：字段。

<!-- ccb-lua-function:ItemDefinition.on_use -->
#### `ItemDefinition:on_use(handler_id, label, description, options)` {#itemdefinition-on_use}

绑定玩家使用该物品时执行的 Lua 回调函数。

- **参数**
    - `handler_id`（`string`，**必填**）：已通过 `ccb.runtime.handler` 注册的回调 ID，不能为空字符串。
    - `label`（`string|LocalizedText`，可选）：动作菜单里显示的按钮文字；不填时默认直接显示 `handler_id`。
    - `description`（`string|LocalizedText`，可选）：可选的动作说明文字。
    - `options`（`ItemUseActionOptions`，可选）：可选扩展选项表（例如自定义动作 ID）。
- **返回值**
    - 返回当前 `ItemDefinition` 自身，方便继续链式调用。
- **常见用法**（给物品绑定点击使用回调）

  ```lua
  charm:on_use("use_cleanwater_charm", "听听护身符的声音")
  ```

<!-- ccb-lua-function:ItemDefinition.passive_enchantment -->
#### `ItemDefinition:passive_enchantment(enchantment_id)` {#itemdefinition-passive_enchantment}

配置当前构建器的「passive 附魔」属性，并返回自身以便链式调用。

- **参数**
    - `enchantment_id`（`string`，**必填**）：文本或 ID：「附魔 ID」。
- **返回值**
    - `ItemDefinition`：字段。

<!-- ccb-lua-function:ItemDefinition.place_trap -->
#### `ItemDefinition:place_trap(options)` {#itemdefinition-place_trap}

配置当前构建器的「地点陷阱」属性，并返回自身以便链式调用。

- **参数**
    - `options`（`ItemTrapPlacementOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `ItemDefinition`：字段。

<!-- ccb-lua-function:ItemDefinition.play_instrument -->
#### `ItemDefinition:play_instrument()` {#itemdefinition-play_instrument}

配置当前构建器的「播放 instrument」属性，并返回自身以便链式调用。

- **参数**
    - 无需传参
- **返回值**
    - `ItemDefinition`：字段。

<!-- ccb-lua-function:ItemDefinition.price_cents -->
#### `ItemDefinition:price_cents(cents)` {#itemdefinition-price_cents}

设置物品灾前价格（单位：美分），必须为非负整数。

- **参数**
    - `cents`（`integer`，**必填**）：价格美分数（`>= 0`）。
- **返回值**
    - 返回自身以便链式调用。

<!-- ccb-lua-function:ItemDefinition.price_postapoc_cents -->
#### `ItemDefinition:price_postapoc_cents(cents)` {#itemdefinition-price_postapoc_cents}

配置当前构建器的「价格 postapoc cents」属性，并返回自身以便链式调用。

- **参数**
    - `cents`（`integer`，**必填**）：数值配置：「cents」。
- **返回值**
    - `ItemDefinition`：字段。

<!-- ccb-lua-function:ItemDefinition.quality -->
#### `ItemDefinition:quality(id, level, speed)` {#itemdefinition-quality}

给物品赋予工具品质（例如 3 级切割 `"CUT"`）。

- **参数**
    - `id`（`string`，**必填**）：工具品质 ID。
    - `level`（`integer`，**必填**）：品质等级整数。
    - `speed`（`number`，可选）：可选的作业速度倍率，不填时默认 `1.0`。
- **返回值**
    - 返回自身以便链式调用。
- **常见用法**（赋予物品 3 级切割工具品质）

  ```lua
  tool:quality("CUT", 3)      -- speed 默认 1.0
  tool:quality("SAW_M", 1, 1.2)
  ```

<!-- ccb-lua-function:ItemDefinition.replace_material -->
#### `ItemDefinition:replace_material(original, replacement)` {#itemdefinition-replace_material}

配置当前构建器的「替换材质」属性，并返回自身以便链式调用。

- **参数**
    - `original`（`string`，**必填**）：文本或 ID：「original」。
    - `replacement`（`string`，**必填**）：文本或 ID：「replacement」。
- **返回值**
    - `ItemDefinition`：字段。

<!-- ccb-lua-function:ItemDefinition.reveal_map -->
#### `ItemDefinition:reveal_map(options)` {#itemdefinition-reveal_map}

配置当前构建器的「reveal 地图」属性，并返回自身以便链式调用。

- **参数**
    - `options`（`ItemMapRevealOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `ItemDefinition`：字段。

<!-- ccb-lua-function:ItemDefinition.sound_on_tick -->
#### `ItemDefinition:sound_on_tick(options)` {#itemdefinition-sound_on_tick}

配置当前构建器的「音效在结算」属性，并返回自身以便链式调用。

- **参数**
    - `options`（`ItemTickSoundOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `ItemDefinition`：字段。

<!-- ccb-lua-function:ItemDefinition.teach_spells -->
#### `ItemDefinition:teach_spells(spells)` {#itemdefinition-teach_spells}

配置当前构建器的「teach 法术」属性，并返回自身以便链式调用。

- **参数**
    - `spells`（`string[]`，**必填**）：列表数组：「法术」。
- **返回值**
    - `ItemDefinition`：字段。

<!-- ccb-lua-function:ItemDefinition.throw_correction -->
#### `ItemDefinition:throw_correction(options)` {#itemdefinition-throw_correction}

配置当前构建器的「投掷 correction」属性，并返回自身以便链式调用。

- **参数**
    - `options`（`ItemThrowCorrection`，可选）：字段：「选项」。
- **返回值**
    - `ItemDefinition`：字段。

<!-- ccb-lua-function:ItemDefinition.throwing_damage -->
#### `ItemDefinition:throwing_damage(entries)` {#itemdefinition-throwing_damage}

配置当前构建器的「throwing 伤害」属性，并返回自身以便链式调用。

- **参数**
    - `entries`（`ItemDamageEntry[]`，**必填**）：列表数组：「条目」。
- **返回值**
    - `ItemDefinition`：字段。

<!-- ccb-lua-function:ItemDefinition.tool -->
#### `ItemDefinition:tool(options)` {#itemdefinition-tool}

配置当前构建器的「工具」属性，并返回自身以便链式调用。

- **参数**
    - `options`（`ToolDefinitionOptions`，可选）：字段：「选项」。
- **返回值**
    - `ItemDefinition`：字段。

<!-- ccb-lua-function:ItemDefinition.transform_into -->
#### `ItemDefinition:transform_into(result)` {#itemdefinition-transform_into}

配置当前构建器的「变形 into」属性，并返回自身以便链式调用。

- **参数**
    - `result`（`ItemTransformationOptions`，**必填**）：字段：「结果」。
- **返回值**
    - `ItemDefinition`：字段。

<!-- ccb-lua-function:ItemDefinition.transform_on_tick -->
#### `ItemDefinition:transform_on_tick(options)` {#itemdefinition-transform_on_tick}

配置当前构建器的「变形在结算」属性，并返回自身以便链式调用。

- **参数**
    - `options`（`ItemUseTransformationOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `ItemDefinition`：字段。

<!-- ccb-lua-function:ItemDefinition.transform_on_use -->
#### `ItemDefinition:transform_on_use(options)` {#itemdefinition-transform_on_use}

配置当前构建器的「变形在使用」属性，并返回自身以便链式调用。

- **参数**
    - `options`（`ItemUseTransformationOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `ItemDefinition`：字段。

<!-- ccb-lua-function:ItemDefinition.variants -->
#### `ItemDefinition:variants(variants)` {#itemdefinition-variants}

配置当前构建器的「variants」属性，并返回自身以便链式调用。

- **参数**
    - `variants`（`ItemVariantDefinitionOptions[]`，**必填**）：列表数组：「variants」。
- **返回值**
    - `ItemDefinition`：字段。

<!-- ccb-lua-function:ItemDefinition.vitamin -->
#### `ItemDefinition:vitamin(vitamin_id, amount)` {#itemdefinition-vitamin}

配置当前构建器的「维生素」属性，并返回自身以便链式调用。

- **参数**
    - `vitamin_id`（`string`，**必填**）：文本或 ID：「维生素 ID」。
    - `amount`（`integer`，**必填**）：数值配置：「数量」。
- **返回值**
    - `ItemDefinition`：字段。

<!-- ccb-lua-function:ItemDefinition.volume_ml -->
#### `ItemDefinition:volume_ml(milliliters)` {#itemdefinition-volume_ml}

设置物品体积（单位：毫升），必须为非负整数。

- **参数**
    - `milliliters`（`integer`，**必填**）：数值配置：「milliliters」。
- **返回值**
    - 返回自身以便链式调用。

### ItemDefinitionOptions

<!-- ccb-lua-class:ItemDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:1125</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L1125)

新建物品时的基础配置表（`id` 必填，`symbol` 默认 `?`，`name` 省略时取 `id`）。

**字段 (48):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>abstract?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「abstract」。 |
| <code>copy_from?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「复制起始」。 |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | 显示名称（或稳定名称）。 |
| <code>description?</code> | <code>string&#124;LocalizedText</code> | 可读说明文字。 |
| <code>symbol?</code> | <code>string</code> | 在地图或列表中显示的单个字符符号（物品未填时默认 `?`）。 |
| <code>color?</code> | <code>string</code> | 显示颜色名。 |
| <code>color_grading_mask?</code> | <code>CcbColorGradingMask</code> | 字段（可选）：设置或读取「颜色分级遮罩」。 |
| <code>category?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「分类」。 |
| <code>looks_like?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「looks like」。 |
| <code>ascii_picture?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「字符画 picture」。 |
| <code>snippet_category?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「文本片段分类」。 |
| <code>variant_kind?</code> | <code>&#x27;generic&#x27;&#124;&#x27;gun&#x27;&#124;&#x27;drug&#x27;</code> | 选项取值（可选）：设置或读取「variant 类型」。 |
| <code>melee_to_hit?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「近战到 hit」。 |
| <code>melee_accuracy?</code> | <code>ItemMeleeAccuracyOptions</code> | 字段（可选）：设置或读取「近战 accuracy」。 |
| <code>electronic_size_kb?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「electronic 大小 kb」。 |
| <code>countdown_turns?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「countdown 回合数」。 |
| <code>stackable?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「stackable」。 |
| <code>stack_size?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「stack 大小」。 |
| <code>light?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「光照」。 |
| <code>max_worn?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「最大 worn」。 |
| <code>insulation?</code> | <code>number</code> | 数值配置（可选）：设置或读取「隔热」。 |
| <code>display_type?</code> | <code>&#x27;DEFAULT&#x27;&#124;&#x27;BY_WEIGHT&#x27;&#124;&#x27;BY_VOLUME&#x27;&#124;&#x27;BY_LENGTH&#x27;</code> | 选项取值（可选）：设置或读取「显示类型」。 |
| <code>phase?</code> | <code>&#x27;null&#x27;&#124;&#x27;solid&#x27;&#124;&#x27;liquid&#x27;&#124;&#x27;gas&#x27;&#124;&#x27;plasma&#x27;</code> | 选项取值（可选）：设置或读取「阶段」。 |
| <code>fall_damage_reduction?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「fall 伤害 reduction」。 |
| <code>repair_like?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「repair like」。 |
| <code>source_monster?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「来源怪物」。 |
| <code>capture_capacity?</code> | <code>&#x27;TINY&#x27;&#124;&#x27;SMALL&#x27;&#124;&#x27;MEDIUM&#x27;&#124;&#x27;LARGE&#x27;&#124;&#x27;HUGE&#x27;</code> | 选项取值（可选）：设置或读取「capture 容量」。 |
| <code>field_emissions?</code> | <code>string[]</code> | 列表数组（可选）：设置或读取「场 emissions」。 |
| <code>repair_materials?</code> | <code>string[]</code> | 列表数组（可选）：设置或读取「repair 材质」。 |
| <code>expand_snippets?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「展开文本片段」。 |
| <code>techniques?</code> | <code>string[]</code> | 列表数组（可选）：设置或读取「techniques」。 |
| <code>remove_techniques?</code> | <code>string[]</code> | 列表数组（可选）：设置或读取「移除 techniques」。 |
| <code>weapon_categories?</code> | <code>string[]</code> | 列表数组（可选）：设置或读取「武器分类」。 |
| <code>replace_qualities?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「替换 qualities」。 |
| <code>charged_qualities?</code> | <code>ItemChargedQualityOptions[]</code> | 列表数组（可选）：设置或读取「charged qualities」。 |
| <code>remove_qualities?</code> | <code>string[]</code> | 列表数组（可选）：设置或读取「移除 qualities」。 |
| <code>replace_pockets?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「替换 pockets」。 |
| <code>minimum_skills?</code> | <code>table&lt;string, integer&gt;</code> | 映射配置表（可选）：设置或读取「最小技能」。 |
| <code>throwing_recovery_chance?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「throwing recovery 概率」。 |
| <code>default_container?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「默认容器」。 |
| <code>mass_grams?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「重量 grams」。 |
| <code>mass_milligrams?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「重量毫克」。 |
| <code>volume_ml?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「体积毫升」。 |
| <code>longest_side_mm?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「longest side 毫米」。 |
| <code>price_cents?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「价格 cents」。 |
| <code>price_postapoc_cents?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「价格 postapoc cents」。 |
| <code>magazine_capacity?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「弹匣容量」。 |

### ItemGroupDefinition

<!-- ccb-lua-class:ItemGroupDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2812</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2812)

用于描述「分组定义」的物品相关类型。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (3):**

<!-- ccb-lua-function:ItemGroupDefinition.entry -->
#### `ItemGroupDefinition:entry(options)` {#itemgroupdefinition-entry}

配置当前构建器的「条目」属性，并返回自身以便链式调用。

- **参数**
    - `options`（`ItemGroupEntryOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `ItemGroupDefinition`：字段。

<!-- ccb-lua-function:ItemGroupDefinition.group -->
#### `ItemGroupDefinition:group(group_id, probability)` {#itemgroupdefinition-group}

配置当前构建器的「分组」属性，并返回自身以便链式调用。

- **参数**
    - `group_id`（`string`，**必填**）：文本或 ID：「分组 ID」。
    - `probability`（`integer`，可选）：数值配置：「probability」。
- **返回值**
    - `ItemGroupDefinition`：字段。

<!-- ccb-lua-function:ItemGroupDefinition.item -->
#### `ItemGroupDefinition:item(item_id, probability, variant)` {#itemgroupdefinition-item}

配置当前构建器的「物品」属性，并返回自身以便链式调用。

- **参数**
    - `item_id`（`string`，**必填**）：文本或 ID：「物品 ID」。
    - `probability`（`integer`，可选）：数值配置：「probability」。
    - `variant`（`string`，可选）：文本或 ID：「variant」。
- **返回值**
    - `ItemGroupDefinition`：字段。

### ItemGroupDefinitionOptions

<!-- ccb-lua-class:ItemGroupDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2802</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2802)

用于描述「分组定义选项」的物品相关类型。

**字段 (8):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>kind?</code> | <code>&#x27;distribution&#x27;&#124;&#x27;collection&#x27;</code> | 选项取值（可选）：设置或读取「类型」。 |
| <code>with_ammo?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「带弹药」。 |
| <code>with_magazine?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「带弹匣」。 |
| <code>container?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「容器」。 |
| <code>container_variant?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「容器 variant」。 |
| <code>overflow?</code> | <code>&#x27;none&#x27;&#124;&#x27;spill&#x27;&#124;&#x27;discard&#x27;</code> | 选项取值（可选）：设置或读取「溢出」。 |
| <code>sealed?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「密封」。 |

### ItemMigrationDefinition

<!-- ccb-lua-class:ItemMigrationDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4911</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4911)

用于描述「迁移定义」的物品相关类型。

### ItemMigrationDefinitionOptions

<!-- ccb-lua-class:ItemMigrationDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4900</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4900)

用于描述「迁移定义选项」的物品相关类型。

**字段 (9):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>from</code> | <code>string&#124;string[]</code> | 列表数组：设置或读取「起始」。 |
| <code>to</code> | <code>string</code> | 文本或 ID：设置或读取「到」。 |
| <code>from_variant?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「起始 variant」。 |
| <code>variant?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「variant」。 |
| <code>flags?</code> | <code>string[]</code> | 列表数组（可选）：设置或读取「标记」。 |
| <code>charges?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「充能次数」。 |
| <code>contents?</code> | <code>ItemMigrationContentOptions[]</code> | 列表数组（可选）：设置或读取「内容」。 |
| <code>sealed?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「密封」。 |
| <code>reset_item_vars?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「重置物品 vars」。 |

### ItemVariantDefinitionOptions

<!-- ccb-lua-class:ItemVariantDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:1340</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L1340)

用于描述「variant 定义选项」的物品相关类型。

**字段 (9):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | 显示名称（或稳定名称）。 |
| <code>description?</code> | <code>string&#124;LocalizedText</code> | 可读说明文字。 |
| <code>symbol?</code> | <code>string</code> | 在地图或列表中显示的单个字符符号（物品未填时默认 `?`）。 |
| <code>color?</code> | <code>string</code> | 显示颜色名。 |
| <code>ascii_picture?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「字符画 picture」。 |
| <code>weight?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「重量」。 |
| <code>append?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「追加」。 |
| <code>expand_snippets?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「展开文本片段」。 |

### JsonFlagDefinition

<!-- ccb-lua-class:JsonFlagDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6248</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6248)

「json 标记」的链式构建器对象。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (1):**

<!-- ccb-lua-function:JsonFlagDefinition.conflicts_with -->
#### `JsonFlagDefinition:conflicts_with(flag_id)` {#jsonflagdefinition-conflicts_with}

配置当前构建器的「conflicts 带」属性，并返回自身以便链式调用。

- **参数**
    - `flag_id`（`string`，**必填**）：文本或 ID：「标记 ID」。
- **返回值**
    - `JsonFlagDefinition`：字段。

### JsonFlagDefinitionOptions

<!-- ccb-lua-class:JsonFlagDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6236</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6236)

配置「json 标记定义」时传入的选项表。

**字段 (10):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>info?</code> | <code>string&#124;LocalizedText</code> | 可翻译文本（可选）：设置或读取「信息」。 |
| <code>restriction?</code> | <code>string&#124;LocalizedText</code> | 可翻译文本（可选）：设置或读取「restriction」。 |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | 显示名称（或稳定名称）。 |
| <code>item_prefix?</code> | <code>string&#124;LocalizedText</code> | 可翻译文本（可选）：设置或读取「物品前缀」。 |
| <code>item_suffix?</code> | <code>string&#124;LocalizedText</code> | 可翻译文本（可选）：设置或读取「物品 suffix」。 |
| <code>requires_flag?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「需要标记」。 |
| <code>taste_modifier?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「taste 修正值」。 |
| <code>inherit?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「inherit」。 |
| <code>craft_inherit?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「制作 inherit」。 |

### LimbScoreDefinition

<!-- ccb-lua-class:LimbScoreDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3495</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3495)

「limb 得分」的链式构建器对象。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

### LimbScoreDefinitionOptions

<!-- ccb-lua-class:LimbScoreDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3489</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3489)

配置「limb 得分定义」时传入的选项表。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name?</code> | <code>string</code> | 显示名称（或稳定名称）。 |
| <code>affected_by_wounds?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「affected 按伤口」。 |
| <code>affected_by_encumbrance?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「affected 按累赘度」。 |

### MagazineWellDefinitionOptions

<!-- ccb-lua-class:MagazineWellDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:1823</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L1823) · **继承:** [<code>ItemSizedPocketOptions</code>](class-index.md#itemsizedpocketoptions)

配置「弹匣 well 定义」时传入的选项表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>flags?</code> | <code>string[]</code> | 列表数组（可选）：设置或读取「标记」。 |

### MagicTypeDefinition

<!-- ccb-lua-class:MagicTypeDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4983</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4983)

「魔法类型」的链式构建器对象。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (7):**

<!-- ccb-lua-function:MagicTypeDefinition.cannot_cast_when -->
#### `MagicTypeDefinition:cannot_cast_when(flag_id)` {#magictypedefinition-cannot_cast_when}

配置当前构建器的「cannot 施放条件」属性，并返回自身以便链式调用。

- **参数**
    - `flag_id`（`string`，**必填**）：文本或 ID：「标记 ID」。
- **返回值**
    - `MagicTypeDefinition`：字段。

<!-- ccb-lua-function:MagicTypeDefinition.casting_experience -->
#### `MagicTypeDefinition:casting_experience(handler_id)` {#magictypedefinition-casting_experience}

配置当前构建器的「casting experience」属性，并返回自身以便链式调用。

- **参数**
    - `handler_id`（`string`，**必填**）：文本或 ID：「回调 ID」。
- **返回值**
    - `MagicTypeDefinition`：字段。

<!-- ccb-lua-function:MagicTypeDefinition.failure_chance -->
#### `MagicTypeDefinition:failure_chance(handler_id)` {#magictypedefinition-failure_chance}

配置当前构建器的「failure 概率」属性，并返回自身以便链式调用。

- **参数**
    - `handler_id`（`string`，**必填**）：文本或 ID：「回调 ID」。
- **返回值**
    - `MagicTypeDefinition`：字段。

<!-- ccb-lua-function:MagicTypeDefinition.failure_cost -->
#### `MagicTypeDefinition:failure_cost(handler_id)` {#magictypedefinition-failure_cost}

配置当前构建器的「failure 消耗」属性，并返回自身以便链式调用。

- **参数**
    - `handler_id`（`string`，**必填**）：文本或 ID：「回调 ID」。
- **返回值**
    - `MagicTypeDefinition`：字段。

<!-- ccb-lua-function:MagicTypeDefinition.failure_experience -->
#### `MagicTypeDefinition:failure_experience(handler_id)` {#magictypedefinition-failure_experience}

配置当前构建器的「failure experience」属性，并返回自身以便链式调用。

- **参数**
    - `handler_id`（`string`，**必填**）：文本或 ID：「回调 ID」。
- **返回值**
    - `MagicTypeDefinition`：字段。

<!-- ccb-lua-function:MagicTypeDefinition.on_failure -->
#### `MagicTypeDefinition:on_failure(handler_id)` {#magictypedefinition-on_failure}

配置当前构建器的「在 failure」属性，并返回自身以便链式调用。

- **参数**
    - `handler_id`（`string`，**必填**）：文本或 ID：「回调 ID」。
- **返回值**
    - `MagicTypeDefinition`：字段。

<!-- ccb-lua-function:MagicTypeDefinition.progression -->
#### `MagicTypeDefinition:progression(level_for_experience_handler, experience_for_level_handler)` {#magictypedefinition-progression}

配置当前构建器的「进度」属性，并返回自身以便链式调用。

- **参数**
    - `level_for_experience_handler`（`string`，**必填**）：文本或 ID：「等级对应 experience 回调」。
    - `experience_for_level_handler`（`string`，**必填**）：文本或 ID：「experience 对应等级回调」。
- **返回值**
    - `MagicTypeDefinition`：字段。

### MagicTypeDefinitionOptions

<!-- ccb-lua-class:MagicTypeDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4973</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4973)

配置「魔法类型定义」时传入的选项表。

**字段 (8):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>energy?</code> | <code>&#x27;hp&#x27;&#124;&#x27;mana&#x27;&#124;&#x27;stamina&#x27;&#124;&#x27;bionic&#x27;&#124;&#x27;vitamin&#x27;&#124;&#x27;none&#x27;</code> | 选项取值（可选）：设置或读取「能量」。 |
| <code>vitamin?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「维生素」。 |
| <code>energy_color?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「能量颜色」。 |
| <code>cannot_cast_message?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「cannot 施放消息」。 |
| <code>max_book_level?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「最大书籍等级」。 |
| <code>failure_cost_fraction?</code> | <code>number</code> | 数值配置（可选）：设置或读取「failure 消耗 fraction」。 |
| <code>failure_experience_fraction?</code> | <code>number</code> | 数值配置（可选）：设置或读取「failure experience fraction」。 |

### MapExtraCollectionDefinition

<!-- ccb-lua-class:MapExtraCollectionDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3604</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3604)

用于描述「额外 collection 定义」的地图相关类型。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (1):**

<!-- ccb-lua-function:MapExtraCollectionDefinition.extra -->
#### `MapExtraCollectionDefinition:extra(map_extra_id, weight)` {#mapextracollectiondefinition-extra}

配置当前构建器的「额外」属性，并返回自身以便链式调用。

- **参数**
    - `map_extra_id`（`string`，**必填**）：文本或 ID：「地图额外 ID」。
    - `weight`（`integer`，**必填**）：数值配置：「重量」。
- **返回值**
    - `MapExtraCollectionDefinition`：字段。

### MapExtraCollectionDefinitionOptions

<!-- ccb-lua-class:MapExtraCollectionDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3600</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3600)

用于描述「额外 collection 定义选项」的地图相关类型。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>chance?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「概率」。 |

### MapExtraDefinition

<!-- ccb-lua-class:MapExtraDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4841</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4841)

用于描述「额外定义」的地图相关类型。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (1):**

<!-- ccb-lua-function:MapExtraDefinition.flag -->
#### `MapExtraDefinition:flag(flag_id)` {#mapextradefinition-flag}

配置当前构建器的「标记」属性，并返回自身以便链式调用。

- **参数**
    - `flag_id`（`string`，**必填**）：文本或 ID：「标记 ID」。
- **返回值**
    - `MapExtraDefinition`：字段。

### MapExtraDefinitionOptions

<!-- ccb-lua-class:MapExtraDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4830</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4830)

用于描述「额外定义选项」的地图相关类型。

**字段 (9):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name</code> | <code>string&#124;LocalizedText</code> | 显示名称（或稳定名称）。 |
| <code>description?</code> | <code>string&#124;LocalizedText</code> | 可读说明文字。 |
| <code>generator_id?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「生成器 ID」。 |
| <code>generator_method?</code> | <code>&#x27;null&#x27;&#124;&#x27;map_extra_function&#x27;&#124;&#x27;mapgen&#x27;&#124;&#x27;update_mapgen&#x27;</code> | 选项取值（可选）：设置或读取「生成器方法」。 |
| <code>autonote_visibility?</code> | <code>&#x27;none&#x27;&#124;&#x27;always&#x27;&#124;&#x27;vague&#x27;&#124;&#x27;outlines&#x27;&#124;&#x27;details&#x27;&#124;&#x27;full&#x27;&#124;&#x27;same_tile&#x27;</code> | 选项取值（可选）：设置或读取「autonote visibility」。 |
| <code>z_levels?</code> | <code>integer[]</code> | 列表数组（可选）：设置或读取「z 等级」。 |
| <code>symbol?</code> | <code>string</code> | 在地图或列表中显示的单个字符符号（物品未填时默认 `?`）。 |
| <code>color?</code> | <code>string</code> | 显示颜色名。 |

### MapTileToken

<!-- ccb-lua-class:MapTileToken -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:508</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L508)

用于描述「方格令牌」的地图相关类型。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>position</code> | <code>TripointCoord</code> | 三维地图坐标：设置或读取「坐标」。 |
| <code>runtime_generation</code> | <code>integer</code> | 数值配置：设置或读取「运行时世代」。 |
| <code>world_generation</code> | <code>integer</code> | 数值配置：设置或读取「世界世代」。 |
| <code>owner_generation</code> | <code>integer</code> | 数值配置：设置或读取「所属方世代」。 |
| <code>is_valid</code> | <code>fun(self: MapTileToken): boolean</code> | 回调函数：设置或读取「是否是否有效」。 |

### MapgenTransactionFootprint

<!-- ccb-lua-class:MapgenTransactionFootprint -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:13863</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13863)

用于描述「gen transaction footprint」的地图相关类型。

**字段 (7):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>min_submap_x</code> | <code>integer</code> | 数值配置：设置或读取「最小 submap x」。 |
| <code>max_submap_x</code> | <code>integer</code> | 数值配置：设置或读取「最大 submap x」。 |
| <code>min_submap_y</code> | <code>integer</code> | 数值配置：设置或读取「最小 submap y」。 |
| <code>max_submap_y</code> | <code>integer</code> | 数值配置：设置或读取「最大 submap y」。 |
| <code>min_z</code> | <code>integer</code> | 数值配置：设置或读取「最小 z」。 |
| <code>max_z</code> | <code>integer</code> | 数值配置：设置或读取「最大 z」。 |
| <code>complete_omt_z_stack</code> | <code>boolean</code> | 布尔开关：设置或读取「完成 omt z stack」。 |

### MapgenTransactionResult

<!-- ccb-lua-class:MapgenTransactionResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:13872</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13872)

用于描述「gen transaction 结果」的地图相关类型。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>state</code> | <code>&#x27;committed&#x27;</code> | 选项取值：设置或读取「状态」。 |
| <code>code</code> | <code>&#x27;committed&#x27;</code> | 机器可识别的错误代码或状态代码。 |
| <code>message</code> | <code>&#x27;&#x27;</code> | 面向读者的说明文字。 |
| <code>footprint</code> | <code>MapgenTransactionFootprint</code> | 字段：设置或读取「footprint」。 |
| <code>target</code> | <code>OvermapTileToken</code> | 字段：设置或读取「目标」。 |
| <code>update</code> | <code>MapgenUpdateToken</code> | 字段：设置或读取「更新」。 |

### MapgenUpdateToken

<!-- ccb-lua-class:MapgenUpdateToken -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:13856</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13856)

用于描述「gen 更新令牌」的地图相关类型。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>GameId</code> | 唯一标识 ID。 |
| <code>runtime_generation</code> | <code>integer</code> | 数值配置：设置或读取「运行时世代」。 |
| <code>world_generation</code> | <code>integer</code> | 数值配置：设置或读取「世界世代」。 |
| <code>owner_is_current</code> | <code>fun(self: MapgenUpdateToken): boolean</code> | 回调函数：设置或读取「所属方是否当前」。 |
| <code>is_valid</code> | <code>fun(self: MapgenUpdateToken): boolean</code> | 回调函数：设置或读取「是否是否有效」。 |

### MartialArtDefinition

<!-- ccb-lua-class:MartialArtDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4475</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4475)

「武术 art」的链式构建器对象。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (5):**

<!-- ccb-lua-function:MartialArtDefinition.autolearn -->
#### `MartialArtDefinition:autolearn(skill_id, level)` {#martialartdefinition-autolearn}

配置当前构建器的「自动学会」属性，并返回自身以便链式调用。

- **参数**
    - `skill_id`（`string`，**必填**）：文本或 ID：「技能 ID」。
    - `level`（`integer`，**必填**）：数值配置：「等级」。
- **返回值**
    - `MartialArtDefinition`：字段。

<!-- ccb-lua-function:MartialArtDefinition.on -->
#### `MartialArtDefinition:on(phase, handler_id)` {#martialartdefinition-on}

配置当前构建器的「在」属性，并返回自身以便链式调用。

- **参数**
    - `phase`（`CcbMartialArtPhase`，**必填**）：字段：「阶段」。
    - `handler_id`（`string`，**必填**）：文本或 ID：「回调 ID」。
- **返回值**
    - `MartialArtDefinition`：字段。

<!-- ccb-lua-function:MartialArtDefinition.technique -->
#### `MartialArtDefinition:technique(technique_id)` {#martialartdefinition-technique}

配置当前构建器的「招式」属性，并返回自身以便链式调用。

- **参数**
    - `technique_id`（`string`，**必填**）：文本或 ID：「招式 ID」。
- **返回值**
    - `MartialArtDefinition`：字段。

<!-- ccb-lua-function:MartialArtDefinition.weapon -->
#### `MartialArtDefinition:weapon(item_id)` {#martialartdefinition-weapon}

配置当前构建器的「武器」属性，并返回自身以便链式调用。

- **参数**
    - `item_id`（`string`，**必填**）：文本或 ID：「物品 ID」。
- **返回值**
    - `MartialArtDefinition`：字段。

<!-- ccb-lua-function:MartialArtDefinition.weapon_category -->
#### `MartialArtDefinition:weapon_category(category_id)` {#martialartdefinition-weapon_category}

配置当前构建器的「武器分类」属性，并返回自身以便链式调用。

- **参数**
    - `category_id`（`string`，**必填**）：文本或 ID：「分类 ID」。
- **返回值**
    - `MartialArtDefinition`：字段。

### MartialArtDefinitionOptions

<!-- ccb-lua-class:MartialArtDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4455</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4455)

配置「武术 art 定义」时传入的选项表。

**字段 (18):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name</code> | <code>string&#124;LocalizedText</code> | 显示名称（或稳定名称）。 |
| <code>description?</code> | <code>string&#124;LocalizedText</code> | 可读说明文字。 |
| <code>initiate_avatar?</code> | <code>string&#124;LocalizedText</code> | 可翻译文本（可选）：设置或读取「initiate 主角」。 |
| <code>initiate_npc?</code> | <code>string&#124;LocalizedText</code> | 可翻译文本（可选）：设置或读取「initiate NPC」。 |
| <code>priority?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「优先级」。 |
| <code>primary_skill?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「primary 技能」。 |
| <code>learn_difficulty?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「学习难度」。 |
| <code>teachable?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「teachable」。 |
| <code>arm_block?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「arm 格挡」。 |
| <code>leg_block?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「leg 格挡」。 |
| <code>arm_block_with_bio_armor_arms?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「arm 格挡带 bio 护甲 arms」。 |
| <code>leg_block_with_bio_armor_legs?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「leg 格挡带 bio 护甲 legs」。 |
| <code>strictly_unarmed?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「strictly unarmed」。 |
| <code>strictly_melee?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「strictly 近战」。 |
| <code>allow_all_weapons?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「允许 all weapons」。 |
| <code>force_unarmed?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「强制 unarmed」。 |
| <code>prevent_weapon_blocking?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「prevent 武器 blocking」。 |

### MaterialDefinition

<!-- ccb-lua-class:MaterialDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6332</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6332)

「材质」的链式构建器对象。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (7):**

<!-- ccb-lua-function:MaterialDefinition.burn -->
#### `MaterialDefinition:burn(intensity, immune, volume_ml_per_turn, fuel, smoke, burned)` {#materialdefinition-burn}

配置当前构建器的「burn」属性，并返回自身以便链式调用。

- **参数**
    - `intensity`（`integer`，**必填**）：数值配置：「强度」。
    - `immune`（`boolean`，**必填**）：布尔开关：「immune」。
    - `volume_ml_per_turn`（`integer`，**必填**）：数值配置：「体积毫升 per 回合」。
    - `fuel`（`number`，**必填**）：数值配置：「燃料」。
    - `smoke`（`number`，**必填**）：数值配置：「smoke」。
    - `burned`（`number`，**必填**）：数值配置：「burned」。
- **返回值**
    - `MaterialDefinition`：字段。

<!-- ccb-lua-function:MaterialDefinition.burn_product -->
#### `MaterialDefinition:burn_product(item_id, efficiency)` {#materialdefinition-burn_product}

配置当前构建器的「burn product」属性，并返回自身以便链式调用。

- **参数**
    - `item_id`（`string`，**必填**）：文本或 ID：「物品 ID」。
    - `efficiency`（`number`，**必填**）：数值配置：「efficiency」。
- **返回值**
    - `MaterialDefinition`：字段。

<!-- ccb-lua-function:MaterialDefinition.damage_adjective -->
#### `MaterialDefinition:damage_adjective(level, text)` {#materialdefinition-damage_adjective}

配置当前构建器的「伤害 adjective」属性，并返回自身以便链式调用。

- **参数**
    - `level`（`integer`，**必填**）：数值配置：「等级」。
    - `text`（`string|LocalizedText`，**必填**）：可翻译文本：「文本」。
- **返回值**
    - `MaterialDefinition`：字段。

<!-- ccb-lua-function:MaterialDefinition.fuel -->
#### `MaterialDefinition:fuel(energy_kilojoules, pump_terrain, perpetual)` {#materialdefinition-fuel}

配置当前构建器的「燃料」属性，并返回自身以便链式调用。

- **参数**
    - `energy_kilojoules`（`integer`，**必填**）：数值配置：「能量 kilojoules」。
    - `pump_terrain`（`string`，可选）：文本或 ID：「pump 地形」。
    - `perpetual`（`boolean`，可选）：布尔开关：「perpetual」。
- **返回值**
    - `MaterialDefinition`：字段。

<!-- ccb-lua-function:MaterialDefinition.fuel_explosion -->
#### `MaterialDefinition:fuel_explosion(chance_hot, chance_cold, factor, fiery, size_factor)` {#materialdefinition-fuel_explosion}

配置当前构建器的「燃料爆炸」属性，并返回自身以便链式调用。

- **参数**
    - `chance_hot`（`integer`，**必填**）：数值配置：「概率 hot」。
    - `chance_cold`（`integer`，**必填**）：数值配置：「概率 cold」。
    - `factor`（`number`，**必填**）：数值配置：「系数」。
    - `fiery`（`boolean`，**必填**）：布尔开关：「fiery」。
    - `size_factor`（`number`，**必填**）：数值配置：「大小系数」。
- **返回值**
    - `MaterialDefinition`：字段。

<!-- ccb-lua-function:MaterialDefinition.resistance -->
#### `MaterialDefinition:resistance(damage_type_id, amount)` {#materialdefinition-resistance}

配置当前构建器的「抗性」属性，并返回自身以便链式调用。

- **参数**
    - `damage_type_id`（`string`，**必填**）：文本或 ID：「伤害类型 ID」。
    - `amount`（`number`，**必填**）：数值配置：「数量」。
- **返回值**
    - `MaterialDefinition`：字段。

<!-- ccb-lua-function:MaterialDefinition.vitamin -->
#### `MaterialDefinition:vitamin(vitamin_id, amount)` {#materialdefinition-vitamin}

配置当前构建器的「维生素」属性，并返回自身以便链式调用。

- **参数**
    - `vitamin_id`（`string`，**必填**）：文本或 ID：「维生素 ID」。
    - `amount`（`number`，**必填**）：数值配置：「数量」。
- **返回值**
    - `MaterialDefinition`：字段。

### MaterialDefinitionOptions

<!-- ccb-lua-class:MaterialDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6308</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6308)

配置「材质定义」时传入的选项表。

**字段 (22):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>copy_from?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「复制起始」。 |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | 显示名称（或稳定名称）。 |
| <code>salvaged_into?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「salvaged into」。 |
| <code>repaired_with?</code> | <code>string&#124;string[]</code> | 列表数组（可选）：设置或读取「repaired 带」。 |
| <code>repaired_with_name?</code> | <code>string&#124;LocalizedText</code> | 可翻译文本（可选）：设置或读取「repaired 带名称」。 |
| <code>bash_damage_verb?</code> | <code>string&#124;LocalizedText</code> | 可翻译文本（可选）：设置或读取「钝击伤害 verb」。 |
| <code>cut_damage_verb?</code> | <code>string&#124;LocalizedText</code> | 可翻译文本（可选）：设置或读取「切割伤害 verb」。 |
| <code>chip_resistance?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「chip 抗性」。 |
| <code>breathability?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「透气度」。 |
| <code>repair_difficulty?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「repair 难度」。 |
| <code>wind_resistance?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「风力抗性」。 |
| <code>density?</code> | <code>number</code> | 数值配置（可选）：设置或读取「density」。 |
| <code>sheet_thickness?</code> | <code>number</code> | 数值配置（可选）：设置或读取「sheet 厚度」。 |
| <code>specific_heat_liquid?</code> | <code>number</code> | 数值配置（可选）：设置或读取「specific heat liquid」。 |
| <code>specific_heat_solid?</code> | <code>number</code> | 数值配置（可选）：设置或读取「specific heat solid」。 |
| <code>latent_heat?</code> | <code>number</code> | 数值配置（可选）：设置或读取「latent heat」。 |
| <code>freezing_point?</code> | <code>number</code> | 数值配置（可选）：设置或读取「freezing 点」。 |
| <code>rotting?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「rotting」。 |
| <code>soft?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「soft」。 |
| <code>uncomfortable?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「uncomfortable」。 |
| <code>conductive?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「conductive」。 |

### MigrationDefinition

<!-- ccb-lua-class:MigrationDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4893</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4893)

「迁移」的链式构建器对象。

### MigrationDefinitionOptions

<!-- ccb-lua-class:MigrationDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4888</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4888)

配置「迁移定义」时传入的选项表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>kind</code> | <code>&#x27;bionic&#x27;&#124;&#x27;effect&#x27;&#124;&#x27;field_type&#x27;&#124;&#x27;furniture&#x27;&#124;&#x27;oter&#x27;&#124;&#x27;overmap_special&#x27;&#124;&#x27;proficiency&#x27;&#124;&#x27;terrain&#x27;&#124;&#x27;trap&#x27;&#124;&#x27;var&#x27;&#124;&#x27;vehicle_part&#x27;</code> | 选项取值：设置或读取「类型」。 |
| <code>from</code> | <code>string</code> | 文本或 ID：设置或读取「起始」。 |
| <code>to?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「到」。 |

### MissionDefinition

<!-- ccb-lua-class:MissionDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6971</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6971)

用于描述「定义」的任务相关类型。

**字段 (7):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>complete_when</code> | <code>any</code> | 字段：设置或读取「完成条件」。 |
| <code>deadline</code> | <code>any</code> | 字段：设置或读取「截止时间」。 |
| <code>dialogue</code> | <code>any</code> | 字段：设置或读取「对话」。 |
| <code>dynamic_deadline</code> | <code>any</code> | 字段：设置或读取「动态截止时间」。 |
| <code>id</code> | <code>any</code> | 唯一标识 ID。 |
| <code>origin</code> | <code>any</code> | 字段：设置或读取「原点」。 |
| <code>place_when</code> | <code>any</code> | 字段：设置或读取「地点条件」。 |

**函数与方法 (4):**

<!-- ccb-lua-function:MissionDefinition.fail_with -->
#### `MissionDefinition:fail_with(handler_id)` {#missiondefinition-fail_with}

配置当前构建器的「失败带」属性，并返回自身以便链式调用。

- **参数**
    - `handler_id`（`string`，**必填**）：文本或 ID：「回调 ID」。
- **返回值**
    - `MissionDefinition`：字段。

<!-- ccb-lua-function:MissionDefinition.finish_with -->
#### `MissionDefinition:finish_with(handler_id)` {#missiondefinition-finish_with}

配置当前构建器的「完成带」属性，并返回自身以便链式调用。

- **参数**
    - `handler_id`（`string`，**必填**）：文本或 ID：「回调 ID」。
- **返回值**
    - `MissionDefinition`：字段。

<!-- ccb-lua-function:MissionDefinition.reward -->
#### `MissionDefinition:reward(value, item, quantity_variable)` {#missiondefinition-reward}

配置当前构建器的「reward」属性，并返回自身以便链式调用。

- **参数**
    - `value`（`number`，**必填**）：数值配置：「值」。
    - `item`（`string`，**必填**）：文本或 ID：「物品」。
    - `quantity_variable`（`string`，可选）：文本或 ID：「数量变量」。
- **返回值**
    - `MissionDefinition`：字段。

<!-- ccb-lua-function:MissionDefinition.start_with -->
#### `MissionDefinition:start_with(handler_id)` {#missiondefinition-start_with}

配置当前构建器的「开始带」属性，并返回自身以便链式调用。

- **参数**
    - `handler_id`（`string`，**必填**）：文本或 ID：「回调 ID」。
- **返回值**
    - `MissionDefinition`：字段。

### MissionDefinitionOptions

<!-- ccb-lua-class:MissionDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7415</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7415)

用于描述「定义选项」的任务相关类型。

**字段 (10):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name</code> | <code>string&#124;LocalizedText</code> | 显示名称（或稳定名称）。 |
| <code>description?</code> | <code>string&#124;LocalizedText</code> | 可读说明文字。 |
| <code>goal?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「goal」。 |
| <code>difficulty?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「难度」。 |
| <code>value?</code> | <code>integer</code> | 操作成功时返回的具体结果数据。 |
| <code>origins?</code> | <code>string[]</code> | 列表数组（可选）：设置或读取「origins」。 |
| <code>item?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「物品」。 |
| <code>item_count?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「物品数量」。 |
| <code>[string]</code> | <code>any</code> | 允许附带的其他扩展键值。 |

### ModMigrationDefinitionOptions

<!-- ccb-lua-class:ModMigrationDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:8101</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L8101)

配置「Mod 迁移定义」时传入的选项表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>replace_with?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「替换带」。 |
| <code>removal_reason?</code> | <code>string&#124;LocalizedText</code> | 可翻译文本（可选）：设置或读取「removal 原因」。 |

### MonsterAdjustmentDefinition

<!-- ccb-lua-class:MonsterAdjustmentDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4929</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4929)

用于描述「调整定义」的怪物相关类型。

### MonsterAdjustmentDefinitionOptions

<!-- ccb-lua-class:MonsterAdjustmentDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4921</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4921)

用于描述「调整定义选项」的怪物相关类型。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>species</code> | <code>string</code> | 文本或 ID：设置或读取「物种」。 |
| <code>stat?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「属性」。 |
| <code>stat_adjust?</code> | <code>number</code> | 数值配置（可选）：设置或读取「属性调整」。 |
| <code>flag?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「标记」。 |
| <code>flag_val?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「标记 val」。 |
| <code>special?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「特殊」。 |

### MonsterAttackDefinition

<!-- ccb-lua-class:MonsterAttackDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2493</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2493)

用于描述「攻击定义」的怪物相关类型。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (3):**

<!-- ccb-lua-function:MonsterAttackDefinition.melee -->
#### `MonsterAttackDefinition:melee(options)` {#monsterattackdefinition-melee}

配置当前构建器的「近战」属性，并返回自身以便链式调用。

- **参数**
    - `options`（`MonsterMeleeAttackOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `MonsterAttackDefinition`：字段。

<!-- ccb-lua-function:MonsterAttackDefinition.on_hit -->
#### `MonsterAttackDefinition:on_hit(handler_id)` {#monsterattackdefinition-on_hit}

配置当前构建器的「在 hit」属性，并返回自身以便链式调用。

- **参数**
    - `handler_id`（`string`，**必填**）：文本或 ID：「回调 ID」。
- **返回值**
    - `MonsterAttackDefinition`：字段。

<!-- ccb-lua-function:MonsterAttackDefinition.policy -->
#### `MonsterAttackDefinition:policy(handler_id)` {#monsterattackdefinition-policy}

配置当前构建器的「策略」属性，并返回自身以便链式调用。

- **参数**
    - `handler_id`（`string`，**必填**）：文本或 ID：「回调 ID」。
- **返回值**
    - `MonsterAttackDefinition`：字段。

### MonsterAttackDefinitionOptions

<!-- ccb-lua-class:MonsterAttackDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2455</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2455)

用于描述「攻击定义选项」的怪物相关类型。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>cooldown?</code> | <code>number</code> | 数值配置（可选）：设置或读取「冷却」。 |
| <code>policy?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「策略」。 |

### MonsterDefenseDefinitionOptions

<!-- ccb-lua-class:MonsterDefenseDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3130</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3130)

用于描述「防御定义选项」的怪物相关类型。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>chance</code> | <code>integer</code> | 数值配置：设置或读取「概率」。 |

### MonsterDefinition

<!-- ccb-lua-class:MonsterDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3180</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3180)

怪物链式构建器，可配置血量、攻击、速度、掉落组、行为树和特殊能力。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name</code> | <code>fun(self:MonsterDefinition, text:string&#124;LocalizedText):MonsterDefinition</code> | 显示名称（或稳定名称）。 |
| <code>plural_name</code> | <code>fun(self:MonsterDefinition, text:string):MonsterDefinition</code> | 回调函数：设置或读取「plural 名称」。 |
| <code>description</code> | <code>fun(self:MonsterDefinition, text:string&#124;LocalizedText):MonsterDefinition</code> | 可读说明文字。 |

**函数与方法 (20):**

<!-- ccb-lua-function:MonsterDefinition.anger_trigger -->
#### `MonsterDefinition:anger_trigger(trigger)` {#monsterdefinition-anger_trigger}

配置当前构建器的「愤怒触发」属性，并返回自身以便链式调用。

- **参数**
    - `trigger`（`'STALK'|'PLAYER_WEAK'|'PLAYER_CLOSE'|'HOSTILE_SEEN'|'HURT'|'FIRE'|'FRIEND_DIED'|'FRIEND_ATTACKED'|'SOUND'|'PLAYER_NEAR_BABY'|'MATING_SEASON'|'BRIGHT_LIGHT'`，**必填**）：选项取值：「触发」。
- **返回值**
    - `MonsterDefinition`：字段。

<!-- ccb-lua-function:MonsterDefinition.armor -->
#### `MonsterDefinition:armor(damage_type, amount)` {#monsterdefinition-armor}

配置当前构建器的「护甲」属性，并返回自身以便链式调用。

- **参数**
    - `damage_type`（`string`，**必填**）：文本或 ID：「伤害类型」。
    - `amount`（`number`，**必填**）：数值配置：「数量」。
- **返回值**
    - `MonsterDefinition`：字段。

<!-- ccb-lua-function:MonsterDefinition.attack -->
#### `MonsterDefinition:attack(attack_id, cooldown)` {#monsterdefinition-attack}

配置当前构建器的「攻击」属性，并返回自身以便链式调用。

- **参数**
    - `attack_id`（`string`，**必填**）：文本或 ID：「攻击 ID」。
    - `cooldown`（`number`，可选）：数值配置：「冷却」。
- **返回值**
    - `MonsterDefinition`：字段。

<!-- ccb-lua-function:MonsterDefinition.category -->
#### `MonsterDefinition:category(category)` {#monsterdefinition-category}

配置当前构建器的「分类」属性，并返回自身以便链式调用。

- **参数**
    - `category`（`string`，**必填**）：文本或 ID：「分类」。
- **返回值**
    - `MonsterDefinition`：字段。

<!-- ccb-lua-function:MonsterDefinition.emission -->
#### `MonsterDefinition:emission(emission_id, interval_turns)` {#monsterdefinition-emission}

配置当前构建器的「释放物」属性，并返回自身以便链式调用。

- **参数**
    - `emission_id`（`string`，**必填**）：文本或 ID：「释放物 ID」。
    - `interval_turns`（`integer`，**必填**）：数值配置：「间隔回合数」。
- **返回值**
    - `MonsterDefinition`：字段。

<!-- ccb-lua-function:MonsterDefinition.fear_trigger -->
#### `MonsterDefinition:fear_trigger(trigger)` {#monsterdefinition-fear_trigger}

配置当前构建器的「恐惧触发」属性，并返回自身以便链式调用。

- **参数**
    - `trigger`（`'STALK'|'PLAYER_WEAK'|'PLAYER_CLOSE'|'HOSTILE_SEEN'|'HURT'|'FIRE'|'FRIEND_DIED'|'FRIEND_ATTACKED'|'SOUND'|'PLAYER_NEAR_BABY'|'MATING_SEASON'|'BRIGHT_LIGHT'`，**必填**）：选项取值：「触发」。
- **返回值**
    - `MonsterDefinition`：字段。

<!-- ccb-lua-function:MonsterDefinition.flag -->
#### `MonsterDefinition:flag(flag_id)` {#monsterdefinition-flag}

配置当前构建器的「标记」属性，并返回自身以便链式调用。

- **参数**
    - `flag_id`（`string`，**必填**）：文本或 ID：「标记 ID」。
- **返回值**
    - `MonsterDefinition`：字段。

<!-- ccb-lua-function:MonsterDefinition.goal -->
#### `MonsterDefinition:goal(behavior_id)` {#monsterdefinition-goal}

配置当前构建器的「goal」属性，并返回自身以便链式调用。

- **参数**
    - `behavior_id`（`string`，**必填**）：文本或 ID：「行为 ID」。
- **返回值**
    - `MonsterDefinition`：字段。

<!-- ccb-lua-function:MonsterDefinition.ignore_scent -->
#### `MonsterDefinition:ignore_scent(scent_id)` {#monsterdefinition-ignore_scent}

配置当前构建器的「ignore scent」属性，并返回自身以便链式调用。

- **参数**
    - `scent_id`（`string`，**必填**）：文本或 ID：「scent ID」。
- **返回值**
    - `MonsterDefinition`：字段。

<!-- ccb-lua-function:MonsterDefinition.material -->
#### `MonsterDefinition:material(material_id, portions)` {#monsterdefinition-material}

配置当前构建器的「材质」属性，并返回自身以便链式调用。

- **参数**
    - `material_id`（`string`，**必填**）：文本或 ID：「材质 ID」。
    - `portions`（`integer`，可选）：数值配置：「portions」。
- **返回值**
    - `MonsterDefinition`：字段。

<!-- ccb-lua-function:MonsterDefinition.melee_damage -->
#### `MonsterDefinition:melee_damage(damage_type, amount, armor_penetration)` {#monsterdefinition-melee_damage}

配置当前构建器的「近战伤害」属性，并返回自身以便链式调用。

- **参数**
    - `damage_type`（`string`，**必填**）：文本或 ID：「伤害类型」。
    - `amount`（`number`，**必填**）：数值配置：「数量」。
    - `armor_penetration`（`number`，可选）：数值配置：「护甲 penetration」。
- **返回值**
    - `MonsterDefinition`：字段。

<!-- ccb-lua-function:MonsterDefinition.on_attack -->
#### `MonsterDefinition:on_attack(handler_id)` {#monsterdefinition-on_attack}

配置当前构建器的「在攻击」属性，并返回自身以便链式调用。

- **参数**
    - `handler_id`（`string`，**必填**）：文本或 ID：「回调 ID」。
- **返回值**
    - `MonsterDefinition`：字段。

<!-- ccb-lua-function:MonsterDefinition.on_death -->
#### `MonsterDefinition:on_death(handler_id)` {#monsterdefinition-on_death}

配置当前构建器的「在死亡」属性，并返回自身以便链式调用。

- **参数**
    - `handler_id`（`string`，**必填**）：文本或 ID：「回调 ID」。
- **返回值**
    - `MonsterDefinition`：字段。

<!-- ccb-lua-function:MonsterDefinition.placate_trigger -->
#### `MonsterDefinition:placate_trigger(trigger)` {#monsterdefinition-placate_trigger}

配置当前构建器的「placate 触发」属性，并返回自身以便链式调用。

- **参数**
    - `trigger`（`'STALK'|'PLAYER_WEAK'|'PLAYER_CLOSE'|'HOSTILE_SEEN'|'HURT'|'FIRE'|'FRIEND_DIED'|'FRIEND_ATTACKED'|'SOUND'|'PLAYER_NEAR_BABY'|'MATING_SEASON'|'BRIGHT_LIGHT'`，**必填**）：选项取值：「触发」。
- **返回值**
    - `MonsterDefinition`：字段。

<!-- ccb-lua-function:MonsterDefinition.regeneration_modifier -->
#### `MonsterDefinition:regeneration_modifier(effect_id, amount)` {#monsterdefinition-regeneration_modifier}

配置当前构建器的「regeneration 修正值」属性，并返回自身以便链式调用。

- **参数**
    - `effect_id`（`string`，**必填**）：文本或 ID：「状态效果 ID」。
    - `amount`（`integer`，**必填**）：数值配置：「数量」。
- **返回值**
    - `MonsterDefinition`：字段。

<!-- ccb-lua-function:MonsterDefinition.species -->
#### `MonsterDefinition:species(species_id)` {#monsterdefinition-species}

配置当前构建器的「物种」属性，并返回自身以便链式调用。

- **参数**
    - `species_id`（`string`，**必填**）：文本或 ID：「物种 ID」。
- **返回值**
    - `MonsterDefinition`：字段。

<!-- ccb-lua-function:MonsterDefinition.starting_ammo -->
#### `MonsterDefinition:starting_ammo(item_id, amount)` {#monsterdefinition-starting_ammo}

配置当前构建器的「starting 弹药」属性，并返回自身以便链式调用。

- **参数**
    - `item_id`（`string`，**必填**）：文本或 ID：「物品 ID」。
    - `amount`（`integer`，**必填**）：数值配置：「数量」。
- **返回值**
    - `MonsterDefinition`：字段。

<!-- ccb-lua-function:MonsterDefinition.track_scent -->
#### `MonsterDefinition:track_scent(scent_id)` {#monsterdefinition-track_scent}

配置当前构建器的「track scent」属性，并返回自身以便链式调用。

- **参数**
    - `scent_id`（`string`，**必填**）：文本或 ID：「scent ID」。
- **返回值**
    - `MonsterDefinition`：字段。

<!-- ccb-lua-function:MonsterDefinition.weakpoint_family -->
#### `MonsterDefinition:weakpoint_family(proficiency, options)` {#monsterdefinition-weakpoint_family}

配置当前构建器的「weakpoint family」属性，并返回自身以便链式调用。

- **参数**
    - `proficiency`（`string`，**必填**）：文本或 ID：「专长」。
    - `options`（`MonsterWeakpointFamilyOptions`，可选）：字段：「选项」。
- **返回值**
    - `MonsterDefinition`：字段。

<!-- ccb-lua-function:MonsterDefinition.weakpoint_set -->
#### `MonsterDefinition:weakpoint_set(set_id)` {#monsterdefinition-weakpoint_set}

配置当前构建器的「weakpoint 设置」属性，并返回自身以便链式调用。

- **参数**
    - `set_id`（`string`，**必填**）：文本或 ID：「设置 ID」。
- **返回值**
    - `MonsterDefinition`：字段。

### MonsterDefinitionOptions

<!-- ccb-lua-class:MonsterDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3134</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3134)

用于描述「定义选项」的怪物相关类型。

**字段 (44):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>copy_from?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「复制起始」。 |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | 显示名称（或稳定名称）。 |
| <code>defense?</code> | <code>MonsterDefenseDefinitionOptions</code> | 字段（可选）：设置或读取「防御」。 |
| <code>plural_name?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「plural 名称」。 |
| <code>description?</code> | <code>string&#124;LocalizedText</code> | 可读说明文字。 |
| <code>symbol?</code> | <code>string</code> | 在地图或列表中显示的单个字符符号（物品未填时默认 `?`）。 |
| <code>color?</code> | <code>string</code> | 显示颜色名。 |
| <code>color_grading_mask?</code> | <code>CcbColorGradingMask</code> | 字段（可选）：设置或读取「颜色分级遮罩」。 |
| <code>looks_like?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「looks like」。 |
| <code>body_type?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「身体类型」。 |
| <code>default_faction?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「默认派系」。 |
| <code>harvest?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「收获」。 |
| <code>dissect?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「dissect」。 |
| <code>decay?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「decay」。 |
| <code>speed_description?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「速度说明」。 |
| <code>death_drops?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「死亡 drops」。 |
| <code>death_corpse_type?</code> | <code>&#x27;NORMAL&#x27;&#124;&#x27;SPLATTER&#x27;&#124;&#x27;BROKEN&#x27;&#124;&#x27;NO_CORPSE&#x27;</code> | 选项取值（可选）：设置或读取「死亡 corpse 类型」。 |
| <code>death_message?</code> | <code>string&#124;LocalizedText</code> | 可翻译文本（可选）：设置或读取「死亡消息」。 |
| <code>volume_ml?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「体积毫升」。 |
| <code>weight_grams?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「重量 grams」。 |
| <code>phase?</code> | <code>&#x27;null&#x27;&#124;&#x27;solid&#x27;&#124;&#x27;liquid&#x27;&#124;&#x27;gas&#x27;&#124;&#x27;plasma&#x27;</code> | 选项取值（可选）：设置或读取「阶段」。 |
| <code>difficulty_adjustment?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「难度调整」。 |
| <code>hp?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「生命值」。 |
| <code>speed?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「速度」。 |
| <code>aggression?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「aggression」。 |
| <code>morale?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「士气」。 |
| <code>tracking_distance?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「tracking 距离」。 |
| <code>attack_cost?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「攻击消耗」。 |
| <code>grab_strength?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「grab 强度」。 |
| <code>melee_skill?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「近战技能」。 |
| <code>melee_dice?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「近战 dice」。 |
| <code>melee_sides?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「近战 sides」。 |
| <code>melee_armor_penetration?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「近战护甲 penetration」。 |
| <code>dodge?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「闪避」。 |
| <code>vision_day?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「vision 白天」。 |
| <code>vision_night?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「vision 夜晚」。 |
| <code>regenerates?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「regenerates」。 |
| <code>bleed_rate?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「bleed rate」。 |
| <code>status_chance_multiplier?</code> | <code>number</code> | 数值配置（可选）：设置或读取「状态概率倍率」。 |
| <code>luminance?</code> | <code>number</code> | 数值配置（可选）：设置或读取「luminance」。 |
| <code>regenerates_in_dark?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「regenerates 内 dark」。 |
| <code>regenerates_morale?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「regenerates 士气」。 |
| <code>aggressive_to_characters?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「aggressive 到角色」。 |

### MonsterFactionDefinition

<!-- ccb-lua-class:MonsterFactionDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3354</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3354)

用于描述「派系定义」的怪物相关类型。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (1):**

<!-- ccb-lua-function:MonsterFactionDefinition.attitude -->
#### `MonsterFactionDefinition:attitude(kind, target)` {#monsterfactiondefinition-attitude}

配置当前构建器的「态度」属性，并返回自身以便链式调用。

- **参数**
    - `kind`（`'by_mood'|'neutral'|'friendly'|'hate'`，**必填**）：选项取值：「类型」。
    - `target`（`string`，**必填**）：文本或 ID：「目标」。
- **返回值**
    - `MonsterFactionDefinition`：字段。

### MonsterFactionDefinitionOptions

<!-- ccb-lua-class:MonsterFactionDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3350</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3350)

用于描述「派系定义选项」的怪物相关类型。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>base?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「基础」。 |

### MonsterFlagDefinition

<!-- ccb-lua-class:MonsterFlagDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3292</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3292)

用于描述「标记定义」的怪物相关类型。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

### MonsterFlagDefinitionOptions

<!-- ccb-lua-class:MonsterFlagDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3289</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3289)

用于描述「标记定义选项」的怪物相关类型。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

### MonsterGroupDefinition

<!-- ccb-lua-class:MonsterGroupDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2312</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2312)

用于描述「分组定义」的怪物相关类型。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (2):**

<!-- ccb-lua-function:MonsterGroupDefinition.group -->
#### `MonsterGroupDefinition:group(group_id, weight, cost_multiplier, pack_minimum, pack_maximum, options)` {#monstergroupdefinition-group}

配置当前构建器的「分组」属性，并返回自身以便链式调用。

- **参数**
    - `group_id`（`string`，**必填**）：文本或 ID：「分组 ID」。
    - `weight`（`integer`，**必填**）：数值配置：「重量」。
    - `cost_multiplier`（`integer`，**必填**）：数值配置：「消耗倍率」。
    - `pack_minimum`（`integer`，**必填**）：数值配置：「包最小」。
    - `pack_maximum`（`integer`，**必填**）：数值配置：「包最大」。
    - `options`（`MonsterGroupSpawnOptions`，可选）：字段：「选项」。
- **返回值**
    - `MonsterGroupDefinition`：字段。

<!-- ccb-lua-function:MonsterGroupDefinition.monster -->
#### `MonsterGroupDefinition:monster(monster_id, weight, cost_multiplier, pack_minimum, pack_maximum, options)` {#monstergroupdefinition-monster}

配置当前构建器的「怪物」属性，并返回自身以便链式调用。

- **参数**
    - `monster_id`（`string`，**必填**）：文本或 ID：「怪物 ID」。
    - `weight`（`integer`，**必填**）：数值配置：「重量」。
    - `cost_multiplier`（`integer`，**必填**）：数值配置：「消耗倍率」。
    - `pack_minimum`（`integer`，**必填**）：数值配置：「包最小」。
    - `pack_maximum`（`integer`，**必填**）：数值配置：「包最大」。
    - `options`（`MonsterGroupSpawnOptions`，可选）：字段：「选项」。
- **返回值**
    - `MonsterGroupDefinition`：字段。

### MonsterGroupDefinitionOptions

<!-- ccb-lua-class:MonsterGroupDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2292</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2292)

用于描述「分组定义选项」的怪物相关类型。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>default_monster?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「默认怪物」。 |
| <code>is_animal?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「是否 animal」。 |
| <code>is_safe?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「是否安全」。 |
| <code>load_mode?</code> | <code>&#x27;append&#x27;&#124;&#x27;replace&#x27;</code> | 选项取值（可选）：设置或读取「加载模式」。 |

### MoodFaceDefinition

<!-- ccb-lua-class:MoodFaceDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3426</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3426)

「心情 face」的链式构建器对象。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (1):**

<!-- ccb-lua-function:MoodFaceDefinition.value -->
#### `MoodFaceDefinition:value(score, face)` {#moodfacedefinition-value}

配置当前构建器的「值」属性，并返回自身以便链式调用。

- **参数**
    - `score`（`integer`，**必填**）：数值配置：「得分」。
    - `face`（`string`，**必填**）：文本或 ID：「face」。
- **返回值**
    - `MoodFaceDefinition`：字段。

### MoodFaceDefinitionOptions

<!-- ccb-lua-class:MoodFaceDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3423</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3423)

配置「心情 face 定义」时传入的选项表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

### MoraleTypeDefinition

<!-- ccb-lua-class:MoraleTypeDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3267</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3267)

「士气类型」的链式构建器对象。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>text</code> | <code>fun(self:MoraleTypeDefinition, text:string&#124;LocalizedText):MoraleTypeDefinition</code> | 可翻译文本：设置或读取「文本」。 |

### MoraleTypeDefinitionOptions

<!-- ccb-lua-class:MoraleTypeDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3262</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3262)

配置「士气类型定义」时传入的选项表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>text</code> | <code>string&#124;LocalizedText</code> | 可翻译文本：设置或读取「文本」。 |
| <code>permanent?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「permanent」。 |

### MovementModeDefinition

<!-- ccb-lua-class:MovementModeDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:5038</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5038)

「移动模式」的链式构建器对象。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (1):**

<!-- ccb-lua-function:MovementModeDefinition.messages -->
#### `MovementModeDefinition:messages(steed, options)` {#movementmodedefinition-messages}

配置当前构建器的「消息」属性，并返回自身以便链式调用。

- **参数**
    - `steed`（`'none'|'animal'|'mech'`，**必填**）：选项取值：「steed」。
    - `options`（`MovementModeMessageOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `MovementModeDefinition`：字段。

### MovementModeDefinitionOptions

<!-- ccb-lua-class:MovementModeDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:5016</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5016)

配置「移动模式定义」时传入的选项表。

**字段 (15):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | 显示名称（或稳定名称）。 |
| <code>kind?</code> | <code>&#x27;prone&#x27;&#124;&#x27;crouching&#x27;&#124;&#x27;walking&#x27;&#124;&#x27;running&#x27;</code> | 选项取值（可选）：设置或读取「类型」。 |
| <code>character_symbol</code> | <code>string</code> | 文本或 ID：设置或读取「角色符号」。 |
| <code>panel_symbol</code> | <code>string</code> | 文本或 ID：设置或读取「panel 符号」。 |
| <code>panel_color?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「panel 颜色」。 |
| <code>symbol_color?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「符号颜色」。 |
| <code>exertion?</code> | <code>number</code> | 数值配置（可选）：设置或读取「exertion」。 |
| <code>riding_exertion?</code> | <code>number</code> | 数值配置（可选）：设置或读取「骑乘 exertion」。 |
| <code>stamina_multiplier?</code> | <code>number</code> | 数值配置（可选）：设置或读取「耐力倍率」。 |
| <code>sound_multiplier?</code> | <code>number</code> | 数值配置（可选）：设置或读取「音效倍率」。 |
| <code>speed_multiplier?</code> | <code>number</code> | 数值配置（可选）：设置或读取「速度倍率」。 |
| <code>mech_power_kilojoules?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「mech 威力 kilojoules」。 |
| <code>swim_speed_modifier?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「swim 速度修正值」。 |
| <code>stop_hauling?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「stop hauling」。 |

### MutationCategoryDefinition

<!-- ccb-lua-class:MutationCategoryDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3390</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3390)

用于描述「分类定义」的突变相关类型。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name</code> | <code>fun(self:MutationCategoryDefinition, text:string&#124;LocalizedText):MutationCategoryDefinition</code> | 显示名称（或稳定名称）。 |
| <code>mutagen_message</code> | <code>fun(self:MutationCategoryDefinition, text:string&#124;LocalizedText):MutationCategoryDefinition</code> | 可翻译文本：设置或读取「mutagen 消息」。 |

### MutationCategoryDefinitionOptions

<!-- ccb-lua-class:MutationCategoryDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3377</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3377)

用于描述「分类定义选项」的突变相关类型。

**字段 (11):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | 显示名称（或稳定名称）。 |
| <code>threshold_mutation?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「阈值突变」。 |
| <code>mutagen_message</code> | <code>string&#124;LocalizedText</code> | 可翻译文本：设置或读取「mutagen 消息」。 |
| <code>memorial_message?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「纪念记录消息」。 |
| <code>vitamin?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「维生素」。 |
| <code>threshold_minimum?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「阈值最小」。 |
| <code>base_removal_chance?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「基础 removal 概率」。 |
| <code>base_removal_cost_multiplier?</code> | <code>number</code> | 数值配置（可选）：设置或读取「基础 removal 消耗倍率」。 |
| <code>work_in_progress?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「work 内进度」。 |
| <code>skip_consistency_test?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「skip consistency test」。 |

### MutationDefinition

<!-- ccb-lua-class:MutationDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6999</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6999)

用于描述「定义」的突变相关类型。

**字段 (16):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>name</code> | <code>fun(self:MutationDefinition, text:string&#124;LocalizedText):MutationDefinition</code> | 显示名称（或稳定名称）。 |
| <code>description</code> | <code>fun(self:MutationDefinition, text:string&#124;LocalizedText):MutationDefinition</code> | 可读说明文字。 |
| <code>activation_message</code> | <code>fun(self:MutationDefinition, text:string&#124;LocalizedText):MutationDefinition</code> | 可翻译文本：设置或读取「激活消息」。 |
| <code>armor</code> | <code>any</code> | 字段：设置或读取「护甲」。 |
| <code>attack</code> | <code>fun(self:MutationDefinition, options:CcbMutationAttackOptions):MutationDefinition</code> | 回调函数：设置或读取「攻击」。 |
| <code>comfort</code> | <code>fun(self:MutationDefinition, options:CcbMutationComfortOptions):MutationDefinition</code> | 回调函数：设置或读取「comfort」。 |
| <code>decimal_value</code> | <code>any</code> | 字段：设置或读取「decimal 值」。 |
| <code>id</code> | <code>any</code> | 唯一标识 ID。 |
| <code>integer_value</code> | <code>any</code> | 字段：设置或读取「integer 值」。 |
| <code>personality</code> | <code>any</code> | 字段：设置或读取「personality」。 |
| <code>reflex</code> | <code>fun(self:MutationDefinition, options:CcbMutationReflexOptions&#124;CcbMutationReflexCondition[]):MutationDefinition</code> | 回调函数：设置或读取「reflex」。 |
| <code>relationship</code> | <code>any</code> | 字段：设置或读取「relationship」。 |
| <code>transform</code> | <code>fun(self:MutationDefinition, options:CcbMutationTransformOptions):MutationDefinition</code> | 回调函数：设置或读取「变形」。 |
| <code>variant</code> | <code>fun(self:MutationDefinition, options:CcbMutationVariantOptions):MutationDefinition</code> | 回调函数：设置或读取「variant」。 |
| <code>vitamin_absorption</code> | <code>any</code> | 字段：设置或读取「维生素 absorption」。 |
| <code>wet_protection</code> | <code>any</code> | 字段：设置或读取「潮湿 protection」。 |

### MutationDefinitionOptions

<!-- ccb-lua-class:MutationDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7435</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7435)

用于描述「定义选项」的突变相关类型。

**字段 (10):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>on_activate?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「在激活」。 |
| <code>on_deactivate?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「在停用」。 |
| <code>activation_stays_on?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「激活 stays 在」。 |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name</code> | <code>string&#124;LocalizedText</code> | 显示名称（或稳定名称）。 |
| <code>description</code> | <code>string&#124;LocalizedText</code> | 可读说明文字。 |
| <code>activation_message?</code> | <code>string&#124;LocalizedText</code> | 可翻译文本（可选）：设置或读取「激活消息」。 |
| <code>spawn_item_message?</code> | <code>string&#124;LocalizedText</code> | 可翻译文本（可选）：设置或读取「生成物品消息」。 |
| <code>ranged_mutation_message?</code> | <code>string&#124;LocalizedText</code> | 可翻译文本（可选）：设置或读取「ranged 突变消息」。 |
| <code>[string]</code> | <code>any</code> | 允许附带的其他扩展键值。 |

### MutationTypeDefinition

<!-- ccb-lua-class:MutationTypeDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3366</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3366)

用于描述「类型定义」的突变相关类型。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

### MutationTypeDefinitionOptions

<!-- ccb-lua-class:MutationTypeDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3363</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3363)

用于描述「类型定义选项」的突变相关类型。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

### NamedColorDefinition

<!-- ccb-lua-class:NamedColorDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3467</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3467)

「named 颜色」的链式构建器对象。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>name</code> | <code>string</code> | 显示名称（或稳定名称）。 |

### NamedColorDefinitionOptions

<!-- ccb-lua-class:NamedColorDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3460</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3460)

配置「named 颜色定义」时传入的选项表。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>name</code> | <code>string</code> | 显示名称（或稳定名称）。 |
| <code>red?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「red」。 |
| <code>green?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「green」。 |
| <code>blue?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「blue」。 |
| <code>alpha?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「alpha」。 |

### NestedRecipeCategoryDefinition

<!-- ccb-lua-class:NestedRecipeCategoryDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2089</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2089)

「nested 配方分类」的链式构建器对象。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (2):**

<!-- ccb-lua-function:NestedRecipeCategoryDefinition.recipe -->
#### `NestedRecipeCategoryDefinition:recipe(recipe_id, optional)` {#nestedrecipecategorydefinition-recipe}

配置当前构建器的「配方」属性，并返回自身以便链式调用。

- **参数**
    - `recipe_id`（`string`，**必填**）：文本或 ID：「配方 ID」。
    - `optional`（`boolean`，可选）：布尔开关：「可选」。
- **返回值**
    - `NestedRecipeCategoryDefinition`：字段。

<!-- ccb-lua-function:NestedRecipeCategoryDefinition.requires_skill -->
#### `NestedRecipeCategoryDefinition:requires_skill(skill, level)` {#nestedrecipecategorydefinition-requires_skill}

配置当前构建器的「需要技能」属性，并返回自身以便链式调用。

- **参数**
    - `skill`（`string`，**必填**）：文本或 ID：「技能」。
    - `level`（`integer`，**必填**）：数值配置：「等级」。
- **返回值**
    - `NestedRecipeCategoryDefinition`：字段。

### NestedRecipeCategoryDefinitionOptions

<!-- ccb-lua-class:NestedRecipeCategoryDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2079</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2079)

配置「nested 配方分类定义」时传入的选项表。

**字段 (8):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name</code> | <code>string&#124;LocalizedText</code> | 显示名称（或稳定名称）。 |
| <code>description?</code> | <code>string&#124;LocalizedText</code> | 可读说明文字。 |
| <code>category</code> | <code>string</code> | 文本或 ID：设置或读取「分类」。 |
| <code>subcategory</code> | <code>string</code> | 文本或 ID：设置或读取「子分类」。 |
| <code>activity_level?</code> | <code>number</code> | 数值配置（可选）：设置或读取「活动等级」。 |
| <code>skill?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「技能」。 |
| <code>difficulty?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「难度」。 |

### NpcClassDefinition

<!-- ccb-lua-class:NpcClassDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6594</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6594)

用于描述「类别定义」的NPC 相关类型。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

### NpcClassDefinitionOptions

<!-- ccb-lua-class:NpcClassDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6573</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6573)

用于描述「类别定义选项」的NPC 相关类型。

**字段 (19):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | 显示名称（或稳定名称）。 |
| <code>job_description?</code> | <code>string&#124;LocalizedText</code> | 可翻译文本（可选）：设置或读取「job 说明」。 |
| <code>common?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「common」。 |
| <code>sells_belongings?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「sells belongings」。 |
| <code>worn?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「worn」。 |
| <code>carry?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「carry」。 |
| <code>weapon?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「武器」。 |
| <code>traits?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「特性」。 |
| <code>consumption_rates?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「consumption rates」。 |
| <code>whitelist?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「白名单」。 |
| <code>strength?</code> | <code>NpcDistribution</code> | 字段（可选）：设置或读取「强度」。 |
| <code>dexterity?</code> | <code>NpcDistribution</code> | 字段（可选）：设置或读取「dexterity」。 |
| <code>intelligence?</code> | <code>NpcDistribution</code> | 字段（可选）：设置或读取「intelligence」。 |
| <code>perception?</code> | <code>NpcDistribution</code> | 字段（可选）：设置或读取「perception」。 |
| <code>skills?</code> | <code>table&lt;string, number&#124;NpcDistribution&gt;</code> | 映射配置表（可选）：设置或读取「技能」。 |
| <code>bonus_skills?</code> | <code>table&lt;string, number&#124;NpcDistribution&gt;</code> | 映射配置表（可选）：设置或读取「加成技能」。 |
| <code>shop_groups?</code> | <code>NpcShopGroupOptions[]</code> | 列表数组（可选）：设置或读取「商店分组」。 |
| <code>price_rules?</code> | <code>NpcPriceRuleOptions[]</code> | 列表数组（可选）：设置或读取「价格规则」。 |

### NpcDefinition

<!-- ccb-lua-class:NpcDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6619</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6619)

用于描述「定义」的NPC 相关类型。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

### NpcDefinitionOptions

<!-- ccb-lua-class:NpcDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6598</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6598)

用于描述「定义选项」的NPC 相关类型。

**字段 (16):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>unique_name?</code> | <code>string&#124;LocalizedText</code> | 可翻译文本（可选）：设置或读取「unique 名称」。 |
| <code>suffix?</code> | <code>string&#124;LocalizedText</code> | 可翻译文本（可选）：设置或读取「suffix」。 |
| <code>temporary_suffix?</code> | <code>string&#124;LocalizedText</code> | 可翻译文本（可选）：设置或读取「temporary suffix」。 |
| <code>gender?</code> | <code>&#x27;male&#x27;&#124;&#x27;female&#x27;&#124;&#x27;random&#x27;</code> | 选项取值（可选）：设置或读取「gender」。 |
| <code>class</code> | <code>string</code> | 文本或 ID：设置或读取「类别」。 |
| <code>faction?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「派系」。 |
| <code>attitude?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「态度」。 |
| <code>mission?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「任务」。 |
| <code>chat?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「chat」。 |
| <code>stole_item_chat?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「stole 物品 chat」。 |
| <code>snippets?</code> | <code>table&lt;string, string&#124;LocalizedText&gt;</code> | 可翻译文本（可选）：设置或读取「文本片段」。 |
| <code>personality?</code> | <code>{aggression: integer, bravery: integer, collector: integer, altruism: integer}</code> | 字段（可选）：设置或读取「personality」。 |
| <code>age?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「年龄」。 |
| <code>height?</code> | <code>integer</code> | 高度。 |
| <code>on_death?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「在死亡」。 |

### OmtPlaceholderDefinition

<!-- ccb-lua-class:OmtPlaceholderDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:5748</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5748)

「omt placeholder」的链式构建器对象。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (1):**

<!-- ccb-lua-function:OmtPlaceholderDefinition.grid -->
#### `OmtPlaceholderDefinition:grid(values)` {#omtplaceholderdefinition-grid}

配置当前构建器的「网格」属性，并返回自身以便链式调用。

- **参数**
    - `values`（`string[]`，**必填**）：列表数组：「数值」。
- **返回值**
    - `OmtPlaceholderDefinition`：字段。

### OmtPlaceholderDefinitionOptions

<!-- ccb-lua-class:OmtPlaceholderDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:5744</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5744)

配置「omt placeholder 定义」时传入的选项表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>grid</code> | <code>string[]</code> | 列表数组：设置或读取「网格」。 |

### OptionSliderDefinition

<!-- ccb-lua-class:OptionSliderDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:5691</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5691)

「选项 slider」的链式构建器对象。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (5):**

<!-- ccb-lua-function:OptionSliderDefinition.context -->
#### `OptionSliderDefinition:context(value)` {#optionsliderdefinition-context}

配置当前构建器的「上下文」属性，并返回自身以便链式调用。

- **参数**
    - `value`（`string`，**必填**）：文本或 ID：「值」。
- **返回值**
    - `OptionSliderDefinition`：字段。

<!-- ccb-lua-function:OptionSliderDefinition.default_level -->
#### `OptionSliderDefinition:default_level(value)` {#optionsliderdefinition-default_level}

配置当前构建器的「默认等级」属性，并返回自身以便链式调用。

- **参数**
    - `value`（`integer`，**必填**）：数值配置：「值」。
- **返回值**
    - `OptionSliderDefinition`：字段。

<!-- ccb-lua-function:OptionSliderDefinition.level -->
#### `OptionSliderDefinition:level(value)` {#optionsliderdefinition-level}

配置当前构建器的「等级」属性，并返回自身以便链式调用。

- **参数**
    - `value`（`OptionSliderLevel`，**必填**）：字段：「值」。
- **返回值**
    - `OptionSliderDefinition`：字段。

<!-- ccb-lua-function:OptionSliderDefinition.levels -->
#### `OptionSliderDefinition:levels(values)` {#optionsliderdefinition-levels}

配置当前构建器的「等级」属性，并返回自身以便链式调用。

- **参数**
    - `values`（`OptionSliderLevel[]`，**必填**）：列表数组：「数值」。
- **返回值**
    - `OptionSliderDefinition`：字段。

<!-- ccb-lua-function:OptionSliderDefinition.name -->
#### `OptionSliderDefinition:name(value)` {#optionsliderdefinition-name}

配置当前构建器的「名称」属性，并返回自身以便链式调用。

- **参数**
    - `value`（`string`，**必填**）：文本或 ID：「值」。
- **返回值**
    - `OptionSliderDefinition`：字段。

### OptionSliderDefinitionOptions

<!-- ccb-lua-class:OptionSliderDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:5684</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5684)

配置「选项 slider 定义」时传入的选项表。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name</code> | <code>string</code> | 显示名称（或稳定名称）。 |
| <code>context?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「上下文」。 |
| <code>default_level?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「默认等级」。 |
| <code>levels</code> | <code>OptionSliderLevel[]</code> | 列表数组：设置或读取「等级」。 |

### OrderedAmmunitionTypeOptions

<!-- ccb-lua-class:OrderedAmmunitionTypeOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7860</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7860)

用于描述「弹药类型选项」的有序数据定义。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | 显示名称（或稳定名称）。 |
| <code>default_item</code> | <code>string</code> | 文本或 ID：设置或读取「默认物品」。 |

### OrderedMagicType

<!-- ccb-lua-class:OrderedMagicType -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:8024</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L8024)

用于描述「魔法类型」的有序数据定义。

**字段 (14):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id?</code> | <code>string</code> | 唯一标识 ID。 |
| <code>abstract?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「abstract」。 |
| <code>copy_from?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「复制起始」。 |
| <code>get_level_formula?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「读取等级 formula」。 |
| <code>exp_for_level_formula?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「经验值对应等级 formula」。 |
| <code>casting_xp_formula?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「casting xp formula」。 |
| <code>failure_chance_formula?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「failure 概率 formula」。 |
| <code>energy_source?</code> | <code>string&#124;StaticSpellEnergy</code> | 选项取值（可选）：设置或读取「能量来源」。 |
| <code>cannot_cast_flags?</code> | <code>string&#124;string[]</code> | 列表数组（可选）：设置或读取「cannot 施放标记」。 |
| <code>cannot_cast_message?</code> | <code>string&#124;LocalizedText</code> | 可翻译文本（可选）：设置或读取「cannot 施放消息」。 |
| <code>max_book_level?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「最大书籍等级」。 |
| <code>failure_cost_fraction?</code> | <code>number</code> | 数值配置（可选）：设置或读取「failure 消耗 fraction」。 |
| <code>failure_experience_fraction?</code> | <code>number</code> | 数值配置（可选）：设置或读取「failure experience fraction」。 |
| <code>on_failure?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「在 failure」。 |

### OrderedMapExtraCollectionOptions

<!-- ccb-lua-class:OrderedMapExtraCollectionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:8073</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L8073)

用于描述「地图额外 collection 选项」的有序数据定义。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>copy_from?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「复制起始」。 |
| <code>chance?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「概率」。 |
| <code>extras?</code> | <code>WeightedMapExtra[]</code> | 列表数组（可选）：设置或读取「extras」。 |
| <code>add_extras?</code> | <code>WeightedMapExtra[]</code> | 列表数组（可选）：设置或读取「添加 extras」。 |

### OrderedMapExtraGenerator

<!-- ccb-lua-class:OrderedMapExtraGenerator -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7878</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7878)

用于描述「地图额外生成器」的有序数据定义。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>method</code> | <code>&quot;null&quot;&#124;&quot;mapgen&quot;&#124;&quot;update_mapgen&quot;&#124;&quot;map_extra_function&quot;</code> | 选项取值：设置或读取「方法」。 |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

### OrderedMapExtraOptions

<!-- ccb-lua-class:OrderedMapExtraOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7882</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7882)

用于描述「地图额外选项」的有序数据定义。

**字段 (11):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>copy_from?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「复制起始」。 |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | 显示名称（或稳定名称）。 |
| <code>description?</code> | <code>string&#124;LocalizedText</code> | 可读说明文字。 |
| <code>generator?</code> | <code>OrderedMapExtraGenerator</code> | 字段（可选）：设置或读取「生成器」。 |
| <code>symbol?</code> | <code>string</code> | 在地图或列表中显示的单个字符符号（物品未填时默认 `?`）。 |
| <code>color?</code> | <code>string</code> | 显示颜色名。 |
| <code>visibility?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「visibility」。 |
| <code>z_levels?</code> | <code>[integer, integer]</code> | 字段（可选）：设置或读取「z 等级」。 |
| <code>flags?</code> | <code>string[]</code> | 列表数组（可选）：设置或读取「标记」。 |
| <code>add_flags?</code> | <code>string[]</code> | 列表数组（可选）：设置或读取「添加标记」。 |

### OrderedRegionSettingsForest

<!-- ccb-lua-class:OrderedRegionSettingsForest -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7952</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7952)

用于描述「区域设置森林」的有序数据定义。

**字段 (10):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>copy_from?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「复制起始」。 |
| <code>noise_threshold_forest?</code> | <code>number</code> | 数值配置（可选）：设置或读取「noise 阈值森林」。 |
| <code>noise_threshold_forest_thick?</code> | <code>number</code> | 数值配置（可选）：设置或读取「noise 阈值森林 thick」。 |
| <code>noise_threshold_swamp_adjacent_water?</code> | <code>number</code> | 数值配置（可选）：设置或读取「noise 阈值 swamp adjacent 水」。 |
| <code>noise_threshold_swamp_isolated?</code> | <code>number</code> | 数值配置（可选）：设置或读取「noise 阈值 swamp isolated」。 |
| <code>forest_threshold_limit?</code> | <code>number</code> | 数值配置（可选）：设置或读取「森林阈值上限」。 |
| <code>river_floodplain_buffer_distance_min?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「river floodplain buffer 距离最小」。 |
| <code>river_floodplain_buffer_distance_max?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「river floodplain buffer 距离最大」。 |
| <code>forest_threshold_increase?</code> | <code>[number,number,number,number]</code> | 字段（可选）：设置或读取「森林阈值 increase」。 |

### OrderedRegionSettingsForestMapgen

<!-- ccb-lua-class:OrderedRegionSettingsForestMapgen -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7983</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7983)

用于描述「区域设置森林地图生成」的有序数据定义。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>copy_from?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「复制起始」。 |
| <code>biomes?</code> | <code>string[]</code> | 列表数组（可选）：设置或读取「biomes」。 |
| <code>add_biomes?</code> | <code>string[]</code> | 列表数组（可选）：设置或读取「添加 biomes」。 |

### OrderedRegionSettingsForestTrail

<!-- ccb-lua-class:OrderedRegionSettingsForestTrail -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7967</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7967)

用于描述「区域设置森林小径」的有序数据定义。

**字段 (11):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>copy_from?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「复制起始」。 |
| <code>chance?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「概率」。 |
| <code>border_point_chance?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「border 点概率」。 |
| <code>minimum_forest_size?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「最小森林大小」。 |
| <code>random_point_min?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「随机点最小」。 |
| <code>random_point_max?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「随机点最大」。 |
| <code>random_point_size_scalar?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「随机点大小 scalar」。 |
| <code>trailhead_chance?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「trailhead 概率」。 |
| <code>trailhead_road_distance?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「trailhead road 距离」。 |
| <code>trailheads?</code> | <code>RegionWeightedId[]</code> | 列表数组（可选）：设置或读取「trailheads」。 |

### OrderedRegionSettingsLake

<!-- ccb-lua-class:OrderedRegionSettingsLake -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7913</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7913)

用于描述「区域设置湖泊」的有序数据定义。

**字段 (7):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>copy_from?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「复制起始」。 |
| <code>noise_threshold_lake?</code> | <code>number</code> | 数值配置（可选）：设置或读取「noise 阈值湖泊」。 |
| <code>lake_size_min?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「湖泊大小最小」。 |
| <code>lake_depth?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「湖泊深度」。 |
| <code>shore_terrains?</code> | <code>string[]</code> | 列表数组（可选）：设置或读取「shore terrains」。 |
| <code>shore_aliases?</code> | <code>{terrain:string,match:string,alias:string}[]</code> | 列表数组（可选）：设置或读取「shore aliases」。 |

### OrderedRegionSettingsMapExtras

<!-- ccb-lua-class:OrderedRegionSettingsMapExtras -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:8013</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L8013)

用于描述「区域设置地图 extras」的有序数据定义。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>copy_from?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「复制起始」。 |
| <code>extras?</code> | <code>string[]</code> | 列表数组（可选）：设置或读取「extras」。 |
| <code>add_extras?</code> | <code>string[]</code> | 列表数组（可选）：设置或读取「添加 extras」。 |
| <code>remove_extras?</code> | <code>string[]</code> | 列表数组（可选）：设置或读取「移除 extras」。 |

### OrderedRegionSettingsOcean

<!-- ccb-lua-class:OrderedRegionSettingsOcean -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7925</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7925)

用于描述「区域设置海洋」的有序数据定义。

**字段 (10):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>copy_from?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「复制起始」。 |
| <code>noise_threshold_ocean?</code> | <code>number</code> | 数值配置（可选）：设置或读取「noise 阈值海洋」。 |
| <code>ocean_size_min?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「海洋大小最小」。 |
| <code>ocean_depth?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「海洋深度」。 |
| <code>sandy_beach_width?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「sandy beach 宽度」。 |
| <code>ocean_start_north?</code> | <code>integer&#124;false</code> | 选项取值（可选）：设置或读取「海洋开始 north」。 |
| <code>ocean_start_east?</code> | <code>integer&#124;false</code> | 选项取值（可选）：设置或读取「海洋开始 east」。 |
| <code>ocean_start_west?</code> | <code>integer&#124;false</code> | 选项取值（可选）：设置或读取「海洋开始 west」。 |
| <code>ocean_start_south?</code> | <code>integer&#124;false</code> | 选项取值（可选）：设置或读取「海洋开始 south」。 |

### OrderedRegionSettingsRavine

<!-- ccb-lua-class:OrderedRegionSettingsRavine -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7940</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7940)

用于描述「区域设置 ravine」的有序数据定义。

**字段 (7):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>copy_from?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「复制起始」。 |
| <code>num_ravines?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「数值 ravines」。 |
| <code>ravine_width?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「ravine 宽度」。 |
| <code>ravine_range?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「ravine 范围」。 |
| <code>ravine_depth?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「ravine 深度」。 |
| <code>bottom_terrain?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「bottom 地形」。 |

### OrderedRegionSettingsRiver

<!-- ccb-lua-class:OrderedRegionSettingsRiver -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7901</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7901)

用于描述「区域设置 river」的有序数据定义。

**字段 (7):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>copy_from?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「复制起始」。 |
| <code>river_scale?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「river 比例尺」。 |
| <code>river_frequency?</code> | <code>number</code> | 数值配置（可选）：设置或读取「river 频率」。 |
| <code>river_branch_chance?</code> | <code>number</code> | 数值配置（可选）：设置或读取「river branch 概率」。 |
| <code>river_branch_remerge_chance?</code> | <code>number</code> | 数值配置（可选）：设置或读取「river branch remerge 概率」。 |
| <code>river_branch_scale_decrease?</code> | <code>number</code> | 数值配置（可选）：设置或读取「river branch 比例尺 decrease」。 |

### OrderedRegionSettingsTerrainFurniture

<!-- ccb-lua-class:OrderedRegionSettingsTerrainFurniture -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7992</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7992)

用于描述「区域设置地形家具」的有序数据定义。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>copy_from?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「复制起始」。 |
| <code>replacements?</code> | <code>string[]</code> | 列表数组（可选）：设置或读取「replacements」。 |

### OrderedRegionTerrainFurniture

<!-- ccb-lua-class:OrderedRegionTerrainFurniture -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:8000</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L8000)

用于描述「区域地形家具」的有序数据定义。

**字段 (8):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>copy_from?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「复制起始」。 |
| <code>terrain?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「地形」。 |
| <code>furniture?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「家具」。 |
| <code>terrain_choices?</code> | <code>RegionWeightedId[]</code> | 列表数组（可选）：设置或读取「地形选项」。 |
| <code>furniture_choices?</code> | <code>RegionWeightedId[]</code> | 列表数组（可选）：设置或读取「家具选项」。 |
| <code>add_terrain_choices?</code> | <code>RegionWeightedId[]</code> | 列表数组（可选）：设置或读取「添加地形选项」。 |
| <code>add_furniture_choices?</code> | <code>RegionWeightedId[]</code> | 列表数组（可选）：设置或读取「添加家具选项」。 |

### OrderedSpellStat

<!-- ccb-lua-class:OrderedSpellStat -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:21159</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L21159)

用于描述「法术属性」的有序数据定义。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>handler</code> | <code>string</code> | 文本或 ID：设置或读取「回调」。 |
| <code>fallback</code> | <code>number</code> | 数值配置：设置或读取「默认值」。 |

### OrderedVehiclePartLocationOptions

<!-- ccb-lua-class:OrderedVehiclePartLocationOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7868</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7868)

用于描述「载具部件位置选项」的有序数据定义。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name</code> | <code>string&#124;LocalizedText</code> | 显示名称（或稳定名称）。 |
| <code>description?</code> | <code>string&#124;LocalizedText</code> | 可读说明文字。 |
| <code>z_order?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「z 顺序」。 |
| <code>list_order?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「列表顺序」。 |

### OverlayOrderDefinition

<!-- ccb-lua-class:OverlayOrderDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4048</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4048)

「overlay 顺序」的链式构建器对象。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (1):**

<!-- ccb-lua-function:OverlayOrderDefinition.mutation -->
#### `OverlayOrderDefinition:mutation(mutation_id, order)` {#overlayorderdefinition-mutation}

配置当前构建器的「突变」属性，并返回自身以便链式调用。

- **参数**
    - `mutation_id`（`string`，**必填**）：文本或 ID：「突变 ID」。
    - `order`（`integer`，**必填**）：数值配置：「顺序」。
- **返回值**
    - `OverlayOrderDefinition`：字段。

### OvermapConnectionDefinition

<!-- ccb-lua-class:OvermapConnectionDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2337</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2337)

用于描述「connection 定义」的大地图相关类型。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (1):**

<!-- ccb-lua-function:OvermapConnectionDefinition.subtype -->
#### `OvermapConnectionDefinition:subtype(terrain, basic_cost, locations, orthogonal, perpendicular_crossing)` {#overmapconnectiondefinition-subtype}

配置当前构建器的「subtype」属性，并返回自身以便链式调用。

- **参数**
    - `terrain`（`string`，**必填**）：文本或 ID：「地形」。
    - `basic_cost`（`integer`，**必填**）：数值配置：「basic 消耗」。
    - `locations`（`string[]`，**必填**）：列表数组：「locations」。
    - `orthogonal`（`boolean`，**必填**）：布尔开关：「orthogonal」。
    - `perpendicular_crossing`（`boolean`，**必填**）：布尔开关：「perpendicular crossing」。
- **返回值**
    - `OvermapConnectionDefinition`：字段。

### OvermapConnectionDefinitionOptions

<!-- ccb-lua-class:OvermapConnectionDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2334</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2334)

用于描述「connection 定义选项」的大地图相关类型。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

### OvermapLandUseCodeDefinition

<!-- ccb-lua-class:OvermapLandUseCodeDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3548</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3548)

用于描述「land 使用代码定义」的大地图相关类型。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

### OvermapLandUseCodeDefinitionOptions

<!-- ccb-lua-class:OvermapLandUseCodeDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3540</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3540)

用于描述「land 使用代码定义选项」的大地图相关类型。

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

用于描述「位置定义」的大地图相关类型。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (2):**

<!-- ccb-lua-function:OvermapLocationDefinition.terrain -->
#### `OvermapLocationDefinition:terrain(terrain_type_id)` {#overmaplocationdefinition-terrain}

配置当前构建器的「地形」属性，并返回自身以便链式调用。

- **参数**
    - `terrain_type_id`（`string`，**必填**）：文本或 ID：「地形类型 ID」。
- **返回值**
    - `OvermapLocationDefinition`：字段。

<!-- ccb-lua-function:OvermapLocationDefinition.terrain_flag -->
#### `OvermapLocationDefinition:terrain_flag(flag)` {#overmaplocationdefinition-terrain_flag}

配置当前构建器的「地形标记」属性，并返回自身以便链式调用。

- **参数**
    - `flag`（`string`，**必填**）：文本或 ID：「标记」。
- **返回值**
    - `OvermapLocationDefinition`：字段。

### OvermapLocationDefinitionOptions

<!-- ccb-lua-class:OvermapLocationDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3572</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3572)

用于描述「位置定义选项」的大地图相关类型。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>terrains?</code> | <code>string[]</code> | 列表数组（可选）：设置或读取「terrains」。 |
| <code>flags?</code> | <code>string[]</code> | 列表数组（可选）：设置或读取「标记」。 |

### OvermapSpecialDefinition

<!-- ccb-lua-class:OvermapSpecialDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6680</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6680)

用于描述「特殊定义」的大地图相关类型。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

### OvermapSpecialDefinitionOptions

<!-- ccb-lua-class:OvermapSpecialDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6664</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6664)

用于描述「特殊定义选项」的大地图相关类型。

**字段 (14):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>condition_handler?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「条件回调」。 |
| <code>on_place?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「在地点」。 |
| <code>terrains?</code> | <code>OvermapSpecialTerrainOptions[]</code> | 列表数组（可选）：设置或读取「terrains」。 |
| <code>mutable_overmaps?</code> | <code>table&lt;string, MutableOvermapSpecialTerrainOptions&gt;</code> | 映射配置表（可选）：设置或读取「mutable overmaps」。 |
| <code>overmaps?</code> | <code>table&lt;string, MutableOvermapSpecialTerrainOptions&gt;</code> | 映射配置表（可选）：设置或读取「overmaps」。 |
| <code>connections?</code> | <code>OvermapSpecialConnectionOptions[]</code> | 列表数组（可选）：设置或读取「connections」。 |
| <code>locations?</code> | <code>string[]</code> | 列表数组（可选）：设置或读取「locations」。 |
| <code>flags?</code> | <code>string[]</code> | 列表数组（可选）：设置或读取「标记」。 |
| <code>city_size?</code> | <code>integer[]</code> | 列表数组（可选）：设置或读取「城市大小」。 |
| <code>city_distance?</code> | <code>integer[]</code> | 列表数组（可选）：设置或读取「城市距离」。 |
| <code>occurrences?</code> | <code>integer[]</code> | 列表数组（可选）：设置或读取「occurrences」。 |
| <code>priority?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「优先级」。 |
| <code>rotate?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「rotate」。 |

### OvermapTerrainDefinition

<!-- ccb-lua-class:OvermapTerrainDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6637</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6637)

用于描述「地形定义」的大地图相关类型。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

### OvermapTerrainDefinitionOptions

<!-- ccb-lua-class:OvermapTerrainDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6623</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6623)

用于描述「地形定义选项」的大地图相关类型。

**字段 (12):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | 显示名称（或稳定名称）。 |
| <code>symbol?</code> | <code>string</code> | 在地图或列表中显示的单个字符符号（物品未填时默认 `?`）。 |
| <code>color?</code> | <code>string</code> | 显示颜色名。 |
| <code>see_cost?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「看见消耗」。 |
| <code>travel_cost?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「travel 消耗」。 |
| <code>on_entry?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「在条目」。 |
| <code>on_exit?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「在 exit」。 |
| <code>default_map_data?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「默认地图数据」。 |
| <code>vision_levels?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「vision 等级」。 |
| <code>monster_density?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「怪物 density」。 |
| <code>flags?</code> | <code>string[]</code> | 列表数组（可选）：设置或读取「标记」。 |

### OvermapTileToken

<!-- ccb-lua-class:OvermapTileToken -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:515</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L515)

用于描述「方格令牌」的大地图相关类型。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>position</code> | <code>TripointCoord</code> | 三维地图坐标：设置或读取「坐标」。 |
| <code>runtime_generation</code> | <code>integer</code> | 数值配置：设置或读取「运行时世代」。 |
| <code>world_generation</code> | <code>integer</code> | 数值配置：设置或读取「世界世代」。 |
| <code>owner_generation</code> | <code>integer</code> | 数值配置：设置或读取「所属方世代」。 |
| <code>is_valid</code> | <code>fun(self: OvermapTileToken): boolean</code> | 回调函数：设置或读取「是否是否有效」。 |
| <code>__tostring</code> | <code>fun(self: OvermapTileToken): string</code> | 回调函数：设置或读取「tostring」。 |

**运算符:** <code>eq(OvermapTileToken): boolean Equality compares the absolute OMT position and runtime/world/owner identity generations.</code>

### OvermapVisionDefinition

<!-- ccb-lua-class:OvermapVisionDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3561</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3561)

用于描述「vision 定义」的大地图相关类型。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (2):**

<!-- ccb-lua-function:OvermapVisionDefinition.appearance -->
#### `OvermapVisionDefinition:appearance(options)` {#overmapvisiondefinition-appearance}

配置当前构建器的「appearance」属性，并返回自身以便链式调用。

- **参数**
    - `options`（`OvermapVisionAppearanceOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `OvermapVisionDefinition`：字段。

<!-- ccb-lua-function:OvermapVisionDefinition.blend_adjacent -->
#### `OvermapVisionDefinition:blend_adjacent()` {#overmapvisiondefinition-blend_adjacent}

配置当前构建器的「blend adjacent」属性，并返回自身以便链式调用。

- **参数**
    - 无需传参
- **返回值**
    - `OvermapVisionDefinition`：字段。

### OvermapVisionDefinitionOptions

<!-- ccb-lua-class:OvermapVisionDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3552</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3552)

用于描述「vision 定义选项」的大地图相关类型。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

### PlantLifecycleDefinition

<!-- ccb-lua-class:PlantLifecycleDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7017</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7017)

「plant lifecycle」的链式构建器对象。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>any</code> | 唯一标识 ID。 |
| <code>on</code> | <code>any</code> | 字段：设置或读取「在」。 |

### PlaylistDefinition

<!-- ccb-lua-class:PlaylistDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4204</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4204)

「playlist」的链式构建器对象。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (1):**

<!-- ccb-lua-function:PlaylistDefinition.track -->
#### `PlaylistDefinition:track(relative_file, volume)` {#playlistdefinition-track}

配置当前构建器的「track」属性，并返回自身以便链式调用。

- **参数**
    - `relative_file`（`string`，**必填**）：文本或 ID：「relative 文件」。
    - `volume`（`integer`，可选）：数值配置：「体积」。
- **返回值**
    - `PlaylistDefinition`：字段。

### PlaylistDefinitionOptions

<!-- ccb-lua-class:PlaylistDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4200</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4200)

配置「playlist 定义」时传入的选项表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>shuffle?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「shuffle」。 |

### PostProcessGeneratorDefinition

<!-- ccb-lua-class:PostProcessGeneratorDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7021</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7021)

「后置 process 生成器」的链式构建器对象。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>any</code> | 唯一标识 ID。 |
| <code>stage</code> | <code>any</code> | 字段：设置或读取「stage」。 |

### ProfessionDefinition

<!-- ccb-lua-class:ProfessionDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7025</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7025)

「职业」的链式构建器对象。

**字段 (18):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>addiction</code> | <code>any</code> | 字段：设置或读取「成瘾」。 |
| <code>cbm</code> | <code>any</code> | 字段：设置或读取「cbm」。 |
| <code>flag</code> | <code>any</code> | 字段：设置或读取「标记」。 |
| <code>forbid_trait</code> | <code>any</code> | 字段：设置或读取「forbid 特性」。 |
| <code>hobby</code> | <code>any</code> | 字段：设置或读取「hobby」。 |
| <code>id</code> | <code>any</code> | 唯一标识 ID。 |
| <code>items</code> | <code>any</code> | 当前页返回的结果数组。 |
| <code>martial_art</code> | <code>any</code> | 字段：设置或读取「武术 art」。 |
| <code>martial_art_choice</code> | <code>any</code> | 字段：设置或读取「武术 art 选项」。 |
| <code>mission</code> | <code>any</code> | 字段：设置或读取「任务」。 |
| <code>on_start</code> | <code>any</code> | 字段：设置或读取「在开始」。 |
| <code>pet</code> | <code>any</code> | 字段：设置或读取「宠物」。 |
| <code>proficiency</code> | <code>any</code> | 字段：设置或读取「专长」。 |
| <code>recipe</code> | <code>any</code> | 字段：设置或读取「配方」。 |
| <code>requirement</code> | <code>any</code> | 字段：设置或读取「材料需求」。 |
| <code>skill</code> | <code>any</code> | 字段：设置或读取「技能」。 |
| <code>spell</code> | <code>any</code> | 字段：设置或读取「法术」。 |
| <code>trait</code> | <code>any</code> | 字段：设置或读取「特性」。 |

### ProfessionDefinitionOptions

<!-- ccb-lua-class:ProfessionDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7493</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7493)

配置「职业定义」时传入的选项表。

**字段 (8):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | 显示名称（或稳定名称）。 |
| <code>name_male?</code> | <code>string&#124;LocalizedText</code> | 可翻译文本（可选）：设置或读取「名称 male」。 |
| <code>name_female?</code> | <code>string&#124;LocalizedText</code> | 可翻译文本（可选）：设置或读取「名称 female」。 |
| <code>description?</code> | <code>string&#124;LocalizedText</code> | 可读说明文字。 |
| <code>description_male?</code> | <code>string&#124;LocalizedText</code> | 可翻译文本（可选）：设置或读取「说明 male」。 |
| <code>description_female?</code> | <code>string&#124;LocalizedText</code> | 可翻译文本（可选）：设置或读取「说明 female」。 |
| <code>[string]</code> | <code>any</code> | 允许附带的其他扩展键值。 |

### ProfessionGroupDefinition

<!-- ccb-lua-class:ProfessionGroupDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3592</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3592)

「职业分组」的链式构建器对象。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (1):**

<!-- ccb-lua-function:ProfessionGroupDefinition.profession -->
#### `ProfessionGroupDefinition:profession(profession_id)` {#professiongroupdefinition-profession}

配置当前构建器的「职业」属性，并返回自身以便链式调用。

- **参数**
    - `profession_id`（`string`，**必填**）：文本或 ID：「职业 ID」。
- **返回值**
    - `ProfessionGroupDefinition`：字段。

### ProfessionGroupDefinitionOptions

<!-- ccb-lua-class:ProfessionGroupDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3589</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3589)

配置「职业分组定义」时传入的选项表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

### ProfessionItemBonusDefinition

<!-- ccb-lua-class:ProfessionItemBonusDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7045</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7045)

「职业物品加成」的链式构建器对象。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>any</code> | 唯一标识 ID。 |
| <code>when</code> | <code>any</code> | 字段：设置或读取「条件」。 |

### ProfessionItemSubstitutionDefinition

<!-- ccb-lua-class:ProfessionItemSubstitutionDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7049</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7049)

「职业物品 substitution」的链式构建器对象。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>any</code> | 唯一标识 ID。 |
| <code>when</code> | <code>any</code> | 字段：设置或读取「条件」。 |

### ProficiencyCategoryDefinition

<!-- ccb-lua-class:ProficiencyCategoryDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6426</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6426)

「专长分类」的链式构建器对象。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

### ProficiencyCategoryDefinitionOptions

<!-- ccb-lua-class:ProficiencyCategoryDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6421</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6421)

配置「专长分类定义」时传入的选项表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | 显示名称（或稳定名称）。 |
| <code>description</code> | <code>string&#124;LocalizedText</code> | 可读说明文字。 |

### ProficiencyDefinition

<!-- ccb-lua-class:ProficiencyDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6444</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6444)

「专长」的链式构建器对象。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (2):**

<!-- ccb-lua-function:ProficiencyDefinition.bonus -->
#### `ProficiencyDefinition:bonus(category, attribute, value)` {#proficiencydefinition-bonus}

配置当前构建器的「加成」属性，并返回自身以便链式调用。

- **参数**
    - `category`（`string`，**必填**）：文本或 ID：「分类」。
    - `attribute`（`'strength'|'dexterity'|'intelligence'|'perception'|'stamina'`，**必填**）：选项取值：「属性」。
    - `value`（`number`，**必填**）：数值配置：「值」。
- **返回值**
    - `ProficiencyDefinition`：字段。

<!-- ccb-lua-function:ProficiencyDefinition.requires -->
#### `ProficiencyDefinition:requires(proficiency_id)` {#proficiencydefinition-requires}

配置当前构建器的「需要」属性，并返回自身以便链式调用。

- **参数**
    - `proficiency_id`（`string`，**必填**）：文本或 ID：「专长 ID」。
- **返回值**
    - `ProficiencyDefinition`：字段。

### ProficiencyDefinitionOptions

<!-- ccb-lua-class:ProficiencyDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6430</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6430)

配置「专长定义」时传入的选项表。

**字段 (12):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | 显示名称（或稳定名称）。 |
| <code>description</code> | <code>string&#124;LocalizedText</code> | 可读说明文字。 |
| <code>category</code> | <code>string</code> | 文本或 ID：设置或读取「分类」。 |
| <code>time_to_learn_turns?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「时间到学习回合数」。 |
| <code>time_multiplier?</code> | <code>number</code> | 数值配置（可选）：设置或读取「时间倍率」。 |
| <code>skill_penalty?</code> | <code>number</code> | 数值配置（可选）：设置或读取「技能 penalty」。 |
| <code>weakpoint_bonus?</code> | <code>number</code> | 数值配置（可选）：设置或读取「weakpoint 加成」。 |
| <code>weakpoint_penalty?</code> | <code>number</code> | 数值配置（可选）：设置或读取「weakpoint penalty」。 |
| <code>can_learn?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「是否能学习」。 |
| <code>ignore_focus?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「ignore 专注」。 |
| <code>teachable?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「teachable」。 |

### RecipeCategoryDefinition

<!-- ccb-lua-class:RecipeCategoryDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6413</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6413)

用于描述「分类定义」的配方相关类型。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (1):**

<!-- ccb-lua-function:RecipeCategoryDefinition.subcategory -->
#### `RecipeCategoryDefinition:subcategory(id)` {#recipecategorydefinition-subcategory}

配置当前构建器的「子分类」属性，并返回自身以便链式调用。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `RecipeCategoryDefinition`：字段。

### RecipeCategoryDefinitionOptions

<!-- ccb-lua-class:RecipeCategoryDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6406</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6406)

用于描述「分类定义选项」的配方相关类型。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>hidden?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「hidden」。 |
| <code>practice?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「练习」。 |
| <code>building?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「建筑」。 |
| <code>wildcard?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「wildcard」。 |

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

配置当前构建器的「批量折扣」属性，并返回自身以便链式调用。

- **参数**
    - `maximum_percent`（`number`，**必填**）：数值配置：「最大 percent」。
    - `at_batch`（`integer`，**必填**）：数值配置：「at 批量」。
- **返回值**
    - `RecipeDefinition`：字段。

<!-- ccb-lua-function:RecipeDefinition.batch_setup -->
#### `RecipeDefinition:batch_setup(setup_moves, max_batch)` {#recipedefinition-batch_setup}

配置当前构建器的「批量初始化」属性，并返回自身以便链式调用。

- **参数**
    - `setup_moves`（`integer`，**必填**）：数值配置：「初始化耗时」。
    - `max_batch`（`integer`，可选）：数值配置：「最大批量」。
- **返回值**
    - `RecipeDefinition`：字段。

<!-- ccb-lua-function:RecipeDefinition.book -->
#### `RecipeDefinition:book(item_id, skill_level, options)` {#recipedefinition-book}

配置当前构建器的「书籍」属性，并返回自身以便链式调用。

- **参数**
    - `item_id`（`string`，**必填**）：文本或 ID：「物品 ID」。
    - `skill_level`（`integer`，可选）：数值配置：「技能等级」。
    - `options`（`RecipeBookOptions`，可选）：字段：「选项」。
- **返回值**
    - `RecipeDefinition`：字段。

<!-- ccb-lua-function:RecipeDefinition.byproduct -->
#### `RecipeDefinition:byproduct(item_id, count)` {#recipedefinition-byproduct}

配置当前构建器的「副产物」属性，并返回自身以便链式调用。

- **参数**
    - `item_id`（`string`，**必填**）：文本或 ID：「物品 ID」。
    - `count`（`integer`，**必填**）：数值配置：「数量」。
- **返回值**
    - `RecipeDefinition`：字段。

<!-- ccb-lua-function:RecipeDefinition.byproducts_from_group -->
#### `RecipeDefinition:byproducts_from_group(item_group_id)` {#recipedefinition-byproducts_from_group}

配置当前构建器的「副产物起始分组」属性，并返回自身以便链式调用。

- **参数**
    - `item_group_id`（`string`，**必填**）：文本或 ID：「物品分组 ID」。
- **返回值**
    - `RecipeDefinition`：字段。

<!-- ccb-lua-function:RecipeDefinition.camp_blueprint -->
#### `RecipeDefinition:camp_blueprint(options)` {#recipedefinition-camp_blueprint}

配置当前构建器的「营地蓝图」属性，并返回自身以便链式调用。

- **参数**
    - `options`（`CampBlueprintOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `RecipeDefinition`：字段。

<!-- ccb-lua-function:RecipeDefinition.component -->
#### `RecipeDefinition:component(id, count, requirement, recoverable)` {#recipedefinition-component}

给配方添加一项必选材料（若想让玩家“几选一”，用 `:component_any`）。

- **参数**
    - `id`（`string`，**必填**）：材料物品 ID 或材料需求包 ID。
    - `count`（`integer`，**必填**）：所需数量。
    - `requirement`（`boolean`，可选）：可选，为 `true` 时表示 `id` 指向 `Requirement` 需求包。
    - `recoverable`（`boolean`，可选）：可选，拆解时能否回收此材料，默认 `true`。
- **返回值**
    - 返回自身以便链式调用。

<!-- ccb-lua-function:RecipeDefinition.component_any -->
#### `RecipeDefinition:component_any(choices)` {#recipedefinition-component_any}

给配方添加一组“满足其中任意一项即可”的材料选项（最多 128 项）。

- **参数**
    - `choices`（`RecipeComponentAlternative[]`，**必填**）：选项数组，每项含 `id`、可选 `count`（默认 `1`）与可选 `recoverable`（默认 `true`）。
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

配置当前构建器的「时长耗时」属性，并返回自身以便链式调用。

- **参数**
    - `moves`（`integer`，**必填**）：数值配置：「耗时」。
- **返回值**
    - `RecipeDefinition`：字段。

<!-- ccb-lua-function:RecipeDefinition.learn_automatically -->
#### `RecipeDefinition:learn_automatically(skill_id, level)` {#recipedefinition-learn_automatically}

配置当前构建器的「学习 automatically」属性，并返回自身以便链式调用。

- **参数**
    - `skill_id`（`string`，**必填**）：文本或 ID：「技能 ID」。
    - `level`（`integer`，**必填**）：数值配置：「等级」。
- **返回值**
    - `RecipeDefinition`：字段。

<!-- ccb-lua-function:RecipeDefinition.learn_by_disassembly -->
#### `RecipeDefinition:learn_by_disassembly(skill_id, level)` {#recipedefinition-learn_by_disassembly}

配置当前构建器的「学习按拆解」属性，并返回自身以便链式调用。

- **参数**
    - `skill_id`（`string`，**必填**）：文本或 ID：「技能 ID」。
    - `level`（`integer`，**必填**）：数值配置：「等级」。
- **返回值**
    - `RecipeDefinition`：字段。

<!-- ccb-lua-function:RecipeDefinition.on_complete -->
#### `RecipeDefinition:on_complete(handler_id)` {#recipedefinition-on_complete}

配置当前构建器的「在完成」属性，并返回自身以便链式调用。

- **参数**
    - `handler_id`（`string`，**必填**）：文本或 ID：「回调 ID」。
- **返回值**
    - `RecipeDefinition`：字段。

<!-- ccb-lua-function:RecipeDefinition.proficiency -->
#### `RecipeDefinition:proficiency(proficiency_id, options)` {#recipedefinition-proficiency}

配置当前构建器的「专长」属性，并返回自身以便链式调用。

- **参数**
    - `proficiency_id`（`string`，**必填**）：文本或 ID：「专长 ID」。
    - `options`（`RecipeProficiencyOptions`，可选）：字段：「选项」。
- **返回值**
    - `RecipeDefinition`：字段。

<!-- ccb-lua-function:RecipeDefinition.quality -->
#### `RecipeDefinition:quality(id, level, count)` {#recipedefinition-quality}

配置当前构建器的「工具品质」属性，并返回自身以便链式调用。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
    - `level`（`integer`，**必填**）：数值配置：「等级」。
    - `count`（`integer`，**必填**）：数值配置：「数量」。
- **返回值**
    - `RecipeDefinition`：字段。

<!-- ccb-lua-function:RecipeDefinition.quality_any -->
#### `RecipeDefinition:quality_any(choices)` {#recipedefinition-quality_any}

配置当前构建器的「工具品质 any」属性，并返回自身以便链式调用。

- **参数**
    - `choices`（`RequirementQualityAlternative[]`，**必填**）：列表数组：「选项」。
- **返回值**
    - `RecipeDefinition`：字段。

<!-- ccb-lua-function:RecipeDefinition.remove_result_flag -->
#### `RecipeDefinition:remove_result_flag(flag_id)` {#recipedefinition-remove_result_flag}

配置当前构建器的「移除结果标记」属性，并返回自身以便链式调用。

- **参数**
    - `flag_id`（`string`，**必填**）：文本或 ID：「标记 ID」。
- **返回值**
    - `RecipeDefinition`：字段。

<!-- ccb-lua-function:RecipeDefinition.requirement -->
#### `RecipeDefinition:requirement(requirement_id, multiplier)` {#recipedefinition-requirement}

配置当前构建器的「材料需求」属性，并返回自身以便链式调用。

- **参数**
    - `requirement_id`（`string`，**必填**）：文本或 ID：「材料需求 ID」。
    - `multiplier`（`integer`，**必填**）：数值配置：「倍率」。
- **返回值**
    - `RecipeDefinition`：字段。

<!-- ccb-lua-function:RecipeDefinition.requires_skill -->
#### `RecipeDefinition:requires_skill(id, level)` {#recipedefinition-requires_skill}

配置当前构建器的「需要技能」属性，并返回自身以便链式调用。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
    - `level`（`integer`，**必填**）：数值配置：「等级」。
- **返回值**
    - `RecipeDefinition`：字段。

<!-- ccb-lua-function:RecipeDefinition.requires_stat -->
#### `RecipeDefinition:requires_stat(name, minimum)` {#recipedefinition-requires_stat}

配置当前构建器的「需要属性」属性，并返回自身以便链式调用。

- **参数**
    - `name`（`"strength"|"dexterity"|"intelligence"|"perception"`，**必填**）：选项取值：「名称」。
    - `minimum`（`integer`，**必填**）：数值配置：「最小」。
- **返回值**
    - `RecipeDefinition`：字段。

<!-- ccb-lua-function:RecipeDefinition.result_charges -->
#### `RecipeDefinition:result_charges(charges)` {#recipedefinition-result_charges}

配置当前构建器的「结果充能次数」属性，并返回自身以便链式调用。

- **参数**
    - `charges`（`integer`，**必填**）：数值配置：「充能次数」。
- **返回值**
    - `RecipeDefinition`：字段。

<!-- ccb-lua-function:RecipeDefinition.step -->
#### `RecipeDefinition:step(options)` {#recipedefinition-step}

配置当前构建器的「步骤」属性，并返回自身以便链式调用。

- **参数**
    - `options`（`RecipeStepOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `RecipeDefinition`：字段。

<!-- ccb-lua-function:RecipeDefinition.tool -->
#### `RecipeDefinition:tool(id, count, requirement)` {#recipedefinition-tool}

配置当前构建器的「工具」属性，并返回自身以便链式调用。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
    - `count`（`integer`，**必填**）：数值配置：「数量」。
    - `requirement`（`boolean`，可选）：布尔开关：「材料需求」。
- **返回值**
    - `RecipeDefinition`：字段。

<!-- ccb-lua-function:RecipeDefinition.tool_any -->
#### `RecipeDefinition:tool_any(choices)` {#recipedefinition-tool_any}

给配方添加一组“任选其一”的工具选项（`count` 与 `charges` 不能同时填写）。

- **参数**
    - `choices`（`RecipeToolAlternative[]`，**必填**）：工具选项数组，最多 128 项。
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

配置当前构建器的「工具充能次数」属性，并返回自身以便链式调用。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
    - `charges`（`integer`，**必填**）：数值配置：「充能次数」。
    - `requirement`（`boolean`，可选）：布尔开关：「材料需求」。
- **返回值**
    - `RecipeDefinition`：字段。

### RecipeDefinitionOptions

<!-- ccb-lua-class:RecipeDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:1850</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L1850)

新建合成或拆解配方时的配置表（普通配方默认分类 `CC_OTHER`/`CSC_OTHER_OTHER` 且 `autolearn = true`）。

**字段 (28):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>obsolete?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「obsolete」。 |
| <code>result_multiplier?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「结果倍率」。 |
| <code>result?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「结果」。 |
| <code>scripted_output?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「scripted 输出」。 |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | 显示名称（或稳定名称）。 |
| <code>description?</code> | <code>string&#124;LocalizedText</code> | 可读说明文字。 |
| <code>flags?</code> | <code>string[]</code> | 列表数组（可选）：设置或读取「标记」。 |
| <code>category?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「分类」。 |
| <code>subcategory?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「子分类」。 |
| <code>skill?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「技能」。 |
| <code>difficulty?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「难度」。 |
| <code>duration_moves?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「时长耗时」。 |
| <code>autolearn?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「自动学会」。 |
| <code>never_learn?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「never 学习」。 |
| <code>reversible?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「可拆解」。 |
| <code>disassembly_moves?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「拆解耗时」。 |
| <code>variant?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「variant」。 |
| <code>contained?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「contained」。 |
| <code>container?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「容器」。 |
| <code>container_variant?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「容器 variant」。 |
| <code>sealed?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「密封」。 |
| <code>practice?</code> | <code>boolean&#124;RecipePracticeOptions</code> | 选项取值（可选）：设置或读取「练习」。 |
| <code>character_resources?</code> | <code>RecipeCharacterResources</code> | 字段（可选）：设置或读取「角色 resources」。 |
| <code>uncraft?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「拆解」。 |
| <code>activity_level?</code> | <code>number</code> | 数值配置（可选）：设置或读取「活动等级」。 |
| <code>morale_bonus?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「士气加成」。 |
| <code>morale_duration_turns?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「士气时长回合数」。 |

### RecipeGroupDefinition

<!-- ccb-lua-class:RecipeGroupDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2161</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2161)

用于描述「分组定义」的配方相关类型。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (3):**

<!-- ccb-lua-function:RecipeGroupDefinition.recipe -->
#### `RecipeGroupDefinition:recipe(recipe_id, description)` {#recipegroupdefinition-recipe}

配置当前构建器的「配方」属性，并返回自身以便链式调用。

- **参数**
    - `recipe_id`（`string`，**必填**）：文本或 ID：「配方 ID」。
    - `description`（`string|LocalizedText`，**必填**）：可翻译文本：「说明」。
- **返回值**
    - `RecipeGroupDefinition`：字段。

<!-- ccb-lua-function:RecipeGroupDefinition.terrain -->
#### `RecipeGroupDefinition:terrain(recipe_id, overmap_terrain, match_type)` {#recipegroupdefinition-terrain}

配置当前构建器的「地形」属性，并返回自身以便链式调用。

- **参数**
    - `recipe_id`（`string`，**必填**）：文本或 ID：「配方 ID」。
    - `overmap_terrain`（`string`，**必填**）：文本或 ID：「大地图地形」。
    - `match_type`（`'EXACT'|'TYPE'|'SUBTYPE'|'PREFIX'|'CONTAINS'`，**必填**）：选项取值：「match 类型」。
- **返回值**
    - `RecipeGroupDefinition`：字段。

<!-- ccb-lua-function:RecipeGroupDefinition.terrain_parameter -->
#### `RecipeGroupDefinition:terrain_parameter(recipe_id, parameter, values)` {#recipegroupdefinition-terrain_parameter}

配置当前构建器的「地形 parameter」属性，并返回自身以便链式调用。

- **参数**
    - `recipe_id`（`string`，**必填**）：文本或 ID：「配方 ID」。
    - `parameter`（`string`，**必填**）：文本或 ID：「parameter」。
    - `values`（`string[]`，**必填**）：列表数组：「数值」。
- **返回值**
    - `RecipeGroupDefinition`：字段。

### RecipeGroupDefinitionOptions

<!-- ccb-lua-class:RecipeGroupDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2157</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2157)

用于描述「分组定义选项」的配方相关类型。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>building_type?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「建筑类型」。 |

### RegionSettingsCityDefinition

<!-- ccb-lua-class:RegionSettingsCityDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:5968</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5968)

用于描述「设置城市定义」的区域生成相关类型。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (17):**

<!-- ccb-lua-function:RegionSettingsCityDefinition.add_house -->
#### `RegionSettingsCityDefinition:add_house(special_id, weight)` {#regionsettingscitydefinition-add_house}

配置当前构建器的「添加 house」属性，并返回自身以便链式调用。

- **参数**
    - `special_id`（`string`，**必填**）：文本或 ID：「特殊 ID」。
    - `weight`（`integer`，**必填**）：数值配置：「重量」。
- **返回值**
    - `RegionSettingsCityDefinition`：字段。

<!-- ccb-lua-function:RegionSettingsCityDefinition.add_park -->
#### `RegionSettingsCityDefinition:add_park(special_id, weight)` {#regionsettingscitydefinition-add_park}

配置当前构建器的「添加 park」属性，并返回自身以便链式调用。

- **参数**
    - `special_id`（`string`，**必填**）：文本或 ID：「特殊 ID」。
    - `weight`（`integer`，**必填**）：数值配置：「重量」。
- **返回值**
    - `RegionSettingsCityDefinition`：字段。

<!-- ccb-lua-function:RegionSettingsCityDefinition.add_shop -->
#### `RegionSettingsCityDefinition:add_shop(special_id, weight)` {#regionsettingscitydefinition-add_shop}

配置当前构建器的「添加商店」属性，并返回自身以便链式调用。

- **参数**
    - `special_id`（`string`，**必填**）：文本或 ID：「特殊 ID」。
    - `weight`（`integer`，**必填**）：数值配置：「重量」。
- **返回值**
    - `RegionSettingsCityDefinition`：字段。

<!-- ccb-lua-function:RegionSettingsCityDefinition.city_size -->
#### `RegionSettingsCityDefinition:city_size(value)` {#regionsettingscitydefinition-city_size}

配置当前构建器的「城市大小」属性，并返回自身以便链式调用。

- **参数**
    - `value`（`integer`，**必填**）：数值配置：「值」。
- **返回值**
    - `RegionSettingsCityDefinition`：字段。

<!-- ccb-lua-function:RegionSettingsCityDefinition.city_spacing -->
#### `RegionSettingsCityDefinition:city_spacing(value)` {#regionsettingscitydefinition-city_spacing}

配置当前构建器的「城市 spacing」属性，并返回自身以便链式调用。

- **参数**
    - `value`（`integer`，**必填**）：数值配置：「值」。
- **返回值**
    - `RegionSettingsCityDefinition`：字段。

<!-- ccb-lua-function:RegionSettingsCityDefinition.house -->
#### `RegionSettingsCityDefinition:house(special_id, weight)` {#regionsettingscitydefinition-house}

配置当前构建器的「house」属性，并返回自身以便链式调用。

- **参数**
    - `special_id`（`string`，**必填**）：文本或 ID：「特殊 ID」。
    - `weight`（`integer`，**必填**）：数值配置：「重量」。
- **返回值**
    - `RegionSettingsCityDefinition`：字段。

<!-- ccb-lua-function:RegionSettingsCityDefinition.houses -->
#### `RegionSettingsCityDefinition:houses(table)` {#regionsettingscitydefinition-houses}

配置当前构建器的「houses」属性，并返回自身以便链式调用。

- **参数**
    - `table`（`PlatformWeightedEntry[]`，**必填**）：列表数组：「表」。
- **返回值**
    - `RegionSettingsCityDefinition`：字段。

<!-- ccb-lua-function:RegionSettingsCityDefinition.is_megacity -->
#### `RegionSettingsCityDefinition:is_megacity(value)` {#regionsettingscitydefinition-is_megacity}

检查当前构建器的「是否 megacity」。

- **参数**
    - `value`（`boolean`，**必填**）：布尔开关：「值」。
- **返回值**
    - `RegionSettingsCityDefinition`：字段。

<!-- ccb-lua-function:RegionSettingsCityDefinition.name_snippet -->
#### `RegionSettingsCityDefinition:name_snippet(value)` {#regionsettingscitydefinition-name_snippet}

配置当前构建器的「名称文本片段」属性，并返回自身以便链式调用。

- **参数**
    - `value`（`string`，**必填**）：文本或 ID：「值」。
- **返回值**
    - `RegionSettingsCityDefinition`：字段。

<!-- ccb-lua-function:RegionSettingsCityDefinition.park -->
#### `RegionSettingsCityDefinition:park(special_id, weight)` {#regionsettingscitydefinition-park}

配置当前构建器的「park」属性，并返回自身以便链式调用。

- **参数**
    - `special_id`（`string`，**必填**）：文本或 ID：「特殊 ID」。
    - `weight`（`integer`，**必填**）：数值配置：「重量」。
- **返回值**
    - `RegionSettingsCityDefinition`：字段。

<!-- ccb-lua-function:RegionSettingsCityDefinition.park_radius -->
#### `RegionSettingsCityDefinition:park_radius(value)` {#regionsettingscitydefinition-park_radius}

配置当前构建器的「park 半径」属性，并返回自身以便链式调用。

- **参数**
    - `value`（`integer`，**必填**）：数值配置：「值」。
- **返回值**
    - `RegionSettingsCityDefinition`：字段。

<!-- ccb-lua-function:RegionSettingsCityDefinition.park_sigma -->
#### `RegionSettingsCityDefinition:park_sigma(value)` {#regionsettingscitydefinition-park_sigma}

配置当前构建器的「park sigma」属性，并返回自身以便链式调用。

- **参数**
    - `value`（`integer`，**必填**）：数值配置：「值」。
- **返回值**
    - `RegionSettingsCityDefinition`：字段。

<!-- ccb-lua-function:RegionSettingsCityDefinition.parks -->
#### `RegionSettingsCityDefinition:parks(table)` {#regionsettingscitydefinition-parks}

配置当前构建器的「parks」属性，并返回自身以便链式调用。

- **参数**
    - `table`（`PlatformWeightedEntry[]`，**必填**）：列表数组：「表」。
- **返回值**
    - `RegionSettingsCityDefinition`：字段。

<!-- ccb-lua-function:RegionSettingsCityDefinition.shop -->
#### `RegionSettingsCityDefinition:shop(special_id, weight)` {#regionsettingscitydefinition-shop}

配置当前构建器的「商店」属性，并返回自身以便链式调用。

- **参数**
    - `special_id`（`string`，**必填**）：文本或 ID：「特殊 ID」。
    - `weight`（`integer`，**必填**）：数值配置：「重量」。
- **返回值**
    - `RegionSettingsCityDefinition`：字段。

<!-- ccb-lua-function:RegionSettingsCityDefinition.shop_radius -->
#### `RegionSettingsCityDefinition:shop_radius(value)` {#regionsettingscitydefinition-shop_radius}

配置当前构建器的「商店半径」属性，并返回自身以便链式调用。

- **参数**
    - `value`（`integer`，**必填**）：数值配置：「值」。
- **返回值**
    - `RegionSettingsCityDefinition`：字段。

<!-- ccb-lua-function:RegionSettingsCityDefinition.shop_sigma -->
#### `RegionSettingsCityDefinition:shop_sigma(value)` {#regionsettingscitydefinition-shop_sigma}

配置当前构建器的「商店 sigma」属性，并返回自身以便链式调用。

- **参数**
    - `value`（`integer`，**必填**）：数值配置：「值」。
- **返回值**
    - `RegionSettingsCityDefinition`：字段。

<!-- ccb-lua-function:RegionSettingsCityDefinition.shops -->
#### `RegionSettingsCityDefinition:shops(table)` {#regionsettingscitydefinition-shops}

配置当前构建器的「shops」属性，并返回自身以便链式调用。

- **参数**
    - `table`（`PlatformWeightedEntry[]`，**必填**）：列表数组：「表」。
- **返回值**
    - `RegionSettingsCityDefinition`：字段。

### RegionSettingsCityDefinitionOptions

<!-- ccb-lua-class:RegionSettingsCityDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:5950</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5950)

用于描述「设置城市定义选项」的区域生成相关类型。

**字段 (16):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>extends?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「extends」。 |
| <code>is_megacity?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「是否 megacity」。 |
| <code>city_size?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「城市大小」。 |
| <code>city_spacing?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「城市 spacing」。 |
| <code>shop_radius?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「商店半径」。 |
| <code>shop_sigma?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「商店 sigma」。 |
| <code>park_radius?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「park 半径」。 |
| <code>park_sigma?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「park sigma」。 |
| <code>name_snippet?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「名称文本片段」。 |
| <code>houses?</code> | <code>PlatformWeightedEntry[]</code> | 列表数组（可选）：设置或读取「houses」。 |
| <code>add_houses?</code> | <code>PlatformWeightedEntry[]</code> | 列表数组（可选）：设置或读取「添加 houses」。 |
| <code>shops?</code> | <code>PlatformWeightedEntry[]</code> | 列表数组（可选）：设置或读取「shops」。 |
| <code>add_shops?</code> | <code>PlatformWeightedEntry[]</code> | 列表数组（可选）：设置或读取「添加 shops」。 |
| <code>parks?</code> | <code>PlatformWeightedEntry[]</code> | 列表数组（可选）：设置或读取「parks」。 |
| <code>add_parks?</code> | <code>PlatformWeightedEntry[]</code> | 列表数组（可选）：设置或读取「添加 parks」。 |

### RegionSettingsDefinition

<!-- ccb-lua-class:RegionSettingsDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:5542</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5542)

用于描述「设置定义」的区域生成相关类型。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (31):**

<!-- ccb-lua-function:RegionSettingsDefinition.cities -->
#### `RegionSettingsDefinition:cities(value)` {#regionsettingsdefinition-cities}

配置当前构建器的「cities」属性，并返回自身以便链式调用。

- **参数**
    - `value`（`string`，**必填**）：文本或 ID：「值」。
- **返回值**
    - `RegionSettingsDefinition`：字段。

<!-- ccb-lua-function:RegionSettingsDefinition.default_groundcover -->
#### `RegionSettingsDefinition:default_groundcover(values)` {#regionsettingsdefinition-default_groundcover}

配置当前构建器的「默认 groundcover」属性，并返回自身以便链式调用。

- **参数**
    - `values`（`PlatformWeightedEntry[]`，**必填**）：列表数组：「数值」。
- **返回值**
    - `RegionSettingsDefinition`：字段。

<!-- ccb-lua-function:RegionSettingsDefinition.default_oter -->
#### `RegionSettingsDefinition:default_oter(values)` {#regionsettingsdefinition-default_oter}

配置当前构建器的「默认 oter」属性，并返回自身以便链式调用。

- **参数**
    - `values`（`string[]`，**必填**）：列表数组：「数值」。
- **返回值**
    - `RegionSettingsDefinition`：字段。

<!-- ccb-lua-function:RegionSettingsDefinition.feature_blacklisted -->
#### `RegionSettingsDefinition:feature_blacklisted(flag)` {#regionsettingsdefinition-feature_blacklisted}

配置当前构建器的「feature blacklisted」属性，并返回自身以便链式调用。

- **参数**
    - `flag`（`string`，**必填**）：文本或 ID：「标记」。
- **返回值**
    - `RegionSettingsDefinition`：字段。

<!-- ccb-lua-function:RegionSettingsDefinition.feature_whitelisted -->
#### `RegionSettingsDefinition:feature_whitelisted(flag)` {#regionsettingsdefinition-feature_whitelisted}

配置当前构建器的「feature whitelisted」属性，并返回自身以便链式调用。

- **参数**
    - `flag`（`string`，**必填**）：文本或 ID：「标记」。
- **返回值**
    - `RegionSettingsDefinition`：字段。

<!-- ccb-lua-function:RegionSettingsDefinition.forest_composition -->
#### `RegionSettingsDefinition:forest_composition(value)` {#regionsettingsdefinition-forest_composition}

配置当前构建器的「森林 composition」属性，并返回自身以便链式调用。

- **参数**
    - `value`（`string`，**必填**）：文本或 ID：「值」。
- **返回值**
    - `RegionSettingsDefinition`：字段。

<!-- ccb-lua-function:RegionSettingsDefinition.forest_trails -->
#### `RegionSettingsDefinition:forest_trails(value)` {#regionsettingsdefinition-forest_trails}

配置当前构建器的「森林 trails」属性，并返回自身以便链式调用。

- **参数**
    - `value`（`string|false`，**必填**）：选项取值：「值」。
- **返回值**
    - `RegionSettingsDefinition`：字段。

<!-- ccb-lua-function:RegionSettingsDefinition.forests -->
#### `RegionSettingsDefinition:forests(value)` {#regionsettingsdefinition-forests}

配置当前构建器的「forests」属性，并返回自身以便链式调用。

- **参数**
    - `value`（`string|false`，**必填**）：选项取值：「值」。
- **返回值**
    - `RegionSettingsDefinition`：字段。

<!-- ccb-lua-function:RegionSettingsDefinition.groundcover -->
#### `RegionSettingsDefinition:groundcover(terrain_id, weight)` {#regionsettingsdefinition-groundcover}

配置当前构建器的「groundcover」属性，并返回自身以便链式调用。

- **参数**
    - `terrain_id`（`string`，**必填**）：文本或 ID：「地形 ID」。
    - `weight`（`integer`，**必填**）：数值配置：「重量」。
- **返回值**
    - `RegionSettingsDefinition`：字段。

<!-- ccb-lua-function:RegionSettingsDefinition.highways -->
#### `RegionSettingsDefinition:highways(value)` {#regionsettingsdefinition-highways}

配置当前构建器的「highways」属性，并返回自身以便链式调用。

- **参数**
    - `value`（`string|false`，**必填**）：选项取值：「值」。
- **返回值**
    - `RegionSettingsDefinition`：字段。

<!-- ccb-lua-function:RegionSettingsDefinition.inter_city_road_connection -->
#### `RegionSettingsDefinition:inter_city_road_connection(value)` {#regionsettingsdefinition-inter_city_road_connection}

配置当前构建器的「inter 城市 road connection」属性，并返回自身以便链式调用。

- **参数**
    - `value`（`string`，**必填**）：文本或 ID：「值」。
- **返回值**
    - `RegionSettingsDefinition`：字段。

<!-- ccb-lua-function:RegionSettingsDefinition.intra_city_road_connection -->
#### `RegionSettingsDefinition:intra_city_road_connection(value)` {#regionsettingsdefinition-intra_city_road_connection}

配置当前构建器的「intra 城市 road connection」属性，并返回自身以便链式调用。

- **参数**
    - `value`（`string`，**必填**）：文本或 ID：「值」。
- **返回值**
    - `RegionSettingsDefinition`：字段。

<!-- ccb-lua-function:RegionSettingsDefinition.lakes -->
#### `RegionSettingsDefinition:lakes(value)` {#regionsettingsdefinition-lakes}

配置当前构建器的「lakes」属性，并返回自身以便链式调用。

- **参数**
    - `value`（`string|false`，**必填**）：选项取值：「值」。
- **返回值**
    - `RegionSettingsDefinition`：字段。

<!-- ccb-lua-function:RegionSettingsDefinition.map_extras -->
#### `RegionSettingsDefinition:map_extras(value)` {#regionsettingsdefinition-map_extras}

配置当前构建器的「地图 extras」属性，并返回自身以便链式调用。

- **参数**
    - `value`（`string`，**必填**）：文本或 ID：「值」。
- **返回值**
    - `RegionSettingsDefinition`：字段。

<!-- ccb-lua-function:RegionSettingsDefinition.max_urbanity -->
#### `RegionSettingsDefinition:max_urbanity(value)` {#regionsettingsdefinition-max_urbanity}

配置当前构建器的「最大 urbanity」属性，并返回自身以便链式调用。

- **参数**
    - `value`（`number`，**必填**）：数值配置：「值」。
- **返回值**
    - `RegionSettingsDefinition`：字段。

<!-- ccb-lua-function:RegionSettingsDefinition.neighbor_connections -->
#### `RegionSettingsDefinition:neighbor_connections(value)` {#regionsettingsdefinition-neighbor_connections}

配置当前构建器的「neighbor connections」属性，并返回自身以便链式调用。

- **参数**
    - `value`（`boolean`，**必填**）：布尔开关：「值」。
- **返回值**
    - `RegionSettingsDefinition`：字段。

<!-- ccb-lua-function:RegionSettingsDefinition.ocean -->
#### `RegionSettingsDefinition:ocean(value)` {#regionsettingsdefinition-ocean}

配置当前构建器的「海洋」属性，并返回自身以便链式调用。

- **参数**
    - `value`（`string|false`，**必填**）：选项取值：「值」。
- **返回值**
    - `RegionSettingsDefinition`：字段。

<!-- ccb-lua-function:RegionSettingsDefinition.place_railroads -->
#### `RegionSettingsDefinition:place_railroads(value)` {#regionsettingsdefinition-place_railroads}

配置当前构建器的「地点 railroads」属性，并返回自身以便链式调用。

- **参数**
    - `value`（`boolean`，**必填**）：布尔开关：「值」。
- **返回值**
    - `RegionSettingsDefinition`：字段。

<!-- ccb-lua-function:RegionSettingsDefinition.place_railroads_before_roads -->
#### `RegionSettingsDefinition:place_railroads_before_roads(value)` {#regionsettingsdefinition-place_railroads_before_roads}

配置当前构建器的「地点 railroads 之前 roads」属性，并返回自身以便链式调用。

- **参数**
    - `value`（`boolean`，**必填**）：布尔开关：「值」。
- **返回值**
    - `RegionSettingsDefinition`：字段。

<!-- ccb-lua-function:RegionSettingsDefinition.place_roads -->
#### `RegionSettingsDefinition:place_roads(value)` {#regionsettingsdefinition-place_roads}

配置当前构建器的「地点 roads」属性，并返回自身以便链式调用。

- **参数**
    - `value`（`boolean`，**必填**）：布尔开关：「值」。
- **返回值**
    - `RegionSettingsDefinition`：字段。

<!-- ccb-lua-function:RegionSettingsDefinition.place_specials -->
#### `RegionSettingsDefinition:place_specials(value)` {#regionsettingsdefinition-place_specials}

配置当前构建器的「地点 specials」属性，并返回自身以便链式调用。

- **参数**
    - `value`（`boolean`，**必填**）：布尔开关：「值」。
- **返回值**
    - `RegionSettingsDefinition`：字段。

<!-- ccb-lua-function:RegionSettingsDefinition.place_swamps -->
#### `RegionSettingsDefinition:place_swamps(value)` {#regionsettingsdefinition-place_swamps}

配置当前构建器的「地点 swamps」属性，并返回自身以便链式调用。

- **参数**
    - `value`（`boolean`，**必填**）：布尔开关：「值」。
- **返回值**
    - `RegionSettingsDefinition`：字段。

<!-- ccb-lua-function:RegionSettingsDefinition.rail_connection -->
#### `RegionSettingsDefinition:rail_connection(value)` {#regionsettingsdefinition-rail_connection}

配置当前构建器的「rail connection」属性，并返回自身以便链式调用。

- **参数**
    - `value`（`string`，**必填**）：文本或 ID：「值」。
- **返回值**
    - `RegionSettingsDefinition`：字段。

<!-- ccb-lua-function:RegionSettingsDefinition.ravines -->
#### `RegionSettingsDefinition:ravines(value)` {#regionsettingsdefinition-ravines}

配置当前构建器的「ravines」属性，并返回自身以便链式调用。

- **参数**
    - `value`（`string|false`，**必填**）：选项取值：「值」。
- **返回值**
    - `RegionSettingsDefinition`：字段。

<!-- ccb-lua-function:RegionSettingsDefinition.rivers -->
#### `RegionSettingsDefinition:rivers(value)` {#regionsettingsdefinition-rivers}

配置当前构建器的「rivers」属性，并返回自身以便链式调用。

- **参数**
    - `value`（`string|false`，**必填**）：选项取值：「值」。
- **返回值**
    - `RegionSettingsDefinition`：字段。

<!-- ccb-lua-function:RegionSettingsDefinition.sewer_connection -->
#### `RegionSettingsDefinition:sewer_connection(value)` {#regionsettingsdefinition-sewer_connection}

配置当前构建器的「sewer connection」属性，并返回自身以便链式调用。

- **参数**
    - `value`（`string`，**必填**）：文本或 ID：「值」。
- **返回值**
    - `RegionSettingsDefinition`：字段。

<!-- ccb-lua-function:RegionSettingsDefinition.subway_connection -->
#### `RegionSettingsDefinition:subway_connection(value)` {#regionsettingsdefinition-subway_connection}

配置当前构建器的「subway connection」属性，并返回自身以便链式调用。

- **参数**
    - `value`（`string`，**必填**）：文本或 ID：「值」。
- **返回值**
    - `RegionSettingsDefinition`：字段。

<!-- ccb-lua-function:RegionSettingsDefinition.terrain_furniture -->
#### `RegionSettingsDefinition:terrain_furniture(value)` {#regionsettingsdefinition-terrain_furniture}

配置当前构建器的「地形家具」属性，并返回自身以便链式调用。

- **参数**
    - `value`（`string`，**必填**）：文本或 ID：「值」。
- **返回值**
    - `RegionSettingsDefinition`：字段。

<!-- ccb-lua-function:RegionSettingsDefinition.trail_connection -->
#### `RegionSettingsDefinition:trail_connection(value)` {#regionsettingsdefinition-trail_connection}

配置当前构建器的「小径 connection」属性，并返回自身以便链式调用。

- **参数**
    - `value`（`string`，**必填**）：文本或 ID：「值」。
- **返回值**
    - `RegionSettingsDefinition`：字段。

<!-- ccb-lua-function:RegionSettingsDefinition.urbanity_increase -->
#### `RegionSettingsDefinition:urbanity_increase(values)` {#regionsettingsdefinition-urbanity_increase}

配置当前构建器的「urbanity increase」属性，并返回自身以便链式调用。

- **参数**
    - `values`（`number[]`，**必填**）：列表数组：「数值」。
- **返回值**
    - `RegionSettingsDefinition`：字段。

<!-- ccb-lua-function:RegionSettingsDefinition.weather -->
#### `RegionSettingsDefinition:weather(value)` {#regionsettingsdefinition-weather}

配置当前构建器的「天气」属性，并返回自身以便链式调用。

- **参数**
    - `value`（`string`，**必填**）：文本或 ID：「值」。
- **返回值**
    - `RegionSettingsDefinition`：字段。

### RegionSettingsDefinitionOptions

<!-- ccb-lua-class:RegionSettingsDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:5513</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5513)

用于描述「设置定义选项」的区域生成相关类型。

**字段 (27):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>extends?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「extends」。 |
| <code>default_oter?</code> | <code>string[]</code> | 列表数组（可选）：设置或读取「默认 oter」。 |
| <code>default_groundcover?</code> | <code>PlatformWeightedEntry[]</code> | 列表数组（可选）：设置或读取「默认 groundcover」。 |
| <code>cities?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「cities」。 |
| <code>forest_composition?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「森林 composition」。 |
| <code>forest_trails?</code> | <code>string&#124;false</code> | 选项取值（可选）：设置或读取「森林 trails」。 |
| <code>weather?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「天气」。 |
| <code>forests?</code> | <code>string&#124;false</code> | 选项取值（可选）：设置或读取「forests」。 |
| <code>rivers?</code> | <code>string&#124;false</code> | 选项取值（可选）：设置或读取「rivers」。 |
| <code>lakes?</code> | <code>string&#124;false</code> | 选项取值（可选）：设置或读取「lakes」。 |
| <code>ocean?</code> | <code>string&#124;false</code> | 选项取值（可选）：设置或读取「海洋」。 |
| <code>highways?</code> | <code>string&#124;false</code> | 选项取值（可选）：设置或读取「highways」。 |
| <code>ravines?</code> | <code>string&#124;false</code> | 选项取值（可选）：设置或读取「ravines」。 |
| <code>map_extras?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「地图 extras」。 |
| <code>terrain_furniture?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「地形家具」。 |
| <code>feature_flag_settings?</code> | <code>RegionSettingsFeatureFlagOptions</code> | 字段（可选）：设置或读取「feature 标记设置」。 |
| <code>connections?</code> | <code>RegionSettingsConnectionOptions</code> | 字段（可选）：设置或读取「connections」。 |
| <code>place_swamps?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「地点 swamps」。 |
| <code>place_roads?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「地点 roads」。 |
| <code>place_railroads?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「地点 railroads」。 |
| <code>place_railroads_before_roads?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「地点 railroads 之前 roads」。 |
| <code>place_specials?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「地点 specials」。 |
| <code>neighbor_connections?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「neighbor connections」。 |
| <code>max_urbanity?</code> | <code>number</code> | 数值配置（可选）：设置或读取「最大 urbanity」。 |
| <code>npc_spawn_time?</code> | <code>number</code> | 数值配置（可选）：设置或读取「NPC 生成时间」。 |
| <code>urbanity_increase?</code> | <code>number[]</code> | 列表数组（可选）：设置或读取「urbanity increase」。 |

### RegionSettingsForestDefinition

<!-- ccb-lua-class:RegionSettingsForestDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:5201</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5201)

用于描述「设置森林定义」的区域生成相关类型。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (8):**

<!-- ccb-lua-function:RegionSettingsForestDefinition.forest_threshold_increase -->
#### `RegionSettingsForestDefinition:forest_threshold_increase(increase)` {#regionsettingsforestdefinition-forest_threshold_increase}

配置当前构建器的「森林阈值 increase」属性，并返回自身以便链式调用。

- **参数**
    - `increase`（`number[]`，**必填**）：列表数组：「increase」。
- **返回值**
    - `RegionSettingsForestDefinition`：字段。

<!-- ccb-lua-function:RegionSettingsForestDefinition.forest_threshold_limit -->
#### `RegionSettingsForestDefinition:forest_threshold_limit(limit)` {#regionsettingsforestdefinition-forest_threshold_limit}

配置当前构建器的「森林阈值上限」属性，并返回自身以便链式调用。

- **参数**
    - `limit`（`number`，**必填**）：数值配置：「上限」。
- **返回值**
    - `RegionSettingsForestDefinition`：字段。

<!-- ccb-lua-function:RegionSettingsForestDefinition.noise_threshold_forest -->
#### `RegionSettingsForestDefinition:noise_threshold_forest(threshold)` {#regionsettingsforestdefinition-noise_threshold_forest}

配置当前构建器的「noise 阈值森林」属性，并返回自身以便链式调用。

- **参数**
    - `threshold`（`number`，**必填**）：数值配置：「阈值」。
- **返回值**
    - `RegionSettingsForestDefinition`：字段。

<!-- ccb-lua-function:RegionSettingsForestDefinition.noise_threshold_forest_thick -->
#### `RegionSettingsForestDefinition:noise_threshold_forest_thick(threshold)` {#regionsettingsforestdefinition-noise_threshold_forest_thick}

配置当前构建器的「noise 阈值森林 thick」属性，并返回自身以便链式调用。

- **参数**
    - `threshold`（`number`，**必填**）：数值配置：「阈值」。
- **返回值**
    - `RegionSettingsForestDefinition`：字段。

<!-- ccb-lua-function:RegionSettingsForestDefinition.noise_threshold_swamp_adjacent_water -->
#### `RegionSettingsForestDefinition:noise_threshold_swamp_adjacent_water(threshold)` {#regionsettingsforestdefinition-noise_threshold_swamp_adjacent_water}

配置当前构建器的「noise 阈值 swamp adjacent 水」属性，并返回自身以便链式调用。

- **参数**
    - `threshold`（`number`，**必填**）：数值配置：「阈值」。
- **返回值**
    - `RegionSettingsForestDefinition`：字段。

<!-- ccb-lua-function:RegionSettingsForestDefinition.noise_threshold_swamp_isolated -->
#### `RegionSettingsForestDefinition:noise_threshold_swamp_isolated(threshold)` {#regionsettingsforestdefinition-noise_threshold_swamp_isolated}

配置当前构建器的「noise 阈值 swamp isolated」属性，并返回自身以便链式调用。

- **参数**
    - `threshold`（`number`，**必填**）：数值配置：「阈值」。
- **返回值**
    - `RegionSettingsForestDefinition`：字段。

<!-- ccb-lua-function:RegionSettingsForestDefinition.river_floodplain_buffer_distance_max -->
#### `RegionSettingsForestDefinition:river_floodplain_buffer_distance_max(distance)` {#regionsettingsforestdefinition-river_floodplain_buffer_distance_max}

配置当前构建器的「river floodplain buffer 距离最大」属性，并返回自身以便链式调用。

- **参数**
    - `distance`（`integer`，**必填**）：数值配置：「距离」。
- **返回值**
    - `RegionSettingsForestDefinition`：字段。

<!-- ccb-lua-function:RegionSettingsForestDefinition.river_floodplain_buffer_distance_min -->
#### `RegionSettingsForestDefinition:river_floodplain_buffer_distance_min(distance)` {#regionsettingsforestdefinition-river_floodplain_buffer_distance_min}

配置当前构建器的「river floodplain buffer 距离最小」属性，并返回自身以便链式调用。

- **参数**
    - `distance`（`integer`，**必填**）：数值配置：「距离」。
- **返回值**
    - `RegionSettingsForestDefinition`：字段。

### RegionSettingsForestDefinitionOptions

<!-- ccb-lua-class:RegionSettingsForestDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:5189</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5189)

用于描述「设置森林定义选项」的区域生成相关类型。

**字段 (10):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>noise_threshold_forest?</code> | <code>number</code> | 数值配置（可选）：设置或读取「noise 阈值森林」。 |
| <code>noise_threshold_forest_thick?</code> | <code>number</code> | 数值配置（可选）：设置或读取「noise 阈值森林 thick」。 |
| <code>noise_threshold_swamp_adjacent_water?</code> | <code>number</code> | 数值配置（可选）：设置或读取「noise 阈值 swamp adjacent 水」。 |
| <code>noise_threshold_swamp_isolated?</code> | <code>number</code> | 数值配置（可选）：设置或读取「noise 阈值 swamp isolated」。 |
| <code>river_floodplain_buffer_distance_min?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「river floodplain buffer 距离最小」。 |
| <code>river_floodplain_buffer_distance_max?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「river floodplain buffer 距离最大」。 |
| <code>forest_threshold_limit?</code> | <code>number</code> | 数值配置（可选）：设置或读取「森林阈值上限」。 |
| <code>max_forest?</code> | <code>number</code> | 数值配置（可选）：设置或读取「最大森林」。 |
| <code>forest_threshold_increase?</code> | <code>number[]</code> | 列表数组（可选）：设置或读取「森林阈值 increase」。 |

### RegionSettingsForestMapgenDefinition

<!-- ccb-lua-class:RegionSettingsForestMapgenDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:5273</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5273)

用于描述「设置森林地图生成定义」的区域生成相关类型。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (2):**

<!-- ccb-lua-function:RegionSettingsForestMapgenDefinition.biome -->
#### `RegionSettingsForestMapgenDefinition:biome(biome_id)` {#regionsettingsforestmapgendefinition-biome}

配置当前构建器的「生物群系」属性，并返回自身以便链式调用。

- **参数**
    - `biome_id`（`string`，**必填**）：文本或 ID：「生物群系 ID」。
- **返回值**
    - `RegionSettingsForestMapgenDefinition`：字段。

<!-- ccb-lua-function:RegionSettingsForestMapgenDefinition.biomes -->
#### `RegionSettingsForestMapgenDefinition:biomes(biomes)` {#regionsettingsforestmapgendefinition-biomes}

配置当前构建器的「biomes」属性，并返回自身以便链式调用。

- **参数**
    - `biomes`（`string[]`，**必填**）：列表数组：「biomes」。
- **返回值**
    - `RegionSettingsForestMapgenDefinition`：字段。

### RegionSettingsForestMapgenDefinitionOptions

<!-- ccb-lua-class:RegionSettingsForestMapgenDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:5269</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5269)

用于描述「设置森林地图生成定义选项」的区域生成相关类型。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>biomes?</code> | <code>string[]</code> | 列表数组（可选）：设置或读取「biomes」。 |

### RegionSettingsForestTrailDefinition

<!-- ccb-lua-class:RegionSettingsForestTrailDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:5331</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5331)

用于描述「设置森林小径定义」的区域生成相关类型。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (10):**

<!-- ccb-lua-function:RegionSettingsForestTrailDefinition.add_trailhead -->
#### `RegionSettingsForestTrailDefinition:add_trailhead(special_id, weight)` {#regionsettingsforesttraildefinition-add_trailhead}

配置当前构建器的「添加 trailhead」属性，并返回自身以便链式调用。

- **参数**
    - `special_id`（`string`，**必填**）：文本或 ID：「特殊 ID」。
    - `weight`（`integer`，**必填**）：数值配置：「重量」。
- **返回值**
    - `RegionSettingsForestTrailDefinition`：字段。

<!-- ccb-lua-function:RegionSettingsForestTrailDefinition.border_point_chance -->
#### `RegionSettingsForestTrailDefinition:border_point_chance(value)` {#regionsettingsforesttraildefinition-border_point_chance}

配置当前构建器的「border 点概率」属性，并返回自身以便链式调用。

- **参数**
    - `value`（`integer`，**必填**）：数值配置：「值」。
- **返回值**
    - `RegionSettingsForestTrailDefinition`：字段。

<!-- ccb-lua-function:RegionSettingsForestTrailDefinition.chance -->
#### `RegionSettingsForestTrailDefinition:chance(value)` {#regionsettingsforesttraildefinition-chance}

配置当前构建器的「概率」属性，并返回自身以便链式调用。

- **参数**
    - `value`（`integer`，**必填**）：数值配置：「值」。
- **返回值**
    - `RegionSettingsForestTrailDefinition`：字段。

<!-- ccb-lua-function:RegionSettingsForestTrailDefinition.minimum_forest_size -->
#### `RegionSettingsForestTrailDefinition:minimum_forest_size(value)` {#regionsettingsforesttraildefinition-minimum_forest_size}

配置当前构建器的「最小森林大小」属性，并返回自身以便链式调用。

- **参数**
    - `value`（`integer`，**必填**）：数值配置：「值」。
- **返回值**
    - `RegionSettingsForestTrailDefinition`：字段。

<!-- ccb-lua-function:RegionSettingsForestTrailDefinition.random_point_max -->
#### `RegionSettingsForestTrailDefinition:random_point_max(value)` {#regionsettingsforesttraildefinition-random_point_max}

配置当前构建器的「随机点最大」属性，并返回自身以便链式调用。

- **参数**
    - `value`（`integer`，**必填**）：数值配置：「值」。
- **返回值**
    - `RegionSettingsForestTrailDefinition`：字段。

<!-- ccb-lua-function:RegionSettingsForestTrailDefinition.random_point_min -->
#### `RegionSettingsForestTrailDefinition:random_point_min(value)` {#regionsettingsforesttraildefinition-random_point_min}

配置当前构建器的「随机点最小」属性，并返回自身以便链式调用。

- **参数**
    - `value`（`integer`，**必填**）：数值配置：「值」。
- **返回值**
    - `RegionSettingsForestTrailDefinition`：字段。

<!-- ccb-lua-function:RegionSettingsForestTrailDefinition.random_point_size_scalar -->
#### `RegionSettingsForestTrailDefinition:random_point_size_scalar(value)` {#regionsettingsforesttraildefinition-random_point_size_scalar}

配置当前构建器的「随机点大小 scalar」属性，并返回自身以便链式调用。

- **参数**
    - `value`（`integer`，**必填**）：数值配置：「值」。
- **返回值**
    - `RegionSettingsForestTrailDefinition`：字段。

<!-- ccb-lua-function:RegionSettingsForestTrailDefinition.trailhead -->
#### `RegionSettingsForestTrailDefinition:trailhead(special_id, weight)` {#regionsettingsforesttraildefinition-trailhead}

配置当前构建器的「trailhead」属性，并返回自身以便链式调用。

- **参数**
    - `special_id`（`string`，**必填**）：文本或 ID：「特殊 ID」。
    - `weight`（`integer`，**必填**）：数值配置：「重量」。
- **返回值**
    - `RegionSettingsForestTrailDefinition`：字段。

<!-- ccb-lua-function:RegionSettingsForestTrailDefinition.trailhead_chance -->
#### `RegionSettingsForestTrailDefinition:trailhead_chance(value)` {#regionsettingsforesttraildefinition-trailhead_chance}

配置当前构建器的「trailhead 概率」属性，并返回自身以便链式调用。

- **参数**
    - `value`（`integer`，**必填**）：数值配置：「值」。
- **返回值**
    - `RegionSettingsForestTrailDefinition`：字段。

<!-- ccb-lua-function:RegionSettingsForestTrailDefinition.trailhead_road_distance -->
#### `RegionSettingsForestTrailDefinition:trailhead_road_distance(value)` {#regionsettingsforesttraildefinition-trailhead_road_distance}

配置当前构建器的「trailhead road 距离」属性，并返回自身以便链式调用。

- **参数**
    - `value`（`integer`，**必填**）：数值配置：「值」。
- **返回值**
    - `RegionSettingsForestTrailDefinition`：字段。

### RegionSettingsForestTrailDefinitionOptions

<!-- ccb-lua-class:RegionSettingsForestTrailDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:5319</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5319)

用于描述「设置森林小径定义选项」的区域生成相关类型。

**字段 (10):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>chance?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「概率」。 |
| <code>border_point_chance?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「border 点概率」。 |
| <code>minimum_forest_size?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「最小森林大小」。 |
| <code>random_point_min?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「随机点最小」。 |
| <code>random_point_max?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「随机点最大」。 |
| <code>random_point_size_scalar?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「随机点大小 scalar」。 |
| <code>trailhead_chance?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「trailhead 概率」。 |
| <code>trailhead_road_distance?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「trailhead road 距离」。 |
| <code>trailheads?</code> | <code>PlatformWeightedEntry[]</code> | 列表数组（可选）：设置或读取「trailheads」。 |

### RegionSettingsHighwayDefinition

<!-- ccb-lua-class:RegionSettingsHighwayDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:5402</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5402)

用于描述「设置公路定义」的区域生成相关类型。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (22):**

<!-- ccb-lua-function:RegionSettingsHighwayDefinition.bend -->
#### `RegionSettingsHighwayDefinition:bend(special_id, weight)` {#regionsettingshighwaydefinition-bend}

配置当前构建器的「bend」属性，并返回自身以便链式调用。

- **参数**
    - `special_id`（`string`，**必填**）：文本或 ID：「特殊 ID」。
    - `weight`（`integer`，**必填**）：数值配置：「重量」。
- **返回值**
    - `RegionSettingsHighwayDefinition`：字段。

<!-- ccb-lua-function:RegionSettingsHighwayDefinition.clockwise_slant_special -->
#### `RegionSettingsHighwayDefinition:clockwise_slant_special(value)` {#regionsettingshighwaydefinition-clockwise_slant_special}

配置当前构建器的「clockwise slant 特殊」属性，并返回自身以便链式调用。

- **参数**
    - `value`（`string`，**必填**）：文本或 ID：「值」。
- **返回值**
    - `RegionSettingsHighwayDefinition`：字段。

<!-- ccb-lua-function:RegionSettingsHighwayDefinition.counterclockwise_slant_special -->
#### `RegionSettingsHighwayDefinition:counterclockwise_slant_special(value)` {#regionsettingshighwaydefinition-counterclockwise_slant_special}

配置当前构建器的「counterclockwise slant 特殊」属性，并返回自身以便链式调用。

- **参数**
    - `value`（`string`，**必填**）：文本或 ID：「值」。
- **返回值**
    - `RegionSettingsHighwayDefinition`：字段。

<!-- ccb-lua-function:RegionSettingsHighwayDefinition.fallback_bend_special -->
#### `RegionSettingsHighwayDefinition:fallback_bend_special(value)` {#regionsettingshighwaydefinition-fallback_bend_special}

配置当前构建器的「默认值 bend 特殊」属性，并返回自身以便链式调用。

- **参数**
    - `value`（`string`，**必填**）：文本或 ID：「值」。
- **返回值**
    - `RegionSettingsHighwayDefinition`：字段。

<!-- ccb-lua-function:RegionSettingsHighwayDefinition.fallback_four_way_intersection_special -->
#### `RegionSettingsHighwayDefinition:fallback_four_way_intersection_special(value)` {#regionsettingshighwaydefinition-fallback_four_way_intersection_special}

配置当前构建器的「默认值 four way intersection 特殊」属性，并返回自身以便链式调用。

- **参数**
    - `value`（`string`，**必填**）：文本或 ID：「值」。
- **返回值**
    - `RegionSettingsHighwayDefinition`：字段。

<!-- ccb-lua-function:RegionSettingsHighwayDefinition.fallback_onramp_special -->
#### `RegionSettingsHighwayDefinition:fallback_onramp_special(value)` {#regionsettingshighwaydefinition-fallback_onramp_special}

配置当前构建器的「默认值 onramp 特殊」属性，并返回自身以便链式调用。

- **参数**
    - `value`（`string`，**必填**）：文本或 ID：「值」。
- **返回值**
    - `RegionSettingsHighwayDefinition`：字段。

<!-- ccb-lua-function:RegionSettingsHighwayDefinition.fallback_supports -->
#### `RegionSettingsHighwayDefinition:fallback_supports(value)` {#regionsettingshighwaydefinition-fallback_supports}

配置当前构建器的「默认值 supports」属性，并返回自身以便链式调用。

- **参数**
    - `value`（`string`，**必填**）：文本或 ID：「值」。
- **返回值**
    - `RegionSettingsHighwayDefinition`：字段。

<!-- ccb-lua-function:RegionSettingsHighwayDefinition.fallback_three_way_intersection_special -->
#### `RegionSettingsHighwayDefinition:fallback_three_way_intersection_special(value)` {#regionsettingshighwaydefinition-fallback_three_way_intersection_special}

配置当前构建器的「默认值 three way intersection 特殊」属性，并返回自身以便链式调用。

- **参数**
    - `value`（`string`，**必填**）：文本或 ID：「值」。
- **返回值**
    - `RegionSettingsHighwayDefinition`：字段。

<!-- ccb-lua-function:RegionSettingsHighwayDefinition.four_way_intersection -->
#### `RegionSettingsHighwayDefinition:four_way_intersection(special_id, weight)` {#regionsettingshighwaydefinition-four_way_intersection}

配置当前构建器的「four way intersection」属性，并返回自身以便链式调用。

- **参数**
    - `special_id`（`string`，**必填**）：文本或 ID：「特殊 ID」。
    - `weight`（`integer`，**必填**）：数值配置：「重量」。
- **返回值**
    - `RegionSettingsHighwayDefinition`：字段。

<!-- ccb-lua-function:RegionSettingsHighwayDefinition.interchange -->
#### `RegionSettingsHighwayDefinition:interchange(special_id, weight)` {#regionsettingshighwaydefinition-interchange}

配置当前构建器的「interchange」属性，并返回自身以便链式调用。

- **参数**
    - `special_id`（`string`，**必填**）：文本或 ID：「特殊 ID」。
    - `weight`（`integer`，**必填**）：数值配置：「重量」。
- **返回值**
    - `RegionSettingsHighwayDefinition`：字段。

<!-- ccb-lua-function:RegionSettingsHighwayDefinition.reserved_terrain_id -->
#### `RegionSettingsHighwayDefinition:reserved_terrain_id(value)` {#regionsettingshighwaydefinition-reserved_terrain_id}

配置当前构建器的「reserved 地形 ID」属性，并返回自身以便链式调用。

- **参数**
    - `value`（`string`，**必填**）：文本或 ID：「值」。
- **返回值**
    - `RegionSettingsHighwayDefinition`：字段。

<!-- ccb-lua-function:RegionSettingsHighwayDefinition.reserved_terrain_water_id -->
#### `RegionSettingsHighwayDefinition:reserved_terrain_water_id(value)` {#regionsettingshighwaydefinition-reserved_terrain_water_id}

配置当前构建器的「reserved 地形水 ID」属性，并返回自身以便链式调用。

- **参数**
    - `value`（`string`，**必填**）：文本或 ID：「值」。
- **返回值**
    - `RegionSettingsHighwayDefinition`：字段。

<!-- ccb-lua-function:RegionSettingsHighwayDefinition.road_connection -->
#### `RegionSettingsHighwayDefinition:road_connection(special_id, weight)` {#regionsettingshighwaydefinition-road_connection}

配置当前构建器的「road connection」属性，并返回自身以便链式调用。

- **参数**
    - `special_id`（`string`，**必填**）：文本或 ID：「特殊 ID」。
    - `weight`（`integer`，**必填**）：数值配置：「重量」。
- **返回值**
    - `RegionSettingsHighwayDefinition`：字段。

<!-- ccb-lua-function:RegionSettingsHighwayDefinition.segment_bridge_special -->
#### `RegionSettingsHighwayDefinition:segment_bridge_special(value)` {#regionsettingshighwaydefinition-segment_bridge_special}

配置当前构建器的「segment bridge 特殊」属性，并返回自身以便链式调用。

- **参数**
    - `value`（`string`，**必填**）：文本或 ID：「值」。
- **返回值**
    - `RegionSettingsHighwayDefinition`：字段。

<!-- ccb-lua-function:RegionSettingsHighwayDefinition.segment_bridge_supports_special -->
#### `RegionSettingsHighwayDefinition:segment_bridge_supports_special(value)` {#regionsettingshighwaydefinition-segment_bridge_supports_special}

配置当前构建器的「segment bridge supports 特殊」属性，并返回自身以便链式调用。

- **参数**
    - `value`（`string`，**必填**）：文本或 ID：「值」。
- **返回值**
    - `RegionSettingsHighwayDefinition`：字段。

<!-- ccb-lua-function:RegionSettingsHighwayDefinition.segment_flat_special -->
#### `RegionSettingsHighwayDefinition:segment_flat_special(value)` {#regionsettingshighwaydefinition-segment_flat_special}

配置当前构建器的「segment flat 特殊」属性，并返回自身以便链式调用。

- **参数**
    - `value`（`string`，**必填**）：文本或 ID：「值」。
- **返回值**
    - `RegionSettingsHighwayDefinition`：字段。

<!-- ccb-lua-function:RegionSettingsHighwayDefinition.segment_overpass_special -->
#### `RegionSettingsHighwayDefinition:segment_overpass_special(value)` {#regionsettingshighwaydefinition-segment_overpass_special}

配置当前构建器的「segment overpass 特殊」属性，并返回自身以便链式调用。

- **参数**
    - `value`（`string`，**必填**）：文本或 ID：「值」。
- **返回值**
    - `RegionSettingsHighwayDefinition`：字段。

<!-- ccb-lua-function:RegionSettingsHighwayDefinition.segment_ramp_special -->
#### `RegionSettingsHighwayDefinition:segment_ramp_special(value)` {#regionsettingshighwaydefinition-segment_ramp_special}

配置当前构建器的「segment 斜坡特殊」属性，并返回自身以便链式调用。

- **参数**
    - `value`（`string`，**必填**）：文本或 ID：「值」。
- **返回值**
    - `RegionSettingsHighwayDefinition`：字段。

<!-- ccb-lua-function:RegionSettingsHighwayDefinition.segment_road_bridge_special -->
#### `RegionSettingsHighwayDefinition:segment_road_bridge_special(value)` {#regionsettingshighwaydefinition-segment_road_bridge_special}

配置当前构建器的「segment road bridge 特殊」属性，并返回自身以便链式调用。

- **参数**
    - `value`（`string`，**必填**）：文本或 ID：「值」。
- **返回值**
    - `RegionSettingsHighwayDefinition`：字段。

<!-- ccb-lua-function:RegionSettingsHighwayDefinition.straightness_chance -->
#### `RegionSettingsHighwayDefinition:straightness_chance(value)` {#regionsettingshighwaydefinition-straightness_chance}

配置当前构建器的「straightness 概率」属性，并返回自身以便链式调用。

- **参数**
    - `value`（`number`，**必填**）：数值配置：「值」。
- **返回值**
    - `RegionSettingsHighwayDefinition`：字段。

<!-- ccb-lua-function:RegionSettingsHighwayDefinition.three_way_intersection -->
#### `RegionSettingsHighwayDefinition:three_way_intersection(special_id, weight)` {#regionsettingshighwaydefinition-three_way_intersection}

配置当前构建器的「three way intersection」属性，并返回自身以便链式调用。

- **参数**
    - `special_id`（`string`，**必填**）：文本或 ID：「特殊 ID」。
    - `weight`（`integer`，**必填**）：数值配置：「重量」。
- **返回值**
    - `RegionSettingsHighwayDefinition`：字段。

<!-- ccb-lua-function:RegionSettingsHighwayDefinition.width_of_segments -->
#### `RegionSettingsHighwayDefinition:width_of_segments(value)` {#regionsettingshighwaydefinition-width_of_segments}

配置当前构建器的「宽度的 segments」属性，并返回自身以便链式调用。

- **参数**
    - `value`（`integer`，**必填**）：数值配置：「值」。
- **返回值**
    - `RegionSettingsHighwayDefinition`：字段。

### RegionSettingsHighwayDefinitionOptions

<!-- ccb-lua-class:RegionSettingsHighwayDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:5377</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5377)

用于描述「设置公路定义选项」的区域生成相关类型。

**字段 (23):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>width_of_segments?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「宽度的 segments」。 |
| <code>straightness_chance?</code> | <code>number</code> | 数值配置（可选）：设置或读取「straightness 概率」。 |
| <code>reserved_terrain_id?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「reserved 地形 ID」。 |
| <code>reserved_terrain_water_id?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「reserved 地形水 ID」。 |
| <code>segment_flat_special?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「segment flat 特殊」。 |
| <code>segment_ramp_special?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「segment 斜坡特殊」。 |
| <code>segment_road_bridge_special?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「segment road bridge 特殊」。 |
| <code>segment_bridge_special?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「segment bridge 特殊」。 |
| <code>segment_bridge_supports_special?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「segment bridge supports 特殊」。 |
| <code>segment_overpass_special?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「segment overpass 特殊」。 |
| <code>clockwise_slant_special?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「clockwise slant 特殊」。 |
| <code>counterclockwise_slant_special?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「counterclockwise slant 特殊」。 |
| <code>fallback_onramp_special?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「默认值 onramp 特殊」。 |
| <code>fallback_bend_special?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「默认值 bend 特殊」。 |
| <code>fallback_three_way_intersection_special?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「默认值 three way intersection 特殊」。 |
| <code>fallback_four_way_intersection_special?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「默认值 four way intersection 特殊」。 |
| <code>fallback_supports?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「默认值 supports」。 |
| <code>four_way_intersections?</code> | <code>PlatformWeightedEntry[]</code> | 列表数组（可选）：设置或读取「four way intersections」。 |
| <code>three_way_intersections?</code> | <code>PlatformWeightedEntry[]</code> | 列表数组（可选）：设置或读取「three way intersections」。 |
| <code>bends?</code> | <code>PlatformWeightedEntry[]</code> | 列表数组（可选）：设置或读取「bends」。 |
| <code>road_connections?</code> | <code>PlatformWeightedEntry[]</code> | 列表数组（可选）：设置或读取「road connections」。 |
| <code>interchanges?</code> | <code>PlatformWeightedEntry[]</code> | 列表数组（可选）：设置或读取「interchanges」。 |

### RegionSettingsLakeDefinition

<!-- ccb-lua-class:RegionSettingsLakeDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:5096</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5096)

用于描述「设置湖泊定义」的区域生成相关类型。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (10):**

<!-- ccb-lua-function:RegionSettingsLakeDefinition.bed_ter -->
#### `RegionSettingsLakeDefinition:bed_ter(terrain)` {#regionsettingslakedefinition-bed_ter}

配置当前构建器的「bed ter」属性，并返回自身以便链式调用。

- **参数**
    - `terrain`（`string`，**必填**）：文本或 ID：「地形」。
- **返回值**
    - `RegionSettingsLakeDefinition`：字段。

<!-- ccb-lua-function:RegionSettingsLakeDefinition.interior_ter -->
#### `RegionSettingsLakeDefinition:interior_ter(terrain)` {#regionsettingslakedefinition-interior_ter}

配置当前构建器的「interior ter」属性，并返回自身以便链式调用。

- **参数**
    - `terrain`（`string`，**必填**）：文本或 ID：「地形」。
- **返回值**
    - `RegionSettingsLakeDefinition`：字段。

<!-- ccb-lua-function:RegionSettingsLakeDefinition.invert_lakes -->
#### `RegionSettingsLakeDefinition:invert_lakes(invert)` {#regionsettingslakedefinition-invert_lakes}

配置当前构建器的「invert lakes」属性，并返回自身以便链式调用。

- **参数**
    - `invert`（`boolean`，**必填**）：布尔开关：「invert」。
- **返回值**
    - `RegionSettingsLakeDefinition`：字段。

<!-- ccb-lua-function:RegionSettingsLakeDefinition.lake_depth -->
#### `RegionSettingsLakeDefinition:lake_depth(depth)` {#regionsettingslakedefinition-lake_depth}

配置当前构建器的「湖泊深度」属性，并返回自身以便链式调用。

- **参数**
    - `depth`（`integer`，**必填**）：数值配置：「深度」。
- **返回值**
    - `RegionSettingsLakeDefinition`：字段。

<!-- ccb-lua-function:RegionSettingsLakeDefinition.lake_size_min -->
#### `RegionSettingsLakeDefinition:lake_size_min(size)` {#regionsettingslakedefinition-lake_size_min}

配置当前构建器的「湖泊大小最小」属性，并返回自身以便链式调用。

- **参数**
    - `size`（`integer`，**必填**）：数值配置：「大小」。
- **返回值**
    - `RegionSettingsLakeDefinition`：字段。

<!-- ccb-lua-function:RegionSettingsLakeDefinition.noise_threshold_lake -->
#### `RegionSettingsLakeDefinition:noise_threshold_lake(threshold)` {#regionsettingslakedefinition-noise_threshold_lake}

配置当前构建器的「noise 阈值湖泊」属性，并返回自身以便链式调用。

- **参数**
    - `threshold`（`number`，**必填**）：数值配置：「阈值」。
- **返回值**
    - `RegionSettingsLakeDefinition`：字段。

<!-- ccb-lua-function:RegionSettingsLakeDefinition.shore_extendable_alias -->
#### `RegionSettingsLakeDefinition:shore_extendable_alias(options_or_terrain, alias, match_type)` {#regionsettingslakedefinition-shore_extendable_alias}

配置当前构建器的「shore extendable alias」属性，并返回自身以便链式调用。

- **参数**
    - `options_or_terrain`（`RegionSettingsLakeAliasOptions|string`，**必填**）：选项取值：「选项 or 地形」。
    - `alias`（`string`，可选）：文本或 ID：「alias」。
    - `match_type`（`'exact'|'type'|'subtype'|'prefix'|'contains'`，可选）：选项取值：「match 类型」。
- **返回值**
    - `RegionSettingsLakeDefinition`：字段。

<!-- ccb-lua-function:RegionSettingsLakeDefinition.shore_extendable_terrain -->
#### `RegionSettingsLakeDefinition:shore_extendable_terrain(terrain)` {#regionsettingslakedefinition-shore_extendable_terrain}

配置当前构建器的「shore extendable 地形」属性，并返回自身以便链式调用。

- **参数**
    - `terrain`（`string`，**必填**）：文本或 ID：「地形」。
- **返回值**
    - `RegionSettingsLakeDefinition`：字段。

<!-- ccb-lua-function:RegionSettingsLakeDefinition.shore_ter -->
#### `RegionSettingsLakeDefinition:shore_ter(terrain)` {#regionsettingslakedefinition-shore_ter}

配置当前构建器的「shore ter」属性，并返回自身以便链式调用。

- **参数**
    - `terrain`（`string`，**必填**）：文本或 ID：「地形」。
- **返回值**
    - `RegionSettingsLakeDefinition`：字段。

<!-- ccb-lua-function:RegionSettingsLakeDefinition.surface_ter -->
#### `RegionSettingsLakeDefinition:surface_ter(terrain)` {#regionsettingslakedefinition-surface_ter}

配置当前构建器的「surface ter」属性，并返回自身以便链式调用。

- **参数**
    - `terrain`（`string`，**必填**）：文本或 ID：「地形」。
- **返回值**
    - `RegionSettingsLakeDefinition`：字段。

### RegionSettingsLakeDefinitionOptions

<!-- ccb-lua-class:RegionSettingsLakeDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:5079</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5079)

用于描述「设置湖泊定义选项」的区域生成相关类型。

**字段 (15):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>noise_threshold_lake?</code> | <code>number</code> | 数值配置（可选）：设置或读取「noise 阈值湖泊」。 |
| <code>lake_size_min?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「湖泊大小最小」。 |
| <code>lake_depth?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「湖泊深度」。 |
| <code>invert_lakes?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「invert lakes」。 |
| <code>surface?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「surface」。 |
| <code>surface_ter?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「surface ter」。 |
| <code>shore?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「shore」。 |
| <code>shore_ter?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「shore ter」。 |
| <code>interior?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「interior」。 |
| <code>interior_ter?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「interior ter」。 |
| <code>bed?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「bed」。 |
| <code>bed_ter?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「bed ter」。 |
| <code>shore_extendable_overmap_terrain?</code> | <code>string[]</code> | 列表数组（可选）：设置或读取「shore extendable 大地图地形」。 |
| <code>shore_extendable_overmap_terrain_aliases?</code> | <code>RegionSettingsLakeAliasOptions[]</code> | 列表数组（可选）：设置或读取「shore extendable 大地图地形 aliases」。 |

### RegionSettingsMapExtrasDefinition

<!-- ccb-lua-class:RegionSettingsMapExtrasDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:5289</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5289)

用于描述「设置地图 extras 定义」的区域生成相关类型。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (2):**

<!-- ccb-lua-function:RegionSettingsMapExtrasDefinition.extra -->
#### `RegionSettingsMapExtrasDefinition:extra(extra_id)` {#regionsettingsmapextrasdefinition-extra}

配置当前构建器的「额外」属性，并返回自身以便链式调用。

- **参数**
    - `extra_id`（`string`，**必填**）：文本或 ID：「额外 ID」。
- **返回值**
    - `RegionSettingsMapExtrasDefinition`：字段。

<!-- ccb-lua-function:RegionSettingsMapExtrasDefinition.extras -->
#### `RegionSettingsMapExtrasDefinition:extras(extras)` {#regionsettingsmapextrasdefinition-extras}

配置当前构建器的「extras」属性，并返回自身以便链式调用。

- **参数**
    - `extras`（`string[]`，**必填**）：列表数组：「extras」。
- **返回值**
    - `RegionSettingsMapExtrasDefinition`：字段。

### RegionSettingsMapExtrasDefinitionOptions

<!-- ccb-lua-class:RegionSettingsMapExtrasDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:5285</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5285)

用于描述「设置地图 extras 定义选项」的区域生成相关类型。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>extras?</code> | <code>string[]</code> | 列表数组（可选）：设置或读取「extras」。 |

### RegionSettingsOceanDefinition

<!-- ccb-lua-class:RegionSettingsOceanDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:5153</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5153)

用于描述「设置海洋定义」的区域生成相关类型。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (8):**

<!-- ccb-lua-function:RegionSettingsOceanDefinition.noise_threshold_ocean -->
#### `RegionSettingsOceanDefinition:noise_threshold_ocean(threshold)` {#regionsettingsoceandefinition-noise_threshold_ocean}

配置当前构建器的「noise 阈值海洋」属性，并返回自身以便链式调用。

- **参数**
    - `threshold`（`number`，**必填**）：数值配置：「阈值」。
- **返回值**
    - `RegionSettingsOceanDefinition`：字段。

<!-- ccb-lua-function:RegionSettingsOceanDefinition.ocean_depth -->
#### `RegionSettingsOceanDefinition:ocean_depth(depth)` {#regionsettingsoceandefinition-ocean_depth}

配置当前构建器的「海洋深度」属性，并返回自身以便链式调用。

- **参数**
    - `depth`（`integer`，**必填**）：数值配置：「深度」。
- **返回值**
    - `RegionSettingsOceanDefinition`：字段。

<!-- ccb-lua-function:RegionSettingsOceanDefinition.ocean_size_min -->
#### `RegionSettingsOceanDefinition:ocean_size_min(size)` {#regionsettingsoceandefinition-ocean_size_min}

配置当前构建器的「海洋大小最小」属性，并返回自身以便链式调用。

- **参数**
    - `size`（`integer`，**必填**）：数值配置：「大小」。
- **返回值**
    - `RegionSettingsOceanDefinition`：字段。

<!-- ccb-lua-function:RegionSettingsOceanDefinition.ocean_start_east -->
#### `RegionSettingsOceanDefinition:ocean_start_east(distance)` {#regionsettingsoceandefinition-ocean_start_east}

配置当前构建器的「海洋开始 east」属性，并返回自身以便链式调用。

- **参数**
    - `distance`（`integer|nil`，**必填**）：选项取值：「距离」。
- **返回值**
    - `RegionSettingsOceanDefinition`：字段。

<!-- ccb-lua-function:RegionSettingsOceanDefinition.ocean_start_north -->
#### `RegionSettingsOceanDefinition:ocean_start_north(distance)` {#regionsettingsoceandefinition-ocean_start_north}

配置当前构建器的「海洋开始 north」属性，并返回自身以便链式调用。

- **参数**
    - `distance`（`integer|nil`，**必填**）：选项取值：「距离」。
- **返回值**
    - `RegionSettingsOceanDefinition`：字段。

<!-- ccb-lua-function:RegionSettingsOceanDefinition.ocean_start_south -->
#### `RegionSettingsOceanDefinition:ocean_start_south(distance)` {#regionsettingsoceandefinition-ocean_start_south}

配置当前构建器的「海洋开始 south」属性，并返回自身以便链式调用。

- **参数**
    - `distance`（`integer|nil`，**必填**）：选项取值：「距离」。
- **返回值**
    - `RegionSettingsOceanDefinition`：字段。

<!-- ccb-lua-function:RegionSettingsOceanDefinition.ocean_start_west -->
#### `RegionSettingsOceanDefinition:ocean_start_west(distance)` {#regionsettingsoceandefinition-ocean_start_west}

配置当前构建器的「海洋开始 west」属性，并返回自身以便链式调用。

- **参数**
    - `distance`（`integer|nil`，**必填**）：选项取值：「距离」。
- **返回值**
    - `RegionSettingsOceanDefinition`：字段。

<!-- ccb-lua-function:RegionSettingsOceanDefinition.sandy_beach_width -->
#### `RegionSettingsOceanDefinition:sandy_beach_width(width)` {#regionsettingsoceandefinition-sandy_beach_width}

配置当前构建器的「sandy beach 宽度」属性，并返回自身以便链式调用。

- **参数**
    - `width`（`integer`，**必填**）：数值配置：「宽度」。
- **返回值**
    - `RegionSettingsOceanDefinition`：字段。

### RegionSettingsOceanDefinitionOptions

<!-- ccb-lua-class:RegionSettingsOceanDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:5142</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5142)

用于描述「设置海洋定义选项」的区域生成相关类型。

**字段 (9):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>noise_threshold_ocean?</code> | <code>number</code> | 数值配置（可选）：设置或读取「noise 阈值海洋」。 |
| <code>ocean_size_min?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「海洋大小最小」。 |
| <code>ocean_depth?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「海洋深度」。 |
| <code>ocean_start_north?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「海洋开始 north」。 |
| <code>ocean_start_east?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「海洋开始 east」。 |
| <code>ocean_start_west?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「海洋开始 west」。 |
| <code>ocean_start_south?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「海洋开始 south」。 |
| <code>sandy_beach_width?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「sandy beach 宽度」。 |

### RegionSettingsRavineDefinition

<!-- ccb-lua-class:RegionSettingsRavineDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:5054</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5054)

用于描述「设置 ravine 定义」的区域生成相关类型。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (4):**

<!-- ccb-lua-function:RegionSettingsRavineDefinition.num_ravines -->
#### `RegionSettingsRavineDefinition:num_ravines(count)` {#regionsettingsravinedefinition-num_ravines}

配置当前构建器的「数值 ravines」属性，并返回自身以便链式调用。

- **参数**
    - `count`（`integer`，**必填**）：数值配置：「数量」。
- **返回值**
    - `RegionSettingsRavineDefinition`：字段。

<!-- ccb-lua-function:RegionSettingsRavineDefinition.ravine_depth -->
#### `RegionSettingsRavineDefinition:ravine_depth(depth)` {#regionsettingsravinedefinition-ravine_depth}

配置当前构建器的「ravine 深度」属性，并返回自身以便链式调用。

- **参数**
    - `depth`（`integer`，**必填**）：数值配置：「深度」。
- **返回值**
    - `RegionSettingsRavineDefinition`：字段。

<!-- ccb-lua-function:RegionSettingsRavineDefinition.ravine_range -->
#### `RegionSettingsRavineDefinition:ravine_range(range)` {#regionsettingsravinedefinition-ravine_range}

配置当前构建器的「ravine 范围」属性，并返回自身以便链式调用。

- **参数**
    - `range`（`integer`，**必填**）：数值配置：「范围」。
- **返回值**
    - `RegionSettingsRavineDefinition`：字段。

<!-- ccb-lua-function:RegionSettingsRavineDefinition.ravine_width -->
#### `RegionSettingsRavineDefinition:ravine_width(width)` {#regionsettingsravinedefinition-ravine_width}

配置当前构建器的「ravine 宽度」属性，并返回自身以便链式调用。

- **参数**
    - `width`（`integer`，**必填**）：数值配置：「宽度」。
- **返回值**
    - `RegionSettingsRavineDefinition`：字段。

### RegionSettingsRavineDefinitionOptions

<!-- ccb-lua-class:RegionSettingsRavineDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:5047</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5047)

用于描述「设置 ravine 定义选项」的区域生成相关类型。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>num_ravines?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「数值 ravines」。 |
| <code>ravine_range?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「ravine 范围」。 |
| <code>ravine_width?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「ravine 宽度」。 |
| <code>ravine_depth?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「ravine 深度」。 |

### RegionSettingsRiverDefinition

<!-- ccb-lua-class:RegionSettingsRiverDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:5245</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5245)

用于描述「设置 river 定义」的区域生成相关类型。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (5):**

<!-- ccb-lua-function:RegionSettingsRiverDefinition.river_branch_chance -->
#### `RegionSettingsRiverDefinition:river_branch_chance(chance)` {#regionsettingsriverdefinition-river_branch_chance}

配置当前构建器的「river branch 概率」属性，并返回自身以便链式调用。

- **参数**
    - `chance`（`number`，**必填**）：数值配置：「概率」。
- **返回值**
    - `RegionSettingsRiverDefinition`：字段。

<!-- ccb-lua-function:RegionSettingsRiverDefinition.river_branch_remerge_chance -->
#### `RegionSettingsRiverDefinition:river_branch_remerge_chance(chance)` {#regionsettingsriverdefinition-river_branch_remerge_chance}

配置当前构建器的「river branch remerge 概率」属性，并返回自身以便链式调用。

- **参数**
    - `chance`（`number`，**必填**）：数值配置：「概率」。
- **返回值**
    - `RegionSettingsRiverDefinition`：字段。

<!-- ccb-lua-function:RegionSettingsRiverDefinition.river_branch_scale_decrease -->
#### `RegionSettingsRiverDefinition:river_branch_scale_decrease(decrease)` {#regionsettingsriverdefinition-river_branch_scale_decrease}

配置当前构建器的「river branch 比例尺 decrease」属性，并返回自身以便链式调用。

- **参数**
    - `decrease`（`number`，**必填**）：数值配置：「decrease」。
- **返回值**
    - `RegionSettingsRiverDefinition`：字段。

<!-- ccb-lua-function:RegionSettingsRiverDefinition.river_frequency -->
#### `RegionSettingsRiverDefinition:river_frequency(frequency)` {#regionsettingsriverdefinition-river_frequency}

配置当前构建器的「river 频率」属性，并返回自身以便链式调用。

- **参数**
    - `frequency`（`number`，**必填**）：数值配置：「频率」。
- **返回值**
    - `RegionSettingsRiverDefinition`：字段。

<!-- ccb-lua-function:RegionSettingsRiverDefinition.river_scale -->
#### `RegionSettingsRiverDefinition:river_scale(scale)` {#regionsettingsriverdefinition-river_scale}

配置当前构建器的「river 比例尺」属性，并返回自身以便链式调用。

- **参数**
    - `scale`（`integer`，**必填**）：数值配置：「比例尺」。
- **返回值**
    - `RegionSettingsRiverDefinition`：字段。

### RegionSettingsRiverDefinitionOptions

<!-- ccb-lua-class:RegionSettingsRiverDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:5237</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5237)

用于描述「设置 river 定义选项」的区域生成相关类型。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>river_scale?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「river 比例尺」。 |
| <code>river_frequency?</code> | <code>number</code> | 数值配置（可选）：设置或读取「river 频率」。 |
| <code>river_branch_chance?</code> | <code>number</code> | 数值配置（可选）：设置或读取「river branch 概率」。 |
| <code>river_branch_remerge_chance?</code> | <code>number</code> | 数值配置（可选）：设置或读取「river branch remerge 概率」。 |
| <code>river_branch_scale_decrease?</code> | <code>number</code> | 数值配置（可选）：设置或读取「river branch 比例尺 decrease」。 |

### RegionSettingsTerrainFurnitureDefinition

<!-- ccb-lua-class:RegionSettingsTerrainFurnitureDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:5305</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5305)

用于描述「设置地形家具定义」的区域生成相关类型。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (2):**

<!-- ccb-lua-function:RegionSettingsTerrainFurnitureDefinition.ter_furn -->
#### `RegionSettingsTerrainFurnitureDefinition:ter_furn(ter_furn)` {#regionsettingsterrainfurnituredefinition-ter_furn}

配置当前构建器的「ter furn」属性，并返回自身以便链式调用。

- **参数**
    - `ter_furn`（`string[]`，**必填**）：列表数组：「ter furn」。
- **返回值**
    - `RegionSettingsTerrainFurnitureDefinition`：字段。

<!-- ccb-lua-function:RegionSettingsTerrainFurnitureDefinition.terrain_furniture -->
#### `RegionSettingsTerrainFurnitureDefinition:terrain_furniture(tf_id)` {#regionsettingsterrainfurnituredefinition-terrain_furniture}

配置当前构建器的「地形家具」属性，并返回自身以便链式调用。

- **参数**
    - `tf_id`（`string`，**必填**）：文本或 ID：「tf ID」。
- **返回值**
    - `RegionSettingsTerrainFurnitureDefinition`：字段。

### RegionSettingsTerrainFurnitureDefinitionOptions

<!-- ccb-lua-class:RegionSettingsTerrainFurnitureDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:5301</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5301)

用于描述「设置地形家具定义选项」的区域生成相关类型。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>ter_furn?</code> | <code>string[]</code> | 列表数组（可选）：设置或读取「ter furn」。 |

### RegionTerrainFurnitureDefinition

<!-- ccb-lua-class:RegionTerrainFurnitureDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:5763</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5763)

用于描述「地形家具定义」的区域生成相关类型。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (6):**

<!-- ccb-lua-function:RegionTerrainFurnitureDefinition.furn_id -->
#### `RegionTerrainFurnitureDefinition:furn_id(value)` {#regionterrainfurnituredefinition-furn_id}

配置当前构建器的「furn ID」属性，并返回自身以便链式调用。

- **参数**
    - `value`（`string`，**必填**）：文本或 ID：「值」。
- **返回值**
    - `RegionTerrainFurnitureDefinition`：字段。

<!-- ccb-lua-function:RegionTerrainFurnitureDefinition.replace_furniture -->
#### `RegionTerrainFurnitureDefinition:replace_furniture(furniture_id, weight)` {#regionterrainfurnituredefinition-replace_furniture}

配置当前构建器的「替换家具」属性，并返回自身以便链式调用。

- **参数**
    - `furniture_id`（`string`，**必填**）：文本或 ID：「家具 ID」。
    - `weight`（`integer`，**必填**）：数值配置：「重量」。
- **返回值**
    - `RegionTerrainFurnitureDefinition`：字段。

<!-- ccb-lua-function:RegionTerrainFurnitureDefinition.replace_terrain -->
#### `RegionTerrainFurnitureDefinition:replace_terrain(terrain_id, weight)` {#regionterrainfurnituredefinition-replace_terrain}

配置当前构建器的「替换地形」属性，并返回自身以便链式调用。

- **参数**
    - `terrain_id`（`string`，**必填**）：文本或 ID：「地形 ID」。
    - `weight`（`integer`，**必填**）：数值配置：「重量」。
- **返回值**
    - `RegionTerrainFurnitureDefinition`：字段。

<!-- ccb-lua-function:RegionTerrainFurnitureDefinition.replace_with_furniture -->
#### `RegionTerrainFurnitureDefinition:replace_with_furniture(furniture_id, weight)` {#regionterrainfurnituredefinition-replace_with_furniture}

配置当前构建器的「替换带家具」属性，并返回自身以便链式调用。

- **参数**
    - `furniture_id`（`string`，**必填**）：文本或 ID：「家具 ID」。
    - `weight`（`integer`，**必填**）：数值配置：「重量」。
- **返回值**
    - `RegionTerrainFurnitureDefinition`：字段。

<!-- ccb-lua-function:RegionTerrainFurnitureDefinition.replace_with_terrain -->
#### `RegionTerrainFurnitureDefinition:replace_with_terrain(terrain_id, weight)` {#regionterrainfurnituredefinition-replace_with_terrain}

配置当前构建器的「替换带地形」属性，并返回自身以便链式调用。

- **参数**
    - `terrain_id`（`string`，**必填**）：文本或 ID：「地形 ID」。
    - `weight`（`integer`，**必填**）：数值配置：「重量」。
- **返回值**
    - `RegionTerrainFurnitureDefinition`：字段。

<!-- ccb-lua-function:RegionTerrainFurnitureDefinition.ter_id -->
#### `RegionTerrainFurnitureDefinition:ter_id(value)` {#regionterrainfurnituredefinition-ter_id}

配置当前构建器的「ter ID」属性，并返回自身以便链式调用。

- **参数**
    - `value`（`string`，**必填**）：文本或 ID：「值」。
- **返回值**
    - `RegionTerrainFurnitureDefinition`：字段。

### RegionTerrainFurnitureDefinitionOptions

<!-- ccb-lua-class:RegionTerrainFurnitureDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:5756</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L5756)

用于描述「地形家具定义选项」的区域生成相关类型。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>ter_id?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「ter ID」。 |
| <code>furn_id?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「furn ID」。 |
| <code>replace_with_terrain?</code> | <code>PlatformWeightedEntry[]</code> | 列表数组（可选）：设置或读取「替换带地形」。 |
| <code>replace_with_furniture?</code> | <code>PlatformWeightedEntry[]</code> | 列表数组（可选）：设置或读取「替换带家具」。 |

### RelicProcgenDefinition

<!-- ccb-lua-class:RelicProcgenDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7053</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7053)

「relic procgen」的链式构建器对象。

**字段 (9):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>activated_spell</code> | <code>any</code> | 字段：设置或读取「激活法术」。 |
| <code>charge</code> | <code>any</code> | 字段：设置或读取「充能」。 |
| <code>id</code> | <code>any</code> | 唯一标识 ID。 |
| <code>item</code> | <code>any</code> | 字段：设置或读取「物品」。 |
| <code>on_hit_me</code> | <code>any</code> | 字段：设置或读取「在 hit me」。 |
| <code>on_hit_you</code> | <code>any</code> | 字段：设置或读取「在 hit you」。 |
| <code>passive_add</code> | <code>any</code> | 字段：设置或读取「passive 添加」。 |
| <code>passive_multiplier</code> | <code>any</code> | 字段：设置或读取「passive 倍率」。 |
| <code>type</code> | <code>any</code> | 字段：设置或读取「类型」。 |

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

配置当前构建器的「材料」属性，并返回自身以便链式调用。

- **参数**
    - `item_id`（`string`，**必填**）：文本或 ID：「物品 ID」。
    - `count`（`integer`，**必填**）：数值配置：「数量」。
    - `requirement`（`boolean`，可选）：布尔开关：「材料需求」。
- **返回值**
    - `RequirementDefinition`：字段。

<!-- ccb-lua-function:RequirementDefinition.component_any -->
#### `RequirementDefinition:component_any(choices)` {#requirementdefinition-component_any}

配置当前构建器的「材料 any」属性，并返回自身以便链式调用。

- **参数**
    - `choices`（`RequirementAlternative[]`，**必填**）：列表数组：「选项」。
- **返回值**
    - `RequirementDefinition`：字段。

<!-- ccb-lua-function:RequirementDefinition.quality -->
#### `RequirementDefinition:quality(quality_id, level, count)` {#requirementdefinition-quality}

配置当前构建器的「工具品质」属性，并返回自身以便链式调用。

- **参数**
    - `quality_id`（`string`，**必填**）：文本或 ID：「工具品质 ID」。
    - `level`（`integer`，**必填**）：数值配置：「等级」。
    - `count`（`integer`，**必填**）：数值配置：「数量」。
- **返回值**
    - `RequirementDefinition`：字段。

<!-- ccb-lua-function:RequirementDefinition.quality_any -->
#### `RequirementDefinition:quality_any(choices)` {#requirementdefinition-quality_any}

配置当前构建器的「工具品质 any」属性，并返回自身以便链式调用。

- **参数**
    - `choices`（`RequirementQualityAlternative[]`，**必填**）：列表数组：「选项」。
- **返回值**
    - `RequirementDefinition`：字段。

<!-- ccb-lua-function:RequirementDefinition.tool -->
#### `RequirementDefinition:tool(item_id, count, requirement)` {#requirementdefinition-tool}

配置当前构建器的「工具」属性，并返回自身以便链式调用。

- **参数**
    - `item_id`（`string`，**必填**）：文本或 ID：「物品 ID」。
    - `count`（`integer`，**必填**）：数值配置：「数量」。
    - `requirement`（`boolean`，可选）：布尔开关：「材料需求」。
- **返回值**
    - `RequirementDefinition`：字段。

<!-- ccb-lua-function:RequirementDefinition.tool_any -->
#### `RequirementDefinition:tool_any(choices)` {#requirementdefinition-tool_any}

配置当前构建器的「工具 any」属性，并返回自身以便链式调用。

- **参数**
    - `choices`（`RecipeToolAlternative[]`，**必填**）：列表数组：「选项」。
- **返回值**
    - `RequirementDefinition`：字段。

<!-- ccb-lua-function:RequirementDefinition.tool_charges -->
#### `RequirementDefinition:tool_charges(item_id, charges, requirement)` {#requirementdefinition-tool_charges}

配置当前构建器的「工具充能次数」属性，并返回自身以便链式调用。

- **参数**
    - `item_id`（`string`，**必填**）：文本或 ID：「物品 ID」。
    - `charges`（`integer`，**必填**）：数值配置：「充能次数」。
    - `requirement`（`boolean`，可选）：布尔开关：「材料需求」。
- **返回值**
    - `RequirementDefinition`：字段。

### RequirementDefinitionOptions

<!-- ccb-lua-class:RequirementDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2103</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2103)

配置「材料需求定义」时传入的选项表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id?</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | 显示名称（或稳定名称）。 |

### RotatableSymbolDefinition

<!-- ccb-lua-class:RotatableSymbolDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3474</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3474)

「rotatable 符号」的链式构建器对象。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>key</code> | <code>string</code> | 文本或 ID：设置或读取「键」。 |

### RotatableSymbolDefinitionOptions

<!-- ccb-lua-class:RotatableSymbolDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3471</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3471)

配置「rotatable 符号定义」时传入的选项表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>symbols</code> | <code>string[]</code> | 列表数组：设置或读取「symbols」。 |

### ScenarioDefinition

<!-- ccb-lua-class:ScenarioDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2243</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2243)

「开局场景」的链式构建器对象。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (8):**

<!-- ccb-lua-function:ScenarioDefinition.allowed_trait -->
#### `ScenarioDefinition:allowed_trait(trait_id)` {#scenariodefinition-allowed_trait}

配置当前构建器的「允许特性」属性，并返回自身以便链式调用。

- **参数**
    - `trait_id`（`string`，**必填**）：文本或 ID：「特性 ID」。
- **返回值**
    - `ScenarioDefinition`：字段。

<!-- ccb-lua-function:ScenarioDefinition.flag -->
#### `ScenarioDefinition:flag(name)` {#scenariodefinition-flag}

配置当前构建器的「标记」属性，并返回自身以便链式调用。

- **参数**
    - `name`（`string`，**必填**）：文本或 ID：「名称」。
- **返回值**
    - `ScenarioDefinition`：字段。

<!-- ccb-lua-function:ScenarioDefinition.forbidden_trait -->
#### `ScenarioDefinition:forbidden_trait(trait_id)` {#scenariodefinition-forbidden_trait}

配置当前构建器的「forbidden 特性」属性，并返回自身以便链式调用。

- **参数**
    - `trait_id`（`string`，**必填**）：文本或 ID：「特性 ID」。
- **返回值**
    - `ScenarioDefinition`：字段。

<!-- ccb-lua-function:ScenarioDefinition.forced_trait -->
#### `ScenarioDefinition:forced_trait(trait_id)` {#scenariodefinition-forced_trait}

配置当前构建器的「forced 特性」属性，并返回自身以便链式调用。

- **参数**
    - `trait_id`（`string`，**必填**）：文本或 ID：「特性 ID」。
- **返回值**
    - `ScenarioDefinition`：字段。

<!-- ccb-lua-function:ScenarioDefinition.location -->
#### `ScenarioDefinition:location(location_id)` {#scenariodefinition-location}

配置当前构建器的「位置」属性，并返回自身以便链式调用。

- **参数**
    - `location_id`（`string`，**必填**）：文本或 ID：「位置 ID」。
- **返回值**
    - `ScenarioDefinition`：字段。

<!-- ccb-lua-function:ScenarioDefinition.on_start -->
#### `ScenarioDefinition:on_start(handler_id)` {#scenariodefinition-on_start}

配置当前构建器的「在开始」属性，并返回自身以便链式调用。

- **参数**
    - `handler_id`（`string`，**必填**）：文本或 ID：「回调 ID」。
- **返回值**
    - `ScenarioDefinition`：字段。

<!-- ccb-lua-function:ScenarioDefinition.profession -->
#### `ScenarioDefinition:profession(profession_id)` {#scenariodefinition-profession}

配置当前构建器的「职业」属性，并返回自身以便链式调用。

- **参数**
    - `profession_id`（`string`，**必填**）：文本或 ID：「职业 ID」。
- **返回值**
    - `ScenarioDefinition`：字段。

<!-- ccb-lua-function:ScenarioDefinition.requirement -->
#### `ScenarioDefinition:requirement(achievement_id)` {#scenariodefinition-requirement}

配置当前构建器的「材料需求」属性，并返回自身以便链式调用。

- **参数**
    - `achievement_id`（`string`，**必填**）：文本或 ID：「成就 ID」。
- **返回值**
    - `ScenarioDefinition`：字段。

### ScenarioDefinitionOptions

<!-- ccb-lua-class:ScenarioDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2215</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2215)

配置「开局场景定义」时传入的选项表。

**字段 (24):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>inherits?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「inherits」。 |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | 显示名称（或稳定名称）。 |
| <code>female_name?</code> | <code>string&#124;LocalizedText</code> | 可翻译文本（可选）：设置或读取「female 名称」。 |
| <code>description?</code> | <code>string&#124;LocalizedText</code> | 可读说明文字。 |
| <code>female_description?</code> | <code>string&#124;LocalizedText</code> | 可翻译文本（可选）：设置或读取「female 说明」。 |
| <code>start_name?</code> | <code>string&#124;LocalizedText</code> | 可翻译文本（可选）：设置或读取「开始名称」。 |
| <code>points?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「点列表」。 |
| <code>blacklist?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「黑名单」。 |
| <code>extra_professions?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「额外 professions」。 |
| <code>whitelist_hobbies?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「白名单 hobbies」。 |
| <code>reveal_locale?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「reveal locale」。 |
| <code>hard_requirement?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「hard 材料需求」。 |
| <code>distance_initial_visibility?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「距离初始 visibility」。 |
| <code>map_extra?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「地图额外」。 |
| <code>requirement?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「材料需求」。 |
| <code>on_start?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「在开始」。 |
| <code>locations?</code> | <code>string[]</code> | 列表数组（可选）：设置或读取「locations」。 |
| <code>professions?</code> | <code>string[]</code> | 列表数组（可选）：设置或读取「professions」。 |
| <code>hobbies?</code> | <code>string[]</code> | 列表数组（可选）：设置或读取「hobbies」。 |
| <code>allowed_traits?</code> | <code>string[]</code> | 列表数组（可选）：设置或读取「允许特性」。 |
| <code>forced_traits?</code> | <code>string[]</code> | 列表数组（可选）：设置或读取「forced 特性」。 |
| <code>forbidden_traits?</code> | <code>string[]</code> | 列表数组（可选）：设置或读取「forbidden 特性」。 |
| <code>flags?</code> | <code>string[]</code> | 列表数组（可选）：设置或读取「标记」。 |

### ScentTypeDefinition

<!-- ccb-lua-class:ScentTypeDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2185</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2185)

「scent 类型」的链式构建器对象。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (1):**

<!-- ccb-lua-function:ScentTypeDefinition.receptive_species -->
#### `ScentTypeDefinition:receptive_species(species_id)` {#scenttypedefinition-receptive_species}

配置当前构建器的「receptive 物种」属性，并返回自身以便链式调用。

- **参数**
    - `species_id`（`string`，**必填**）：文本或 ID：「物种 ID」。
- **返回值**
    - `ScentTypeDefinition`：字段。

### ScentTypeDefinitionOptions

<!-- ccb-lua-class:ScentTypeDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2182</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2182)

配置「scent 类型定义」时传入的选项表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

### ScoreDefinition

<!-- ccb-lua-class:ScoreDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4044</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4044)

「得分」的链式构建器对象。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

### ScoreDefinitionOptions

<!-- ccb-lua-class:ScoreDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4039</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4039)

配置「得分定义」时传入的选项表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>statistic</code> | <code>string</code> | 文本或 ID：设置或读取「statistic」。 |
| <code>description?</code> | <code>string&#124;LocalizedText</code> | 可读说明文字。 |

### ShopkeeperDefinition

<!-- ccb-lua-class:ShopkeeperDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4960</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4960)

「店主」的链式构建器对象。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (1):**

<!-- ccb-lua-function:ShopkeeperDefinition.entry -->
#### `ShopkeeperDefinition:entry(item, category, item_group, message, rate, condition_handler)` {#shopkeeperdefinition-entry}

配置当前构建器的「条目」属性，并返回自身以便链式调用。

- **参数**
    - `item`（`string`，**必填**）：文本或 ID：「物品」。
    - `category`（`string`，**必填**）：文本或 ID：「分类」。
    - `item_group`（`string`，**必填**）：文本或 ID：「物品分组」。
    - `message`（`string|LocalizedText`，**必填**）：可翻译文本：「消息」。
    - `rate`（`integer`，可选）：数值配置：「rate」。
    - `condition_handler`（`string`，可选）：文本或 ID：「条件回调」。
- **返回值**
    - `ShopkeeperDefinition`：字段。

### ShopkeeperDefinitionOptions

<!-- ccb-lua-class:ShopkeeperDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4949</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4949)

配置「店主定义」时传入的选项表。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>message?</code> | <code>string&#124;LocalizedText</code> | 面向读者的说明文字。 |
| <code>default_rate?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「默认 rate」。 |
| <code>junk_threshold_cents?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「junk 阈值 cents」。 |
| <code>predicate?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「条件」。 |

### SkillDefinition

<!-- ccb-lua-class:SkillDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6154</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6154)

「技能」的链式构建器对象。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (8):**

<!-- ccb-lua-function:SkillDefinition.attack_time -->
#### `SkillDefinition:attack_time(minimum, base, reduction_per_level)` {#skilldefinition-attack_time}

配置当前构建器的「攻击时间」属性，并返回自身以便链式调用。

- **参数**
    - `minimum`（`integer`，**必填**）：数值配置：「最小」。
    - `base`（`integer`，**必填**）：数值配置：「基础」。
    - `reduction_per_level`（`integer`，**必填**）：数值配置：「reduction per 等级」。
- **返回值**
    - `SkillDefinition`：字段。

<!-- ccb-lua-function:SkillDefinition.companion_practice -->
#### `SkillDefinition:companion_practice(practice_id, weight)` {#skilldefinition-companion_practice}

配置当前构建器的「companion 练习」属性，并返回自身以便链式调用。

- **参数**
    - `practice_id`（`string`，**必填**）：文本或 ID：「练习 ID」。
    - `weight`（`integer`，**必填**）：数值配置：「重量」。
- **返回值**
    - `SkillDefinition`：字段。

<!-- ccb-lua-function:SkillDefinition.companion_rank_factors -->
#### `SkillDefinition:companion_rank_factors(combat, survival, industry)` {#skilldefinition-companion_rank_factors}

配置当前构建器的「companion rank factors」属性，并返回自身以便链式调用。

- **参数**
    - `combat`（`integer`，**必填**）：数值配置：「战斗」。
    - `survival`（`integer`，**必填**）：数值配置：「survival」。
    - `industry`（`integer`，**必填**）：数值配置：「industry」。
- **返回值**
    - `SkillDefinition`：字段。

<!-- ccb-lua-function:SkillDefinition.level_description -->
#### `SkillDefinition:level_description(level, theory, practice)` {#skilldefinition-level_description}

配置当前构建器的「等级说明」属性，并返回自身以便链式调用。

- **参数**
    - `level`（`integer`，**必填**）：数值配置：「等级」。
    - `theory`（`string|LocalizedText`，**必填**）：可翻译文本：「theory」。
    - `practice`（`string|LocalizedText`，可选）：可翻译文本：「练习」。
- **返回值**
    - `SkillDefinition`：字段。

<!-- ccb-lua-function:SkillDefinition.level_description_practice -->
#### `SkillDefinition:level_description_practice(level, practice)` {#skilldefinition-level_description_practice}

配置当前构建器的「等级说明练习」属性，并返回自身以便链式调用。

- **参数**
    - `level`（`integer`，**必填**）：数值配置：「等级」。
    - `practice`（`string|LocalizedText`，**必填**）：可翻译文本：「练习」。
- **返回值**
    - `SkillDefinition`：字段。

<!-- ccb-lua-function:SkillDefinition.requires_all_trait -->
#### `SkillDefinition:requires_all_trait(trait_id)` {#skilldefinition-requires_all_trait}

配置当前构建器的「需要 all 特性」属性，并返回自身以便链式调用。

- **参数**
    - `trait_id`（`string`，**必填**）：文本或 ID：「特性 ID」。
- **返回值**
    - `SkillDefinition`：字段。

<!-- ccb-lua-function:SkillDefinition.requires_any_trait -->
#### `SkillDefinition:requires_any_trait(trait_id)` {#skilldefinition-requires_any_trait}

配置当前构建器的「需要 any 特性」属性，并返回自身以便链式调用。

- **参数**
    - `trait_id`（`string`，**必填**）：文本或 ID：「特性 ID」。
- **返回值**
    - `SkillDefinition`：字段。

<!-- ccb-lua-function:SkillDefinition.tag -->
#### `SkillDefinition:tag(tag)` {#skilldefinition-tag}

配置当前构建器的「标签」属性，并返回自身以便链式调用。

- **参数**
    - `tag`（`string`，**必填**）：文本或 ID：「标签」。
- **返回值**
    - `SkillDefinition`：字段。

### SkillDefinitionOptions

<!-- ccb-lua-class:SkillDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6144</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6144)

配置「技能定义」时传入的选项表。

**字段 (8):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | 显示名称（或稳定名称）。 |
| <code>description</code> | <code>string&#124;LocalizedText</code> | 可读说明文字。 |
| <code>display_category?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「显示分类」。 |
| <code>sort_rank?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「sort rank」。 |
| <code>teachable?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「teachable」。 |
| <code>obsolete?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「obsolete」。 |
| <code>consumes_focus?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「consumes 专注」。 |

### SkillDisplayDefinition

<!-- ccb-lua-class:SkillDisplayDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6140</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6140)

「技能显示」的链式构建器对象。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

### SkillDisplayDefinitionOptions

<!-- ccb-lua-class:SkillDisplayDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6136</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6136)

配置「技能显示定义」时传入的选项表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>label?</code> | <code>string&#124;LocalizedText</code> | 界面上显示的按钮或选项文字。 |

### SnippetCategoryDefinition

<!-- ccb-lua-class:SnippetCategoryDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4187</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4187)

「文本片段分类」的链式构建器对象。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (2):**

<!-- ccb-lua-function:SnippetCategoryDefinition.entry -->
#### `SnippetCategoryDefinition:entry(options)` {#snippetcategorydefinition-entry}

配置当前构建器的「条目」属性，并返回自身以便链式调用。

- **参数**
    - `options`（`SnippetEntryOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `SnippetCategoryDefinition`：字段。

<!-- ccb-lua-function:SnippetCategoryDefinition.text -->
#### `SnippetCategoryDefinition:text(text, weight)` {#snippetcategorydefinition-text}

配置当前构建器的「文本」属性，并返回自身以便链式调用。

- **参数**
    - `text`（`string|LocalizedText`，**必填**）：可翻译文本：「文本」。
    - `weight`（`integer`，可选）：数值配置：「重量」。
- **返回值**
    - `SnippetCategoryDefinition`：字段。

### SnippetCategoryDefinitionOptions

<!-- ccb-lua-class:SnippetCategoryDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4171</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4171)

配置「文本片段分类定义」时传入的选项表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

### SoundEffectDefinition

<!-- ccb-lua-class:SoundEffectDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4221</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4221)

「音效状态效果」的链式构建器对象。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (1):**

<!-- ccb-lua-function:SoundEffectDefinition.file -->
#### `SoundEffectDefinition:file(relative_file)` {#soundeffectdefinition-file}

配置当前构建器的「文件」属性，并返回自身以便链式调用。

- **参数**
    - `relative_file`（`string`，**必填**）：文本或 ID：「relative 文件」。
- **返回值**
    - `SoundEffectDefinition`：字段。

### SoundEffectDefinitionOptions

<!-- ccb-lua-class:SoundEffectDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4213</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4213)

配置「音效状态效果定义」时传入的选项表。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>variant?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「variant」。 |
| <code>season?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「季节」。 |
| <code>is_indoors?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「是否 indoors」。 |
| <code>is_night?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「是否夜晚」。 |
| <code>volume?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「体积」。 |

### SoundEffectPreloadDefinitionOptions

<!-- ccb-lua-class:SoundEffectPreloadDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4229</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4229)

配置「音效状态效果 preload 定义」时传入的选项表。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>variant?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「variant」。 |
| <code>season?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「季节」。 |
| <code>is_indoors?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「是否 indoors」。 |
| <code>is_night?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「是否夜晚」。 |

### SpeciesDefinition

<!-- ccb-lua-class:SpeciesDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3302</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3302)

「物种」的链式构建器对象。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>description</code> | <code>fun(self:SpeciesDefinition, text:string&#124;LocalizedText):SpeciesDefinition</code> | 可读说明文字。 |
| <code>footsteps</code> | <code>fun(self:SpeciesDefinition, text:string&#124;LocalizedText):SpeciesDefinition</code> | 可翻译文本：设置或读取「footsteps」。 |

**函数与方法 (4):**

<!-- ccb-lua-function:SpeciesDefinition.anger -->
#### `SpeciesDefinition:anger(trigger)` {#speciesdefinition-anger}

配置当前构建器的「愤怒」属性，并返回自身以便链式调用。

- **参数**
    - `trigger`（`'STALK'|'PLAYER_WEAK'|'PLAYER_CLOSE'|'HOSTILE_SEEN'|'HURT'|'FIRE'|'FRIEND_DIED'|'FRIEND_ATTACKED'|'SOUND'|'PLAYER_NEAR_BABY'|'MATING_SEASON'|'BRIGHT_LIGHT'`，**必填**）：选项取值：「触发」。
- **返回值**
    - `SpeciesDefinition`：字段。

<!-- ccb-lua-function:SpeciesDefinition.fear -->
#### `SpeciesDefinition:fear(trigger)` {#speciesdefinition-fear}

配置当前构建器的「恐惧」属性，并返回自身以便链式调用。

- **参数**
    - `trigger`（`'STALK'|'PLAYER_WEAK'|'PLAYER_CLOSE'|'HOSTILE_SEEN'|'HURT'|'FIRE'|'FRIEND_DIED'|'FRIEND_ATTACKED'|'SOUND'|'PLAYER_NEAR_BABY'|'MATING_SEASON'|'BRIGHT_LIGHT'`，**必填**）：选项取值：「触发」。
- **返回值**
    - `SpeciesDefinition`：字段。

<!-- ccb-lua-function:SpeciesDefinition.flag -->
#### `SpeciesDefinition:flag(flag_id)` {#speciesdefinition-flag}

配置当前构建器的「标记」属性，并返回自身以便链式调用。

- **参数**
    - `flag_id`（`string`，**必填**）：文本或 ID：「标记 ID」。
- **返回值**
    - `SpeciesDefinition`：字段。

<!-- ccb-lua-function:SpeciesDefinition.placate -->
#### `SpeciesDefinition:placate(trigger)` {#speciesdefinition-placate}

配置当前构建器的「placate」属性，并返回自身以便链式调用。

- **参数**
    - `trigger`（`'STALK'|'PLAYER_WEAK'|'PLAYER_CLOSE'|'HOSTILE_SEEN'|'HURT'|'FIRE'|'FRIEND_DIED'|'FRIEND_ATTACKED'|'SOUND'|'PLAYER_NEAR_BABY'|'MATING_SEASON'|'BRIGHT_LIGHT'`，**必填**）：选项取值：「触发」。
- **返回值**
    - `SpeciesDefinition`：字段。

### SpeciesDefinitionOptions

<!-- ccb-lua-class:SpeciesDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3296</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3296)

配置「物种定义」时传入的选项表。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>description?</code> | <code>string&#124;LocalizedText</code> | 可读说明文字。 |
| <code>footsteps?</code> | <code>string&#124;LocalizedText</code> | 可翻译文本（可选）：设置或读取「footsteps」。 |
| <code>bleeds?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「bleeds」。 |

### SpeechPoolDefinition

<!-- ccb-lua-class:SpeechPoolDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4072</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4072)

「speech pool」的链式构建器对象。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (1):**

<!-- ccb-lua-function:SpeechPoolDefinition.line -->
#### `SpeechPoolDefinition:line(sound, volume)` {#speechpooldefinition-line}

配置当前构建器的「连线」属性，并返回自身以便链式调用。

- **参数**
    - `sound`（`string|LocalizedText`，**必填**）：可翻译文本：「音效」。
    - `volume`（`integer`，**必填**）：数值配置：「体积」。
- **返回值**
    - `SpeechPoolDefinition`：字段。

### SpeechPoolDefinitionOptions

<!-- ccb-lua-class:SpeechPoolDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4069</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4069)

配置「speech pool 定义」时传入的选项表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

### SpeedDescriptionDefinition

<!-- ccb-lua-class:SpeedDescriptionDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2352</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2352)

「速度说明」的链式构建器对象。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (1):**

<!-- ccb-lua-function:SpeedDescriptionDefinition.value -->
#### `SpeedDescriptionDefinition:value(threshold, descriptions)` {#speeddescriptiondefinition-value}

配置当前构建器的「值」属性，并返回自身以便链式调用。

- **参数**
    - `threshold`（`number`，**必填**）：数值配置：「阈值」。
    - `descriptions`（`string[]`，**必填**）：列表数组：「descriptions」。
- **返回值**
    - `SpeedDescriptionDefinition`：字段。

### SpeedDescriptionDefinitionOptions

<!-- ccb-lua-class:SpeedDescriptionDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2349</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2349)

配置「速度说明定义」时传入的选项表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

### SpellDefinition

<!-- ccb-lua-class:SpellDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7064</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7064)

用于描述「定义」的法术相关类型。

**字段 (17):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>bodypart</code> | <code>any</code> | 字段：设置或读取「身体部位」。 |
| <code>caster_when</code> | <code>fun(self:SpellDefinition, handler:string, failure_message:string&#124;LocalizedText):SpellDefinition</code> | 可翻译文本：设置或读取「caster 条件」。 |
| <code>dynamic_stat</code> | <code>any</code> | 字段：设置或读取「动态属性」。 |
| <code>extra_spell</code> | <code>fun(self:SpellDefinition, options:CcbFakeSpellOptions):SpellDefinition</code> | 回调函数：设置或读取「额外法术」。 |
| <code>flag</code> | <code>any</code> | 字段：设置或读取「标记」。 |
| <code>id</code> | <code>any</code> | 唯一标识 ID。 |
| <code>ignore_species</code> | <code>any</code> | 字段：设置或读取「ignore 物种」。 |
| <code>learn_spell</code> | <code>any</code> | 字段：设置或读取「学习法术」。 |
| <code>lua_effect</code> | <code>any</code> | 字段：设置或读取「lua 状态效果」。 |
| <code>lua_impact</code> | <code>fun(self:SpellDefinition, handler:string):SpellDefinition</code> | 回调函数：设置或读取「lua impact」。 |
| <code>progression</code> | <code>fun(self:SpellDefinition, level_handler:string, experience_handler:string):SpellDefinition</code> | 回调函数：设置或读取「进度」。 |
| <code>stat</code> | <code>any</code> | 字段：设置或读取「属性」。 |
| <code>stat_range</code> | <code>any</code> | 字段：设置或读取「属性范围」。 |
| <code>target</code> | <code>any</code> | 字段：设置或读取「目标」。 |
| <code>target_monster</code> | <code>any</code> | 字段：设置或读取「目标怪物」。 |
| <code>target_species</code> | <code>any</code> | 字段：设置或读取「目标物种」。 |
| <code>target_when</code> | <code>fun(self:SpellDefinition, handler:string, failure_message:string&#124;LocalizedText):SpellDefinition</code> | 可翻译文本：设置或读取「目标条件」。 |

### SpellDefinitionOptions

<!-- ccb-lua-class:SpellDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7526</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7526)

用于描述「定义选项」的法术相关类型。

**字段 (9):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name</code> | <code>string&#124;LocalizedText</code> | 显示名称（或稳定名称）。 |
| <code>description</code> | <code>string&#124;LocalizedText</code> | 可读说明文字。 |
| <code>skill?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「技能」。 |
| <code>message?</code> | <code>string&#124;LocalizedText</code> | 面向读者的说明文字。 |
| <code>sound_description?</code> | <code>string&#124;LocalizedText</code> | 可翻译文本（可选）：设置或读取「音效说明」。 |
| <code>caster_condition_fail_message?</code> | <code>string&#124;LocalizedText</code> | 可翻译文本（可选）：设置或读取「caster 条件失败消息」。 |
| <code>target_condition_fail_message?</code> | <code>string&#124;LocalizedText</code> | 可翻译文本（可选）：设置或读取「目标条件失败消息」。 |
| <code>[string]</code> | <code>any</code> | 允许附带的其他扩展键值。 |

### StartLocationDefinition

<!-- ccb-lua-class:StartLocationDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3852</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3852)

「开始位置」的链式构建器对象。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (5):**

<!-- ccb-lua-function:StartLocationDefinition.city_distance -->
#### `StartLocationDefinition:city_distance(minimum, maximum)` {#startlocationdefinition-city_distance}

配置当前构建器的「城市距离」属性，并返回自身以便链式调用。

- **参数**
    - `minimum`（`integer`，**必填**）：数值配置：「最小」。
    - `maximum`（`integer`，**必填**）：数值配置：「最大」。
- **返回值**
    - `StartLocationDefinition`：字段。

<!-- ccb-lua-function:StartLocationDefinition.city_size -->
#### `StartLocationDefinition:city_size(minimum, maximum)` {#startlocationdefinition-city_size}

配置当前构建器的「城市大小」属性，并返回自身以便链式调用。

- **参数**
    - `minimum`（`integer`，**必填**）：数值配置：「最小」。
    - `maximum`（`integer`，**必填**）：数值配置：「最大」。
- **返回值**
    - `StartLocationDefinition`：字段。

<!-- ccb-lua-function:StartLocationDefinition.flag -->
#### `StartLocationDefinition:flag(flag_id)` {#startlocationdefinition-flag}

配置当前构建器的「标记」属性，并返回自身以便链式调用。

- **参数**
    - `flag_id`（`string`，**必填**）：文本或 ID：「标记 ID」。
- **返回值**
    - `StartLocationDefinition`：字段。

<!-- ccb-lua-function:StartLocationDefinition.terrain -->
#### `StartLocationDefinition:terrain(terrain_id, options)` {#startlocationdefinition-terrain}

配置当前构建器的「地形」属性，并返回自身以便链式调用。

- **参数**
    - `terrain_id`（`string`，**必填**）：文本或 ID：「地形 ID」。
    - `options`（`StartLocationTerrainOptions`，可选）：字段：「选项」。
- **返回值**
    - `StartLocationDefinition`：字段。

<!-- ccb-lua-function:StartLocationDefinition.z_levels -->
#### `StartLocationDefinition:z_levels(minimum, maximum)` {#startlocationdefinition-z_levels}

配置当前构建器的「z 等级」属性，并返回自身以便链式调用。

- **参数**
    - `minimum`（`integer`，**必填**）：数值配置：「最小」。
    - `maximum`（`integer`，**必填**）：数值配置：「最大」。
- **返回值**
    - `StartLocationDefinition`：字段。

### StartLocationDefinitionOptions

<!-- ccb-lua-class:StartLocationDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3844</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3844)

配置「开始位置定义」时传入的选项表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name</code> | <code>string&#124;LocalizedText</code> | 显示名称（或稳定名称）。 |

### StaticMapgenDefinitionOptions

<!-- ccb-lua-class:StaticMapgenDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:11493</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L11493)

用于描述「地图生成定义选项」的静态配置表。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>kind</code> | <code>&#x27;overmap&#x27;&#124;&#x27;nested&#x27;&#124;&#x27;update&#x27;</code> | 选项取值：设置或读取「类型」。 |
| <code>id</code> | <code>string&#124;string[]&#124;string[][]</code> | 唯一标识 ID。 |
| <code>layout</code> | <code>StaticOvermapMapgenLayout</code> | 字段：设置或读取「布局」。 |
| <code>weight?</code> | <code>integer&#124;StaticMapgenGlobalWeight</code> | 选项取值（可选）：设置或读取「重量」。 |

### StaticWidgetConditions

<!-- ccb-lua-class:StaticWidgetConditions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:8539</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L8539)

用于描述「界面组件条件」的静态配置表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>compare</code> | <code>fun(reading:WidgetReading, operator:&quot;==&quot;&#124;&quot;!=&quot;&#124;&quot;&gt;&quot;&#124;&quot;&gt;=&quot;&#124;&quot;&lt;&quot;&#124;&quot;&lt;=&quot;, threshold:number, argument?:string):StaticDialoguePredicate</code> | 回调函数：设置或读取「比较」。 |
| <code>test</code> | <code>fun(state:WidgetState, argument?:string):StaticDialoguePredicate</code> | 回调函数：设置或读取「test」。 |

### SubBodyPartDefinition

<!-- ccb-lua-class:SubBodyPartDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2879</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2879)

「子身体部件」的链式构建器对象。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name</code> | <code>fun(self:SubBodyPartDefinition, text:string&#124;LocalizedText):SubBodyPartDefinition</code> | 显示名称（或稳定名称）。 |
| <code>plural_name</code> | <code>fun(self:SubBodyPartDefinition, text:string&#124;LocalizedText):SubBodyPartDefinition</code> | 可翻译文本：设置或读取「plural 名称」。 |

**函数与方法 (2):**

<!-- ccb-lua-function:SubBodyPartDefinition.location_under -->
#### `SubBodyPartDefinition:location_under(sub_body_part_id)` {#subbodypartdefinition-location_under}

配置当前构建器的「位置 under」属性，并返回自身以便链式调用。

- **参数**
    - `sub_body_part_id`（`string`，**必填**）：文本或 ID：「子身体部件 ID」。
- **返回值**
    - `SubBodyPartDefinition`：字段。

<!-- ccb-lua-function:SubBodyPartDefinition.unarmed_damage -->
#### `SubBodyPartDefinition:unarmed_damage(damage_type, amount)` {#subbodypartdefinition-unarmed_damage}

配置当前构建器的「unarmed 伤害」属性，并返回自身以便链式调用。

- **参数**
    - `damage_type`（`string`，**必填**）：文本或 ID：「伤害类型」。
    - `amount`（`number`，**必填**）：数值配置：「数量」。
- **返回值**
    - `SubBodyPartDefinition`：字段。

### SubBodyPartDefinitionOptions

<!-- ccb-lua-class:SubBodyPartDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2867</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2867)

配置「子身体部件定义」时传入的选项表。

**字段 (10):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name</code> | <code>string&#124;LocalizedText</code> | 显示名称（或稳定名称）。 |
| <code>plural_name?</code> | <code>string&#124;LocalizedText</code> | 可翻译文本（可选）：设置或读取「plural 名称」。 |
| <code>parent</code> | <code>string</code> | 文本或 ID：设置或读取「parent」。 |
| <code>opposite?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「opposite」。 |
| <code>side?</code> | <code>&#x27;left&#x27;&#124;&#x27;right&#x27;&#124;&#x27;both&#x27;</code> | 选项取值（可选）：设置或读取「side」。 |
| <code>secondary?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「secondary」。 |
| <code>maximum_coverage?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「最大覆盖率」。 |
| <code>similar_body_part?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「similar 身体部件」。 |
| <code>locations_under?</code> | <code>string[]</code> | 列表数组（可选）：设置或读取「locations under」。 |

### TechniqueDefinition

<!-- ccb-lua-class:TechniqueDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4404</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4404)

「招式」的链式构建器对象。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (12):**

<!-- ccb-lua-function:TechniqueDefinition.accuracy_bonus -->
#### `TechniqueDefinition:accuracy_bonus(bonus)` {#techniquedefinition-accuracy_bonus}

配置当前构建器的「accuracy 加成」属性，并返回自身以便链式调用。

- **参数**
    - `bonus`（`number`，**必填**）：数值配置：「加成」。
- **返回值**
    - `TechniqueDefinition`：字段。

<!-- ccb-lua-function:TechniqueDefinition.active_when -->
#### `TechniqueDefinition:active_when(handler_id)` {#techniquedefinition-active_when}

配置当前构建器的「启用条件」属性，并返回自身以便链式调用。

- **参数**
    - `handler_id`（`string`，**必填**）：文本或 ID：「回调 ID」。
- **返回值**
    - `TechniqueDefinition`：字段。

<!-- ccb-lua-function:TechniqueDefinition.attack_vector -->
#### `TechniqueDefinition:attack_vector(attack_vector_id)` {#techniquedefinition-attack_vector}

配置当前构建器的「攻击 vector」属性，并返回自身以便链式调用。

- **参数**
    - `attack_vector_id`（`string`，**必填**）：文本或 ID：「攻击 vector ID」。
- **返回值**
    - `TechniqueDefinition`：字段。

<!-- ccb-lua-function:TechniqueDefinition.charge_damage -->
#### `TechniqueDefinition:charge_damage(handler_id)` {#techniquedefinition-charge_damage}

配置当前构建器的「充能伤害」属性，并返回自身以便链式调用。

- **参数**
    - `handler_id`（`string`，**必填**）：文本或 ID：「回调 ID」。
- **返回值**
    - `TechniqueDefinition`：字段。

<!-- ccb-lua-function:TechniqueDefinition.cooldown_duration -->
#### `TechniqueDefinition:cooldown_duration(handler_id)` {#techniquedefinition-cooldown_duration}

配置当前构建器的「冷却时长」属性，并返回自身以便链式调用。

- **参数**
    - `handler_id`（`string`，**必填**）：文本或 ID：「回调 ID」。
- **返回值**
    - `TechniqueDefinition`：字段。

<!-- ccb-lua-function:TechniqueDefinition.damage_multiplier -->
#### `TechniqueDefinition:damage_multiplier(damage_type, multiplier)` {#techniquedefinition-damage_multiplier}

配置当前构建器的「伤害倍率」属性，并返回自身以便链式调用。

- **参数**
    - `damage_type`（`string`，**必填**）：文本或 ID：「伤害类型」。
    - `multiplier`（`number`，**必填**）：数值配置：「倍率」。
- **返回值**
    - `TechniqueDefinition`：字段。

<!-- ccb-lua-function:TechniqueDefinition.flag -->
#### `TechniqueDefinition:flag(flag_id)` {#techniquedefinition-flag}

配置当前构建器的「标记」属性，并返回自身以便链式调用。

- **参数**
    - `flag_id`（`string`，**必填**）：文本或 ID：「标记 ID」。
- **返回值**
    - `TechniqueDefinition`：字段。

<!-- ccb-lua-function:TechniqueDefinition.move_cost_multiplier -->
#### `TechniqueDefinition:move_cost_multiplier(multiplier)` {#techniquedefinition-move_cost_multiplier}

配置当前构建器的「移动消耗倍率」属性，并返回自身以便链式调用。

- **参数**
    - `multiplier`（`number`，**必填**）：数值配置：「倍率」。
- **返回值**
    - `TechniqueDefinition`：字段。

<!-- ccb-lua-function:TechniqueDefinition.on_apply -->
#### `TechniqueDefinition:on_apply(handler_id)` {#techniquedefinition-on_apply}

配置当前构建器的「在应用」属性，并返回自身以便链式调用。

- **参数**
    - `handler_id`（`string`，**必填**）：文本或 ID：「回调 ID」。
- **返回值**
    - `TechniqueDefinition`：字段。

<!-- ccb-lua-function:TechniqueDefinition.requires_skill -->
#### `TechniqueDefinition:requires_skill(skill_id, level)` {#techniquedefinition-requires_skill}

配置当前构建器的「需要技能」属性，并返回自身以便链式调用。

- **参数**
    - `skill_id`（`string`，**必填**）：文本或 ID：「技能 ID」。
    - `level`（`integer`，**必填**）：数值配置：「等级」。
- **返回值**
    - `TechniqueDefinition`：字段。

<!-- ccb-lua-function:TechniqueDefinition.style -->
#### `TechniqueDefinition:style(style_id)` {#techniquedefinition-style}

配置当前构建器的「style」属性，并返回自身以便链式调用。

- **参数**
    - `style_id`（`string`，**必填**）：文本或 ID：「style ID」。
- **返回值**
    - `TechniqueDefinition`：字段。

<!-- ccb-lua-function:TechniqueDefinition.weapon_category -->
#### `TechniqueDefinition:weapon_category(category_id)` {#techniquedefinition-weapon_category}

配置当前构建器的「武器分类」属性，并返回自身以便链式调用。

- **参数**
    - `category_id`（`string`，**必填**）：文本或 ID：「分类 ID」。
- **返回值**
    - `TechniqueDefinition`：字段。

### TechniqueDefinitionOptions

<!-- ccb-lua-class:TechniqueDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4269</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4269)

配置「招式定义」时传入的选项表。

**字段 (44):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name</code> | <code>string&#124;LocalizedText</code> | 显示名称（或稳定名称）。 |
| <code>description?</code> | <code>string&#124;LocalizedText</code> | 可读说明文字。 |
| <code>avatar_message?</code> | <code>string&#124;LocalizedText</code> | 可翻译文本（可选）：设置或读取「主角消息」。 |
| <code>npc_message?</code> | <code>string&#124;LocalizedText</code> | 可翻译文本（可选）：设置或读取「NPC 消息」。 |
| <code>crit_tec?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「crit tec」。 |
| <code>crit_ok?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「crit 成功标志」。 |
| <code>wall_adjacent?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「wall adjacent」。 |
| <code>reach_tec?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「reach tec」。 |
| <code>reach_ok?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「reach 成功标志」。 |
| <code>needs_ammo?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「生理需求弹药」。 |
| <code>defensive?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「defensive」。 |
| <code>disarms?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「disarms」。 |
| <code>take_weapon?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「take 武器」。 |
| <code>side_switch?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「side switch」。 |
| <code>dummy?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「dummy」。 |
| <code>dodge_counter?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「闪避 counter」。 |
| <code>block_counter?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「格挡 counter」。 |
| <code>miss_recovery?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「miss recovery」。 |
| <code>grab_break?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「grab break」。 |
| <code>weighting?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「weighting」。 |
| <code>repeat_min?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「repeat 最小」。 |
| <code>repeat_max?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「repeat 最大」。 |
| <code>down_dur?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「down dur」。 |
| <code>stun_dur?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「stun dur」。 |
| <code>knockback_dist?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「knockback dist」。 |
| <code>knockback_spread?</code> | <code>number</code> | 数值配置（可选）：设置或读取「knockback spread」。 |
| <code>knockback_follow?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「knockback follow」。 |
| <code>aoe?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「aoe」。 |
| <code>unarmed_allowed?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「unarmed 允许」。 |
| <code>melee_allowed?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「近战允许」。 |
| <code>strictly_unarmed?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「strictly unarmed」。 |
| <code>manual_activation?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「manual 激活」。 |
| <code>active_when?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「启用条件」。 |
| <code>cooldown_seconds?</code> | <code>number</code> | 数值配置（可选）：设置或读取「冷却 seconds」。 |
| <code>cooldown_duration?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「冷却时长」。 |
| <code>charge_damage?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「充能伤害」。 |
| <code>cooldown_turns?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「冷却回合数」。 |
| <code>grapple_action?</code> | <code>&#x27;hold&#x27;&#124;&#x27;drag&#x27;&#124;&#x27;throw&#x27;</code> | 选项取值（可选）：设置或读取「擒抱动作」。 |
| <code>grapple_power?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「擒抱威力」。 |
| <code>grapple_stamina?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「擒抱耐力」。 |
| <code>grapple_cooldown_turns?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「擒抱冷却回合数」。 |
| <code>grapple_plan?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「擒抱规划」。 |
| <code>position_plan?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「坐标规划」。 |

### TerrainDefinition

<!-- ccb-lua-class:TerrainDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4688</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4688)

「地形」的链式构建器对象。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (2):**

<!-- ccb-lua-function:TerrainDefinition.flag -->
#### `TerrainDefinition:flag(flag_id)` {#terraindefinition-flag}

配置当前构建器的「标记」属性，并返回自身以便链式调用。

- **参数**
    - `flag_id`（`string`，**必填**）：文本或 ID：「标记 ID」。
- **返回值**
    - `TerrainDefinition`：字段。

<!-- ccb-lua-function:TerrainDefinition.on_examine -->
#### `TerrainDefinition:on_examine(handler_id)` {#terraindefinition-on_examine}

配置当前构建器的「在查看」属性，并返回自身以便链式调用。

- **参数**
    - `handler_id`（`string`，**必填**）：文本或 ID：「回调 ID」。
- **返回值**
    - `TerrainDefinition`：字段。

### TerrainDefinitionOptions

<!-- ccb-lua-class:TerrainDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4660</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4660)

配置「地形定义」时传入的选项表。

**字段 (26):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>copy_from?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「复制起始」。 |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | 显示名称（或稳定名称）。 |
| <code>description?</code> | <code>string&#124;LocalizedText</code> | 可读说明文字。 |
| <code>color?</code> | <code>string</code> | 显示颜色名。 |
| <code>color_grading_mask?</code> | <code>CcbMapColorGradingMask</code> | 字段（可选）：设置或读取「颜色分级遮罩」。 |
| <code>symbol?</code> | <code>string</code> | 在地图或列表中显示的单个字符符号（物品未填时默认 `?`）。 |
| <code>looks_like?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「looks like」。 |
| <code>move_cost?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「移动消耗」。 |
| <code>coverage?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「覆盖率」。 |
| <code>light_emitted?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「光照 emitted」。 |
| <code>light_color?</code> | <code>integer[]</code> | 列表数组（可选）：设置或读取「光照颜色」。 |
| <code>comfort?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「comfort」。 |
| <code>max_volume_ml?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「最大体积毫升」。 |
| <code>heat_radiation?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「heat 辐射」。 |
| <code>transparent?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「透明」。 |
| <code>connect_groups?</code> | <code>string[]</code> | 列表数组（可选）：设置或读取「连接分组」。 |
| <code>connects_to?</code> | <code>string[]</code> | 列表数组（可选）：设置或读取「connects 到」。 |
| <code>bash?</code> | <code>TerrainBashOptions</code> | 字段（可选）：设置或读取「钝击」。 |
| <code>shoot?</code> | <code>TerrainShootOptions</code> | 字段（可选）：设置或读取「射击」。 |
| <code>open?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「打开」。 |
| <code>close?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「关闭」。 |
| <code>transforms_into?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「transforms into」。 |
| <code>roof?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「roof」。 |
| <code>lockpick_result?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「lockpick 结果」。 |
| <code>trap?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「陷阱」。 |

### TerrainTransformDefinition

<!-- ccb-lua-class:TerrainTransformDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7091</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7091)

「地形变形」的链式构建器对象。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>field</code> | <code>fun(self:TerrainTransformDefinition, rule:TerrainTransformRuleOptions):TerrainTransformDefinition</code> | 回调函数：设置或读取「场」。 |
| <code>furniture</code> | <code>fun(self:TerrainTransformDefinition, rule:TerrainTransformRuleOptions):TerrainTransformDefinition</code> | 回调函数：设置或读取「家具」。 |
| <code>id</code> | <code>any</code> | 唯一标识 ID。 |
| <code>terrain</code> | <code>fun(self:TerrainTransformDefinition, rule:TerrainTransformRuleOptions):TerrainTransformDefinition</code> | 回调函数：设置或读取「地形」。 |
| <code>trap</code> | <code>fun(self:TerrainTransformDefinition, rule:TerrainTransformRuleOptions):TerrainTransformDefinition</code> | 回调函数：设置或读取「陷阱」。 |

### ToolDefinitionOptions

<!-- ccb-lua-class:ToolDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:1807</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L1807)

配置「工具定义」时传入的选项表。

**字段 (9):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>ammo_types?</code> | <code>string[]</code> | 列表数组（可选）：设置或读取「弹药类型」。 |
| <code>charges_per_use?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「充能次数 per 使用」。 |
| <code>max_charges?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「最大充能次数」。 |
| <code>initial_charges?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「初始充能次数」。 |
| <code>charge_factor?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「充能系数」。 |
| <code>turns_per_charge?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「回合数 per 充能」。 |
| <code>power_milliwatts?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「威力 milliwatts」。 |
| <code>crafting_subtype?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「制作 subtype」。 |
| <code>revert_message?</code> | <code>string&#124;LocalizedText</code> | 可翻译文本（可选）：设置或读取「revert 消息」。 |

### ToolQualityDefinition

<!-- ccb-lua-class:ToolQualityDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6127</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6127)

「工具工具品质」的链式构建器对象。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (1):**

<!-- ccb-lua-function:ToolQualityDefinition.usage -->
#### `ToolQualityDefinition:usage(level, text)` {#toolqualitydefinition-usage}

配置当前构建器的「usage」属性，并返回自身以便链式调用。

- **参数**
    - `level`（`integer`，**必填**）：数值配置：「等级」。
    - `text`（`string`，**必填**）：文本或 ID：「文本」。
- **返回值**
    - `ToolQualityDefinition`：字段。

### ToolQualityDefinitionOptions

<!-- ccb-lua-class:ToolQualityDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6123</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6123)

配置「工具工具品质定义」时传入的选项表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | 显示名称（或稳定名称）。 |

### TraitGroupDefinition

<!-- ccb-lua-class:TraitGroupDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4917</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4917)

「特性分组」的链式构建器对象。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (2):**

<!-- ccb-lua-function:TraitGroupDefinition.group -->
#### `TraitGroupDefinition:group(group_id, weight)` {#traitgroupdefinition-group}

配置当前构建器的「分组」属性，并返回自身以便链式调用。

- **参数**
    - `group_id`（`string`，**必填**）：文本或 ID：「分组 ID」。
    - `weight`（`integer`，**必填**）：数值配置：「重量」。
- **返回值**
    - `TraitGroupDefinition`：字段。

<!-- ccb-lua-function:TraitGroupDefinition.trait -->
#### `TraitGroupDefinition:trait(trait_id, weight, variant)` {#traitgroupdefinition-trait}

配置当前构建器的「特性」属性，并返回自身以便链式调用。

- **参数**
    - `trait_id`（`string`，**必填**）：文本或 ID：「特性 ID」。
    - `weight`（`integer`，**必填**）：数值配置：「重量」。
    - `variant`（`string`，可选）：文本或 ID：「variant」。
- **返回值**
    - `TraitGroupDefinition`：字段。

### TraitGroupDefinitionOptions

<!-- ccb-lua-class:TraitGroupDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4914</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4914)

配置「特性分组定义」时传入的选项表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

### TrapDefinition

<!-- ccb-lua-class:TrapDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4532</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4532)

「陷阱」的链式构建器对象。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (3):**

<!-- ccb-lua-function:TrapDefinition.drop -->
#### `TrapDefinition:drop(item_id, quantity, charges)` {#trapdefinition-drop}

配置当前构建器的「丢弃」属性，并返回自身以便链式调用。

- **参数**
    - `item_id`（`string`，**必填**）：文本或 ID：「物品 ID」。
    - `quantity`（`integer`，可选）：数值配置：「数量」。
    - `charges`（`integer`，可选）：数值配置：「充能次数」。
- **返回值**
    - `TrapDefinition`：字段。

<!-- ccb-lua-function:TrapDefinition.flag -->
#### `TrapDefinition:flag(flag_id)` {#trapdefinition-flag}

配置当前构建器的「标记」属性，并返回自身以便链式调用。

- **参数**
    - `flag_id`（`string`，**必填**）：文本或 ID：「标记 ID」。
- **返回值**
    - `TrapDefinition`：字段。

<!-- ccb-lua-function:TrapDefinition.on_trigger -->
#### `TrapDefinition:on_trigger(handler_id)` {#trapdefinition-on_trigger}

配置当前构建器的「在触发」属性，并返回自身以便链式调用。

- **参数**
    - `handler_id`（`string`，**必填**）：文本或 ID：「回调 ID」。
- **返回值**
    - `TrapDefinition`：字段。

### TrapDefinitionOptions

<!-- ccb-lua-class:TrapDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4509</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4509)

配置「陷阱定义」时传入的选项表。

**字段 (21):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name</code> | <code>string&#124;LocalizedText</code> | 显示名称（或稳定名称）。 |
| <code>color</code> | <code>string</code> | 显示颜色名。 |
| <code>symbol</code> | <code>string</code> | 在地图或列表中显示的单个字符符号（物品未填时默认 `?`）。 |
| <code>visibility?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「visibility」。 |
| <code>avoidance?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「avoidance」。 |
| <code>difficulty?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「难度」。 |
| <code>action</code> | <code>string</code> | 文本或 ID：设置或读取「动作」。 |
| <code>spell?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「法术」。 |
| <code>memorial_male?</code> | <code>string&#124;LocalizedText</code> | 可翻译文本（可选）：设置或读取「纪念记录 male」。 |
| <code>memorial_female?</code> | <code>string&#124;LocalizedText</code> | 可翻译文本（可选）：设置或读取「纪念记录 female」。 |
| <code>trigger_message_u?</code> | <code>string&#124;LocalizedText</code> | 可翻译文本（可选）：设置或读取「触发消息 u」。 |
| <code>trigger_message_npc?</code> | <code>string&#124;LocalizedText</code> | 可翻译文本（可选）：设置或读取「触发消息 NPC」。 |
| <code>trap_radius?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「陷阱半径」。 |
| <code>benign?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「benign」。 |
| <code>always_invisible?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「always invisible」。 |
| <code>funnel_radius?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「funnel 半径」。 |
| <code>comfort?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「comfort」。 |
| <code>trigger_weight_grams?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「触发重量 grams」。 |
| <code>sound_threshold_min?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「音效阈值最小」。 |
| <code>sound_threshold_max?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「音效阈值最大」。 |

### VehicleColorPaletteDefinition

<!-- ccb-lua-class:VehicleColorPaletteDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2283</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2283)

用于描述「颜色调色板定义」的载具相关类型。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (1):**

<!-- ccb-lua-function:VehicleColorPaletteDefinition.group -->
#### `VehicleColorPaletteDefinition:group(fuzzy_ids, colors)` {#vehiclecolorpalettedefinition-group}

配置当前构建器的「分组」属性，并返回自身以便链式调用。

- **参数**
    - `fuzzy_ids`（`string[]`，**必填**）：列表数组：「fuzzy ID 列表」。
    - `colors`（`table[]`，**必填**）：列表数组：「colors」。
- **返回值**
    - `VehicleColorPaletteDefinition`：字段。

### VehicleColorPaletteDefinitionOptions

<!-- ccb-lua-class:VehicleColorPaletteDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2280</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2280)

用于描述「颜色调色板定义选项」的载具相关类型。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

### VehicleDefinition

<!-- ccb-lua-class:VehicleDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6868</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6868)

用于描述「定义」的载具相关类型。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

### VehicleDefinitionOptions

<!-- ccb-lua-class:VehicleDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6847</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6847)

用于描述「定义选项」的载具相关类型。

**字段 (15):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>copy_from?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「复制起始」。 |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | 显示名称（或稳定名称）。 |
| <code>grid_scale?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「网格比例尺」。 |
| <code>curb_mass_grams?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「curb 重量 grams」。 |
| <code>color_palette?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「颜色调色板」。 |
| <code>drive_layout?</code> | <code>&quot;FWD&quot;&#124;&quot;RWD&quot;&#124;&quot;AWD&quot;&#124;&quot;&quot;</code> | 选项取值（可选）：设置或读取「drive 布局」。 |
| <code>engine_orientation?</code> | <code>&quot;longitudinal&quot;&#124;&quot;transverse&quot;&#124;&quot;&quot;</code> | 选项取值（可选）：设置或读取「engine orientation」。 |
| <code>gear_selector?</code> | <code>&quot;floor&quot;&#124;&quot;column&quot;&#124;&quot;&quot;</code> | 选项取值（可选）：设置或读取「gear 选择器」。 |
| <code>front_tire?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「front tire」。 |
| <code>rear_tire?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「rear tire」。 |
| <code>parts</code> | <code>VehiclePartPlacementOptions[]</code> | 列表数组：设置或读取「部件」。 |
| <code>items?</code> | <code>VehicleItemPlacementOptions[]</code> | 当前页返回的结果数组。 |
| <code>zones?</code> | <code>VehicleZonePlacementOptions[]</code> | 列表数组（可选）：设置或读取「区域」。 |
| <code>patch?</code> | <code>VehicleDefinitionPatch</code> | 字段（可选）：设置或读取「补丁」。 |

### VehicleGroupDefinition

<!-- ccb-lua-class:VehicleGroupDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3616</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3616)

用于描述「分组定义」的载具相关类型。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (1):**

<!-- ccb-lua-function:VehicleGroupDefinition.vehicle -->
#### `VehicleGroupDefinition:vehicle(vehicle_id, weight)` {#vehiclegroupdefinition-vehicle}

配置当前构建器的「载具」属性，并返回自身以便链式调用。

- **参数**
    - `vehicle_id`（`string`，**必填**）：文本或 ID：「载具 ID」。
    - `weight`（`integer`，**必填**）：数值配置：「重量」。
- **返回值**
    - `VehicleGroupDefinition`：字段。

### VehicleGroupDefinitionOptions

<!-- ccb-lua-class:VehicleGroupDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3613</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3613)

用于描述「分组定义选项」的载具相关类型。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

### VehiclePartCategoryDefinition

<!-- ccb-lua-class:VehiclePartCategoryDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3456</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3456)

用于描述「部件分类定义」的载具相关类型。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

### VehiclePartCategoryDefinitionOptions

<!-- ccb-lua-class:VehiclePartCategoryDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3450</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3450)

用于描述「部件分类定义选项」的载具相关类型。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | 显示名称（或稳定名称）。 |
| <code>short_name?</code> | <code>string&#124;LocalizedText</code> | 可翻译文本（可选）：设置或读取「short 名称」。 |
| <code>priority?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「优先级」。 |

### VehiclePartDefinition

<!-- ccb-lua-class:VehiclePartDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6815</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6815)

用于描述「部件定义」的载具相关类型。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

### VehiclePartDefinitionOptions

<!-- ccb-lua-class:VehiclePartDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6760</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6760)

用于描述「部件定义选项」的载具相关类型。

**字段 (53):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>copy_from?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「复制起始」。 |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | 显示名称（或稳定名称）。 |
| <code>description?</code> | <code>string&#124;LocalizedText</code> | 可读说明文字。 |
| <code>item?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「物品」。 |
| <code>location?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「位置」。 |
| <code>looks_like?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「looks like」。 |
| <code>color?</code> | <code>string</code> | 显示颜色名。 |
| <code>broken_color?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「broken 颜色」。 |
| <code>fuel_type?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「燃料类型」。 |
| <code>wheel?</code> | <code>VehiclePartWheelOptions</code> | 字段（可选）：设置或读取「wheel」。 |
| <code>durability?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「durability」。 |
| <code>hardness?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「hardness」。 |
| <code>sub_size?</code> | <code>[integer, integer]</code> | 字段（可选）：设置或读取「子大小」。 |
| <code>size_ml?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「大小毫升」。 |
| <code>damage_modifier?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「伤害修正值」。 |
| <code>power_watts?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「威力 watts」。 |
| <code>epower_watts?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「epower watts」。 |
| <code>energy_consumption_watts?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「能量 consumption watts」。 |
| <code>typical_fuel_economy?</code> | <code>VehiclePartFuelEconomyOptions</code> | 字段（可选）：设置或读取「typical 燃料 economy」。 |
| <code>typical_acceleration?</code> | <code>VehiclePartAccelerationReference</code> | 字段（可选）：设置或读取「typical acceleration」。 |
| <code>transmission?</code> | <code>VehiclePartTransmissionOptions</code> | 字段（可选）：设置或读取「transmission」。 |
| <code>shell?</code> | <code>VehiclePartShellOptions</code> | 字段（可选）：设置或读取「shell」。 |
| <code>displacement_ml?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「displacement 毫升」。 |
| <code>rated_rpm?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「rated rpm」。 |
| <code>idle_rpm?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「idle rpm」。 |
| <code>redline_rpm?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「redline rpm」。 |
| <code>continuous_rpm?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「continuous rpm」。 |
| <code>peak_torque_nm?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「peak torque nm」。 |
| <code>peak_torque_rpm?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「peak torque rpm」。 |
| <code>altitude_compensation_m?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「高度 compensation m」。 |
| <code>fuel_model_turbine?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「燃料 model turbine」。 |
| <code>max_flight_altitude_m?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「最大 flight 高度 m」。 |
| <code>balloon_height?</code> | <code>number</code> | 数值配置（可选）：设置或读取「balloon 高度」。 |
| <code>backfire_threshold?</code> | <code>number</code> | 数值配置（可选）：设置或读取「backfire 阈值」。 |
| <code>backfire_frequency?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「backfire 频率」。 |
| <code>damaged_power_factor?</code> | <code>number</code> | 数值配置（可选）：设置或读取「damaged 威力系数」。 |
| <code>noise_factor?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「noise 系数」。 |
| <code>m2c?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「m2c」。 |
| <code>categories?</code> | <code>string[]</code> | 列表数组（可选）：设置或读取「分类」。 |
| <code>flags?</code> | <code>string[]</code> | 列表数组（可选）：设置或读取「标记」。 |
| <code>variants?</code> | <code>VehiclePartVariantOptions[]</code> | 列表数组（可选）：设置或读取「variants」。 |
| <code>fuel_options?</code> | <code>string[]</code> | 列表数组（可选）：设置或读取「燃料选项」。 |
| <code>engine_exclusions?</code> | <code>string[]</code> | 列表数组（可选）：设置或读取「engine exclusions」。 |
| <code>variant_bases?</code> | <code>VehiclePartVariantOptions[]</code> | 列表数组（可选）：设置或读取「variant bases」。 |
| <code>on_activate?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「在激活」。 |
| <code>damage_reduction?</code> | <code>table&lt;string, number&gt;</code> | 映射配置表（可选）：设置或读取「伤害 reduction」。 |
| <code>breaks_into?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「breaks into」。 |
| <code>install?</code> | <code>VehiclePartRequirementOptions</code> | 字段（可选）：设置或读取「安装」。 |
| <code>removal?</code> | <code>VehiclePartRequirementOptions</code> | 字段（可选）：设置或读取「removal」。 |
| <code>repair?</code> | <code>VehiclePartRequirementOptions</code> | 字段（可选）：设置或读取「repair」。 |
| <code>control?</code> | <code>VehiclePartControlOptions</code> | 字段（可选）：设置或读取「控制」。 |
| <code>patch?</code> | <code>VehiclePartCollectionPatch</code> | 字段（可选）：设置或读取「补丁」。 |

### VehiclePartLocationDefinition

<!-- ccb-lua-class:VehiclePartLocationDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3419</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3419)

用于描述「部件位置定义」的载具相关类型。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

### VehiclePartLocationDefinitionOptions

<!-- ccb-lua-class:VehiclePartLocationDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3412</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3412)

用于描述「部件位置定义选项」的载具相关类型。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name?</code> | <code>string</code> | 显示名称（或稳定名称）。 |
| <code>description?</code> | <code>string</code> | 可读说明文字。 |
| <code>z_order?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「z 顺序」。 |
| <code>list_order?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「列表顺序」。 |

### VehiclePlacementDefinition

<!-- ccb-lua-class:VehiclePlacementDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7098</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7098)

用于描述「placement 定义」的载具相关类型。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>any</code> | 唯一标识 ID。 |
| <code>location</code> | <code>any</code> | 字段：设置或读取「位置」。 |

### VehicleSpawnDefinition

<!-- ccb-lua-class:VehicleSpawnDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7102</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7102)

用于描述「生成定义」的载具相关类型。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>builtin</code> | <code>any</code> | 字段：设置或读取「builtin」。 |
| <code>id</code> | <code>any</code> | 唯一标识 ID。 |
| <code>vehicle</code> | <code>any</code> | 字段：设置或读取「载具」。 |

### VitaminDefinition

<!-- ccb-lua-class:VitaminDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6209</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6209)

「维生素」的链式构建器对象。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (5):**

<!-- ccb-lua-function:VitaminDefinition.decays_into -->
#### `VitaminDefinition:decays_into(vitamin_id, rate)` {#vitamindefinition-decays_into}

配置当前构建器的「decays into」属性，并返回自身以便链式调用。

- **参数**
    - `vitamin_id`（`string`，**必填**）：文本或 ID：「维生素 ID」。
    - `rate`（`integer`，**必填**）：数值配置：「rate」。
- **返回值**
    - `VitaminDefinition`：字段。

<!-- ccb-lua-function:VitaminDefinition.deficiency_range -->
#### `VitaminDefinition:deficiency_range(start, finish)` {#vitamindefinition-deficiency_range}

配置当前构建器的「deficiency 范围」属性，并返回自身以便链式调用。

- **参数**
    - `start`（`integer`，**必填**）：数值配置：「开始」。
    - `finish`（`integer`，**必填**）：数值配置：「完成」。
- **返回值**
    - `VitaminDefinition`：字段。

<!-- ccb-lua-function:VitaminDefinition.excess_range -->
#### `VitaminDefinition:excess_range(start, finish)` {#vitamindefinition-excess_range}

配置当前构建器的「excess 范围」属性，并返回自身以便链式调用。

- **参数**
    - `start`（`integer`，**必填**）：数值配置：「开始」。
    - `finish`（`integer`，**必填**）：数值配置：「完成」。
- **返回值**
    - `VitaminDefinition`：字段。

<!-- ccb-lua-function:VitaminDefinition.flag -->
#### `VitaminDefinition:flag(flag)` {#vitamindefinition-flag}

配置当前构建器的「标记」属性，并返回自身以便链式调用。

- **参数**
    - `flag`（`string`，**必填**）：文本或 ID：「标记」。
- **返回值**
    - `VitaminDefinition`：字段。

<!-- ccb-lua-function:VitaminDefinition.weight_micrograms -->
#### `VitaminDefinition:weight_micrograms(micrograms)` {#vitamindefinition-weight_micrograms}

配置当前构建器的「重量 micrograms」属性，并返回自身以便链式调用。

- **参数**
    - `micrograms`（`integer`，**必填**）：数值配置：「micrograms」。
- **返回值**
    - `VitaminDefinition`：字段。

### VitaminDefinitionOptions

<!-- ccb-lua-class:VitaminDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6199</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6199)

配置「维生素定义」时传入的选项表。

**字段 (8):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | 显示名称（或稳定名称）。 |
| <code>kind?</code> | <code>&#x27;vitamin&#x27;&#124;&#x27;toxin&#x27;&#124;&#x27;drug&#x27;&#124;&#x27;counter&#x27;</code> | 选项取值（可选）：设置或读取「类型」。 |
| <code>deficiency?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「deficiency」。 |
| <code>excess?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「excess」。 |
| <code>minimum?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「最小」。 |
| <code>maximum?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「最大」。 |
| <code>rate_turns?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「rate 回合数」。 |

### WeakpointDefinitionOptions

<!-- ccb-lua-class:WeakpointDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2678</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2678)

配置「weakpoint 定义」时传入的选项表。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | 显示名称（或稳定名称）。 |
| <code>coverage?</code> | <code>number</code> | 数值配置（可选）：设置或读取「覆盖率」。 |
| <code>good?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「good」。 |
| <code>head?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「head」。 |

### WeakpointSetDefinition

<!-- ccb-lua-class:WeakpointSetDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2700</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2700)

「weakpoint 设置」的链式构建器对象。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (6):**

<!-- ccb-lua-function:WeakpointSetDefinition.armor_multiplier -->
#### `WeakpointSetDefinition:armor_multiplier(weakpoint_id, damage_type, value)` {#weakpointsetdefinition-armor_multiplier}

配置当前构建器的「护甲倍率」属性，并返回自身以便链式调用。

- **参数**
    - `weakpoint_id`（`string`，**必填**）：文本或 ID：「weakpoint ID」。
    - `damage_type`（`string`，**必填**）：文本或 ID：「伤害类型」。
    - `value`（`number`，**必填**）：数值配置：「值」。
- **返回值**
    - `WeakpointSetDefinition`：字段。

<!-- ccb-lua-function:WeakpointSetDefinition.armor_penalty -->
#### `WeakpointSetDefinition:armor_penalty(weakpoint_id, damage_type, value)` {#weakpointsetdefinition-armor_penalty}

配置当前构建器的「护甲 penalty」属性，并返回自身以便链式调用。

- **参数**
    - `weakpoint_id`（`string`，**必填**）：文本或 ID：「weakpoint ID」。
    - `damage_type`（`string`，**必填**）：文本或 ID：「伤害类型」。
    - `value`（`number`，**必填**）：数值配置：「值」。
- **返回值**
    - `WeakpointSetDefinition`：字段。

<!-- ccb-lua-function:WeakpointSetDefinition.critical_multiplier -->
#### `WeakpointSetDefinition:critical_multiplier(weakpoint_id, damage_type, value)` {#weakpointsetdefinition-critical_multiplier}

配置当前构建器的「critical 倍率」属性，并返回自身以便链式调用。

- **参数**
    - `weakpoint_id`（`string`，**必填**）：文本或 ID：「weakpoint ID」。
    - `damage_type`（`string`，**必填**）：文本或 ID：「伤害类型」。
    - `value`（`number`，**必填**）：数值配置：「值」。
- **返回值**
    - `WeakpointSetDefinition`：字段。

<!-- ccb-lua-function:WeakpointSetDefinition.damage_multiplier -->
#### `WeakpointSetDefinition:damage_multiplier(weakpoint_id, damage_type, value)` {#weakpointsetdefinition-damage_multiplier}

配置当前构建器的「伤害倍率」属性，并返回自身以便链式调用。

- **参数**
    - `weakpoint_id`（`string`，**必填**）：文本或 ID：「weakpoint ID」。
    - `damage_type`（`string`，**必填**）：文本或 ID：「伤害类型」。
    - `value`（`number`，**必填**）：数值配置：「值」。
- **返回值**
    - `WeakpointSetDefinition`：字段。

<!-- ccb-lua-function:WeakpointSetDefinition.effect -->
#### `WeakpointSetDefinition:effect(weakpoint_id, options)` {#weakpointsetdefinition-effect}

配置当前构建器的「状态效果」属性，并返回自身以便链式调用。

- **参数**
    - `weakpoint_id`（`string`，**必填**）：文本或 ID：「weakpoint ID」。
    - `options`（`WeakpointEffectOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `WeakpointSetDefinition`：字段。

<!-- ccb-lua-function:WeakpointSetDefinition.weakpoint -->
#### `WeakpointSetDefinition:weakpoint(options)` {#weakpointsetdefinition-weakpoint}

配置当前构建器的「weakpoint」属性，并返回自身以便链式调用。

- **参数**
    - `options`（`WeakpointDefinitionOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `WeakpointSetDefinition`：字段。

### WeakpointSetDefinitionOptions

<!-- ccb-lua-class:WeakpointSetDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2697</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2697)

配置「weakpoint 设置定义」时传入的选项表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

### WeaponCategoryDefinition

<!-- ccb-lua-class:WeaponCategoryDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6462</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6462)

「武器分类」的链式构建器对象。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (1):**

<!-- ccb-lua-function:WeaponCategoryDefinition.proficiency -->
#### `WeaponCategoryDefinition:proficiency(proficiency_id)` {#weaponcategorydefinition-proficiency}

配置当前构建器的「专长」属性，并返回自身以便链式调用。

- **参数**
    - `proficiency_id`（`string`，**必填**）：文本或 ID：「专长 ID」。
- **返回值**
    - `WeaponCategoryDefinition`：字段。

### WeaponCategoryDefinitionOptions

<!-- ccb-lua-class:WeaponCategoryDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6458</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6458)

配置「武器分类定义」时传入的选项表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | 显示名称（或稳定名称）。 |

### WeatherGeneratorDefinition

<!-- ccb-lua-class:WeatherGeneratorDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4868</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4868)

用于描述「生成器定义」的天气相关类型。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (4):**

<!-- ccb-lua-function:WeatherGeneratorDefinition.blacklisted_weather -->
#### `WeatherGeneratorDefinition:blacklisted_weather(weather_id)` {#weathergeneratordefinition-blacklisted_weather}

配置当前构建器的「blacklisted 天气」属性，并返回自身以便链式调用。

- **参数**
    - `weather_id`（`string`，**必填**）：文本或 ID：「天气 ID」。
- **返回值**
    - `WeatherGeneratorDefinition`：字段。

<!-- ccb-lua-function:WeatherGeneratorDefinition.clear_blacklist -->
#### `WeatherGeneratorDefinition:clear_blacklist()` {#weathergeneratordefinition-clear_blacklist}

配置当前构建器的「清除黑名单」属性，并返回自身以便链式调用。

- **参数**
    - 无需传参
- **返回值**
    - `WeatherGeneratorDefinition`：字段。

<!-- ccb-lua-function:WeatherGeneratorDefinition.clear_whitelist -->
#### `WeatherGeneratorDefinition:clear_whitelist()` {#weathergeneratordefinition-clear_whitelist}

配置当前构建器的「清除白名单」属性，并返回自身以便链式调用。

- **参数**
    - 无需传参
- **返回值**
    - `WeatherGeneratorDefinition`：字段。

<!-- ccb-lua-function:WeatherGeneratorDefinition.whitelisted_weather -->
#### `WeatherGeneratorDefinition:whitelisted_weather(weather_id)` {#weathergeneratordefinition-whitelisted_weather}

配置当前构建器的「whitelisted 天气」属性，并返回自身以便链式调用。

- **参数**
    - `weather_id`（`string`，**必填**）：文本或 ID：「天气 ID」。
- **返回值**
    - `WeatherGeneratorDefinition`：字段。

### WeatherGeneratorDefinitionOptions

<!-- ccb-lua-class:WeatherGeneratorDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4849</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4849)

用于描述「生成器定义选项」的天气相关类型。

**字段 (17):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>inherits?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「inherits」。 |
| <code>climate_station?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「气候 station」。 |
| <code>base_temperature?</code> | <code>number</code> | 数值配置（可选）：设置或读取「基础温度」。 |
| <code>base_humidity?</code> | <code>number</code> | 数值配置（可选）：设置或读取「基础湿度」。 |
| <code>base_pressure?</code> | <code>number</code> | 数值配置（可选）：设置或读取「基础 pressure」。 |
| <code>base_wind?</code> | <code>number</code> | 数值配置（可选）：设置或读取「基础风力」。 |
| <code>base_wind_distrib_peaks?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「基础风力 distrib peaks」。 |
| <code>base_wind_season_variation?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「基础风力季节 variation」。 |
| <code>summer_temp_manual_mod?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「summer 温度 manual Mod」。 |
| <code>spring_temp_manual_mod?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「spring 温度 manual Mod」。 |
| <code>autumn_temp_manual_mod?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「autumn 温度 manual Mod」。 |
| <code>winter_temp_manual_mod?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「winter 温度 manual Mod」。 |
| <code>spring_humidity_manual_mod?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「spring 湿度 manual Mod」。 |
| <code>summer_humidity_manual_mod?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「summer 湿度 manual Mod」。 |
| <code>autumn_humidity_manual_mod?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「autumn 湿度 manual Mod」。 |
| <code>winter_humidity_manual_mod?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「winter 湿度 manual Mod」。 |

### WeatherTypeDefinition

<!-- ccb-lua-class:WeatherTypeDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4003</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4003)

用于描述「类型定义」的天气相关类型。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

**函数与方法 (7):**

<!-- ccb-lua-function:WeatherTypeDefinition.animation -->
#### `WeatherTypeDefinition:animation(options)` {#weathertypedefinition-animation}

配置当前构建器的「animation」属性，并返回自身以便链式调用。

- **参数**
    - `options`（`WeatherAnimationOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `WeatherTypeDefinition`：字段。

<!-- ccb-lua-function:WeatherTypeDefinition.condition -->
#### `WeatherTypeDefinition:condition(handler_id)` {#weathertypedefinition-condition}

配置当前构建器的「条件」属性，并返回自身以便链式调用。

- **参数**
    - `handler_id`（`string`，**必填**）：文本或 ID：「回调 ID」。
- **返回值**
    - `WeatherTypeDefinition`：字段。

<!-- ccb-lua-function:WeatherTypeDefinition.debug_actions -->
#### `WeatherTypeDefinition:debug_actions(options)` {#weathertypedefinition-debug_actions}

配置当前构建器的「调试动作」属性，并返回自身以便链式调用。

- **参数**
    - `options`（`WeatherDebugActionsOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `WeatherTypeDefinition`：字段。

<!-- ccb-lua-function:WeatherTypeDefinition.duration -->
#### `WeatherTypeDefinition:duration(minimum_turns, maximum_turns)` {#weathertypedefinition-duration}

配置当前构建器的「时长」属性，并返回自身以便链式调用。

- **参数**
    - `minimum_turns`（`integer`，**必填**）：数值配置：「最小回合数」。
    - `maximum_turns`（`integer`，**必填**）：数值配置：「最大回合数」。
- **返回值**
    - `WeatherTypeDefinition`：字段。

<!-- ccb-lua-function:WeatherTypeDefinition.passive_effect -->
#### `WeatherTypeDefinition:passive_effect(options)` {#weathertypedefinition-passive_effect}

配置当前构建器的「passive 状态效果」属性，并返回自身以便链式调用。

- **参数**
    - `options`（`WeatherPassiveEffectOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `WeatherTypeDefinition`：字段。

<!-- ccb-lua-function:WeatherTypeDefinition.requires -->
#### `WeatherTypeDefinition:requires(weather_id)` {#weathertypedefinition-requires}

配置当前构建器的「需要」属性，并返回自身以便链式调用。

- **参数**
    - `weather_id`（`string`，**必填**）：文本或 ID：「天气 ID」。
- **返回值**
    - `WeatherTypeDefinition`：字段。

<!-- ccb-lua-function:WeatherTypeDefinition.tint -->
#### `WeatherTypeDefinition:tint(options)` {#weathertypedefinition-tint}

配置当前构建器的「tint」属性，并返回自身以便链式调用。

- **参数**
    - `options`（`WeatherTintOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `WeatherTypeDefinition`：字段。

### WeatherTypeDefinitionOptions

<!-- ccb-lua-class:WeatherTypeDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3927</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3927)

用于描述「类型定义选项」的天气相关类型。

**字段 (19):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name</code> | <code>string&#124;LocalizedText</code> | 显示名称（或稳定名称）。 |
| <code>color?</code> | <code>string</code> | 显示颜色名。 |
| <code>map_color?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「地图颜色」。 |
| <code>symbol?</code> | <code>string</code> | 在地图或列表中显示的单个字符符号（物品未填时默认 `?`）。 |
| <code>sun_symbol?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「sun 符号」。 |
| <code>ranged_penalty?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「ranged penalty」。 |
| <code>sight_penalty?</code> | <code>number</code> | 数值配置（可选）：设置或读取「视线 penalty」。 |
| <code>light_modifier?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「光照修正值」。 |
| <code>temperature_delta_kelvin?</code> | <code>number</code> | 数值配置（可选）：设置或读取「温度变化量 kelvin」。 |
| <code>light_multiplier?</code> | <code>number</code> | 数值配置（可选）：设置或读取「光照倍率」。 |
| <code>sun_multiplier?</code> | <code>number</code> | 数值配置（可选）：设置或读取「sun 倍率」。 |
| <code>sound_attenuation?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「音效 attenuation」。 |
| <code>dangerous?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「dangerous」。 |
| <code>precipitation?</code> | <code>&#x27;none&#x27;&#124;&#x27;very_light&#x27;&#124;&#x27;light&#x27;&#124;&#x27;heavy&#x27;</code> | 选项取值（可选）：设置或读取「precipitation」。 |
| <code>rains?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「rains」。 |
| <code>tiles_animation?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「方格 animation」。 |
| <code>sound_category?</code> | <code>&#x27;silent&#x27;&#124;&#x27;drizzle&#x27;&#124;&#x27;rainy&#x27;&#124;&#x27;rainstorm&#x27;&#124;&#x27;thunder&#x27;&#124;&#x27;flurries&#x27;&#124;&#x27;snowstorm&#x27;&#124;&#x27;snow&#x27;&#124;&#x27;portal_storm&#x27;&#124;&#x27;clear&#x27;&#124;&#x27;sunny&#x27;&#124;&#x27;cloudy&#x27;</code> | 选项取值（可选）：设置或读取「音效分类」。 |
| <code>priority?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「优先级」。 |

### WidgetClauseDefinitionOptions

<!-- ccb-lua-class:WidgetClauseDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7107</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7107)

配置「界面组件 clause 定义」时传入的选项表。

**字段 (10):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id?</code> | <code>string</code> | 唯一标识 ID。 |
| <code>text?</code> | <code>string&#124;LocalizedText</code> | 可翻译文本（可选）：设置或读取「文本」。 |
| <code>symbol?</code> | <code>string</code> | 在地图或列表中显示的单个字符符号（物品未填时默认 `?`）。 |
| <code>sym?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「sym」。 |
| <code>color?</code> | <code>string</code> | 显示颜色名。 |
| <code>value?</code> | <code>integer</code> | 操作成功时返回的具体结果数据。 |
| <code>condition?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「条件」。 |
| <code>condition_handler?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「条件回调」。 |
| <code>parse_tags?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「parse tags」。 |
| <code>widgets?</code> | <code>string[]</code> | 列表数组（可选）：设置或读取「widgets」。 |

### WidgetDefinition

<!-- ccb-lua-class:WidgetDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7127</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7127)

「界面组件」的链式构建器对象。

**字段 (9):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>bodypart</code> | <code>any</code> | 字段：设置或读取「身体部位」。 |
| <code>break_at</code> | <code>any</code> | 字段：设置或读取「break at」。 |
| <code>child</code> | <code>any</code> | 字段：设置或读取「child」。 |
| <code>clause</code> | <code>fun(self:WidgetDefinition, options:WidgetClauseDefinitionOptions):WidgetDefinition</code> | 回调函数：设置或读取「clause」。 |
| <code>color</code> | <code>any</code> | 显示颜色名。 |
| <code>custom_value</code> | <code>any</code> | 字段：设置或读取「自定义值」。 |
| <code>default_clause</code> | <code>fun(self:WidgetDefinition, options:WidgetClauseDefinitionOptions):WidgetDefinition</code> | 回调函数：设置或读取「默认 clause」。 |
| <code>flag</code> | <code>any</code> | 字段：设置或读取「标记」。 |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

### WidgetDefinitionOptions

<!-- ccb-lua-class:WidgetDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7119</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7119)

配置「界面组件定义」时传入的选项表。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>label?</code> | <code>string&#124;LocalizedText</code> | 界面上显示的按钮或选项文字。 |
| <code>clauses?</code> | <code>WidgetClauseDefinitionOptions[]</code> | 列表数组（可选）：设置或读取「clauses」。 |
| <code>default_clause?</code> | <code>WidgetClauseDefinitionOptions</code> | 字段（可选）：设置或读取「默认 clause」。 |
| <code>description?</code> | <code>string</code> | 可读说明文字。 |
| <code>[string]</code> | <code>any</code> | 允许附带的其他扩展键值。 |

### WoundDefinition

<!-- ccb-lua-class:WoundDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2908</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2908)

「伤口」的链式构建器对象。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name</code> | <code>fun(self:WoundDefinition, text:string&#124;LocalizedText):WoundDefinition</code> | 显示名称（或稳定名称）。 |
| <code>plural_name</code> | <code>fun(self:WoundDefinition, text:string):WoundDefinition</code> | 回调函数：设置或读取「plural 名称」。 |
| <code>description</code> | <code>fun(self:WoundDefinition, text:string&#124;LocalizedText):WoundDefinition</code> | 可读说明文字。 |

**函数与方法 (5):**

<!-- ccb-lua-function:WoundDefinition.damage_type -->
#### `WoundDefinition:damage_type(id)` {#wounddefinition-damage_type}

配置当前构建器的「伤害类型」属性，并返回自身以便链式调用。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `WoundDefinition`：字段。

<!-- ccb-lua-function:WoundDefinition.forbid_body_part_type -->
#### `WoundDefinition:forbid_body_part_type(kind)` {#wounddefinition-forbid_body_part_type}

配置当前构建器的「forbid 身体部件类型」属性，并返回自身以便链式调用。

- **参数**
    - `kind`（`'head'|'torso'|'sensor'|'mouth'|'arm'|'hand'|'leg'|'foot'|'wing'|'tail'|'other'`，**必填**）：选项取值：「类型」。
- **返回值**
    - `WoundDefinition`：字段。

<!-- ccb-lua-function:WoundDefinition.limb_score -->
#### `WoundDefinition:limb_score(id, penalty)` {#wounddefinition-limb_score}

配置当前构建器的「limb 得分」属性，并返回自身以便链式调用。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
    - `penalty`（`number`，**必填**）：数值配置：「penalty」。
- **返回值**
    - `WoundDefinition`：字段。

<!-- ccb-lua-function:WoundDefinition.progression -->
#### `WoundDefinition:progression(id, chance)` {#wounddefinition-progression}

配置当前构建器的「进度」属性，并返回自身以便链式调用。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
    - `chance`（`integer`，**必填**）：数值配置：「概率」。
- **返回值**
    - `WoundDefinition`：字段。

<!-- ccb-lua-function:WoundDefinition.require_body_part_type -->
#### `WoundDefinition:require_body_part_type(kind)` {#wounddefinition-require_body_part_type}

配置当前构建器的「要求身体部件类型」属性，并返回自身以便链式调用。

- **参数**
    - `kind`（`'head'|'torso'|'sensor'|'mouth'|'arm'|'hand'|'leg'|'foot'|'wing'|'tail'|'other'`，**必填**）：选项取值：「类型」。
- **返回值**
    - `WoundDefinition`：字段。

### WoundDefinitionOptions

<!-- ccb-lua-class:WoundDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2892</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2892)

配置「伤口定义」时传入的选项表。

**字段 (14):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | 显示名称（或稳定名称）。 |
| <code>plural_name?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「plural 名称」。 |
| <code>description</code> | <code>string&#124;LocalizedText</code> | 可读说明文字。 |
| <code>pain_min?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「疼痛最小」。 |
| <code>pain_max?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「疼痛最大」。 |
| <code>healing_min_turns?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「治疗最小回合数」。 |
| <code>healing_max_turns?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「治疗最大回合数」。 |
| <code>damage_min?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「伤害最小」。 |
| <code>damage_max?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「伤害最大」。 |
| <code>weight?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「重量」。 |
| <code>per_part_limit?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「per 部件上限」。 |
| <code>required_body_part_flag?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「必填身体部件标记」。 |
| <code>forbidden_body_part_flag?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「forbidden 身体部件标记」。 |

### WoundFixDefinition

<!-- ccb-lua-class:WoundFixDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3070</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3070)

「伤口 fix」的链式构建器对象。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name</code> | <code>fun(self:WoundFixDefinition, text:string&#124;LocalizedText):WoundFixDefinition</code> | 显示名称（或稳定名称）。 |
| <code>description</code> | <code>fun(self:WoundFixDefinition, text:string&#124;LocalizedText):WoundFixDefinition</code> | 可读说明文字。 |
| <code>success_message</code> | <code>fun(self:WoundFixDefinition, text:string&#124;LocalizedText):WoundFixDefinition</code> | 可翻译文本：设置或读取「成功消息」。 |

**函数与方法 (5):**

<!-- ccb-lua-function:WoundFixDefinition.adds -->
#### `WoundFixDefinition:adds(id)` {#woundfixdefinition-adds}

配置当前构建器的「adds」属性，并返回自身以便链式调用。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `WoundFixDefinition`：字段。

<!-- ccb-lua-function:WoundFixDefinition.proficiency -->
#### `WoundFixDefinition:proficiency(id, multiplier, mandatory)` {#woundfixdefinition-proficiency}

配置当前构建器的「专长」属性，并返回自身以便链式调用。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
    - `multiplier`（`number`，**必填**）：数值配置：「倍率」。
    - `mandatory`（`boolean`，**必填**）：布尔开关：「mandatory」。
- **返回值**
    - `WoundFixDefinition`：字段。

<!-- ccb-lua-function:WoundFixDefinition.removes -->
#### `WoundFixDefinition:removes(id)` {#woundfixdefinition-removes}

配置当前构建器的「removes」属性，并返回自身以便链式调用。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `WoundFixDefinition`：字段。

<!-- ccb-lua-function:WoundFixDefinition.requires -->
#### `WoundFixDefinition:requires(id, count)` {#woundfixdefinition-requires}

配置当前构建器的「需要」属性，并返回自身以便链式调用。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
    - `count`（`integer`，**必填**）：数值配置：「数量」。
- **返回值**
    - `WoundFixDefinition`：字段。

<!-- ccb-lua-function:WoundFixDefinition.skill -->
#### `WoundFixDefinition:skill(id, level)` {#woundfixdefinition-skill}

配置当前构建器的「技能」属性，并返回自身以便链式调用。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
    - `level`（`integer`，**必填**）：数值配置：「等级」。
- **返回值**
    - `WoundFixDefinition`：字段。

### WoundFixDefinitionOptions

<!-- ccb-lua-class:WoundFixDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3062</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3062)

配置「伤口 fix 定义」时传入的选项表。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | 显示名称（或稳定名称）。 |
| <code>description</code> | <code>string&#124;LocalizedText</code> | 可读说明文字。 |
| <code>success_message?</code> | <code>string&#124;LocalizedText</code> | 可翻译文本（可选）：设置或读取「成功消息」。 |
| <code>duration_turns?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「时长回合数」。 |
| <code>health_delta?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「健康变化量」。 |

### ZoneToken

<!-- ccb-lua-class:ZoneToken -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15730</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15730)

与「区域令牌」相关的平台数据结构。

**字段 (12):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>faction</code> | <code>GameId</code> | 强类型游戏 ID：设置或读取「派系」。 |
| <code>type</code> | <code>GameId</code> | 强类型游戏 ID：设置或读取「类型」。 |
| <code>name</code> | <code>string</code> | 显示名称（或稳定名称）。 |
| <code>start</code> | <code>TripointCoord</code> | 三维地图坐标：设置或读取「开始」。 |
| <code>end</code> | <code>TripointCoord</code> | 三维地图坐标：设置或读取「结束」。 |
| <code>relative_start?</code> | <code>TripointCoord</code> | 三维地图坐标（可选）：设置或读取「relative 开始」。 |
| <code>relative_end?</code> | <code>TripointCoord</code> | 三维地图坐标（可选）：设置或读取「relative 结束」。 |
| <code>vehicle</code> | <code>boolean</code> | 布尔开关：设置或读取「载具」。 |
| <code>personal</code> | <code>boolean</code> | 布尔开关：设置或读取「personal」。 |
| <code>kind</code> | <code>&#x27;global&#x27;&#124;&#x27;personal&#x27;&#124;&#x27;vehicle&#x27;</code> | 选项取值：设置或读取「类型」。 |
| <code>is_valid</code> | <code>fun(self: ZoneToken): boolean</code> | 回调函数：设置或读取「是否是否有效」。 |
| <code>status</code> | <code>fun(self: ZoneToken): CcbResult</code> | 回调函数：设置或读取「状态」。 |

### ZoneTypeDefinition

<!-- ccb-lua-class:ZoneTypeDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4065</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4065)

「区域类型」的链式构建器对象。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

### ZoneTypeDefinitionOptions

<!-- ccb-lua-class:ZoneTypeDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4057</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4057)

配置「区域类型定义」时传入的选项表。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name</code> | <code>string&#124;LocalizedText</code> | 显示名称（或稳定名称）。 |
| <code>description?</code> | <code>string&#124;LocalizedText</code> | 可读说明文字。 |
| <code>display_field</code> | <code>string</code> | 文本或 ID：设置或读取「显示场」。 |
| <code>can_be_personal?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「是否能 be personal」。 |
| <code>hidden?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「hidden」。 |
