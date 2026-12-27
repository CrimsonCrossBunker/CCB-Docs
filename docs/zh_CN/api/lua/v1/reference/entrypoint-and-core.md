---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: api.lua.v1.reference.entrypoint-and-core
title: 入口与核心类型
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
translation_source_fingerprint: 6d7f9d0be01b8d5d8c1ccbd7dd0723a1f80620fa1771682b88476af10d674b31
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/reference/entrypoint-and-core/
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
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28api.lua.v1.reference.entrypoint-and-core%29%3A+&body=Document+ID%3A+api.lua.v1.reference.entrypoint-and-core%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# 入口与核心类型

本卷介绍怎么用 `require("ccb")` 启动 Mod，以及最常见的几个基础类型：操作结果 `CcbResult`（`ok = true/false`）、临时引用编号 `GameHandle`、坐标、时间和单位。

[Mod API 字典首页](../index.md) · [快速速查表](../cheatsheet.md) · [游戏事件与钩子字典](../hooks-reference.md) · [入门总览](../overview.md) · [按 A–Z 查全部](class-index.md) · 配套教程: [Mod 开发学习路线图](../../../../mods/index.md) · [10 分钟做出第一个 Mod](../../../../mods/quickstart.md)

<!-- ccb-lua-api-v1-summary: total_classes=1494 total_functions=2098 volume_classes=18 volume_functions=1 -->
**字典分卷:** **入口与核心类型** · [内容定义与构建器 (ccb.content)](content.md) · [运行时与事件载荷 (ccb.runtime)](runtime-and-events.md) · [领域服务接口 (ccb.services)](services.md) · [NPC 对话系统 (ccb.dialogue)](dialogue.md) · [状态、任务与界面表现](state-tasks-presentation.md) · [完整类、函数与 A–Z 索引](class-index.md)

## 怎么引入 `ccb`

在 Mod 文件顶部写 `require("ccb")` 就能拿到全部功能（根类型 `CcbPlatformV1`，`platform_version = 1`）。平台不会往全局环境里乱加变量（`global_tables = []`）。

## `ccb` 顶层入口与字段（共 10 项）

