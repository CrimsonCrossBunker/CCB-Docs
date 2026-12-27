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
source_fingerprint: 140faab470e5f029fa1230f378e0c729f63ccbbd10beafab8ec20ef2ff2752cc
authority: source-and-tests
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 9a6269113cd0dc68acddb7c9bc2d38d5ade05732a1cf2633b46fe21176bacb25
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
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: src/domains/items/inventory.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/items/inventory.h
- path: src/domains/items/inventory.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/items/inventory.cpp
- path: src/domains/character/character_inventory.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/character/character_inventory.cpp
- path: src/domains/crafting/temp_crafting_inventory.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/crafting/temp_crafting_inventory.h
- path: tests/advanced_inventory_test.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tests/advanced_inventory_test.cpp
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28cpp.inventory%29%3A+&body=Document+ID%3A+cpp.inventory%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Inventory 子系统

## 它负责什么（3 句话看懂）

`inventory`（库存集合）就是帮角色整理物品堆叠的“总台账”：它负责合并同类物品、分配物品快捷键字母（`invlet`）、维护带脏标记的数量和品质查询缓存，以及在做手工时把周围地上的材料临时凑成一个视图。单个背包隔层能装多大的东西由 [Item pocket 子系统](pockets.md) 负责，而在屏幕上画出背包窗口则隔离在 `src/legacy_frontends/inventory_ui.cpp` 里。

## 最常用的场景与源码入口

| 你想改什么 | 先看哪个文件 |
| --- | --- |
| 物品堆叠容器、合并与快捷键字母规则 | `src/domains/items/inventory.h`、`src/domains/items/inventory.cpp` |
| 角色持有背包与日常操作封装 | `src/domains/character/character_inventory.cpp`、`src/domains/character/char_inv_*.cpp` |
| 制作时汇总周围材料与工具的临时视图 | `src/domains/crafting/temp_crafting_inventory.h`、`temp_crafting_inventory.cpp` |
| 界面显示过滤（表现层隔离） | `src/legacy_frontends/inventory_ui.cpp`、`src/legacy_frontends/advanced_inv.cpp` |

- `inventory` 与 `item` 一样实现了 `visitable`（可遍历接口），让搜寻材料时不用关心物品到底装在身上哪个口袋里。

## 核心规则与避坑点

- **每件物品只属于一个权威容器**：`inventory` 内部用 `std::list<std::list<item>>`（`invstack`）存真实物品堆，但**临时制作库存**只存来源引用或临时凑出来的工具快照，不能当成地图或载具物品的真正所有者。
- **改了内容就必须把缓存标脏**：任何插入、扣除或合并操作都要失效排序、数量、充能与工具品质缓存，否则制作界面会误判材料够不够。
- **快捷键字母（`invlet`）要避让冲突**：批量插入时也要遵守保留字母与碰撞检查规则；同一堆里的物品必须满足严格等价性。
- **转移失败必须完整回滚**：成组扣除或移动物品时使用带回滚保障的路径，避免凭空复制或吞掉物品（参考 `inventory_transaction` 测试）。

## 完整工程细节（持久化 / 性能 / 验证）

- **持久化**：持久库存随所属 `Character`（角色）保存，不是全局单例；临时制作库存与查询缓存都在读档后按需重建，绝不写入存档。
- **扩展边界**：只有当 `visitable` 和 `item_location` 表达不了时才扩展新查询；展示过滤留在界面层 `inventory_ui.cpp`，容器容纳规则留在 `item_pocket`。
- **性能**：`form_from_map`（从周围地图搜集材料）、重新堆叠（restack）以及递归遍历是制作和开背包时最耗时的操作，尽量使用批量路径并避免重复扫图。
- **验证命令**：

```sh
# validation: cpp-tests
ctest --test-dir out/standalone --output-on-failure -R "inventory_transaction"
./out/build/linux-tiles-sounds-x64/RelWithDebInfo/cata_test-tiles "[inventory]" --rng-seed 20261207
```
