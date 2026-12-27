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
- require("ccb")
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
translation_source_fingerprint: b5c42cd05bf7dcc8fde3a831922564de675c920a884ed803a51d1d8caad1e151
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

# Mod API 字典总览（Lua Platform v1）

这里是 **Cataclysm: Cleanwater Bomb（CCB）** 的 **Mod API 参考字典**主入口，风格参考 Ren'Py 官方文档的双轨组织方式：所有接口均直接源自 CCB 主仓库提交 `190733344837853438b0954ab27d54926f060802` 的机器契约与 LuaLS 类型声明。

<a id="tutorials-vs-dictionary"></a>

## 教程轨道 vs 参考字典

| 轨道 | 适合什么时候看 | 入口 |
| --- | --- | --- |
| **轨道一：渐进式教程** | 从零做出第一个 Mod、按章节学 `.data.lua`、脚本服务、Hook、对话/地图生成与调试测试 | [Mod 开发学习路线图](../../../mods/index.md) |
| **轨道二：Mod API 字典（本区）** | 已知要做什么，需要精确查询函数签名、参数类型、返回值信封、Hook Schema 或全量 A–Z 索引 | [速查表](cheatsheet.md) · [Hooks 与事件字典](hooks-reference.md) · [完整类、函数与 A–Z 索引](reference/class-index.md) |

> **唯一受支持入口：** `require("ccb")`（`ccb.platform_version == 1`）。旧版 Lua v5、`game.*` 全局表、JSON `modinfo.json` 与 EOC（`effect_on_condition`）已彻底移除。

<a id="contract-summary"></a>

## 契约覆盖总览（`190733344837853438b0954ab27d54926f060802`）

| 指标 | 数量 | 权威来源 |
| --- | ---: | --- |
| LuaLS `@class` 类型 | **1,494** | `data/lua/types/ccb_platform_v1.d.lua` / `ccb_platform_api_v1.json` |
| LuaLS 公开函数与方法 | **2,098** | `data/lua/types/ccb_platform_v1.d.lua` / `ccb_platform_api_v1.json` |
| LuaLS `@alias` 类型别名 | **55** | `data/lua/types/ccb_platform_v1.d.lua` |
| 原生 C++ 导出根 / 注册源文件 | **183 / 411** | `data/lua/reference/ccb_platform_api_v1.json` |
| `ccb_hooks.d.lua` SDK 类 / 函数 | **7 / 10** | `data/lua/types/ccb_hooks.d.lua` |
| `ccb_hooks.lua` 参数 Schema 类型 | **33** | `data/lua/ccb_hooks.lua` |
| 引擎原生钩子 (`script_hook_specs`) | **62**（47 `observe` / 15 `intercept`） | `src/scripting/lua_platform/rt_hooks/hook_specs.cpp` |
| 纯 Lua 标准库模块 (`std.*`) | **4** | `data/lua/std/{table,math,variables,task_migrations}.lua` |

**本轮相对上一版基线（`6fcb4dc9`）新增要点：** 新增 `ccb.services.space`（轨道传播、地月历表、月球转移、辐射与通视）、`ccb.services.environment_models`（电离层、对流层、近地轨道）、`ccb.services.wounds` / `needs` / `effects` 疼痛与热快照接口、`PlatformCanvasContext` 键鼠输入（`:key_down` / `:key_pressed` / `:mouse`）与 `CcbMonsterUpgradedHookPayload`（`+23` 类、`+26` 函数、零破坏移除）。

<a id="task-lookup-matrix"></a>

## 按开发任务快速查表

