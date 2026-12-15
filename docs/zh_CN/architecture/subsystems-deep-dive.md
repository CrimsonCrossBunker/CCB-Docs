---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: architecture.subsystems-deep-dive
title: 核心引擎子系统深度剖析
language: zh_CN
status: active
doc_type: explanation
audiences:
- experienced-contributor
- maintainer
- mod-author
- api-user
owners:
- CCB maintainers
reviewers:
- Documentation reviewers
review_interval_days: 90
last_human_reviewer: LYHGLYTX
source_paths:
- src/sim/world/world_runtime.h
- src/sim/world/content_database.h
- src/sim/world/turn_scheduler.h
- src/sim/control/player_control_modes.h
- src/domains/character/character.h
- src/domains/character/player_session_state.h
- src/domains/map/finite_water.h
- src/scripting/lua_platform/lua_platform_handle.h
source_symbols:
- 'class Character : public Creature, public visitable'
- struct PlayerSessionState
- class player_control_modes
- water_source_kind
- class game_handle
source_queries: []
source_fingerprint: 5e36809fb5c602d9e62f304d627b8f8a2dfa1970aab9bafa3ea1937d1d7a9410
authority: source-and-tests
verified_commit: 3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
verified_at: '2026-12-07'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 68d371102a7958f39e6ef0da5fe4b246512af4da13b6a854a3f7f4d2b91a6d83
prerequisites:
- architecture.overview
depends_on:
- architecture.design-principles
- architecture.subsystem-map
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/architecture/subsystems-deep-dive/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/architecture/subsystems-deep-dive/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/architecture/subsystems-deep-dive/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/architecture/subsystems-deep-dive/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
source_urls:
- path: src/sim/world/world_runtime.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/sim/world/world_runtime.h
- path: src/sim/world/content_database.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/sim/world/content_database.h
- path: src/sim/world/turn_scheduler.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/sim/world/turn_scheduler.h
- path: src/sim/control/player_control_modes.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/sim/control/player_control_modes.h
- path: src/domains/character/character.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/character/character.h
- path: src/domains/character/player_session_state.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/character/player_session_state.h
- path: src/domains/map/finite_water.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/map/finite_water.h
- path: src/scripting/lua_platform/lua_platform_handle.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/scripting/lua_platform/lua_platform_handle.h
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28architecture.subsystems-deep-dive%29%3A+&body=Document+ID%3A+architecture.subsystems-deep-dive%0ALanguage%3A+zh_CN%0AVerified+commit%3A+3f9787e8f742d65abf6a85a51a6e99ac7bec5f31%0A%0ADescribe+the+documentation+problem%3A%0A
---

# 核心引擎子系统深度剖析

本文面向 C++ 引擎贡献者与高级 Mod 作者，深入拆解 **Cataclysm: Cleanwater Bomb（CCB）** 重构后的四层模块边界、核心实体继承与组合模型、非阻塞命令调度以及 Lua Platform v1 桥接设计。

---

## 1. 四层模块依赖总览

```mermaid
graph TD
    subgraph L3["L3 遗留前端层 (src/legacy_frontends/)"]
        UI["ui_adaptor / ui_prompt_hook"]
        Input["input_manager / input_context"]
        SDL["SDL3 渲染与着色器 / 音频"]
    end

    subgraph L2["L2 脚本与会话层 (src/scripting/, src/session/)"]
        Lua["Lua Platform v1 (ordered_data_session / LuaScriptHookAdapter)"]
        Session["live_sim_session / dev_bridge / mp_world_session"]
    end

    subgraph L1["L1 纯模拟与领域层 (ccb_sim: src/sim/, src/domains/, src/activities/)"]
        Kernel["WorldRuntime / ContentDatabase / CommandDispatcher / TurnScheduler"]
        Domains["Character + PlayerSessionState / item / map / finite_water / vehicle"]
        Activities["player_activity / activity_actor"]
        ScriptPort["IScriptHookRegistry / IDomainScriptPort"]
    end

    subgraph L0["L0 核心与协议层 (src/core/, src/protocol/)"]
        Proto["ChoiceSpec / WorldCommand / component_schema / actor_handle"]
    end

    L3 --> L2
    L3 --> L1
    L2 --> L1
    L1 --> L0
    Lua -.实现.-> ScriptPort
```

---

## 2. 同构实体模型：`Creature`、`Character` 与 `PlayerSessionState`

CCB 已彻底**移除 `class avatar` 继承分支**，改为“同构角色实体 + 玩家会话状态组合 + 控制权注册表”架构：

```mermaid
classDiagram
    class Creature {
        +tripoint pos()
        +int get_moves()
        +int get_hp()
        +deal_damage(damage_instance)
        +process_turn()
    }
    class Character {
        +inventory inv
        +bodypart_map body
        +wield(item)
        +wear_item(item)
        +WorldRuntime* world()
    }
    class PlayerSessionState {
        +player_id local_player_id
        +unique_ptr~map_memory~ player_map_memory
        +vector~point_of_interest~ points_of_interest
        +set~character_id~ follower_ids
        +int movecounter
    }
    class player_control_registry {
        +bind_world(WorldRuntime*)
        +effective_view_center(sim_world_iface)
        +prompts()
    }
    class npc {
        +npc_attitude attitude
        +npc_autonomy
    }
    class monster {
        +mtype* type
        +plan_path()
        +special_attacks
    }

    Creature <|-- Character
    Character <|-- npc
    Creature <|-- monster
    Character o-- PlayerSessionState : "玩家会话态组合"
    player_control_registry --> Character : "附身与观察者控制"
```

