---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: api.lua.v1.index
title: Mod API 首页
language: zh_CN
status: active
doc_type: reference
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
- data/lua/types/ccb_hooks.d.lua
source_symbols:
- CcbPlatformV1
- CcbHooksSdk
source_queries:
- platform_version
source_fingerprint: 00828eb164942a075987e937beda4be95fa7ebf37b8bbc4d14cc6d9af907d5fb
authority: api-contract
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: f02e676f8293e72298579933250d3dca0f0e5b143dcbfbf42689e04d43f7fd8c
prerequisites: []
depends_on: []
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: CCB contributors; see source paths and Git history.
example_validation_ids: []
api_version: '1'
deprecated: false
deprecation_replacement: null
risk_group: lua-api
risk_level: high
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/api/lua/v1/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: data/lua/reference/ccb_platform_api_v1.json
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/reference/ccb_platform_api_v1.json
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua
- path: data/lua/types/ccb_hooks.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_hooks.d.lua
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28api.lua.v1.index%29%3A+&body=Document+ID%3A+api.lua.v1.index%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Mod API 首页

写 CCB **Lua Platform v1** Mod 时，已经知道自己想做什么，只是记不清函数名、参数或返回值？直接在这里查就好。如果你是第一次做 Mod，建议先从覆盖 5 大分组、共 20 章的[Mod 教程目录](../../../mods/index.md)起步。

