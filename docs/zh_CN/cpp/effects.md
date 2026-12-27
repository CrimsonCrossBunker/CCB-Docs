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
source_fingerprint: 8b7f5a62ec7fd51e2771e017bd164975e1de97f74dd39b7a883b10d00289e71a
authority: source-and-tests
verified_commit: 3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
verified_at: '2026-12-07'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 068c50a2c8ecd72c1fa95e0cb7a2f0be5d5cac2483899d1c2f01b46b309c35df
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
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
source_urls:
- path: src/domains/character/effect.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/character/effect.h
- path: src/domains/character/effect.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/character/effect.cpp
- path: src/domains/character/effect_source.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/character/effect_source.cpp
- path: tests/effect_test.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tests/effect_test.cpp
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28cpp.effects%29%3A+&body=Document+ID%3A+cpp.effects%0ALanguage%3A+zh_CN%0AVerified+commit%3A+3f9787e8f742d65abf6a85a51a6e99ac7bec5f31%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Effect 子系统

## 职责

effect 子系统（`src/domains/character/effect*`）定义定时状态类型（`effect_type`）及每个 `Creature` 持有的状态实例：持续时间、有符号强度、身体部位作用域、来源追踪（`effect_source`）、属性修饰符、免疫判定、周期触发、消息输出与 `effect_migration`。

## 入口点

- 核心与分片实现：`src/domains/character/effect.h`、`src/domains/character/effect.cpp`、`src/domains/character/effect_split_modifiers.cpp`、`effect_split_query.cpp`
- 来源与周期引擎：`src/domains/character/effect_source.{h,cpp}`、`src/domains/character/char_effects.cpp`、`src/domains/creatures/creature_effects.cpp`、`src/domains/systems/player_hardcoded_effects*.cpp`

## 数据所有权

只读注册表拥有 `effect_type` 定义。每个 `Creature`（`Character` 或 `monster`）拥有自身的 `effects_map`；单个 `effect` 实例引用 `effect_type`，并拥有各自持续时间、强度、部位 key 与 `effect_source`。

## 依赖

依赖静态 ID、身体部位、`damage`/属性修饰器、事件总线（`event_bus`）、`WorldMutationLog`、免疫规则与每回合步进；**EOC 已完全删除**，周期性脚本响应通过 Lua Platform v1 的 `game:character_gains_effect` 事件与 `ccb.tasks` 实现。

## 生命周期

类型在数据阶段加载并 `finalize`；运行期通过原生逻辑或 `ccb.services.effects.add` 添加/刷新实例，每回合在 `Creature::process_effects` 中递减/触发，并在到期、免疫或显式移除时安全清理（支持零时长与有符号强度的原生语义）。

## 不变量

- 类型 ID 与部位 ID 可解析；强度与持续时间遵守类型上限（如 `maximum_intensity`、`maximum_duration`）。
- 遍历 `effects_map` 期间移除元素不得使迭代器失效。
- `effect_migration` 保持无环并正确升级旧存档 ID。

## 扩展点

新效果类型与周期脉冲优先通过 **Lua Platform v1**（`ccb.content.EffectType`、`ccb.services.effects`、`ccb.tasks` 与 `ccb.runtime.on`）实现；原生效果逻辑应按领域拆入 `src/domains/character/` 或 `src/domains/systems/` 聚焦文件。

## 序列化

`effect` 实例与 `effect_source` 在存档层随 `Creature` / `Character` 序列化；新字段须提供默认值，重命名 ID 必须配置 `effect_migration`。

## 验证

```sh
# validation: cpp-tests
ctest --test-dir out/standalone --output-on-failure -R "periodic_effect_engine"
./out/build/linux-tiles-sounds-x64/RelWithDebInfo/cata_test-tiles "[effect]" --rng-seed 20261207

# validation: json-load
python3 tools/json_api/generate_contracts.py --check
```

## 性能

每个活跃 `Creature` 每回合都会步进效果。保持开销与活跃实例数成正比，避免每次查询重复查找注册表或触发整图更新。

## CCB 差异

CCB 移除了 EOC 效果耦合，将效果引擎迁入 `src/domains/character/` 与 `src/domains/creatures/`，并在 Lua Platform v1 中完整保留零时长、有符号强度与独立部位快照语义。
