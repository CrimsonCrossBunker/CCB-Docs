---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: cpp.overmap
title: Overmap 子系统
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
- src/domains/worldgen/overmap.h
- src/domains/worldgen/overmap.cpp
- src/domains/systems/overmapbuffer.cpp
- tests/overmap_test.cpp
source_symbols:
- class overmap
source_queries: []
source_fingerprint: 3c0c2f34cf70a508e1d57760072be0f2800496ee58deb0c224b20c22c9fc9167
authority: source-and-tests
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: db60b5252cd4f10ccacd84ac62a854461930613b56873ee6e9367a99f5e1ee8e
prerequisites:
- architecture.overview
depends_on:
- cpp.map
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: CCB contributors; see source paths and Git history.
example_validation_ids:
- cpp-tests
api_version: null
deprecated: false
deprecation_replacement: null
risk_group: cpp-overmap
risk_level: normal
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/overmap/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/overmap/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/cpp/overmap/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/overmap/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: src/domains/worldgen/overmap.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/worldgen/overmap.h
- path: src/domains/worldgen/overmap.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/worldgen/overmap.cpp
- path: src/domains/systems/overmapbuffer.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/systems/overmapbuffer.cpp
- path: tests/overmap_test.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tests/overmap_test.cpp
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28cpp.overmap%29%3A+&body=Document+ID%3A+cpp.overmap%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Overmap 子系统

## 它负责什么（3 句话看懂）

`overmap`（大地图区块）是世界的大尺度“沙盘图纸”：每一块覆盖 **`180 × 180` 个大地图格（OMT）**（常量 `OMAPX = OMAPY = 180`，垂直方向地下 10 层到地上 10 层），记录城市、道路、特殊建筑布局、玩家笔记，以及尚未加载进视野的延迟怪物群落（`mongroup`）。多块大地图统一由绑定在 `WorldRuntime` 上的 **`overmapbuffer`（大地图缓冲器）**调度管理，彻底告别了以前的进程级全局单例。

## 最常用的场景与源码入口

| 你想改什么 | 先看哪个文件 |
| --- | --- |
| 单个 `180 × 180` 大地图区块与分片 | `src/domains/worldgen/overmap.{h,cpp}`、`overmap_*.cpp` |
| 多区块缓冲调度（经 `WorldRuntime::overmaps()` 获取） | `src/domains/systems/overmapbuffer.{h,cpp}` |
| 道路预留与特殊建筑摆放 | `src/domains/worldgen/overmap_field_access.cpp`、`overmap_specials_place.cpp` |
| 大地图存档读写 | `src/domains/savegame/savegame.cpp` |

- Mod 扩展大地图优先用 Lua 的 `ccb.content.define_fixed_overmap_special`、`define_mutable_overmap_special` 和 `ccb.services.overmap`。

## 核心规则与避坑点

- **绝对大地图坐标映射必须精确**：`tripoint_abs_omt` 必须准确落到所属 `overmap` 分块和内部网格，跨分块边界的道路与河流要连续拼接。
- **查询时小心别触发“冷生成”**：向缓冲器查询未知区域可能顺手触发新区块生成和磁盘读写；只读判定优先使用 `ter_existing()` 并限制搜索半径。
- **唯一特殊地点（unique special）严格去重**：全局只能刷一次的地点必须维护好已放置状态。
- **延迟记录与活跃实体不能重复**：怪物或 NPC 从大地图延迟记录转为当前窗口活跃实体（由 `creature_tracker` 索引）时，既不能复制也不能丢失。
- **Atlas 道路预留与荒野地块**：`overmap::is_atlas_road_reserved()` 保护地面 `z == 0` 的公路预留格不被普通田间道路侵占，特殊建筑放置前也会结合 `overmap_specials_place.cpp` 判定是否允许落位。

## 完整工程细节（持久化 / 性能 / 验证）

- **数据所有权**：`overmap` 拥有大尺度地形、特殊建筑和未加载群落；`overmapbuffer`（挂在 `WorldRuntimeServices::overmaps`）按世界隔离缓存与逐出策略，不包含任何界面依赖。
- **持久化**：地形层、群落、营地/NPC 引用与笔记随世界保存在 `src/domains/savegame/savegame.cpp`；生成摘要与邻接缓存读档后重建。
- **性能**：长距离射线或大范围特殊地点搜索可能引起同步磁盘读写和卡顿，务必要限制搜索半径和每回合生成预算。
- **验证命令**：

```sh
# validation: cpp-tests
ctest --test-dir out/standalone --output-on-failure -R "world_runtime"
./out/build/linux-tiles-sounds-x64/RelWithDebInfo/cata_test-tiles "[overmap]" --rng-seed 20261207
```
