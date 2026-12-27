---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: api.lua.v1.reference.services
title: 领域服务接口 (ccb.services)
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/reference/services/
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
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28api.lua.v1.reference.services%29%3A+&body=Document+ID%3A+api.lua.v1.reference.services%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# 领域服务接口 (ccb.services)

本卷是日常写玩法用得最多的一卷，按用途分好了 68 个 `ccb.services.*` 子模块（改血量、查背包、加 Buff、刷物品、看天气、算轨道等等），外加 22 个顶层快捷函数。

[Mod API 字典首页](../index.md) · [快速速查表](../cheatsheet.md) · [游戏事件与钩子字典](../hooks-reference.md) · [入门总览](../overview.md) · [按 A–Z 查全部](class-index.md) · 配套教程: [脚本逻辑与领域服务](../../../../mods/scripting-and-services.md)

<!-- ccb-lua-api-v1-summary: total_classes=1494 total_functions=2098 volume_classes=505 volume_functions=929 -->
**字典分卷:** [入口与核心类型](entrypoint-and-core.md) · [内容定义与构建器 (ccb.content)](content.md) · [运行时与事件载荷 (ccb.runtime)](runtime-and-events.md) · **领域服务接口 (ccb.services)** · [NPC 对话系统 (ccb.dialogue)](dialogue.md) · [状态、任务与界面表现](state-tasks-presentation.md) · [完整类、函数与 A–Z 索引](class-index.md)

> **小提醒：** 大多数操作函数返回带 `ok = true/false` 的结果（`CcbResult`）；`nearby` / `visible_monsters` 这类查询在成功时直接返回列表表，只在出错时才返回 `{ ok = false, error = ... }`。详情见 [各接口返回值说明](services-contracts.md)。

## 快速一览

| 玩法分类 | 子模块（函数数） |
| --- | --- |
| 角色、生物与生存 | [<code>handles</code>](entrypoint-and-core.md#ccbhandlesapi) (1), [<code>characters</code>](#ccbcharactersapi) (60), [<code>creatures</code>](#ccbcreaturesapi) (17), [<code>monsters</code>](#ccbmonstersapi) (13), [<code>effects</code>](#ccbeffectsapi) (9), [<code>needs</code>](#ccbneedsapi) (32), [<code>wounds</code>](#ccbplatformwoundsapi) (11), [<code>vitamins</code>](#ccbvitaminsapi) (7), [<code>addictions</code>](#ccbaddictionsapi) (8), [<code>morale</code>](#ccbplatformmoraleapi) (2), [<code>mutations</code>](#ccbmutationsapi) (23), [<code>bionics</code>](#ccbplatformbionicsapi) (14), [<code>skills</code>](#ccbskillsapi) (10), [<code>proficiencies</code>](#ccbproficienciesapi) (12), [<code>activities</code>](#ccbplatformactivitiesapi) (20), [<code>progression</code>](#ccbplatformprogressionapi) (1), [<code>achievements</code>](#ccbplatformachievementsapi) (1), [<code>statistics</code>](#ccbstatisticsapi) (10) |
| 战斗、魔法与武术 | [<code>spells</code>](#ccbspellsapi) (31), [<code>martial_arts</code>](#ccbplatformmartialartsapi) (15), [<code>targeting</code>](#ccbtargetingapi) (10) |
| 物品、背包与制造 | [<code>inventory</code>](#ccbplatforminventoryapi) (2), [<code>items</code>](#ccbitemsapi) (29), [<code>item_categories</code>](#ccbitemcategoriesapi) (3), [<code>equipment</code>](#ccbequipmentapi) (4), [<code>crafting</code>](#ccbcraftingapi) (1), [<code>recipes</code>](#ccbplatformrecipesapi) (11), [<code>requirements</code>](#ccbrequirementsapi) (4), [<code>trade</code>](#ccbtradeapi) (7) |
| 世界、大地图、载具与刷怪 | [<code>world</code>](#ccbworldapi) (25), [<code>map</code>](#ccbmapapi) (4), [<code>mapgen</code>](#ccbmapgenapi) (10), [<code>overmap</code>](#ccbovermapapi) (20), [<code>relocation</code>](#ccbrelocationapi) (12), [<code>vehicles</code>](#ccbvehiclesapi) (22), [<code>spawns</code>](#ccbspawnsapi) (9), [<code>hordes</code>](#ccbhordesapi) (17), [<code>weather</code>](#ccbweatherapi) (21), [<code>zones</code>](#ccbzonesapi) (12), [<code>camps</code>](#ccbcampsapi) (10), [<code>gameplay</code>](#ccbplatformgameplayapi) (0) |
| NPC、派系、任务与叙事 | [<code>npcs</code>](#ccbnpcsapi) (55), [<code>factions</code>](#ccbfactionsapi) (15), [<code>followers</code>](#ccbfollowersapi) (3), [<code>missions</code>](#ccbmissionsapi) (21), [<code>interaction</code>](#ccbplatforminteractionapi) (4), [<code>lore</code>](#ccbplatformloreapi) (3), [<code>snippets</code>](#ccbplatformsnippetsapi) (9) |
| 空间、环境模型、时间与数值 | [<code>space</code>](#ccbspaceapi) (9), [<code>environment_models</code>](#ccbenvironmentmodelsapi) (3), [<code>time</code>](#ccbtimeapi) (13), [<code>coords</code>](#ccbcoordsapi) (45), [<code>units</code>](#ccbunitsapi) (3), [<code>random</code>](#ccbplatformrandomapi) (10), [<code>constants</code>](#ccbconstantsapi) (1) |
| 平台、注册表、界面与本地化 | [<code>registry</code>](#ccbregistryapi) (5), [<code>types</code>](#ccbtypesapi) (2), [<code>enums</code>](#ccbenumsapi) (5), [<code>serde</code>](#ccbserdeapi) (3), [<code>options</code>](#ccboptionsapi) (1), [<code>mods</code>](#ccbmodsapi) (2), [<code>safety</code>](#ccbsafetyapi) (1), [<code>native_events</code>](runtime-and-events.md#ccbplatformnativeeventsapi) (1), [<code>messages</code>](#ccbplatformmessagesapi) (4), [<code>text</code>](#ccbplatformtextapi) (1), [<code>sound</code>](#ccbplatformsoundapi) (6), [<code>tileset</code>](#ccbplatformtilesetapi) (2), [<code>variables</code>](#ccbvariablesapi) (19) |

## `ccb.services` 全部子模块目录 (68)

| 子服务 | 用途说明 | 函数数 | 类型 |
| --- | --- | --- | --- |
| <code>ccb.services.lore</code> | 记录和查询玩家已读过的背景故事片段 | 3 | [<code>CcbPlatformLoreApi</code>](#ccbplatformloreapi) |
| <code>ccb.services.native_events</code> | 手动触发一个游戏事件通知 | 1 | [<code>CcbPlatformNativeEventsApi</code>](runtime-and-events.md#ccbplatformnativeeventsapi) |
| <code>ccb.services.snippets</code> | 读取、抽选并展开文本片段库内容 | 9 | [<code>CcbPlatformSnippetsApi</code>](#ccbplatformsnippetsapi) |
| <code>ccb.services.text</code> | 按说话人、物品和语境展开动态文本 | 1 | [<code>CcbPlatformTextApi</code>](#ccbplatformtextapi) |
| <code>ccb.services.tileset</code> | 查询上限或注册自定义贴图集条目 | 2 | [<code>CcbPlatformTilesetApi</code>](#ccbplatformtilesetapi) |
| <code>ccb.services.achievements</code> | 标记某项成就为已完成 | 1 | [<code>CcbPlatformAchievementsApi</code>](#ccbplatformachievementsapi) |
| <code>ccb.services.activities</code> | 安排角色拾取、丢弃、阅读或 NPC 工作等活动 | 20 | [<code>CcbPlatformActivitiesApi</code>](#ccbplatformactivitiesapi) |
| <code>ccb.services.addictions</code> | 查询和调整角色的成瘾状态与定义 | 8 | [<code>CcbAddictionsApi</code>](#ccbaddictionsapi) |
| <code>ccb.services.bionics</code> | 查询、安装、移除或开关仿生插件 | 14 | [<code>CcbPlatformBionicsApi</code>](#ccbplatformbionicsapi) |
| <code>ccb.services.camps</code> | 创建、管理玩家营地、成员和任务板 | 10 | [<code>CcbCampsApi</code>](#ccbcampsapi) |
| <code>ccb.services.characters</code> | 读写角色血量、受伤、治疗、属性与快照 | 60 | [<code>CcbCharactersApi</code>](#ccbcharactersapi) |
| <code>ccb.services.constants</code> | 读取游戏常量快照 | 1 | [<code>CcbConstantsApi</code>](#ccbconstantsapi) |
| <code>ccb.services.coords</code> | 创建和转换各类地图坐标、线段与区域 | 45 | [<code>CcbCoordsApi</code>](#ccbcoordsapi) |
| <code>ccb.services.crafting</code> | 让角色直接开始指定配方的制作 | 1 | [<code>CcbCraftingApi</code>](#ccbcraftingapi) |
| <code>ccb.services.creatures</code> | 查询附近生物、视野、属性并处理伤害治疗 | 17 | [<code>CcbCreaturesApi</code>](#ccbcreaturesapi) |
| <code>ccb.services.effects</code> | 添加、查询、调整和移除 Buff/负面效果 | 9 | [<code>CcbEffectsApi</code>](#ccbeffectsapi) |
| <code>ccb.services.enums</code> | 查询枚举类型、合法值与说明 | 5 | [<code>CcbEnumsApi</code>](#ccbenumsapi) |
| <code>ccb.services.factions</code> | 查询和修改派系信息、成员、声望与关系 | 15 | [<code>CcbFactionsApi</code>](#ccbfactionsapi) |
| <code>ccb.services.followers</code> | 列出、添加或移除跟随队伍的成员 | 3 | [<code>CcbFollowersApi</code>](#ccbfollowersapi) |
| <code>ccb.services.handles</code> | 获取当前玩家角色的临时引用编号（GameHandle） | 1 | [<code>CcbHandlesApi</code>](entrypoint-and-core.md#ccbhandlesapi) |
| <code>ccb.services.interaction</code> | 弹出确认框、菜单、文字或数字输入框 | 4 | [<code>CcbPlatformInteractionApi</code>](#ccbplatforminteractionapi) |
| <code>ccb.services.hordes</code> | 查询、生成和警戒大地图尸潮 | 17 | [<code>CcbHordesApi</code>](#ccbhordesapi) |
| <code>ccb.services.inventory</code> | 查询角色手持物品及是否穿着指定装备 | 2 | [<code>CcbPlatformInventoryApi</code>](#ccbplatforminventoryapi) |
| <code>ccb.services.items</code> | 翻页查背包、转移物品、改属性、开关标志和激活 | 29 | [<code>CcbItemsApi</code>](#ccbitemsapi) |
| <code>ccb.services.item_categories</code> | 读取或修改物品分类的刷新倍率 | 3 | [<code>CcbItemCategoriesApi</code>](#ccbitemcategoriesapi) |
| <code>ccb.services.martial_arts</code> | 查询、切换武术流派与招式信息 | 15 | [<code>CcbPlatformMartialArtsApi</code>](#ccbplatformmartialartsapi) |
| <code>ccb.services.messages</code> | 向消息栏发送提示并读取近期日志 | 4 | [<code>CcbPlatformMessagesApi</code>](#ccbplatformmessagesapi) |
| <code>ccb.services.missions</code> | 查询、预留、分配任务及修改期限 | 21 | [<code>CcbMissionsApi</code>](#ccbmissionsapi) |
| <code>ccb.services.mods</code> | 查询当前存档启用了哪些 Mod | 2 | [<code>CcbModsApi</code>](#ccbmodsapi) |
| <code>ccb.services.morale</code> | 为角色添加或移除士气影响 | 2 | [<code>CcbPlatformMoraleApi</code>](#ccbplatformmoraleapi) |
| <code>ccb.services.mapgen</code> | 定义、应用或预约地图生成补丁与调色板 | 10 | [<code>CcbMapgenApi</code>](#ccbmapgenapi) |
| <code>ccb.services.map</code> | 查看、修改当前地图格地形与陷阱 | 4 | [<code>CcbMapApi</code>](#ccbmapapi) |
| <code>ccb.services.mutations</code> | 查询和修改角色的突变与特性 | 23 | [<code>CcbMutationsApi</code>](#ccbmutationsapi) |
| <code>ccb.services.needs</code> | 读写饥饿、口渴、热量、疼痛与士气 | 32 | [<code>CcbNeedsApi</code>](#ccbneedsapi) |
| <code>ccb.services.npcs</code> | 管理 NPC 属性、命令、医疗、训练、对话与队伍 | 55 | [<code>CcbNpcsApi</code>](#ccbnpcsapi) |
| <code>ccb.services.options</code> | 读取游戏设置项当前取值 | 1 | [<code>CcbOptionsApi</code>](#ccboptionsapi) |
| <code>ccb.services.overmap</code> | 搜索大地图地点、最近城市、营地并编辑地块 | 20 | [<code>CcbOvermapApi</code>](#ccbovermapapi) |
| <code>ccb.services.proficiencies</code> | 查询、授予、移除或推进专长进度 | 12 | [<code>CcbProficienciesApi</code>](#ccbproficienciesapi) |
| <code>ccb.services.progression</code> | 随机授予一项尚未拥有的进度项 | 1 | [<code>CcbPlatformProgressionApi</code>](#ccbplatformprogressionapi) |
| <code>ccb.services.random</code> | 生成确定性随机整数、小数、概率判定与抽样 | 10 | [<code>CcbPlatformRandomApi</code>](#ccbplatformrandomapi) |
| <code>ccb.services.recipes</code> | 查询配方清单、前置条件并让角色学会或遗忘 | 11 | [<code>CcbPlatformRecipesApi</code>](#ccbplatformrecipesapi) |
| <code>ccb.services.relocation</code> | 传送角色、物品、切换大地图坐标或维度 | 12 | [<code>CcbRelocationApi</code>](#ccbrelocationapi) |
| <code>ccb.services.requirements</code> | 查询制作与建造所需的材料要求表 | 4 | [<code>CcbRequirementsApi</code>](#ccbrequirementsapi) |
| <code>ccb.services.registry</code> | 读取游戏里已注册的内容定义与版本信息 | 5 | [<code>CcbRegistryApi</code>](#ccbregistryapi) |
| <code>ccb.services.safety</code> | 读取当前安全检查与上限快照 | 1 | [<code>CcbSafetyApi</code>](#ccbsafetyapi) |
| <code>ccb.services.serde</code> | 把简单 Lua 数据编码或解码成可保存格式 | 3 | [<code>CcbSerdeApi</code>](#ccbserdeapi) |
| <code>ccb.services.skills</code> | 查询、设置技能等级并增加练习经验 | 10 | [<code>CcbSkillsApi</code>](#ccbskillsapi) |
| <code>ccb.services.sound</code> | 播放音效、环境音或发出带位置的声音 | 6 | [<code>CcbPlatformSoundApi</code>](#ccbplatformsoundapi) |
| <code>ccb.services.space</code> | 计算轨道、地月位置、转移规划、辐射与通视 | 9 | [<code>CcbSpaceApi</code>](#ccbspaceapi) |
| <code>ccb.services.monsters</code> | 查找附近怪物、改血量、放法术与调整敌友态度 | 13 | [<code>CcbMonstersApi</code>](#ccbmonstersapi) |
| <code>ccb.services.spawns</code> | 从怪物组或配置表在地图上刷出怪物与 NPC | 9 | [<code>CcbSpawnsApi</code>](#ccbspawnsapi) |
| <code>ccb.services.spells</code> | 查询、学习法术并调整法术经验与等级 | 31 | [<code>CcbSpellsApi</code>](#ccbspellsapi) |
| <code>ccb.services.statistics</code> | 查询统计项、事件记录与玩家得分 | 10 | [<code>CcbStatisticsApi</code>](#ccbstatisticsapi) |
| <code>ccb.services.targeting</code> | 让玩家在地图上点选格、方向或区域 | 10 | [<code>CcbTargetingApi</code>](#ccbtargetingapi) |
| <code>ccb.services.time</code> | 创建时长、读取当前时间并快进游戏时钟 | 13 | [<code>CcbTimeApi</code>](#ccbtimeapi) |
| <code>ccb.services.trade</code> | 发起交易、询价并结算买卖订单 | 7 | [<code>CcbTradeApi</code>](#ccbtradeapi) |
| <code>ccb.services.types</code> | 构造带类型检查的 ID（物品、怪物、效果等） | 2 | [<code>CcbTypesApi</code>](#ccbtypesapi) |
| <code>ccb.services.units</code> | 创建和查询重量、体积等游戏数值单位 | 3 | [<code>CcbUnitsApi</code>](#ccbunitsapi) |
| <code>ccb.services.variables</code> | 读写全局、角色或对话上下文变量 | 19 | [<code>CcbVariablesApi</code>](#ccbvariablesapi) |
| <code>ccb.services.vehicles</code> | 查询载具部件、燃料并修改车速或开关部件 | 22 | [<code>CcbVehiclesApi</code>](#ccbvehiclesapi) |
| <code>ccb.services.vitamins</code> | 查询和调整角色维生素水平与定义 | 7 | [<code>CcbVitaminsApi</code>](#ccbvitaminsapi) |
| <code>ccb.services.environment_models</code> | 计算电离层、对流层与近地轨道环境模型 | 3 | [<code>CcbEnvironmentModelsApi</code>](#ccbenvironmentmodelsapi) |
| <code>ccb.services.weather</code> | 查询当前天气与预报，或覆盖温湿度和风力 | 21 | [<code>CcbWeatherApi</code>](#ccbweatherapi) |
| <code>ccb.services.wounds</code> | 查询、增删伤口并保存或恢复热损伤快照 | 11 | [<code>CcbPlatformWoundsApi</code>](#ccbplatformwoundsapi) |
| <code>ccb.services.world</code> | 刷物品、查视线、光亮、场强、车辆与地形区域 | 25 | [<code>CcbWorldApi</code>](#ccbworldapi) |
| <code>ccb.services.zones</code> | 创建、移动、开关或删除地图功能区域 | 12 | [<code>CcbZonesApi</code>](#ccbzonesapi) |
| <code>ccb.services.gameplay</code> | 按分类访问游戏字符串、Mod、环境与选项查询 | 0 | [<code>CcbPlatformGameplayApi</code>](#ccbplatformgameplayapi) |
| <code>ccb.services.equipment</code> | 手持武器、穿戴或脱下装备并收起武器 | 4 | [<code>CcbEquipmentApi</code>](#ccbequipmentapi) |

## `ccb.services` 顶层快捷函数 (22)

<code>ccb.services.activity_snapshot</code>, <code>ccb.services.bionics_snapshot</code>, <code>ccb.services.character_snapshot</code>, <code>ccb.services.current_tile_snapshot</code>, <code>ccb.services.diagnostic</code>, <code>ccb.services.effects_snapshot</code>, <code>ccb.services.equipment_snapshot</code>, <code>ccb.services.format</code>, <code>ccb.services.inventory_snapshot</code>, <code>ccb.services.item_contents_snapshot</code>, <code>ccb.services.message</code>, <code>ccb.services.missions_snapshot</code>, <code>ccb.services.movement_modes_snapshot</code>, <code>ccb.services.mutations_snapshot</code>, <code>ccb.services.nearby_creatures_snapshot</code>, <code>ccb.services.skills_snapshot</code>, <code>ccb.services.time_snapshot</code>, <code>ccb.services.translate</code>, <code>ccb.services.translate_plural</code>, <code>ccb.services.turn</code>, <code>ccb.services.turn_native_int</code>, <code>ccb.services.weather_snapshot</code>

## 类型与函数详情

### CcbPlatformServices

<!-- ccb-lua-class:CcbPlatformServices -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16427</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16427)

日常玩法操作总入口：包含 68 个分类子模块和 22 个快捷函数，覆盖角色、物品、地图、任务、天气、太空等常用操作。

**字段 (68):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>lore</code> | <code>CcbPlatformLoreApi</code> | 字段：设置或读取「背景故事」。 |
| <code>native_events</code> | <code>CcbPlatformNativeEventsApi</code> | 字段：设置或读取「原生事件」。 |
| <code>snippets</code> | <code>CcbPlatformSnippetsApi</code> | 字段：设置或读取「文本片段」。 |
| <code>text</code> | <code>CcbPlatformTextApi</code> | 字段：设置或读取「文本」。 |
| <code>tileset</code> | <code>CcbPlatformTilesetApi</code> | 字段：设置或读取「贴图集」。 |
| <code>achievements</code> | <code>CcbPlatformAchievementsApi</code> | 字段：设置或读取「成就」。 |
| <code>activities</code> | <code>CcbPlatformActivitiesApi</code> | 字段：设置或读取「活动」。 |
| <code>addictions</code> | <code>CcbAddictionsApi</code> | 字段：设置或读取「成瘾」。 |
| <code>bionics</code> | <code>CcbPlatformBionicsApi</code> | 字段：设置或读取「仿生插件」。 |
| <code>camps</code> | <code>CcbCampsApi</code> | 字段：设置或读取「营地」。 |
| <code>characters</code> | <code>CcbCharactersApi</code> | 字段：设置或读取「角色」。 |
| <code>constants</code> | <code>CcbConstantsApi</code> | 字段：设置或读取「常量」。 |
| <code>coords</code> | <code>CcbCoordsApi</code> | 字段：设置或读取「坐标」。 |
| <code>crafting</code> | <code>CcbCraftingApi</code> | 字段：设置或读取「制作」。 |
| <code>creatures</code> | <code>CcbCreaturesApi</code> | 字段：设置或读取「生物」。 |
| <code>effects</code> | <code>CcbEffectsApi</code> | 字段：设置或读取「状态效果」。 |
| <code>enums</code> | <code>CcbEnumsApi</code> | 字段：设置或读取「枚举」。 |
| <code>factions</code> | <code>CcbFactionsApi</code> | 字段：设置或读取「派系」。 |
| <code>followers</code> | <code>CcbFollowersApi</code> | 字段：设置或读取「随从」。 |
| <code>handles</code> | <code>CcbHandlesApi</code> | 字段：设置或读取「句柄」。 |
| <code>interaction</code> | <code>CcbPlatformInteractionApi</code> | 字段：设置或读取「交互」。 |
| <code>hordes</code> | <code>CcbHordesApi</code> | 字段：设置或读取「尸潮」。 |
| <code>inventory</code> | <code>CcbPlatformInventoryApi</code> | 字段：设置或读取「背包」。 |
| <code>items</code> | <code>CcbItemsApi</code> | 当前页返回的结果数组。 |
| <code>item_categories</code> | <code>CcbItemCategoriesApi</code> | 字段：设置或读取「物品分类」。 |
| <code>martial_arts</code> | <code>CcbPlatformMartialArtsApi</code> | 字段：设置或读取「武术 arts」。 |
| <code>messages</code> | <code>CcbPlatformMessagesApi</code> | 字段：设置或读取「消息」。 |
| <code>missions</code> | <code>CcbMissionsApi</code> | 字段：设置或读取「任务」。 |
| <code>mods</code> | <code>CcbModsApi</code> | 字段：设置或读取「Mod」。 |
| <code>morale</code> | <code>CcbPlatformMoraleApi</code> | 字段：设置或读取「士气」。 |
| <code>mapgen</code> | <code>CcbMapgenApi</code> | 字段：设置或读取「地图生成」。 |
| <code>map</code> | <code>CcbMapApi</code> | 字段：设置或读取「地图」。 |
| <code>mutations</code> | <code>CcbMutationsApi</code> | 字段：设置或读取「突变」。 |
| <code>needs</code> | <code>CcbNeedsApi</code> | 字段：设置或读取「生理需求」。 |
| <code>npcs</code> | <code>CcbNpcsApi</code> | 字段：设置或读取「NPC」。 |
| <code>options</code> | <code>CcbOptionsApi</code> | 字段：设置或读取「选项」。 |
| <code>overmap</code> | <code>CcbOvermapApi</code> | 字段：设置或读取「大地图」。 |
| <code>proficiencies</code> | <code>CcbProficienciesApi</code> | 字段：设置或读取「专长」。 |
| <code>progression</code> | <code>CcbPlatformProgressionApi</code> | 字段：设置或读取「进度」。 |
| <code>random</code> | <code>CcbPlatformRandomApi</code> | 字段：设置或读取「随机」。 |
| <code>recipes</code> | <code>CcbPlatformRecipesApi</code> | 字段：设置或读取「配方」。 |
| <code>relocation</code> | <code>CcbRelocationApi</code> | 字段：设置或读取「relocation」。 |
| <code>requirements</code> | <code>CcbRequirementsApi</code> | 字段：设置或读取「材料需求」。 |
| <code>registry</code> | <code>CcbRegistryApi</code> | 字段：设置或读取「注册表」。 |
| <code>safety</code> | <code>CcbSafetyApi</code> | 字段：设置或读取「安全」。 |
| <code>serde</code> | <code>CcbSerdeApi</code> | 字段：设置或读取「序列化」。 |
| <code>skills</code> | <code>CcbSkillsApi</code> | 字段：设置或读取「技能」。 |
| <code>sound</code> | <code>CcbPlatformSoundApi</code> | 字段：设置或读取「音效」。 |
| <code>space</code> | <code>CcbSpaceApi</code> | 字段：设置或读取「空间」。 |
| <code>monsters</code> | <code>CcbMonstersApi</code> | 字段：设置或读取「怪物」。 |
| <code>spawns</code> | <code>CcbSpawnsApi</code> | 字段：设置或读取「刷怪」。 |
| <code>spells</code> | <code>CcbSpellsApi</code> | 字段：设置或读取「法术」。 |
| <code>statistics</code> | <code>CcbStatisticsApi</code> | 字段：设置或读取「统计」。 |
| <code>targeting</code> | <code>CcbTargetingApi</code> | 字段：设置或读取「targeting」。 |
| <code>time</code> | <code>CcbTimeApi</code> | 字段：设置或读取「时间」。 |
| <code>trade</code> | <code>CcbTradeApi</code> | 字段：设置或读取「交易」。 |
| <code>types</code> | <code>CcbTypesApi</code> | 字段：设置或读取「类型」。 |
| <code>units</code> | <code>CcbUnitsApi</code> | 字段：设置或读取「单位」。 |
| <code>variables</code> | <code>CcbVariablesApi</code> | 字段：设置或读取「变量」。 |
| <code>vehicles</code> | <code>CcbVehiclesApi</code> | 字段：设置或读取「载具」。 |
| <code>vitamins</code> | <code>CcbVitaminsApi</code> | 字段：设置或读取「维生素」。 |
| <code>environment_models</code> | <code>CcbEnvironmentModelsApi</code> | 字段：设置或读取「环境 models」。 |
| <code>weather</code> | <code>CcbWeatherApi</code> | 字段：设置或读取「天气」。 |
| <code>wounds</code> | <code>CcbPlatformWoundsApi</code> | 字段：设置或读取「伤口」。 |
| <code>world</code> | <code>CcbWorldApi</code> | 字段：设置或读取「世界」。 |
| <code>zones</code> | <code>CcbZonesApi</code> | 字段：设置或读取「区域」。 |
| <code>gameplay</code> | <code>CcbPlatformGameplayApi</code> | 字段：设置或读取「gameplay」。 |
| <code>equipment</code> | <code>CcbEquipmentApi</code> | 字段：设置或读取「装备」。 |

**函数与方法 (22):**

<!-- ccb-lua-function:CcbPlatformServices.activity_snapshot -->
#### `ccb.services.activity_snapshot(character, limit)` {#ccbplatformservices-activity_snapshot}

读取「活动」快照。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `limit`（`integer`，可选）：数值配置：「上限」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformServices.bionics_snapshot -->
#### `ccb.services.bionics_snapshot(character, limit)` {#ccbplatformservices-bionics_snapshot}

读取「仿生插件」快照。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `limit`（`integer`，可选）：数值配置：「上限」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformServices.character_snapshot -->
#### `ccb.services.character_snapshot(character)` {#ccbplatformservices-character_snapshot}

一次读取角色的基础状态快照（名称、血量等）。

- **参数**
    - `character`（`GameHandle`，**必填**）：角色 `GameHandle`。
- **返回值**
    - 返回 `CcbResult`，`ok == true` 时从 `value` 读取快照。

<!-- ccb-lua-function:CcbPlatformServices.current_tile_snapshot -->
#### `ccb.services.current_tile_snapshot(character, field_limit)` {#ccbplatformservices-current_tile_snapshot}

读取「当前方格」快照。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `field_limit`（`integer`，可选）：数值配置：「场上限」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformServices.diagnostic -->
#### `ccb.services.diagnostic(text)` {#ccbplatformservices-diagnostic}

向游戏调试日志写入一条开发者诊断消息（不会改动游戏状态）。

- **参数**
    - `text`（`string`，**必填**）：要记录的诊断文本。
- **返回值**
    - 无返回值。

<!-- ccb-lua-function:CcbPlatformServices.effects_snapshot -->
#### `ccb.services.effects_snapshot(character, limit)` {#ccbplatformservices-effects_snapshot}

读取「状态效果」快照。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `limit`（`integer`，可选）：数值配置：「上限」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformServices.equipment_snapshot -->
#### `ccb.services.equipment_snapshot(character, limit)` {#ccbplatformservices-equipment_snapshot}

读取「装备」快照。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `limit`（`integer`，可选）：数值配置：「上限」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformServices.format -->
#### `ccb.services.format(text, arguments)` {#ccbplatformservices-format}

使用游戏原生占位符语法（支持 `%1$s` 等位置参数）拼接文本。

- **参数**
    - `text`（`string`，**必填**）：带占位符的模板字符串（可先经 `translate` 翻译）。
    - `arguments`（`(string|number|boolean)[]`，**必填**）：按顺序填入占位符的值数组（字符串、数字或布尔值）。
- **返回值**
    - 返回格式化后的字符串。

<!-- ccb-lua-function:CcbPlatformServices.inventory_snapshot -->
#### `ccb.services.inventory_snapshot(character, limit)` {#ccbplatformservices-inventory_snapshot}

一次读取角色背包里的物品摘要列表。

- **参数**
    - `limit`（`integer`，可选）：可选的最大返回条数上限。
    - `character`（`GameHandle`，**必填**）：角色 `GameHandle`。
    - `limit`（`integer`，可选）：可选的最大返回条数上限。
- **返回值**
    - 返回 `CcbResult`，`ok == true` 时从 `value` 读取物品清单。

<!-- ccb-lua-function:CcbPlatformServices.item_contents_snapshot -->
#### `ccb.services.item_contents_snapshot(character, item_handle, offset, limit)` {#ccbplatformservices-item_contents_snapshot}

读取「物品内容」快照。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `item_handle`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「物品临时句柄」。
    - `offset`（`integer`，可选）：数值配置：「偏移」。
    - `limit`（`integer`，可选）：数值配置：「上限」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformServices.message -->
#### `ccb.services.message(text)` {#ccbplatformservices-message}

在游戏底部消息栏显示一条普通提示文字。

- **参数**
    - `text`（**必填**）：要显示的字符串内容。
- **返回值**
    - 无返回值（仅写入消息栏）。
- **常见用法**（向消息栏发一条提示）

  ```lua
  local ccb = require("ccb")
  ccb.services.message("欢迎回来！现在是第 " .. tostring(ccb.services.turn()) .. " 回合。")
  ```

<!-- ccb-lua-function:CcbPlatformServices.missions_snapshot -->
#### `ccb.services.missions_snapshot(character, limit)` {#ccbplatformservices-missions_snapshot}

读取「任务」快照。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `limit`（`integer`，可选）：数值配置：「上限」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformServices.movement_modes_snapshot -->
#### `ccb.services.movement_modes_snapshot(character)` {#ccbplatformservices-movement_modes_snapshot}

读取「移动模式」快照。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformServices.mutations_snapshot -->
#### `ccb.services.mutations_snapshot(character, limit)` {#ccbplatformservices-mutations_snapshot}

读取「突变」快照。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `limit`（`integer`，可选）：数值配置：「上限」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformServices.nearby_creatures_snapshot -->
#### `ccb.services.nearby_creatures_snapshot(character, radius, limit)` {#ccbplatformservices-nearby_creatures_snapshot}

读取「附近生物」快照。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `radius`（`integer`，可选）：数值配置：「半径」。
    - `limit`（`integer`，可选）：数值配置：「上限」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformServices.skills_snapshot -->
#### `ccb.services.skills_snapshot(character, limit)` {#ccbplatformservices-skills_snapshot}

读取「技能」快照。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `limit`（`integer`，可选）：数值配置：「上限」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformServices.time_snapshot -->
#### `ccb.services.time_snapshot()` {#ccbplatformservices-time_snapshot}

读取当前时间、日出日落和午夜节点快照。

- **参数**
    - 无需传参
- **返回值**
    - 返回 `CcbTimeSnapshot` 表。

<!-- ccb-lua-function:CcbPlatformServices.translate -->
#### `ccb.services.translate(text, context)` {#ccbplatformservices-translate}

把源文本交给当前语言的翻译系统查找译文。

- **参数**
    - `text`（`string`，**必填**）：源语言文本。
    - `context`（`string`，可选）：可选的翻译语境提示。
- **返回值**
    - 返回翻译后的字符串（没有译文时返回原文）。
- **常见用法**（翻译并带占位符格式化文本）

  ```lua
  local ccb = require("ccb")
  local text = ccb.services.translate("Charge complete")
  ```

<!-- ccb-lua-function:CcbPlatformServices.translate_plural -->
#### `ccb.services.translate_plural(singular, plural, count, context)` {#ccbplatformservices-translate_plural}

按数量 `count` 选择合适的单复数译文。

- **参数**
    - `singular`（`string`，**必填**）：单数源文本。
    - `plural`（`string`，**必填**）：复数源文本。
    - `count`（`integer`，**必填**）：决定单复数的数量整数。
    - `context`（`string`，可选）：可选的翻译语境提示。
- **返回值**
    - 返回翻译后的字符串。

<!-- ccb-lua-function:CcbPlatformServices.turn -->
#### `ccb.services.turn()` {#ccbplatformservices-turn}

读取游戏当前经过的总回合数。

- **参数**
    - 无需传参
- **返回值**
    - 返回当前回合整数。
- **常见用法**（读取当前回合数）

  ```lua
  local ccb = require("ccb")
  local now = ccb.services.turn()
  ```

<!-- ccb-lua-function:CcbPlatformServices.turn_native_int -->
#### `ccb.services.turn_native_int()` {#ccbplatformservices-turn_native_int}

以原生整数口径读取当前总回合数（一般日常脚本直接用 `turn()` 即可）。

- **参数**
    - 无需传参
- **返回值**
    - 返回当前回合整数。

<!-- ccb-lua-function:CcbPlatformServices.weather_snapshot -->
#### `ccb.services.weather_snapshot()` {#ccbplatformservices-weather_snapshot}

读取当前天气、温度与风力风向快照。

- **参数**
    - 无需传参
- **返回值**
    - 返回 `CcbWeatherSnapshot` 表。

### CampBlueprintNeeds

<!-- ccb-lua-class:CampBlueprintNeeds -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2039</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2039)

与「营地蓝图生理需求」相关的平台数据结构。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>duration_moves?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「时长耗时」。 |
| <code>skills?</code> | <code>table&lt;string, integer&gt;</code> | 映射配置表（可选）：设置或读取「技能」。 |
| <code>components?</code> | <code>RecipeComponentAlternative[][]</code> | 列表数组（可选）：设置或读取「材料」。 |
| <code>tools?</code> | <code>RecipeToolAlternative[][]</code> | 列表数组（可选）：设置或读取「工具」。 |
| <code>qualities?</code> | <code>RequirementQualityAlternative[][]</code> | 列表数组（可选）：设置或读取「qualities」。 |

### CampBlueprintOptions

<!-- ccb-lua-class:CampBlueprintOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2046</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2046)

配置「营地蓝图」时传入的选项表。

**字段 (9):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>update</code> | <code>string</code> | 文本或 ID：设置或读取「更新」。 |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | 显示名称（或稳定名称）。 |
| <code>resources?</code> | <code>string[]</code> | 列表数组（可选）：设置或读取「resources」。 |
| <code>provides?</code> | <code>CampBlueprintToken[]</code> | 列表数组（可选）：设置或读取「provides」。 |
| <code>requires?</code> | <code>CampBlueprintToken[]</code> | 列表数组（可选）：设置或读取「需要」。 |
| <code>excludes?</code> | <code>CampBlueprintToken[]</code> | 列表数组（可选）：设置或读取「excludes」。 |
| <code>parameter_labels?</code> | <code>table&lt;string, table&lt;string, string&#124;LocalizedText&gt;&gt;</code> | 可翻译文本（可选）：设置或读取「parameter labels」。 |
| <code>needs?</code> | <code>CampBlueprintNeeds</code> | 字段（可选）：设置或读取「生理需求」。 |
| <code>check_needs?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「检查生理需求」。 |

### CampBlueprintToken

<!-- ccb-lua-class:CampBlueprintToken -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2035</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2035)

与「营地蓝图令牌」相关的平台数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>amount?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「数量」。 |

### CampExpansionToken

<!-- ccb-lua-class:CampExpansionToken -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14138</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14138)

与「营地扩建令牌」相关的平台数据结构。

**字段 (8):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>expansion_id</code> | <code>integer</code> | 数值配置：设置或读取「扩建 ID」。 |
| <code>identity_generation</code> | <code>integer</code> | 数值配置：设置或读取「identity 世代」。 |
| <code>runtime_generation</code> | <code>integer</code> | 数值配置：设置或读取「运行时世代」。 |
| <code>world_generation</code> | <code>integer</code> | 数值配置：设置或读取「世界世代」。 |
| <code>camp_stable_id</code> | <code>integer</code> | 数值配置：设置或读取「营地 stable ID」。 |
| <code>camp_identity_generation</code> | <code>integer</code> | 数值配置：设置或读取「营地 identity 世代」。 |
| <code>owner_faction</code> | <code>string</code> | 文本或 ID：设置或读取「所属方派系」。 |
| <code>is_valid</code> | <code>fun(self: CampExpansionToken): boolean</code> | 回调函数：设置或读取「是否是否有效」。 |

### CampMigrationOptions

<!-- ccb-lua-class:CampMigrationOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:8093</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L8093)

配置「营地迁移」时传入的选项表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>terrain</code> | <code>string</code> | 文本或 ID：设置或读取「地形」。 |
| <code>name</code> | <code>string&#124;LocalizedText</code> | 显示名称（或稳定名称）。 |
| <code>faction</code> | <code>string</code> | 文本或 ID：设置或读取「派系」。 |

### CampTaskToken

<!-- ccb-lua-class:CampTaskToken -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14273</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14273)

与「营地任务令牌」相关的平台数据结构。

**字段 (11):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>task_id</code> | <code>integer</code> | 数值配置：设置或读取「任务 ID」。 |
| <code>identity_generation</code> | <code>integer</code> | 数值配置：设置或读取「identity 世代」。 |
| <code>runtime_generation</code> | <code>integer</code> | 数值配置：设置或读取「运行时世代」。 |
| <code>world_generation</code> | <code>integer</code> | 数值配置：设置或读取「世界世代」。 |
| <code>camp_stable_id</code> | <code>integer</code> | 数值配置：设置或读取「营地 stable ID」。 |
| <code>camp_identity_generation</code> | <code>integer</code> | 数值配置：设置或读取「营地 identity 世代」。 |
| <code>manager_stable_id</code> | <code>integer</code> | 数值配置：设置或读取「manager stable ID」。 |
| <code>worker_stable_id</code> | <code>integer</code> | 数值配置：设置或读取「worker stable ID」。 |
| <code>manager_identity_generation</code> | <code>integer</code> | 数值配置：设置或读取「manager identity 世代」。 |
| <code>worker_identity_generation</code> | <code>integer</code> | 数值配置：设置或读取「worker identity 世代」。 |
| <code>is_valid</code> | <code>fun(self: CampTaskToken): boolean</code> | 回调函数：设置或读取「是否是否有效」。 |

### CcbAchievementQueryOptions

<!-- ccb-lua-class:CcbAchievementQueryOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18708</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18708)

用于描述「成就查询选项」的平台接口或数据结构。

**字段 (7):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「偏移」。 |
| <code>limit?</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>query?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「查询」。 |
| <code>conduct?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「行为准则」。 |
| <code>manually_given?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「manually given」。 |
| <code>completion?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「completion」。 |
| <code>valid?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「是否有效」。 |

### CcbAchievementsApi

<!-- ccb-lua-class:CcbAchievementsApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18717</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18717)

与「成就」相关的服务接口集合。

**函数与方法 (7):**

<!-- ccb-lua-function:CcbAchievementsApi.definition -->
#### `CcbAchievementsApi.definition(id)` {#ccbachievementsapi-definition}

执行「定义」操作。

- **参数**
    - `id`（`GameId`，**必填**）：强类型游戏 ID：「ID」。
- **返回值**
    - `table`：映射配置表。

<!-- ccb-lua-function:CcbAchievementsApi.definitions -->
#### `CcbAchievementsApi.definitions(options)` {#ccbachievementsapi-definitions}

执行「定义」操作。

- **参数**
    - `options`（`CcbAchievementQueryOptions`，可选）：字段：「选项」。
- **返回值**
    - `table`：映射配置表。

<!-- ccb-lua-function:CcbAchievementsApi.get -->
#### `CcbAchievementsApi.get(id)` {#ccbachievementsapi-get}

执行「读取」操作。

- **参数**
    - `id`（`GameId`，**必填**）：强类型游戏 ID：「ID」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbAchievementsApi.list -->
#### `CcbAchievementsApi.list(options)` {#ccbachievementsapi-list}

列出当前条目。

- **参数**
    - `options`（`CcbAchievementQueryOptions`，可选）：字段：「选项」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbAchievementsApi.report -->
#### `CcbAchievementsApi.report(id, completion)` {#ccbachievementsapi-report}

执行「report」操作。

- **参数**
    - `id`（`GameId`，**必填**）：强类型游戏 ID：「ID」。
    - `completion`（`string`，**必填**）：文本或 ID：「completion」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbAchievementsApi.reset -->
#### `CcbAchievementsApi.reset(id)` {#ccbachievementsapi-reset}

执行「重置」操作。

- **参数**
    - `id`（`GameId`，**必填**）：强类型游戏 ID：「ID」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbAchievementsApi.set_enabled -->
#### `CcbAchievementsApi.set_enabled(enabled)` {#ccbachievementsapi-set_enabled}

设置「已启用」。

- **参数**
    - `enabled`（`boolean`，**必填**）：布尔开关：「已启用」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

### CcbAddictionQueryOptions

<!-- ccb-lua-class:CcbAddictionQueryOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16220</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16220)

用于描述「成瘾查询选项」的平台接口或数据结构。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「偏移」。 |
| <code>limit?</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>query?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「查询」。 |

### CcbAddictionSetAdjustments

<!-- ccb-lua-class:CcbAddictionSetAdjustments -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16225</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16225)

用于描述「成瘾设置调整」的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>intensity?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「强度」。 |
| <code>sated?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「sated」。 |

### CcbAddictionsApi

<!-- ccb-lua-class:CcbAddictionsApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16229</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16229)

与「成瘾」相关的服务接口集合。

**函数与方法 (8):**

<!-- ccb-lua-function:CcbAddictionsApi.definition -->
#### `CcbAddictionsApi.definition(id)` {#ccbaddictionsapi-definition}

执行「定义」操作。

- **参数**
    - `id`（`GameId`，**必填**）：强类型游戏 ID：「ID」。
- **返回值**
    - `table`：映射配置表。

<!-- ccb-lua-function:CcbAddictionsApi.definitions -->
#### `CcbAddictionsApi.definitions(options)` {#ccbaddictionsapi-definitions}

执行「定义」操作。

- **参数**
    - `options`（`CcbAddictionQueryOptions`，可选）：字段：「选项」。
- **返回值**
    - `table`：映射配置表。

<!-- ccb-lua-function:CcbAddictionsApi.expose -->
#### `CcbAddictionsApi.expose(character, id, strength)` {#ccbaddictionsapi-expose}

执行「expose」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `id`（`GameId`，**必填**）：强类型游戏 ID：「ID」。
    - `strength`（`integer`，**必填**）：数值配置：「强度」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbAddictionsApi.get -->
#### `CcbAddictionsApi.get(character, id)` {#ccbaddictionsapi-get}

执行「读取」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `id`（`GameId`，**必填**）：强类型游戏 ID：「ID」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbAddictionsApi.list -->
#### `CcbAddictionsApi.list(character, options)` {#ccbaddictionsapi-list}

列出当前条目。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `options`（`CcbAddictionQueryOptions`，可选）：字段：「选项」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbAddictionsApi.remove -->
#### `CcbAddictionsApi.remove(character, id)` {#ccbaddictionsapi-remove}

执行「移除」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `id`（`GameId`，**必填**）：强类型游戏 ID：「ID」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbAddictionsApi.run_effect -->
#### `CcbAddictionsApi.run_effect(character, id)` {#ccbaddictionsapi-run_effect}

执行「运行状态效果」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `id`（`GameId`，**必填**）：强类型游戏 ID：「ID」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbAddictionsApi.set -->
#### `CcbAddictionsApi.set(character, id, adjustments)` {#ccbaddictionsapi-set}

执行「设置」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `id`（`GameId`，**必填**）：强类型游戏 ID：「ID」。
    - `adjustments`（`CcbAddictionSetAdjustments`，**必填**）：字段：「调整」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

### CcbAvatarTeleportOptions

<!-- ccb-lua-class:CcbAvatarTeleportOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15347</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15347)

用于描述「主角 teleport 选项」的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>force?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「强制」。 |
| <code>force_safe?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「强制安全」。 |

### CcbAvatarTeleportResult

<!-- ccb-lua-class:CcbAvatarTeleportResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15359</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15359) · **继承:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

用于描述「主角 teleport 结果」的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>value?</code> | <code>CcbAvatarTeleportValue</code> | 操作成功时返回的具体结果数据。 |
| <code>error?</code> | <code>CcbPlatformResultError</code> | 操作失败时的错误信息表（含 `code` 和 `message`）。 |

### CcbAvatarTeleportValue

<!-- ccb-lua-class:CcbAvatarTeleportValue -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15351</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15351)

用于描述「主角 teleport 值」的平台接口或数据结构。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>accepted</code> | <code>boolean</code> | 布尔开关：设置或读取「accepted」。 |
| <code>changed</code> | <code>boolean</code> | 布尔开关：设置或读取「变更」。 |
| <code>scope</code> | <code>&#x27;avatar&#x27;</code> | 选项取值：设置或读取「作用域」。 |
| <code>handle</code> | <code>GameHandle</code> | 临时引用编号（`GameHandle`）：设置或读取「临时句柄」。 |
| <code>position</code> | <code>TripointCoord</code> | 三维地图坐标：设置或读取「坐标」。 |
| <code>overmap_terrain</code> | <code>TripointCoord</code> | 三维地图坐标：设置或读取「大地图地形」。 |

### CcbBionicConfigureOptions

<!-- ccb-lua-class:CcbBionicConfigureOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19674</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19674)

用于描述「仿生插件 configure 选项」的平台接口或数据结构。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>auto_shutdown?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「自动 shutdown」。 |
| <code>safe_fuel_threshold?</code> | <code>number</code> | 数值配置（可选）：设置或读取「安全燃料阈值」。 |
| <code>show_sprite?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「show 贴图」。 |

### CcbBionicDefinition

<!-- ccb-lua-class:CcbBionicDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19048</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19048)

用于描述「仿生插件定义」的平台接口或数据结构。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>name</code> | <code>string</code> | 显示名称（或稳定名称）。 |

### CcbBionicDefinitionQueryOptions

<!-- ccb-lua-class:CcbBionicDefinitionQueryOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19669</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19669)

用于描述「仿生插件定义查询选项」的平台接口或数据结构。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「偏移」。 |
| <code>limit?</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>query?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「查询」。 |

### CcbBionicsApi

<!-- ccb-lua-class:CcbBionicsApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19051</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19051)

与「仿生插件」相关的服务接口集合。

**函数与方法 (5):**

<!-- ccb-lua-function:CcbBionicsApi.definition -->
#### `CcbBionicsApi.definition(bionic)` {#ccbbionicsapi-definition}

执行「定义」操作。

- **参数**
    - `bionic`（`GameId`，**必填**）：强类型游戏 ID：「仿生插件」。
- **返回值**
    - `CcbBionicDefinition`：字段。

<!-- ccb-lua-function:CcbBionicsApi.grant -->
#### `CcbBionicsApi.grant(character, bionic)` {#ccbbionicsapi-grant}

执行「授予」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `bionic`（`GameId`，**必填**）：强类型游戏 ID：「仿生插件」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbBionicsApi.has -->
#### `CcbBionicsApi.has(character, bionic)` {#ccbbionicsapi-has}

执行「是否拥有」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `bionic`（`GameId`，**必填**）：强类型游戏 ID：「仿生插件」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbBionicsApi.remove_type -->
#### `CcbBionicsApi.remove_type(character, bionic)` {#ccbbionicsapi-remove_type}

移除或清除「类型」。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `bionic`（`GameId`，**必填**）：强类型游戏 ID：「仿生插件」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbBionicsApi.summary -->
#### `CcbBionicsApi.summary(character)` {#ccbbionicsapi-summary}

执行「summary」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

### CcbBodyPartIdResult

<!-- ccb-lua-class:CcbBodyPartIdResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14578</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14578) · **继承:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

用于描述「身体部件 ID 结果」的平台接口或数据结构。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>value</code> | <code>GameId&#124;nil</code> | 操作成功时返回的具体结果数据。 |

### CcbBodyPartsResult

<!-- ccb-lua-class:CcbBodyPartsResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14581</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14581) · **继承:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

用于描述「身体部件结果」的平台接口或数据结构。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>value</code> | <code>GameId[]&#124;nil</code> | 操作成功时返回的具体结果数据。 |

### CcbBoundedItemList

<!-- ccb-lua-class:CcbBoundedItemList -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:20480</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20480)

用于描述「bounded 物品列表」的平台接口或数据结构。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>items</code> | <code>table</code> | 当前页返回的结果数组。 |
| <code>total</code> | <code>integer</code> | 匹配条件的总条目数。 |
| <code>returned</code> | <code>integer</code> | 当前这一页实际返回的条目数。 |
| <code>limit</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>truncated</code> | <code>boolean</code> | 结果是否因超过上限而被截断。 |

### CcbCampCreateOptions

<!-- ccb-lua-class:CcbCampCreateOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14517</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14517)

用于描述「营地创建选项」的平台接口或数据结构。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>type</code> | <code>string</code> | 文本或 ID：设置或读取「类型」。 |

### CcbCampExpansionDirection

<!-- ccb-lua-class:CcbCampExpansionDirection -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14402</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14402)

用于描述「营地扩建方向」的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>x</code> | <code>integer</code> | 横坐标。 |
| <code>y</code> | <code>integer</code> | 纵坐标。 |

### CcbCampExpansionPage

<!-- ccb-lua-class:CcbCampExpansionPage -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14423</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14423)

用于描述「营地扩建分页」的平台接口或数据结构。

**字段 (8):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>camp</code> | <code>GameHandle</code> | 临时引用编号（`GameHandle`）：设置或读取「营地」。 |
| <code>items</code> | <code>CcbCampExpansionSnapshot[]</code> | 当前页返回的结果数组。 |
| <code>total</code> | <code>integer</code> | 匹配条件的总条目数。 |
| <code>offset</code> | <code>integer</code> | 数值配置：设置或读取「偏移」。 |
| <code>limit</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>returned</code> | <code>integer</code> | 当前这一页实际返回的条目数。 |
| <code>complete</code> | <code>boolean</code> | 布尔开关：设置或读取「完成」。 |
| <code>truncated</code> | <code>boolean</code> | 结果是否因超过上限而被截断。 |

### CcbCampExpansionPageOptions

<!-- ccb-lua-class:CcbCampExpansionPageOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14419</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14419)

用于描述「营地扩建分页选项」的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「偏移」。 |
| <code>limit?</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |

### CcbCampExpansionSnapshot

<!-- ccb-lua-class:CcbCampExpansionSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14406</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14406)

用于描述「营地扩建快照」的平台接口或数据结构。

**字段 (11):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>token</code> | <code>CampExpansionToken</code> | 字段：设置或读取「令牌」。 |
| <code>expansion_id</code> | <code>integer</code> | 数值配置：设置或读取「扩建 ID」。 |
| <code>identity_generation</code> | <code>integer</code> | 数值配置：设置或读取「identity 世代」。 |
| <code>camp</code> | <code>GameHandle</code> | 临时引用编号（`GameHandle`）：设置或读取「营地」。 |
| <code>camp_stable_id</code> | <code>integer</code> | 数值配置：设置或读取「营地 stable ID」。 |
| <code>direction</code> | <code>CcbCampExpansionDirection</code> | 字段：设置或读取「方向」。 |
| <code>position</code> | <code>TripointCoord</code> | 三维地图坐标：设置或读取「坐标」。 |
| <code>type</code> | <code>string</code> | 文本或 ID：设置或读取「类型」。 |
| <code>name</code> | <code>string</code> | 显示名称（或稳定名称）。 |
| <code>owner?</code> | <code>GameId</code> | 强类型游戏 ID（可选）：设置或读取「所属方」。 |
| <code>work_in_progress</code> | <code>boolean</code> | 布尔开关：设置或读取「work 内进度」。 |

### CcbCampExpansionsApi

<!-- ccb-lua-class:CcbCampExpansionsApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14433</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14433)

与「营地 expansions」相关的服务接口集合。

**函数与方法 (4):**

<!-- ccb-lua-function:CcbCampExpansionsApi.create -->
#### `CcbCampExpansionsApi.create(camp, manager, position, type, name)` {#ccbcampexpansionsapi-create}

执行「创建」操作。

- **参数**
    - `camp`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「营地」。
    - `manager`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「manager」。
    - `position`（`TripointCoord`，**必填**）：三维地图坐标：「坐标」。
    - `type`（`string`，**必填**）：文本或 ID：「类型」。
    - `name`（`string`，**必填**）：文本或 ID：「名称」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCampExpansionsApi.get -->
#### `CcbCampExpansionsApi.get(camp, manager, token)` {#ccbcampexpansionsapi-get}

执行「读取」操作。

- **参数**
    - `camp`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「营地」。
    - `manager`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「manager」。
    - `token`（`CampExpansionToken`，**必填**）：字段：「令牌」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCampExpansionsApi.list -->
#### `CcbCampExpansionsApi.list(camp, manager, options)` {#ccbcampexpansionsapi-list}

列出当前条目。

- **参数**
    - `camp`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「营地」。
    - `manager`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「manager」。
    - `options`（`CcbCampExpansionPageOptions`，可选）：字段：「选项」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCampExpansionsApi.remove -->
#### `CcbCampExpansionsApi.remove(camp, manager, token)` {#ccbcampexpansionsapi-remove}

执行「移除」操作。

- **参数**
    - `camp`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「营地」。
    - `manager`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「manager」。
    - `token`（`CampExpansionToken`，**必填**）：字段：「令牌」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

### CcbCampFoodApi

<!-- ccb-lua-class:CcbCampFoodApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14123</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14123)

与「营地食物」相关的服务接口集合。

**函数与方法 (2):**

<!-- ccb-lua-function:CcbCampFoodApi.add -->
#### `CcbCampFoodApi.add(camp, manager, kcal)` {#ccbcampfoodapi-add}

执行「添加」操作。

- **参数**
    - `camp`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「营地」。
    - `manager`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「manager」。
    - `kcal`（`integer`，**必填**）：数值配置：「kcal」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCampFoodApi.consume -->
#### `CcbCampFoodApi.consume(camp, manager, kcal)` {#ccbcampfoodapi-consume}

执行「消耗」操作。

- **参数**
    - `camp`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「营地」。
    - `manager`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「manager」。
    - `kcal`（`integer`，**必填**）：数值配置：「kcal」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

### CcbCampFoodMutation

<!-- ccb-lua-class:CcbCampFoodMutation -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14114</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14114)

用于描述「营地食物突变」的平台接口或数据结构。

**字段 (7):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>camp</code> | <code>GameHandle</code> | 临时引用编号（`GameHandle`）：设置或读取「营地」。 |
| <code>before_kcal</code> | <code>integer</code> | 数值配置：设置或读取「之前 kcal」。 |
| <code>after_kcal</code> | <code>integer</code> | 数值配置：设置或读取「之后 kcal」。 |
| <code>amount_kcal</code> | <code>integer</code> | 数值配置：设置或读取「数量 kcal」。 |
| <code>added</code> | <code>boolean</code> | 布尔开关：设置或读取「added」。 |
| <code>consumed</code> | <code>boolean</code> | 布尔开关：设置或读取「consumed」。 |
| <code>changed</code> | <code>boolean</code> | 布尔开关：设置或读取「变更」。 |

### CcbCampFoodSnapshot

<!-- ccb-lua-class:CcbCampFoodSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14069</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14069)

用于描述「营地食物快照」的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>kcal</code> | <code>integer</code> | 数值配置：设置或读取「kcal」。 |
| <code>consumes_food</code> | <code>boolean</code> | 布尔开关：设置或读取「consumes 食物」。 |

### CcbCampInventoryApi

<!-- ccb-lua-class:CcbCampInventoryApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14476</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14476)

与「营地背包」相关的服务接口集合。

**函数与方法 (1):**

<!-- ccb-lua-function:CcbCampInventoryApi.storage_tiles -->
#### `CcbCampInventoryApi.storage_tiles(camp, manager, options)` {#ccbcampinventoryapi-storage_tiles}

执行「存储方格」操作。

- **参数**
    - `camp`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「营地」。
    - `manager`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「manager」。
    - `options`（`table<string, integer>`，可选）：映射配置表：「选项」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

### CcbCampListOptions

<!-- ccb-lua-class:CcbCampListOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14485</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14485)

用于描述「营地列表选项」的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>radius_omt?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「半径 omt」。 |
| <code>limit?</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |

### CcbCampListPage

<!-- ccb-lua-class:CcbCampListPage -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14501</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14501)

用于描述「营地列表分页」的平台接口或数据结构。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>items</code> | <code>CcbCampSnapshot[]</code> | 当前页返回的结果数组。 |
| <code>center</code> | <code>TripointCoord</code> | 三维地图坐标：设置或读取「中心」。 |
| <code>radius_omt</code> | <code>integer</code> | 数值配置：设置或读取「半径 omt」。 |
| <code>returned</code> | <code>integer</code> | 当前这一页实际返回的条目数。 |
| <code>limit</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>complete</code> | <code>boolean</code> | 布尔开关：设置或读取「完成」。 |

### CcbCampRecipeEscrowItemSnapshot

<!-- ccb-lua-class:CcbCampRecipeEscrowItemSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14249</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14249)

用于描述「营地配方 escrow 物品快照」的平台接口或数据结构。

**字段 (8):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>uid</code> | <code>integer</code> | 数值配置：设置或读取「唯一编号」。 |
| <code>identity_generation</code> | <code>integer</code> | 数值配置：设置或读取「identity 世代」。 |
| <code>charges</code> | <code>integer</code> | 数值配置：设置或读取「充能次数」。 |
| <code>tool</code> | <code>boolean</code> | 布尔开关：设置或读取「工具」。 |
| <code>valid</code> | <code>boolean</code> | 布尔开关：设置或读取「是否有效」。 |
| <code>item?</code> | <code>table&lt;string, any&gt;</code> | 映射配置表（可选）：设置或读取「物品」。 |
| <code>error?</code> | <code>string</code> | 操作失败时的错误信息表（含 `code` 和 `message`）。 |
| <code>source_holder</code> | <code>CcbCampRecipeHolderSnapshot</code> | 字段：设置或读取「来源持有者」。 |

### CcbCampRecipeEscrowPage

<!-- ccb-lua-class:CcbCampRecipeEscrowPage -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14259</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14259)

用于描述「营地配方 escrow 分页」的平台接口或数据结构。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>items</code> | <code>CcbCampRecipeEscrowItemSnapshot[]</code> | 当前页返回的结果数组。 |
| <code>total</code> | <code>integer</code> | 匹配条件的总条目数。 |
| <code>returned</code> | <code>integer</code> | 当前这一页实际返回的条目数。 |
| <code>limit</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>complete</code> | <code>boolean</code> | 布尔开关：设置或读取「完成」。 |
| <code>truncated</code> | <code>boolean</code> | 结果是否因超过上限而被截断。 |

### CcbCampRecipeHolder

<!-- ccb-lua-class:CcbCampRecipeHolder -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14163</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14163)

用于描述「营地配方持有者」的平台接口或数据结构。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>kind</code> | <code>&#x27;character&#x27;</code> | 选项取值：设置或读取「类型」。 |
| <code>character</code> | <code>GameHandle</code> | 临时引用编号（`GameHandle`）：设置或读取「角色」。 |
| <code>slot</code> | <code>&#x27;inventory&#x27;&#124;&#x27;worn&#x27;&#124;&#x27;wielded&#x27;</code> | 选项取值：设置或读取「槽位」。 |

### CcbCampRecipeHolderSnapshot

<!-- ccb-lua-class:CcbCampRecipeHolderSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14243</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14243)

用于描述「营地配方持有者快照」的平台接口或数据结构。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>kind</code> | <code>&#x27;character&#x27;</code> | 选项取值：设置或读取「类型」。 |
| <code>character_id</code> | <code>integer</code> | 数值配置：设置或读取「角色 ID」。 |
| <code>identity_generation</code> | <code>integer</code> | 数值配置：设置或读取「identity 世代」。 |
| <code>slot</code> | <code>&#x27;inventory&#x27;&#124;&#x27;worn&#x27;&#124;&#x27;wielded&#x27;</code> | 选项取值：设置或读取「槽位」。 |

### CcbCampRecipeItemRequest

<!-- ccb-lua-class:CcbCampRecipeItemRequest -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14237</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14237)

用于描述「营地配方物品请求」的平台接口或数据结构。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>item</code> | <code>GameHandle</code> | 临时引用编号（`GameHandle`）：设置或读取「物品」。 |
| <code>source_holder</code> | <code>CcbCampRecipeHolder</code> | 字段：设置或读取「来源持有者」。 |
| <code>quantity</code> | <code>integer</code> | 数值配置：设置或读取「数量」。 |
| <code>tool</code> | <code>boolean</code> | 布尔开关：设置或读取「工具」。 |

### CcbCampRecipeWorkDescriptor

<!-- ccb-lua-class:CcbCampRecipeWorkDescriptor -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14168</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14168)

用于描述「营地配方 work 描述表」的平台接口或数据结构。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>recipe_id</code> | <code>GameId</code> | 强类型游戏 ID：设置或读取「配方 ID」。 |
| <code>batch</code> | <code>integer</code> | 数值配置：设置或读取「批量」。 |
| <code>duration_turns</code> | <code>integer</code> | 数值配置：设置或读取「时长回合数」。 |
| <code>source_holders</code> | <code>CcbCampRecipeHolder[]</code> | 列表数组：设置或读取「来源 holders」。 |
| <code>destination_holder</code> | <code>CcbCampRecipeHolder</code> | 字段：设置或读取「目标位置持有者」。 |

### CcbCampRecipeWorkSnapshot

<!-- ccb-lua-class:CcbCampRecipeWorkSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14205</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14205)

用于描述「营地配方 work 快照」的平台接口或数据结构。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>recipe_id</code> | <code>GameId</code> | 强类型游戏 ID：设置或读取「配方 ID」。 |
| <code>batch</code> | <code>integer</code> | 数值配置：设置或读取「批量」。 |
| <code>duration_turns</code> | <code>integer</code> | 数值配置：设置或读取「时长回合数」。 |
| <code>source_holders</code> | <code>CcbCampRecipeHolderSnapshot[]</code> | 列表数组：设置或读取「来源 holders」。 |
| <code>destination_holder</code> | <code>CcbCampRecipeHolderSnapshot</code> | 字段：设置或读取「目标位置持有者」。 |

### CcbCampResourceChange

<!-- ccb-lua-class:CcbCampResourceChange -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14065</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14065)

用于描述「营地 resource 变更」的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>GameId</code> | 唯一标识 ID。 |
| <code>delta</code> | <code>integer</code> | 数值配置：设置或读取「变化量」。 |

### CcbCampResourceEntry

<!-- ccb-lua-class:CcbCampResourceEntry -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14059</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14059)

用于描述「营地 resource 条目」的平台接口或数据结构。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>GameId</code> | 唯一标识 ID。 |
| <code>ammo_id?</code> | <code>GameId</code> | 强类型游戏 ID（可选）：设置或读取「弹药 ID」。 |
| <code>available</code> | <code>integer</code> | 数值配置：设置或读取「可用」。 |
| <code>consumed</code> | <code>integer</code> | 数值配置：设置或读取「consumed」。 |

### CcbCampResourcePage

<!-- ccb-lua-class:CcbCampResourcePage -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14073</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14073)

用于描述「营地 resource 分页」的平台接口或数据结构。

**字段 (9):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>camp</code> | <code>GameHandle</code> | 临时引用编号（`GameHandle`）：设置或读取「营地」。 |
| <code>resources</code> | <code>CcbCampResourceEntry[]</code> | 列表数组：设置或读取「resources」。 |
| <code>food</code> | <code>CcbCampFoodSnapshot</code> | 字段：设置或读取「食物」。 |
| <code>total</code> | <code>integer</code> | 匹配条件的总条目数。 |
| <code>offset</code> | <code>integer</code> | 数值配置：设置或读取「偏移」。 |
| <code>limit</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>returned</code> | <code>integer</code> | 当前这一页实际返回的条目数。 |
| <code>complete</code> | <code>boolean</code> | 布尔开关：设置或读取「完成」。 |
| <code>truncated</code> | <code>boolean</code> | 结果是否因超过上限而被截断。 |

### CcbCampResourceWorkChange

<!-- ccb-lua-class:CcbCampResourceWorkChange -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14152</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14152)

用于描述「营地 resource work 变更」的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>GameId</code> | 唯一标识 ID。 |
| <code>amount</code> | <code>integer</code> | 数值配置：设置或读取「数量」。 |

### CcbCampResourceWorkDescriptor

<!-- ccb-lua-class:CcbCampResourceWorkDescriptor -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14156</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14156)

用于描述「营地 resource work 描述表」的平台接口或数据结构。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>resource_inputs?</code> | <code>CcbCampResourceWorkChange[]</code> | 列表数组（可选）：设置或读取「resource inputs」。 |
| <code>resource_outputs?</code> | <code>CcbCampResourceWorkChange[]</code> | 列表数组（可选）：设置或读取「resource outputs」。 |
| <code>food_input_kcal?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「食物输入 kcal」。 |
| <code>food_output_kcal?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「食物输出 kcal」。 |
| <code>duration_turns</code> | <code>integer</code> | 数值配置：设置或读取「时长回合数」。 |

### CcbCampResourcesApi

<!-- ccb-lua-class:CcbCampResourcesApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14085</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14085)

与「营地 resources」相关的服务接口集合。

**函数与方法 (4):**

<!-- ccb-lua-function:CcbCampResourcesApi.add -->
#### `CcbCampResourcesApi.add(camp, manager, resource_id, amount)` {#ccbcampresourcesapi-add}

执行「添加」操作。

- **参数**
    - `camp`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「营地」。
    - `manager`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「manager」。
    - `resource_id`（`GameId`，**必填**）：强类型游戏 ID：「resource ID」。
    - `amount`（`integer`，**必填**）：数值配置：「数量」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCampResourcesApi.adjust -->
#### `CcbCampResourcesApi.adjust(camp, manager, changes)` {#ccbcampresourcesapi-adjust}

执行「调整」操作。

- **参数**
    - `camp`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「营地」。
    - `manager`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「manager」。
    - `changes`（`CcbCampResourceChange[]`，**必填**）：列表数组：「变更内容」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCampResourcesApi.consume -->
#### `CcbCampResourcesApi.consume(camp, manager, resource_id, amount)` {#ccbcampresourcesapi-consume}

执行「消耗」操作。

- **参数**
    - `camp`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「营地」。
    - `manager`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「manager」。
    - `resource_id`（`GameId`，**必填**）：强类型游戏 ID：「resource ID」。
    - `amount`（`integer`，**必填**）：数值配置：「数量」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCampResourcesApi.snapshot -->
#### `CcbCampResourcesApi.snapshot(camp, manager, options)` {#ccbcampresourcesapi-snapshot}

读取当前状态快照。

- **参数**
    - `camp`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「营地」。
    - `manager`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「manager」。
    - `options`（`table<string, integer>`，可选）：映射配置表：「选项」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

### CcbCampSnapshot

<!-- ccb-lua-class:CcbCampSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14489</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14489)

用于描述「营地快照」的平台接口或数据结构。

**字段 (10):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>handle</code> | <code>GameHandle</code> | 临时引用编号（`GameHandle`）：设置或读取「临时句柄」。 |
| <code>stable_id</code> | <code>integer</code> | 数值配置：设置或读取「stable ID」。 |
| <code>identity_generation</code> | <code>integer</code> | 数值配置：设置或读取「identity 世代」。 |
| <code>name</code> | <code>string</code> | 显示名称（或稳定名称）。 |
| <code>board_name</code> | <code>string</code> | 文本或 ID：设置或读取「board 名称」。 |
| <code>valid</code> | <code>boolean</code> | 布尔开关：设置或读取「是否有效」。 |
| <code>position</code> | <code>TripointCoord</code> | 三维地图坐标：设置或读取「坐标」。 |
| <code>board_position</code> | <code>TripointCoord</code> | 三维地图坐标：设置或读取「board 坐标」。 |
| <code>owner?</code> | <code>GameId</code> | 强类型游戏 ID（可选）：设置或读取「所属方」。 |
| <code>assigned_worker_count</code> | <code>integer</code> | 数值配置：设置或读取「已分配 worker 数量」。 |

### CcbCampStorageTile

<!-- ccb-lua-class:CcbCampStorageTile -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14462</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14462)

用于描述「营地存储方格」的平台接口或数据结构。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>holder</code> | <code>CcbItemHolder</code> | 字段：设置或读取「持有者」。 |

### CcbCampStorageTilePage

<!-- ccb-lua-class:CcbCampStorageTilePage -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14465</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14465)

用于描述「营地存储方格分页」的平台接口或数据结构。

**字段 (9):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>camp</code> | <code>GameHandle</code> | 临时引用编号（`GameHandle`）：设置或读取「营地」。 |
| <code>items</code> | <code>CcbCampStorageTile[]</code> | 当前页返回的结果数组。 |
| <code>total</code> | <code>integer</code> | 匹配条件的总条目数。 |
| <code>offset</code> | <code>integer</code> | 数值配置：设置或读取「偏移」。 |
| <code>limit</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>returned</code> | <code>integer</code> | 当前这一页实际返回的条目数。 |
| <code>complete</code> | <code>boolean</code> | 布尔开关：设置或读取「完成」。 |
| <code>truncated</code> | <code>boolean</code> | 结果是否因超过上限而被截断。 |
| <code>page_api</code> | <code>string</code> | 文本或 ID：设置或读取「分页 api」。 |

### CcbCampTaskPage

<!-- ccb-lua-class:CcbCampTaskPage -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14311</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14311)

用于描述「营地任务分页」的平台接口或数据结构。

**字段 (10):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>camp</code> | <code>GameHandle</code> | 临时引用编号（`GameHandle`）：设置或读取「营地」。 |
| <code>manager</code> | <code>GameHandle</code> | 临时引用编号（`GameHandle`）：设置或读取「manager」。 |
| <code>worker</code> | <code>GameHandle</code> | 临时引用编号（`GameHandle`）：设置或读取「worker」。 |
| <code>tasks</code> | <code>CcbCampTaskSnapshot[]</code> | 列表数组：设置或读取「任务」。 |
| <code>total</code> | <code>integer</code> | 匹配条件的总条目数。 |
| <code>offset</code> | <code>integer</code> | 数值配置：设置或读取「偏移」。 |
| <code>limit</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>returned</code> | <code>integer</code> | 当前这一页实际返回的条目数。 |
| <code>complete</code> | <code>boolean</code> | 布尔开关：设置或读取「完成」。 |
| <code>truncated</code> | <code>boolean</code> | 结果是否因超过上限而被截断。 |

### CcbCampTaskReservation

<!-- ccb-lua-class:CcbCampTaskReservation -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14267</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14267)

用于描述「营地任务 reservation」的平台接口或数据结构。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>resources</code> | <code>CcbCampResourceWorkChange[]</code> | 列表数组：设置或读取「resources」。 |
| <code>food_kcal</code> | <code>integer</code> | 数值配置：设置或读取「食物 kcal」。 |
| <code>active</code> | <code>boolean</code> | 布尔开关：设置或读取「启用」。 |
| <code>discarded</code> | <code>boolean</code> | 布尔开关：设置或读取「discarded」。 |

### CcbCampTaskSnapshot

<!-- ccb-lua-class:CcbCampTaskSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14286</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14286)

用于描述「营地任务快照」的平台接口或数据结构。

**字段 (23):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>task_id</code> | <code>integer</code> | 数值配置：设置或读取「任务 ID」。 |
| <code>identity_generation</code> | <code>integer</code> | 数值配置：设置或读取「identity 世代」。 |
| <code>camp</code> | <code>GameHandle</code> | 临时引用编号（`GameHandle`）：设置或读取「营地」。 |
| <code>owner?</code> | <code>GameId</code> | 强类型游戏 ID（可选）：设置或读取「所属方」。 |
| <code>manager</code> | <code>GameHandle</code> | 临时引用编号（`GameHandle`）：设置或读取「manager」。 |
| <code>worker</code> | <code>GameHandle</code> | 临时引用编号（`GameHandle`）：设置或读取「worker」。 |
| <code>kind</code> | <code>CcbCampTaskKind</code> | 字段：设置或读取「类型」。 |
| <code>parameter_schema</code> | <code>string</code> | 文本或 ID：设置或读取「parameter schema」。 |
| <code>resource_work?</code> | <code>CcbCampResourceWorkDescriptor</code> | 字段（可选）：设置或读取「resource work」。 |
| <code>recipe_work?</code> | <code>CcbCampRecipeWorkSnapshot</code> | 字段（可选）：设置或读取「配方 work」。 |
| <code>upgrade_work?</code> | <code>CcbCampUpgradeWorkSnapshot</code> | 字段（可选）：设置或读取「升级 work」。 |
| <code>recipe_escrow?</code> | <code>CcbCampRecipeEscrowPage</code> | 字段（可选）：设置或读取「配方 escrow」。 |
| <code>recipe_commit_marker</code> | <code>integer</code> | 数值配置：设置或读取「配方提交 marker」。 |
| <code>upgrade_commit_marker</code> | <code>integer</code> | 数值配置：设置或读取「升级提交 marker」。 |
| <code>upgrade_applying_marker</code> | <code>integer</code> | 数值配置：设置或读取「升级 applying marker」。 |
| <code>recipe_recovery_required</code> | <code>boolean</code> | 布尔开关：设置或读取「配方 recovery 必填」。 |
| <code>reservation</code> | <code>CcbCampTaskReservation</code> | 字段：设置或读取「reservation」。 |
| <code>state</code> | <code>CcbCampTaskState</code> | 字段：设置或读取「状态」。 |
| <code>started_at</code> | <code>TimePoint</code> | 时刻对象：设置或读取「started at」。 |
| <code>due_at</code> | <code>TimePoint</code> | 时刻对象：设置或读取「到期 at」。 |
| <code>finished_at?</code> | <code>TimePoint</code> | 时刻对象（可选）：设置或读取「finished at」。 |
| <code>reservation_active</code> | <code>boolean</code> | 布尔开关：设置或读取「reservation 启用」。 |
| <code>token?</code> | <code>CampTaskToken</code> | 字段（可选）：设置或读取「令牌」。 |

### CcbCampTasksApi

<!-- ccb-lua-class:CcbCampTasksApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14323</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14323)

与「营地任务」相关的服务接口集合。

**函数与方法 (10):**

<!-- ccb-lua-function:CcbCampTasksApi.cancel -->
#### `CcbCampTasksApi.cancel(camp, manager, worker, token)` {#ccbcamptasksapi-cancel}

执行「取消」操作。

- **参数**
    - `camp`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「营地」。
    - `manager`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「manager」。
    - `worker`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「worker」。
    - `token`（`CampTaskToken`，**必填**）：字段：「令牌」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCampTasksApi.claim -->
#### `CcbCampTasksApi.claim(camp, manager, worker, token, destination_holder)` {#ccbcamptasksapi-claim}

执行「claim」操作。

- **参数**
    - `camp`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「营地」。
    - `manager`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「manager」。
    - `worker`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「worker」。
    - `token`（`CampTaskToken`，**必填**）：字段：「令牌」。
    - `destination_holder`（`CcbCampRecipeHolder`，**必填**）：字段：「目标位置持有者」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCampTasksApi.complete -->
#### `CcbCampTasksApi.complete(camp, manager, worker, token)` {#ccbcamptasksapi-complete}

执行「完成」操作。

- **参数**
    - `camp`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「营地」。
    - `manager`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「manager」。
    - `worker`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「worker」。
    - `token`（`CampTaskToken`，**必填**）：字段：「令牌」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCampTasksApi.create -->
#### `CcbCampTasksApi.create(camp, manager, worker, kind, descriptor)` {#ccbcamptasksapi-create}

执行「创建」操作。

- **参数**
    - `camp`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「营地」。
    - `manager`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「manager」。
    - `worker`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「worker」。
    - `kind`（`CcbCampTaskKind`，**必填**）：字段：「类型」。
    - `descriptor`（`CcbCampResourceWorkDescriptor|CcbCampRecipeWorkDescriptor|CcbCampUpgradeWorkDescriptor`，可选）：选项取值：「描述表」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCampTasksApi.get -->
#### `CcbCampTasksApi.get(camp, manager, worker, token)` {#ccbcamptasksapi-get}

执行「读取」操作。

- **参数**
    - `camp`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「营地」。
    - `manager`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「manager」。
    - `worker`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「worker」。
    - `token`（`CampTaskToken`，**必填**）：字段：「令牌」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCampTasksApi.page -->
#### `CcbCampTasksApi.page(camp, manager, worker, options)` {#ccbcamptasksapi-page}

执行「分页」操作。

- **参数**
    - `camp`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「营地」。
    - `manager`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「manager」。
    - `worker`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「worker」。
    - `options`（`table<string, integer>`，可选）：映射配置表：「选项」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCampTasksApi.recall -->
#### `CcbCampTasksApi.recall(camp, manager, worker, token)` {#ccbcamptasksapi-recall}

执行「recall」操作。

- **参数**
    - `camp`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「营地」。
    - `manager`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「manager」。
    - `worker`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「worker」。
    - `token`（`CampTaskToken`，**必填**）：字段：「令牌」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCampTasksApi.resolve -->
#### `CcbCampTasksApi.resolve(camp, manager, worker, token, destination_holder)` {#ccbcamptasksapi-resolve}

执行「resolve」操作。

- **参数**
    - `camp`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「营地」。
    - `manager`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「manager」。
    - `worker`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「worker」。
    - `token`（`CampTaskToken`，**必填**）：字段：「令牌」。
    - `destination_holder`（`CcbCampRecipeHolder`，可选）：字段：「目标位置持有者」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCampTasksApi.retry -->
#### `CcbCampTasksApi.retry(camp, manager, worker, token, destination_holder)` {#ccbcamptasksapi-retry}

执行「retry」操作。

- **参数**
    - `camp`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「营地」。
    - `manager`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「manager」。
    - `worker`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「worker」。
    - `token`（`CampTaskToken`，**必填**）：字段：「令牌」。
    - `destination_holder`（`CcbCampRecipeHolder`，**必填**）：字段：「目标位置持有者」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCampTasksApi.start -->
#### `CcbCampTasksApi.start(camp, manager, worker, token, requests_or_duration, duration_turns)` {#ccbcamptasksapi-start}

执行「开始」操作。

- **参数**
    - `camp`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「营地」。
    - `manager`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「manager」。
    - `worker`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「worker」。
    - `token`（`CampTaskToken`，**必填**）：字段：「令牌」。
    - `requests_or_duration`（`CcbCampRecipeItemRequest[]|integer`，可选）：选项取值：「requests or 时长」。
    - `duration_turns`（`integer`，可选）：数值配置：「时长回合数」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

### CcbCampUpgradeCoreTarget

<!-- ccb-lua-class:CcbCampUpgradeCoreTarget -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14181</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14181)

用于描述「营地升级 core 目标」的平台接口或数据结构。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>kind</code> | <code>&#x27;camp_core&#x27;</code> | 选项取值：设置或读取「类型」。 |
| <code>generation</code> | <code>integer</code> | 数值配置：设置或读取「世代」。 |
| <code>position</code> | <code>TripointCoord</code> | 三维地图坐标：设置或读取「坐标」。 |
| <code>terrain</code> | <code>string</code> | 文本或 ID：设置或读取「地形」。 |
| <code>mapgen_args</code> | <code>CcbCampUpgradeMapgenArguments</code> | 字段：设置或读取「地图生成参数」。 |

### CcbCampUpgradeCoreTargetSnapshot

<!-- ccb-lua-class:CcbCampUpgradeCoreTargetSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14212</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14212)

用于描述「营地升级 core 目标快照」的平台接口或数据结构。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>kind</code> | <code>&#x27;camp_core&#x27;</code> | 选项取值：设置或读取「类型」。 |
| <code>generation</code> | <code>integer</code> | 数值配置：设置或读取「世代」。 |
| <code>position</code> | <code>TripointCoord</code> | 三维地图坐标：设置或读取「坐标」。 |
| <code>terrain</code> | <code>string</code> | 文本或 ID：设置或读取「地形」。 |
| <code>mapgen_args</code> | <code>CcbCampUpgradeMapgenArguments</code> | 字段：设置或读取「地图生成参数」。 |

### CcbCampUpgradeExpansionTarget

<!-- ccb-lua-class:CcbCampUpgradeExpansionTarget -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14188</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14188)

用于描述「营地升级扩建目标」的平台接口或数据结构。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>kind</code> | <code>&#x27;expansion&#x27;</code> | 选项取值：设置或读取「类型」。 |
| <code>expansion</code> | <code>CampExpansionToken</code> | 字段：设置或读取「扩建」。 |
| <code>position</code> | <code>TripointCoord</code> | 三维地图坐标：设置或读取「坐标」。 |
| <code>terrain</code> | <code>string</code> | 文本或 ID：设置或读取「地形」。 |
| <code>mapgen_args</code> | <code>CcbCampUpgradeMapgenArguments</code> | 字段：设置或读取「地图生成参数」。 |

### CcbCampUpgradeExpansionTargetSnapshot

<!-- ccb-lua-class:CcbCampUpgradeExpansionTargetSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14219</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14219)

用于描述「营地升级扩建目标快照」的平台接口或数据结构。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>kind</code> | <code>&#x27;expansion&#x27;</code> | 选项取值：设置或读取「类型」。 |
| <code>expansion_id</code> | <code>integer</code> | 数值配置：设置或读取「扩建 ID」。 |
| <code>expansion_generation</code> | <code>integer</code> | 数值配置：设置或读取「扩建世代」。 |
| <code>position</code> | <code>TripointCoord</code> | 三维地图坐标：设置或读取「坐标」。 |
| <code>terrain</code> | <code>string</code> | 文本或 ID：设置或读取「地形」。 |
| <code>mapgen_args</code> | <code>CcbCampUpgradeMapgenArguments</code> | 字段：设置或读取「地图生成参数」。 |

### CcbCampUpgradeMapgenArgument

<!-- ccb-lua-class:CcbCampUpgradeMapgenArgument -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14175</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14175)

用于描述「营地升级地图生成参数」的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>type</code> | <code>&#x27;int&#x27;&#124;&#x27;bool&#x27;&#124;&#x27;string&#x27;</code> | 选项取值：设置或读取「类型」。 |
| <code>value</code> | <code>integer&#124;boolean&#124;string</code> | 操作成功时返回的具体结果数据。 |

### CcbCampUpgradeWorkDescriptor

<!-- ccb-lua-class:CcbCampUpgradeWorkDescriptor -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14197</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14197)

用于描述「营地升级 work 描述表」的平台接口或数据结构。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>upgrade_id</code> | <code>GameId</code> | 强类型游戏 ID：设置或读取「升级 ID」。 |
| <code>blueprint_id</code> | <code>string</code> | 文本或 ID：设置或读取「蓝图 ID」。 |
| <code>target</code> | <code>CcbCampUpgradeTarget</code> | 字段：设置或读取「目标」。 |
| <code>duration_turns</code> | <code>integer</code> | 数值配置：设置或读取「时长回合数」。 |
| <code>source_holders</code> | <code>CcbCampRecipeHolder[]</code> | 列表数组：设置或读取「来源 holders」。 |
| <code>destination_holder</code> | <code>CcbCampRecipeHolder</code> | 字段：设置或读取「目标位置持有者」。 |

### CcbCampUpgradeWorkSnapshot

<!-- ccb-lua-class:CcbCampUpgradeWorkSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14229</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14229)

用于描述「营地升级 work 快照」的平台接口或数据结构。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>upgrade_id</code> | <code>GameId</code> | 强类型游戏 ID：设置或读取「升级 ID」。 |
| <code>blueprint_id</code> | <code>string</code> | 文本或 ID：设置或读取「蓝图 ID」。 |
| <code>target</code> | <code>CcbCampUpgradeTargetSnapshot</code> | 字段：设置或读取「目标」。 |
| <code>duration_turns</code> | <code>integer</code> | 数值配置：设置或读取「时长回合数」。 |
| <code>source_holders</code> | <code>CcbCampRecipeHolderSnapshot[]</code> | 列表数组：设置或读取「来源 holders」。 |
| <code>destination_holder</code> | <code>CcbCampRecipeHolderSnapshot</code> | 字段：设置或读取「目标位置持有者」。 |

### CcbCampsApi

<!-- ccb-lua-class:CcbCampsApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14509</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14509)

与「营地」相关的服务接口集合。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>resources</code> | <code>CcbCampResourcesApi</code> | 字段：设置或读取「resources」。 |
| <code>food</code> | <code>CcbCampFoodApi</code> | 字段：设置或读取「食物」。 |
| <code>inventory</code> | <code>CcbCampInventoryApi</code> | 字段：设置或读取「背包」。 |
| <code>tasks</code> | <code>CcbCampTasksApi</code> | 字段：设置或读取「任务」。 |
| <code>expansions</code> | <code>CcbCampExpansionsApi</code> | 字段：设置或读取「expansions」。 |

**函数与方法 (10):**

<!-- ccb-lua-function:CcbCampsApi.assign_worker -->
#### `CcbCampsApi.assign_worker(camp, manager, worker)` {#ccbcampsapi-assign_worker}

执行「分配 worker」操作。

- **参数**
    - `camp`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「营地」。
    - `manager`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「manager」。
    - `worker`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「worker」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCampsApi.create -->
#### `CcbCampsApi.create(owner_faction, manager, omt_position, name, options)` {#ccbcampsapi-create}

执行「创建」操作。

- **参数**
    - `owner_faction`（`GameId`，**必填**）：强类型游戏 ID：「所属方派系」。
    - `manager`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「manager」。
    - `omt_position`（`TripointCoord`，**必填**）：三维地图坐标：「omt 坐标」。
    - `name`（`string`，**必填**）：文本或 ID：「名称」。
    - `options`（`CcbCampCreateOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCampsApi.get -->
#### `CcbCampsApi.get(camp, manager)` {#ccbcampsapi-get}

执行「读取」操作。

- **参数**
    - `camp`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「营地」。
    - `manager`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「manager」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCampsApi.has_player_owned_camp -->
#### `CcbCampsApi.has_player_owned_camp()` {#ccbcampsapi-has_player_owned_camp}

判断是否拥有或存在「玩家 owned 营地」。

- **参数**
    - 无需传参
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCampsApi.list -->
#### `CcbCampsApi.list(center, options)` {#ccbcampsapi-list}

列出当前条目。

- **参数**
    - `center`（`TripointCoord`，**必填**）：三维地图坐标：「中心」。
    - `options`（`CcbCampListOptions`，可选）：字段：「选项」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCampsApi.recall_worker -->
#### `CcbCampsApi.recall_worker(camp, manager, worker)` {#ccbcampsapi-recall_worker}

执行「recall worker」操作。

- **参数**
    - `camp`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「营地」。
    - `manager`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「manager」。
    - `worker`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「worker」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCampsApi.remove -->
#### `CcbCampsApi.remove(camp, manager)` {#ccbcampsapi-remove}

执行「移除」操作。

- **参数**
    - `camp`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「营地」。
    - `manager`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「manager」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCampsApi.rename -->
#### `CcbCampsApi.rename(camp, manager, name)` {#ccbcampsapi-rename}

执行「rename」操作。

- **参数**
    - `camp`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「营地」。
    - `manager`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「manager」。
    - `name`（`string`，**必填**）：文本或 ID：「名称」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCampsApi.set_board_position -->
#### `CcbCampsApi.set_board_position(camp, manager, position)` {#ccbcampsapi-set_board_position}

设置「board 坐标」。

- **参数**
    - `camp`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「营地」。
    - `manager`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「manager」。
    - `position`（`TripointCoord`，**必填**）：三维地图坐标：「坐标」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCampsApi.set_owner -->
#### `CcbCampsApi.set_owner(camp, manager, owner)` {#ccbcampsapi-set_owner}

设置「所属方」。

- **参数**
    - `camp`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「营地」。
    - `manager`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「manager」。
    - `owner`（`GameId`，**必填**）：强类型游戏 ID：「所属方」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

### CcbCharacterActivityStateSnapshot

<!-- ccb-lua-class:CcbCharacterActivityStateSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:20354</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20354)

用于描述「角色活动状态快照」的平台接口或数据结构。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>active</code> | <code>boolean</code> | 布尔开关：设置或读取「启用」。 |
| <code>id?</code> | <code>GameId</code> | 唯一标识 ID。 |
| <code>level_index</code> | <code>integer</code> | 数值配置：设置或读取「等级索引」。 |

### CcbCharacterAdjustmentResult

<!-- ccb-lua-class:CcbCharacterAdjustmentResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14648</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14648) · **继承:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

用于描述「角色调整结果」的平台接口或数据结构。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>value?</code> | <code>CcbCharacterAdjustmentValue</code> | 操作成功时返回的具体结果数据。 |

### CcbCharacterAdjustmentValue

<!-- ccb-lua-class:CcbCharacterAdjustmentValue -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14644</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14644)

用于描述「角色调整值」的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>before</code> | <code>CcbCharacterMutableState</code> | 字段：设置或读取「之前」。 |
| <code>after</code> | <code>CcbCharacterMutableState</code> | 字段：设置或读取「之后」。 |

### CcbCharacterAdjustments

<!-- ccb-lua-class:CcbCharacterAdjustments -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14631</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14631)

用于描述「角色调整」的平台接口或数据结构。

**字段 (11):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>moves?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「耗时」。 |
| <code>pain?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「疼痛」。 |
| <code>stamina?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「耐力」。 |
| <code>hunger?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「饥饿」。 |
| <code>thirst?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「口渴」。 |
| <code>sleepiness?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「sleepiness」。 |
| <code>focus?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「专注」。 |
| <code>radiation?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「辐射」。 |
| <code>painkiller?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「painkiller」。 |
| <code>stored_kcal?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「stored kcal」。 |
| <code>cash?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「cash」。 |

### CcbCharacterAttackOptions

<!-- ccb-lua-class:CcbCharacterAttackOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14921</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14921)

用于描述「角色攻击选项」的平台接口或数据结构。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>allow_special?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「允许特殊」。 |
| <code>allow_unarmed?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「允许 unarmed」。 |
| <code>forced_movecost?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「forced movecost」。 |

### CcbCharacterAttributeMutation

<!-- ccb-lua-class:CcbCharacterAttributeMutation -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14961</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14961)

用于描述「角色属性突变」的平台接口或数据结构。

**字段 (8):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>strength_base?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「强度基础」。 |
| <code>dexterity_base?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「dexterity 基础」。 |
| <code>intelligence_base?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「intelligence 基础」。 |
| <code>perception_base?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「perception 基础」。 |
| <code>strength_bonus?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「强度加成」。 |
| <code>dexterity_bonus?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「dexterity 加成」。 |
| <code>intelligence_bonus?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「intelligence 加成」。 |
| <code>perception_bonus?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「perception 加成」。 |

### CcbCharacterAttributesSnapshot

<!-- ccb-lua-class:CcbCharacterAttributesSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:20454</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20454)

用于描述「角色属性快照」的平台接口或数据结构。

**字段 (12):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>strength</code> | <code>integer</code> | 数值配置：设置或读取「强度」。 |
| <code>dexterity</code> | <code>integer</code> | 数值配置：设置或读取「dexterity」。 |
| <code>perception</code> | <code>integer</code> | 数值配置：设置或读取「perception」。 |
| <code>intelligence</code> | <code>integer</code> | 数值配置：设置或读取「intelligence」。 |
| <code>strength_base</code> | <code>integer</code> | 数值配置：设置或读取「强度基础」。 |
| <code>dexterity_base</code> | <code>integer</code> | 数值配置：设置或读取「dexterity 基础」。 |
| <code>perception_base</code> | <code>integer</code> | 数值配置：设置或读取「perception 基础」。 |
| <code>intelligence_base</code> | <code>integer</code> | 数值配置：设置或读取「intelligence 基础」。 |
| <code>strength_bonus</code> | <code>integer</code> | 数值配置：设置或读取「强度加成」。 |
| <code>dexterity_bonus</code> | <code>integer</code> | 数值配置：设置或读取「dexterity 加成」。 |
| <code>perception_bonus</code> | <code>integer</code> | 数值配置：设置或读取「perception 加成」。 |
| <code>intelligence_bonus</code> | <code>integer</code> | 数值配置：设置或读取「intelligence 加成」。 |

### CcbCharacterBodyPartChoiceOptions

<!-- ccb-lua-class:CcbCharacterBodyPartChoiceOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14951</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14951)

用于描述「角色身体部件选项」的平台接口或数据结构。

**字段 (8):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>title?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「标题」。 |
| <code>source?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「来源」。 |
| <code>body_part?</code> | <code>GameId</code> | 强类型游戏 ID（可选）：设置或读取「身体部件」。 |
| <code>wounded?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「wounded」。 |
| <code>types?</code> | <code>string[]</code> | 列表数组（可选）：设置或读取「类型」。 |
| <code>exclude_types?</code> | <code>string[]</code> | 列表数组（可选）：设置或读取「exclude 类型」。 |
| <code>flags?</code> | <code>string[]</code> | 列表数组（可选）：设置或读取「标记」。 |
| <code>exclude_flags?</code> | <code>string[]</code> | 列表数组（可选）：设置或读取「exclude 标记」。 |

### CcbCharacterBodyPartPickOptions

<!-- ccb-lua-class:CcbCharacterBodyPartPickOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14754</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14754)

用于描述「角色身体部件 pick 选项」的平台接口或数据结构。

**字段 (7):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>wounded?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「wounded」。 |
| <code>types?</code> | <code>string[]</code> | 列表数组（可选）：设置或读取「类型」。 |
| <code>exclude_types?</code> | <code>string[]</code> | 列表数组（可选）：设置或读取「exclude 类型」。 |
| <code>flags?</code> | <code>string[]</code> | 列表数组（可选）：设置或读取「标记」。 |
| <code>exclude_flags?</code> | <code>string[]</code> | 列表数组（可选）：设置或读取「exclude 标记」。 |
| <code>title?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「标题」。 |
| <code>allow_cancel?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「允许取消」。 |

### CcbCharacterCarryingSnapshot

<!-- ccb-lua-class:CcbCharacterCarryingSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:20400</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20400)

用于描述「角色 carrying 快照」的平台接口或数据结构。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>weight_grams</code> | <code>integer</code> | 数值配置：设置或读取「重量 grams」。 |
| <code>weight_capacity_grams</code> | <code>integer</code> | 数值配置：设置或读取「重量容量 grams」。 |
| <code>free_weight_capacity_grams</code> | <code>integer</code> | 数值配置：设置或读取「free 重量容量 grams」。 |
| <code>volume_ml</code> | <code>integer</code> | 数值配置：设置或读取「体积毫升」。 |

### CcbCharacterCastSpellOptions

<!-- ccb-lua-class:CcbCharacterCastSpellOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15087</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15087)

用于描述「角色施放法术选项」的平台接口或数据结构。

**字段 (7):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>hit_self?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「hit self」。 |
| <code>min_level?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「最小等级」。 |
| <code>max_level?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「最大等级」。 |
| <code>message?</code> | <code>string</code> | 面向读者的说明文字。 |
| <code>npc_message?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「NPC 消息」。 |
| <code>target?</code> | <code>TripointCoord</code> | 三维地图坐标（可选）：设置或读取「目标」。 |
| <code>targeted?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「targeted」。 |

### CcbCharacterCombatSnapshot

<!-- ccb-lua-class:CcbCharacterCombatSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:20362</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20362)

用于描述「角色战斗快照」的平台接口或数据结构。

**字段 (13):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>dodge</code> | <code>number</code> | 数值配置：设置或读取「闪避」。 |
| <code>dodge_base</code> | <code>number</code> | 数值配置：设置或读取「闪避基础」。 |
| <code>hit</code> | <code>number</code> | 数值配置：设置或读取「hit」。 |
| <code>hit_base</code> | <code>number</code> | 数值配置：设置或读取「hit 基础」。 |
| <code>melee</code> | <code>number</code> | 数值配置：设置或读取「近战」。 |
| <code>blocks_left</code> | <code>integer</code> | 数值配置：设置或读取「blocks left」。 |
| <code>dodges_left</code> | <code>integer</code> | 数值配置：设置或读取「dodges left」。 |
| <code>working_arms</code> | <code>integer</code> | 数值配置：设置或读取「working arms」。 |
| <code>working_legs</code> | <code>integer</code> | 数值配置：设置或读取「working legs」。 |
| <code>attack_speed</code> | <code>integer</code> | 数值配置：设置或读取「攻击速度」。 |
| <code>artifact_resonance</code> | <code>number</code> | 数值配置：设置或读取「artifact resonance」。 |
| <code>ugliness</code> | <code>integer</code> | 数值配置：设置或读取「ugliness」。 |
| <code>vision_range</code> | <code>integer</code> | 数值配置：设置或读取「vision 范围」。 |

### CcbCharacterCountNearbyOptions

<!-- ccb-lua-class:CcbCharacterCountNearbyOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14946</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14946)

用于描述「角色数量附近选项」的平台接口或数据结构。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>radius?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「半径」。 |
| <code>attitude?</code> | <code>&#x27;any&#x27;&#124;&#x27;hostile&#x27;&#124;&#x27;friendly&#x27;&#124;&#x27;allies&#x27;&#124;&#x27;enemies&#x27;</code> | 选项取值（可选）：设置或读取「态度」。 |
| <code>allow_hallucinations?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「允许 hallucinations」。 |

### CcbCharacterDamageOptions

<!-- ccb-lua-class:CcbCharacterDamageOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14656</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14656)

用于描述「角色伤害选项」的平台接口或数据结构。

**字段 (8):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>body_part?</code> | <code>GameId</code> | 强类型游戏 ID（可选）：设置或读取「身体部件」。 |
| <code>armor_penetration?</code> | <code>number</code> | 数值配置（可选）：设置或读取「护甲 penetration」。 |
| <code>armor_penetration_multiplier?</code> | <code>number</code> | 数值配置（可选）：设置或读取「护甲 penetration 倍率」。 |
| <code>damage_multiplier?</code> | <code>number</code> | 数值配置（可选）：设置或读取「伤害倍率」。 |
| <code>min_hit?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「最小 hit」。 |
| <code>max_hit?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「最大 hit」。 |
| <code>hit_roll?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「hit 掷骰」。 |
| <code>can_attack_high?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「是否能攻击 high」。 |

### CcbCharacterDemographicsUpdate

<!-- ccb-lua-class:CcbCharacterDemographicsUpdate -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14806</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14806)

用于描述「角色 demographics 更新」的平台接口或数据结构。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>age?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「年龄」。 |
| <code>height_cm?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「高度 cm」。 |
| <code>male?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「male」。 |

### CcbCharacterDieOptions

<!-- ccb-lua-class:CcbCharacterDieOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15102</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15102)

用于描述「角色死亡选项」的平台接口或数据结构。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>remove_corpse?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「移除 corpse」。 |
| <code>suppress_message?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「suppress 消息」。 |
| <code>final_effect?</code> | <code>GameId</code> | 强类型游戏 ID（可选）：设置或读取「final 状态效果」。 |

### CcbCharacterEnvironmentSnapshot

<!-- ccb-lua-class:CcbCharacterEnvironmentSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:20468</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20468)

用于描述「角色环境快照」的平台接口或数据结构。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>outside</code> | <code>boolean</code> | 布尔开关：设置或读取「outside」。 |
| <code>safe_space</code> | <code>boolean</code> | 布尔开关：设置或读取「安全空间」。 |
| <code>climate_control_heat</code> | <code>integer</code> | 数值配置：设置或读取「气候控制 heat」。 |
| <code>climate_control_chill</code> | <code>integer</code> | 数值配置：设置或读取「气候控制 chill」。 |

### CcbCharacterExplosionOptions

<!-- ccb-lua-class:CcbCharacterExplosionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14933</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14933)

用于描述「角色爆炸选项」的平台接口或数据结构。

**字段 (11):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>power?</code> | <code>number</code> | 数值配置（可选）：设置或读取「威力」。 |
| <code>distance_factor?</code> | <code>number</code> | 数值配置（可选）：设置或读取「距离系数」。 |
| <code>max_noise?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「最大 noise」。 |
| <code>fire?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「火焰」。 |
| <code>flashbang?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「flashbang」。 |
| <code>flashbang_radius?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「flashbang 半径」。 |
| <code>flashbang_avatar_is_immune?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「flashbang 主角是否 immune」。 |
| <code>emp_blast?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「emp blast」。 |
| <code>scrambler_blast?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「scrambler blast」。 |
| <code>shrapnel?</code> | <code>table&lt;string, any&gt;</code> | 映射配置表（可选）：设置或读取「shrapnel」。 |
| <code>target?</code> | <code>TripointCoord</code> | 三维地图坐标（可选）：设置或读取「目标」。 |

### CcbCharacterGenderResult

<!-- ccb-lua-class:CcbCharacterGenderResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14858</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14858) · **继承:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

用于描述「角色 gender 结果」的平台接口或数据结构。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>value?</code> | <code>CcbCharacterGender</code> | 操作成功时返回的具体结果数据。 |

### CcbCharacterKnockbackOptions

<!-- ccb-lua-class:CcbCharacterKnockbackOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14926</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14926)

用于描述「角色 knockback 选项」的平台接口或数据结构。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>force?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「强制」。 |
| <code>stun?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「stun」。 |
| <code>dam_mult?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「dam mult」。 |
| <code>target?</code> | <code>TripointCoord</code> | 三维地图坐标（可选）：设置或读取「目标」。 |
| <code>direction?</code> | <code>TripointCoord</code> | 三维地图坐标（可选）：设置或读取「方向」。 |

### CcbCharacterMovementSnapshot

<!-- ccb-lua-class:CcbCharacterMovementSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:20336</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20336)

用于描述「角色移动快照」的平台接口或数据结构。

**字段 (9):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name</code> | <code>string</code> | 显示名称（或稳定名称）。 |
| <code>speed</code> | <code>integer</code> | 数值配置：设置或读取「速度」。 |
| <code>speed_base</code> | <code>integer</code> | 数值配置：设置或读取「速度基础」。 |
| <code>speed_bonus</code> | <code>integer</code> | 数值配置：设置或读取「速度加成」。 |
| <code>mounted</code> | <code>boolean</code> | 布尔开关：设置或读取「骑乘中」。 |
| <code>driving</code> | <code>boolean</code> | 布尔开关：设置或读取「driving」。 |
| <code>in_vehicle</code> | <code>boolean</code> | 布尔开关：设置或读取「内载具」。 |
| <code>controlling_vehicle</code> | <code>boolean</code> | 布尔开关：设置或读取「controlling 载具」。 |

### CcbCharacterMutableState

<!-- ccb-lua-class:CcbCharacterMutableState -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14616</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14616)

用于描述「角色 mutable 状态」的平台接口或数据结构。

**字段 (11):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>moves</code> | <code>integer</code> | 数值配置：设置或读取「耗时」。 |
| <code>pain</code> | <code>integer</code> | 数值配置：设置或读取「疼痛」。 |
| <code>stamina</code> | <code>integer</code> | 数值配置：设置或读取「耐力」。 |
| <code>hunger</code> | <code>integer</code> | 数值配置：设置或读取「饥饿」。 |
| <code>thirst</code> | <code>integer</code> | 数值配置：设置或读取「口渴」。 |
| <code>sleepiness</code> | <code>integer</code> | 数值配置：设置或读取「sleepiness」。 |
| <code>focus</code> | <code>integer</code> | 数值配置：设置或读取「专注」。 |
| <code>radiation</code> | <code>integer</code> | 数值配置：设置或读取「辐射」。 |
| <code>painkiller</code> | <code>integer</code> | 数值配置：设置或读取「painkiller」。 |
| <code>stored_kcal</code> | <code>integer</code> | 数值配置：设置或读取「stored kcal」。 |
| <code>cash</code> | <code>integer</code> | 数值配置：设置或读取「cash」。 |

### CcbCharacterNearbyOptions

<!-- ccb-lua-class:CcbCharacterNearbyOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:425</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L425)

用于描述「角色附近选项」的平台接口或数据结构。

**字段 (9):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「偏移」。 |
| <code>limit?</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>radius?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「半径」。 |
| <code>visible_only?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「可见仅」。 |
| <code>include_avatar?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「include 主角」。 |
| <code>include_hallucinations?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「include hallucinations」。 |
| <code>kind?</code> | <code>&#x27;any&#x27;&#124;&#x27;character&#x27;&#124;&#x27;avatar&#x27;&#124;&#x27;npc&#x27;&#124;&#x27;monster&#x27;</code> | 选项取值（可选）：设置或读取「类型」。 |
| <code>attitude?</code> | <code>&#x27;any&#x27;&#124;&#x27;hostile&#x27;</code> | 选项取值（可选）：设置或读取「态度」。 |
| <code>origin?</code> | <code>TripointCoord</code> | 三维地图坐标（可选）：设置或读取「原点」。 |

### CcbCharacterNearbyPage

<!-- ccb-lua-class:CcbCharacterNearbyPage -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14905</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14905)

用于描述「角色附近分页」的平台接口或数据结构。

**字段 (14):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>items</code> | <code>table[]</code> | 当前页返回的结果数组。 |
| <code>total</code> | <code>integer</code> | 匹配条件的总条目数。 |
| <code>returned</code> | <code>integer</code> | 当前这一页实际返回的条目数。 |
| <code>offset</code> | <code>integer</code> | 数值配置：设置或读取「偏移」。 |
| <code>radius</code> | <code>integer</code> | 数值配置：设置或读取「半径」。 |
| <code>limit</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>kind</code> | <code>string</code> | 文本或 ID：设置或读取「类型」。 |
| <code>attitude</code> | <code>string</code> | 文本或 ID：设置或读取「态度」。 |
| <code>origin</code> | <code>TripointCoord</code> | 三维地图坐标：设置或读取「原点」。 |
| <code>visible_only</code> | <code>boolean</code> | 布尔开关：设置或读取「可见仅」。 |
| <code>include_avatar</code> | <code>boolean</code> | 布尔开关：设置或读取「include 主角」。 |
| <code>include_hallucinations</code> | <code>boolean</code> | 布尔开关：设置或读取「include hallucinations」。 |
| <code>has_more</code> | <code>boolean</code> | 布尔开关：设置或读取「是否拥有 more」。 |
| <code>truncated</code> | <code>boolean</code> | 结果是否因超过上限而被截断。 |

### CcbCharacterNeedsSnapshot

<!-- ccb-lua-class:CcbCharacterNeedsSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:20377</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20377)

用于描述「角色生理需求快照」的平台接口或数据结构。

**字段 (21):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>stamina</code> | <code>integer</code> | 数值配置：设置或读取「耐力」。 |
| <code>stamina_max</code> | <code>integer</code> | 数值配置：设置或读取「耐力最大」。 |
| <code>hunger</code> | <code>integer</code> | 数值配置：设置或读取「饥饿」。 |
| <code>thirst</code> | <code>integer</code> | 数值配置：设置或读取「口渴」。 |
| <code>sleepiness</code> | <code>integer</code> | 数值配置：设置或读取「sleepiness」。 |
| <code>sleep_deprivation</code> | <code>integer</code> | 数值配置：设置或读取「睡眠 deprivation」。 |
| <code>instant_thirst</code> | <code>integer</code> | 数值配置：设置或读取「instant 口渴」。 |
| <code>oxygen</code> | <code>integer</code> | 数值配置：设置或读取「oxygen」。 |
| <code>oxygen_max</code> | <code>integer</code> | 数值配置：设置或读取「oxygen 最大」。 |
| <code>stimulant</code> | <code>integer</code> | 数值配置：设置或读取「stimulant」。 |
| <code>stored_kcal</code> | <code>integer</code> | 数值配置：设置或读取「stored kcal」。 |
| <code>healthy_kcal</code> | <code>integer</code> | 数值配置：设置或读取「healthy kcal」。 |
| <code>kcal_percent</code> | <code>number</code> | 数值配置：设置或读取「kcal percent」。 |
| <code>focus</code> | <code>integer</code> | 数值配置：设置或读取「专注」。 |
| <code>effective_focus</code> | <code>integer</code> | 数值配置：设置或读取「effective 专注」。 |
| <code>morale</code> | <code>integer</code> | 数值配置：设置或读取「士气」。 |
| <code>radiation</code> | <code>integer</code> | 数值配置：设置或读取「辐射」。 |
| <code>painkiller</code> | <code>integer</code> | 数值配置：设置或读取「painkiller」。 |
| <code>lifestyle</code> | <code>integer</code> | 数值配置：设置或读取「lifestyle」。 |
| <code>daily_health</code> | <code>integer</code> | 数值配置：设置或读取「daily 健康」。 |
| <code>health_tally</code> | <code>integer</code> | 数值配置：设置或读取「健康 tally」。 |

### CcbCharacterNpcStateSnapshot

<!-- ccb-lua-class:CcbCharacterNpcStateSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:20347</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20347)

用于描述「角色 NPC 状态快照」的平台接口或数据结构。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>present</code> | <code>boolean</code> | 布尔开关：设置或读取「present」。 |
| <code>enemy?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「敌人」。 |
| <code>following?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「following」。 |
| <code>player_ally?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「玩家盟友」。 |
| <code>marked_for_death?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「marked 对应死亡」。 |

### CcbCharacterSensesSnapshot

<!-- ccb-lua-class:CcbCharacterSensesSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:20324</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20324)

用于描述「角色 senses 快照」的平台接口或数据结构。

**字段 (10):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>blind</code> | <code>boolean</code> | 布尔开关：设置或读取「blind」。 |
| <code>deaf</code> | <code>boolean</code> | 布尔开关：设置或读取「deaf」。 |
| <code>invisible</code> | <code>boolean</code> | 布尔开关：设置或读取「invisible」。 |
| <code>quiet</code> | <code>boolean</code> | 布尔开关：设置或读取「quiet」。 |
| <code>stealthy</code> | <code>boolean</code> | 布尔开关：设置或读取「stealthy」。 |
| <code>can_see</code> | <code>boolean</code> | 布尔开关：设置或读取「是否能看见」。 |
| <code>has_watch</code> | <code>boolean</code> | 布尔开关：设置或读取「是否拥有 watch」。 |
| <code>has_alarm_clock</code> | <code>boolean</code> | 布尔开关：设置或读取「是否拥有 alarm clock」。 |
| <code>fine_detail_vision_modifier</code> | <code>number</code> | 数值配置：设置或读取「fine detail vision 修正值」。 |
| <code>fine_detail_vision_legacy</code> | <code>integer</code> | 数值配置：设置或读取「fine detail vision 旧版」。 |

### CcbCharacterSetGenderResult

<!-- ccb-lua-class:CcbCharacterSetGenderResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14865</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14865) · **继承:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

用于描述「角色设置 gender 结果」的平台接口或数据结构。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>value?</code> | <code>CcbCharacterSetGenderValue</code> | 操作成功时返回的具体结果数据。 |

### CcbCharacterSetGenderValue

<!-- ccb-lua-class:CcbCharacterSetGenderValue -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14861</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14861)

用于描述「角色设置 gender 值」的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>gender</code> | <code>CcbCharacterGender</code> | 字段：设置或读取「gender」。 |
| <code>changed</code> | <code>boolean</code> | 布尔开关：设置或读取「变更」。 |

### CcbCharacterSnapshot

<!-- ccb-lua-class:CcbCharacterSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:20406</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20406)

用于描述「角色快照」的平台接口或数据结构。

**字段 (46):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>creature?</code> | <code>CcbCreatureSnapshot</code> | 字段（可选）：设置或读取「生物」。 |
| <code>id?</code> | <code>integer</code> | 唯一标识 ID。 |
| <code>avatar?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「主角」。 |
| <code>npc?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「NPC」。 |
| <code>male?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「male」。 |
| <code>cash?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「cash」。 |
| <code>faction_id?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「派系 ID」。 |
| <code>demographics?</code> | <code>table&lt;string, any&gt;</code> | 映射配置表（可选）：设置或读取「demographics」。 |
| <code>progression?</code> | <code>{ kill_xp: integer }</code> | 字段（可选）：设置或读取「进度」。 |
| <code>needs?</code> | <code>CcbCharacterNeedsSnapshot</code> | 字段（可选）：设置或读取「生理需求」。 |
| <code>carrying?</code> | <code>CcbCharacterCarryingSnapshot</code> | 字段（可选）：设置或读取「carrying」。 |
| <code>temperature?</code> | <code>table&lt;string, any&gt;</code> | 映射配置表（可选）：设置或读取「温度」。 |
| <code>body_parts?</code> | <code>table[]</code> | 列表数组（可选）：设置或读取「身体部件」。 |
| <code>combat</code> | <code>CcbCharacterCombatSnapshot</code> | 字段：设置或读取「战斗」。 |
| <code>name</code> | <code>string</code> | 显示名称（或稳定名称）。 |
| <code>x</code> | <code>integer</code> | 横坐标。 |
| <code>y</code> | <code>integer</code> | 纵坐标。 |
| <code>z</code> | <code>integer</code> | 楼层/高度坐标（地表为 `0`，负数为地下）。 |
| <code>moves</code> | <code>integer</code> | 数值配置：设置或读取「耗时」。 |
| <code>stamina</code> | <code>integer</code> | 数值配置：设置或读取「耐力」。 |
| <code>stamina_max</code> | <code>integer</code> | 数值配置：设置或读取「耐力最大」。 |
| <code>pain</code> | <code>integer</code> | 数值配置：设置或读取「疼痛」。 |
| <code>focus</code> | <code>integer</code> | 数值配置：设置或读取「专注」。 |
| <code>speed</code> | <code>integer</code> | 数值配置：设置或读取「速度」。 |
| <code>hunger</code> | <code>integer</code> | 数值配置：设置或读取「饥饿」。 |
| <code>thirst</code> | <code>integer</code> | 数值配置：设置或读取「口渴」。 |
| <code>sleepiness</code> | <code>integer</code> | 数值配置：设置或读取「sleepiness」。 |
| <code>morale?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「士气」。 |
| <code>stored_kcal?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「stored kcal」。 |
| <code>healthy_kcal?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「healthy kcal」。 |
| <code>kcal_percent?</code> | <code>number</code> | 数值配置（可选）：设置或读取「kcal percent」。 |
| <code>radiation?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「辐射」。 |
| <code>bionic_power_kj?</code> | <code>number</code> | 数值配置（可选）：设置或读取「仿生插件威力 kj」。 |
| <code>bionic_power_max_kj?</code> | <code>number</code> | 数值配置（可选）：设置或读取「仿生插件威力最大 kj」。 |
| <code>movement_mode_id?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「移动模式 ID」。 |
| <code>movement_mode_name?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「移动模式名称」。 |
| <code>desired_movement_mode_id?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「desired 移动模式 ID」。 |
| <code>desired_movement_mode_name?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「desired 移动模式名称」。 |
| <code>movement_mode_pending?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「移动模式待定」。 |
| <code>stats</code> | <code>CcbCharacterAttributesSnapshot</code> | 字段：设置或读取「属性」。 |
| <code>senses</code> | <code>CcbCharacterSensesSnapshot</code> | 字段：设置或读取「senses」。 |
| <code>environment</code> | <code>CcbCharacterEnvironmentSnapshot</code> | 字段：设置或读取「环境」。 |
| <code>movement</code> | <code>CcbCharacterMovementSnapshot</code> | 字段：设置或读取「移动」。 |
| <code>npc_state</code> | <code>CcbCharacterNpcStateSnapshot</code> | 字段：设置或读取「NPC 状态」。 |
| <code>activity</code> | <code>CcbCharacterActivityStateSnapshot</code> | 字段：设置或读取「活动」。 |
| <code>travel</code> | <code>CcbCharacterTravelSnapshot</code> | 字段：设置或读取「travel」。 |

### CcbCharacterTeleportOptions

<!-- ccb-lua-class:CcbCharacterTeleportOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15375</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15375) · **继承:** [<code>CcbAvatarTeleportOptions</code>](#ccbavatarteleportoptions)

用于描述「角色 teleport 选项」的平台接口或数据结构。

### CcbCharacterTeleportResult

<!-- ccb-lua-class:CcbCharacterTeleportResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15385</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15385) · **继承:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

用于描述「角色 teleport 结果」的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>value?</code> | <code>CcbCharacterTeleportValue</code> | 操作成功时返回的具体结果数据。 |
| <code>error?</code> | <code>CcbPlatformResultError</code> | 操作失败时的错误信息表（含 `code` 和 `message`）。 |

### CcbCharacterTeleportValue

<!-- ccb-lua-class:CcbCharacterTeleportValue -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15377</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15377)

用于描述「角色 teleport 值」的平台接口或数据结构。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>accepted</code> | <code>boolean</code> | 布尔开关：设置或读取「accepted」。 |
| <code>changed</code> | <code>boolean</code> | 布尔开关：设置或读取「变更」。 |
| <code>scope</code> | <code>&#x27;avatar&#x27;&#124;&#x27;npc&#x27;</code> | 选项取值：设置或读取「作用域」。 |
| <code>handle</code> | <code>GameHandle</code> | 临时引用编号（`GameHandle`）：设置或读取「临时句柄」。 |
| <code>position</code> | <code>TripointCoord</code> | 三维地图坐标：设置或读取「坐标」。 |
| <code>overmap_terrain</code> | <code>TripointCoord</code> | 三维地图坐标：设置或读取「大地图地形」。 |

### CcbCharacterTrainingOffers

<!-- ccb-lua-class:CcbCharacterTrainingOffers -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14602</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14602)

用于描述「角色 training offers」的平台接口或数据结构。

**字段 (9):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>skills</code> | <code>GameId[]</code> | 列表数组：设置或读取「技能」。 |
| <code>proficiencies</code> | <code>GameId[]</code> | 列表数组：设置或读取「专长」。 |
| <code>styles</code> | <code>GameId[]</code> | 列表数组：设置或读取「styles」。 |
| <code>spells</code> | <code>GameId[]</code> | 列表数组：设置或读取「法术」。 |
| <code>skill_count</code> | <code>integer</code> | 数值配置：设置或读取「技能数量」。 |
| <code>proficiency_count</code> | <code>integer</code> | 数值配置：设置或读取「专长数量」。 |
| <code>style_count</code> | <code>integer</code> | 数值配置：设置或读取「style 数量」。 |
| <code>spell_count</code> | <code>integer</code> | 数值配置：设置或读取「法术数量」。 |
| <code>truncated</code> | <code>boolean</code> | 结果是否因超过上限而被截断。 |

### CcbCharacterTrainingOffersResult

<!-- ccb-lua-class:CcbCharacterTrainingOffersResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14613</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14613) · **继承:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

用于描述「角色 training offers 结果」的平台接口或数据结构。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>value?</code> | <code>CcbCharacterTrainingOffers</code> | 操作成功时返回的具体结果数据。 |

### CcbCharacterTravelSnapshot

<!-- ccb-lua-class:CcbCharacterTravelSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:20359</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20359)

用于描述「角色 travel 快照」的平台接口或数据结构。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>has_path</code> | <code>boolean</code> | 布尔开关：设置或读取「是否拥有路径」。 |

### CcbCharactersApi

<!-- ccb-lua-class:CcbCharactersApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14653</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14653)

操作角色（主角或 NPC）的服务：读写血量、受伤、治疗、身体部位、属性快照与技能交互。

**函数与方法 (60):**

<!-- ccb-lua-function:CcbCharactersApi.add_faction_trust -->
#### `CcbCharactersApi.add_faction_trust(character, amount)` {#ccbcharactersapi-add_faction_trust}

添加「派系信任度」。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `amount`（`integer`，**必填**）：数值配置：「数量」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCharactersApi.add_memorial -->
#### `CcbCharactersApi.add_memorial(character, male, female)` {#ccbcharactersapi-add_memorial}

添加「纪念记录」。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `male`（`string`，**必填**）：文本或 ID：「male」。
    - `female`（`string`，**必填**）：文本或 ID：「female」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCharactersApi.add_msg_if_player -->
#### `CcbCharactersApi.add_msg_if_player(character, translated_format, argument)` {#ccbcharactersapi-add_msg_if_player}

添加「消息如果玩家」。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `translated_format`（`string`，**必填**）：文本或 ID：「已翻译格式化」。
    - `argument`（`string`，**必填**）：文本或 ID：「参数」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCharactersApi.add_wet -->
#### `CcbCharactersApi.add_wet(character, amount)` {#ccbcharactersapi-add_wet}

添加「潮湿」。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `amount`（`integer`，**必填**）：数值配置：「数量」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCharactersApi.adjust -->
#### `CcbCharactersApi.adjust(character, adjustments)` {#ccbcharactersapi-adjust}

执行「调整」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `adjustments`（`CcbCharacterAdjustments`，**必填**）：字段：「调整」。
- **返回值**
    - `CcbCharacterAdjustmentResult`：字段。

<!-- ccb-lua-function:CcbCharactersApi.armor -->
#### `CcbCharactersApi.armor(character, damage_type, body_part)` {#ccbcharactersapi-armor}

执行「护甲」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `damage_type`（`GameId`，**必填**）：强类型游戏 ID：「伤害类型」。
    - `body_part`（`GameId`，**必填**）：强类型游戏 ID：「身体部件」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCharactersApi.attack -->
#### `CcbCharactersApi.attack(attacker, target, technique, options)` {#ccbcharactersapi-attack}

执行「攻击」操作。

- **参数**
    - `attacker`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「攻击者」。
    - `target`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「目标」。
    - `technique`（`string`，**必填**）：文本或 ID：「招式」。
    - `options`（`CcbCharacterAttackOptions`，可选）：字段：「选项」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCharactersApi.avatar -->
#### `CcbCharactersApi.avatar()` {#ccbcharactersapi-avatar}

获取当前玩家主角的 `GameHandle`（等价于 `ccb.services.handles.avatar()`）。

- **参数**
    - 无需传参
- **返回值**
    - 返回主角句柄。

<!-- ccb-lua-function:CcbCharactersApi.body_parts -->
#### `CcbCharactersApi.body_parts(character)` {#ccbcharactersapi-body_parts}

执行「身体部件」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
- **返回值**
    - `CcbBodyPartsResult`：字段。

<!-- ccb-lua-function:CcbCharactersApi.by_id -->
#### `CcbCharactersApi.by_id(id)` {#ccbcharactersapi-by_id}

执行「按 ID」操作。

- **参数**
    - `id`（`integer`，**必填**）：数值配置：「ID」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCharactersApi.can_see_location -->
#### `CcbCharactersApi.can_see_location(observer, position)` {#ccbcharactersapi-can_see_location}

判断是否可以「看见位置」。

- **参数**
    - `observer`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「观察者」。
    - `position`（`TripointCoord`，**必填**）：三维地图坐标：「坐标」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCharactersApi.cast_spell -->
#### `CcbCharactersApi.cast_spell(character, spell, options)` {#ccbcharactersapi-cast_spell}

执行「施放法术」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `spell`（`GameId`，**必填**）：强类型游戏 ID：「法术」。
    - `options`（`CcbCharacterCastSpellOptions`，可选）：字段：「选项」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCharactersApi.choose_body_part -->
#### `CcbCharactersApi.choose_body_part(character, options)` {#ccbcharactersapi-choose_body_part}

执行「选择身体部件」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `options`（`CcbCharacterBodyPartChoiceOptions`，可选）：字段：「选项」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCharactersApi.choose_technique -->
#### `CcbCharactersApi.choose_technique(attacker, target, options)` {#ccbcharactersapi-choose_technique}

执行「选择招式」操作。

- **参数**
    - `attacker`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「攻击者」。
    - `target`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「目标」。
    - `options`（`CcbTechniqueChoiceOptions`，可选）：字段：「选项」。
- **返回值**
    - `CcbTechniqueChoiceResult`：字段。

<!-- ccb-lua-function:CcbCharactersApi.consumption_count -->
#### `CcbCharactersApi.consumption_count(character, item, window)` {#ccbcharactersapi-consumption_count}

执行「consumption 数量」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `item`（`GameId`，可选）：强类型游戏 ID：「物品」。
    - `window`（`TimeDuration`，可选）：时长对象：「window」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCharactersApi.count_nearby -->
#### `CcbCharactersApi.count_nearby(origin, observer, options)` {#ccbcharactersapi-count_nearby}

统计「附近」数量。

- **参数**
    - `origin`（`TripointCoord`，**必填**）：三维地图坐标：「原点」。
    - `observer`（`GameHandle`，可选）：临时引用编号（`GameHandle`）：「观察者」。
    - `options`（`CcbCharacterCountNearbyOptions`，可选）：字段：「选项」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCharactersApi.coverage -->
#### `CcbCharactersApi.coverage(character, body_part)` {#ccbcharactersapi-coverage}

执行「覆盖率」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `body_part`（`GameId`，**必填**）：强类型游戏 ID：「身体部件」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCharactersApi.damage -->
#### `CcbCharactersApi.damage(character, damage_type, amount, options)` {#ccbcharactersapi-damage}

对角色造成指定伤害类型和数值的伤害。

- **参数**
    - `character`（`GameHandle`，**必填**）：目标角色 `GameHandle`。
    - `damage_type`（`GameId`，**必填**）：伤害类型 `GameId`（用 `services.types.id` 构造）。
    - `amount`（`number`，**必填**）：伤害数值。
    - `options`（`CcbCharacterDamageOptions`，可选）：可选附加参数（指定部位、无视护甲等）。
- **返回值**
    - 返回 `CcbResult`。

<!-- ccb-lua-function:CcbCharactersApi.die -->
#### `CcbCharactersApi.die(character, options)` {#ccbcharactersapi-die}

执行「死亡」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `options`（`CcbCharacterDieOptions`，可选）：字段：「选项」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCharactersApi.drop_weapon -->
#### `CcbCharactersApi.drop_weapon(character)` {#ccbcharactersapi-drop_weapon}

执行「丢弃武器」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCharactersApi.emit -->
#### `CcbCharactersApi.emit(character, emission, chance)` {#ccbcharactersapi-emit}

执行「释放」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `emission`（`string`，**必填**）：文本或 ID：「释放物」。
    - `chance`（`number`，可选）：数值配置：「概率」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCharactersApi.enchantment_value -->
#### `CcbCharactersApi.enchantment_value(character, key, base)` {#ccbcharactersapi-enchantment_value}

执行「附魔值」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `key`（`string`，**必填**）：文本或 ID：「键」。
    - `base`（`number`，可选）：数值配置：「基础」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCharactersApi.explosion -->
#### `CcbCharactersApi.explosion(character, options)` {#ccbcharactersapi-explosion}

执行「爆炸」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `options`（`CcbCharacterExplosionOptions`，可选）：字段：「选项」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCharactersApi.get_gender -->
#### `CcbCharactersApi.get_gender(character)` {#ccbcharactersapi-get_gender}

读取「gender」。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
- **返回值**
    - `CcbCharacterGenderResult`：字段。

<!-- ccb-lua-function:CcbCharactersApi.has_flag -->
#### `CcbCharactersApi.has_flag(character, flag)` {#ccbcharactersapi-has_flag}

判断是否拥有或存在「标记」。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `flag`（`GameId`，**必填**）：强类型游戏 ID：「标记」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCharactersApi.has_part_temp -->
#### `CcbCharactersApi.has_part_temp(character, body_part, minimum)` {#ccbcharactersapi-has_part_temp}

判断是否拥有或存在「部件温度」。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `body_part`（`GameId`，**必填**）：强类型游戏 ID：「身体部件」。
    - `minimum`（`number`，**必填**）：数值配置：「最小」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCharactersApi.has_profession -->
#### `CcbCharactersApi.has_profession(character, profession_id)` {#ccbcharactersapi-has_profession}

判断是否拥有或存在「职业」。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `profession_id`（`string`，**必填**）：文本或 ID：「职业 ID」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCharactersApi.heal -->
#### `CcbCharactersApi.heal(character, body_part, amount)` {#ccbcharactersapi-heal}

执行「治疗」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `body_part`（`GameId`，**必填**）：强类型游戏 ID：「身体部件」。
    - `amount`（`integer`，**必填**）：数值配置：「数量」。
- **返回值**
    - `CcbHealingResult`：字段。

<!-- ccb-lua-function:CcbCharactersApi.heal_all -->
#### `CcbCharactersApi.heal_all(character, amount)` {#ccbcharactersapi-heal_all}

给角色的所有身体部位统一回复指定血量。

- **参数**
    - `character`（`GameHandle`，**必填**）：角色 `GameHandle`。
    - `amount`（`integer`，**必填**）：回复血量整数。
- **返回值**
    - 返回 `CcbResult`。
- **常见用法**（给角色全身回复 10 点血）

  ```lua
  local ccb = require("ccb")
  local avatar = ccb.services.handles.avatar()
  if not avatar:is_valid() then return end
  local res = ccb.services.characters.heal_all(avatar, 10)
  if res.ok then ccb.services.message("感觉精神多了！") end
  ```

<!-- ccb-lua-function:CcbCharactersApi.hp -->
#### `CcbCharactersApi.hp(character, body_part)` {#ccbcharactersapi-hp}

执行「生命值」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `body_part`（`GameId`，**必填**）：强类型游戏 ID：「身体部件」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCharactersApi.hp_group -->
#### `CcbCharactersApi.hp_group(character, group)` {#ccbcharactersapi-hp_group}

执行「生命值分组」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `group`（`'ALL'|'ALL_MAJOR'|'ALL_MINOR'`，**必填**）：选项取值：「分组」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCharactersApi.hp_max -->
#### `CcbCharactersApi.hp_max(character, body_part)` {#ccbcharactersapi-hp_max}

执行「生命值最大」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `body_part`（`GameId`，**必填**）：强类型游戏 ID：「身体部件」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCharactersApi.hurt_all -->
#### `CcbCharactersApi.hurt_all(character, amount)` {#ccbcharactersapi-hurt_all}

执行「hurt all」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `amount`（`integer`，**必填**）：数值配置：「数量」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCharactersApi.intimidation -->
#### `CcbCharactersApi.intimidation(character)` {#ccbcharactersapi-intimidation}

执行「intimidation」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCharactersApi.is_alive -->
#### `CcbCharactersApi.is_alive(character)` {#ccbcharactersapi-is_alive}

检查是否满足「alive」。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCharactersApi.is_in_vehicle -->
#### `CcbCharactersApi.is_in_vehicle(character)` {#ccbcharactersapi-is_in_vehicle}

检查是否满足「内载具」。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCharactersApi.is_safe -->
#### `CcbCharactersApi.is_safe(character)` {#ccbcharactersapi-is_safe}

检查是否满足「安全」。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCharactersApi.is_underwater -->
#### `CcbCharactersApi.is_underwater(character)` {#ccbcharactersapi-is_underwater}

检查是否满足「underwater」。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCharactersApi.kill_experience -->
#### `CcbCharactersApi.kill_experience(character)` {#ccbcharactersapi-kill_experience}

执行「击杀 experience」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCharactersApi.knockback -->
#### `CcbCharactersApi.knockback(creature, options)` {#ccbcharactersapi-knockback}

执行「knockback」操作。

- **参数**
    - `creature`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「生物」。
    - `options`（`CcbCharacterKnockbackOptions`，可选）：字段：「选项」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCharactersApi.limb_score -->
#### `CcbCharactersApi.limb_score(character, score, body_part_type)` {#ccbcharactersapi-limb_score}

执行「limb 得分」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `score`（`GameId`，**必填**）：强类型游戏 ID：「得分」。
    - `body_part_type`（`string`，可选）：文本或 ID：「身体部件类型」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCharactersApi.modify_attributes -->
#### `CcbCharactersApi.modify_attributes(character, deltas)` {#ccbcharactersapi-modify_attributes}

调整「属性」。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `deltas`（`CcbCharacterAttributeMutation`，**必填**）：字段：「变化量」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCharactersApi.modify_kill_xp -->
#### `CcbCharactersApi.modify_kill_xp(character, delta)` {#ccbcharactersapi-modify_kill_xp}

调整「击杀 xp」。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `delta`（`integer`，**必填**）：数值配置：「变化量」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCharactersApi.nearby -->
#### `CcbCharactersApi.nearby(observer, options)` {#ccbcharactersapi-nearby}

执行「附近」操作。

- **参数**
    - `observer`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「观察者」。
    - `options`（`CcbCharacterNearbyOptions`，可选）：字段：「选项」。
- **返回值**
    - `CcbCharacterNearbyPage|CcbResult`：选项取值。

<!-- ccb-lua-function:CcbCharactersApi.open_topic -->
#### `CcbCharactersApi.open_topic(character, topic)` {#ccbcharactersapi-open_topic}

执行「打开对话主题」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `topic`（`string`，**必填**）：文本或 ID：「对话主题」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCharactersApi.pick_body_part -->
#### `CcbCharactersApi.pick_body_part(character, options)` {#ccbcharactersapi-pick_body_part}

执行「pick 身体部件」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `options`（`CcbCharacterBodyPartPickOptions`，可选）：字段：「选项」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCharactersApi.prevent_death -->
#### `CcbCharactersApi.prevent_death(character)` {#ccbcharactersapi-prevent_death}

执行「prevent 死亡」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCharactersApi.random_body_part -->
#### `CcbCharactersApi.random_body_part(character, main_parts_only)` {#ccbcharactersapi-random_body_part}

执行「随机身体部件」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `main_parts_only`（`boolean`，可选）：布尔开关：「main 部件仅」。
- **返回值**
    - `CcbBodyPartIdResult`：字段。

<!-- ccb-lua-function:CcbCharactersApi.ranged_attack -->
#### `CcbCharactersApi.ranged_attack(attacker, target)` {#ccbcharactersapi-ranged_attack}

执行「ranged 攻击」操作。

- **参数**
    - `attacker`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「攻击者」。
    - `target`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「目标」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCharactersApi.recalculate_enchantments -->
#### `CcbCharactersApi.recalculate_enchantments(character)` {#ccbcharactersapi-recalculate_enchantments}

执行「recalculate enchantments」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCharactersApi.set_attributes -->
#### `CcbCharactersApi.set_attributes(character, values)` {#ccbcharactersapi-set_attributes}

设置「属性」。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `values`（`CcbCharacterAttributeMutation`，**必填**）：字段：「数值」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCharactersApi.set_demographics -->
#### `CcbCharactersApi.set_demographics(character, updates)` {#ccbcharactersapi-set_demographics}

设置「demographics」。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `updates`（`CcbCharacterDemographicsUpdate`，**必填**）：字段：「updates」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCharactersApi.set_faction_relationship -->
#### `CcbCharactersApi.set_faction_relationship(source, target, relationship, enabled)` {#ccbcharactersapi-set_faction_relationship}

设置「派系 relationship」。

- **参数**
    - `source`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「来源」。
    - `target`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「目标」。
    - `relationship`（`string`，**必填**）：文本或 ID：「relationship」。
    - `enabled`（`boolean`，**必填**）：布尔开关：「已启用」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCharactersApi.set_gender -->
#### `CcbCharactersApi.set_gender(character, gender)` {#ccbcharactersapi-set_gender}

设置「gender」。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `gender`（`CcbCharacterGender`，**必填**）：字段：「gender」。
- **返回值**
    - `CcbCharacterSetGenderResult`：字段。

<!-- ccb-lua-function:CcbCharactersApi.set_hp -->
#### `CcbCharactersApi.set_hp(character, body_part, hp, native_fallback)` {#ccbcharactersapi-set_hp}

设置「生命值」。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `body_part`（`GameId`，**必填**）：强类型游戏 ID：「身体部件」。
    - `hp`（`integer`，**必填**）：数值配置：「生命值」。
    - `native_fallback`（`boolean`，可选）：布尔开关：「原生默认值」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCharactersApi.set_hp_group -->
#### `CcbCharactersApi.set_hp_group(character, group, hp)` {#ccbcharactersapi-set_hp_group}

设置「生命值分组」。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `group`（`'ALL'|'ALL_MAJOR'|'ALL_MINOR'`，**必填**）：选项取值：「分组」。
    - `hp`（`integer`，**必填**）：数值配置：「生命值」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCharactersApi.set_kill_xp -->
#### `CcbCharactersApi.set_kill_xp(character, value)` {#ccbcharactersapi-set_kill_xp}

设置「击杀 xp」。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `value`（`integer`，**必填**）：数值配置：「值」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCharactersApi.set_movement_mode -->
#### `CcbCharactersApi.set_movement_mode(character, mode)` {#ccbcharactersapi-set_movement_mode}

设置「移动模式」。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `mode`（`GameId`，**必填**）：强类型游戏 ID：「模式」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCharactersApi.snapshot -->
#### `CcbCharactersApi.snapshot(character, body_part_limit)` {#ccbcharactersapi-snapshot}

读取角色的血量、部位与核心属性快照。

- **参数**
    - `character`（`GameHandle`，**必填**）：角色 `GameHandle`。
    - `body_part_limit`（`integer`，可选）：可选的身体部位返回数量上限。
- **返回值**
    - 返回 `CcbResult`，成功时 `value` 为角色快照表。
- **常见用法**（安全读取角色状态快照）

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

执行「training offers」操作。

- **参数**
    - `trainer`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「trainer」。
    - `student`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「student」。
- **返回值**
    - `CcbCharacterTrainingOffersResult`：字段。

### CcbColorGradingMask

<!-- ccb-lua-class:CcbColorGradingMask -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17402</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17402)

用于描述「颜色分级遮罩」的平台接口或数据结构。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>color?</code> | <code>string&#124;integer[]</code> | 显示颜色名。 |
| <code>intensity?</code> | <code>number</code> | 数值配置（可选）：设置或读取「强度」。 |
| <code>opacity?</code> | <code>number</code> | 数值配置（可选）：设置或读取「opacity」。 |

### CcbConstantsApi

<!-- ccb-lua-class:CcbConstantsApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16272</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16272)

与「常量」相关的服务接口集合。

**函数与方法 (1):**

<!-- ccb-lua-function:CcbConstantsApi.snapshot -->
#### `CcbConstantsApi.snapshot()` {#ccbconstantsapi-snapshot}

读取当前状态快照。

- **参数**
    - 无需传参
- **返回值**
    - `table`：映射配置表。

### CcbCoordsApi

<!-- ccb-lua-class:CcbCoordsApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:71</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L71)

与「坐标」相关的服务接口集合。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>max_range_points</code> | <code>integer</code> | 数值配置：设置或读取「最大范围点列表」。 |

**函数与方法 (45):**

<!-- ccb-lua-function:CcbCoordsApi.box -->
#### `CcbCoordsApi.box(from, to, max_points)` {#ccbcoordsapi-box}

执行「矩形区域」操作。

- **参数**
    - `from`（`TripointCoord`，**必填**）：三维地图坐标：「起始」。
    - `to`（`TripointCoord`，**必填**）：三维地图坐标：「到」。
    - `max_points`（`integer`，**必填**）：数值配置：「最大点列表」。
- **返回值**
    - `TripointCoord[]`：列表数组。

<!-- ccb-lua-function:CcbCoordsApi.kinds -->
#### `CcbCoordsApi.kinds()` {#ccbcoordsapi-kinds}

执行「类型列表」操作。

- **参数**
    - 无需传参
- **返回值**
    - `string[]`：列表数组。

<!-- ccb-lua-function:CcbCoordsApi.line -->
#### `CcbCoordsApi.line(from, to, max_points)` {#ccbcoordsapi-line}

执行「连线」操作。

- **参数**
    - `from`（`PointCoord|TripointCoord`，**必填**）：选项取值：「起始」。
    - `to`（`PointCoord|TripointCoord`，**必填**）：选项取值：「到」。
    - `max_points`（`integer`，**必填**）：数值配置：「最大点列表」。
- **返回值**
    - `(PointCoord|TripointCoord)[]`：列表数组。

<!-- ccb-lua-function:CcbCoordsApi.point -->
#### `CcbCoordsApi.point(origin, scale, x, y)` {#ccbcoordsapi-point}

执行「点」操作。

- **参数**
    - `origin`（`string`，**必填**）：文本或 ID：「原点」。
    - `scale`（`string`，**必填**）：文本或 ID：「比例尺」。
    - `x`（`integer`，**必填**）：数值配置：「x」。
    - `y`（`integer`，**必填**）：数值配置：「y」。
- **返回值**
    - `PointCoord`：二维地图坐标。

<!-- ccb-lua-function:CcbCoordsApi.point_abs_ms -->
#### `CcbCoordsApi.point_abs_ms(x, y)` {#ccbcoordsapi-point_abs_ms}

执行「点绝对 ms」操作。

- **参数**
    - `x`（`integer`，**必填**）：数值配置：「x」。
    - `y`（`integer`，**必填**）：数值配置：「y」。
- **返回值**
    - `PointCoord`：二维地图坐标。

<!-- ccb-lua-function:CcbCoordsApi.point_abs_om -->
#### `CcbCoordsApi.point_abs_om(x, y)` {#ccbcoordsapi-point_abs_om}

执行「点绝对 om」操作。

- **参数**
    - `x`（`integer`，**必填**）：数值配置：「x」。
    - `y`（`integer`，**必填**）：数值配置：「y」。
- **返回值**
    - `PointCoord`：二维地图坐标。

<!-- ccb-lua-function:CcbCoordsApi.point_abs_omt -->
#### `CcbCoordsApi.point_abs_omt(x, y)` {#ccbcoordsapi-point_abs_omt}

执行「点绝对 omt」操作。

- **参数**
    - `x`（`integer`，**必填**）：数值配置：「x」。
    - `y`（`integer`，**必填**）：数值配置：「y」。
- **返回值**
    - `PointCoord`：二维地图坐标。

<!-- ccb-lua-function:CcbCoordsApi.point_abs_seg -->
#### `CcbCoordsApi.point_abs_seg(x, y)` {#ccbcoordsapi-point_abs_seg}

执行「点绝对 seg」操作。

- **参数**
    - `x`（`integer`，**必填**）：数值配置：「x」。
    - `y`（`integer`，**必填**）：数值配置：「y」。
- **返回值**
    - `PointCoord`：二维地图坐标。

<!-- ccb-lua-function:CcbCoordsApi.point_abs_sm -->
#### `CcbCoordsApi.point_abs_sm(x, y)` {#ccbcoordsapi-point_abs_sm}

执行「点绝对 sm」操作。

- **参数**
    - `x`（`integer`，**必填**）：数值配置：「x」。
    - `y`（`integer`，**必填**）：数值配置：「y」。
- **返回值**
    - `PointCoord`：二维地图坐标。

<!-- ccb-lua-function:CcbCoordsApi.point_bub_ms -->
#### `CcbCoordsApi.point_bub_ms(x, y)` {#ccbcoordsapi-point_bub_ms}

执行「点 bub ms」操作。

- **参数**
    - `x`（`integer`，**必填**）：数值配置：「x」。
    - `y`（`integer`，**必填**）：数值配置：「y」。
- **返回值**
    - `PointCoord`：二维地图坐标。

<!-- ccb-lua-function:CcbCoordsApi.point_bub_sm -->
#### `CcbCoordsApi.point_bub_sm(x, y)` {#ccbcoordsapi-point_bub_sm}

执行「点 bub sm」操作。

- **参数**
    - `x`（`integer`，**必填**）：数值配置：「x」。
    - `y`（`integer`，**必填**）：数值配置：「y」。
- **返回值**
    - `PointCoord`：二维地图坐标。

<!-- ccb-lua-function:CcbCoordsApi.point_om_ms -->
#### `CcbCoordsApi.point_om_ms(x, y)` {#ccbcoordsapi-point_om_ms}

执行「点 om ms」操作。

- **参数**
    - `x`（`integer`，**必填**）：数值配置：「x」。
    - `y`（`integer`，**必填**）：数值配置：「y」。
- **返回值**
    - `PointCoord`：二维地图坐标。

<!-- ccb-lua-function:CcbCoordsApi.point_om_omt -->
#### `CcbCoordsApi.point_om_omt(x, y)` {#ccbcoordsapi-point_om_omt}

执行「点 om omt」操作。

- **参数**
    - `x`（`integer`，**必填**）：数值配置：「x」。
    - `y`（`integer`，**必填**）：数值配置：「y」。
- **返回值**
    - `PointCoord`：二维地图坐标。

<!-- ccb-lua-function:CcbCoordsApi.point_om_sm -->
#### `CcbCoordsApi.point_om_sm(x, y)` {#ccbcoordsapi-point_om_sm}

执行「点 om sm」操作。

- **参数**
    - `x`（`integer`，**必填**）：数值配置：「x」。
    - `y`（`integer`，**必填**）：数值配置：「y」。
- **返回值**
    - `PointCoord`：二维地图坐标。

<!-- ccb-lua-function:CcbCoordsApi.point_omt_ms -->
#### `CcbCoordsApi.point_omt_ms(x, y)` {#ccbcoordsapi-point_omt_ms}

执行「点 omt ms」操作。

- **参数**
    - `x`（`integer`，**必填**）：数值配置：「x」。
    - `y`（`integer`，**必填**）：数值配置：「y」。
- **返回值**
    - `PointCoord`：二维地图坐标。

<!-- ccb-lua-function:CcbCoordsApi.point_omt_sm -->
#### `CcbCoordsApi.point_omt_sm(x, y)` {#ccbcoordsapi-point_omt_sm}

执行「点 omt sm」操作。

- **参数**
    - `x`（`integer`，**必填**）：数值配置：「x」。
    - `y`（`integer`，**必填**）：数值配置：「y」。
- **返回值**
    - `PointCoord`：二维地图坐标。

<!-- ccb-lua-function:CcbCoordsApi.point_rel_ms -->
#### `CcbCoordsApi.point_rel_ms(x, y)` {#ccbcoordsapi-point_rel_ms}

执行「点 rel ms」操作。

- **参数**
    - `x`（`integer`，**必填**）：数值配置：「x」。
    - `y`（`integer`，**必填**）：数值配置：「y」。
- **返回值**
    - `PointCoord`：二维地图坐标。

<!-- ccb-lua-function:CcbCoordsApi.point_rel_om -->
#### `CcbCoordsApi.point_rel_om(x, y)` {#ccbcoordsapi-point_rel_om}

执行「点 rel om」操作。

- **参数**
    - `x`（`integer`，**必填**）：数值配置：「x」。
    - `y`（`integer`，**必填**）：数值配置：「y」。
- **返回值**
    - `PointCoord`：二维地图坐标。

<!-- ccb-lua-function:CcbCoordsApi.point_rel_omt -->
#### `CcbCoordsApi.point_rel_omt(x, y)` {#ccbcoordsapi-point_rel_omt}

执行「点 rel omt」操作。

- **参数**
    - `x`（`integer`，**必填**）：数值配置：「x」。
    - `y`（`integer`，**必填**）：数值配置：「y」。
- **返回值**
    - `PointCoord`：二维地图坐标。

<!-- ccb-lua-function:CcbCoordsApi.point_rel_seg -->
#### `CcbCoordsApi.point_rel_seg(x, y)` {#ccbcoordsapi-point_rel_seg}

执行「点 rel seg」操作。

- **参数**
    - `x`（`integer`，**必填**）：数值配置：「x」。
    - `y`（`integer`，**必填**）：数值配置：「y」。
- **返回值**
    - `PointCoord`：二维地图坐标。

<!-- ccb-lua-function:CcbCoordsApi.point_rel_sm -->
#### `CcbCoordsApi.point_rel_sm(x, y)` {#ccbcoordsapi-point_rel_sm}

执行「点 rel sm」操作。

- **参数**
    - `x`（`integer`，**必填**）：数值配置：「x」。
    - `y`（`integer`，**必填**）：数值配置：「y」。
- **返回值**
    - `PointCoord`：二维地图坐标。

<!-- ccb-lua-function:CcbCoordsApi.point_sm_ms -->
#### `CcbCoordsApi.point_sm_ms(x, y)` {#ccbcoordsapi-point_sm_ms}

执行「点 sm ms」操作。

- **参数**
    - `x`（`integer`，**必填**）：数值配置：「x」。
    - `y`（`integer`，**必填**）：数值配置：「y」。
- **返回值**
    - `PointCoord`：二维地图坐标。

<!-- ccb-lua-function:CcbCoordsApi.project_combine -->
#### `CcbCoordsApi.project_combine(coarse, remainder)` {#ccbcoordsapi-project_combine}

执行「投影合并」操作。

- **参数**
    - `coarse`（`PointCoord|TripointCoord`，**必填**）：选项取值：「coarse」。
    - `remainder`（`PointCoord|TripointCoord`，**必填**）：选项取值：「remainder」。
- **返回值**
    - `PointCoord|TripointCoord`：选项取值。

<!-- ccb-lua-function:CcbCoordsApi.project_remain -->
#### `CcbCoordsApi.project_remain(value, scale)` {#ccbcoordsapi-project_remain}

执行「投影余数」操作。

- **参数**
    - `value`（`PointCoord|TripointCoord`，**必填**）：选项取值：「值」。
    - `scale`（`string`，**必填**）：文本或 ID：「比例尺」。
- **返回值**
    - `PointCoord|TripointCoord`：选项取值。

<!-- ccb-lua-function:CcbCoordsApi.project_to -->
#### `CcbCoordsApi.project_to(value, scale)` {#ccbcoordsapi-project_to}

执行「投影到」操作。

- **参数**
    - `value`（`PointCoord|TripointCoord`，**必填**）：选项取值：「值」。
    - `scale`（`string`，**必填**）：文本或 ID：「比例尺」。
- **返回值**
    - `PointCoord|TripointCoord`：选项取值。

<!-- ccb-lua-function:CcbCoordsApi.rectangle -->
#### `CcbCoordsApi.rectangle(from, to, max_points)` {#ccbcoordsapi-rectangle}

执行「rectangle」操作。

- **参数**
    - `from`（`PointCoord`，**必填**）：二维地图坐标：「起始」。
    - `to`（`PointCoord`，**必填**）：二维地图坐标：「到」。
    - `max_points`（`integer`，**必填**）：数值配置：「最大点列表」。
- **返回值**
    - `PointCoord[]`：列表数组。

<!-- ccb-lua-function:CcbCoordsApi.tripoint -->
#### `CcbCoordsApi.tripoint(origin, scale, x, y, z)` {#ccbcoordsapi-tripoint}

执行「三维坐标」操作。

- **参数**
    - `origin`（`string`，**必填**）：文本或 ID：「原点」。
    - `scale`（`string`，**必填**）：文本或 ID：「比例尺」。
    - `x`（`integer`，**必填**）：数值配置：「x」。
    - `y`（`integer`，**必填**）：数值配置：「y」。
    - `z`（`integer`，**必填**）：数值配置：「z」。
- **返回值**
    - `TripointCoord`：三维地图坐标。

<!-- ccb-lua-function:CcbCoordsApi.tripoint_abs_ms -->
#### `CcbCoordsApi.tripoint_abs_ms(x, y, z)` {#ccbcoordsapi-tripoint_abs_ms}

执行「三维坐标绝对 ms」操作。

- **参数**
    - `x`（`integer`，**必填**）：数值配置：「x」。
    - `y`（`integer`，**必填**）：数值配置：「y」。
    - `z`（`integer`，**必填**）：数值配置：「z」。
- **返回值**
    - `TripointCoord`：三维地图坐标。

<!-- ccb-lua-function:CcbCoordsApi.tripoint_abs_om -->
#### `CcbCoordsApi.tripoint_abs_om(x, y, z)` {#ccbcoordsapi-tripoint_abs_om}

执行「三维坐标绝对 om」操作。

- **参数**
    - `x`（`integer`，**必填**）：数值配置：「x」。
    - `y`（`integer`，**必填**）：数值配置：「y」。
    - `z`（`integer`，**必填**）：数值配置：「z」。
- **返回值**
    - `TripointCoord`：三维地图坐标。

<!-- ccb-lua-function:CcbCoordsApi.tripoint_abs_omt -->
#### `CcbCoordsApi.tripoint_abs_omt(x, y, z)` {#ccbcoordsapi-tripoint_abs_omt}

执行「三维坐标绝对 omt」操作。

- **参数**
    - `x`（`integer`，**必填**）：数值配置：「x」。
    - `y`（`integer`，**必填**）：数值配置：「y」。
    - `z`（`integer`，**必填**）：数值配置：「z」。
- **返回值**
    - `TripointCoord`：三维地图坐标。

<!-- ccb-lua-function:CcbCoordsApi.tripoint_abs_seg -->
#### `CcbCoordsApi.tripoint_abs_seg(x, y, z)` {#ccbcoordsapi-tripoint_abs_seg}

执行「三维坐标绝对 seg」操作。

- **参数**
    - `x`（`integer`，**必填**）：数值配置：「x」。
    - `y`（`integer`，**必填**）：数值配置：「y」。
    - `z`（`integer`，**必填**）：数值配置：「z」。
- **返回值**
    - `TripointCoord`：三维地图坐标。

<!-- ccb-lua-function:CcbCoordsApi.tripoint_abs_sm -->
#### `CcbCoordsApi.tripoint_abs_sm(x, y, z)` {#ccbcoordsapi-tripoint_abs_sm}

执行「三维坐标绝对 sm」操作。

- **参数**
    - `x`（`integer`，**必填**）：数值配置：「x」。
    - `y`（`integer`，**必填**）：数值配置：「y」。
    - `z`（`integer`，**必填**）：数值配置：「z」。
- **返回值**
    - `TripointCoord`：三维地图坐标。

<!-- ccb-lua-function:CcbCoordsApi.tripoint_bub_ms -->
#### `CcbCoordsApi.tripoint_bub_ms(x, y, z)` {#ccbcoordsapi-tripoint_bub_ms}

执行「三维坐标 bub ms」操作。

- **参数**
    - `x`（`integer`，**必填**）：数值配置：「x」。
    - `y`（`integer`，**必填**）：数值配置：「y」。
    - `z`（`integer`，**必填**）：数值配置：「z」。
- **返回值**
    - `TripointCoord`：三维地图坐标。

<!-- ccb-lua-function:CcbCoordsApi.tripoint_bub_sm -->
#### `CcbCoordsApi.tripoint_bub_sm(x, y, z)` {#ccbcoordsapi-tripoint_bub_sm}

执行「三维坐标 bub sm」操作。

- **参数**
    - `x`（`integer`，**必填**）：数值配置：「x」。
    - `y`（`integer`，**必填**）：数值配置：「y」。
    - `z`（`integer`，**必填**）：数值配置：「z」。
- **返回值**
    - `TripointCoord`：三维地图坐标。

<!-- ccb-lua-function:CcbCoordsApi.tripoint_om_ms -->
#### `CcbCoordsApi.tripoint_om_ms(x, y, z)` {#ccbcoordsapi-tripoint_om_ms}

执行「三维坐标 om ms」操作。

- **参数**
    - `x`（`integer`，**必填**）：数值配置：「x」。
    - `y`（`integer`，**必填**）：数值配置：「y」。
    - `z`（`integer`，**必填**）：数值配置：「z」。
- **返回值**
    - `TripointCoord`：三维地图坐标。

<!-- ccb-lua-function:CcbCoordsApi.tripoint_om_omt -->
#### `CcbCoordsApi.tripoint_om_omt(x, y, z)` {#ccbcoordsapi-tripoint_om_omt}

执行「三维坐标 om omt」操作。

- **参数**
    - `x`（`integer`，**必填**）：数值配置：「x」。
    - `y`（`integer`，**必填**）：数值配置：「y」。
    - `z`（`integer`，**必填**）：数值配置：「z」。
- **返回值**
    - `TripointCoord`：三维地图坐标。

<!-- ccb-lua-function:CcbCoordsApi.tripoint_om_sm -->
#### `CcbCoordsApi.tripoint_om_sm(x, y, z)` {#ccbcoordsapi-tripoint_om_sm}

执行「三维坐标 om sm」操作。

- **参数**
    - `x`（`integer`，**必填**）：数值配置：「x」。
    - `y`（`integer`，**必填**）：数值配置：「y」。
    - `z`（`integer`，**必填**）：数值配置：「z」。
- **返回值**
    - `TripointCoord`：三维地图坐标。

<!-- ccb-lua-function:CcbCoordsApi.tripoint_omt_ms -->
#### `CcbCoordsApi.tripoint_omt_ms(x, y, z)` {#ccbcoordsapi-tripoint_omt_ms}

执行「三维坐标 omt ms」操作。

- **参数**
    - `x`（`integer`，**必填**）：数值配置：「x」。
    - `y`（`integer`，**必填**）：数值配置：「y」。
    - `z`（`integer`，**必填**）：数值配置：「z」。
- **返回值**
    - `TripointCoord`：三维地图坐标。

<!-- ccb-lua-function:CcbCoordsApi.tripoint_omt_sm -->
#### `CcbCoordsApi.tripoint_omt_sm(x, y, z)` {#ccbcoordsapi-tripoint_omt_sm}

执行「三维坐标 omt sm」操作。

- **参数**
    - `x`（`integer`，**必填**）：数值配置：「x」。
    - `y`（`integer`，**必填**）：数值配置：「y」。
    - `z`（`integer`，**必填**）：数值配置：「z」。
- **返回值**
    - `TripointCoord`：三维地图坐标。

<!-- ccb-lua-function:CcbCoordsApi.tripoint_rel_ms -->
#### `CcbCoordsApi.tripoint_rel_ms(x, y, z)` {#ccbcoordsapi-tripoint_rel_ms}

执行「三维坐标 rel ms」操作。

- **参数**
    - `x`（`integer`，**必填**）：数值配置：「x」。
    - `y`（`integer`，**必填**）：数值配置：「y」。
    - `z`（`integer`，**必填**）：数值配置：「z」。
- **返回值**
    - `TripointCoord`：三维地图坐标。

<!-- ccb-lua-function:CcbCoordsApi.tripoint_rel_om -->
#### `CcbCoordsApi.tripoint_rel_om(x, y, z)` {#ccbcoordsapi-tripoint_rel_om}

执行「三维坐标 rel om」操作。

- **参数**
    - `x`（`integer`，**必填**）：数值配置：「x」。
    - `y`（`integer`，**必填**）：数值配置：「y」。
    - `z`（`integer`，**必填**）：数值配置：「z」。
- **返回值**
    - `TripointCoord`：三维地图坐标。

<!-- ccb-lua-function:CcbCoordsApi.tripoint_rel_omt -->
#### `CcbCoordsApi.tripoint_rel_omt(x, y, z)` {#ccbcoordsapi-tripoint_rel_omt}

执行「三维坐标 rel omt」操作。

- **参数**
    - `x`（`integer`，**必填**）：数值配置：「x」。
    - `y`（`integer`，**必填**）：数值配置：「y」。
    - `z`（`integer`，**必填**）：数值配置：「z」。
- **返回值**
    - `TripointCoord`：三维地图坐标。

<!-- ccb-lua-function:CcbCoordsApi.tripoint_rel_seg -->
#### `CcbCoordsApi.tripoint_rel_seg(x, y, z)` {#ccbcoordsapi-tripoint_rel_seg}

执行「三维坐标 rel seg」操作。

- **参数**
    - `x`（`integer`，**必填**）：数值配置：「x」。
    - `y`（`integer`，**必填**）：数值配置：「y」。
    - `z`（`integer`，**必填**）：数值配置：「z」。
- **返回值**
    - `TripointCoord`：三维地图坐标。

<!-- ccb-lua-function:CcbCoordsApi.tripoint_rel_sm -->
#### `CcbCoordsApi.tripoint_rel_sm(x, y, z)` {#ccbcoordsapi-tripoint_rel_sm}

执行「三维坐标 rel sm」操作。

- **参数**
    - `x`（`integer`，**必填**）：数值配置：「x」。
    - `y`（`integer`，**必填**）：数值配置：「y」。
    - `z`（`integer`，**必填**）：数值配置：「z」。
- **返回值**
    - `TripointCoord`：三维地图坐标。

<!-- ccb-lua-function:CcbCoordsApi.tripoint_sm_ms -->
#### `CcbCoordsApi.tripoint_sm_ms(x, y, z)` {#ccbcoordsapi-tripoint_sm_ms}

执行「三维坐标 sm ms」操作。

- **参数**
    - `x`（`integer`，**必填**）：数值配置：「x」。
    - `y`（`integer`，**必填**）：数值配置：「y」。
    - `z`（`integer`，**必填**）：数值配置：「z」。
- **返回值**
    - `TripointCoord`：三维地图坐标。

### CcbCraftingApi

<!-- ccb-lua-class:CcbCraftingApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19796</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19796)

与「制作」相关的服务接口集合。

**函数与方法 (1):**

<!-- ccb-lua-function:CcbCraftingApi.start -->
#### `CcbCraftingApi.start(character, recipe, batch, continue_while_possible)` {#ccbcraftingapi-start}

执行「开始」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `recipe`（`GameId`，**必填**）：强类型游戏 ID：「配方」。
    - `batch`（`integer`，可选）：数值配置：「批量」。
    - `continue_while_possible`（`boolean`，可选）：布尔开关：「continue while possible」。
- **返回值**
    - `CcbCraftingStartResult`：字段。

### CcbCraftingStartResult

<!-- ccb-lua-class:CcbCraftingStartResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19793</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19793) · **继承:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

用于描述「制作开始结果」的平台接口或数据结构。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>value?</code> | <code>CcbCraftingStartValue</code> | 操作成功时返回的具体结果数据。 |

### CcbCraftingStartValue

<!-- ccb-lua-class:CcbCraftingStartValue -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19786</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19786)

用于描述「制作开始值」的平台接口或数据结构。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>recipe</code> | <code>GameId</code> | 强类型游戏 ID：设置或读取「配方」。 |
| <code>batch</code> | <code>integer</code> | 数值配置：设置或读取「批量」。 |
| <code>continue_while_possible</code> | <code>boolean</code> | 布尔开关：设置或读取「continue while possible」。 |
| <code>craft_activity_active</code> | <code>boolean</code> | 布尔开关：设置或读取「制作活动启用」。 |
| <code>activity?</code> | <code>GameId</code> | 强类型游戏 ID（可选）：设置或读取「活动」。 |

### CcbCreatureDamageOptions

<!-- ccb-lua-class:CcbCreatureDamageOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14666</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14666) · **继承:** [<code>CcbCharacterDamageOptions</code>](#ccbcharacterdamageoptions)

用于描述「生物伤害选项」的平台接口或数据结构。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>source?</code> | <code>GameHandle</code> | 临时引用编号（`GameHandle`）（可选）：设置或读取「来源」。 |

### CcbCreatureNearbyOptions

<!-- ccb-lua-class:CcbCreatureNearbyOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:489</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L489)

用于描述「生物附近选项」的平台接口或数据结构。

**字段 (9):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「偏移」。 |
| <code>limit?</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>radius?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「半径」。 |
| <code>visible_only?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「可见仅」。 |
| <code>include_avatar?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「include 主角」。 |
| <code>include_hallucinations?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「include hallucinations」。 |
| <code>kind?</code> | <code>&#x27;any&#x27;&#124;&#x27;character&#x27;&#124;&#x27;avatar&#x27;&#124;&#x27;npc&#x27;&#124;&#x27;monster&#x27;</code> | 选项取值（可选）：设置或读取「类型」。 |
| <code>attitude?</code> | <code>&#x27;any&#x27;&#124;&#x27;hostile&#x27;</code> | 选项取值（可选）：设置或读取「态度」。 |
| <code>origin?</code> | <code>TripointCoord</code> | 三维地图坐标（可选）：设置或读取「原点」。 |

### CcbCreatureNearbyPage

<!-- ccb-lua-class:CcbCreatureNearbyPage -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:20526</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20526)

用于描述「生物附近分页」的平台接口或数据结构。

**字段 (14):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>items</code> | <code>table[]</code> | 当前页返回的结果数组。 |
| <code>total</code> | <code>integer</code> | 匹配条件的总条目数。 |
| <code>returned</code> | <code>integer</code> | 当前这一页实际返回的条目数。 |
| <code>offset</code> | <code>integer</code> | 数值配置：设置或读取「偏移」。 |
| <code>radius</code> | <code>integer</code> | 数值配置：设置或读取「半径」。 |
| <code>limit</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>kind</code> | <code>string</code> | 文本或 ID：设置或读取「类型」。 |
| <code>attitude</code> | <code>string</code> | 文本或 ID：设置或读取「态度」。 |
| <code>origin</code> | <code>TripointCoord</code> | 三维地图坐标：设置或读取「原点」。 |
| <code>visible_only</code> | <code>boolean</code> | 布尔开关：设置或读取「可见仅」。 |
| <code>include_avatar</code> | <code>boolean</code> | 布尔开关：设置或读取「include 主角」。 |
| <code>include_hallucinations</code> | <code>boolean</code> | 布尔开关：设置或读取「include hallucinations」。 |
| <code>has_more</code> | <code>boolean</code> | 布尔开关：设置或读取「是否拥有 more」。 |
| <code>truncated</code> | <code>boolean</code> | 结果是否因超过上限而被截断。 |

### CcbCreatureSnapshot

<!-- ccb-lua-class:CcbCreatureSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:20487</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20487)

用于描述「生物快照」的平台接口或数据结构。

**字段 (37):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>color_grading_mask?</code> | <code>CcbColorGradingMask</code> | 字段（可选）：设置或读取「颜色分级遮罩」。 |
| <code>kind</code> | <code>&#x27;avatar&#x27;&#124;&#x27;npc&#x27;&#124;&#x27;monster&#x27;&#124;&#x27;creature&#x27;</code> | 选项取值：设置或读取「类型」。 |
| <code>size</code> | <code>&#x27;tiny&#x27;&#124;&#x27;small&#x27;&#124;&#x27;medium&#x27;&#124;&#x27;large&#x27;&#124;&#x27;huge&#x27;&#124;&#x27;unknown&#x27;</code> | 选项取值：设置或读取「大小」。 |
| <code>name</code> | <code>string</code> | 显示名称（或稳定名称）。 |
| <code>display_name</code> | <code>string</code> | 文本或 ID：设置或读取「显示名称」。 |
| <code>position</code> | <code>TripointCoord</code> | 三维地图坐标：设置或读取「坐标」。 |
| <code>outside</code> | <code>boolean</code> | 布尔开关：设置或读取「outside」。 |
| <code>visible?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「可见」。 |
| <code>distance?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「距离」。 |
| <code>attitude?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「态度」。 |
| <code>dead</code> | <code>boolean</code> | 布尔开关：设置或读取「dead」。 |
| <code>hallucination</code> | <code>boolean</code> | 布尔开关：设置或读取「幻觉」。 |
| <code>hp</code> | <code>integer</code> | 数值配置：设置或读取「生命值」。 |
| <code>hp_max</code> | <code>integer</code> | 数值配置：设置或读取「生命值最大」。 |
| <code>hp_percent</code> | <code>integer</code> | 数值配置：设置或读取「生命值 percent」。 |
| <code>moves</code> | <code>integer</code> | 数值配置：设置或读取「耗时」。 |
| <code>pain</code> | <code>integer</code> | 数值配置：设置或读取「疼痛」。 |
| <code>perceived_pain</code> | <code>integer</code> | 数值配置：设置或读取「perceived 疼痛」。 |
| <code>speed</code> | <code>integer</code> | 数值配置：设置或读取「速度」。 |
| <code>power_rating</code> | <code>number</code> | 数值配置：设置或读取「威力 rating」。 |
| <code>speed_rating</code> | <code>number</code> | 数值配置：设置或读取「速度 rating」。 |
| <code>ranged_target_size</code> | <code>number</code> | 数值配置：设置或读取「ranged 目标大小」。 |
| <code>underwater</code> | <code>boolean</code> | 布尔开关：设置或读取「underwater」。 |
| <code>on_ground</code> | <code>boolean</code> | 布尔开关：设置或读取「在 ground」。 |
| <code>digging</code> | <code>boolean</code> | 布尔开关：设置或读取「digging」。 |
| <code>warm</code> | <code>boolean</code> | 布尔开关：设置或读取「warm」。 |
| <code>has_weapon</code> | <code>boolean</code> | 布尔开关：设置或读取「是否拥有武器」。 |
| <code>effect_count</code> | <code>integer</code> | 数值配置：设置或读取「状态效果数量」。 |
| <code>type_id</code> | <code>string</code> | 文本或 ID：设置或读取「类型 ID」。 |
| <code>friendly?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「友好」。 |
| <code>friendly_value?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「友好值」。 |
| <code>anger?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「愤怒」。 |
| <code>morale?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「士气」。 |
| <code>difficulty?</code> | <code>number</code> | 数值配置（可选）：设置或读取「难度」。 |
| <code>grab_strength?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「grab 强度」。 |
| <code>size_index?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「大小索引」。 |
| <code>vision_range?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「vision 范围」。 |

### CcbCreatureTeleportResult

<!-- ccb-lua-class:CcbCreatureTeleportResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15411</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15411) · **继承:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

用于描述「生物 teleport 结果」的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>value?</code> | <code>CcbCreatureTeleportValue</code> | 操作成功时返回的具体结果数据。 |
| <code>error?</code> | <code>CcbPlatformResultError</code> | 操作失败时的错误信息表（含 `code` 和 `message`）。 |

### CcbCreatureTeleportValue

<!-- ccb-lua-class:CcbCreatureTeleportValue -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15403</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15403)

用于描述「生物 teleport 值」的平台接口或数据结构。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>accepted</code> | <code>boolean</code> | 布尔开关：设置或读取「accepted」。 |
| <code>changed</code> | <code>boolean</code> | 布尔开关：设置或读取「变更」。 |
| <code>scope</code> | <code>&#x27;avatar&#x27;&#124;&#x27;npc&#x27;&#124;&#x27;monster&#x27;&#124;&#x27;creature&#x27;</code> | 选项取值：设置或读取「作用域」。 |
| <code>handle</code> | <code>GameHandle</code> | 临时引用编号（`GameHandle`）：设置或读取「临时句柄」。 |
| <code>position</code> | <code>TripointCoord</code> | 三维地图坐标：设置或读取「坐标」。 |
| <code>overmap_terrain</code> | <code>TripointCoord</code> | 三维地图坐标：设置或读取「大地图地形」。 |

### CcbCreaturesApi

<!-- ccb-lua-class:CcbCreaturesApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:20542</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20542)

面向所有生物（玩家、NPC、怪物）的通用服务：查找附近目标、判断视野、伤害、治疗与标签检测。

**函数与方法 (17):**

<!-- ccb-lua-function:CcbCreaturesApi.at -->
#### `CcbCreaturesApi.at(position, allow_hallucination)` {#ccbcreaturesapi-at}

执行「at」操作。

- **参数**
    - `position`（`TripointCoord`，**必填**）：三维地图坐标：「坐标」。
    - `allow_hallucination`（`boolean`，可选）：布尔开关：「允许幻觉」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCreaturesApi.avatar -->
#### `CcbCreaturesApi.avatar()` {#ccbcreaturesapi-avatar}

执行「主角」操作。

- **参数**
    - 无需传参
- **返回值**
    - `GameHandle`：临时引用编号（`GameHandle`）。

<!-- ccb-lua-function:CcbCreaturesApi.can_see -->
#### `CcbCreaturesApi.can_see(observer, target)` {#ccbcreaturesapi-can_see}

判断是否可以「看见」。

- **参数**
    - `observer`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「观察者」。
    - `target`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「目标」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCreaturesApi.damage -->
#### `CcbCreaturesApi.damage(target, damage_type, amount, options)` {#ccbcreaturesapi-damage}

对任意生物（玩家、NPC 或怪物）造成伤害。

- **参数**
    - `target`（`GameHandle`，**必填**）：目标生物 `GameHandle`。
    - `damage_type`（`GameId`，**必填**）：伤害类型 `GameId`。
    - `amount`（`number`，**必填**）：伤害数值。
    - `options`（`CcbCreatureDamageOptions`，可选）：可选参数。
- **返回值**
    - 返回 `CcbResult`。

<!-- ccb-lua-function:CcbCreaturesApi.get_color_grading_mask -->
#### `CcbCreaturesApi.get_color_grading_mask(handle)` {#ccbcreaturesapi-get_color_grading_mask}

读取「颜色分级遮罩」。

- **参数**
    - `handle`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「临时句柄」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCreaturesApi.has_body_type -->
#### `CcbCreaturesApi.has_body_type(creature, body_type)` {#ccbcreaturesapi-has_body_type}

判断是否拥有或存在「身体类型」。

- **参数**
    - `creature`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「生物」。
    - `body_type`（`string`，**必填**）：文本或 ID：「身体类型」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCreaturesApi.has_flag -->
#### `CcbCreaturesApi.has_flag(creature, flag)` {#ccbcreaturesapi-has_flag}

判断是否拥有或存在「标记」。

- **参数**
    - `creature`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「生物」。
    - `flag`（`GameId`，**必填**）：强类型游戏 ID：「标记」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCreaturesApi.has_flag_text -->
#### `CcbCreaturesApi.has_flag_text(creature, flag)` {#ccbcreaturesapi-has_flag_text}

判断是否拥有或存在「标记文本」。

- **参数**
    - `creature`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「生物」。
    - `flag`（`string`，**必填**）：文本或 ID：「标记」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCreaturesApi.has_line_of_sight -->
#### `CcbCreaturesApi.has_line_of_sight(observer, target)` {#ccbcreaturesapi-has_line_of_sight}

判断是否拥有或存在「连线的视线」。

- **参数**
    - `observer`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「观察者」。
    - `target`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「目标」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCreaturesApi.has_species -->
#### `CcbCreaturesApi.has_species(creature, species)` {#ccbcreaturesapi-has_species}

判断是否拥有或存在「物种」。

- **参数**
    - `creature`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「生物」。
    - `species`（`GameId`，**必填**）：强类型游戏 ID：「物种」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCreaturesApi.heal -->
#### `CcbCreaturesApi.heal(target, body_part, amount)` {#ccbcreaturesapi-heal}

执行「治疗」操作。

- **参数**
    - `target`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「目标」。
    - `body_part`（`GameId`，**必填**）：强类型游戏 ID：「身体部件」。
    - `amount`（`integer`，**必填**）：数值配置：「数量」。
- **返回值**
    - `CcbHealingResult`：字段。

<!-- ccb-lua-function:CcbCreaturesApi.nearby -->
#### `CcbCreaturesApi.nearby(observer, options)` {#ccbcreaturesapi-nearby}

查询某只生物周围一定半径内的其他生物列表。

- **参数**
    - `observer`（`GameHandle`，**必填**）：作为中心点的生物 `GameHandle`。
    - `options`（`CcbCreatureNearbyOptions`，可选）：筛选条件（`radius`、`kind` 等）。
- **返回值**
    - 注意：成功时直接返回含 `items` 的列表表；仅出错时返回 `{ ok = false, error = ... }`。
- **常见用法**（查找主角周围 12 格内的怪物）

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

执行「玩家是否能看见」操作。

- **参数**
    - `target`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「目标」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCreaturesApi.set_color_grading_mask -->
#### `CcbCreaturesApi.set_color_grading_mask(handle, mask)` {#ccbcreaturesapi-set_color_grading_mask}

设置「颜色分级遮罩」。

- **参数**
    - `handle`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「临时句柄」。
    - `mask`（`CcbColorGradingMask`，可选）：字段：「遮罩」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCreaturesApi.snapshot -->
#### `CcbCreaturesApi.snapshot(handle)` {#ccbcreaturesapi-snapshot}

读取当前状态快照。

- **参数**
    - `handle`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「临时句柄」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCreaturesApi.visible_monsters -->
#### `CcbCreaturesApi.visible_monsters(observer, direction)` {#ccbcreaturesapi-visible_monsters}

执行「可见怪物」操作。

- **参数**
    - `observer`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「观察者」。
    - `direction`（`string`，**必填**）：文本或 ID：「方向」。
- **返回值**
    - `CcbVisibleMonsterSummary|CcbResult`：选项取值。

<!-- ccb-lua-function:CcbCreaturesApi.volume_ml -->
#### `CcbCreaturesApi.volume_ml(creature)` {#ccbcreaturesapi-volume_ml}

执行「体积毫升」操作。

- **参数**
    - `creature`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「生物」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

### CcbDamageResult

<!-- ccb-lua-class:CcbDamageResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14680</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14680) · **继承:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

用于描述「伤害结果」的平台接口或数据结构。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>value?</code> | <code>CcbDamageValue</code> | 操作成功时返回的具体结果数据。 |

### CcbDamageValue

<!-- ccb-lua-class:CcbDamageValue -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14669</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14669)

用于描述「伤害值」的平台接口或数据结构。

**字段 (9):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>damage_type</code> | <code>GameId</code> | 强类型游戏 ID：设置或读取「伤害类型」。 |
| <code>body_part</code> | <code>GameId</code> | 强类型游戏 ID：设置或读取「身体部件」。 |
| <code>requested</code> | <code>number</code> | 数值配置：设置或读取「请求的」。 |
| <code>before</code> | <code>integer</code> | 数值配置：设置或读取「之前」。 |
| <code>after</code> | <code>integer</code> | 数值配置：设置或读取「之后」。 |
| <code>dealt</code> | <code>integer</code> | 数值配置：设置或读取「dealt」。 |
| <code>total_dealt</code> | <code>integer</code> | 数值配置：设置或读取「总数 dealt」。 |
| <code>changed</code> | <code>boolean</code> | 布尔开关：设置或读取「变更」。 |
| <code>source?</code> | <code>GameHandle</code> | 临时引用编号（`GameHandle`）（可选）：设置或读取「来源」。 |

### CcbEffectAddOptions

<!-- ccb-lua-class:CcbEffectAddOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18921</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18921)

用于描述「状态效果添加选项」的平台接口或数据结构。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>body_part?</code> | <code>GameId</code> | 强类型游戏 ID（可选）：设置或读取「身体部件」。 |
| <code>permanent?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「permanent」。 |
| <code>intensity?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「强度」。 |
| <code>force?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「强制」。 |

### CcbEffectRelatedIdPage

<!-- ccb-lua-class:CcbEffectRelatedIdPage -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19300</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19300)

用于描述「状态效果 related ID 分页」的平台接口或数据结构。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>items</code> | <code>GameId[]</code> | 当前页返回的结果数组。 |
| <code>total</code> | <code>integer</code> | 匹配条件的总条目数。 |
| <code>returned</code> | <code>integer</code> | 当前这一页实际返回的条目数。 |
| <code>truncated</code> | <code>boolean</code> | 结果是否因超过上限而被截断。 |

### CcbEffectRemovePainDeltaOptions

<!-- ccb-lua-class:CcbEffectRemovePainDeltaOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19405</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19405)

用于描述「状态效果移除疼痛变化量选项」的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>body_part?</code> | <code>GameId&#124;string</code> | 选项取值（可选）：设置或读取「身体部件」。 |
| <code>exact_base?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「精确基础」。 |

### CcbEffectResistanceIds

<!-- ccb-lua-class:CcbEffectResistanceIds -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19306</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19306)

用于描述「状态效果抗性ID 列表」的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>mutations</code> | <code>CcbEffectRelatedIdPage</code> | 字段：设置或读取「突变」。 |
| <code>effects</code> | <code>CcbEffectRelatedIdPage</code> | 字段：设置或读取「状态效果」。 |

### CcbEffectSnapshot

<!-- ccb-lua-class:CcbEffectSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19310</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19310)

用于描述「状态效果快照」的平台接口或数据结构。

**字段 (23):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>GameId</code> | 唯一标识 ID。 |
| <code>name</code> | <code>string</code> | 显示名称（或稳定名称）。 |
| <code>description</code> | <code>string</code> | 可读说明文字。 |
| <code>short_description</code> | <code>string</code> | 文本或 ID：设置或读取「short 说明」。 |
| <code>mod_source</code> | <code>string</code> | 文本或 ID：设置或读取「Mod 来源」。 |
| <code>uses_body_part_description</code> | <code>boolean</code> | 布尔开关：设置或读取「uses 身体部件说明」。 |
| <code>duration</code> | <code>TimeDuration</code> | 时长对象：设置或读取「时长」。 |
| <code>maximum_duration</code> | <code>TimeDuration</code> | 时长对象：设置或读取「最大时长」。 |
| <code>start_time</code> | <code>TimePoint</code> | 时刻对象：设置或读取「开始时间」。 |
| <code>intensity</code> | <code>integer</code> | 数值配置：设置或读取「强度」。 |
| <code>maximum_intensity</code> | <code>integer</code> | 数值配置：设置或读取「最大强度」。 |
| <code>maximum_effective_intensity</code> | <code>integer</code> | 数值配置：设置或读取「最大 effective 强度」。 |
| <code>effective_intensity</code> | <code>integer</code> | 数值配置：设置或读取「effective 强度」。 |
| <code>permanent</code> | <code>boolean</code> | 布尔开关：设置或读取「permanent」。 |
| <code>impairs_movement</code> | <code>boolean</code> | 布尔开关：设置或读取「impairs 移动」。 |
| <code>harmful_cough</code> | <code>boolean</code> | 布尔开关：设置或读取「harmful cough」。 |
| <code>duration_add_percent</code> | <code>integer</code> | 数值配置：设置或读取「时长添加 percent」。 |
| <code>intensity_add</code> | <code>integer</code> | 数值配置：设置或读取「强度添加」。 |
| <code>intensity_duration</code> | <code>TimeDuration</code> | 时长对象：设置或读取「强度时长」。 |
| <code>body_part?</code> | <code>GameId</code> | 强类型游戏 ID（可选）：设置或读取「身体部件」。 |
| <code>resisted_by</code> | <code>CcbEffectResistanceIds</code> | 字段：设置或读取「resisted 按」。 |
| <code>blocks_effects</code> | <code>CcbEffectRelatedIdPage</code> | 字段：设置或读取「blocks 状态效果」。 |
| <code>removes_effects</code> | <code>CcbEffectRelatedIdPage</code> | 字段：设置或读取「removes 状态效果」。 |

### CcbEffectSnapshotResult

<!-- ccb-lua-class:CcbEffectSnapshotResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19342</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19342) · **继承:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

用于描述「状态效果快照结果」的平台接口或数据结构。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>value?</code> | <code>CcbEffectSnapshot</code> | 操作成功时返回的具体结果数据。 |

### CcbEffectUpdateOptions

<!-- ccb-lua-class:CcbEffectUpdateOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19335</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19335)

用于描述「状态效果更新选项」的平台接口或数据结构。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>body_part?</code> | <code>GameId</code> | 强类型游戏 ID（可选）：设置或读取「身体部件」。 |
| <code>duration?</code> | <code>TimeDuration</code> | 时长对象（可选）：设置或读取「时长」。 |
| <code>intensity?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「强度」。 |
| <code>permanent?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「permanent」。 |
| <code>force?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「强制」。 |

### CcbEffectsApi

<!-- ccb-lua-class:CcbEffectsApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19345</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19345)

管理角色或怪物状态效果（Buff/负面状态）的服务：添加、查询、改强度、更新与移除。

**函数与方法 (9):**

<!-- ccb-lua-function:CcbEffectsApi.add -->
#### `CcbEffectsApi.add(creature, effect, duration, options)` {#ccbeffectsapi-add}

给角色或怪物添加一个状态效果（Buff 或负面效果）。

- **参数**
    - `creature`（`GameHandle`，**必填**）：目标生物 `GameHandle`。
    - `effect`（`GameId`，**必填**）：效果类型 `GameId`。
    - `duration`（`TimeDuration`，**必填**）：持续时间 `TimeDuration`（可用 `services.time.duration_from_turns` 生成）。
    - `options`（`CcbEffectAddOptions`，可选）：可选配置（如 `intensity` 强度、部位 `body_part`）。
- **返回值**
    - 返回 `CcbResult`。
- **常见用法**（给主角加一个持续 30 回合的状态效果）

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

调整「强度」。

- **参数**
    - `creature`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「生物」。
    - `effect`（`GameId`，**必填**）：强类型游戏 ID：「状态效果」。
    - `delta`（`integer`，**必填**）：数值配置：「变化量」。
    - `body_part`（`GameId`，可选）：强类型游戏 ID：「身体部件」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbEffectsApi.exact_intensity -->
#### `CcbEffectsApi.exact_intensity(creature, effect, body_part)` {#ccbeffectsapi-exact_intensity}

执行「精确强度」操作。

- **参数**
    - `creature`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「生物」。
    - `effect`（`GameId`，**必填**）：强类型游戏 ID：「状态效果」。
    - `body_part`（`GameId`，可选）：强类型游戏 ID：「身体部件」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbEffectsApi.get -->
#### `CcbEffectsApi.get(creature, effect, body_part)` {#ccbeffectsapi-get}

执行「读取」操作。

- **参数**
    - `creature`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「生物」。
    - `effect`（`GameId`，**必填**）：强类型游戏 ID：「状态效果」。
    - `body_part`（`GameId`，可选）：强类型游戏 ID：「身体部件」。
- **返回值**
    - `CcbEffectSnapshotResult`：字段。

<!-- ccb-lua-function:CcbEffectsApi.has -->
#### `CcbEffectsApi.has(creature, effect, body_part, intensity)` {#ccbeffectsapi-has}

判断目标生物当前是否带着指定状态效果（可限定部位和最低强度）。

- **参数**
    - `creature`（`GameHandle`，**必填**）：目标生物 `GameHandle`。
    - `effect`（`GameId`，**必填**）：效果类型 `GameId`。
    - `body_part`（`GameId`，可选）：可选部位筛选。
    - `intensity`（`number`，可选）：可选最低强度。
- **返回值**
    - 返回 `CcbResult`（`value` 为布尔值）。

<!-- ccb-lua-function:CcbEffectsApi.list -->
#### `CcbEffectsApi.list(creature, limit)` {#ccbeffectsapi-list}

列出当前条目。

- **参数**
    - `creature`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「生物」。
    - `limit`（`integer`，可选）：数值配置：「上限」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbEffectsApi.remove -->
#### `CcbEffectsApi.remove(creature, effect, body_part)` {#ccbeffectsapi-remove}

移除目标生物身上的指定状态效果。

- **参数**
    - `creature`（`GameHandle`，**必填**）：目标生物 `GameHandle`。
    - `effect`（`GameId`，**必填**）：效果类型 `GameId`。
    - `body_part`（`GameId`，可选）：可选部位筛选。
- **返回值**
    - 返回 `CcbResult`。

<!-- ccb-lua-function:CcbEffectsApi.remove_with_pain_delta -->
#### `CcbEffectsApi.remove_with_pain_delta(character, effect, delta, options)` {#ccbeffectsapi-remove_with_pain_delta}

移除或清除「带疼痛变化量」。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `effect`（`GameId`，**必填**）：强类型游戏 ID：「状态效果」。
    - `delta`（`integer`，**必填**）：数值配置：「变化量」。
    - `options`（`CcbEffectRemovePainDeltaOptions`，可选）：字段：「选项」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbEffectsApi.update -->
#### `CcbEffectsApi.update(creature, effect, options)` {#ccbeffectsapi-update}

执行「更新」操作。

- **参数**
    - `creature`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「生物」。
    - `effect`（`GameId`，**必填**）：强类型游戏 ID：「状态效果」。
    - `options`（`CcbEffectUpdateOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

### CcbEnumsApi

<!-- ccb-lua-class:CcbEnumsApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16278</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16278)

与「枚举」相关的服务接口集合。

**函数与方法 (5):**

<!-- ccb-lua-function:CcbEnumsApi.describe -->
#### `CcbEnumsApi.describe(kind)` {#ccbenumsapi-describe}

执行「describe」操作。

- **参数**
    - `kind`（`string`，**必填**）：文本或 ID：「类型」。
- **返回值**
    - `table`：映射配置表。

<!-- ccb-lua-function:CcbEnumsApi.has -->
#### `CcbEnumsApi.has(kind, name)` {#ccbenumsapi-has}

执行「是否拥有」操作。

- **参数**
    - `kind`（`string`，**必填**）：文本或 ID：「类型」。
    - `name`（`string`，**必填**）：文本或 ID：「名称」。
- **返回值**
    - `boolean`：布尔开关。

<!-- ccb-lua-function:CcbEnumsApi.kinds -->
#### `CcbEnumsApi.kinds()` {#ccbenumsapi-kinds}

执行「类型列表」操作。

- **参数**
    - 无需传参
- **返回值**
    - `string[]`：列表数组。

<!-- ccb-lua-function:CcbEnumsApi.value -->
#### `CcbEnumsApi.value(kind, name)` {#ccbenumsapi-value}

执行「值」操作。

- **参数**
    - `kind`（`string`，**必填**）：文本或 ID：「类型」。
    - `name`（`string`，**必填**）：文本或 ID：「名称」。
- **返回值**
    - `GameEnum`：字段。

<!-- ccb-lua-function:CcbEnumsApi.values -->
#### `CcbEnumsApi.values(kind, offset, limit)` {#ccbenumsapi-values}

执行「数值」操作。

- **参数**
    - `kind`（`string`，**必填**）：文本或 ID：「类型」。
    - `offset`（`integer`，可选）：数值配置：「偏移」。
    - `limit`（`integer`，可选）：数值配置：「上限」。
- **返回值**
    - `table`：映射配置表。

### CcbEnvironmentModelVector

<!-- ccb-lua-class:CcbEnvironmentModelVector -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:22201</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L22201)

用于描述「环境 model vector」的平台接口或数据结构。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>x</code> | <code>number</code> | 横坐标。 |
| <code>y</code> | <code>number</code> | 纵坐标。 |
| <code>z</code> | <code>number</code> | 楼层/高度坐标（地表为 `0`，负数为地下）。 |

### CcbEnvironmentModelsApi

<!-- ccb-lua-class:CcbEnvironmentModelsApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:22212</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L22212)

与「环境 models」相关的服务接口集合。

**函数与方法 (3):**

<!-- ccb-lua-function:CcbEnvironmentModelsApi.ionosphere -->
#### `CcbEnvironmentModelsApi.ionosphere(altitude_km, solar_elevation_deg)` {#ccbenvironmentmodelsapi-ionosphere}

执行「ionosphere」操作。

- **参数**
    - `altitude_km`（`number`，**必填**）：数值配置：「高度 km」。
    - `solar_elevation_deg`（`number`，**必填**）：数值配置：「solar 仰角 deg」。
- **返回值**
    - `CcbIonosphereSample`：字段。

<!-- ccb-lua-function:CcbEnvironmentModelsApi.near_earth_orbit -->
#### `CcbEnvironmentModelsApi.near_earth_orbit(elements, elapsed_s)` {#ccbenvironmentmodelsapi-near_earth_orbit}

执行「near earth orbit」操作。

- **参数**
    - `elements`（`CcbNearEarthOrbitElements`，**必填**）：字段：「elements」。
    - `elapsed_s`（`number`，**必填**）：数值配置：「已过 s」。
- **返回值**
    - `CcbNearEarthOrbitState`：字段。

<!-- ccb-lua-function:CcbEnvironmentModelsApi.troposphere -->
#### `CcbEnvironmentModelsApi.troposphere(altitude_m, reference)` {#ccbenvironmentmodelsapi-troposphere}

执行「troposphere」操作。

- **参数**
    - `altitude_m`（`number`，**必填**）：数值配置：「高度 m」。
    - `reference`（`CcbTroposphereReference`，可选）：字段：「reference」。
- **返回值**
    - `CcbTroposphereSample`：字段。

### CcbEquipmentApi

<!-- ccb-lua-class:CcbEquipmentApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17855</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17855)

让角色手持武器、穿戴装备、脱下装备或收起当前武器。

**函数与方法 (4):**

<!-- ccb-lua-function:CcbEquipmentApi.stow_current_weapon -->
#### `CcbEquipmentApi.stow_current_weapon(actor)` {#ccbequipmentapi-stow_current_weapon}

执行「收起当前武器」操作。

- **参数**
    - `actor`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
- **返回值**
    - `CcbEquipmentStowResult`：字段。

<!-- ccb-lua-function:CcbEquipmentApi.unequip -->
#### `CcbEquipmentApi.unequip(actor, item, destination_holder)` {#ccbequipmentapi-unequip}

执行「卸下」操作。

- **参数**
    - `actor`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `item`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「物品」。
    - `destination_holder`（`CcbItemHolder`，**必填**）：字段：「目标位置持有者」。
- **返回值**
    - `CcbEquipmentResult`：字段。

<!-- ccb-lua-function:CcbEquipmentApi.wear -->
#### `CcbEquipmentApi.wear(actor, item, source_holder, displaced_destination)` {#ccbequipmentapi-wear}

执行「穿戴」操作。

- **参数**
    - `actor`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `item`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「物品」。
    - `source_holder`（`CcbItemHolder`，**必填**）：字段：「来源持有者」。
    - `displaced_destination`（`CcbItemHolder`，**必填**）：字段：「displaced 目标位置」。
- **返回值**
    - `CcbEquipmentResult`：字段。

<!-- ccb-lua-function:CcbEquipmentApi.wield -->
#### `CcbEquipmentApi.wield(actor, item, source_holder, displaced_destination)` {#ccbequipmentapi-wield}

让角色手持指定物品作为武器。

- **参数**
    - `actor`（`GameHandle`，**必填**）：角色 `GameHandle`。
    - `item`（`GameHandle`，**必填**）：要手持的物品 `GameHandle`。
    - `source_holder`（`CcbItemHolder`，**必填**）：可选的原持有者句柄。
    - `displaced_destination`（`CcbItemHolder`，**必填**）：可选的替换下来原武器的去处。
- **返回值**
    - 返回 `CcbResult`。

### CcbEquipmentDisplacedItem

<!-- ccb-lua-class:CcbEquipmentDisplacedItem -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17822</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17822)

用于描述「装备 displaced 物品」的平台接口或数据结构。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>source_uid</code> | <code>integer</code> | 数值配置：设置或读取「来源唯一编号」。 |
| <code>source_handle_stale</code> | <code>boolean</code> | 布尔开关：设置或读取「来源临时句柄 stale」。 |
| <code>handle</code> | <code>GameHandle</code> | 临时引用编号（`GameHandle`）：设置或读取「临时句柄」。 |
| <code>item</code> | <code>table&lt;string, any&gt;</code> | 映射配置表：设置或读取「物品」。 |

### CcbEquipmentError

<!-- ccb-lua-class:CcbEquipmentError -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17819</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17819) · **继承:** [<code>CcbPlatformResultError</code>](entrypoint-and-core.md#ccbplatformresulterror)

用于描述「装备错误」的平台接口或数据结构。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>code</code> | <code>CcbEquipmentErrorCode</code> | 机器可识别的错误代码或状态代码。 |

### CcbEquipmentResult

<!-- ccb-lua-class:CcbEquipmentResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17842</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17842) · **继承:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

用于描述「装备结果」的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>value?</code> | <code>CcbEquipmentValue</code> | 操作成功时返回的具体结果数据。 |
| <code>error?</code> | <code>CcbEquipmentError</code> | 操作失败时的错误信息表（含 `code` 和 `message`）。 |

### CcbEquipmentStowResult

<!-- ccb-lua-class:CcbEquipmentStowResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17851</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17851) · **继承:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

用于描述「装备收起结果」的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>value?</code> | <code>CcbEquipmentStowValue</code> | 操作成功时返回的具体结果数据。 |
| <code>error?</code> | <code>CcbEquipmentError</code> | 操作失败时的错误信息表（含 `code` 和 `message`）。 |

### CcbEquipmentStowValue

<!-- ccb-lua-class:CcbEquipmentStowValue -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17846</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17846)

用于描述「装备收起值」的平台接口或数据结构。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>invoked</code> | <code>true</code> | 字段：设置或读取「invoked」。 |
| <code>path</code> | <code>CcbEquipmentStowPath</code> | 字段：设置或读取「路径」。 |
| <code>bionic_deactivated?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「仿生插件 deactivated」。 |

### CcbEquipmentValue

<!-- ccb-lua-class:CcbEquipmentValue -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17828</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17828)

用于描述「装备值」的平台接口或数据结构。

**字段 (12):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>accepted</code> | <code>true</code> | 字段：设置或读取「accepted」。 |
| <code>changed</code> | <code>boolean</code> | 布尔开关：设置或读取「变更」。 |
| <code>operation</code> | <code>CcbEquipmentOperation</code> | 字段：设置或读取「operation」。 |
| <code>source_uid</code> | <code>integer</code> | 数值配置：设置或读取「来源唯一编号」。 |
| <code>source_handle_stale</code> | <code>boolean</code> | 布尔开关：设置或读取「来源临时句柄 stale」。 |
| <code>old_handle_stale</code> | <code>boolean</code> | 布尔开关：设置或读取「旧临时句柄 stale」。 |
| <code>source_holder</code> | <code>CcbItemHolder</code> | 字段：设置或读取「来源持有者」。 |
| <code>destination_holder</code> | <code>CcbItemHolder</code> | 字段：设置或读取「目标位置持有者」。 |
| <code>handle</code> | <code>GameHandle</code> | 临时引用编号（`GameHandle`）：设置或读取「临时句柄」。 |
| <code>item</code> | <code>table&lt;string, any&gt;</code> | 映射配置表：设置或读取「物品」。 |
| <code>displaced</code> | <code>CcbEquipmentDisplacedItem[]</code> | 列表数组：设置或读取「displaced」。 |
| <code>displaced_count</code> | <code>integer</code> | 数值配置：设置或读取「displaced 数量」。 |

### CcbFactionPage

<!-- ccb-lua-class:CcbFactionPage -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17008</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17008)

用于描述「派系分页」的平台接口或数据结构。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>items</code> | <code>CcbFactionSnapshot[]</code> | 当前页返回的结果数组。 |
| <code>offset</code> | <code>integer</code> | 数值配置：设置或读取「偏移」。 |
| <code>limit</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>total</code> | <code>integer</code> | 匹配条件的总条目数。 |
| <code>returned</code> | <code>integer</code> | 当前这一页实际返回的条目数。 |
| <code>has_more</code> | <code>boolean</code> | 布尔开关：设置或读取「是否拥有 more」。 |

### CcbFactionPolicy

<!-- ccb-lua-class:CcbFactionPolicy -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16988</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16988)

用于描述「派系策略」的平台接口或数据结构。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>consumes_food</code> | <code>boolean</code> | 布尔开关：设置或读取「consumes 食物」。 |
| <code>lone_wolf</code> | <code>boolean</code> | 布尔开关：设置或读取「lone wolf」。 |
| <code>limited_area_claim</code> | <code>boolean</code> | 布尔开关：设置或读取「limited 区域 claim」。 |
| <code>stealing</code> | <code>&#x27;ask&#x27;&#124;&#x27;always&#x27;&#124;&#x27;never&#x27;</code> | 选项取值：设置或读取「stealing」。 |

### CcbFactionPolicyOptions

<!-- ccb-lua-class:CcbFactionPolicyOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:465</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L465)

用于描述「派系策略选项」的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>consumes_food?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「consumes 食物」。 |
| <code>stealing?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「stealing」。 |

### CcbFactionQueryOptions

<!-- ccb-lua-class:CcbFactionQueryOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:460</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L460)

用于描述「派系查询选项」的平台接口或数据结构。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「偏移」。 |
| <code>limit?</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>query?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「查询」。 |

### CcbFactionRelationshipOptions

<!-- ccb-lua-class:CcbFactionRelationshipOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:469</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L469)

用于描述「派系 relationship 选项」的平台接口或数据结构。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>kill_on_sight?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「击杀在视线」。 |
| <code>watch_your_back?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「watch your back」。 |
| <code>share_my_stuff?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「share my stuff」。 |
| <code>guard_your_stuff?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「guard your stuff」。 |
| <code>lets_you_in?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「lets you 内」。 |

### CcbFactionReputation

<!-- ccb-lua-class:CcbFactionReputation -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16973</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16973)

用于描述「派系 reputation」的平台接口或数据结构。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>likes</code> | <code>integer</code> | 数值配置：设置或读取「likes」。 |
| <code>respects</code> | <code>integer</code> | 数值配置：设置或读取「respects」。 |
| <code>trusts</code> | <code>integer</code> | 数值配置：设置或读取「trusts」。 |
| <code>ranking</code> | <code>string</code> | 文本或 ID：设置或读取「ranking」。 |
| <code>respect</code> | <code>string</code> | 文本或 ID：设置或读取「respect」。 |

### CcbFactionResources

<!-- ccb-lua-class:CcbFactionResources -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16980</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16980)

用于描述「派系 resources」的平台接口或数据结构。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>size</code> | <code>integer</code> | 数值配置：设置或读取「大小」。 |
| <code>power</code> | <code>integer</code> | 数值配置：设置或读取「威力」。 |
| <code>wealth</code> | <code>integer</code> | 数值配置：设置或读取「wealth」。 |
| <code>food_kcal</code> | <code>integer</code> | 数值配置：设置或读取「食物 kcal」。 |
| <code>wealth_description</code> | <code>string</code> | 文本或 ID：设置或读取「wealth 说明」。 |
| <code>combat_ability</code> | <code>string</code> | 文本或 ID：设置或读取「战斗 ability」。 |

### CcbFactionSnapshot

<!-- ccb-lua-class:CcbFactionSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16994</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16994)

用于描述「派系快照」的平台接口或数据结构。

**字段 (12):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>GameId</code> | 唯一标识 ID。 |
| <code>name</code> | <code>string</code> | 显示名称（或稳定名称）。 |
| <code>description</code> | <code>string</code> | 可读说明文字。 |
| <code>summary</code> | <code>string</code> | 文本或 ID：设置或读取「summary」。 |
| <code>known_by_player</code> | <code>boolean</code> | 布尔开关：设置或读取「已知按玩家」。 |
| <code>reputation</code> | <code>CcbFactionReputation</code> | 字段：设置或读取「reputation」。 |
| <code>resources</code> | <code>CcbFactionResources</code> | 字段：设置或读取「resources」。 |
| <code>policy</code> | <code>CcbFactionPolicy</code> | 字段：设置或读取「策略」。 |
| <code>currency?</code> | <code>GameId</code> | 强类型游戏 ID（可选）：设置或读取「currency」。 |
| <code>monster_faction?</code> | <code>GameId</code> | 强类型游戏 ID（可选）：设置或读取「怪物派系」。 |
| <code>members</code> | <code>integer</code> | 数值配置：设置或读取「成员」。 |
| <code>relationship_targets</code> | <code>integer</code> | 数值配置：设置或读取「relationship targets」。 |

### CcbFactionsApi

<!-- ccb-lua-class:CcbFactionsApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17201</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17201)

与「派系」相关的服务接口集合。

**函数与方法 (15):**

<!-- ccb-lua-function:CcbFactionsApi.food -->
#### `CcbFactionsApi.food(id, options)` {#ccbfactionsapi-food}

执行「食物」操作。

- **参数**
    - `id`（`GameId`，**必填**）：强类型游戏 ID：「ID」。
    - `options`（`CcbFactionQueryOptions`，可选）：字段：「选项」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbFactionsApi.for_character -->
#### `CcbFactionsApi.for_character(character)` {#ccbfactionsapi-for_character}

执行「对应角色」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbFactionsApi.get -->
#### `CcbFactionsApi.get(id)` {#ccbfactionsapi-get}

执行「读取」操作。

- **参数**
    - `id`（`GameId`，**必填**）：强类型游戏 ID：「ID」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbFactionsApi.list -->
#### `CcbFactionsApi.list(options)` {#ccbfactionsapi-list}

列出当前条目。

- **参数**
    - `options`（`CcbFactionQueryOptions`，可选）：字段：「选项」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbFactionsApi.members -->
#### `CcbFactionsApi.members(id, options)` {#ccbfactionsapi-members}

执行「成员」操作。

- **参数**
    - `id`（`GameId`，**必填**）：强类型游戏 ID：「ID」。
    - `options`（`CcbFactionQueryOptions`，可选）：字段：「选项」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbFactionsApi.modify_food -->
#### `CcbFactionsApi.modify_food(id, kcal)` {#ccbfactionsapi-modify_food}

调整「食物」。

- **参数**
    - `id`（`GameId`，**必填**）：强类型游戏 ID：「ID」。
    - `kcal`（`integer`，**必填**）：数值配置：「kcal」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbFactionsApi.modify_reputation -->
#### `CcbFactionsApi.modify_reputation(id, deltas)` {#ccbfactionsapi-modify_reputation}

调整「reputation」。

- **参数**
    - `id`（`GameId`，**必填**）：强类型游戏 ID：「ID」。
    - `deltas`（`table<string, integer>`，**必填**）：映射配置表：「变化量」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbFactionsApi.modify_resources -->
#### `CcbFactionsApi.modify_resources(id, deltas)` {#ccbfactionsapi-modify_resources}

调整「resources」。

- **参数**
    - `id`（`GameId`，**必填**）：强类型游戏 ID：「ID」。
    - `deltas`（`table<string, integer>`，**必填**）：映射配置表：「变化量」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbFactionsApi.relationship -->
#### `CcbFactionsApi.relationship(id, target)` {#ccbfactionsapi-relationship}

执行「relationship」操作。

- **参数**
    - `id`（`GameId`，**必填**）：强类型游戏 ID：「ID」。
    - `target`（`GameId`，**必填**）：强类型游戏 ID：「目标」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbFactionsApi.relationships -->
#### `CcbFactionsApi.relationships(id, options)` {#ccbfactionsapi-relationships}

执行「relationships」操作。

- **参数**
    - `id`（`GameId`，**必填**）：强类型游戏 ID：「ID」。
    - `options`（`CcbFactionQueryOptions`，可选）：字段：「选项」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbFactionsApi.rename -->
#### `CcbFactionsApi.rename(id, name)` {#ccbfactionsapi-rename}

执行「rename」操作。

- **参数**
    - `id`（`GameId`，**必填**）：强类型游戏 ID：「ID」。
    - `name`（`string`，**必填**）：文本或 ID：「名称」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbFactionsApi.set_known -->
#### `CcbFactionsApi.set_known(id, known)` {#ccbfactionsapi-set_known}

设置「已知」。

- **参数**
    - `id`（`GameId`，**必填**）：强类型游戏 ID：「ID」。
    - `known`（`boolean`，**必填**）：布尔开关：「已知」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbFactionsApi.set_policy -->
#### `CcbFactionsApi.set_policy(id, options)` {#ccbfactionsapi-set_policy}

设置「策略」。

- **参数**
    - `id`（`GameId`，**必填**）：强类型游戏 ID：「ID」。
    - `options`（`CcbFactionPolicyOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbFactionsApi.set_relationship -->
#### `CcbFactionsApi.set_relationship(id, target, options)` {#ccbfactionsapi-set_relationship}

设置「relationship」。

- **参数**
    - `id`（`GameId`，**必填**）：强类型游戏 ID：「ID」。
    - `target`（`GameId`，**必填**）：强类型游戏 ID：「目标」。
    - `options`（`CcbFactionRelationshipOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbFactionsApi.set_reputation -->
#### `CcbFactionsApi.set_reputation(id, values)` {#ccbfactionsapi-set_reputation}

设置「reputation」。

- **参数**
    - `id`（`GameId`，**必填**）：强类型游戏 ID：「ID」。
    - `values`（`table<string, integer>`，**必填**）：映射配置表：「数值」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

### CcbFakeSpellOptions

<!-- ccb-lua-class:CcbFakeSpellOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7350</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7350)

用于描述「fake 法术选项」的平台接口或数据结构。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id?</code> | <code>string</code> | 唯一标识 ID。 |
| <code>spell?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「法术」。 |
| <code>trigger_message?</code> | <code>string&#124;LocalizedText</code> | 可翻译文本（可选）：设置或读取「触发消息」。 |
| <code>npc_trigger_message?</code> | <code>string&#124;LocalizedText</code> | 可翻译文本（可选）：设置或读取「NPC 触发消息」。 |
| <code>[string]</code> | <code>any</code> | 允许附带的其他扩展键值。 |

### CcbFollowersApi

<!-- ccb-lua-class:CcbFollowersApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16304</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16304)

与「随从」相关的服务接口集合。

**函数与方法 (3):**

<!-- ccb-lua-function:CcbFollowersApi.add -->
#### `CcbFollowersApi.add(npc)` {#ccbfollowersapi-add}

执行「添加」操作。

- **参数**
    - `npc`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「NPC」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbFollowersApi.list -->
#### `CcbFollowersApi.list()` {#ccbfollowersapi-list}

列出当前条目。

- **参数**
    - 无需传参
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbFollowersApi.remove -->
#### `CcbFollowersApi.remove(npc)` {#ccbfollowersapi-remove}

执行「移除」操作。

- **参数**
    - `npc`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「NPC」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

### CcbGameplayOptionSnapshot

<!-- ccb-lua-class:CcbGameplayOptionSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7618</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7618)

用于描述「gameplay 选项快照」的平台接口或数据结构。

**字段 (10):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>type</code> | <code>string</code> | 文本或 ID：设置或读取「类型」。 |
| <code>value</code> | <code>string</code> | 操作成功时返回的具体结果数据。 |
| <code>display_value</code> | <code>string</code> | 文本或 ID：设置或读取「显示值」。 |
| <code>default_value</code> | <code>string</code> | 文本或 ID：设置或读取「默认值」。 |
| <code>name</code> | <code>string</code> | 显示名称（或稳定名称）。 |
| <code>description</code> | <code>string</code> | 可读说明文字。 |
| <code>page</code> | <code>string</code> | 文本或 ID：设置或读取「分页」。 |
| <code>hidden</code> | <code>boolean</code> | 布尔开关：设置或读取「hidden」。 |
| <code>prerequisite_satisfied</code> | <code>boolean</code> | 布尔开关：设置或读取「prerequisite satisfied」。 |

### CcbHallucinationSpawnOptions

<!-- ccb-lua-class:CcbHallucinationSpawnOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:20905</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20905)

用于描述「幻觉生成选项」的平台接口或数据结构。

**字段 (7):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>monster?</code> | <code>GameId</code> | 强类型游戏 ID（可选）：设置或读取「怪物」。 |
| <code>min_radius?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「最小半径」。 |
| <code>max_radius?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「最大半径」。 |
| <code>outdoor_only?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「outdoor 仅」。 |
| <code>indoor_only?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「indoor 仅」。 |
| <code>open_air_allowed?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「打开 air 允许」。 |
| <code>lifespan?</code> | <code>TimeDuration&#124;{minimum:TimeDuration,maximum:TimeDuration}</code> | 选项取值（可选）：设置或读取「lifespan」。 |

### CcbHealingResult

<!-- ccb-lua-class:CcbHealingResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14691</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14691) · **继承:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

用于描述「治疗结果」的平台接口或数据结构。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>value?</code> | <code>CcbHealingValue</code> | 操作成功时返回的具体结果数据。 |

### CcbHealingValue

<!-- ccb-lua-class:CcbHealingValue -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14683</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14683)

用于描述「治疗值」的平台接口或数据结构。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>body_part</code> | <code>GameId</code> | 强类型游戏 ID：设置或读取「身体部件」。 |
| <code>requested</code> | <code>integer</code> | 数值配置：设置或读取「请求的」。 |
| <code>before</code> | <code>integer</code> | 数值配置：设置或读取「之前」。 |
| <code>after</code> | <code>integer</code> | 数值配置：设置或读取「之后」。 |
| <code>maximum</code> | <code>integer</code> | 数值配置：设置或读取「最大」。 |
| <code>healed</code> | <code>integer</code> | 数值配置：设置或读取「healed」。 |

### CcbHealthDeltas

<!-- ccb-lua-class:CcbHealthDeltas -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17166</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17166)

用于描述「健康变化量」的平台接口或数据结构。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>lifestyle?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「lifestyle」。 |
| <code>daily_health?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「daily 健康」。 |
| <code>daily_health_cap?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「daily 健康 cap」。 |
| <code>health_tally?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「健康 tally」。 |

### CcbHordeAlertResult

<!-- ccb-lua-class:CcbHordeAlertResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16041</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16041)

用于描述「尸潮警戒结果」的平台接口或数据结构。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>status</code> | <code>&quot;committed&quot;</code> | 字段：设置或读取「状态」。 |
| <code>before</code> | <code>CcbHordeEntitySnapshot</code> | 字段：设置或读取「之前」。 |
| <code>after</code> | <code>CcbHordeEntitySnapshot</code> | 字段：设置或读取「之后」。 |

### CcbHordeDefinition

<!-- ccb-lua-class:CcbHordeDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16113</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16113)

用于描述「尸潮定义」的平台接口或数据结构。

**字段 (9):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>GameId</code> | 唯一标识 ID。 |
| <code>default_monster</code> | <code>GameId&#124;nil</code> | 选项取值：设置或读取「默认怪物」。 |
| <code>is_animal</code> | <code>boolean</code> | 布尔开关：设置或读取「是否 animal」。 |
| <code>replace_monster_group</code> | <code>boolean</code> | 布尔开关：设置或读取「替换怪物分组」。 |
| <code>new_monster_group</code> | <code>GameId&#124;nil</code> | 选项取值：设置或读取「新怪物分组」。 |
| <code>replacement_time</code> | <code>TimeDuration</code> | 时长对象：设置或读取「replacement 时间」。 |
| <code>safe</code> | <code>boolean</code> | 布尔开关：设置或读取「安全」。 |
| <code>frequency_total</code> | <code>integer</code> | 数值配置：设置或读取「频率总数」。 |
| <code>entries</code> | <code>CcbHordeDefinitionEntryPage</code> | 字段：设置或读取「条目」。 |

### CcbHordeDefinitionEntry

<!-- ccb-lua-class:CcbHordeDefinitionEntry -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16084</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16084)

用于描述「尸潮定义条目」的平台接口或数据结构。

**字段 (11):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>kind</code> | <code>&quot;group&quot;&#124;&quot;monster&quot;</code> | 选项取值：设置或读取「类型」。 |
| <code>id</code> | <code>GameId</code> | 唯一标识 ID。 |
| <code>frequency</code> | <code>integer</code> | 数值配置：设置或读取「频率」。 |
| <code>cost_multiplier</code> | <code>number</code> | 数值配置：设置或读取「消耗倍率」。 |
| <code>pack_minimum</code> | <code>integer</code> | 数值配置：设置或读取「包最小」。 |
| <code>pack_maximum</code> | <code>integer</code> | 数值配置：设置或读取「包最大」。 |
| <code>starts</code> | <code>TimeDuration</code> | 时长对象：设置或读取「starts」。 |
| <code>ends</code> | <code>TimeDuration</code> | 时长对象：设置或读取「ends」。 |
| <code>lasts_forever</code> | <code>boolean</code> | 布尔开关：设置或读取「lasts forever」。 |
| <code>event</code> | <code>string</code> | 文本或 ID：设置或读取「事件」。 |
| <code>conditions</code> | <code>CcbHordeStringPage</code> | 字段：设置或读取「条件」。 |

### CcbHordeDefinitionEntryPage

<!-- ccb-lua-class:CcbHordeDefinitionEntryPage -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16097</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16097)

用于描述「尸潮定义条目分页」的平台接口或数据结构。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>items</code> | <code>CcbHordeDefinitionEntry[]</code> | 当前页返回的结果数组。 |
| <code>total</code> | <code>integer</code> | 匹配条件的总条目数。 |
| <code>offset</code> | <code>integer</code> | 数值配置：设置或读取「偏移」。 |
| <code>limit</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>returned</code> | <code>integer</code> | 当前这一页实际返回的条目数。 |
| <code>has_more</code> | <code>boolean</code> | 布尔开关：设置或读取「是否拥有 more」。 |

### CcbHordeDefinitionPage

<!-- ccb-lua-class:CcbHordeDefinitionPage -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16105</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16105)

用于描述「尸潮定义分页」的平台接口或数据结构。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>items</code> | <code>CcbHordeDefinitionSummary[]</code> | 当前页返回的结果数组。 |
| <code>offset</code> | <code>integer</code> | 数值配置：设置或读取「偏移」。 |
| <code>limit</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>total</code> | <code>integer</code> | 匹配条件的总条目数。 |
| <code>returned</code> | <code>integer</code> | 当前这一页实际返回的条目数。 |
| <code>has_more</code> | <code>boolean</code> | 布尔开关：设置或读取「是否拥有 more」。 |

### CcbHordeDefinitionSummary

<!-- ccb-lua-class:CcbHordeDefinitionSummary -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16070</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16070)

用于描述「尸潮定义 summary」的平台接口或数据结构。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>GameId</code> | 唯一标识 ID。 |
| <code>default_monster</code> | <code>GameId&#124;nil</code> | 选项取值：设置或读取「默认怪物」。 |
| <code>entries</code> | <code>integer</code> | 数值配置：设置或读取「条目」。 |
| <code>is_animal</code> | <code>boolean</code> | 布尔开关：设置或读取「是否 animal」。 |
| <code>safe</code> | <code>boolean</code> | 布尔开关：设置或读取「安全」。 |

### CcbHordeEntityCreateResult

<!-- ccb-lua-class:CcbHordeEntityCreateResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16046</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16046) · **继承:** [<code>CcbHordeEntitySnapshot</code>](#ccbhordeentitysnapshot)

用于描述「尸潮实体创建结果」的平台接口或数据结构。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>status</code> | <code>&quot;committed&quot;</code> | 字段：设置或读取「状态」。 |

### CcbHordeEntityPage

<!-- ccb-lua-class:CcbHordeEntityPage -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15972</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15972)

用于描述「尸潮实体分页」的平台接口或数据结构。

**字段 (11):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>items</code> | <code>CcbHordeEntitySnapshot[]</code> | 当前页返回的结果数组。 |
| <code>total</code> | <code>integer</code> | 匹配条件的总条目数。 |
| <code>offset</code> | <code>integer</code> | 数值配置：设置或读取「偏移」。 |
| <code>limit</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>returned</code> | <code>integer</code> | 当前这一页实际返回的条目数。 |
| <code>has_more</code> | <code>boolean</code> | 布尔开关：设置或读取「是否拥有 more」。 |
| <code>radius</code> | <code>integer</code> | 数值配置：设置或读取「半径」。 |
| <code>radius_z</code> | <code>integer</code> | 数值配置：设置或读取「半径 z」。 |
| <code>existing_overmaps</code> | <code>integer</code> | 数值配置：设置或读取「existing overmaps」。 |
| <code>existing_only</code> | <code>boolean</code> | 布尔开关：设置或读取「existing 仅」。 |
| <code>flavors</code> | <code>integer</code> | 数值配置：设置或读取「flavors」。 |

### CcbHordeEntityQueryOptions

<!-- ccb-lua-class:CcbHordeEntityQueryOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15927</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15927) · **继承:** [<code>CcbHordePageOptions</code>](#ccbhordepageoptions)

用于描述「尸潮实体查询选项」的平台接口或数据结构。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>radius?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「半径」。 |
| <code>radius_z?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「半径 z」。 |
| <code>flavors?</code> | <code>string[]</code> | 列表数组（可选）：设置或读取「flavors」。 |
| <code>monster?</code> | <code>GameId</code> | 强类型游戏 ID（可选）：设置或读取「怪物」。 |

### CcbHordeEntityRemoveResult

<!-- ccb-lua-class:CcbHordeEntityRemoveResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16057</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16057) · **继承:** [<code>CcbHordeEntitySnapshot</code>](#ccbhordeentitysnapshot)

用于描述「尸潮实体移除结果」的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>status</code> | <code>&quot;committed&quot;</code> | 字段：设置或读取「状态」。 |
| <code>removed</code> | <code>boolean</code> | 布尔开关：设置或读取「removed」。 |

### CcbHordeEntitySnapshot

<!-- ccb-lua-class:CcbHordeEntitySnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15958</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15958)

用于描述「尸潮实体快照」的平台接口或数据结构。

**字段 (12):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>token</code> | <code>HordeEntityToken</code> | 字段：设置或读取「令牌」。 |
| <code>position</code> | <code>TripointCoord</code> | 三维地图坐标：设置或读取「坐标」。 |
| <code>overmap_position</code> | <code>TripointCoord</code> | 三维地图坐标：设置或读取「大地图坐标」。 |
| <code>monster</code> | <code>GameId</code> | 强类型游戏 ID：设置或读取「怪物」。 |
| <code>name</code> | <code>string</code> | 显示名称（或稳定名称）。 |
| <code>flavor</code> | <code>&quot;active&quot;&#124;&quot;idle&quot;&#124;&quot;dormant&quot;&#124;&quot;immobile&quot;</code> | 选项取值：设置或读取「flavor」。 |
| <code>active</code> | <code>boolean</code> | 布尔开关：设置或读取「启用」。 |
| <code>heavy</code> | <code>boolean</code> | 布尔开关：设置或读取「heavy」。 |
| <code>destination</code> | <code>TripointCoord</code> | 三维地图坐标：设置或读取「目标位置」。 |
| <code>tracking_intensity</code> | <code>integer</code> | 数值配置：设置或读取「tracking 强度」。 |
| <code>moves</code> | <code>integer</code> | 数值配置：设置或读取「耗时」。 |
| <code>last_processed</code> | <code>TimePoint</code> | 时刻对象：设置或读取「最后结算」。 |

### CcbHordeLegacyGroupCreateResult

<!-- ccb-lua-class:CcbHordeLegacyGroupCreateResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16054</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16054) · **继承:** [<code>CcbHordeLegacyGroupSnapshot</code>](#ccbhordelegacygroupsnapshot)

用于描述「尸潮旧版分组创建结果」的平台接口或数据结构。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>status</code> | <code>&quot;committed&quot;</code> | 字段：设置或读取「状态」。 |

### CcbHordeLegacyGroupOptions

<!-- ccb-lua-class:CcbHordeLegacyGroupOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15938</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15938)

用于描述「尸潮旧版分组选项」的平台接口或数据结构。

**字段 (9):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>group</code> | <code>GameId</code> | 强类型游戏 ID：设置或读取「分组」。 |
| <code>position</code> | <code>TripointCoord</code> | 三维地图坐标：设置或读取「坐标」。 |
| <code>population?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「population」。 |
| <code>interest?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「interest」。 |
| <code>dying?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「dying」。 |
| <code>horde?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「尸潮」。 |
| <code>behavior?</code> | <code>&quot;none&quot;&#124;&quot;city&quot;&#124;&quot;roam&quot;&#124;&quot;nemesis&quot;</code> | 选项取值（可选）：设置或读取「行为」。 |
| <code>target?</code> | <code>TripointCoord</code> | 三维地图坐标（可选）：设置或读取「目标」。 |
| <code>nemesis_target?</code> | <code>TripointCoord</code> | 三维地图坐标（可选）：设置或读取「nemesis 目标」。 |

### CcbHordeLegacyGroupPage

<!-- ccb-lua-class:CcbHordeLegacyGroupPage -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16015</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16015)

用于描述「尸潮旧版分组分页」的平台接口或数据结构。

**字段 (11):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>items</code> | <code>CcbHordeLegacyGroupSnapshot[]</code> | 当前页返回的结果数组。 |
| <code>offset</code> | <code>integer</code> | 数值配置：设置或读取「偏移」。 |
| <code>limit</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>total</code> | <code>integer</code> | 匹配条件的总条目数。 |
| <code>returned</code> | <code>integer</code> | 当前这一页实际返回的条目数。 |
| <code>has_more</code> | <code>boolean</code> | 布尔开关：设置或读取「是否拥有 more」。 |
| <code>radius</code> | <code>integer</code> | 数值配置：设置或读取「半径」。 |
| <code>radius_z</code> | <code>integer</code> | 数值配置：设置或读取「半径 z」。 |
| <code>horde_only</code> | <code>boolean</code> | 布尔开关：设置或读取「尸潮仅」。 |
| <code>existing_overmaps</code> | <code>integer</code> | 数值配置：设置或读取「existing overmaps」。 |
| <code>existing_only</code> | <code>boolean</code> | 布尔开关：设置或读取「existing 仅」。 |

### CcbHordeLegacyGroupRemoveResult

<!-- ccb-lua-class:CcbHordeLegacyGroupRemoveResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16066</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16066) · **继承:** [<code>CcbHordeLegacyGroupSnapshot</code>](#ccbhordelegacygroupsnapshot)

用于描述「尸潮旧版分组移除结果」的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>status</code> | <code>&quot;committed&quot;</code> | 字段：设置或读取「状态」。 |
| <code>removed</code> | <code>boolean</code> | 布尔开关：设置或读取「removed」。 |

### CcbHordeLegacyGroupSnapshot

<!-- ccb-lua-class:CcbHordeLegacyGroupSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15997</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15997)

用于描述「尸潮旧版分组快照」的平台接口或数据结构。

**字段 (16):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>token</code> | <code>LegacyHordeToken</code> | 字段：设置或读取「令牌」。 |
| <code>group</code> | <code>GameId</code> | 强类型游戏 ID：设置或读取「分组」。 |
| <code>position</code> | <code>TripointCoord</code> | 三维地图坐标：设置或读取「坐标」。 |
| <code>overmap_position</code> | <code>TripointCoord</code> | 三维地图坐标：设置或读取「大地图坐标」。 |
| <code>target</code> | <code>TripointCoord</code> | 三维地图坐标：设置或读取「目标」。 |
| <code>nemesis_target</code> | <code>TripointCoord</code> | 三维地图坐标：设置或读取「nemesis 目标」。 |
| <code>population</code> | <code>integer</code> | 数值配置：设置或读取「population」。 |
| <code>tracked_monsters</code> | <code>integer</code> | 数值配置：设置或读取「tracked 怪物」。 |
| <code>interest</code> | <code>integer</code> | 数值配置：设置或读取「interest」。 |
| <code>dying</code> | <code>boolean</code> | 布尔开关：设置或读取「dying」。 |
| <code>horde</code> | <code>boolean</code> | 布尔开关：设置或读取「尸潮」。 |
| <code>behavior</code> | <code>&quot;none&quot;&#124;&quot;city&quot;&#124;&quot;roam&quot;&#124;&quot;nemesis&quot;</code> | 选项取值：设置或读取「行为」。 |
| <code>empty</code> | <code>boolean</code> | 布尔开关：设置或读取「空」。 |
| <code>safe</code> | <code>boolean</code> | 布尔开关：设置或读取「安全」。 |
| <code>average_speed</code> | <code>number</code> | 数值配置：设置或读取「average 速度」。 |
| <code>monsters</code> | <code>CcbHordeLegacyMonsterPage</code> | 字段：设置或读取「怪物」。 |

### CcbHordeLegacyGroupUpdateOptions

<!-- ccb-lua-class:CcbHordeLegacyGroupUpdateOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15949</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15949)

用于描述「尸潮旧版分组更新选项」的平台接口或数据结构。

**字段 (7):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>population?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「population」。 |
| <code>interest?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「interest」。 |
| <code>dying?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「dying」。 |
| <code>horde?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「尸潮」。 |
| <code>behavior?</code> | <code>&quot;none&quot;&#124;&quot;city&quot;&#124;&quot;roam&quot;&#124;&quot;nemesis&quot;</code> | 选项取值（可选）：设置或读取「行为」。 |
| <code>target?</code> | <code>TripointCoord</code> | 三维地图坐标（可选）：设置或读取「目标」。 |
| <code>nemesis_target?</code> | <code>TripointCoord</code> | 三维地图坐标（可选）：设置或读取「nemesis 目标」。 |

### CcbHordeLegacyGroupUpdateResult

<!-- ccb-lua-class:CcbHordeLegacyGroupUpdateResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16049</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16049)

用于描述「尸潮旧版分组更新结果」的平台接口或数据结构。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>status</code> | <code>&quot;committed&quot;</code> | 字段：设置或读取「状态」。 |
| <code>before</code> | <code>CcbHordeLegacyGroupSnapshot</code> | 字段：设置或读取「之前」。 |
| <code>after</code> | <code>CcbHordeLegacyGroupSnapshot</code> | 字段：设置或读取「之后」。 |

### CcbHordeLegacyMonsterPage

<!-- ccb-lua-class:CcbHordeLegacyMonsterPage -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15990</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15990)

用于描述「尸潮旧版怪物分页」的平台接口或数据结构。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>items</code> | <code>CcbHordeLegacyMonsterSnapshot[]</code> | 当前页返回的结果数组。 |
| <code>total</code> | <code>integer</code> | 匹配条件的总条目数。 |
| <code>limit</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>returned</code> | <code>integer</code> | 当前这一页实际返回的条目数。 |
| <code>truncated</code> | <code>boolean</code> | 结果是否因超过上限而被截断。 |

### CcbHordeLegacyMonsterSnapshot

<!-- ccb-lua-class:CcbHordeLegacyMonsterSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15985</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15985)

用于描述「尸潮旧版怪物快照」的平台接口或数据结构。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>GameId</code> | 唯一标识 ID。 |
| <code>name</code> | <code>string</code> | 显示名称（或稳定名称）。 |
| <code>position</code> | <code>TripointCoord</code> | 三维地图坐标：设置或读取「坐标」。 |

### CcbHordeLegacyQueryOptions

<!-- ccb-lua-class:CcbHordeLegacyQueryOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15933</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15933) · **继承:** [<code>CcbHordePageOptions</code>](#ccbhordepageoptions)

用于描述「尸潮旧版查询选项」的平台接口或数据结构。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>radius?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「半径」。 |
| <code>radius_z?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「半径 z」。 |
| <code>horde_only?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「尸潮仅」。 |

### CcbHordeLimits

<!-- ccb-lua-class:CcbHordeLimits -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15890</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15890)

用于描述「尸潮上限」的平台接口或数据结构。

**字段 (9):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>maximum_radius</code> | <code>integer</code> | 数值配置：设置或读取「最大半径」。 |
| <code>maximum_radius_z</code> | <code>integer</code> | 数值配置：设置或读取「最大半径 z」。 |
| <code>maximum_limit</code> | <code>integer</code> | 数值配置：设置或读取「最大上限」。 |
| <code>maximum_offset</code> | <code>integer</code> | 数值配置：设置或读取「最大偏移」。 |
| <code>maximum_tracking_intensity</code> | <code>integer</code> | 数值配置：设置或读取「最大 tracking 强度」。 |
| <code>maximum_signal_power</code> | <code>integer</code> | 数值配置：设置或读取「最大 signal 威力」。 |
| <code>maximum_legacy_population</code> | <code>integer</code> | 数值配置：设置或读取「最大旧版 population」。 |
| <code>flavors</code> | <code>string[]</code> | 列表数组：设置或读取「flavors」。 |
| <code>existing_only</code> | <code>boolean</code> | 布尔开关：设置或读取「existing 仅」。 |

### CcbHordeMonsterPage

<!-- ccb-lua-class:CcbHordeMonsterPage -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16124</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16124)

用于描述「尸潮怪物分页」的平台接口或数据结构。

**字段 (8):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>items</code> | <code>GameId[]</code> | 当前页返回的结果数组。 |
| <code>group</code> | <code>GameId</code> | 强类型游戏 ID：设置或读取「分组」。 |
| <code>recursive</code> | <code>boolean</code> | 布尔开关：设置或读取「recursive」。 |
| <code>offset</code> | <code>integer</code> | 数值配置：设置或读取「偏移」。 |
| <code>limit</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>total</code> | <code>integer</code> | 匹配条件的总条目数。 |
| <code>returned</code> | <code>integer</code> | 当前这一页实际返回的条目数。 |
| <code>has_more</code> | <code>boolean</code> | 布尔开关：设置或读取「是否拥有 more」。 |

### CcbHordeMonsterQuery

<!-- ccb-lua-class:CcbHordeMonsterQuery -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16149</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16149) · **继承:** [<code>CcbHordePageOptions</code>](#ccbhordepageoptions)

用于描述「尸潮怪物查询」的平台接口或数据结构。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>order?</code> | <code>&quot;id&quot;&#124;&quot;native&quot;</code> | 选项取值（可选）：设置或读取「顺序」。 |

### CcbHordePageOptions

<!-- ccb-lua-class:CcbHordePageOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15923</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15923)

用于描述「尸潮分页选项」的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「偏移」。 |
| <code>limit?</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |

### CcbHordeSignalResult

<!-- ccb-lua-class:CcbHordeSignalResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16061</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16061)

用于描述「尸潮 signal 结果」的平台接口或数据结构。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>status</code> | <code>&quot;broadcast&quot;</code> | 字段：设置或读取「状态」。 |
| <code>center</code> | <code>TripointCoord</code> | 三维地图坐标：设置或读取「中心」。 |
| <code>signal_power</code> | <code>integer</code> | 数值配置：设置或读取「signal 威力」。 |

### CcbHordeStringPage

<!-- ccb-lua-class:CcbHordeStringPage -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16077</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16077)

用于描述「尸潮字符串分页」的平台接口或数据结构。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>items</code> | <code>string[]</code> | 当前页返回的结果数组。 |
| <code>total</code> | <code>integer</code> | 匹配条件的总条目数。 |
| <code>limit</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>returned</code> | <code>integer</code> | 当前这一页实际返回的条目数。 |
| <code>truncated</code> | <code>boolean</code> | 结果是否因超过上限而被截断。 |

### CcbHordeSummary

<!-- ccb-lua-class:CcbHordeSummary -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16028</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16028)

用于描述「尸潮 summary」的平台接口或数据结构。

**字段 (11):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>position</code> | <code>TripointCoord</code> | 三维地图坐标：设置或读取「坐标」。 |
| <code>entities</code> | <code>integer</code> | 数值配置：设置或读取「entities」。 |
| <code>active</code> | <code>integer</code> | 数值配置：设置或读取「启用」。 |
| <code>idle</code> | <code>integer</code> | 数值配置：设置或读取「idle」。 |
| <code>dormant</code> | <code>integer</code> | 数值配置：设置或读取「dormant」。 |
| <code>immobile</code> | <code>integer</code> | 数值配置：设置或读取「immobile」。 |
| <code>legacy_hordes</code> | <code>integer</code> | 数值配置：设置或读取「旧版尸潮」。 |
| <code>legacy_population</code> | <code>integer</code> | 数值配置：设置或读取「旧版 population」。 |
| <code>estimated_size</code> | <code>integer</code> | 数值配置：设置或读取「estimated 大小」。 |
| <code>has_horde</code> | <code>boolean</code> | 布尔开关：设置或读取「是否拥有尸潮」。 |
| <code>existing_only</code> | <code>boolean</code> | 布尔开关：设置或读取「existing 仅」。 |

### CcbHordesApi

<!-- ccb-lua-class:CcbHordesApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16134</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16134)

与「尸潮」相关的服务接口集合。

**函数与方法 (17):**

<!-- ccb-lua-function:CcbHordesApi.alert_entity -->
#### `CcbHordesApi.alert_entity(token, destination, intensity)` {#ccbhordesapi-alert_entity}

执行「警戒实体」操作。

- **参数**
    - `token`（`HordeEntityToken`，**必填**）：字段：「令牌」。
    - `destination`（`TripointCoord`，**必填**）：三维地图坐标：「目标位置」。
    - `intensity`（`integer`，**必填**）：数值配置：「强度」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbHordesApi.broadcast_signal -->
#### `CcbHordesApi.broadcast_signal(center, signal_power)` {#ccbhordesapi-broadcast_signal}

执行「broadcast signal」操作。

- **参数**
    - `center`（`TripointCoord`，**必填**）：三维地图坐标：「中心」。
    - `signal_power`（`integer`，**必填**）：数值配置：「signal 威力」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbHordesApi.contains -->
#### `CcbHordesApi.contains(group, monster)` {#ccbhordesapi-contains}

执行「包含」操作。

- **参数**
    - `group`（`GameId`，**必填**）：强类型游戏 ID：「分组」。
    - `monster`（`GameId`，**必填**）：强类型游戏 ID：「怪物」。
- **返回值**
    - `boolean`：布尔开关。

<!-- ccb-lua-function:CcbHordesApi.definition -->
#### `CcbHordesApi.definition(id, options)` {#ccbhordesapi-definition}

执行「定义」操作。

- **参数**
    - `id`（`GameId`，**必填**）：强类型游戏 ID：「ID」。
    - `options`（`CcbHordePageOptions`，可选）：字段：「选项」。
- **返回值**
    - `CcbHordeDefinition`：字段。

<!-- ccb-lua-function:CcbHordesApi.definitions -->
#### `CcbHordesApi.definitions(options)` {#ccbhordesapi-definitions}

执行「定义」操作。

- **参数**
    - `options`（`CcbHordePageOptions`，可选）：字段：「选项」。
- **返回值**
    - `CcbHordeDefinitionPage`：字段。

<!-- ccb-lua-function:CcbHordesApi.entities -->
#### `CcbHordesApi.entities(center, options)` {#ccbhordesapi-entities}

执行「entities」操作。

- **参数**
    - `center`（`TripointCoord`，**必填**）：三维地图坐标：「中心」。
    - `options`（`CcbHordeEntityQueryOptions`，可选）：字段：「选项」。
- **返回值**
    - `CcbHordeEntityPage`：字段。

<!-- ccb-lua-function:CcbHordesApi.entity -->
#### `CcbHordesApi.entity(token)` {#ccbhordesapi-entity}

执行「实体」操作。

- **参数**
    - `token`（`HordeEntityToken`，**必填**）：字段：「令牌」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbHordesApi.legacy_group -->
#### `CcbHordesApi.legacy_group(token)` {#ccbhordesapi-legacy_group}

执行「旧版分组」操作。

- **参数**
    - `token`（`LegacyHordeToken`，**必填**）：字段：「令牌」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbHordesApi.legacy_groups -->
#### `CcbHordesApi.legacy_groups(center, options)` {#ccbhordesapi-legacy_groups}

执行「旧版分组」操作。

- **参数**
    - `center`（`TripointCoord`，**必填**）：三维地图坐标：「中心」。
    - `options`（`CcbHordeLegacyQueryOptions`，可选）：字段：「选项」。
- **返回值**
    - `CcbHordeLegacyGroupPage`：字段。

<!-- ccb-lua-function:CcbHordesApi.limits -->
#### `CcbHordesApi.limits()` {#ccbhordesapi-limits}

执行「上限」操作。

- **参数**
    - 无需传参
- **返回值**
    - `CcbHordeLimits`：字段。

<!-- ccb-lua-function:CcbHordesApi.monsters -->
#### `CcbHordesApi.monsters(id, recursive, options)` {#ccbhordesapi-monsters}

执行「怪物」操作。

- **参数**
    - `id`（`GameId`，**必填**）：强类型游戏 ID：「ID」。
    - `recursive`（`boolean`，可选）：布尔开关：「recursive」。
    - `options`（`CcbHordeMonsterQuery`，可选）：字段：「选项」。
- **返回值**
    - `CcbHordeMonsterPage`：字段。

<!-- ccb-lua-function:CcbHordesApi.remove_entity -->
#### `CcbHordesApi.remove_entity(token)` {#ccbhordesapi-remove_entity}

移除或清除「实体」。

- **参数**
    - `token`（`HordeEntityToken`，**必填**）：字段：「令牌」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbHordesApi.remove_legacy_group -->
#### `CcbHordesApi.remove_legacy_group(token)` {#ccbhordesapi-remove_legacy_group}

移除或清除「旧版分组」。

- **参数**
    - `token`（`LegacyHordeToken`，**必填**）：字段：「令牌」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbHordesApi.spawn_entity -->
#### `CcbHordesApi.spawn_entity(position, monster)` {#ccbhordesapi-spawn_entity}

执行「生成实体」操作。

- **参数**
    - `position`（`TripointCoord`，**必填**）：三维地图坐标：「坐标」。
    - `monster`（`GameId`，**必填**）：强类型游戏 ID：「怪物」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbHordesApi.spawn_legacy_group -->
#### `CcbHordesApi.spawn_legacy_group(options)` {#ccbhordesapi-spawn_legacy_group}

执行「生成旧版分组」操作。

- **参数**
    - `options`（`CcbHordeLegacyGroupOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbHordesApi.summary -->
#### `CcbHordesApi.summary(position)` {#ccbhordesapi-summary}

执行「summary」操作。

- **参数**
    - `position`（`TripointCoord`，**必填**）：三维地图坐标：「坐标」。
- **返回值**
    - `CcbHordeSummary`：字段。

<!-- ccb-lua-function:CcbHordesApi.update_legacy_group -->
#### `CcbHordesApi.update_legacy_group(token, options)` {#ccbhordesapi-update_legacy_group}

执行「更新旧版分组」操作。

- **参数**
    - `token`（`LegacyHordeToken`，**必填**）：字段：「令牌」。
    - `options`（`CcbHordeLegacyGroupUpdateOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

### CcbInventoryApi

<!-- ccb-lua-class:CcbInventoryApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17547</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17547)

查询、挑选和消耗角色背包物品的服务（支持弹出选择清单与按类型/数量扣减）。

**函数与方法 (34):**

<!-- ccb-lua-function:CcbInventoryApi.carried_items -->
#### `CcbInventoryApi.carried_items(character)` {#ccbinventoryapi-carried_items}

执行「携带的物品」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbInventoryApi.category_count -->
#### `CcbInventoryApi.category_count(character, category)` {#ccbinventoryapi-category_count}

执行「分类数量」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `category`（`GameId`，**必填**）：强类型游戏 ID：「分类」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbInventoryApi.choose -->
#### `CcbInventoryApi.choose(character, candidates, title)` {#ccbinventoryapi-choose}

执行「选择」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `candidates`（`GameHandle[]`，**必填**）：列表数组：「候选」。
    - `title`（`string`，可选）：文本或 ID：「标题」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbInventoryApi.choose_many -->
#### `CcbInventoryApi.choose_many(character, candidates, title)` {#ccbinventoryapi-choose_many}

执行「选择 many」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `candidates`（`GameHandle[]`，**必填**）：列表数组：「候选」。
    - `title`（`string`，可选）：文本或 ID：「标题」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbInventoryApi.choose_many_map -->
#### `CcbInventoryApi.choose_many_map(character, candidates, options)` {#ccbinventoryapi-choose_many_map}

执行「选择 many 地图」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `candidates`（`GameHandle[]`，**必填**）：列表数组：「候选」。
    - `options`（`CcbInventoryChoiceOptions`，可选）：字段：「选项」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbInventoryApi.choose_map -->
#### `CcbInventoryApi.choose_map(character, candidates, options)` {#ccbinventoryapi-choose_map}

执行「选择地图」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `candidates`（`GameHandle[]`，**必填**）：列表数组：「候选」。
    - `options`（`CcbInventoryChoiceOptions`，可选）：字段：「选项」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbInventoryApi.consume -->
#### `CcbInventoryApi.consume(character, item_type, count, charges)` {#ccbinventoryapi-consume}

执行「消耗」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `item_type`（`GameId`，**必填**）：强类型游戏 ID：「物品类型」。
    - `count`（`integer`，可选）：数值配置：「数量」。
    - `charges`（`integer`，可选）：数值配置：「充能次数」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbInventoryApi.consume_by_type -->
#### `CcbInventoryApi.consume_by_type(character, item_type, count, charges)` {#ccbinventoryapi-consume_by_type}

执行「消耗按类型」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `item_type`（`GameId`，**必填**）：强类型游戏 ID：「物品类型」。
    - `count`（`integer`，**必填**）：数值配置：「数量」。
    - `charges`（`integer`，**必填**）：数值配置：「充能次数」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbInventoryApi.consume_dialogue_sum -->
#### `CcbInventoryApi.consume_dialogue_sum(alpha, beta, participant, entries)` {#ccbinventoryapi-consume_dialogue_sum}

执行「消耗对话合计」操作。

- **参数**
    - `alpha`（`GameHandle|nil`，**必填**）：选项取值：「alpha」。
    - `beta`（`GameHandle|nil`，**必填**）：选项取值：「beta」。
    - `participant`（`CcbInventoryDialogueParticipant`，**必填**）：字段：「参与者」。
    - `entries`（`CcbInventoryConsumeSumEntry[]`，**必填**）：列表数组：「条目」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbInventoryApi.consume_sum -->
#### `CcbInventoryApi.consume_sum(character, entries)` {#ccbinventoryapi-consume_sum}

执行「消耗合计」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `entries`（`table`，**必填**）：映射配置表：「条目」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbInventoryApi.contains -->
#### `CcbInventoryApi.contains(character, item)` {#ccbinventoryapi-contains}

执行「包含」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `item`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「物品」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbInventoryApi.give -->
#### `CcbInventoryApi.give(character, item_type, quantity, options)` {#ccbinventoryapi-give}

执行「给予」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `item_type`（`GameId`，**必填**）：强类型游戏 ID：「物品类型」。
    - `quantity`（`integer`，**必填**）：数值配置：「数量」。
    - `options`（`CcbInventoryGiveOptions`，可选）：字段：「选项」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbInventoryApi.give_group -->
#### `CcbInventoryApi.give_group(character, group, options)` {#ccbinventoryapi-give_group}

执行「给予分组」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `group`（`GameId`，**必填**）：强类型游戏 ID：「分组」。
    - `options`（`CcbInventoryGiveOptions`，可选）：字段：「选项」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbInventoryApi.hand_in -->
#### `CcbInventoryApi.hand_in(character, recipient, item_type, count, charges)` {#ccbinventoryapi-hand_in}

执行「hand 内」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `recipient`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「recipient」。
    - `item_type`（`GameId`，**必填**）：强类型游戏 ID：「物品类型」。
    - `count`（`integer`，可选）：数值配置：「数量」。
    - `charges`（`integer`，可选）：数值配置：「充能次数」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbInventoryApi.has_item_flag -->
#### `CcbInventoryApi.has_item_flag(character, flag)` {#ccbinventoryapi-has_item_flag}

判断是否拥有或存在「物品标记」。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `flag`（`GameId`，**必填**）：强类型游戏 ID：「标记」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbInventoryApi.has_item_type_flag -->
#### `CcbInventoryApi.has_item_type_flag(character, flag)` {#ccbinventoryapi-has_item_type_flag}

判断是否拥有或存在「物品类型标记」。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `flag`（`GameId`，**必填**）：强类型游戏 ID：「标记」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbInventoryApi.has_items -->
#### `CcbInventoryApi.has_items(character, item_type, count, charges)` {#ccbinventoryapi-has_items}

判断是否拥有或存在「物品」。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `item_type`（`GameId`，**必填**）：强类型游戏 ID：「物品类型」。
    - `count`（`integer`，**必填**）：数值配置：「数量」。
    - `charges`（`integer`，**必填**）：数值配置：「充能次数」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbInventoryApi.has_items_sum -->
#### `CcbInventoryApi.has_items_sum(character, entries)` {#ccbinventoryapi-has_items_sum}

判断是否拥有或存在「物品合计」。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `entries`（`CcbInventorySumEntry[]`，**必填**）：列表数组：「条目」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbInventoryApi.has_software -->
#### `CcbInventoryApi.has_software(character, software, minimum_charges, device)` {#ccbinventoryapi-has_software}

判断是否拥有或存在「software」。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `software`（`GameId`，**必填**）：强类型游戏 ID：「software」。
    - `minimum_charges`（`integer`，可选）：数值配置：「最小充能次数」。
    - `device`（`GameId`，可选）：强类型游戏 ID：「device」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbInventoryApi.has_stolen_from -->
#### `CcbInventoryApi.has_stolen_from(holder, owner)` {#ccbinventoryapi-has_stolen_from}

判断是否拥有或存在「stolen 起始」。

- **参数**
    - `holder`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「持有者」。
    - `owner`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「所属方」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbInventoryApi.has_type -->
#### `CcbInventoryApi.has_type(character, item_type)` {#ccbinventoryapi-has_type}

判断是否拥有或存在「类型」。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `item_type`（`GameId`，**必填**）：强类型游戏 ID：「物品类型」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbInventoryApi.has_worn_flag -->
#### `CcbInventoryApi.has_worn_flag(character, flag, body_part)` {#ccbinventoryapi-has_worn_flag}

判断是否拥有或存在「worn 标记」。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `flag`（`GameId`，**必填**）：强类型游戏 ID：「标记」。
    - `body_part`（`GameId`，可选）：强类型游戏 ID：「身体部件」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbInventoryApi.is_wearing -->
#### `CcbInventoryApi.is_wearing(character, item_type)` {#ccbinventoryapi-is_wearing}

判断角色当前是否穿着指定类型的装备。

- **参数**
    - `character`（`GameHandle`，**必填**）：角色 `GameHandle`。
    - `item_type`（`GameId`，**必填**）：物品类型 `GameId`。
- **返回值**
    - 返回 `CcbResult`。

<!-- ccb-lua-function:CcbInventoryApi.item_radiation -->
#### `CcbInventoryApi.item_radiation(character, flag, aggregate)` {#ccbinventoryapi-item_radiation}

执行「物品辐射」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `flag`（`GameId`，**必填**）：强类型游戏 ID：「标记」。
    - `aggregate`（`'first'|'last'|'min'|'max'|'sum'|'average'`，可选）：选项取值：「aggregate」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbInventoryApi.items_of_type -->
#### `CcbInventoryApi.items_of_type(character, item_type, shuffle)` {#ccbinventoryapi-items_of_type}

执行「物品的类型」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `item_type`（`GameId`，**必填**）：强类型游戏 ID：「物品类型」。
    - `shuffle`（`boolean`，可选）：布尔开关：「shuffle」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbInventoryApi.items_with_flag -->
#### `CcbInventoryApi.items_with_flag(character, flag)` {#ccbinventoryapi-items_with_flag}

执行「物品带标记」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `flag`（`GameId`，**必填**）：强类型游戏 ID：「标记」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbInventoryApi.receive_group -->
#### `CcbInventoryApi.receive_group(character, group, options)` {#ccbinventoryapi-receive_group}

执行「receive 分组」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `group`（`GameId`，**必填**）：强类型游戏 ID：「分组」。
    - `options`（`CcbInventoryReceiptOptions`，可选）：字段：「选项」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbInventoryApi.receive_item -->
#### `CcbInventoryApi.receive_item(character, item_type, quantity, options)` {#ccbinventoryapi-receive_item}

执行「receive 物品」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `item_type`（`GameId`，**必填**）：强类型游戏 ID：「物品类型」。
    - `quantity`（`integer`，**必填**）：数值配置：「数量」。
    - `options`（`CcbInventoryReceiptOptions`，可选）：字段：「选项」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbInventoryApi.remove_type -->
#### `CcbInventoryApi.remove_type(character, item_type)` {#ccbinventoryapi-remove_type}

移除或清除「类型」。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `item_type`（`GameId`，**必填**）：强类型游戏 ID：「物品类型」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbInventoryApi.resources -->
#### `CcbInventoryApi.resources(character, item_type, quantity)` {#ccbinventoryapi-resources}

执行「resources」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `item_type`（`GameId`，**必填**）：强类型游戏 ID：「物品类型」。
    - `quantity`（`integer`，**必填**）：数值配置：「数量」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbInventoryApi.transfer_by_type -->
#### `CcbInventoryApi.transfer_by_type(character, recipient, item_type, count)` {#ccbinventoryapi-transfer_by_type}

执行「转移按类型」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `recipient`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「recipient」。
    - `item_type`（`GameId`，**必填**）：强类型游戏 ID：「物品类型」。
    - `count`（`integer`，**必填**）：数值配置：「数量」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbInventoryApi.weapon_state -->
#### `CcbInventoryApi.weapon_state(character)` {#ccbinventoryapi-weapon_state}

执行「武器状态」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbInventoryApi.wielded_matches -->
#### `CcbInventoryApi.wielded_matches(character, criterion)` {#ccbinventoryapi-wielded_matches}

执行「手持的 matches」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `criterion`（`GameId`，**必填**）：强类型游戏 ID：「criterion」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbInventoryApi.worn_items -->
#### `CcbInventoryApi.worn_items(character)` {#ccbinventoryapi-worn_items}

执行「worn 物品」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

### CcbInventoryChoiceOptions

<!-- ccb-lua-class:CcbInventoryChoiceOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:476</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L476)

用于描述「背包选项」的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>title?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「标题」。 |
| <code>allow_cancel?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「允许取消」。 |

### CcbInventoryConsumeByTypeResult

<!-- ccb-lua-class:CcbInventoryConsumeByTypeResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17734</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17734)

用于描述「背包消耗按类型结果」的平台接口或数据结构。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>GameId</code> | 唯一标识 ID。 |
| <code>count</code> | <code>integer</code> | 数值配置：设置或读取「数量」。 |
| <code>charges</code> | <code>integer</code> | 数值配置：设置或读取「充能次数」。 |
| <code>matched</code> | <code>boolean</code> | 布尔开关：设置或读取「匹配」。 |

### CcbInventoryConsumeSumEntry

<!-- ccb-lua-class:CcbInventoryConsumeSumEntry -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17550</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17550)

用于描述「背包消耗合计条目」的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>item</code> | <code>GameId</code> | 强类型游戏 ID：设置或读取「物品」。 |
| <code>amount</code> | <code>number</code> | 数值配置：设置或读取「数量」。 |

### CcbInventoryGiveOptions

<!-- ccb-lua-class:CcbInventoryGiveOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:480</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L480)

用于描述「背包给予选项」的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>birthday?</code> | <code>TimePoint</code> | 时刻对象（可选）：设置或读取「birthday」。 |
| <code>charges?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「充能次数」。 |

### CcbInventoryReceiptOptions

<!-- ccb-lua-class:CcbInventoryReceiptOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17710</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17710)

用于描述「背包 receipt 选项」的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>force_equip?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「强制装备」。 |
| <code>container?</code> | <code>GameId</code> | 强类型游戏 ID（可选）：设置或读取「容器」。 |

### CcbInventorySumEntry

<!-- ccb-lua-class:CcbInventorySumEntry -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17639</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17639)

用于描述「背包合计条目」的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>item</code> | <code>GameId</code> | 强类型游戏 ID：设置或读取「物品」。 |
| <code>amount</code> | <code>number</code> | 数值配置：设置或读取「数量」。 |

### CcbInventoryTransferByTypeResult

<!-- ccb-lua-class:CcbInventoryTransferByTypeResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17758</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17758)

用于描述「背包转移按类型结果」的平台接口或数据结构。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>GameId</code> | 唯一标识 ID。 |
| <code>count</code> | <code>integer</code> | 数值配置：设置或读取「数量」。 |
| <code>matched</code> | <code>boolean</code> | 布尔开关：设置或读取「匹配」。 |
| <code>kind</code> | <code>&quot;charges&quot;&#124;&quot;items&quot;&#124;&quot;none&quot;</code> | 选项取值：设置或读取「类型」。 |
| <code>fragments</code> | <code>integer</code> | 数值配置：设置或读取「fragments」。 |
| <code>notice</code> | <code>string</code> | 文本或 ID：设置或读取「提醒」。 |

### CcbInventoryWeaponState

<!-- ccb-lua-class:CcbInventoryWeaponState -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17563</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17563)

用于描述「背包武器状态」的平台接口或数据结构。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>armed</code> | <code>boolean</code> | 布尔开关：设置或读取「armed」。 |
| <code>can_stow</code> | <code>boolean</code> | 布尔开关：设置或读取「是否能收起」。 |
| <code>can_drop</code> | <code>boolean</code> | 布尔开关：设置或读取「是否能丢弃」。 |
| <code>id?</code> | <code>GameId</code> | 唯一标识 ID。 |
| <code>uid?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「唯一编号」。 |

### CcbIonosphereSample

<!-- ccb-lua-class:CcbIonosphereSample -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:22175</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L22175)

用于描述「ionosphere 抽样」的平台接口或数据结构。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>d_electrons_m3</code> | <code>number</code> | 数值配置：设置或读取「d electrons m3」。 |
| <code>e_electrons_m3</code> | <code>number</code> | 数值配置：设置或读取「e electrons m3」。 |
| <code>f_electrons_m3</code> | <code>number</code> | 数值配置：设置或读取「f electrons m3」。 |
| <code>total_electrons_m3</code> | <code>number</code> | 数值配置：设置或读取「总数 electrons m3」。 |
| <code>plasma_frequency_hz</code> | <code>number</code> | 数值配置：设置或读取「plasma 频率 hz」。 |

### CcbItemActivationOptions

<!-- ccb-lua-class:CcbItemActivationOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17327</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17327)

用于描述「物品激活选项」的平台接口或数据结构。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>target</code> | <code>TripointCoord</code> | 三维地图坐标：设置或读取「目标」。 |

### CcbItemActivationResult

<!-- ccb-lua-class:CcbItemActivationResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17330</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17330)

用于描述「物品激活结果」的平台接口或数据结构。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>accepted</code> | <code>boolean</code> | 布尔开关：设置或读取「accepted」。 |
| <code>destroyed</code> | <code>boolean</code> | 布尔开关：设置或读取「destroyed」。 |
| <code>stale</code> | <code>boolean</code> | 布尔开关：设置或读取「stale」。 |
| <code>method</code> | <code>string</code> | 文本或 ID：设置或读取「方法」。 |
| <code>item?</code> | <code>table&lt;string, any&gt;</code> | 映射配置表（可选）：设置或读取「物品」。 |
| <code>handle?</code> | <code>GameHandle</code> | 临时引用编号（`GameHandle`）（可选）：设置或读取「临时句柄」。 |

### CcbItemActivityResult

<!-- ccb-lua-class:CcbItemActivityResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17338</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17338)

用于描述「物品活动结果」的平台接口或数据结构。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>quantity</code> | <code>integer</code> | 数值配置：设置或读取「数量」。 |
| <code>item_uid</code> | <code>integer</code> | 数值配置：设置或读取「物品唯一编号」。 |
| <code>input_handle_retired</code> | <code>boolean</code> | 布尔开关：设置或读取「输入临时句柄 retired」。 |
| <code>activity</code> | <code>table&lt;string, any&gt;</code> | 映射配置表：设置或读取「活动」。 |

### CcbItemCategoriesApi

<!-- ccb-lua-class:CcbItemCategoriesApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17386</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17386)

与「物品分类」相关的服务接口集合。

**函数与方法 (3):**

<!-- ccb-lua-function:CcbItemCategoriesApi.set_spawn_rate -->
#### `CcbItemCategoriesApi.set_spawn_rate(id, rate)` {#ccbitemcategoriesapi-set_spawn_rate}

设置「生成 rate」。

- **参数**
    - `id`（`GameId`，**必填**）：强类型游戏 ID：「ID」。
    - `rate`（`number`，**必填**）：数值配置：「rate」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbItemCategoriesApi.set_spawn_rates -->
#### `CcbItemCategoriesApi.set_spawn_rates(updates)` {#ccbitemcategoriesapi-set_spawn_rates}

设置「生成 rates」。

- **参数**
    - `updates`（`CcbItemCategorySpawnRateOptions[]`，**必填**）：列表数组：「updates」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbItemCategoriesApi.spawn_rate -->
#### `CcbItemCategoriesApi.spawn_rate(id)` {#ccbitemcategoriesapi-spawn_rate}

执行「生成 rate」操作。

- **参数**
    - `id`（`GameId`，**必填**）：强类型游戏 ID：「ID」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

### CcbItemCategorySpawnRateBatchResult

<!-- ccb-lua-class:CcbItemCategorySpawnRateBatchResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17382</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17382)

用于描述「物品分类生成 rate 批量结果」的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>items</code> | <code>CcbItemCategorySpawnRateResult[]</code> | 当前页返回的结果数组。 |
| <code>count</code> | <code>integer</code> | 数值配置：设置或读取「数量」。 |

### CcbItemCategorySpawnRateOptions

<!-- ccb-lua-class:CcbItemCategorySpawnRateOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17372</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17372)

用于描述「物品分类生成 rate 选项」的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>GameId</code> | 唯一标识 ID。 |
| <code>spawn_rate</code> | <code>number</code> | 数值配置：设置或读取「生成 rate」。 |

### CcbItemCategorySpawnRateResult

<!-- ccb-lua-class:CcbItemCategorySpawnRateResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17376</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17376)

用于描述「物品分类生成 rate 结果」的平台接口或数据结构。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>GameId</code> | 唯一标识 ID。 |
| <code>before</code> | <code>number</code> | 数值配置：设置或读取「之前」。 |
| <code>after</code> | <code>number</code> | 数值配置：设置或读取「之后」。 |
| <code>changed</code> | <code>boolean</code> | 布尔开关：设置或读取「变更」。 |

### CcbItemFaultOptions

<!-- ccb-lua-class:CcbItemFaultOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17365</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17365)

用于描述「物品故障选项」的平台接口或数据结构。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>force?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「强制」。 |
| <code>message?</code> | <code>boolean</code> | 面向读者的说明文字。 |
| <code>holder?</code> | <code>GameHandle</code> | 临时引用编号（`GameHandle`）（可选）：设置或读取「持有者」。 |

### CcbItemHolder

<!-- ccb-lua-class:CcbItemHolder -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17273</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17273)

用于描述「物品持有者」的平台接口或数据结构。

**字段 (8):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>kind</code> | <code>&#x27;character&#x27;&#124;&#x27;map_tile&#x27;&#124;&#x27;container_pocket&#x27;&#124;&#x27;vehicle_cargo&#x27;</code> | 选项取值：设置或读取「类型」。 |
| <code>character?</code> | <code>GameHandle</code> | 临时引用编号（`GameHandle`）（可选）：设置或读取「角色」。 |
| <code>slot?</code> | <code>&#x27;inventory&#x27;&#124;&#x27;worn&#x27;&#124;&#x27;wielded&#x27;</code> | 选项取值（可选）：设置或读取「槽位」。 |
| <code>tile?</code> | <code>MapTileToken</code> | 字段（可选）：设置或读取「方格」。 |
| <code>container?</code> | <code>GameHandle</code> | 临时引用编号（`GameHandle`）（可选）：设置或读取「容器」。 |
| <code>pocket_index?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「口袋索引」。 |
| <code>vehicle?</code> | <code>GameHandle</code> | 临时引用编号（`GameHandle`）（可选）：设置或读取「载具」。 |
| <code>part?</code> | <code>GameHandle</code> | 临时引用编号（`GameHandle`）（可选）：设置或读取「部件」。 |

### CcbItemPageContinuation

<!-- ccb-lua-class:CcbItemPageContinuation -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17264</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17264)

用于描述「物品分页 continuation」的平台接口或数据结构。

**字段 (7):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>continuation_id</code> | <code>integer</code> | 数值配置：设置或读取「continuation ID」。 |
| <code>holder</code> | <code>CcbItemHolder</code> | 字段：设置或读取「持有者」。 |
| <code>page_size</code> | <code>integer</code> | 数值配置：设置或读取「分页大小」。 |
| <code>max_depth</code> | <code>integer</code> | 数值配置：设置或读取「最大深度」。 |
| <code>recursive</code> | <code>boolean</code> | 布尔开关：设置或读取「recursive」。 |
| <code>same_runtime_world_holder</code> | <code>boolean</code> | 布尔开关：设置或读取「same 运行时世界持有者」。 |
| <code>reason</code> | <code>&#x27;page&#x27;&#124;&#x27;node_budget&#x27;</code> | 选项取值：设置或读取「原因」。 |

### CcbItemPageEntry

<!-- ccb-lua-class:CcbItemPageEntry -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17283</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17283)

用于描述「物品分页条目」的平台接口或数据结构。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>handle</code> | <code>GameHandle</code> | 临时引用编号（`GameHandle`）：设置或读取「临时句柄」。 |
| <code>snapshot</code> | <code>table&lt;string, any&gt;</code> | 映射配置表：设置或读取「快照」。 |
| <code>holder</code> | <code>CcbItemHolder</code> | 字段：设置或读取「持有者」。 |
| <code>depth</code> | <code>integer</code> | 数值配置：设置或读取「深度」。 |
| <code>uid</code> | <code>integer</code> | 数值配置：设置或读取「唯一编号」。 |
| <code>parent_uid?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「parent 唯一编号」。 |

### CcbItemPageResult

<!-- ccb-lua-class:CcbItemPageResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17291</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17291)

用于描述「物品分页结果」的平台接口或数据结构。

**字段 (11):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>items</code> | <code>CcbItemPageEntry[]</code> | 当前页返回的结果数组。 |
| <code>holder</code> | <code>CcbItemHolder</code> | 字段：设置或读取「持有者」。 |
| <code>page_size</code> | <code>integer</code> | 数值配置：设置或读取「分页大小」。 |
| <code>returned</code> | <code>integer</code> | 当前这一页实际返回的条目数。 |
| <code>complete</code> | <code>boolean</code> | 布尔开关：设置或读取「完成」。 |
| <code>truncated</code> | <code>boolean</code> | 结果是否因超过上限而被截断。 |
| <code>stop_reason</code> | <code>&#x27;empty&#x27;&#124;&#x27;complete&#x27;&#124;&#x27;page&#x27;&#124;&#x27;node_budget&#x27;&#124;&#x27;max_depth&#x27;&#124;&#x27;cycle&#x27;&#124;&#x27;repeated_item&#x27;&#124;&#x27;invalid_pocket&#x27;&#124;&#x27;stale_cursor&#x27;</code> | 选项取值：设置或读取「stop 原因」。 |
| <code>max_depth</code> | <code>integer</code> | 数值配置：设置或读取「最大深度」。 |
| <code>recursive</code> | <code>boolean</code> | 布尔开关：设置或读取「recursive」。 |
| <code>continuation?</code> | <code>CcbItemPageContinuation</code> | 字段（可选）：设置或读取「continuation」。 |
| <code>next?</code> | <code>CcbItemPageContinuation</code> | 字段（可选）：设置或读取「下一个」。 |

### CcbItemRelocationValue

<!-- ccb-lua-class:CcbItemRelocationValue -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15434</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15434)

用于描述「物品 relocation 值」的平台接口或数据结构。

**字段 (9):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>accepted</code> | <code>boolean</code> | 布尔开关：设置或读取「accepted」。 |
| <code>changed</code> | <code>boolean</code> | 布尔开关：设置或读取「变更」。 |
| <code>source_removed</code> | <code>boolean</code> | 布尔开关：设置或读取「来源 removed」。 |
| <code>before</code> | <code>TripointCoord</code> | 三维地图坐标：设置或读取「之前」。 |
| <code>requested</code> | <code>TripointCoord</code> | 三维地图坐标：设置或读取「请求的」。 |
| <code>after?</code> | <code>TripointCoord</code> | 三维地图坐标（可选）：设置或读取「之后」。 |
| <code>handle?</code> | <code>GameHandle</code> | 临时引用编号（`GameHandle`）（可选）：设置或读取「临时句柄」。 |
| <code>remote?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「remote」。 |
| <code>reason?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「原因」。 |

### CcbItemTransferResult

<!-- ccb-lua-class:CcbItemTransferResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17354</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17354)

用于描述「物品转移结果」的平台接口或数据结构。

**字段 (9):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>accepted</code> | <code>boolean</code> | 布尔开关：设置或读取「accepted」。 |
| <code>changed</code> | <code>boolean</code> | 布尔开关：设置或读取「变更」。 |
| <code>quantity</code> | <code>integer</code> | 数值配置：设置或读取「数量」。 |
| <code>source_handle_stale</code> | <code>boolean</code> | 布尔开关：设置或读取「来源临时句柄 stale」。 |
| <code>old_handle_stale</code> | <code>boolean</code> | 布尔开关：设置或读取「旧临时句柄 stale」。 |
| <code>handle</code> | <code>GameHandle</code> | 临时引用编号（`GameHandle`）：设置或读取「临时句柄」。 |
| <code>source_holder</code> | <code>CcbItemHolder</code> | 字段：设置或读取「来源持有者」。 |
| <code>holder</code> | <code>CcbItemHolder</code> | 字段：设置或读取「持有者」。 |
| <code>item</code> | <code>table&lt;string, any&gt;</code> | 映射配置表：设置或读取「物品」。 |

### CcbItemTransformOptions

<!-- ccb-lua-class:CcbItemTransformOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17315</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17315)

用于描述「物品变形选项」的平台接口或数据结构。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>carrier?</code> | <code>GameHandle</code> | 临时引用编号（`GameHandle`）（可选）：设置或读取「carrier」。 |
| <code>active?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「启用」。 |
| <code>browsed?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「browsed」。 |

### CcbItemTransformResult

<!-- ccb-lua-class:CcbItemTransformResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17320</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17320)

用于描述「物品变形结果」的平台接口或数据结构。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>before</code> | <code>table&lt;string, any&gt;</code> | 映射配置表：设置或读取「之前」。 |
| <code>after</code> | <code>table&lt;string, any&gt;</code> | 映射配置表：设置或读取「之后」。 |
| <code>changed</code> | <code>boolean</code> | 布尔开关：设置或读取「变更」。 |
| <code>old_handle_stale</code> | <code>boolean</code> | 布尔开关：设置或读取「旧临时句柄 stale」。 |
| <code>handle</code> | <code>GameHandle</code> | 临时引用编号（`GameHandle`）：设置或读取「临时句柄」。 |

### CcbItemUpdateOptions

<!-- ccb-lua-class:CcbItemUpdateOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17304</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17304)

用于描述「物品更新选项」的平台接口或数据结构。

**字段 (9):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>charges?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「充能次数」。 |
| <code>damage?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「伤害」。 |
| <code>degradation?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「degradation」。 |
| <code>burnt?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「burnt」。 |
| <code>favorite?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「favorite」。 |
| <code>active?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「启用」。 |
| <code>browsed?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「browsed」。 |
| <code>relative_rot?</code> | <code>number</code> | 数值配置（可选）：设置或读取「relative rot」。 |
| <code>rot?</code> | <code>TimeDuration</code> | 时长对象（可选）：设置或读取「rot」。 |

### CcbItemsApi

<!-- ccb-lua-class:CcbItemsApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17407</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17407)

操作单个物品实体的服务：激活、读取/写入自定义变量、检查弹药、修改状态与查询属性。

**函数与方法 (29):**

<!-- ccb-lua-function:CcbItemsApi.activate -->
#### `CcbItemsApi.activate(item_handle, character_handle, method, options)` {#ccbitemsapi-activate}

触发某件物品实体上的使用/激活方法。

- **参数**
    - `item_handle`（`GameHandle`，**必填**）：物品 `GameHandle`。
    - `character_handle`（`GameHandle`，**必填**）：使用者角色 `GameHandle`。
    - `method`（`string`，**必填**）：可选的激活方法名。
    - `options`（`CcbItemActivationOptions`，**必填**）：可选参数表。
- **返回值**
    - 返回 `CcbResult`。

<!-- ccb-lua-function:CcbItemsApi.ammo_sufficient -->
#### `CcbItemsApi.ammo_sufficient(item_handle, character, method, quantity)` {#ccbitemsapi-ammo_sufficient}

执行「弹药 sufficient」操作。

- **参数**
    - `item_handle`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「物品临时句柄」。
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `method`（`string`，可选）：文本或 ID：「方法」。
    - `quantity`（`integer`，可选）：数值配置：「数量」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbItemsApi.clear_old_owner -->
#### `CcbItemsApi.clear_old_owner(item_handle)` {#ccbitemsapi-clear_old_owner}

移除或清除「旧所属方」。

- **参数**
    - `item_handle`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「物品临时句柄」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbItemsApi.clear_owner -->
#### `CcbItemsApi.clear_owner(item_handle, remember_previous)` {#ccbitemsapi-clear_owner}

移除或清除「所属方」。

- **参数**
    - `item_handle`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「物品临时句柄」。
    - `remember_previous`（`boolean`，可选）：布尔开关：「remember 上一个」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbItemsApi.erase_var -->
#### `CcbItemsApi.erase_var(handle, key)` {#ccbitemsapi-erase_var}

移除或清除「变量」。

- **参数**
    - `handle`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「临时句柄」。
    - `key`（`string`，**必填**）：文本或 ID：「键」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbItemsApi.food_fun -->
#### `CcbItemsApi.food_fun(id)` {#ccbitemsapi-food_fun}

执行「食物愉悦度」操作。

- **参数**
    - `id`（`GameId`，**必填**）：强类型游戏 ID：「ID」。
- **返回值**
    - `integer`：数值配置。

<!-- ccb-lua-function:CcbItemsApi.get_color_grading_mask -->
#### `CcbItemsApi.get_color_grading_mask(handle)` {#ccbitemsapi-get_color_grading_mask}

读取「颜色分级遮罩」。

- **参数**
    - `handle`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「临时句柄」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbItemsApi.get_var -->
#### `CcbItemsApi.get_var(handle, key)` {#ccbitemsapi-get_var}

读取「变量」。

- **参数**
    - `handle`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「临时句柄」。
    - `key`（`string`，**必填**）：文本或 ID：「键」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbItemsApi.gun_damage -->
#### `CcbItemsApi.gun_damage(handle, damage_type, with_ammo)` {#ccbitemsapi-gun_damage}

执行「枪械伤害」操作。

- **参数**
    - `handle`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「临时句柄」。
    - `damage_type`（`GameId`，可选）：强类型游戏 ID：「伤害类型」。
    - `with_ammo`（`boolean`，可选）：布尔开关：「带弹药」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbItemsApi.has_ammo -->
#### `CcbItemsApi.has_ammo(item_handle, character)` {#ccbitemsapi-has_ammo}

判断是否拥有或存在「弹药」。

- **参数**
    - `item_handle`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「物品临时句柄」。
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbItemsApi.has_flag -->
#### `CcbItemsApi.has_flag(handle, flag)` {#ccbitemsapi-has_flag}

判断是否拥有或存在「标记」。

- **参数**
    - `handle`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「临时句柄」。
    - `flag`（`GameId`，**必填**）：强类型游戏 ID：「标记」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbItemsApi.has_technique -->
#### `CcbItemsApi.has_technique(handle, technique)` {#ccbitemsapi-has_technique}

判断是否拥有或存在「招式」。

- **参数**
    - `handle`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「临时句柄」。
    - `technique`（`GameId`，**必填**）：强类型游戏 ID：「招式」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbItemsApi.melee_damage -->
#### `CcbItemsApi.melee_damage(handle, damage_type)` {#ccbitemsapi-melee_damage}

执行「近战伤害」操作。

- **参数**
    - `handle`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「临时句柄」。
    - `damage_type`（`GameId`，可选）：强类型游戏 ID：「伤害类型」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbItemsApi.modify_battery_charges -->
#### `CcbItemsApi.modify_battery_charges(handle, delta)` {#ccbitemsapi-modify_battery_charges}

调整「电池充能次数」。

- **参数**
    - `handle`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「临时句柄」。
    - `delta`（`integer`，**必填**）：数值配置：「变化量」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbItemsApi.on_map -->
#### `CcbItemsApi.on_map(center, minimum, maximum)` {#ccbitemsapi-on_map}

执行「在地图」操作。

- **参数**
    - `center`（`TripointCoord`，**必填**）：三维地图坐标：「中心」。
    - `minimum`（`integer`，**必填**）：数值配置：「最小」。
    - `maximum`（`integer`，**必填**）：数值配置：「最大」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbItemsApi.page -->
#### `CcbItemsApi.page(holder, options, continuation)` {#ccbitemsapi-page}

执行「分页」操作。

- **参数**
    - `holder`（`CcbItemHolder`，**必填**）：字段：「持有者」。
    - `options`（`table<string, integer|boolean>`，可选）：映射配置表：「选项」。
    - `continuation`（`CcbItemPageContinuation`，可选）：字段：「continuation」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbItemsApi.possible_from_group -->
#### `CcbItemsApi.possible_from_group(group, options)` {#ccbitemsapi-possible_from_group}

执行「possible 起始分组」操作。

- **参数**
    - `group`（`GameId`，**必填**）：强类型游戏 ID：「分组」。
    - `options`（`{order?: "id"|"native"}`，可选）：选项取值：「选项」。
- **返回值**
    - `table`：映射配置表。

<!-- ccb-lua-function:CcbItemsApi.quality -->
#### `CcbItemsApi.quality(handle, quality, strict)` {#ccbitemsapi-quality}

执行「工具品质」操作。

- **参数**
    - `handle`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「临时句柄」。
    - `quality`（`GameId`，**必填**）：强类型游戏 ID：「工具品质」。
    - `strict`（`boolean`，可选）：布尔开关：「strict」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbItemsApi.set_color_grading_mask -->
#### `CcbItemsApi.set_color_grading_mask(handle, mask)` {#ccbitemsapi-set_color_grading_mask}

设置「颜色分级遮罩」。

- **参数**
    - `handle`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「临时句柄」。
    - `mask`（`CcbColorGradingMask`，可选）：字段：「遮罩」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbItemsApi.set_fault -->
#### `CcbItemsApi.set_fault(handle, fault, options)` {#ccbitemsapi-set_fault}

设置「故障」。

- **参数**
    - `handle`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「临时句柄」。
    - `fault`（`GameId`，**必填**）：强类型游戏 ID：「故障」。
    - `options`（`CcbItemFaultOptions`，可选）：字段：「选项」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbItemsApi.set_flag -->
#### `CcbItemsApi.set_flag(handle, flag, enabled)` {#ccbitemsapi-set_flag}

设置「标记」。

- **参数**
    - `handle`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「临时句柄」。
    - `flag`（`GameId`，**必填**）：强类型游戏 ID：「标记」。
    - `enabled`（`boolean`，**必填**）：布尔开关：「已启用」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbItemsApi.set_owner -->
#### `CcbItemsApi.set_owner(item_handle, owner, remember_previous)` {#ccbitemsapi-set_owner}

设置「所属方」。

- **参数**
    - `item_handle`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「物品临时句柄」。
    - `owner`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「所属方」。
    - `remember_previous`（`boolean`，可选）：布尔开关：「remember 上一个」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbItemsApi.set_random_fault -->
#### `CcbItemsApi.set_random_fault(handle, fault_type, options)` {#ccbitemsapi-set_random_fault}

设置「随机故障」。

- **参数**
    - `handle`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「临时句柄」。
    - `fault_type`（`string`，**必填**）：文本或 ID：「故障类型」。
    - `options`（`CcbItemFaultOptions`，可选）：字段：「选项」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbItemsApi.set_technique -->
#### `CcbItemsApi.set_technique(handle, technique, enabled)` {#ccbitemsapi-set_technique}

设置「招式」。

- **参数**
    - `handle`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「临时句柄」。
    - `technique`（`GameId`，**必填**）：强类型游戏 ID：「招式」。
    - `enabled`（`boolean`，**必填**）：布尔开关：「已启用」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbItemsApi.set_var -->
#### `CcbItemsApi.set_var(handle, key, value)` {#ccbitemsapi-set_var}

设置「变量」。

- **参数**
    - `handle`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「临时句柄」。
    - `key`（`string`，**必填**）：文本或 ID：「键」。
    - `value`（`string|number|TripointCoord`，**必填**）：选项取值：「值」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbItemsApi.snapshot -->
#### `CcbItemsApi.snapshot(handle, relation_limit)` {#ccbitemsapi-snapshot}

读取当前状态快照。

- **参数**
    - `handle`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「临时句柄」。
    - `relation_limit`（`integer`，可选）：数值配置：「relation 上限」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbItemsApi.transfer -->
#### `CcbItemsApi.transfer(item_handle, source_holder, destination_holder, quantity)` {#ccbitemsapi-transfer}

执行「转移」操作。

- **参数**
    - `item_handle`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「物品临时句柄」。
    - `source_holder`（`CcbItemHolder`，**必填**）：字段：「来源持有者」。
    - `destination_holder`（`CcbItemHolder`，**必填**）：字段：「目标位置持有者」。
    - `quantity`（`integer`，可选）：数值配置：「数量」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbItemsApi.transform -->
#### `CcbItemsApi.transform(handle, target, options)` {#ccbitemsapi-transform}

执行「变形」操作。

- **参数**
    - `handle`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「临时句柄」。
    - `target`（`GameId`，**必填**）：强类型游戏 ID：「目标」。
    - `options`（`CcbItemTransformOptions`，可选）：字段：「选项」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbItemsApi.update -->
#### `CcbItemsApi.update(handle, updates)` {#ccbitemsapi-update}

执行「更新」操作。

- **参数**
    - `handle`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「临时句柄」。
    - `updates`（`CcbItemUpdateOptions`，**必填**）：字段：「updates」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

### CcbMapApi

<!-- ccb-lua-class:CcbMapApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:561</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L561)

读取和修改当前局部地图方格的地形、家具、陷阱与快照。

**函数与方法 (4):**

<!-- ccb-lua-function:CcbMapApi.edit -->
#### `CcbMapApi.edit(tile, expected_revision, changes)` {#ccbmapapi-edit}

执行「修改」操作。

- **参数**
    - `tile`（`MapTileToken`，**必填**）：字段：「方格」。
    - `expected_revision`（`integer`，**必填**）：数值配置：「expected 版本号」。
    - `changes`（`CcbMapTileChanges`，**必填**）：字段：「变更内容」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbMapApi.snapshot -->
#### `CcbMapApi.snapshot(tile, options)` {#ccbmapapi-snapshot}

读取当前状态快照。

- **参数**
    - `tile`（`MapTileToken`，**必填**）：字段：「方格」。
    - `options`（`CcbMapSnapshotOptions`，可选）：字段：「选项」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbMapApi.tile -->
#### `CcbMapApi.tile(position)` {#ccbmapapi-tile}

获取当前地图指定位置的方格句柄或信息。

- **参数**
    - `position`（`TripointCoord`，**必填**）：地图坐标 `TripointCoord`。
- **返回值**
    - 返回 `CcbResult`。

<!-- ccb-lua-function:CcbMapApi.trap_set -->
#### `CcbMapApi.trap_set(tile, expected_revision, trap)` {#ccbmapapi-trap_set}

执行「陷阱设置」操作。

- **参数**
    - `tile`（`MapTileToken`，**必填**）：字段：「方格」。
    - `expected_revision`（`integer`，**必填**）：数值配置：「expected 版本号」。
    - `trap`（`GameId`，**必填**）：强类型游戏 ID：「陷阱」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

### CcbMapColorGradingMask

<!-- ccb-lua-class:CcbMapColorGradingMask -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4618</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4618)

用于描述「地图颜色分级遮罩」的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>color?</code> | <code>string&#124;integer[]</code> | 显示颜色名。 |
| <code>intensity?</code> | <code>number</code> | 数值配置（可选）：设置或读取「强度」。 |

### CcbMapSnapshotOptions

<!-- ccb-lua-class:CcbMapSnapshotOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:557</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L557)

用于描述「地图快照选项」的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>field_limit?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「场上限」。 |
| <code>signage_limit?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「signage 上限」。 |

### CcbMapTileChanges

<!-- ccb-lua-class:CcbMapTileChanges -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:547</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L547)

用于描述「地图方格变更内容」的平台接口或数据结构。

**字段 (8):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>terrain?</code> | <code>GameId</code> | 强类型游戏 ID（可选）：设置或读取「地形」。 |
| <code>furniture?</code> | <code>GameId&#124;table&lt;string, boolean&#124;GameId&gt;</code> | 选项取值（可选）：设置或读取「家具」。 |
| <code>furniture_clear?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「家具清除」。 |
| <code>trap?</code> | <code>GameId&#124;table&lt;string, boolean&#124;GameId&gt;</code> | 选项取值（可选）：设置或读取「陷阱」。 |
| <code>trap_clear?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「陷阱清除」。 |
| <code>field?</code> | <code>CcbMapTileFieldChange&#124;CcbMapTileFieldChange[]</code> | 列表数组（可选）：设置或读取「场」。 |
| <code>fields?</code> | <code>CcbMapTileFieldChange&#124;CcbMapTileFieldChange[]</code> | 列表数组（可选）：设置或读取「场」。 |
| <code>remove_field?</code> | <code>GameId&#124;GameId[]</code> | 列表数组（可选）：设置或读取「移除场」。 |

### CcbMapTileFieldChange

<!-- ccb-lua-class:CcbMapTileFieldChange -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:540</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L540)

用于描述「地图方格场变更」的平台接口或数据结构。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>GameId</code> | 唯一标识 ID。 |
| <code>intensity?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「强度」。 |
| <code>age?</code> | <code>TimeDuration</code> | 时长对象（可选）：设置或读取「年龄」。 |
| <code>hit_player?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「hit 玩家」。 |
| <code>remove?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「移除」。 |

### CcbMapTileSnapshot

<!-- ccb-lua-class:CcbMapTileSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:524</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L524)

用于描述「地图方格快照」的平台接口或数据结构。

**字段 (14):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>position</code> | <code>TripointCoord</code> | 三维地图坐标：设置或读取「坐标」。 |
| <code>terrain</code> | <code>GameId</code> | 强类型游戏 ID：设置或读取「地形」。 |
| <code>terrain_name</code> | <code>string</code> | 文本或 ID：设置或读取「地形名称」。 |
| <code>furniture?</code> | <code>GameId</code> | 强类型游戏 ID（可选）：设置或读取「家具」。 |
| <code>furniture_name?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「家具名称」。 |
| <code>trap?</code> | <code>GameId</code> | 强类型游戏 ID（可选）：设置或读取「陷阱」。 |
| <code>trap_name?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「陷阱名称」。 |
| <code>trap_benign?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「陷阱 benign」。 |
| <code>fields</code> | <code>table&lt;string, any&gt;</code> | 映射配置表：设置或读取「场」。 |
| <code>signage</code> | <code>string</code> | 文本或 ID：设置或读取「signage」。 |
| <code>signage_truncated</code> | <code>boolean</code> | 布尔开关：设置或读取「signage 已截断」。 |
| <code>vehicle_part</code> | <code>table&lt;string, any&gt;</code> | 映射配置表：设置或读取「载具部件」。 |
| <code>item_count</code> | <code>integer</code> | 数值配置：设置或读取「物品数量」。 |
| <code>revision</code> | <code>integer</code> | 数值配置：设置或读取「版本号」。 |

### CcbMapgenApi

<!-- ccb-lua-class:CcbMapgenApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14010</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14010)

在运行时定义、应用或预约地图生成补丁与调色板。

**函数与方法 (10):**

<!-- ccb-lua-function:CcbMapgenApi.apply -->
#### `CcbMapgenApi.apply(target, update, options)` {#ccbmapgenapi-apply}

执行「应用」操作。

- **参数**
    - `target`（`OvermapTileToken`，**必填**）：字段：「目标」。
    - `update`（`MapgenUpdateToken`，**必填**）：字段：「更新」。
    - `options`（`CcbMapgenApplyOptions`，可选）：字段：「选项」。
- **返回值**
    - `CcbMapgenTransactionResult`：字段。

<!-- ccb-lua-function:CcbMapgenApi.define -->
#### `CcbMapgenApi.define(descriptor)` {#ccbmapgenapi-define}

执行「定义」操作。

- **参数**
    - `descriptor`（`table`，**必填**）：映射配置表：「描述表」。
- **返回值**
    - `any`：字段。

<!-- ccb-lua-function:CcbMapgenApi.limits -->
#### `CcbMapgenApi.limits()` {#ccbmapgenapi-limits}

执行「上限」操作。

- **参数**
    - 无需传参
- **返回值**
    - `any`：字段。

<!-- ccb-lua-function:CcbMapgenApi.on_generate -->
#### `CcbMapgenApi.on_generate(handler_id, options)` {#ccbmapgenapi-on_generate}

执行「在生成」操作。

- **参数**
    - `handler_id`（`string`，**必填**）：文本或 ID：「回调 ID」。
    - `options`（`CcbPlatformMapgenRegistrationOptions`，可选）：字段：「选项」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbMapgenApi.on_postprocess -->
#### `CcbMapgenApi.on_postprocess(handler_id, options)` {#ccbmapgenapi-on_postprocess}

执行「在后处理」操作。

- **参数**
    - `handler_id`（`string`，**必填**）：文本或 ID：「回调 ID」。
    - `options`（`CcbPlatformMapgenRegistrationOptions`，可选）：字段：「选项」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbMapgenApi.patch -->
#### `CcbMapgenApi.patch()` {#ccbmapgenapi-patch}

执行「补丁」操作。

- **参数**
    - 无需传参
- **返回值**
    - `MapgenPatch`：字段。

<!-- ccb-lua-function:CcbMapgenApi.register_palette -->
#### `CcbMapgenApi.register_palette(descriptor)` {#ccbmapgenapi-register_palette}

注册「调色板」。

- **参数**
    - `descriptor`（`table`，**必填**）：映射配置表：「描述表」。
- **返回值**
    - `any`：字段。

<!-- ccb-lua-function:CcbMapgenApi.run_update -->
#### `CcbMapgenApi.run_update(target, update, options)` {#ccbmapgenapi-run_update}

执行「运行更新」操作。

- **参数**
    - `target`（`OvermapTileToken`，**必填**）：字段：「目标」。
    - `update`（`MapgenUpdateToken|MapgenPatch`，**必填**）：选项取值：「更新」。
    - `options`（`CcbMapgenRunOptions`，可选）：字段：「选项」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbMapgenApi.schedule_update -->
#### `CcbMapgenApi.schedule_update(target, update, delay, key)` {#ccbmapgenapi-schedule_update}

执行「预约更新」操作。

- **参数**
    - `target`（`OvermapTileToken`，**必填**）：字段：「目标」。
    - `update`（`MapgenUpdateToken`，**必填**）：字段：「更新」。
    - `delay`（`TimeDuration`，**必填**）：时长对象：「延迟」。
    - `key`（`string`，可选）：文本或 ID：「键」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbMapgenApi.update_token -->
#### `CcbMapgenApi.update_token(id)` {#ccbmapgenapi-update_token}

执行「更新令牌」操作。

- **参数**
    - `id`（`GameId`，**必填**）：强类型游戏 ID：「ID」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

### CcbMapgenApplyOptions

<!-- ccb-lua-class:CcbMapgenApplyOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:13892</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13892)

用于描述「地图生成应用选项」的平台接口或数据结构。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>cancel_on_collision?</code> | <code>true</code> | 字段（可选）：设置或读取「取消在 collision」。 |

### CcbMapgenRunOptions

<!-- ccb-lua-class:CcbMapgenRunOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14003</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14003)

用于描述「地图生成运行选项」的平台接口或数据结构。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>mission?</code> | <code>MissionToken</code> | 字段（可选）：设置或读取「任务」。 |
| <code>mission_source?</code> | <code>GameHandle</code> | 临时引用编号（`GameHandle`）（可选）：设置或读取「任务来源」。 |
| <code>cancel_on_collision?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「取消在 collision」。 |

### CcbMapgenTransactionError

<!-- ccb-lua-class:CcbMapgenTransactionError -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:13880</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13880) · **继承:** [<code>CcbPlatformResultError</code>](entrypoint-and-core.md#ccbplatformresulterror)

用于描述「地图生成 transaction 错误」的平台接口或数据结构。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>state</code> | <code>&#x27;rejected&#x27;&#124;&#x27;rolled_back&#x27;&#124;&#x27;rollback_failed&#x27;</code> | 选项取值：设置或读取「状态」。 |
| <code>code</code> | <code>string</code> | 机器可识别的错误代码或状态代码。 |
| <code>message</code> | <code>string</code> | 面向读者的说明文字。 |
| <code>footprint?</code> | <code>MapgenTransactionFootprint</code> | 字段（可选）：设置或读取「footprint」。 |
| <code>target</code> | <code>OvermapTileToken</code> | 字段：设置或读取「目标」。 |
| <code>update</code> | <code>MapgenUpdateToken</code> | 字段：设置或读取「更新」。 |

### CcbMapgenTransactionResult

<!-- ccb-lua-class:CcbMapgenTransactionResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:13888</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13888) · **继承:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

用于描述「地图生成 transaction 结果」的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>value?</code> | <code>MapgenTransactionResult</code> | 操作成功时返回的具体结果数据。 |
| <code>error?</code> | <code>CcbMapgenTransactionError</code> | 操作失败时的错误信息表（含 `code` 和 `message`）。 |

### CcbMartialArtQueryOptions

<!-- ccb-lua-class:CcbMartialArtQueryOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19963</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19963)

用于描述「武术 art 查询选项」的平台接口或数据结构。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「偏移」。 |
| <code>limit?</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>query?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「查询」。 |

### CcbMartialArtStateQueryOptions

<!-- ccb-lua-class:CcbMartialArtStateQueryOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19968</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19968)

用于描述「武术 art 状态查询选项」的平台接口或数据结构。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「偏移」。 |
| <code>limit?</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>teachable_only?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「teachable 仅」。 |

### CcbMartialArtsApi

<!-- ccb-lua-class:CcbMartialArtsApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19955</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19955)

与「武术 arts」相关的服务接口集合。

**函数与方法 (1):**

<!-- ccb-lua-function:CcbMartialArtsApi.current -->
#### `CcbMartialArtsApi.current(character)` {#ccbmartialartsapi-current}

执行「当前」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

### CcbMissionActiveOptions

<!-- ccb-lua-class:CcbMissionActiveOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:456</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L456)

用于描述「任务启用选项」的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「偏移」。 |
| <code>limit?</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |

### CcbMissionActivePage

<!-- ccb-lua-class:CcbMissionActivePage -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16865</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16865)

用于描述「任务启用分页」的平台接口或数据结构。

**字段 (7):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>items</code> | <code>CcbMissionSnapshot[]</code> | 当前页返回的结果数组。 |
| <code>total</code> | <code>integer</code> | 匹配条件的总条目数。 |
| <code>offset</code> | <code>integer</code> | 数值配置：设置或读取「偏移」。 |
| <code>limit</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>returned</code> | <code>integer</code> | 当前这一页实际返回的条目数。 |
| <code>has_more</code> | <code>boolean</code> | 布尔开关：设置或读取「是否拥有 more」。 |
| <code>owner</code> | <code>GameHandle</code> | 临时引用编号（`GameHandle`）：设置或读取「所属方」。 |

### CcbMissionMutation

<!-- ccb-lua-class:CcbMissionMutation -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16874</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16874)

用于描述「任务突变」的平台接口或数据结构。

**字段 (9):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>before?</code> | <code>CcbMissionSnapshot</code> | 字段（可选）：设置或读取「之前」。 |
| <code>after?</code> | <code>CcbMissionSnapshot</code> | 字段（可选）：设置或读取「之后」。 |
| <code>cancelled?</code> | <code>CcbMissionSnapshot</code> | 字段（可选）：设置或读取「cancelled」。 |
| <code>abandoned?</code> | <code>CcbMissionSnapshot</code> | 字段（可选）：设置或读取「abandoned」。 |
| <code>removed?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「removed」。 |
| <code>cleared?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「cleared」。 |
| <code>changed?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「变更」。 |
| <code>step?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「步骤」。 |
| <code>forced?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「forced」。 |

### CcbMissionPage

<!-- ccb-lua-class:CcbMissionPage -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16855</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16855)

用于描述「任务分页」的平台接口或数据结构。

**字段 (8):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>items</code> | <code>CcbMissionSnapshot[]</code> | 当前页返回的结果数组。 |
| <code>total</code> | <code>integer</code> | 匹配条件的总条目数。 |
| <code>offset</code> | <code>integer</code> | 数值配置：设置或读取「偏移」。 |
| <code>limit</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>returned</code> | <code>integer</code> | 当前这一页实际返回的条目数。 |
| <code>has_more</code> | <code>boolean</code> | 布尔开关：设置或读取「是否拥有 more」。 |
| <code>owner</code> | <code>GameHandle</code> | 临时引用编号（`GameHandle`）：设置或读取「所属方」。 |
| <code>status</code> | <code>&#x27;all&#x27;&#124;&#x27;reserved&#x27;&#124;&#x27;active&#x27;&#124;&#x27;success&#x27;&#124;&#x27;failure&#x27;</code> | 选项取值：设置或读取「状态」。 |

### CcbMissionQueryOptions

<!-- ccb-lua-class:CcbMissionQueryOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:451</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L451)

用于描述「任务查询选项」的平台接口或数据结构。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「偏移」。 |
| <code>limit?</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>status?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「状态」。 |

### CcbMissionSnapshot

<!-- ccb-lua-class:CcbMissionSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16832</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16832)

用于描述「任务快照」的平台接口或数据结构。

**字段 (21):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>token</code> | <code>MissionToken</code> | 字段：设置或读取「令牌」。 |
| <code>uid</code> | <code>integer</code> | 数值配置：设置或读取「唯一编号」。 |
| <code>id</code> | <code>GameId</code> | 唯一标识 ID。 |
| <code>name</code> | <code>string</code> | 显示名称（或稳定名称）。 |
| <code>description</code> | <code>string</code> | 可读说明文字。 |
| <code>status</code> | <code>&#x27;reserved&#x27;&#124;&#x27;active&#x27;&#124;&#x27;success&#x27;&#124;&#x27;failure&#x27;</code> | 选项取值：设置或读取「状态」。 |
| <code>assigned</code> | <code>boolean</code> | 布尔开关：设置或读取「已分配」。 |
| <code>in_progress</code> | <code>boolean</code> | 布尔开关：设置或读取「内进度」。 |
| <code>failed</code> | <code>boolean</code> | 布尔开关：设置或读取「failed」。 |
| <code>selected</code> | <code>boolean</code> | 布尔开关：设置或读取「选中的」。 |
| <code>has_deadline</code> | <code>boolean</code> | 布尔开关：设置或读取「是否拥有截止时间」。 |
| <code>deadline?</code> | <code>TimePoint</code> | 时刻对象（可选）：设置或读取「截止时间」。 |
| <code>has_target</code> | <code>boolean</code> | 布尔开关：设置或读取「是否拥有目标」。 |
| <code>target?</code> | <code>TripointCoord</code> | 三维地图坐标（可选）：设置或读取「目标」。 |
| <code>follow_up?</code> | <code>GameId</code> | 强类型游戏 ID（可选）：设置或读取「follow up」。 |
| <code>value</code> | <code>integer</code> | 操作成功时返回的具体结果数据。 |
| <code>item?</code> | <code>GameId</code> | 强类型游戏 ID（可选）：设置或读取「物品」。 |
| <code>npc_id?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「NPC ID」。 |
| <code>assigned_player_id?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「已分配玩家 ID」。 |
| <code>likely_rewards</code> | <code>table</code> | 映射配置表：设置或读取「likely rewards」。 |
| <code>has_generic_rewards</code> | <code>boolean</code> | 布尔开关：设置或读取「是否拥有 generic rewards」。 |

### CcbMissionsApi

<!-- ccb-lua-class:CcbMissionsApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16885</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16885)

与「任务」相关的服务接口集合。

**函数与方法 (21):**

<!-- ccb-lua-function:CcbMissionsApi.abandon -->
#### `CcbMissionsApi.abandon(owner, token)` {#ccbmissionsapi-abandon}

执行「abandon」操作。

- **参数**
    - `owner`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「所属方」。
    - `token`（`MissionToken`，**必填**）：字段：「令牌」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbMissionsApi.active -->
#### `CcbMissionsApi.active(owner, options)` {#ccbmissionsapi-active}

执行「启用」操作。

- **参数**
    - `owner`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「所属方」。
    - `options`（`CcbMissionActiveOptions`，可选）：字段：「选项」。
- **返回值**
    - `CcbMissionActivePage`：字段。

<!-- ccb-lua-function:CcbMissionsApi.assign -->
#### `CcbMissionsApi.assign(owner, token)` {#ccbmissionsapi-assign}

执行「分配」操作。

- **参数**
    - `owner`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「所属方」。
    - `token`（`MissionToken`，**必填**）：字段：「令牌」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbMissionsApi.cancel -->
#### `CcbMissionsApi.cancel(token)` {#ccbmissionsapi-cancel}

执行「取消」操作。

- **参数**
    - `token`（`MissionToken`，**必填**）：字段：「令牌」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbMissionsApi.complete -->
#### `CcbMissionsApi.complete(owner, token, force)` {#ccbmissionsapi-complete}

执行「完成」操作。

- **参数**
    - `owner`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「所属方」。
    - `token`（`MissionToken`，**必填**）：字段：「令牌」。
    - `force`（`boolean`，可选）：布尔开关：「强制」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbMissionsApi.definition -->
#### `CcbMissionsApi.definition(id)` {#ccbmissionsapi-definition}

执行「定义」操作。

- **参数**
    - `id`（`GameId`，**必填**）：强类型游戏 ID：「ID」。
- **返回值**
    - `table`：映射配置表。

<!-- ccb-lua-function:CcbMissionsApi.definitions -->
#### `CcbMissionsApi.definitions(options)` {#ccbmissionsapi-definitions}

执行「定义」操作。

- **参数**
    - `options`（`CcbMissionQueryOptions`，可选）：字段：「选项」。
- **返回值**
    - `table`：映射配置表。

<!-- ccb-lua-function:CcbMissionsApi.fail -->
#### `CcbMissionsApi.fail(owner, token)` {#ccbmissionsapi-fail}

执行「失败」操作。

- **参数**
    - `owner`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「所属方」。
    - `token`（`MissionToken`，**必填**）：字段：「令牌」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbMissionsApi.finish -->
#### `CcbMissionsApi.finish(owner, token)` {#ccbmissionsapi-finish}

执行「完成」操作。

- **参数**
    - `owner`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「所属方」。
    - `token`（`MissionToken`，**必填**）：字段：「令牌」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbMissionsApi.get -->
#### `CcbMissionsApi.get(token)` {#ccbmissionsapi-get}

执行「读取」操作。

- **参数**
    - `token`（`MissionToken`，**必填**）：字段：「令牌」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbMissionsApi.has_active -->
#### `CcbMissionsApi.has_active(owner, id)` {#ccbmissionsapi-has_active}

判断是否拥有或存在「启用」。

- **参数**
    - `owner`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「所属方」。
    - `id`（`GameId`，**必填**）：强类型游戏 ID：「ID」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbMissionsApi.is_complete -->
#### `CcbMissionsApi.is_complete(owner, token, npc_id)` {#ccbmissionsapi-is_complete}

检查是否满足「完成」。

- **参数**
    - `owner`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「所属方」。
    - `token`（`MissionToken`，**必填**）：字段：「令牌」。
    - `npc_id`（`integer`，可选）：数值配置：「NPC ID」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbMissionsApi.list -->
#### `CcbMissionsApi.list(owner, options)` {#ccbmissionsapi-list}

列出当前条目。

- **参数**
    - `owner`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「所属方」。
    - `options`（`CcbMissionQueryOptions`，可选）：字段：「选项」。
- **返回值**
    - `CcbMissionPage`：字段。

<!-- ccb-lua-function:CcbMissionsApi.random_definition -->
#### `CcbMissionsApi.random_definition(origin, position)` {#ccbmissionsapi-random_definition}

执行「随机定义」操作。

- **参数**
    - `origin`（`GameEnum`，**必填**）：字段：「原点」。
    - `position`（`TripointCoord`，**必填**）：三维地图坐标：「坐标」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbMissionsApi.reserve -->
#### `CcbMissionsApi.reserve(id, npc_id)` {#ccbmissionsapi-reserve}

执行「reserve」操作。

- **参数**
    - `id`（`GameId`，**必填**）：强类型游戏 ID：「ID」。
    - `npc_id`（`integer`，可选）：数值配置：「NPC ID」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbMissionsApi.reserve_random -->
#### `CcbMissionsApi.reserve_random(origin, position, npc_id)` {#ccbmissionsapi-reserve_random}

执行「reserve 随机」操作。

- **参数**
    - `origin`（`GameEnum`，**必填**）：字段：「原点」。
    - `position`（`TripointCoord`，**必填**）：三维地图坐标：「坐标」。
    - `npc_id`（`integer`，可选）：数值配置：「NPC ID」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbMissionsApi.select -->
#### `CcbMissionsApi.select(owner, token)` {#ccbmissionsapi-select}

执行「select」操作。

- **参数**
    - `owner`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「所属方」。
    - `token`（`MissionToken`，**必填**）：字段：「令牌」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbMissionsApi.selected -->
#### `CcbMissionsApi.selected(owner)` {#ccbmissionsapi-selected}

执行「选中的」操作。

- **参数**
    - `owner`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「所属方」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbMissionsApi.set_deadline -->
#### `CcbMissionsApi.set_deadline(token, deadline)` {#ccbmissionsapi-set_deadline}

设置「截止时间」。

- **参数**
    - `token`（`MissionToken`，**必填**）：字段：「令牌」。
    - `deadline`（`TimePoint`，可选）：时刻对象：「截止时间」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbMissionsApi.set_target -->
#### `CcbMissionsApi.set_target(owner, token, position)` {#ccbmissionsapi-set_target}

设置「目标」。

- **参数**
    - `owner`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「所属方」。
    - `token`（`MissionToken`，**必填**）：字段：「令牌」。
    - `position`（`TripointCoord`，**必填**）：三维地图坐标：「坐标」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbMissionsApi.step_complete -->
#### `CcbMissionsApi.step_complete(owner, token, step)` {#ccbmissionsapi-step_complete}

执行「步骤完成」操作。

- **参数**
    - `owner`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「所属方」。
    - `token`（`MissionToken`，**必填**）：字段：「令牌」。
    - `step`（`integer`，**必填**）：数值配置：「步骤」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

### CcbModsApi

<!-- ccb-lua-class:CcbModsApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16318</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16318)

与「Mod」相关的服务接口集合。

**函数与方法 (2):**

<!-- ccb-lua-function:CcbModsApi.active -->
#### `CcbModsApi.active()` {#ccbmodsapi-active}

执行「启用」操作。

- **参数**
    - 无需传参
- **返回值**
    - `string[]`：列表数组。

<!-- ccb-lua-function:CcbModsApi.is_active -->
#### `CcbModsApi.is_active(id)` {#ccbmodsapi-is_active}

检查是否满足「启用」。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `boolean`：布尔开关。

### CcbMonsterDeathOptions

<!-- ccb-lua-class:CcbMonsterDeathOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:21040</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L21040)

用于描述「怪物死亡选项」的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>remove_corpse?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「移除 corpse」。 |
| <code>suppress_message?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「suppress 消息」。 |

### CcbMonsterDispositionOptions

<!-- ccb-lua-class:CcbMonsterDispositionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:21061</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L21061)

用于描述「怪物倾向选项」的平台接口或数据结构。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>anger?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「愤怒」。 |
| <code>morale?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「士气」。 |
| <code>friendly?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「友好」。 |

### CcbMonsterPopulationOptions

<!-- ccb-lua-class:CcbMonsterPopulationOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:20951</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20951)

用于描述「怪物 population 选项」的平台接口或数据结构。

**字段 (10):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>count?</code> | <code>integer&#124;fun():integer</code> | 选项取值（可选）：设置或读取「数量」。 |
| <code>hallucinations?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「hallucinations」。 |
| <code>min_radius?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「最小半径」。 |
| <code>max_radius?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「最大半径」。 |
| <code>outdoor_only?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「outdoor 仅」。 |
| <code>indoor_only?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「indoor 仅」。 |
| <code>open_air_allowed?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「打开 air 允许」。 |
| <code>friendly?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「友好」。 |
| <code>temporary_drop_items?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「temporary 丢弃物品」。 |
| <code>lifespan?</code> | <code>TimeDuration&#124;{minimum:TimeDuration,maximum:TimeDuration}</code> | 选项取值（可选）：设置或读取「lifespan」。 |

### CcbMonsterSpawnOptions

<!-- ccb-lua-class:CcbMonsterSpawnOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:20889</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20889)

用于描述「怪物生成选项」的平台接口或数据结构。

**字段 (14):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>min_radius?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「最小半径」。 |
| <code>max_radius?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「最大半径」。 |
| <code>outdoor_only?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「outdoor 仅」。 |
| <code>indoor_only?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「indoor 仅」。 |
| <code>open_air_allowed?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「打开 air 允许」。 |
| <code>upgrade?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「升级」。 |
| <code>friendly?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「友好」。 |
| <code>pet?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「宠物」。 |
| <code>pacified?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「pacified」。 |
| <code>hallucination?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「幻觉」。 |
| <code>temporary_drop_items?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「temporary 丢弃物品」。 |
| <code>name?</code> | <code>string</code> | 显示名称（或稳定名称）。 |
| <code>summoner?</code> | <code>GameHandle</code> | 临时引用编号（`GameHandle`）（可选）：设置或读取「summoner」。 |
| <code>lifespan?</code> | <code>TimeDuration&#124;{minimum:TimeDuration,maximum:TimeDuration}</code> | 选项取值（可选）：设置或读取「lifespan」。 |

### CcbMonstersApi

<!-- ccb-lua-class:CcbMonstersApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:20997</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20997)

专门操作怪物的服务：查附近怪物、统计数量、施法、调整敌友态度与击杀。

**函数与方法 (13):**

<!-- ccb-lua-function:CcbMonstersApi.cast_spell -->
#### `CcbMonstersApi.cast_spell(monster, spell, options)` {#ccbmonstersapi-cast_spell}

执行「施放法术」操作。

- **参数**
    - `monster`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「怪物」。
    - `spell`（`GameId`，**必填**）：强类型游戏 ID：「法术」。
    - `options`（`CcbCharacterCastSpellOptions`，可选）：字段：「选项」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbMonstersApi.count_groups_nearby -->
#### `CcbMonstersApi.count_groups_nearby(origin, groups, options)` {#ccbmonstersapi-count_groups_nearby}

统计「分组附近」数量。

- **参数**
    - `origin`（`TripointCoord`，**必填**）：三维地图坐标：「原点」。
    - `groups`（`GameId|GameId[]`，**必填**）：列表数组：「分组」。
    - `options`（`CcbNearbyMonsterCountOptions`，可选）：字段：「选项」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbMonstersApi.count_nearby -->
#### `CcbMonstersApi.count_nearby(origin, ids, options)` {#ccbmonstersapi-count_nearby}

统计「附近」数量。

- **参数**
    - `origin`（`TripointCoord`，**必填**）：三维地图坐标：「原点」。
    - `ids`（`GameId[]`，可选）：列表数组：「ID 列表」。
    - `options`（`CcbNearbyMonsterCountOptions`，可选）：字段：「选项」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbMonstersApi.count_species_nearby -->
#### `CcbMonstersApi.count_species_nearby(origin, species, options)` {#ccbmonstersapi-count_species_nearby}

统计「物种附近」数量。

- **参数**
    - `origin`（`TripointCoord`，**必填**）：三维地图坐标：「原点」。
    - `species`（`GameId|GameId[]`，**必填**）：列表数组：「物种」。
    - `options`（`CcbNearbyMonsterCountOptions`，可选）：字段：「选项」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbMonstersApi.die -->
#### `CcbMonstersApi.die(monster, options)` {#ccbmonstersapi-die}

执行「死亡」操作。

- **参数**
    - `monster`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「怪物」。
    - `options`（`CcbMonsterDeathOptions`，可选）：字段：「选项」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbMonstersApi.modify_disposition -->
#### `CcbMonstersApi.modify_disposition(monster, deltas)` {#ccbmonstersapi-modify_disposition}

调整「倾向」。

- **参数**
    - `monster`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「怪物」。
    - `deltas`（`CcbMonsterDispositionOptions`，**必填**）：字段：「变化量」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbMonstersApi.nearby -->
#### `CcbMonstersApi.nearby(origin, radius, ids)` {#ccbmonstersapi-nearby}

执行「附近」操作。

- **参数**
    - `origin`（`TripointCoord`，**必填**）：三维地图坐标：「原点」。
    - `radius`（`integer`，**必填**）：数值配置：「半径」。
    - `ids`（`GameId[]`，可选）：列表数组：「ID 列表」。
- **返回值**
    - `CcbNearbyMonstersResult`：字段。

<!-- ccb-lua-function:CcbMonstersApi.seeing_position -->
#### `CcbMonstersApi.seeing_position(position, radius)` {#ccbmonstersapi-seeing_position}

执行「视野内坐标」操作。

- **参数**
    - `position`（`TripointCoord`，**必填**）：三维地图坐标：「坐标」。
    - `radius`（`integer`，**必填**）：数值配置：「半径」。
- **返回值**
    - `GameHandle[]`：列表数组。

<!-- ccb-lua-function:CcbMonstersApi.set_disposition -->
#### `CcbMonstersApi.set_disposition(monster, values)` {#ccbmonstersapi-set_disposition}

设置「倾向」。

- **参数**
    - `monster`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「怪物」。
    - `values`（`CcbMonsterDispositionOptions`，**必填**）：字段：「数值」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbMonstersApi.set_friendly -->
#### `CcbMonstersApi.set_friendly(monster, friendly)` {#ccbmonstersapi-set_friendly}

设置「友好」。

- **参数**
    - `monster`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「怪物」。
    - `friendly`（`boolean`，**必填**）：布尔开关：「友好」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbMonstersApi.set_hp -->
#### `CcbMonstersApi.set_hp(monster, hp)` {#ccbmonstersapi-set_hp}

设置「生命值」。

- **参数**
    - `monster`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「怪物」。
    - `hp`（`integer`，**必填**）：数值配置：「生命值」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbMonstersApi.set_summon -->
#### `CcbMonstersApi.set_summon(monster, lifespan, summoner, temporary_drop_items)` {#ccbmonstersapi-set_summon}

设置「summon」。

- **参数**
    - `monster`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「怪物」。
    - `lifespan`（`TimeDuration`，**必填**）：时长对象：「lifespan」。
    - `summoner`（`GameHandle`，可选）：临时引用编号（`GameHandle`）：「summoner」。
    - `temporary_drop_items`（`boolean`，可选）：布尔开关：「temporary 丢弃物品」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbMonstersApi.type_has_flag -->
#### `CcbMonstersApi.type_has_flag(monster_type, flag)` {#ccbmonstersapi-type_has_flag}

执行「类型是否拥有标记」操作。

- **参数**
    - `monster_type`（`GameId`，**必填**）：强类型游戏 ID：「怪物类型」。
    - `flag`（`GameId`，**必填**）：强类型游戏 ID：「标记」。
- **返回值**
    - `boolean`：布尔开关。

### CcbMoraleAddOptions

<!-- ccb-lua-class:CcbMoraleAddOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18929</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18929)

用于描述「士气添加选项」的平台接口或数据结构。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>duration?</code> | <code>TimeDuration</code> | 时长对象（可选）：设置或读取「时长」。 |
| <code>decay_start?</code> | <code>TimeDuration</code> | 时长对象（可选）：设置或读取「decay 开始」。 |
| <code>capped?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「capped」。 |

### CcbMoraleApi

<!-- ccb-lua-class:CcbMoraleApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19028</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19028)

与「士气」相关的服务接口集合。

**函数与方法 (2):**

<!-- ccb-lua-function:CcbMoraleApi.add -->
#### `CcbMoraleApi.add(character, morale, bonus, max_bonus, options)` {#ccbmoraleapi-add}

执行「添加」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `morale`（`GameId`，**必填**）：强类型游戏 ID：「士气」。
    - `bonus`（`integer`，**必填**）：数值配置：「加成」。
    - `max_bonus`（`integer`，**必填**）：数值配置：「最大加成」。
    - `options`（`CcbMoraleAddOptions`，可选）：字段：「选项」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbMoraleApi.remove -->
#### `CcbMoraleApi.remove(character, morale)` {#ccbmoraleapi-remove}

执行「移除」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `morale`（`GameId`，**必填**）：强类型游戏 ID：「士气」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

### CcbMovementModesSnapshot

<!-- ccb-lua-class:CcbMovementModesSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:20474</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20474)

用于描述「移动模式快照」的平台接口或数据结构。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>items</code> | <code>table</code> | 当前页返回的结果数组。 |
| <code>count</code> | <code>integer</code> | 数值配置：设置或读取「数量」。 |
| <code>current_id</code> | <code>string</code> | 文本或 ID：设置或读取「当前 ID」。 |
| <code>desired_id</code> | <code>string</code> | 文本或 ID：设置或读取「desired ID」。 |

### CcbMutationAttackOptions

<!-- ccb-lua-class:CcbMutationAttackOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7459</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7459)

用于描述「突变攻击选项」的平台接口或数据结构。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>player_message?</code> | <code>string&#124;LocalizedText</code> | 可翻译文本（可选）：设置或读取「玩家消息」。 |
| <code>attack_text_u?</code> | <code>string&#124;LocalizedText</code> | 可翻译文本（可选）：设置或读取「攻击文本 u」。 |
| <code>npc_message?</code> | <code>string&#124;LocalizedText</code> | 可翻译文本（可选）：设置或读取「NPC 消息」。 |
| <code>attack_text_npc?</code> | <code>string&#124;LocalizedText</code> | 可翻译文本（可选）：设置或读取「攻击文本 NPC」。 |
| <code>[string]</code> | <code>any</code> | 允许附带的其他扩展键值。 |

### CcbMutationComfortOptions

<!-- ccb-lua-class:CcbMutationComfortOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7474</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7474)

用于描述「突变 comfort 选项」的平台接口或数据结构。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>try_message?</code> | <code>string&#124;LocalizedText</code> | 可翻译文本（可选）：设置或读取「try 消息」。 |
| <code>hint_message?</code> | <code>string&#124;LocalizedText</code> | 可翻译文本（可选）：设置或读取「hint 消息」。 |
| <code>sleep_message?</code> | <code>string&#124;LocalizedText</code> | 可翻译文本（可选）：设置或读取「睡眠消息」。 |
| <code>[string]</code> | <code>any</code> | 允许附带的其他扩展键值。 |

### CcbMutationDefinitionQuery

<!-- ccb-lua-class:CcbMutationDefinitionQuery -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19521</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19521)

用于描述「突变定义查询」的平台接口或数据结构。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「偏移」。 |
| <code>limit?</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>order?</code> | <code>&quot;id&quot;&#124;&quot;native&quot;</code> | 选项取值（可选）：设置或读取「顺序」。 |

### CcbMutationReflexCondition

<!-- ccb-lua-class:CcbMutationReflexCondition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7466</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7466)

用于描述「突变 reflex 条件」的平台接口或数据结构。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>handler?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「回调」。 |
| <code>message_on?</code> | <code>string&#124;LocalizedText</code> | 可翻译文本（可选）：设置或读取「消息在」。 |
| <code>msg_on?</code> | <code>string&#124;LocalizedText</code> | 可翻译文本（可选）：设置或读取「消息在」。 |
| <code>message_off?</code> | <code>string&#124;LocalizedText</code> | 可翻译文本（可选）：设置或读取「消息 off」。 |
| <code>msg_off?</code> | <code>string&#124;LocalizedText</code> | 可翻译文本（可选）：设置或读取「消息 off」。 |
| <code>[string]</code> | <code>any</code> | 允许附带的其他扩展键值。 |

### CcbMutationReflexOptions

<!-- ccb-lua-class:CcbMutationReflexOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7480</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7480)

用于描述「突变 reflex 选项」的平台接口或数据结构。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>conditions</code> | <code>CcbMutationReflexCondition[]</code> | 列表数组：设置或读取「条件」。 |

### CcbMutationStateQueryOptions

<!-- ccb-lua-class:CcbMutationStateQueryOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19493</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19493)

用于描述「突变状态查询选项」的平台接口或数据结构。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「偏移」。 |
| <code>limit?</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>query?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「查询」。 |

### CcbMutationTransformOptions

<!-- ccb-lua-class:CcbMutationTransformOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7453</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7453)

用于描述「突变变形选项」的平台接口或数据结构。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>target</code> | <code>string</code> | 文本或 ID：设置或读取「目标」。 |
| <code>message?</code> | <code>string&#124;LocalizedText</code> | 面向读者的说明文字。 |
| <code>msg_transform?</code> | <code>string&#124;LocalizedText</code> | 可翻译文本（可选）：设置或读取「消息变形」。 |
| <code>[string]</code> | <code>any</code> | 允许附带的其他扩展键值。 |

### CcbMutationTypeRemoval

<!-- ccb-lua-class:CcbMutationTypeRemoval -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18916</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18916)

用于描述「突变类型 removal」的平台接口或数据结构。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>type</code> | <code>string</code> | 文本或 ID：设置或读取「类型」。 |
| <code>removed</code> | <code>GameId[]</code> | 列表数组：设置或读取「removed」。 |
| <code>removed_count</code> | <code>integer</code> | 数值配置：设置或读取「removed 数量」。 |

### CcbMutationVariantOptions

<!-- ccb-lua-class:CcbMutationVariantOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7447</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7447)

用于描述「突变 variant 选项」的平台接口或数据结构。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name</code> | <code>string&#124;LocalizedText</code> | 显示名称（或稳定名称）。 |
| <code>description</code> | <code>string&#124;LocalizedText</code> | 可读说明文字。 |
| <code>[string]</code> | <code>any</code> | 允许附带的其他扩展键值。 |

### CcbMutationsApi

<!-- ccb-lua-class:CcbMutationsApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19498</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19498)

与「突变」相关的服务接口集合。

**函数与方法 (23):**

<!-- ccb-lua-function:CcbMutationsApi.category_count -->
#### `CcbMutationsApi.category_count(character, category, count_type, owned_only)` {#ccbmutationsapi-category_count}

执行「分类数量」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `category`（`GameId`，**必填**）：强类型游戏 ID：「分类」。
    - `count_type`（`"POSITIVE"|"NEGATIVE"|"ALL"`，可选）：选项取值：「数量类型」。
    - `owned_only`（`boolean`，可选）：布尔开关：「owned 仅」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbMutationsApi.definition -->
#### `CcbMutationsApi.definition(id)` {#ccbmutationsapi-definition}

执行「定义」操作。

- **参数**
    - `id`（`GameId`，**必填**）：强类型游戏 ID：「ID」。
- **返回值**
    - `table`：映射配置表。

<!-- ccb-lua-function:CcbMutationsApi.definitions -->
#### `CcbMutationsApi.definitions(options)` {#ccbmutationsapi-definitions}

执行「定义」操作。

- **参数**
    - `options`（`CcbMutationDefinitionQuery`，可选）：字段：「选项」。
- **返回值**
    - `table`：映射配置表。

<!-- ccb-lua-function:CcbMutationsApi.erase -->
#### `CcbMutationsApi.erase(character, mutation)` {#ccbmutationsapi-erase}

执行「清除」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `mutation`（`GameId`，**必填**）：强类型游戏 ID：「突变」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbMutationsApi.get -->
#### `CcbMutationsApi.get(character, id)` {#ccbmutationsapi-get}

执行「读取」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `id`（`GameId`，**必填**）：强类型游戏 ID：「ID」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbMutationsApi.grant -->
#### `CcbMutationsApi.grant(character, mutation, variant)` {#ccbmutationsapi-grant}

执行「授予」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `mutation`（`GameId`，**必填**）：强类型游戏 ID：「突变」。
    - `variant`（`string`，可选）：文本或 ID：「variant」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbMutationsApi.has -->
#### `CcbMutationsApi.has(character, mutation)` {#ccbmutationsapi-has}

执行「是否拥有」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `mutation`（`GameId`，**必填**）：强类型游戏 ID：「突变」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbMutationsApi.has_id_text -->
#### `CcbMutationsApi.has_id_text(character, id_text)` {#ccbmutationsapi-has_id_text}

判断是否拥有或存在「ID 文本」。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `id_text`（`string`，**必填**）：文本或 ID：「ID 文本」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbMutationsApi.invoke_activation -->
#### `CcbMutationsApi.invoke_activation(character, mutation, active)` {#ccbmutationsapi-invoke_activation}

执行「invoke 激活」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `mutation`（`GameId`，**必填**）：强类型游戏 ID：「突变」。
    - `active`（`boolean`，**必填**）：布尔开关：「启用」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbMutationsApi.is_purifiable -->
#### `CcbMutationsApi.is_purifiable(character, mutation)` {#ccbmutationsapi-is_purifiable}

检查是否满足「purifiable」。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `mutation`（`GameId`，**必填**）：强类型游戏 ID：「突变」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbMutationsApi.is_purifiable_id_text -->
#### `CcbMutationsApi.is_purifiable_id_text(character, id_text)` {#ccbmutationsapi-is_purifiable_id_text}

检查是否满足「purifiable ID 文本」。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `id_text`（`string`，**必填**）：文本或 ID：「ID 文本」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbMutationsApi.is_visible_to -->
#### `CcbMutationsApi.is_visible_to(observed, observer, mutation)` {#ccbmutationsapi-is_visible_to}

检查是否满足「可见到」。

- **参数**
    - `observed`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「observed」。
    - `observer`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「观察者」。
    - `mutation`（`GameId`，**必填**）：强类型游戏 ID：「突变」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbMutationsApi.list -->
#### `CcbMutationsApi.list(character, options)` {#ccbmutationsapi-list}

列出当前条目。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `options`（`CcbMutationStateQueryOptions`，可选）：字段：「选项」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbMutationsApi.mutate -->
#### `CcbMutationsApi.mutate(character, true_random_chance, use_vitamins)` {#ccbmutationsapi-mutate}

执行「mutate」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `true_random_chance`（`integer`，可选）：数值配置：「true 随机概率」。
    - `use_vitamins`（`boolean`，可选）：布尔开关：「使用维生素」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbMutationsApi.mutate_category -->
#### `CcbMutationsApi.mutate_category(character, category, use_vitamins, true_random)` {#ccbmutationsapi-mutate_category}

执行「mutate 分类」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `category`（`GameId`，可选）：强类型游戏 ID：「分类」。
    - `use_vitamins`（`boolean`，可选）：布尔开关：「使用维生素」。
    - `true_random`（`boolean`，可选）：布尔开关：「true 随机」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbMutationsApi.mutate_towards -->
#### `CcbMutationsApi.mutate_towards(character, mutation, category, use_vitamins)` {#ccbmutationsapi-mutate_towards}

执行「mutate towards」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `mutation`（`GameId`，**必填**）：强类型游戏 ID：「突变」。
    - `category`（`GameId`，可选）：强类型游戏 ID：「分类」。
    - `use_vitamins`（`boolean`，可选）：布尔开关：「使用维生素」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbMutationsApi.remove -->
#### `CcbMutationsApi.remove(character, mutation)` {#ccbmutationsapi-remove}

执行「移除」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `mutation`（`GameId`，**必填**）：强类型游戏 ID：「突变」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbMutationsApi.remove_category -->
#### `CcbMutationsApi.remove_category(character, category)` {#ccbmutationsapi-remove_category}

移除或清除「分类」。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `category`（`GameId`，**必填**）：强类型游戏 ID：「分类」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbMutationsApi.remove_type -->
#### `CcbMutationsApi.remove_type(character, mutation_type)` {#ccbmutationsapi-remove_type}

移除或清除「类型」。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `mutation_type`（`string`，**必填**）：文本或 ID：「突变类型」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbMutationsApi.replace -->
#### `CcbMutationsApi.replace(character, mutation, variant)` {#ccbmutationsapi-replace}

执行「替换」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `mutation`（`GameId`，**必填**）：强类型游戏 ID：「突变」。
    - `variant`（`string`，可选）：文本或 ID：「variant」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbMutationsApi.set_active -->
#### `CcbMutationsApi.set_active(character, mutation, active, retrigger)` {#ccbmutationsapi-set_active}

设置「启用」。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `mutation`（`GameId`，**必填**）：强类型游戏 ID：「突变」。
    - `active`（`boolean`，**必填**）：布尔开关：「启用」。
    - `retrigger`（`boolean`，可选）：布尔开关：「retrigger」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbMutationsApi.set_purifiable -->
#### `CcbMutationsApi.set_purifiable(character, mutation, purifiable)` {#ccbmutationsapi-set_purifiable}

设置「purifiable」。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `mutation`（`GameId`，**必填**）：强类型游戏 ID：「突变」。
    - `purifiable`（`boolean`，**必填**）：布尔开关：「purifiable」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbMutationsApi.set_variant -->
#### `CcbMutationsApi.set_variant(character, id, variant)` {#ccbmutationsapi-set_variant}

设置「variant」。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `id`（`GameId`，**必填**）：强类型游戏 ID：「ID」。
    - `variant`（`string`，**必填**）：文本或 ID：「variant」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

### CcbNearEarthOrbitElements

<!-- ccb-lua-class:CcbNearEarthOrbitElements -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:22193</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L22193)

用于描述「near earth orbit elements」的平台接口或数据结构。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>perigee_altitude_km</code> | <code>number</code> | 数值配置：设置或读取「perigee 高度 km」。 |
| <code>apogee_altitude_km</code> | <code>number</code> | 数值配置：设置或读取「apogee 高度 km」。 |
| <code>inclination_deg</code> | <code>number</code> | 数值配置：设置或读取「inclination deg」。 |
| <code>ascending_node_deg</code> | <code>number</code> | 数值配置：设置或读取「ascending node deg」。 |
| <code>argument_of_perigee_deg</code> | <code>number</code> | 数值配置：设置或读取「参数的 perigee deg」。 |
| <code>mean_anomaly_deg</code> | <code>number</code> | 数值配置：设置或读取「mean anomaly deg」。 |

### CcbNearEarthOrbitState

<!-- ccb-lua-class:CcbNearEarthOrbitState -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:22206</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L22206)

用于描述「near earth orbit 状态」的平台接口或数据结构。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>position_km</code> | <code>CcbEnvironmentModelVector</code> | 字段：设置或读取「坐标 km」。 |
| <code>velocity_km_s</code> | <code>CcbEnvironmentModelVector</code> | 字段：设置或读取「velocity km s」。 |
| <code>altitude_km</code> | <code>number</code> | 数值配置：设置或读取「高度 km」。 |
| <code>period_s</code> | <code>number</code> | 数值配置：设置或读取「period s」。 |

### CcbNearbyMonsterCountOptions

<!-- ccb-lua-class:CcbNearbyMonsterCountOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:21029</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L21029)

用于描述「附近怪物数量选项」的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>radius?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「半径」。 |
| <code>attitude?</code> | <code>&#x27;hostile&#x27;&#124;&#x27;friendly&#x27;&#124;&#x27;both&#x27;</code> | 选项取值（可选）：设置或读取「态度」。 |

### CcbNearbyMonstersResult

<!-- ccb-lua-class:CcbNearbyMonstersResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:21000</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L21000) · **继承:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

用于描述「附近怪物结果」的平台接口或数据结构。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>value?</code> | <code>GameHandle[]</code> | 操作成功时返回的具体结果数据。 |

### CcbNeedsApi

<!-- ccb-lua-class:CcbNeedsApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17034</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17034)

与「生理需求」相关的服务接口集合。

**函数与方法 (32):**

<!-- ccb-lua-function:CcbNeedsApi.add_morale -->
#### `CcbNeedsApi.add_morale(character, type, bonus, options)` {#ccbneedsapi-add_morale}

添加「士气」。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `type`（`GameId`，**必填**）：强类型游戏 ID：「类型」。
    - `bonus`（`integer`，**必填**）：数值配置：「加成」。
    - `options`（`CcbNeedsMoraleOptions`，可选）：字段：「选项」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNeedsApi.clear_morale -->
#### `CcbNeedsApi.clear_morale(character)` {#ccbneedsapi-clear_morale}

移除或清除「士气」。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNeedsApi.daily_calories -->
#### `CcbNeedsApi.daily_calories(character, day, kind)` {#ccbneedsapi-daily_calories}

执行「daily 热量」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `day`（`integer`，可选）：数值配置：「白天」。
    - `kind`（`string`，可选）：文本或 ID：「类型」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNeedsApi.fall_asleep -->
#### `CcbNeedsApi.fall_asleep(character, duration)` {#ccbneedsapi-fall_asleep}

执行「fall asleep」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `duration`（`TimeDuration`，**必填**）：时长对象：「时长」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNeedsApi.fill_stomach -->
#### `CcbNeedsApi.fill_stomach(character, capacity_fraction, calories_per_ml)` {#ccbneedsapi-fill_stomach}

执行「fill stomach」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `capacity_fraction`（`number`，**必填**）：数值配置：「容量 fraction」。
    - `calories_per_ml`（`number`，**必填**）：数值配置：「热量 per 毫升」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNeedsApi.get -->
#### `CcbNeedsApi.get(character)` {#ccbneedsapi-get}

执行「读取」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNeedsApi.get_base_pain -->
#### `CcbNeedsApi.get_base_pain(creature)` {#ccbneedsapi-get_base_pain}

读取「基础疼痛」。

- **参数**
    - `creature`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「生物」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNeedsApi.get_gut_calories -->
#### `CcbNeedsApi.get_gut_calories(character)` {#ccbneedsapi-get_gut_calories}

读取「gut 热量」。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNeedsApi.get_gut_vitamin -->
#### `CcbNeedsApi.get_gut_vitamin(character, id)` {#ccbneedsapi-get_gut_vitamin}

读取「gut 维生素」。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `id`（`GameId`，**必填**）：强类型游戏 ID：「ID」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNeedsApi.get_vitamin -->
#### `CcbNeedsApi.get_vitamin(character, id)` {#ccbneedsapi-get_vitamin}

读取「维生素」。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `id`（`GameId`，**必填**）：强类型游戏 ID：「ID」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNeedsApi.modify -->
#### `CcbNeedsApi.modify(character, deltas)` {#ccbneedsapi-modify}

执行「修改」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `deltas`（`CcbNeedsSetOptions`，**必填**）：字段：「变化量」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNeedsApi.modify_base_pain -->
#### `CcbNeedsApi.modify_base_pain(creature, delta)` {#ccbneedsapi-modify_base_pain}

调整「基础疼痛」。

- **参数**
    - `creature`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「生物」。
    - `delta`（`integer`，**必填**）：数值配置：「变化量」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNeedsApi.modify_calories -->
#### `CcbNeedsApi.modify_calories(character, delta, ignore_weariness)` {#ccbneedsapi-modify_calories}

调整「热量」。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `delta`（`integer`，**必填**）：数值配置：「变化量」。
    - `ignore_weariness`（`boolean`，可选）：布尔开关：「ignore weariness」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNeedsApi.modify_gut_calories -->
#### `CcbNeedsApi.modify_gut_calories(character, delta)` {#ccbneedsapi-modify_gut_calories}

调整「gut 热量」。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `delta`（`integer`，**必填**）：数值配置：「变化量」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNeedsApi.modify_gut_vitamin -->
#### `CcbNeedsApi.modify_gut_vitamin(character, id, delta)` {#ccbneedsapi-modify_gut_vitamin}

调整「gut 维生素」。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `id`（`GameId`，**必填**）：强类型游戏 ID：「ID」。
    - `delta`（`integer`，**必填**）：数值配置：「变化量」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNeedsApi.modify_health -->
#### `CcbNeedsApi.modify_health(character, deltas)` {#ccbneedsapi-modify_health}

调整「健康」。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `deltas`（`CcbHealthDeltas`，**必填**）：字段：「变化量」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNeedsApi.modify_pain -->
#### `CcbNeedsApi.modify_pain(character, delta)` {#ccbneedsapi-modify_pain}

调整「疼痛」。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `delta`（`integer`，**必填**）：数值配置：「变化量」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNeedsApi.modify_raw_pain -->
#### `CcbNeedsApi.modify_raw_pain(character, delta)` {#ccbneedsapi-modify_raw_pain}

调整「raw 疼痛」。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `delta`（`integer`，**必填**）：数值配置：「变化量」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNeedsApi.modify_sleep -->
#### `CcbNeedsApi.modify_sleep(character, adjustments)` {#ccbneedsapi-modify_sleep}

调整「睡眠」。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `adjustments`（`CcbNeedsSleepAdjustments`，**必填**）：字段：「调整」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNeedsApi.modify_vitamin -->
#### `CcbNeedsApi.modify_vitamin(character, id, delta)` {#ccbneedsapi-modify_vitamin}

调整「维生素」。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `id`（`GameId`，**必填**）：强类型游戏 ID：「ID」。
    - `delta`（`integer`，**必填**）：数值配置：「变化量」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNeedsApi.morale -->
#### `CcbNeedsApi.morale(character, type)` {#ccbneedsapi-morale}

执行「士气」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `type`（`GameId`，可选）：强类型游戏 ID：「类型」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNeedsApi.relieve_pain -->
#### `CcbNeedsApi.relieve_pain(character, amount, thermal_relief, duration)` {#ccbneedsapi-relieve_pain}

执行「relieve 疼痛」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `amount`（`integer`，**必填**）：数值配置：「数量」。
    - `thermal_relief`（`GameId`，**必填**）：强类型游戏 ID：「热损伤 relief」。
    - `duration`（`TimeDuration`，**必填**）：时长对象：「时长」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNeedsApi.remove_morale -->
#### `CcbNeedsApi.remove_morale(character, type)` {#ccbneedsapi-remove_morale}

移除或清除「士气」。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `type`（`GameId`，**必填**）：强类型游戏 ID：「类型」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNeedsApi.reset_sleep -->
#### `CcbNeedsApi.reset_sleep(character, scope)` {#ccbneedsapi-reset_sleep}

重置「睡眠」。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `scope`（`string`，**必填**）：文本或 ID：「作用域」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNeedsApi.set -->
#### `CcbNeedsApi.set(character, values)` {#ccbneedsapi-set}

执行「设置」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `values`（`CcbNeedsSetOptions`，**必填**）：字段：「数值」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNeedsApi.set_base_pain -->
#### `CcbNeedsApi.set_base_pain(creature, amount)` {#ccbneedsapi-set_base_pain}

设置「基础疼痛」。

- **参数**
    - `creature`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「生物」。
    - `amount`（`integer`，**必填**）：数值配置：「数量」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNeedsApi.set_calories -->
#### `CcbNeedsApi.set_calories(character, kcal)` {#ccbneedsapi-set_calories}

设置「热量」。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `kcal`（`integer`，**必填**）：数值配置：「kcal」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNeedsApi.set_gut_calories -->
#### `CcbNeedsApi.set_gut_calories(character, kcal)` {#ccbneedsapi-set_gut_calories}

设置「gut 热量」。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `kcal`（`integer`，**必填**）：数值配置：「kcal」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNeedsApi.set_gut_vitamin -->
#### `CcbNeedsApi.set_gut_vitamin(character, id, amount)` {#ccbneedsapi-set_gut_vitamin}

设置「gut 维生素」。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `id`（`GameId`，**必填**）：强类型游戏 ID：「ID」。
    - `amount`（`integer`，**必填**）：数值配置：「数量」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNeedsApi.set_health -->
#### `CcbNeedsApi.set_health(character, adjustments)` {#ccbneedsapi-set_health}

设置「健康」。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `adjustments`（`CcbNeedsHealthAdjustments`，**必填**）：字段：「调整」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNeedsApi.set_vitamin -->
#### `CcbNeedsApi.set_vitamin(character, id, amount)` {#ccbneedsapi-set_vitamin}

设置「维生素」。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `id`（`GameId`，**必填**）：强类型游戏 ID：「ID」。
    - `amount`（`integer`，**必填**）：数值配置：「数量」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNeedsApi.vomit -->
#### `CcbNeedsApi.vomit(character)` {#ccbneedsapi-vomit}

执行「vomit」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

### CcbNeedsHealthAdjustments

<!-- ccb-lua-class:CcbNeedsHealthAdjustments -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17028</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17028)

用于描述「生理需求健康调整」的平台接口或数据结构。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>lifestyle?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「lifestyle」。 |
| <code>daily_health?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「daily 健康」。 |
| <code>daily_health_cap?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「daily 健康 cap」。 |
| <code>health_tally?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「健康 tally」。 |

### CcbNeedsMoraleOptions

<!-- ccb-lua-class:CcbNeedsMoraleOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17018</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17018)

用于描述「生理需求士气选项」的平台接口或数据结构。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>maximum_bonus?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「最大加成」。 |
| <code>duration?</code> | <code>TimeDuration</code> | 时长对象（可选）：设置或读取「时长」。 |
| <code>decay_start?</code> | <code>TimeDuration</code> | 时长对象（可选）：设置或读取「decay 开始」。 |
| <code>capped?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「capped」。 |

### CcbNeedsSetOptions

<!-- ccb-lua-class:CcbNeedsSetOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17124</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17124)

用于描述「生理需求设置选项」的平台接口或数据结构。

**字段 (10):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>hunger?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「饥饿」。 |
| <code>thirst?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「口渴」。 |
| <code>sleepiness?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「sleepiness」。 |
| <code>sleep_deprivation?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「睡眠 deprivation」。 |
| <code>stamina?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「耐力」。 |
| <code>focus?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「专注」。 |
| <code>radiation?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「辐射」。 |
| <code>painkiller?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「painkiller」。 |
| <code>oxygen?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「oxygen」。 |
| <code>stimulant?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「stimulant」。 |

### CcbNeedsSleepAdjustments

<!-- ccb-lua-class:CcbNeedsSleepAdjustments -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17024</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17024)

用于描述「生理需求睡眠调整」的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>daily?</code> | <code>TimeDuration</code> | 时长对象（可选）：设置或读取「daily」。 |
| <code>continuous?</code> | <code>TimeDuration</code> | 时长对象（可选）：设置或读取「continuous」。 |

### CcbNpcAiRulesSnapshot

<!-- ccb-lua-class:CcbNpcAiRulesSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17890</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17890)

用于描述「NPC AI 规则快照」的平台接口或数据结构。

**字段 (8):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>aim</code> | <code>string</code> | 文本或 ID：设置或读取「aim」。 |
| <code>engagement</code> | <code>string</code> | 文本或 ID：设置或读取「engagement」。 |
| <code>cbm_recharge</code> | <code>string</code> | 文本或 ID：设置或读取「cbm recharge」。 |
| <code>cbm_reserve</code> | <code>string</code> | 文本或 ID：设置或读取「cbm reserve」。 |
| <code>allies</code> | <code>string[]</code> | 列表数组：设置或读取「allies」。 |
| <code>base_allies</code> | <code>string[]</code> | 列表数组：设置或读取「基础 allies」。 |
| <code>overrides</code> | <code>table&lt;string, boolean&gt;</code> | 映射配置表：设置或读取「覆盖」。 |
| <code>pickup_whitelist</code> | <code>boolean</code> | 布尔开关：设置或读取「拾取白名单」。 |

### CcbNpcClassPage

<!-- ccb-lua-class:CcbNpcClassPage -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18204</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18204)

用于描述「NPC 类别分页」的平台接口或数据结构。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>items</code> | <code>CcbNpcClassSnapshot[]</code> | 当前页返回的结果数组。 |
| <code>offset</code> | <code>integer</code> | 数值配置：设置或读取「偏移」。 |
| <code>limit</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>total</code> | <code>integer</code> | 匹配条件的总条目数。 |
| <code>returned</code> | <code>integer</code> | 当前这一页实际返回的条目数。 |
| <code>has_more</code> | <code>boolean</code> | 布尔开关：设置或读取「是否拥有 more」。 |

### CcbNpcClassSnapshot

<!-- ccb-lua-class:CcbNpcClassSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18199</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18199)

用于描述「NPC 类别快照」的平台接口或数据结构。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>GameId</code> | 唯一标识 ID。 |
| <code>name</code> | <code>string</code> | 显示名称（或稳定名称）。 |
| <code>job_description</code> | <code>string</code> | 文本或 ID：设置或读取「job 说明」。 |

### CcbNpcControlMenuResult

<!-- ccb-lua-class:CcbNpcControlMenuResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18212</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18212)

用于描述「NPC 控制菜单结果」的平台接口或数据结构。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>changed</code> | <code>boolean</code> | 布尔开关：设置或读取「变更」。 |
| <code>speaker_id_before</code> | <code>integer</code> | 数值配置：设置或读取「说话方 ID 之前」。 |
| <code>speaker_id_after</code> | <code>integer</code> | 数值配置：设置或读取「说话方 ID 之后」。 |
| <code>handles_invalidated</code> | <code>boolean</code> | 布尔开关：设置或读取「句柄 invalidated」。 |

### CcbNpcGroomingApi

<!-- ccb-lua-class:CcbNpcGroomingApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18124</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18124)

与「NPC grooming」相关的服务接口集合。

**函数与方法 (2):**

<!-- ccb-lua-function:CcbNpcGroomingApi.open_style -->
#### `CcbNpcGroomingApi.open_style(provider, client, area)` {#ccbnpcgroomingapi-open_style}

执行「打开 style」操作。

- **参数**
    - `provider`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「提供方」。
    - `client`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「client」。
    - `area`（`'hair'|'beard'`，**必填**）：选项取值：「区域」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcGroomingApi.provide -->
#### `CcbNpcGroomingApi.provide(provider, client, service)` {#ccbnpcgroomingapi-provide}

执行「provide」操作。

- **参数**
    - `provider`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「提供方」。
    - `client`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「client」。
    - `service`（`'haircut'|'shave'`，**必填**）：选项取值：「service」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

### CcbNpcMedicalApi

<!-- ccb-lua-class:CcbNpcMedicalApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18106</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18106)

与「NPC medical」相关的服务接口集合。

**函数与方法 (3):**

<!-- ccb-lua-function:CcbNpcMedicalApi.open_bionic_service -->
#### `CcbNpcMedicalApi.open_bionic_service(provider, operation, patient)` {#ccbnpcmedicalapi-open_bionic_service}

执行「打开仿生插件 service」操作。

- **参数**
    - `provider`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「提供方」。
    - `operation`（`'install'|'remove'`，**必填**）：选项取值：「operation」。
    - `patient`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「patient」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcMedicalApi.provide_aid -->
#### `CcbNpcMedicalApi.provide_aid(provider, patient, level, include_allies)` {#ccbnpcmedicalapi-provide_aid}

执行「provide aid」操作。

- **参数**
    - `provider`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「提供方」。
    - `patient`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「patient」。
    - `level`（`'basic'|'advanced'`，可选）：选项取值：「等级」。
    - `include_allies`（`boolean`，可选）：布尔开关：「include allies」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcMedicalApi.repair_bionic_limbs -->
#### `CcbNpcMedicalApi.repair_bionic_limbs(provider, patient)` {#ccbnpcmedicalapi-repair_bionic_limbs}

执行「repair 仿生插件 limbs」操作。

- **参数**
    - `provider`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「提供方」。
    - `patient`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「patient」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

### CcbNpcMissionActionResult

<!-- ccb-lua-class:CcbNpcMissionActionResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18033</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18033)

用于描述「NPC 任务动作结果」的平台接口或数据结构。

**字段 (8):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>action</code> | <code>&#x27;assign&#x27;&#124;&#x27;success&#x27;&#124;&#x27;failure&#x27;&#124;&#x27;clear&#x27;&#124;&#x27;reward&#x27;</code> | 选项取值：设置或读取「动作」。 |
| <code>owner</code> | <code>GameHandle</code> | 临时引用编号（`GameHandle`）：设置或读取「所属方」。 |
| <code>forced</code> | <code>boolean</code> | 布尔开关：设置或读取「forced」。 |
| <code>owed_delta</code> | <code>integer</code> | 数值配置：设置或读取「owed 变化量」。 |
| <code>before</code> | <code>CcbNpcMissionsState</code> | 字段：设置或读取「之前」。 |
| <code>after</code> | <code>CcbNpcMissionsState</code> | 字段：设置或读取「之后」。 |
| <code>provider_before</code> | <code>CcbNpcProviderState</code> | 字段：设置或读取「提供方之前」。 |
| <code>provider_after</code> | <code>CcbNpcProviderState</code> | 字段：设置或读取「提供方之后」。 |

### CcbNpcMissionAssignmentResult

<!-- ccb-lua-class:CcbNpcMissionAssignmentResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18027</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18027)

用于描述「NPC 任务 assignment 结果」的平台接口或数据结构。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>mission</code> | <code>CcbNpcMissionSnapshot</code> | 字段：设置或读取「任务」。 |
| <code>owner</code> | <code>GameHandle</code> | 临时引用编号（`GameHandle`）：设置或读取「所属方」。 |
| <code>before</code> | <code>CcbNpcMissionsState</code> | 字段：设置或读取「之前」。 |
| <code>after</code> | <code>CcbNpcMissionsState</code> | 字段：设置或读取「之后」。 |

### CcbNpcMissionOfferResult

<!-- ccb-lua-class:CcbNpcMissionOfferResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18022</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18022)

用于描述「NPC 任务提供结果」的平台接口或数据结构。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>mission</code> | <code>CcbNpcMissionSnapshot</code> | 字段：设置或读取「任务」。 |
| <code>before</code> | <code>CcbNpcMissionsState</code> | 字段：设置或读取「之前」。 |
| <code>after</code> | <code>CcbNpcMissionsState</code> | 字段：设置或读取「之后」。 |

### CcbNpcMissionPage

<!-- ccb-lua-class:CcbNpcMissionPage -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17976</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17976)

用于描述「NPC 任务分页」的平台接口或数据结构。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>items</code> | <code>CcbNpcMissionSnapshot[]</code> | 当前页返回的结果数组。 |
| <code>total</code> | <code>integer</code> | 匹配条件的总条目数。 |
| <code>returned</code> | <code>integer</code> | 当前这一页实际返回的条目数。 |
| <code>truncated</code> | <code>boolean</code> | 结果是否因超过上限而被截断。 |

### CcbNpcMissionSnapshot

<!-- ccb-lua-class:CcbNpcMissionSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17963</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17963)

用于描述「NPC 任务快照」的平台接口或数据结构。

**字段 (11):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>token</code> | <code>MissionToken</code> | 字段：设置或读取「令牌」。 |
| <code>uid</code> | <code>integer</code> | 数值配置：设置或读取「唯一编号」。 |
| <code>id</code> | <code>GameId</code> | 唯一标识 ID。 |
| <code>name</code> | <code>string</code> | 显示名称（或稳定名称）。 |
| <code>status</code> | <code>CcbNpcMissionStatus</code> | 字段：设置或读取「状态」。 |
| <code>assigned</code> | <code>boolean</code> | 布尔开关：设置或读取「已分配」。 |
| <code>in_progress</code> | <code>boolean</code> | 布尔开关：设置或读取「内进度」。 |
| <code>failed</code> | <code>boolean</code> | 布尔开关：设置或读取「failed」。 |
| <code>has_generic_rewards</code> | <code>boolean</code> | 布尔开关：设置或读取「是否拥有 generic rewards」。 |
| <code>generic_reward_claimed</code> | <code>boolean</code> | 布尔开关：设置或读取「generic reward claimed」。 |
| <code>follow_up?</code> | <code>GameId</code> | 强类型游戏 ID（可选）：设置或读取「follow up」。 |

### CcbNpcMissionsApi

<!-- ccb-lua-class:CcbNpcMissionsApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18043</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18043)

与「NPC 任务」相关的服务接口集合。

**函数与方法 (15):**

<!-- ccb-lua-function:CcbNpcMissionsApi.add_assigned -->
#### `CcbNpcMissionsApi.add_assigned(provider, owner, mission)` {#ccbnpcmissionsapi-add_assigned}

添加「已分配」。

- **参数**
    - `provider`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「提供方」。
    - `owner`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「所属方」。
    - `mission`（`GameId`，**必填**）：强类型游戏 ID：「任务」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcMissionsApi.assign_selected -->
#### `CcbNpcMissionsApi.assign_selected(provider, owner)` {#ccbnpcmissionsapi-assign_selected}

执行「分配选中的」操作。

- **参数**
    - `provider`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「提供方」。
    - `owner`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「所属方」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcMissionsApi.assigned_for_owner -->
#### `CcbNpcMissionsApi.assigned_for_owner(provider, owner)` {#ccbnpcmissionsapi-assigned_for_owner}

执行「已分配对应所属方」操作。

- **参数**
    - `provider`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「提供方」。
    - `owner`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「所属方」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcMissionsApi.available_count -->
#### `CcbNpcMissionsApi.available_count(provider)` {#ccbnpcmissionsapi-available_count}

执行「可用数量」操作。

- **参数**
    - `provider`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「提供方」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcMissionsApi.claim_selected_reward -->
#### `CcbNpcMissionsApi.claim_selected_reward(provider, owner)` {#ccbnpcmissionsapi-claim_selected_reward}

执行「claim 选中的 reward」操作。

- **参数**
    - `provider`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「提供方」。
    - `owner`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「所属方」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcMissionsApi.clear_selected -->
#### `CcbNpcMissionsApi.clear_selected(provider, owner)` {#ccbnpcmissionsapi-clear_selected}

移除或清除「选中的」。

- **参数**
    - `provider`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「提供方」。
    - `owner`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「所属方」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcMissionsApi.fail_selected -->
#### `CcbNpcMissionsApi.fail_selected(provider, owner)` {#ccbnpcmissionsapi-fail_selected}

执行「失败选中的」操作。

- **参数**
    - `provider`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「提供方」。
    - `owner`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「所属方」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcMissionsApi.offer -->
#### `CcbNpcMissionsApi.offer(provider, mission)` {#ccbnpcmissionsapi-offer}

执行「提供」操作。

- **参数**
    - `provider`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「提供方」。
    - `mission`（`GameId`，**必填**）：强类型游戏 ID：「任务」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcMissionsApi.open_selected_reward_trade -->
#### `CcbNpcMissionsApi.open_selected_reward_trade(provider, owner)` {#ccbnpcmissionsapi-open_selected_reward_trade}

执行「打开选中的 reward 交易」操作。

- **参数**
    - `provider`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「提供方」。
    - `owner`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「所属方」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcMissionsApi.select -->
#### `CcbNpcMissionsApi.select(provider, token)` {#ccbnpcmissionsapi-select}

执行「select」操作。

- **参数**
    - `provider`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「提供方」。
    - `token`（`MissionToken`，**必填**）：字段：「令牌」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcMissionsApi.selected_condition -->
#### `CcbNpcMissionsApi.selected_condition(provider, owner, predicate)` {#ccbnpcmissionsapi-selected_condition}

执行「选中的条件」操作。

- **参数**
    - `provider`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「提供方」。
    - `owner`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「所属方」。
    - `predicate`（`CcbNpcSelectedMissionPredicate`，**必填**）：字段：「条件」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcMissionsApi.selected_has_generic_rewards -->
#### `CcbNpcMissionsApi.selected_has_generic_rewards(provider)` {#ccbnpcmissionsapi-selected_has_generic_rewards}

执行「选中的是否拥有 generic rewards」操作。

- **参数**
    - `provider`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「提供方」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcMissionsApi.selected_has_goal -->
#### `CcbNpcMissionsApi.selected_has_goal(provider, goal)` {#ccbnpcmissionsapi-selected_has_goal}

执行「选中的是否拥有 goal」操作。

- **参数**
    - `provider`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「提供方」。
    - `goal`（`CcbNpcMissionGoal`，**必填**）：字段：「goal」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcMissionsApi.state -->
#### `CcbNpcMissionsApi.state(provider)` {#ccbnpcmissionsapi-state}

执行「状态」操作。

- **参数**
    - `provider`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「提供方」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcMissionsApi.succeed_selected -->
#### `CcbNpcMissionsApi.succeed_selected(provider, owner, force)` {#ccbnpcmissionsapi-succeed_selected}

执行「成功选中的」操作。

- **参数**
    - `provider`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「提供方」。
    - `owner`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「所属方」。
    - `force`（`boolean`，可选）：布尔开关：「强制」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

### CcbNpcMissionsState

<!-- ccb-lua-class:CcbNpcMissionsState -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17982</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17982)

用于描述「NPC 任务状态」的平台接口或数据结构。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>provider_id</code> | <code>integer</code> | 数值配置：设置或读取「提供方 ID」。 |
| <code>available</code> | <code>CcbNpcMissionPage</code> | 字段：设置或读取「可用」。 |
| <code>assigned</code> | <code>CcbNpcMissionPage</code> | 字段：设置或读取「已分配」。 |
| <code>selected?</code> | <code>CcbNpcMissionSnapshot</code> | 字段（可选）：设置或读取「选中的」。 |
| <code>selected_stale?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「选中的 stale」。 |
| <code>selected_invalid?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「选中的 invalid」。 |

### CcbNpcMissionsStateResult

<!-- ccb-lua-class:CcbNpcMissionsStateResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18018</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18018)

用于描述「NPC 任务状态结果」的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>before</code> | <code>CcbNpcMissionsState</code> | 字段：设置或读取「之前」。 |
| <code>after</code> | <code>CcbNpcMissionsState</code> | 字段：设置或读取「之后」。 |

### CcbNpcOpinion

<!-- ccb-lua-class:CcbNpcOpinion -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17882</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17882)

用于描述「NPC 好感」的平台接口或数据结构。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>trust</code> | <code>integer</code> | 数值配置：设置或读取「信任度」。 |
| <code>fear</code> | <code>integer</code> | 数值配置：设置或读取「恐惧」。 |
| <code>value</code> | <code>integer</code> | 操作成功时返回的具体结果数据。 |
| <code>anger</code> | <code>integer</code> | 数值配置：设置或读取「愤怒」。 |
| <code>owed</code> | <code>integer</code> | 数值配置：设置或读取「owed」。 |
| <code>sold</code> | <code>integer</code> | 数值配置：设置或读取「sold」。 |

### CcbNpcOrdersApi

<!-- ccb-lua-class:CcbNpcOrdersApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18183</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18183)

与「NPC orders」相关的服务接口集合。

**函数与方法 (4):**

<!-- ccb-lua-function:CcbNpcOrdersApi.choose_combat_style -->
#### `CcbNpcOrdersApi.choose_combat_style(handle)` {#ccbnpcordersapi-choose_combat_style}

执行「选择战斗 style」操作。

- **参数**
    - `handle`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「临时句柄」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcOrdersApi.open_character_sheet -->
#### `CcbNpcOrdersApi.open_character_sheet(handle)` {#ccbnpcordersapi-open_character_sheet}

执行「打开角色 sheet」操作。

- **参数**
    - `handle`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「临时句柄」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcOrdersApi.open_pickup_rules -->
#### `CcbNpcOrdersApi.open_pickup_rules(handle)` {#ccbnpcordersapi-open_pickup_rules}

执行「打开拾取规则」操作。

- **参数**
    - `handle`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「临时句柄」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcOrdersApi.run -->
#### `CcbNpcOrdersApi.run(handle, order)` {#ccbnpcordersapi-run}

执行「运行」操作。

- **参数**
    - `handle`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「临时句柄」。
    - `order`（`'dismount'|'drop_carried_items'|'drop_weapon'|'wake'|'clear_temporary_rules'|'lead_to_safety'`，**必填**）：选项取值：「顺序」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

### CcbNpcProviderState

<!-- ccb-lua-class:CcbNpcProviderState -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17990</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17990)

用于描述「NPC 提供方状态」的平台接口或数据结构。

**字段 (17):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>integer</code> | 唯一标识 ID。 |
| <code>name</code> | <code>string</code> | 显示名称（或稳定名称）。 |
| <code>avatar</code> | <code>boolean</code> | 布尔开关：设置或读取「主角」。 |
| <code>hp</code> | <code>integer</code> | 数值配置：设置或读取「生命值」。 |
| <code>maximum_hp</code> | <code>integer</code> | 数值配置：设置或读取「最大生命值」。 |
| <code>bionics</code> | <code>integer</code> | 数值配置：设置或读取「仿生插件」。 |
| <code>mutations</code> | <code>integer</code> | 数值配置：设置或读取「突变」。 |
| <code>mounted</code> | <code>boolean</code> | 布尔开关：设置或读取「骑乘中」。 |
| <code>bleeding</code> | <code>boolean</code> | 布尔开关：设置或读取「bleeding」。 |
| <code>bitten</code> | <code>boolean</code> | 布尔开关：设置或读取「bitten」。 |
| <code>infected</code> | <code>boolean</code> | 布尔开关：设置或读取「infected」。 |
| <code>inventory_stacks</code> | <code>integer</code> | 数值配置：设置或读取「背包 stacks」。 |
| <code>activity?</code> | <code>GameId</code> | 强类型游戏 ID（可选）：设置或读取「活动」。 |
| <code>owed</code> | <code>integer</code> | 数值配置：设置或读取「owed」。 |
| <code>attitude</code> | <code>integer</code> | 数值配置：设置或读取「态度」。 |
| <code>busy_turns</code> | <code>integer</code> | 数值配置：设置或读取「busy 回合数」。 |
| <code>current_activity</code> | <code>string</code> | 文本或 ID：设置或读取「当前活动」。 |

### CcbNpcQueryOptions

<!-- ccb-lua-class:CcbNpcQueryOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:484</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L484)

用于描述「NPC 查询选项」的平台接口或数据结构。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「偏移」。 |
| <code>limit?</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>query?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「查询」。 |

### CcbNpcRefusalResult

<!-- ccb-lua-class:CcbNpcRefusalResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18011</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18011)

用于描述「NPC refusal 结果」的平台接口或数据结构。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>request</code> | <code>CcbNpcRefusalRequest</code> | 字段：设置或读取「请求」。 |
| <code>effect</code> | <code>GameId</code> | 强类型游戏 ID：设置或读取「状态效果」。 |
| <code>duration</code> | <code>TimeDuration</code> | 时长对象：设置或读取「时长」。 |
| <code>already_active</code> | <code>boolean</code> | 布尔开关：设置或读取「already 启用」。 |
| <code>active</code> | <code>boolean</code> | 布尔开关：设置或读取「启用」。 |

### CcbNpcSelectedMissionSnapshot

<!-- ccb-lua-class:CcbNpcSelectedMissionSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17931</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17931)

用于描述「NPC 选中的任务快照」的平台接口或数据结构。

**字段 (7):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>token</code> | <code>MissionToken</code> | 字段：设置或读取「令牌」。 |
| <code>uid</code> | <code>integer</code> | 数值配置：设置或读取「唯一编号」。 |
| <code>id</code> | <code>GameId</code> | 唯一标识 ID。 |
| <code>assigned</code> | <code>boolean</code> | 布尔开关：设置或读取「已分配」。 |
| <code>in_progress</code> | <code>boolean</code> | 布尔开关：设置或读取「内进度」。 |
| <code>failed</code> | <code>boolean</code> | 布尔开关：设置或读取「failed」。 |
| <code>has_generic_rewards</code> | <code>boolean</code> | 布尔开关：设置或读取「是否拥有 generic rewards」。 |

### CcbNpcSnapshot

<!-- ccb-lua-class:CcbNpcSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17900</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17900)

用于描述「NPC 快照」的平台接口或数据结构。

**字段 (23):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>handle</code> | <code>GameHandle</code> | 临时引用编号（`GameHandle`）：设置或读取「临时句柄」。 |
| <code>id</code> | <code>integer</code> | 唯一标识 ID。 |
| <code>unique_id</code> | <code>string</code> | 文本或 ID：设置或读取「unique ID」。 |
| <code>assigned_missions_value</code> | <code>integer</code> | 数值配置：设置或读取「已分配任务值」。 |
| <code>name</code> | <code>string</code> | 显示名称（或稳定名称）。 |
| <code>display_name</code> | <code>string</code> | 文本或 ID：设置或读取「显示名称」。 |
| <code>position</code> | <code>TripointCoord</code> | 三维地图坐标：设置或读取「坐标」。 |
| <code>class</code> | <code>GameId</code> | 强类型游戏 ID：设置或读取「类别」。 |
| <code>template</code> | <code>GameId&#124;nil</code> | 选项取值：设置或读取「template」。 |
| <code>faction</code> | <code>GameId&#124;nil</code> | 选项取值：设置或读取「派系」。 |
| <code>attitude</code> | <code>GameId</code> | 强类型游戏 ID：设置或读取「态度」。 |
| <code>attitude_name</code> | <code>string</code> | 文本或 ID：设置或读取「态度名称」。 |
| <code>has_assigned_camp</code> | <code>boolean</code> | 布尔开关：设置或读取「是否拥有已分配营地」。 |
| <code>dead</code> | <code>boolean</code> | 布尔开关：设置或读取「dead」。 |
| <code>enemy</code> | <code>boolean</code> | 布尔开关：设置或读取「敌人」。 |
| <code>friendly</code> | <code>boolean</code> | 布尔开关：设置或读取「友好」。 |
| <code>following</code> | <code>boolean</code> | 布尔开关：设置或读取「following」。 |
| <code>leader</code> | <code>boolean</code> | 布尔开关：设置或读取「leader」。 |
| <code>player_ally</code> | <code>boolean</code> | 布尔开关：设置或读取「玩家盟友」。 |
| <code>first_topic</code> | <code>string</code> | 文本或 ID：设置或读取「首个对话主题」。 |
| <code>opinion</code> | <code>CcbNpcOpinion</code> | 字段：设置或读取「好感」。 |
| <code>ai_rules</code> | <code>CcbNpcAiRulesSnapshot</code> | 字段：设置或读取「AI 规则」。 |
| <code>dialogue_missions</code> | <code>CcbNpcDialogueMissions</code> | 字段：设置或读取「对话任务」。 |

### CcbNpcSpawnOptions

<!-- ccb-lua-class:CcbNpcSpawnOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:20979</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20979)

用于描述「NPC 生成选项」的平台接口或数据结构。

**字段 (9):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>min_radius?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「最小半径」。 |
| <code>max_radius?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「最大半径」。 |
| <code>outdoor_only?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「outdoor 仅」。 |
| <code>indoor_only?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「indoor 仅」。 |
| <code>open_air_allowed?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「打开 air 允许」。 |
| <code>hallucination?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「幻觉」。 |
| <code>unique_id?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「unique ID」。 |
| <code>traits?</code> | <code>GameId[]</code> | 列表数组（可选）：设置或读取「特性」。 |
| <code>lifespan?</code> | <code>TimeDuration&#124;{minimum:TimeDuration,maximum:TimeDuration}</code> | 选项取值（可选）：设置或读取「lifespan」。 |

### CcbNpcTrainingApi

<!-- ccb-lua-class:CcbNpcTrainingApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18150</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18150)

与「NPC training」相关的服务接口集合。

**函数与方法 (3):**

<!-- ccb-lua-function:CcbNpcTrainingApi.offerings -->
#### `CcbNpcTrainingApi.offerings(teacher, student)` {#ccbnpctrainingapi-offerings}

执行「offerings」操作。

- **参数**
    - `teacher`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「teacher」。
    - `student`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「student」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcTrainingApi.start -->
#### `CcbNpcTrainingApi.start(teacher, students, subject)` {#ccbnpctrainingapi-start}

执行「开始」操作。

- **参数**
    - `teacher`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「teacher」。
    - `students`（`GameHandle[]`，**必填**）：列表数组：「students」。
    - `subject`（`GameId`，**必填**）：强类型游戏 ID：「subject」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcTrainingApi.start_selected -->
#### `CcbNpcTrainingApi.start_selected(provider, student, mode)` {#ccbnpctrainingapi-start_selected}

执行「开始选中的」操作。

- **参数**
    - `provider`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「提供方」。
    - `student`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「student」。
    - `mode`（`'player'|'seminar'|'npc'`，**必填**）：选项取值：「模式」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

### CcbNpcTrainingOfferings

<!-- ccb-lua-class:CcbNpcTrainingOfferings -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18137</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18137)

用于描述「NPC training offerings」的平台接口或数据结构。

**字段 (11):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>teacher</code> | <code>GameHandle</code> | 临时引用编号（`GameHandle`）：设置或读取「teacher」。 |
| <code>student</code> | <code>GameHandle</code> | 临时引用编号（`GameHandle`）：设置或读取「student」。 |
| <code>skills</code> | <code>GameId[]</code> | 列表数组：设置或读取「技能」。 |
| <code>proficiencies</code> | <code>GameId[]</code> | 列表数组：设置或读取「专长」。 |
| <code>styles</code> | <code>GameId[]</code> | 列表数组：设置或读取「styles」。 |
| <code>spells</code> | <code>GameId[]</code> | 列表数组：设置或读取「法术」。 |
| <code>skill_count</code> | <code>integer</code> | 数值配置：设置或读取「技能数量」。 |
| <code>proficiency_count</code> | <code>integer</code> | 数值配置：设置或读取「专长数量」。 |
| <code>style_count</code> | <code>integer</code> | 数值配置：设置或读取「style 数量」。 |
| <code>spell_count</code> | <code>integer</code> | 数值配置：设置或读取「法术数量」。 |
| <code>has_any</code> | <code>boolean</code> | 布尔开关：设置或读取「是否拥有 any」。 |

### CcbNpcsApi

<!-- ccb-lua-class:CcbNpcsApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18218</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18218)

管理 NPC 的服务：态度、命令、医疗、训练、任务、对话触发与位置控制。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>orders</code> | <code>CcbNpcOrdersApi</code> | 字段：设置或读取「orders」。 |
| <code>medical</code> | <code>CcbNpcMedicalApi</code> | 字段：设置或读取「medical」。 |
| <code>grooming</code> | <code>CcbNpcGroomingApi</code> | 字段：设置或读取「grooming」。 |
| <code>training</code> | <code>CcbNpcTrainingApi</code> | 字段：设置或读取「training」。 |
| <code>missions</code> | <code>CcbNpcMissionsApi</code> | 字段：设置或读取「任务」。 |
| <code>dialogue</code> | <code>CcbNpcDialogueActionsApi</code> | 字段：设置或读取「对话」。 |

**函数与方法 (55):**

<!-- ccb-lua-function:CcbNpcsApi.add_debt -->
#### `CcbNpcsApi.add_debt(handle, amount)` {#ccbnpcsapi-add_debt}

添加「debt」。

- **参数**
    - `handle`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「临时句柄」。
    - `amount`（`integer`，**必填**）：数值配置：「数量」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcsApi.add_faction_rep -->
#### `CcbNpcsApi.add_faction_rep(handle, amount)` {#ccbnpcsapi-add_faction_rep}

添加「派系 rep」。

- **参数**
    - `handle`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「临时句柄」。
    - `amount`（`integer`，**必填**）：数值配置：「数量」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcsApi.ai_rule_catalog -->
#### `CcbNpcsApi.ai_rule_catalog()` {#ccbnpcsapi-ai_rule_catalog}

执行「AI 规则 catalog」操作。

- **参数**
    - 无需传参
- **返回值**
    - `table`：映射配置表。

<!-- ccb-lua-function:CcbNpcsApi.ai_rules -->
#### `CcbNpcsApi.ai_rules(handle)` {#ccbnpcsapi-ai_rules}

执行「AI 规则」操作。

- **参数**
    - `handle`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「临时句柄」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcsApi.become_hostile -->
#### `CcbNpcsApi.become_hostile(handle)` {#ccbnpcsapi-become_hostile}

执行「become hostile」操作。

- **参数**
    - `handle`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「临时句柄」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcsApi.class -->
#### `CcbNpcsApi.class(id)` {#ccbnpcsapi-class}

执行「类别」操作。

- **参数**
    - `id`（`GameId`，**必填**）：强类型游戏 ID：「ID」。
- **返回值**
    - `CcbNpcClassSnapshot`：字段。

<!-- ccb-lua-function:CcbNpcsApi.classes -->
#### `CcbNpcsApi.classes(options)` {#ccbnpcsapi-classes}

执行「classes」操作。

- **参数**
    - `options`（`CcbNpcQueryOptions`，可选）：字段：「选项」。
- **返回值**
    - `CcbNpcClassPage`：字段。

<!-- ccb-lua-function:CcbNpcsApi.clear_stolen_item_claim -->
#### `CcbNpcsApi.clear_stolen_item_claim(handle)` {#ccbnpcsapi-clear_stolen_item_claim}

移除或清除「stolen 物品 claim」。

- **参数**
    - `handle`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「临时句柄」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcsApi.companion_state -->
#### `CcbNpcsApi.companion_state(handle)` {#ccbnpcsapi-companion_state}

执行「companion 状态」操作。

- **参数**
    - `handle`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「临时句柄」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcsApi.copy_ai_rules -->
#### `CcbNpcsApi.copy_ai_rules(target, source)` {#ccbnpcsapi-copy_ai_rules}

执行「复制 AI 规则」操作。

- **参数**
    - `target`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「目标」。
    - `source`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「来源」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcsApi.count_allies -->
#### `CcbNpcsApi.count_allies(global)` {#ccbnpcsapi-count_allies}

统计「allies」数量。

- **参数**
    - `global`（`boolean`，可选）：布尔开关：「全局」。
- **返回值**
    - `integer`：数值配置。

<!-- ccb-lua-function:CcbNpcsApi.destinations -->
#### `CcbNpcsApi.destinations(handle)` {#ccbnpcsapi-destinations}

执行「destinations」操作。

- **参数**
    - `handle`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「临时句柄」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcsApi.drop_stolen_items -->
#### `CcbNpcsApi.drop_stolen_items(handle)` {#ccbnpcsapi-drop_stolen_items}

执行「丢弃 stolen 物品」操作。

- **参数**
    - `handle`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「临时句柄」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcsApi.drop_weapon -->
#### `CcbNpcsApi.drop_weapon(handle)` {#ccbnpcsapi-drop_weapon}

执行「丢弃武器」操作。

- **参数**
    - `handle`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「临时句柄」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcsApi.find_unique -->
#### `CcbNpcsApi.find_unique(unique_id)` {#ccbnpcsapi-find_unique}

查找「unique」。

- **参数**
    - `unique_id`（`string`，**必填**）：文本或 ID：「unique ID」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcsApi.follow -->
#### `CcbNpcsApi.follow(follower, leader)` {#ccbnpcsapi-follow}

执行「follow」操作。

- **参数**
    - `follower`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「随从」。
    - `leader`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「leader」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcsApi.follow_temporarily -->
#### `CcbNpcsApi.follow_temporarily(handle)` {#ccbnpcsapi-follow_temporarily}

执行「follow temporarily」操作。

- **参数**
    - `handle`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「临时句柄」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcsApi.get -->
#### `CcbNpcsApi.get(handle)` {#ccbnpcsapi-get}

执行「读取」操作。

- **参数**
    - `handle`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「临时句柄」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcsApi.has_follower_nearby -->
#### `CcbNpcsApi.has_follower_nearby(origin, class, radius)` {#ccbnpcsapi-has_follower_nearby}

判断是否拥有或存在「随从附近」。

- **参数**
    - `origin`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「原点」。
    - `class`（`GameId`，**必填**）：强类型游戏 ID：「类别」。
    - `radius`（`integer`，可选）：数值配置：「半径」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcsApi.has_role_nearby -->
#### `CcbNpcsApi.has_role_nearby(origin, role, radius)` {#ccbnpcsapi-has_role_nearby}

判断是否拥有或存在「role 附近」。

- **参数**
    - `origin`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「原点」。
    - `role`（`string`，**必填**）：文本或 ID：「role」。
    - `radius`（`integer`，可选）：数值配置：「半径」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcsApi.join_player -->
#### `CcbNpcsApi.join_player(handle, avatar)` {#ccbnpcsapi-join_player}

执行「join 玩家」操作。

- **参数**
    - `handle`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「临时句柄」。
    - `avatar`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「主角」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcsApi.lead_to -->
#### `CcbNpcsApi.lead_to(handle, goal)` {#ccbnpcsapi-lead_to}

执行「lead 到」操作。

- **参数**
    - `handle`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「临时句柄」。
    - `goal`（`TripointCoord`，**必填**）：三维地图坐标：「goal」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcsApi.leave_player -->
#### `CcbNpcsApi.leave_player(handle, avatar)` {#ccbnpcsapi-leave_player}

执行「leave 玩家」操作。

- **参数**
    - `handle`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「临时句柄」。
    - `avatar`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「主角」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcsApi.list -->
#### `CcbNpcsApi.list(options)` {#ccbnpcsapi-list}

列出当前条目。

- **参数**
    - `options`（`CcbNpcQueryOptions`，可选）：字段：「选项」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcsApi.loaded -->
#### `CcbNpcsApi.loaded()` {#ccbnpcsapi-loaded}

执行「已加载」操作。

- **参数**
    - 无需传参
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcsApi.make_neutral -->
#### `CcbNpcsApi.make_neutral(handle)` {#ccbnpcsapi-make_neutral}

执行「make neutral」操作。

- **参数**
    - `handle`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「临时句柄」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcsApi.make_thankful -->
#### `CcbNpcsApi.make_thankful(handle)` {#ccbnpcsapi-make_thankful}

执行「make thankful」操作。

- **参数**
    - `handle`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「临时句柄」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcsApi.modify_opinion -->
#### `CcbNpcsApi.modify_opinion(handle, deltas)` {#ccbnpcsapi-modify_opinion}

调整「好感」。

- **参数**
    - `handle`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「临时句柄」。
    - `deltas`（`CcbNpcOpinion`，**必填**）：字段：「变化量」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcsApi.offer_item -->
#### `CcbNpcsApi.offer_item(recipient, giver, item, use_item)` {#ccbnpcsapi-offer_item}

执行「提供物品」操作。

- **参数**
    - `recipient`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「recipient」。
    - `giver`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「giver」。
    - `item`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「物品」。
    - `use_item`（`boolean`，可选）：布尔开关：「使用物品」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcsApi.open_companion_missions -->
#### `CcbNpcsApi.open_companion_missions(handle, role)` {#ccbnpcsapi-open_companion_missions}

执行「打开 companion 任务」操作。

- **参数**
    - `handle`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「临时句柄」。
    - `role`（`string`，可选）：文本或 ID：「role」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcsApi.open_control_menu -->
#### `CcbNpcsApi.open_control_menu(avatar)` {#ccbnpcsapi-open_control_menu}

执行「打开控制菜单」操作。

- **参数**
    - `avatar`（`GameHandle`，可选）：临时引用编号（`GameHandle`）：「主角」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcsApi.open_dialogue -->
#### `CcbNpcsApi.open_dialogue(target, speaker, topic)` {#ccbnpcsapi-open_dialogue}

执行「打开对话」操作。

- **参数**
    - `target`（`GameHandle|CcbDialogueParticipant`，**必填**）：选项取值：「目标」。
    - `speaker`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「说话方」。
    - `topic`（`string`，可选）：文本或 ID：「对话主题」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcsApi.open_rules -->
#### `CcbNpcsApi.open_rules(handle)` {#ccbnpcsapi-open_rules}

执行「打开规则」操作。

- **参数**
    - `handle`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「临时句柄」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcsApi.plan_travel -->
#### `CcbNpcsApi.plan_travel(handle, goal)` {#ccbnpcsapi-plan_travel}

执行「规划 travel」操作。

- **参数**
    - `handle`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「临时句柄」。
    - `goal`（`TripointCoord`，**必填**）：三维地图坐标：「goal」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcsApi.record_refusal -->
#### `CcbNpcsApi.record_refusal(handle, request)` {#ccbnpcsapi-record_refusal}

执行「记录 refusal」操作。

- **参数**
    - `handle`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「临时句柄」。
    - `request`（`CcbNpcRefusalRequest`，**必填**）：字段：「请求」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcsApi.rename -->
#### `CcbNpcsApi.rename(handle, name)` {#ccbnpcsapi-rename}

执行「rename」操作。

- **参数**
    - `handle`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「临时句柄」。
    - `name`（`string`，**必填**）：文本或 ID：「名称」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcsApi.request_talk -->
#### `CcbNpcsApi.request_talk(handle)` {#ccbnpcsapi-request_talk}

执行「请求 talk」操作。

- **参数**
    - `handle`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「临时句柄」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcsApi.set_ai_policy -->
#### `CcbNpcsApi.set_ai_policy(handle, family, rule)` {#ccbnpcsapi-set_ai_policy}

设置「AI 策略」。

- **参数**
    - `handle`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「临时句柄」。
    - `family`（`'aim'|'engagement'|'cbm_recharge'|'cbm_reserve'`，**必填**）：选项取值：「family」。
    - `rule`（`string`，**必填**）：文本或 ID：「规则」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcsApi.set_ally_override -->
#### `CcbNpcsApi.set_ally_override(handle, rule, state)` {#ccbnpcsapi-set_ally_override}

设置「盟友覆盖」。

- **参数**
    - `handle`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「临时句柄」。
    - `rule`（`string`，**必填**）：文本或 ID：「规则」。
    - `state`（`'inherit'|'allow'|'deny'`，**必填**）：选项取值：「状态」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcsApi.set_ally_rule -->
#### `CcbNpcsApi.set_ally_rule(handle, rule, enabled)` {#ccbnpcsapi-set_ally_rule}

设置「盟友规则」。

- **参数**
    - `handle`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「临时句柄」。
    - `rule`（`string`，**必填**）：文本或 ID：「规则」。
    - `enabled`（`boolean`，可选）：布尔开关：「已启用」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcsApi.set_attitude -->
#### `CcbNpcsApi.set_attitude(handle, attitude)` {#ccbnpcsapi-set_attitude}

设置「态度」。

- **参数**
    - `handle`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「临时句柄」。
    - `attitude`（`string`，**必填**）：文本或 ID：「态度」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcsApi.set_class -->
#### `CcbNpcsApi.set_class(handle, class)` {#ccbnpcsapi-set_class}

设置「类别」。

- **参数**
    - `handle`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「临时句柄」。
    - `class`（`GameId`，**必填**）：强类型游戏 ID：「类别」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcsApi.set_companion_role -->
#### `CcbNpcsApi.set_companion_role(handle, role)` {#ccbnpcsapi-set_companion_role}

设置「companion role」。

- **参数**
    - `handle`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「临时句柄」。
    - `role`（`string`，**必填**）：文本或 ID：「role」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcsApi.set_faction -->
#### `CcbNpcsApi.set_faction(handle, faction)` {#ccbnpcsapi-set_faction}

设置「派系」。

- **参数**
    - `handle`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「临时句柄」。
    - `faction`（`GameId`，**必填**）：强类型游戏 ID：「派系」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcsApi.set_first_topic -->
#### `CcbNpcsApi.set_first_topic(handle, topic)` {#ccbnpcsapi-set_first_topic}

设置「首个对话主题」。

- **参数**
    - `handle`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「临时句柄」。
    - `topic`（`string`，**必填**）：文本或 ID：「对话主题」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcsApi.set_goal -->
#### `CcbNpcsApi.set_goal(handle, goal)` {#ccbnpcsapi-set_goal}

设置「goal」。

- **参数**
    - `handle`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「临时句柄」。
    - `goal`（`TripointCoord`，**必填**）：三维地图坐标：「goal」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcsApi.set_guard_position -->
#### `CcbNpcsApi.set_guard_position(handle, position)` {#ccbnpcsapi-set_guard_position}

设置「guard 坐标」。

- **参数**
    - `handle`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「临时句柄」。
    - `position`（`TripointCoord`，**必填**）：三维地图坐标：「坐标」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcsApi.set_guarding -->
#### `CcbNpcsApi.set_guarding(handle, enabled)` {#ccbnpcsapi-set_guarding}

设置「guarding」。

- **参数**
    - `handle`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「临时句柄」。
    - `enabled`（`boolean`，**必填**）：布尔开关：「已启用」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcsApi.set_radio_representative -->
#### `CcbNpcsApi.set_radio_representative(handle, avatar, enabled)` {#ccbnpcsapi-set_radio_representative}

设置「无线电 representative」。

- **参数**
    - `handle`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「临时句柄」。
    - `avatar`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「主角」。
    - `enabled`（`boolean`，**必填**）：布尔开关：「已启用」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcsApi.start_fleeing -->
#### `CcbNpcsApi.start_fleeing(handle)` {#ccbnpcsapi-start_fleeing}

执行「开始 fleeing」操作。

- **参数**
    - `handle`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「临时句柄」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcsApi.start_mugging -->
#### `CcbNpcsApi.start_mugging(handle)` {#ccbnpcsapi-start_mugging}

执行「开始 mugging」操作。

- **参数**
    - `handle`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「临时句柄」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcsApi.stop_temporary_following -->
#### `CcbNpcsApi.stop_temporary_following(handle)` {#ccbnpcsapi-stop_temporary_following}

执行「stop temporary following」操作。

- **参数**
    - `handle`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「临时句柄」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcsApi.take_control -->
#### `CcbNpcsApi.take_control(handle, avatar)` {#ccbnpcsapi-take_control}

执行「take 控制」操作。

- **参数**
    - `handle`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「临时句柄」。
    - `avatar`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「主角」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcsApi.visible_allies -->
#### `CcbNpcsApi.visible_allies()` {#ccbnpcsapi-visible_allies}

执行「可见 allies」操作。

- **参数**
    - 无需传参
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcsApi.warn_player_departure -->
#### `CcbNpcsApi.warn_player_departure(handle)` {#ccbnpcsapi-warn_player_departure}

执行「warn 玩家 departure」操作。

- **参数**
    - `handle`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「临时句柄」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

### CcbOfferedSkills

<!-- ccb-lua-class:CcbOfferedSkills -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18934</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18934)

用于描述「offered 技能」的平台接口或数据结构。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>items</code> | <code>GameId[]</code> | 当前页返回的结果数组。 |
| <code>total</code> | <code>integer</code> | 匹配条件的总条目数。 |
| <code>returned</code> | <code>integer</code> | 当前这一页实际返回的条目数。 |
| <code>truncated</code> | <code>boolean</code> | 结果是否因超过上限而被截断。 |

### CcbOptionsApi

<!-- ccb-lua-class:CcbOptionsApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16328</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16328)

与「选项」相关的服务接口集合。

**函数与方法 (1):**

<!-- ccb-lua-function:CcbOptionsApi.get -->
#### `CcbOptionsApi.get(name)` {#ccboptionsapi-get}

执行「读取」操作。

- **参数**
    - `name`（`string`，**必填**）：文本或 ID：「名称」。
- **返回值**
    - `string`：文本或 ID。

### CcbOvermapApi

<!-- ccb-lua-class:CcbOvermapApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:924</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L924)

与「大地图」相关的服务接口集合。

**函数与方法 (20):**

<!-- ccb-lua-function:CcbOvermapApi.closest -->
#### `CcbOvermapApi.closest(origin, options)` {#ccbovermapapi-closest}

执行「closest」操作。

- **参数**
    - `origin`（`TripointCoord`，**必填**）：三维地图坐标：「原点」。
    - `options`（`CcbOvermapSearchOptions`，可选）：字段：「选项」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbOvermapApi.closest_city -->
#### `CcbOvermapApi.closest_city(origin, known)` {#ccbovermapapi-closest_city}

执行「closest 城市」操作。

- **参数**
    - `origin`（`TripointCoord`，**必填**）：三维地图坐标：「原点」。
    - `known`（`boolean`，可选）：布尔开关：「已知」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbOvermapApi.edit -->
#### `CcbOvermapApi.edit(token, expected_revision, changes)` {#ccbovermapapi-edit}

执行「修改」操作。

- **参数**
    - `token`（`OvermapTileToken`，**必填**）：字段：「令牌」。
    - `expected_revision`（`integer`，**必填**）：数值配置：「expected 版本号」。
    - `changes`（`CcbOvermapTileChanges`，**必填**）：字段：「变更内容」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbOvermapApi.find_target -->
#### `CcbOvermapApi.find_target(origin, selector, options)` {#ccbovermapapi-find_target}

查找「目标」。

- **参数**
    - `origin`（`TripointCoord`，**必填**）：三维地图坐标：「原点」。
    - `selector`（`CcbOvermapTargetSelector|string|GameId`，**必填**）：选项取值：「选择器」。
    - `options`（`CcbOvermapTargetOptions`，可选）：字段：「选项」。
- **返回值**
    - `TripointCoord|nil`：选项取值。

<!-- ccb-lua-function:CcbOvermapApi.is_camp -->
#### `CcbOvermapApi.is_camp(position, include_legacy_terrain)` {#ccbovermapapi-is_camp}

检查是否满足「营地」。

- **参数**
    - `position`（`TripointCoord`，**必填**）：三维地图坐标：「坐标」。
    - `include_legacy_terrain`（`boolean`，可选）：布尔开关：「include 旧版地形」。
- **返回值**
    - `boolean`：布尔开关。

<!-- ccb-lua-function:CcbOvermapApi.is_camp_start -->
#### `CcbOvermapApi.is_camp_start(position)` {#ccbovermapapi-is_camp_start}

检查是否满足「营地开始」。

- **参数**
    - `position`（`TripointCoord`，**必填**）：三维地图坐标：「坐标」。
- **返回值**
    - `boolean`：布尔开关。

<!-- ccb-lua-function:CcbOvermapApi.is_in_city -->
#### `CcbOvermapApi.is_in_city(position)` {#ccbovermapapi-is_in_city}

检查是否满足「内城市」。

- **参数**
    - `position`（`TripointCoord`，**必填**）：三维地图坐标：「坐标」。
- **返回值**
    - `boolean`：布尔开关。

<!-- ccb-lua-function:CcbOvermapApi.is_safe -->
#### `CcbOvermapApi.is_safe(position)` {#ccbovermapapi-is_safe}

检查是否满足「安全」。

- **参数**
    - `position`（`TripointCoord`，**必填**）：三维地图坐标：「坐标」。
- **返回值**
    - `boolean`：布尔开关。

<!-- ccb-lua-function:CcbOvermapApi.limits -->
#### `CcbOvermapApi.limits()` {#ccbovermapapi-limits}

执行「上限」操作。

- **参数**
    - 无需传参
- **返回值**
    - `table`：映射配置表。

<!-- ccb-lua-function:CcbOvermapApi.matches -->
#### `CcbOvermapApi.matches(position, selector, match)` {#ccbovermapapi-matches}

执行「matches」操作。

- **参数**
    - `position`（`TripointCoord`，**必填**）：三维地图坐标：「坐标」。
    - `selector`（`CcbOvermapTargetSelector|string|GameId`，**必填**）：选项取值：「选择器」。
    - `match`（`GameEnum`，可选）：字段：「match」。
- **返回值**
    - `boolean`：布尔开关。

<!-- ccb-lua-function:CcbOvermapApi.matches_location -->
#### `CcbOvermapApi.matches_location(position, location_id)` {#ccbovermapapi-matches_location}

执行「matches 位置」操作。

- **参数**
    - `position`（`TripointCoord`，**必填**）：三维地图坐标：「坐标」。
    - `location_id`（`string`，**必填**）：文本或 ID：「位置 ID」。
- **返回值**
    - `boolean`：布尔开关。

<!-- ccb-lua-function:CcbOvermapApi.matches_location_near -->
#### `CcbOvermapApi.matches_location_near(origin, location_id, radius)` {#ccbovermapapi-matches_location_near}

执行「matches 位置 near」操作。

- **参数**
    - `origin`（`TripointCoord`，**必填**）：三维地图坐标：「原点」。
    - `location_id`（`string`，**必填**）：文本或 ID：「位置 ID」。
    - `radius`（`integer`，**必填**）：数值配置：「半径」。
- **返回值**
    - `boolean`：布尔开关。

<!-- ccb-lua-function:CcbOvermapApi.matches_terrain -->
#### `CcbOvermapApi.matches_terrain(position, terrain_id)` {#ccbovermapapi-matches_terrain}

执行「matches 地形」操作。

- **参数**
    - `position`（`TripointCoord`，**必填**）：三维地图坐标：「坐标」。
    - `terrain_id`（`string`，**必填**）：文本或 ID：「地形 ID」。
- **返回值**
    - `boolean`：布尔开关。

<!-- ccb-lua-function:CcbOvermapApi.random -->
#### `CcbOvermapApi.random(origin, options)` {#ccbovermapapi-random}

执行「随机」操作。

- **参数**
    - `origin`（`TripointCoord`，**必填**）：三维地图坐标：「原点」。
    - `options`（`CcbOvermapSearchOptions`，可选）：字段：「选项」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbOvermapApi.reveal -->
#### `CcbOvermapApi.reveal(center, radius)` {#ccbovermapapi-reveal}

执行「reveal」操作。

- **参数**
    - `center`（`TripointCoord`，**必填**）：三维地图坐标：「中心」。
    - `radius`（`integer`，**必填**）：数值配置：「半径」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbOvermapApi.reveal_native -->
#### `CcbOvermapApi.reveal_native(center, radius)` {#ccbovermapapi-reveal_native}

执行「reveal 原生」操作。

- **参数**
    - `center`（`TripointCoord`，**必填**）：三维地图坐标：「中心」。
    - `radius`（`integer`，**必填**）：数值配置：「半径」。
- **返回值**
    - `boolean`：布尔开关。

<!-- ccb-lua-function:CcbOvermapApi.reveal_route -->
#### `CcbOvermapApi.reveal_route(start_abs_omt, end_abs_omt, radius, road_only)` {#ccbovermapapi-reveal_route}

执行「reveal route」操作。

- **参数**
    - `start_abs_omt`（`TripointCoord`，**必填**）：三维地图坐标：「开始绝对 omt」。
    - `end_abs_omt`（`TripointCoord`，**必填**）：三维地图坐标：「结束绝对 omt」。
    - `radius`（`integer`，**必填**）：数值配置：「半径」。
    - `road_only`（`boolean`，**必填**）：布尔开关：「road 仅」。
- **返回值**
    - `boolean`：布尔开关。

<!-- ccb-lua-function:CcbOvermapApi.search -->
#### `CcbOvermapApi.search(origin, options)` {#ccbovermapapi-search}

执行「搜索」操作。

- **参数**
    - `origin`（`TripointCoord`，**必填**）：三维地图坐标：「原点」。
    - `options`（`CcbOvermapSearchOptions`，可选）：字段：「选项」。
- **返回值**
    - `table`：映射配置表。

<!-- ccb-lua-function:CcbOvermapApi.snapshot -->
#### `CcbOvermapApi.snapshot(token)` {#ccbovermapapi-snapshot}

读取当前状态快照。

- **参数**
    - `token`（`OvermapTileToken`，**必填**）：字段：「令牌」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbOvermapApi.tile_token -->
#### `CcbOvermapApi.tile_token(position)` {#ccbovermapapi-tile_token}

执行「方格令牌」操作。

- **参数**
    - `position`（`TripointCoord`，**必填**）：三维地图坐标：「坐标」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

### CcbOvermapEditResult

<!-- ccb-lua-class:CcbOvermapEditResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:903</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L903)

用于描述「大地图修改结果」的平台接口或数据结构。

**字段 (7):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>accepted</code> | <code>boolean</code> | 布尔开关：设置或读取「accepted」。 |
| <code>changed</code> | <code>boolean</code> | 布尔开关：设置或读取「变更」。 |
| <code>position</code> | <code>TripointCoord</code> | 三维地图坐标：设置或读取「坐标」。 |
| <code>epoch</code> | <code>integer</code> | 数值配置：设置或读取「epoch」。 |
| <code>previous_revision</code> | <code>integer</code> | 数值配置：设置或读取「上一个版本号」。 |
| <code>revision</code> | <code>integer</code> | 数值配置：设置或读取「版本号」。 |
| <code>snapshot</code> | <code>CcbOvermapTileSnapshot</code> | 字段：设置或读取「快照」。 |

### CcbOvermapNoteClearChange

<!-- ccb-lua-class:CcbOvermapNoteClearChange -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:887</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L887)

用于描述「大地图备注清除变更」的平台接口或数据结构。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>clear</code> | <code>true</code> | 字段：设置或读取「清除」。 |

### CcbOvermapNoteDangerChange

<!-- ccb-lua-class:CcbOvermapNoteDangerChange -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:892</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L892)

用于描述「大地图备注 danger 变更」的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>dangerous</code> | <code>boolean</code> | 布尔开关：设置或读取「dangerous」。 |
| <code>radius</code> | <code>integer</code> | 数值配置：设置或读取「半径」。 |

### CcbOvermapNoteValueChange

<!-- ccb-lua-class:CcbOvermapNoteValueChange -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:884</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L884)

用于描述「大地图备注值变更」的平台接口或数据结构。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>value</code> | <code>string</code> | 操作成功时返回的具体结果数据。 |

### CcbOvermapRevealResult

<!-- ccb-lua-class:CcbOvermapRevealResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:1004</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L1004)

用于描述「大地图 reveal 结果」的平台接口或数据结构。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>scanned</code> | <code>integer</code> | 数值配置：设置或读取「scanned」。 |
| <code>existing</code> | <code>integer</code> | 数值配置：设置或读取「existing」。 |
| <code>changed</code> | <code>integer</code> | 数值配置：设置或读取「变更」。 |
| <code>radius</code> | <code>integer</code> | 数值配置：设置或读取「半径」。 |
| <code>vision</code> | <code>GameEnum</code> | 字段：设置或读取「vision」。 |
| <code>existing_only</code> | <code>boolean</code> | 布尔开关：设置或读取「existing 仅」。 |

### CcbOvermapSearchOptions

<!-- ccb-lua-class:CcbOvermapSearchOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:912</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L912)

用于描述「大地图搜索选项」的平台接口或数据结构。

**字段 (10):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>types?</code> | <code>(CcbOvermapTargetSelector&#124;string&#124;GameId)[]</code> | 列表数组（可选）：设置或读取「类型」。 |
| <code>exclude_types?</code> | <code>(CcbOvermapTargetSelector&#124;string&#124;GameId)[]</code> | 列表数组（可选）：设置或读取「exclude 类型」。 |
| <code>special?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「特殊」。 |
| <code>minimum_radius?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「最小半径」。 |
| <code>radius?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「半径」。 |
| <code>radius_z?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「半径 z」。 |
| <code>seen?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「seen」。 |
| <code>explored?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「explored」。 |
| <code>offset?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「偏移」。 |
| <code>limit?</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |

### CcbOvermapTargetOptions

<!-- ccb-lua-class:CcbOvermapTargetOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:987</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L987)

用于描述「大地图目标选项」的平台接口或数据结构。

**字段 (9):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>special?</code> | <code>GameId</code> | 强类型游戏 ID（可选）：设置或读取「特殊」。 |
| <code>create_special?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「创建特殊」。 |
| <code>random?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「随机」。 |
| <code>unseen_only?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「unseen 仅」。 |
| <code>fallback_to_origin?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「默认值到原点」。 |
| <code>search_range?</code> | <code>number</code> | 数值配置（可选）：设置或读取「搜索范围」。 |
| <code>min_distance?</code> | <code>number</code> | 数值配置（可选）：设置或读取「最小距离」。 |
| <code>z?</code> | <code>number</code> | 楼层/高度坐标（地表为 `0`，负数为地下）。 |
| <code>offset?</code> | <code>TripointCoord</code> | 三维地图坐标（可选）：设置或读取「偏移」。 |

### CcbOvermapTargetSelector

<!-- ccb-lua-class:CcbOvermapTargetSelector -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:983</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L983)

用于描述「大地图目标选择器」的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>terrain</code> | <code>string&#124;GameId</code> | 选项取值：设置或读取「地形」。 |
| <code>match?</code> | <code>GameEnum</code> | 字段（可选）：设置或读取「match」。 |

### CcbOvermapTileChanges

<!-- ccb-lua-class:CcbOvermapTileChanges -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:896</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L896)

用于描述「大地图方格变更内容」的平台接口或数据结构。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>set_terrain?</code> | <code>GameId</code> | 强类型游戏 ID（可选）：设置或读取「设置地形」。 |
| <code>set_seen?</code> | <code>GameEnum</code> | 字段（可选）：设置或读取「设置 seen」。 |
| <code>set_explored?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「设置 explored」。 |
| <code>set_note?</code> | <code>CcbOvermapNoteChange</code> | 字段（可选）：设置或读取「设置备注」。 |
| <code>set_note_danger?</code> | <code>CcbOvermapNoteDangerChange</code> | 字段（可选）：设置或读取「设置备注 danger」。 |

### CcbOvermapTileSnapshot

<!-- ccb-lua-class:CcbOvermapTileSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:858</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L858)

用于描述「大地图方格快照」的平台接口或数据结构。

**字段 (24):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>position</code> | <code>TripointCoord</code> | 三维地图坐标：设置或读取「坐标」。 |
| <code>exists</code> | <code>boolean</code> | 布尔开关：设置或读取「是否存在」。 |
| <code>epoch</code> | <code>integer</code> | 数值配置：设置或读取「epoch」。 |
| <code>revision</code> | <code>integer</code> | 数值配置：设置或读取「版本号」。 |
| <code>terrain?</code> | <code>GameId</code> | 强类型游戏 ID（可选）：设置或读取「地形」。 |
| <code>terrain_type?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「地形类型」。 |
| <code>name?</code> | <code>string</code> | 显示名称（或稳定名称）。 |
| <code>visible_name?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「可见名称」。 |
| <code>mapgen_id?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「地图生成 ID」。 |
| <code>rotation?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「rotation」。 |
| <code>linear?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「linear」。 |
| <code>rotatable?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「rotatable」。 |
| <code>vision?</code> | <code>GameEnum</code> | 字段（可选）：设置或读取「vision」。 |
| <code>seen?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「seen」。 |
| <code>explored?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「explored」。 |
| <code>note?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「备注」。 |
| <code>note_truncated?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「备注已截断」。 |
| <code>note_dangerous?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「备注 dangerous」。 |
| <code>note_danger_radius?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「备注 danger 半径」。 |
| <code>generated?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「generated」。 |
| <code>has_extra?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「是否拥有额外」。 |
| <code>extra?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「额外」。 |
| <code>has_camp?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「是否拥有营地」。 |
| <code>has_vehicle?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「是否拥有载具」。 |

### CcbPickupAtOptions

<!-- ccb-lua-class:CcbPickupAtOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17344</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17344)

用于描述「拾取 at 选项」的平台接口或数据结构。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>extra_moves_per_item?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「额外耗时 per 物品」。 |
| <code>max_volume_ml?</code> | <code>number</code> | 数值配置（可选）：设置或读取「最大体积毫升」。 |
| <code>max_mass_g?</code> | <code>number</code> | 数值配置（可选）：设置或读取「最大重量 g」。 |

### CcbPickupAtResult

<!-- ccb-lua-class:CcbPickupAtResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17349</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17349)

用于描述「拾取 at 结果」的平台接口或数据结构。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>scheduled</code> | <code>boolean</code> | 布尔开关：设置或读取「scheduled」。 |
| <code>selected_count</code> | <code>integer</code> | 数值配置：设置或读取「选中的数量」。 |
| <code>activity</code> | <code>table&lt;string, any&gt;</code> | 映射配置表：设置或读取「活动」。 |

### CcbPlatformAchievementsApi

<!-- ccb-lua-class:CcbPlatformAchievementsApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18749</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18749) · **继承:** [<code>CcbAchievementsApi</code>](#ccbachievementsapi)

与「平台成就」相关的服务接口集合。

**函数与方法 (1):**

<!-- ccb-lua-function:CcbPlatformAchievementsApi.complete -->
#### `CcbPlatformAchievementsApi.complete(id)` {#ccbplatformachievementsapi-complete}

执行「完成」操作。

- **参数**
    - `id`（`GameId`，**必填**）：强类型游戏 ID：「ID」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

### CcbPlatformActivitiesApi

<!-- ccb-lua-class:CcbPlatformActivitiesApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16497</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16497)

与「平台活动」相关的服务接口集合。

**函数与方法 (20):**

<!-- ccb-lua-function:CcbPlatformActivitiesApi.assign_npc_job -->
#### `CcbPlatformActivitiesApi.assign_npc_job(handle, job)` {#ccbplatformactivitiesapi-assign_npc_job}

执行「分配 NPC job」操作。

- **参数**
    - `handle`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「临时句柄」。
    - `job`（`string`，**必填**）：文本或 ID：「job」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformActivitiesApi.assign_timed -->
#### `CcbPlatformActivitiesApi.assign_timed(character, id, duration, options)` {#ccbplatformactivitiesapi-assign_timed}

执行「分配 timed」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `id`（`GameId`，**必填**）：强类型游戏 ID：「ID」。
    - `duration`（`TimeDuration`，**必填**）：时长对象：「时长」。
    - `options`（`CcbTimedActivityOptions`，可选）：字段：「选项」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformActivitiesApi.cancel -->
#### `CcbPlatformActivitiesApi.cancel(character)` {#ccbplatformactivitiesapi-cancel}

执行「取消」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformActivitiesApi.clear_backlog -->
#### `CcbPlatformActivitiesApi.clear_backlog(character_handle)` {#ccbplatformactivitiesapi-clear_backlog}

移除或清除「backlog」。

- **参数**
    - `character_handle`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色临时句柄」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformActivitiesApi.dismount -->
#### `CcbPlatformActivitiesApi.dismount(npc_handle)` {#ccbplatformactivitiesapi-dismount}

执行「dismount」操作。

- **参数**
    - `npc_handle`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「NPC 临时句柄」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformActivitiesApi.drop_item -->
#### `CcbPlatformActivitiesApi.drop_item(character_handle, item_handle, quantity, placement, force_ground)` {#ccbplatformactivitiesapi-drop_item}

执行「丢弃物品」操作。

- **参数**
    - `character_handle`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色临时句柄」。
    - `item_handle`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「物品临时句柄」。
    - `quantity`（`integer`，**必填**）：数值配置：「数量」。
    - `placement`（`TripointCoord`，**必填**）：三维地图坐标：「placement」。
    - `force_ground`（`boolean`，可选）：布尔开关：「强制 ground」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformActivitiesApi.drop_nonfavorite_items -->
#### `CcbPlatformActivitiesApi.drop_nonfavorite_items(npc_handle)` {#ccbplatformactivitiesapi-drop_nonfavorite_items}

执行「丢弃 nonfavorite 物品」操作。

- **参数**
    - `npc_handle`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「NPC 临时句柄」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformActivitiesApi.offer_interruption -->
#### `CcbPlatformActivitiesApi.offer_interruption(reason)` {#ccbplatformactivitiesapi-offer_interruption}

执行「提供 interruption」操作。

- **参数**
    - `reason`（`string`，**必填**）：文本或 ID：「原因」。
- **返回值**
    - `any`：字段。

<!-- ccb-lua-function:CcbPlatformActivitiesApi.offer_portal_storm_interruption -->
#### `CcbPlatformActivitiesApi.offer_portal_storm_interruption(message)` {#ccbplatformactivitiesapi-offer_portal_storm_interruption}

执行「提供 portal storm interruption」操作。

- **参数**
    - `message`（`string`，**必填**）：文本或 ID：「消息」。
- **返回值**
    - `any`：字段。

<!-- ccb-lua-function:CcbPlatformActivitiesApi.pickup_at -->
#### `CcbPlatformActivitiesApi.pickup_at(character_handle, target, options)` {#ccbplatformactivitiesapi-pickup_at}

执行「拾取 at」操作。

- **参数**
    - `character_handle`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色临时句柄」。
    - `target`（`TripointCoord`，**必填**）：三维地图坐标：「目标」。
    - `options`（`CcbPickupAtOptions`，可选）：字段：「选项」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformActivitiesApi.pickup_item -->
#### `CcbPlatformActivitiesApi.pickup_item(character_handle, item_handle, quantity, autopickup)` {#ccbplatformactivitiesapi-pickup_item}

执行「拾取物品」操作。

- **参数**
    - `character_handle`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色临时句柄」。
    - `item_handle`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「物品临时句柄」。
    - `quantity`（`integer`，**必填**）：数值配置：「数量」。
    - `autopickup`（`boolean`，可选）：布尔开关：「autopickup」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformActivitiesApi.read -->
#### `CcbPlatformActivitiesApi.read(character_handle, book_handle, duration, ereader_handle, continuous, learner_handle)` {#ccbplatformactivitiesapi-read}

执行「读取」操作。

- **参数**
    - `character_handle`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色临时句柄」。
    - `book_handle`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「书籍临时句柄」。
    - `duration`（`TimeDuration`，**必填**）：时长对象：「时长」。
    - `ereader_handle`（`GameHandle`，可选）：临时引用编号（`GameHandle`）：「ereader 临时句柄」。
    - `continuous`（`boolean`，可选）：布尔开关：「continuous」。
    - `learner_handle`（`GameHandle`，可选）：临时引用编号（`GameHandle`）：「learner 临时句柄」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformActivitiesApi.resume -->
#### `CcbPlatformActivitiesApi.resume(character_handle)` {#ccbplatformactivitiesapi-resume}

执行「resume」操作。

- **参数**
    - `character_handle`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色临时句柄」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformActivitiesApi.revert_npc_job -->
#### `CcbPlatformActivitiesApi.revert_npc_job(handle)` {#ccbplatformactivitiesapi-revert_npc_job}

执行「revert NPC job」操作。

- **参数**
    - `handle`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「临时句柄」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformActivitiesApi.snapshot -->
#### `CcbPlatformActivitiesApi.snapshot(character)` {#ccbplatformactivitiesapi-snapshot}

读取当前状态快照。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformActivitiesApi.socialize -->
#### `CcbPlatformActivitiesApi.socialize(character_handle, partner_handle, duration)` {#ccbplatformactivitiesapi-socialize}

执行「socialize」操作。

- **参数**
    - `character_handle`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色临时句柄」。
    - `partner_handle`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「partner 临时句柄」。
    - `duration`（`TimeDuration`，**必填**）：时长对象：「时长」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformActivitiesApi.start_training -->
#### `CcbPlatformActivitiesApi.start_training(teacher_handle, trainee_handles, subject_id, duration)` {#ccbplatformactivitiesapi-start_training}

执行「开始 training」操作。

- **参数**
    - `teacher_handle`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「teacher 临时句柄」。
    - `trainee_handles`（`table`，**必填**）：映射配置表：「trainee 句柄」。
    - `subject_id`（`GameId`，**必填**）：强类型游戏 ID：「subject ID」。
    - `duration`（`TimeDuration`，**必填**）：时长对象：「时长」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformActivitiesApi.suspend -->
#### `CcbPlatformActivitiesApi.suspend(character_handle)` {#ccbplatformactivitiesapi-suspend}

执行「suspend」操作。

- **参数**
    - `character_handle`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色临时句柄」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformActivitiesApi.target_practice -->
#### `CcbPlatformActivitiesApi.target_practice(character_handle)` {#ccbplatformactivitiesapi-target_practice}

执行「目标练习」操作。

- **参数**
    - `character_handle`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色临时句柄」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformActivitiesApi.wait_for_npc -->
#### `CcbPlatformActivitiesApi.wait_for_npc(character_handle, npc_handle, duration)` {#ccbplatformactivitiesapi-wait_for_npc}

执行「wait 对应 NPC」操作。

- **参数**
    - `character_handle`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色临时句柄」。
    - `npc_handle`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「NPC 临时句柄」。
    - `duration`（`TimeDuration`，**必填**）：时长对象：「时长」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

### CcbPlatformActivityCancellation

<!-- ccb-lua-class:CcbPlatformActivityCancellation -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18779</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18779) · **继承:** [<code>CcbPlatformActivityMutation</code>](#ccbplatformactivitymutation)

用于描述「平台活动 cancellation」的平台接口或数据结构。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>activity</code> | <code>CcbPlatformCharacterActivitySnapshot</code> | 字段：设置或读取「活动」。 |

### CcbPlatformActivityMutation

<!-- ccb-lua-class:CcbPlatformActivityMutation -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18775</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18775)

用于描述「平台活动突变」的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>changed</code> | <code>boolean</code> | 布尔开关：设置或读取「变更」。 |
| <code>activity</code> | <code>CcbPlatformActivitySnapshot</code> | 字段：设置或读取「活动」。 |

### CcbPlatformActivitySnapshot

<!-- ccb-lua-class:CcbPlatformActivitySnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18757</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18757)

用于描述「平台活动快照」的平台接口或数据结构。

**字段 (11):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>active</code> | <code>boolean</code> | 布尔开关：设置或读取「启用」。 |
| <code>id?</code> | <code>GameId</code> | 唯一标识 ID。 |
| <code>verb</code> | <code>string</code> | 文本或 ID：设置或读取「verb」。 |
| <code>moves_total</code> | <code>integer</code> | 数值配置：设置或读取「耗时总数」。 |
| <code>moves_left</code> | <code>integer</code> | 数值配置：设置或读取「耗时 left」。 |
| <code>interruptible</code> | <code>boolean</code> | 布尔开关：设置或读取「interruptible」。 |
| <code>interruptible_with_keyboard</code> | <code>boolean</code> | 布尔开关：设置或读取「interruptible 带 keyboard」。 |
| <code>auto_resume</code> | <code>boolean</code> | 布尔开关：设置或读取「自动 resume」。 |
| <code>rooted</code> | <code>boolean</code> | 布尔开关：设置或读取「rooted」。 |
| <code>resumable</code> | <code>boolean</code> | 布尔开关：设置或读取「resumable」。 |
| <code>progress</code> | <code>number</code> | 数值配置：设置或读取「进度」。 |

### CcbPlatformBeforInstallsCbmActors

<!-- ccb-lua-class:CcbPlatformBeforInstallsCbmActors -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:12627</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L12627)

用于描述「平台 befor installs cbm 角色」的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>character</code> | <code>GameHandle</code> | 临时引用编号（`GameHandle`）：设置或读取「角色」。 |
| <code>installer</code> | <code>GameHandle</code> | 临时引用编号（`GameHandle`）：设置或读取「installer」。 |

### CcbPlatformBeforInstallsCbmData

<!-- ccb-lua-class:CcbPlatformBeforInstallsCbmData -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:12621</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L12621)

用于描述「平台 befor installs cbm 数据」的平台接口或数据结构。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>character</code> | <code>integer</code> | 数值配置：设置或读取「角色」。 |
| <code>installer</code> | <code>integer</code> | 数值配置：设置或读取「installer」。 |
| <code>bionic</code> | <code>string</code> | 文本或 ID：设置或读取「仿生插件」。 |
| <code>autodoc</code> | <code>boolean</code> | 布尔开关：设置或读取「autodoc」。 |

### CcbPlatformBeforInstallsCbmEvent

<!-- ccb-lua-class:CcbPlatformBeforInstallsCbmEvent -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:12631</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L12631) · **继承:** [<code>CcbPlatformNativeEvent</code>](runtime-and-events.md#ccbplatformnativeevent)

用于描述「平台 befor installs cbm 事件」的平台接口或数据结构。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>type</code> | <code>&#x27;befor_installs_cbm&#x27;</code> | 选项取值：设置或读取「类型」。 |
| <code>data</code> | <code>CcbPlatformBeforInstallsCbmData</code> | 字段：设置或读取「数据」。 |
| <code>actors</code> | <code>CcbPlatformBeforInstallsCbmActors</code> | 字段：设置或读取「角色」。 |

### CcbPlatformBionicSummary

<!-- ccb-lua-class:CcbPlatformBionicSummary -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19735</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19735)

用于描述「平台仿生插件 summary」的平台接口或数据结构。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>installed_count</code> | <code>integer</code> | 数值配置：设置或读取「installed 数量」。 |
| <code>power</code> | <code>UnitValue</code> | 字段：设置或读取「威力」。 |
| <code>maximum_power</code> | <code>UnitValue</code> | 字段：设置或读取「最大威力」。 |
| <code>has_capacity</code> | <code>boolean</code> | 布尔开关：设置或读取「是否拥有容量」。 |

### CcbPlatformBionicsApi

<!-- ccb-lua-class:CcbPlatformBionicsApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19679</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19679) · **继承:** [<code>CcbBionicsApi</code>](#ccbbionicsapi)

与「平台仿生插件」相关的服务接口集合。

**函数与方法 (14):**

<!-- ccb-lua-function:CcbPlatformBionicsApi.activate -->
#### `CcbPlatformBionicsApi.activate(character, uid)` {#ccbplatformbionicsapi-activate}

执行「激活」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `uid`（`integer`，**必填**）：数值配置：「唯一编号」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformBionicsApi.configure -->
#### `CcbPlatformBionicsApi.configure(character, uid, options)` {#ccbplatformbionicsapi-configure}

执行「configure」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `uid`（`integer`，**必填**）：数值配置：「唯一编号」。
    - `options`（`CcbBionicConfigureOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformBionicsApi.deactivate -->
#### `CcbPlatformBionicsApi.deactivate(character, uid)` {#ccbplatformbionicsapi-deactivate}

执行「停用」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `uid`（`integer`，**必填**）：数值配置：「唯一编号」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformBionicsApi.definitions -->
#### `CcbPlatformBionicsApi.definitions(options)` {#ccbplatformbionicsapi-definitions}

执行「定义」操作。

- **参数**
    - `options`（`CcbBionicDefinitionQueryOptions`，可选）：字段：「选项」。
- **返回值**
    - `table`：映射配置表。

<!-- ccb-lua-function:CcbPlatformBionicsApi.get -->
#### `CcbPlatformBionicsApi.get(character, uid)` {#ccbplatformbionicsapi-get}

执行「读取」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `uid`（`integer`，**必填**）：数值配置：「唯一编号」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformBionicsApi.grant -->
#### `CcbPlatformBionicsApi.grant(character, id)` {#ccbplatformbionicsapi-grant}

执行「授予」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `id`（`GameId`，**必填**）：强类型游戏 ID：「ID」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformBionicsApi.install -->
#### `CcbPlatformBionicsApi.install(character, id)` {#ccbplatformbionicsapi-install}

执行「安装」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `id`（`GameId`，**必填**）：强类型游戏 ID：「ID」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformBionicsApi.list -->
#### `CcbPlatformBionicsApi.list(character, limit)` {#ccbplatformbionicsapi-list}

列出当前条目。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `limit`（`integer`，可选）：数值配置：「上限」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformBionicsApi.quote_limb_repairs -->
#### `CcbPlatformBionicsApi.quote_limb_repairs(character)` {#ccbplatformbionicsapi-quote_limb_repairs}

执行「询价 limb repairs」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformBionicsApi.remove -->
#### `CcbPlatformBionicsApi.remove(character, uid)` {#ccbplatformbionicsapi-remove}

执行「移除」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `uid`（`integer`，**必填**）：数值配置：「唯一编号」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformBionicsApi.remove_type -->
#### `CcbPlatformBionicsApi.remove_type(character, id)` {#ccbplatformbionicsapi-remove_type}

移除或清除「类型」。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `id`（`GameId`，**必填**）：强类型游戏 ID：「ID」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformBionicsApi.repair_limbs -->
#### `CcbPlatformBionicsApi.repair_limbs(character)` {#ccbplatformbionicsapi-repair_limbs}

执行「repair limbs」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformBionicsApi.set_power -->
#### `CcbPlatformBionicsApi.set_power(character, power)` {#ccbplatformbionicsapi-set_power}

设置「威力」。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `power`（`UnitValue`，**必填**）：字段：「威力」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformBionicsApi.summary -->
#### `CcbPlatformBionicsApi.summary(character)` {#ccbplatformbionicsapi-summary}

执行「summary」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

### CcbPlatformCharacterActivitySnapshot

<!-- ccb-lua-class:CcbPlatformCharacterActivitySnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18770</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18770) · **继承:** [<code>CcbPlatformActivitySnapshot</code>](#ccbplatformactivitysnapshot)

用于描述「平台角色活动快照」的平台接口或数据结构。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>backlog_size</code> | <code>integer</code> | 数值配置：设置或读取「backlog 大小」。 |
| <code>backlog</code> | <code>CcbPlatformActivitySnapshot[]</code> | 列表数组：设置或读取「backlog」。 |
| <code>backlog_truncated</code> | <code>boolean</code> | 布尔开关：设置或读取「backlog 已截断」。 |

### CcbPlatformCharacterGenderChangedActors

<!-- ccb-lua-class:CcbPlatformCharacterGenderChangedActors -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:12641</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L12641)

用于描述「平台角色 gender 变更角色」的平台接口或数据结构。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>character</code> | <code>GameHandle</code> | 临时引用编号（`GameHandle`）：设置或读取「角色」。 |

### CcbPlatformCharacterGenderChangedData

<!-- ccb-lua-class:CcbPlatformCharacterGenderChangedData -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:12636</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L12636)

用于描述「平台角色 gender 变更数据」的平台接口或数据结构。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>character</code> | <code>integer</code> | 数值配置：设置或读取「角色」。 |
| <code>old_male</code> | <code>boolean</code> | 布尔开关：设置或读取「旧 male」。 |
| <code>new_male</code> | <code>boolean</code> | 布尔开关：设置或读取「新 male」。 |

### CcbPlatformCharacterGenderChangedEvent

<!-- ccb-lua-class:CcbPlatformCharacterGenderChangedEvent -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:12644</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L12644) · **继承:** [<code>CcbPlatformNativeEvent</code>](runtime-and-events.md#ccbplatformnativeevent)

用于描述「平台角色 gender 变更事件」的平台接口或数据结构。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>type</code> | <code>&#x27;character_gender_changed&#x27;</code> | 选项取值：设置或读取「类型」。 |
| <code>data</code> | <code>CcbPlatformCharacterGenderChangedData</code> | 字段：设置或读取「数据」。 |
| <code>actors</code> | <code>CcbPlatformCharacterGenderChangedActors</code> | 字段：设置或读取「角色」。 |

### CcbPlatformEnvironmentQueries

<!-- ccb-lua-class:CcbPlatformEnvironmentQueries -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7612</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7612)

用于描述「平台环境 queries」的平台接口或数据结构。

**函数与方法 (19):**

<!-- ccb-lua-function:CcbPlatformEnvironmentQueries.add_field_area -->
#### `CcbPlatformEnvironmentQueries.add_field_area(position, field_id, options)` {#ccbplatformenvironmentqueries-add_field_area}

添加「场区域」。

- **参数**
    - `position`（`TripointCoord`，**必填**）：三维地图坐标：「坐标」。
    - `field_id`（`string`，**必填**）：文本或 ID：「场 ID」。
    - `options`（`CcbPlatformFieldAreaOptions`，可选）：字段：「选项」。
- **返回值**
    - `integer`：数值配置。

<!-- ccb-lua-function:CcbPlatformEnvironmentQueries.clear_saved_dimension -->
#### `CcbPlatformEnvironmentQueries.clear_saved_dimension(dimension)` {#ccbplatformenvironmentqueries-clear_saved_dimension}

移除或清除「saved 维度」。

- **参数**
    - `dimension`（`string`，**必填**）：文本或 ID：「维度」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformEnvironmentQueries.dimension -->
#### `CcbPlatformEnvironmentQueries.dimension()` {#ccbplatformenvironmentqueries-dimension}

执行「维度」操作。

- **参数**
    - 无需传参
- **返回值**
    - `string`：文本或 ID。

<!-- ccb-lua-function:CcbPlatformEnvironmentQueries.field_exists -->
#### `CcbPlatformEnvironmentQueries.field_exists(position, field_id, alive_only)` {#ccbplatformenvironmentqueries-field_exists}

执行「场是否存在」操作。

- **参数**
    - `position`（`TripointCoord`，**必填**）：三维地图坐标：「坐标」。
    - `field_id`（`string`，**必填**）：文本或 ID：「场 ID」。
    - `alive_only`（`boolean`，可选）：布尔开关：「alive 仅」。
- **返回值**
    - `boolean`：布尔开关。

<!-- ccb-lua-function:CcbPlatformEnvironmentQueries.furniture_has_flag -->
#### `CcbPlatformEnvironmentQueries.furniture_has_flag(position, flag)` {#ccbplatformenvironmentqueries-furniture_has_flag}

执行「家具是否拥有标记」操作。

- **参数**
    - `position`（`TripointCoord`，**必填**）：三维地图坐标：「坐标」。
    - `flag`（`string`，**必填**）：文本或 ID：「标记」。
- **返回值**
    - `boolean`：布尔开关。

<!-- ccb-lua-function:CcbPlatformEnvironmentQueries.furniture_id -->
#### `CcbPlatformEnvironmentQueries.furniture_id(position)` {#ccbplatformenvironmentqueries-furniture_id}

执行「家具 ID」操作。

- **参数**
    - `position`（`TripointCoord`，**必填**）：三维地图坐标：「坐标」。
- **返回值**
    - `string`：文本或 ID。

<!-- ccb-lua-function:CcbPlatformEnvironmentQueries.is_divable -->
#### `CcbPlatformEnvironmentQueries.is_divable(position)` {#ccbplatformenvironmentqueries-is_divable}

检查是否满足「divable」。

- **参数**
    - `position`（`TripointCoord`，**必填**）：三维地图坐标：「坐标」。
- **返回值**
    - `boolean`：布尔开关。

<!-- ccb-lua-function:CcbPlatformEnvironmentQueries.is_indoor_tile -->
#### `CcbPlatformEnvironmentQueries.is_indoor_tile(position)` {#ccbplatformenvironmentqueries-is_indoor_tile}

检查是否满足「indoor 方格」。

- **参数**
    - `position`（`TripointCoord`，**必填**）：三维地图坐标：「坐标」。
- **返回值**
    - `boolean`：布尔开关。

<!-- ccb-lua-function:CcbPlatformEnvironmentQueries.is_night -->
#### `CcbPlatformEnvironmentQueries.is_night()` {#ccbplatformenvironmentqueries-is_night}

检查是否满足「夜晚」。

- **参数**
    - 无需传参
- **返回值**
    - `boolean`：布尔开关。

<!-- ccb-lua-function:CcbPlatformEnvironmentQueries.is_outside -->
#### `CcbPlatformEnvironmentQueries.is_outside(position)` {#ccbplatformenvironmentqueries-is_outside}

检查是否满足「outside」。

- **参数**
    - `position`（`TripointCoord`，**必填**）：三维地图坐标：「坐标」。
- **返回值**
    - `boolean`：布尔开关。

<!-- ccb-lua-function:CcbPlatformEnvironmentQueries.is_passable -->
#### `CcbPlatformEnvironmentQueries.is_passable(position)` {#ccbplatformenvironmentqueries-is_passable}

检查是否满足「passable」。

- **参数**
    - `position`（`TripointCoord`，**必填**）：三维地图坐标：「坐标」。
- **返回值**
    - `boolean`：布尔开关。

<!-- ccb-lua-function:CcbPlatformEnvironmentQueries.line_of_sight -->
#### `CcbPlatformEnvironmentQueries.line_of_sight(from, to, range, with_fields)` {#ccbplatformenvironmentqueries-line_of_sight}

执行「连线的视线」操作。

- **参数**
    - `from`（`TripointCoord`，**必填**）：三维地图坐标：「起始」。
    - `to`（`TripointCoord`，**必填**）：三维地图坐标：「到」。
    - `range`（`number`，**必填**）：数值配置：「范围」。
    - `with_fields`（`boolean`，可选）：布尔开关：「带场」。
- **返回值**
    - `boolean`：布尔开关。

<!-- ccb-lua-function:CcbPlatformEnvironmentQueries.marlossify -->
#### `CcbPlatformEnvironmentQueries.marlossify(position)` {#ccbplatformenvironmentqueries-marlossify}

执行「marlossify」操作。

- **参数**
    - `position`（`TripointCoord`，**必填**）：三维地图坐标：「坐标」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbPlatformEnvironmentQueries.safe_mode_dangerous -->
#### `CcbPlatformEnvironmentQueries.safe_mode_dangerous(direction)` {#ccbplatformenvironmentqueries-safe_mode_dangerous}

执行「安全模式 dangerous」操作。

- **参数**
    - `direction`（`string`，**必填**）：文本或 ID：「方向」。
- **返回值**
    - `boolean`：布尔开关。

<!-- ccb-lua-function:CcbPlatformEnvironmentQueries.set_furniture -->
#### `CcbPlatformEnvironmentQueries.set_furniture(position, furniture_id, radius, square, avoid_creatures)` {#ccbplatformenvironmentqueries-set_furniture}

设置「家具」。

- **参数**
    - `position`（`TripointCoord`，**必填**）：三维地图坐标：「坐标」。
    - `furniture_id`（`string`，**必填**）：文本或 ID：「家具 ID」。
    - `radius`（`number`，可选）：数值配置：「半径」。
    - `square`（`boolean`，可选）：布尔开关：「方格」。
    - `avoid_creatures`（`boolean`，可选）：布尔开关：「avoid 生物」。
- **返回值**
    - `integer`：数值配置。

<!-- ccb-lua-function:CcbPlatformEnvironmentQueries.set_terrain -->
#### `CcbPlatformEnvironmentQueries.set_terrain(position, terrain_id, radius, square, avoid_creatures)` {#ccbplatformenvironmentqueries-set_terrain}

设置「地形」。

- **参数**
    - `position`（`TripointCoord`，**必填**）：三维地图坐标：「坐标」。
    - `terrain_id`（`string`，**必填**）：文本或 ID：「地形 ID」。
    - `radius`（`number`，可选）：数值配置：「半径」。
    - `square`（`boolean`，可选）：布尔开关：「方格」。
    - `avoid_creatures`（`boolean`，可选）：布尔开关：「avoid 生物」。
- **返回值**
    - `integer`：数值配置。

<!-- ccb-lua-function:CcbPlatformEnvironmentQueries.set_trap_area -->
#### `CcbPlatformEnvironmentQueries.set_trap_area(position, trap_id, radius, square)` {#ccbplatformenvironmentqueries-set_trap_area}

设置「陷阱区域」。

- **参数**
    - `position`（`TripointCoord`，**必填**）：三维地图坐标：「坐标」。
    - `trap_id`（`string`，**必填**）：文本或 ID：「陷阱 ID」。
    - `radius`（`number`，可选）：数值配置：「半径」。
    - `square`（`boolean`，可选）：布尔开关：「方格」。
- **返回值**
    - `integer`：数值配置。

<!-- ccb-lua-function:CcbPlatformEnvironmentQueries.terrain_has_flag -->
#### `CcbPlatformEnvironmentQueries.terrain_has_flag(position, flag)` {#ccbplatformenvironmentqueries-terrain_has_flag}

执行「地形是否拥有标记」操作。

- **参数**
    - `position`（`TripointCoord`，**必填**）：三维地图坐标：「坐标」。
    - `flag`（`string`，**必填**）：文本或 ID：「标记」。
- **返回值**
    - `boolean`：布尔开关。

<!-- ccb-lua-function:CcbPlatformEnvironmentQueries.terrain_id -->
#### `CcbPlatformEnvironmentQueries.terrain_id(position)` {#ccbplatformenvironmentqueries-terrain_id}

执行「地形 ID」操作。

- **参数**
    - `position`（`TripointCoord`，**必填**）：三维地图坐标：「坐标」。
- **返回值**
    - `string`：文本或 ID。

### CcbPlatformFieldAreaOptions

<!-- ccb-lua-class:CcbPlatformFieldAreaOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:20275</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20275)

用于描述「平台场区域选项」的平台接口或数据结构。

**字段 (7):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>radius?</code> | <code>number</code> | 数值配置（可选）：设置或读取「半径」。 |
| <code>intensity?</code> | <code>number</code> | 数值配置（可选）：设置或读取「强度」。 |
| <code>age?</code> | <code>TimeDuration</code> | 时长对象（可选）：设置或读取「年龄」。 |
| <code>square?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「方格」。 |
| <code>outdoor_only?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「outdoor 仅」。 |
| <code>indoor_only?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「indoor 仅」。 |
| <code>hit_player?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「hit 玩家」。 |

### CcbPlatformGameplayApi

<!-- ccb-lua-class:CcbPlatformGameplayApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:20317</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20317)

与「平台 gameplay」相关的服务接口集合。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>strings</code> | <code>CcbPlatformStringPredicates</code> | 字段：设置或读取「strings」。 |
| <code>mods</code> | <code>CcbPlatformModQueries</code> | 字段：设置或读取「Mod」。 |
| <code>environment</code> | <code>CcbPlatformEnvironmentQueries</code> | 字段：设置或读取「环境」。 |
| <code>options</code> | <code>CcbPlatformGameplayOptionsApi</code> | 字段：设置或读取「选项」。 |

### CcbPlatformGameplayOptionsApi

<!-- ccb-lua-class:CcbPlatformGameplayOptionsApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7631</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7631)

与「平台 gameplay 选项」相关的服务接口集合。

**函数与方法 (5):**

<!-- ccb-lua-function:CcbPlatformGameplayOptionsApi.get -->
#### `CcbPlatformGameplayOptionsApi.get(id)` {#ccbplatformgameplayoptionsapi-get}

执行「读取」操作。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `CcbGameplayOptionSnapshot?`：字段。

<!-- ccb-lua-function:CcbPlatformGameplayOptionsApi.get_number -->
#### `CcbPlatformGameplayOptionsApi.get_number(id)` {#ccbplatformgameplayoptionsapi-get_number}

读取「数值」。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `number`：数值配置。

<!-- ccb-lua-function:CcbPlatformGameplayOptionsApi.get_string -->
#### `CcbPlatformGameplayOptionsApi.get_string(id)` {#ccbplatformgameplayoptionsapi-get_string}

读取「字符串」。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `string`：文本或 ID。

<!-- ccb-lua-function:CcbPlatformGameplayOptionsApi.has -->
#### `CcbPlatformGameplayOptionsApi.has(id)` {#ccbplatformgameplayoptionsapi-has}

执行「是否拥有」操作。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `boolean`：布尔开关。

<!-- ccb-lua-function:CcbPlatformGameplayOptionsApi.value -->
#### `CcbPlatformGameplayOptionsApi.value(id)` {#ccbplatformgameplayoptionsapi-value}

执行「值」操作。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `string?`：字段。

### CcbPlatformInteractionApi

<!-- ccb-lua-class:CcbPlatformInteractionApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:13464</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13464)

与「平台交互」相关的服务接口集合。

**函数与方法 (4):**

<!-- ccb-lua-function:CcbPlatformInteractionApi.choose -->
#### `CcbPlatformInteractionApi.choose(entries, options)` {#ccbplatforminteractionapi-choose}

执行「选择」操作。

- **参数**
    - `entries`（`CcbPlatformInteractionChoice[]`，**必填**）：列表数组：「条目」。
    - `options`（`CcbPlatformInteractionChoiceOptions`，可选）：字段：「选项」。
- **返回值**
    - `CcbPlatformInteractionChoiceResult`：字段。

<!-- ccb-lua-function:CcbPlatformInteractionApi.confirm -->
#### `CcbPlatformInteractionApi.confirm(message)` {#ccbplatforminteractionapi-confirm}

执行「确认」操作。

- **参数**
    - `message`（`string`，**必填**）：文本或 ID：「消息」。
- **返回值**
    - `boolean`：布尔开关。

<!-- ccb-lua-function:CcbPlatformInteractionApi.input_number -->
#### `CcbPlatformInteractionApi.input_number(description, default_value)` {#ccbplatforminteractionapi-input_number}

执行「输入数值」操作。

- **参数**
    - `description`（`string`，**必填**）：文本或 ID：「说明」。
    - `default_value`（`integer`，**必填**）：数值配置：「默认值」。
- **返回值**
    - `PlatformInteractionNumberInputResult`：字段。

<!-- ccb-lua-function:CcbPlatformInteractionApi.input_text -->
#### `CcbPlatformInteractionApi.input_text(title, options)` {#ccbplatforminteractionapi-input_text}

执行「输入文本」操作。

- **参数**
    - `title`（`string|fun():string`，**必填**）：选项取值：「标题」。
    - `options`（`PlatformInteractionTextInputOptions`，可选）：字段：「选项」。
- **返回值**
    - `PlatformInteractionTextInputResult`：字段。

### CcbPlatformInteractionChoice

<!-- ccb-lua-class:CcbPlatformInteractionChoice -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:13467</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13467)

用于描述「平台交互选项」的平台接口或数据结构。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>label</code> | <code>string</code> | 界面上显示的按钮或选项文字。 |
| <code>description?</code> | <code>string</code> | 可读说明文字。 |
| <code>enabled?</code> | <code>boolean</code> | 是否启用。 |
| <code>hotkey?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「hotkey」。 |

### CcbPlatformInteractionChoiceOptions

<!-- ccb-lua-class:CcbPlatformInteractionChoiceOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:13474</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13474)

用于描述「平台交互选项」的平台接口或数据结构。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>title?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「标题」。 |
| <code>allow_cancel?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「允许取消」。 |
| <code>highlight_disabled?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「highlight 已禁用」。 |
| <code>show_descriptions?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「show descriptions」。 |

### CcbPlatformInteractionChoiceResult

<!-- ccb-lua-class:CcbPlatformInteractionChoiceResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:13480</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13480)

用于描述「平台交互选项结果」的平台接口或数据结构。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>accepted</code> | <code>boolean</code> | 布尔开关：设置或读取「accepted」。 |
| <code>cancelled</code> | <code>boolean</code> | 布尔开关：设置或读取「cancelled」。 |
| <code>index?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「索引」。 |
| <code>id?</code> | <code>string</code> | 唯一标识 ID。 |

### CcbPlatformInventoryApi

<!-- ccb-lua-class:CcbPlatformInventoryApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18689</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18689) · **继承:** [<code>CcbInventoryApi</code>](#ccbinventoryapi)

与「平台背包」相关的服务接口集合。

**函数与方法 (2):**

<!-- ccb-lua-function:CcbPlatformInventoryApi.is_wearing -->
#### `CcbPlatformInventoryApi.is_wearing(character, item)` {#ccbplatforminventoryapi-is_wearing}

检查是否满足「wearing」。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `item`（`GameId`，**必填**）：强类型游戏 ID：「物品」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformInventoryApi.wielded -->
#### `CcbPlatformInventoryApi.wielded(character)` {#ccbplatforminventoryapi-wielded}

执行「手持的」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

### CcbPlatformLoreApi

<!-- ccb-lua-class:CcbPlatformLoreApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7648</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7648)

与「平台背景故事」相关的服务接口集合。

**函数与方法 (3):**

<!-- ccb-lua-function:CcbPlatformLoreApi.known_snippets -->
#### `CcbPlatformLoreApi.known_snippets()` {#ccbplatformloreapi-known_snippets}

执行「已知文本片段」操作。

- **参数**
    - 无需传参
- **返回值**
    - `any`：字段。

<!-- ccb-lua-function:CcbPlatformLoreApi.knows_snippet -->
#### `CcbPlatformLoreApi.knows_snippet(id)` {#ccbplatformloreapi-knows_snippet}

执行「knows 文本片段」操作。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `any`：字段。

<!-- ccb-lua-function:CcbPlatformLoreApi.remember_snippet -->
#### `CcbPlatformLoreApi.remember_snippet(id)` {#ccbplatformloreapi-remember_snippet}

执行「remember 文本片段」操作。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `boolean`：布尔开关。

### CcbPlatformMapgenRegistrationOptions

<!-- ccb-lua-class:CcbPlatformMapgenRegistrationOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:13851</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13851)

用于描述「平台地图生成 registration 选项」的平台接口或数据结构。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>terrain_ids?</code> | <code>string[]</code> | 列表数组（可选）：设置或读取「地形ID 列表」。 |
| <code>z_min?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「z 最小」。 |
| <code>z_max?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「z 最大」。 |

### CcbPlatformMartialArtsApi

<!-- ccb-lua-class:CcbPlatformMartialArtsApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19973</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19973) · **继承:** [<code>CcbMartialArtsApi</code>](#ccbmartialartsapi)

与「平台武术 arts」相关的服务接口集合。

**函数与方法 (15):**

<!-- ccb-lua-function:CcbPlatformMartialArtsApi.definition -->
#### `CcbPlatformMartialArtsApi.definition(id)` {#ccbplatformmartialartsapi-definition}

执行「定义」操作。

- **参数**
    - `id`（`GameId`，**必填**）：强类型游戏 ID：「ID」。
- **返回值**
    - `table`：映射配置表。

<!-- ccb-lua-function:CcbPlatformMartialArtsApi.definitions -->
#### `CcbPlatformMartialArtsApi.definitions(options)` {#ccbplatformmartialartsapi-definitions}

执行「定义」操作。

- **参数**
    - `options`（`CcbMartialArtQueryOptions`，可选）：字段：「选项」。
- **返回值**
    - `table`：映射配置表。

<!-- ccb-lua-function:CcbPlatformMartialArtsApi.forget -->
#### `CcbPlatformMartialArtsApi.forget(character, id)` {#ccbplatformmartialartsapi-forget}

执行「遗忘」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `id`（`GameId`，**必填**）：强类型游戏 ID：「ID」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformMartialArtsApi.get -->
#### `CcbPlatformMartialArtsApi.get(character, id)` {#ccbplatformmartialartsapi-get}

执行「读取」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `id`（`GameId`，**必填**）：强类型游戏 ID：「ID」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformMartialArtsApi.learn -->
#### `CcbPlatformMartialArtsApi.learn(character, id)` {#ccbplatformmartialartsapi-learn}

执行「学习」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `id`（`GameId`，**必填**）：强类型游戏 ID：「ID」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformMartialArtsApi.list -->
#### `CcbPlatformMartialArtsApi.list(character, options)` {#ccbplatformmartialartsapi-list}

列出当前条目。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `options`（`CcbMartialArtStateQueryOptions`，可选）：字段：「选项」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformMartialArtsApi.remove -->
#### `CcbPlatformMartialArtsApi.remove(character, id)` {#ccbplatformmartialartsapi-remove}

执行「移除」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `id`（`GameId`，**必填**）：强类型游戏 ID：「ID」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformMartialArtsApi.select -->
#### `CcbPlatformMartialArtsApi.select(character, id)` {#ccbplatformmartialartsapi-select}

执行「select」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `id`（`GameId`，**必填**）：强类型游戏 ID：「ID」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformMartialArtsApi.set_hands_free -->
#### `CcbPlatformMartialArtsApi.set_hands_free(character, keep_hands_free)` {#ccbplatformmartialartsapi-set_hands_free}

设置「hands free」。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `keep_hands_free`（`boolean`，**必填**）：布尔开关：「keep hands free」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformMartialArtsApi.technique_definition -->
#### `CcbPlatformMartialArtsApi.technique_definition(id)` {#ccbplatformmartialartsapi-technique_definition}

执行「招式定义」操作。

- **参数**
    - `id`（`GameId`，**必填**）：强类型游戏 ID：「ID」。
- **返回值**
    - `CcbTechniqueDefinitionSnapshot`：字段。

<!-- ccb-lua-function:CcbPlatformMartialArtsApi.technique_definitions -->
#### `CcbPlatformMartialArtsApi.technique_definitions(options)` {#ccbplatformmartialartsapi-technique_definitions}

执行「招式定义」操作。

- **参数**
    - `options`（`CcbMartialArtQueryOptions`，可选）：字段：「选项」。
- **返回值**
    - `table`：映射配置表。

<!-- ccb-lua-function:CcbPlatformMartialArtsApi.technique_description -->
#### `CcbPlatformMartialArtsApi.technique_description(id)` {#ccbplatformmartialartsapi-technique_description}

执行「招式说明」操作。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `string`：文本或 ID。

<!-- ccb-lua-function:CcbPlatformMartialArtsApi.technique_name -->
#### `CcbPlatformMartialArtsApi.technique_name(id)` {#ccbplatformmartialartsapi-technique_name}

执行「招式名称」操作。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `string`：文本或 ID。

<!-- ccb-lua-function:CcbPlatformMartialArtsApi.technique_state -->
#### `CcbPlatformMartialArtsApi.technique_state(character, id)` {#ccbplatformmartialartsapi-technique_state}

执行「招式状态」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `id`（`GameId`，**必填**）：强类型游戏 ID：「ID」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformMartialArtsApi.trigger -->
#### `CcbPlatformMartialArtsApi.trigger(character, trigger)` {#ccbplatformmartialartsapi-trigger}

执行「触发」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `trigger`（`string`，**必填**）：文本或 ID：「触发」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

### CcbPlatformMessagesApi

<!-- ccb-lua-class:CcbPlatformMessagesApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7668</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7668)

与「平台消息」相关的服务接口集合。

**函数与方法 (4):**

<!-- ccb-lua-function:CcbPlatformMessagesApi.add -->
#### `CcbPlatformMessagesApi.add(message, type)` {#ccbplatformmessagesapi-add}

执行「添加」操作。

- **参数**
    - `message`（`string`，**必填**）：文本或 ID：「消息」。
    - `type`（`CcbPlatformMessageType`，可选）：字段：「类型」。
- **返回值**
    - `boolean`：布尔开关。

<!-- ccb-lua-function:CcbPlatformMessagesApi.add_from_outdoors -->
#### `CcbPlatformMessagesApi.add_from_outdoors(message, type)` {#ccbplatformmessagesapi-add_from_outdoors}

添加「起始 outdoors」。

- **参数**
    - `message`（`string`，**必填**）：文本或 ID：「消息」。
    - `type`（`CcbPlatformMessageType`，可选）：字段：「类型」。
- **返回值**
    - `any`：字段。

<!-- ccb-lua-function:CcbPlatformMessagesApi.add_if_audible -->
#### `CcbPlatformMessagesApi.add_if_audible(message, type)` {#ccbplatformmessagesapi-add_if_audible}

添加「如果 audible」。

- **参数**
    - `message`（`string`，**必填**）：文本或 ID：「消息」。
    - `type`（`CcbPlatformMessageType`，可选）：字段：「类型」。
- **返回值**
    - `any`：字段。

<!-- ccb-lua-function:CcbPlatformMessagesApi.recent -->
#### `CcbPlatformMessagesApi.recent(limit)` {#ccbplatformmessagesapi-recent}

执行「recent」操作。

- **参数**
    - `limit`（`integer`，可选）：数值配置：「上限」。
- **返回值**
    - `table`：映射配置表。

### CcbPlatformModQueries

<!-- ccb-lua-class:CcbPlatformModQueries -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16581</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16581)

用于描述「平台 Mod queries」的平台接口或数据结构。

**函数与方法 (3):**

<!-- ccb-lua-function:CcbPlatformModQueries.is_active_in_world -->
#### `CcbPlatformModQueries.is_active_in_world(mod_id)` {#ccbplatformmodqueries-is_active_in_world}

检查是否满足「启用内世界」。

- **参数**
    - `mod_id`（`string`，**必填**）：文本或 ID：「Mod ID」。
- **返回值**
    - `boolean`：布尔开关。

<!-- ccb-lua-function:CcbPlatformModQueries.is_loaded -->
#### `CcbPlatformModQueries.is_loaded(mod_id)` {#ccbplatformmodqueries-is_loaded}

检查是否满足「已加载」。

- **参数**
    - `mod_id`（`string`，**必填**）：文本或 ID：「Mod ID」。
- **返回值**
    - `boolean`：布尔开关。

<!-- ccb-lua-function:CcbPlatformModQueries.load_order -->
#### `CcbPlatformModQueries.load_order(id)` {#ccbplatformmodqueries-load_order}

执行「加载顺序」操作。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `any`：字段。

### CcbPlatformMoraleApi

<!-- ccb-lua-class:CcbPlatformMoraleApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:20075</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20075)

与「平台士气」相关的服务接口集合。

**函数与方法 (2):**

<!-- ccb-lua-function:CcbPlatformMoraleApi.add -->
#### `CcbPlatformMoraleApi.add(character, id, bonus, max_bonus, options)` {#ccbplatformmoraleapi-add}

执行「添加」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `id`（`GameId`，**必填**）：强类型游戏 ID：「ID」。
    - `bonus`（`integer`，**必填**）：数值配置：「加成」。
    - `max_bonus`（`integer`，**必填**）：数值配置：「最大加成」。
    - `options`（`CcbPlatformMoraleOptions`，可选）：字段：「选项」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformMoraleApi.remove -->
#### `CcbPlatformMoraleApi.remove(character, id)` {#ccbplatformmoraleapi-remove}

执行「移除」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `id`（`GameId`，**必填**）：强类型游戏 ID：「ID」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

### CcbPlatformMoraleOptions

<!-- ccb-lua-class:CcbPlatformMoraleOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:20070</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20070)

用于描述「平台士气选项」的平台接口或数据结构。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>duration?</code> | <code>TimeDuration</code> | 时长对象（可选）：设置或读取「时长」。 |
| <code>decay_start?</code> | <code>TimeDuration</code> | 时长对象（可选）：设置或读取「decay 开始」。 |
| <code>capped?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「capped」。 |

### CcbPlatformProgressionApi

<!-- ccb-lua-class:CcbPlatformProgressionApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:20111</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20111)

与「平台进度」相关的服务接口集合。

**函数与方法 (1):**

<!-- ccb-lua-function:CcbPlatformProgressionApi.grant_random_missing -->
#### `CcbPlatformProgressionApi.grant_random_missing(character, kind, ids)` {#ccbplatformprogressionapi-grant_random_missing}

执行「授予随机 missing」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `kind`（`CcbProgressionKind`，**必填**）：字段：「类型」。
    - `ids`（`GameId[]`，**必填**）：列表数组：「ID 列表」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

### CcbPlatformRandomApi

<!-- ccb-lua-class:CcbPlatformRandomApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:20101</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20101) · **继承:** [<code>CcbRandomApi</code>](#ccbrandomapi)

与「平台随机」相关的服务接口集合。

**函数与方法 (10):**

<!-- ccb-lua-function:CcbPlatformRandomApi.chance -->
#### `CcbPlatformRandomApi.chance(numerator, denominator)` {#ccbplatformrandomapi-chance}

执行「概率」操作。

- **参数**
    - `numerator`（`integer`，**必填**）：数值配置：「numerator」。
    - `denominator`（`integer`，**必填**）：数值配置：「denominator」。
- **返回值**
    - `boolean`：布尔开关。

<!-- ccb-lua-function:CcbPlatformRandomApi.contested -->
#### `CcbPlatformRandomApi.contested(check, difficulty, die_size)` {#ccbplatformrandomapi-contested}

执行「contested」操作。

- **参数**
    - `check`（`number`，**必填**）：数值配置：「检查」。
    - `difficulty`（`number`，**必填**）：数值配置：「难度」。
    - `die_size`（`integer`，可选）：数值配置：「死亡大小」。
- **返回值**
    - `boolean`：布尔开关。

<!-- ccb-lua-function:CcbPlatformRandomApi.int -->
#### `CcbPlatformRandomApi.int(minimum, maximum)` {#ccbplatformrandomapi-int}

执行「int」操作。

- **参数**
    - `minimum`（`integer`，**必填**）：数值配置：「最小」。
    - `maximum`（`integer`，**必填**）：数值配置：「最大」。
- **返回值**
    - `integer`：数值配置。

<!-- ccb-lua-function:CcbPlatformRandomApi.native_float -->
#### `CcbPlatformRandomApi.native_float(minimum, maximum)` {#ccbplatformrandomapi-native_float}

执行「原生 float」操作。

- **参数**
    - `minimum`（`number`，**必填**）：数值配置：「最小」。
    - `maximum`（`number`，**必填**）：数值配置：「最大」。
- **返回值**
    - `number`：数值配置。

<!-- ccb-lua-function:CcbPlatformRandomApi.native_int -->
#### `CcbPlatformRandomApi.native_int(minimum, maximum)` {#ccbplatformrandomapi-native_int}

执行「原生 int」操作。

- **参数**
    - `minimum`（`integer`，**必填**）：数值配置：「最小」。
    - `maximum`（`integer`，**必填**）：数值配置：「最大」。
- **返回值**
    - `integer`：数值配置。

<!-- ccb-lua-function:CcbPlatformRandomApi.native_probability -->
#### `CcbPlatformRandomApi.native_probability(numerator, denominator)` {#ccbplatformrandomapi-native_probability}

执行「原生 probability」操作。

- **参数**
    - `numerator`（`number`，**必填**）：数值配置：「numerator」。
    - `denominator`（`number`，**必填**）：数值配置：「denominator」。
- **返回值**
    - `boolean`：布尔开关。

<!-- ccb-lua-function:CcbPlatformRandomApi.one_in -->
#### `CcbPlatformRandomApi.one_in(denominator)` {#ccbplatformrandomapi-one_in}

执行「one 内」操作。

- **参数**
    - `denominator`（`number`，**必填**）：数值配置：「denominator」。
- **返回值**
    - `boolean`：布尔开关。

<!-- ccb-lua-function:CcbPlatformRandomApi.probability -->
#### `CcbPlatformRandomApi.probability(numerator, denominator)` {#ccbplatformrandomapi-probability}

执行「probability」操作。

- **参数**
    - `numerator`（`number`，**必填**）：数值配置：「numerator」。
    - `denominator`（`number`，**必填**）：数值配置：「denominator」。
- **返回值**
    - `boolean`：布尔开关。

<!-- ccb-lua-function:CcbPlatformRandomApi.sample_integers -->
#### `CcbPlatformRandomApi.sample_integers(minimum, maximum, count, with_replacement)` {#ccbplatformrandomapi-sample_integers}

执行「抽样 integers」操作。

- **参数**
    - `minimum`（`integer`，**必填**）：数值配置：「最小」。
    - `maximum`（`integer`，**必填**）：数值配置：「最大」。
    - `count`（`integer`，**必填**）：数值配置：「数量」。
    - `with_replacement`（`boolean`，可选）：布尔开关：「带 replacement」。
- **返回值**
    - `integer[]`：列表数组。

<!-- ccb-lua-function:CcbPlatformRandomApi.weighted_index -->
#### `CcbPlatformRandomApi.weighted_index(weights)` {#ccbplatformrandomapi-weighted_index}

执行「weighted 索引」操作。

- **参数**
    - `weights`（`integer[]`，**必填**）：列表数组：「weights」。
- **返回值**
    - `integer|nil`：选项取值。

### CcbPlatformRecipeCategoryForget

<!-- ccb-lua-class:CcbPlatformRecipeCategoryForget -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19880</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19880)

用于描述「平台配方分类遗忘」的平台接口或数据结构。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>changed</code> | <code>boolean</code> | 布尔开关：设置或读取「变更」。 |
| <code>forgotten_count</code> | <code>integer</code> | 数值配置：设置或读取「forgotten 数量」。 |
| <code>known_before</code> | <code>integer</code> | 数值配置：设置或读取「已知之前」。 |
| <code>known_after</code> | <code>integer</code> | 数值配置：设置或读取「已知之后」。 |
| <code>category</code> | <code>GameId</code> | 强类型游戏 ID：设置或读取「分类」。 |
| <code>subcategory?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「子分类」。 |

### CcbPlatformRecipesApi

<!-- ccb-lua-class:CcbPlatformRecipesApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19812</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19812) · **继承:** [<code>CcbRecipesApi</code>](#ccbrecipesapi)

与「平台配方」相关的服务接口集合。

**函数与方法 (11):**

<!-- ccb-lua-function:CcbPlatformRecipesApi.all -->
#### `CcbPlatformRecipesApi.all(character, options)` {#ccbplatformrecipesapi-all}

执行「all」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `options`（`CcbRecipeQueryOptions`，可选）：字段：「选项」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformRecipesApi.by_flag -->
#### `CcbPlatformRecipesApi.by_flag(flag, character, options)` {#ccbplatformrecipesapi-by_flag}

执行「按标记」操作。

- **参数**
    - `flag`（`string`，**必填**）：文本或 ID：「标记」。
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `options`（`CcbRecipeQueryOptions`，可选）：字段：「选项」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformRecipesApi.by_skill -->
#### `CcbPlatformRecipesApi.by_skill(skill, character, options)` {#ccbplatformrecipesapi-by_skill}

执行「按技能」操作。

- **参数**
    - `skill`（`GameId`，**必填**）：强类型游戏 ID：「技能」。
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `options`（`CcbRecipeQueryOptions`，可选）：字段：「选项」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformRecipesApi.forget -->
#### `CcbPlatformRecipesApi.forget(character, id)` {#ccbplatformrecipesapi-forget}

执行「遗忘」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `id`（`GameId`，**必填**）：强类型游戏 ID：「ID」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformRecipesApi.forget_category -->
#### `CcbPlatformRecipesApi.forget_category(character, category, subcategory)` {#ccbplatformrecipesapi-forget_category}

执行「遗忘分类」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `category`（`GameId`，**必填**）：强类型游戏 ID：「分类」。
    - `subcategory`（`string`，可选）：文本或 ID：「子分类」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformRecipesApi.get -->
#### `CcbPlatformRecipesApi.get(character, id, batch)` {#ccbplatformrecipesapi-get}

执行「读取」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `id`（`GameId`，**必填**）：强类型游戏 ID：「ID」。
    - `batch`（`integer`，可选）：数值配置：「批量」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformRecipesApi.has_flag -->
#### `CcbPlatformRecipesApi.has_flag(id, flag)` {#ccbplatformrecipesapi-has_flag}

判断是否拥有或存在「标记」。

- **参数**
    - `id`（`GameId`，**必填**）：强类型游戏 ID：「ID」。
    - `flag`（`string`，**必填**）：文本或 ID：「标记」。
- **返回值**
    - `boolean`：布尔开关。

<!-- ccb-lua-function:CcbPlatformRecipesApi.knows -->
#### `CcbPlatformRecipesApi.knows(character, id)` {#ccbplatformrecipesapi-knows}

执行「knows」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `id`（`GameId`，**必填**）：强类型游戏 ID：「ID」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformRecipesApi.learn -->
#### `CcbPlatformRecipesApi.learn(character, id)` {#ccbplatformrecipesapi-learn}

执行「学习」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `id`（`GameId`，**必填**）：强类型游戏 ID：「ID」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformRecipesApi.limits -->
#### `CcbPlatformRecipesApi.limits()` {#ccbplatformrecipesapi-limits}

执行「上限」操作。

- **参数**
    - 无需传参
- **返回值**
    - `table`：映射配置表。

<!-- ccb-lua-function:CcbPlatformRecipesApi.list -->
#### `CcbPlatformRecipesApi.list(character, options)` {#ccbplatformrecipesapi-list}

列出当前条目。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `options`（`CcbRecipeQueryOptions`，可选）：字段：「选项」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

### CcbPlatformSnippetsApi

<!-- ccb-lua-class:CcbPlatformSnippetsApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7752</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7752)

与「平台文本片段」相关的服务接口集合。

**函数与方法 (9):**

<!-- ccb-lua-function:CcbPlatformSnippetsApi.expand -->
#### `CcbPlatformSnippetsApi.expand(text)` {#ccbplatformsnippetsapi-expand}

执行「展开」操作。

- **参数**
    - `text`（`string`，**必填**）：文本或 ID：「文本」。
- **返回值**
    - `any`：字段。

<!-- ccb-lua-function:CcbPlatformSnippetsApi.get -->
#### `CcbPlatformSnippetsApi.get(id)` {#ccbplatformsnippetsapi-get}

执行「读取」操作。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `any`：字段。

<!-- ccb-lua-function:CcbPlatformSnippetsApi.has -->
#### `CcbPlatformSnippetsApi.has(id)` {#ccbplatformsnippetsapi-has}

执行「是否拥有」操作。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `any`：字段。

<!-- ccb-lua-function:CcbPlatformSnippetsApi.has_category -->
#### `CcbPlatformSnippetsApi.has_category(category)` {#ccbplatformsnippetsapi-has_category}

判断是否拥有或存在「分类」。

- **参数**
    - `category`（`string`，**必填**）：文本或 ID：「分类」。
- **返回值**
    - `any`：字段。

<!-- ccb-lua-function:CcbPlatformSnippetsApi.native_expand -->
#### `CcbPlatformSnippetsApi.native_expand(text)` {#ccbplatformsnippetsapi-native_expand}

执行「原生展开」操作。

- **参数**
    - `text`（`string`，**必填**）：文本或 ID：「文本」。
- **返回值**
    - `string`：文本或 ID。

<!-- ccb-lua-function:CcbPlatformSnippetsApi.native_random -->
#### `CcbPlatformSnippetsApi.native_random(category)` {#ccbplatformsnippetsapi-native_random}

执行「原生随机」操作。

- **参数**
    - `category`（`string`，**必填**）：文本或 ID：「分类」。
- **返回值**
    - `string|nil`：选项取值。

<!-- ccb-lua-function:CcbPlatformSnippetsApi.native_random_id -->
#### `CcbPlatformSnippetsApi.native_random_id(category)` {#ccbplatformsnippetsapi-native_random_id}

执行「原生随机 ID」操作。

- **参数**
    - `category`（`string`，**必填**）：文本或 ID：「分类」。
- **返回值**
    - `string`：文本或 ID。

<!-- ccb-lua-function:CcbPlatformSnippetsApi.random -->
#### `CcbPlatformSnippetsApi.random(category)` {#ccbplatformsnippetsapi-random}

执行「随机」操作。

- **参数**
    - `category`（`string`，**必填**）：文本或 ID：「分类」。
- **返回值**
    - `any`：字段。

<!-- ccb-lua-function:CcbPlatformSnippetsApi.random_named -->
#### `CcbPlatformSnippetsApi.random_named(category)` {#ccbplatformsnippetsapi-random_named}

执行「随机 named」操作。

- **参数**
    - `category`（`string`，**必填**）：文本或 ID：「分类」。
- **返回值**
    - `any`：字段。

### CcbPlatformSoundApi

<!-- ccb-lua-class:CcbPlatformSoundApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7712</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7712)

与「平台音效」相关的服务接口集合。

**函数与方法 (6):**

<!-- ccb-lua-function:CcbPlatformSoundApi.channels -->
#### `CcbPlatformSoundApi.channels()` {#ccbplatformsoundapi-channels}

执行「channels」操作。

- **参数**
    - 无需传参
- **返回值**
    - `string[]`：列表数组。

<!-- ccb-lua-function:CcbPlatformSoundApi.emit -->
#### `CcbPlatformSoundApi.emit(position, volume, category, description, ambient, id, variant)` {#ccbplatformsoundapi-emit}

执行「释放」操作。

- **参数**
    - `position`（`TripointCoord`，**必填**）：三维地图坐标：「坐标」。
    - `volume`（`integer`，**必填**）：数值配置：「体积」。
    - `category`（`CcbPlatformSoundCategory`，**必填**）：字段：「分类」。
    - `description`（`string`，**必填**）：文本或 ID：「说明」。
    - `ambient`（`boolean`，可选）：布尔开关：「ambient」。
    - `id`（`string`，可选）：文本或 ID：「ID」。
    - `variant`（`string`，可选）：文本或 ID：「variant」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbPlatformSoundApi.play -->
#### `CcbPlatformSoundApi.play(id, variant, volume, options)` {#ccbplatformsoundapi-play}

执行「播放」操作。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
    - `variant`（`string`，**必填**）：文本或 ID：「variant」。
    - `volume`（`integer`，**必填**）：数值配置：「体积」。
    - `options`（`CcbSoundPlayOptions`，可选）：字段：「选项」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbPlatformSoundApi.play_ambient -->
#### `CcbPlatformSoundApi.play_ambient(id, variant, volume, options)` {#ccbplatformsoundapi-play_ambient}

执行「播放 ambient」操作。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
    - `variant`（`string`，**必填**）：文本或 ID：「variant」。
    - `volume`（`integer`，**必填**）：数值配置：「体积」。
    - `options`（`CcbSoundAmbientOptions`，可选）：字段：「选项」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbPlatformSoundApi.play_from_outdoors -->
#### `CcbPlatformSoundApi.play_from_outdoors(id, variant, volume)` {#ccbplatformsoundapi-play_from_outdoors}

执行「播放起始 outdoors」操作。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
    - `variant`（`string`，**必填**）：文本或 ID：「variant」。
    - `volume`（`integer`，可选）：数值配置：「体积」。
- **返回值**
    - `boolean`：布尔开关。

<!-- ccb-lua-function:CcbPlatformSoundApi.play_if_audible -->
#### `CcbPlatformSoundApi.play_if_audible(id, variant, volume, native_direction)` {#ccbplatformsoundapi-play_if_audible}

执行「播放如果 audible」操作。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
    - `variant`（`string`，**必填**）：文本或 ID：「variant」。
    - `volume`（`integer`，可选）：数值配置：「体积」。
    - `native_direction`（`boolean`，可选）：布尔开关：「原生方向」。
- **返回值**
    - `boolean`：布尔开关。

### CcbPlatformStringPredicates

<!-- ccb-lua-class:CcbPlatformStringPredicates -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:20187</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20187)

用于描述「平台字符串条件」的平台接口或数据结构。

**函数与方法 (2):**

<!-- ccb-lua-function:CcbPlatformStringPredicates.all_equal -->
#### `CcbPlatformStringPredicates.all_equal(values)` {#ccbplatformstringpredicates-all_equal}

执行「all equal」操作。

- **参数**
    - `values`（`string[]`，**必填**）：列表数组：「数值」。
- **返回值**
    - `boolean`：布尔开关。

<!-- ccb-lua-function:CcbPlatformStringPredicates.any_equal -->
#### `CcbPlatformStringPredicates.any_equal(values)` {#ccbplatformstringpredicates-any_equal}

执行「any equal」操作。

- **参数**
    - `values`（`string[]`，**必填**）：列表数组：「数值」。
- **返回值**
    - `boolean`：布尔开关。

### CcbPlatformTextApi

<!-- ccb-lua-class:CcbPlatformTextApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7787</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7787)

与「平台文本」相关的服务接口集合。

**函数与方法 (1):**

<!-- ccb-lua-function:CcbPlatformTextApi.expand_for -->
#### `CcbPlatformTextApi.expand_for(text, speaker_handle, interlocutor_handle, item_id, context, fallback_to_avatar)` {#ccbplatformtextapi-expand_for}

执行「展开对应」操作。

- **参数**
    - `text`（`string`，**必填**）：文本或 ID：「文本」。
    - `speaker_handle`（`GameHandle`，可选）：临时引用编号（`GameHandle`）：「说话方临时句柄」。
    - `interlocutor_handle`（`GameHandle`，可选）：临时引用编号（`GameHandle`）：「对话 NPC临时句柄」。
    - `item_id`（`string`，可选）：文本或 ID：「物品 ID」。
    - `context`（`table<string,any>`，可选）：映射配置表：「上下文」。
    - `fallback_to_avatar`（`boolean`，可选）：布尔开关：「默认值到主角」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

### CcbPlatformTilesetApi

<!-- ccb-lua-class:CcbPlatformTilesetApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7797</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7797)

与「平台贴图集」相关的服务接口集合。

**函数与方法 (2):**

<!-- ccb-lua-function:CcbPlatformTilesetApi.limits -->
#### `CcbPlatformTilesetApi.limits()` {#ccbplatformtilesetapi-limits}

执行「上限」操作。

- **参数**
    - 无需传参
- **返回值**
    - `any`：字段。

<!-- ccb-lua-function:CcbPlatformTilesetApi.register -->
#### `CcbPlatformTilesetApi.register(descriptor)` {#ccbplatformtilesetapi-register}

执行「注册」操作。

- **参数**
    - `descriptor`（`table`，**必填**）：映射配置表：「描述表」。
- **返回值**
    - `any`：字段。

### CcbPlatformWoundMutation

<!-- ccb-lua-class:CcbPlatformWoundMutation -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18812</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18812)

用于描述「平台伤口突变」的平台接口或数据结构。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>changed</code> | <code>boolean</code> | 布尔开关：设置或读取「变更」。 |
| <code>before</code> | <code>CcbPlatformWoundSnapshot[]</code> | 列表数组：设置或读取「之前」。 |
| <code>after</code> | <code>CcbPlatformWoundSnapshot[]</code> | 列表数组：设置或读取「之后」。 |

### CcbPlatformWoundSnapshot

<!-- ccb-lua-class:CcbPlatformWoundSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18804</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18804)

用于描述「平台伤口快照」的平台接口或数据结构。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>GameId</code> | 唯一标识 ID。 |
| <code>base_pain</code> | <code>integer</code> | 数值配置：设置或读取「基础疼痛」。 |
| <code>current_pain</code> | <code>integer</code> | 数值配置：设置或读取「当前疼痛」。 |
| <code>healing_time</code> | <code>TimeDuration</code> | 时长对象：设置或读取「治疗时间」。 |
| <code>healing_progress</code> | <code>TimeDuration</code> | 时长对象：设置或读取「治疗进度」。 |
| <code>healing_fraction</code> | <code>number</code> | 数值配置：设置或读取「治疗 fraction」。 |

### CcbPlatformWoundsApi

<!-- ccb-lua-class:CcbPlatformWoundsApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18817</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18817)

与「平台伤口」相关的服务接口集合。

**函数与方法 (11):**

<!-- ccb-lua-function:CcbPlatformWoundsApi.add -->
#### `CcbPlatformWoundsApi.add(character, body_part, wound)` {#ccbplatformwoundsapi-add}

执行「添加」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `body_part`（`GameId`，**必填**）：强类型游戏 ID：「身体部件」。
    - `wound`（`GameId`，**必填**）：强类型游戏 ID：「伤口」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformWoundsApi.add_unbounded -->
#### `CcbPlatformWoundsApi.add_unbounded(character, body_part, wound)` {#ccbplatformwoundsapi-add_unbounded}

添加「unbounded」。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `body_part`（`GameId`，**必填**）：强类型游戏 ID：「身体部件」。
    - `wound`（`GameId`，**必填**）：强类型游戏 ID：「伤口」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformWoundsApi.count -->
#### `CcbPlatformWoundsApi.count(character, wound, body_part)` {#ccbplatformwoundsapi-count}

执行「数量」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `wound`（`GameId`，**必填**）：强类型游戏 ID：「伤口」。
    - `body_part`（`GameId`，可选）：强类型游戏 ID：「身体部件」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformWoundsApi.record_last_damage -->
#### `CcbPlatformWoundsApi.record_last_damage(character, body_part, amount, pain)` {#ccbplatformwoundsapi-record_last_damage}

执行「记录最后伤害」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `body_part`（`GameId`，**必填**）：强类型游戏 ID：「身体部件」。
    - `amount`（`integer`，**必填**）：数值配置：「数量」。
    - `pain`（`integer`，可选）：数值配置：「疼痛」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformWoundsApi.remove -->
#### `CcbPlatformWoundsApi.remove(character, body_part, wound)` {#ccbplatformwoundsapi-remove}

执行「移除」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `body_part`（`GameId`，**必填**）：强类型游戏 ID：「身体部件」。
    - `wound`（`GameId`，**必填**）：强类型游戏 ID：「伤口」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformWoundsApi.remove_all_direct -->
#### `CcbPlatformWoundsApi.remove_all_direct(character, body_part, wound)` {#ccbplatformwoundsapi-remove_all_direct}

移除或清除「all direct」。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `body_part`（`GameId`，**必填**）：强类型游戏 ID：「身体部件」。
    - `wound`（`GameId`，**必填**）：强类型游戏 ID：「伤口」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformWoundsApi.remove_all_parts -->
#### `CcbPlatformWoundsApi.remove_all_parts(character, wound, body_part)` {#ccbplatformwoundsapi-remove_all_parts}

移除或清除「all 部件」。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `wound`（`GameId`，**必填**）：强类型游戏 ID：「伤口」。
    - `body_part`（`GameId`，可选）：强类型游戏 ID：「身体部件」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformWoundsApi.restore_thermal_snapshot -->
#### `CcbPlatformWoundsApi.restore_thermal_snapshot(character, slot, options)` {#ccbplatformwoundsapi-restore_thermal_snapshot}

读取「restore 热损伤」快照。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `slot`（`string`，**必填**）：文本或 ID：「槽位」。
    - `options`（`CcbThermalSnapshotRestoreOptions`，可选）：字段：「选项」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformWoundsApi.revert_last_damage -->
#### `CcbPlatformWoundsApi.revert_last_damage(character, revert)` {#ccbplatformwoundsapi-revert_last_damage}

执行「revert 最后伤害」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `revert`（`boolean`，**必填**）：布尔开关：「revert」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformWoundsApi.save_thermal_snapshot -->
#### `CcbPlatformWoundsApi.save_thermal_snapshot(character, slot, include_hp)` {#ccbplatformwoundsapi-save_thermal_snapshot}

读取「保存热损伤」快照。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `slot`（`string`，**必填**）：文本或 ID：「槽位」。
    - `include_hp`（`boolean`，可选）：布尔开关：「include 生命值」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformWoundsApi.snapshot -->
#### `CcbPlatformWoundsApi.snapshot(character, body_part)` {#ccbplatformwoundsapi-snapshot}

读取当前状态快照。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `body_part`（`GameId`，**必填**）：强类型游戏 ID：「身体部件」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

### CcbProficienciesApi

<!-- ccb-lua-class:CcbProficienciesApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19432</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19432)

与「专长」相关的服务接口集合。

**函数与方法 (12):**

<!-- ccb-lua-function:CcbProficienciesApi.categories -->
#### `CcbProficienciesApi.categories(options)` {#ccbproficienciesapi-categories}

执行「分类」操作。

- **参数**
    - `options`（`CcbProficiencyQueryOptions`，可选）：字段：「选项」。
- **返回值**
    - `table`：映射配置表。

<!-- ccb-lua-function:CcbProficienciesApi.category -->
#### `CcbProficienciesApi.category(id)` {#ccbproficienciesapi-category}

执行「分类」操作。

- **参数**
    - `id`（`GameId`，**必填**）：强类型游戏 ID：「ID」。
- **返回值**
    - `table`：映射配置表。

<!-- ccb-lua-function:CcbProficienciesApi.definition -->
#### `CcbProficienciesApi.definition(id)` {#ccbproficienciesapi-definition}

执行「定义」操作。

- **参数**
    - `id`（`GameId`，**必填**）：强类型游戏 ID：「ID」。
- **返回值**
    - `table`：映射配置表。

<!-- ccb-lua-function:CcbProficienciesApi.definitions -->
#### `CcbProficienciesApi.definitions(options)` {#ccbproficienciesapi-definitions}

执行「定义」操作。

- **参数**
    - `options`（`CcbProficiencyQueryOptions`，可选）：字段：「选项」。
- **返回值**
    - `table`：映射配置表。

<!-- ccb-lua-function:CcbProficienciesApi.get -->
#### `CcbProficienciesApi.get(character, id)` {#ccbproficienciesapi-get}

执行「读取」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `id`（`GameId`，**必填**）：强类型游戏 ID：「ID」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbProficienciesApi.grant -->
#### `CcbProficienciesApi.grant(character, id, options)` {#ccbproficienciesapi-grant}

执行「授予」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `id`（`GameId`，**必填**）：强类型游戏 ID：「ID」。
    - `options`（`CcbProficiencyGrantOptions`，可选）：字段：「选项」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbProficienciesApi.has_id_text -->
#### `CcbProficienciesApi.has_id_text(character, id_text)` {#ccbproficienciesapi-has_id_text}

判断是否拥有或存在「ID 文本」。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `id_text`（`string`，**必填**）：文本或 ID：「ID 文本」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbProficienciesApi.list -->
#### `CcbProficienciesApi.list(character, options)` {#ccbproficienciesapi-list}

列出当前条目。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `options`（`CcbProficiencyStateOptions`，可选）：字段：「选项」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbProficienciesApi.practice -->
#### `CcbProficienciesApi.practice(character, id, amount)` {#ccbproficienciesapi-practice}

执行「练习」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `id`（`GameId`，**必填**）：强类型游戏 ID：「ID」。
    - `amount`（`TimeDuration`，**必填**）：时长对象：「数量」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbProficienciesApi.remove -->
#### `CcbProficienciesApi.remove(character, id)` {#ccbproficienciesapi-remove}

执行「移除」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `id`（`GameId`，**必填**）：强类型游戏 ID：「ID」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbProficienciesApi.set_practiced_time -->
#### `CcbProficienciesApi.set_practiced_time(character, id, progress)` {#ccbproficienciesapi-set_practiced_time}

设置「practiced 时间」。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `id`（`GameId`，**必填**）：强类型游戏 ID：「ID」。
    - `progress`（`TimeDuration`，**必填**）：时长对象：「进度」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbProficienciesApi.set_progress -->
#### `CcbProficienciesApi.set_progress(character, id, progress)` {#ccbproficienciesapi-set_progress}

设置「进度」。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `id`（`GameId`，**必填**）：强类型游戏 ID：「ID」。
    - `progress`（`TimeDuration`，**必填**）：时长对象：「进度」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

### CcbProficiencyGrantOptions

<!-- ccb-lua-class:CcbProficiencyGrantOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19429</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19429)

用于描述「专长授予选项」的平台接口或数据结构。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>ignore_requirements?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「ignore 材料需求」。 |

### CcbProficiencyQueryOptions

<!-- ccb-lua-class:CcbProficiencyQueryOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19417</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19417)

用于描述「专长查询选项」的平台接口或数据结构。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「偏移」。 |
| <code>limit?</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>query?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「查询」。 |

### CcbProficiencyStateOptions

<!-- ccb-lua-class:CcbProficiencyStateOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19422</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19422)

用于描述「专长状态选项」的平台接口或数据结构。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「偏移」。 |
| <code>limit?</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>include_known?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「include 已知」。 |
| <code>include_learning?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「include learning」。 |
| <code>include_unstarted?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「include unstarted」。 |

### CcbProgressionGrantMissingResult

<!-- ccb-lua-class:CcbProgressionGrantMissingResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:20106</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20106)

用于描述「进度授予 missing 结果」的平台接口或数据结构。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>granted</code> | <code>boolean</code> | 布尔开关：设置或读取「granted」。 |
| <code>id?</code> | <code>GameId</code> | 唯一标识 ID。 |
| <code>name?</code> | <code>string</code> | 显示名称（或稳定名称）。 |

### CcbRandomApi

<!-- ccb-lua-class:CcbRandomApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:20093</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20093)

基于确定性种子的随机数工具，保证回放和联机结果一致。

**函数与方法 (1):**

<!-- ccb-lua-function:CcbRandomApi.real -->
#### `CcbRandomApi.real(minimum, maximum)` {#ccbrandomapi-real}

在 `[minimum, maximum)` 区间内生成一个确定性随机小数。

- **参数**
    - `minimum`（`number`，**必填**）：下界。
    - `maximum`（`number`，**必填**）：上界。
- **返回值**
    - 返回随机小数。

### CcbRecipePage

<!-- ccb-lua-class:CcbRecipePage -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19769</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19769)

用于描述「配方分页」的平台接口或数据结构。

**字段 (7):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>items</code> | <code>table</code> | 当前页返回的结果数组。 |
| <code>total</code> | <code>integer</code> | 匹配条件的总条目数。 |
| <code>offset</code> | <code>integer</code> | 数值配置：设置或读取「偏移」。 |
| <code>limit</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>returned</code> | <code>integer</code> | 当前这一页实际返回的条目数。 |
| <code>has_more</code> | <code>boolean</code> | 布尔开关：设置或读取「是否拥有 more」。 |
| <code>batch</code> | <code>integer</code> | 数值配置：设置或读取「批量」。 |

### CcbRecipeQueryOptions

<!-- ccb-lua-class:CcbRecipeQueryOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19758</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19758)

用于描述「配方查询选项」的平台接口或数据结构。

**字段 (9):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「偏移」。 |
| <code>limit?</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>batch?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「批量」。 |
| <code>include_obsolete?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「include obsolete」。 |
| <code>known?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「已知」。 |
| <code>craftable?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「craftable」。 |
| <code>skill?</code> | <code>GameId</code> | 强类型游戏 ID（可选）：设置或读取「技能」。 |
| <code>result?</code> | <code>GameId</code> | 强类型游戏 ID（可选）：设置或读取「结果」。 |
| <code>flag?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「标记」。 |

### CcbRecipesApi

<!-- ccb-lua-class:CcbRecipesApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19783</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19783)

与「配方」相关的服务接口集合。

### CcbRegistryApi

<!-- ccb-lua-class:CcbRegistryApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:20863</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20863)

与「注册表」相关的服务接口集合。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>definitions</code> | <code>CcbRegistryDefinitionsApi</code> | 字段：设置或读取「定义」。 |

**函数与方法 (5):**

<!-- ccb-lua-function:CcbRegistryApi.get -->
#### `CcbRegistryApi.get(kind, id)` {#ccbregistryapi-get}

执行「读取」操作。

- **参数**
    - `kind`（`string`，**必填**）：文本或 ID：「类型」。
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `CcbRegistryRawSnapshot?`：字段。

<!-- ccb-lua-function:CcbRegistryApi.kinds -->
#### `CcbRegistryApi.kinds()` {#ccbregistryapi-kinds}

执行「类型列表」操作。

- **参数**
    - 无需传参
- **返回值**
    - `string[]`：列表数组。

<!-- ccb-lua-function:CcbRegistryApi.list -->
#### `CcbRegistryApi.list(kind, options)` {#ccbregistryapi-list}

列出当前条目。

- **参数**
    - `kind`（`string`，**必填**）：文本或 ID：「类型」。
    - `options`（`CcbRegistryQuery`，可选）：字段：「选项」。
- **返回值**
    - `table`：映射配置表。

<!-- ccb-lua-function:CcbRegistryApi.monster_default_faction -->
#### `CcbRegistryApi.monster_default_faction(id)` {#ccbregistryapi-monster_default_faction}

执行「怪物默认派系」操作。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `string`：文本或 ID。

<!-- ccb-lua-function:CcbRegistryApi.revision -->
#### `CcbRegistryApi.revision()` {#ccbregistryapi-revision}

执行「版本号」操作。

- **参数**
    - 无需传参
- **返回值**
    - `integer`：数值配置。

### CcbRegistryDefinitionsApi

<!-- ccb-lua-class:CcbRegistryDefinitionsApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:20837</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20837)

与「注册表定义」相关的服务接口集合。

**函数与方法 (6):**

<!-- ccb-lua-function:CcbRegistryDefinitionsApi.describe -->
#### `CcbRegistryDefinitionsApi.describe(kind)` {#ccbregistrydefinitionsapi-describe}

执行「describe」操作。

- **参数**
    - `kind`（`string`，**必填**）：文本或 ID：「类型」。
- **返回值**
    - `table`：映射配置表。

<!-- ccb-lua-function:CcbRegistryDefinitionsApi.exists -->
#### `CcbRegistryDefinitionsApi.exists(id)` {#ccbregistrydefinitionsapi-exists}

执行「是否存在」操作。

- **参数**
    - `id`（`GameId`，**必填**）：强类型游戏 ID：「ID」。
- **返回值**
    - `boolean`：布尔开关。

<!-- ccb-lua-function:CcbRegistryDefinitionsApi.get -->
#### `CcbRegistryDefinitionsApi.get(id)` {#ccbregistrydefinitionsapi-get}

执行「读取」操作。

- **参数**
    - `id`（`GameId`，**必填**）：强类型游戏 ID：「ID」。
- **返回值**
    - `CcbRegistryTypedSnapshot?`：字段。

<!-- ccb-lua-function:CcbRegistryDefinitionsApi.kinds -->
#### `CcbRegistryDefinitionsApi.kinds()` {#ccbregistrydefinitionsapi-kinds}

执行「类型列表」操作。

- **参数**
    - 无需传参
- **返回值**
    - `string[]`：列表数组。

<!-- ccb-lua-function:CcbRegistryDefinitionsApi.list -->
#### `CcbRegistryDefinitionsApi.list(kind, options)` {#ccbregistrydefinitionsapi-list}

列出当前条目。

- **参数**
    - `kind`（`string`，**必填**）：文本或 ID：「类型」。
    - `options`（`CcbRegistryQuery`，可选）：字段：「选项」。
- **返回值**
    - `table`：映射配置表。

<!-- ccb-lua-function:CcbRegistryDefinitionsApi.revision -->
#### `CcbRegistryDefinitionsApi.revision()` {#ccbregistrydefinitionsapi-revision}

执行「版本号」操作。

- **参数**
    - 无需传参
- **返回值**
    - `integer`：数值配置。

### CcbRegistryQuery

<!-- ccb-lua-class:CcbRegistryQuery -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:20816</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20816)

用于描述「注册表查询」的平台接口或数据结构。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「偏移」。 |
| <code>limit?</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>query?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「查询」。 |
| <code>details?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「details」。 |
| <code>order?</code> | <code>&quot;id&quot;&#124;&quot;native&quot;</code> | 选项取值（可选）：设置或读取「顺序」。 |

### CcbRegistryRawSnapshot

<!-- ccb-lua-class:CcbRegistryRawSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:20828</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20828) · **继承:** [<code>CcbRegistrySnapshot</code>](#ccbregistrysnapshot)

用于描述「注册表 raw 快照」的平台接口或数据结构。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

### CcbRegistrySnapshot

<!-- ccb-lua-class:CcbRegistrySnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:20823</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20823)

用于描述「注册表快照」的平台接口或数据结构。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>kind</code> | <code>string</code> | 文本或 ID：设置或读取「类型」。 |
| <code>name?</code> | <code>string</code> | 显示名称（或稳定名称）。 |
| <code>book_skill?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「书籍技能」。 |

### CcbRegistryTypedSnapshot

<!-- ccb-lua-class:CcbRegistryTypedSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:20831</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20831) · **继承:** [<code>CcbRegistrySnapshot</code>](#ccbregistrysnapshot)

用于描述「注册表 typed 快照」的平台接口或数据结构。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>GameId</code> | 唯一标识 ID。 |
| <code>value</code> | <code>string</code> | 操作成功时返回的具体结果数据。 |
| <code>valid</code> | <code>true</code> | 字段：设置或读取「是否有效」。 |
| <code>detail_level</code> | <code>&quot;snapshot&quot;&#124;&quot;identity&quot;</code> | 选项取值：设置或读取「detail 等级」。 |

### CcbRelocationApi

<!-- ccb-lua-class:CcbRelocationApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15364</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15364)

与「relocation」相关的服务接口集合。

**函数与方法 (12):**

<!-- ccb-lua-function:CcbRelocationApi.clear_dimension -->
#### `CcbRelocationApi.clear_dimension(dimension)` {#ccbrelocationapi-clear_dimension}

移除或清除「维度」。

- **参数**
    - `dimension`（`string`，**必填**）：文本或 ID：「维度」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbRelocationApi.item_at -->
#### `CcbRelocationApi.item_at(item, position)` {#ccbrelocationapi-item_at}

执行「物品 at」操作。

- **参数**
    - `item`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「物品」。
    - `position`（`TripointCoord`，**必填**）：三维地图坐标：「坐标」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbRelocationApi.local_at -->
#### `CcbRelocationApi.local_at(position)` {#ccbrelocationapi-local_at}

执行「局部 at」操作。

- **参数**
    - `position`（`TripointCoord`，**必填**）：三维地图坐标：「坐标」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbRelocationApi.move -->
#### `CcbRelocationApi.move(entity, target, options)` {#ccbrelocationapi-move}

执行「移动」操作。

- **参数**
    - `entity`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「实体」。
    - `target`（`MapTileToken`，**必填**）：字段：「目标」。
    - `options`（`CcbRelocationMoveOptions`，可选）：字段：「选项」。
- **返回值**
    - `CcbRelocationMoveResult`：字段。

<!-- ccb-lua-function:CcbRelocationApi.set_position -->
#### `CcbRelocationApi.set_position(creature, position)` {#ccbrelocationapi-set_position}

设置「坐标」。

- **参数**
    - `creature`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「生物」。
    - `position`（`TripointCoord`，**必填**）：三维地图坐标：「坐标」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbRelocationApi.teleport_avatar -->
#### `CcbRelocationApi.teleport_avatar(avatar, position, options)` {#ccbrelocationapi-teleport_avatar}

执行「teleport 主角」操作。

- **参数**
    - `avatar`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「主角」。
    - `position`（`TripointCoord`，**必填**）：三维地图坐标：「坐标」。
    - `options`（`CcbAvatarTeleportOptions`，可选）：字段：「选项」。
- **返回值**
    - `CcbAvatarTeleportResult`：字段。

<!-- ccb-lua-function:CcbRelocationApi.teleport_character -->
#### `CcbRelocationApi.teleport_character(character, position, options)` {#ccbrelocationapi-teleport_character}

执行「teleport 角色」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `position`（`TripointCoord`，**必填**）：三维地图坐标：「坐标」。
    - `options`（`CcbCharacterTeleportOptions`，可选）：字段：「选项」。
- **返回值**
    - `CcbCharacterTeleportResult`：字段。

<!-- ccb-lua-function:CcbRelocationApi.teleport_creature -->
#### `CcbRelocationApi.teleport_creature(creature, position, options)` {#ccbrelocationapi-teleport_creature}

执行「teleport 生物」操作。

- **参数**
    - `creature`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「生物」。
    - `position`（`TripointCoord`，**必填**）：三维地图坐标：「坐标」。
    - `options`（`CcbAvatarTeleportOptions`，可选）：字段：「选项」。
- **返回值**
    - `CcbCreatureTeleportResult`：字段。

<!-- ccb-lua-function:CcbRelocationApi.teleport_deceased_avatar -->
#### `CcbRelocationApi.teleport_deceased_avatar(position, options)` {#ccbrelocationapi-teleport_deceased_avatar}

执行「teleport deceased 主角」操作。

- **参数**
    - `position`（`TripointCoord`，**必填**）：三维地图坐标：「坐标」。
    - `options`（`CcbAvatarTeleportOptions`，可选）：字段：「选项」。
- **返回值**
    - `boolean`：布尔开关。

<!-- ccb-lua-function:CcbRelocationApi.teleport_item -->
#### `CcbRelocationApi.teleport_item(item, position)` {#ccbrelocationapi-teleport_item}

执行「teleport 物品」操作。

- **参数**
    - `item`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「物品」。
    - `position`（`TripointCoord`，**必填**）：三维地图坐标：「坐标」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbRelocationApi.travel_to_dimension -->
#### `CcbRelocationApi.travel_to_dimension(dimension, options)` {#ccbrelocationapi-travel_to_dimension}

执行「travel 到维度」操作。

- **参数**
    - `dimension`（`string`，**必填**）：文本或 ID：「维度」。
    - `options`（`CcbRelocationDimensionTravelOptions`，可选）：字段：「选项」。
- **返回值**
    - `CcbRelocationDimensionTravelResult`：字段。

<!-- ccb-lua-function:CcbRelocationApi.travel_to_omt -->
#### `CcbRelocationApi.travel_to_omt(avatar, target, options)` {#ccbrelocationapi-travel_to_omt}

执行「travel 到 omt」操作。

- **参数**
    - `avatar`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「主角」。
    - `target`（`OvermapTileToken`，**必填**）：字段：「目标」。
    - `options`（`CcbRelocationMoveOptions`，可选）：字段：「选项」。
- **返回值**
    - `CcbRelocationMoveResult`：字段。

### CcbRelocationDimensionTravelOptions

<!-- ccb-lua-class:CcbRelocationDimensionTravelOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15327</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15327)

用于描述「relocation 维度 travel 选项」的平台接口或数据结构。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>npc_travel_radius?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「NPC travel 半径」。 |
| <code>npc_travel_filter?</code> | <code>&#x27;all&#x27;&#124;&#x27;follower&#x27;&#124;&#x27;enemy&#x27;&#124;&#x27;none&#x27;</code> | 选项取值（可选）：设置或读取「NPC travel 筛选」。 |
| <code>item_travel_radius?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「物品 travel 半径」。 |
| <code>take_vehicle?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「take 载具」。 |

### CcbRelocationDimensionTravelResult

<!-- ccb-lua-class:CcbRelocationDimensionTravelResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15343</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15343) · **继承:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

用于描述「relocation 维度 travel 结果」的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>value?</code> | <code>CcbRelocationDimensionTravelValue</code> | 操作成功时返回的具体结果数据。 |
| <code>error?</code> | <code>CcbPlatformResultError</code> | 操作失败时的错误信息表（含 `code` 和 `message`）。 |

### CcbRelocationDimensionTravelValue

<!-- ccb-lua-class:CcbRelocationDimensionTravelValue -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15333</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15333)

用于描述「relocation 维度 travel 值」的平台接口或数据结构。

**字段 (8):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>accepted</code> | <code>boolean</code> | 布尔开关：设置或读取「accepted」。 |
| <code>changed</code> | <code>boolean</code> | 布尔开关：设置或读取「变更」。 |
| <code>before</code> | <code>string</code> | 文本或 ID：设置或读取「之前」。 |
| <code>after</code> | <code>string</code> | 文本或 ID：设置或读取「之后」。 |
| <code>npc_travellers?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「NPC travellers」。 |
| <code>items?</code> | <code>integer</code> | 当前页返回的结果数组。 |
| <code>vehicle?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「载具」。 |
| <code>reason?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「原因」。 |

### CcbRelocationMoveOptions

<!-- ccb-lua-class:CcbRelocationMoveOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15313</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15313)

用于描述「relocation 移动选项」的平台接口或数据结构。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>strict?</code> | <code>true</code> | 字段（可选）：设置或读取「strict」。 |

### CcbRelocationMoveResult

<!-- ccb-lua-class:CcbRelocationMoveResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15323</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15323) · **继承:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

用于描述「relocation 移动结果」的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>value?</code> | <code>CcbRelocationMoveValue</code> | 操作成功时返回的具体结果数据。 |
| <code>error?</code> | <code>CcbPlatformResultError</code> | 操作失败时的错误信息表（含 `code` 和 `message`）。 |

### CcbRelocationMoveValue

<!-- ccb-lua-class:CcbRelocationMoveValue -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15316</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15316)

用于描述「relocation 移动值」的平台接口或数据结构。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>changed</code> | <code>boolean</code> | 布尔开关：设置或读取「变更」。 |
| <code>scope</code> | <code>&#x27;monster&#x27;&#124;&#x27;avatar&#x27;&#124;&#x27;npc&#x27;&#124;&#x27;vehicle&#x27;</code> | 选项取值：设置或读取「作用域」。 |
| <code>handle</code> | <code>GameHandle</code> | 临时引用编号（`GameHandle`）：设置或读取「临时句柄」。 |
| <code>position</code> | <code>TripointCoord</code> | 三维地图坐标：设置或读取「坐标」。 |
| <code>overmap_terrain</code> | <code>TripointCoord</code> | 三维地图坐标：设置或读取「大地图地形」。 |

### CcbRequirementQueryOptions

<!-- ccb-lua-class:CcbRequirementQueryOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19778</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19778)

用于描述「材料需求查询选项」的平台接口或数据结构。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「偏移」。 |
| <code>limit?</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>batch?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「批量」。 |

### CcbRequirementsApi

<!-- ccb-lua-class:CcbRequirementsApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19806</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19806)

与「材料需求」相关的服务接口集合。

**函数与方法 (4):**

<!-- ccb-lua-function:CcbRequirementsApi.for_recipe -->
#### `CcbRequirementsApi.for_recipe(character, id, batch)` {#ccbrequirementsapi-for_recipe}

执行「对应配方」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `id`（`GameId`，**必填**）：强类型游戏 ID：「ID」。
    - `batch`（`integer`，可选）：数值配置：「批量」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbRequirementsApi.get -->
#### `CcbRequirementsApi.get(character, id, batch)` {#ccbrequirementsapi-get}

执行「读取」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
    - `batch`（`integer`，可选）：数值配置：「批量」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbRequirementsApi.limits -->
#### `CcbRequirementsApi.limits()` {#ccbrequirementsapi-limits}

执行「上限」操作。

- **参数**
    - 无需传参
- **返回值**
    - `table`：映射配置表。

<!-- ccb-lua-function:CcbRequirementsApi.list -->
#### `CcbRequirementsApi.list(character, options)` {#ccbrequirementsapi-list}

列出当前条目。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `options`（`CcbRequirementQueryOptions`，可选）：字段：「选项」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

### CcbSafetyApi

<!-- ccb-lua-class:CcbSafetyApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16335</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16335)

与「安全」相关的服务接口集合。

**函数与方法 (1):**

<!-- ccb-lua-function:CcbSafetyApi.snapshot -->
#### `CcbSafetyApi.snapshot()` {#ccbsafetyapi-snapshot}

读取当前状态快照。

- **参数**
    - 无需传参
- **返回值**
    - `table`：映射配置表。

### CcbSellingOffer

<!-- ccb-lua-class:CcbSellingOffer -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18659</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18659)

用于描述「selling 提供」的平台接口或数据结构。

**字段 (7):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>source_holder</code> | <code>CcbTradeQuoteHolder</code> | 字段：设置或读取「来源持有者」。 |
| <code>item</code> | <code>GameHandle</code> | 临时引用编号（`GameHandle`）：设置或读取「物品」。 |
| <code>item_name</code> | <code>string</code> | 文本或 ID：设置或读取「物品名称」。 |
| <code>quantity</code> | <code>integer</code> | 数值配置：设置或读取「数量」。 |
| <code>price</code> | <code>number</code> | 数值配置：设置或读取「价格」。 |
| <code>count</code> | <code>integer</code> | 数值配置：设置或读取「数量」。 |
| <code>charges</code> | <code>integer</code> | 数值配置：设置或读取「充能次数」。 |

### CcbSerdeApi

<!-- ccb-lua-class:CcbSerdeApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16341</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16341)

与「序列化」相关的服务接口集合。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>format</code> | <code>string</code> | 文本或 ID：设置或读取「格式化」。 |
| <code>version</code> | <code>integer</code> | 数值配置：设置或读取「版本」。 |
| <code>max_bytes</code> | <code>integer</code> | 数值配置：设置或读取「最大 bytes」。 |
| <code>max_depth</code> | <code>integer</code> | 数值配置：设置或读取「最大深度」。 |
| <code>max_nodes</code> | <code>integer</code> | 数值配置：设置或读取「最大 nodes」。 |
| <code>max_table_entries</code> | <code>integer</code> | 数值配置：设置或读取「最大表条目」。 |

**函数与方法 (3):**

<!-- ccb-lua-function:CcbSerdeApi.decode -->
#### `CcbSerdeApi.decode(input)` {#ccbserdeapi-decode}

执行「decode」操作。

- **参数**
    - `input`（`string`，**必填**）：文本或 ID：「输入」。
- **返回值**
    - `CcbLuaValue`：字段。

<!-- ccb-lua-function:CcbSerdeApi.encode -->
#### `CcbSerdeApi.encode(value)` {#ccbserdeapi-encode}

执行「编码」操作。

- **参数**
    - `value`（`CcbLuaValue`，**必填**）：字段：「值」。
- **返回值**
    - `string`：文本或 ID。

<!-- ccb-lua-function:CcbSerdeApi.types -->
#### `CcbSerdeApi.types()` {#ccbserdeapi-types}

执行「类型」操作。

- **参数**
    - 无需传参
- **返回值**
    - `string[]`：列表数组。

### CcbSkillPracticeOptions

<!-- ccb-lua-class:CcbSkillPracticeOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18960</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18960)

用于描述「技能练习选项」的平台接口或数据结构。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>cap?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「cap」。 |
| <code>practical?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「practical」。 |
| <code>allow_multilevel?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「允许 multilevel」。 |
| <code>exercise_percent?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「exercise percent」。 |
| <code>exercise_raw?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「exercise raw」。 |

### CcbSkillQueryOptions

<!-- ccb-lua-class:CcbSkillQueryOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18953</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18953)

用于描述「技能查询选项」的平台接口或数据结构。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「偏移」。 |
| <code>limit?</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>query?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「查询」。 |
| <code>include_obsolete?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「include obsolete」。 |
| <code>include_contextual?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「include contextual」。 |

### CcbSkillSetOptions

<!-- ccb-lua-class:CcbSkillSetOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18947</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18947)

用于描述「技能设置选项」的平台接口或数据结构。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>practical?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「practical」。 |
| <code>knowledge?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「knowledge」。 |
| <code>exercise_percent?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「exercise percent」。 |
| <code>exercise_raw?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「exercise raw」。 |

### CcbSkillState

<!-- ccb-lua-class:CcbSkillState -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18940</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18940)

用于描述「技能状态」的平台接口或数据结构。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>practical</code> | <code>integer</code> | 数值配置：设置或读取「practical」。 |
| <code>practical_effective</code> | <code>integer</code> | 数值配置：设置或读取「practical effective」。 |
| <code>practical_exercise_percent</code> | <code>integer</code> | 数值配置：设置或读取「practical exercise percent」。 |
| <code>practical_exercise_raw</code> | <code>integer</code> | 数值配置：设置或读取「practical exercise raw」。 |
| <code>knowledge</code> | <code>integer</code> | 数值配置：设置或读取「knowledge」。 |

### CcbSkillsApi

<!-- ccb-lua-class:CcbSkillsApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18967</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18967)

与「技能」相关的服务接口集合。

**函数与方法 (10):**

<!-- ccb-lua-function:CcbSkillsApi.definition -->
#### `CcbSkillsApi.definition(id)` {#ccbskillsapi-definition}

执行「定义」操作。

- **参数**
    - `id`（`GameId`，**必填**）：强类型游戏 ID：「ID」。
- **返回值**
    - `table`：映射配置表。

<!-- ccb-lua-function:CcbSkillsApi.definitions -->
#### `CcbSkillsApi.definitions(options)` {#ccbskillsapi-definitions}

执行「定义」操作。

- **参数**
    - `options`（`CcbSkillQueryOptions`，可选）：字段：「选项」。
- **返回值**
    - `table`：映射配置表。

<!-- ccb-lua-function:CcbSkillsApi.get -->
#### `CcbSkillsApi.get(character, id)` {#ccbskillsapi-get}

执行「读取」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `id`（`GameId`，**必填**）：强类型游戏 ID：「ID」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbSkillsApi.level -->
#### `CcbSkillsApi.level(character, id)` {#ccbskillsapi-level}

执行「等级」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbSkillsApi.list -->
#### `CcbSkillsApi.list(character, options)` {#ccbskillsapi-list}

列出当前条目。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `options`（`CcbSkillQueryOptions`，可选）：字段：「选项」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbSkillsApi.offered -->
#### `CcbSkillsApi.offered(teacher, student)` {#ccbskillsapi-offered}

执行「offered」操作。

- **参数**
    - `teacher`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「teacher」。
    - `student`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「student」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbSkillsApi.practice -->
#### `CcbSkillsApi.practice(character, id, amount, options)` {#ccbskillsapi-practice}

执行「练习」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `id`（`GameId`，**必填**）：强类型游戏 ID：「ID」。
    - `amount`（`integer`，**必填**）：数值配置：「数量」。
    - `options`（`CcbSkillPracticeOptions`，可选）：字段：「选项」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbSkillsApi.set -->
#### `CcbSkillsApi.set(character, id, adjustments)` {#ccbskillsapi-set}

执行「设置」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `id`（`GameId`，**必填**）：强类型游戏 ID：「ID」。
    - `adjustments`（`CcbSkillSetOptions`，**必填**）：字段：「调整」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbSkillsApi.set_level -->
#### `CcbSkillsApi.set_level(character, id, level)` {#ccbskillsapi-set_level}

设置「等级」。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `id`（`GameId`，**必填**）：强类型游戏 ID：「ID」。
    - `level`（`integer`，**必填**）：数值配置：「等级」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbSkillsApi.set_training -->
#### `CcbSkillsApi.set_training(character, id, training)` {#ccbskillsapi-set_training}

设置「training」。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `id`（`GameId`，**必填**）：强类型游戏 ID：「ID」。
    - `training`（`boolean`，**必填**）：布尔开关：「training」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

### CcbSoundAmbientOptions

<!-- ccb-lua-class:CcbSoundAmbientOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7706</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7706)

用于描述「音效 ambient 选项」的平台接口或数据结构。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>channel?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「channel」。 |
| <code>fade_in_ms?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「fade 内 ms」。 |
| <code>pitch?</code> | <code>number</code> | 数值配置（可选）：设置或读取「pitch」。 |
| <code>loops?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「loops」。 |

### CcbSoundPlayOptions

<!-- ccb-lua-class:CcbSoundPlayOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7701</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7701)

用于描述「音效播放选项」的平台接口或数据结构。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>angle_degrees?</code> | <code>number</code> | 数值配置（可选）：设置或读取「角度 degrees」。 |
| <code>pitch_min?</code> | <code>number</code> | 数值配置（可选）：设置或读取「pitch 最小」。 |
| <code>pitch_max?</code> | <code>number</code> | 数值配置（可选）：设置或读取「pitch 最大」。 |

### CcbSpaceApi

<!-- ccb-lua-class:CcbSpaceApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:22312</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L22312)

轨道力学与地月空间计算服务：传播轨道、查月球星历、过境预报、转移规划、辐射与通视。

**函数与方法 (9):**

<!-- ccb-lua-function:CcbSpaceApi.line_of_sight -->
#### `CcbSpaceApi.line_of_sight(from, to)` {#ccbspaceapi-line_of_sight}

执行「连线的视线」操作。

- **参数**
    - `from`（`CcbSpaceState`，**必填**）：字段：「起始」。
    - `to`（`CcbSpaceState`，**必填**）：字段：「到」。
- **返回值**
    - `CcbSpaceSightline`：字段。

<!-- ccb-lua-function:CcbSpaceApi.moon_ephemeris -->
#### `CcbSpaceApi.moon_ephemeris(time_s)` {#ccbspaceapi-moon_ephemeris}

计算指定时刻月球相对地球的位置与速度。

- **参数**
    - `time_s`（`number`，**必填**）：时刻（秒）。
- **返回值**
    - 返回 `CcbResult`（含月球星历数据）。

<!-- ccb-lua-function:CcbSpaceApi.next_pass -->
#### `CcbSpaceApi.next_pass(elements, site, begin_s, end_s, minimum_elevation_deg)` {#ccbspaceapi-next_pass}

执行「下一个过境」操作。

- **参数**
    - `elements`（`CcbSpaceOrbit`，**必填**）：字段：「elements」。
    - `site`（`CcbSpaceObserver`，**必填**）：字段：「观测站」。
    - `begin_s`（`number`，**必填**）：数值配置：「开始 s」。
    - `end_s`（`number`，**必填**）：数值配置：「结束 s」。
    - `minimum_elevation_deg`（`number`，可选）：数值配置：「最小仰角 deg」。
- **返回值**
    - `CcbSpacePass?`：字段。

<!-- ccb-lua-function:CcbSpaceApi.observe -->
#### `CcbSpaceApi.observe(target, site, minimum_elevation_deg)` {#ccbspaceapi-observe}

执行「观测」操作。

- **参数**
    - `target`（`CcbSpaceState`，**必填**）：字段：「目标」。
    - `site`（`CcbSpaceObserver`，**必填**）：字段：「观测站」。
    - `minimum_elevation_deg`（`number`，可选）：数值配置：「最小仰角 deg」。
- **返回值**
    - `CcbSpaceObservation`：字段。

<!-- ccb-lua-function:CcbSpaceApi.plan_lunar_transfer -->
#### `CcbSpaceApi.plan_lunar_transfer(departure_s, earth_parking_altitude_km, lunar_parking_altitude_km)` {#ccbspaceapi-plan_lunar_transfer}

执行「规划月球转移」操作。

- **参数**
    - `departure_s`（`number`，**必填**）：数值配置：「departure s」。
    - `earth_parking_altitude_km`（`number`，**必填**）：数值配置：「earth parking 高度 km」。
    - `lunar_parking_altitude_km`（`number`，**必填**）：数值配置：「月球 parking 高度 km」。
- **返回值**
    - `CcbSpaceLunarTransfer`：字段。

<!-- ccb-lua-function:CcbSpaceApi.propagate -->
#### `CcbSpaceApi.propagate(elements, time_s)` {#ccbspaceapi-propagate}

执行「传播」操作。

- **参数**
    - `elements`（`CcbSpaceOrbit`，**必填**）：字段：「elements」。
    - `time_s`（`number`，**必填**）：数值配置：「时间 s」。
- **返回值**
    - `CcbSpaceOrbitalState`：字段。

<!-- ccb-lua-function:CcbSpaceApi.radiation -->
#### `CcbSpaceApi.radiation(target, options)` {#ccbspaceapi-radiation}

执行「辐射」操作。

- **参数**
    - `target`（`CcbSpaceState`，**必填**）：字段：「目标」。
    - `options`（`CcbSpaceRadiationOptions`，可选）：字段：「选项」。
- **返回值**
    - `CcbSpaceRadiationSample`：字段。

<!-- ccb-lua-function:CcbSpaceApi.recenter -->
#### `CcbSpaceApi.recenter(target, center)` {#ccbspaceapi-recenter}

执行「重设中心」操作。

- **参数**
    - `target`（`CcbSpaceState`，**必填**）：字段：「目标」。
    - `center`（`CcbSpaceBody`，**必填**）：字段：「中心」。
- **返回值**
    - `CcbSpaceState`：字段。

<!-- ccb-lua-function:CcbSpaceApi.sunlit -->
#### `CcbSpaceApi.sunlit(target, direction_to_sun)` {#ccbspaceapi-sunlit}

执行「受日照」操作。

- **参数**
    - `target`（`CcbSpaceState`，**必填**）：字段：「目标」。
    - `direction_to_sun`（`CcbSpaceVector`，**必填**）：字段：「方向到 sun」。
- **返回值**
    - `boolean`：布尔开关。

### CcbSpaceLunarTransfer

<!-- ccb-lua-class:CcbSpaceLunarTransfer -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:22289</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L22289)

用于描述「空间月球转移」的平台接口或数据结构。

**字段 (9):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>earth_leg</code> | <code>CcbSpaceOrbit</code> | 字段：设置或读取「earth leg」。 |
| <code>departure_s</code> | <code>number</code> | 数值配置：设置或读取「departure s」。 |
| <code>lunar_entry_s</code> | <code>number</code> | 数值配置：设置或读取「月球条目 s」。 |
| <code>lunar_encounter_s</code> | <code>number</code> | 数值配置：设置或读取「月球 encounter s」。 |
| <code>departure_delta_v_km_s</code> | <code>number</code> | 数值配置：设置或读取「departure 变化量 v km s」。 |
| <code>capture_delta_v_km_s</code> | <code>number</code> | 数值配置：设置或读取「capture 变化量 v km s」。 |
| <code>total_delta_v_km_s</code> | <code>number</code> | 数值配置：设置或读取「总数变化量 v km s」。 |
| <code>required_parking_state</code> | <code>CcbSpaceState</code> | 字段：设置或读取「必填 parking 状态」。 |
| <code>lunar_entry</code> | <code>CcbSpaceState</code> | 字段：设置或读取「月球条目」。 |

### CcbSpaceObservation

<!-- ccb-lua-class:CcbSpaceObservation -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:22267</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L22267)

用于描述「空间 observation」的平台接口或数据结构。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>azimuth_deg</code> | <code>number</code> | 数值配置：设置或读取「方位角 deg」。 |
| <code>elevation_deg</code> | <code>number</code> | 数值配置：设置或读取「仰角 deg」。 |
| <code>distance_km</code> | <code>number</code> | 数值配置：设置或读取「距离 km」。 |
| <code>range_rate_km_s</code> | <code>number</code> | 数值配置：设置或读取「范围 rate km s」。 |
| <code>visible</code> | <code>boolean</code> | 布尔开关：设置或读取「可见」。 |

### CcbSpaceObserver

<!-- ccb-lua-class:CcbSpaceObserver -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:22262</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L22262)

用于描述「空间观察者」的平台接口或数据结构。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>latitude_deg</code> | <code>number</code> | 数值配置：设置或读取「latitude deg」。 |
| <code>longitude_deg</code> | <code>number</code> | 数值配置：设置或读取「longitude deg」。 |
| <code>altitude_km?</code> | <code>number</code> | 数值配置（可选）：设置或读取「高度 km」。 |

### CcbSpaceOrbit

<!-- ccb-lua-class:CcbSpaceOrbit -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:22240</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L22240)

用于描述「空间 orbit」的平台接口或数据结构。

**字段 (8):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>center</code> | <code>CcbSpaceBody</code> | 字段：设置或读取「中心」。 |
| <code>periapsis_altitude_km</code> | <code>number</code> | 数值配置：设置或读取「periapsis 高度 km」。 |
| <code>apoapsis_altitude_km</code> | <code>number</code> | 数值配置：设置或读取「apoapsis 高度 km」。 |
| <code>inclination_deg?</code> | <code>number</code> | 数值配置（可选）：设置或读取「inclination deg」。 |
| <code>ascending_node_deg?</code> | <code>number</code> | 数值配置（可选）：设置或读取「ascending node deg」。 |
| <code>argument_of_periapsis_deg?</code> | <code>number</code> | 数值配置（可选）：设置或读取「参数的 periapsis deg」。 |
| <code>mean_anomaly_deg?</code> | <code>number</code> | 数值配置（可选）：设置或读取「mean anomaly deg」。 |
| <code>epoch_s?</code> | <code>number</code> | 数值配置（可选）：设置或读取「epoch s」。 |

### CcbSpaceOrbitalState

<!-- ccb-lua-class:CcbSpaceOrbitalState -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:22258</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L22258) · **继承:** [<code>CcbSpaceState</code>](#ccbspacestate)

用于描述「空间 orbital 状态」的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>altitude_km</code> | <code>number</code> | 数值配置：设置或读取「高度 km」。 |
| <code>period_s</code> | <code>number</code> | 数值配置：设置或读取「period s」。 |

### CcbSpacePass

<!-- ccb-lua-class:CcbSpacePass -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:22274</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L22274)

用于描述「空间过境」的平台接口或数据结构。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>rise_s</code> | <code>number</code> | 数值配置：设置或读取「rise s」。 |
| <code>peak_s</code> | <code>number</code> | 数值配置：设置或读取「peak s」。 |
| <code>set_s</code> | <code>number</code> | 数值配置：设置或读取「设置 s」。 |
| <code>peak_elevation_deg</code> | <code>number</code> | 数值配置：设置或读取「peak 仰角 deg」。 |
| <code>clipped_at_start</code> | <code>boolean</code> | 布尔开关：设置或读取「clipped at 开始」。 |
| <code>clipped_at_end</code> | <code>boolean</code> | 布尔开关：设置或读取「clipped at 结束」。 |

### CcbSpaceRadiationOptions

<!-- ccb-lua-class:CcbSpaceRadiationOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:22300</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L22300)

用于描述「空间辐射选项」的平台接口或数据结构。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>shield_g_cm2?</code> | <code>number</code> | 数值配置（可选）：设置或读取「shield g cm2」。 |
| <code>solar_event_strength?</code> | <code>number</code> | 数值配置（可选）：设置或读取「solar 事件强度」。 |
| <code>duration_s?</code> | <code>number</code> | 数值配置（可选）：设置或读取「时长 s」。 |

### CcbSpaceRadiationSample

<!-- ccb-lua-class:CcbSpaceRadiationSample -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:22305</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L22305)

用于描述「空间辐射抽样」的平台接口或数据结构。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>galactic_msv_h</code> | <code>number</code> | 数值配置：设置或读取「galactic msv h」。 |
| <code>trapped_msv_h</code> | <code>number</code> | 数值配置：设置或读取「trapped msv h」。 |
| <code>solar_msv_h</code> | <code>number</code> | 数值配置：设置或读取「solar msv h」。 |
| <code>total_msv_h</code> | <code>number</code> | 数值配置：设置或读取「总数 msv h」。 |
| <code>dose_msv</code> | <code>number</code> | 数值配置：设置或读取「dose msv」。 |

### CcbSpaceSightline

<!-- ccb-lua-class:CcbSpaceSightline -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:22282</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L22282)

用于描述「空间 sightline」的平台接口或数据结构。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>earth_blocked</code> | <code>boolean</code> | 布尔开关：设置或读取「earth 被格挡」。 |
| <code>moon_blocked</code> | <code>boolean</code> | 布尔开关：设置或读取「月相被格挡」。 |
| <code>visible</code> | <code>boolean</code> | 布尔开关：设置或读取「可见」。 |
| <code>distance_km</code> | <code>number</code> | 数值配置：设置或读取「距离 km」。 |
| <code>light_time_s</code> | <code>number</code> | 数值配置：设置或读取「光照时间 s」。 |

### CcbSpaceState

<!-- ccb-lua-class:CcbSpaceState -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:22251</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L22251)

用于描述「空间状态」的平台接口或数据结构。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>center</code> | <code>CcbSpaceBody</code> | 字段：设置或读取「中心」。 |
| <code>frame</code> | <code>&#x27;simulation_inertial&#x27;</code> | 选项取值：设置或读取「frame」。 |
| <code>time_s</code> | <code>number</code> | 数值配置：设置或读取「时间 s」。 |
| <code>position_km</code> | <code>CcbSpaceVector</code> | 字段：设置或读取「坐标 km」。 |
| <code>velocity_km_s</code> | <code>CcbSpaceVector</code> | 字段：设置或读取「velocity km s」。 |

### CcbSpaceVector

<!-- ccb-lua-class:CcbSpaceVector -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:22235</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L22235)

用于描述「空间 vector」的平台接口或数据结构。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>x</code> | <code>number</code> | 横坐标。 |
| <code>y</code> | <code>number</code> | 纵坐标。 |
| <code>z</code> | <code>number</code> | 楼层/高度坐标（地表为 `0`，负数为地下）。 |

### CcbSpawnsApi

<!-- ccb-lua-class:CcbSpawnsApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:20914</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20914)

与「刷怪」相关的服务接口集合。

**函数与方法 (9):**

<!-- ccb-lua-function:CcbSpawnsApi.choose_monster_from_group -->
#### `CcbSpawnsApi.choose_monster_from_group(group)` {#ccbspawnsapi-choose_monster_from_group}

执行「选择怪物起始分组」操作。

- **参数**
    - `group`（`GameId`，**必填**）：强类型游戏 ID：「分组」。
- **返回值**
    - `GameId`：强类型游戏 ID。

<!-- ccb-lua-function:CcbSpawnsApi.group_members -->
#### `CcbSpawnsApi.group_members(monster_group)` {#ccbspawnsapi-group_members}

执行「分组成员」操作。

- **参数**
    - `monster_group`（`GameId`，**必填**）：强类型游戏 ID：「怪物分组」。
- **返回值**
    - `table[]`：列表数组。

<!-- ccb-lua-function:CcbSpawnsApi.hallucination -->
#### `CcbSpawnsApi.hallucination(position, options)` {#ccbspawnsapi-hallucination}

执行「幻觉」操作。

- **参数**
    - `position`（`TripointCoord`，**必填**）：三维地图坐标：「坐标」。
    - `options`（`CcbHallucinationSpawnOptions`，可选）：字段：「选项」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbSpawnsApi.hostile_hallucination -->
#### `CcbSpawnsApi.hostile_hallucination(position, target_range, lifespan)` {#ccbspawnsapi-hostile_hallucination}

执行「hostile 幻觉」操作。

- **参数**
    - `position`（`TripointCoord`，**必填**）：三维地图坐标：「坐标」。
    - `target_range`（`integer`，**必填**）：数值配置：「目标范围」。
    - `lifespan`（`TimeDuration`，**必填**）：时长对象：「lifespan」。
- **返回值**
    - `boolean`：布尔开关。

<!-- ccb-lua-function:CcbSpawnsApi.monster -->
#### `CcbSpawnsApi.monster(monster_type, position, radius, upgrade)` {#ccbspawnsapi-monster}

执行「怪物」操作。

- **参数**
    - `monster_type`（`GameId`，**必填**）：强类型游戏 ID：「怪物类型」。
    - `position`（`TripointCoord`，**必填**）：三维地图坐标：「坐标」。
    - `radius`（`integer`，可选）：数值配置：「半径」。
    - `upgrade`（`boolean`，可选）：布尔开关：「升级」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbSpawnsApi.monster_configured -->
#### `CcbSpawnsApi.monster_configured(monster_type, position, options)` {#ccbspawnsapi-monster_configured}

执行「怪物 configured」操作。

- **参数**
    - `monster_type`（`GameId`，**必填**）：强类型游戏 ID：「怪物类型」。
    - `position`（`TripointCoord`，**必填**）：三维地图坐标：「坐标」。
    - `options`（`CcbMonsterSpawnOptions`，可选）：字段：「选项」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbSpawnsApi.monster_from_group -->
#### `CcbSpawnsApi.monster_from_group(monster_group, position, options)` {#ccbspawnsapi-monster_from_group}

执行「怪物起始分组」操作。

- **参数**
    - `monster_group`（`GameId`，**必填**）：强类型游戏 ID：「怪物分组」。
    - `position`（`TripointCoord`，**必填**）：三维地图坐标：「坐标」。
    - `options`（`CcbMonsterSpawnOptions`，可选）：字段：「选项」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbSpawnsApi.npc -->
#### `CcbSpawnsApi.npc(template, position, options)` {#ccbspawnsapi-npc}

执行「NPC」操作。

- **参数**
    - `template`（`GameId`，**必填**）：强类型游戏 ID：「template」。
    - `position`（`TripointCoord`，**必填**）：三维地图坐标：「坐标」。
    - `options`（`CcbNpcSpawnOptions`，可选）：字段：「选项」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbSpawnsApi.population -->
#### `CcbSpawnsApi.population(monster_type, position, options)` {#ccbspawnsapi-population}

执行「population」操作。

- **参数**
    - `monster_type`（`GameId`，**必填**）：强类型游戏 ID：「怪物类型」。
    - `position`（`TripointCoord`，**必填**）：三维地图坐标：「坐标」。
    - `options`（`CcbMonsterPopulationOptions`，可选）：字段：「选项」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

### CcbSpellCastingAdjustmentOptions

<!-- ccb-lua-class:CcbSpellCastingAdjustmentOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:21119</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L21119)

用于描述「法术 casting 调整选项」的平台接口或数据结构。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>spell?</code> | <code>GameId</code> | 强类型游戏 ID（可选）：设置或读取「法术」。 |
| <code>school?</code> | <code>GameId</code> | 强类型游戏 ID（可选）：设置或读取「school」。 |
| <code>mod?</code> | <code>GameId</code> | 强类型游戏 ID（可选）：设置或读取「Mod」。 |
| <code>flag_whitelist?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「标记白名单」。 |
| <code>flag_blacklist?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「标记黑名单」。 |

### CcbSpellLearnOptions

<!-- ccb-lua-class:CcbSpellLearnOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15132</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15132)

用于描述「法术学习选项」的平台接口或数据结构。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>force?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「强制」。 |
| <code>level?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「等级」。 |
| <code>experience?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「experience」。 |

### CcbSpellQueryOptions

<!-- ccb-lua-class:CcbSpellQueryOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15127</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15127)

用于描述「法术查询选项」的平台接口或数据结构。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「偏移」。 |
| <code>limit?</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>query?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「查询」。 |

### CcbSpellsApi

<!-- ccb-lua-class:CcbSpellsApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15137</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15137)

与「法术」相关的服务接口集合。

**函数与方法 (31):**

<!-- ccb-lua-function:CcbSpellsApi.adjust_casting -->
#### `CcbSpellsApi.adjust_casting(character, property, amount, options)` {#ccbspellsapi-adjust_casting}

调整「casting」。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `property`（`'caster_level'|'casting_time'|'damage'|'cost'|'aoe'|'range'|'duration'|'difficulty'|'somatic_difficulty'|'sound'|'concentration'`，**必填**）：选项取值：「property」。
    - `amount`（`number`，**必填**）：数值配置：「数量」。
    - `options`（`CcbSpellCastingAdjustmentOptions`，可选）：字段：「选项」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbSpellsApi.adjust_school_levels -->
#### `CcbSpellsApi.adjust_school_levels(character, school, amount)` {#ccbspellsapi-adjust_school_levels}

调整「school 等级」。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `school`（`GameId`，**必填**）：强类型游戏 ID：「school」。
    - `amount`（`integer`，**必填**）：数值配置：「数量」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbSpellsApi.can_learn -->
#### `CcbSpellsApi.can_learn(character, id)` {#ccbspellsapi-can_learn}

判断是否可以「学习」。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `id`（`GameId`，**必填**）：强类型游戏 ID：「ID」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbSpellsApi.count -->
#### `CcbSpellsApi.count(character, school)` {#ccbspellsapi-count}

执行「数量」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `school`（`GameId`，可选）：强类型游戏 ID：「school」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbSpellsApi.definition -->
#### `CcbSpellsApi.definition(id)` {#ccbspellsapi-definition}

执行「定义」操作。

- **参数**
    - `id`（`GameId`，**必填**）：强类型游戏 ID：「ID」。
- **返回值**
    - `table`：映射配置表。

<!-- ccb-lua-function:CcbSpellsApi.definitions -->
#### `CcbSpellsApi.definitions(options)` {#ccbspellsapi-definitions}

执行「定义」操作。

- **参数**
    - `options`（`CcbSpellQueryOptions`，可选）：字段：「选项」。
- **返回值**
    - `table`：映射配置表。

<!-- ccb-lua-function:CcbSpellsApi.difficulty -->
#### `CcbSpellsApi.difficulty(character, spell, baseline)` {#ccbspellsapi-difficulty}

执行「难度」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `spell`（`GameId`，**必填**）：强类型游戏 ID：「法术」。
    - `baseline`（`boolean`，可选）：布尔开关：「baseline」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbSpellsApi.effective_level -->
#### `CcbSpellsApi.effective_level(character, raw_spell_id)` {#ccbspellsapi-effective_level}

执行「effective 等级」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `raw_spell_id`（`string`，**必填**）：文本或 ID：「raw 法术 ID」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbSpellsApi.experience_for_level -->
#### `CcbSpellsApi.experience_for_level(spell, level)` {#ccbspellsapi-experience_for_level}

执行「experience 对应等级」操作。

- **参数**
    - `spell`（`GameId`，**必填**）：强类型游戏 ID：「法术」。
    - `level`（`integer`，**必填**）：数值配置：「等级」。
- **返回值**
    - `integer`：数值配置。

<!-- ccb-lua-function:CcbSpellsApi.forget -->
#### `CcbSpellsApi.forget(character, spell)` {#ccbspellsapi-forget}

执行「遗忘」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `spell`（`GameId`，**必填**）：强类型游戏 ID：「法术」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbSpellsApi.gain_experience -->
#### `CcbSpellsApi.gain_experience(character, id, amount)` {#ccbspellsapi-gain_experience}

执行「gain experience」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `id`（`GameId`，**必填**）：强类型游戏 ID：「ID」。
    - `amount`（`integer`，**必填**）：数值配置：「数量」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbSpellsApi.gain_levels -->
#### `CcbSpellsApi.gain_levels(character, id, amount)` {#ccbspellsapi-gain_levels}

执行「gain 等级」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `id`（`GameId`，**必填**）：强类型游戏 ID：「ID」。
    - `amount`（`integer`，**必填**）：数值配置：「数量」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbSpellsApi.get -->
#### `CcbSpellsApi.get(character, spell)` {#ccbspellsapi-get}

执行「读取」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `spell`（`GameId`，**必填**）：强类型游戏 ID：「法术」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbSpellsApi.knows -->
#### `CcbSpellsApi.knows(character, id)` {#ccbspellsapi-knows}

执行「knows」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `id`（`GameId`，**必填**）：强类型游戏 ID：「ID」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbSpellsApi.learn -->
#### `CcbSpellsApi.learn(character, id, options)` {#ccbspellsapi-learn}

执行「学习」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `id`（`GameId`，**必填**）：强类型游戏 ID：「ID」。
    - `options`（`CcbSpellLearnOptions`，可选）：字段：「选项」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbSpellsApi.level_adjustment -->
#### `CcbSpellsApi.level_adjustment(character, spell_id)` {#ccbspellsapi-level_adjustment}

执行「等级调整」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `spell_id`（`GameId`，可选）：强类型游戏 ID：「法术 ID」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbSpellsApi.level_sum -->
#### `CcbSpellsApi.level_sum(character, school, minimum_level)` {#ccbspellsapi-level_sum}

执行「等级合计」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `school`（`GameId`，可选）：强类型游戏 ID：「school」。
    - `minimum_level`（`integer`，可选）：数值配置：「最小等级」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbSpellsApi.list -->
#### `CcbSpellsApi.list(character, options)` {#ccbspellsapi-list}

列出当前条目。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `options`（`CcbSpellQueryOptions`，可选）：字段：「选项」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbSpellsApi.mana -->
#### `CcbSpellsApi.mana(character)` {#ccbspellsapi-mana}

执行「mana」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbSpellsApi.modify_mana -->
#### `CcbSpellsApi.modify_mana(character, amount)` {#ccbspellsapi-modify_mana}

调整「mana」。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `amount`（`integer`，**必填**）：数值配置：「数量」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbSpellsApi.queue_cast -->
#### `CcbSpellsApi.queue_cast(character, id, target)` {#ccbspellsapi-queue_cast}

执行「queue 施放」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `id`（`GameId`，**必填**）：强类型游戏 ID：「ID」。
    - `target`（`TripointCoord`，**必填**）：三维地图坐标：「目标」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbSpellsApi.school_level -->
#### `CcbSpellsApi.school_level(character, school)` {#ccbspellsapi-school_level}

执行「school 等级」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `school`（`GameId`，**必填**）：强类型游戏 ID：「school」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbSpellsApi.school_level_adjustment -->
#### `CcbSpellsApi.school_level_adjustment(character, school)` {#ccbspellsapi-school_level_adjustment}

执行「school 等级调整」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `school`（`GameId`，**必填**）：强类型游戏 ID：「school」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbSpellsApi.set_casting_ignore -->
#### `CcbSpellsApi.set_casting_ignore(character, enabled)` {#ccbspellsapi-set_casting_ignore}

设置「casting ignore」。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `enabled`（`boolean`，**必填**）：布尔开关：「已启用」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbSpellsApi.set_experience -->
#### `CcbSpellsApi.set_experience(character, spell, experience, native_assignment)` {#ccbspellsapi-set_experience}

设置「experience」。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `spell`（`GameId`，**必填**）：强类型游戏 ID：「法术」。
    - `experience`（`integer`，**必填**）：数值配置：「experience」。
    - `native_assignment`（`boolean`，可选）：布尔开关：「原生 assignment」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbSpellsApi.set_favorite -->
#### `CcbSpellsApi.set_favorite(character, id, favorite)` {#ccbspellsapi-set_favorite}

设置「favorite」。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `id`（`GameId`，**必填**）：强类型游戏 ID：「ID」。
    - `favorite`（`boolean`，**必填**）：布尔开关：「favorite」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbSpellsApi.set_level -->
#### `CcbSpellsApi.set_level(character, spell, level)` {#ccbspellsapi-set_level}

设置「等级」。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `spell`（`GameId`，**必填**）：强类型游戏 ID：「法术」。
    - `level`（`integer`，**必填**）：数值配置：「等级」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbSpellsApi.set_level_adjustment -->
#### `CcbSpellsApi.set_level_adjustment(character, amount, spell_id)` {#ccbspellsapi-set_level_adjustment}

设置「等级调整」。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `amount`（`number`，**必填**）：数值配置：「数量」。
    - `spell_id`（`GameId`，可选）：强类型游戏 ID：「法术 ID」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbSpellsApi.set_mana -->
#### `CcbSpellsApi.set_mana(character, amount)` {#ccbspellsapi-set_mana}

设置「mana」。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `amount`（`integer`，**必填**）：数值配置：「数量」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbSpellsApi.set_mana_raw -->
#### `CcbSpellsApi.set_mana_raw(character, amount)` {#ccbspellsapi-set_mana_raw}

设置「mana raw」。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `amount`（`integer`，**必填**）：数值配置：「数量」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbSpellsApi.set_school_level_adjustment -->
#### `CcbSpellsApi.set_school_level_adjustment(character, school, amount)` {#ccbspellsapi-set_school_level_adjustment}

设置「school 等级调整」。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `school`（`GameId`，**必填**）：强类型游戏 ID：「school」。
    - `amount`（`number`，**必填**）：数值配置：「数量」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

### CcbStatisticsApi

<!-- ccb-lua-class:CcbStatisticsApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16366</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16366)

与「统计」相关的服务接口集合。

**函数与方法 (10):**

<!-- ccb-lua-function:CcbStatisticsApi.definition -->
#### `CcbStatisticsApi.definition(id)` {#ccbstatisticsapi-definition}

执行「定义」操作。

- **参数**
    - `id`（`GameId`，**必填**）：强类型游戏 ID：「ID」。
- **返回值**
    - `table`：映射配置表。

<!-- ccb-lua-function:CcbStatisticsApi.definitions -->
#### `CcbStatisticsApi.definitions(options)` {#ccbstatisticsapi-definitions}

执行「定义」操作。

- **参数**
    - `options`（`CcbStatisticsQueryOptions`，可选）：字段：「选项」。
- **返回值**
    - `table`：映射配置表。

<!-- ccb-lua-function:CcbStatisticsApi.event -->
#### `CcbStatisticsApi.event(name, options)` {#ccbstatisticsapi-event}

执行「事件」操作。

- **参数**
    - `name`（`string`，**必填**）：文本或 ID：「名称」。
    - `options`（`CcbStatisticsQueryOptions`，可选）：字段：「选项」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbStatisticsApi.event_types -->
#### `CcbStatisticsApi.event_types(options)` {#ccbstatisticsapi-event_types}

执行「事件类型」操作。

- **参数**
    - `options`（`CcbStatisticsQueryOptions`，可选）：字段：「选项」。
- **返回值**
    - `table`：映射配置表。

<!-- ccb-lua-function:CcbStatisticsApi.score -->
#### `CcbStatisticsApi.score(id)` {#ccbstatisticsapi-score}

执行「得分」操作。

- **参数**
    - `id`（`GameId`，**必填**）：强类型游戏 ID：「ID」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbStatisticsApi.scores -->
#### `CcbStatisticsApi.scores(options)` {#ccbstatisticsapi-scores}

执行「scores」操作。

- **参数**
    - `options`（`CcbStatisticsQueryOptions`，可选）：字段：「选项」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbStatisticsApi.transformation -->
#### `CcbStatisticsApi.transformation(id, options)` {#ccbstatisticsapi-transformation}

执行「变形」操作。

- **参数**
    - `id`（`GameId`，**必填**）：强类型游戏 ID：「ID」。
    - `options`（`CcbStatisticsQueryOptions`，可选）：字段：「选项」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbStatisticsApi.transformations -->
#### `CcbStatisticsApi.transformations(options)` {#ccbstatisticsapi-transformations}

执行「transformations」操作。

- **参数**
    - `options`（`CcbStatisticsQueryOptions`，可选）：字段：「选项」。
- **返回值**
    - `table`：映射配置表。

<!-- ccb-lua-function:CcbStatisticsApi.value -->
#### `CcbStatisticsApi.value(id)` {#ccbstatisticsapi-value}

执行「值」操作。

- **参数**
    - `id`（`GameId`，**必填**）：强类型游戏 ID：「ID」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbStatisticsApi.values -->
#### `CcbStatisticsApi.values(options)` {#ccbstatisticsapi-values}

执行「数值」操作。

- **参数**
    - `options`（`CcbStatisticsQueryOptions`，可选）：字段：「选项」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

### CcbStatisticsQueryOptions

<!-- ccb-lua-class:CcbStatisticsQueryOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16361</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16361)

用于描述「统计查询选项」的平台接口或数据结构。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「偏移」。 |
| <code>limit?</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>query?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「查询」。 |

### CcbTargetingApi

<!-- ccb-lua-class:CcbTargetingApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:13400</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13400)

与「targeting」相关的服务接口集合。

**函数与方法 (10):**

<!-- ccb-lua-function:CcbTargetingApi.choose_adjacent -->
#### `CcbTargetingApi.choose_adjacent(message, allow_vertical)` {#ccbtargetingapi-choose_adjacent}

执行「选择 adjacent」操作。

- **参数**
    - `message`（`string`，**必填**）：文本或 ID：「消息」。
    - `allow_vertical`（`boolean`，可选）：布尔开关：「允许 vertical」。
- **返回值**
    - `TripointCoord|nil`：选项取值。

<!-- ccb-lua-function:CcbTargetingApi.choose_adjacent_for_action -->
#### `CcbTargetingApi.choose_adjacent_for_action(message, failure_message, action, allow_vertical, allow_autoselect)` {#ccbtargetingapi-choose_adjacent_for_action}

执行「选择 adjacent 对应动作」操作。

- **参数**
    - `message`（`string`，**必填**）：文本或 ID：「消息」。
    - `failure_message`（`string`，**必填**）：文本或 ID：「failure 消息」。
    - `action`（`string`，**必填**）：文本或 ID：「动作」。
    - `allow_vertical`（`boolean`，可选）：布尔开关：「允许 vertical」。
    - `allow_autoselect`（`boolean`，可选）：布尔开关：「允许 autoselect」。
- **返回值**
    - `TripointCoord|nil`：选项取值。

<!-- ccb-lua-function:CcbTargetingApi.choose_adjacent_where -->
#### `CcbTargetingApi.choose_adjacent_where(message, failure_message, candidates, allow_vertical, allow_autoselect)` {#ccbtargetingapi-choose_adjacent_where}

执行「选择 adjacent where」操作。

- **参数**
    - `message`（`string`，**必填**）：文本或 ID：「消息」。
    - `failure_message`（`string`，**必填**）：文本或 ID：「failure 消息」。
    - `candidates`（`TripointCoord[]`，**必填**）：列表数组：「候选」。
    - `allow_vertical`（`boolean`，可选）：布尔开关：「允许 vertical」。
    - `allow_autoselect`（`boolean`，可选）：布尔开关：「允许 autoselect」。
- **返回值**
    - `TripointCoord|nil`：选项取值。

<!-- ccb-lua-function:CcbTargetingApi.choose_adjacent_where_at -->
#### `CcbTargetingApi.choose_adjacent_where_at(center, message, failure_message, candidates, allow_vertical, allow_autoselect)` {#ccbtargetingapi-choose_adjacent_where_at}

执行「选择 adjacent where at」操作。

- **参数**
    - `center`（`TripointCoord`，**必填**）：三维地图坐标：「中心」。
    - `message`（`string`，**必填**）：文本或 ID：「消息」。
    - `failure_message`（`string`，**必填**）：文本或 ID：「failure 消息」。
    - `candidates`（`TripointCoord[]`，可选）：列表数组：「候选」。
    - `allow_vertical`（`boolean`，可选）：布尔开关：「允许 vertical」。
    - `allow_autoselect`（`boolean`，可选）：布尔开关：「允许 autoselect」。
- **返回值**
    - `TripointCoord|nil`：选项取值。

<!-- ccb-lua-function:CcbTargetingApi.choose_area -->
#### `CcbTargetingApi.choose_area(message, start, allow_vertical)` {#ccbtargetingapi-choose_area}

执行「选择区域」操作。

- **参数**
    - `message`（`string`，**必填**）：文本或 ID：「消息」。
    - `start`（`TripointCoord`，可选）：三维地图坐标：「开始」。
    - `allow_vertical`（`boolean`，可选）：布尔开关：「允许 vertical」。
- **返回值**
    - `table|nil`：映射配置表。

<!-- ccb-lua-function:CcbTargetingApi.choose_direction -->
#### `CcbTargetingApi.choose_direction(message, allow_vertical)` {#ccbtargetingapi-choose_direction}

执行「选择方向」操作。

- **参数**
    - `message`（`string`，**必填**）：文本或 ID：「消息」。
    - `allow_vertical`（`boolean`，可选）：布尔开关：「允许 vertical」。
- **返回值**
    - `TripointCoord|nil`：选项取值。

<!-- ccb-lua-function:CcbTargetingApi.choose_map_square -->
#### `CcbTargetingApi.choose_map_square(message, center, allow_vertical)` {#ccbtargetingapi-choose_map_square}

执行「选择地图方格」操作。

- **参数**
    - `message`（`string`，**必填**）：文本或 ID：「消息」。
    - `center`（`TripointCoord`，可选）：三维地图坐标：「中心」。
    - `allow_vertical`（`boolean`，可选）：布尔开关：「允许 vertical」。
- **返回值**
    - `TripointCoord|nil`：选项取值。

<!-- ccb-lua-function:CcbTargetingApi.choose_overmap_point -->
#### `CcbTargetingApi.choose_overmap_point(message, center, distance)` {#ccbtargetingapi-choose_overmap_point}

执行「选择大地图点」操作。

- **参数**
    - `message`（`string`，**必填**）：文本或 ID：「消息」。
    - `center`（`TripointCoord`，可选）：三维地图坐标：「中心」。
    - `distance`（`integer`，可选）：数值配置：「距离」。
- **返回值**
    - `TripointCoord|nil`：选项取值。

<!-- ccb-lua-function:CcbTargetingApi.choose_visible_map_square -->
#### `CcbTargetingApi.choose_visible_map_square(message, range)` {#ccbtargetingapi-choose_visible_map_square}

执行「选择可见地图方格」操作。

- **参数**
    - `message`（`string`，**必填**）：文本或 ID：「消息」。
    - `range`（`integer`，**必填**）：数值配置：「范围」。
- **返回值**
    - `TripointCoord|nil`：选项取值。

<!-- ccb-lua-function:CcbTargetingApi.look_around -->
#### `CcbTargetingApi.look_around()` {#ccbtargetingapi-look_around}

执行「look around」操作。

- **参数**
    - 无需传参
- **返回值**
    - `TripointCoord|nil`：选项取值。

### CcbTechniqueChoice

<!-- ccb-lua-class:CcbTechniqueChoice -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14590</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14590)

用于描述「招式选项」的平台接口或数据结构。

**字段 (7):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>found</code> | <code>boolean</code> | 布尔开关：设置或读取「found」。 |
| <code>accepted</code> | <code>boolean</code> | 布尔开关：设置或读取「accepted」。 |
| <code>technique</code> | <code>GameId</code> | 强类型游戏 ID：设置或读取「招式」。 |
| <code>attack_vector</code> | <code>GameId</code> | 强类型游戏 ID：设置或读取「攻击 vector」。 |
| <code>contact_area</code> | <code>GameId</code> | 强类型游戏 ID：设置或读取「接触区域」。 |
| <code>attacker</code> | <code>GameHandle</code> | 临时引用编号（`GameHandle`）：设置或读取「攻击者」。 |
| <code>target</code> | <code>GameHandle</code> | 临时引用编号（`GameHandle`）：设置或读取「目标」。 |

### CcbTechniqueChoiceOptions

<!-- ccb-lua-class:CcbTechniqueChoiceOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14584</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14584)

用于描述「招式选项」的平台接口或数据结构。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>critical?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「critical」。 |
| <code>dodge_counter?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「闪避 counter」。 |
| <code>block_counter?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「格挡 counter」。 |
| <code>blacklist?</code> | <code>(string&#124;GameId)[]</code> | 列表数组（可选）：设置或读取「黑名单」。 |

### CcbTechniqueChoiceResult

<!-- ccb-lua-class:CcbTechniqueChoiceResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14599</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14599) · **继承:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

用于描述「招式选项结果」的平台接口或数据结构。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>value</code> | <code>CcbTechniqueChoice&#124;nil</code> | 操作成功时返回的具体结果数据。 |

### CcbTechniqueDefinitionSnapshot

<!-- ccb-lua-class:CcbTechniqueDefinitionSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19909</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19909)

用于描述「招式定义快照」的平台接口或数据结构。

**字段 (45):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>cooldown_seconds</code> | <code>number</code> | 数值配置：设置或读取「冷却 seconds」。 |
| <code>dynamic_cooldown</code> | <code>boolean</code> | 布尔开关：设置或读取「动态冷却」。 |
| <code>target_mode</code> | <code>&#x27;creature&#x27;&#124;&#x27;position&#x27;</code> | 选项取值：设置或读取「目标模式」。 |
| <code>id</code> | <code>GameId</code> | 唯一标识 ID。 |
| <code>name</code> | <code>string</code> | 显示名称（或稳定名称）。 |
| <code>description</code> | <code>string</code> | 可读说明文字。 |
| <code>flavor_description</code> | <code>string</code> | 文本或 ID：设置或读取「flavor 说明」。 |
| <code>goal</code> | <code>string</code> | 文本或 ID：设置或读取「goal」。 |
| <code>avatar_message</code> | <code>string</code> | 文本或 ID：设置或读取「主角消息」。 |
| <code>npc_message</code> | <code>string</code> | 文本或 ID：设置或读取「NPC 消息」。 |
| <code>defensive</code> | <code>boolean</code> | 布尔开关：设置或读取「defensive」。 |
| <code>side_switch</code> | <code>boolean</code> | 布尔开关：设置或读取「side switch」。 |
| <code>dummy</code> | <code>boolean</code> | 布尔开关：设置或读取「dummy」。 |
| <code>critical_only</code> | <code>boolean</code> | 布尔开关：设置或读取「critical 仅」。 |
| <code>critical_compatible</code> | <code>boolean</code> | 布尔开关：设置或读取「critical compatible」。 |
| <code>reach_only</code> | <code>boolean</code> | 布尔开关：设置或读取「reach 仅」。 |
| <code>reach_compatible</code> | <code>boolean</code> | 布尔开关：设置或读取「reach compatible」。 |
| <code>dodge_counter</code> | <code>boolean</code> | 布尔开关：设置或读取「闪避 counter」。 |
| <code>block_counter</code> | <code>boolean</code> | 布尔开关：设置或读取「格挡 counter」。 |
| <code>miss_recovery</code> | <code>boolean</code> | 布尔开关：设置或读取「miss recovery」。 |
| <code>grab_break</code> | <code>boolean</code> | 布尔开关：设置或读取「grab break」。 |
| <code>disarms</code> | <code>boolean</code> | 布尔开关：设置或读取「disarms」。 |
| <code>take_weapon</code> | <code>boolean</code> | 布尔开关：设置或读取「take 武器」。 |
| <code>needs_ammo</code> | <code>boolean</code> | 布尔开关：设置或读取「生理需求弹药」。 |
| <code>wall_adjacent</code> | <code>boolean</code> | 布尔开关：设置或读取「wall adjacent」。 |
| <code>weight</code> | <code>integer</code> | 数值配置：设置或读取「重量」。 |
| <code>repeat_min</code> | <code>integer</code> | 数值配置：设置或读取「repeat 最小」。 |
| <code>repeat_max</code> | <code>integer</code> | 数值配置：设置或读取「repeat 最大」。 |
| <code>down_duration</code> | <code>integer</code> | 数值配置：设置或读取「down 时长」。 |
| <code>stun_duration</code> | <code>integer</code> | 数值配置：设置或读取「stun 时长」。 |
| <code>knockback_distance</code> | <code>integer</code> | 数值配置：设置或读取「knockback 距离」。 |
| <code>knockback_spread</code> | <code>number</code> | 数值配置：设置或读取「knockback spread」。 |
| <code>knockback_follow</code> | <code>boolean</code> | 布尔开关：设置或读取「knockback follow」。 |
| <code>area</code> | <code>string</code> | 文本或 ID：设置或读取「区域」。 |
| <code>flags</code> | <code>CcbTechniqueFlagPage</code> | 字段：设置或读取「标记」。 |
| <code>attack_vectors</code> | <code>CcbTechniqueIdPage</code> | 字段：设置或读取「攻击 vectors」。 |
| <code>eocs</code> | <code>CcbTechniqueIdPage</code> | 字段：设置或读取「eocs」。 |
| <code>manual_activation</code> | <code>boolean</code> | 布尔开关：设置或读取「manual 激活」。 |
| <code>cooldown_turns</code> | <code>integer</code> | 数值配置：设置或读取「冷却回合数」。 |
| <code>conditional_activation</code> | <code>boolean</code> | 布尔开关：设置或读取「条件激活」。 |
| <code>grapple_action</code> | <code>string</code> | 文本或 ID：设置或读取「擒抱动作」。 |
| <code>grapple_power</code> | <code>integer</code> | 数值配置：设置或读取「擒抱威力」。 |
| <code>grapple_stamina</code> | <code>integer</code> | 数值配置：设置或读取「擒抱耐力」。 |
| <code>grapple_cooldown_turns</code> | <code>integer</code> | 数值配置：设置或读取「擒抱冷却回合数」。 |
| <code>scripted_grapple</code> | <code>boolean</code> | 布尔开关：设置或读取「scripted 擒抱」。 |

### CcbTechniqueFlagPage

<!-- ccb-lua-class:CcbTechniqueFlagPage -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19903</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19903)

用于描述「招式标记分页」的平台接口或数据结构。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>items</code> | <code>string[]</code> | 当前页返回的结果数组。 |
| <code>total</code> | <code>integer</code> | 匹配条件的总条目数。 |
| <code>returned</code> | <code>integer</code> | 当前这一页实际返回的条目数。 |
| <code>truncated</code> | <code>boolean</code> | 结果是否因超过上限而被截断。 |

### CcbTechniqueIdPage

<!-- ccb-lua-class:CcbTechniqueIdPage -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19897</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19897)

用于描述「招式 ID 分页」的平台接口或数据结构。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>items</code> | <code>GameId[]</code> | 当前页返回的结果数组。 |
| <code>total</code> | <code>integer</code> | 匹配条件的总条目数。 |
| <code>returned</code> | <code>integer</code> | 当前这一页实际返回的条目数。 |
| <code>truncated</code> | <code>boolean</code> | 结果是否因超过上限而被截断。 |

### CcbTechniqueState

<!-- ccb-lua-class:CcbTechniqueState -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:20025</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20025)

用于描述「招式状态」的平台接口或数据结构。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>GameId</code> | 唯一标识 ID。 |
| <code>available</code> | <code>boolean</code> | 布尔开关：设置或读取「可用」。 |
| <code>reason</code> | <code>string</code> | 文本或 ID：设置或读取「原因」。 |
| <code>base_cooldown_seconds</code> | <code>number</code> | 数值配置：设置或读取「基础冷却 seconds」。 |
| <code>remaining_seconds</code> | <code>number</code> | 数值配置：设置或读取「剩余 seconds」。 |

### CcbThermalSnapshotRestoreOptions

<!-- ccb-lua-class:CcbThermalSnapshotRestoreOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18890</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18890)

用于描述「热损伤快照 restore 选项」的平台接口或数据结构。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>keep_snapshot?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「keep 快照」。 |
| <code>discard_last_damage_if_missing?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「discard 最后伤害如果 missing」。 |
| <code>fallback_hit?</code> | <code>table</code> | 映射配置表（可选）：设置或读取「默认值 hit」。 |

### CcbTimeApi

<!-- ccb-lua-class:CcbTimeApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:357</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L357)

时间与日历服务：读取当前时间、构造时长、比较时刻与快进游戏时钟。

**函数与方法 (13):**

<!-- ccb-lua-function:CcbTimeApi.advance -->
#### `CcbTimeApi.advance(duration, expected)` {#ccbtimeapi-advance}

执行「推进」操作。

- **参数**
    - `duration`（`TimeDuration`，**必填**）：时长对象：「时长」。
    - `expected`（`TimePoint`，可选）：时刻对象：「expected」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbTimeApi.before_time_starts -->
#### `CcbTimeApi.before_time_starts()` {#ccbtimeapi-before_time_starts}

执行「之前时间 starts」操作。

- **参数**
    - 无需传参
- **返回值**
    - `TimePoint`：时刻对象。

<!-- ccb-lua-function:CcbTimeApi.calendar -->
#### `CcbTimeApi.calendar()` {#ccbtimeapi-calendar}

执行「日历」操作。

- **参数**
    - 无需传参
- **返回值**
    - `table`：映射配置表。

<!-- ccb-lua-function:CcbTimeApi.duration -->
#### `CcbTimeApi.duration(value, unit)` {#ccbtimeapi-duration}

执行「时长」操作。

- **参数**
    - `value`（`integer`，**必填**）：数值配置：「值」。
    - `unit`（`string`，**必填**）：文本或 ID：「单位」。
- **返回值**
    - `TimeDuration`：时长对象。

<!-- ccb-lua-function:CcbTimeApi.duration_from_turns -->
#### `CcbTimeApi.duration_from_turns(turns)` {#ccbtimeapi-duration_from_turns}

按回合数创建一个 `TimeDuration` 时长对象。

- **参数**
    - `turns`（`number`，**必填**）：回合数整数。
- **返回值**
    - 返回 `TimeDuration` 对象。
- **常见用法**（构造 30 回合的时长对象）

  ```lua
  local ccb = require("ccb")
  local dur = ccb.services.time.duration_from_turns(30)
  ```

<!-- ccb-lua-function:CcbTimeApi.infinite_duration -->
#### `CcbTimeApi.infinite_duration()` {#ccbtimeapi-infinite_duration}

执行「infinite 时长」操作。

- **参数**
    - 无需传参
- **返回值**
    - `TimeDuration`：时长对象。

<!-- ccb-lua-function:CcbTimeApi.limits -->
#### `CcbTimeApi.limits()` {#ccbtimeapi-limits}

执行「上限」操作。

- **参数**
    - 无需传参
- **返回值**
    - `table`：映射配置表。

<!-- ccb-lua-function:CcbTimeApi.now -->
#### `CcbTimeApi.now()` {#ccbtimeapi-now}

读取当前游戏世界的精确时刻。

- **参数**
    - 无需传参
- **返回值**
    - 返回 `TimePoint` 对象。

<!-- ccb-lua-function:CcbTimeApi.point -->
#### `CcbTimeApi.point(turn)` {#ccbtimeapi-point}

执行「点」操作。

- **参数**
    - `turn`（`integer`，**必填**）：数值配置：「回合」。
- **返回值**
    - `TimePoint`：时刻对象。

<!-- ccb-lua-function:CcbTimeApi.reschedule -->
#### `CcbTimeApi.reschedule(key, duration)` {#ccbtimeapi-reschedule}

执行「重排」操作。

- **参数**
    - `key`（`string`，**必填**）：文本或 ID：「键」。
    - `duration`（`TimeDuration`，**必填**）：时长对象：「时长」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbTimeApi.set_now -->
#### `CcbTimeApi.set_now(point, expected)` {#ccbtimeapi-set_now}

设置「当前」。

- **参数**
    - `point`（`TimePoint`，**必填**）：时刻对象：「点」。
    - `expected`（`TimePoint`，可选）：时刻对象：「expected」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbTimeApi.snapshot -->
#### `CcbTimeApi.snapshot(point)` {#ccbtimeapi-snapshot}

读取当前状态快照。

- **参数**
    - `point`（`TimePoint`，可选）：时刻对象：「点」。
- **返回值**
    - `table`：映射配置表。

<!-- ccb-lua-function:CcbTimeApi.turn_zero -->
#### `CcbTimeApi.turn_zero()` {#ccbtimeapi-turn_zero}

执行「回合 zero」操作。

- **参数**
    - 无需传参
- **返回值**
    - `TimePoint`：时刻对象。

### CcbTimeSnapshot

<!-- ccb-lua-class:CcbTimeSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:20637</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20637)

用于描述「时间快照」的平台接口或数据结构。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>turn</code> | <code>integer</code> | 数值配置：设置或读取「回合」。 |
| <code>year</code> | <code>integer</code> | 数值配置：设置或读取「year」。 |
| <code>season_id</code> | <code>string</code> | 文本或 ID：设置或读取「季节 ID」。 |
| <code>season_name</code> | <code>string</code> | 文本或 ID：设置或读取「季节名称」。 |

### CcbTimedActivityOptions

<!-- ccb-lua-class:CcbTimedActivityOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18787</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18787)

用于描述「timed 活动选项」的平台接口或数据结构。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>allow_auto_needs?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「允许自动生理需求」。 |

### CcbTradeAllowanceSettlement

<!-- ccb-lua-class:CcbTradeAllowanceSettlement -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18469</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18469)

用于描述「交易 allowance settlement」的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>strategy</code> | <code>&#x27;npc_allowance&#x27;</code> | 选项取值：设置或读取「strategy」。 |
| <code>currency</code> | <code>&#x27;cash&#x27;</code> | 选项取值：设置或读取「currency」。 |

### CcbTradeApi

<!-- ccb-lua-class:CcbTradeApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18632</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18632)

与「交易」相关的服务接口集合。

**函数与方法 (7):**

<!-- ccb-lua-function:CcbTradeApi.commit -->
#### `CcbTradeApi.commit(token, settlement)` {#ccbtradeapi-commit}

执行「提交」操作。

- **参数**
    - `token`（`TradeQuoteToken`，**必填**）：字段：「令牌」。
    - `settlement`（`CcbTradeSettlement`，**必填**）：字段：「settlement」。
- **返回值**
    - `CcbTradeCommitResult`：字段。

<!-- ccb-lua-function:CcbTradeApi.get -->
#### `CcbTradeApi.get(token)` {#ccbtradeapi-get}

执行「读取」操作。

- **参数**
    - `token`（`TradeQuoteToken`，**必填**）：字段：「令牌」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbTradeApi.open -->
#### `CcbTradeApi.open(seller, buyer, cost, title, use_delegate)` {#ccbtradeapi-open}

执行「打开」操作。

- **参数**
    - `seller`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「seller」。
    - `buyer`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「buyer」。
    - `cost`（`integer`，**必填**）：数值配置：「消耗」。
    - `title`（`string`，**必填**）：文本或 ID：「标题」。
    - `use_delegate`（`boolean`，可选）：布尔开关：「使用 delegate」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbTradeApi.order_price -->
#### `CcbTradeApi.order_price(seller, buyer, item_type, count)` {#ccbtradeapi-order_price}

执行「顺序价格」操作。

- **参数**
    - `seller`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「seller」。
    - `buyer`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「buyer」。
    - `item_type`（`GameId`，**必填**）：强类型游戏 ID：「物品类型」。
    - `count`（`integer`，**必填**）：数值配置：「数量」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbTradeApi.pay -->
#### `CcbTradeApi.pay(seller, buyer, cost)` {#ccbtradeapi-pay}

执行「pay」操作。

- **参数**
    - `seller`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「seller」。
    - `buyer`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「buyer」。
    - `cost`（`integer`，**必填**）：数值配置：「消耗」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbTradeApi.quote -->
#### `CcbTradeApi.quote(seller, buyer, lines, options)` {#ccbtradeapi-quote}

执行「询价」操作。

- **参数**
    - `seller`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「seller」。
    - `buyer`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「buyer」。
    - `lines`（`CcbTradeQuoteLineInput[]`，**必填**）：列表数组：「lines」。
    - `options`（`CcbTradeQuoteOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbTradeApi.selling_offers -->
#### `CcbTradeApi.selling_offers(seller)` {#ccbtradeapi-selling_offers}

执行「selling offers」操作。

- **参数**
    - `seller`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「seller」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

### CcbTradeCommitError

<!-- ccb-lua-class:CcbTradeCommitError -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18598</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18598) · **继承:** [<code>CcbPlatformResultError</code>](entrypoint-and-core.md#ccbplatformresulterror)

用于描述「交易提交错误」的平台接口或数据结构。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>code</code> | <code>CcbTradeCommitErrorCode</code> | 机器可识别的错误代码或状态代码。 |

### CcbTradeCommitLineResult

<!-- ccb-lua-class:CcbTradeCommitLineResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18601</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18601)

用于描述「交易提交连线结果」的平台接口或数据结构。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>direction</code> | <code>&#x27;seller_to_buyer&#x27;&#124;&#x27;buyer_to_seller&#x27;</code> | 选项取值：设置或读取「方向」。 |
| <code>item_uid</code> | <code>integer</code> | 数值配置：设置或读取「物品唯一编号」。 |
| <code>transferred_item_uid</code> | <code>integer</code> | 数值配置：设置或读取「transferred 物品唯一编号」。 |
| <code>quantity</code> | <code>integer</code> | 数值配置：设置或读取「数量」。 |
| <code>total</code> | <code>integer</code> | 匹配条件的总条目数。 |

### CcbTradeCommitResult

<!-- ccb-lua-class:CcbTradeCommitResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18628</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18628) · **继承:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

用于描述「交易提交结果」的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>value?</code> | <code>CcbTradeCommitValue</code> | 操作成功时返回的具体结果数据。 |
| <code>error?</code> | <code>CcbTradeCommitError</code> | 操作失败时的错误信息表（含 `code` 和 `message`）。 |

### CcbTradeCommitValue

<!-- ccb-lua-class:CcbTradeCommitValue -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18608</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18608)

用于描述「交易提交值」的平台接口或数据结构。

**字段 (18):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>committed</code> | <code>true</code> | 字段：设置或读取「committed」。 |
| <code>allowance?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「allowance」。 |
| <code>allowance_offer_price?</code> | <code>number</code> | 数值配置（可选）：设置或读取「allowance 提供价格」。 |
| <code>consumed</code> | <code>true</code> | 字段：设置或读取「consumed」。 |
| <code>quote_id</code> | <code>integer</code> | 数值配置：设置或读取「询价 ID」。 |
| <code>commit_generation</code> | <code>integer</code> | 数值配置：设置或读取「提交世代」。 |
| <code>settlement_strategy</code> | <code>CcbTradeCommitSettlementStrategy</code> | 字段：设置或读取「settlement strategy」。 |
| <code>currency</code> | <code>&#x27;cash&#x27;</code> | 选项取值：设置或读取「currency」。 |
| <code>settlement_amount</code> | <code>integer</code> | 数值配置：设置或读取「settlement 数量」。 |
| <code>debt_before</code> | <code>integer</code> | 数值配置：设置或读取「debt 之前」。 |
| <code>debt_after</code> | <code>integer</code> | 数值配置：设置或读取「debt 之后」。 |
| <code>sold_before</code> | <code>integer</code> | 数值配置：设置或读取「sold 之前」。 |
| <code>sold_after</code> | <code>integer</code> | 数值配置：设置或读取「sold 之后」。 |
| <code>buyer_cash_before</code> | <code>integer</code> | 数值配置：设置或读取「buyer cash 之前」。 |
| <code>seller_cash_before</code> | <code>integer</code> | 数值配置：设置或读取「seller cash 之前」。 |
| <code>buyer_cash_after</code> | <code>integer</code> | 数值配置：设置或读取「buyer cash 之后」。 |
| <code>seller_cash_after</code> | <code>integer</code> | 数值配置：设置或读取「seller cash 之后」。 |
| <code>lines</code> | <code>CcbTradeCommitLineResult[]</code> | 列表数组：设置或读取「lines」。 |

### CcbTradeNpcDebtSettlement

<!-- ccb-lua-class:CcbTradeNpcDebtSettlement -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18465</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18465)

用于描述「交易 NPC debt settlement」的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>strategy</code> | <code>&#x27;npc_debt&#x27;</code> | 选项取值：设置或读取「strategy」。 |
| <code>currency</code> | <code>&#x27;cash&#x27;</code> | 选项取值：设置或读取「currency」。 |

### CcbTradeQuoteHolder

<!-- ccb-lua-class:CcbTradeQuoteHolder -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18476</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18476)

用于描述「交易询价持有者」的平台接口或数据结构。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>kind</code> | <code>&#x27;character&#x27;</code> | 选项取值：设置或读取「类型」。 |
| <code>character</code> | <code>GameHandle</code> | 临时引用编号（`GameHandle`）：设置或读取「角色」。 |
| <code>slot</code> | <code>&#x27;inventory&#x27;&#124;&#x27;worn&#x27;&#124;&#x27;wielded&#x27;&#124;&#x27;contained&#x27;</code> | 选项取值：设置或读取「槽位」。 |
| <code>container?</code> | <code>GameHandle</code> | 临时引用编号（`GameHandle`）（可选）：设置或读取「容器」。 |
| <code>pocket_index?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「口袋索引」。 |

### CcbTradeQuoteHolderSnapshot

<!-- ccb-lua-class:CcbTradeQuoteHolderSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18483</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18483) · **继承:** [<code>CcbTradeQuoteHolder</code>](#ccbtradequoteholder)

用于描述「交易询价持有者快照」的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>locator</code> | <code>table&lt;string, any&gt;</code> | 映射配置表：设置或读取「locator」。 |
| <code>mutation_generation</code> | <code>integer</code> | 数值配置：设置或读取「突变世代」。 |

### CcbTradeQuoteLineInput

<!-- ccb-lua-class:CcbTradeQuoteLineInput -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18487</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18487)

用于描述「交易询价连线输入」的平台接口或数据结构。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>direction</code> | <code>&#x27;seller_to_buyer&#x27;&#124;&#x27;buyer_to_seller&#x27;</code> | 选项取值：设置或读取「方向」。 |
| <code>item</code> | <code>GameHandle</code> | 临时引用编号（`GameHandle`）：设置或读取「物品」。 |
| <code>quantity</code> | <code>integer</code> | 数值配置：设置或读取「数量」。 |
| <code>source_holder</code> | <code>CcbTradeQuoteHolder</code> | 字段：设置或读取「来源持有者」。 |
| <code>destination_holder</code> | <code>CcbTradeQuoteHolder</code> | 字段：设置或读取「目标位置持有者」。 |

### CcbTradeQuoteLineSnapshot

<!-- ccb-lua-class:CcbTradeQuoteLineSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18498</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18498)

用于描述「交易询价连线快照」的平台接口或数据结构。

**字段 (15):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>direction</code> | <code>&#x27;seller_to_buyer&#x27;&#124;&#x27;buyer_to_seller&#x27;</code> | 选项取值：设置或读取「方向」。 |
| <code>item</code> | <code>GameHandle</code> | 临时引用编号（`GameHandle`）：设置或读取「物品」。 |
| <code>item_uid</code> | <code>integer</code> | 数值配置：设置或读取「物品唯一编号」。 |
| <code>item_identity_generation</code> | <code>integer</code> | 数值配置：设置或读取「物品 identity 世代」。 |
| <code>quantity</code> | <code>integer</code> | 数值配置：设置或读取「数量」。 |
| <code>charges_at_quote</code> | <code>integer</code> | 数值配置：设置或读取「充能次数 at 询价」。 |
| <code>source_holder</code> | <code>CcbTradeQuoteHolderSnapshot</code> | 字段：设置或读取「来源持有者」。 |
| <code>destination_holder</code> | <code>CcbTradeQuoteHolderSnapshot</code> | 字段：设置或读取「目标位置持有者」。 |
| <code>source_holder_mutation_generation</code> | <code>integer</code> | 数值配置：设置或读取「来源持有者突变世代」。 |
| <code>destination_holder_mutation_generation</code> | <code>integer</code> | 数值配置：设置或读取「目标位置持有者突变世代」。 |
| <code>unit_price</code> | <code>integer</code> | 数值配置：设置或读取「单位价格」。 |
| <code>total</code> | <code>integer</code> | 匹配条件的总条目数。 |
| <code>tax</code> | <code>integer</code> | 数值配置：设置或读取「tax」。 |
| <code>accepted</code> | <code>boolean</code> | 布尔开关：设置或读取「accepted」。 |
| <code>rejection_reason?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「rejection 原因」。 |

### CcbTradeQuoteOptions

<!-- ccb-lua-class:CcbTradeQuoteOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18494</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18494)

用于描述「交易询价选项」的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>settlement</code> | <code>CcbTradeQuoteSettlement</code> | 字段：设置或读取「settlement」。 |
| <code>expiry_turns?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「expiry 回合数」。 |

### CcbTradeQuoteSettlement

<!-- ccb-lua-class:CcbTradeQuoteSettlement -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18458</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18458)

用于描述「交易询价 settlement」的平台接口或数据结构。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>strategy</code> | <code>CcbTradeQuoteSettlementStrategy</code> | 字段：设置或读取「strategy」。 |
| <code>currency</code> | <code>&#x27;cash&#x27;</code> | 选项取值：设置或读取「currency」。 |
| <code>allowance?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「allowance」。 |

### CcbTradeQuoteSnapshot

<!-- ccb-lua-class:CcbTradeQuoteSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18515</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18515)

用于描述「交易询价快照」的平台接口或数据结构。

**字段 (33):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>token</code> | <code>TradeQuoteToken</code> | 字段：设置或读取「令牌」。 |
| <code>allowance?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「allowance」。 |
| <code>allowance_offer_price?</code> | <code>number</code> | 数值配置（可选）：设置或读取「allowance 提供价格」。 |
| <code>seller</code> | <code>GameHandle</code> | 临时引用编号（`GameHandle`）：设置或读取「seller」。 |
| <code>buyer</code> | <code>GameHandle</code> | 临时引用编号（`GameHandle`）：设置或读取「buyer」。 |
| <code>seller_stable_id</code> | <code>integer</code> | 数值配置：设置或读取「seller stable ID」。 |
| <code>buyer_stable_id</code> | <code>integer</code> | 数值配置：设置或读取「buyer stable ID」。 |
| <code>seller_identity_generation</code> | <code>integer</code> | 数值配置：设置或读取「seller identity 世代」。 |
| <code>buyer_identity_generation</code> | <code>integer</code> | 数值配置：设置或读取「buyer identity 世代」。 |
| <code>holder_mutation_generation</code> | <code>integer</code> | 数值配置：设置或读取「持有者突变世代」。 |
| <code>pricing_generation</code> | <code>integer</code> | 数值配置：设置或读取「pricing 世代」。 |
| <code>faction_generation</code> | <code>integer</code> | 数值配置：设置或读取「派系世代」。 |
| <code>debt_generation</code> | <code>integer</code> | 数值配置：设置或读取「debt 世代」。 |
| <code>opinion_generation</code> | <code>integer</code> | 数值配置：设置或读取「好感世代」。 |
| <code>settlement_strategy</code> | <code>CcbTradeQuoteSettlementStrategy</code> | 字段：设置或读取「settlement strategy」。 |
| <code>currency</code> | <code>&#x27;cash&#x27;</code> | 选项取值：设置或读取「currency」。 |
| <code>seller_to_buyer_total</code> | <code>integer</code> | 数值配置：设置或读取「seller 到 buyer 总数」。 |
| <code>buyer_to_seller_total</code> | <code>integer</code> | 数值配置：设置或读取「buyer 到 seller 总数」。 |
| <code>net</code> | <code>integer</code> | 数值配置：设置或读取「net」。 |
| <code>tax</code> | <code>integer</code> | 数值配置：设置或读取「tax」。 |
| <code>settlement_amount</code> | <code>integer</code> | 数值配置：设置或读取「settlement 数量」。 |
| <code>debt_before</code> | <code>integer&#124;nil</code> | 选项取值：设置或读取「debt 之前」。 |
| <code>debt_after</code> | <code>integer&#124;nil</code> | 选项取值：设置或读取「debt 之后」。 |
| <code>sold_before</code> | <code>integer&#124;nil</code> | 选项取值：设置或读取「sold 之前」。 |
| <code>sold_after</code> | <code>integer&#124;nil</code> | 选项取值：设置或读取「sold 之后」。 |
| <code>buyer_cash_before</code> | <code>integer</code> | 数值配置：设置或读取「buyer cash 之前」。 |
| <code>seller_cash_before</code> | <code>integer</code> | 数值配置：设置或读取「seller cash 之前」。 |
| <code>free_exchange</code> | <code>boolean</code> | 布尔开关：设置或读取「free exchange」。 |
| <code>issued_turn</code> | <code>integer</code> | 数值配置：设置或读取「issued 回合」。 |
| <code>expires_turn</code> | <code>integer</code> | 数值配置：设置或读取「expires 回合」。 |
| <code>available_settlement_modes</code> | <code>string[]</code> | 列表数组：设置或读取「可用 settlement 模式」。 |
| <code>lines</code> | <code>CcbTradeQuoteLineSnapshot[]</code> | 列表数组：设置或读取「lines」。 |
| <code>rejection_reasons</code> | <code>string[]</code> | 列表数组：设置或读取「rejection reasons」。 |

### CcbTroposphereReference

<!-- ccb-lua-class:CcbTroposphereReference -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:22182</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L22182)

用于描述「troposphere reference」的平台接口或数据结构。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>altitude_m</code> | <code>number</code> | 数值配置：设置或读取「高度 m」。 |
| <code>temperature_k</code> | <code>number</code> | 数值配置：设置或读取「温度 k」。 |
| <code>pressure_pa</code> | <code>number</code> | 数值配置：设置或读取「pressure pa」。 |

### CcbTroposphereSample

<!-- ccb-lua-class:CcbTroposphereSample -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:22187</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L22187)

用于描述「troposphere 抽样」的平台接口或数据结构。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>temperature_k</code> | <code>number</code> | 数值配置：设置或读取「温度 k」。 |
| <code>pressure_pa</code> | <code>number</code> | 数值配置：设置或读取「pressure pa」。 |
| <code>density_kg_m3</code> | <code>number</code> | 数值配置：设置或读取「density kg m3」。 |
| <code>speed_of_sound_m_s</code> | <code>number</code> | 数值配置：设置或读取「速度的音效 m s」。 |

### CcbTypesApi

<!-- ccb-lua-class:CcbTypesApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19085</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19085)

强类型游戏 ID 工厂：把字符串 ID 校验并转换成 `GameId`，防止拼写错误。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>null</code> | <code>NullValue</code> | 字段：设置或读取「空值」。 |

**函数与方法 (2):**

<!-- ccb-lua-function:CcbTypesApi.id -->
#### `CcbTypesApi.id(kind, value)` {#ccbtypesapi-id}

把类型名和字符串 ID 转换成带校验的强类型 `GameId`（例如 `types.id("itype", "scrap")`）。

- **参数**
    - `kind`（`string`，**必填**）：ID 类别名（如 `"itype"`、`"effect_type"`、`"damage_type"`）。
    - `value`（`string`，**必填**）：字符串 ID。
- **返回值**
    - 返回 `GameId` 对象。
- **常见用法**（构造带校验的强类型 ID）

  ```lua
  local ccb = require("ccb")
  local item_id = ccb.services.types.id("itype", "scrap")
  local eff_id = ccb.services.types.id("effect_type", "poison")
  ```

<!-- ccb-lua-function:CcbTypesApi.id_kinds -->
#### `CcbTypesApi.id_kinds()` {#ccbtypesapi-id_kinds}

执行「ID 类型列表」操作。

- **参数**
    - 无需传参
- **返回值**
    - `string[]`：列表数组。

### CcbUnitsApi

<!-- ccb-lua-class:CcbUnitsApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16411</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16411)

与「单位」相关的服务接口集合。

**函数与方法 (3):**

<!-- ccb-lua-function:CcbUnitsApi.kinds -->
#### `CcbUnitsApi.kinds()` {#ccbunitsapi-kinds}

执行「类型列表」操作。

- **参数**
    - 无需传参
- **返回值**
    - `string[]`：列表数组。

<!-- ccb-lua-function:CcbUnitsApi.new -->
#### `CcbUnitsApi.new(kind, value, unit)` {#ccbunitsapi-new}

执行「新」操作。

- **参数**
    - `kind`（`string`，**必填**）：文本或 ID：「类型」。
    - `value`（`integer|number`，**必填**）：选项取值：「值」。
    - `unit`（`string`，**必填**）：文本或 ID：「单位」。
- **返回值**
    - `UnitValue`：字段。

<!-- ccb-lua-function:CcbUnitsApi.units -->
#### `CcbUnitsApi.units(kind)` {#ccbunitsapi-units}

执行「单位」操作。

- **参数**
    - `kind`（`string`，**必填**）：文本或 ID：「类型」。
- **返回值**
    - `string[]`：列表数组。

### CcbVariableCopyResult

<!-- ccb-lua-class:CcbVariableCopyResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19118</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19118) · **继承:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

用于描述「变量复制结果」的平台接口或数据结构。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>value?</code> | <code>CcbVariableCopyValue</code> | 操作成功时返回的具体结果数据。 |

### CcbVariableCopyValue

<!-- ccb-lua-class:CcbVariableCopyValue -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19114</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19114)

用于描述「变量复制值」的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>source_exists</code> | <code>boolean</code> | 布尔开关：设置或读取「来源是否存在」。 |
| <code>destination_existed</code> | <code>boolean</code> | 布尔开关：设置或读取「目标位置 existed」。 |

### CcbVariableMutationOptions

<!-- ccb-lua-class:CcbVariableMutationOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19105</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19105)

用于描述「变量突变选项」的平台接口或数据结构。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>include_before?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「include 之前」。 |

### CcbVariableNumberReadOptions

<!-- ccb-lua-class:CcbVariableNumberReadOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19199</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19199)

用于描述「变量数值读取选项」的平台接口或数据结构。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>strict?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「strict」。 |

### CcbVariableNumberReadResult

<!-- ccb-lua-class:CcbVariableNumberReadResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19196</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19196) · **继承:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

用于描述「变量数值读取结果」的平台接口或数据结构。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>value?</code> | <code>CcbVariableNumberReadValue</code> | 操作成功时返回的具体结果数据。 |

### CcbVariableNumberReadValue

<!-- ccb-lua-class:CcbVariableNumberReadValue -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19192</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19192)

用于描述「变量数值读取值」的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>exists</code> | <code>boolean</code> | 布尔开关：设置或读取「是否存在」。 |
| <code>value?</code> | <code>number</code> | 操作成功时返回的具体结果数据。 |

### CcbVariableReadResult

<!-- ccb-lua-class:CcbVariableReadResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19102</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19102) · **继承:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

用于描述「变量读取结果」的平台接口或数据结构。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>value?</code> | <code>CcbVariableReadValue</code> | 操作成功时返回的具体结果数据。 |

### CcbVariableReadValue

<!-- ccb-lua-class:CcbVariableReadValue -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19098</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19098)

用于描述「变量读取值」的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>exists</code> | <code>boolean</code> | 布尔开关：设置或读取「是否存在」。 |
| <code>value?</code> | <code>any</code> | 操作成功时返回的具体结果数据。 |

### CcbVariableStringReadResult

<!-- ccb-lua-class:CcbVariableStringReadResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19167</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19167) · **继承:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

用于描述「变量字符串读取结果」的平台接口或数据结构。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>value?</code> | <code>CcbVariableStringReadValue</code> | 操作成功时返回的具体结果数据。 |

### CcbVariableStringReadValue

<!-- ccb-lua-class:CcbVariableStringReadValue -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19163</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19163)

用于描述「变量字符串读取值」的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>exists</code> | <code>boolean</code> | 布尔开关：设置或读取「是否存在」。 |
| <code>value?</code> | <code>string</code> | 操作成功时返回的具体结果数据。 |

### CcbVariableTripointReadResult

<!-- ccb-lua-class:CcbVariableTripointReadResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19233</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19233) · **继承:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

用于描述「变量三维坐标读取结果」的平台接口或数据结构。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>value?</code> | <code>CcbVariableTripointReadValue</code> | 操作成功时返回的具体结果数据。 |

### CcbVariableTripointReadValue

<!-- ccb-lua-class:CcbVariableTripointReadValue -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19229</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19229)

用于描述「变量三维坐标读取值」的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>exists</code> | <code>boolean</code> | 布尔开关：设置或读取「是否存在」。 |
| <code>value?</code> | <code>TripointCoord</code> | 操作成功时返回的具体结果数据。 |

### CcbVariablesApi

<!-- ccb-lua-class:CcbVariablesApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19108</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19108)

与「变量」相关的服务接口集合。

**函数与方法 (19):**

<!-- ccb-lua-function:CcbVariablesApi.copy -->
#### `CcbVariablesApi.copy(source_owner, source_key, destination_owner, destination_key)` {#ccbvariablesapi-copy}

执行「复制」操作。

- **参数**
    - `source_owner`（`GameHandle|CcbDialogueParticipant|nil`，**必填**）：选项取值：「来源所属方」。
    - `source_key`（`string`，**必填**）：文本或 ID：「来源键」。
    - `destination_owner`（`GameHandle|CcbDialogueParticipant|nil`，**必填**）：选项取值：「目标位置所属方」。
    - `destination_key`（`string`，**必填**）：文本或 ID：「目标位置键」。
- **返回值**
    - `CcbVariableCopyResult`：字段。

<!-- ccb-lua-function:CcbVariablesApi.get -->
#### `CcbVariablesApi.get(owner, key)` {#ccbvariablesapi-get}

执行「读取」操作。

- **参数**
    - `owner`（`GameHandle|CcbDialogueParticipant`，**必填**）：选项取值：「所属方」。
    - `key`（`string`，**必填**）：文本或 ID：「键」。
- **返回值**
    - `CcbVariableReadResult`：字段。

<!-- ccb-lua-function:CcbVariablesApi.get_context_number -->
#### `CcbVariablesApi.get_context_number(context, key, options)` {#ccbvariablesapi-get_context_number}

读取「上下文数值」。

- **参数**
    - `context`（`table<string, any>|nil`，**必填**）：映射配置表：「上下文」。
    - `key`（`string`，**必填**）：文本或 ID：「键」。
    - `options`（`CcbVariableNumberReadOptions`，可选）：字段：「选项」。
- **返回值**
    - `CcbVariableNumberReadResult`：字段。

<!-- ccb-lua-function:CcbVariablesApi.get_context_string -->
#### `CcbVariablesApi.get_context_string(context, key)` {#ccbvariablesapi-get_context_string}

读取「上下文字符串」。

- **参数**
    - `context`（`table<string, any>|nil`，**必填**）：映射配置表：「上下文」。
    - `key`（`string`，**必填**）：文本或 ID：「键」。
- **返回值**
    - `CcbVariableStringReadResult`：字段。

<!-- ccb-lua-function:CcbVariablesApi.get_context_tripoint -->
#### `CcbVariablesApi.get_context_tripoint(context, key)` {#ccbvariablesapi-get_context_tripoint}

读取「上下文三维坐标」。

- **参数**
    - `context`（`table<string, any>|nil`，**必填**）：映射配置表：「上下文」。
    - `key`（`string`，**必填**）：文本或 ID：「键」。
- **返回值**
    - `CcbVariableTripointReadResult`：字段。

<!-- ccb-lua-function:CcbVariablesApi.get_global -->
#### `CcbVariablesApi.get_global(key)` {#ccbvariablesapi-get_global}

读取「全局」。

- **参数**
    - `key`（`string`，**必填**）：文本或 ID：「键」。
- **返回值**
    - `CcbVariableReadResult`：字段。

<!-- ccb-lua-function:CcbVariablesApi.get_global_number -->
#### `CcbVariablesApi.get_global_number(key, options)` {#ccbvariablesapi-get_global_number}

读取「全局数值」。

- **参数**
    - `key`（`string`，**必填**）：文本或 ID：「键」。
    - `options`（`CcbVariableNumberReadOptions`，可选）：字段：「选项」。
- **返回值**
    - `CcbVariableNumberReadResult`：字段。

<!-- ccb-lua-function:CcbVariablesApi.get_global_string -->
#### `CcbVariablesApi.get_global_string(key)` {#ccbvariablesapi-get_global_string}

读取「全局字符串」。

- **参数**
    - `key`（`string`，**必填**）：文本或 ID：「键」。
- **返回值**
    - `CcbVariableStringReadResult`：字段。

<!-- ccb-lua-function:CcbVariablesApi.get_global_tripoint -->
#### `CcbVariablesApi.get_global_tripoint(key)` {#ccbvariablesapi-get_global_tripoint}

读取「全局三维坐标」。

- **参数**
    - `key`（`string`，**必填**）：文本或 ID：「键」。
- **返回值**
    - `CcbVariableTripointReadResult`：字段。

<!-- ccb-lua-function:CcbVariablesApi.get_number -->
#### `CcbVariablesApi.get_number(owner, key, options)` {#ccbvariablesapi-get_number}

读取「数值」。

- **参数**
    - `owner`（`GameHandle|CcbDialogueParticipant`，**必填**）：选项取值：「所属方」。
    - `key`（`string`，**必填**）：文本或 ID：「键」。
    - `options`（`CcbVariableNumberReadOptions`，可选）：字段：「选项」。
- **返回值**
    - `CcbVariableNumberReadResult`：字段。

<!-- ccb-lua-function:CcbVariablesApi.get_string -->
#### `CcbVariablesApi.get_string(owner, key)` {#ccbvariablesapi-get_string}

读取「字符串」。

- **参数**
    - `owner`（`GameHandle|CcbDialogueParticipant`，**必填**）：选项取值：「所属方」。
    - `key`（`string`，**必填**）：文本或 ID：「键」。
- **返回值**
    - `CcbVariableStringReadResult`：字段。

<!-- ccb-lua-function:CcbVariablesApi.get_tripoint -->
#### `CcbVariablesApi.get_tripoint(owner, key)` {#ccbvariablesapi-get_tripoint}

读取「三维坐标」。

- **参数**
    - `owner`（`GameHandle|CcbDialogueParticipant`，**必填**）：选项取值：「所属方」。
    - `key`（`string`，**必填**）：文本或 ID：「键」。
- **返回值**
    - `CcbVariableTripointReadResult`：字段。

<!-- ccb-lua-function:CcbVariablesApi.remove -->
#### `CcbVariablesApi.remove(owner, key, options)` {#ccbvariablesapi-remove}

执行「移除」操作。

- **参数**
    - `owner`（`GameHandle|CcbDialogueParticipant`，**必填**）：选项取值：「所属方」。
    - `key`（`string`，**必填**）：文本或 ID：「键」。
    - `options`（`CcbVariableMutationOptions?`，**必填**）：字段：「选项」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbVariablesApi.remove_global -->
#### `CcbVariablesApi.remove_global(key, options)` {#ccbvariablesapi-remove_global}

移除或清除「全局」。

- **参数**
    - `key`（`string`，**必填**）：文本或 ID：「键」。
    - `options`（`CcbVariableMutationOptions?`，**必填**）：字段：「选项」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbVariablesApi.resolve -->
#### `CcbVariablesApi.resolve(context, actor, scope, key, participants)` {#ccbvariablesapi-resolve}

执行「resolve」操作。

- **参数**
    - `context`（`table<string, any>|nil`，**必填**）：映射配置表：「上下文」。
    - `actor`（`GameHandle|CcbDialogueParticipant|nil`，**必填**）：选项取值：「角色」。
    - `scope`（`'u'|'npc'|'global'|'context'|'var'`，**必填**）：选项取值：「作用域」。
    - `key`（`string`，**必填**）：文本或 ID：「键」。
    - `participants`（`{alpha: (GameHandle|CcbDialogueParticipant)?, beta: (GameHandle|CcbDialogueParticipant)?}?`，**必填**）：选项取值：「参与者」。
- **返回值**
    - `CcbVariableReadResult`：字段。

<!-- ccb-lua-function:CcbVariablesApi.set -->
#### `CcbVariablesApi.set(owner, key, value, options)` {#ccbvariablesapi-set}

执行「设置」操作。

- **参数**
    - `owner`（`GameHandle|CcbDialogueParticipant`，**必填**）：选项取值：「所属方」。
    - `key`（`string`，**必填**）：文本或 ID：「键」。
    - `value`（`boolean|number|string|TripointCoord|NullValue|any[]|nil`，**必填**）：选项取值：「值」。
    - `options`（`CcbVariableMutationOptions?`，**必填**）：字段：「选项」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbVariablesApi.set_global -->
#### `CcbVariablesApi.set_global(key, value, options)` {#ccbvariablesapi-set_global}

设置「全局」。

- **参数**
    - `key`（`string`，**必填**）：文本或 ID：「键」。
    - `value`（`boolean|number|string|TripointCoord|NullValue|any[]|nil`，**必填**）：选项取值：「值」。
    - `options`（`CcbVariableMutationOptions?`，**必填**）：字段：「选项」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbVariablesApi.set_resolved -->
#### `CcbVariablesApi.set_resolved(context, actor, scope, key, value, participants, options)` {#ccbvariablesapi-set_resolved}

设置「resolved」。

- **参数**
    - `context`（`table<string, any>|nil`，**必填**）：映射配置表：「上下文」。
    - `actor`（`GameHandle|CcbDialogueParticipant|nil`，**必填**）：选项取值：「角色」。
    - `scope`（`'u'|'npc'|'global'|'context'|'var'`，**必填**）：选项取值：「作用域」。
    - `key`（`string`，**必填**）：文本或 ID：「键」。
    - `value`（`boolean|number|string|TripointCoord|NullValue|any[]|nil`，**必填**）：选项取值：「值」。
    - `participants`（`{alpha: (GameHandle|CcbDialogueParticipant)?, beta: (GameHandle|CcbDialogueParticipant)?}?`，**必填**）：选项取值：「参与者」。
    - `options`（`CcbVariableMutationOptions?`，**必填**）：字段：「选项」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbVariablesApi.set_string_notifying -->
#### `CcbVariablesApi.set_string_notifying(character, key, value)` {#ccbvariablesapi-set_string_notifying}

设置「字符串 notifying」。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `key`（`string`，**必填**）：文本或 ID：「键」。
    - `value`（`string`，**必填**）：文本或 ID：「值」。
- **返回值**
    - 无返回值（仅执行操作）

### CcbVehicleDefinitionPage

<!-- ccb-lua-class:CcbVehicleDefinitionPage -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16676</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16676)

用于描述「载具定义分页」的平台接口或数据结构。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>items</code> | <code>CcbVehicleDefinitionSnapshot[]</code> | 当前页返回的结果数组。 |
| <code>offset</code> | <code>integer</code> | 数值配置：设置或读取「偏移」。 |
| <code>limit</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>total</code> | <code>integer</code> | 匹配条件的总条目数。 |
| <code>returned</code> | <code>integer</code> | 当前这一页实际返回的条目数。 |
| <code>has_more</code> | <code>boolean</code> | 布尔开关：设置或读取「是否拥有 more」。 |

### CcbVehicleDefinitionQueryOptions

<!-- ccb-lua-class:CcbVehicleDefinitionQueryOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:436</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L436)

用于描述「载具定义查询选项」的平台接口或数据结构。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「偏移」。 |
| <code>limit?</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>query?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「查询」。 |

### CcbVehicleDefinitionSnapshot

<!-- ccb-lua-class:CcbVehicleDefinitionSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16671</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16671)

用于描述「载具定义快照」的平台接口或数据结构。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>GameId</code> | 唯一标识 ID。 |
| <code>name</code> | <code>string</code> | 显示名称（或稳定名称）。 |
| <code>parts</code> | <code>integer</code> | 数值配置：设置或读取「部件」。 |

### CcbVehiclePartMutationResult

<!-- ccb-lua-class:CcbVehiclePartMutationResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16695</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16695)

用于描述「载具部件突变结果」的平台接口或数据结构。

**字段 (7):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>changed</code> | <code>boolean</code> | 布尔开关：设置或读取「变更」。 |
| <code>before?</code> | <code>CcbVehiclePartSnapshot</code> | 字段（可选）：设置或读取「之前」。 |
| <code>after?</code> | <code>CcbVehiclePartSnapshot</code> | 字段（可选）：设置或读取「之后」。 |
| <code>vehicle</code> | <code>GameHandle</code> | 临时引用编号（`GameHandle`）：设置或读取「载具」。 |
| <code>part?</code> | <code>GameHandle</code> | 临时引用编号（`GameHandle`）（可选）：设置或读取「部件」。 |
| <code>part_stale</code> | <code>boolean</code> | 布尔开关：设置或读取「部件 stale」。 |
| <code>part_error?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「部件错误」。 |

### CcbVehiclePartPageOptions

<!-- ccb-lua-class:CcbVehiclePartPageOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:441</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L441)

用于描述「载具部件分页选项」的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「偏移」。 |
| <code>limit?</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |

### CcbVehiclePartServiceResult

<!-- ccb-lua-class:CcbVehiclePartServiceResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16704</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16704)

用于描述「载具部件 service 结果」的平台接口或数据结构。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>status</code> | <code>&quot;cancelled&quot;&#124;&quot;no_vehicle&quot;&#124;&quot;no_value&quot;&#124;&quot;no_output&quot;&#124;&quot;payment_cancelled&quot;&#124;&quot;invalidated&quot;&#124;&quot;repairing&quot;&#124;&quot;removing&quot;&#124;&quot;installing&quot;</code> | 选项取值：设置或读取「状态」。 |

### CcbVehiclePartSnapshot

<!-- ccb-lua-class:CcbVehiclePartSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16618</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16618)

用于描述「载具部件快照」的平台接口或数据结构。

**字段 (24):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>handle?</code> | <code>GameHandle</code> | 临时引用编号（`GameHandle`）（可选）：设置或读取「临时句柄」。 |
| <code>vehicle</code> | <code>GameHandle</code> | 临时引用编号（`GameHandle`）：设置或读取「载具」。 |
| <code>part_uid?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「部件唯一编号」。 |
| <code>index</code> | <code>integer</code> | 数值配置：设置或读取「索引」。 |
| <code>id</code> | <code>GameId</code> | 唯一标识 ID。 |
| <code>location</code> | <code>GameId</code> | 强类型游戏 ID：设置或读取「位置」。 |
| <code>name</code> | <code>string</code> | 显示名称（或稳定名称）。 |
| <code>mount</code> | <code>table&lt;string, integer&gt;</code> | 映射配置表：设置或读取「坐骑」。 |
| <code>position</code> | <code>TripointCoord</code> | 三维地图坐标：设置或读取「坐标」。 |
| <code>variant</code> | <code>string</code> | 文本或 ID：设置或读取「variant」。 |
| <code>direction_degrees</code> | <code>number</code> | 数值配置：设置或读取「方向 degrees」。 |
| <code>hp</code> | <code>integer</code> | 数值配置：设置或读取「生命值」。 |
| <code>durability</code> | <code>integer</code> | 数值配置：设置或读取「durability」。 |
| <code>damage_percent</code> | <code>number</code> | 数值配置：设置或读取「伤害 percent」。 |
| <code>broken</code> | <code>boolean</code> | 布尔开关：设置或读取「broken」。 |
| <code>available</code> | <code>boolean</code> | 布尔开关：设置或读取「可用」。 |
| <code>enabled</code> | <code>boolean</code> | 是否启用。 |
| <code>removed</code> | <code>boolean</code> | 布尔开关：设置或读取「removed」。 |
| <code>fake</code> | <code>boolean</code> | 布尔开关：设置或读取「fake」。 |
| <code>engine?</code> | <code>table&lt;string, any&gt;</code> | 映射配置表（可选）：设置或读取「engine」。 |
| <code>transmission?</code> | <code>VehiclePartTransmissionOptions</code> | 字段（可选）：设置或读取「transmission」。 |
| <code>tire?</code> | <code>VehiclePartTireOptions</code> | 字段（可选）：设置或读取「tire」。 |
| <code>features</code> | <code>table&lt;string, boolean&gt;</code> | 映射配置表：设置或读取「features」。 |
| <code>ammo?</code> | <code>table&lt;string, any&gt;</code> | 映射配置表（可选）：设置或读取「弹药」。 |

### CcbVehiclePartsPage

<!-- ccb-lua-class:CcbVehiclePartsPage -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16644</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16644)

用于描述「载具部件分页」的平台接口或数据结构。

**字段 (8):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>items</code> | <code>CcbVehiclePartSnapshot[]</code> | 当前页返回的结果数组。 |
| <code>offset</code> | <code>integer</code> | 数值配置：设置或读取「偏移」。 |
| <code>limit</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>total</code> | <code>integer</code> | 匹配条件的总条目数。 |
| <code>returned</code> | <code>integer</code> | 当前这一页实际返回的条目数。 |
| <code>has_more</code> | <code>boolean</code> | 布尔开关：设置或读取「是否拥有 more」。 |
| <code>include_fake</code> | <code>boolean</code> | 布尔开关：设置或读取「include fake」。 |
| <code>include_removed</code> | <code>boolean</code> | 布尔开关：设置或读取「include removed」。 |

### CcbVehicleSnapshot

<!-- ccb-lua-class:CcbVehicleSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16654</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16654)

用于描述「载具快照」的平台接口或数据结构。

**字段 (15):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>name</code> | <code>string</code> | 显示名称（或稳定名称）。 |
| <code>display_name</code> | <code>string</code> | 文本或 ID：设置或读取「显示名称」。 |
| <code>prototype</code> | <code>GameId</code> | 强类型游戏 ID：设置或读取「prototype」。 |
| <code>position</code> | <code>TripointCoord</code> | 三维地图坐标：设置或读取「坐标」。 |
| <code>parts</code> | <code>integer</code> | 数值配置：设置或读取「部件」。 |
| <code>real_parts</code> | <code>integer</code> | 数值配置：设置或读取「小数部件」。 |
| <code>power</code> | <code>table&lt;string, any&gt;</code> | 映射配置表：设置或读取「威力」。 |
| <code>owner?</code> | <code>GameId</code> | 强类型游戏 ID（可选）：设置或读取「所属方」。 |
| <code>old_owner?</code> | <code>GameId</code> | 强类型游戏 ID（可选）：设置或读取「旧所属方」。 |
| <code>unloaded_mass</code> | <code>UnitValue</code> | 字段：设置或读取「unloaded 重量」。 |
| <code>friendly_passengers</code> | <code>integer</code> | 数值配置：设置或读取「友好 passengers」。 |
| <code>hostile_passengers</code> | <code>integer</code> | 数值配置：设置或读取「hostile passengers」。 |
| <code>state</code> | <code>table&lt;string, any&gt;</code> | 映射配置表：设置或读取「状态」。 |
| <code>motion</code> | <code>table&lt;string, any&gt;</code> | 映射配置表：设置或读取「motion」。 |
| <code>lift</code> | <code>table&lt;string, any&gt;</code> | 映射配置表：设置或读取「lift」。 |

### CcbVehicleSpawnOptions

<!-- ccb-lua-class:CcbVehicleSpawnOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16684</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16684)

用于描述「载具生成选项」的平台接口或数据结构。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>rotation_degrees?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「rotation degrees」。 |
| <code>fuel_percent?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「燃料 percent」。 |
| <code>status?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「状态」。 |
| <code>merge_wrecks?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「合并 wrecks」。 |
| <code>owner?</code> | <code>GameId</code> | 强类型游戏 ID（可选）：设置或读取「所属方」。 |

### CcbVehicleSpawnResult

<!-- ccb-lua-class:CcbVehicleSpawnResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16691</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16691)

用于描述「载具生成结果」的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>handle</code> | <code>GameHandle</code> | 临时引用编号（`GameHandle`）：设置或读取「临时句柄」。 |
| <code>vehicle</code> | <code>CcbVehicleSnapshot</code> | 字段：设置或读取「载具」。 |

### CcbVehicleStopOptions

<!-- ccb-lua-class:CcbVehicleStopOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:445</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L445)

用于描述「载具 stop 选项」的平台接口或数据结构。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>disable_cruise?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「禁用 cruise」。 |

### CcbVehicleTeleportOptions

<!-- ccb-lua-class:CcbVehicleTeleportOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16810</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16810)

用于描述「载具 teleport 选项」的平台接口或数据结构。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>force?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「强制」。 |

### CcbVehicleValueOptions

<!-- ccb-lua-class:CcbVehicleValueOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:448</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L448)

用于描述「载具值选项」的平台接口或数据结构。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>post_cataclysm?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「后置 cataclysm」。 |

### CcbVehiclesApi

<!-- ccb-lua-class:CcbVehiclesApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16708</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16708)

与「载具」相关的服务接口集合。

**函数与方法 (22):**

<!-- ccb-lua-function:CcbVehiclesApi.definition -->
#### `CcbVehiclesApi.definition(id)` {#ccbvehiclesapi-definition}

执行「定义」操作。

- **参数**
    - `id`（`GameId`，**必填**）：强类型游戏 ID：「ID」。
- **返回值**
    - `CcbVehicleDefinitionSnapshot`：字段。

<!-- ccb-lua-function:CcbVehiclesApi.definitions -->
#### `CcbVehiclesApi.definitions(options)` {#ccbvehiclesapi-definitions}

执行「定义」操作。

- **参数**
    - `options`（`CcbVehicleDefinitionQueryOptions`，可选）：字段：「选项」。
- **返回值**
    - `CcbVehicleDefinitionPage`：字段。

<!-- ccb-lua-function:CcbVehiclesApi.destroy -->
#### `CcbVehiclesApi.destroy(vehicle)` {#ccbvehiclesapi-destroy}

执行「destroy」操作。

- **参数**
    - `vehicle`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「载具」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbVehiclesApi.fuels -->
#### `CcbVehiclesApi.fuels(vehicle)` {#ccbvehiclesapi-fuels}

执行「fuels」操作。

- **参数**
    - `vehicle`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「载具」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbVehiclesApi.get -->
#### `CcbVehiclesApi.get(vehicle)` {#ccbvehiclesapi-get}

执行「读取」操作。

- **参数**
    - `vehicle`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「载具」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbVehiclesApi.has_part_flag -->
#### `CcbVehiclesApi.has_part_flag(vehicle, flag, enabled)` {#ccbvehiclesapi-has_part_flag}

判断是否拥有或存在「部件标记」。

- **参数**
    - `vehicle`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「载具」。
    - `flag`（`string`，**必填**）：文本或 ID：「标记」。
    - `enabled`（`boolean`，可选）：布尔开关：「已启用」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbVehiclesApi.is_player_controlling -->
#### `CcbVehiclesApi.is_player_controlling(vehicle)` {#ccbvehiclesapi-is_player_controlling}

检查是否满足「玩家 controlling」。

- **参数**
    - `vehicle`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「载具」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbVehiclesApi.loaded -->
#### `CcbVehiclesApi.loaded(options)` {#ccbvehiclesapi-loaded}

执行「已加载」操作。

- **参数**
    - `options`（`CcbVehiclesLoadedOptions`，可选）：字段：「选项」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbVehiclesApi.open_part_service -->
#### `CcbVehiclesApi.open_part_service(vehicle, mechanic, repair_multiplier, install_multiplier)` {#ccbvehiclesapi-open_part_service}

执行「打开部件 service」操作。

- **参数**
    - `vehicle`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「载具」。
    - `mechanic`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「mechanic」。
    - `repair_multiplier`（`number`，可选）：数值配置：「repair 倍率」。
    - `install_multiplier`（`number`，可选）：数值配置：「安装倍率」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbVehiclesApi.parts -->
#### `CcbVehiclesApi.parts(vehicle, options)` {#ccbvehiclesapi-parts}

执行「部件」操作。

- **参数**
    - `vehicle`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「载具」。
    - `options`（`CcbVehiclePartPageOptions`，可选）：字段：「选项」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbVehiclesApi.prototype_value -->
#### `CcbVehiclesApi.prototype_value(id, post_cataclysm)` {#ccbvehiclesapi-prototype_value}

执行「prototype 值」操作。

- **参数**
    - `id`（`GameId`，**必填**）：强类型游戏 ID：「ID」。
    - `post_cataclysm`（`boolean`，可选）：布尔开关：「后置 cataclysm」。
- **返回值**
    - `integer`：数值配置。

<!-- ccb-lua-function:CcbVehiclesApi.quote_full_repair -->
#### `CcbVehiclesApi.quote_full_repair(vehicle, mechanic, repair_multiplier)` {#ccbvehiclesapi-quote_full_repair}

执行「询价 full repair」操作。

- **参数**
    - `vehicle`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「载具」。
    - `mechanic`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「mechanic」。
    - `repair_multiplier`（`number`，可选）：数值配置：「repair 倍率」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbVehiclesApi.rename -->
#### `CcbVehiclesApi.rename(vehicle, name)` {#ccbvehiclesapi-rename}

执行「rename」操作。

- **参数**
    - `vehicle`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「载具」。
    - `name`（`string`，**必填**）：文本或 ID：「名称」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbVehiclesApi.set_cruise_velocity -->
#### `CcbVehiclesApi.set_cruise_velocity(vehicle, velocity)` {#ccbvehiclesapi-set_cruise_velocity}

设置「cruise velocity」。

- **参数**
    - `vehicle`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「载具」。
    - `velocity`（`integer`，**必填**）：数值配置：「velocity」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbVehiclesApi.set_owner -->
#### `CcbVehiclesApi.set_owner(vehicle, owner)` {#ccbvehiclesapi-set_owner}

设置「所属方」。

- **参数**
    - `vehicle`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「载具」。
    - `owner`（`GameId`，**必填**）：强类型游戏 ID：「所属方」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbVehiclesApi.set_part_enabled -->
#### `CcbVehiclesApi.set_part_enabled(vehicle, part, enabled)` {#ccbvehiclesapi-set_part_enabled}

设置「部件已启用」。

- **参数**
    - `vehicle`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「载具」。
    - `part`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「部件」。
    - `enabled`（`boolean`，**必填**）：布尔开关：「已启用」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbVehiclesApi.set_tracking -->
#### `CcbVehiclesApi.set_tracking(vehicle, enabled)` {#ccbvehiclesapi-set_tracking}

设置「tracking」。

- **参数**
    - `vehicle`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「载具」。
    - `enabled`（`boolean`，**必填**）：布尔开关：「已启用」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbVehiclesApi.spawn -->
#### `CcbVehiclesApi.spawn(prototype, position, options)` {#ccbvehiclesapi-spawn}

执行「生成」操作。

- **参数**
    - `prototype`（`GameId`，**必填**）：强类型游戏 ID：「prototype」。
    - `position`（`TripointCoord`，**必填**）：三维地图坐标：「坐标」。
    - `options`（`CcbVehicleSpawnOptions`，可选）：字段：「选项」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbVehiclesApi.start_full_repair -->
#### `CcbVehiclesApi.start_full_repair(vehicle, mechanic, repair_multiplier)` {#ccbvehiclesapi-start_full_repair}

执行「开始 full repair」操作。

- **参数**
    - `vehicle`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「载具」。
    - `mechanic`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「mechanic」。
    - `repair_multiplier`（`number`，可选）：数值配置：「repair 倍率」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbVehiclesApi.stop -->
#### `CcbVehiclesApi.stop(vehicle, options)` {#ccbvehiclesapi-stop}

执行「stop」操作。

- **参数**
    - `vehicle`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「载具」。
    - `options`（`CcbVehicleStopOptions`，可选）：字段：「选项」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbVehiclesApi.teleport -->
#### `CcbVehiclesApi.teleport(vehicle, destination, options)` {#ccbvehiclesapi-teleport}

执行「teleport」操作。

- **参数**
    - `vehicle`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「载具」。
    - `destination`（`TripointCoord`，**必填**）：三维地图坐标：「目标位置」。
    - `options`（`CcbVehicleTeleportOptions`，可选）：字段：「选项」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbVehiclesApi.value -->
#### `CcbVehiclesApi.value(vehicle, options)` {#ccbvehiclesapi-value}

执行「值」操作。

- **参数**
    - `vehicle`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「载具」。
    - `options`（`CcbVehicleValueOptions`，可选）：字段：「选项」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

### CcbVehiclesLoadedOptions

<!-- ccb-lua-class:CcbVehiclesLoadedOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16804</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16804)

用于描述「载具已加载选项」的平台接口或数据结构。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>center?</code> | <code>TripointCoord</code> | 三维地图坐标（可选）：设置或读取「中心」。 |
| <code>radius?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「半径」。 |
| <code>z_min?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「z 最小」。 |
| <code>z_max?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「z 最大」。 |

### CcbVisibleMonsterSummary

<!-- ccb-lua-class:CcbVisibleMonsterSummary -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:20611</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20611)

用于描述「可见怪物 summary」的平台接口或数据结构。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>direction</code> | <code>string</code> | 文本或 ID：设置或读取「方向」。 |
| <code>count</code> | <code>integer</code> | 数值配置：设置或读取「数量」。 |
| <code>type_count</code> | <code>integer</code> | 数值配置：设置或读取「类型数量」。 |
| <code>present</code> | <code>boolean</code> | 布尔开关：设置或读取「present」。 |
| <code>dangerous</code> | <code>boolean</code> | 布尔开关：设置或读取「dangerous」。 |

### CcbVitaminDefinitionQuery

<!-- ccb-lua-class:CcbVitaminDefinitionQuery -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:20766</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20766)

用于描述「维生素定义查询」的平台接口或数据结构。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「偏移」。 |
| <code>limit?</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>query?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「查询」。 |
| <code>order?</code> | <code>&quot;id&quot;&#124;&quot;native&quot;</code> | 选项取值（可选）：设置或读取「顺序」。 |

### CcbVitaminStateQueryOptions

<!-- ccb-lua-class:CcbVitaminStateQueryOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:20772</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20772)

用于描述「维生素状态查询选项」的平台接口或数据结构。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「偏移」。 |
| <code>limit?</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>query?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「查询」。 |

### CcbVitaminsApi

<!-- ccb-lua-class:CcbVitaminsApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:20777</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20777)

与「维生素」相关的服务接口集合。

**函数与方法 (7):**

<!-- ccb-lua-function:CcbVitaminsApi.definition -->
#### `CcbVitaminsApi.definition(id)` {#ccbvitaminsapi-definition}

执行「定义」操作。

- **参数**
    - `id`（`GameId`，**必填**）：强类型游戏 ID：「ID」。
- **返回值**
    - `table`：映射配置表。

<!-- ccb-lua-function:CcbVitaminsApi.definitions -->
#### `CcbVitaminsApi.definitions(options)` {#ccbvitaminsapi-definitions}

执行「定义」操作。

- **参数**
    - `options`（`CcbVitaminDefinitionQuery`，可选）：字段：「选项」。
- **返回值**
    - `table`：映射配置表。

<!-- ccb-lua-function:CcbVitaminsApi.get -->
#### `CcbVitaminsApi.get(character, id)` {#ccbvitaminsapi-get}

执行「读取」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `id`（`GameId`，**必填**）：强类型游戏 ID：「ID」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbVitaminsApi.list -->
#### `CcbVitaminsApi.list(character, options)` {#ccbvitaminsapi-list}

列出当前条目。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `options`（`CcbVitaminStateQueryOptions`，可选）：字段：「选项」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbVitaminsApi.modify -->
#### `CcbVitaminsApi.modify(character, id, delta)` {#ccbvitaminsapi-modify}

执行「修改」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `id`（`GameId`，**必填**）：强类型游戏 ID：「ID」。
    - `delta`（`integer`，**必填**）：数值配置：「变化量」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbVitaminsApi.reset_daily -->
#### `CcbVitaminsApi.reset_daily(character, id)` {#ccbvitaminsapi-reset_daily}

重置「daily」。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `id`（`GameId`，**必填**）：强类型游戏 ID：「ID」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbVitaminsApi.set -->
#### `CcbVitaminsApi.set(character, id, amount)` {#ccbvitaminsapi-set}

执行「设置」操作。

- **参数**
    - `character`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「角色」。
    - `id`（`GameId`，**必填**）：强类型游戏 ID：「ID」。
    - `amount`（`integer`，**必填**）：数值配置：「数量」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

### CcbWeatherApi

<!-- ccb-lua-class:CcbWeatherApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15630</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15630)

天气服务：查询当前天气与预报，或临时覆盖温度、光照、风力和天气类型。

**函数与方法 (21):**

<!-- ccb-lua-function:CcbWeatherApi.activate_lightning -->
#### `CcbWeatherApi.activate_lightning()` {#ccbweatherapi-activate_lightning}

执行「激活闪电」操作。

- **参数**
    - 无需传参
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbWeatherApi.append_light_event -->
#### `CcbWeatherApi.append_light_event(level, duration, key)` {#ccbweatherapi-append_light_event}

执行「追加光照事件」操作。

- **参数**
    - `level`（`integer`，**必填**）：数值配置：「等级」。
    - `duration`（`TimeDuration`，**必填**）：时长对象：「时长」。
    - `key`（`string`，可选）：文本或 ID：「键」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbWeatherApi.clear_override -->
#### `CcbWeatherApi.clear_override()` {#ccbweatherapi-clear_override}

移除或清除「覆盖」。

- **参数**
    - 无需传参
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbWeatherApi.clear_overrides -->
#### `CcbWeatherApi.clear_overrides()` {#ccbweatherapi-clear_overrides}

移除或清除「覆盖」。

- **参数**
    - 无需传参
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbWeatherApi.clear_temperature_override -->
#### `CcbWeatherApi.clear_temperature_override()` {#ccbweatherapi-clear_temperature_override}

移除或清除「温度覆盖」。

- **参数**
    - 无需传参
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbWeatherApi.current -->
#### `CcbWeatherApi.current()` {#ccbweatherapi-current}

读取当前天气状态。

- **参数**
    - 无需传参
- **返回值**
    - 返回 `CcbResult`。
- **常见用法**（读取当前天气状态）

  ```lua
  local ccb = require("ccb")
  local weather = ccb.services.weather.current()
  if weather.ok then
      -- 读取 weather.value 里的天气详情
  end
  ```

<!-- ccb-lua-function:CcbWeatherApi.forecast -->
#### `CcbWeatherApi.forecast(options)` {#ccbweatherapi-forecast}

执行「预报」操作。

- **参数**
    - `options`（`CcbWeatherForecastOptions`，可选）：字段：「选项」。
- **返回值**
    - `CcbWeatherForecastPage`：字段。

<!-- ccb-lua-function:CcbWeatherApi.generator -->
#### `CcbWeatherApi.generator()` {#ccbweatherapi-generator}

执行「生成器」操作。

- **参数**
    - 无需传参
- **返回值**
    - `CcbWeatherGeneratorSnapshot`：字段。

<!-- ccb-lua-function:CcbWeatherApi.limits -->
#### `CcbWeatherApi.limits()` {#ccbweatherapi-limits}

执行「上限」操作。

- **参数**
    - 无需传参
- **返回值**
    - `CcbWeatherLimits`：字段。

<!-- ccb-lua-function:CcbWeatherApi.override_light -->
#### `CcbWeatherApi.override_light(level, duration, key)` {#ccbweatherapi-override_light}

执行「覆盖光照」操作。

- **参数**
    - `level`（`integer`，**必填**）：数值配置：「等级」。
    - `duration`（`TimeDuration`，**必填**）：时长对象：「时长」。
    - `key`（`string`，可选）：文本或 ID：「键」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbWeatherApi.refresh -->
#### `CcbWeatherApi.refresh()` {#ccbweatherapi-refresh}

执行「刷新」操作。

- **参数**
    - 无需传参
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbWeatherApi.request_update -->
#### `CcbWeatherApi.request_update()` {#ccbweatherapi-request_update}

执行「请求更新」操作。

- **参数**
    - 无需传参
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbWeatherApi.set_current_temperature -->
#### `CcbWeatherApi.set_current_temperature(temperature)` {#ccbweatherapi-set_current_temperature}

设置「当前温度」。

- **参数**
    - `temperature`（`UnitValue`，**必填**）：字段：「温度」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbWeatherApi.set_humidity -->
#### `CcbWeatherApi.set_humidity(humidity)` {#ccbweatherapi-set_humidity}

设置「湿度」。

- **参数**
    - `humidity`（`number`，**必填**）：数值配置：「湿度」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbWeatherApi.set_override -->
#### `CcbWeatherApi.set_override(id)` {#ccbweatherapi-set_override}

设置「覆盖」。

- **参数**
    - `id`（`GameId`，**必填**）：强类型游戏 ID：「ID」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbWeatherApi.set_pressure -->
#### `CcbWeatherApi.set_pressure(pressure)` {#ccbweatherapi-set_pressure}

设置「pressure」。

- **参数**
    - `pressure`（`number`，**必填**）：数值配置：「pressure」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbWeatherApi.set_temperature_override -->
#### `CcbWeatherApi.set_temperature_override(temperature)` {#ccbweatherapi-set_temperature_override}

设置「温度覆盖」。

- **参数**
    - `temperature`（`UnitValue`，**必填**）：字段：「温度」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbWeatherApi.set_wind -->
#### `CcbWeatherApi.set_wind(options)` {#ccbweatherapi-set_wind}

设置「风力」。

- **参数**
    - `options`（`CcbWeatherWindOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbWeatherApi.set_windpower -->
#### `CcbWeatherApi.set_windpower(windpower)` {#ccbweatherapi-set_windpower}

设置「风力」。

- **参数**
    - `windpower`（`number`，**必填**）：数值配置：「风力」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbWeatherApi.type -->
#### `CcbWeatherApi.type(id)` {#ccbweatherapi-type}

执行「类型」操作。

- **参数**
    - `id`（`GameId`，**必填**）：强类型游戏 ID：「ID」。
- **返回值**
    - `CcbWeatherTypeSnapshot`：字段。

<!-- ccb-lua-function:CcbWeatherApi.types -->
#### `CcbWeatherApi.types(options)` {#ccbweatherapi-types}

执行「类型」操作。

- **参数**
    - `options`（`CcbWeatherListOptions`，可选）：字段：「选项」。
- **返回值**
    - `CcbWeatherListPage`：字段。

### CcbWeatherCurrentSnapshot

<!-- ccb-lua-class:CcbWeatherCurrentSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15551</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15551)

用于描述「天气当前快照」的平台接口或数据结构。

**字段 (14):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>weather</code> | <code>GameId</code> | 强类型游戏 ID：设置或读取「天气」。 |
| <code>type?</code> | <code>CcbWeatherTypeSnapshot</code> | 字段（可选）：设置或读取「类型」。 |
| <code>temperature</code> | <code>UnitValue</code> | 字段：设置或读取「温度」。 |
| <code>temperature_c</code> | <code>number</code> | 数值配置：设置或读取「温度 c」。 |
| <code>wind_speed_mph</code> | <code>integer</code> | 数值配置：设置或读取「风力速度 mph」。 |
| <code>wind_direction_degrees</code> | <code>integer</code> | 数值配置：设置或读取「风力方向 degrees」。 |
| <code>next_update</code> | <code>TimePoint</code> | 时刻对象：设置或读取「下一个更新」。 |
| <code>changed</code> | <code>boolean</code> | 布尔开关：设置或读取「变更」。 |
| <code>lightning_active</code> | <code>boolean</code> | 布尔开关：设置或读取「闪电启用」。 |
| <code>weather_override?</code> | <code>GameId</code> | 强类型游戏 ID（可选）：设置或读取「天气覆盖」。 |
| <code>temperature_override?</code> | <code>UnitValue</code> | 字段（可选）：设置或读取「温度覆盖」。 |
| <code>wind_speed_override_mph?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「风力速度覆盖 mph」。 |
| <code>wind_direction_override_degrees?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「风力方向覆盖 degrees」。 |
| <code>precise</code> | <code>CcbWeatherPointSnapshot</code> | 字段：设置或读取「precise」。 |

### CcbWeatherForecastOptions

<!-- ccb-lua-class:CcbWeatherForecastOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15598</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15598)

用于描述「天气预报选项」的平台接口或数据结构。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>start?</code> | <code>TimePoint</code> | 时刻对象（可选）：设置或读取「开始」。 |
| <code>position?</code> | <code>TripointCoord</code> | 三维地图坐标（可选）：设置或读取「坐标」。 |
| <code>step?</code> | <code>TimeDuration</code> | 时长对象（可选）：设置或读取「步骤」。 |
| <code>limit?</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>respect_override?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「respect 覆盖」。 |

### CcbWeatherForecastPage

<!-- ccb-lua-class:CcbWeatherForecastPage -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15605</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15605)

用于描述「天气预报分页」的平台接口或数据结构。

**字段 (7):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>items</code> | <code>CcbWeatherPointSnapshot[]</code> | 当前页返回的结果数组。 |
| <code>returned</code> | <code>integer</code> | 当前这一页实际返回的条目数。 |
| <code>limit</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>start</code> | <code>TimePoint</code> | 时刻对象：设置或读取「开始」。 |
| <code>step</code> | <code>TimeDuration</code> | 时长对象：设置或读取「步骤」。 |
| <code>position</code> | <code>TripointCoord</code> | 三维地图坐标：设置或读取「坐标」。 |
| <code>respected_override</code> | <code>boolean</code> | 布尔开关：设置或读取「respected 覆盖」。 |

### CcbWeatherGeneratorSnapshot

<!-- ccb-lua-class:CcbWeatherGeneratorSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15583</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15583)

用于描述「天气生成器快照」的平台接口或数据结构。

**字段 (13):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>climate_station</code> | <code>string</code> | 文本或 ID：设置或读取「气候 station」。 |
| <code>id</code> | <code>GameId</code> | 唯一标识 ID。 |
| <code>loaded</code> | <code>boolean</code> | 布尔开关：设置或读取「已加载」。 |
| <code>base_temperature_c</code> | <code>number</code> | 数值配置：设置或读取「基础温度 c」。 |
| <code>base_humidity</code> | <code>number</code> | 数值配置：设置或读取「基础湿度」。 |
| <code>base_pressure</code> | <code>number</code> | 数值配置：设置或读取「基础 pressure」。 |
| <code>base_wind_mph</code> | <code>number</code> | 数值配置：设置或读取「基础风力 mph」。 |
| <code>wind_distribution_peaks</code> | <code>integer</code> | 数值配置：设置或读取「风力 distribution peaks」。 |
| <code>wind_season_variation</code> | <code>integer</code> | 数值配置：设置或读取「风力季节 variation」。 |
| <code>seasonal</code> | <code>CcbWeatherSeasonalSnapshot</code> | 字段：设置或读取「seasonal」。 |
| <code>blacklist</code> | <code>CcbWeatherStringPage</code> | 字段：设置或读取「黑名单」。 |
| <code>whitelist</code> | <code>CcbWeatherStringPage</code> | 字段：设置或读取「白名单」。 |
| <code>sorted_weather</code> | <code>CcbWeatherTypeIdPage</code> | 字段：设置或读取「sorted 天气」。 |

### CcbWeatherLightOverrideResult

<!-- ccb-lua-class:CcbWeatherLightOverrideResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15660</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15660)

用于描述「天气光照覆盖结果」的平台接口或数据结构。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>level</code> | <code>integer</code> | 数值配置：设置或读取「等级」。 |
| <code>duration</code> | <code>TimeDuration</code> | 时长对象：设置或读取「时长」。 |
| <code>expires_at</code> | <code>TimePoint</code> | 时刻对象：设置或读取「expires at」。 |
| <code>key</code> | <code>string</code> | 文本或 ID：设置或读取「键」。 |
| <code>accepted</code> | <code>boolean</code> | 布尔开关：设置或读取「accepted」。 |
| <code>replaced</code> | <code>boolean</code> | 布尔开关：设置或读取「replaced」。 |

### CcbWeatherLimits

<!-- ccb-lua-class:CcbWeatherLimits -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15614</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15614)

用于描述「天气上限」的平台接口或数据结构。

**字段 (14):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>catalog_limit</code> | <code>integer</code> | 数值配置：设置或读取「catalog 上限」。 |
| <code>maximum_catalog_offset</code> | <code>integer</code> | 数值配置：设置或读取「最大 catalog 偏移」。 |
| <code>maximum_nested_values</code> | <code>integer</code> | 数值配置：设置或读取「最大 nested 数值」。 |
| <code>forecast_limit</code> | <code>integer</code> | 数值配置：设置或读取「预报上限」。 |
| <code>forecast_minimum_step</code> | <code>TimeDuration</code> | 时长对象：设置或读取「预报最小步骤」。 |
| <code>forecast_maximum_step</code> | <code>TimeDuration</code> | 时长对象：设置或读取「预报最大步骤」。 |
| <code>forecast_maximum_horizon</code> | <code>TimeDuration</code> | 时长对象：设置或读取「预报最大 horizon」。 |
| <code>maximum_wind_speed_mph</code> | <code>integer</code> | 数值配置：设置或读取「最大风力速度 mph」。 |
| <code>maximum_wind_direction_degrees</code> | <code>integer</code> | 数值配置：设置或读取「最大风力方向 degrees」。 |
| <code>maximum_temperature_kelvin</code> | <code>number</code> | 数值配置：设置或读取「最大温度 kelvin」。 |
| <code>maximum_custom_light_level</code> | <code>integer</code> | 数值配置：设置或读取「最大自定义光照等级」。 |
| <code>maximum_custom_light_duration</code> | <code>TimeDuration</code> | 时长对象：设置或读取「最大自定义光照时长」。 |
| <code>maximum_custom_light_key_bytes</code> | <code>integer</code> | 数值配置：设置或读取「最大自定义光照键 bytes」。 |
| <code>maximum_pending_custom_light_events</code> | <code>integer</code> | 数值配置：设置或读取「最大待定自定义光照事件」。 |

### CcbWeatherListOptions

<!-- ccb-lua-class:CcbWeatherListOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15518</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15518)

用于描述「天气列表选项」的平台接口或数据结构。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「偏移」。 |
| <code>limit?</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>query?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「查询」。 |
| <code>dangerous?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「dangerous」。 |
| <code>rains?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「rains」。 |

### CcbWeatherListPage

<!-- ccb-lua-class:CcbWeatherListPage -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15525</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15525)

用于描述「天气列表分页」的平台接口或数据结构。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>items</code> | <code>CcbWeatherTypeSnapshot[]</code> | 当前页返回的结果数组。 |
| <code>total</code> | <code>integer</code> | 匹配条件的总条目数。 |
| <code>returned</code> | <code>integer</code> | 当前这一页实际返回的条目数。 |
| <code>offset</code> | <code>integer</code> | 数值配置：设置或读取「偏移」。 |
| <code>limit</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>truncated</code> | <code>boolean</code> | 结果是否因超过上限而被截断。 |

### CcbWeatherPointSnapshot

<!-- ccb-lua-class:CcbWeatherPointSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15533</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15533)

用于描述「天气点快照」的平台接口或数据结构。

**字段 (16):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>at</code> | <code>TimePoint</code> | 时刻对象：设置或读取「at」。 |
| <code>weather</code> | <code>GameId</code> | 强类型游戏 ID：设置或读取「天气」。 |
| <code>temperature</code> | <code>UnitValue</code> | 字段：设置或读取「温度」。 |
| <code>temperature_c</code> | <code>number</code> | 数值配置：设置或读取「温度 c」。 |
| <code>humidity</code> | <code>number</code> | 数值配置：设置或读取「湿度」。 |
| <code>pressure</code> | <code>number</code> | 数值配置：设置或读取「pressure」。 |
| <code>wind_speed_mph</code> | <code>number</code> | 数值配置：设置或读取「风力速度 mph」。 |
| <code>wind_direction_degrees</code> | <code>integer</code> | 数值配置：设置或读取「风力方向 degrees」。 |
| <code>wind_description</code> | <code>string</code> | 文本或 ID：设置或读取「风力说明」。 |
| <code>position</code> | <code>TripointCoord</code> | 三维地图坐标：设置或读取「坐标」。 |
| <code>precipitation_mm_per_hour</code> | <code>number</code> | 数值配置：设置或读取「precipitation 毫米 per 小时」。 |
| <code>sunlight</code> | <code>number</code> | 数值配置：设置或读取「sunlight」。 |
| <code>sun_irradiance</code> | <code>number</code> | 数值配置：设置或读取「sun irradiance」。 |
| <code>moonlight</code> | <code>number</code> | 数值配置：设置或读取「moonlight」。 |
| <code>is_day</code> | <code>boolean</code> | 布尔开关：设置或读取「是否白天」。 |
| <code>is_night</code> | <code>boolean</code> | 布尔开关：设置或读取「是否夜晚」。 |

### CcbWeatherSeasonModifiers

<!-- ccb-lua-class:CcbWeatherSeasonModifiers -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15573</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15573)

用于描述「天气季节 modifiers」的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>temperature_modifier</code> | <code>integer</code> | 数值配置：设置或读取「温度修正值」。 |
| <code>humidity_modifier</code> | <code>integer</code> | 数值配置：设置或读取「湿度修正值」。 |

### CcbWeatherSeasonalSnapshot

<!-- ccb-lua-class:CcbWeatherSeasonalSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15577</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15577)

用于描述「天气 seasonal 快照」的平台接口或数据结构。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>spring</code> | <code>CcbWeatherSeasonModifiers</code> | 字段：设置或读取「spring」。 |
| <code>summer</code> | <code>CcbWeatherSeasonModifiers</code> | 字段：设置或读取「summer」。 |
| <code>autumn</code> | <code>CcbWeatherSeasonModifiers</code> | 字段：设置或读取「autumn」。 |
| <code>winter</code> | <code>CcbWeatherSeasonModifiers</code> | 字段：设置或读取「winter」。 |

### CcbWeatherSnapshot

<!-- ccb-lua-class:CcbWeatherSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:20643</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20643)

用于描述「天气快照」的平台接口或数据结构。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>temperature_c</code> | <code>number</code> | 数值配置：设置或读取「温度 c」。 |
| <code>wind_speed</code> | <code>number</code> | 数值配置：设置或读取「风力速度」。 |
| <code>wind_direction</code> | <code>number</code> | 数值配置：设置或读取「风力方向」。 |

### CcbWeatherSourcePage

<!-- ccb-lua-class:CcbWeatherSourcePage -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15487</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15487)

用于描述「天气来源分页」的平台接口或数据结构。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>items</code> | <code>CcbWeatherSourceSnapshot[]</code> | 当前页返回的结果数组。 |
| <code>total</code> | <code>integer</code> | 匹配条件的总条目数。 |
| <code>returned</code> | <code>integer</code> | 当前这一页实际返回的条目数。 |
| <code>truncated</code> | <code>boolean</code> | 结果是否因超过上限而被截断。 |

### CcbWeatherSourceSnapshot

<!-- ccb-lua-class:CcbWeatherSourceSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15483</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15483)

用于描述「天气来源快照」的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>weather</code> | <code>GameId</code> | 强类型游戏 ID：设置或读取「天气」。 |
| <code>mod</code> | <code>string</code> | 文本或 ID：设置或读取「Mod」。 |

### CcbWeatherStringPage

<!-- ccb-lua-class:CcbWeatherStringPage -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15567</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15567)

用于描述「天气字符串分页」的平台接口或数据结构。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>items</code> | <code>string[]</code> | 当前页返回的结果数组。 |
| <code>total</code> | <code>integer</code> | 匹配条件的总条目数。 |
| <code>returned</code> | <code>integer</code> | 当前这一页实际返回的条目数。 |
| <code>truncated</code> | <code>boolean</code> | 结果是否因超过上限而被截断。 |

### CcbWeatherTypeIdPage

<!-- ccb-lua-class:CcbWeatherTypeIdPage -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15477</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15477)

用于描述「天气类型 ID 分页」的平台接口或数据结构。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>items</code> | <code>GameId[]</code> | 当前页返回的结果数组。 |
| <code>total</code> | <code>integer</code> | 匹配条件的总条目数。 |
| <code>returned</code> | <code>integer</code> | 当前这一页实际返回的条目数。 |
| <code>truncated</code> | <code>boolean</code> | 结果是否因超过上限而被截断。 |

### CcbWeatherTypeSnapshot

<!-- ccb-lua-class:CcbWeatherTypeSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15493</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15493)

用于描述「天气类型快照」的平台接口或数据结构。

**字段 (23):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>GameId</code> | 唯一标识 ID。 |
| <code>name</code> | <code>string</code> | 显示名称（或稳定名称）。 |
| <code>loaded</code> | <code>boolean</code> | 布尔开关：设置或读取「已加载」。 |
| <code>symbol</code> | <code>string</code> | 在地图或列表中显示的单个字符符号（物品未填时默认 `?`）。 |
| <code>sun_symbol</code> | <code>string</code> | 文本或 ID：设置或读取「sun 符号」。 |
| <code>ranged_penalty</code> | <code>integer</code> | 数值配置：设置或读取「ranged penalty」。 |
| <code>sight_penalty</code> | <code>number</code> | 数值配置：设置或读取「视线 penalty」。 |
| <code>light_modifier</code> | <code>integer</code> | 数值配置：设置或读取「光照修正值」。 |
| <code>light_multiplier</code> | <code>number</code> | 数值配置：设置或读取「光照倍率」。 |
| <code>sun_multiplier</code> | <code>number</code> | 数值配置：设置或读取「sun 倍率」。 |
| <code>sound_attenuation</code> | <code>integer</code> | 数值配置：设置或读取「音效 attenuation」。 |
| <code>dangerous</code> | <code>boolean</code> | 布尔开关：设置或读取「dangerous」。 |
| <code>precipitation</code> | <code>&#x27;none&#x27;&#124;&#x27;very_light&#x27;&#124;&#x27;light&#x27;&#124;&#x27;heavy&#x27;</code> | 选项取值：设置或读取「precipitation」。 |
| <code>precipitation_mm_per_hour</code> | <code>number</code> | 数值配置：设置或读取「precipitation 毫米 per 小时」。 |
| <code>rains</code> | <code>boolean</code> | 布尔开关：设置或读取「rains」。 |
| <code>temperature_modifier_c</code> | <code>number</code> | 数值配置：设置或读取「温度修正值 c」。 |
| <code>priority</code> | <code>integer</code> | 数值配置：设置或读取「优先级」。 |
| <code>tiles_animation</code> | <code>string</code> | 文本或 ID：设置或读取「方格 animation」。 |
| <code>sound_category</code> | <code>&#x27;silent&#x27;&#124;&#x27;drizzle&#x27;&#124;&#x27;rainy&#x27;&#124;&#x27;rainstorm&#x27;&#124;&#x27;thunder&#x27;&#124;&#x27;flurries&#x27;&#124;&#x27;snowstorm&#x27;&#124;&#x27;snow&#x27;&#124;&#x27;portal_storm&#x27;&#124;&#x27;clear&#x27;&#124;&#x27;sunny&#x27;&#124;&#x27;cloudy&#x27;</code> | 选项取值：设置或读取「音效分类」。 |
| <code>duration_min</code> | <code>TimeDuration</code> | 时长对象：设置或读取「时长最小」。 |
| <code>duration_max</code> | <code>TimeDuration</code> | 时长对象：设置或读取「时长最大」。 |
| <code>required_weathers</code> | <code>CcbWeatherTypeIdPage</code> | 字段：设置或读取「必填 weathers」。 |
| <code>sources</code> | <code>CcbWeatherSourcePage</code> | 字段：设置或读取「sources」。 |

### CcbWeatherWindOptions

<!-- ccb-lua-class:CcbWeatherWindOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15654</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15654)

用于描述「天气风力选项」的平台接口或数据结构。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>speed_mph?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「速度 mph」。 |
| <code>direction_degrees?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「方向 degrees」。 |
| <code>clear_speed?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「清除速度」。 |
| <code>clear_direction?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「清除方向」。 |

### CcbWorldApi

<!-- ccb-lua-class:CcbWorldApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:644</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L644)

操作当前局部地图世界的服务：刷物品、查视线、光亮、场强、附近物品和地点搜索。

**函数与方法 (25):**

<!-- ccb-lua-function:CcbWorldApi.bounds -->
#### `CcbWorldApi.bounds()` {#ccbworldapi-bounds}

执行「边界」操作。

- **参数**
    - 无需传参
- **返回值**
    - `table`：映射配置表。

<!-- ccb-lua-function:CcbWorldApi.dimension -->
#### `CcbWorldApi.dimension()` {#ccbworldapi-dimension}

执行「维度」操作。

- **参数**
    - 无需传参
- **返回值**
    - `string`：文本或 ID。

<!-- ccb-lua-function:CcbWorldApi.emit -->
#### `CcbWorldApi.emit(position, emission, chance)` {#ccbworldapi-emit}

执行「释放」操作。

- **参数**
    - `position`（`TripointCoord`，**必填**）：三维地图坐标：「坐标」。
    - `emission`（`string`，**必填**）：文本或 ID：「释放物」。
    - `chance`（`number`，可选）：数值配置：「概率」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbWorldApi.field_strength -->
#### `CcbWorldApi.field_strength(position, field)` {#ccbworldapi-field_strength}

执行「场强度」操作。

- **参数**
    - `position`（`TripointCoord`，**必填**）：三维地图坐标：「坐标」。
    - `field`（`GameId`，**必填**）：强类型游戏 ID：「场」。
- **返回值**
    - `integer`：数值配置。

<!-- ccb-lua-function:CcbWorldApi.find_location -->
#### `CcbWorldApi.find_location(origin, selector, options)` {#ccbworldapi-find_location}

查找「位置」。

- **参数**
    - `origin`（`TripointCoord`，**必填**）：三维地图坐标：「原点」。
    - `selector`（`CcbWorldLocationSelector`，可选）：字段：「选择器」。
    - `options`（`CcbWorldFindLocationOptions`，可选）：字段：「选项」。
- **返回值**
    - `CcbWorldFindLocationResult`：字段。

<!-- ccb-lua-function:CcbWorldApi.has_line_of_sight -->
#### `CcbWorldApi.has_line_of_sight(first, second, range, with_fields)` {#ccbworldapi-has_line_of_sight}

判断是否拥有或存在「连线的视线」。

- **参数**
    - `first`（`TripointCoord`，**必填**）：三维地图坐标：「首个」。
    - `second`（`TripointCoord`，**必填**）：三维地图坐标：「秒」。
    - `range`（`integer`，可选）：数值配置：「范围」。
    - `with_fields`（`boolean`，可选）：布尔开关：「带场」。
- **返回值**
    - `boolean`：布尔开关。

<!-- ccb-lua-function:CcbWorldApi.items_nearby -->
#### `CcbWorldApi.items_nearby(origin, options)` {#ccbworldapi-items_nearby}

执行「物品附近」操作。

- **参数**
    - `origin`（`TripointCoord`，**必填**）：三维地图坐标：「原点」。
    - `options`（`CcbWorldNearbyOptions`，可选）：字段：「选项」。
- **返回值**
    - `table`：映射配置表。

<!-- ccb-lua-function:CcbWorldApi.light_level -->
#### `CcbWorldApi.light_level(position)` {#ccbworldapi-light_level}

执行「光照等级」操作。

- **参数**
    - `position`（`TripointCoord`，**必填**）：三维地图坐标：「坐标」。
- **返回值**
    - `integer`：数值配置。

<!-- ccb-lua-function:CcbWorldApi.override_place_name -->
#### `CcbWorldApi.override_place_name(name, duration, key)` {#ccbworldapi-override_place_name}

执行「覆盖地点名称」操作。

- **参数**
    - `name`（`string`，**必填**）：文本或 ID：「名称」。
    - `duration`（`TimeDuration`，**必填**）：时长对象：「时长」。
    - `key`（`string`，可选）：文本或 ID：「键」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbWorldApi.points_nearby -->
#### `CcbWorldApi.points_nearby(origin, options)` {#ccbworldapi-points_nearby}

执行「点列表附近」操作。

- **参数**
    - `origin`（`TripointCoord`，**必填**）：三维地图坐标：「原点」。
    - `options`（`CcbWorldPointsNearbyOptions`，可选）：字段：「选项」。
- **返回值**
    - `CcbWorldNearbyPointsPage`：字段。

<!-- ccb-lua-function:CcbWorldApi.region -->
#### `CcbWorldApi.region(center, options)` {#ccbworldapi-region}

执行「区域」操作。

- **参数**
    - `center`（`TripointCoord`，**必填**）：三维地图坐标：「中心」。
    - `options`（`CcbWorldRegionOptions`，可选）：字段：「选项」。
- **返回值**
    - `table`：映射配置表。

<!-- ccb-lua-function:CcbWorldApi.remove_item -->
#### `CcbWorldApi.remove_item(position, handle)` {#ccbworldapi-remove_item}

移除或清除「物品」。

- **参数**
    - `position`（`TripointCoord`，**必填**）：三维地图坐标：「坐标」。
    - `handle`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「临时句柄」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbWorldApi.remove_trap -->
#### `CcbWorldApi.remove_trap(position)` {#ccbworldapi-remove_trap}

移除或清除「陷阱」。

- **参数**
    - `position`（`TripointCoord`，**必填**）：三维地图坐标：「坐标」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbWorldApi.reschedule_events -->
#### `CcbWorldApi.reschedule_events(key, delay)` {#ccbworldapi-reschedule_events}

执行「重排事件」操作。

- **参数**
    - `key`（`string`，**必填**）：文本或 ID：「键」。
    - `delay`（`TimeDuration`，**必填**）：时长对象：「延迟」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbWorldApi.schedule_location_copy -->
#### `CcbWorldApi.schedule_location_copy(source, destination, delay, key)` {#ccbworldapi-schedule_location_copy}

执行「预约位置复制」操作。

- **参数**
    - `source`（`TripointCoord`，**必填**）：三维地图坐标：「来源」。
    - `destination`（`TripointCoord`，**必填**）：三维地图坐标：「目标位置」。
    - `delay`（`TimeDuration`，**必填**）：时长对象：「延迟」。
    - `key`（`string|fun():string`，可选）：选项取值：「键」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbWorldApi.schedule_location_revert -->
#### `CcbWorldApi.schedule_location_revert(position, delay, key)` {#ccbworldapi-schedule_location_revert}

执行「预约位置 revert」操作。

- **参数**
    - `position`（`TripointCoord`，**必填**）：三维地图坐标：「坐标」。
    - `delay`（`TimeDuration`，**必填**）：时长对象：「延迟」。
    - `key`（`string|fun():string`，可选）：选项取值：「键」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbWorldApi.spawn_item -->
#### `CcbWorldApi.spawn_item(position, id, quantity, allow_overflow, flags)` {#ccbworldapi-spawn_item}

在指定三维地图坐标上生成一件或多件物品。

- **参数**
    - `position`（`TripointCoord`，**必填**）：目标格坐标 `TripointCoord`。
    - `id`（`GameId`，**必填**）：物品类型 `GameId`。
    - `quantity`（`integer`，**必填**）：生成数量（整数）。
    - `allow_overflow`（`boolean`，可选）：格子满时是否允许溢出到相邻格。
    - `flags`（`GameId[]`，可选）：可选的物品标签 `GameId[]`。
- **返回值**
    - 返回 `CcbResult`。
- **常见用法**（在主角脚下生成 1 件物品）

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

执行「生成物品分组」操作。

- **参数**
    - `position`（`TripointCoord`，**必填**）：三维地图坐标：「坐标」。
    - `group`（`GameId`，**必填**）：强类型游戏 ID：「分组」。
    - `flags`（`string[]`，可选）：列表数组：「标记」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbWorldApi.spawn_item_in_container -->
#### `CcbWorldApi.spawn_item_in_container(position, contents, quantity, container, flags)` {#ccbworldapi-spawn_item_in_container}

执行「生成物品内容器」操作。

- **参数**
    - `position`（`TripointCoord`，**必填**）：三维地图坐标：「坐标」。
    - `contents`（`GameId`，**必填**）：强类型游戏 ID：「内容」。
    - `quantity`（`integer`，**必填**）：数值配置：「数量」。
    - `container`（`GameId`，**必填**）：强类型游戏 ID：「容器」。
    - `flags`（`string[]`，可选）：列表数组：「标记」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbWorldApi.tile_has_flag -->
#### `CcbWorldApi.tile_has_flag(position, layer, flag)` {#ccbworldapi-tile_has_flag}

执行「方格是否拥有标记」操作。

- **参数**
    - `position`（`TripointCoord`，**必填**）：三维地图坐标：「坐标」。
    - `layer`（`string`，**必填**）：文本或 ID：「layer」。
    - `flag`（`string`，**必填**）：文本或 ID：「标记」。
- **返回值**
    - `boolean`：布尔开关。

<!-- ccb-lua-function:CcbWorldApi.to_absolute -->
#### `CcbWorldApi.to_absolute(position)` {#ccbworldapi-to_absolute}

执行「到绝对」操作。

- **参数**
    - `position`（`TripointCoord`，**必填**）：三维地图坐标：「坐标」。
- **返回值**
    - `TripointCoord`：三维地图坐标。

<!-- ccb-lua-function:CcbWorldApi.to_bubble -->
#### `CcbWorldApi.to_bubble(position)` {#ccbworldapi-to_bubble}

执行「到现实气泡」操作。

- **参数**
    - `position`（`TripointCoord`，**必填**）：三维地图坐标：「坐标」。
- **返回值**
    - `TripointCoord`：三维地图坐标。

<!-- ccb-lua-function:CcbWorldApi.transform_line -->
#### `CcbWorldApi.transform_line(first, second, transform_id)` {#ccbworldapi-transform_line}

执行「变形连线」操作。

- **参数**
    - `first`（`TripointCoord`，**必填**）：三维地图坐标：「首个」。
    - `second`（`TripointCoord`，**必填**）：三维地图坐标：「秒」。
    - `transform_id`（`GameId`，**必填**）：强类型游戏 ID：「变形 ID」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbWorldApi.transform_radius -->
#### `CcbWorldApi.transform_radius(position, radius, transform, options)` {#ccbworldapi-transform_radius}

执行「变形半径」操作。

- **参数**
    - `position`（`TripointCoord`，**必填**）：三维地图坐标：「坐标」。
    - `radius`（`integer`，**必填**）：数值配置：「半径」。
    - `transform`（`GameId`，**必填**）：强类型游戏 ID：「变形」。
    - `options`（`CcbWorldTransformRadiusOptions`，可选）：字段：「选项」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbWorldApi.vehicles -->
#### `CcbWorldApi.vehicles(options)` {#ccbworldapi-vehicles}

执行「载具」操作。

- **参数**
    - `options`（`CcbWorldVehicleQueryOptions`，可选）：字段：「选项」。
- **返回值**
    - `table`：映射配置表。

### CcbWorldFindLocationOptions

<!-- ccb-lua-class:CcbWorldFindLocationOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:766</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L766)

用于描述「世界查找位置选项」的平台接口或数据结构。

**字段 (8):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>min_radius?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「最小半径」。 |
| <code>max_radius?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「最大半径」。 |
| <code>target_min_radius?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「目标最小半径」。 |
| <code>target_max_radius?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「目标最大半径」。 |
| <code>distance_origin?</code> | <code>TripointCoord</code> | 三维地图坐标（可选）：设置或读取「距离原点」。 |
| <code>outdoor_only?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「outdoor 仅」。 |
| <code>passable_only?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「passable 仅」。 |
| <code>allow_unloaded_candidates?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「允许 unloaded 候选」。 |

### CcbWorldFindLocationResult

<!-- ccb-lua-class:CcbWorldFindLocationResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:776</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L776)

用于描述「世界查找位置结果」的平台接口或数据结构。

**字段 (8):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>found</code> | <code>boolean</code> | 布尔开关：设置或读取「found」。 |
| <code>selector</code> | <code>string</code> | 文本或 ID：设置或读取「选择器」。 |
| <code>distant_map</code> | <code>boolean</code> | 布尔开关：设置或读取「distant 地图」。 |
| <code>origin</code> | <code>TripointCoord</code> | 三维地图坐标：设置或读取「原点」。 |
| <code>reason?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「原因」。 |
| <code>anchor?</code> | <code>TripointCoord</code> | 三维地图坐标（可选）：设置或读取「anchor」。 |
| <code>position?</code> | <code>TripointCoord</code> | 三维地图坐标（可选）：设置或读取「坐标」。 |
| <code>distance_from_origin?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「距离起始原点」。 |

### CcbWorldLocationCopyResult

<!-- ccb-lua-class:CcbWorldLocationCopyResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:614</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L614)

用于描述「世界位置复制结果」的平台接口或数据结构。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>source</code> | <code>TripointCoord</code> | 三维地图坐标：设置或读取「来源」。 |
| <code>destination</code> | <code>TripointCoord</code> | 三维地图坐标：设置或读取「目标位置」。 |
| <code>when</code> | <code>TimePoint</code> | 时刻对象：设置或读取「条件」。 |
| <code>key?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「键」。 |
| <code>keys</code> | <code>string[]</code> | 列表数组：设置或读取「键列表」。 |
| <code>events</code> | <code>integer</code> | 数值配置：设置或读取「事件」。 |

### CcbWorldLocationRevertResult

<!-- ccb-lua-class:CcbWorldLocationRevertResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:607</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L607)

用于描述「世界位置 revert 结果」的平台接口或数据结构。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>position</code> | <code>TripointCoord</code> | 三维地图坐标：设置或读取「坐标」。 |
| <code>when</code> | <code>TimePoint</code> | 时刻对象：设置或读取「条件」。 |
| <code>key?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「键」。 |
| <code>keys</code> | <code>string[]</code> | 列表数组：设置或读取「键列表」。 |
| <code>events</code> | <code>integer</code> | 数值配置：设置或读取「事件」。 |

### CcbWorldLocationSelector

<!-- ccb-lua-class:CcbWorldLocationSelector -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:762</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L762)

用于描述「世界位置选择器」的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>kind</code> | <code>string</code> | 文本或 ID：设置或读取「类型」。 |
| <code>id?</code> | <code>GameId</code> | 唯一标识 ID。 |

### CcbWorldNearbyOptions

<!-- ccb-lua-class:CcbWorldNearbyOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:631</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L631)

用于描述「世界附近选项」的平台接口或数据结构。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>min_radius?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「最小半径」。 |
| <code>max_radius?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「最大半径」。 |
| <code>offset?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「偏移」。 |
| <code>limit?</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>filters?</code> | <code>table&lt;string, any&gt;</code> | 映射配置表（可选）：设置或读取「filters」。 |

### CcbWorldNearbyPoint

<!-- ccb-lua-class:CcbWorldNearbyPoint -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:592</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L592)

用于描述「世界附近点」的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>position</code> | <code>TripointCoord</code> | 三维地图坐标：设置或读取「坐标」。 |
| <code>distance</code> | <code>integer</code> | 数值配置：设置或读取「距离」。 |

### CcbWorldNearbyPointsPage

<!-- ccb-lua-class:CcbWorldNearbyPointsPage -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:596</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L596)

用于描述「世界附近点列表分页」的平台接口或数据结构。

**字段 (9):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>items</code> | <code>CcbWorldNearbyPoint[]</code> | 当前页返回的结果数组。 |
| <code>origin</code> | <code>TripointCoord</code> | 三维地图坐标：设置或读取「原点」。 |
| <code>min_radius</code> | <code>integer</code> | 数值配置：设置或读取「最小半径」。 |
| <code>max_radius</code> | <code>integer</code> | 数值配置：设置或读取「最大半径」。 |
| <code>offset</code> | <code>integer</code> | 数值配置：设置或读取「偏移」。 |
| <code>limit</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>total</code> | <code>integer</code> | 匹配条件的总条目数。 |
| <code>returned</code> | <code>integer</code> | 当前这一页实际返回的条目数。 |
| <code>has_more</code> | <code>boolean</code> | 布尔开关：设置或读取「是否拥有 more」。 |

### CcbWorldPlaceNameOverrideResult

<!-- ccb-lua-class:CcbWorldPlaceNameOverrideResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:834</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L834)

用于描述「世界地点名称覆盖结果」的平台接口或数据结构。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>name</code> | <code>string</code> | 显示名称（或稳定名称）。 |
| <code>when</code> | <code>TimePoint</code> | 时刻对象：设置或读取「条件」。 |
| <code>key</code> | <code>string</code> | 文本或 ID：设置或读取「键」。 |

### CcbWorldPointsNearbyOptions

<!-- ccb-lua-class:CcbWorldPointsNearbyOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:586</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L586)

用于描述「世界点列表附近选项」的平台接口或数据结构。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>min_radius?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「最小半径」。 |
| <code>max_radius?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「最大半径」。 |
| <code>offset?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「偏移」。 |
| <code>limit?</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |

### CcbWorldRegionOptions

<!-- ccb-lua-class:CcbWorldRegionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:622</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L622)

用于描述「世界区域选项」的平台接口或数据结构。

**字段 (7):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>radius?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「半径」。 |
| <code>radius_z?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「半径 z」。 |
| <code>offset?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「偏移」。 |
| <code>limit?</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>item_limit?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「物品上限」。 |
| <code>field_limit?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「场上限」。 |
| <code>filters?</code> | <code>table&lt;string, any&gt;</code> | 映射配置表（可选）：设置或读取「filters」。 |

### CcbWorldRescheduleEventsResult

<!-- ccb-lua-class:CcbWorldRescheduleEventsResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:847</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L847)

用于描述「世界重排事件结果」的平台接口或数据结构。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>key</code> | <code>string</code> | 文本或 ID：设置或读取「键」。 |
| <code>matched</code> | <code>integer</code> | 数值配置：设置或读取「匹配」。 |
| <code>when</code> | <code>TimePoint</code> | 时刻对象：设置或读取「条件」。 |

### CcbWorldSpawnItemResult

<!-- ccb-lua-class:CcbWorldSpawnItemResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:739</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L739)

用于描述「世界生成物品结果」的平台接口或数据结构。

**字段 (7):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>GameId</code> | 唯一标识 ID。 |
| <code>requested</code> | <code>integer</code> | 数值配置：设置或读取「请求的」。 |
| <code>added</code> | <code>integer</code> | 数值配置：设置或读取「added」。 |
| <code>rejected</code> | <code>integer</code> | 数值配置：设置或读取「rejected」。 |
| <code>count_by_charges</code> | <code>boolean</code> | 布尔开关：设置或读取「数量按充能次数」。 |
| <code>instances</code> | <code>integer</code> | 数值配置：设置或读取「instances」。 |
| <code>items</code> | <code>CcbWorldSpawnedItem[]</code> | 当前页返回的结果数组。 |

### CcbWorldSpawnedItem

<!-- ccb-lua-class:CcbWorldSpawnedItem -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:732</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L732)

用于描述「世界 spawned 物品」的平台接口或数据结构。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>handle</code> | <code>GameHandle</code> | 临时引用编号（`GameHandle`）：设置或读取「临时句柄」。 |
| <code>uid</code> | <code>integer</code> | 数值配置：设置或读取「唯一编号」。 |
| <code>id</code> | <code>GameId</code> | 唯一标识 ID。 |
| <code>name</code> | <code>string</code> | 显示名称（或稳定名称）。 |
| <code>charges</code> | <code>integer</code> | 数值配置：设置或读取「充能次数」。 |

### CcbWorldTransformRadiusOptions

<!-- ccb-lua-class:CcbWorldTransformRadiusOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:792</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L792)

用于描述「世界变形半径选项」的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>delay?</code> | <code>TimeDuration</code> | 时长对象（可选）：设置或读取「延迟」。 |
| <code>key?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「键」。 |

### CcbWorldTransformRadiusResult

<!-- ccb-lua-class:CcbWorldTransformRadiusResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:796</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L796)

用于描述「世界变形半径结果」的平台接口或数据结构。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>position</code> | <code>TripointCoord</code> | 三维地图坐标：设置或读取「坐标」。 |
| <code>radius</code> | <code>integer</code> | 数值配置：设置或读取「半径」。 |
| <code>transform</code> | <code>GameId</code> | 强类型游戏 ID：设置或读取「变形」。 |
| <code>scheduled</code> | <code>boolean</code> | 布尔开关：设置或读取「scheduled」。 |
| <code>when?</code> | <code>TimePoint</code> | 时刻对象（可选）：设置或读取「条件」。 |
| <code>key?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「键」。 |

### CcbWorldVehicleQueryOptions

<!-- ccb-lua-class:CcbWorldVehicleQueryOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:638</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L638)

用于描述「世界载具查询选项」的平台接口或数据结构。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「偏移」。 |
| <code>limit?</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>uses_energy?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「uses 能量」。 |
| <code>filters?</code> | <code>table&lt;string, any&gt;</code> | 映射配置表（可选）：设置或读取「filters」。 |

### CcbZoneCreateOptions

<!-- ccb-lua-class:CcbZoneCreateOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15812</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15812)

用于描述「区域创建选项」的平台接口或数据结构。

**字段 (8):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>name</code> | <code>string</code> | 显示名称（或稳定名称）。 |
| <code>type</code> | <code>GameId</code> | 强类型游戏 ID：设置或读取「类型」。 |
| <code>faction?</code> | <code>GameId</code> | 强类型游戏 ID（可选）：设置或读取「派系」。 |
| <code>start</code> | <code>TripointCoord</code> | 三维地图坐标：设置或读取「开始」。 |
| <code>end</code> | <code>TripointCoord</code> | 三维地图坐标：设置或读取「结束」。 |
| <code>invert?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「invert」。 |
| <code>enabled?</code> | <code>boolean</code> | 是否启用。 |
| <code>kind</code> | <code>&#x27;global&#x27;&#124;&#x27;personal&#x27;</code> | 选项取值：设置或读取「类型」。 |

### CcbZoneListOptions

<!-- ccb-lua-class:CcbZoneListOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15761</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15761)

用于描述「区域列表选项」的平台接口或数据结构。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「偏移」。 |
| <code>limit?</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>query?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「查询」。 |
| <code>faction?</code> | <code>GameId</code> | 强类型游戏 ID（可选）：设置或读取「派系」。 |
| <code>type?</code> | <code>GameId</code> | 强类型游戏 ID（可选）：设置或读取「类型」。 |
| <code>kind?</code> | <code>&#x27;global&#x27;&#124;&#x27;personal&#x27;&#124;&#x27;vehicle&#x27;</code> | 选项取值（可选）：设置或读取「类型」。 |

### CcbZoneListPage

<!-- ccb-lua-class:CcbZoneListPage -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15802</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15802)

用于描述「区域列表分页」的平台接口或数据结构。

**字段 (8):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>items</code> | <code>CcbZoneSnapshot[]</code> | 当前页返回的结果数组。 |
| <code>faction</code> | <code>GameId</code> | 强类型游戏 ID：设置或读取「派系」。 |
| <code>position?</code> | <code>TripointCoord</code> | 三维地图坐标（可选）：设置或读取「坐标」。 |
| <code>offset</code> | <code>integer</code> | 数值配置：设置或读取「偏移」。 |
| <code>limit</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>total</code> | <code>integer</code> | 匹配条件的总条目数。 |
| <code>returned</code> | <code>integer</code> | 当前这一页实际返回的条目数。 |
| <code>has_more</code> | <code>boolean</code> | 布尔开关：设置或读取「是否拥有 more」。 |

### CcbZoneMutationResult

<!-- ccb-lua-class:CcbZoneMutationResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15822</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15822)

用于描述「区域突变结果」的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>changed</code> | <code>boolean</code> | 布尔开关：设置或读取「变更」。 |
| <code>zone</code> | <code>CcbZoneSnapshot</code> | 字段：设置或读取「区域」。 |

### CcbZoneOptionDescription

<!-- ccb-lua-class:CcbZoneOptionDescription -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15769</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15769)

用于描述「区域选项说明」的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>label</code> | <code>string</code> | 界面上显示的按钮或选项文字。 |
| <code>value</code> | <code>string</code> | 操作成功时返回的具体结果数据。 |

### CcbZoneOptionPage

<!-- ccb-lua-class:CcbZoneOptionPage -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15773</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15773)

用于描述「区域选项分页」的平台接口或数据结构。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>items</code> | <code>CcbZoneOptionDescription[]</code> | 当前页返回的结果数组。 |
| <code>total</code> | <code>integer</code> | 匹配条件的总条目数。 |
| <code>returned</code> | <code>integer</code> | 当前这一页实际返回的条目数。 |
| <code>truncated</code> | <code>boolean</code> | 结果是否因超过上限而被截断。 |

### CcbZoneRemoveResult

<!-- ccb-lua-class:CcbZoneRemoveResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15826</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15826)

用于描述「区域移除结果」的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>removed</code> | <code>boolean</code> | 布尔开关：设置或读取「removed」。 |
| <code>zone</code> | <code>CcbZoneSnapshot</code> | 字段：设置或读取「区域」。 |

### CcbZoneSnapshot

<!-- ccb-lua-class:CcbZoneSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15782</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15782)

用于描述「区域快照」的平台接口或数据结构。

**字段 (18):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>token</code> | <code>ZoneToken</code> | 字段：设置或读取「令牌」。 |
| <code>name</code> | <code>string</code> | 显示名称（或稳定名称）。 |
| <code>type</code> | <code>GameId</code> | 强类型游戏 ID：设置或读取「类型」。 |
| <code>type_name</code> | <code>string</code> | 文本或 ID：设置或读取「类型名称」。 |
| <code>faction</code> | <code>GameId</code> | 强类型游戏 ID：设置或读取「派系」。 |
| <code>start</code> | <code>TripointCoord</code> | 三维地图坐标：设置或读取「开始」。 |
| <code>end</code> | <code>TripointCoord</code> | 三维地图坐标：设置或读取「结束」。 |
| <code>relative_start?</code> | <code>TripointCoord</code> | 三维地图坐标（可选）：设置或读取「relative 开始」。 |
| <code>relative_end?</code> | <code>TripointCoord</code> | 三维地图坐标（可选）：设置或读取「relative 结束」。 |
| <code>center</code> | <code>TripointCoord</code> | 三维地图坐标：设置或读取「中心」。 |
| <code>invert</code> | <code>boolean</code> | 布尔开关：设置或读取「invert」。 |
| <code>temporarily_disabled</code> | <code>boolean</code> | 布尔开关：设置或读取「temporarily 已禁用」。 |
| <code>displayed</code> | <code>boolean</code> | 布尔开关：设置或读取「displayed」。 |
| <code>vehicle</code> | <code>boolean</code> | 布尔开关：设置或读取「载具」。 |
| <code>kind</code> | <code>&#x27;global&#x27;&#124;&#x27;personal&#x27;&#124;&#x27;vehicle&#x27;</code> | 选项取值：设置或读取「类型」。 |
| <code>enabled</code> | <code>boolean</code> | 是否启用。 |
| <code>has_options</code> | <code>boolean</code> | 布尔开关：设置或读取「是否拥有选项」。 |
| <code>options</code> | <code>CcbZoneOptionPage</code> | 字段：设置或读取「选项」。 |

### CcbZoneTypeListOptions

<!-- ccb-lua-class:CcbZoneTypeListOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15748</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15748)

用于描述「区域类型列表选项」的平台接口或数据结构。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「偏移」。 |
| <code>limit?</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>query?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「查询」。 |

### CcbZoneTypePage

<!-- ccb-lua-class:CcbZoneTypePage -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15753</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15753)

用于描述「区域类型分页」的平台接口或数据结构。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>items</code> | <code>CcbZoneTypeSnapshot[]</code> | 当前页返回的结果数组。 |
| <code>offset</code> | <code>integer</code> | 数值配置：设置或读取「偏移」。 |
| <code>limit</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>total</code> | <code>integer</code> | 匹配条件的总条目数。 |
| <code>returned</code> | <code>integer</code> | 当前这一页实际返回的条目数。 |
| <code>has_more</code> | <code>boolean</code> | 布尔开关：设置或读取「是否拥有 more」。 |

### CcbZoneTypeSnapshot

<!-- ccb-lua-class:CcbZoneTypeSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15744</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15744)

用于描述「区域类型快照」的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>GameId</code> | 唯一标识 ID。 |
| <code>name</code> | <code>string</code> | 显示名称（或稳定名称）。 |

### CcbZonesApi

<!-- ccb-lua-class:CcbZonesApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15830</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15830)

与「区域」相关的服务接口集合。

**函数与方法 (12):**

<!-- ccb-lua-function:CcbZonesApi.at -->
#### `CcbZonesApi.at(position, options)` {#ccbzonesapi-at}

执行「at」操作。

- **参数**
    - `position`（`TripointCoord`，**必填**）：三维地图坐标：「坐标」。
    - `options`（`CcbZoneListOptions`，可选）：字段：「选项」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbZonesApi.contains -->
#### `CcbZonesApi.contains(token, position)` {#ccbzonesapi-contains}

执行「包含」操作。

- **参数**
    - `token`（`ZoneToken`，**必填**）：字段：「令牌」。
    - `position`（`TripointCoord`，**必填**）：三维地图坐标：「坐标」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbZonesApi.create -->
#### `CcbZonesApi.create(options)` {#ccbzonesapi-create}

执行「创建」操作。

- **参数**
    - `options`（`CcbZoneCreateOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbZonesApi.get -->
#### `CcbZonesApi.get(token)` {#ccbzonesapi-get}

执行「读取」操作。

- **参数**
    - `token`（`ZoneToken`，**必填**）：字段：「令牌」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbZonesApi.list -->
#### `CcbZonesApi.list(options)` {#ccbzonesapi-list}

列出当前条目。

- **参数**
    - `options`（`CcbZoneListOptions`，可选）：字段：「选项」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbZonesApi.remove -->
#### `CcbZonesApi.remove(token)` {#ccbzonesapi-remove}

执行「移除」操作。

- **参数**
    - `token`（`ZoneToken`，**必填**）：字段：「令牌」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbZonesApi.rename -->
#### `CcbZonesApi.rename(token, name)` {#ccbzonesapi-rename}

执行「rename」操作。

- **参数**
    - `token`（`ZoneToken`，**必填**）：字段：「令牌」。
    - `name`（`string`，**必填**）：文本或 ID：「名称」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbZonesApi.set_enabled -->
#### `CcbZonesApi.set_enabled(token, enabled)` {#ccbzonesapi-set_enabled}

设置「已启用」。

- **参数**
    - `token`（`ZoneToken`，**必填**）：字段：「令牌」。
    - `enabled`（`boolean`，**必填**）：布尔开关：「已启用」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbZonesApi.set_position -->
#### `CcbZonesApi.set_position(token, start, finish)` {#ccbzonesapi-set_position}

设置「坐标」。

- **参数**
    - `token`（`ZoneToken`，**必填**）：字段：「令牌」。
    - `start`（`TripointCoord`，**必填**）：三维地图坐标：「开始」。
    - `finish`（`TripointCoord`，**必填**）：三维地图坐标：「完成」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbZonesApi.set_temporary_disabled -->
#### `CcbZonesApi.set_temporary_disabled(token, disabled)` {#ccbzonesapi-set_temporary_disabled}

设置「temporary 已禁用」。

- **参数**
    - `token`（`ZoneToken`，**必填**）：字段：「令牌」。
    - `disabled`（`boolean`，**必填**）：布尔开关：「已禁用」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbZonesApi.type -->
#### `CcbZonesApi.type(id)` {#ccbzonesapi-type}

执行「类型」操作。

- **参数**
    - `id`（`GameId`，**必填**）：强类型游戏 ID：「ID」。
- **返回值**
    - `CcbZoneTypeSnapshot`：字段。

<!-- ccb-lua-function:CcbZonesApi.types -->
#### `CcbZonesApi.types(options)` {#ccbzonesapi-types}

执行「类型」操作。

- **参数**
    - `options`（`CcbZoneTypeListOptions`，可选）：字段：「选项」。
- **返回值**
    - `CcbZoneTypePage`：字段。

### HordeEntityToken

<!-- ccb-lua-class:HordeEntityToken -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15901</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15901)

与「尸潮实体令牌」相关的平台数据结构。

**字段 (8):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>position</code> | <code>TripointCoord</code> | 三维地图坐标：设置或读取「坐标」。 |
| <code>monster</code> | <code>GameId</code> | 强类型游戏 ID：设置或读取「怪物」。 |
| <code>runtime_generation</code> | <code>integer</code> | 数值配置：设置或读取「运行时世代」。 |
| <code>world_generation</code> | <code>integer</code> | 数值配置：设置或读取「世界世代」。 |
| <code>owner_generation</code> | <code>integer</code> | 数值配置：设置或读取「所属方世代」。 |
| <code>identity_generation</code> | <code>integer</code> | 数值配置：设置或读取「identity 世代」。 |
| <code>is_valid</code> | <code>fun(self: HordeEntityToken): boolean</code> | 回调函数：设置或读取「是否是否有效」。 |
| <code>__tostring</code> | <code>fun(self: HordeEntityToken): string</code> | 回调函数：设置或读取「tostring」。 |

**运算符:** <code>eq(HordeEntityToken): boolean Equality compares position, monster, runtime, world, and native identity.</code>

### LegacyHordeToken

<!-- ccb-lua-class:LegacyHordeToken -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15912</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15912)

与「旧版尸潮令牌」相关的平台数据结构。

**字段 (8):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>position</code> | <code>TripointCoord</code> | 三维地图坐标：设置或读取「坐标」。 |
| <code>group</code> | <code>GameId</code> | 强类型游戏 ID：设置或读取「分组」。 |
| <code>runtime_generation</code> | <code>integer</code> | 数值配置：设置或读取「运行时世代」。 |
| <code>world_generation</code> | <code>integer</code> | 数值配置：设置或读取「世界世代」。 |
| <code>owner_generation</code> | <code>integer</code> | 数值配置：设置或读取「所属方世代」。 |
| <code>identity_generation</code> | <code>integer</code> | 数值配置：设置或读取「identity 世代」。 |
| <code>is_valid</code> | <code>fun(self: LegacyHordeToken): boolean</code> | 回调函数：设置或读取「是否是否有效」。 |
| <code>__tostring</code> | <code>fun(self: LegacyHordeToken): string</code> | 回调函数：设置或读取「tostring」。 |

**运算符:** <code>eq(LegacyHordeToken): boolean Equality compares position, group, runtime, world, and native identity.</code>

### MissionToken

<!-- ccb-lua-class:MissionToken -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16825</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16825)

用于描述「令牌」的任务相关类型。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>uid</code> | <code>integer</code> | 数值配置：设置或读取「唯一编号」。 |
| <code>identity_generation</code> | <code>integer</code> | 数值配置：设置或读取「identity 世代」。 |
| <code>runtime_generation</code> | <code>integer</code> | 数值配置：设置或读取「运行时世代」。 |
| <code>world_generation</code> | <code>integer</code> | 数值配置：设置或读取「世界世代」。 |
| <code>is_valid</code> | <code>fun(self: MissionToken): boolean</code> | 回调函数：设置或读取「是否是否有效」。 |

### TradeQuoteToken

<!-- ccb-lua-class:TradeQuoteToken -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18438</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18438)

与「交易询价令牌」相关的平台数据结构。

**字段 (16):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>quote_id</code> | <code>integer</code> | 数值配置：设置或读取「询价 ID」。 |
| <code>runtime_generation</code> | <code>integer</code> | 数值配置：设置或读取「运行时世代」。 |
| <code>world_generation</code> | <code>integer</code> | 数值配置：设置或读取「世界世代」。 |
| <code>seller_stable_id</code> | <code>integer</code> | 数值配置：设置或读取「seller stable ID」。 |
| <code>buyer_stable_id</code> | <code>integer</code> | 数值配置：设置或读取「buyer stable ID」。 |
| <code>seller_identity_generation</code> | <code>integer</code> | 数值配置：设置或读取「seller identity 世代」。 |
| <code>buyer_identity_generation</code> | <code>integer</code> | 数值配置：设置或读取「buyer identity 世代」。 |
| <code>holder_mutation_generation</code> | <code>integer</code> | 数值配置：设置或读取「持有者突变世代」。 |
| <code>pricing_generation</code> | <code>integer</code> | 数值配置：设置或读取「pricing 世代」。 |
| <code>faction_generation</code> | <code>integer</code> | 数值配置：设置或读取「派系世代」。 |
| <code>debt_generation</code> | <code>integer</code> | 数值配置：设置或读取「debt 世代」。 |
| <code>opinion_generation</code> | <code>integer</code> | 数值配置：设置或读取「好感世代」。 |
| <code>issued_turn</code> | <code>integer</code> | 数值配置：设置或读取「issued 回合」。 |
| <code>expires_turn</code> | <code>integer</code> | 数值配置：设置或读取「expires 回合」。 |
| <code>registered</code> | <code>boolean</code> | 布尔开关：设置或读取「registered」。 |
| <code>is_valid</code> | <code>fun(self: TradeQuoteToken): boolean</code> | 回调函数：设置或读取「是否是否有效」。 |
