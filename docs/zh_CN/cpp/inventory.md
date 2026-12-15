---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: cpp.inventory
title: Inventory 子系统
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
- src/domains/items/inventory.h
- src/domains/items/inventory.cpp
- src/domains/character/character_inventory.cpp
- src/domains/crafting/temp_crafting_inventory.h
- tests/advanced_inventory_test.cpp
source_symbols:
- 'class inventory : public visitable'
source_queries: []
source_fingerprint: 2378c805995b807953bb8bd3dd141e23609eb4f28e9b06f615c0ff13d1894564
authority: source-and-tests
verified_commit: 3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
verified_at: '2026-12-07'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 341a71a792805ba9ca1efa3003d0b1fbb30703d8656ba2c49ab3693ed508f32e
prerequisites:
- cpp.items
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
risk_group: cpp-inventory
risk_level: normal
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/inventory/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/inventory/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/cpp/inventory/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/inventory/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
source_urls:
- path: src/domains/items/inventory.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/items/inventory.h
- path: src/domains/items/inventory.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/items/inventory.cpp
- path: src/domains/character/character_inventory.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/character/character_inventory.cpp
- path: src/domains/crafting/temp_crafting_inventory.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/crafting/temp_crafting_inventory.h
- path: tests/advanced_inventory_test.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tests/advanced_inventory_test.cpp
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28cpp.inventory%29%3A+&body=Document+ID%3A+cpp.inventory%0ALanguage%3A+zh_CN%0AVerified+commit%3A+3f9787e8f742d65abf6a85a51a6e99ac7bec5f31%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Inventory 子系统

## 职责

`inventory`（`src/domains/items/inventory.h`）为角色与临时制作视图组织物品堆叠（stack），负责插入、移除、合并、invlet 分配、伪工具合成、搜索以及带脏标记的查询缓存；它与单口袋容器（`item_pocket`）及 L3 展示菜单（`src/legacy_frontends/inventory_ui.cpp`）严格分层。

## 入口点

- 核心结构：`src/domains/items/inventory.h`、`src/domains/items/inventory.cpp`
- 角色集成：`src/domains/character/character_inventory.cpp`、`src/domains/character/char_inv_*.cpp`
- 临时制作库存：`src/domains/crafting/temp_crafting_inventory.h`、`src/domains/crafting/temp_crafting_inventory.cpp`
- 展示层（L3 隔离）：`src/legacy_frontends/inventory_ui.cpp`、`src/legacy_frontends/advanced_inv.cpp`

## 数据所有权

`inventory` 拥有内部 `std::list<item>` 物品堆。`Character` 拥有持久库存；临时制作库存仅保存来源映射或临时伪物品引用，不是地图或载具物品的权威所有者。

## 依赖

依赖 `item` 堆叠、`visitable` 遍历、`clzones`、`crafting` 需求、角色 invlet 规则与 `item_location`。

## 生命周期

物品经历插入、重堆叠、查询、扣除与移除；任何变更函数必须把排序与数量/品质缓存标脏；临时制作库存按当前作用域重建。

## 不变量

- 每个物品实例仅归属一个权威容器；同一 stack 内的物品必须满足严格堆叠等价性。
- invlet 分配遵守碰撞与保留规则；mutator 必须失效 amount、charge、quality 与排序缓存。
- 事务性物品转移失败时完整回滚（参见 `inventory_transaction_test`）。

## 扩展点

仅当 `visitable` 与 `item_location` 接口无法表达时才扩展聚焦查询；显示过滤留在 L3 `inventory_ui.cpp`，容器容纳规则留在 `item_pocket`。

## 序列化

`inventory` 随宿主 `Character` 持久化，而非全局单例；临时制作库存与查询缓存读取后重建，严禁持久化临时引用。

## 验证

```sh
# validation: cpp-tests
ctest --test-dir out/standalone --output-on-failure -R "inventory_transaction"
./out/build/linux-tiles-sounds-x64/RelWithDebInfo/cata_test-tiles "[inventory]" --rng-seed 20261207
```

## 性能

`form_from_map`、restack 与递归 `visit` 常主导制作及背包界面的延迟。使用批量插入路径时须遵守 invlet 顺序与失效约束。

## CCB 差异

CCB 已将 `inventory` 与 `character_inventory` 分别划归 `src/domains/items/` 与 `src/domains/character/`，并将展示菜单隔离在 L3 `src/legacy_frontends/`，同时补充了材料预留与事务回滚测试保障。
