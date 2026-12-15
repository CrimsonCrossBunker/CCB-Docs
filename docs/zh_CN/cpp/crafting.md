---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: cpp.crafting
title: Crafting 子系统
language: zh_CN
status: active
doc_type: reference
audiences:
- experienced-contributor
- maintainer
- mod-author
owners:
- CCB maintainers
reviewers:
- Documentation reviewers
review_interval_days: 120
last_human_reviewer: LYHGLYTX
source_paths:
- src/domains/crafting/crafting.h
- src/domains/crafting/crafting.cpp
- src/domains/crafting/craft_command.h
- src/domains/crafting/craft_reservation.h
- src/activities/p1_craft.cpp
- tests/crafting_test.cpp
source_symbols:
- class craft_command
source_queries: []
source_fingerprint: 5426d49e76ae61a66d4fe358e6fd3b7a162f30d0944ed3799743bf352a75a3cd
authority: source-and-tests
verified_commit: 3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
verified_at: '2026-12-07'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: ed2eeb5ef232810914546ef28b0d857eea4fc00c913eec21c96e2947f378c96d
prerequisites:
- cpp.character
- cpp.inventory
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
risk_group: cpp-crafting
risk_level: normal
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/crafting/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/crafting/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/cpp/crafting/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/crafting/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
source_urls:
- path: src/domains/crafting/crafting.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/crafting/crafting.h
- path: src/domains/crafting/crafting.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/crafting/crafting.cpp
- path: src/domains/crafting/craft_command.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/crafting/craft_command.h
- path: src/domains/crafting/craft_reservation.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/crafting/craft_reservation.h
- path: src/activities/p1_craft.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/activities/p1_craft.cpp
- path: tests/crafting_test.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tests/crafting_test.cpp
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28cpp.crafting%29%3A+&body=Document+ID%3A+cpp.crafting%0ALanguage%3A+zh_CN%0AVerified+commit%3A+3f9787e8f742d65abf6a85a51a6e99ac7bec5f31%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Crafting 子系统

## 职责

crafting（`src/domains/crafting/`）负责解析配方知识、材料与工具需求、可访问库存构建、批量与耗时计算、材料预留（`craft_reservation`）、制作/拆解工作进度，以及通过 `craft_command` 记录已选定的执行计划；制作展示界面严格隔离在 L3 `src/legacy_frontends/crafting_gui.cpp`。

## 入口点

- 核心与命令：`src/domains/crafting/crafting.h`、`src/domains/crafting/crafting.cpp`、`src/domains/crafting/craft_command.h`、`src/domains/crafting/craft_command.cpp`
- 预留与临时库存：`src/domains/crafting/craft_reservation.h`、`src/domains/crafting/craft_reservation_search.cpp`、`src/domains/crafting/temp_crafting_inventory.cpp`、`src/domains/crafting/craft_inventory.cpp`
- 角色与活动推进：`src/domains/character/char_crafting_ops.h`、`src/activities/p1_craft.cpp`
- L3 展示菜单：`src/legacy_frontends/crafting_gui.cpp`

## 数据所有权

`recipe_dictionary`（`ContentDatabase::recipes`）拥有不可变配方与需求定义。`Character` 与周边容器拥有真实来源物品，`temp_crafting_inventory` 仅为只读/伪工具查询视图；进行中的合成物品与 `p1_craft` 持有选定组件及进度（含显式 `old_step`/`old_step_progress` 回滚状态）。

## 依赖

依赖 `recipe`、需求替代项、`item_location` / `item_pocket`、技能、熟练度、工具品质、`clzones`、`player_activity`、`WorldRuntime&` 与 `ChoiceSession`，严禁在 L1 制作逻辑中直接调用 `uilist`/`popup`。

## 生命周期

加载并 `finalize` 配方；角色构造临时可访问库存并检查需求与材料预留；经 `craft_command` 或 `ChoiceSpec` 选定组件并启动 `player_activity`；`p1_craft` 按步消耗工具/时间，支持暂停/恢复与失败回滚。

## 不变量

- 穿戴容器内的独立工具各自作为独立工具单元参与预留检查，其他自动操作跳过被预留对象。
- 被消耗物品必须仍持有有效 `item_location`；批量与进度单位严禁重复扣费。
- 回滚路径恢复 `old_step` 与 `old_step_progress`，且持久化只保存组件 ID 与选中计划，不保存临时库存视图。

## 扩展点

新配方与制作速度修饰优先使用 **Lua Platform v1**（`ccb.content.Recipe`、速度/结果回调）或静态配方定义；原生扩展进入 `src/domains/crafting/` 并通过 `ChoiceSpec` 处理交互选择。

## 序列化

`craft_command` 选择与进行中合成物品状态随原生存档层保存；临时 `temp_crafting_inventory` 与界面过滤器绝不持久化。

## 验证

```sh
# validation: cpp-tests
ctest --test-dir out/standalone --output-on-failure -R "inventory_transaction"
./out/build/linux-tiles-sounds-x64/RelWithDebInfo/cata_test-tiles "[crafting]" --rng-seed 20261207

# validation: json-load
python3 tools/json_api/generate_contracts.py --check
```

## 性能

配方筛选会高频遍历大型库存。应复用作用域内的需求快照与预留搜索索引，避免为每个备选部件重复全扫库存。

## CCB 差异

CCB 将制作子系统模块化迁入 `src/domains/crafting/` 与 `src/activities/p1_craft.cpp`，增加了独立穿戴工具预留、`p1_craft` 回滚保护、Lua Platform v1 制作速率钩子及非阻塞 `ChoiceSpec` 选择流。
