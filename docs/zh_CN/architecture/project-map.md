---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: architecture.project-map
title: 项目地图与权威边界
language: zh_CN
status: active
doc_type: explanation
audiences:
- experienced-contributor
- maintainer
- mod-author
owners:
- CCB maintainers
reviewers:
- Documentation reviewers
review_interval_days: 90
last_human_reviewer: LYHGLYTX
source_paths:
- AGENTS.md
- ai/project-map.yml
- ai/test-matrix.yml
- ai/generated-files.yml
- CMakePresets.json
source_symbols: []
source_queries:
- 'kind: project_map'
- 'kind: test_matrix'
source_fingerprint: f02de46d381a4e928c79605d5afa99933d4ab3c3bb3f5e99878ea0893dc1f0ec
authority: docs-explanation
verified_commit: 3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
verified_at: '2026-12-07'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: ed1c9a9a36bff476f984dd150ce33ed5b03103627634277ca7c2cfe632618c9e
prerequisites:
- home
depends_on: []
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: CCB contributors; see source paths and Git history.
example_validation_ids:
- agent-context
api_version: null
deprecated: false
deprecation_replacement: null
risk_group: project-context
risk_level: normal
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/architecture/project-map/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/architecture/project-map/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/architecture/project-map/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/architecture/project-map/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
source_urls:
- path: AGENTS.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/AGENTS.md
- path: ai/project-map.yml
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/ai/project-map.yml
- path: ai/test-matrix.yml
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/ai/test-matrix.yml
- path: ai/generated-files.yml
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/ai/generated-files.yml
- path: CMakePresets.json
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/CMakePresets.json
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28architecture.project-map%29%3A+&body=Document+ID%3A+architecture.project-map%0ALanguage%3A+zh_CN%0AVerified+commit%3A+3f9787e8f742d65abf6a85a51a6e99ac7bec5f31%0A%0ADescribe+the+documentation+problem%3A%0A
---

# 项目地图

项目地图（Project Map）回答三个核心问题：代码应改在哪里、哪些边界不能跨越、修改后运行哪一级验证。离线最小入口位于仓库根目录的 `AGENTS.md`，机器可读路由与验证矩阵位于 `ai/project-map.yml` 与 `ai/test-matrix.yml`。

## 仓库分层地图

| 路径 | 所属层级 / 责任 | 规则与下一步 |
| --- | --- | --- |
| `src/core/`、`src/protocol/` | **L0** 基础状态、前置声明与纯数据契约（`ChoiceSpec`、`WorldCommand`、`component_schema`、`actor_handle`） | 保持零外部游戏对象状态与零 UI 依赖；单文件 `<= 800` 行软上限 |
| `src/sim/` | **L1** 纯模拟内核（`WorldRuntime`、`ContentDatabase`、`CommandDispatcher`、`ChoiceSession`、`TurnScheduler`、`WorldMutationLog`、`IScriptHookRegistry`、`sim_session`） | 严禁包含 `legacy_frontends/` 或系统 UI 头文件；必须可编译进 `ccb_sim` 与 `tests/standalone/` |
| `src/domains/` | **L1** 19 个解耦游戏领域（`character/`、`items/`、`creatures/`、`map/`、`worldgen/`、`vehicles/`、`crafting/`、`combat/`、`dialogue/`、`missions/`、`camp/`、`computer/`、`movement/`、`npc/`、`savegame/`、`game/`、`iuse/`、`iexamine/`、`systems/`） | 显式传入 `(WorldRuntime&, ...)` 或宿主上下文，禁止使用 `g->`、`get_map()`、`avatar` 与阻塞弹窗 |
| `src/activities/` | **L1** `player_activity`、`activity_actor` 与分片活动实现（`p1_*`、`p2_*`） | 交互决策经 `ChoiceSession` 提交，禁止直接调用 `uilist`/`popup` |
| `src/scripting/lua_platform/` | **L2** `Lua Platform v1`（`sol2` 绑定、`ordered_data_session`、`LuaScriptHookAdapter`、代际检查 `game_handle`） | 唯一 Lua 运行时；同步更新 `data/lua/types/ccb_platform_v1.d.lua` 与 `tools/lua_api` 契约 |
| `src/session/` | **L2** 运行会话与适配器（`live_sim_session`、`live_dialogue_session`、`dev_bridge`、`input_replay`、`multiplayer/mp_world_session`、`headless_main.cpp`） | 连接 L1 `sim_session` 与 L3/外部通道（MP、Zeus、MCP、回放） |
| `src/legacy_frontends/` | **L3** 隔离的传统 UI 与渲染壳（`sdl/`、`imgui/`、`audio/`、`menus/`、`input/`、`render3d/`） | `CURSES`/`ImTui` 已冻结/退役；新前端严禁反向侵入 L1 领域逻辑 |
| `src/` 根目录 | 冻结入口层（`main.cpp`、`item.h`、`version.cpp`、`version.cmake`、`resource.rc`） | 严禁回流大型游戏实现到 `src/` 根目录（上限 `<= 5` 文件） |
| `data/lua/`、`tools/lua_api/` | Platform v1 类型声明、生成契约清单与 Mod SDK 工具 | 契约变动必须通过 `tools/lua_api` 单测 |
| `data/core/`、`data/json/`、`data/mods/` | 引擎底层配置（UI/字体/颜色/键位）、被动静态 JSON 与内置 Lua Mod | EOC 已 100% 移除；新游戏行为全部使用 `require("ccb")` |
| `tests/standalone/`、`tests/` | Tier 1 独立测试（`< 3s`）与 Tier 3 Catch2 核心集成测试 | 按三层测试金字塔由窄到宽运行 |
| `tools/agent/`、`ai/` | 架构边界/链接墙/UI 阻塞/函数指标门禁及机器元数据 | 不得绕过门禁或手工编辑 `ai/generated-files.yml` 声明的产物 |
| `CMakeLists.txt`、`CMakePresets.json`、`android/` | 唯一权威构建配置（`CMake + Ninja + CMakePresets.json` 与 Android Gradle） | 遗留 `Makefile`/`.vcxproj` 已退役；严禁扫描或提交 `obj-lua/` |

## 跟踪一条行为的路径

1. 从可观察现象、领域名称、`WorldCommand` 类型、Lua API 符号或测试名出发。
2. 用 `rg` 定位 `src/domains/<domain>/`、`src/sim/` 或 `src/scripting/lua_platform/` 中的声明与调用者；严禁扫描 `obj-lua/` 或整仓通读大文件。
3. 对照 `ai/generated-files.yml` 检查是否存在对应生成器，只修改源契约而非手改产物。
4. 遵循三层测试金字塔与 `tools/agent/` 静态门禁完成验证。

## 权威边界说明

本页是导航地图，不是运行时契约本身：

- 运行时行为以 `src/`（含 `src/sim/`、`src/domains/`）与 `tests/` 为准；
- 构建契约以 `CMakeLists.txt`、`src/CMakeLists.txt`、`CMakePresets.json` 与 CI workflow 为准；
- API 契约以 `data/lua/types/ccb_platform_v1.d.lua`、`data/lua/reference/ccb_platform_api_v1.json` 与 `src/protocol/` 为准。

```sh
# validation: agent-context
python3 tools/agent/check_project_metadata.py
python3 -m unittest discover -s tools/agent -p 'test_*.py'
```
