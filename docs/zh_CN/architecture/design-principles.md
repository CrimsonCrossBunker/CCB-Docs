---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: architecture.design-principles
title: 设计原则与核心扩展契约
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
- src/protocol/command.h
- src/sim/world/world_runtime.h
- src/sim/world/content_database.h
- src/sim/world/choice_session.h
- src/sim/world/component_codec.h
- src/sim/scripting/script_hook_registry.h
- src/domains/character/player_session_state.h
- tools/agent/check_arch_boundaries.py
- tools/agent/check_sim_link_wall.py
- tools/agent/check_ui_blocking.py
source_symbols:
- class WorldRuntime
- struct ContentDatabase
- struct ChoiceSpec
- class ChoiceSession
- class IScriptHookRegistry
- struct PlayerSessionState
source_queries: []
source_fingerprint: 2c9297553bef9cbda952442522f3705ba2c35fe05647d9aaede854b90926248b
authority: source-and-tests
verified_commit: 3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
verified_at: '2026-12-07'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 37baa930dad6b167d10cb185bf94bab61f555c7462e926ec9bbf36315c8a6566
prerequisites:
- architecture.overview
depends_on: []
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: CCB contributors; see source paths and Git history.
example_validation_ids: []
api_version: null
deprecated: false
deprecation_replacement: null
risk_group: design
risk_level: normal
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/architecture/design-principles/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/architecture/design-principles/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/architecture/design-principles/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/architecture/design-principles/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
source_urls:
- path: src/protocol/command.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/protocol/command.h
- path: src/sim/world/world_runtime.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/sim/world/world_runtime.h
- path: src/sim/world/content_database.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/sim/world/content_database.h
- path: src/sim/world/choice_session.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/sim/world/choice_session.h
- path: src/sim/world/component_codec.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/sim/world/component_codec.h
- path: src/sim/scripting/script_hook_registry.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/sim/scripting/script_hook_registry.h
- path: src/domains/character/player_session_state.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/character/player_session_state.h
- path: tools/agent/check_arch_boundaries.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tools/agent/check_arch_boundaries.py
- path: tools/agent/check_sim_link_wall.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tools/agent/check_sim_link_wall.py
- path: tools/agent/check_ui_blocking.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tools/agent/check_ui_blocking.py
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28architecture.design-principles%29%3A+&body=Document+ID%3A+architecture.design-principles%0ALanguage%3A+zh_CN%0AVerified+commit%3A+3f9787e8f742d65abf6a85a51a6e99ac7bec5f31%0A%0ADescribe+the+documentation+problem%3A%0A
---

# 设计原则与核心扩展契约

CCB 的架构设计以**可测试性、单向依赖隔离、零全局可变状态、以及前后端解耦**为第一原则。任何源码修改或新机制提案，在写代码前都必须先通过下方四张**核心扩展契约卡**检验。

---

## 核心扩展契约卡（4 Core Extension Contract Cards）

### 契约卡 1：四层单向边界与 `ccb_sim` 链接墙

- **层级顺序**：`L0 (core/, protocol/)` → `L1 (sim/, domains/, activities/)` → `L2 (scripting/, session/)` → `L3 (legacy_frontends/)`。
- **绝对禁止**：
  - L0/L1/L2 不得反向 `#include` 更高层级头文件；
  - `src/core/`、`src/protocol/`、`src/sim/`、`src/session/` 严禁出现任何 `LEGACY_FRONTEND_HEADERS`（`sdltiles.h`、`cata_tiles.h`、`cursesdef.h`、`cursesport.h`、`cata_imgui.h`、`imtui/imtui.h`、`ui_manager.h`、`uilist.h`、`popup.h`、`inventory_ui.h`、`crafting_gui.h`、`render3d.h`）或系统图形头文件（`SDL3/`、`curses.h`、`imgui/` 等）；
  - `src/sim/` 中严禁出现多线程原语（`std::thread`、`std::mutex` 等）；模拟状态由单一模拟线程持有并推进。
- **单文件与根目录约束**：`src/` 根目录冻结（`<= 5` 文件）；模块化文件目标 `<= 800` 行、硬上限 `<= 1000` 行。
- **验证门禁**：
  - `python3 tools/agent/check_arch_boundaries.py --check --strict-target`
  - `python3 tools/agent/check_sim_link_wall.py`（保证 `ccb_sim` 对前端/UI 库未解析引用 `B0 = 0`）

### 契约卡 2：显式 `WorldRuntime&` 与只读 `ContentDatabase&`

