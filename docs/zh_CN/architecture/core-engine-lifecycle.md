---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: architecture.core-engine-lifecycle
title: 核心引擎生命周期与回合循环
language: zh_CN
status: active
doc_type: explanation
audiences:
- experienced-contributor
- maintainer
- api-user
owners:
- CCB maintainers
reviewers:
- Documentation reviewers
review_interval_days: 90
last_human_reviewer: LYHGLYTX
source_paths:
- src/main.cpp
- src/session/headless_main.cpp
- src/sim/world/world_runtime.h
- src/sim/world/turn_scheduler.h
- src/sim/world/command_dispatcher.h
- src/sim/world/choice_session.h
- src/scripting/lua_platform/lua_platform_loader.h
- src/scripting/lua_platform/lua_script_hook_adapter.h
source_symbols:
- class WorldRuntime
- class TurnScheduler
- class CommandDispatcher
- class ordered_data_session
- mount_lua_script_hook_registry
source_queries: []
source_fingerprint: 7d1ad0a86a1b59e1187f823d72e5d3e9ed167ace49459d806c471baf85996a9d
authority: source-and-tests
verified_commit: 3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
verified_at: '2026-12-07'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: b0d643abb6aa47548287b529c7f9495da2be54e8da03b0739fd441f23210648d
prerequisites:
- architecture.overview
depends_on:
- architecture.design-principles
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: CCB contributors; see source paths and Git history.
example_validation_ids: []
api_version: null
deprecated: false
deprecation_replacement: null
risk_group: architecture
risk_level: normal
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/architecture/core-engine-lifecycle/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/architecture/core-engine-lifecycle/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/architecture/core-engine-lifecycle/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/architecture/core-engine-lifecycle/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
source_urls:
- path: src/main.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/main.cpp
- path: src/session/headless_main.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/session/headless_main.cpp
- path: src/sim/world/world_runtime.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/sim/world/world_runtime.h
- path: src/sim/world/turn_scheduler.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/sim/world/turn_scheduler.h
- path: src/sim/world/command_dispatcher.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/sim/world/command_dispatcher.h
- path: src/sim/world/choice_session.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/sim/world/choice_session.h
- path: src/scripting/lua_platform/lua_platform_loader.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/scripting/lua_platform/lua_platform_loader.h
- path: src/scripting/lua_platform/lua_script_hook_adapter.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/scripting/lua_platform/lua_script_hook_adapter.h
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28architecture.core-engine-lifecycle%29%3A+&body=Document+ID%3A+architecture.core-engine-lifecycle%0ALanguage%3A+zh_CN%0AVerified+commit%3A+3f9787e8f742d65abf6a85a51a6e99ac7bec5f31%0A%0ADescribe+the+documentation+problem%3A%0A
---

# 核心引擎生命周期与回合循环

本文档说明 **Cataclysm: Cleanwater Bomb（CCB）** 在四层架构重构后的完整引擎生命周期：从进程引导、静态内容装载、Lua Platform v1 挂载、`WorldRuntime` 初始化，到基于 `CommandDispatcher` + `ChoiceSession` + `TurnScheduler` 的非阻塞回合推进，以及声明式存档与安全退出。

---

## 1. 四层生命周期全景图

```mermaid
sequenceDiagram
    autonumber
    participant Entry as "入口: main.cpp / headless_main.cpp"
    participant Data as "静态数据: DynamicDataLoader / ContentDatabase"
    participant Lua as "L2 脚本: ordered_data_session / lua_platform"
    participant Sim as "L1 运行时: WorldRuntime / TurnScheduler"
    participant Session as "L2 会话: live_sim_session / CommandDispatcher"
    participant View as "L3 前端或无头输出: ui_adaptor / IViewportPresentationPort"

    Entry->>Entry: 初始化分配器(cata_allocator)、日志、本地化与命令行参数
    Entry->>Data: 加载核心配置与 Mod 静态定义，随后调用 ContentDatabase::freeze()
    Entry->>Lua: 执行 *.data.lua (ordered_data_session) 与各 Mod 独立 lua_State
    Entry->>Sim: 构建 WorldRuntime(WorldRuntimeServices, seed) 与 player_control_modes
    Lua->>Sim: mount_lua_script_hook_registry(&rt) 注入 IScriptHookRegistry
    Sim->>Lua: 经 IScriptHookRegistry 触发 world_ready

    loop 每回合交互与模拟步进
        View->>Session: 提交 WorldCommand / 响应 ChoiceSpec
        Session->>Sim: CommandDispatcher::dispatch(runtime, log, cmd)
        alt 需要玩家选择
            Sim-->>Session: 返回 CommandResult::need_choice(ChoiceSpec)
            View-->>Session: 收集 ChoiceAnswer 并重入派发
        else 规则可提交
            Sim->>Sim: TurnScheduler::execute_turn(wr, hooks) 五阶段推进
            Sim->>Lua: 经 IScriptHookRegistry 分派同步钩子与计划任务
            Sim-->>View: 发布 WorldMutationLog / 更新视图快照
        end
    end

    Entry->>Sim: component_codec / savegame 原子持久化世界与 Lua 状态
    Entry->>Lua: unmount_lua_script_hook_registry(&rt) 并 lua_platform::shutdown()
```

---

## 2. 阶段一：进程引导与双模式入口

CCB 区分图形桌面入口与纯模拟无头入口：