> **怎么选看哪一页：**
> 1. 系统学习或第一次做 Mod：进入 20 章[Mod 教程目录](../../../mods/index.md)，按推荐阅读路线边学原理边做出成品。
> 2. 想抄一个现成功能：先看下面的[常见功能做法](#companion-guides)，每段 5–15 行。
> 3. 只查某个函数签名和参数：直接进下面的[分类 API 字典](#dictionary-volumes)或[游戏事件列表](hooks-reference.md)。
>
> 现在所有 Mod 统一在文件顶部写 `local ccb = require("ccb")`（顶层共 **10** 个字段：7 个核心功能入口 + 3 个基础与桥接字段）。旧资料里的 `game.*`、`modinfo.json` 和 EOC（`effect_on_condition`）已经退役停用，跳过它们即可。

<a id="task-lookup-matrix"></a>

## 你想查什么？按玩法功能直接找

| 你想实现什么效果 | 常用模块 / 函数 | 查字典 | 看对应专题教程 |
| --- | --- | --- | --- |
| 新建 Mod、组织多文件目录、改原版与多语言 | `ccb.ModDefinition`、`copy_from`、`services.translate` | [入口与基础类型](reference/entrypoint-and-core.md) · [常用写法速查](cheatsheet.md#entrypoint-and-mod-lua) | [10 分钟做出第一个 Mod](../../../mods/quickstart.md) · [Mod 目录与加载规则](../../../mods/layout-and-loading.md) · [修改原版与多语言](../../../mods/editing-vanilla-and-i18n.md) |
| 加普通物品、充能工具、分类倍率与单位换算 | `ccb.content.define_item`、`services.item_categories`、`services.units` | [定义游戏内容](reference/content.md) · [物品、背包与交易](reference/services-items.md) | [普通物品、工具与批量配置](../../../mods/content-data-lua.md) |
| 设计近战武器、枪械弹匣、分层护甲与多口袋容器 | `define_item`、`services.items`、`inventory`、`equipment` | [定义游戏内容](reference/content.md) · [物品、背包与交易](reference/services-items.md#ccbitemsapi) | [武器、枪械与弹药弹匣](../../../mods/weapons-guns-and-ammo.md) · [护甲穿戴与多口袋容器](../../../mods/armor-and-pockets.md) |
| 写合成配方、拆解表、制造专长与实地建造工程 | `ccb.content.Recipe`、`define_construction`、`services.crafting` | [定义游戏内容](reference/content.md) · [物品、背包与交易](reference/services-items.md) | [合成配方、拆解与建造](../../../mods/recipes-and-construction.md) |
| 找玩家、改属性技能、调度角色活动与定时任务 | `services.handles.avatar()`、`characters`、`skills`、`activities`、`ccb.tasks` | [角色与属性](reference/services-characters.md) · [接口返回值与常见坑](reference/services-contracts.md) | [角色属性、技能与日常活动](../../../mods/scripting-and-services.md) |
| 做食物医药、调节饥渴疲劳、处理流血与肢体伤口 | `services.needs`、`vitamins`、`addictions`、`wounds` | [角色与属性](reference/services-characters.md) · [物品、背包与交易](reference/services-items.md) | [食物医药、生理与伤口医疗](../../../mods/food-medicine-and-wounds.md) |
| 挂载状态效果、编写突变树、安装仿生插件 | `services.effects`、`mutations`、`bionics` | [角色与属性](reference/services-characters.md) · [战斗、怪物与法术](reference/services-combat.md#ccbeffectsapi) | [状态效果、突变与仿生插件](../../../mods/effects-mutations-and-bionics.md) |
| 设计升级法术、命中回调、属性附魔与武术流派 | `define_spell`、`services.spells`、`martial_arts` | [战斗、怪物与法术](reference/services-combat.md) · [定义游戏内容](reference/content.md) | [法术系统、附魔与武术流派](../../../mods/spells-and-martial-arts.md) |
| 定义新怪物、扩展战利品掉落池、操控大地图尸潮 | `define_monster`、`extend_item_group`、`services.monsters`、`hordes` | [战斗、怪物与法术](reference/services-combat.md) · [世界、地图与载具](reference/services-world.md) | [怪物、掉落表与大地图尸潮](../../../mods/monsters-loot-and-hordes.md) |
| 转换地图坐标、改局部地形家具、生成自定义建筑 | `services.coords`、`services.map`、`ScriptMapgenContext`、`MapgenPatch` | [世界、地图与载具](reference/services-world.md) · [定义游戏内容](reference/content.md#scriptmapgencontext) | [局部地图、坐标与建筑生成](../../../mods/local-map-and-mapgen.md) |
| 操作大地图特殊地点、物资功能区与实时天气温湿度 | `services.overmap`、`zones`、`weather` | [世界、地图与载具](reference/services-world.md) · [时间、弹窗与工具](reference/services-utility.md) | [大地图、功能区与天气气候](../../../mods/overmap-zones-and-weather.md) |
| 改装载具部件、查轨道力学、地月位置、辐射与大气模型 | `define_vehicle`、`services.vehicles`、`space`、`environment_models` | [世界、地图与载具](reference/services-world.md#ccbspaceapi) | [载具改装与近地轨道太空](../../../mods/vehicles-and-space.md) |
| 生成 NPC 与商人、指挥队友、管理派系与幸存者营地 | `services.npcs`、`followers`、`factions`、`camps`、`trade` | [NPC、派系与任务](reference/services-npcs.md) | [NPC、队友、派系与营地](../../../mods/npcs-factions-and-camps.md) |
| 写 NPC 对话树、动态背景台词片段与多阶段任务链 | `define_dialogue_topic`、`ccb.dialogue`、`services.lore`、`missions` | [NPC 对话接口](reference/dialogue.md) · [对话条件与动作列表](reference/declarative-dialogue.md) | [对话树、动态台词与任务链](../../../mods/dialogue-and-mapgen.md) |
| 弹选项菜单、画自定义画布面板、播音效与查贴图染色 | `ccb.presentation.choose/canvas`、`services.sound`、`tileset` | [存档、定时与弹窗](reference/state-tasks-presentation.md#platformcanvascontext) · [时间、弹窗与工具](reference/services-utility.md) | [弹窗菜单、画布与音效贴图](../../../mods/ui-canvas-and-media.md) |
| 监听原生事件、跨 Mod 钩子扩展、存档迁移与联机规范 | `ccb.runtime.on/hook`、`require("ccb_hooks")`、`ccb.state` | [游戏事件列表](hooks-reference.md) · [事件回调与数据](reference/runtime-and-events.md) | [事件钩子、存档迁移与联机](../../../mods/native-hooks-and-events.md) |
| 调试台排错、热重载、编辑器补全与无窗口自动化测试 | `create_lua_mod.py`、`mod_sdk.py`、`ccb_headless` | [常用写法速查](cheatsheet.md#cli-and-tooling) | [调试、热重载、补全与测试](../../../mods/debugging-and-testing.md) |
| 只记得类名或函数名，想按字母直接搜 | A–Z 全部类、函数与别名 | [全部类与函数索引](reference/class-index.md) | [Mod 教程目录](../../../mods/index.md) |

<a id="dictionary-volumes"></a>

## 按功能查阅 API 字典

- **入门与核心**：[入口与基础类型](reference/entrypoint-and-core.md) · [游戏接口总览](reference/services.md) · [存档、定时与弹窗](reference/state-tasks-presentation.md)
- **日常玩法接口（已按主题拆页）**：[角色与属性](reference/services-characters.md) · [战斗、怪物与法术](reference/services-combat.md) · [物品、背包与交易](reference/services-items.md) · [世界、地图与载具](reference/services-world.md) · [NPC、派系与任务](reference/services-npcs.md) · [时间、弹窗与工具](reference/services-utility.md)
- **内容、对话与事件**：[定义游戏内容](reference/content.md) · [NPC 对话接口](reference/dialogue.md) · [游戏事件列表](hooks-reference.md) · [事件回调与数据](reference/runtime-and-events.md)
- **查漏补缺与索引**：[全部类与函数索引](reference/class-index.md)

<a id="hooks-and-events"></a>

## 常用直达入口

- **[常用写法速查](cheatsheet.md)** — 建 Mod、加物品、改血量、发消息、弹菜单、挂钩子，一页直接复制粘贴。
- **[游戏事件列表](hooks-reference.md)** — 所有可监听的引擎事件、`require("ccb_hooks")` 用法和 `std.*` 工具函数。
- **[全部类与函数索引](reference/class-index.md)** — 记不清在哪个分卷时，点字母直接跳过去。

<a id="companion-guides"></a>

## 进阶说明与常见功能做法

- **入门与规则：** [10 分钟跑通脚本](overview.md) · [加载顺序与存档规则](lifecycle-and-architecture.md)
- **专题细则：** [钩子进阶与工具库](reference/native-hooks.md) · [对话条件与动作列表](reference/declarative-dialogue.md) · [接口返回值与常见坑](reference/services-contracts.md)
- **常见功能做法：** [做物品、护甲和配方](cookbook/items-and-recipes.md) · [做道具、法术和效果](cookbook/active-items-buffs-and-tasks.md) · [做怪物、掉落和地图](cookbook/monsters-and-mapgen.md) · [做 NPC 对话和任务](cookbook/dialogue-and-missions.md) · [事件、存档与联机](cookbook/hooks-state-and-coop.md) · [从 CDDA 迁移过来](cookbook/cdda-eoc-migration.md) · [旧版 Mod 迁移指南](cookbook/native-hooks-migration.md)
