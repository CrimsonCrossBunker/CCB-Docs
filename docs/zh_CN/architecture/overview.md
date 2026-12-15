---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: architecture.overview
title: CCB 项目架构与四层边界
language: zh_CN
status: active
doc_type: explanation
audiences:
- new-contributor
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
- src/CMakeLists.txt
- src/core/arch_layer.h
- src/sim/world/world_runtime.h
- tools/agent/check_arch_boundaries.py
source_symbols:
- class WorldRuntime
- LAYER_RANKS
source_queries:
- 'kind: project_map'
source_fingerprint: 14fd68d0fcfeab830a4a28806e69d3e8ef69222ae5721e90713476f25572caf8
authority: docs-explanation
verified_commit: 3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
verified_at: '2026-12-07'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: e77c34517da8d5d199fd453f4f972d9005b52c7e16379f441ff1106435564646
prerequisites:
- home
depends_on:
- architecture.project-map
- architecture.design-principles
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: CCB contributors; see source paths and Git history.
example_validation_ids:
- agent-context
api_version: null
deprecated: false
deprecation_replacement: null
risk_group: architecture
risk_level: normal
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/architecture/overview/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/architecture/overview/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/architecture/overview/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/architecture/overview/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
source_urls:
- path: AGENTS.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/AGENTS.md
- path: ai/project-map.yml
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/ai/project-map.yml
- path: src/CMakeLists.txt
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/CMakeLists.txt
- path: src/core/arch_layer.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/core/arch_layer.h
- path: src/sim/world/world_runtime.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/sim/world/world_runtime.h
- path: tools/agent/check_arch_boundaries.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tools/agent/check_arch_boundaries.py
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28architecture.overview%29%3A+&body=Document+ID%3A+architecture.overview%0ALanguage%3A+zh_CN%0AVerified+commit%3A+3f9787e8f742d65abf6a85a51a6e99ac7bec5f31%0A%0ADescribe+the+documentation+problem%3A%0A
---

# CCB 项目架构与四层边界

Cataclysm: Cleanwater Bomb（CCB）采用**四层单向依赖架构（L0–L3）**与 **Lua-first Platform v1** 脚本模型。原生 C++ 引擎负责强类型协议、纯模拟世界运行时、各游戏领域逻辑、资源装载与跨平台前端适配；**EOC（`effect_on_condition`）已从引擎彻底移除**，所有可扩展内容与运行期行为均通过 `require("ccb")` 进入唯一的 `Lua Platform v1` 运行时。

## 四层单向依赖墙（L0 → L3）

依赖方向严格单向向下：**高层可包含并调用低层，低层严禁反向包含高层或链接 UI/前端库**。

```mermaid
flowchart TD
    L3["L3 遗留前端层: src/legacy_frontends/ (SDL3 / ImGui / 音频 / 菜单)"] --> L2
    L3 --> L1
    L2["L2 脚本与会话层: src/scripting/ (Lua Platform v1) + src/session/ (WorldSession / MP / Zeus)"] --> L1
    L1["L1 纯模拟与领域层: src/sim/ + src/domains/ + src/activities/ (编译为 ccb_sim / ccb_headless)"] --> L0
    L0["L0 核心与协议层: src/core/ + src/protocol/ (ChoiceSpec / WorldCommand / 强类型 ID)"]
```