| 属性 | 类型 | 所属分卷 | 定位说明 |
| --- | --- | --- | --- |
| <code>ModDefinition</code> | <code>fun(options: ModDefinitionOptions): ModDefinition</code> | [<code>ModDefinition</code>](#moddefinition) | 基础字段：在 mod.lua 中声明 Mod 的 ID、名称、版本与依赖项 |
| <code>_hooks_native</code> | <code>CcbHooksNative</code> | [<code>CcbHooksNative</code>](runtime-and-events.md#ccbhooksnative) | 底层桥接字段：供 ccb_hooks.lua 内部使用，日常请调用 require("ccb_hooks") |
| <code>content</code> | <code>CcbPlatformContent</code> | [<code>CcbPlatformContent</code>](content.md#ccbplatformcontent) | 核心入口：在 .data.lua 和 main.lua 中新增、修改物品、配方、怪物与地图内容 |
| <code>dialogue</code> | <code>CcbPlatformDialogueApi</code> | [<code>CcbPlatformDialogueApi</code>](dialogue.md#ccbplatformdialogueapi) | 核心入口：动态注册 NPC 对话主题或给原版对话追加选项 |
| <code>platform_version</code> | <code>1</code> | <code>1</code> | 基础字段：当前 Lua 平台版本号（固定为 1），建议启动时校验 |
| <code>presentation</code> | <code>CcbPlatformPresentation</code> | [<code>CcbPlatformPresentation</code>](state-tasks-presentation.md#ccbplatformpresentation) | 核心入口：弹出选项菜单、文本输入框、确认框与简易画布窗口 |
| <code>runtime</code> | <code>CcbPlatformRuntime</code> | [<code>CcbPlatformRuntime</code>](runtime-and-events.md#ccbplatformruntime) | 核心入口：注册命名回调函数、监听生命周期事件与引擎事件钩子 |
| <code>services</code> | <code>CcbPlatformServices</code> | [<code>CcbPlatformServices</code>](services.md#ccbplatformservices) | 核心入口：操作游戏世界的 68 个子模块（角色、背包、Buff、天气、太空等） |
| <code>state</code> | <code>CcbPlatformState</code> | [<code>CcbPlatformState</code>](state-tasks-presentation.md#ccbplatformstate) | 核心入口：跨存档保存世界级或角色级数据 |
| <code>tasks</code> | <code>CcbPlatformTasks</code> | [<code>CcbPlatformTasks</code>](state-tasks-presentation.md#ccbplatformtasks) | 核心入口：创建过几回合后执行或周期性重复的持久定时任务 |

## 引擎内置接口一览（C++）

引擎 C++ 代码直接向 Lua 提供了 **183** 个接口入口（分布于 **411** 个源码文件），方便排查某个接口底层在哪里实现。

<details markdown="1">
<summary>仅面向引擎开发者：展开查看全部 183 个 C++ 导出入口位置</summary>

| Lua 名称 | C++ 类型 | 注册函数 | 源码位置 |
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

## 核心类型说明

### CcbPlatformV1

<!-- ccb-lua-class:CcbPlatformV1 -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:22373</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L22373)

`require("ccb")` 返回的根对象，包含 7 个核心功能入口和 3 个基础/桥接字段。

**字段 (10):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>platform_version</code> | <code>1</code> | 字段：设置或读取「平台版本」。 |
| <code>ModDefinition</code> | <code>fun(options: ModDefinitionOptions): ModDefinition</code> | 回调函数：设置或读取「Mod 定义」。 |
| <code>content</code> | <code>CcbPlatformContent</code> | 字段：设置或读取「内容」。 |
| <code>runtime</code> | <code>CcbPlatformRuntime</code> | 字段：设置或读取「运行时」。 |
| <code>_hooks_native</code> | <code>CcbHooksNative</code> | 字段：设置或读取「钩子原生」。 |
| <code>dialogue</code> | <code>CcbPlatformDialogueApi</code> | 字段：设置或读取「对话」。 |
| <code>state</code> | <code>CcbPlatformState</code> | 字段：设置或读取「状态」。 |
| <code>tasks</code> | <code>CcbPlatformTasks</code> | 字段：设置或读取「任务」。 |
| <code>presentation</code> | <code>CcbPlatformPresentation</code> | 字段：设置或读取「presentation」。 |
| <code>services</code> | <code>CcbPlatformServices</code> | 字段：设置或读取「services」。 |

### ModDefinition

<!-- ccb-lua-class:ModDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:1076</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L1076)

`mod.lua` 返回的 Mod 元数据对象，告诉引擎 Mod 的 ID、名称、版本、依赖与加载方式。

**字段 (19):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>data_path</code> | <code>string</code> | 文本或 ID：设置或读取「数据路径」。 |
| <code>load_with_data</code> | <code>boolean</code> | 布尔开关：设置或读取「加载带数据」。 |
| <code>ordered_data_files</code> | <code>boolean</code> | 布尔开关：设置或读取「有序数据 files」。 |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name</code> | <code>string</code> | 显示名称（或稳定名称）。 |
| <code>version</code> | <code>string</code> | 文本或 ID：设置或读取「版本」。 |
| <code>entry</code> | <code>string</code> | 文本或 ID：设置或读取「条目」。 |
| <code>dependencies</code> | <code>string[]</code> | 列表数组：设置或读取「dependencies」。 |
| <code>authors</code> | <code>string[]</code> | 列表数组：设置或读取「authors」。 |
| <code>description</code> | <code>string</code> | 可读说明文字。 |
| <code>category</code> | <code>string</code> | 文本或 ID：设置或读取「分类」。 |
| <code>core</code> | <code>boolean</code> | 布尔开关：设置或读取「core」。 |
| <code>conflicts</code> | <code>string[]</code> | 列表数组：设置或读取「conflicts」。 |
| <code>maintainers</code> | <code>string[]</code> | 列表数组：设置或读取「maintainers」。 |
| <code>loading_images</code> | <code>string[]</code> | 列表数组：设置或读取「loading images」。 |
| <code>disable_other_loading_screens</code> | <code>boolean</code> | 布尔开关：设置或读取「禁用 other loading screens」。 |
| <code>obsolete</code> | <code>boolean</code> | 布尔开关：设置或读取「obsolete」。 |
| <code>world_options</code> | <code>table&lt;string, boolean&#124;number&#124;string&gt;</code> | 映射配置表：设置或读取「世界选项」。 |
| <code>interaction_world_options</code> | <code>table&lt;string, table&lt;string, boolean&#124;number&#124;string&gt;&gt;</code> | 映射配置表：设置或读取「交互世界选项」。 |

### ModDefinitionOptions

<!-- ccb-lua-class:ModDefinitionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:1055</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L1055)

传入 `ccb.ModDefinition { ... }` 的配置表，只有 `id` 是必填项。

**字段 (19):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>data_path?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「数据路径」。 |
| <code>id?</code> | <code>string</code> | Mod 的全局唯一 ID（必填）。 |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | 显示给玩家的 Mod 名称（可用 `ccb.content.text` 支持翻译）。 |
| <code>version?</code> | <code>string</code> | Mod 版本号字符串（如 `"0.1.0"`）。 |
| <code>entry?</code> | <code>string</code> | 入口脚本路径（默认 `"main.lua"`）。 |
| <code>load_with_data?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「加载带数据」。 |
| <code>ordered_data_files?</code> | <code>boolean</code> | 设为 `true` 时按顺序自动加载 `*.data.lua` 静态配置文件。 |
| <code>dependencies?</code> | <code>string[]</code> | 依赖的其他 Mod ID 列表（如 `{ "dda" }`）。 |
| <code>authors?</code> | <code>string[]</code> | 列表数组（可选）：设置或读取「authors」。 |
| <code>description?</code> | <code>string&#124;LocalizedText</code> | 可读说明文字。 |
| <code>category?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「分类」。 |
| <code>core?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「core」。 |
| <code>conflicts?</code> | <code>string[]</code> | 列表数组（可选）：设置或读取「conflicts」。 |
| <code>maintainers?</code> | <code>string[]</code> | 列表数组（可选）：设置或读取「maintainers」。 |
| <code>loading_images?</code> | <code>string[]</code> | 列表数组（可选）：设置或读取「loading images」。 |
| <code>disable_other_loading_screens?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「禁用 other loading screens」。 |
| <code>obsolete?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「obsolete」。 |
| <code>world_options?</code> | <code>table&lt;string, boolean&#124;number&#124;string&gt;</code> | 映射配置表（可选）：设置或读取「世界选项」。 |
| <code>interaction_world_options?</code> | <code>table&lt;string, table&lt;string, boolean&#124;number&#124;string&gt;&gt;</code> | 映射配置表（可选）：设置或读取「交互世界选项」。 |

### CcbResult

<!-- ccb-lua-class:CcbResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:10</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L10)

大多数操作函数的统一返回结果：先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>ok</code> | <code>boolean</code> | 操作是否成功（`true` 成功，`false` 失败并附带 `error`）。 |
| <code>value?</code> | <code>any</code> | 成功时返回的具体数据。 |
| <code>error?</code> | <code>CcbPlatformResultError</code> | 失败时的错误详情（`code` + `message`）。 |

### CcbPlatformResultError

<!-- ccb-lua-class:CcbPlatformResultError -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6)

操作失败时的错误详情，包含机器可识别的错误码 `code` 和可读说明 `message`。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>code</code> | <code>string</code> | 机器可识别的错误代码或状态代码。 |
| <code>message</code> | <code>string</code> | 面向读者的说明文字。 |

### GameHandle

<!-- ccb-lua-class:GameHandle -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:500</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L500)

游戏对象的“临时门牌号”。角色死亡、物品消失、离开加载区块或读档后立刻失效，使用前先检查 `:is_valid()`，不要直接存进 `ccb.state`。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>kind</code> | <code>&#x27;creature&#x27;&#124;&#x27;item&#x27;&#124;&#x27;vehicle&#x27;&#124;&#x27;vehicle_part&#x27;&#124;&#x27;camp&#x27;&#124;&#x27;computer&#x27;&#124;&#x27;none&#x27;</code> | 句柄指向的对象类型（如角色、怪物、物品、载具）。 |
| <code>subtype</code> | <code>&#x27;avatar&#x27;&#124;&#x27;character&#x27;&#124;&#x27;npc&#x27;&#124;&#x27;monster&#x27;&#124;&#x27;creature&#x27;&#124;&#x27;item&#x27;&#124;&#x27;vehicle&#x27;&#124;&#x27;vehicle_part&#x27;&#124;&#x27;camp&#x27;&#124;&#x27;computer&#x27;</code> | 选项取值：设置或读取「subtype」。 |
| <code>locator</code> | <code>fun(self: GameHandle): table&lt;string, any&gt;</code> | 回调函数：设置或读取「locator」。 |
| <code>identity_generation</code> | <code>integer</code> | 对象身份世代号，目标被销毁、替换或卸载后旧句柄会失效。 |
| <code>is_valid</code> | <code>fun(self: GameHandle): boolean</code> | 检查这个临时引用编号此刻是否仍然指向有效对象。 |
| <code>status</code> | <code>fun(self: GameHandle): CcbResult</code> | 返回带错误原因的句柄状态 `CcbResult`，方便排查为什么失效。 |

### CcbHandlesApi

<!-- ccb-lua-class:CcbHandlesApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:1049</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L1049)

获取当前主角等游戏对象临时引用编号（`GameHandle`）的快捷入口。

**函数与方法 (1):**

<!-- ccb-lua-function:CcbHandlesApi.avatar -->
#### `ccb.services.handles.avatar()` {#ccbhandlesapi-avatar}

获取当前玩家主角的临时引用编号（`GameHandle`）。使用前务必检查 `:is_valid()`。

- **参数**
    - 无需传参
- **返回值**
    - 返回主角的 `GameHandle`；无有效主角时返回无效句柄。
- **常见用法**（获取主角并先检查是否有效）

  ```lua
  local ccb = require("ccb")
  local avatar = ccb.services.handles.avatar()
  if not avatar:is_valid() then
      return
  end
  ```

### GameId

<!-- ccb-lua-class:GameId -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17)

带类型标签的稳定游戏 ID（例如物品 ID、怪物 ID、效果 ID），可以安全保存并传给服务函数。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>kind</code> | <code>string</code> | ID 类别（如 `itype`、`mtype`、`effect_type`）。 |
| <code>value</code> | <code>string</code> | 稳定的字符串 ID 值。 |
| <code>is_null</code> | <code>fun(self: GameId): boolean</code> | 判断是不是空 ID。 |
| <code>is_valid</code> | <code>fun(self: GameId): boolean</code> | 判断这个 ID 在当前游戏数据里是否真实存在且合法。 |

**运算符:** <code>eq(GameId): boolean</code>

### GameEnum

<!-- ccb-lua-class:GameEnum -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:24</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L24)

