---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: cpp.character
title: Character 子系统
language: zh_CN
status: active
doc_type: reference
audiences:
- experienced-contributor
- maintainer
- api-user
owners:
- CCB maintainers
reviewers:
- Documentation reviewers
review_interval_days: 120
last_human_reviewer: LYHGLYTX
source_paths:
- src/domains/character/character.h
- src/domains/character/character.cpp
- src/domains/character/player_session_state.h
- src/domains/character/player_control.h
- src/domains/savegame/character_component_codec.h
- tests/character_modifier_test.cpp
source_symbols:
- 'class Character : public Creature, public visitable'
- struct PlayerSessionState
source_queries: []
source_fingerprint: bc581a68ff5252071c5dc93e0fd0ddffbcad3150e682facf1409bd3f1a51b983
authority: source-and-tests
verified_commit: 3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
verified_at: '2026-12-07'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: a7253eaac2c3619a804cc89b62dc98a6a10023acae0171871c033f3f3a61e34e
prerequisites:
- architecture.overview
depends_on: []
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: CCB contributors; see source paths and Git history.
example_validation_ids:
- cpp-tests
api_version: null
deprecated: false
deprecation_replacement: null
risk_group: cpp-character
risk_level: normal
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/character/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/character/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/cpp/character/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/character/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
source_urls:
- path: src/domains/character/character.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/character/character.h
- path: src/domains/character/character.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/character/character.cpp
- path: src/domains/character/player_session_state.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/character/player_session_state.h
- path: src/domains/character/player_control.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/character/player_control.h
- path: src/domains/savegame/character_component_codec.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/savegame/character_component_codec.h
- path: tests/character_modifier_test.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tests/character_modifier_test.cpp
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28cpp.character%29%3A+&body=Document+ID%3A+cpp.character%0ALanguage%3A+zh_CN%0AVerified+commit%3A+3f9787e8f742d65abf6a85a51a6e99ac7bec5f31%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Character 子系统

## 职责

`Character`（`src/domains/character/character.h`）是重构后所有人形行动者（玩家与 NPC）共享的**同构原生模型**，在 `Creature` 之上组织属性、12 身体部位、特质、技能、需求、装备、物品访问、制作知识与活动状态。已退休的 `class avatar` 不再存在；玩家会话独有状态独立组合在 `PlayerSessionState`（`src/domains/character/player_session_state.h`）中，控制权与观察者相机归属 `player_control_registry` / `player_control_modes`。

## 入口点

- 核心声明：`src/domains/character/character.h`、`src/domains/character/character.cpp`
- 会话与控制权：`src/domains/character/player_session_state.h`、`src/domains/character/player_control.h`、`src/sim/control/player_control_modes.h`
- 领域分片实现：`src/domains/character/char_*.cpp`、`character_attire*.cpp`、`consumption*.cpp`（遵循 `<= 800` 行软上限）
- 持久化与组件编解码：`src/domains/savegame/character_component_codec.h`、`src/domains/savegame/savegame_json.cpp`

## 数据所有权

`Character` 实例拥有角色自身可变状态与持久 `character_id`，通过 `world()` 显式关联所属 `WorldRuntime`，而不持有全局 `map`、`vehicle` 或 `g->` 单例。玩家独有状态（`local_player_id`、`map_memory`、`points_of_interest`、`follower_ids`、`daily_calories`）由 `PlayerSessionState` 持有；不可变特质与职业定义由冻结后的 `ContentDatabase` 及静态注册表持有。

## 依赖

`Character` 依赖 `Creature`、item/pocket 遍历、effect、mutation、`player_activity`、recipe、`WorldRuntime&` 及 `ChoiceSession`；领域代码中严禁包含 `src/legacy_frontends/` 头文件或直接阻塞弹窗。

## 生命周期

构造角色后由 `initialize` 填充默认值，`player_control_registry` 将客户端控制权绑定到指定 `Character`；`TurnScheduler` 的 `actor_turns` 阶段推进角色回合，需要交互选择时通过 `ChoiceSpec` / `ChoiceSession::query_active` 非阻塞挂起并返回 `CommandResult::need_choice`。

## 不变量

- `character_id` 分配后保持稳定；同构角色接管或联机控制权切换不破坏身份与装备所有权。
- 物品或特质变更必须及时失效对应属性、负重与派生缓存。
- 严禁回流 `avatar` 分支、全局 `get_avatar()` 或阻塞式 `uilist`/`popup`。

## 扩展点

- 新行为优先通过 **Lua Platform v1**（`require("ccb")`、`ccb.content.*`、`ccb.services.characters`）实现；**EOC 已完全移除**。
- 原生 C++ 扩展须拆分到 `src/domains/character/` 对应窄职责模块，显式传入 `(WorldRuntime&, ...)`，不要把大段方法直接堆回 `character.h`。

## 序列化

组件标量字段通过 `src/domains/savegame/character_component_codec.h` 的版本化 `component_schema` 与 `savegame_json.cpp` 序列化；`PlayerSessionState` 随角色会话保存；临时缓存与指针不写入存档。

## 验证

运行独立层测试与聚焦角色/控制模式测试，确认派生失效与保存往返：

```sh
# validation: cpp-tests
ctest --test-dir out/standalone --output-on-failure -R "player_control_modes|world_runtime"
./out/build/linux-tiles-sounds-x64/RelWithDebInfo/cata_test-tiles "[character]" --rng-seed 20261207
```

## 性能

每回合更新属于热路径。避免在热路径全量扫描 `inventory` 或重复构造派生缓存；保持明确的缓存失效边界。

## CCB 差异

CCB 用同构 `Character` + `PlayerSessionState` + `player_control_registry` 替代了上游 `class avatar` 继承树，并移除了 EOC 状态钩子。移植上游角色变更时必须先对照 `check_arch_boundaries.py` 与 `check_ui_blocking.py` 拆分并剥离阻塞 UI。
