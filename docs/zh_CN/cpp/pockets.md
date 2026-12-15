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
source_symbols:
- class item_pocket
source_queries: []
source_fingerprint: 2b5e9922b3abe75206541db5f4b05dad591419d90568f88a48eff355afa15144
authority: source-and-tests
verified_commit: 3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
verified_at: '2026-12-07'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: cdda0f4310565abaddb678a2be29d53cb01652fa482bad19fa519f3f384ebcdd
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
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
source_urls:
- path: src/domains/items/item_pocket.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/items/item_pocket.h
- path: src/domains/items/item_pocket.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/items/item_pocket.cpp
- path: src/domains/savegame/savegame_json.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/savegame/savegame_json.cpp
- path: tests/item_pocket_test.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tests/item_pocket_test.cpp
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28cpp.pockets%29%3A+&body=Document+ID%3A+cpp.pockets%0ALanguage%3A+zh_CN%0AVerified+commit%3A+3f9787e8f742d65abf6a85a51a6e99ac7bec5f31%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Item pocket 子系统

## 职责

`item_pocket`（`src/domains/items/item_pocket.h`）对容器的单个隔层实施物理与逻辑约束：类型（普通容器、弹匣、枪套、电子存储等）、容积、重量、长度、水密/气密、弹药与旗标限制、白名单/黑名单与递归嵌套物品持有。

## 入口点

- 口袋定义与实现：`src/domains/items/item_pocket.h`、`src/domains/items/item_pocket.cpp`、`src/domains/items/item_contents.h`、`src/domains/items/item_contents.cpp`
- 持久化：`src/domains/savegame/savegame_item_io.cpp`、`src/domains/savegame/savegame_json.cpp`
- 回归测试：`tests/item_pocket_test.cpp`

## 数据所有权

外层 `item` 通过 `item_contents` 拥有 `item_pocket` 集合；每个 `item_pocket` 拥有其直接装入的子物品并向上传播体积/重量缓存失效。

## 依赖

依赖 `item`、公制单位（克/毫克/毫升/毫米）、`pocket_type`、`flag`、弹药/工具定义与序列化器，不依赖前端 UI。

## 生命周期

口袋规格随静态 `itype` 原型加载，随具体物品实例构造；装入/取出物品时检验约束并更新父级缓存；读档时按类型与设置重建隔离状态。

## 不变量

- 所有嵌套物品之和不得突破非例外口袋的体积、重量与长度上限；密封/水密约束对流体生效。
- 禁止出现循环包含（物品直接或间接装入自身）；跨层移动必须先移除旧所有者。
- 穿戴容器内的独立子物品在工具预留与转移检查中保持独立身份边界。

## 扩展点

- 新容器口袋优先通过 **Lua Platform v1**（`ItemDefinition:container_pocket` / `magazine_pocket` / `file_storage_pocket`）或静态原型配置。
- 原生扩展集中在 `src/domains/items/item_pocket.cpp` 与 `item_contents.cpp`，严禁在约束判定中插入阻塞 UI 提示。

## 序列化

口袋内容与玩家/默认设置（如自动拾取过滤与密封状态）随宿主物品在 `src/domains/savegame/` 中持久化；派生的总体积与总重量缓存不存档。

## 验证

```sh
# validation: cpp-tests
ctest --test-dir out/standalone --output-on-failure -R "sim_items|inventory_transaction"
./out/build/linux-tiles-sounds-x64/RelWithDebInfo/cata_test-tiles "[pocket]" --rng-seed 20261207
```

## 性能

多层嵌套容器的体积、重量与检索开销呈树形放大；修改内容物时须通过局部脏标记向父级传递，避免全树重算。

## CCB 差异

CCB 针对独立穿戴工具预留、流体水密限制与 Lua Platform v1 口袋构建器强化了边界测试，移植上游变更前需对照 `tests/item_pocket_test.cpp`。
