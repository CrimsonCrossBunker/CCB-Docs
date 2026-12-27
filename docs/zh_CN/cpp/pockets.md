---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: cpp.pockets
title: Item pocket 子系统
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
- src/domains/items/item_pocket.h
- src/domains/items/item_pocket.cpp
- src/domains/savegame/savegame_json.cpp
- tests/item_pocket_test.cpp
- src/domains/items/pocket_type.h
source_symbols:
- class item_pocket
source_queries: []
source_fingerprint: 2ef5e13dff4b502c33f1b29b15a74dbeef47a9e063b580f359935d584a8a706e
authority: source-and-tests
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 326e53f96488a271b8a1adc6a6ac69a3aedfda525b623e4d348be2bc6fbea864
prerequisites:
- cpp.items
depends_on:
- cpp.inventory
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: CCB contributors; see source paths and Git history.
example_validation_ids:
- cpp-tests
api_version: null
deprecated: false
deprecation_replacement: null
risk_group: cpp-pockets
risk_level: normal
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/pockets/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/pockets/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/cpp/pockets/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/pockets/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: src/domains/items/item_pocket.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/items/item_pocket.h
- path: src/domains/items/item_pocket.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/items/item_pocket.cpp
- path: src/domains/savegame/savegame_json.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/savegame/savegame_json.cpp
- path: tests/item_pocket_test.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tests/item_pocket_test.cpp
- path: src/domains/items/pocket_type.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/items/pocket_type.h
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28cpp.pockets%29%3A+&body=Document+ID%3A+cpp.pockets%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Item pocket 子系统

## 它负责什么（3 句话看懂）

`item_pocket` 就是物品内部的“一个个小隔层”：一件背包可能同时有主袋、侧袋，一把枪有弹匣井和配件槽，一台电子设备有文件存储区。每个隔层自己把关能装什么（体积、重量、长度、是否防水密封、黑白名单），并直接拥有装进去的子物品。想给 Mod 物品加口袋时，用 Lua 的 `container_pocket`、`magazine_pocket` 或 `file_storage_pocket` 就能配好，不用改 C++。

## 最常用的场景与源码入口

用三类最常见的口袋对照源码（枚举定义见 `src/domains/items/pocket_type.h`）：

- **普通容器（`pocket_type::CONTAINER`）**：例如背包袋子或水壶，校验最大容积、重量、物品长度和防水/气密限制。
- **弹匣 / 弹匣井（`pocket_type::MAGAZINE` / `MAGAZINE_WELL`）**：只接受指定口径与上限的弹药或对应弹匣。
- **电子存储（`pocket_type::E_FILE_STORAGE`）**：存电子文件（单位 KB），不按物理体积卡死。

（此外还有配件槽 `MOD`、尸体植入物 `CORPSE`、线缆 `CABLE`、读档迁移缓冲 `MIGRATION`，以及待废弃的 `SOFTWARE` / `EBOOK`。）

| 你想改什么 | 先看哪个文件 |
| --- | --- |
| 口袋类型枚举与容量/密封校验逻辑 | `src/domains/items/pocket_type.h`、`src/domains/items/item_pocket.{h,cpp}` |
| 一件物品挂载多个口袋的集合管理 | `src/domains/items/item_contents.{h,cpp}` |
| 口袋内容与设置存档 | `src/domains/savegame/savegame_item_io.cpp`、`src/domains/savegame/savegame_json.cpp` |
| 边界与嵌套回归测试 | `tests/item_pocket_test.cpp` |

## 核心规则与避坑点

- **总体积、重量和长度不能突破上限**：非例外隔层会严格检查所有嵌套物品之和，水密/气密限制对液体生效。
- **严禁循环包含**：物品不能直接或间接装进自己；在隔层之间转移时必须先从旧所有者移除，再放入新隔层。
- **别在校验函数里弹 UI 提示**：装得下装不下属于纯模拟判定，不要在 `item_pocket.cpp` 里插弹窗；交互提示交给上层。
- **穿戴容器里的独立工具保持独立身份**：在制作预留材料和物品转移时，不要把口袋里的子工具混同成外层容器本身。

## 完整工程细节（持久化 / 性能 / 验证）

- **所有权与缓存**：外层 `item` 通过 `item_contents` 持有口袋集合，每个 `item_pocket` 持有直接装入的子物品，内容变化时用局部脏标记向上通知父容器失效体积/重量缓存。
- **持久化**：口袋内的子物品、自动拾取过滤与密封状态随宿主物品在 `src/domains/savegame/` 写入存档；派生出来的总体积和总重量缓存不存档。
- **性能**：多层嵌套容器的体积、重量和检索开销会按树形放大，改动内容物时只向父链传播脏标记，避免每次都整棵树重算。
- **验证命令**：

```sh
# validation: cpp-tests
ctest --test-dir out/standalone --output-on-failure -R "sim_items|inventory_transaction"
./out/build/linux-tiles-sounds-x64/RelWithDebInfo/cata_test-tiles "[pocket]" --rng-seed 20261207
```
