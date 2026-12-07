---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: cpp.save
title: 存档子系统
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
- src/domains/savegame/savegame.cpp
- src/domains/savegame/savegame_json.cpp
- src/domains/savegame/savegame_legacy.cpp
- src/domains/savegame/character_component_codec.h
- src/sim/world/component_codec.h
- tests/worldfactory_test.cpp
source_symbols:
- const int savegame_version = 39;
- CHARACTER_COMPONENT_SCHEMA_VERSION
source_queries: []
source_fingerprint: da3b22dff5676de9eb923d29fe6fa489da021ceff82782d751d8f55bdb314a9d
authority: source-and-tests
verified_commit: 3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
verified_at: '2026-12-07'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: e4c4eb93ab9fadd4dc8b9d86e32d66ab0d53b61b44c1df4f37464300b174e9f2
prerequisites:
- compatibility.save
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
risk_group: save-compatibility
risk_level: high
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/save/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/save/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/cpp/save/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/save/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
source_urls:
- path: src/domains/savegame/savegame.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/savegame/savegame.cpp
- path: src/domains/savegame/savegame_json.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/savegame/savegame_json.cpp
- path: src/domains/savegame/savegame_legacy.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/savegame/savegame_legacy.cpp
- path: src/domains/savegame/character_component_codec.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/savegame/character_component_codec.h
- path: src/sim/world/component_codec.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/sim/world/component_codec.h
- path: tests/worldfactory_test.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tests/worldfactory_test.cpp
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28cpp.save%29%3A+&body=Document+ID%3A+cpp.save%0ALanguage%3A+zh_CN%0AVerified+commit%3A+3f9787e8f742d65abf6a85a51a6e99ac7bec5f31%0A%0ADescribe+the+documentation+problem%3A%0A
---

# 存档系统

## 职责

存档系统（`src/domains/savegame/`）以带版本号的 JSON 与原子写入机制持久化世界状态、同构 `Character`、`PlayerSessionState`、NPC、`monster`、`overmap`、`submap`、`vehicle`、`item`、`player_activity`、派系、任务、地图记忆与 Mod 顺序，并结合声明式 **`component_schema` / `character_component_codec`** 统一存档、联机快照、蓝图与 Zeus 序列化。

## 入口点

- 核心读写与版本边界：`src/domains/savegame/savegame.cpp`（`const int savegame_version = 39;`）、`src/domains/savegame/savegame_json.cpp`、`src/domains/savegame/savegame_legacy.cpp`
- 声明式组件编解码：`src/protocol/component_schema.h`、`src/sim/world/component_codec.{h,cpp}`、`src/domains/savegame/character_component_codec.{h,cpp}`
- 分领域保存单元：`savegame_character_*.cpp`、`savegame_item_*.cpp`、`savegame_submap.cpp`、`savegame_basecamp_*.cpp`

## 数据所有权

每个运行时实体所有者序列化自身持久状态，世界目录拥有存档文件集；存档层负责编排与原子写盘，不得成为第二份运行时状态所有者。派生缓存、裸指针与 UI 窗口布局不进入存档，而在读取后按需重建。

## 依赖

依赖文件系统与路径接口、JSON 归档、声明式 `component_schema`、各领域 `serialize`/`deserialize`、稳定 ID、Mod 依赖顺序与兼容迁移逻辑，不依赖 L3 UI。

## 生命周期

新世界以当前 `savegame_version` 初始化；保存时写入版本标记、组件字段（`write_schema_fields_json`）与临时 `.tmp` 文件再原子替换；读取时识别 `savegame_loading_version`、`legacy_alias` 与默认值，重连 ID 与所有权关系并重建派生缓存。

## 不变量

- 每个对象仅由其权威所有者序列化一次，绝不保存裸指针、派生缓存或临时视图。
- 声明式 schema 字段变更必须保留旧字段的 `legacy_alias` 或安全默认值，仅在必要迁移时提升 `savegame_version` / `CHARACTER_COMPONENT_SCHEMA_VERSION`。
- 写入失败不得覆盖或损坏既有有效存档。

## 扩展点

优先在 `src/domains/savegame/` 与 `src/sim/world/component_codec.h` 使用版本化 `component_schema<Record>` 声明新字段（使存档、联机复制与 Zeus 检查共享同一 schema），并补充往返回归测试。

## 序列化

本子系统即持久化契约权威；旧版本 `class avatar` 遗留记录在读取时兼容映射至同构 `Character` + `PlayerSessionState`。

## 验证

```sh
# validation: cpp-tests
ctest --test-dir out/standalone --output-on-failure -R "component_codec"
./out/build/linux-tiles-sounds-x64/RelWithDebInfo/cata_test-tiles "[refactor_safety][save_roundtrip]" --rng-seed 20261207
```

## 性能

大规模世界保存/读取伴随高频 JSON 遍历与分配；保持流式写入，避免二次复杂度 ID 查找。

## CCB 差异

CCB 将存档系统迁入 `src/domains/savegame/`，引入跨存档/联机/蓝图/Zeus 统一的声明式 `component_codec` 与 `character_component_codec`，并移除了以独立 `avatar` 类为存档边界的旧模型。
