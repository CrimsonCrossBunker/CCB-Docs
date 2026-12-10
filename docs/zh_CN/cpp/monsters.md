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
source_symbols:
- 'class monster : public Creature'
source_queries: []
source_fingerprint: b0ac0947c851f8f1d2216609ab6ea5c8b7e1450f66c780781bd0ba9cd0f3d644
authority: source-and-tests
verified_commit: 3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
verified_at: '2026-12-07'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: da19608dde6030d59414527bfb0ca633f569629fc74394e6a6f0402ea7d34552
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
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
source_urls:
- path: src/domains/creatures/monster.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/creatures/monster.h
- path: src/domains/creatures/monster.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/creatures/monster.cpp
- path: src/domains/creatures/monstergenerator.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/creatures/monstergenerator.cpp
- path: tests/monster_test.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tests/monster_test.cpp
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28cpp.monsters%29%3A+&body=Document+ID%3A+cpp.monsters%0ALanguage%3A+zh_CN%0AVerified+commit%3A+3f9787e8f742d65abf6a85a51a6e99ac7bec5f31%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Monster 子系统

## 职责

`monster`（`src/domains/creatures/monster.h`）继承自 `Creature`，将只读 `mtype` 原型与运行时生命值、移动规划、仇恨/士气、特殊攻击、携带物、目的地与死亡掉落组合为一个完整行动者实体。

## 入口点

- 核心声明与实现：`src/domains/creatures/monster.h`、`src/domains/creatures/monster.cpp`、`src/domains/creatures/mon_combat.cpp`、`mon_effects.cpp`、`mon_turns_death.cpp`、`monmove.cpp`、`mondeath.cpp`、`mondefense.cpp`
- 生成器与群落：`src/domains/creatures/monstergenerator.h`、`src/domains/creatures/monstergenerator.cpp`、`src/domains/creatures/mongroup.h`、`src/domains/creatures/mongroup.cpp`
- 索引与持久化：`src/domains/creatures/creature_tracker.cpp`、`src/domains/savegame/savegame_creature_monster.cpp`

## 数据所有权

实例拥有可变怪物状态并引用不可变 `mtype`（由 `MonsterGenerator` / `ContentDatabase::monsters` 持有）。`creature_tracker` 仅索引活跃实例；`overmap` / `overmapbuffer` 持有未加载延迟种群（`mongroup`）而非活跃对象。

## 依赖

依赖 `Creature`、`MonsterGenerator`、派系、寻路、`map` / `field`、特殊攻击、`item`、`overmap` 种群、`WorldRuntime&` 与存档编解码，不含 L3 前端 UI。

## 生命周期

由 `WorldRuntime` 从原型或延迟群落生成，登记至 `creature_tracker`；每回合在 `actor_turns` 阶段规划路径与特殊攻击；跨区卸载回存 `overmap` 或死亡触发 `mondeath`（同时使相关 Lua `game_handle` 失效）。

## 不变量

- `mtype_id` 必须有效；移动与寻路使用显式坐标系（禁止隐式 `get_map()`）。
- `creature_tracker` 索引与真实坐标同步；加载/卸载不得复制怪物或其携带物。
- Lua 特殊攻击或 AI 策略回调通过 `IScriptHookRegistry` / `IDomainScriptPort` 反转进入，不阻塞模拟线程。

## 扩展点

优先通过 **Lua Platform v1**（`ccb.content.Monster`、特殊攻击回调、AI 策略钩子）或静态原型定义新怪物；原生特殊攻击放在 `src/domains/creatures/` 聚焦实现并附带确定性测试。

## 序列化

`monster::serialize` / `deserialize` 与 `overmap` 延迟群落持久化位于 `src/domains/savegame/` 与 `src/domains/worldgen/`；新增持久字段必须为卸载态与加载态同时提供安全默认值。

## 验证

```sh
# validation: cpp-tests
ctest --test-dir out/standalone --output-on-failure -R "sim_creatures|ai_planner|ai_reachability_fault"
./out/build/linux-tiles-sounds-x64/RelWithDebInfo/cata_test-tiles "[monster]" --rng-seed 20261207
```

## 性能

寻路与视线是怪物回合最大热点。避免重复寻路或对远距无威胁怪物全扫描地图；使用 `ai_reachability` 与 `compute_budget` 限制预算。

## CCB 差异

CCB 将怪物实现全部迁入 `src/domains/creatures/`，支持 Lua Platform v1 行为回调反转与确定性无头调度，并修复了若干特殊攻击与联机同步不变量。

## 天气暴露、冬季休眠、骑乘负重与连续抓取机制

- **体温与天气暴露规则**：`WARM` 恒温动物不会进入僵尸冻僵；`COLDPROOF` 免疫天气冻结与冷休克。肉体僵尸按约 2 小时基础热时间常数降温（遮蔽下放慢 4 倍）：`< 0°C` 降速与降视距 25%，`<= -8°C` 无法移动/攻击/闪避/追声，`<= -15°C` 肉体变脆（钝击 `1.20x`/`1.50x`、斩击 `0.65x`/`0.50x`、其它利器 `0.80x`/`0.65x`；可用重钝器或冰镐通过 **B** 菜单直接碎尸）。`COLD_BLOODED` 变温生物按 30 分钟常数降温（`< 15°C` 移速减半、视距降 25%，`< 2°C` 进入可逆冷僵直至回暖至 `> 8°C`）。`HIBERNATES` 哺乳动物（黑熊、蝙蝠、花栗鼠、土拨鼠）在秋冬 `< 5°C` 时于 12 格已加载地图内寻巢冬眠，遇 `>= 10°C`、受伤或巨响苏醒。户外降雨和强风还会削弱怪物听力与嗅觉追踪。
- **骑乘负重与野性冲锋（Wild Charge）**：`mountable_weight_ratio`（默认 `0.2`）校验兽具、容器货物与骑手体态总负荷；超重坐骑移速降低且无法冲锋。动物坐骑小跑状态下满足两格净空助跑即可发动 Wild Charge。
- **连续抓取攻击（`grab_sequence`）**：特殊攻击支持成对设置 `grab_sequence: true`，抓持成功后下一回合可自动衔接非抓取后续招式。
