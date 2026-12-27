---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: cpp.creatures
title: Creature 子系统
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
- src/domains/creatures/creature.h
- src/domains/creatures/creature.cpp
- src/domains/creatures/creature_tracker.cpp
- tests/creature_test.cpp
source_symbols:
- 'class Creature : public creature_hooks'
source_queries: []
source_fingerprint: 3ec11406eeed16ae01e334a9288552fe618fbf135075094aec7442f449209bc1
authority: source-and-tests
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: ac220e29a1b2df02410ed3956a08aa4a19b72dc965a4e5948757c924405e489f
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
risk_group: cpp-creatures
risk_level: normal
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/creatures/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/creatures/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/cpp/creatures/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/creatures/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: src/domains/creatures/creature.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/creatures/creature.h
- path: src/domains/creatures/creature.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/creatures/creature.cpp
- path: src/domains/creatures/creature_tracker.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/creatures/creature_tracker.cpp
- path: tests/creature_test.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tests/creature_test.cpp
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28cpp.creatures%29%3A+&body=Document+ID%3A+cpp.creatures%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Creature 子系统

## 它负责什么（3 句话看懂）

`Creature`（生物）是角色（`Character`）和怪物（`monster`）共同的父类：只要是站在地图上、能挨打、能移动、会挂状态效果的活物，共用的三维坐标、行动点数（`moves`）、速度、视野光线、护甲闪避接口、状态效果表（`effects_map`）和派系态度都写在这里。CCB 已经把渲染和视角依赖从它身上拆掉，让模拟核心和独立测试不用开图形界面也能编译运行。

```text
Creature（共享：坐标 / 行动点 / 速度 / 视野 / 状态效果）
├── Character（人形：12 部位 / 属性 / 装备 / 技能）
└── monster  （怪物：mtype 原型 / 仇恨士气 / 特殊攻击）
```

## 最常用的场景与源码入口

| 你想改什么 | 先看哪个文件 |
| --- | --- |
| 基类声明与分片实现（身体、战斗、状态效果） | `src/domains/creatures/creature.{h,cpp}`、`creature_body_*.cpp`、`creature_combat_*.cpp`、`creature_effects.cpp` |
| 按坐标快速查生物的空间索引 | `src/domains/creatures/creature_tracker.{h,cpp}` |
| 行为树原语与可达性评估 | `src/domains/creatures/behavior*.{h,cpp}`、`ai_reachability*.{h,cpp}` |
| 回归测试 | `tests/creature_test.cpp` |

## 核心规则与避坑点

- **位置变化必须同步索引**：`creature_tracker` 按坐标登记活跃生物，但它**不拥有**生物的生命周期；移动、死亡或卸载时必须同步更新或注销，避免坐标不一致或悬空指针。
- **遍历状态效果时允许中途移除**：在 `effects_map` 上迭代结算效果时，必须用安全的方式处理当场消失的效果，不能让迭代器失效。
- **别把专属逻辑塞进基类**：只有真正跨 `Character` 和 `monster` 共用的模拟逻辑才放进 `Creature`；脚本拦截或跨生物联动请走 `IScriptHookRegistry` / Lua 事件，不要继续堆类型判断分支。
- **类型判断要和真实控制权一致**：`is_avatar()`、`is_npc()`、`is_monster()` 等兼容接口必须如实反映当前控制状态。

## 完整工程细节（持久化 / 性能 / 验证）

- **数据所有权**：`Creature` 拥有基础状态和 `effects_map`；专有数据分别属于子类 `Character` 与 `monster`；`WorldRuntime` 关联的 `creature_tracker` 仅作空间索引。
- **持久化**：基类提供共享读写辅助函数，真正写入存档由 `Character` 与 `monster` 各自负责（`src/domains/savegame/`）；空间索引和视线缓存都在读档后重建。
- **性能**：视野判断、状态效果步进和邻近生物检索都发生在每回合高频路径上，避免在嵌套循环里反复查地图或广播昂贵虚调用。
- **验证命令**：

```sh
# validation: cpp-tests
ctest --test-dir out/standalone --output-on-failure -R "sim_creatures|periodic_effect_engine|behavior_primitives"
./out/build/linux-tiles-sounds-x64/RelWithDebInfo/cata_test-tiles "[creature]" --rng-seed 20261207
```
