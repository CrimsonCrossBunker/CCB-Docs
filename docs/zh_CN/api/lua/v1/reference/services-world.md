---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: api.lua.v1.reference.services-world
title: 世界、地图与载具
language: zh_CN
status: active
doc_type: generated-api
audiences:
- mod-author
- api-user
- experienced-contributor
owners:
- CCB Lua API maintainers
reviewers:
- Documentation reviewers
- Lua API reviewers
review_interval_days: 30
last_human_reviewer: LYHGLYTX
source_paths:
- data/lua/reference/ccb_platform_api_v1.json
- data/lua/types/ccb_platform_v1.d.lua
source_symbols:
- CcbPlatformV1
- ModDefinition
source_queries: []
source_fingerprint: 319bc9dc97be7e8e8782cebe3c1fbfb2a47a80571a14c49d66fe0f2ddc92a81f
authority: api-contract
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: true
generated_by: scripts/generate_lua_platform_v1_reference.py
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: a044f733e9b5c2c7656bdcdd9b75ad71758596bfb033dcdbb86be8f1a1e45b74
prerequisites:
- api.lua.v1.index
depends_on: []
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: Generated from CCB Lua Platform v1 contracts; CCB contributors retain source attribution.
example_validation_ids: []
api_version: '1'
deprecated: false
deprecation_replacement: null
risk_group: lua-api
risk_level: high
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/reference/services-world/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/reference/services-world/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/api/lua/v1/reference/services-world/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/reference/services-world/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: data/lua/reference/ccb_platform_api_v1.json
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/reference/ccb_platform_api_v1.json
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28api.lua.v1.reference.services-world%29%3A+&body=Document+ID%3A+api.lua.v1.reference.services-world%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# 世界、地图与载具

修改地形与地图、运行地图生成、搜索大地图、传送、操控载具、调节天气、计算轨道与坐标。

[Mod API 首页](../index.md) · [常用写法速查](../cheatsheet.md) · [游戏事件列表](../hooks-reference.md) · [全部类与函数索引](class-index.md) · 配套教程: [NPC 对话与地图生成](../../../../mods/dialogue-and-mapgen.md)

<!-- ccb-lua-api-v1-summary: total_classes=1494 total_functions=2098 volume_classes=120 volume_functions=183 -->

> **小提醒：** 大多数操作函数返回带 `ok = true/false` 的结果（`CcbResult`）；`nearby` / `visible_monsters` 这类查询成功时直接返回列表表，出错时才返回 `{ ok = false, error = ... }`。详情见 [接口返回值与常见坑](services-contracts.md)。

**在主角脚下刷出 1 瓶净水**

```lua
local ccb = require("ccb")
local avatar = ccb.services.handles.avatar()
if avatar then
    local pos = ccb.services.characters.position(avatar)
    if pos.ok then ccb.services.world.spawn_item(pos.value, "water_clean", 1) end
end
```

## 本页包含的子模块

