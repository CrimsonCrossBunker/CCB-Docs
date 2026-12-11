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
source_symbols:
- class map
- water_source_kind
source_queries: []
source_fingerprint: 03bf8a6ded1e5d855929034a340a3f399754b4444c425090139d0b7f2103f68f
authority: source-and-tests
verified_commit: 3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
verified_at: '2026-12-07'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: eacaafb718c77c5f8febae62176b7436095abc5cfd678d6db4f227a546670b9a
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
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
source_urls:
- path: src/domains/map/map.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/map/map.h
- path: src/domains/map/map.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/map/map.cpp
- path: src/domains/map/map_iterator.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/map/map_iterator.h
- path: src/domains/map/finite_water.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/map/finite_water.h
- path: tests/map_test.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tests/map_test.cpp
- path: tests/finite_water_test.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tests/finite_water_test.cpp
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28cpp.map%29%3A+&body=Document+ID%3A+cpp.map%0ALanguage%3A+zh_CN%0AVerified+commit%3A+3f9787e8f742d65abf6a85a51a6e99ac7bec5f31%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Map 子系统

## 职责

`map`（`src/domains/map/map.h`）是局部三维仿真窗口（`11 × 11` 个 `submap`）的视图与操作协调器，管理 terrain、furniture、field、trap、地面物品、载具占用索引、寻路、光照/视线、缓存失效与局部区域加载/保存边界；**有限水体流体力学（`finite_water`）**也在此领域演化。

## 入口点

- 核心头与实现：`src/domains/map/map.h`、`src/domains/map/map.cpp`、`src/domains/map/current_map.h`、`src/domains/map/current_map.cpp`、`src/domains/map/map_iterator.h`
- 领域操作拆分：`src/domains/map/map_items_*.{h,cpp}`、`map_fields_scent_ops.h`、`map_vision_ops.h`、`map_destruction_ops.h`、`map_vehicle_ops.h`
- 有限水体与子图：`src/domains/map/finite_water.{h,cpp}`、`src/domains/map/submap.h`、`src/domains/map/mapbuffer.h`、`src/domains/savegame/savegame_submap.cpp`

## 数据所有权

已加载的 `submap`（由 `mapbuffer` 托管）拥有静态格子数据、物品堆栈与 `vehicle` 实例；`map` 与联机 `SimulationRegion` / `resident_region` 持有局部滑窗视图与派生缓存，严禁通过已废弃的全局 `get_map()` 隐式获取。

## 依赖

依赖 `submap`、强类型坐标（`tripoint_abs_ms`、`tripoint_bub_ms`）、terrain/furniture 注册表、`field`、`trap`、`item`、`vehicle`、`creature_tracker`、`overmap`、光照与 `WorldRuntime&`，严禁依赖 L3 渲染头（`cata_tiles.h` 等）。

## 生命周期

围绕显式世界坐标或活动 `SimulationRegion` 加载 `submap`，按需构建透明度/寻路/遮蔽缓存；任何修改操作把受影响缓存标脏；窗口平移（`shift`）保留重叠区并把脏 `submap` 保存回 `mapbuffer` / 存档。

## 不变量

- 坐标类型必须匹配 API 空间（绝对坐标 vs 窗口局部坐标）。
- 每个物品和每辆车只能归属唯一一个 `submap`。
- 所有地形/家具/载具修改必须通过 `map` mutator 执行，以确保透明度、户外判断、寻路与载具缓存正确失效。
- `finite_water` 保持水量守恒与水源分类不变量（`water_source_kind`）。

## 扩展点

地块规则优先通过静态地形/家具数据与 Lua `ccb.services.map` 修改接口表达；原生逻辑放入 `src/domains/map/` 聚焦文件并显式接收 `map&` / `WorldRuntime&`。

## 序列化

`map::load` / `save` 将持久格子状态委托给 `submap` 与 `src/domains/savegame/savegame_submap.cpp`；局部坐标与派生光照/寻路缓存不写入存档。

## 验证

```sh
# validation: cpp-tests
ctest --test-dir out/standalone --output-on-failure -R "sim_world_act|world_runtime"
./out/build/linux-tiles-sounds-x64/RelWithDebInfo/cata_test-tiles "[map],[finite_water]" --rng-seed 20261207
```

## 性能

光照图（`lightmap`）、视线与 `finite_water` 是大地图缓存的主要开销；修改单个格子时保持局部脏标记与窄缓存刷新，避免全窗口重算。

## CCB 差异

CCB 彻底废除了 L1 中的全局 `get_map()`，新增 `SimulationRegion` 支持联机独立模拟窗口与 `finite_water` 流体系统，并将渲染级别缓存隔离到 L3 `src/legacy_frontends/sdl/`。
