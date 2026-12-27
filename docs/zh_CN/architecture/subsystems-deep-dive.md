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
source_fingerprint: 553ec144e5c542f5db6dc171f20e775d50dfc2dd4afe1b28298ea5b176da34d8
authority: source-and-tests
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 372ff11cadaf39a06813d76a248c2b8d9e44a380a31ca134e57613aa33d97b3a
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
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: src/sim/world/world_runtime.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/sim/world/world_runtime.h
- path: src/sim/world/content_database.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/sim/world/content_database.h
- path: src/sim/world/turn_scheduler.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/sim/world/turn_scheduler.h
- path: src/sim/control/player_control_modes.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/sim/control/player_control_modes.h
- path: src/domains/character/character.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/character/character.h
- path: src/domains/character/player_session_state.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/character/player_session_state.h
- path: src/domains/map/finite_water.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/map/finite_water.h
- path: src/scripting/lua_platform/lua_platform_handle.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_handle.h
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28architecture.subsystems-deep-dive%29%3A+&body=Document+ID%3A+architecture.subsystems-deep-dive%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# 子系统是怎么串起来协作的

各个子系统的内部细节已经分门别类放进了[子系统技术手册](../subsystems/character.md)。这一页不重复堆类图，而是用 **3 个你在游戏里天天见到的真实动作**，带你顺着代码看它们是怎么接力配合的。

## 场景 1：玩家拿着水壶去水坑打水

一个看似简单的动作，其实依次穿过了 **角色、物品口袋、有限水体和世界日志** 四个系统：

```text
1. Character（操作者） 发起“装水”命令
2. item / item_pocket  检查水壶是不是 watertight（防水），还剩多少 ml
3. finite_water        判断脚下水源类型，按实际装入量扣除水坑水量
4. WorldMutationLog    记录地块和物品变化，通知界面刷新
```

- **为什么要这样串？**：如果水量不归 `finite_water` 统一结算，水壶就会变成“无限白嫖”；把水密属性留在 `item_pocket`，漏水布袋自然装不住水。
- **延伸手册**：[物品与口袋](../subsystems/items.md)、[有限水体与环境](../subsystems/water.md)。

## 场景 2：怪物挥爪打中玩家，并触发 Lua 反击效果

战斗结算先在纯规则层算完伤害，再通过“回调插座”轻轻叫一声 Lua 脚本：

```cpp
// L1 规则层：算完命中与护甲减伤后，只通知抽象插座
void notify_melee_hit( WorldRuntime &rt, Creature &attacker,
                       Creature &target, item &weapon ) {
    rt.hooks().observe_melee_attack( attacker, target, weapon );
}
```

- **核心协作链**：
  1. `combat_system` / `melee_attack` 算出命中部位、护甲吸收与残余伤害。
  2. `Character`（`src/domains/character/character.h`）扣除对应部位 HP，而玩家专属的地图记忆等会话态留在 `PlayerSessionState` 中不受影响。
  3. L1 通过 `IScriptHookRegistry` 发出通知；如果挂载了 L2 的 `LuaScriptHookAdapter`，订阅了 `on_creature_melee_attacked` 的 Mod 脚本就会收到带安全检查的 `GameHandle`。
- **延伸手册**：[战斗、伤害与护甲](../subsystems/combat.md)、[角色与生物](../subsystems/character.md)。

## 场景 3：Mod 拿着旧句柄操作刚被拆散的载具或变形物品

在 Lua 里拿到一个载具或物品句柄（`game_handle`）后，如果那辆车在碰撞中解体，或者物品原地变形（比如罐头变成空罐头），直接解引用指针会导致程序闪退。CCB 在 L2 桥接层加了一道“编号核对门禁”：

```cpp
// L2 桥接层示意：每次从 Lua 访问实体，都先核对代际编号
if( handle.runtime_generation() != cur_runtime_gen
    || handle.world_generation() != cur_world_gen ) {
    return error_result( "stale handle" );
}
```

- **三道核对**：`runtime_generation`（运行时是否重建）、`world_generation`（是否切了世界或读档），以及实体自身的代际计数器（如物品的 `item_identity_generation_`、载具解体时调用 `retire_vehicle_handle_identity`）。
- **结果**：旧句柄不会崩溃，只会干净地返回 `ok = false`，提醒脚本“对象已经不存在了”。
- **延伸手册**：[车辆动力学与部件](../subsystems/vehicles.md)、[C++ Lua 桥接](../cpp/lua-bridge.md)。

## 4. 顺着这 3 条线去查具体手册

| 想深入的单个子系统 | 直接去这里 |
| --- | --- |
| 角色、身体部位与 `PlayerSessionState` | [角色与生物技术手册](../subsystems/character.md) |
| 物品图纸/实物、嵌套口袋与容量 | [物品与口袋技术手册](../subsystems/items.md) |
| 滑窗地图、`overmap` 与 `define_mapgen` | [地图与生成技术手册](../subsystems/map.md) |
| 护甲覆盖、伤害吸收与战斗钩子 | [战斗与伤害技术手册](../subsystems/combat.md) |
| 有限水体、天气与环境物理场 | [有限水体与环境技术手册](../subsystems/water.md) |
| 载具刚体、传动系、轮胎与电器 | [车辆与部件技术手册](../subsystems/vehicles.md) |

<details>
<summary>核心跨系统头文件速查表（给 C++ 开发者）</summary>

- `src/sim/world/world_runtime.h`：世界运行时总管。
- `src/sim/world/content_database.h`：冻结后的只读静态定义库。
- `src/sim/world/turn_scheduler.h`：五阶段回合调度。
- `src/sim/control/player_control_modes.h`：控制权与观察者模式。
- `src/domains/character/character.h` & `player_session_state.h`：同构角色与玩家会话态。
- `src/domains/map/finite_water.h`：有限水体守恒与水源分类。
- `src/scripting/lua_platform/lua_platform_handle.h`：代际安全句柄与载具身份注销。

</details>
