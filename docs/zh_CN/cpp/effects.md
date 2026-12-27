---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: cpp.effects
title: Effect 子系统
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
- src/domains/character/effect.h
- src/domains/character/effect.cpp
- src/domains/character/effect_source.cpp
- tests/effect_test.cpp
source_symbols:
- class effect_type
source_queries: []
source_fingerprint: d28c75aa510b963ca041583bd2d8939d424592aaf6e75cec7d9c87fb5765f84d
authority: source-and-tests
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: e1bf8e02e93d641c6946706971e6710c80159cdb917b780bbb4aad9560e8b2c3
prerequisites:
- cpp.creatures
depends_on: []
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: CCB contributors; see source paths and Git history.
example_validation_ids:
- cpp-tests
- json-load
api_version: null
deprecated: false
deprecation_replacement: null
risk_group: cpp-effects
risk_level: normal
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/effects/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/effects/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/cpp/effects/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/effects/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: src/domains/character/effect.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/character/effect.h
- path: src/domains/character/effect.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/character/effect.cpp
- path: src/domains/character/effect_source.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/character/effect_source.cpp
- path: tests/effect_test.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tests/effect_test.cpp
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28cpp.effects%29%3A+&body=Document+ID%3A+cpp.effects%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Effect 子系统

## 它负责什么（3 句话看懂）

Effect（状态效果）子系统就像贴在生物身上的“定时状态卡片”：不管是流血、中毒、止痛还是自定义增益，都会写清它贴在哪个身体部位、强度几层、还能持续多久、以及是谁贴上的（`effect_source`）。
每一回合游戏都会把这些卡片过一遍：该衰减的衰减、该触发效果的触发、该免疫或到期的撕掉。
如果你只想用 Lua 加一个增益或定时触发效果，先看 [主动道具、增益与任务实战](../api/lua/v1/cookbook/active-items-buffs-and-tasks.md)；需要改强度叠加、免疫判定或来源追溯再看本页。

## 最常用的场景与源码入口

- **我想查状态定义和属性修正**：核心在 `src/domains/character/effect.h`、`effect.cpp`、`effect_modifiers.cpp` 和 `effect_query.cpp`（类型原型为 `effect_type`，实例为 `effect`）。
- **我想查“是谁造成这个效果的”或每回合推进逻辑**：来源追踪在 `src/domains/character/effect_source.{h,cpp}`；角色和生物的每回合处理在 `src/domains/character/char_effects.cpp` 与 `src/domains/creatures/creature_effects.cpp`；内置硬编码效果拆在 `src/domains/systems/player_hardcoded_effects.cpp`、`player_hardcoded_effects_environmental.cpp` 与 `player_hardcoded_effects_systemic.cpp`。
- **我想通过 Lua 操作状态**：定义类型用 `ccb.content.EffectType`，运行期读写用 `ccb.services.effects`（`add`、`get`、`has`、`update`、`adjust_intensity`、`remove`），定时脉冲配合 `ccb.tasks` 和 `ccb.runtime.on` 监听 `"game:character_gains_effect"`。

## 核心规则与避坑点

- **保留零时长和有符号强度语义**：原生逻辑允许零时长或带正负号的强度值，别随意在中间层把强度截断成“最小为 1”，否则部分边界效果与 Lua 快照会和原版不一致。
- **强度和时长不能越界**：叠层和续时长必须遵守 `effect_type` 的 `maximum_intensity` 与 `maximum_duration` 上限。
- **遍历期间删除不能让迭代器失效**：在 `effects_map` 上边走边清理到期或免疫效果时，务必按安全删除方式更新迭代位置。
- **改名要登记 `effect_migration`**：重命名状态 ID 时在 `effect_migration`（`src/domains/character/effect.h`）添加无环迁移条目，老存档读入时才会自动切换（`find_migration`）。
- **不再使用旧式 EOC**：脚本化响应已全部改走 `"game:character_gains_effect"` 事件与 `ccb.tasks`。

## 完整工程细节（持久化 / 性能 / 验证）

### 所有权、依赖与生命周期

- **所有权**：只读注册表拥有 `effect_type` 原型；每个 `Creature`（`Character` 或 `monster`）拥有自己的 `effects_map`，其中每条 `effect` 实例引用原型并持有自身的时长、强度、部位键和 `effect_source`。
- **依赖边界**：依赖静态 ID、身体部位、伤害与属性修正器、事件总线、`WorldMutationLog`、免疫规则与每回合步进。
- **生命周期**：启动加载并定稿原型 → 运行期由原生逻辑或 `ccb.services.effects.add` 添加/刷新（并发送 `character_gains_effect` 事件） → `Creature::process_effects` 每回合递减与触发 → 到期、免疫或显式移除时清理。

### 持久化与性能

- **持久化**：`effect` 实例和 `effect_source` 随所属生物在 `src/domains/savegame/` 序列化；新字段须提供旧存档默认值，重命名 ID 必配 `effect_migration`。
- **性能**：每个活跃生物每回合都会处理状态效果，开销应只和当前生效的状态数量成正比，避免在每次查询里重复查注册表或引发整张地图刷新。

### 验证命令

```sh
# validation: cpp-tests
ctest --test-dir out/standalone --output-on-failure -R "periodic_effect_engine"
./out/build/linux-tiles-sounds-x64/RelWithDebInfo/cata_test-tiles "[effect]" --rng-seed 20261207

# validation: json-load
python3 tools/json_api/generate_contracts.py --check
```

<details>
<summary>CCB 相对上游的架构变化</summary>

CCB 移除了旧式 EOC 效果耦合，将状态效果拆入 `src/domains/character/`、`src/domains/creatures/` 与 `src/domains/systems/` 的短文件，并在 Lua Platform v1 中完整保留了零时长、有符号强度与分部位快照语义。

</details>
