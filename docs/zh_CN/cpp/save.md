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
source_fingerprint: 01f2d6d03a9021d1b729e06f1ca554fb54858498fe5d2311743d12c724eb530d
authority: source-and-tests
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 4e9fa615ab493f15541c107d1eab20bc7d76cc7ffe2948c1f67d381c3b30890c
prerequisites: []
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
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: src/domains/savegame/savegame.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/savegame/savegame.cpp
- path: src/domains/savegame/savegame_json.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/savegame/savegame_json.cpp
- path: src/domains/savegame/savegame_legacy.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/savegame/savegame_legacy.cpp
- path: src/domains/savegame/character_component_codec.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/savegame/character_component_codec.h
- path: src/sim/world/component_codec.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/sim/world/component_codec.h
- path: tests/worldfactory_test.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tests/worldfactory_test.cpp
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28cpp.save%29%3A+&body=Document+ID%3A+cpp.save%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# 存档系统

## 它负责什么（3 句话看懂）

存档系统（`src/domains/savegame/`）就像一座“带版本号的仓库打包站”：它把世界地图、角色、怪物、载具、物品、进行中的活动、派系、任务和 Mod 顺序写成带版本标记的 JSON，并通过临时文件原子替换防止写一半断电毁档。
在 CCB 里，角色组件字段同时由声明式的 `component_schema` / `character_component_codec` 描述，这样本地存档、联机快照、蓝图和 Zeus 检查都共用同一份字段定义，不用重复写四套序列化代码。
如果你想用 Lua 存取 Mod 自己的数据，直接用 `ccb.state` 就好（见 [Lua 生命周期与架构](../api/lua/v1/lifecycle-and-architecture.md)）；只有你要给 C++ 世界或角色新增持久字段时，才需要读本页。

## 最常用的场景与源码入口

| 当前版本常量 | 当前值（CCB `1907333`） | 所在位置 |
| --- | --- | --- |
| `savegame_version` | `39` | `src/domains/savegame/savegame.cpp:64` |
| `CHARACTER_COMPONENT_SCHEMA_VERSION` | `32U` | `src/domains/savegame/character_component_codec.h:17` |

- **我想给角色新增一个要存盘的字段**：优先在 `src/domains/savegame/character_component_codec.{h,cpp}` 和 `src/sim/world/component_codec.{h,cpp}` 里用 `component_schema<Record>`（底层定义在 `src/protocol/component_schema.h`）声明字段、旧别名 `legacy_alias` 和默认值，然后补一条存档往返测试。
- **我想改世界或分领域存档读写**：核心读写和版本标记在 `src/domains/savegame/savegame.cpp`、`savegame_json.cpp`、`savegame_legacy.cpp`；分领域文件包括 `savegame_character_store.cpp`、`savegame_character_load.cpp`、`savegame_submap.cpp` 等。
- **我想确认旧存档怎么兼容**：读档时通过 `savegame_loading_version` 判断存档来自哪个历史版本，遇到改过名的字段靠 `legacy_alias` 识别，遇到新增字段填安全默认值。

## 核心规则与避坑点

- **每个对象只由它的主人保存一次**：绝不能把裸指针、派生缓存（如属性汇总表）或界面窗口布局写进存档，这些东西读档后必须按需重建。
- **改字段先保旧档，再决定要不要升版本号**：重命名字段记得保留 `legacy_alias`，新增字段记得提供安全默认值；只有存在无法自动兼容的结构变更时，才递增 `savegame_version` 或 `CHARACTER_COMPONENT_SCHEMA_VERSION` 并写迁移逻辑。
- **写入失败绝不能覆盖好存档**：保存时先写入临时文件，校验成功后再原子替换目标存档文件。
- **旧版玩家类存档自动映射**：读到历史存档里的旧 `avatar` 记录时，加载器会把它兼容映射到同构的 `Character` + `PlayerSessionState`。

## 完整工程细节（持久化 / 性能 / 验证）

### 所有权、依赖与生命周期

- **所有权**：每个运行时所有者负责序列化自己的持久数据，世界目录持有磁盘文件集；存档层只做编排和原子落盘，不能变成第二份运行期状态。
- **依赖边界**：依赖文件系统接口、JSON 归档、`component_schema`、各领域的 `serialize`/`deserialize`、稳定 ID、Mod 顺序与迁移逻辑，不依赖任何 L3 界面代码。
- **生命周期**：新世界按当前 `savegame_version` 创建 → 保存时写入 `savegame_loading_version` 和 `write_schema_fields_json` 输出并原子替换 → 读取时识别旧版本与 `legacy_alias`，重连对象关系并重建派生缓存。

### 性能

大世界存盘和读盘会遍历庞大的对象图，应保持流式写入，避免在重连对象 ID 时写出二次复杂度的查找循环。

### 验证命令

```sh
# validation: cpp-tests
ctest --test-dir out/standalone --output-on-failure -R "component_codec"
./out/build/linux-tiles-sounds-x64/RelWithDebInfo/cata_test-tiles "[refactor_safety][save_roundtrip]" --rng-seed 20261207
```

<details>
<summary>CCB 相对上游的架构变化</summary>

CCB 把存档逻辑集中迁入 `src/domains/savegame/`，引入了跨存档、联机、蓝图和 Zeus 复用的声明式 `component_codec` / `character_component_codec`，并移除了以独立 `avatar` 类为存档边界的旧模型。

</details>
