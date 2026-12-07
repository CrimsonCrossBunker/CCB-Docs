---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: cpp.items
title: Item 子系统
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
- src/item.h
- src/domains/items/item.cpp
- src/domains/items/item_contents.cpp
- src/domains/savegame/savegame_item_io.cpp
- tests/item_test.cpp
source_symbols:
- 'class item : public visitable'
source_queries: []
source_fingerprint: 5cddc19ad11ac0423cce515973304c17c7c56b063b86ed6d632edab1f9a903a1
authority: source-and-tests
verified_commit: 3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
verified_at: '2026-12-07'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 712cbd2750e00d32eef0e55fbbf10b111eb929de2b54ee4476337f4dbe6d0003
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
risk_group: cpp-items
risk_level: normal
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/items/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/items/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/cpp/items/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/items/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
source_urls:
- path: src/item.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/item.h
- path: src/domains/items/item.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/items/item.cpp
- path: src/domains/items/item_contents.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/items/item_contents.cpp
- path: src/domains/savegame/savegame_item_io.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/savegame/savegame_item_io.cpp
- path: tests/item_test.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tests/item_test.cpp
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28cpp.items%29%3A+&body=Document+ID%3A+cpp.items%0ALanguage%3A+zh_CN%0AVerified+commit%3A+3f9787e8f742d65abf6a85a51a6e99ac7bec5f31%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Item 子系统

## 职责

`item`（`src/item.h`）建模运行时物品实例：类型身份、堆叠数量、耐久度、flag、自定义变量、激活状态、制作进度、唯一 `item_uid` 以及嵌套容器 `item_contents`。静态 `itype` 原型由 `Item_factory`（只读 `ContentDatabase::items`）持有，不会复制到每个实例。

## 入口点

- 核心头与分片实现：`src/item.h`（保留在冻结根目录）、`src/domains/items/item.cpp`、`src/domains/items/item_contents.cpp`、`src/domains/items/item_core_*.cpp`、`src/domains/items/item_gun_tool_ammo.cpp`
- 工厂与唤醒：`src/domains/items/item_factory.cpp`、`src/domains/items/item_wakeup.cpp`
- 持久化：`src/domains/savegame/savegame_item_io.cpp`、`src/domains/savegame/savegame_json.cpp`

## 数据所有权

`item` 拥有实例字段与 `item_contents`；容器通过 `item_pocket` 拥有子物品；`item_location` 是可感知所有者移动的句柄，并非所有权；`Item_factory` 拥有只读 `itype` 原型。

## 依赖

物品依赖类型注册表、`item_pocket`、单位系统、`flag`、`use_actor`、`recipe`、`effect`、以及显式传入的 `WorldRuntime&` / 持有容器（`Character`、`map`、`vehicle`），严禁依赖前端弹窗或全局 `g->`。

## 生命周期

物品由 `Item_factory` 创建或反序列化，经历激活、转换、拆分、堆叠与容器间转移，最终消耗或销毁。原地类型转换（in-place transform）必须通知 `retire_item_handle_identity` 使旧 Lua `game_handle` 立即失效。

## 不变量

- `itype` 指针与 ID 保持一致；嵌套内容严格满足所属 `item_pocket` 容量与白名单约束。
- 堆叠等价比较覆盖所有影响外观或状态的关键字段；按 charges 计数的物品遵守数量约束。
- 跨容器移动不得留下悬挂 `item_location` 或重复 `item_uid`。

## 扩展点

- 新物品与常用行为优先使用 **Lua Platform v1**（`ccb.content.Item` 与 `on_use` / `ccb.services.items`）或静态 JSON 原型。
- 原生扩展放入 `src/domains/items/` 聚焦文件；若涉及交互确认，通过 `ChoiceSpec` / `ChoiceSession` 返回。

## 序列化

`item::serialize` / `deserialize` 与 `item_contents` 持久化位于 `src/domains/savegame/savegame_item_io.cpp` 与 `savegame_json.cpp`；新持久字段须提供旧存档默认值，派生缓存与 `safe_reference` 不序列化。

## 验证

运行 Tier 1 `sim_items` / `item_finalize_pipeline` 与 Tier 3 `item_test`：

```sh
# validation: cpp-tests
ctest --test-dir out/standalone --output-on-failure -R "sim_items|item_finalize_pipeline|inventory_transaction"
./out/build/linux-tiles-sounds-x64/RelWithDebInfo/cata_test-tiles "[item]" --rng-seed 20261207
```

## 性能

名称格式化与嵌套重量/体积查询在大型库存中会被放大。避免在热 predicate 中递归全扫或重复查询工厂；仅在具有清晰失效边界处使用缓存。

## CCB 差异

CCB 在 `src/domains/items/` 中完成了物品文件拆分、非阻塞 `ChoiceSpec` 交互解耦以及 Lua Platform v1 物品身份代数失效保护（`item_identity_generation_`）。