- **图形桌面入口（`src/main.cpp` → `cataclysm-tiles`）**：初始化 `cata::init_allocator()`、诊断日志、多语言目录、`SDL3` 图形/音频后端（L3 `src/legacy_frontends/`）、主菜单与 `live_sim_session`。
- **纯无头入口（`src/session/headless_main.cpp` → `ccb_headless`）**：仅链接 L0/L1（`ccb_sim`）与 L2（`src/scripting/`、`src/session/`），完全不链接 SDL3、ImGui 或 curses；通过 `--seed`、`--turns`、`--datadir`、`--user-dir`、`--verify-only` 调用 `ccb::sim::execute_headless_simulation(...)` 进行确定性模拟或 Mod 校验。

---

## 3. 阶段二：只读 `ContentDatabase` 与两阶段 Lua 装载

静态内容与可执行 Mod 内容按严格顺序进入只读原型层与隔离运行时：

1. **Mod 拓扑解析（`src/domains/systems/mod_manager.cpp`）**：发现核心包 `ccb`（兼容 `dda` 别名）与启用 Mod 的依赖拓扑顺序；在读取可执行 `mod.lua` 前告知受信任代码执行策略。
2. **有序数据阶段（`ordered_data_session`）**：`src/scripting/lua_platform/lua_platform_loader.cpp` 先通过 `load_core_content()` 与 `ordered_data_session` 在共享有序 Lua VM 中运行 `*.data.lua`，调用 `ccb.content.*` 与底层 JSON 配置共同构建静态注册表。全部静态定义校验与 `finalize` 完成后，通过 `ContentDatabase::freeze(generation)` 冻结为跨世界只读视图。
3. **每 Mod 隔离运行时**：为每个启用 Mod 创建独立的 Lua 5.4 `lua_State`（`prepare_mods`），安装 package-local `require("ccb")` 表，并以可回滚候选态准备 `main.lua`；提交后通过 `mount_lua_script_hook_registry(&rt)` 把 L2 的 `LuaScriptHookAdapter` 与 `LuaDomainScriptPortAdapter` 绑定到 L1 `WorldRuntime`。
   - 当以无脚本模式或独立测试运行 `ccb_sim` 时，L1 默认使用 `NullScriptHookRegistry`，完全不依赖 Lua 符号。

---

## 4. 阶段三：`WorldRuntime`、非阻塞命令与五阶段回合循环

### 4.1 实例化世界状态

每个活跃世界对应一个 `ccb::sim::WorldRuntime`（`src/sim/world/world_runtime.h`），独立持有：
- `TurnClock`、`SeededRandomSource`、`CalendarState` 与 `DistractionSettings`（不再依赖进程全局静态变量）；
- `SimulationRegionRegistry` 与活跃 `map` / `overmapbuffer`；
- `CommandDispatcher`、`ChoiceSession`、`WorldMutationLog` 与 `TurnScheduler`；
- 绑定到 `Character` 与 `PlayerSessionState` 的控制权状态（`player_control_registry` 与 `player_control_modes`）。

### 4.2 非阻塞命令与 `ChoiceSpec` 交互

在旧设计中，模拟函数遇到询问时直接调用阻塞弹窗；在重构后的架构中：

1. 调用方（本地输入、回放系统、联机服务或 Zeus/MCP 工具）构造 `ccb::protocol::WorldCommand` 并交给 `CommandDispatcher::dispatch(runtime, log, cmd)`。
2. L1 领域处理器通过 `ChoiceSession::query_active(rt, spec)` 或 `consume_active(rt, spec)` 查询交互答案；若尚未提供对应 `ChoiceAnswer`，处理器不修改任何状态并提前返回，`CommandDispatcher` 返回 `CommandResult::need_choice(spec)`。
3. L2/L3 适配器将 `ChoiceSpec` 渲染为前端提示或从重放队列读取答案，随后携带 `ChoiceAnswer` 重入执行直至 `CommandStatus::applied`。

### 4.3 `TurnScheduler` 五阶段步进

单次回合执行由 `ccb::sim::TurnScheduler::execute_turn(wr, hooks)`（`src/sim/world/turn_scheduler.h`）按严格位掩码顺序推进 5 个阶段：

1. `TurnPhase::advance_clock`：推进 `TurnClock` 与季节/昼夜状态；
2. `TurnPhase::pre_turn_systems`：处理预回合状态失效、活动中断检查与环境准备；
3. `TurnPhase::actor_turns`：按动作点数（AP）推进同构 `Character`、`npc`、`monster` 与 `player_activity` / `activity_actor`；
4. `TurnPhase::world_systems`：步进物理场（`field`）、有限水体（`finite_water`）、天气（`weather`）、物品唤醒与车辆物理；
5. `TurnPhase::post_turn_commit`：提交 `WorldMutationLog` 事件流、分发 `IScriptHookRegistry` 回合事件与到期 `ccb.tasks`、并通知 `IViewportPresentationPort` / `ui_adaptor` 刷新视图。

---

## 5. 阶段四：声明式持久化与安全关机

1. **原子存档**：`src/domains/savegame/` 通过版本化 `component_schema<T>`（`character_component_codec`）与 `savegame` 原子写入世界、地图块、`Character`、`PlayerSessionState` 与活跃实体，拒绝写死未版本化的临时缓存。
2. **Lua 持久状态与任务**：`ccb.state` 与 `ccb.tasks` 随对应作用域安全写入，保留 `last_task_id` 计数防重复。
3. **卸载与析构**：依次解除 `live_sim_session` 绑定、调用 `unmount_lua_script_hook_registry(&rt)` 与 `cata::lua_platform::shutdown()`，最后释放 `WorldRuntime` 与前端后端资源。