带类型标签的枚举值，同时提供稳定名称 `name` 和底层序号 `ordinal`。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>kind</code> | <code>string</code> | 枚举类型名。 |
| <code>name</code> | <code>string</code> | 稳定的枚举项名称。 |
| <code>ordinal</code> | <code>integer</code> | 枚举项的底层整数序号。 |

**运算符:** <code>eq(GameEnum): boolean</code>

### PointCoord

<!-- ccb-lua-class:PointCoord -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:30</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L30)

二维地图坐标（`x`, `y`），带坐标系原点 `origin` 和比例尺 `scale`，防止混用不同尺度的坐标。

**字段 (17):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>origin</code> | <code>string</code> | 文本或 ID：设置或读取「原点」。 |
| <code>scale</code> | <code>string</code> | 文本或 ID：设置或读取「比例尺」。 |
| <code>type</code> | <code>string</code> | 文本或 ID：设置或读取「类型」。 |
| <code>x</code> | <code>integer</code> | 横坐标。 |
| <code>y</code> | <code>integer</code> | 纵坐标。 |
| <code>add</code> | <code>fun(self: PointCoord, other: PointCoord): PointCoord</code> | 回调函数：设置或读取「添加」。 |
| <code>subtract</code> | <code>fun(self: PointCoord, other: PointCoord): PointCoord</code> | 回调函数：设置或读取「相减」。 |
| <code>scale_by</code> | <code>fun(self: PointCoord, factor: integer): PointCoord</code> | 回调函数：设置或读取「比例尺按」。 |
| <code>compare</code> | <code>fun(self: PointCoord, other: PointCoord): integer</code> | 回调函数：设置或读取「比较」。 |
| <code>square_distance</code> | <code>fun(self: PointCoord, other: PointCoord): integer</code> | 回调函数：设置或读取「方格距离」。 |
| <code>game_distance</code> | <code>fun(self: PointCoord, other: PointCoord): integer</code> | 回调函数：设置或读取「游戏距离」。 |
| <code>manhattan_distance</code> | <code>fun(self: PointCoord, other: PointCoord): integer</code> | 回调函数：设置或读取「曼哈顿距离」。 |
| <code>euclidean_distance</code> | <code>fun(self: PointCoord, other: PointCoord): number</code> | 回调函数：设置或读取「欧氏距离」。 |
| <code>project_to</code> | <code>fun(self: PointCoord, scale: string): PointCoord</code> | 回调函数：设置或读取「投影到」。 |
| <code>project_remain</code> | <code>fun(self: PointCoord, scale: string): PointCoord</code> | 回调函数：设置或读取「投影余数」。 |
| <code>project_combine</code> | <code>fun(self: PointCoord, remainder: PointCoord): PointCoord</code> | 回调函数：设置或读取「投影合并」。 |
| <code>to</code> | <code>fun(self: PointCoord, scale: string): PointCoord</code> | 回调函数：设置或读取「到」。 |

