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
source_fingerprint: 3463a889d0b47a2990e519c34f511e70f458f4bf939f83d0187c71fc747ecc27
authority: source-and-tests
verified_commit: 3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
verified_at: '2026-12-07'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: c7f9195cad647cb4bfc40f93015921c7d56cea9bf3eb080d8447606b6fadeb5c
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
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
source_urls:
- path: src/domains/creatures/creature.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/creatures/creature.h
- path: src/domains/creatures/creature.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/creatures/creature.cpp
- path: src/domains/creatures/creature_tracker.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/creatures/creature_tracker.cpp
- path: tests/creature_test.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tests/creature_test.cpp
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28cpp.creatures%29%3A+&body=Document+ID%3A+cpp.creatures%0ALanguage%3A+zh_CN%0AVerified+commit%3A+3f9787e8f742d65abf6a85a51a6e99ac7bec5f31%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Creature 子系统

## 职责

`Creature`（`src/domains/creatures/creature.h`）是 `Character` 与 `monster` 的统一多态基类（`class Creature : public creature_hooks`），抽象所有活跃生物共享的三维位置、行动点数（`moves`）、速度、视野与光线判断、护甲/闪避接口、伤害承受、状态效果列表（`effects_map`）与派系态度钩子。重构后已剥离对渲染/视角基类 `viewer` 的强继承依赖。

## 入口点

- 基类与分片实现：`src/domains/creatures/creature.h`、`src/domains/creatures/creature.cpp`、`src/domains/creatures/creature_body_*.cpp`、`creature_combat_*.cpp`、`creature_effects.cpp`
- 空间索引：`src/domains/creatures/creature_tracker.h`、`src/domains/creatures/creature_tracker.cpp`
- AI 可达性与行为树原语：`src/domains/creatures/behavior*.{h,cpp}`、`ai_reachability*.{h,cpp}`

## 数据所有权

`Creature` 拥有基础状态字段与 `effects_map`，具体语义与专有状态归属子类 `Character` 与 `monster`。`WorldRuntime` 关联的 `creature_tracker` 仅负责按坐标索引活跃生物实例，不拥有它们的长期玩法生命周期。

## 依赖

依赖坐标、视野算法、`field`、`effect`、`damage_instance`、`faction`、`WorldRuntime&` 及子类重写的虚方法，严禁反向依赖 L3 UI。

## 生命周期

具体行动者被构造并登记至 `creature_tracker`；由 `TurnScheduler` 在 `actor_turns` 阶段推进移动、效果与战斗结算；跨位置移动时同步更新索引；死亡或卸载时由所有者安全注销并触发 Lua 身份句柄失效。

## 不变量

- `creature_tracker` 中的坐标索引必须与 `Creature::pos_bub` / 绝对坐标一致，不得存在重复注册或已销毁悬挂指针。
- `effects_map` 遍历过程中安全处理中途移除（不使迭代器失效）。
- 类型判定（`is_avatar()` / `is_npc()` / `is_monster()` 等兼容判断）与真实控制权状态严格一致。

## 扩展点

仅将真正跨 `Character` 与 `monster` 共享的纯模拟契约放入 `Creature`；跨生物协作或脚本拦截优先通过 `IScriptHookRegistry` / Lua Platform v1 事件广播，而非新增虚类型分支链。

## 序列化

基类提供共享序列化 helper，权威存档记录分别由 `Character` 与 `monster` 路径在 `src/domains/savegame/` 保存；`creature_tracker` 空间索引与视线缓存读取后重建。

## 验证

```sh
# validation: cpp-tests
ctest --test-dir out/standalone --output-on-failure -R "sim_creatures|periodic_effect_engine|behavior_primitives"
./out/build/linux-tiles-sounds-x64/RelWithDebInfo/cata_test-tiles "[creature]" --rng-seed 20261207
```

## 性能

视野判定、效果步进与 `creature_tracker` 邻近检索均为每回合热点。避免在嵌套循环中反复查询地图或对全部实体广播高开销虚调用。

## CCB 差异

CCB 将 `Creature` 迁入 `src/domains/creatures/` 并解除 `viewer` 耦合，使纯粹的生物模拟与 `ccb_sim`、`tests/standalone/` 可以零 UI 独立编译运行。