- **消灭全局可变单例**：L1 模拟与领域代码严禁使用 `g->`、`get_map()`、`get_avatar()`、`get_player_character()`、`overmap_buffer` 或可变静态/线程局部状态（`G1=G2=G3=G4=0`）。
- **状态归属分离**：
  - **`ccb::sim::WorldRuntime`**（`src/sim/world/world_runtime.h`）：独占单个世界实例的可变状态，包含 `TurnClock`、`SeededRandomSource`、`CalendarState`、`DistractionSettings`、`TurnScheduler`、`SimulationRegionRegistry`、`WorldMutationLog`、`CommandDispatcher`、`ChoiceSession` 与显式服务表 `WorldRuntimeServices`；支持双世界并发隔离实例（`world_runtime_isolation_test`）。
  - **`ccb::sim::ContentDatabase`**（`src/sim/world/content_database.h`）：在内容装载完成后调用 `freeze(generation)` 冻结为只读视图，向所有 `WorldRuntime` 共享不可变静态原型（物品、配方、怪物模板等）。

### 契约卡 3：同构 `Character` + `PlayerSessionState` 与非阻塞 `ChoiceSpec`

- **消灭 `class avatar`**：玩家与 NPC 统一由领域模型 `Character`（`src/domains/character/character.h`）表达；玩家会话独有字段（如日记、`map_memory`、关注点、`movecounter`、`follower_ids`、`local_player_id`）剥离至 `ccb::domains::character::PlayerSessionState`（`src/domains/character/player_session_state.h`）。
- **控制权与观察者相机**：玩家附身角色、观察者模式（Zeus Observer）与权限校验（`player` / `zeus_gm` / `script_director` / `dev_mcp`）由 `player_control_registry`（`src/domains/character/player_control.h`）与纯 L1 `player_control_modes`（`src/sim/control/player_control_modes.h`）统一裁决。
- **非阻塞交互协议（`U1=U2=U3=U5=0`）**：
  - 模拟规则与领域代码**严禁**直接调用 `uilist`、`popup`、`query_yn` 或 `get_input_event()` 阻塞主循环。
  - 当行为需要用户确认、列表选择、坐标点选或数值/文本输入时，构造 `ccb::protocol::ChoiceSpec`（`src/protocol/command.h`）调用 `ChoiceSession::query_active(rt, spec)` 或 `consume_active(rt, spec)`。
  - 若尚未提供答案，`ChoiceSession` 记录挂起请求并让规则不修改世界状态提前返回，`CommandDispatcher` 向调用方返回 `CommandResult::need_choice(spec)`；前端/测试/MCP 填充 `ChoiceAnswer` 后重入完成提交。
  - 门禁：`python3 tools/agent/check_ui_blocking.py --check`。

### 契约卡 4：版本化声明式组件编解码与 `IScriptHookRegistry` 回调反转

- **统一声明式编解码**：存档（`src/domains/savegame/character_component_codec.h`）、蓝图、联机实体快照与 Zeus 检查均基于 L0 `ccb::protocol::component_schema<Record>` 与 L1 `src/sim/world/component_codec.h`（显式 `schema_version_t`、`field_descriptor`、`legacy_alias` 与默认值），避免手工复制易漏字段的分散读写代码。
- **脚本回调反转（Callback Inversion）**：
  - L1 仅定义纯虚接口 `ccb::sim::IScriptHookRegistry`（`src/sim/scripting/script_hook_registry.h`）与 `ccb::sim::scripting::IDomainScriptPort`（`src/sim/scripting/domain_script_port.h`），以及零依赖空实现 `NullScriptHookRegistry`。
  - L2 `src/scripting/lua_platform/lua_script_hook_adapter.{h,cpp}` 实现 `LuaScriptHookAdapter` 与 `LuaDomainScriptPortAdapter`，在运行时通过 `mount_lua_script_hook_registry(&rt)` 挂载到 `WorldRuntime`。因此 `ccb_sim` 和 `tests/standalone/` 可以完全不链接 Lua 而独立编译与测试。

---

## 提案评估与内容边界

1. **先定义可观察问题**：明确受影响玩家/开发者路径、成功标准、失败模式与不变量。
2. **Lua Platform v1 优先，禁止 EOC 回潮**：所有新增游戏玩法、物品用法、任务与事件钩子必须使用 `require("ccb")` 进入 `Lua Platform v1`；**EOC 已完全删除**，被动 JSON 仅保留用于底层引擎配置与静态原型兼容。
3. **禁止在未拆分子职责前堆叠超大文件**：触碰超标文件前必须先按职责拆分到 `src/domains/<domain>/` 模块内。
4. **选择性移植上游与 `Responsible human`**：清晰区分共同祖先行为、上游新特性与 CCB 有意分歧；每个 PR 必须由真实人类作为 `Responsible human` 审查完整 diff 与验证证据。