**运算符:** <code>add(PointCoord): PointCoord</code>, <code>sub(PointCoord): PointCoord</code>, <code>mul(integer): PointCoord</code>, <code>unm: PointCoord</code>, <code>eq(PointCoord): boolean</code>

### TripointCoord

<!-- ccb-lua-class:TripointCoord -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:55</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L55) · **继承:** [<code>PointCoord</code>](#pointcoord)

三维地图坐标（`x`, `y`, `z`），带原点和比例尺。绝对坐标 `tripoint_abs_ms` 可以直接存进 `ccb.state`。

**字段 (11):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>game_distance</code> | <code>fun(self: TripointCoord, other: TripointCoord): integer</code> | 回调函数：设置或读取「游戏距离」。 |
| <code>z</code> | <code>integer</code> | 楼层/高度坐标（地表为 `0`，负数为地下）。 |
| <code>xy</code> | <code>fun(self: TripointCoord): PointCoord</code> | 回调函数：设置或读取「xy」。 |
| <code>add</code> | <code>fun(self: TripointCoord, other: TripointCoord): TripointCoord</code> | 回调函数：设置或读取「添加」。 |
| <code>subtract</code> | <code>fun(self: TripointCoord, other: TripointCoord): TripointCoord</code> | 回调函数：设置或读取「相减」。 |
| <code>mirror_around</code> | <code>fun(self: TripointCoord, center: TripointCoord): TripointCoord</code> | 回调函数：设置或读取「镜像 around」。 |
| <code>scale_by</code> | <code>fun(self: TripointCoord, factor: integer): TripointCoord</code> | 回调函数：设置或读取「比例尺按」。 |
| <code>project_to</code> | <code>fun(self: TripointCoord, scale: string): TripointCoord</code> | 回调函数：设置或读取「投影到」。 |
| <code>project_remain</code> | <code>fun(self: TripointCoord, scale: string): TripointCoord</code> | 回调函数：设置或读取「投影余数」。 |
| <code>project_combine</code> | <code>fun(self: TripointCoord, remainder: TripointCoord): TripointCoord</code> | 回调函数：设置或读取「投影合并」。 |
| <code>to</code> | <code>fun(self: TripointCoord, scale: string): TripointCoord</code> | 回调函数：设置或读取「到」。 |

### TimeDuration

<!-- ccb-lua-class:TimeDuration -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:324</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L324)

