---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: cpp.map
title: Map 子系统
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
- src/domains/map/map.h
- src/domains/map/map.cpp
- src/domains/map/map_iterator.h
- src/domains/map/finite_water.h
- tests/map_test.cpp
- tests/finite_water_test.cpp
- src/domains/map/map_scale_constants.h
source_symbols:
- class map
- water_source_kind
source_queries: []
source_fingerprint: 39a20699e83c7ecffadf9c4085f46e068b6c78d61eed3d30f4250d66acab2cb7
authority: source-and-tests
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 527110cf881ca1c60a05c84ac4f7062ac6a4ad2240a9f24df56803f0cd9bedcf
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
risk_group: cpp-map
risk_level: normal
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/map/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/map/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/cpp/map/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/map/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: src/domains/map/map.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/map/map.h
- path: src/domains/map/map.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/map/map.cpp
- path: src/domains/map/map_iterator.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/map/map_iterator.h
- path: src/domains/map/finite_water.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/map/finite_water.h
- path: tests/map_test.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tests/map_test.cpp
- path: tests/finite_water_test.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tests/finite_water_test.cpp
- path: src/domains/map/map_scale_constants.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/map/map_scale_constants.h
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28cpp.map%29%3A+&body=Document+ID%3A+cpp.map%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Map 子系统

## 它负责什么（3 句话看懂）

`map` 是围绕当前活跃区域打开的一扇“三维局部模拟窗口”：按默认常量（`MAPSIZE = 11`、`SEEX = SEEY = 12`），它同时加载 **`11 × 11` 个子图（`submap`）**，每个子图 `12 × 12` 格，合起来约覆盖玩家周围 60 格半径。地形、家具、气体场、陷阱、地面物品、载具占用、视线光照以及有限水体（`finite_water`）都由这里协调。如果你想看偏玩法和 Lua 视角的地图介绍，请前往 [Map 子系统导读](../subsystems/map.md)；本页聚焦 C++ 类、坐标与测试。

## 最常用的场景与源码入口

| 你想改什么 | 先看哪个文件 |
| --- | --- |
| 局部窗口核心声明、坐标常数与迭代器 | `src/domains/map/map.{h,cpp}`、`src/domains/map/map_scale_constants.h`、`map_iterator.h` |
| 物品、场/气味、视野、破坏、载具分片 | `src/domains/map/map_items_*.{h,cpp}`、`map_fields_scent_ops.h`、`map_vision_ops.h`、`map_destruction_ops.h`、`map_vehicle_ops.h` |
| 有限水体（联通水源与取水守恒） | `src/domains/map/finite_water.{h,cpp}` |
| 子图数据存储与缓存 | `src/domains/map/submap.h`、`src/domains/map/mapbuffer.h`、`src/domains/savegame/savegame_submap.cpp` |

## 核心规则与避坑点

- **别混用绝对坐标和局部坐标**：API 签名已用强类型区分世界绝对坐标（`tripoint_abs_ms`）和窗口内局部坐标（`tripoint_bub_ms`）；修改格子前先看清参数要哪一种。
- **改格子必须走 `map` 的修改入口**：地形、家具或载具变动必须通过 `map` 的修改方法执行，这样才能同步把透明度、室内外判断、寻路和载具缓存标脏。
- **禁止隐式调用全局 `get_map()`**：每个子图由 `mapbuffer` 托管，`map`（以及联机模式下的 `SimulationRegion` / `resident_region`）只是窗口视图；模拟代码必须显式传入 `map&` / `WorldRuntime&`。
- **有限水体必须守恒**：`water_source_kind` 区分 `none`、`fresh_infinite`、`salt_infinite`、`fresh_finite`、`salt_finite` 和 `conflict`；临时查询液体不会先扣光地图水量，取消转移就不会吞水。
- **每件物品和每辆车只归属一个子图**：窗口平移（`shift`）会保留重叠区域，并把改脏的子图存回 `mapbuffer` / 存档。

## 完整工程细节（持久化 / 性能 / 验证）

- **持久化**：持久格子数据委托给 `submap` 和 `src/domains/savegame/savegame_submap.cpp` 写入；局部窗口坐标、光照图与寻路缓存不存档。
- **扩展边界**：地块规则优先用静态地形/家具数据与 Lua 的 `ccb.services.map`；原生逻辑放进 `src/domains/map/` 的聚焦文件，严禁包含界面渲染头文件（如 `cata_tiles.h`）。
- **性能**：光照图（`lightmap`）、视线与 `finite_water` 是最大开销；修改单格时只标记局部脏区，避免整窗重算。
- **验证命令**：

```sh
# validation: cpp-tests
ctest --test-dir out/standalone --output-on-failure -R "sim_world_act|world_runtime"
./out/build/linux-tiles-sounds-x64/RelWithDebInfo/cata_test-tiles "[map],[finite_water]" --rng-seed 20261207
```