| 你想完成什么 | 先看教程（轨道一） | 直查字典（轨道二） |
| --- | --- | --- |
| 初始化 Mod、`mod.lua` 与核心类型 | [10 分钟做出第一个 Mod](../../../mods/quickstart.md) | [入口与核心类型](reference/entrypoint-and-core.md) · [速查表](cheatsheet.md#entrypoint-and-mod-lua) |
| 定义物品、配方、怪物、法术、载具（`.data.lua` / Builder） | [声明式内容 (.data.lua)](../../../mods/content-data-lua.md) | [内容定义与构建器](reference/content.md) · [速查表](cheatsheet.md#content-builders-and-data-lua) |
| 读写角色、背包、效果、痛感、伤口与世界格 | [脚本逻辑与领域服务](../../../mods/scripting-and-services.md) | [领域服务接口](reference/services.md) · [返回值契约参考](reference/services-contracts.md) |
| 跨存档持久化状态与回合定时任务 | [脚本逻辑与领域服务](../../../mods/scripting-and-services.md) | [状态、任务与界面表现](reference/state-tasks-presentation.md) · [速查表](cheatsheet.md#state-and-tasks) |
| 非阻塞菜单、文本输入、画布与键鼠输入 | [脚本逻辑与领域服务](../../../mods/scripting-and-services.md) | [状态、任务与界面表现](reference/state-tasks-presentation.md#platformcanvascontext) |
| 轨道传播、地月环境、太空辐射与高层大气 | [脚本逻辑与领域服务](../../../mods/scripting-and-services.md) | [领域服务接口 (`space` / `environment_models`)](reference/services.md#ccbspaceapi) |
| 监听事件、跨 Mod `override` / `wrap` 与引擎钩子 | [原生 Hook 与事件驱动](../../../mods/native-hooks-and-events.md) | [原生 Hooks 与事件字典](hooks-reference.md) · [运行时与事件载荷](reference/runtime-and-events.md) |
| 声明式或动态 NPC 对话树与任务奖励 | [对话与过程式地图生成](../../../mods/dialogue-and-mapgen.md) | [NPC 对话系统](reference/dialogue.md) · [声明式对话与 Widget 参考](reference/declarative-dialogue.md) |
| 过程式地图生成与 `MapgenPatch` | [对话与过程式地图生成](../../../mods/dialogue-and-mapgen.md) | [内容定义与构建器 (`ScriptMapgenContext`)](reference/content.md#scriptmapgencontext) |
| 调试台、热重载、LuaLS 补全与无头测试 | [调试与自动化测试](../../../mods/debugging-and-testing.md) | [速查表（CLI 工具）](cheatsheet.md#cli-and-tooling) · [两阶段生命周期](lifecycle-and-architecture.md) |
| 按字母查任意类、函数或 `@alias` | [Mod 开发学习路线图](../../../mods/index.md) | [完整类、函数与 A–Z 索引](reference/class-index.md) |

<a id="dictionary-volumes"></a>

## 自动生成 API 字典分卷

1. **[入口与核心类型](reference/entrypoint-and-core.md)** — `CcbPlatformV1`、`ModDefinition`、`CcbResult`、`GameHandle`、坐标/时间/单位值类型与全部 183 个原生导出根（18 类 / 1 函数）。
2. **[内容定义与构建器 (`ccb.content`)](reference/content.md)** — 159 个构建器、70 个 `define_*`、121 个 `edit_*`、10 个 `upsert_*`、`ScriptMapgenContext` 与 `MapgenPatch`（340 类 / 1,010 函数）。
3. **[运行时与事件载荷 (`ccb.runtime`)](reference/runtime-and-events.md)** — `CcbPlatformRuntime`、全部 `CcbNativeHook*` / `*HookPayload` / 策略上下文（70 类 / 19 函数）。
4. **[领域服务接口 (`ccb.services`)](reference/services.md)** — 68 个分类子服务与 22 个顶层快照/本地化方法，含 `space`、`environment_models`、`wounds`、`needs` 等（505 类 / 951 函数）。
5. **[NPC 对话系统 (`ccb.dialogue`)](reference/dialogue.md)** — `register_topic`、`extend_topic`、`PlatformDialogueContext`、`StaticDialoguePredicates` 与 `StaticDialogueActions`（41 类 / 85 函数）。
6. **[状态、任务与界面表现](reference/state-tasks-presentation.md)** — `ccb.state`、`ccb.tasks`、`ccb.presentation` 与 `PlatformCanvasContext`（17 类 / 32 函数）。
7. **[完整类、函数与 A–Z 索引](reference/class-index.md)** — 静态配置分类索引、`ccb_hooks.d.lua` SDK 索引、55 个 `@alias`、1,494 类与 2,098 函数的 A–Z 快速跳转表，以及全部 503 个静态辅助类型完整字段。

<a id="hooks-and-events"></a>

## 速查工具与 Hooks 字典

- **[Mod API 快速速查表 (`cheatsheet.md`)](cheatsheet.md)** — Ren'Py 风格的一页常用签名与代码模式。
- **[原生 Hooks 与事件字典 (`hooks-reference.md`)](hooks-reference.md)** — 自动提取自 `ccb_hooks.d.lua`、`ccb_hooks.lua`、`hook_registry.cpp`、`hook_specs.cpp` 与 `data/lua/std/*.lua`。

<a id="companion-guides"></a>

## 平台深度参考与实战 Cookbook

- **平台基础：** [Lua Platform v1 概览](overview.md) · [两阶段生命周期与架构](lifecycle-and-architecture.md)
- **深度规范：** [原生 Hook 引擎深度参考](reference/native-hooks.md) · [声明式对话与 Widget 参考](reference/declarative-dialogue.md) · [领域服务校准与返回值契约](reference/services-contracts.md)
- **主题 Cookbook：** [物品与配方](cookbook/items-and-recipes.md) · [主动物品、Buff 与任务](cookbook/active-items-buffs-and-tasks.md) · [怪物与 Mapgen](cookbook/monsters-and-mapgen.md) · [对话与任务](cookbook/dialogue-and-missions.md) · [钩子、状态与 Co-op](cookbook/hooks-state-and-coop.md) · [CDDA JSON + EOC 迁入速查表](cookbook/cdda-eoc-migration.md) · [原生 Hook 迁移手册](cookbook/native-hooks-migration.md)
