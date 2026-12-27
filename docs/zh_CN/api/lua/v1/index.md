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
translation_source_fingerprint: 66e51e142e7baee65aa1baa31dbd85331c1545b83d1de6a0726981ac2a7113bd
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

写 CCB **Lua Platform v1** Mod 时，已经知道自己想做什么，只是记不清函数名、参数或返回值？直接在这里查就好。如果你是第一次做 Mod，建议先看一遍[Mod 教程目录](../../../mods/index.md)。

> **怎么选看哪一页：**
> 1. 第一次做 Mod：先看[Mod 教程目录](../../../mods/index.md)，从零搭出第一个可运行 Mod。
> 2. 想抄一个现成功能：先看下面的[常见功能做法](#companion-guides)，每段 5–15 行。
> 3. 只查某个函数签名和参数：直接进下面的[分类 API 字典](#dictionary-volumes)或[游戏事件列表](hooks-reference.md)。
>
> 现在所有 Mod 统一在文件顶部写 `local ccb = require("ccb")`（顶层共 **10** 个字段：7 个核心功能入口 + 3 个基础/桥接字段）。旧教程里的 `game.*`、`modinfo.json` 和 EOC（`effect_on_condition`）已经不再使用，跳过它们即可。

<a id="task-lookup-matrix"></a>

## 你想查什么？按玩法功能直接找

| 你想实现什么效果 | 常用模块 / 函数 | 查字典（精确签名） | 看教程（手把手） |
| --- | --- | --- | --- |
| 新建一个 Mod，写 `mod.lua` 和 `main.lua` | `ccb.ModDefinition`、`require("ccb")` | [入口与基础类型](reference/entrypoint-and-core.md) · [常用写法速查](cheatsheet.md#entrypoint-and-mod-lua) | [10 分钟做出第一个 Mod](../../../mods/quickstart.md) |
| 加物品、配方、怪物、法术或载具 | `ccb.content.define_*`、`ccb.content.Recipe`、`edit_*` | [定义游戏内容](reference/content.md) · [常用写法速查](cheatsheet.md#content-builders-and-data-lua) | [添加物品、配方与怪物](../../../mods/content-data-lua.md) |
| 找玩家、发提示消息、读当前回合 | `ccb.services.handles.avatar()`、`message()`、`turn()` | [游戏接口总览](reference/services.md) · [常用写法速查](cheatsheet.md#services-quick-reference) | [给游戏写逻辑](../../../mods/scripting-and-services.md) |
| 改血量、治疗、受伤、加 Buff 或处理伤口 | `services.characters`、`effects`、`needs`、`wounds` | [战斗、怪物与法术](reference/services-combat.md#ccbeffectsapi) · [角色与属性](reference/services-characters.md) · [接口返回值与常见坑](reference/services-contracts.md) | [给游戏写逻辑](../../../mods/scripting-and-services.md) |
| 刷物品、查背包、穿装备或转移物品 | `services.world.spawn_item`、`inventory`、`items`、`equipment` | [物品、背包与交易](reference/services-items.md#ccbitemsapi) · [常用写法速查](cheatsheet.md#give-items-and-inventory) | [给游戏写逻辑](../../../mods/scripting-and-services.md) |
| 跨存档保存数据、过几回合触发定时任务 | `ccb.state.world/character`、`ccb.tasks.after/every` | [存档、定时与弹窗](reference/state-tasks-presentation.md) · [常用写法速查](cheatsheet.md#state-and-tasks) | [给游戏写逻辑](../../../mods/scripting-and-services.md) |
| 弹出选项菜单、文本输入框或画个小窗口 | `ccb.presentation.choose`、`input_text`、`canvas` | [存档、定时与弹窗](reference/state-tasks-presentation.md#platformcanvascontext) · [常用写法速查](cheatsheet.md#presentation-and-canvas) | [给游戏写逻辑](../../../mods/scripting-and-services.md) |
| 监听游戏事件，或让其他 Mod 改写/扩展你的逻辑 | `ccb.runtime.on/hook`、`require("ccb_hooks")` | [游戏事件列表](hooks-reference.md) · [事件回调与数据](reference/runtime-and-events.md) | [监听游戏事件](../../../mods/native-hooks-and-events.md) |
| 写 NPC 对话树、回复选项和任务奖励 | `ccb.content.define_dialogue_topic`、`ccb.dialogue` | [NPC 对话接口](reference/dialogue.md) · [常用写法速查](cheatsheet.md#dialogue) | [NPC 对话与地图生成](../../../mods/dialogue-and-mapgen.md) |
| 修改或生成地图、建筑和区域 | `ScriptMapgenContext`、`MapgenPatch`、`services.mapgen` | [定义游戏内容](reference/content.md#scriptmapgencontext) · [世界、地图与载具](reference/services-world.md) | [NPC 对话与地图生成](../../../mods/dialogue-and-mapgen.md) |
| 查轨道、地月位置、辐射和大气环境数值 | `services.space`、`services.environment_models` | [世界、地图与载具](reference/services-world.md#ccbspaceapi) | [给游戏写逻辑](../../../mods/scripting-and-services.md) |
| 调试台报错、热重载、编辑器补全和自动测试 | `create_lua_mod.py`、`mod_sdk.py`、`ccb_headless` | [常用写法速查](cheatsheet.md#cli-and-tooling) | [调试、热重载与补全](../../../mods/debugging-and-testing.md) |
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