| 子模块 | 用途说明 | 函数数 |
| --- | --- | --- |
| [<code>ccb.services.world</code>](#ccbworldapi) | 刷物品、查视线、光亮、场强、车辆与地形区域 | 25 |
| [<code>ccb.services.map</code>](#ccbmapapi) | 查看、修改当前地图格地形与陷阱 | 4 |
| [<code>ccb.services.mapgen</code>](#ccbmapgenapi) | 定义、应用或预约地图生成补丁与调色板 | 10 |
| [<code>ccb.services.overmap</code>](#ccbovermapapi) | 搜索大地图地点、最近城市、营地并编辑地块 | 20 |
| [<code>ccb.services.relocation</code>](#ccbrelocationapi) | 传送角色、物品、切换大地图坐标或维度 | 12 |
| [<code>ccb.services.vehicles</code>](#ccbvehiclesapi) | 查询载具部件、燃料并修改车速或开关部件 | 22 |
| [<code>ccb.services.weather</code>](#ccbweatherapi) | 查询当前天气与预报，或覆盖温湿度和风力 | 21 |
| [<code>ccb.services.zones</code>](#ccbzonesapi) | 创建、移动、开关或删除地图功能区域 | 12 |
| [<code>ccb.services.space</code>](#ccbspaceapi) | 计算轨道、地月位置、转移规划、辐射与通视 | 9 |
| [<code>ccb.services.environment_models</code>](#ccbenvironmentmodelsapi) | 计算电离层、对流层与近地轨道环境模型 | 3 |
| [<code>ccb.services.coords</code>](#ccbcoordsapi) | 创建和转换各类地图坐标、线段与区域 | 45 |

## 类型与函数详情

### CcbWorldApi

<!-- ccb-lua-class:CcbWorldApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:644</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L644)

操作当前局部地图世界的服务：刷物品、查视线、光亮、场强、附近物品和地点搜索。

**函数与方法 (25):**

<!-- ccb-lua-function:CcbWorldApi.bounds -->
#### `ccb.services.world.bounds()` {#ccbworldapi-bounds}

调用边界。

- **参数**
    - 无需传参
- **返回值**
    - 返回 键值表。

<!-- ccb-lua-function:CcbWorldApi.dimension -->
#### `ccb.services.world.dimension()` {#ccbworldapi-dimension}

调用维度。

- **参数**
    - 无需传参
- **返回值**
    - 返回字符串。

<!-- ccb-lua-function:CcbWorldApi.emit -->
#### `ccb.services.world.emit(position, emission, chance)` {#ccbworldapi-emit}

调用释放。

- **参数**
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 坐标。
    - `emission`（<code>string</code>）— 释放物的名称或 ID。
    - `chance`（<code>number</code>，可选）— 概率的数值。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbWorldApi.field_strength -->
#### `ccb.services.world.field_strength(position, field)` {#ccbworldapi-field_strength}

调用场强度。

- **参数**
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 坐标。
    - `field`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 场的游戏 ID。
- **返回值**
    - 返回整数。

<!-- ccb-lua-function:CcbWorldApi.find_location -->
#### `ccb.services.world.find_location(origin, selector, options)` {#ccbworldapi-find_location}

查找位置。

- **参数**
    - `origin`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 起点坐标。
    - `selector`（[<code>CcbWorldLocationSelector</code>](#ccbworldlocationselector)，可选）— 指定选择器。
    - `options`（[<code>CcbWorldFindLocationOptions</code>](#ccbworldfindlocationoptions)，可选）— 配置选项表。
- **返回值**
    - 返回 [<code>CcbWorldFindLocationResult</code>](#ccbworldfindlocationresult)。

<!-- ccb-lua-function:CcbWorldApi.has_line_of_sight -->
#### `ccb.services.world.has_line_of_sight(first, second, range, with_fields)` {#ccbworldapi-has_line_of_sight}

判断是否拥有连线的视线。

- **参数**
    - `first`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 首个的地图坐标。
    - `second`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 秒的地图坐标。
    - `range`（<code>integer</code>，可选）— 范围的数值。
    - `with_fields`（<code>boolean</code>，可选）— 是否开启带场。
- **返回值**
    - 返回布尔值（`true` / `false`）。

<!-- ccb-lua-function:CcbWorldApi.items_nearby -->
#### `ccb.services.world.items_nearby(origin, options)` {#ccbworldapi-items_nearby}

调用物品附近。

- **参数**
    - `origin`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 起点坐标。
    - `options`（[<code>CcbWorldNearbyOptions</code>](#ccbworldnearbyoptions)，可选）— 配置选项表。
- **返回值**
    - 返回 键值表。

<!-- ccb-lua-function:CcbWorldApi.light_level -->
#### `ccb.services.world.light_level(position)` {#ccbworldapi-light_level}

调用光照等级。

- **参数**
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 坐标。
- **返回值**
    - 返回整数。

<!-- ccb-lua-function:CcbWorldApi.override_place_name -->
#### `ccb.services.world.override_place_name(name, duration, key)` {#ccbworldapi-override_place_name}

调用覆盖地点名称。

- **参数**
    - `name`（<code>string</code>）— 名称。
    - `duration`（[<code>TimeDuration</code>](entrypoint-and-core.md#timeduration)）— 持续时长（可用 `ccb.services.time.turns(...)` 生成）。
    - `key`（<code>string</code>，可选）— 键名。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbWorldApi.points_nearby -->
#### `ccb.services.world.points_nearby(origin, options)` {#ccbworldapi-points_nearby}

调用点列表附近。

- **参数**
    - `origin`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 起点坐标。
    - `options`（[<code>CcbWorldPointsNearbyOptions</code>](#ccbworldpointsnearbyoptions)，可选）— 配置选项表。
- **返回值**
    - 返回 [<code>CcbWorldNearbyPointsPage</code>](#ccbworldnearbypointspage)。

<!-- ccb-lua-function:CcbWorldApi.region -->
#### `ccb.services.world.region(center, options)` {#ccbworldapi-region}

调用区域。

- **参数**
    - `center`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 中心点坐标。
    - `options`（[<code>CcbWorldRegionOptions</code>](#ccbworldregionoptions)，可选）— 配置选项表。
- **返回值**
    - 返回 键值表。

<!-- ccb-lua-function:CcbWorldApi.remove_item -->
#### `ccb.services.world.remove_item(position, handle)` {#ccbworldapi-remove_item}

移除或清除物品。

- **参数**
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 坐标。
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标对象的临时句柄。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbWorldApi.remove_trap -->
#### `ccb.services.world.remove_trap(position)` {#ccbworldapi-remove_trap}

移除或清除陷阱。

- **参数**
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 坐标。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbWorldApi.reschedule_events -->
#### `ccb.services.world.reschedule_events(key, delay)` {#ccbworldapi-reschedule_events}

调用重排事件。

- **参数**
    - `key`（<code>string</code>）— 键名。
    - `delay`（[<code>TimeDuration</code>](entrypoint-and-core.md#timeduration)）— 延迟的持续时长。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbWorldApi.schedule_location_copy -->
#### `ccb.services.world.schedule_location_copy(source, destination, delay, key)` {#ccbworldapi-schedule_location_copy}

调用预约位置复制。

- **参数**
    - `source`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 来源的地图坐标。
    - `destination`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 目标位置的地图坐标。
    - `delay`（[<code>TimeDuration</code>](entrypoint-and-core.md#timeduration)）— 延迟的持续时长。
    - `key`（<code>string|fun():string</code>，可选）— 键名。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbWorldApi.schedule_location_revert -->
#### `ccb.services.world.schedule_location_revert(position, delay, key)` {#ccbworldapi-schedule_location_revert}

调用预约位置 revert。

- **参数**
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 坐标。
    - `delay`（[<code>TimeDuration</code>](entrypoint-and-core.md#timeduration)）— 延迟的持续时长。
    - `key`（<code>string|fun():string</code>，可选）— 键名。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbWorldApi.spawn_item -->
#### `ccb.services.world.spawn_item(position, id, quantity, allow_overflow, flags)` {#ccbworldapi-spawn_item}

在指定三维地图坐标上生成一件或多件物品。

- **参数**
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 目标格坐标 `TripointCoord`。
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 物品类型 `GameId`。
    - `quantity`（<code>integer</code>）— 生成数量（整数）。
    - `allow_overflow`（<code>boolean</code>，可选）— 格子满时是否允许溢出到相邻格。
    - `flags`（<code>GameId[]</code>，可选）— 可选的物品标签 `GameId[]`。
- **返回值**
    - 返回 `CcbResult`。
- **常见用法**（在主角脚下生成 1 件物品）

  ```lua
  local ccb = require("ccb")
  local avatar = ccb.services.handles.avatar()
  if not avatar:is_valid() then return end
  local snap = ccb.services.creatures.snapshot(avatar)
  if snap.ok then
      local id = ccb.services.types.id("itype", "my_mod_charm")
      ccb.services.world.spawn_item(snap.value.position, id, 1, true)
  end
  ```

<!-- ccb-lua-function:CcbWorldApi.spawn_item_group -->
#### `ccb.services.world.spawn_item_group(position, group, flags)` {#ccbworldapi-spawn_item_group}

调用生成物品分组。

- **参数**
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 坐标。
    - `group`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 分组的游戏 ID。
    - `flags`（<code>string[]</code>，可选）— 标志名列表。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbWorldApi.spawn_item_in_container -->
#### `ccb.services.world.spawn_item_in_container(position, contents, quantity, container, flags)` {#ccbworldapi-spawn_item_in_container}

调用生成物品内容器。

- **参数**
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 坐标。
    - `contents`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 内容的游戏 ID。
    - `quantity`（<code>integer</code>）— 数量（数值）。
    - `container`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 容器的游戏 ID。
    - `flags`（<code>string[]</code>，可选）— 标志名列表。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbWorldApi.tile_has_flag -->
#### `ccb.services.world.tile_has_flag(position, layer, flag)` {#ccbworldapi-tile_has_flag}

调用方格是否拥有标记。

- **参数**
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 坐标。
    - `layer`（<code>string</code>）— `layer`的名称或 ID。
    - `flag`（<code>string</code>）— 标志名。
- **返回值**
    - 返回布尔值（`true` / `false`）。

<!-- ccb-lua-function:CcbWorldApi.to_absolute -->
#### `ccb.services.world.to_absolute(position)` {#ccbworldapi-to_absolute}

调用到绝对。

- **参数**
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 坐标。
- **返回值**
    - 返回 [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)。

<!-- ccb-lua-function:CcbWorldApi.to_bubble -->
#### `ccb.services.world.to_bubble(position)` {#ccbworldapi-to_bubble}

调用到现实气泡。

- **参数**
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 坐标。
- **返回值**
    - 返回 [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)。

<!-- ccb-lua-function:CcbWorldApi.transform_line -->
#### `ccb.services.world.transform_line(first, second, transform_id)` {#ccbworldapi-transform_line}

调用变形连线。

- **参数**
    - `first`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 首个的地图坐标。
    - `second`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 秒的地图坐标。
    - `transform_id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 变形 ID。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbWorldApi.transform_radius -->
#### `ccb.services.world.transform_radius(position, radius, transform, options)` {#ccbworldapi-transform_radius}

调用变形半径。

- **参数**
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 坐标。
    - `radius`（<code>integer</code>）— 作用或搜索半径（格数）。
    - `transform`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 变形的游戏 ID。
    - `options`（[<code>CcbWorldTransformRadiusOptions</code>](#ccbworldtransformradiusoptions)，可选）— 配置选项表。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbWorldApi.vehicles -->
#### `ccb.services.world.vehicles(options)` {#ccbworldapi-vehicles}

调用载具。

- **参数**
    - `options`（[<code>CcbWorldVehicleQueryOptions</code>](#ccbworldvehiclequeryoptions)，可选）— 配置选项表。
- **返回值**
    - 返回 键值表。

### CcbMapApi

<!-- ccb-lua-class:CcbMapApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:561</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L561)

读取和修改当前局部地图方格的地形、家具、陷阱与快照。

**函数与方法 (4):**

<!-- ccb-lua-function:CcbMapApi.edit -->
#### `ccb.services.map.edit(tile, expected_revision, changes)` {#ccbmapapi-edit}

调用修改。

- **参数**
    - `tile`（[<code>MapTileToken</code>](content.md#maptiletoken)）— 指定方格。
    - `expected_revision`（<code>integer</code>）— expected 版本号的数值。
    - `changes`（[<code>CcbMapTileChanges</code>](#ccbmaptilechanges)）— 指定变更内容。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbMapApi.snapshot -->
#### `ccb.services.map.snapshot(tile, options)` {#ccbmapapi-snapshot}

读取当前状态快照。

- **参数**
    - `tile`（[<code>MapTileToken</code>](content.md#maptiletoken)）— 指定方格。
    - `options`（[<code>CcbMapSnapshotOptions</code>](#ccbmapsnapshotoptions)，可选）— 配置选项表。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbMapApi.tile -->
#### `ccb.services.map.tile(position)` {#ccbmapapi-tile}

获取当前地图指定位置的方格句柄或信息。

- **参数**
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 地图坐标 `TripointCoord`。
- **返回值**
    - 返回 `CcbResult`。

<!-- ccb-lua-function:CcbMapApi.trap_set -->
#### `ccb.services.map.trap_set(tile, expected_revision, trap)` {#ccbmapapi-trap_set}

调用陷阱设置。

- **参数**
    - `tile`（[<code>MapTileToken</code>](content.md#maptiletoken)）— 指定方格。
    - `expected_revision`（<code>integer</code>）— expected 版本号的数值。
    - `trap`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 陷阱的游戏 ID。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

### CcbMapgenApi

<!-- ccb-lua-class:CcbMapgenApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14010</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14010)

在运行时定义、应用或预约地图生成补丁与调色板。

**函数与方法 (10):**

<!-- ccb-lua-function:CcbMapgenApi.apply -->
#### `ccb.services.mapgen.apply(target, update, options)` {#ccbmapgenapi-apply}

调用应用。

- **参数**
    - `target`（[<code>OvermapTileToken</code>](content.md#overmaptiletoken)）— 目标对象或位置。
    - `update`（[<code>MapgenUpdateToken</code>](content.md#mapgenupdatetoken)）— 指定更新。
    - `options`（[<code>CcbMapgenApplyOptions</code>](#ccbmapgenapplyoptions)，可选）— 配置选项表。
- **返回值**
    - 返回 [<code>CcbMapgenTransactionResult</code>](#ccbmapgentransactionresult)。

<!-- ccb-lua-function:CcbMapgenApi.define -->
#### `ccb.services.mapgen.define(descriptor)` {#ccbmapgenapi-define}

调用定义。

- **参数**
    - `descriptor`（<code>table</code>）— 描述配置表。
- **返回值**
    - 返回 `any` 对象。

<!-- ccb-lua-function:CcbMapgenApi.limits -->
#### `ccb.services.mapgen.limits()` {#ccbmapgenapi-limits}

调用上限。

- **参数**
    - 无需传参
- **返回值**
    - 返回 `any` 对象。

<!-- ccb-lua-function:CcbMapgenApi.on_generate -->
#### `ccb.services.mapgen.on_generate(handler_id, options)` {#ccbmapgenapi-on_generate}

调用在生成。

- **参数**
    - `handler_id`（<code>string</code>）— 通过 `ccb.runtime.handler` 注册的回调名。
    - `options`（[<code>CcbPlatformMapgenRegistrationOptions</code>](#ccbplatformmapgenregistrationoptions)，可选）— 配置选项表。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbMapgenApi.on_postprocess -->
#### `ccb.services.mapgen.on_postprocess(handler_id, options)` {#ccbmapgenapi-on_postprocess}

调用在后处理。

- **参数**
    - `handler_id`（<code>string</code>）— 通过 `ccb.runtime.handler` 注册的回调名。
    - `options`（[<code>CcbPlatformMapgenRegistrationOptions</code>](#ccbplatformmapgenregistrationoptions)，可选）— 配置选项表。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbMapgenApi.patch -->
#### `ccb.services.mapgen.patch()` {#ccbmapgenapi-patch}

调用补丁。

- **参数**
    - 无需传参
- **返回值**
    - 返回 [<code>MapgenPatch</code>](content.md#mapgenpatch)。

<!-- ccb-lua-function:CcbMapgenApi.register_palette -->
#### `ccb.services.mapgen.register_palette(descriptor)` {#ccbmapgenapi-register_palette}

注册调色板。

- **参数**
    - `descriptor`（<code>table</code>）— 描述配置表。
- **返回值**
    - 返回 `any` 对象。

<!-- ccb-lua-function:CcbMapgenApi.run_update -->
#### `ccb.services.mapgen.run_update(target, update, options)` {#ccbmapgenapi-run_update}

调用运行更新。

- **参数**
    - `target`（[<code>OvermapTileToken</code>](content.md#overmaptiletoken)）— 目标对象或位置。
    - `update`（<code>MapgenUpdateToken|MapgenPatch</code>）— 指定更新。
    - `options`（[<code>CcbMapgenRunOptions</code>](#ccbmapgenrunoptions)，可选）— 配置选项表。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbMapgenApi.schedule_update -->
#### `ccb.services.mapgen.schedule_update(target, update, delay, key)` {#ccbmapgenapi-schedule_update}

调用预约更新。

- **参数**
    - `target`（[<code>OvermapTileToken</code>](content.md#overmaptiletoken)）— 目标对象或位置。
    - `update`（[<code>MapgenUpdateToken</code>](content.md#mapgenupdatetoken)）— 指定更新。
    - `delay`（[<code>TimeDuration</code>](entrypoint-and-core.md#timeduration)）— 延迟的持续时长。
    - `key`（<code>string</code>，可选）— 键名。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbMapgenApi.update_token -->
#### `ccb.services.mapgen.update_token(id)` {#ccbmapgenapi-update_token}

调用更新令牌。

- **参数**
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 唯一 ID。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

### CcbOvermapApi

<!-- ccb-lua-class:CcbOvermapApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:924</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L924)

大地图相关接口集合。

**函数与方法 (20):**

<!-- ccb-lua-function:CcbOvermapApi.closest -->
#### `ccb.services.overmap.closest(origin, options)` {#ccbovermapapi-closest}

调用`closest`。

- **参数**
    - `origin`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 起点坐标。
    - `options`（[<code>CcbOvermapSearchOptions</code>](#ccbovermapsearchoptions)，可选）— 配置选项表。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbOvermapApi.closest_city -->
#### `ccb.services.overmap.closest_city(origin, known)` {#ccbovermapapi-closest_city}

调用closest 城市。

- **参数**
    - `origin`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 起点坐标。
    - `known`（<code>boolean</code>，可选）— 是否开启已知。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbOvermapApi.edit -->
#### `ccb.services.overmap.edit(token, expected_revision, changes)` {#ccbovermapapi-edit}

调用修改。

- **参数**
    - `token`（[<code>OvermapTileToken</code>](content.md#overmaptiletoken)）— 指定令牌。
    - `expected_revision`（<code>integer</code>）— expected 版本号的数值。
    - `changes`（[<code>CcbOvermapTileChanges</code>](#ccbovermaptilechanges)）— 指定变更内容。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbOvermapApi.find_target -->
#### `ccb.services.overmap.find_target(origin, selector, options)` {#ccbovermapapi-find_target}

查找目标。

- **参数**
    - `origin`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 起点坐标。
    - `selector`（<code>CcbOvermapTargetSelector|string|GameId</code>）— 指定选择器。
    - `options`（[<code>CcbOvermapTargetOptions</code>](#ccbovermaptargetoptions)，可选）— 配置选项表。
- **返回值**
    - 返回 枚举取值。

<!-- ccb-lua-function:CcbOvermapApi.is_camp -->
#### `ccb.services.overmap.is_camp(position, include_legacy_terrain)` {#ccbovermapapi-is_camp}

检查是否处于营地状态。

- **参数**
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 坐标。
    - `include_legacy_terrain`（<code>boolean</code>，可选）— 是否开启包含旧版地形。
- **返回值**
    - 返回布尔值（`true` / `false`）。

<!-- ccb-lua-function:CcbOvermapApi.is_camp_start -->
#### `ccb.services.overmap.is_camp_start(position)` {#ccbovermapapi-is_camp_start}

检查是否处于营地开始状态。

- **参数**
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 坐标。
- **返回值**
    - 返回布尔值（`true` / `false`）。

<!-- ccb-lua-function:CcbOvermapApi.is_in_city -->
#### `ccb.services.overmap.is_in_city(position)` {#ccbovermapapi-is_in_city}

检查是否处于内城市状态。

- **参数**
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 坐标。
- **返回值**
    - 返回布尔值（`true` / `false`）。

<!-- ccb-lua-function:CcbOvermapApi.is_safe -->
#### `ccb.services.overmap.is_safe(position)` {#ccbovermapapi-is_safe}

检查是否处于安全状态。

- **参数**
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 坐标。
- **返回值**
    - 返回布尔值（`true` / `false`）。

<!-- ccb-lua-function:CcbOvermapApi.limits -->
#### `ccb.services.overmap.limits()` {#ccbovermapapi-limits}

调用上限。

- **参数**
    - 无需传参
- **返回值**
    - 返回 键值表。

<!-- ccb-lua-function:CcbOvermapApi.matches -->
#### `ccb.services.overmap.matches(position, selector, match)` {#ccbovermapapi-matches}

调用`matches`。

- **参数**
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 坐标。
    - `selector`（<code>CcbOvermapTargetSelector|string|GameId</code>）— 指定选择器。
    - `match`（[<code>GameEnum</code>](entrypoint-and-core.md#gameenum)，可选）— 指定匹配。
- **返回值**
    - 返回布尔值（`true` / `false`）。

<!-- ccb-lua-function:CcbOvermapApi.matches_location -->
#### `ccb.services.overmap.matches_location(position, location_id)` {#ccbovermapapi-matches_location}

调用matches 位置。

- **参数**
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 坐标。
    - `location_id`（<code>string</code>）— 位置 ID。
- **返回值**
    - 返回布尔值（`true` / `false`）。

<!-- ccb-lua-function:CcbOvermapApi.matches_location_near -->
#### `ccb.services.overmap.matches_location_near(origin, location_id, radius)` {#ccbovermapapi-matches_location_near}

调用matches 位置 near。

- **参数**
    - `origin`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 起点坐标。
    - `location_id`（<code>string</code>）— 位置 ID。
    - `radius`（<code>integer</code>）— 作用或搜索半径（格数）。
- **返回值**
    - 返回布尔值（`true` / `false`）。

<!-- ccb-lua-function:CcbOvermapApi.matches_terrain -->
#### `ccb.services.overmap.matches_terrain(position, terrain_id)` {#ccbovermapapi-matches_terrain}

调用matches 地形。

- **参数**
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 坐标。
    - `terrain_id`（<code>string</code>）— 地形 ID。
- **返回值**
    - 返回布尔值（`true` / `false`）。

<!-- ccb-lua-function:CcbOvermapApi.random -->
#### `ccb.services.overmap.random(origin, options)` {#ccbovermapapi-random}

调用随机。

- **参数**
    - `origin`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 起点坐标。
    - `options`（[<code>CcbOvermapSearchOptions</code>](#ccbovermapsearchoptions)，可选）— 配置选项表。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbOvermapApi.reveal -->
#### `ccb.services.overmap.reveal(center, radius)` {#ccbovermapapi-reveal}

调用`reveal`。

- **参数**
    - `center`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 中心点坐标。
    - `radius`（<code>integer</code>）— 作用或搜索半径（格数）。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbOvermapApi.reveal_native -->
#### `ccb.services.overmap.reveal_native(center, radius)` {#ccbovermapapi-reveal_native}

调用reveal 原生。

- **参数**
    - `center`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 中心点坐标。
    - `radius`（<code>integer</code>）— 作用或搜索半径（格数）。
- **返回值**
    - 返回布尔值（`true` / `false`）。

<!-- ccb-lua-function:CcbOvermapApi.reveal_route -->
#### `ccb.services.overmap.reveal_route(start_abs_omt, end_abs_omt, radius, road_only)` {#ccbovermapapi-reveal_route}

调用`reveal_route`。

- **参数**
    - `start_abs_omt`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 开始绝对 omt的地图坐标。
    - `end_abs_omt`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 结束绝对 omt的地图坐标。
    - `radius`（<code>integer</code>）— 作用或搜索半径（格数）。
    - `road_only`（<code>boolean</code>）— 是否开启road 仅。
- **返回值**
    - 返回布尔值（`true` / `false`）。

<!-- ccb-lua-function:CcbOvermapApi.search -->
#### `ccb.services.overmap.search(origin, options)` {#ccbovermapapi-search}

调用搜索。

- **参数**
    - `origin`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 起点坐标。
    - `options`（[<code>CcbOvermapSearchOptions</code>](#ccbovermapsearchoptions)，可选）— 配置选项表。
- **返回值**
    - 返回 键值表。

<!-- ccb-lua-function:CcbOvermapApi.snapshot -->
#### `ccb.services.overmap.snapshot(token)` {#ccbovermapapi-snapshot}

读取当前状态快照。

- **参数**
    - `token`（[<code>OvermapTileToken</code>](content.md#overmaptiletoken)）— 指定令牌。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbOvermapApi.tile_token -->
#### `ccb.services.overmap.tile_token(position)` {#ccbovermapapi-tile_token}

调用方格令牌。

- **参数**
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 坐标。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

### CcbRelocationApi

<!-- ccb-lua-class:CcbRelocationApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15364</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15364)

传送与迁移相关接口集合。

**函数与方法 (12):**

<!-- ccb-lua-function:CcbRelocationApi.clear_dimension -->
#### `ccb.services.relocation.clear_dimension(dimension)` {#ccbrelocationapi-clear_dimension}

移除或清除维度。

- **参数**
    - `dimension`（<code>string</code>）— 维度的名称或 ID。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbRelocationApi.item_at -->
#### `ccb.services.relocation.item_at(item, position)` {#ccbrelocationapi-item_at}

调用物品位置。

- **参数**
    - `item`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标物品或物品 ID。
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 坐标。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbRelocationApi.local_at -->
#### `ccb.services.relocation.local_at(position)` {#ccbrelocationapi-local_at}

调用局部位置。

- **参数**
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 坐标。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbRelocationApi.move -->
#### `ccb.services.relocation.move(entity, target, options)` {#ccbrelocationapi-move}

调用移动。

- **参数**
    - `entity`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 实体的临时句柄。
    - `target`（[<code>MapTileToken</code>](content.md#maptiletoken)）— 目标对象或位置。
    - `options`（[<code>CcbRelocationMoveOptions</code>](#ccbrelocationmoveoptions)，可选）— 配置选项表。
- **返回值**
    - 返回 [<code>CcbRelocationMoveResult</code>](#ccbrelocationmoveresult)。

<!-- ccb-lua-function:CcbRelocationApi.set_position -->
#### `ccb.services.relocation.set_position(creature, position)` {#ccbrelocationapi-set_position}

设置坐标。

- **参数**
    - `creature`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色或怪物的句柄。
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 坐标。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbRelocationApi.teleport_avatar -->
#### `ccb.services.relocation.teleport_avatar(avatar, position, options)` {#ccbrelocationapi-teleport_avatar}

调用teleport 主角。

- **参数**
    - `avatar`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 主角的临时句柄。
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 坐标。
    - `options`（[<code>CcbAvatarTeleportOptions</code>](#ccbavatarteleportoptions)，可选）— 配置选项表。
- **返回值**
    - 返回 [<code>CcbAvatarTeleportResult</code>](#ccbavatarteleportresult)。

<!-- ccb-lua-function:CcbRelocationApi.teleport_character -->
#### `ccb.services.relocation.teleport_character(character, position, options)` {#ccbrelocationapi-teleport_character}

调用teleport 角色。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 坐标。
    - `options`（[<code>CcbCharacterTeleportOptions</code>](services-characters.md#ccbcharacterteleportoptions)，可选）— 配置选项表。
- **返回值**
    - 返回 [<code>CcbCharacterTeleportResult</code>](services-characters.md#ccbcharacterteleportresult)。

<!-- ccb-lua-function:CcbRelocationApi.teleport_creature -->
#### `ccb.services.relocation.teleport_creature(creature, position, options)` {#ccbrelocationapi-teleport_creature}

调用teleport 生物。

- **参数**
    - `creature`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色或怪物的句柄。
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 坐标。
    - `options`（[<code>CcbAvatarTeleportOptions</code>](#ccbavatarteleportoptions)，可选）— 配置选项表。
- **返回值**
    - 返回 [<code>CcbCreatureTeleportResult</code>](services-combat.md#ccbcreatureteleportresult)。

<!-- ccb-lua-function:CcbRelocationApi.teleport_deceased_avatar -->
#### `ccb.services.relocation.teleport_deceased_avatar(position, options)` {#ccbrelocationapi-teleport_deceased_avatar}

调用teleport deceased 主角。

- **参数**
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 坐标。
    - `options`（[<code>CcbAvatarTeleportOptions</code>](#ccbavatarteleportoptions)，可选）— 配置选项表。
- **返回值**
    - 返回布尔值（`true` / `false`）。

<!-- ccb-lua-function:CcbRelocationApi.teleport_item -->
#### `ccb.services.relocation.teleport_item(item, position)` {#ccbrelocationapi-teleport_item}

调用teleport 物品。

- **参数**
    - `item`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标物品或物品 ID。
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 坐标。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbRelocationApi.travel_to_dimension -->
#### `ccb.services.relocation.travel_to_dimension(dimension, options)` {#ccbrelocationapi-travel_to_dimension}

调用travel 到维度。

- **参数**
    - `dimension`（<code>string</code>）— 维度的名称或 ID。
    - `options`（[<code>CcbRelocationDimensionTravelOptions</code>](#ccbrelocationdimensiontraveloptions)，可选）— 配置选项表。
- **返回值**
    - 返回 [<code>CcbRelocationDimensionTravelResult</code>](#ccbrelocationdimensiontravelresult)。

<!-- ccb-lua-function:CcbRelocationApi.travel_to_omt -->
#### `ccb.services.relocation.travel_to_omt(avatar, target, options)` {#ccbrelocationapi-travel_to_omt}

调用travel 到 omt。

- **参数**
    - `avatar`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 主角的临时句柄。
    - `target`（[<code>OvermapTileToken</code>](content.md#overmaptiletoken)）— 目标对象或位置。
    - `options`（[<code>CcbRelocationMoveOptions</code>](#ccbrelocationmoveoptions)，可选）— 配置选项表。
- **返回值**
    - 返回 [<code>CcbRelocationMoveResult</code>](#ccbrelocationmoveresult)。

### CcbVehiclesApi

<!-- ccb-lua-class:CcbVehiclesApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16708</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16708)

载具相关接口集合。

**函数与方法 (22):**

<!-- ccb-lua-function:CcbVehiclesApi.definition -->
#### `ccb.services.vehicles.definition(id)` {#ccbvehiclesapi-definition}

调用定义。

- **参数**
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 唯一 ID。
- **返回值**
    - 返回 [<code>CcbVehicleDefinitionSnapshot</code>](#ccbvehicledefinitionsnapshot)。

<!-- ccb-lua-function:CcbVehiclesApi.definitions -->
#### `ccb.services.vehicles.definitions(options)` {#ccbvehiclesapi-definitions}

调用定义。

- **参数**
    - `options`（[<code>CcbVehicleDefinitionQueryOptions</code>](#ccbvehicledefinitionqueryoptions)，可选）— 配置选项表。
- **返回值**
    - 返回 [<code>CcbVehicleDefinitionPage</code>](#ccbvehicledefinitionpage)。

<!-- ccb-lua-function:CcbVehiclesApi.destroy -->
#### `ccb.services.vehicles.destroy(vehicle)` {#ccbvehiclesapi-destroy}

调用`destroy`。

- **参数**
    - `vehicle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 载具句柄或 ID。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbVehiclesApi.fuels -->
#### `ccb.services.vehicles.fuels(vehicle)` {#ccbvehiclesapi-fuels}

调用`fuels`。

- **参数**
    - `vehicle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 载具句柄或 ID。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbVehiclesApi.get -->
#### `ccb.services.vehicles.get(vehicle)` {#ccbvehiclesapi-get}

调用读取。

- **参数**
    - `vehicle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 载具句柄或 ID。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbVehiclesApi.has_part_flag -->
#### `ccb.services.vehicles.has_part_flag(vehicle, flag, enabled)` {#ccbvehiclesapi-has_part_flag}

判断是否拥有部件标记。

- **参数**
    - `vehicle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 载具句柄或 ID。
    - `flag`（<code>string</code>）— 标志名。
    - `enabled`（<code>boolean</code>，可选）— 是否启用。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbVehiclesApi.is_player_controlling -->
#### `ccb.services.vehicles.is_player_controlling(vehicle)` {#ccbvehiclesapi-is_player_controlling}

检查是否处于玩家 controlling状态。

- **参数**
    - `vehicle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 载具句柄或 ID。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbVehiclesApi.loaded -->
#### `ccb.services.vehicles.loaded(options)` {#ccbvehiclesapi-loaded}

调用已加载。

- **参数**
    - `options`（[<code>CcbVehiclesLoadedOptions</code>](#ccbvehiclesloadedoptions)，可选）— 配置选项表。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbVehiclesApi.open_part_service -->
#### `ccb.services.vehicles.open_part_service(vehicle, mechanic, repair_multiplier, install_multiplier)` {#ccbvehiclesapi-open_part_service}

调用打开部件 service。

- **参数**
    - `vehicle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 载具句柄或 ID。
    - `mechanic`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— `mechanic`的临时句柄。
    - `repair_multiplier`（<code>number</code>，可选）— 修理倍率的数值。
    - `install_multiplier`（<code>number</code>，可选）— 安装倍率的数值。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbVehiclesApi.parts -->
#### `ccb.services.vehicles.parts(vehicle, options)` {#ccbvehiclesapi-parts}

调用部件。

- **参数**
    - `vehicle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 载具句柄或 ID。
    - `options`（[<code>CcbVehiclePartPageOptions</code>](#ccbvehiclepartpageoptions)，可选）— 配置选项表。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbVehiclesApi.prototype_value -->
#### `ccb.services.vehicles.prototype_value(id, post_cataclysm)` {#ccbvehiclesapi-prototype_value}

调用prototype 值。

- **参数**
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 唯一 ID。
    - `post_cataclysm`（<code>boolean</code>，可选）— 是否开启后置 cataclysm。
- **返回值**
    - 返回整数。

<!-- ccb-lua-function:CcbVehiclesApi.quote_full_repair -->
#### `ccb.services.vehicles.quote_full_repair(vehicle, mechanic, repair_multiplier)` {#ccbvehiclesapi-quote_full_repair}

调用询价 full 修理。

- **参数**
    - `vehicle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 载具句柄或 ID。
    - `mechanic`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— `mechanic`的临时句柄。
    - `repair_multiplier`（<code>number</code>，可选）— 修理倍率的数值。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbVehiclesApi.rename -->
#### `ccb.services.vehicles.rename(vehicle, name)` {#ccbvehiclesapi-rename}

调用重命名。

- **参数**
    - `vehicle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 载具句柄或 ID。
    - `name`（<code>string</code>）— 名称。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbVehiclesApi.set_cruise_velocity -->
#### `ccb.services.vehicles.set_cruise_velocity(vehicle, velocity)` {#ccbvehiclesapi-set_cruise_velocity}

设置`cruise_velocity`。

- **参数**
    - `vehicle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 载具句柄或 ID。
    - `velocity`（<code>integer</code>）— `velocity`的数值。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbVehiclesApi.set_owner -->
#### `ccb.services.vehicles.set_owner(vehicle, owner)` {#ccbvehiclesapi-set_owner}

设置所属方。

- **参数**
    - `vehicle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 载具句柄或 ID。
    - `owner`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 所属方的游戏 ID。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbVehiclesApi.set_part_enabled -->
#### `ccb.services.vehicles.set_part_enabled(vehicle, part, enabled)` {#ccbvehiclesapi-set_part_enabled}

设置部件已启用。

- **参数**
    - `vehicle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 载具句柄或 ID。
    - `part`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 部件的临时句柄。
    - `enabled`（<code>boolean</code>）— 是否启用。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbVehiclesApi.set_tracking -->
#### `ccb.services.vehicles.set_tracking(vehicle, enabled)` {#ccbvehiclesapi-set_tracking}

设置`tracking`。

- **参数**
    - `vehicle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 载具句柄或 ID。
    - `enabled`（<code>boolean</code>）— 是否启用。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbVehiclesApi.spawn -->
#### `ccb.services.vehicles.spawn(prototype, position, options)` {#ccbvehiclesapi-spawn}

调用生成。

- **参数**
    - `prototype`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— `prototype`的游戏 ID。
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 坐标。
    - `options`（[<code>CcbVehicleSpawnOptions</code>](#ccbvehiclespawnoptions)，可选）— 配置选项表。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbVehiclesApi.start_full_repair -->
#### `ccb.services.vehicles.start_full_repair(vehicle, mechanic, repair_multiplier)` {#ccbvehiclesapi-start_full_repair}

调用开始 full 修理。

- **参数**
    - `vehicle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 载具句柄或 ID。
    - `mechanic`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— `mechanic`的临时句柄。
    - `repair_multiplier`（<code>number</code>，可选）— 修理倍率的数值。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbVehiclesApi.stop -->
#### `ccb.services.vehicles.stop(vehicle, options)` {#ccbvehiclesapi-stop}

调用`stop`。

- **参数**
    - `vehicle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 载具句柄或 ID。
    - `options`（[<code>CcbVehicleStopOptions</code>](#ccbvehiclestopoptions)，可选）— 配置选项表。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbVehiclesApi.teleport -->
#### `ccb.services.vehicles.teleport(vehicle, destination, options)` {#ccbvehiclesapi-teleport}

调用`teleport`。

- **参数**
    - `vehicle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 载具句柄或 ID。
    - `destination`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 目标位置的地图坐标。
    - `options`（[<code>CcbVehicleTeleportOptions</code>](#ccbvehicleteleportoptions)，可选）— 配置选项表。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbVehiclesApi.value -->
#### `ccb.services.vehicles.value(vehicle, options)` {#ccbvehiclesapi-value}

调用值。

- **参数**
    - `vehicle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 载具句柄或 ID。
    - `options`（[<code>CcbVehicleValueOptions</code>](#ccbvehiclevalueoptions)，可选）— 配置选项表。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

### CcbWeatherApi

<!-- ccb-lua-class:CcbWeatherApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15630</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15630)

天气服务：查询当前天气与预报，或临时覆盖温度、光照、风力和天气类型。

**函数与方法 (21):**

<!-- ccb-lua-function:CcbWeatherApi.activate_lightning -->
#### `ccb.services.weather.activate_lightning()` {#ccbweatherapi-activate_lightning}

调用激活闪电。

- **参数**
    - 无需传参
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbWeatherApi.append_light_event -->
#### `ccb.services.weather.append_light_event(level, duration, key)` {#ccbweatherapi-append_light_event}

调用追加光照事件。

- **参数**
    - `level`（<code>integer</code>）— 等级的数值。
    - `duration`（[<code>TimeDuration</code>](entrypoint-and-core.md#timeduration)）— 持续时长（可用 `ccb.services.time.turns(...)` 生成）。
    - `key`（<code>string</code>，可选）— 键名。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbWeatherApi.clear_override -->
#### `ccb.services.weather.clear_override()` {#ccbweatherapi-clear_override}

移除或清除覆盖。

- **参数**
    - 无需传参
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbWeatherApi.clear_overrides -->
#### `ccb.services.weather.clear_overrides()` {#ccbweatherapi-clear_overrides}

移除或清除覆盖。

- **参数**
    - 无需传参
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbWeatherApi.clear_temperature_override -->
#### `ccb.services.weather.clear_temperature_override()` {#ccbweatherapi-clear_temperature_override}

移除或清除温度覆盖。

- **参数**
    - 无需传参
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbWeatherApi.current -->
#### `ccb.services.weather.current()` {#ccbweatherapi-current}

读取当前天气状态。

- **参数**
    - 无需传参
- **返回值**
    - 返回 `CcbResult`。
- **常见用法**（读取当前天气状态）

  ```lua
  local ccb = require("ccb")
  local weather = ccb.services.weather.current()
  if weather.ok then
      -- 读取 weather.value 里的天气详情
  end
  ```

<!-- ccb-lua-function:CcbWeatherApi.forecast -->
#### `ccb.services.weather.forecast(options)` {#ccbweatherapi-forecast}

调用预报。

- **参数**
    - `options`（[<code>CcbWeatherForecastOptions</code>](#ccbweatherforecastoptions)，可选）— 配置选项表。
- **返回值**
    - 返回 [<code>CcbWeatherForecastPage</code>](#ccbweatherforecastpage)。

<!-- ccb-lua-function:CcbWeatherApi.generator -->
#### `ccb.services.weather.generator()` {#ccbweatherapi-generator}

调用生成器。

- **参数**
    - 无需传参
- **返回值**
    - 返回 [<code>CcbWeatherGeneratorSnapshot</code>](#ccbweathergeneratorsnapshot)。

<!-- ccb-lua-function:CcbWeatherApi.limits -->
#### `ccb.services.weather.limits()` {#ccbweatherapi-limits}

调用上限。

- **参数**
    - 无需传参
- **返回值**
    - 返回 [<code>CcbWeatherLimits</code>](#ccbweatherlimits)。

<!-- ccb-lua-function:CcbWeatherApi.override_light -->
#### `ccb.services.weather.override_light(level, duration, key)` {#ccbweatherapi-override_light}

调用覆盖光照。

- **参数**
    - `level`（<code>integer</code>）— 等级的数值。
    - `duration`（[<code>TimeDuration</code>](entrypoint-and-core.md#timeduration)）— 持续时长（可用 `ccb.services.time.turns(...)` 生成）。
    - `key`（<code>string</code>，可选）— 键名。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbWeatherApi.refresh -->
#### `ccb.services.weather.refresh()` {#ccbweatherapi-refresh}

调用刷新。

- **参数**
    - 无需传参
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbWeatherApi.request_update -->
#### `ccb.services.weather.request_update()` {#ccbweatherapi-request_update}

调用请求更新。

- **参数**
    - 无需传参
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbWeatherApi.set_current_temperature -->
#### `ccb.services.weather.set_current_temperature(temperature)` {#ccbweatherapi-set_current_temperature}

设置当前温度。

- **参数**
    - `temperature`（[<code>UnitValue</code>](entrypoint-and-core.md#unitvalue)）— 指定温度。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbWeatherApi.set_humidity -->
#### `ccb.services.weather.set_humidity(humidity)` {#ccbweatherapi-set_humidity}

设置湿度。

- **参数**
    - `humidity`（<code>number</code>）— 湿度的数值。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbWeatherApi.set_override -->
#### `ccb.services.weather.set_override(id)` {#ccbweatherapi-set_override}

设置覆盖。

- **参数**
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 唯一 ID。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbWeatherApi.set_pressure -->
#### `ccb.services.weather.set_pressure(pressure)` {#ccbweatherapi-set_pressure}

设置压力。

- **参数**
    - `pressure`（<code>number</code>）— 压力的数值。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbWeatherApi.set_temperature_override -->
#### `ccb.services.weather.set_temperature_override(temperature)` {#ccbweatherapi-set_temperature_override}

设置温度覆盖。

- **参数**
    - `temperature`（[<code>UnitValue</code>](entrypoint-and-core.md#unitvalue)）— 指定温度。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbWeatherApi.set_wind -->
#### `ccb.services.weather.set_wind(options)` {#ccbweatherapi-set_wind}

设置风力。

- **参数**
    - `options`（[<code>CcbWeatherWindOptions</code>](#ccbweatherwindoptions)）— 配置选项表。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbWeatherApi.set_windpower -->
#### `ccb.services.weather.set_windpower(windpower)` {#ccbweatherapi-set_windpower}

设置风力。

- **参数**
    - `windpower`（<code>number</code>）— 风力的数值。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbWeatherApi.type -->
#### `ccb.services.weather.type(id)` {#ccbweatherapi-type}

调用类型。

- **参数**
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 唯一 ID。
- **返回值**
    - 返回 [<code>CcbWeatherTypeSnapshot</code>](#ccbweathertypesnapshot)。

<!-- ccb-lua-function:CcbWeatherApi.types -->
#### `ccb.services.weather.types(options)` {#ccbweatherapi-types}

调用类型。

- **参数**
    - `options`（[<code>CcbWeatherListOptions</code>](#ccbweatherlistoptions)，可选）— 配置选项表。
- **返回值**
    - 返回 [<code>CcbWeatherListPage</code>](#ccbweatherlistpage)。

### CcbZonesApi

<!-- ccb-lua-class:CcbZonesApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15830</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15830)

区域相关接口集合。

**函数与方法 (12):**

<!-- ccb-lua-function:CcbZonesApi.at -->
#### `ccb.services.zones.at(position, options)` {#ccbzonesapi-at}

调用位置。

- **参数**
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 坐标。
    - `options`（[<code>CcbZoneListOptions</code>](#ccbzonelistoptions)，可选）— 配置选项表。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbZonesApi.contains -->
#### `ccb.services.zones.contains(token, position)` {#ccbzonesapi-contains}

调用包含。

- **参数**
    - `token`（[<code>ZoneToken</code>](content.md#zonetoken)）— 指定令牌。
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 坐标。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbZonesApi.create -->
#### `ccb.services.zones.create(options)` {#ccbzonesapi-create}

调用创建。

- **参数**
    - `options`（[<code>CcbZoneCreateOptions</code>](#ccbzonecreateoptions)）— 配置选项表。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbZonesApi.get -->
#### `ccb.services.zones.get(token)` {#ccbzonesapi-get}

调用读取。

- **参数**
    - `token`（[<code>ZoneToken</code>](content.md#zonetoken)）— 指定令牌。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbZonesApi.list -->
#### `ccb.services.zones.list(options)` {#ccbzonesapi-list}

列出当前条目。

- **参数**
    - `options`（[<code>CcbZoneListOptions</code>](#ccbzonelistoptions)，可选）— 配置选项表。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbZonesApi.remove -->
#### `ccb.services.zones.remove(token)` {#ccbzonesapi-remove}

调用移除。

- **参数**
    - `token`（[<code>ZoneToken</code>](content.md#zonetoken)）— 指定令牌。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbZonesApi.rename -->
#### `ccb.services.zones.rename(token, name)` {#ccbzonesapi-rename}

调用重命名。

- **参数**
    - `token`（[<code>ZoneToken</code>](content.md#zonetoken)）— 指定令牌。
    - `name`（<code>string</code>）— 名称。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbZonesApi.set_enabled -->
#### `ccb.services.zones.set_enabled(token, enabled)` {#ccbzonesapi-set_enabled}

设置已启用。

- **参数**
    - `token`（[<code>ZoneToken</code>](content.md#zonetoken)）— 指定令牌。
    - `enabled`（<code>boolean</code>）— 是否启用。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbZonesApi.set_position -->
#### `ccb.services.zones.set_position(token, start, finish)` {#ccbzonesapi-set_position}

设置坐标。

- **参数**
    - `token`（[<code>ZoneToken</code>](content.md#zonetoken)）— 指定令牌。
    - `start`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 开始的地图坐标。
    - `finish`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 完成的地图坐标。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbZonesApi.set_temporary_disabled -->
#### `ccb.services.zones.set_temporary_disabled(token, disabled)` {#ccbzonesapi-set_temporary_disabled}

设置temporary 已禁用。

- **参数**
    - `token`（[<code>ZoneToken</code>](content.md#zonetoken)）— 指定令牌。
    - `disabled`（<code>boolean</code>）— 是否开启已禁用。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbZonesApi.type -->
#### `ccb.services.zones.type(id)` {#ccbzonesapi-type}

调用类型。

- **参数**
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 唯一 ID。
- **返回值**
    - 返回 [<code>CcbZoneTypeSnapshot</code>](#ccbzonetypesnapshot)。

<!-- ccb-lua-function:CcbZonesApi.types -->
#### `ccb.services.zones.types(options)` {#ccbzonesapi-types}

调用类型。

- **参数**
    - `options`（[<code>CcbZoneTypeListOptions</code>](#ccbzonetypelistoptions)，可选）— 配置选项表。
- **返回值**
    - 返回 [<code>CcbZoneTypePage</code>](#ccbzonetypepage)。

### CcbSpaceApi

<!-- ccb-lua-class:CcbSpaceApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:22312</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L22312)

轨道力学与地月空间计算服务：传播轨道、查月球星历、过境预报、转移规划、辐射与通视。

**函数与方法 (9):**

<!-- ccb-lua-function:CcbSpaceApi.line_of_sight -->
#### `ccb.services.space.line_of_sight(from, to)` {#ccbspaceapi-line_of_sight}

调用连线的视线。

- **参数**
    - `from`（[<code>CcbSpaceState</code>](#ccbspacestate)）— 指定起始。
    - `to`（[<code>CcbSpaceState</code>](#ccbspacestate)）— 指定到。
- **返回值**
    - 返回 [<code>CcbSpaceSightline</code>](#ccbspacesightline)。

<!-- ccb-lua-function:CcbSpaceApi.moon_ephemeris -->
#### `ccb.services.space.moon_ephemeris(time_s)` {#ccbspaceapi-moon_ephemeris}

计算指定时刻月球相对地球的位置与速度。

- **参数**
    - `time_s`（<code>number</code>）— 时刻（秒）。
- **返回值**
    - 返回 `CcbResult`（含月球星历数据）。

<!-- ccb-lua-function:CcbSpaceApi.next_pass -->
#### `ccb.services.space.next_pass(elements, site, begin_s, end_s, minimum_elevation_deg)` {#ccbspaceapi-next_pass}

调用下一个过境。

- **参数**
    - `elements`（[<code>CcbSpaceOrbit</code>](#ccbspaceorbit)）— 指定`elements`。
    - `site`（[<code>CcbSpaceObserver</code>](#ccbspaceobserver)）— 指定观测站。
    - `begin_s`（<code>number</code>）— 开始 s的数值。
    - `end_s`（<code>number</code>）— 结束 s的数值。
    - `minimum_elevation_deg`（<code>number</code>，可选）— 最小仰角角度的数值。
- **返回值**
    - 返回 `CcbSpacePass?` 对象。

<!-- ccb-lua-function:CcbSpaceApi.observe -->
#### `ccb.services.space.observe(target, site, minimum_elevation_deg)` {#ccbspaceapi-observe}

调用观测。

- **参数**
    - `target`（[<code>CcbSpaceState</code>](#ccbspacestate)）— 目标对象或位置。
    - `site`（[<code>CcbSpaceObserver</code>](#ccbspaceobserver)）— 指定观测站。
    - `minimum_elevation_deg`（<code>number</code>，可选）— 最小仰角角度的数值。
- **返回值**
    - 返回 [<code>CcbSpaceObservation</code>](#ccbspaceobservation)。

<!-- ccb-lua-function:CcbSpaceApi.plan_lunar_transfer -->
#### `ccb.services.space.plan_lunar_transfer(departure_s, earth_parking_altitude_km, lunar_parking_altitude_km)` {#ccbspaceapi-plan_lunar_transfer}

调用规划月球转移。

- **参数**
    - `departure_s`（<code>number</code>）— `departure_s`的数值。
    - `earth_parking_altitude_km`（<code>number</code>）— earth parking 高度 km的数值。
    - `lunar_parking_altitude_km`（<code>number</code>）— 月球 parking 高度 km的数值。
- **返回值**
    - 返回 [<code>CcbSpaceLunarTransfer</code>](#ccbspacelunartransfer)。

<!-- ccb-lua-function:CcbSpaceApi.propagate -->
#### `ccb.services.space.propagate(elements, time_s)` {#ccbspaceapi-propagate}

调用传播。

- **参数**
    - `elements`（[<code>CcbSpaceOrbit</code>](#ccbspaceorbit)）— 指定`elements`。
    - `time_s`（<code>number</code>）— 时间 s的数值。
- **返回值**
    - 返回 [<code>CcbSpaceOrbitalState</code>](#ccbspaceorbitalstate)。

<!-- ccb-lua-function:CcbSpaceApi.radiation -->
#### `ccb.services.space.radiation(target, options)` {#ccbspaceapi-radiation}

调用辐射。

- **参数**
    - `target`（[<code>CcbSpaceState</code>](#ccbspacestate)）— 目标对象或位置。
    - `options`（[<code>CcbSpaceRadiationOptions</code>](#ccbspaceradiationoptions)，可选）— 配置选项表。
- **返回值**
    - 返回 [<code>CcbSpaceRadiationSample</code>](#ccbspaceradiationsample)。

<!-- ccb-lua-function:CcbSpaceApi.recenter -->
#### `ccb.services.space.recenter(target, center)` {#ccbspaceapi-recenter}

调用重设中心。

- **参数**
    - `target`（[<code>CcbSpaceState</code>](#ccbspacestate)）— 目标对象或位置。
    - `center`（<code>CcbSpaceBody</code>）— 中心点坐标。
- **返回值**
    - 返回 [<code>CcbSpaceState</code>](#ccbspacestate)。

<!-- ccb-lua-function:CcbSpaceApi.sunlit -->
#### `ccb.services.space.sunlit(target, direction_to_sun)` {#ccbspaceapi-sunlit}

调用受日照。

- **参数**
    - `target`（[<code>CcbSpaceState</code>](#ccbspacestate)）— 目标对象或位置。
    - `direction_to_sun`（[<code>CcbSpaceVector</code>](#ccbspacevector)）— 指定方向到 sun。
- **返回值**
    - 返回布尔值（`true` / `false`）。

### CcbEnvironmentModelsApi

<!-- ccb-lua-class:CcbEnvironmentModelsApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:22212</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L22212)

环境模型相关接口集合。

**函数与方法 (3):**

<!-- ccb-lua-function:CcbEnvironmentModelsApi.ionosphere -->
#### `ccb.services.environment_models.ionosphere(altitude_km, solar_elevation_deg)` {#ccbenvironmentmodelsapi-ionosphere}

调用`ionosphere`。

- **参数**
    - `altitude_km`（<code>number</code>）— 高度 km的数值。
    - `solar_elevation_deg`（<code>number</code>）— solar 仰角角度的数值。
- **返回值**
    - 返回 [<code>CcbIonosphereSample</code>](#ccbionospheresample)。

<!-- ccb-lua-function:CcbEnvironmentModelsApi.near_earth_orbit -->
#### `ccb.services.environment_models.near_earth_orbit(elements, elapsed_s)` {#ccbenvironmentmodelsapi-near_earth_orbit}

调用`near_earth_orbit`。

- **参数**
    - `elements`（[<code>CcbNearEarthOrbitElements</code>](#ccbnearearthorbitelements)）— 指定`elements`。
    - `elapsed_s`（<code>number</code>）— 已过 s的数值。
- **返回值**
    - 返回 [<code>CcbNearEarthOrbitState</code>](#ccbnearearthorbitstate)。

<!-- ccb-lua-function:CcbEnvironmentModelsApi.troposphere -->
#### `ccb.services.environment_models.troposphere(altitude_m, reference)` {#ccbenvironmentmodelsapi-troposphere}

调用`troposphere`。

- **参数**
    - `altitude_m`（<code>number</code>）— 高度 m的数值。
    - `reference`（[<code>CcbTroposphereReference</code>](#ccbtropospherereference)，可选）— 指定`reference`。
- **返回值**
    - 返回 [<code>CcbTroposphereSample</code>](#ccbtropospheresample)。

### CcbCoordsApi

<!-- ccb-lua-class:CcbCoordsApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:71</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L71)

坐标相关接口集合。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>max_range_points</code> | <code>integer</code> | 最大范围点列表的数值。 |

**函数与方法 (45):**

<!-- ccb-lua-function:CcbCoordsApi.box -->
#### `ccb.services.coords.box(from, to, max_points)` {#ccbcoordsapi-box}

调用矩形区域。

- **参数**
    - `from`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 起始的地图坐标。
    - `to`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 到的地图坐标。
    - `max_points`（<code>integer</code>）— 最大点列表的数值。
- **返回值**
    - 返回 列表（数组）。

<!-- ccb-lua-function:CcbCoordsApi.kinds -->
#### `ccb.services.coords.kinds()` {#ccbcoordsapi-kinds}

调用类型列表。

- **参数**
    - 无需传参
- **返回值**
    - 返回 列表（数组）。

<!-- ccb-lua-function:CcbCoordsApi.line -->
#### `ccb.services.coords.line(from, to, max_points)` {#ccbcoordsapi-line}

调用连线。

- **参数**
    - `from`（<code>PointCoord|TripointCoord</code>）— 起始的地图坐标。
    - `to`（<code>PointCoord|TripointCoord</code>）— 到的地图坐标。
    - `max_points`（<code>integer</code>）— 最大点列表的数值。
- **返回值**
    - 返回 列表（数组）。

<!-- ccb-lua-function:CcbCoordsApi.point -->
#### `ccb.services.coords.point(origin, scale, x, y)` {#ccbcoordsapi-point}

调用点。

- **参数**
    - `origin`（<code>string</code>）— 起点坐标。
    - `scale`（<code>string</code>）— 比例尺的名称或 ID。
    - `x`（<code>integer</code>）— 横坐标 X的数值。
    - `y`（<code>integer</code>）— 纵坐标 Y的数值。
- **返回值**
    - 返回 [<code>PointCoord</code>](entrypoint-and-core.md#pointcoord)。

<!-- ccb-lua-function:CcbCoordsApi.point_abs_ms -->
#### `ccb.services.coords.point_abs_ms(x, y)` {#ccbcoordsapi-point_abs_ms}

调用点绝对 ms。

- **参数**
    - `x`（<code>integer</code>）— 横坐标 X的数值。
    - `y`（<code>integer</code>）— 纵坐标 Y的数值。
- **返回值**
    - 返回 [<code>PointCoord</code>](entrypoint-and-core.md#pointcoord)。

<!-- ccb-lua-function:CcbCoordsApi.point_abs_om -->
#### `ccb.services.coords.point_abs_om(x, y)` {#ccbcoordsapi-point_abs_om}

调用点绝对 om。

- **参数**
    - `x`（<code>integer</code>）— 横坐标 X的数值。
    - `y`（<code>integer</code>）— 纵坐标 Y的数值。
- **返回值**
    - 返回 [<code>PointCoord</code>](entrypoint-and-core.md#pointcoord)。

<!-- ccb-lua-function:CcbCoordsApi.point_abs_omt -->
#### `ccb.services.coords.point_abs_omt(x, y)` {#ccbcoordsapi-point_abs_omt}

调用点绝对 omt。

- **参数**
    - `x`（<code>integer</code>）— 横坐标 X的数值。
    - `y`（<code>integer</code>）— 纵坐标 Y的数值。
- **返回值**
    - 返回 [<code>PointCoord</code>](entrypoint-and-core.md#pointcoord)。

<!-- ccb-lua-function:CcbCoordsApi.point_abs_seg -->
#### `ccb.services.coords.point_abs_seg(x, y)` {#ccbcoordsapi-point_abs_seg}

调用点绝对 seg。

- **参数**
    - `x`（<code>integer</code>）— 横坐标 X的数值。
    - `y`（<code>integer</code>）— 纵坐标 Y的数值。
- **返回值**
    - 返回 [<code>PointCoord</code>](entrypoint-and-core.md#pointcoord)。

<!-- ccb-lua-function:CcbCoordsApi.point_abs_sm -->
#### `ccb.services.coords.point_abs_sm(x, y)` {#ccbcoordsapi-point_abs_sm}

调用点绝对 sm。

- **参数**
    - `x`（<code>integer</code>）— 横坐标 X的数值。
    - `y`（<code>integer</code>）— 纵坐标 Y的数值。
- **返回值**
    - 返回 [<code>PointCoord</code>](entrypoint-and-core.md#pointcoord)。

<!-- ccb-lua-function:CcbCoordsApi.point_bub_ms -->
#### `ccb.services.coords.point_bub_ms(x, y)` {#ccbcoordsapi-point_bub_ms}

调用点 bub ms。

- **参数**
    - `x`（<code>integer</code>）— 横坐标 X的数值。
    - `y`（<code>integer</code>）— 纵坐标 Y的数值。
- **返回值**
    - 返回 [<code>PointCoord</code>](entrypoint-and-core.md#pointcoord)。

<!-- ccb-lua-function:CcbCoordsApi.point_bub_sm -->
#### `ccb.services.coords.point_bub_sm(x, y)` {#ccbcoordsapi-point_bub_sm}

调用点 bub sm。

- **参数**
    - `x`（<code>integer</code>）— 横坐标 X的数值。
    - `y`（<code>integer</code>）— 纵坐标 Y的数值。
- **返回值**
    - 返回 [<code>PointCoord</code>](entrypoint-and-core.md#pointcoord)。

<!-- ccb-lua-function:CcbCoordsApi.point_om_ms -->
#### `ccb.services.coords.point_om_ms(x, y)` {#ccbcoordsapi-point_om_ms}

调用点 om ms。

- **参数**
    - `x`（<code>integer</code>）— 横坐标 X的数值。
    - `y`（<code>integer</code>）— 纵坐标 Y的数值。
- **返回值**
    - 返回 [<code>PointCoord</code>](entrypoint-and-core.md#pointcoord)。

<!-- ccb-lua-function:CcbCoordsApi.point_om_omt -->
#### `ccb.services.coords.point_om_omt(x, y)` {#ccbcoordsapi-point_om_omt}

调用点 om omt。

- **参数**
    - `x`（<code>integer</code>）— 横坐标 X的数值。
    - `y`（<code>integer</code>）— 纵坐标 Y的数值。
- **返回值**
    - 返回 [<code>PointCoord</code>](entrypoint-and-core.md#pointcoord)。

<!-- ccb-lua-function:CcbCoordsApi.point_om_sm -->
#### `ccb.services.coords.point_om_sm(x, y)` {#ccbcoordsapi-point_om_sm}

调用点 om sm。

- **参数**
    - `x`（<code>integer</code>）— 横坐标 X的数值。
    - `y`（<code>integer</code>）— 纵坐标 Y的数值。
- **返回值**
    - 返回 [<code>PointCoord</code>](entrypoint-and-core.md#pointcoord)。

<!-- ccb-lua-function:CcbCoordsApi.point_omt_ms -->
#### `ccb.services.coords.point_omt_ms(x, y)` {#ccbcoordsapi-point_omt_ms}

调用点 omt ms。

- **参数**
    - `x`（<code>integer</code>）— 横坐标 X的数值。
    - `y`（<code>integer</code>）— 纵坐标 Y的数值。
- **返回值**
    - 返回 [<code>PointCoord</code>](entrypoint-and-core.md#pointcoord)。

<!-- ccb-lua-function:CcbCoordsApi.point_omt_sm -->
#### `ccb.services.coords.point_omt_sm(x, y)` {#ccbcoordsapi-point_omt_sm}

调用点 omt sm。

- **参数**
    - `x`（<code>integer</code>）— 横坐标 X的数值。
    - `y`（<code>integer</code>）— 纵坐标 Y的数值。
- **返回值**
    - 返回 [<code>PointCoord</code>](entrypoint-and-core.md#pointcoord)。

<!-- ccb-lua-function:CcbCoordsApi.point_rel_ms -->
#### `ccb.services.coords.point_rel_ms(x, y)` {#ccbcoordsapi-point_rel_ms}

调用点 rel ms。

- **参数**
    - `x`（<code>integer</code>）— 横坐标 X的数值。
    - `y`（<code>integer</code>）— 纵坐标 Y的数值。
- **返回值**
    - 返回 [<code>PointCoord</code>](entrypoint-and-core.md#pointcoord)。

<!-- ccb-lua-function:CcbCoordsApi.point_rel_om -->
#### `ccb.services.coords.point_rel_om(x, y)` {#ccbcoordsapi-point_rel_om}

调用点 rel om。

- **参数**
    - `x`（<code>integer</code>）— 横坐标 X的数值。
    - `y`（<code>integer</code>）— 纵坐标 Y的数值。
- **返回值**
    - 返回 [<code>PointCoord</code>](entrypoint-and-core.md#pointcoord)。

<!-- ccb-lua-function:CcbCoordsApi.point_rel_omt -->
#### `ccb.services.coords.point_rel_omt(x, y)` {#ccbcoordsapi-point_rel_omt}

调用点 rel omt。

- **参数**
    - `x`（<code>integer</code>）— 横坐标 X的数值。
    - `y`（<code>integer</code>）— 纵坐标 Y的数值。
- **返回值**
    - 返回 [<code>PointCoord</code>](entrypoint-and-core.md#pointcoord)。

<!-- ccb-lua-function:CcbCoordsApi.point_rel_seg -->
#### `ccb.services.coords.point_rel_seg(x, y)` {#ccbcoordsapi-point_rel_seg}

调用点 rel seg。

- **参数**
    - `x`（<code>integer</code>）— 横坐标 X的数值。
    - `y`（<code>integer</code>）— 纵坐标 Y的数值。
- **返回值**
    - 返回 [<code>PointCoord</code>](entrypoint-and-core.md#pointcoord)。

<!-- ccb-lua-function:CcbCoordsApi.point_rel_sm -->
#### `ccb.services.coords.point_rel_sm(x, y)` {#ccbcoordsapi-point_rel_sm}

调用点 rel sm。

- **参数**
    - `x`（<code>integer</code>）— 横坐标 X的数值。
    - `y`（<code>integer</code>）— 纵坐标 Y的数值。
- **返回值**
    - 返回 [<code>PointCoord</code>](entrypoint-and-core.md#pointcoord)。

<!-- ccb-lua-function:CcbCoordsApi.point_sm_ms -->
#### `ccb.services.coords.point_sm_ms(x, y)` {#ccbcoordsapi-point_sm_ms}

调用点 sm ms。

- **参数**
    - `x`（<code>integer</code>）— 横坐标 X的数值。
    - `y`（<code>integer</code>）— 纵坐标 Y的数值。
- **返回值**
    - 返回 [<code>PointCoord</code>](entrypoint-and-core.md#pointcoord)。

<!-- ccb-lua-function:CcbCoordsApi.project_combine -->
#### `ccb.services.coords.project_combine(coarse, remainder)` {#ccbcoordsapi-project_combine}

调用投影合并。

- **参数**
    - `coarse`（<code>PointCoord|TripointCoord</code>）— `coarse`的地图坐标。
    - `remainder`（<code>PointCoord|TripointCoord</code>）— `remainder`的地图坐标。
- **返回值**
    - 返回 枚举取值。

<!-- ccb-lua-function:CcbCoordsApi.project_remain -->
#### `ccb.services.coords.project_remain(value, scale)` {#ccbcoordsapi-project_remain}

调用投影余数。

- **参数**
    - `value`（<code>PointCoord|TripointCoord</code>）— 要写入的值。
    - `scale`（<code>string</code>）— 比例尺的名称或 ID。
- **返回值**
    - 返回 枚举取值。

<!-- ccb-lua-function:CcbCoordsApi.project_to -->
#### `ccb.services.coords.project_to(value, scale)` {#ccbcoordsapi-project_to}

调用投影到。

- **参数**
    - `value`（<code>PointCoord|TripointCoord</code>）— 要写入的值。
    - `scale`（<code>string</code>）— 比例尺的名称或 ID。
- **返回值**
    - 返回 枚举取值。

<!-- ccb-lua-function:CcbCoordsApi.rectangle -->
#### `ccb.services.coords.rectangle(from, to, max_points)` {#ccbcoordsapi-rectangle}

调用`rectangle`。

- **参数**
    - `from`（[<code>PointCoord</code>](entrypoint-and-core.md#pointcoord)）— 起始的地图坐标。
    - `to`（[<code>PointCoord</code>](entrypoint-and-core.md#pointcoord)）— 到的地图坐标。
    - `max_points`（<code>integer</code>）— 最大点列表的数值。
- **返回值**
    - 返回 列表（数组）。

<!-- ccb-lua-function:CcbCoordsApi.tripoint -->
#### `ccb.services.coords.tripoint(origin, scale, x, y, z)` {#ccbcoordsapi-tripoint}

调用三维坐标。

- **参数**
    - `origin`（<code>string</code>）— 起点坐标。
    - `scale`（<code>string</code>）— 比例尺的名称或 ID。
    - `x`（<code>integer</code>）— 横坐标 X的数值。
    - `y`（<code>integer</code>）— 纵坐标 Y的数值。
    - `z`（<code>integer</code>）— 楼层 Z的数值。
- **返回值**
    - 返回 [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)。

<!-- ccb-lua-function:CcbCoordsApi.tripoint_abs_ms -->
#### `ccb.services.coords.tripoint_abs_ms(x, y, z)` {#ccbcoordsapi-tripoint_abs_ms}

调用三维坐标绝对 ms。

- **参数**
    - `x`（<code>integer</code>）— 横坐标 X的数值。
    - `y`（<code>integer</code>）— 纵坐标 Y的数值。
    - `z`（<code>integer</code>）— 楼层 Z的数值。
- **返回值**
    - 返回 [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)。

<!-- ccb-lua-function:CcbCoordsApi.tripoint_abs_om -->
#### `ccb.services.coords.tripoint_abs_om(x, y, z)` {#ccbcoordsapi-tripoint_abs_om}

调用三维坐标绝对 om。

- **参数**
    - `x`（<code>integer</code>）— 横坐标 X的数值。
    - `y`（<code>integer</code>）— 纵坐标 Y的数值。
    - `z`（<code>integer</code>）— 楼层 Z的数值。
- **返回值**
    - 返回 [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)。

<!-- ccb-lua-function:CcbCoordsApi.tripoint_abs_omt -->
#### `ccb.services.coords.tripoint_abs_omt(x, y, z)` {#ccbcoordsapi-tripoint_abs_omt}

调用三维坐标绝对 omt。

- **参数**
    - `x`（<code>integer</code>）— 横坐标 X的数值。
    - `y`（<code>integer</code>）— 纵坐标 Y的数值。
    - `z`（<code>integer</code>）— 楼层 Z的数值。
- **返回值**
    - 返回 [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)。

<!-- ccb-lua-function:CcbCoordsApi.tripoint_abs_seg -->
#### `ccb.services.coords.tripoint_abs_seg(x, y, z)` {#ccbcoordsapi-tripoint_abs_seg}

调用三维坐标绝对 seg。

- **参数**
    - `x`（<code>integer</code>）— 横坐标 X的数值。
    - `y`（<code>integer</code>）— 纵坐标 Y的数值。
    - `z`（<code>integer</code>）— 楼层 Z的数值。
- **返回值**
    - 返回 [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)。

<!-- ccb-lua-function:CcbCoordsApi.tripoint_abs_sm -->
#### `ccb.services.coords.tripoint_abs_sm(x, y, z)` {#ccbcoordsapi-tripoint_abs_sm}

调用三维坐标绝对 sm。

- **参数**
    - `x`（<code>integer</code>）— 横坐标 X的数值。
    - `y`（<code>integer</code>）— 纵坐标 Y的数值。
    - `z`（<code>integer</code>）— 楼层 Z的数值。
- **返回值**
    - 返回 [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)。

<!-- ccb-lua-function:CcbCoordsApi.tripoint_bub_ms -->
#### `ccb.services.coords.tripoint_bub_ms(x, y, z)` {#ccbcoordsapi-tripoint_bub_ms}

调用三维坐标 bub ms。

- **参数**
    - `x`（<code>integer</code>）— 横坐标 X的数值。
    - `y`（<code>integer</code>）— 纵坐标 Y的数值。
    - `z`（<code>integer</code>）— 楼层 Z的数值。
- **返回值**
    - 返回 [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)。

<!-- ccb-lua-function:CcbCoordsApi.tripoint_bub_sm -->
#### `ccb.services.coords.tripoint_bub_sm(x, y, z)` {#ccbcoordsapi-tripoint_bub_sm}

调用三维坐标 bub sm。

- **参数**
    - `x`（<code>integer</code>）— 横坐标 X的数值。
    - `y`（<code>integer</code>）— 纵坐标 Y的数值。
    - `z`（<code>integer</code>）— 楼层 Z的数值。
- **返回值**
    - 返回 [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)。

<!-- ccb-lua-function:CcbCoordsApi.tripoint_om_ms -->
#### `ccb.services.coords.tripoint_om_ms(x, y, z)` {#ccbcoordsapi-tripoint_om_ms}

调用三维坐标 om ms。

- **参数**
    - `x`（<code>integer</code>）— 横坐标 X的数值。
    - `y`（<code>integer</code>）— 纵坐标 Y的数值。
    - `z`（<code>integer</code>）— 楼层 Z的数值。
- **返回值**
    - 返回 [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)。

<!-- ccb-lua-function:CcbCoordsApi.tripoint_om_omt -->
#### `ccb.services.coords.tripoint_om_omt(x, y, z)` {#ccbcoordsapi-tripoint_om_omt}

调用三维坐标 om omt。

- **参数**
    - `x`（<code>integer</code>）— 横坐标 X的数值。
    - `y`（<code>integer</code>）— 纵坐标 Y的数值。
    - `z`（<code>integer</code>）— 楼层 Z的数值。
- **返回值**
    - 返回 [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)。

<!-- ccb-lua-function:CcbCoordsApi.tripoint_om_sm -->
#### `ccb.services.coords.tripoint_om_sm(x, y, z)` {#ccbcoordsapi-tripoint_om_sm}

调用三维坐标 om sm。

- **参数**
    - `x`（<code>integer</code>）— 横坐标 X的数值。
    - `y`（<code>integer</code>）— 纵坐标 Y的数值。
    - `z`（<code>integer</code>）— 楼层 Z的数值。
- **返回值**
    - 返回 [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)。

<!-- ccb-lua-function:CcbCoordsApi.tripoint_omt_ms -->
#### `ccb.services.coords.tripoint_omt_ms(x, y, z)` {#ccbcoordsapi-tripoint_omt_ms}

调用三维坐标 omt ms。

- **参数**
    - `x`（<code>integer</code>）— 横坐标 X的数值。
    - `y`（<code>integer</code>）— 纵坐标 Y的数值。
    - `z`（<code>integer</code>）— 楼层 Z的数值。
- **返回值**
    - 返回 [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)。

<!-- ccb-lua-function:CcbCoordsApi.tripoint_omt_sm -->
#### `ccb.services.coords.tripoint_omt_sm(x, y, z)` {#ccbcoordsapi-tripoint_omt_sm}

调用三维坐标 omt sm。

- **参数**
    - `x`（<code>integer</code>）— 横坐标 X的数值。
    - `y`（<code>integer</code>）— 纵坐标 Y的数值。
    - `z`（<code>integer</code>）— 楼层 Z的数值。
- **返回值**
    - 返回 [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)。

<!-- ccb-lua-function:CcbCoordsApi.tripoint_rel_ms -->
#### `ccb.services.coords.tripoint_rel_ms(x, y, z)` {#ccbcoordsapi-tripoint_rel_ms}

调用三维坐标 rel ms。

- **参数**
    - `x`（<code>integer</code>）— 横坐标 X的数值。
    - `y`（<code>integer</code>）— 纵坐标 Y的数值。
    - `z`（<code>integer</code>）— 楼层 Z的数值。
- **返回值**
    - 返回 [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)。

<!-- ccb-lua-function:CcbCoordsApi.tripoint_rel_om -->
#### `ccb.services.coords.tripoint_rel_om(x, y, z)` {#ccbcoordsapi-tripoint_rel_om}

调用三维坐标 rel om。

- **参数**
    - `x`（<code>integer</code>）— 横坐标 X的数值。
    - `y`（<code>integer</code>）— 纵坐标 Y的数值。
    - `z`（<code>integer</code>）— 楼层 Z的数值。
- **返回值**
    - 返回 [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)。

<!-- ccb-lua-function:CcbCoordsApi.tripoint_rel_omt -->
#### `ccb.services.coords.tripoint_rel_omt(x, y, z)` {#ccbcoordsapi-tripoint_rel_omt}

调用三维坐标 rel omt。

- **参数**
    - `x`（<code>integer</code>）— 横坐标 X的数值。
    - `y`（<code>integer</code>）— 纵坐标 Y的数值。
    - `z`（<code>integer</code>）— 楼层 Z的数值。
- **返回值**
    - 返回 [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)。

<!-- ccb-lua-function:CcbCoordsApi.tripoint_rel_seg -->
#### `ccb.services.coords.tripoint_rel_seg(x, y, z)` {#ccbcoordsapi-tripoint_rel_seg}

调用三维坐标 rel seg。

- **参数**
    - `x`（<code>integer</code>）— 横坐标 X的数值。
    - `y`（<code>integer</code>）— 纵坐标 Y的数值。
    - `z`（<code>integer</code>）— 楼层 Z的数值。
- **返回值**
    - 返回 [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)。

<!-- ccb-lua-function:CcbCoordsApi.tripoint_rel_sm -->
#### `ccb.services.coords.tripoint_rel_sm(x, y, z)` {#ccbcoordsapi-tripoint_rel_sm}

调用三维坐标 rel sm。

- **参数**
    - `x`（<code>integer</code>）— 横坐标 X的数值。
    - `y`（<code>integer</code>）— 纵坐标 Y的数值。
    - `z`（<code>integer</code>）— 楼层 Z的数值。
- **返回值**
    - 返回 [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)。

<!-- ccb-lua-function:CcbCoordsApi.tripoint_sm_ms -->
#### `ccb.services.coords.tripoint_sm_ms(x, y, z)` {#ccbcoordsapi-tripoint_sm_ms}

调用三维坐标 sm ms。

- **参数**
    - `x`（<code>integer</code>）— 横坐标 X的数值。
    - `y`（<code>integer</code>）— 纵坐标 Y的数值。
    - `z`（<code>integer</code>）— 楼层 Z的数值。
- **返回值**
    - 返回 [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)。

### CcbAvatarTeleportOptions

<!-- ccb-lua-class:CcbAvatarTeleportOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15347</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15347)

配置ccb 主角 teleport时传入的选项表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>force?</code> | <code>boolean</code> | 是否开启强制。 |
| <code>force_safe?</code> | <code>boolean</code> | 是否开启强制安全。 |

### CcbAvatarTeleportResult

<!-- ccb-lua-class:CcbAvatarTeleportResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15359</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15359) · **继承:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

ccb 主角 teleport的返回结果表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>value?</code> | [<code>CcbAvatarTeleportValue</code>](#ccbavatarteleportvalue) | 操作成功时返回的具体结果数据。 |
| <code>error?</code> | [<code>CcbPlatformResultError</code>](entrypoint-and-core.md#ccbplatformresulterror) | 操作失败时的错误信息表（含 `code` 和 `message`）。 |

### CcbAvatarTeleportValue

<!-- ccb-lua-class:CcbAvatarTeleportValue -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15351</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15351)

用于描述主角 teleport 值的平台接口或数据结构。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>accepted</code> | <code>boolean</code> | 是否开启接受的。 |
| <code>changed</code> | <code>boolean</code> | 是否开启变更。 |
| <code>scope</code> | <code>&#x27;avatar&#x27;</code> | 对应作用域的配置项。 |
| <code>handle</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | 目标对象的临时句柄。 |
| <code>position</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | 坐标。 |
| <code>overmap_terrain</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | 大地图地形的地图坐标。 |

### CcbColorGradingMask

<!-- ccb-lua-class:CcbColorGradingMask -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17402</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17402)

用于描述颜色分级遮罩的平台接口或数据结构。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>color?</code> | <code>string&#124;integer[]</code> | 显示颜色名。 |
| <code>intensity?</code> | <code>number</code> | 强度的数值。 |
| <code>opacity?</code> | <code>number</code> | `opacity`的数值。 |

### CcbEnvironmentModelVector

<!-- ccb-lua-class:CcbEnvironmentModelVector -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:22201</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L22201)

用于描述环境 model 向量的平台接口或数据结构。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>x</code> | <code>number</code> | 横坐标。 |
| <code>y</code> | <code>number</code> | 纵坐标。 |
| <code>z</code> | <code>number</code> | 楼层/高度坐标（地表为 `0`，负数为地下）。 |

### CcbIonosphereSample

<!-- ccb-lua-class:CcbIonosphereSample -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:22175</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L22175)

用于描述ionosphere 抽样的平台接口或数据结构。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>d_electrons_m3</code> | <code>number</code> | `d_electrons_m3`的数值。 |
| <code>e_electrons_m3</code> | <code>number</code> | `e_electrons_m3`的数值。 |
| <code>f_electrons_m3</code> | <code>number</code> | `f_electrons_m3`的数值。 |
| <code>total_electrons_m3</code> | <code>number</code> | 总数 electrons m3的数值。 |
| <code>plasma_frequency_hz</code> | <code>number</code> | plasma 频率 hz的数值。 |

### CcbMapColorGradingMask

<!-- ccb-lua-class:CcbMapColorGradingMask -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4618</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4618)

用于描述地图颜色分级遮罩的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>color?</code> | <code>string&#124;integer[]</code> | 显示颜色名。 |
| <code>intensity?</code> | <code>number</code> | 强度的数值。 |

### CcbMapSnapshotOptions

<!-- ccb-lua-class:CcbMapSnapshotOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:557</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L557)

配置ccb 地图快照时传入的选项表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>field_limit?</code> | <code>integer</code> | 最多返回的场地效果条数。 |
| <code>signage_limit?</code> | <code>integer</code> | signage 上限（数值）。 |

### CcbMapTileChanges

<!-- ccb-lua-class:CcbMapTileChanges -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:547</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L547)

用于描述地图方格变更内容的平台接口或数据结构。

**字段 (8):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>terrain?</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 地形的游戏 ID。 |
| <code>furniture?</code> | <code>GameId&#124;table&lt;string, boolean&#124;GameId&gt;</code> | 对应家具的配置项。 |
| <code>furniture_clear?</code> | <code>boolean</code> | 是否开启家具清除。 |
| <code>trap?</code> | <code>GameId&#124;table&lt;string, boolean&#124;GameId&gt;</code> | 对应陷阱的配置项。 |
| <code>trap_clear?</code> | <code>boolean</code> | 是否开启陷阱清除。 |
| <code>field?</code> | <code>CcbMapTileFieldChange&#124;CcbMapTileFieldChange[]</code> | 场列表。 |
| <code>fields?</code> | <code>CcbMapTileFieldChange&#124;CcbMapTileFieldChange[]</code> | 场列表。 |
| <code>remove_field?</code> | <code>GameId&#124;GameId[]</code> | 移除场列表。 |

### CcbMapTileFieldChange

<!-- ccb-lua-class:CcbMapTileFieldChange -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:540</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L540)

用于描述地图方格场变更的平台接口或数据结构。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 唯一标识 ID。 |
| <code>intensity?</code> | <code>integer</code> | 强度的数值。 |
| <code>age?</code> | [<code>TimeDuration</code>](entrypoint-and-core.md#timeduration) | 年龄的持续时长。 |
| <code>hit_player?</code> | <code>boolean</code> | 是否开启命中玩家。 |
| <code>remove?</code> | <code>boolean</code> | 是否开启移除。 |

### CcbMapTileSnapshot

<!-- ccb-lua-class:CcbMapTileSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:524</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L524)

ccb 地图方格的只读状态快照。

**字段 (14):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>position</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | 坐标。 |
| <code>terrain</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 地形的游戏 ID。 |
| <code>terrain_name</code> | <code>string</code> | 地形名称。 |
| <code>furniture?</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 家具的游戏 ID。 |
| <code>furniture_name?</code> | <code>string</code> | 家具名称。 |
| <code>trap?</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 陷阱的游戏 ID。 |
| <code>trap_name?</code> | <code>string</code> | 陷阱名称。 |
| <code>trap_benign?</code> | <code>boolean</code> | 是否开启陷阱 benign。 |
| <code>fields</code> | <code>table&lt;string, any&gt;</code> | 场键值表。 |
| <code>signage</code> | <code>string</code> | `signage`的名称或 ID。 |
| <code>signage_truncated</code> | <code>boolean</code> | 是否开启signage 已截断。 |
| <code>vehicle_part</code> | <code>table&lt;string, any&gt;</code> | 载具部件键值表。 |
| <code>item_count</code> | <code>integer</code> | 物品数量（数值）。 |
| <code>revision</code> | <code>integer</code> | 版本号的数值。 |

### CcbMapgenApplyOptions

<!-- ccb-lua-class:CcbMapgenApplyOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:13892</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13892)

配置ccb 地图生成应用时传入的选项表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>cancel_on_collision?</code> | <code>true</code> | 对应取消在 collision的配置项。 |

### CcbMapgenRunOptions

<!-- ccb-lua-class:CcbMapgenRunOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14003</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14003)

配置ccb 地图生成运行时传入的选项表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>mission?</code> | [<code>MissionToken</code>](services-npcs.md#missiontoken) | 对应任务的配置项。 |
| <code>mission_source?</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | 任务来源的临时句柄。 |
| <code>cancel_on_collision?</code> | <code>boolean</code> | 是否开启取消在 collision。 |

### CcbMapgenTransactionError

<!-- ccb-lua-class:CcbMapgenTransactionError -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:13880</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13880) · **继承:** [<code>CcbPlatformResultError</code>](entrypoint-and-core.md#ccbplatformresulterror)

用于描述地图生成 transaction 错误的平台接口或数据结构。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>state</code> | <code>&#x27;rejected&#x27;&#124;&#x27;rolled_back&#x27;&#124;&#x27;rollback_failed&#x27;</code> | 对应状态的配置项。 |
| <code>code</code> | <code>string</code> | 机器可识别的错误代码或状态代码。 |
| <code>message</code> | <code>string</code> | 面向读者的说明文字。 |
| <code>footprint?</code> | [<code>MapgenTransactionFootprint</code>](content.md#mapgentransactionfootprint) | 对应`footprint`的配置项。 |
| <code>target</code> | [<code>OvermapTileToken</code>](content.md#overmaptiletoken) | 对应目标的配置项。 |
| <code>update</code> | [<code>MapgenUpdateToken</code>](content.md#mapgenupdatetoken) | 对应更新的配置项。 |

### CcbMapgenTransactionResult

<!-- ccb-lua-class:CcbMapgenTransactionResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:13888</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13888) · **继承:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

ccb 地图生成 transaction的返回结果表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>value?</code> | [<code>MapgenTransactionResult</code>](content.md#mapgentransactionresult) | 操作成功时返回的具体结果数据。 |
| <code>error?</code> | [<code>CcbMapgenTransactionError</code>](#ccbmapgentransactionerror) | 操作失败时的错误信息表（含 `code` 和 `message`）。 |

### CcbNearEarthOrbitElements

<!-- ccb-lua-class:CcbNearEarthOrbitElements -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:22193</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L22193)

用于描述`NearEarthOrbitElements`的平台接口或数据结构。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>perigee_altitude_km</code> | <code>number</code> | perigee 高度 km的数值。 |
| <code>apogee_altitude_km</code> | <code>number</code> | apogee 高度 km的数值。 |
| <code>inclination_deg</code> | <code>number</code> | inclination 角度的数值。 |
| <code>ascending_node_deg</code> | <code>number</code> | ascending node 角度的数值。 |
| <code>argument_of_perigee_deg</code> | <code>number</code> | 参数的 perigee 角度的数值。 |
| <code>mean_anomaly_deg</code> | <code>number</code> | mean anomaly 角度的数值。 |

### CcbNearEarthOrbitState

<!-- ccb-lua-class:CcbNearEarthOrbitState -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:22206</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L22206)

用于描述near earth orbit 状态的平台接口或数据结构。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>position_km</code> | [<code>CcbEnvironmentModelVector</code>](#ccbenvironmentmodelvector) | 对应坐标 km的配置项。 |
| <code>velocity_km_s</code> | [<code>CcbEnvironmentModelVector</code>](#ccbenvironmentmodelvector) | 对应`velocity_km_s`的配置项。 |
| <code>altitude_km</code> | <code>number</code> | 高度 km的数值。 |
| <code>period_s</code> | <code>number</code> | `period_s`的数值。 |

### CcbOvermapEditResult

<!-- ccb-lua-class:CcbOvermapEditResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:903</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L903)

ccb 大地图修改的返回结果表。

**字段 (7):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>accepted</code> | <code>boolean</code> | 是否开启接受的。 |
| <code>changed</code> | <code>boolean</code> | 是否开启变更。 |
| <code>position</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | 坐标。 |
| <code>epoch</code> | <code>integer</code> | `epoch`的数值。 |
| <code>previous_revision</code> | <code>integer</code> | 上一个版本号的数值。 |
| <code>revision</code> | <code>integer</code> | 版本号的数值。 |
| <code>snapshot</code> | [<code>CcbOvermapTileSnapshot</code>](#ccbovermaptilesnapshot) | 对应快照的配置项。 |

### CcbOvermapNoteClearChange

<!-- ccb-lua-class:CcbOvermapNoteClearChange -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:887</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L887)

用于描述大地图备注清除变更的平台接口或数据结构。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>clear</code> | <code>true</code> | 对应清除的配置项。 |

### CcbOvermapNoteDangerChange

<!-- ccb-lua-class:CcbOvermapNoteDangerChange -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:892</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L892)

用于描述大地图备注 danger 变更的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>dangerous</code> | <code>boolean</code> | 是否开启危险。 |
| <code>radius</code> | <code>integer</code> | 搜索或作用半径（格数）。 |

### CcbOvermapNoteValueChange

<!-- ccb-lua-class:CcbOvermapNoteValueChange -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:884</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L884)

用于描述大地图备注值变更的平台接口或数据结构。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>value</code> | <code>string</code> | 操作成功时返回的具体结果数据。 |

### CcbOvermapRevealResult

<!-- ccb-lua-class:CcbOvermapRevealResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:1004</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L1004)

ccb 大地图 reveal的返回结果表。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>scanned</code> | <code>integer</code> | `scanned`的数值。 |
| <code>existing</code> | <code>integer</code> | 已有的数值。 |
| <code>changed</code> | <code>integer</code> | 变更的数值。 |
| <code>radius</code> | <code>integer</code> | 搜索或作用半径（格数）。 |
| <code>vision</code> | [<code>GameEnum</code>](entrypoint-and-core.md#gameenum) | 对应视野的配置项。 |
| <code>existing_only</code> | <code>boolean</code> | 是否开启已有仅。 |

### CcbOvermapSearchOptions

<!-- ccb-lua-class:CcbOvermapSearchOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:912</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L912)

配置ccb 大地图搜索时传入的选项表。

**字段 (10):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>types?</code> | <code>(CcbOvermapTargetSelector&#124;string&#124;GameId)[]</code> | 类型列表。 |
| <code>exclude_types?</code> | <code>(CcbOvermapTargetSelector&#124;string&#124;GameId)[]</code> | exclude 类型列表。 |
| <code>special?</code> | <code>string</code> | 特殊的名称或 ID。 |
| <code>minimum_radius?</code> | <code>integer</code> | 最小半径的数值。 |
| <code>radius?</code> | <code>integer</code> | 搜索或作用半径（格数）。 |
| <code>radius_z?</code> | <code>integer</code> | 半径楼层 Z的数值。 |
| <code>seen?</code> | <code>boolean</code> | 是否开启`seen`。 |
| <code>explored?</code> | <code>boolean</code> | 是否开启`explored`。 |
| <code>offset?</code> | <code>integer</code> | 偏移的数值。 |
| <code>limit?</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |

### CcbOvermapTargetOptions

<!-- ccb-lua-class:CcbOvermapTargetOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:987</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L987)

配置ccb 大地图目标时传入的选项表。

**字段 (9):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>special?</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 特殊的游戏 ID。 |
| <code>create_special?</code> | <code>boolean</code> | 是否开启创建特殊。 |
| <code>random?</code> | <code>boolean</code> | 是否开启随机。 |
| <code>unseen_only?</code> | <code>boolean</code> | 是否开启unseen 仅。 |
| <code>fallback_to_origin?</code> | <code>boolean</code> | 是否开启默认值到原点。 |
| <code>search_range?</code> | <code>number</code> | 搜索范围的数值。 |
| <code>min_distance?</code> | <code>number</code> | 最小距离的数值。 |
| <code>z?</code> | <code>number</code> | 楼层/高度坐标（地表为 `0`，负数为地下）。 |
| <code>offset?</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | 偏移的地图坐标。 |

### CcbOvermapTargetSelector

<!-- ccb-lua-class:CcbOvermapTargetSelector -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:983</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L983)

用于描述大地图目标选择器的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>terrain</code> | <code>string&#124;GameId</code> | 对应地形的配置项。 |
| <code>match?</code> | [<code>GameEnum</code>](entrypoint-and-core.md#gameenum) | 对应匹配的配置项。 |

### CcbOvermapTileChanges

<!-- ccb-lua-class:CcbOvermapTileChanges -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:896</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L896)

用于描述大地图方格变更内容的平台接口或数据结构。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>set_terrain?</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 设置地形的游戏 ID。 |
| <code>set_seen?</code> | [<code>GameEnum</code>](entrypoint-and-core.md#gameenum) | 对应设置 seen的配置项。 |
| <code>set_explored?</code> | <code>boolean</code> | 是否开启设置 explored。 |
| <code>set_note?</code> | <code>CcbOvermapNoteChange</code> | 对应设置备注的配置项。 |
| <code>set_note_danger?</code> | [<code>CcbOvermapNoteDangerChange</code>](#ccbovermapnotedangerchange) | 对应设置备注 danger的配置项。 |

### CcbOvermapTileSnapshot

<!-- ccb-lua-class:CcbOvermapTileSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:858</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L858)

ccb 大地图方格的只读状态快照。

**字段 (24):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>position</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | 坐标。 |
| <code>exists</code> | <code>boolean</code> | 控制是否存在。 |
| <code>epoch</code> | <code>integer</code> | `epoch`的数值。 |
| <code>revision</code> | <code>integer</code> | 版本号的数值。 |
| <code>terrain?</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 地形的游戏 ID。 |
| <code>terrain_type?</code> | <code>string</code> | 地形类型的名称或 ID。 |
| <code>name?</code> | <code>string</code> | 显示名称（或稳定名称）。 |
| <code>visible_name?</code> | <code>string</code> | 可见名称。 |
| <code>mapgen_id?</code> | <code>string</code> | 地图生成 ID。 |
| <code>rotation?</code> | <code>integer</code> | 旋转角度的数值。 |
| <code>linear?</code> | <code>boolean</code> | 是否开启`linear`。 |
| <code>rotatable?</code> | <code>boolean</code> | 是否开启`rotatable`。 |
| <code>vision?</code> | [<code>GameEnum</code>](entrypoint-and-core.md#gameenum) | 对应视野的配置项。 |
| <code>seen?</code> | <code>boolean</code> | 是否开启`seen`。 |
| <code>explored?</code> | <code>boolean</code> | 是否开启`explored`。 |
| <code>note?</code> | <code>string</code> | 备注的名称或 ID。 |
| <code>note_truncated?</code> | <code>boolean</code> | 是否开启备注已截断。 |
| <code>note_dangerous?</code> | <code>boolean</code> | 是否开启备注危险。 |
| <code>note_danger_radius?</code> | <code>integer</code> | 备注 danger 半径的数值。 |
| <code>generated?</code> | <code>boolean</code> | 是否开启`generated`。 |
| <code>has_extra?</code> | <code>boolean</code> | 控制是否拥有额外。 |
| <code>extra?</code> | <code>string</code> | 额外的名称或 ID。 |
| <code>has_camp?</code> | <code>boolean</code> | 控制是否拥有营地。 |
| <code>has_vehicle?</code> | <code>boolean</code> | 控制是否拥有载具。 |

### CcbPlatformFieldAreaOptions

<!-- ccb-lua-class:CcbPlatformFieldAreaOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:20275</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20275)

配置ccb 平台场区域时传入的选项表。

**字段 (7):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>radius?</code> | <code>number</code> | 搜索或作用半径（格数）。 |
| <code>intensity?</code> | <code>number</code> | 强度的数值。 |
| <code>age?</code> | [<code>TimeDuration</code>](entrypoint-and-core.md#timeduration) | 年龄的持续时长。 |
| <code>square?</code> | <code>boolean</code> | 是否开启方格。 |
| <code>outdoor_only?</code> | <code>boolean</code> | 是否开启outdoor 仅。 |
| <code>indoor_only?</code> | <code>boolean</code> | 是否开启indoor 仅。 |
| <code>hit_player?</code> | <code>boolean</code> | 是否开启命中玩家。 |

### CcbPlatformMapgenRegistrationOptions

<!-- ccb-lua-class:CcbPlatformMapgenRegistrationOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:13851</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13851)

配置ccb 平台地图生成 registration时传入的选项表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>terrain_ids?</code> | <code>string[]</code> | 地形ID 列表。 |
| <code>z_min?</code> | <code>integer</code> | 楼层 Z最小的数值。 |
| <code>z_max?</code> | <code>integer</code> | 楼层 Z最大的数值。 |

### CcbRelocationDimensionTravelOptions

<!-- ccb-lua-class:CcbRelocationDimensionTravelOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15327</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15327)

配置ccb 传送与迁移维度 travel时传入的选项表。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>npc_travel_radius?</code> | <code>integer</code> | NPC travel 半径的数值。 |
| <code>npc_travel_filter?</code> | <code>&#x27;all&#x27;&#124;&#x27;follower&#x27;&#124;&#x27;enemy&#x27;&#124;&#x27;none&#x27;</code> | 对应NPC travel 筛选的配置项。 |
| <code>item_travel_radius?</code> | <code>integer</code> | 物品 travel 半径的数值。 |
| <code>take_vehicle?</code> | <code>boolean</code> | 是否开启take 载具。 |

### CcbRelocationDimensionTravelResult

<!-- ccb-lua-class:CcbRelocationDimensionTravelResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15343</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15343) · **继承:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

ccb 传送与迁移维度 travel的返回结果表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>value?</code> | [<code>CcbRelocationDimensionTravelValue</code>](#ccbrelocationdimensiontravelvalue) | 操作成功时返回的具体结果数据。 |
| <code>error?</code> | [<code>CcbPlatformResultError</code>](entrypoint-and-core.md#ccbplatformresulterror) | 操作失败时的错误信息表（含 `code` 和 `message`）。 |

### CcbRelocationDimensionTravelValue

<!-- ccb-lua-class:CcbRelocationDimensionTravelValue -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15333</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15333)

用于描述传送与迁移维度 travel 值的平台接口或数据结构。

**字段 (8):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>accepted</code> | <code>boolean</code> | 是否开启接受的。 |
| <code>changed</code> | <code>boolean</code> | 是否开启变更。 |
| <code>before</code> | <code>string</code> | 之前的名称或 ID。 |
| <code>after</code> | <code>string</code> | 之后的名称或 ID。 |
| <code>npc_travellers?</code> | <code>integer</code> | `npc_travellers`的数值。 |
| <code>items?</code> | <code>integer</code> | 当前页返回的结果数组。 |
| <code>vehicle?</code> | <code>boolean</code> | 是否开启载具。 |
| <code>reason?</code> | <code>string</code> | 原因的名称或 ID。 |

### CcbRelocationMoveOptions

<!-- ccb-lua-class:CcbRelocationMoveOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15313</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15313)

配置ccb 传送与迁移移动时传入的选项表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>strict?</code> | <code>true</code> | 对应严格模式的配置项。 |

### CcbRelocationMoveResult

<!-- ccb-lua-class:CcbRelocationMoveResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15323</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15323) · **继承:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

ccb 传送与迁移移动的返回结果表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>value?</code> | [<code>CcbRelocationMoveValue</code>](#ccbrelocationmovevalue) | 操作成功时返回的具体结果数据。 |
| <code>error?</code> | [<code>CcbPlatformResultError</code>](entrypoint-and-core.md#ccbplatformresulterror) | 操作失败时的错误信息表（含 `code` 和 `message`）。 |

### CcbRelocationMoveValue

<!-- ccb-lua-class:CcbRelocationMoveValue -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15316</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15316)

用于描述传送与迁移移动值的平台接口或数据结构。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>changed</code> | <code>boolean</code> | 是否开启变更。 |
| <code>scope</code> | <code>&#x27;monster&#x27;&#124;&#x27;avatar&#x27;&#124;&#x27;npc&#x27;&#124;&#x27;vehicle&#x27;</code> | 对应作用域的配置项。 |
| <code>handle</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | 目标对象的临时句柄。 |
| <code>position</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | 坐标。 |
| <code>overmap_terrain</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | 大地图地形的地图坐标。 |

### CcbSpaceLunarTransfer

<!-- ccb-lua-class:CcbSpaceLunarTransfer -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:22289</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L22289)

用于描述空间月球转移的平台接口或数据结构。

**字段 (9):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>earth_leg</code> | [<code>CcbSpaceOrbit</code>](#ccbspaceorbit) | 对应`earth_leg`的配置项。 |
| <code>departure_s</code> | <code>number</code> | `departure_s`的数值。 |
| <code>lunar_entry_s</code> | <code>number</code> | 月球条目 s的数值。 |
| <code>lunar_encounter_s</code> | <code>number</code> | 月球 encounter s的数值。 |
| <code>departure_delta_v_km_s</code> | <code>number</code> | departure 变化量 v km s的数值。 |
| <code>capture_delta_v_km_s</code> | <code>number</code> | capture 变化量 v km s的数值。 |
| <code>total_delta_v_km_s</code> | <code>number</code> | 总数变化量 v km s的数值。 |
| <code>required_parking_state</code> | [<code>CcbSpaceState</code>](#ccbspacestate) | 对应必填 parking 状态的配置项。 |
| <code>lunar_entry</code> | [<code>CcbSpaceState</code>](#ccbspacestate) | 对应月球条目的配置项。 |

### CcbSpaceObservation

<!-- ccb-lua-class:CcbSpaceObservation -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:22267</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L22267)

用于描述空间 observation的平台接口或数据结构。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>azimuth_deg</code> | <code>number</code> | 方位角角度的数值。 |
| <code>elevation_deg</code> | <code>number</code> | 仰角角度的数值。 |
| <code>distance_km</code> | <code>number</code> | 距离 km的数值。 |
| <code>range_rate_km_s</code> | <code>number</code> | 范围倍率 km s的数值。 |
| <code>visible</code> | <code>boolean</code> | 是否开启可见。 |

### CcbSpaceObserver

<!-- ccb-lua-class:CcbSpaceObserver -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:22262</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L22262)

用于描述空间观察者的平台接口或数据结构。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>latitude_deg</code> | <code>number</code> | latitude 角度的数值。 |
| <code>longitude_deg</code> | <code>number</code> | longitude 角度的数值。 |
| <code>altitude_km?</code> | <code>number</code> | 高度 km的数值。 |

### CcbSpaceOrbit

<!-- ccb-lua-class:CcbSpaceOrbit -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:22240</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L22240)

用于描述空间 orbit的平台接口或数据结构。

**字段 (8):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>center</code> | <code>CcbSpaceBody</code> | 对应中心的配置项。 |
| <code>periapsis_altitude_km</code> | <code>number</code> | periapsis 高度 km的数值。 |
| <code>apoapsis_altitude_km</code> | <code>number</code> | apoapsis 高度 km的数值。 |
| <code>inclination_deg?</code> | <code>number</code> | inclination 角度的数值。 |
| <code>ascending_node_deg?</code> | <code>number</code> | ascending node 角度的数值。 |
| <code>argument_of_periapsis_deg?</code> | <code>number</code> | 参数的 periapsis 角度的数值。 |
| <code>mean_anomaly_deg?</code> | <code>number</code> | mean anomaly 角度的数值。 |
| <code>epoch_s?</code> | <code>number</code> | `epoch_s`的数值。 |

### CcbSpaceOrbitalState

<!-- ccb-lua-class:CcbSpaceOrbitalState -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:22258</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L22258) · **继承:** [<code>CcbSpaceState</code>](#ccbspacestate)

用于描述空间 orbital 状态的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>altitude_km</code> | <code>number</code> | 高度 km的数值。 |
| <code>period_s</code> | <code>number</code> | `period_s`的数值。 |

### CcbSpacePass

<!-- ccb-lua-class:CcbSpacePass -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:22274</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L22274)

用于描述空间过境的平台接口或数据结构。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>rise_s</code> | <code>number</code> | `rise_s`的数值。 |
| <code>peak_s</code> | <code>number</code> | 峰值 s的数值。 |
| <code>set_s</code> | <code>number</code> | 设置 s的数值。 |
| <code>peak_elevation_deg</code> | <code>number</code> | 峰值仰角角度的数值。 |
| <code>clipped_at_start</code> | <code>boolean</code> | 是否开启clipped 位置开始。 |
| <code>clipped_at_end</code> | <code>boolean</code> | 是否开启clipped 位置结束。 |

### CcbSpaceRadiationOptions

<!-- ccb-lua-class:CcbSpaceRadiationOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:22300</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L22300)

配置ccb 空间辐射时传入的选项表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>shield_g_cm2?</code> | <code>number</code> | `shield_g_cm2`的数值。 |
| <code>solar_event_strength?</code> | <code>number</code> | solar 事件强度的数值。 |
| <code>duration_s?</code> | <code>number</code> | 时长 s的数值。 |

### CcbSpaceRadiationSample

<!-- ccb-lua-class:CcbSpaceRadiationSample -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:22305</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L22305)

用于描述空间辐射抽样的平台接口或数据结构。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>galactic_msv_h</code> | <code>number</code> | `galactic_msv_h`的数值。 |
| <code>trapped_msv_h</code> | <code>number</code> | `trapped_msv_h`的数值。 |
| <code>solar_msv_h</code> | <code>number</code> | `solar_msv_h`的数值。 |
| <code>total_msv_h</code> | <code>number</code> | 总数 msv h的数值。 |
| <code>dose_msv</code> | <code>number</code> | `dose_msv`的数值。 |

### CcbSpaceSightline

<!-- ccb-lua-class:CcbSpaceSightline -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:22282</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L22282)

用于描述空间 sightline的平台接口或数据结构。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>earth_blocked</code> | <code>boolean</code> | 是否开启earth 被格挡。 |
| <code>moon_blocked</code> | <code>boolean</code> | 是否开启月相被格挡。 |
| <code>visible</code> | <code>boolean</code> | 是否开启可见。 |
| <code>distance_km</code> | <code>number</code> | 距离 km的数值。 |
| <code>light_time_s</code> | <code>number</code> | 光照时间 s的数值。 |

### CcbSpaceState

<!-- ccb-lua-class:CcbSpaceState -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:22251</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L22251)

用于描述空间状态的平台接口或数据结构。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>center</code> | <code>CcbSpaceBody</code> | 对应中心的配置项。 |
| <code>frame</code> | <code>&#x27;simulation_inertial&#x27;</code> | 对应`frame`的配置项。 |
| <code>time_s</code> | <code>number</code> | 时间 s的数值。 |
| <code>position_km</code> | [<code>CcbSpaceVector</code>](#ccbspacevector) | 对应坐标 km的配置项。 |
| <code>velocity_km_s</code> | [<code>CcbSpaceVector</code>](#ccbspacevector) | 对应`velocity_km_s`的配置项。 |

### CcbSpaceVector

<!-- ccb-lua-class:CcbSpaceVector -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:22235</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L22235)

用于描述空间向量的平台接口或数据结构。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>x</code> | <code>number</code> | 横坐标。 |
| <code>y</code> | <code>number</code> | 纵坐标。 |
| <code>z</code> | <code>number</code> | 楼层/高度坐标（地表为 `0`，负数为地下）。 |

### CcbTroposphereReference

<!-- ccb-lua-class:CcbTroposphereReference -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:22182</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L22182)

用于描述`TroposphereReference`的平台接口或数据结构。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>altitude_m</code> | <code>number</code> | 高度 m的数值。 |
| <code>temperature_k</code> | <code>number</code> | 温度 k的数值。 |
| <code>pressure_pa</code> | <code>number</code> | 压力 pa的数值。 |

### CcbTroposphereSample

<!-- ccb-lua-class:CcbTroposphereSample -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:22187</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L22187)

用于描述troposphere 抽样的平台接口或数据结构。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>temperature_k</code> | <code>number</code> | 温度 k的数值。 |
| <code>pressure_pa</code> | <code>number</code> | 压力 pa的数值。 |
| <code>density_kg_m3</code> | <code>number</code> | `density_kg_m3`的数值。 |
| <code>speed_of_sound_m_s</code> | <code>number</code> | 速度的音效 m s的数值。 |

### CcbVehicleDefinitionPage

<!-- ccb-lua-class:CcbVehicleDefinitionPage -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16676</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16676)

ccb 载具定义的分页查询结果。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>items</code> | <code>CcbVehicleDefinitionSnapshot[]</code> | 当前页返回的结果数组。 |
| <code>offset</code> | <code>integer</code> | 偏移的数值。 |
| <code>limit</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>total</code> | <code>integer</code> | 匹配条件的总条目数。 |
| <code>returned</code> | <code>integer</code> | 当前这一页实际返回的条目数。 |
| <code>has_more</code> | <code>boolean</code> | 控制是否拥有 more。 |

### CcbVehicleDefinitionQueryOptions

<!-- ccb-lua-class:CcbVehicleDefinitionQueryOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:436</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L436)

配置ccb 载具定义查询时传入的选项表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | 偏移的数值。 |
| <code>limit?</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>query?</code> | <code>string</code> | 查询的名称或 ID。 |

### CcbVehicleDefinitionSnapshot

<!-- ccb-lua-class:CcbVehicleDefinitionSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16671</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16671)

ccb 载具定义的只读状态快照。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 唯一标识 ID。 |
| <code>name</code> | <code>string</code> | 显示名称（或稳定名称）。 |
| <code>parts</code> | <code>integer</code> | 部件的数值。 |

### CcbVehiclePartMutationResult

<!-- ccb-lua-class:CcbVehiclePartMutationResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16695</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16695)

ccb 载具部件突变的返回结果表。

**字段 (7):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>changed</code> | <code>boolean</code> | 是否开启变更。 |
| <code>before?</code> | [<code>CcbVehiclePartSnapshot</code>](#ccbvehiclepartsnapshot) | 对应之前的配置项。 |
| <code>after?</code> | [<code>CcbVehiclePartSnapshot</code>](#ccbvehiclepartsnapshot) | 对应之后的配置项。 |
| <code>vehicle</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | 载具的临时句柄。 |
| <code>part?</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | 部件的临时句柄。 |
| <code>part_stale</code> | <code>boolean</code> | 是否开启部件 stale。 |
| <code>part_error?</code> | <code>string</code> | 部件错误的名称或 ID。 |

### CcbVehiclePartPageOptions

<!-- ccb-lua-class:CcbVehiclePartPageOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:441</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L441)

配置ccb 载具部件分页时传入的选项表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | 偏移的数值。 |
| <code>limit?</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |

### CcbVehiclePartServiceResult

<!-- ccb-lua-class:CcbVehiclePartServiceResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16704</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16704)

ccb 载具部件 service的返回结果表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>status</code> | <code>&quot;cancelled&quot;&#124;&quot;no_vehicle&quot;&#124;&quot;no_value&quot;&#124;&quot;no_output&quot;&#124;&quot;payment_cancelled&quot;&#124;&quot;invalidated&quot;&#124;&quot;repairing&quot;&#124;&quot;removing&quot;&#124;&quot;installing&quot;</code> | 对应状态的配置项。 |

### CcbVehiclePartSnapshot

<!-- ccb-lua-class:CcbVehiclePartSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16618</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16618)

ccb 载具部件的只读状态快照。

**字段 (24):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>handle?</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | 目标对象的临时句柄。 |
| <code>vehicle</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | 载具的临时句柄。 |
| <code>part_uid?</code> | <code>integer</code> | 部件唯一编号的数值。 |
| <code>index</code> | <code>integer</code> | 索引的数值。 |
| <code>id</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 唯一标识 ID。 |
| <code>location</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 位置的游戏 ID。 |
| <code>name</code> | <code>string</code> | 显示名称（或稳定名称）。 |
| <code>mount</code> | <code>table&lt;string, integer&gt;</code> | 坐骑键值表。 |
| <code>position</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | 坐标。 |
| <code>variant</code> | <code>string</code> | 变体的名称或 ID。 |
| <code>direction_degrees</code> | <code>number</code> | 方向 degrees的数值。 |
| <code>hp</code> | <code>integer</code> | 生命值（数值）。 |
| <code>durability</code> | <code>integer</code> | `durability`的数值。 |
| <code>damage_percent</code> | <code>number</code> | 伤害百分比的数值。 |
| <code>broken</code> | <code>boolean</code> | 是否开启`broken`。 |
| <code>available</code> | <code>boolean</code> | 是否开启可用。 |
| <code>enabled</code> | <code>boolean</code> | 是否启用。 |
| <code>removed</code> | <code>boolean</code> | 是否开启已移除。 |
| <code>fake</code> | <code>boolean</code> | 是否开启`fake`。 |
| <code>engine?</code> | <code>table&lt;string, any&gt;</code> | 引擎键值表。 |
| <code>transmission?</code> | [<code>VehiclePartTransmissionOptions</code>](class-index.md#vehicleparttransmissionoptions) | 对应`transmission`的配置项。 |
| <code>tire?</code> | [<code>VehiclePartTireOptions</code>](class-index.md#vehicleparttireoptions) | 对应轮胎的配置项。 |
| <code>features</code> | <code>table&lt;string, boolean&gt;</code> | `features`键值表。 |
| <code>ammo?</code> | <code>table&lt;string, any&gt;</code> | 弹药键值表。 |

### CcbVehiclePartsPage

<!-- ccb-lua-class:CcbVehiclePartsPage -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16644</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16644)

ccb 载具部件的分页查询结果。

**字段 (8):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>items</code> | <code>CcbVehiclePartSnapshot[]</code> | 当前页返回的结果数组。 |
| <code>offset</code> | <code>integer</code> | 偏移的数值。 |
| <code>limit</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>total</code> | <code>integer</code> | 匹配条件的总条目数。 |
| <code>returned</code> | <code>integer</code> | 当前这一页实际返回的条目数。 |
| <code>has_more</code> | <code>boolean</code> | 控制是否拥有 more。 |
| <code>include_fake</code> | <code>boolean</code> | 是否开启包含 fake。 |
| <code>include_removed</code> | <code>boolean</code> | 是否开启包含已移除。 |

### CcbVehicleSnapshot

<!-- ccb-lua-class:CcbVehicleSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16654</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16654)

ccb 载具的只读状态快照。

**字段 (15):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>name</code> | <code>string</code> | 显示名称（或稳定名称）。 |
| <code>display_name</code> | <code>string</code> | 显示名称。 |
| <code>prototype</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | `prototype`的游戏 ID。 |
| <code>position</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | 坐标。 |
| <code>parts</code> | <code>integer</code> | 部件的数值。 |
| <code>real_parts</code> | <code>integer</code> | 小数部件的数值。 |
| <code>power</code> | <code>table&lt;string, any&gt;</code> | 威力键值表。 |
| <code>owner?</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 所属方的游戏 ID。 |
| <code>old_owner?</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 旧所属方的游戏 ID。 |
| <code>unloaded_mass</code> | [<code>UnitValue</code>](entrypoint-and-core.md#unitvalue) | 对应unloaded 重量的配置项。 |
| <code>friendly_passengers</code> | <code>integer</code> | 友好 passengers的数值。 |
| <code>hostile_passengers</code> | <code>integer</code> | 敌对 passengers的数值。 |
| <code>state</code> | <code>table&lt;string, any&gt;</code> | 状态键值表。 |
| <code>motion</code> | <code>table&lt;string, any&gt;</code> | `motion`键值表。 |
| <code>lift</code> | <code>table&lt;string, any&gt;</code> | `lift`键值表。 |

### CcbVehicleSpawnOptions

<!-- ccb-lua-class:CcbVehicleSpawnOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16684</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16684)

配置ccb 载具生成时传入的选项表。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>rotation_degrees?</code> | <code>integer</code> | 旋转角度 degrees的数值。 |
| <code>fuel_percent?</code> | <code>integer</code> | 燃料百分比的数值。 |
| <code>status?</code> | <code>integer</code> | 状态的数值。 |
| <code>merge_wrecks?</code> | <code>boolean</code> | 是否开启合并 wrecks。 |
| <code>owner?</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 所属方的游戏 ID。 |

### CcbVehicleSpawnResult

<!-- ccb-lua-class:CcbVehicleSpawnResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16691</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16691)

ccb 载具生成的返回结果表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>handle</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | 目标对象的临时句柄。 |
| <code>vehicle</code> | [<code>CcbVehicleSnapshot</code>](#ccbvehiclesnapshot) | 对应载具的配置项。 |

### CcbVehicleStopOptions

<!-- ccb-lua-class:CcbVehicleStopOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:445</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L445)

配置ccb 载具 stop时传入的选项表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>disable_cruise?</code> | <code>boolean</code> | 是否开启禁用 cruise。 |

### CcbVehicleTeleportOptions

<!-- ccb-lua-class:CcbVehicleTeleportOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16810</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16810)

配置ccb 载具 teleport时传入的选项表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>force?</code> | <code>boolean</code> | 是否开启强制。 |

### CcbVehicleValueOptions

<!-- ccb-lua-class:CcbVehicleValueOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:448</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L448)

配置ccb 载具值时传入的选项表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>post_cataclysm?</code> | <code>boolean</code> | 是否开启后置 cataclysm。 |

### CcbVehiclesLoadedOptions

<!-- ccb-lua-class:CcbVehiclesLoadedOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16804</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16804)

配置ccb 载具已加载时传入的选项表。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>center?</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | 中心的地图坐标。 |
| <code>radius?</code> | <code>integer</code> | 搜索或作用半径（格数）。 |
| <code>z_min?</code> | <code>integer</code> | 楼层 Z最小的数值。 |
| <code>z_max?</code> | <code>integer</code> | 楼层 Z最大的数值。 |

### CcbWeatherCurrentSnapshot

<!-- ccb-lua-class:CcbWeatherCurrentSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15551</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15551)

ccb 天气当前的只读状态快照。

**字段 (14):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>weather</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 天气的游戏 ID。 |
| <code>type?</code> | [<code>CcbWeatherTypeSnapshot</code>](#ccbweathertypesnapshot) | 对应类型的配置项。 |
| <code>temperature</code> | [<code>UnitValue</code>](entrypoint-and-core.md#unitvalue) | 对应温度的配置项。 |
| <code>temperature_c</code> | <code>number</code> | 温度 c的数值。 |
| <code>wind_speed_mph</code> | <code>integer</code> | 风力速度 mph的数值。 |
| <code>wind_direction_degrees</code> | <code>integer</code> | 风力方向 degrees的数值。 |
| <code>next_update</code> | [<code>TimePoint</code>](entrypoint-and-core.md#timepoint) | 下一个更新的游戏时刻。 |
| <code>changed</code> | <code>boolean</code> | 是否开启变更。 |
| <code>lightning_active</code> | <code>boolean</code> | 是否开启闪电启用。 |
| <code>weather_override?</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 天气覆盖的游戏 ID。 |
| <code>temperature_override?</code> | [<code>UnitValue</code>](entrypoint-and-core.md#unitvalue) | 对应温度覆盖的配置项。 |
| <code>wind_speed_override_mph?</code> | <code>integer</code> | 风力速度覆盖 mph的数值。 |
| <code>wind_direction_override_degrees?</code> | <code>integer</code> | 风力方向覆盖 degrees的数值。 |
| <code>precise</code> | [<code>CcbWeatherPointSnapshot</code>](#ccbweatherpointsnapshot) | 对应`precise`的配置项。 |

### CcbWeatherForecastOptions

<!-- ccb-lua-class:CcbWeatherForecastOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15598</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15598)

配置ccb 天气预报时传入的选项表。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>start?</code> | [<code>TimePoint</code>](entrypoint-and-core.md#timepoint) | 开始的游戏时刻。 |
| <code>position?</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | 坐标。 |
| <code>step?</code> | [<code>TimeDuration</code>](entrypoint-and-core.md#timeduration) | 步骤的持续时长。 |
| <code>limit?</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>respect_override?</code> | <code>boolean</code> | 是否开启respect 覆盖。 |

### CcbWeatherForecastPage

<!-- ccb-lua-class:CcbWeatherForecastPage -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15605</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15605)

ccb 天气预报的分页查询结果。

**字段 (7):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>items</code> | <code>CcbWeatherPointSnapshot[]</code> | 当前页返回的结果数组。 |
| <code>returned</code> | <code>integer</code> | 当前这一页实际返回的条目数。 |
| <code>limit</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>start</code> | [<code>TimePoint</code>](entrypoint-and-core.md#timepoint) | 开始的游戏时刻。 |
| <code>step</code> | [<code>TimeDuration</code>](entrypoint-and-core.md#timeduration) | 步骤的持续时长。 |
| <code>position</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | 坐标。 |
| <code>respected_override</code> | <code>boolean</code> | 是否开启respected 覆盖。 |

### CcbWeatherGeneratorSnapshot

<!-- ccb-lua-class:CcbWeatherGeneratorSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15583</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15583)

ccb 天气生成器的只读状态快照。

**字段 (13):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>climate_station</code> | <code>string</code> | 气候 station的名称或 ID。 |
| <code>id</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 唯一标识 ID。 |
| <code>loaded</code> | <code>boolean</code> | 是否开启已加载。 |
| <code>base_temperature_c</code> | <code>number</code> | 基础温度 c的数值。 |
| <code>base_humidity</code> | <code>number</code> | 基础湿度的数值。 |
| <code>base_pressure</code> | <code>number</code> | 基础压力的数值。 |
| <code>base_wind_mph</code> | <code>number</code> | 基础风力 mph的数值。 |
| <code>wind_distribution_peaks</code> | <code>integer</code> | 风力分布 peaks的数值。 |
| <code>wind_season_variation</code> | <code>integer</code> | 风力季节 variation的数值。 |
| <code>seasonal</code> | [<code>CcbWeatherSeasonalSnapshot</code>](#ccbweatherseasonalsnapshot) | 对应`seasonal`的配置项。 |
| <code>blacklist</code> | [<code>CcbWeatherStringPage</code>](#ccbweatherstringpage) | 对应黑名单的配置项。 |
| <code>whitelist</code> | [<code>CcbWeatherStringPage</code>](#ccbweatherstringpage) | 对应白名单的配置项。 |
| <code>sorted_weather</code> | [<code>CcbWeatherTypeIdPage</code>](#ccbweathertypeidpage) | 对应sorted 天气的配置项。 |

### CcbWeatherLightOverrideResult

<!-- ccb-lua-class:CcbWeatherLightOverrideResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15660</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15660)

ccb 天气光照覆盖的返回结果表。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>level</code> | <code>integer</code> | 等级的数值。 |
| <code>duration</code> | [<code>TimeDuration</code>](entrypoint-and-core.md#timeduration) | 持续时长。 |
| <code>expires_at</code> | [<code>TimePoint</code>](entrypoint-and-core.md#timepoint) | expires 位置的游戏时刻。 |
| <code>key</code> | <code>string</code> | 键的名称或 ID。 |
| <code>accepted</code> | <code>boolean</code> | 是否开启接受的。 |
| <code>replaced</code> | <code>boolean</code> | 是否开启`replaced`。 |

### CcbWeatherLimits

<!-- ccb-lua-class:CcbWeatherLimits -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15614</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15614)

用于描述天气上限的平台接口或数据结构。

**字段 (14):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>catalog_limit</code> | <code>integer</code> | catalog 上限（数值）。 |
| <code>maximum_catalog_offset</code> | <code>integer</code> | 最大 catalog 偏移的数值。 |
| <code>maximum_nested_values</code> | <code>integer</code> | 最大 nested 数值（数值）。 |
| <code>forecast_limit</code> | <code>integer</code> | 预报上限（数值）。 |
| <code>forecast_minimum_step</code> | [<code>TimeDuration</code>](entrypoint-and-core.md#timeduration) | 预报最小步骤的持续时长。 |
| <code>forecast_maximum_step</code> | [<code>TimeDuration</code>](entrypoint-and-core.md#timeduration) | 预报最大步骤的持续时长。 |
| <code>forecast_maximum_horizon</code> | [<code>TimeDuration</code>](entrypoint-and-core.md#timeduration) | 预报最大 horizon的持续时长。 |
| <code>maximum_wind_speed_mph</code> | <code>integer</code> | 最大风力速度 mph的数值。 |
| <code>maximum_wind_direction_degrees</code> | <code>integer</code> | 最大风力方向 degrees的数值。 |
| <code>maximum_temperature_kelvin</code> | <code>number</code> | 最大温度 kelvin的数值。 |
| <code>maximum_custom_light_level</code> | <code>integer</code> | 最大自定义光照等级的数值。 |
| <code>maximum_custom_light_duration</code> | [<code>TimeDuration</code>](entrypoint-and-core.md#timeduration) | 最大自定义光照时长。 |
| <code>maximum_custom_light_key_bytes</code> | <code>integer</code> | 最大自定义光照键 bytes的数值。 |
| <code>maximum_pending_custom_light_events</code> | <code>integer</code> | 最大待定自定义光照事件的数值。 |

### CcbWeatherListOptions

<!-- ccb-lua-class:CcbWeatherListOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15518</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15518)

配置ccb 天气列表时传入的选项表。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | 偏移的数值。 |
| <code>limit?</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>query?</code> | <code>string</code> | 查询的名称或 ID。 |
| <code>dangerous?</code> | <code>boolean</code> | 是否开启危险。 |
| <code>rains?</code> | <code>boolean</code> | 是否开启`rains`。 |

### CcbWeatherListPage

<!-- ccb-lua-class:CcbWeatherListPage -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15525</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15525)

ccb 天气列表的分页查询结果。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>items</code> | <code>CcbWeatherTypeSnapshot[]</code> | 当前页返回的结果数组。 |
| <code>total</code> | <code>integer</code> | 匹配条件的总条目数。 |
| <code>returned</code> | <code>integer</code> | 当前这一页实际返回的条目数。 |
| <code>offset</code> | <code>integer</code> | 偏移的数值。 |
| <code>limit</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>truncated</code> | <code>boolean</code> | 结果是否因超过上限而被截断。 |

### CcbWeatherPointSnapshot

<!-- ccb-lua-class:CcbWeatherPointSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15533</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15533)

ccb 天气点的只读状态快照。

**字段 (16):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>at</code> | [<code>TimePoint</code>](entrypoint-and-core.md#timepoint) | 位置的游戏时刻。 |
| <code>weather</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 天气的游戏 ID。 |
| <code>temperature</code> | [<code>UnitValue</code>](entrypoint-and-core.md#unitvalue) | 对应温度的配置项。 |
| <code>temperature_c</code> | <code>number</code> | 温度 c的数值。 |
| <code>humidity</code> | <code>number</code> | 湿度的数值。 |
| <code>pressure</code> | <code>number</code> | 压力的数值。 |
| <code>wind_speed_mph</code> | <code>number</code> | 风力速度 mph的数值。 |
| <code>wind_direction_degrees</code> | <code>integer</code> | 风力方向 degrees的数值。 |
| <code>wind_description</code> | <code>string</code> | 风力说明的名称或 ID。 |
| <code>position</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | 坐标。 |
| <code>precipitation_mm_per_hour</code> | <code>number</code> | precipitation 毫米 per 小时的数值。 |
| <code>sunlight</code> | <code>number</code> | `sunlight`的数值。 |
| <code>sun_irradiance</code> | <code>number</code> | `sun_irradiance`的数值。 |
| <code>moonlight</code> | <code>number</code> | `moonlight`的数值。 |
| <code>is_day</code> | <code>boolean</code> | 控制是否白天。 |
| <code>is_night</code> | <code>boolean</code> | 控制是否夜晚。 |

### CcbWeatherSeasonModifiers

<!-- ccb-lua-class:CcbWeatherSeasonModifiers -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15573</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15573)

用于描述天气季节 modifiers的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>temperature_modifier</code> | <code>integer</code> | 温度修正值（数值）。 |
| <code>humidity_modifier</code> | <code>integer</code> | 湿度修正值（数值）。 |

### CcbWeatherSeasonalSnapshot

<!-- ccb-lua-class:CcbWeatherSeasonalSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15577</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15577)

ccb 天气 seasonal的只读状态快照。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>spring</code> | [<code>CcbWeatherSeasonModifiers</code>](#ccbweatherseasonmodifiers) | 对应`spring`的配置项。 |
| <code>summer</code> | [<code>CcbWeatherSeasonModifiers</code>](#ccbweatherseasonmodifiers) | 对应`summer`的配置项。 |
| <code>autumn</code> | [<code>CcbWeatherSeasonModifiers</code>](#ccbweatherseasonmodifiers) | 对应`autumn`的配置项。 |
| <code>winter</code> | [<code>CcbWeatherSeasonModifiers</code>](#ccbweatherseasonmodifiers) | 对应`winter`的配置项。 |

### CcbWeatherSnapshot

<!-- ccb-lua-class:CcbWeatherSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:20643</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20643)

ccb 天气的只读状态快照。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>temperature_c</code> | <code>number</code> | 温度 c的数值。 |
| <code>wind_speed</code> | <code>number</code> | 风力速度的数值。 |
| <code>wind_direction</code> | <code>number</code> | 风力方向的数值。 |

### CcbWeatherSourcePage

<!-- ccb-lua-class:CcbWeatherSourcePage -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15487</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15487)

ccb 天气来源的分页查询结果。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>items</code> | <code>CcbWeatherSourceSnapshot[]</code> | 当前页返回的结果数组。 |
| <code>total</code> | <code>integer</code> | 匹配条件的总条目数。 |
| <code>returned</code> | <code>integer</code> | 当前这一页实际返回的条目数。 |
| <code>truncated</code> | <code>boolean</code> | 结果是否因超过上限而被截断。 |

### CcbWeatherSourceSnapshot

<!-- ccb-lua-class:CcbWeatherSourceSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15483</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15483)

ccb 天气来源的只读状态快照。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>weather</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 天气的游戏 ID。 |
| <code>mod</code> | <code>string</code> | `mod`的名称或 ID。 |

### CcbWeatherStringPage

<!-- ccb-lua-class:CcbWeatherStringPage -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15567</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15567)

ccb 天气字符串的分页查询结果。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>items</code> | <code>string[]</code> | 当前页返回的结果数组。 |
| <code>total</code> | <code>integer</code> | 匹配条件的总条目数。 |
| <code>returned</code> | <code>integer</code> | 当前这一页实际返回的条目数。 |
| <code>truncated</code> | <code>boolean</code> | 结果是否因超过上限而被截断。 |

### CcbWeatherTypeIdPage

<!-- ccb-lua-class:CcbWeatherTypeIdPage -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15477</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15477)

ccb 天气类型 ID的分页查询结果。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>items</code> | <code>GameId[]</code> | 当前页返回的结果数组。 |
| <code>total</code> | <code>integer</code> | 匹配条件的总条目数。 |
| <code>returned</code> | <code>integer</code> | 当前这一页实际返回的条目数。 |
| <code>truncated</code> | <code>boolean</code> | 结果是否因超过上限而被截断。 |

### CcbWeatherTypeSnapshot

<!-- ccb-lua-class:CcbWeatherTypeSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15493</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15493)

ccb 天气类型的只读状态快照。

**字段 (23):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 唯一标识 ID。 |
| <code>name</code> | <code>string</code> | 显示名称（或稳定名称）。 |
| <code>loaded</code> | <code>boolean</code> | 是否开启已加载。 |
| <code>symbol</code> | <code>string</code> | 在地图或列表中显示的单个字符符号（物品未填时默认 `?`）。 |
| <code>sun_symbol</code> | <code>string</code> | sun 符号的名称或 ID。 |
| <code>ranged_penalty</code> | <code>integer</code> | ranged 惩罚的数值。 |
| <code>sight_penalty</code> | <code>number</code> | 视线惩罚的数值。 |
| <code>light_modifier</code> | <code>integer</code> | 光照修正值（数值）。 |
| <code>light_multiplier</code> | <code>number</code> | 光照倍率的数值。 |
| <code>sun_multiplier</code> | <code>number</code> | sun 倍率的数值。 |
| <code>sound_attenuation</code> | <code>integer</code> | 音效 attenuation的数值。 |
| <code>dangerous</code> | <code>boolean</code> | 是否开启危险。 |
| <code>precipitation</code> | <code>&#x27;none&#x27;&#124;&#x27;very_light&#x27;&#124;&#x27;light&#x27;&#124;&#x27;heavy&#x27;</code> | 对应`precipitation`的配置项。 |
| <code>precipitation_mm_per_hour</code> | <code>number</code> | precipitation 毫米 per 小时的数值。 |
| <code>rains</code> | <code>boolean</code> | 是否开启`rains`。 |
| <code>temperature_modifier_c</code> | <code>number</code> | 温度修正值 c的数值。 |
| <code>priority</code> | <code>integer</code> | 优先级的数值。 |
| <code>tiles_animation</code> | <code>string</code> | 方格 animation的名称或 ID。 |
| <code>sound_category</code> | <code>&#x27;silent&#x27;&#124;&#x27;drizzle&#x27;&#124;&#x27;rainy&#x27;&#124;&#x27;rainstorm&#x27;&#124;&#x27;thunder&#x27;&#124;&#x27;flurries&#x27;&#124;&#x27;snowstorm&#x27;&#124;&#x27;snow&#x27;&#124;&#x27;portal_storm&#x27;&#124;&#x27;clear&#x27;&#124;&#x27;sunny&#x27;&#124;&#x27;cloudy&#x27;</code> | 对应音效分类的配置项。 |
| <code>duration_min</code> | [<code>TimeDuration</code>](entrypoint-and-core.md#timeduration) | 时长最小的持续时长。 |
| <code>duration_max</code> | [<code>TimeDuration</code>](entrypoint-and-core.md#timeduration) | 时长最大的持续时长。 |
| <code>required_weathers</code> | [<code>CcbWeatherTypeIdPage</code>](#ccbweathertypeidpage) | 对应必填 weathers的配置项。 |
| <code>sources</code> | [<code>CcbWeatherSourcePage</code>](#ccbweathersourcepage) | 对应`sources`的配置项。 |

### CcbWeatherWindOptions

<!-- ccb-lua-class:CcbWeatherWindOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15654</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15654)

配置ccb 天气风力时传入的选项表。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>speed_mph?</code> | <code>integer</code> | 速度 mph的数值。 |
| <code>direction_degrees?</code> | <code>integer</code> | 方向 degrees的数值。 |
| <code>clear_speed?</code> | <code>boolean</code> | 是否开启清除速度。 |
| <code>clear_direction?</code> | <code>boolean</code> | 是否开启清除方向。 |

### CcbWorldFindLocationOptions

<!-- ccb-lua-class:CcbWorldFindLocationOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:766</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L766)

配置ccb 世界查找位置时传入的选项表。

**字段 (8):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>min_radius?</code> | <code>integer</code> | 最小半径的数值。 |
| <code>max_radius?</code> | <code>integer</code> | 最大半径的数值。 |
| <code>target_min_radius?</code> | <code>integer</code> | 目标最小半径的数值。 |
| <code>target_max_radius?</code> | <code>integer</code> | 目标最大半径的数值。 |
| <code>distance_origin?</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | 距离原点的地图坐标。 |
| <code>outdoor_only?</code> | <code>boolean</code> | 是否开启outdoor 仅。 |
| <code>passable_only?</code> | <code>boolean</code> | 是否开启passable 仅。 |
| <code>allow_unloaded_candidates?</code> | <code>boolean</code> | 控制允许 unloaded 候选。 |

### CcbWorldFindLocationResult

<!-- ccb-lua-class:CcbWorldFindLocationResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:776</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L776)

ccb 世界查找位置的返回结果表。

**字段 (8):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>found</code> | <code>boolean</code> | 是否开启`found`。 |
| <code>selector</code> | <code>string</code> | 选择器的名称或 ID。 |
| <code>distant_map</code> | <code>boolean</code> | 是否开启distant 地图。 |
| <code>origin</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | 原点的地图坐标。 |
| <code>reason?</code> | <code>string</code> | 原因的名称或 ID。 |
| <code>anchor?</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | `anchor`的地图坐标。 |
| <code>position?</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | 坐标。 |
| <code>distance_from_origin?</code> | <code>integer</code> | 距离起始原点的数值。 |

### CcbWorldLocationCopyResult

<!-- ccb-lua-class:CcbWorldLocationCopyResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:614</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L614)

ccb 世界位置复制的返回结果表。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>source</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | 来源的地图坐标。 |
| <code>destination</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | 目标位置的地图坐标。 |
| <code>when</code> | [<code>TimePoint</code>](entrypoint-and-core.md#timepoint) | 条件的游戏时刻。 |
| <code>key?</code> | <code>string</code> | 键的名称或 ID。 |
| <code>keys</code> | <code>string[]</code> | 键列表。 |
| <code>events</code> | <code>integer</code> | 事件的数值。 |

### CcbWorldLocationRevertResult

<!-- ccb-lua-class:CcbWorldLocationRevertResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:607</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L607)

ccb 世界位置 revert的返回结果表。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>position</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | 坐标。 |
| <code>when</code> | [<code>TimePoint</code>](entrypoint-and-core.md#timepoint) | 条件的游戏时刻。 |
| <code>key?</code> | <code>string</code> | 键的名称或 ID。 |
| <code>keys</code> | <code>string[]</code> | 键列表。 |
| <code>events</code> | <code>integer</code> | 事件的数值。 |

### CcbWorldLocationSelector

<!-- ccb-lua-class:CcbWorldLocationSelector -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:762</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L762)

用于描述世界位置选择器的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>kind</code> | <code>string</code> | 类型的名称或 ID。 |
| <code>id?</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 唯一标识 ID。 |

### CcbWorldNearbyOptions

<!-- ccb-lua-class:CcbWorldNearbyOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:631</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L631)

配置ccb 世界附近时传入的选项表。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>min_radius?</code> | <code>integer</code> | 最小半径的数值。 |
| <code>max_radius?</code> | <code>integer</code> | 最大半径的数值。 |
| <code>offset?</code> | <code>integer</code> | 偏移的数值。 |
| <code>limit?</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>filters?</code> | <code>table&lt;string, any&gt;</code> | `filters`键值表。 |

### CcbWorldNearbyPoint

<!-- ccb-lua-class:CcbWorldNearbyPoint -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:592</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L592)

用于描述世界附近点的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>position</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | 坐标。 |
| <code>distance</code> | <code>integer</code> | 距离的数值。 |

### CcbWorldNearbyPointsPage

<!-- ccb-lua-class:CcbWorldNearbyPointsPage -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:596</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L596)

ccb 世界附近点列表的分页查询结果。

**字段 (9):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>items</code> | <code>CcbWorldNearbyPoint[]</code> | 当前页返回的结果数组。 |
| <code>origin</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | 原点的地图坐标。 |
| <code>min_radius</code> | <code>integer</code> | 最小半径的数值。 |
| <code>max_radius</code> | <code>integer</code> | 最大半径的数值。 |
| <code>offset</code> | <code>integer</code> | 偏移的数值。 |
| <code>limit</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>total</code> | <code>integer</code> | 匹配条件的总条目数。 |
| <code>returned</code> | <code>integer</code> | 当前这一页实际返回的条目数。 |
| <code>has_more</code> | <code>boolean</code> | 控制是否拥有 more。 |

### CcbWorldPlaceNameOverrideResult

<!-- ccb-lua-class:CcbWorldPlaceNameOverrideResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:834</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L834)

ccb 世界地点名称覆盖的返回结果表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>name</code> | <code>string</code> | 显示名称（或稳定名称）。 |
| <code>when</code> | [<code>TimePoint</code>](entrypoint-and-core.md#timepoint) | 条件的游戏时刻。 |
| <code>key</code> | <code>string</code> | 键的名称或 ID。 |

### CcbWorldPointsNearbyOptions

<!-- ccb-lua-class:CcbWorldPointsNearbyOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:586</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L586)

配置ccb 世界点列表附近时传入的选项表。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>min_radius?</code> | <code>integer</code> | 最小半径的数值。 |
| <code>max_radius?</code> | <code>integer</code> | 最大半径的数值。 |
| <code>offset?</code> | <code>integer</code> | 偏移的数值。 |
| <code>limit?</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |

### CcbWorldRegionOptions

<!-- ccb-lua-class:CcbWorldRegionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:622</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L622)

配置ccb 世界区域时传入的选项表。

**字段 (7):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>radius?</code> | <code>integer</code> | 搜索或作用半径（格数）。 |
| <code>radius_z?</code> | <code>integer</code> | 半径楼层 Z的数值。 |
| <code>offset?</code> | <code>integer</code> | 偏移的数值。 |
| <code>limit?</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>item_limit?</code> | <code>integer</code> | 物品上限（数值）。 |
| <code>field_limit?</code> | <code>integer</code> | 最多返回的场地效果条数。 |
| <code>filters?</code> | <code>table&lt;string, any&gt;</code> | `filters`键值表。 |

### CcbWorldRescheduleEventsResult

<!-- ccb-lua-class:CcbWorldRescheduleEventsResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:847</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L847)

ccb 世界重排事件的返回结果表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>key</code> | <code>string</code> | 键的名称或 ID。 |
| <code>matched</code> | <code>integer</code> | 匹配的数值。 |
| <code>when</code> | [<code>TimePoint</code>](entrypoint-and-core.md#timepoint) | 条件的游戏时刻。 |

### CcbWorldSpawnItemResult

<!-- ccb-lua-class:CcbWorldSpawnItemResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:739</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L739)

ccb 世界生成物品的返回结果表。

**字段 (7):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 唯一标识 ID。 |
| <code>requested</code> | <code>integer</code> | 请求的的数值。 |
| <code>added</code> | <code>integer</code> | `added`的数值。 |
| <code>rejected</code> | <code>integer</code> | `rejected`的数值。 |
| <code>count_by_charges</code> | <code>boolean</code> | 是否开启数量按充能次数。 |
| <code>instances</code> | <code>integer</code> | `instances`的数值。 |
| <code>items</code> | <code>CcbWorldSpawnedItem[]</code> | 当前页返回的结果数组。 |

### CcbWorldSpawnedItem

<!-- ccb-lua-class:CcbWorldSpawnedItem -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:732</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L732)

用于描述世界 spawned 物品的平台接口或数据结构。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>handle</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | 目标对象的临时句柄。 |
| <code>uid</code> | <code>integer</code> | 唯一编号的数值。 |
| <code>id</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 唯一标识 ID。 |
| <code>name</code> | <code>string</code> | 显示名称（或稳定名称）。 |
| <code>charges</code> | <code>integer</code> | 充能次数（数值）。 |

### CcbWorldTransformRadiusOptions

<!-- ccb-lua-class:CcbWorldTransformRadiusOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:792</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L792)

配置ccb 世界变形半径时传入的选项表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>delay?</code> | [<code>TimeDuration</code>](entrypoint-and-core.md#timeduration) | 延迟的持续时长。 |
| <code>key?</code> | <code>string</code> | 键的名称或 ID。 |

### CcbWorldTransformRadiusResult

<!-- ccb-lua-class:CcbWorldTransformRadiusResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:796</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L796)

ccb 世界变形半径的返回结果表。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>position</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | 坐标。 |
| <code>radius</code> | <code>integer</code> | 搜索或作用半径（格数）。 |
| <code>transform</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 变形的游戏 ID。 |
| <code>scheduled</code> | <code>boolean</code> | 是否开启`scheduled`。 |
| <code>when?</code> | [<code>TimePoint</code>](entrypoint-and-core.md#timepoint) | 条件的游戏时刻。 |
| <code>key?</code> | <code>string</code> | 键的名称或 ID。 |

### CcbWorldVehicleQueryOptions

<!-- ccb-lua-class:CcbWorldVehicleQueryOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:638</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L638)

配置ccb 世界载具查询时传入的选项表。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | 偏移的数值。 |
| <code>limit?</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>uses_energy?</code> | <code>boolean</code> | 是否开启uses 能量。 |
| <code>filters?</code> | <code>table&lt;string, any&gt;</code> | `filters`键值表。 |

### CcbZoneCreateOptions

<!-- ccb-lua-class:CcbZoneCreateOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15812</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15812)

配置ccb 区域创建时传入的选项表。

**字段 (8):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>name</code> | <code>string</code> | 显示名称（或稳定名称）。 |
| <code>type</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 类型的游戏 ID。 |
| <code>faction?</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 派系的游戏 ID。 |
| <code>start</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | 开始的地图坐标。 |
| <code>end</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | 结束的地图坐标。 |
| <code>invert?</code> | <code>boolean</code> | 是否开启反转。 |
| <code>enabled?</code> | <code>boolean</code> | 是否启用。 |
| <code>kind</code> | <code>&#x27;global&#x27;&#124;&#x27;personal&#x27;</code> | 对应类型的配置项。 |

### CcbZoneListOptions

<!-- ccb-lua-class:CcbZoneListOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15761</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15761)

配置ccb 区域列表时传入的选项表。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | 偏移的数值。 |
| <code>limit?</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>query?</code> | <code>string</code> | 查询的名称或 ID。 |
| <code>faction?</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 派系的游戏 ID。 |
| <code>type?</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 类型的游戏 ID。 |
| <code>kind?</code> | <code>&#x27;global&#x27;&#124;&#x27;personal&#x27;&#124;&#x27;vehicle&#x27;</code> | 对应类型的配置项。 |

### CcbZoneListPage

<!-- ccb-lua-class:CcbZoneListPage -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15802</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15802)

ccb 区域列表的分页查询结果。

**字段 (8):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>items</code> | <code>CcbZoneSnapshot[]</code> | 当前页返回的结果数组。 |
| <code>faction</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 派系的游戏 ID。 |
| <code>position?</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | 坐标。 |
| <code>offset</code> | <code>integer</code> | 偏移的数值。 |
| <code>limit</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>total</code> | <code>integer</code> | 匹配条件的总条目数。 |
| <code>returned</code> | <code>integer</code> | 当前这一页实际返回的条目数。 |
| <code>has_more</code> | <code>boolean</code> | 控制是否拥有 more。 |

### CcbZoneMutationResult

<!-- ccb-lua-class:CcbZoneMutationResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15822</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15822)

ccb 区域突变的返回结果表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>changed</code> | <code>boolean</code> | 是否开启变更。 |
| <code>zone</code> | [<code>CcbZoneSnapshot</code>](#ccbzonesnapshot) | 对应区域的配置项。 |

### CcbZoneOptionDescription

<!-- ccb-lua-class:CcbZoneOptionDescription -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15769</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15769)

用于描述区域选项说明的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>label</code> | <code>string</code> | 界面上显示的按钮或选项文字。 |
| <code>value</code> | <code>string</code> | 操作成功时返回的具体结果数据。 |

### CcbZoneOptionPage

<!-- ccb-lua-class:CcbZoneOptionPage -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15773</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15773)

ccb 区域选项的分页查询结果。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>items</code> | <code>CcbZoneOptionDescription[]</code> | 当前页返回的结果数组。 |
| <code>total</code> | <code>integer</code> | 匹配条件的总条目数。 |
| <code>returned</code> | <code>integer</code> | 当前这一页实际返回的条目数。 |
| <code>truncated</code> | <code>boolean</code> | 结果是否因超过上限而被截断。 |

### CcbZoneRemoveResult

<!-- ccb-lua-class:CcbZoneRemoveResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15826</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15826)

ccb 区域移除的返回结果表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>removed</code> | <code>boolean</code> | 是否开启已移除。 |
| <code>zone</code> | [<code>CcbZoneSnapshot</code>](#ccbzonesnapshot) | 对应区域的配置项。 |

### CcbZoneSnapshot

<!-- ccb-lua-class:CcbZoneSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15782</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15782)

ccb 区域的只读状态快照。

**字段 (18):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>token</code> | [<code>ZoneToken</code>](content.md#zonetoken) | 对应令牌的配置项。 |
| <code>name</code> | <code>string</code> | 显示名称（或稳定名称）。 |
| <code>type</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 类型的游戏 ID。 |
| <code>type_name</code> | <code>string</code> | 类型名称。 |
| <code>faction</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 派系的游戏 ID。 |
| <code>start</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | 开始的地图坐标。 |
| <code>end</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | 结束的地图坐标。 |
| <code>relative_start?</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | relative 开始的地图坐标。 |
| <code>relative_end?</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | relative 结束的地图坐标。 |
| <code>center</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | 中心的地图坐标。 |
| <code>invert</code> | <code>boolean</code> | 是否开启反转。 |
| <code>temporarily_disabled</code> | <code>boolean</code> | 是否开启temporarily 已禁用。 |
| <code>displayed</code> | <code>boolean</code> | 是否开启`displayed`。 |
| <code>vehicle</code> | <code>boolean</code> | 是否开启载具。 |
| <code>kind</code> | <code>&#x27;global&#x27;&#124;&#x27;personal&#x27;&#124;&#x27;vehicle&#x27;</code> | 对应类型的配置项。 |
| <code>enabled</code> | <code>boolean</code> | 是否启用。 |
| <code>has_options</code> | <code>boolean</code> | 控制是否拥有选项。 |
| <code>options</code> | [<code>CcbZoneOptionPage</code>](#ccbzoneoptionpage) | 对应选项的配置项。 |

### CcbZoneTypeListOptions

<!-- ccb-lua-class:CcbZoneTypeListOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15748</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15748)

配置ccb 区域类型列表时传入的选项表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | 偏移的数值。 |
| <code>limit?</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>query?</code> | <code>string</code> | 查询的名称或 ID。 |

### CcbZoneTypePage

<!-- ccb-lua-class:CcbZoneTypePage -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15753</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15753)

ccb 区域类型的分页查询结果。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>items</code> | <code>CcbZoneTypeSnapshot[]</code> | 当前页返回的结果数组。 |
| <code>offset</code> | <code>integer</code> | 偏移的数值。 |
| <code>limit</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>total</code> | <code>integer</code> | 匹配条件的总条目数。 |
| <code>returned</code> | <code>integer</code> | 当前这一页实际返回的条目数。 |
| <code>has_more</code> | <code>boolean</code> | 控制是否拥有 more。 |

### CcbZoneTypeSnapshot

<!-- ccb-lua-class:CcbZoneTypeSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15744</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15744)

ccb 区域类型的只读状态快照。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 唯一标识 ID。 |
| <code>name</code> | <code>string</code> | 显示名称（或稳定名称）。 |
