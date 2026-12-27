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
source_fingerprint: c7f05d0bb304870aa4b663aec57fb145f0185d4ebab06c586b1e77c43ca289b1
authority: source-and-tests
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: a5145c0de9186a2087ac571cc487fefe07b35c3fe1d4033d27483bd9101af637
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
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: src/domains/character/character.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/character/character.h
- path: src/domains/character/character.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/character/character.cpp
- path: src/domains/character/player_session_state.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/character/player_session_state.h
- path: src/domains/character/player_control.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/character/player_control.h
- path: src/domains/savegame/character_component_codec.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/savegame/character_component_codec.h
- path: tests/character_modifier_test.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tests/character_modifier_test.cpp
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28cpp.character%29%3A+&body=Document+ID%3A+cpp.character%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Character 子系统

## 它负责什么（3 句话看懂）

`Character`（角色）是玩家和 NPC 共用的统一身体与行为模型：属性、12 个身体部位、特质、技能、饥渴疲劳、装备、制作知识和当前活动都挂在它身上。旧版专门给玩家用的 `class avatar` 已经删掉，只属于“玩家当前操作会话”的数据（如地图记忆、兴趣点、随从 ID 列表和每日热量记录）单独放进 `PlayerSessionState`。这样一来，联机时切换操控角色或让 NPC 接管控制权，都不会破坏角色本身的身份和装备。

## 最常用的场景与源码入口

| 你想改什么 | 先看哪两个文件 |
| --- | --- |
| 角色本体字段与常用方法 | `src/domains/character/character.h`、`src/domains/character/character.cpp` |
| 玩家会话独有数据（地图记忆、随从、本地玩家 ID） | `src/domains/character/player_session_state.h`、`src/domains/character/player_control.h` |
| 穿戴、消耗、角色分片逻辑 | `src/domains/character/char_*.cpp`、`character_attire*.cpp`、`consumption*.cpp` |
| 存档字段增删与旧档兼容 | `src/domains/savegame/character_component_codec.h`、`src/domains/savegame/savegame_json.cpp` |

- 玩法规则或事件拓展优先使用 Lua 接口（`ccb.content.*`、`ccb.services.characters`）；如果你只想先看玩家/Mod 视角的角色机制，可跳转 [Character 子系统导读](../subsystems/character.md)。

## 核心规则与避坑点

- **不要再写玩家专属单例**：模拟层里禁止调用 `get_avatar()` 或全局 `g->`，需要哪个世界上下文就显式传入 `WorldRuntime&`（通过 `world()` 获取）。
- **交互弹窗要走非阻塞协议**：角色回合在 `TurnScheduler` 的 `actor_turns` 阶段推进；遇到需要玩家做选择的步骤，必须通过 `ChoiceSpec` / `ChoiceSession` 挂起并返回 `CommandResult::need_choice`，不要直接调用阻塞弹窗。
- **`character_id` 保持稳定**：接管控制权或联机切换玩家时，不要重新分配角色 ID；修改物品或特质后务必让属性、负重与派生缓存失效。
- **别把新代码堆回 `character.h`**：按主题拆到 `src/domains/character/` 下的聚焦 `.cpp` 文件（保持 800 行以内的易读规模）。

## 完整工程细节（持久化 / 性能 / 验证）

- **数据所有权**：`Character` 拥有自身可变状态与持久 `character_id`；`PlayerSessionState` 持有 `local_player_id`、`player_map_memory`、`points_of_interest`、`follower_ids` 与 `calorie_diary`；控制权归属 `player_control_registry` / `player_control_modes`；不可变特质与职业原型由 `ContentDatabase` 持有。
- **持久化与版本号**：组件标量字段通过 `src/domains/savegame/character_component_codec.h`（当前 `CHARACTER_COMPONENT_SCHEMA_VERSION = 32U`）与 `savegame_json.cpp` 写入；临时缓存和裸指针不存档。
- **性能**：角色更新处于每回合高频路径上，不要在其中全量遍历整个背包或反复重算未变动的派生值。
- **验证命令**：

```sh
# validation: cpp-tests
ctest --test-dir out/standalone --output-on-failure -R "player_control_modes|world_runtime"
./out/build/linux-tiles-sounds-x64/RelWithDebInfo/cata_test-tiles "[character]" --rng-seed 20261207
```
