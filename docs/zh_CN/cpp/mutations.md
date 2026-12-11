---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: cpp.mutations
title: Mutation 子系统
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
- src/domains/character/mutation.h
- src/domains/character/mutation.cpp
- src/domains/character/mutation_data.cpp
- tests/mutation_test.cpp
source_symbols:
- struct mutation_branch
source_queries: []
source_fingerprint: 0a8f1a89ee8cc79137eeb17c8f5c875afdae3eba7cfe63c4f26314bfaed08316
authority: source-and-tests
verified_commit: 3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
verified_at: '2026-12-07'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 969f6519745287053ff5f0060366f708c24fc585aa6265d4cf4ae33bc285c360
prerequisites:
- cpp.character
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
risk_group: cpp-mutations
risk_level: normal
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/mutations/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/mutations/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/cpp/mutations/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/mutations/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
source_urls:
- path: src/domains/character/mutation.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/character/mutation.h
- path: src/domains/character/mutation.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/character/mutation.cpp
- path: src/domains/character/mutation_data.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/character/mutation_data.cpp
- path: tests/mutation_test.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tests/mutation_test.cpp
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28cpp.mutations%29%3A+&body=Document+ID%3A+cpp.mutations%0ALanguage%3A+zh_CN%0AVerified+commit%3A+3f9787e8f742d65abf6a85a51a6e99ac7bec5f31%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Mutation 子系统

## 职责

mutation 子系统（`src/domains/character/mutation*`）定义变异类型与分支（`mutation_branch`）、前置/取消/冲突关系图、类别（category）、变体（variant）、附魔（enchantment）、特殊攻击、身体改造、主动激活以及特质对同构 `Character` 的状态影响。

## 入口点

- 核心声明与数据加载：`src/domains/character/mutation.h`、`src/domains/character/mutation.cpp`、`src/domains/character/mutation_data.cpp`、`src/domains/character/mutation_type.cpp`
- 拆分操作模块：`src/domains/character/mutation_split_activation.cpp`、`mutation_split_mutate.cpp`、`mutation_split_removal.cpp`、`mutation_split_towards.cpp`、`src/domains/character/char_mutations_limbs.cpp`、`char_mutations_ops.h`

## 数据所有权

静态注册表拥有不可变的 `mutation_branch` 与类别定义。`Character` 实例拥有已获得特质、变体、激活状态与充能消耗；由特质引起的身体或属性派生缓存归 `Character` 持有，变更时必须通过标准 mutation API 失效。

## 依赖

依赖静态 ID、身体部位、附魔、`effect`、维生素、物品、武术、法术、`WorldRuntime&`、`ChoiceSession` 与存档迁移逻辑。**EOC（`effect_on_condition`）已移除**，变异关联逻辑不再依赖 EOC。

## 生命周期

定义加载并校验前置/冲突图；角色通过 `mutate()` / `mutate_towards()` 或 `ccb.services.mutations` 获得、进化、激活或移除变异；结果随 `Character` 持久化。

## 不变量

- 全部前置、冲突与取消边可解析且图结构一致。
- 特质增删与停用必须同步失效身体部位、负重、护甲及附魔派生缓存，激活消耗不得下溢。
- 变体身份在存档往返与 Lua Platform v1 状态切换中保持一致；变异过程涉及的交互选择（如目标选择）通过 `ChoiceSpec` 路由。

## 扩展点

新变异与主动变异效果优先使用 **Lua Platform v1**（`ccb.content.Mutation` 与 `ccb.services.mutations`）；只有可复用的通用引擎规则才添加到 `src/domains/character/mutation_split_*.cpp`。

## 序列化

静态定义在启动期读取；角色已获得特质、变体与激活状态随 `Character` 在 `src/domains/savegame/` 序列化，新增字段须提供旧存档默认值与 `trait_migration`。

## 验证

```sh
# validation: cpp-tests
./out/build/linux-tiles-sounds-x64/RelWithDebInfo/cata_test-tiles "[mutation],[lua][platform]" --rng-seed 20261207

# validation: json-load
python3 tools/json_api/generate_contracts.py --check
```

## 性能

特质与附魔重算出现在属性刷新热路径。仅在特质集合实际变化时失效窄缓存，避免每回合全量重扫定义表。

## CCB 差异

CCB 将变异拆入 `src/domains/character/mutation*.cpp` 窄职责模块，移除了 EOC 条件钩子并由 `Lua Platform v1`（`ccb.content.Mutation`、`ccb.services.mutations`）接管全部脚本化变异行为。
