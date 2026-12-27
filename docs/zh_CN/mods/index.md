---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: mods.index
title: Mod 开发学习路线图
language: zh_CN
status: active
doc_type: tutorial
audiences:
- mod-author
- api-user
- new-contributor
owners:
- CCB maintainers
reviewers:
- Documentation reviewers
review_interval_days: 90
last_human_reviewer: Pending human review
source_paths:
- data/lua/LUA_FIRST_PLATFORM.md
- data/mods/Lua_First_Example/README.md
- data/mods/Lua_First_Example/main.lua
source_symbols:
- require("ccb")
- ccb.ModDefinition
source_queries: []
source_fingerprint: ce9b0ad8b4de05dc1872fc4e1678abc682ea8a80b95d3d0da951368d83f33fcf
authority: docs-explanation
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: f0558a9b41a231d066bf0db85d84f42ecdc2966de65f7d58f00877669ab0448f
prerequisites: []
depends_on: []
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: CCB contributors; verified against Cataclysm-Cleanwater-Bomb source.
example_validation_ids: []
api_version: '1'
deprecated: false
deprecation_replacement: null
risk_group: mods
risk_level: normal
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/mods/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/mods/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/mods/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/mods/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: data/lua/LUA_FIRST_PLATFORM.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/LUA_FIRST_PLATFORM.md
- path: data/mods/Lua_First_Example/README.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/mods/Lua_First_Example/README.md
- path: data/mods/Lua_First_Example/main.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/mods/Lua_First_Example/main.lua
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28mods.index%29%3A+&body=Document+ID%3A+mods.index%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Mod 开发学习路线图

欢迎来到 **Cataclysm: Cleanwater Bomb（CCB）Lua Platform v1** 渐进式 Mod 教程。这套教程按 Ren'Py 风格组织：从零写出第一个可运行 Mod，再逐章掌握静态内容、玩法逻辑、原生 Hook、NPC 对话、地图生成与调试测试。

每一章都直接链接到对应的 **Mod API 字典**（[api/lua/v1/](../api/lua/v1/index.md)），方便“学一章、查一卷”。

## 学习路径与配套字典

| 阶段 | 教程章节 | 你将学会 | 配套 API 字典 |
| --- | --- | --- | --- |
| 0. 入口 | **本页：学习路线图** | 整体心智模型、目录约定、教程与字典分工 | [API 字典总入口](../api/lua/v1/index.md) · [速查表](../api/lua/v1/cheatsheet.md) |
| 1. 起步 | [10 分钟做出第一个 Mod](./quickstart.md) | 无 manifest 目录、`mod.lua`、`tools/create_lua_mod.py`、最小物品与配方、`ccb_headless` 验证 | [入口与核心类型](../api/lua/v1/reference/entrypoint-and-core.md) · [生命周期与架构](../api/lua/v1/lifecycle-and-architecture.md) |
| 2. 内容 | [使用 `.data.lua` 定义声明式内容](./content-data-lua.md) | `ordered_data_files`、物品/配方/怪物/法术/突变/地形家具/载具、`copy_from`、内容国际化 | [内容定义字典](../api/lua/v1/reference/content.md) |
| 3. 逻辑 | [用 `require("ccb")` 编写玩法逻辑](./scripting-and-services.md) | 强句柄 `GameHandle`、`CcbResult` 错误处理、`ccb.services.*`、`ccb.state`、`ccb.tasks`、非阻塞交互 | [领域服务字典](../api/lua/v1/reference/services.md) · [状态/任务/表现](../api/lua/v1/reference/state-tasks-presentation.md) |
| 4. 事件 | [原生 Hook 引擎与事件驱动开发](./native-hooks-and-events.md) | `ccb.runtime.on/hook` 优先级、`require("ccb_hooks")` 跨 Mod 组合、冲突诊断、`hooks_frozen` | [Hooks 与事件字典](../api/lua/v1/hooks-reference.md) · [运行时与事件](../api/lua/v1/reference/runtime-and-events.md) |
| 5. 世界 | [声明式 NPC 对话与脚本化地图生成](./dialogue-and-mapgen.md) | `ccb.dialogue`、`PlatformDialogueContext`、`ScriptMapgenContext`、`MapgenPatch`、事务地图更新 | [对话字典](../api/lua/v1/reference/dialogue.md) · [声明式对话指南](../api/lua/v1/reference/declarative-dialogue.md) |
| 6. 工程 | [调试控制台、热重载与自动化测试](./debugging-and-testing.md) | Hooks / Lua / Lua Errors 标签页、热重载、通知模式、LuaLS 补全、`ccb_headless` 测试 | [速查表：CLI 与工具](../api/lua/v1/cheatsheet.md#cli-and-tooling) · [验证快速上手](../validation/quickstart.md) |

## 开始前的四个核心概念

1. **唯一公开入口 `require("ccb")`**：每个 Mod 运行在独立的 Lua 5.4 state 中，通过 `local ccb = require("ccb")` 获取本 Mod 绑定的 Platform v1 API 表（可检查 `ccb.platform_version == 1`）。跨 Mod Hook 组合使用纯 Lua SDK `require("ccb_hooks")`。
2. **无 manifest（manifest-free）**：Lua Platform v1 Mod 不需要 `modinfo.json` 或固定 `lua/` 子目录。最简单的 Mod 只有一个根目录 `main.lua`；需要元数据、依赖或有序静态数据加载时，添加可选的 `mod.lua` 返回 `ccb.ModDefinition { ... }`。
3. **加载期事务 vs 运行期服务**：静态定义（`ccb.content.*` 与 `.data.lua`）在加载事务中校验与提交，失败会自动回滚；运行时逻辑通过 `ccb.runtime.handler` 注册命名回调，再由事件、Hook、物品使用、对话或持久任务驱动。
4. **强句柄、可重放与非阻塞**：实体通过代际安全的 `GameHandle` 访问（不要跨存档持久化活句柄）；涉及玩家选择时优先使用 `ccb.presentation.*` 或 `ccb.services.interaction.*`，保证无界面测试、回放与多人环境都不会卡死在阻塞弹窗中。

## 教程与 API 字典如何分工

- **Mod 教程（本轨道）**：按从易到难的顺序带你动手搭建功能，每章只引入当前需要的最小概念和完整可运行代码。
- **Mod API 字典（[api/lua/v1/](../api/lua/v1/index.md)）**：由 CCB `data/lua/types/ccb_platform_v1.d.lua` 与 `data/lua/types/ccb_hooks.d.lua` 自动生成与核验，列出全部类、字段、参数与返回值，适合开发时精确查表。

## 配套参考实现

- 仓库内精简示例：`examples/complete-lua-mod/`（ID `ccb_docs_lua_example`，CI 持续执行 `--check-mods` 验证）。
- 本教程配套示例：`examples/lua-tutorial-mod/`（ID `ccb_docs_tutorial_mod`，演示 `mod.lua` + `.data.lua` + `ccb.content.Item`/`Recipe` + `CcbResult` + `ccb.state` + `ccb.tasks` + `ccb.presentation.choose`）。
- 游戏源码内完整垂直样例：CCB `data/mods/Lua_First_Example/`。

准备好后，直接前往 **[第 1 章：10 分钟做出第一个 Mod](./quickstart.md)**。
