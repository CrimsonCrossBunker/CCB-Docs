---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: api.lua.v1.index
title: Mod API 字典总览（Lua Platform v1）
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
translation_source_fingerprint: e1abde1ad058aec131455cf6775523887198de41b88f6918fdd07e3bb7c8a509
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

# Mod API 字典首页

写 CCB **Lua Platform v1** Mod 时，已经知道自己想做什么，只是记不清函数名、参数或返回值？直接在这里查就好。如果你是第一次做 Mod，建议先看一遍[边做边学教程](../../../mods/index.md)。

> **怎么选看哪一页：**
> 1. 第一次做 Mod：先看[边做边学教程](../../../mods/index.md)，从零搭出第一个可运行 Mod。
> 2. 想抄一个现成功能：先看下面的[实战小例子（Cookbook）](#companion-guides)，每段 5–15 行。
> 3. 只查某个函数签名和参数：直接进下面的[7 卷 API 字典](#dictionary-volumes)或[游戏事件与钩子字典](hooks-reference.md)。
>
> 现在所有 Mod 统一在文件顶部写 `local ccb = require("ccb")`（顶层共 **10** 个字段：7 个核心功能入口 + 3 个基础/桥接字段）。旧教程里的 `game.*`、`modinfo.json` 和 EOC（`effect_on_condition`）已经不再使用，跳过它们即可。

<a id="task-lookup-matrix"></a>

## 你想查什么？按玩法功能直接找

| 你想实现什么效果 | 常用模块 / 函数 | 查字典（精确签名） | 看教程（手把手） |
| --- | --- | --- | --- |
| 新建一个 Mod，写 `mod.lua` 和 `main.lua` | `ccb.ModDefinition`、`require("ccb")` | [入口与核心类型](reference/entrypoint-and-core.md) · [速查表](cheatsheet.md#entrypoint-and-mod-lua) | [10 分钟做出第一个 Mod](../../../mods/quickstart.md) |
| 加物品、配方、怪物、法术或载具 | `ccb.content.define_*`、`ccb.content.Recipe`、`edit_*` | [内容定义 (`ccb.content`)](reference/content.md) · [速查表](cheatsheet.md#content-builders-and-data-lua) | [加物品、配方与怪物](../../../mods/content-data-lua.md) |
| 找玩家、发提示消息、读当前回合 | `ccb.services.handles.avatar()`、`message()`、`turn()` | [领域服务 (`ccb.services`)](reference/services.md) · [速查表](cheatsheet.md#services-quick-reference) | [写玩法逻辑与服务](../../../mods/scripting-and-services.md) |
| 改血量、治疗、受伤、加 Buff 或处理伤口 | `services.characters`、`effects`、`needs`、`wounds` | [领域服务 (`ccb.services`)](reference/services.md#ccbeffectsapi) · [返回值与常见踩坑](reference/services-contracts.md) | [写玩法逻辑与服务](../../../mods/scripting-and-services.md) |
| 刷物品、查背包、穿装备或转移物品 | `services.world.spawn_item`、`inventory`、`items`、`equipment` | [领域服务 (`ccb.services`)](reference/services.md#ccbitemsapi) · [速查表](cheatsheet.md#give-items-and-inventory) | [写玩法逻辑与服务](../../../mods/scripting-and-services.md) |
| 跨存档保存数据、过几回合触发定时任务 | `ccb.state.world/character`、`ccb.tasks.after/every` | [状态、任务与弹窗界面](reference/state-tasks-presentation.md) · [速查表](cheatsheet.md#state-and-tasks) | [写玩法逻辑与服务](../../../mods/scripting-and-services.md) |
| 弹出选项菜单、文本输入框或画个小窗口 | `ccb.presentation.choose`、`input_text`、`canvas` | [状态、任务与弹窗界面](reference/state-tasks-presentation.md#platformcanvascontext) · [速查表](cheatsheet.md#presentation-and-canvas) | [写玩法逻辑与服务](../../../mods/scripting-and-services.md) |
| 监听游戏事件，或让其他 Mod 改写/扩展你的逻辑 | `ccb.runtime.on/hook`、`require("ccb_hooks")` | [游戏事件与钩子字典](hooks-reference.md) · [运行时与事件](reference/runtime-and-events.md) | [游戏事件与钩子教程](../../../mods/native-hooks-and-events.md) |
| 写 NPC 对话树、回复选项和任务奖励 | `ccb.content.define_dialogue_topic`、`ccb.dialogue` | [NPC 对话系统](reference/dialogue.md) · [速查表](cheatsheet.md#dialogue) | [NPC 对话与地图生成](../../../mods/dialogue-and-mapgen.md) |
| 修改或生成地图、建筑和区域 | `ScriptMapgenContext`、`MapgenPatch`、`services.mapgen` | [内容定义 (`ScriptMapgenContext`)](reference/content.md#scriptmapgencontext) | [NPC 对话与地图生成](../../../mods/dialogue-and-mapgen.md) |
| 查轨道、地月位置、辐射和大气环境数值 | `services.space`、`services.environment_models` | [领域服务 (`space`)](reference/services.md#ccbspaceapi) | [写玩法逻辑与服务](../../../mods/scripting-and-services.md) |
| 调试台报错、热重载、编辑器补全和自动测试 | `create_lua_mod.py`、`mod_sdk.py`、`ccb_headless` | [速查表（命令行工具）](cheatsheet.md#cli-and-tooling) | [调试、热重载与测试](../../../mods/debugging-and-testing.md) |
| 只记得类名或函数名，想按字母直接搜 | A–Z 全部类、函数与别名 | [按 A–Z 查全部类与函数](reference/class-index.md) | [Mod 开发学习路线图](../../../mods/index.md) |

<a id="dictionary-volumes"></a>

## 7 卷 API 字典

1. **[入口与核心类型](reference/entrypoint-and-core.md)** — `require("ccb")`、`ModDefinition`、操作结果 `CcbResult`、临时引用编号 `GameHandle`、坐标/时间/单位类型，以及引擎 C++ 提供的全部接口入口。
2. **[内容定义与构建器 (`ccb.content`)](reference/content.md)** — 在 `.data.lua` 静态配置文件和 `main.lua` 里新建、修改或补充物品、配方、怪物、法术、载具、地图生成补丁。
3. **[运行时与事件载荷 (`ccb.runtime`)](reference/runtime-and-events.md)** — 注册回调函数、订阅生命周期事件、挂接游戏事件钩子，以及每个事件传进来的数据字段。
4. **[领域服务接口 (`ccb.services`)](reference/services.md)** — 游戏里的日常操作都在这：角色、怪物、背包、效果、伤口、世界、大地图、天气、NPC、太空模型、坐标、时间与翻译。
5. **[NPC 对话系统 (`ccb.dialogue`)](reference/dialogue.md)** — 用代码注册或扩展 NPC 对话主题，以及静态配置里常用的对话条件和动作。
6. **[状态、任务与界面表现](reference/state-tasks-presentation.md)** — `ccb.state`（跨存档保存数据）、`ccb.tasks`（回合定时任务）和 `ccb.presentation`（选项框、输入框、画布窗口）。
7. **[完整类、函数与 A–Z 索引](reference/class-index.md)** — 全部类、函数、类型别名的 A–Z 快速跳转表，以及各类配置选项表的字段说明。

<a id="hooks-and-events"></a>

## 常用直达入口

- **[Mod API 快速速查表](cheatsheet.md)** — 建 Mod、加物品、改血量、发消息、弹菜单、挂钩子，一页直接复制粘贴。
- **[游戏事件与钩子字典](hooks-reference.md)** — 所有可监听的引擎事件、`require("ccb_hooks")` 用法和 `std.*` 工具函数。
- **[按 A–Z 查全部类与函数](reference/class-index.md)** — 记不清在哪个分卷时，点字母直接跳过去。

<a id="companion-guides"></a>

## 进阶说明与实战示例（Cookbook）

- **入门与原理：** [Lua Platform v1：从零到运行](overview.md) · [两阶段加载与运行流程](lifecycle-and-architecture.md)
- **专题细则：** [游戏事件钩子进阶说明](reference/native-hooks.md) · [静态对话与界面组件参考](reference/declarative-dialogue.md) · [`ccb.services` 返回值与常见踩坑指南](reference/services-contracts.md)
- **可直接抄的实战例子：** [物品与配方](cookbook/items-and-recipes.md) · [主动物品、Buff 与定时任务](cookbook/active-items-buffs-and-tasks.md) · [怪物与地图生成](cookbook/monsters-and-mapgen.md) · [NPC 对话与任务](cookbook/dialogue-and-missions.md) · [钩子、存档数据与多人联机](cookbook/hooks-state-and-coop.md) · [老版 JSON + EOC 怎么改写成 Lua](cookbook/cdda-eoc-migration.md) · [旧钩子写法迁移手册](cookbook/native-hooks-migration.md)
