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
source_fingerprint: 6c84727ab2aadd125ec2f1b3330259debe6937d97658f5b6fe5b7d7268e31ea4
authority: source-and-tests
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: f1e1ffd1f134d1f838a44f655375d6e4f215a92df13d511272a8df9a8c4cf957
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
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: src/main.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/main.cpp
- path: src/session/headless_main.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/session/headless_main.cpp
- path: src/sim/world/world_runtime.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/sim/world/world_runtime.h
- path: src/sim/world/turn_scheduler.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/sim/world/turn_scheduler.h
- path: src/sim/world/command_dispatcher.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/sim/world/command_dispatcher.h
- path: src/sim/world/choice_session.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/sim/world/choice_session.h
- path: src/scripting/lua_platform/lua_platform_loader.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_loader.h
- path: src/scripting/lua_platform/lua_script_hook_adapter.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_script_hook_adapter.h
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28architecture.core-engine-lifecycle%29%3A+&body=Document+ID%3A+architecture.core-engine-lifecycle%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# 核心引擎生命周期：从开机到存盘退出

这一页带你按时间顺序看清 CCB 运行时到底经历了什么。不用先背 C++ 类名，只要顺着四个生活化的阶段读下来就行：**准备启动 → 抄书加载内容 → 一回合一回合推演 → 存盘收工。**

## 1. 一张图看懂主干流程

```mermaid
sequenceDiagram
    participant Entry as "启动入口"
    participant Data as "静态内容与 Lua"
    participant Sim as "世界运行时"
    participant View as "界面或无头工具"

    Entry->>Data: 1. 读取配置与 Mod，冻结只读图纸
    Data->>Sim: 2. 建好世界实例，插上 Lua 回调
    Sim->>Data: 触发 world_ready
    loop 每一回合
        View->>Sim: 3. 提交玩家命令 / 选择答案
        Sim-->>View: 若需确认则返回 ChoiceSpec，否则推进五阶段
    end
    Entry->>Sim: 4. 原子存档，卸载 Lua 并退出
```

## 2. 四步大白话拆解

### 第一步：准备启动（两种运行方式）
引擎有两个入口程序，你可以按需选一个：
- **带画面的游戏（`cataclysm-tiles`）**：入口在 `src/main.cpp`，先准备内存分配、日志、多语言翻译和 SDL3 窗口/音频，然后打开主菜单。
- **不带画面的无头程序（`ccb_headless`）**：入口在 `src/session/headless_main.cpp`，完全不连窗口库，专门用来配合 `--seed`、`--turns`、`--verify-only` 做快速模拟或检查 Mod 有没有报错。

### 第二步：加载图纸与挂接脚本（开机先抄书）
在玩家真正进入世界之前，引擎按固定顺序完成内容准备：
1. **排序依赖**：`src/domains/systems/mod_manager.cpp` 找到核心包和启用的 Mod，按依赖顺序排好队。
2. **集中抄静态定义**：先跑各 Mod 的 `*.data.lua`（`ordered_data_session`）与底层 JSON 配置，把物品、配方、怪物模板全部核对完毕，再把 `ContentDatabase` 冻结为只读视图。
3. **启动独立 Lua 虚拟机**：每个启用 Mod 拿到自己独立的 Lua 5.4 运行环境，执行 `main.lua` 并把 `require("ccb")` 的回调挂到 `WorldRuntime` 上；如果不编 Lua（比如独立小测试），规则层就使用空的 `NullScriptHookRegistry` 照常运行。

### 第三步：一回合一回合推演（非阻塞循环）
进入游戏后，所有动作都通过“提交命令 → 推进回合”来驱动：
- 玩家操作、联机指令或回放脚本都会被包装成 `WorldCommand`（命令对象），交给 `CommandDispatcher::dispatch` 处理。
- 如果规则中间需要玩家做决定，它不会卡住弹窗，而是通过 `ChoiceSession` 返回 `CommandResult::need_choice(spec)`；等界面把 `ChoiceAnswer` 送回来，再继续执行。
- 决定完成后，`TurnScheduler::execute_turn` 严格按 **5 个固定阶段**走完这一回合（先拨表 → 预备检查 → 所有角色行动 → 水体/天气/火焰等世界物理 → 结算通知与定时任务）。

### 第四步：安全存档与关机
- `src/domains/savegame/` 使用统一的版本化编解码（`component_codec`）原子写入世界、地图块、角色和玩家会话态。
- `ccb.state` 与 `ccb.tasks` 随各自作用域保存，并记录 `last_task_id` 防止任务重复执行。
- 退出时按相反顺序解绑会话、卸载 Lua 钩子（`unmount_lua_script_hook_registry`）并关闭脚本引擎，最后释放世界和窗口资源。

## 3. 五个回合阶段与源码对照

| 顺序 | 阶段名（`TurnPhase`） | 这一步在做什么 |
| --- | --- | --- |
| 1 | `advance_clock` | 推进世界时钟、昼夜光线和季节日历 |
| 2 | `pre_turn_systems` | 失效过期缓存、检查活动中断与回合前准备 |
| 3 | `actor_turns` | 按行动点数推进 `Character`、NPC、怪物和持续活动 |
| 4 | `world_systems` | 推演火焰烟雾场、有限水体流动、天气变化与载具物理 |
| 5 | `post_turn_commit` | 提交变更日志、触发 Lua 回合钩子与到期 `ccb.tasks`，通知界面刷新 |

## 4. 关键概念与源码位置速查

| 阶段 | 主要负责的 C++ 类 / 函数 | 权威文件 |
| --- | --- | --- |
| 桌面入口 / 无头入口 | `main` / `execute_headless_simulation` | `src/main.cpp`、`src/session/headless_main.cpp` |
| 静态图纸只读库 | `ContentDatabase::freeze` | `src/sim/world/content_database.h` |
| 独立世界实例 | `WorldRuntime` | `src/sim/world/world_runtime.h` |
| 命令与非阻塞选择 | `CommandDispatcher`、`ChoiceSession` | `src/sim/world/command_dispatcher.h`、`src/sim/world/choice_session.h` |
| 五阶段回合调度器 | `TurnScheduler::execute_turn` | `src/sim/world/turn_scheduler.h` |
| Lua 装卸与回调挂载 | `ordered_data_session`、`mount_lua_script_hook_registry` | `src/scripting/lua_platform/lua_platform_loader.h`、`lua_script_hook_adapter.h` |

<details>
<summary>为什么 `WorldRuntime` 可以同时开好几个？</summary>

时钟（`TurnClock`）、随机源（`SeededRandomSource`）、日历（`CalendarState`）、活动区域表（`SimulationRegionRegistry`）和变更日志（`WorldMutationLog`）都挂在单个 `WorldRuntime` 对象下，不再使用进程全局静态变量。所以测试里可以在同一个进程里同时跑两个彼此隔离的世界。

</details>
