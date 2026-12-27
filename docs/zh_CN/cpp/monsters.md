---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: cpp.monsters
title: Monster 子系统
language: zh_CN
status: active
doc_type: reference
audiences:
- experienced-contributor
- maintainer
- mod-author
- api-user
owners:
- CCB maintainers
reviewers:
- Documentation reviewers
review_interval_days: 120
last_human_reviewer: LYHGLYTX
source_paths:
- src/domains/creatures/monster.h
- src/domains/creatures/monster.cpp
- src/domains/creatures/monstergenerator.cpp
- tests/monster_test.cpp
- src/domains/creatures/monster_weather_dormancy.h
- src/domains/creatures/monster_weather_dormancy.cpp
- src/domains/creatures/mtype.h
- src/domains/savegame/savegame_creature_monster.cpp
source_symbols:
- 'class monster : public Creature'
source_queries: []
source_fingerprint: 5f4a38fb53fae743c31343370cf781e0674de9413ed166209c7ea37fa8d65440
authority: source-and-tests
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 640ff710e2853344b29581e6eaf423cd8d7798c4aea849c617fae9cc9155ddc6
prerequisites:
- cpp.creatures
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
risk_group: cpp-monsters
risk_level: normal
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/monsters/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/monsters/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/cpp/monsters/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/monsters/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: src/domains/creatures/monster.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/creatures/monster.h
- path: src/domains/creatures/monster.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/creatures/monster.cpp
- path: src/domains/creatures/monstergenerator.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/creatures/monstergenerator.cpp
- path: tests/monster_test.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tests/monster_test.cpp
- path: src/domains/creatures/monster_weather_dormancy.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/creatures/monster_weather_dormancy.h
- path: src/domains/creatures/monster_weather_dormancy.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/creatures/monster_weather_dormancy.cpp
- path: src/domains/creatures/mtype.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/creatures/mtype.h
- path: src/domains/savegame/savegame_creature_monster.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/savegame/savegame_creature_monster.cpp
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28cpp.monsters%29%3A+&body=Document+ID%3A+cpp.monsters%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Monster 子系统

## 它负责什么（3 句话看懂）

`monster` 继承自 `Creature`，代表地图上实际走动的一只怪物；它把只读的 **`mtype`（怪物原型图纸，由 `MonsterGenerator` / `ContentDatabase::monsters` 持有）**和运行期的血量、仇恨、士气、寻路目标、携带物品以及特殊攻击组装在一起。没加载到当前地图窗口里的怪物会以“延迟种群（`mongroup`）”形式存放在大地图（`overmap`）里，省内存又不会丢怪。做新怪物优先用 Lua 的 `ccb.content.Monster` 和钩子，不用改 C++。

## 最常用的场景与源码入口

| 你想改什么 | 先看哪个文件 |
| --- | --- |
| 怪物实体、战斗、移动、死亡与防御分片 | `src/domains/creatures/monster.{h,cpp}`、`mon_combat.cpp`、`mon_effects.cpp`、`mon_turns_death.cpp`、`monmove.cpp`、`mondeath.cpp`、`mondefense.cpp` |
| 怪物原型（`mtype`）与刷怪群落 | `src/domains/creatures/mtype.h`、`monstergenerator.{h,cpp}`、`mongroup.{h,cpp}` |
| 天气冻结、冬眠与坐骑/抓取特殊攻击 | `src/domains/creatures/monster_weather_dormancy.{h,cpp}`、`mattack_actors_grab.cpp`、`mon_capabilities.cpp` |
| 空间索引与怪物存档 | `src/domains/creatures/creature_tracker.cpp`、`src/domains/savegame/savegame_creature_monster.cpp` |

## 核心规则与避坑点

- **区分“原型”与“实例”**：`mtype` 只存共享数值（如 `mountable_weight_ratio` 默认 `0.2f`）；每只怪物自己的体温、伤势和目标写在 `monster` 里。
- **使用显式地图坐标**：寻路与移动时显式传入 `map` 与坐标，禁止在模拟层隐式调用全局 `get_map()`。
- **加载/卸载不能复制或丢怪**：活跃怪物由 `creature_tracker` 索引，未加载群落由 `overmapbuffer` 持有；跨区卸载和死亡（触发 `mondeath`）必须及时让对应的 Lua `game_handle` 失效。
- **脚本回调不阻塞模拟**：特殊攻击或 AI 策略的 Lua 回调统一经由 `IScriptHookRegistry` / `IDomainScriptPort` 转接。
- **天气冻结与冬眠关键阈值（核自 `monster_weather_dormancy.cpp` 与 `savegame_creature_monster.cpp`）**：
  - 僵尸受降温影响：`< 0°C` 开始减速/降视距，`<= -8°C` 冻结行动，`<= -15°C` 深度冻脆；刷怪时会回溯最多 **48 小时**历史天气初始化体温。
  - 存档字段 `weather_exposure_version`（当前写入 `2`）用于给旧存档补算体温；进化或分裂升级（`try_upgrade`）时会继承体温状态并触发只读观察钩子 `on_monster_upgraded`。
  - 变温生物（`COLD_BLOODED`）在 `< 15°C` 时进入轻度迟缓，`< 2°C` 进入冷僵，需回暖至 `> 8°C` 恢复；冬眠生物（`HIBERNATES`）会在半径 **12 格**已加载地图内寻找庇护点。
- **坐骑负重与连续抓取**：
  - `mountable_weight_ratio`（默认 `0.2`）限制坐骑可承受的总负荷比例；超重后会减速且无法发动野性冲锋。
  - 特殊攻击设置 `grab_sequence: true` 时（校验要求以 `grabbed` 效果开头），抓持成功后下一回合可衔接非抓取的后续招式。

## 完整工程细节（持久化 / 性能 / 验证）

- **持久化**：`monster::serialize` / `deserialize` 位于 `src/domains/savegame/savegame_creature_monster.cpp`；延迟种群由 `overmap` 保存。新增持久字段时要同时考虑加载态和未加载态的默认值。
- **性能**：寻路和视线计算是怪物回合的最大开销；借助 `ai_reachability` 和 `compute_budget` 控制每回合预算，避免给远处无威胁的怪物全图寻路。
- **验证命令**：

```sh
# validation: cpp-tests
ctest --test-dir out/standalone --output-on-failure -R "sim_creatures|ai_planner|ai_reachability_fault"
./out/build/linux-tiles-sounds-x64/RelWithDebInfo/cata_test-tiles "[monster]" --rng-seed 20261207
```