- **同构 `Character`（`src/domains/character/character.h`）**：统一承载玩家与 NPC 的属性、12 身体部位模型、穿戴、武器、制作知识与技能。
- **`PlayerSessionState`（`src/domains/character/player_session_state.h`）**：独立持有玩家专属的地图记忆（`map_memory`）、兴趣点、随从集合、每日卡路里记录与 `local_player_id`。
- **`player_control_modes` 与 `player_control_registry`**：管理附身角色切换、Zeus 观察者自由视角以及多角色联机控制权限。

---

## 3. 运行时隔离：`WorldRuntime`、`ContentDatabase` 与 `TurnScheduler`

- **`ContentDatabase`（`src/sim/world/content_database.h`）**：持有只读静态原型指针（`Item_factory`、`recipe_dictionary`、`MonsterGenerator`），加载结束后通过 `freeze(generation)` 锁定为不可变共享视图。
- **`WorldRuntime`（`src/sim/world/world_runtime.h`）**：独占单一世界实例的全部可变状态（`TurnClock`、`SeededRandomSource`、`CalendarState`、`SimulationRegionRegistry`、`WorldMutationLog`、`CommandDispatcher`、`ChoiceSession` 与显式 `WorldRuntimeServices`）。多个 `WorldRuntime` 可在同进程内彼此完全隔离地推进 100+ 回合（`dual_world_runtime_isolation_test`）。
- **`TurnScheduler`（`src/sim/world/turn_scheduler.h`）**：将每回合拆分为 `advance_clock`、`pre_turn_systems`、`actor_turns`、`world_systems`、`post_turn_commit` 五个显式阶段。

---

## 4. 非阻塞决策与持续活动：`ChoiceSpec` 与 `activity_actor`

1. **非阻塞交互协议**：`src/protocol/command.h` 定义 `ChoiceSpec`（`confirm`、`select_one`、`select_many`、`target_coord`、`integer_input`、`text_input`）与 `ChoiceAnswer`。L1 领域与活动代码调用 `ChoiceSession::query_active(rt, spec)`，缺答案时立即返回 `CommandResult::need_choice(spec)`，彻底消除 `uilist`/`popup` 阻塞模拟线程。
2. **持续活动（`src/activities/`）**：`player_activity` 与多态 `activity_actor` 管理跨回合制作、修理、搜刮、搬运与睡眠，支持活动中断与安全暂停/恢复（`p1_craft`、`p1_reload` 等通过持久选择队列续跑）。

---

## 5. 地图、有限水体与三维世界（`src/domains/map/`、`src/domains/worldgen/`）

- **三维网格与滑窗**：以 `12 × 12 × 1` 格的 `submap` 为存储单元，活跃角色或联机 `resident_region` 周围维持 `11 × 11` 个 `submap` 的 `map` 缓存；大尺度地理以 `overmap`（`180 × 180` OMT）与 `overmapbuffer` 索引。
- **有限水体（`finite_water.{h,cpp}`）**：水体遵循体积守恒与重力流向，区分淡水/咸水与有限/无限水源（`water_source_kind`），在 `world_systems` 阶段计算水位平衡与水泵抽排。

---

## 6. 物品、Pocket 嵌套树与声明式编解码

- **递归 Pocket 容器（`src/item.h`、`src/domains/items/`）**：`item` 持有 `item_contents` 与多个 `item_pocket`，按质量（g）、体积（ml）、长度（mm）、水密（`watertight`）、刚性（`rigid`）与取放 AP 消耗递归计算容量与总重。
- **版本化组件编解码（`src/protocol/component_schema.h`、`src/sim/world/component_codec.h`、`src/domains/savegame/character_component_codec.h`）**：以统一 schema 描述存档、联机增量快照、蓝图与 Zeus 检查字段，兼容 `legacy_alias` 与版本升级默认值。

---

## 7. Lua Platform v1 回调反转与代际安全句柄

- **回调反转（`IScriptHookRegistry` / `IDomainScriptPort`）**：L1 仅调用抽象接口，不引入任何 `sol2` 或 `lua.h` 头文件；L2 `src/scripting/lua_platform/lua_script_hook_adapter.{h,cpp}` 实现适配器并在运行时挂载。
- **代际安全句柄（`game_handle`）**：`src/scripting/lua_platform/lua_platform_handle.{h,cpp}` 为 `Character`、`npc`、`item`、`vehicle`、`basecamp` 绑定实体身份指针与代际计数器（`runtime_generation` / `world_generation` / `item_identity_generation_`），实体销毁、重载或物品原地转换后立即使旧句柄失效并安全返回错误，杜绝悬垂指针崩溃。
