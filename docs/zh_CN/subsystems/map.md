---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: subsystems.map
title: 地图与生成系统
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
source_fingerprint: 7a7b0ee223364ef5e0a897fc99cfe397fbb3d7c781414460558f7e0bd47cc17f
authority: source-and-tests
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 456a9644cc3777c0fcf3899af5593237354a73bed3f32002f898529495ce2ead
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
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: src/domains/map/map.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/map/map.h
- path: src/domains/worldgen/mapgen.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/worldgen/mapgen.h
- path: src/domains/worldgen/overmap.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/worldgen/overmap.h
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28subsystems.map%29%3A+&body=Document+ID%3A+subsystems.map%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# 地图与程序化生成技术手册

想象你在玩桌游：整张大世界图纸叫 **`overmap`**，每块 `24×24` 的房间蓝图由 `4` 张 **`12×12` 小瓷砖（`submap`）** 拼成，而引擎只在你脚下维持一个跟着人走的 **`11×11` 小瓷砖聚光灯（`map`）**。

这样做是因为整张废土世界太大了，计算机只把聚光灯照到的那一小片放进活跃模拟缓存，既省内存又快。

## 1. 坐标系分层与 C++ 源码位置

模拟层代码不再使用旧的全局 `get_map()`，而是显式传入地图和坐标类型（`tripoint_abs_ms` 绝对格坐标、`tripoint_bub_ms` 局部窗口坐标，z 轴 `0` 为地面、负数为地下、正数为高楼）。

| 层级 | 大白话类比 | 尺寸 | C++ 位置 |
| --- | --- | --- | --- |
| `submap` | 存盘用的最小瓷砖 | `12 × 12 × 1` 格 | `src/domains/map/map.h` |
| `map` / `SimulationRegion` | 脚下跟着移动的聚光灯 | `11 × 11` 个 `submap` | `src/domains/map/`（由 `WorldRuntime` 持有） |
| `overmap` | 整片区域的世界缩略图 | `180 × 180` 个地块（每个 `24 × 24` 格） | `src/domains/worldgen/overmap.h` |
| 地图生成器 | 按字符画把房间摆进地块 | `overmap` / `nested` / `update` | `src/domains/worldgen/mapgen.h` |

## 2. 地形与家具怎么配合

- **地形（`terrain`）**：决定脚下是什么地面或墙体（如 `t_concrete`、`t_concrete_wall`、`t_door_c`），控制能否通行、是否挡水和视线。
- **家具（`furniture`）**：摆在地形上面的物件（如 `f_bed`、`f_rack`），负责储物、交互或被砸毁。

## 3. Lua 示例：分两步注册一个 `6×6` 嵌套小屋

静态地图蓝图在 `*.data.lua` 里分两步写最清楚：**先画好字符画布局，再交给 `define_mapgen` 注册。**

```lua
local cabin_layout = {
    -- 嵌套子块的宽高尺寸（单位：地图格）
    size = { width = 6, height = 6 },
    -- 从北到南 6 行字符画，每行必须恰好 6 个字符
    rows = {
        "######", "#..B.#", "#....#",
        "#..r.#", "#....#", "##+###",
    },
    -- 为每个字符绑定底层地形；摆家具的 B 和 r 也必须铺好水泥地面
    terrain = { ["#"] = "t_concrete_wall", ["."] = "t_concrete",
        ["+"] = "t_door_c", ["B"] = "t_concrete", ["r"] = "t_concrete" },
    furniture = { ["B"] = "f_bed", ["r"] = "f_rack" },
}
```

- `size`：`nested` 嵌套蓝图的宽高（格数）。
- `rows`：从北到南的字符画，每行长度必须等于 `width`，行数等于 `height`。
- `terrain` / `furniture`：告诉引擎每个字符对应什么地面和家具（有家具的格子别忘了同时指定脚下的地形）。

```lua
local ccb = require("ccb")
-- 在数据加载阶段注册嵌套地图块；抽取权重设为 100（省略时默认为 1000）
ccb.content.define_mapgen({
    kind = "nested",
    id = "ccb_mini_shelter",
    weight = 100,
    layout = cabin_layout,
})
```

- `kind`（必填）：`"overmap"`（完整 `24×24` 地块）、`"nested"`（嵌套小块）或 `"update"`（补丁）。
- `id`（必填）：蓝图编号；`weight`（可选，默认 `1000`）：多个候选蓝图之间的抽取权重。

## 4. Lua 示例：运行时安全读取某个格子

```lua
local ccb = require("ccb")
local function inspect_tile(pos)
    -- 传入绝对地图格坐标（TripointCoord），换取当前加载区内的地块令牌
    local tile_res = ccb.services.map.tile(pos)
    -- 若目标不在活跃模拟区内或坐标类型非法，ok 为 false，直接安全退出
    if not tile_res.ok then return nil end
    -- 读取只读地块快照（内含地形、家具及防冲突修改用的 revision 版本号）
    local snap_res = ccb.services.map.snapshot(tile_res.value)
    if not snap_res.ok then return nil end
    return snap_res.value
end
```

- `pos`（`TripointCoord`，必填）：必须是**绝对地图格坐标**，原始表或局部坐标会被拒绝。
- `snapshot` 返回的是结果表，判断 `snap_res.ok` 后拿到的 `snap_res.value` 包含地形、家具、陷阱、物品数量和版本号 `revision`（修改地块时用于防冲突校验）。

## 5. 作物需水与户外天气影响

- **作物气候与土壤来源**：带 `crop_climate` 的种子按种植盆系数计算需水，雨水会直接补进土壤；按整点小时结算水分和生长。`soil_source` 可选 `"terrain"`（按地形）、`"substrate"`（按基质）或 `"inherit"`（继承默认）。
- **户外天气影响**：下雨和强风会削弱户外怪物的听力并提高嗅觉追踪门槛，生物低温休眠规则见[C++ Monster 子系统](../cpp/monsters.md)。

延伸阅读：[C++ Map 子系统](../cpp/map.md)、[C++ Overmap 子系统](../cpp/overmap.md)、[C++ Mapgen 子系统](../cpp/mapgen.md)、[怪物与 Mapgen 实战](../api/lua/v1/cookbook/monsters-and-mapgen.md)。