表示“经过多久”的时间段（如 30 回合或 5 分钟），支持比较、缩放和换算单位。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>turns</code> | <code>integer</code> | 数值配置：设置或读取「回合数」。 |
| <code>value</code> | <code>fun(self: TimeDuration, unit: string): number</code> | 操作成功时返回的具体结果数据。 |
| <code>display</code> | <code>fun(self: TimeDuration): string</code> | 回调函数：设置或读取「显示」。 |
| <code>compare</code> | <code>fun(self: TimeDuration, other: TimeDuration): integer</code> | 回调函数：设置或读取「比较」。 |
| <code>scale</code> | <code>fun(self: TimeDuration, factor: number): TimeDuration</code> | 回调函数：设置或读取「比例尺」。 |
| <code>divide</code> | <code>fun(self: TimeDuration, divisor: number): TimeDuration</code> | 回调函数：设置或读取「相除」。 |

**运算符:** <code>add(TimeDuration): TimeDuration</code>, <code>sub(TimeDuration): TimeDuration</code>, <code>mul(number): TimeDuration</code>, <code>div(number): TimeDuration</code>, <code>unm: TimeDuration</code>, <code>eq(TimeDuration): boolean</code>

### TimePoint

<!-- ccb-lua-class:TimePoint -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:338</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L338)

