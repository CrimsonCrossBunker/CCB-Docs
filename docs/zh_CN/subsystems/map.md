---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: subsystems.map
title: 地图与程序化生成技术手册
language: zh_CN
status: active
doc_type: explanation
audiences:
- mod-author
- api-user
- experienced-contributor
- maintainer
owners:
- CCB maintainers
- CCB Lua API maintainers
reviewers:
- Documentation reviewers
- Lua API reviewers
review_interval_days: 90
last_human_reviewer: LYHGLYTX
source_paths:
- src/domains/map/map.h
- src/domains/worldgen/mapgen.h
- src/domains/worldgen/overmap.h
- data/lua/types/ccb_platform_v1.d.lua
source_symbols:
- class map
- CcbPlatformContent.define_mapgen
- CcbMapApi.tile
source_queries: []
source_fingerprint: 9523486e2141f9bc62060cfd90acbea1ad9be3d3a20a7545ab5a06ebcad4c548
authority: source-and-tests
verified_commit: 3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
verified_at: '2026-12-07'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: c12b937cf2966b54eb2f5880dfc3a829e0a8a119c7c1a6aa6afb535b4706aa32
prerequisites:
- architecture.overview
depends_on:
- cpp.map
- cpp.mapgen
- api.lua.platform-v1.overview
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: CCB contributors; see source paths and Git history.
example_validation_ids: []
api_version: '1'
deprecated: false
deprecation_replacement: null
risk_group: lua-api
risk_level: high
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/subsystems/map/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/subsystems/map/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/subsystems/map/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/subsystems/map/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
source_urls:
- path: src/domains/map/map.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/map/map.h
- path: src/domains/worldgen/mapgen.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/worldgen/mapgen.h
- path: src/domains/worldgen/overmap.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/worldgen/overmap.h
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/data/lua/types/ccb_platform_v1.d.lua
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28subsystems.map%29%3A+&body=Document+ID%3A+subsystems.map%0ALanguage%3A+zh_CN%0AVerified+commit%3A+3f9787e8f742d65abf6a85a51a6e99ac7bec5f31%0A%0ADescribe+the+documentation+problem%3A%0A
---

# 地图与程序化生成技术手册

本手册介绍 **Cataclysm: Cleanwater Bomb（CCB）** 的三维网格空间模型、滑动窗口局部缓存（`map` / `current_map` / `SimulationRegion`）、地形与家具规则，以及 **Lua Platform v1（`ccb.content.define_mapgen` / `ccb.services.map`）** 的程序化生成与读写契约。

---

## 1. 三维空间与双级地图缓存（L1 `src/domains/map/` & `src/domains/worldgen/`）

CCB 采用三维整数网格，严禁模拟层通过已废弃的全局 `get_map()` 获取隐式地图：

1. **三维坐标与显式坐标系**：水平坐标 $(x, y)$ 与楼层高度 $z$（地下为负，地面为 `0`，高楼为正）；跨层及脚本接口统一标注 `tripoint_abs_ms` / `tripoint_bub_ms` 或显式坐标空间。
2. **Submap 单元（`12 × 12 × 1`）**：静态持久化与子图加载的基本单元。
3. **局部滑窗 `map`（`11 × 11` 个 submap）**：由 `WorldRuntime`（`primary_map` / `active_map`）及联机 `resident_region`（`SimulationRegion`）显式持有，实现单机与多区并发安全。
4. **大地图 `overmap`（`180 × 180` OMT）**：每个 OMT 对应 `2 × 2` 个 submap（`24 × 24` 格），作为标准 `mapgen` 地块单位。

---

## 2. 地形与家具交互规则

* **地形（`Terrain`）**：构成地表与墙体骨架（如 `t_concrete_floor`、`t_reinforced_wall`、`t_window`），决定通行、阻水与遮挡。
* **家具（`Furniture`）**：位于地形之上的可交互或可破坏物件（如 `f_bed`、`f_rack_metal`、`f_generator`）。

---

## 3. Lua Platform v1 静态 Mapgen 与运行时地图修改

在静态数据阶段使用 `ccb.content.define_mapgen` 注册 `24 × 24` 蓝图布局（已替代旧版 `game.mapgen.register`）：

```lua
local ccb = require("ccb")

ccb.content.define_mapgen({
    kind = "overmap",
    id = "ccb_outpost_bunker",
    weight = 100,
    layout = {
        rows = {
            "########################",
            "#........|.............#",
            "#..B.....|.............#",
            "#--------+-------------#",
            "#......................#",
            "#..r........GG.........#",
            "#......................#",
            "#......................#",
            "#......................#",
            "#......................#",
            "#......................#",
            "#......................#",
            "#......................#",
            "#......................#",
            "#......................#",
            "#......................#",
            "#......................#",
            "#......................#",
            "#......................#",
            "#......................#",
            "#......................#",
            "#......................#",
            "#......................#",
            "########################",
        },
        terrain = {
            ["#"] = "t_reinforced_wall",
            ["."] = "t_concrete_floor",
            ["+"] = "t_door_c",
            ["-"] = "t_wall_glass",
            ["|"] = "t_wall_glass",
            ["B"] = "t_concrete_floor",
            ["r"] = "t_concrete_floor",
            ["G"] = "t_concrete_floor",
        },
        furniture = {
            ["B"] = "f_bed",
            ["r"] = "f_rack_metal",
            ["G"] = "f_generator",
        },
    },
})
```

在运行时，通过 `ccb.services.map` 使用带版本号校验的 `tile` 句柄读取和原子修改地表：

```lua
local ccb = require("ccb")

local function inspect_or_edit_tile(pos)
    local tile_res = ccb.services.map.tile(pos)
    if not tile_res.ok then
        return nil
    end
    local snap = ccb.services.map.snapshot(tile_res.value)
    return snap
end
```

C++ 侧地图与世界生成契约见 [C++ Map 子系统](../cpp/map.md)、[C++ Overmap 子系统](../cpp/overmap.md)、[C++ Mapgen 子系统](../cpp/mapgen.md)及[怪物与 Mapgen 实战](../api/lua/v1/cookbook/monsters-and-mapgen.md)。

---

## 4. 作物气候水分、`soil_source` 与天气户外暴露

* **`crop_climate` 与 `soil_source`**：带有 `crop_climate` 的种子按种植盆系数缩放需水量，雨水直接补充土壤水分库存（灌溉仅补足缺口），水分与生长在整点对齐小时步长上积分（只读保留未完小时、变更前先结算），并通过 `soil_source`（`terrain` / `substrate` / `inherit`）选择土壤水文参数。
* **天气户外暴露约束**：降水与户外强风降低怪物听力并抬高嗅觉追踪阈值；生物冰冻/失温休眠规则详见 [C++ Monster 子系统](../cpp/monsters.md)。