| 层级 | 目录 | 核心类型与职责 | 编译与隔离边界 |
| --- | --- | --- | --- |
| **L0** | `src/core/`、`src/protocol/` | `ccb::core::status`、前置声明 `*_fwd.h`、`ChoiceSpec`、`ChoiceAnswer`、`WorldCommand`、`CommandResult`、`control_command_envelope`、`component_schema`、`actor_handle` | C++17 接口/基础库（`ccb_core`、`ccb_protocol`），零模拟状态与 UI 依赖 |
| **L1** | `src/sim/`、`src/domains/`、`src/activities/` | `WorldRuntime`、`ContentDatabase`、`CommandDispatcher`、`ChoiceSession`、`TurnScheduler`、`WorldMutationLog`、`IScriptHookRegistry`、`IDomainScriptPort`、`component_codec`、`sim_session`、`player_control_modes`、19 个 `src/domains/*` 领域与活动状态机 | **零 UI、零 `g->`、零 `avatar`、零多线程同步原语**；可独立编译为静态库 `ccb_sim` 与纯无头程序 `ccb_headless` |
| **L2** | `src/scripting/`、`src/session/` | `src/scripting/lua_platform/`（Sol2 原生绑定、`ordered_data_session`、`LuaScriptHookAdapter`、代际安全 `game_handle`）、`src/session/`（`live_sim_session`、`live_dialogue_session`、`dev_bridge`、`input_replay`、`multiplayer/mp_world_session`） | 通过 `IScriptHookRegistry` / `IDomainScriptPort` 向 L1 注入回调；可链接 `libsol`，不得包含 L3 遗留渲染/弹窗头文件 |
| **L3** | `src/legacy_frontends/` | SDL3 渲染与着色器、ImGui、音频、`ui_adaptor`、`input_manager`、菜单与对话框消费 `ChoiceSpec` | 隔离在 `legacy_frontends/`；终端 `CURSES` 与 `ImTui` 已冻结/退役 |
| **根目录** | `src/` | 仅保留入口与少数共享文件（`main.cpp`、`item.h`、`version.cpp`、`version.cmake`、`resource.rc`） | 根级文件数量冻结在 `<= 5` 边界内，禁止新增根级实现文件 |

## 四张核心扩展契约卡

所有新增引擎功能与领域修改均受以下四项硬契约约束（详见[设计原则与核心扩展契约](design-principles.md)）：

1. **四层边界与 `ccb_sim` 链接墙**：`tools/agent/check_arch_boundaries.py` 强制校验单向包含、`<= 800` 行软上限与 `<= 1000` 行硬上限；`tools/agent/check_sim_link_wall.py` 校验 `ccb_sim` 目标文件对前端与 SDL/ImGui/curses 符号未解析引用 `B0 = 0`。
2. **显式 `WorldRuntime&` 与只读 `ContentDatabase&`**：废除 `g->`、`get_map()`、`get_avatar()` 与 `overmap_buffer` 等可变全局单例；可变世界状态归属 `WorldRuntime` 实例，静态只读定义由冻结后的 `ContentDatabase` 持有。
3. **同构 `Character` + `PlayerSessionState` 与非阻塞 `ChoiceSpec`**：废除 `class avatar`；玩家与 NPC 共用 `Character`，玩家专属会话数据存入 `PlayerSessionState` 并由 `player_control_registry` / `player_control_modes` 绑定控制权；模拟逻辑通过 `ChoiceSession::query_active` 产出 `ChoiceSpec` 并以 `CommandResult::need_choice` 非阻塞返回（`U1=U2=U3=U5=0`）。
4. **版本化声明式组件编解码与 `IScriptHookRegistry` 回调反转**：存档、联机同步、Zeus 检查与蓝图共用 `component_schema<T>` / `component_codec`；L1 通过 `IScriptHookRegistry` 与 `IDomainScriptPort` 调用脚本，使独立测试与无脚本运行保持零 Lua 依赖。

## 数据、脚本与验证边界

- **Lua Platform v1 是唯一可执行内容与 Mod 语言**：通过 `local ccb = require("ccb")` 接入；先在共享有序虚拟机执行 `*.data.lua` / `ccb.content.*`，再在每个 Mod 独立的受信任 `lua_State` 运行 `main.lua`（见 [Lua Platform v1 总览](../api/lua/v1/overview.md)）。
- **JSON 退居底层配置与静态兼容数据**：仅保留引擎 UI/字体/颜色/键位/地理参数及遗留静态内容兼容注册（见 [JSON 契约总览](../json/overview.md)）。
- **三层验证与架构门禁**：按 `tests/standalone/`（Tier 1）→ `ccb_headless` 与 Lua 契约测试（Tier 2）→ `cata_test` 核心集成（Tier 3）分级验证（见[测试策略](../validation/testing.md)）。

```sh
# validation: agent-context
python3 tools/agent/check_project_metadata.py
python3 tools/agent/check_arch_boundaries.py --check --strict-target
```

CCB 会选择性移植兼容来源，并在 PR 中明确“共同行为”“上游变化”与“CCB 有意分歧”，由具名 `Responsible human` 承担审阅责任。