表示游戏日历里的“某一时刻”，可查询季节、月相、日出日落及是否处于白天/夜晚。

**字段 (14):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>turn</code> | <code>integer</code> | 数值配置：设置或读取「回合」。 |
| <code>display</code> | <code>fun(self: TimePoint): string</code> | 回调函数：设置或读取「显示」。 |
| <code>compare</code> | <code>fun(self: TimePoint, other: TimePoint): integer</code> | 回调函数：设置或读取「比较」。 |
| <code>hour_of_day</code> | <code>fun(self: TimePoint): integer</code> | 回调函数：设置或读取「小时的白天」。 |
| <code>minute_of_hour</code> | <code>fun(self: TimePoint): integer</code> | 回调函数：设置或读取「分钟的小时」。 |
| <code>second_of_minute</code> | <code>fun(self: TimePoint): integer</code> | 回调函数：设置或读取「秒的分钟」。 |
| <code>season</code> | <code>fun(self: TimePoint): string</code> | 回调函数：设置或读取「季节」。 |
| <code>moon_phase</code> | <code>fun(self: TimePoint): string</code> | 回调函数：设置或读取「月相阶段」。 |
| <code>sunrise</code> | <code>fun(self: TimePoint): TimePoint</code> | 回调函数：设置或读取「日出」。 |
| <code>sunset</code> | <code>fun(self: TimePoint): TimePoint</code> | 回调函数：设置或读取「日落」。 |
| <code>is_dawn</code> | <code>fun(self: TimePoint): boolean</code> | 回调函数：设置或读取「是否黎明」。 |
| <code>is_day</code> | <code>fun(self: TimePoint): boolean</code> | 回调函数：设置或读取「是否白天」。 |
| <code>is_dusk</code> | <code>fun(self: TimePoint): boolean</code> | 回调函数：设置或读取「是否黄昏」。 |
| <code>is_night</code> | <code>fun(self: TimePoint): boolean</code> | 回调函数：设置或读取「是否夜晚」。 |

**运算符:** <code>add(TimeDuration): TimePoint</code>, <code>sub(TimePoint|TimeDuration): TimeDuration|TimePoint</code>, <code>eq(TimePoint): boolean</code>

### UnitValue

<!-- ccb-lua-class:UnitValue -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:412</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L412)

带物理单位的数值（重量、体积、能量、长度等），避免把克和毫克、毫升和升弄混。

**字段 (8):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>kind</code> | <code>string</code> | 文本或 ID：设置或读取「类型」。 |
| <code>value</code> | <code>fun(self: UnitValue, unit: string): number</code> | 操作成功时返回的具体结果数据。 |
| <code>canonical_unit</code> | <code>string</code> | 文本或 ID：设置或读取「标准单位」。 |
| <code>is_integral</code> | <code>fun(self: UnitValue): boolean</code> | 回调函数：设置或读取「是否整数」。 |
| <code>add</code> | <code>fun(self: UnitValue, other: UnitValue): UnitValue</code> | 回调函数：设置或读取「添加」。 |
| <code>subtract</code> | <code>fun(self: UnitValue, other: UnitValue): UnitValue</code> | 回调函数：设置或读取「相减」。 |
| <code>scale</code> | <code>fun(self: UnitValue, factor: number): UnitValue</code> | 回调函数：设置或读取「比例尺」。 |
| <code>compare</code> | <code>fun(self: UnitValue, other: UnitValue): integer</code> | 回调函数：设置或读取「比较」。 |

**运算符:** <code>add(UnitValue): UnitValue</code>, <code>sub(UnitValue): UnitValue</code>, <code>eq(UnitValue): boolean</code>

### LocalizedText

<!-- ccb-lua-class:LocalizedText -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:1112</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L1112)

可交给多语言翻译系统的延迟翻译文本，由 `ccb.content.text(...)` 或 `plural_text(...)` 创建。

### NullValue

<!-- ccb-lua-class:NullValue -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19083</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19083)

显式表示“键存在但值为空”的占位对象。普通 `nil` 会删掉表键或存档键，而 `services.types.null` 会保留该键。

### CcbPlatformAbsoluteMapSquarePayload

<!-- ccb-lua-class:CcbPlatformAbsoluteMapSquarePayload -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:1104</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L1104)

绝对地图方格坐标表（`coordinate_space = "abs_ms"`），可跨存档安全保存。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>coordinate_space</code> | <code>&#x27;abs_ms&#x27;</code> | 选项取值：设置或读取「coordinate 空间」。 |
| <code>x</code> | <code>integer</code> | 横坐标。 |
| <code>y</code> | <code>integer</code> | 纵坐标。 |
| <code>z</code> | <code>integer</code> | 楼层/高度坐标（地表为 `0`，负数为地下）。 |

### CcbPlatformBubbleMapSquarePayload

<!-- ccb-lua-class:CcbPlatformBubbleMapSquarePayload -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:1098</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L1098)

当前加载区域（现实气泡）内的局部方格坐标表（`coordinate_space = "bub_ms"`）。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>coordinate_space</code> | <code>&#x27;bub_ms&#x27;</code> | 选项取值：设置或读取「coordinate 空间」。 |
| <code>x</code> | <code>integer</code> | 横坐标。 |
| <code>y</code> | <code>integer</code> | 纵坐标。 |
| <code>z</code> | <code>integer</code> | 楼层/高度坐标（地表为 `0`，负数为地下）。 |
