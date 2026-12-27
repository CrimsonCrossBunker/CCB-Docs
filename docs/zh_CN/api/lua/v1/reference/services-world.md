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
translation_source_fingerprint: d4d4d7e61fceb12cc8eddcdb29014b9c734ca3eeb4ef89f2ed1b0f37789cd533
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

[Mod API 首页](../index.md) · [常用写法速查](../cheatsheet.md) · [游戏事件列表](../hooks-reference.md) · [全部类与函数索引](class-index.md) · 配套教程: [局部地图、坐标与建筑生成](../../../../mods/local-map-and-mapgen.md) · [大地图、功能区与天气气候](../../../../mods/overmap-zones-and-weather.md) · [载具改装与近地轨道太空](../../../../mods/vehicles-and-space.md)

<!-- ccb-lua-api-v1-summary: total_classes=1494 total_functions=2098 volume_classes=120 volume_functions=183 -->

> **小提醒：** 大多数操作函数返回带 `ok = true/false` 的结果（`CcbResult`）；`nearby` / `visible_monsters` 这类查询成功时直接返回列表表，出错时才返回 `{ ok = false, error = ... }`。详情见 [接口返回值与常见坑](services-contracts.md)。

**在主角脚下刷出 1 瓶净水**

```lua
local ccb = require("ccb")
local avatar = ccb.services.handles.avatar()
if avatar and avatar:is_valid() then
    -- 先读取主角所在的局部三维坐标，再在该格生成 1 份净水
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

## 模块与函数详解

### `ccb.services.world` {#ccbworldapi}

<!-- ccb-lua-class:CcbWorldApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:644</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L644)

操作当前局部地图世界的服务：刷物品、查视线、光亮、场强、附近物品和地点搜索。

**函数与方法 (25):**

<!-- ccb-lua-function:CcbWorldApi.bounds -->
#### `ccb.services.world.bounds()` {#ccbworldapi-bounds}

读取当前已加载现实泡泡（Reality Bubble）在玩家所在 Z 层上的绝对地图格坐标边界与尺寸快照。

- **参数**
    - 无需传参
- **返回值**
    - 返回包含现实泡泡边界信息的快照表 `{ minimum, maximum, map_squares, submaps, z }`，其中 `minimum` 与 `maximum` 为绝对地图格坐标（`abs_ms`），`map_squares` 与 `submaps` 分别为单边地图格数与子地图数。

<!-- ccb-lua-function:CcbWorldApi.dimension -->
#### `ccb.services.world.dimension()` {#ccbworldapi-dimension}

获取当前激活世界所属的维度前缀标识符。当玩家处于默认的主世界维度时返回空字符串 `""`。

- **参数**
    - 无需传参
- **返回值**
    - 返回当前维度的前缀字符串（主世界维度为空字符串 `""`）。

<!-- ccb-lua-function:CcbWorldApi.emit -->
#### `ccb.services.world.emit(position, emission, chance)` {#ccbworldapi-emit}

在当前已加载地图的指定绝对坐标格上触发一次原生的场地释放源（`emit_field`，如烟雾、毒气或酸液喷射）。仅可在可写回调阶段运行，且目标坐标必须处于当前激活地图边界之内。

- **参数**
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 释放场地的目标位置，必须为当前已加载地图内的绝对地图格坐标（`abs_ms` `TripointCoord`）。
    - `emission`（<code>string</code>）— 已注册的有效原生释放源 ID 字符串（`emit_id`，长度 1 至 256 字节）。
    - `chance`（<code>number</code>，可选）— 可选的概率倍率浮点数（`0..1000` 内的有限数）；省略时默认为 `1.0`。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为表 `{ emission, position, chance }`，回显本次触发的释放源 ID、坐标与生效概率倍率。

<!-- ccb-lua-function:CcbWorldApi.field_strength -->
#### `ccb.services.world.field_strength(position, field)` {#ccbworldapi-field_strength}

查询当前已加载地图指定坐标格上某种场地（如火焰、烟雾、血迹、毒气）的当前强度等级。

- **参数**
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 要查询的位置，必须为当前已加载地图内的绝对地图格坐标（`abs_ms` `TripointCoord`）。
    - `field`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要查询的场地类型 ID，底层要求传入有效的 `GameId<field>`。
- **返回值**
    - 返回整数场地强度等级；当该坐标上不存在此种场地时返回 `0`。

<!-- ccb-lua-function:CcbWorldApi.find_location -->
#### `ccb.services.world.find_location(origin, selector, options)` {#ccbworldapi-find_location}

从指定绝对地图格原点出发执行两阶段位置搜索：先按可选选择器定位匹配锚点，再围绕锚点随机采样符合户外/可通行限制的目标格，最后叠加坐标偏移。若 `origin` 位于当前现实泡泡之外，会自动加载临时脱离地图进行搜索（当选择器为怪物或物种时还会在临时地图内短暂生成并清理非本地怪物以供匹配），不会移动当前主地图。

- **参数**
    - `origin`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 搜索区域的显式中心起点，必须为绝对地图格坐标（`abs_ms` `TripointCoord`）。
    - `selector`（[<code>CcbWorldLocationSelector</code>](#ccbworldlocationselector)，可选）— 可选的 `CcbWorldLocationSelector` 表 `{ kind, id? }`：`kind` 取 `'terrain'`、`'furniture'`、`'field'`、`'trap'`、`'monster'`、`'species'`、`'npc'` 或 `'zone'`，`id` 为对应种类的可选 `GameId`（`'npc'` 对应 `GameId<npc_class>`，省略 `id` 则匹配该类别任意非空实例）；传入 `nil` 或省略时跳过锚点搜索，直接将 `origin` 作为锚点。
    - `options`（[<code>CcbWorldFindLocationOptions</code>](#ccbworldfindlocationoptions)，可选）— 可选的 `CcbWorldFindLocationOptions` 表，支持锚点搜索半径 `target_min_radius`/`target_max_radius`（`0..1000`，默认 `0`）、最小距离参照点 `distance_origin`（`abs_ms`）、随机落点半径 `min_radius`/`max_radius`（`0..1000`，默认 `0`）、采样尝试次数 `random_attempts`（`1..1000`，默认 `25`）、坐标微调 `x_adjust`/`y_adjust`/`z_adjust`、`z_override`、`outdoor_only`、`passable_only` 及 `allow_unloaded_candidates`（默认 `false`）；省略时直接以锚点本身（无偏移与过滤）作为结果。
- **返回值**
    - 直接返回 `CcbWorldFindLocationResult` 表 `{ found, selector, distant_map, origin, reason?, anchor?, position?, distance_from_origin? }`：找到时 `found = true` 且 `position` 为最终的 `abs_ms` 坐标；未找到时 `found = false` 并由 `reason` 指出原因（如 `'selector_not_found'` 或 `'no_valid_random_position'`）。

<!-- ccb-lua-function:CcbWorldApi.has_line_of_sight -->
#### `ccb.services.world.has_line_of_sight(first, second, range, with_fields)` {#ccbworldapi-has_line_of_sight}

按引擎原生视线规则（`map::sees`）检测当前已加载地图内两个绝对地图格坐标之间是否视线通畅。

- **参数**
    - `first`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 视线起点的绝对地图格坐标（`abs_ms` `TripointCoord`，须在当前激活地图内）。
    - `second`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 视线终点的绝对地图格坐标（`abs_ms` `TripointCoord`，须在当前激活地图内）。
    - `range`（<code>integer</code>，可选）— 可选的最大视野距离整数（`0..MAX_VIEW_DISTANCE`，通常上限为 60）；省略时默认取引擎最大视野距离 `MAX_VIEW_DISTANCE`。
    - `with_fields`（<code>boolean</code>，可选）— 可选布尔值，计算视线遮挡时是否将烟雾等遮光场地考虑在内；省略时默认为 `true`。
- **返回值**
    - 返回布尔值；起点可在给定视距与场地遮挡规则下看到终点时为 `true`，否则为 `false`。

<!-- ccb-lua-function:CcbWorldApi.items_nearby -->
#### `ccb.services.world.items_nearby(origin, options)` {#ccbworldapi-items_nearby}

在当前已加载地图的指定半径环域内搜索顶层地面物品，按 `(z, y, x, uid)` 确定性排序后返回分页快照与实时句柄。注意 `max_radius` 默认为 `0`，因此若不在 `options` 中显式增大 `max_radius`，默认只会检索 `origin` 这一格上的地面物品。

- **参数**
    - `origin`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 搜索中心的绝对地图格坐标（`abs_ms` `TripointCoord`，须在当前已加载地图内）。
    - `options`（[<code>CcbWorldNearbyOptions</code>](#ccbworldnearbyoptions)，可选）— 可选的 `CcbWorldNearbyOptions` 表：支持 `min_radius`/`max_radius`（`0..1000`，默认均为 `0`）、`offset`（`0..1000000`，默认 `0`）、`limit`（`0..1024`，默认 `128`）以及 `filters`（由 0 至 128 个过滤描述表组成的稠密数组，每项可按 `id`、`id_blacklist`、`category`、`material`、`flags`、`excluded_flags`、`uses_energy`、`is_chargeable` 等筛选，满足任一描述表即入选）；省略时仅返回 `origin` 格最多 128 件地面物品。
- **返回值**
    - 返回分页结果表 `{ items, origin, min_radius, max_radius, offset, limit, total, returned, has_more }`，其中 `items` 每项包含 `{ handle, uid, id, name, position, distance, charges, count_by_charges, active }`。

<!-- ccb-lua-function:CcbWorldApi.light_level -->
#### `ccb.services.world.light_level(position)` {#ccbworldapi-light_level}

读取当前已加载地图指定绝对地图格坐标处的综合光照强度数值（`map::light_at`）。

- **参数**
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 要测量的目标位置，必须为当前已加载地图内的绝对地图格坐标（`abs_ms` `TripointCoord`）。
- **返回值**
    - 返回截断为整数的原生综合光照强度值。

<!-- ccb-lua-function:CcbWorldApi.override_place_name -->
#### `ccb.services.world.override_place_name(name, duration, key)` {#ccbworldapi-override_place_name}

向定时事件队列压入一个原生界面地名覆盖事件（`OVERRIDE_PLACE`），在给定持续时间内覆盖界面显示的当前地点名称。引擎不会自动翻译传入文本，若需多语言支持请在传入前先行翻译；到期时间按“当前时间 + `duration` + 1 秒”计算（仅在超出 `time_point` 极值时饱和截断）。

- **参数**
    - `name`（<code>string</code>）— 要显示的覆盖地名字符串（允许空字符串、含 NUL 字节或任意长度文本）。
    - `duration`（[<code>TimeDuration</code>](entrypoint-and-core.md#timeduration)）— 覆盖持续时长（`TimeDuration`，支持包括 `0` 与负数在内的全部原生有符号整数回合时长）。
    - `key`（<code>string</code>，可选）— 可选的原生定时事件键名字符串，供后续通过 `reschedule_events` 批量改期；省略时默认为空字符串 `""`。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为 `CcbWorldPlaceNameOverrideResult` 表 `{ name, when, key }`，其中 `when` 为计算出的事件到期 `TimePoint`。

<!-- ccb-lua-function:CcbWorldApi.points_nearby -->
#### `ccb.services.world.points_nearby(origin, options)` {#ccbworldapi-points_nearby}

围绕给定的绝对地图格原点，按由近及远的切比雪夫距离顺序（`closest_points_first`）分页枚举环域内的绝对地图格坐标。此函数为纯几何坐标生成，不要求 `origin` 或返回坐标处于当前已加载的现实泡泡内；注意 `max_radius` 默认为 `0`。

- **参数**
    - `origin`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 枚举中心的显式绝对地图格坐标（`abs_ms` `TripointCoord`）。
    - `options`（[<code>CcbWorldPointsNearbyOptions</code>](#ccbworldpointsnearbyoptions)，可选）— 可选的 `CcbWorldPointsNearbyOptions` 分页与半径配置表：支持 `min_radius`（默认 `0`，上限 `1000`）、`max_radius`（默认 `0`，上限 `1000`）、`offset`（默认 `0`，上限 `1000000`）与 `limit`（默认 `128`，上限 `1024`）；省略时仅返回 `origin` 自身（距离 `0`）。
- **返回值**
    - 直接返回 `CcbWorldNearbyPointsPage` 表 `{ items, origin, min_radius, max_radius, offset, limit, total, returned, has_more }`，其中 `items` 为 `{ position = TripointCoord, distance = integer }` 数组。

<!-- ccb-lua-function:CcbWorldApi.region -->
#### `ccb.services.world.region(center, options)` {#ccbworldapi-region}

对当前已加载地图中以 `center` 为中心的三维矩形区域执行批量切片快照，按 `(z, y, x)` 顺序分页返回每个地图格的详细状态。每个格子的快照均包含地形、家具、陷阱、室内外与通行性、移动消耗、光照、场地列表、地面物品列表及所在格载具信息。

- **参数**
    - `center`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 区域中心的绝对地图格坐标（`abs_ms` `TripointCoord`，必须位于当前已加载地图内）。
    - `options`（[<code>CcbWorldRegionOptions</code>](#ccbworldregionoptions)，可选）— 可选的 `CcbWorldRegionOptions` 表，实际支持水平半径 `radius`（`0..30`，默认 `10`）、垂直层半径 `radius_z`（`0..5`，默认 `0`）、分页偏移 `offset`（`0..1000000`，默认 `0`）、单页格数上限 `limit`（`0..1024`，默认 `128`）、每格物品上限 `item_limit`（`0..128`，默认 `32`）及每格场地上限 `field_limit`（`0..128`，默认 `32`；注意底层不支持 `filters` 键）；省略时使用上述默认值。
- **返回值**
    - 返回分页区域快照表 `{ items, total, offset, limit, returned, has_more, radius, radius_z }`，其中 `items` 为各已加载地图格的独立状态快照表数组。

<!-- ccb-lua-function:CcbWorldApi.remove_item -->
#### `ccb.services.world.remove_item(position, handle)` {#ccbworldapi-remove_item}

从当前已加载地图的指定绝对地图格上精确移除一件顶层地面物品实例。若该句柄指向的物品已失效，或并非位于该坐标格顶层地面堆叠中（例如已被捡起或装在容器内），会返回 `wrong_location` 等错误而不会误删同类型其他物品。

- **参数**
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 物品所在的绝对地图格坐标（`abs_ms` `TripointCoord`，须在当前已加载地图内）。
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 待移除的顶层地图物品实时 `GameHandle`。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为表 `{ uid, id, name, removed = true }`，记录被移除物品的实例 UID、`GameId<item>` 与显示名称。

<!-- ccb-lua-function:CcbWorldApi.remove_trap -->
#### `ccb.services.world.remove_trap(position)` {#ccbworldapi-remove_trap}

通过原生 `map::remove_trap` 清除当前已加载地图指定绝对地图格上布置的陷阱。必须在可写回调阶段运行，且目标坐标须位于当前激活地图范围内。

- **参数**
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 要移除陷阱的绝对地图格坐标（`abs_ms` `TripointCoord`）。
- **返回值**
    - 无返回值。

<!-- ccb-lua-function:CcbWorldApi.reschedule_events -->
#### `ccb.services.world.reschedule_events(key, delay)` {#ccbworldapi-reschedule_events}

查找世界定时事件队列中所有键名与 `key` 完全一致的待触发事件，并将它们的到期时间统一重置为“当前时间 + `delay`”。重设时间采用无额外 1 秒偏移的原生公式（仅在超出 `time_point` 极值时饱和截断）；即使当前没有任何匹配事件也会正常返回 `matched = 0`。

- **参数**
    - `key`（<code>string</code>）— 要精确匹配的原生定时事件键名字符串（允许空字符串或任意长度字符串）。
    - `delay`（[<code>TimeDuration</code>](entrypoint-and-core.md#timeduration)）— 从当前回合重新起算的延迟时长（`TimeDuration`，支持 `0`、负数及超长持续时间）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为 `CcbWorldRescheduleEventsResult` 表 `{ key, matched, when }`，其中 `matched` 为被改期的事件数量，`when` 为新设定的目标 `TimePoint`。

<!-- ccb-lua-function:CcbWorldApi.schedule_location_copy -->
#### `ccb.services.world.schedule_location_copy(source, destination, delay, key)` {#ccbworldapi-schedule_location_copy}

抓取一个已存在源大地图格（OMT）的 4 张子地图快照，平移其中的连线物品坐标后，预约在指定延迟后覆盖到目标大地图格上。源 OMT 的 4 张子地图必须已经存在或可从存档加载（缺失时不会自动生成，而是直接报错）；目标 OMT 若尚未生成则会先生成再排队 4 个 `REVERT_SUBMAP` 事件（到期时间为当前时间 + `delay` + 1 秒），成功后还会复制传送锚点（translocator）并使目标层地图缓存失效。若 `key` 传入生成函数且中途抛错，先前已入队的子地图事件不会回滚。

- **参数**
    - `source`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 作为快照来源的绝对大地图格坐标（`abs_omt` `TripointCoord`，底层亦接受投影自 `abs_ms` 的绝对坐标）。
    - `destination`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 接收复制内容的绝对大地图格目标坐标（`abs_omt` `TripointCoord`，亦接受 `abs_ms` 自动投影）。
    - `delay`（[<code>TimeDuration</code>](entrypoint-and-core.md#timeduration)）— 预约生效的延迟时长（`TimeDuration`，支持 `0`、负数及超长持续时间）。
    - `key`（<code>string|fun():string</code>，可选）— 可选的定时事件键名字符串，或按 `x` 后 `y` 顺序为 4 张子地图分别同步求值一次的无参函数 `fun(): string`（该函数不会被持久化保留）；省略或传 `nil` 时使用空字符串 `""`。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为 `CcbWorldLocationCopyResult` 表 `{ source, destination, when, key?, keys, events }`，其中 `events` 恒为 `4`，`keys` 为按子地图顺序排列的 4 个事件键名数组。

<!-- ccb-lua-function:CcbWorldApi.schedule_location_revert -->
#### `ccb.services.world.schedule_location_revert(position, delay, key)` {#ccbworldapi-schedule_location_revert}

立即拍摄指定大地图格（OMT）内 4 张子地图的当前状态快照并持久化到世界数据中，预约在给定延迟后将该地点恢复至拍摄时的原貌。若该 OMT 尚未生成会先加载/生成再抓取快照；到期恢复（当前时间 + `delay` + 1 秒）会还原地形、家具、陷阱、地面物品、植物生长时间戳、有限液体充能与装饰信息。若 `key` 传入回调生成函数且中途失败，早先已排队的子地图恢复事件不会回滚。

- **参数**
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 要拍摄快照并预约复原的绝对大地图格坐标（`abs_omt` `TripointCoord`，底层亦接受 `abs_ms` 自动投影）。
    - `delay`（[<code>TimeDuration</code>](entrypoint-and-core.md#timeduration)）— 距离复原触发的延迟时长（`TimeDuration`，支持包括 `0` 与负数在内的全部有符号整数回合范围）。
    - `key`（<code>string|fun():string</code>，可选）— 可选的定时事件键名字符串，或按 `x` 后 `y` 顺序为 4 张子地图各同步求值一次的无参函数 `fun(): string`；省略或传 `nil` 时使用空字符串 `""`。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为 `CcbWorldLocationRevertResult` 表 `{ position, when, key?, keys, events }`，其中 `events` 恒为 `4`，`keys` 为 4 张子地图各自的事件键名。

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
  -- 读取主角当前三维坐标并在脚下生成 1 件物品（满格时允许溢出到邻格）
  local snap = ccb.services.creatures.snapshot(avatar)
  if snap.ok then
      local id = ccb.services.types.id("itype", "my_mod_charm")
      ccb.services.world.spawn_item(snap.value.position, id, 1, true)
  end
  ```

<!-- ccb-lua-function:CcbWorldApi.spawn_item_group -->
#### `ccb.services.world.spawn_item_group(position, group, flags)` {#ccbworldapi-spawn_item_group}

对指定物品组（`item_group`）执行一次原生抽样，并将生成的物品放置到世界地图的指定绝对地图格坐标上。若目标坐标位于当前现实泡泡外，会自动加载临时 `tinymap` 完成落点写入（此时返回条目中的实时 `handle` 为 `nil`）；单次抽样若超过 256 件顶层物品则返回 `result_limit` 错误。

- **参数**
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 放置生成物品的绝对地图格坐标（`abs_ms` `TripointCoord`）。
    - `group`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要抽样的物品组 ID，类型为有效的 `GameId<item_group>`。
    - `flags`（<code>string[]</code>，可选）— 可选的附加标签稠密数组（1 至 128 项），注意底层要求数组元素为 `GameId<json_flag>`（而非裸字符串）；省略时不附加额外标签。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为表 `{ position, loaded, generated, added, rejected, items }`，其中 `items` 为已放置物品的 `{ handle?, uid, id, name, charges }` 数组。

<!-- ccb-lua-function:CcbWorldApi.spawn_item_in_container -->
#### `ccb.services.world.spawn_item_in_container(position, contents, quantity, container, flags)` {#ccbworldapi-spawn_item_in_container}

在世界地图的指定绝对地图格坐标上生成一个新容器，并在其 `CONTAINER` 口袋内装入指定充能数/数量的内容物。支持在当前已加载现实泡泡内直接生成（返回实时 `GameHandle`），也支持向泡泡外的远端坐标通过临时 `tinymap` 写入（远端写入时 `handle` 为 `nil`）。

- **参数**
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 放置容器的绝对地图格坐标（`abs_ms` `TripointCoord`）。
    - `contents`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 装入容器内部的物品类型 ID，类型为有效的 `GameId<item>`。
    - `quantity`（<code>integer</code>）— 赋给内部物品 `charges` 的正整数数量或充能数（`1..1000000`）。
    - `container`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 外层容器的物品类型 ID，类型为有效的 `GameId<item>`。
    - `flags`（<code>string[]</code>，可选）— 可选的附加标签稠密数组（1 至 128 项），底层要求元素为 `GameId<json_flag>`，会附加在内部物品 `contents` 上；省略时不附加额外标签。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为表 `{ position, loaded, generated, added, rejected, items }`，其中 `items` 记录成功落地的容器条目 `{ handle?, uid, id, name, charges }`。

<!-- ccb-lua-function:CcbWorldApi.tile_has_flag -->
#### `ccb.services.world.tile_has_flag(position, layer, flag)` {#ccbworldapi-tile_has_flag}

检测当前已加载地图中指定绝对地图格的地形层或家具层是否带有某个原生属性标签（如 `'TRANSPARENT'`、`'FLAMMABLE'`、`'INDOORS'`）。

- **参数**
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 要检查的绝对地图格坐标（`abs_ms` `TripointCoord`，须在当前已加载地图内）。
    - `layer`（<code>string</code>）— 要检查的图层名称字符串；注意底层仅接受 `'terrain'` 或 `'furniture'`（传入 `'any'` 等其他值会抛出参数错误）。
    - `flag`（<code>string</code>）— 原生地形或家具标签名称字符串（长度 1 至 256 字节，不得包含控制字符）。
- **返回值**
    - 返回布尔值；所选图层带有该原生标签时为 `true`，否则为 `false`。

<!-- ccb-lua-function:CcbWorldApi.to_absolute -->
#### `ccb.services.world.to_absolute(position)` {#ccbworldapi-to_absolute}

将相对于当前现实泡泡原点的局部坐标（`bub_ms` 或 `bub_sm`）换算为同尺度的世界绝对坐标（`abs_ms` 或 `abs_sm`）。

- **参数**
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 以现实泡泡为原点的局部地图格（`bub_ms`）或局部子地图（`bub_sm`）`TripointCoord`。
- **返回值**
    - 返回保持相同尺度（地图格或子地图）的世界绝对坐标 `TripointCoord`。

<!-- ccb-lua-function:CcbWorldApi.to_bubble -->
#### `ccb.services.world.to_bubble(position)` {#ccbworldapi-to_bubble}

将世界绝对坐标（`abs_ms` 或 `abs_sm`）换算为相对于当前激活地图现实泡泡原点的同尺度局部坐标（`bub_ms` 或 `bub_sm`）。

- **参数**
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 世界绝对地图格（`abs_ms`）或绝对子地图（`abs_sm`）`TripointCoord`。
- **返回值**
    - 返回保持相同尺度的现实泡泡局部坐标 `TripointCoord`。

<!-- ccb-lua-function:CcbWorldApi.transform_line -->
#### `ccb.services.world.transform_line(first, second, transform_id)` {#ccbworldapi-transform_line}

沿当前已加载地图内两点之间的原生连线（`line_to`）逐格应用已注册的地形/家具变换规则（`ter_furn_transform`），并统计实际发生地形或家具变化的格数。连线跨度最长不得超过 4096 格。

- **参数**
    - `first`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 连线起点的绝对地图格坐标（`abs_ms` `TripointCoord`，须在当前已加载地图内）。
    - `second`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 连线终点的绝对地图格坐标（`abs_ms` `TripointCoord`，须在当前已加载地图内）。
    - `transform_id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要应用的地形家具变换规则 ID，底层要求传入有效的 `GameId<terrain_furniture_transform>`。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为表 `{ first, second, tiles, changed, transform }`，分别记录起止坐标、连线覆盖总格数、实际发生变化的格数及所用变换 ID。

<!-- ccb-lua-function:CcbWorldApi.transform_radius -->
#### `ccb.services.world.transform_radius(position, radius, transform, options)` {#ccbworldapi-transform_radius}

以指定绝对地图格为圆心，在给定半径内立即执行或延时预约一次原生的地形/家具变换（`ter_furn_transform`）。立即执行时若作用范围超出当前现实泡泡，会自动加载脱离地图完成变换；若通过 `options.delay` 指定了正数延迟，则会注册为 `TRANSFORM_RADIUS` 定时事件（在当前时间 + `delay` + 1 秒触发）；带权重的随机变换结果继续使用引擎原生 RNG。

- **参数**
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 变换圆心的显式绝对地图格坐标（`abs_ms` `TripointCoord`）。
    - `radius`（<code>integer</code>）— 变换作用半径整数，取值范围为 `0..60`。
    - `transform`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 已注册的地形家具变换规则 ID，类型为有效的 `GameId<terrain_furniture_transform>`。
    - `options`（[<code>CcbWorldTransformRadiusOptions</code>](#ccbworldtransformradiusoptions)，可选）— 可选的 `CcbWorldTransformRadiusOptions` 表：支持 `delay`（`TimeDuration`，`0` 回合至 `10000` 天，默认 `0` 即立即生效）与 `key`（定时事件键名字符串，最长 256 字节，默认为空字符串）；省略时立即在现场执行变换。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为 `CcbWorldTransformRadiusResult` 表 `{ position, radius, transform, scheduled, when?, key? }`，延时预约时 `scheduled = true` 并附带触发时间 `when` 与事件 `key`。

<!-- ccb-lua-function:CcbWorldApi.vehicles -->
#### `ccb.services.world.vehicles(options)` {#ccbworldapi-vehicles}

列举当前激活地图内所有已加载的载具，按锚点绝对坐标 `(z, y, x)` 排序后分页返回每辆载具的实时句柄与基础摘要。

- **参数**
    - `options`（[<code>CcbWorldVehicleQueryOptions</code>](#ccbworldvehiclequeryoptions)，可选）— 可选的分页配置表，注意底层实际仅接受非负整数 `offset`（默认 `0`，上限 `1000000`）与 `limit`（默认 `64`，上限 `256`；传入其他未知字段会报错）；省略时从头返回最多 64 辆载具。
- **返回值**
    - 返回分页结果表 `{ items, total, offset, limit, returned, has_more }`，其中 `items` 每项为 `{ handle = GameHandle, name = string, prototype = string, position = TripointCoord }`。

### `ccb.services.map` {#ccbmapapi}

<!-- ccb-lua-class:CcbMapApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:561</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L561)

读取和修改当前局部地图方格的地形、家具、陷阱与快照。

**函数与方法 (4):**

<!-- ccb-lua-function:CcbMapApi.edit -->
#### `ccb.services.map.edit(tile, expected_revision, changes)` {#ccbmapapi-edit}

基于乐观并发修订号（`expected_revision`），对已加载的单个地图格执行带自动回滚保障的地形、家具、陷阱与场地状态修改。提交前会验证令牌有效性、版本号一致性以及场地相态合法性（例如禁止在无地板悬空格放置非气体场、禁止在可游泳水格放置液体场，且拒绝 `hit_player = true`）；若提交中途发生底层拒绝，会自动恢复该格原始状态并返回 `edit_failed` 错误。

- **参数**
    - `tile`（[<code>MapTileToken</code>](content.md#maptiletoken)）— 指向当前已加载目标地图格的 `MapTileToken`。
    - `expected_revision`（<code>integer</code>）— 先前通过 `snapshot`（或上一次成功编辑）捕获的非负地图修订号；若与当前地图修改纪元不一致，将返回 `revision_conflict` 错误且不做任何改动。
    - `changes`（[<code>CcbMapTileChanges</code>](#ccbmaptilechanges)）— `CcbMapTileChanges` 变更描述表（至少须包含一项变更）：可组合设置 `terrain`（`GameId<terrain>`）、`furniture`（`GameId<furniture>` 或 `{ clear = true }`）、`furniture_clear`（`true`）、`trap`（`GameId<trap>` 或 `{ clear = true }`）、`trap_clear`（`true`）、`field`/`fields`（单个或最多 128 个 `{ id = GameId<field>, intensity?, age?, remove? }`，同一场地不可重复指定，`age` 范围 0 至 365 天）以及 `remove_field`（单个或数组形式的 `GameId<field>`）。
- **返回值**
    - 返回 `CcbResult`；成功提交后递增地图修订号，且 `value` 为该格更新后的 `CcbMapTileSnapshot` 快照（含新 `revision`）。

<!-- ccb-lua-function:CcbMapApi.snapshot -->
#### `ccb.services.map.snapshot(tile, options)` {#ccbmapapi-snapshot}

读取指定 `MapTileToken` 所在已加载地图格的独立状态快照，并捕获用于后续原子编辑校验的当前地图修订号 `revision`。

- **参数**
    - `tile`（[<code>MapTileToken</code>](content.md#maptiletoken)）— 指向当前已加载目标地图格的 `MapTileToken`。
    - `options`（[<code>CcbMapSnapshotOptions</code>](#ccbmapsnapshotoptions)，可选）— 可选的 `CcbMapSnapshotOptions` 截断上限表：支持 `field_limit`（最多返回的场地条目数，范围 `0..128`，默认 `32`）与 `signage_limit`（标牌文本最多返回的字节数，范围 `0..4096`，默认 `4096`）；省略时采用上述默认上限。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为独立的 `CcbMapTileSnapshot` 表，包含坐标、地形、可选家具、可选陷阱、场地分页、标牌文本、载具部件摘要、地面物品总数与当前 `revision`。

<!-- ccb-lua-function:CcbMapApi.tile -->
#### `ccb.services.map.tile(position)` {#ccbmapapi-tile}

获取当前地图指定位置的方格句柄或信息。

- **参数**
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 地图坐标 `TripointCoord`。
- **返回值**
    - 返回 `CcbResult`。

<!-- ccb-lua-function:CcbMapApi.trap_set -->
#### `ccb.services.map.trap_set(tile, expected_revision, trap)` {#ccbmapapi-trap_set}

在校验地图修订号一致后，通过原生 `map::trap_set` 在指定已加载地图格上布置陷阱。即使该格原本已经存在相同 ID 的陷阱也会照常触发原生设置器；若当前格地形本身自带内置陷阱，则保持原生的无操作（no-op）行为，但仍会递增地图修订号。

- **参数**
    - `tile`（[<code>MapTileToken</code>](content.md#maptiletoken)）— 指向当前已加载目标地图格的 `MapTileToken`。
    - `expected_revision`（<code>integer</code>）— 先前快照捕获的非负地图修订号；若当前修订号已变化则返回 `revision_conflict` 错误。
    - `trap`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要布置的原生陷阱 ID，类型为有效的 `GameId<trap>`。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为应用陷阱并递增修订号后的 `CcbMapTileSnapshot` 快照。

### `ccb.services.mapgen` {#ccbmapgenapi}

<!-- ccb-lua-class:CcbMapgenApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14010</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14010)

在运行时定义、应用或预约地图生成补丁与调色板。

**函数与方法 (10):**

<!-- ccb-lua-function:CcbMapgenApi.apply -->
#### `ccb.services.mapgen.apply(target, update, options)` {#ccbmapgenapi-apply}

以严格事务模式在目标大地图格（OMT）上预检并应用一个已注册的 `update_mapgen` 更新令牌。执行前会先检查该更新是否包含不可安全回滚的算子（不安全时直接以 `unsafe_operator` 拒绝）；运行期若因碰撞或错误中断会自动回滚子地图状态，仅在完整提交（`state == 'committed'`）时使 `ok = true` 并刷新地图缓存与版本号。

- **参数**
    - `target`（[<code>OvermapTileToken</code>](content.md#overmaptiletoken)）— 指向目标绝对大地图格的 `OvermapTileToken`。
    - `update`（[<code>MapgenUpdateToken</code>](content.md#mapgenupdatetoken)）— 通过 `update_token` 获取的纯值 `MapgenUpdateToken` 更新令牌。
    - `options`（[<code>CcbMapgenApplyOptions</code>](#ccbmapgenapplyoptions)，可选）— 可选的严格事务配置表：目前仅接受默认恒等变换（`rotation = 0`、`mirror_horizontal = false`、`mirror_vertical = false`、`cancel_on_collision = true`；传入非零旋转或镜像会返回 `unsupported_transform` 错误，关闭碰撞取消会返回 `invalid_options` 错误）；省略时使用默认严格事务参数。
- **返回值**
    - 返回 `CcbMapgenTransactionResult`：仅当事务成功提交（`value.state == 'committed'`）时 `ok = true`，`value` 含 `{ state, code, message, footprint?, target, update }`；被预检拒绝（`'rejected'`）、已回滚（`'rolled_back'`）或回滚失败（`'rollback_failed'`）时 `ok = false` 且详情位于 `error` 中。

<!-- ccb-lua-function:CcbMapgenApi.define -->
#### `ccb.services.mapgen.define(descriptor)` {#ccbmapgenapi-define}

在世界就绪前的引导阶段（Bootstrap）注册或按同 `id` 覆盖一条声明式 Lua 地图生成（Mapgen）定义（全局上限 4096 条）。支持通过 24×24 以内的等宽字符画 `rows`、调色板 `palettes`、符号映射 `symbols`/`mapping`、默认填充地形 `fill_terrain` 以及生成前后钩子函数组合描述大地图格布局；在 `world_ready` 之后使用会直接抛出运行时错误。

- **参数**
    - `descriptor`（<code>table</code>）— 声明式地图生成描述表：必填 `id`（1 至 256 非 NUL 字节），可选 `terrain_ids`（绑定该生成器的 OMT ID 字符串或最多 4096 项不重复数组）、`z_min`/`z_max`、`primary`（默认 `true`）、`offset_x`/`offset_y`（`0..23`，默认 `0`）、`fill_terrain`、`rows`（最多 24 行等显示宽度的 UTF-8 字符串数组，加上偏移后不得超出 24×24）、`palettes`（字符串或最多 256 项数组）、`symbols`（或别名 `mapping`，最多 4096 个字符映射）、`before_generate` 函数与 `after_generate`（或别名 `on_generate`）函数；其中 `rows`、`fill_terrain` 与回调函数至少须提供一项。
- **返回值**
    - 返回分配给该地图生成定义的正整数注册编号（覆盖已有同 `id` 定义时复用原注册编号）。

<!-- ccb-lua-function:CcbMapgenApi.limits -->
#### `ccb.services.mapgen.limits()` {#ccbmapgenapi-limits}

查询平台声明式地图生成系统的各项容量上限与标准单格 OMT 地图画布宽高常量。

- **参数**
    - 无需传参
- **返回值**
    - 返回常量上限表 `{ palettes = 4096, definitions = 4096, symbols_per_palette = 4096, palettes_per_definition = 256, terrain_ids_per_definition = 4096, width = 24, height = 24 }`。

<!-- ccb-lua-function:CcbMapgenApi.on_generate -->
#### `ccb.services.mapgen.on_generate(handler_id, options)` {#ccbmapgenapi-on_generate}

注册一个主大地图格（OMT）脚本生成处理器，在主线程生成匹配的大地图格时于原生缺失 mapgen 回退逻辑之前触发（后台工作线程池中跳过）。所绑定的平台处理器回调会收到 `{ context = ScriptMapgenContext }` 作为参数。

- **参数**
    - `handler_id`（<code>string</code>）— 已注册的平台处理器非空 ID 字符串，触发时接收 `{ context = ScriptMapgenContext }`。
    - `options`（[<code>CcbPlatformMapgenRegistrationOptions</code>](#ccbplatformmapgenregistrationoptions)，可选）— 可选的 `CcbPlatformMapgenRegistrationOptions` 过滤表：支持 `terrain_ids`（由 1 至 256 个互不重复的 OMT 地形 ID 字符串组成的稠密数组）及整数高度区间 `z_min`、`z_max`（`z_min <= z_max`）；省略时不限制 Z 层与特定地形列表。
- **返回值**
    - 无返回值。

<!-- ccb-lua-function:CcbMapgenApi.on_postprocess -->
#### `ccb.services.mapgen.on_postprocess(handler_id, options)` {#ccbmapgenapi-on_postprocess}

注册一个大地图格（OMT）生成后置处理器，在原生或平台主地图生成流程完成后于主线程上触发（后台工作线程池中跳过），用于对刚生成的地图格做补充布置或改写。

- **参数**
    - `handler_id`（<code>string</code>）— 已注册的平台处理器非空 ID 字符串，触发时接收 `{ context = ScriptMapgenContext }`。
    - `options`（[<code>CcbPlatformMapgenRegistrationOptions</code>](#ccbplatformmapgenregistrationoptions)，可选）— 可选的 `CcbPlatformMapgenRegistrationOptions` 过滤表：支持 `terrain_ids`（1 至 256 个互不重复的 OMT 地形 ID 字符串稠密数组）及 `z_min`、`z_max`（`z_min <= z_max`）；省略时不附加额外地形与高度过滤。
- **返回值**
    - 无返回值。

<!-- ccb-lua-function:CcbMapgenApi.patch -->
#### `ccb.services.mapgen.patch()` {#ccbmapgenapi-patch}

创建一个空白的大地图格局部补丁构建器（`MapgenPatch`），用于在世界就绪后通过 Lua 代码动态编排地形、家具、怪物、NPC、物品组与嵌套印章修改，随后交由 `run_update` 立即应用。

- **参数**
    - 无需传参
- **返回值**
    - 返回新建的空白 `MapgenPatch` 对象，可在其上配置各项局部放置指令后传给 `run_update`。

<!-- ccb-lua-function:CcbMapgenApi.register_palette -->
#### `ccb.services.mapgen.register_palette(descriptor)` {#ccbmapgenapi-register_palette}

在世界就绪前的引导阶段（Bootstrap）注册或按同 `id` 更新一个可复用的声明式地图生成调色板（全局上限 4096 个）。调色板将单个字符画图元映射为地形/家具 ID、放置描述表或自定义生成函数，并可继承其他父调色板；在 `world_ready` 之后使用会抛出运行时错误。

- **参数**
    - `descriptor`（<code>table</code>）— 调色板描述表：必填 `id`（1 至 256 非 NUL 字节），可选 `palettes`（父调色板 ID 字符串，或最多 256 个不重复父调色板 ID 组成的稠密数组）以及 `symbols`（或别名 `mapping`，将图元字符串映射到字符串、表或函数的字典，最多 4096 项）。
- **返回值**
    - 返回分配给该调色板的正整数注册编号（更新已有同 `id` 调色板时保留原编号）。

<!-- ccb-lua-function:CcbMapgenApi.run_update -->
#### `ccb.services.mapgen.run_update(target, update, options)` {#ccbmapgenapi-run_update}

走引擎原生即时地图更新路径，在指定大地图格（OMT）上立即运行一个已注册的 `MapgenUpdateToken` 或动态构建的 `MapgenPatch`。与事务化的 `apply` 不同，本函数不进行前置算子安全拦截，也不支持失败回滚：即使原生更新器返回失败（`value = false`），执行途中已发布的 NPC、载具、区域或局部地形副作用仍可能保留在世界中。

- **参数**
    - `target`（[<code>OvermapTileToken</code>](content.md#overmaptiletoken)）— 指向目标绝对大地图格的 `OvermapTileToken`。
    - `update`（<code>MapgenUpdateToken|MapgenPatch</code>）— 要执行的更新内容，可传入已注册的 `MapgenUpdateToken` 或由 `patch()` 构建的 `MapgenPatch`。
    - `options`（[<code>CcbMapgenRunOptions</code>](#ccbmapgenrunoptions)，可选）— 可选的 `CcbMapgenRunOptions` 表：支持 `mission`（处于进行中状态的 `MissionToken`，供带 `mission_target` 的放置绑定任务目标）、`mission_source`（角色 `GameHandle`，改取该角色当前选中的对话任务，与 `mission` 互斥）以及 `cancel_on_collision`（布尔值，默认 `true`，遇到碰撞时取消更新）；省略时无绑定任务且默认开启碰撞取消。
- **返回值**
    - 返回 `CcbResult`；参数与令牌校验通过时 `ok = true`，`value` 为布尔值表示原生更新运行器是否报告成功；令牌或选项非法时 `ok = false`。

<!-- ccb-lua-function:CcbMapgenApi.schedule_update -->
#### `ccb.services.mapgen.schedule_update(target, update, delay, key)` {#ccbmapgenapi-schedule_update}

将一次已注册的 `update_mapgen` 更新排入原生 `UPDATE_MAPGEN` 定时事件队列，预约在未来某个时间点改造目标大地图格。`delay` 必须严格大于 0 回合，实际触发时刻为“当前时间 + `delay` + 1 秒”（与旧版延时地图更新一致），且定时事件触发时没有关联的活动任务上下文。

- **参数**
    - `target`（[<code>OvermapTileToken</code>](content.md#overmaptiletoken)）— 指向目标绝对大地图格的 `OvermapTileToken`。
    - `update`（[<code>MapgenUpdateToken</code>](content.md#mapgenupdatetoken)）— 已注册的纯值 `MapgenUpdateToken`（注意延时队列不支持传入临时 `MapgenPatch`）。
    - `delay`（[<code>TimeDuration</code>](entrypoint-and-core.md#timeduration)）— 距离当前游戏回合的正数延迟时长（`TimeDuration`，换算为回合数须 `> 0`）。
    - `key`（<code>string</code>，可选）— 可选的原生定时事件键名字符串，便于后续通过 `services.world.reschedule_events` 检索改期；省略时默认为空字符串 `""`。
- **返回值**
    - 返回 `CcbResult`；成功入队时 `value` 为该地图更新事件预定触发的 `TimePoint`。

<!-- ccb-lua-function:CcbMapgenApi.update_token -->
#### `ccb.services.mapgen.update_token(id)` {#ccbmapgenapi-update_token}

校验一个 `update_mapgen` 定义是否已在当前内容库中注册，并为其签发绑定当前运行时与世界代次的纯值令牌 `MapgenUpdateToken`。

- **参数**
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 已注册的地图更新定义 ID，类型为有效的 `GameId<update_mapgen>`。
- **返回值**
    - 返回 `CcbResult`；找到该定义时 `value` 为 `MapgenUpdateToken`，供 `apply`、`run_update` 或 `schedule_update` 使用；ID 种类不符或定义不存在时返回 `invalid_id` 错误。

### `ccb.services.overmap` {#ccbovermapapi}

<!-- ccb-lua-class:CcbOvermapApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:924</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L924)

大地图（Overmap）检索、地点判定、视野揭露与单格编辑服务（挂载于 `ccb.services.overmap`）。Mod 作者在搜索特定建筑与城市、判断据点营地或怪物群安全度、点亮大地图视野与道路路线，以及带版本校验地修改大地图格地形或危险笔记时使用本模块。使用时须严格区分坐标尺度：绝大多数接口要求传入显式的绝对大地图格坐标（`abs_omt`），但 `closest_city` 与 `is_in_city` 要求传入绝对地图格坐标（`abs_ms`）。

**函数与方法 (20):**

<!-- ccb-lua-function:CcbOvermapApi.closest -->
#### `ccb.services.overmap.closest(origin, options)` {#ccbovermapapi-closest}

在内存中已存在（已生成）的大地图范围内，围绕指定原点搜索符合筛选条件且距离最近的一个大地图格快照。仅检索已存在的大地图块而不会触发新大地图生成；当指定了非空 `types` 且未使用 `exclude_types`、`explored` 与非零 `offset` 时走原生加速查询（半径上限放宽至 2000 OMT），否则半径上限为 60 OMT。

- **参数**
    - `origin`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 搜索起点的显式绝对大地图格坐标（`abs_omt` `TripointCoord`）。
    - `options`（[<code>CcbOvermapSearchOptions</code>](#ccbovermapsearchoptions)，可选）— 可选的 `CcbOvermapSearchOptions` 筛选表：支持 `types`/`exclude_types`（各最多 16 个地形选择器）、`special`（`overmap_special` ID 字符串）、`minimum_radius`（默认 `0`）、`radius`（默认 `20`，上限 `60` 或原生兼容模式下 `2000`）、`radius_z`（`0..5`，默认 `0`）、`seen`、`explored`、`offset`（`0..1000000`，默认 `0`）与 `limit`（`0..256`，默认 `64`）；省略时在同层半径 20 OMT 内匹配最近格。
- **返回值**
    - 返回 `CcbResult`；命中时 `ok = true`，`value` 为最近匹配格的 `CcbOvermapTileSnapshot` 快照（额外附带 `minimum_radius`、`radius`、`maximum_radius`、`native_query` 字段）；未命中任何已存在格时 `ok = false` 且错误码为 `'not_found'`。

<!-- ccb-lua-function:CcbOvermapApi.closest_city -->
#### `ccb.services.overmap.closest_city(origin, known)` {#ccbovermapapi-closest_city}

查找距离指定位置最近的城市信息快照。特别注意：与本模块其他接口不同，底层源码要求 `origin` 必须为绝对地图格坐标（`abs_ms`），且 `known` 在省略时默认为 `true`（即默认仅查找玩家已知悉/探索到的城市）。

- **参数**
    - `origin`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 搜索起点的绝对地图格坐标（`abs_ms` `TripointCoord`；注意传入 `abs_omt` 会直接抛出参数错误）。
    - `known`（<code>boolean</code>，可选）— 可选布尔值，是否仅限玩家已在地图上见过的已知城市；注意底层实现省略时默认为 `true`（若需包含未发现的城市请显式传入 `false`）。
- **返回值**
    - 返回 `CcbResult`；找到城市时 `value` 为表 `{ position, overmap_position, name, size, distance, known }`（新代码请优先读取带 `abs_omt` 尺度的 `overmap_position`）；附近无符合条件的城市时 `ok = false` 且错误码为 `'not_found'`。

<!-- ccb-lua-function:CcbOvermapApi.edit -->
#### `ccb.services.overmap.edit(token, expected_revision, changes)` {#ccbovermapapi-edit}

基于乐观并发修订号（`expected_revision`），对内存中已存在的指定大地图格执行原子化的地形、视野等级、已探索标记及地图笔记/危险圈修改。若该大地图格尚未在缓冲区中创建则返回 `not_found`；若该格已完成局部地图生成（`generated == true`），则不允许再更改其大地图地形（返回 `already_generated`）；任何提交校验失败都会自动回滚。

- **参数**
    - `token`（[<code>OvermapTileToken</code>](content.md#overmaptiletoken)）— 指向目标绝对大地图格的 `OvermapTileToken`。
    - `expected_revision`（<code>integer</code>）— 先前通过 `snapshot` 捕获的非负单格修订号；若已被其他编辑或视野揭露操作递增，则返回 `stale_revision` 错误。
    - `changes`（[<code>CcbOvermapTileChanges</code>](#ccbovermaptilechanges)）— `CcbOvermapTileChanges` 修改表（至少须指定一项）：支持 `set_terrain`（`GameId<overmap_terrain>`，仅限尚未生成局部地图的 OMT）、`set_seen`（`GameEnum<OmVisionLevel>`）、`set_explored`（布尔值）、`set_note`（`{ value = string }`，最长 4096 非 NUL 字节且空串会清除笔记；或 `{ clear = true }`）以及 `set_note_danger`（`{ dangerous = boolean, radius = integer }`，`radius` 范围 `0..100`，设为危险时要求修改后该格确实存在非空笔记）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为 `CcbOvermapEditResult` 表 `{ accepted, changed, position, epoch, previous_revision, revision, snapshot }`。

<!-- ccb-lua-function:CcbOvermapApi.find_target -->
#### `ccb.services.overmap.find_target(origin, selector, options)` {#ccbovermapapi-find_target}

按原生任务目标寻址机制搜索或按需生成匹配的大地图格（OMT），并在选定坐标后叠加相对偏移。会先在已存在的大地图中查找；若未命中（或开启了 `create_special` 尝试动态安放特殊地点），会自动升级为允许生成新大地图的搜索，因此在发生重试或创建特殊地点时要求当前处于活跃的可写运行时回调中。

- **参数**
    - `origin`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 搜索起点的显式绝对大地图格坐标（`abs_omt` `TripointCoord`）。
    - `selector`（<code>CcbOvermapTargetSelector|string|GameId</code>）— 目标地形选择器：可传 `GameId<overmap_terrain>`、地形文本字符串（传空字符串 `""` 则跳过搜索直接使用起点）或 `{ terrain = string&#124;GameId<overmap_terrain>, match? = GameEnum<OtMatchType> }`；省略 `match` 时统一默认按原生任务匹配模式 `OtMatchType.type` 匹配。
    - `options`（[<code>CcbOvermapTargetOptions</code>](#ccbovermaptargetoptions)，可选）— 可选的 `CcbOvermapTargetOptions` 表：支持限定特殊地点 `special`（`GameId<overmap_special>`）、未找到时尝试创建 `create_special`（默认 `false`，需同时提供 `special`）、随机挑选 `random`（默认 `false`）、仅限未见格 `unseen_only`（默认 `false`）、未命中回退起点 `fallback_to_origin`（默认 `true`）、`search_range`（默认 `3 * OMAPX`，传 `0` 取模式默认值，上限 `23169`）、`min_distance`（默认 `0`）、覆盖起点层高 `z` 以及选定后叠加的相对大地图偏移 `offset`（`rel_omt` `TripointCoord`）；省略时按最近距离搜索且未命中时回退至 `origin`。
- **返回值**
    - 返回叠加 `offset` 后的最终绝对大地图格坐标（`abs_omt` `TripointCoord`）；当未找到匹配目标且 `options.fallback_to_origin` 设为 `false` 时返回 `nil`。

<!-- ccb-lua-function:CcbOvermapApi.is_camp -->
#### `ccb.services.overmap.is_camp(position, include_legacy_terrain)` {#ccbovermapapi-is_camp}

判断指定绝对大地图格坐标处是否存在玩家/阵营营地，默认同时兼容旧版营地大地图地形 ID 命名。

- **参数**
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 要检查的显式绝对大地图格坐标（`abs_omt` `TripointCoord`）。
    - `include_legacy_terrain`（<code>boolean</code>，可选）— 可选布尔值，是否也将已存在大地图上地形 ID 含 `"faction_base_camp"` 的旧版营地格视作营地；省略时默认为 `true`。
- **返回值**
    - 返回布尔值；该位置存在注册营地（或在开启兼容时匹配旧版营地地形）时为 `true`。

<!-- ccb-lua-function:CcbOvermapApi.is_camp_start -->
#### `ccb.services.overmap.is_camp_start(position)` {#ccbovermapapi-is_camp_start}

结合该格大地图地形与生成参数（`mapgen_args`），查询 `all_faction_base_types` 配方组以判断指定绝对大地图格是否具备建立阵营营地的起始选址资格（查询时可能惰性加载或生成所在大地图）。

- **参数**
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 要检查的显式绝对大地图格坐标（`abs_omt` `TripointCoord`）。
- **返回值**
    - 返回布尔值；该大地图格满足任意一种阵营营地建营地形与参数条件时为 `true`。

<!-- ccb-lua-function:CcbOvermapApi.is_in_city -->
#### `ccb.services.overmap.is_in_city(position)` {#ccbovermapapi-is_in_city}

判断指定坐标投影到的大地图格是否位于某座城市的辖区范围之内。特别注意：底层源码要求 `position` 必须为绝对地图格坐标（`abs_ms`），且当投影后的 Z 层小于 `-1` 时恒定返回 `false`。

- **参数**
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 要检测的绝对地图格坐标（`abs_ms` `TripointCoord`；注意传入 `abs_omt` 会直接抛出参数错误）。
- **返回值**
    - 返回布尔值；该位置对应的大地图格位于 `z >= -1` 且处于城市边界内时为 `true`。

<!-- ccb-lua-function:CcbOvermapApi.is_safe -->
#### `ccb.services.overmap.is_safe(position)` {#ccbovermapapi-is_safe}

通过原生 `overmapbuffer::is_safe` 检查指定绝对大地图格坐标处重叠的所有大地图怪物群是否均处于安全（非敌对威胁）状态。

- **参数**
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 要检查的显式绝对大地图格坐标（`abs_omt` `TripointCoord`）。
- **返回值**
    - 返回布尔值；该大地图格上不存在构成威胁的怪物群时为 `true`。

<!-- ccb-lua-function:CcbOvermapApi.limits -->
#### `ccb.services.overmap.limits()` {#ccbovermapapi-limits}

查询大地图服务在搜索半径、分页条数、选择器数量、笔记长度与危险半径及揭露半径上的平台上限常量表。

- **参数**
    - 无需传参
- **返回值**
    - 返回包含 `maximum_radius`（60）、`maximum_closest_radius`（2000）、`maximum_radius_z`（5）、`maximum_limit`（256）、`maximum_offset`（1000000）、`maximum_selectors`（16）、`maximum_note_width`（1024）、`maximum_note_bytes`（4096）、`maximum_note_danger_radius`（100）、`maximum_reveal_radius`（30）与 `existing_only = true` 的常量表。

<!-- ccb-lua-function:CcbOvermapApi.matches -->
#### `ccb.services.overmap.matches(position, selector, match)` {#ccbovermapapi-matches}

检查内存中已存在的大地图格是否匹配给定的地形选择器与匹配模式（`is_ot_match`）。仅查询已存在的大地图（`get_existing_om_global`）：若目标坐标所在大地图尚未生成，不会触发惰性生成，而是直接返回 `false`。

- **参数**
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 要测试的显式绝对大地图格坐标（`abs_omt` `TripointCoord`）。
    - `selector`（<code>CcbOvermapTargetSelector|string|GameId</code>）— 地形选择器：传入字符串（1 至 256 非控制字符字节）时默认匹配模式为 `type`，传入 `GameId<overmap_terrain>` 时默认匹配模式为 `exact`，也可传入 `{ terrain = ..., match? = GameEnum<OtMatchType> }`。
    - `match`（[<code>GameEnum</code>](entrypoint-and-core.md#gameenum)，可选）— 可选的 `GameEnum<OtMatchType>` 匹配模式枚举；传入时会覆盖 `selector` 默认或内部携带的匹配模式，省略时保留 `selector` 自身的匹配模式。
- **返回值**
    - 返回布尔值；该大地图格已存在且地形符合指定匹配规则时为 `true`。

<!-- ccb-lua-function:CcbOvermapApi.matches_location -->
#### `ccb.services.overmap.matches_location(position, location_id)` {#ccbovermapapi-matches_location}

按原生所在地点条件（`u_at_om_location` / `npc_at_om_location`）检查指定绝对大地图格是否匹配给定位置标识。除常规剥离方向与连接后缀的地形 ID 外，还支持特殊标识 `'FACTION_CAMP_ANY'`（任意阵营营地或旧版营地地形）与 `'FACTION_CAMP_START'`（可建营起始格）；查询时可能惰性加载或生成所在大地图。

- **参数**
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 要判定的显式绝对大地图格坐标（`abs_omt` `TripointCoord`，支持北美海拔扩展高度边界）。
    - `location_id`（<code>string</code>）— 原生位置标识字符串（1 至 256 非控制字符 UTF-8 字节），可为去方向地形名、`'FACTION_CAMP_ANY'` 或 `'FACTION_CAMP_START'`。
- **返回值**
    - 返回布尔值；该格符合原生单格位置条件时为 `true`。

<!-- ccb-lua-function:CcbOvermapApi.matches_location_near -->
#### `ccb.services.overmap.matches_location_near(origin, location_id, radius)` {#ccbovermapapi-matches_location_near}

按原生邻近地点条件（`u_near_om_location` / `npc_near_om_location`）在指定方形半径内的已存在大地图格中搜索是否存在匹配给定位置标识的格子。保留原生遍历顺序，且在判定 `'FACTION_CAMP_START'` 时与原生逻辑一致地复用 `origin` 处的地图生成参数。

- **参数**
    - `origin`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 搜索中心的显式绝对大地图格坐标（`abs_omt` `TripointCoord`）。
    - `location_id`（<code>string</code>）— 原生位置标识字符串（1 至 256 非控制字符 UTF-8 字节），支持去方向地形名、`'FACTION_CAMP_ANY'` 或 `'FACTION_CAMP_START'`。
    - `radius`（<code>integer</code>）— 方形搜索半径整数，取值范围为 `0..30`。
- **返回值**
    - 返回布尔值；半径内存在至少一个已生成的大地图格满足该位置条件时为 `true`。

<!-- ccb-lua-function:CcbOvermapApi.matches_terrain -->
#### `ccb.services.overmap.matches_terrain(position, terrain_id)` {#ccbovermapapi-matches_terrain}

将指定绝对大地图格的地形剥离方向与连接后缀（`oter_no_dir_or_connections`）后，与给定的基础地形文本进行精确相等比对。若目标坐标所在的大地图尚未在缓冲区中，此查询可能会惰性加载或生成该大地图。

- **参数**
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 要检查的显式绝对大地图格坐标（`abs_omt` `TripointCoord`）。
    - `terrain_id`（<code>string</code>）— 不含方向或连接后缀的原生大地图基础地形名称字符串（1 至 256 非控制字符 UTF-8 字节）。
- **返回值**
    - 返回布尔值；归一化后的大地图基础地形 ID 与 `terrain_id` 完全相同时为 `true`。

<!-- ccb-lua-function:CcbOvermapApi.random -->
#### `ccb.services.overmap.random(origin, options)` {#ccbovermapapi-random}

在内存中已存在的大地图范围内，围绕指定原点检索所有满足筛选条件的大地图格，并从中均匀随机抽取一个返回其快照。仅检索已存在的大地图；当筛选条件兼容原生查询（指定了 `types` 且未使用 `exclude_types`、`explored` 与非零 `offset`）时半径上限可达 2000 OMT，否则上限为 60 OMT。

- **参数**
    - `origin`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 搜索起点的显式绝对大地图格坐标（`abs_omt` `TripointCoord`）。
    - `options`（[<code>CcbOvermapSearchOptions</code>](#ccbovermapsearchoptions)，可选）— 可选的 `CcbOvermapSearchOptions` 筛选表（支持的字段与 `closest` 相同，`radius` 默认 `20`）；省略时在同层已存在的半径 20 OMT 范围内随机抽取一格。
- **返回值**
    - 返回 `CcbResult`；命中时 `value` 为随机选中的 `CcbOvermapTileSnapshot` 快照（附带 `minimum_radius`、`radius`、`maximum_radius`、`native_query`）；无任何匹配格时 `ok = false` 且错误码为 `'not_found'`。

<!-- ccb-lua-function:CcbOvermapApi.reveal -->
#### `ccb.services.overmap.reveal(center, radius)` {#ccbovermapapi-reveal}

在指定同层方形半径内，将所有内存中已存在的大地图格的视野等级提升至完全可见（`OmVisionLevel.full`）。仅作用于已存在的大地图块（`existing_only = true`），绝不会触发缺失大地图的生成；若有任意格子的视野等级发生变化，会统一递增已追踪大地图格的修订号。

- **参数**
    - `center`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 揭露区域中心的显式绝对大地图格坐标（`abs_omt` `TripointCoord`）。
    - `radius`（<code>integer</code>）— 同层方形揭露半径整数，取值范围为 `0..30`。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为 `CcbOvermapRevealResult` 表 `{ scanned, existing, changed, radius, vision, existing_only = true }`。

<!-- ccb-lua-function:CcbOvermapApi.reveal_native -->
#### `ccb.services.overmap.reveal_native(center, radius)` {#ccbovermapapi-reveal_native}

通过引擎原生 `overmapbuffer::reveal` 揭露指定中心周围的大地图视野。与 `reveal` 不同，本函数遵循游戏的圆形距离（`CIRCLEDIST`）几何设置，半径上限为 `36`，且在揭露范围跨越未加载区域时会自动惰性创建缺失的大地图。

- **参数**
    - `center`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 揭露中心的显式绝对大地图格坐标（`abs_omt` `TripointCoord`）。
    - `radius`（<code>integer</code>）— 原生揭露半径非负整数，取值范围为 `0..36`。
- **返回值**
    - 返回布尔值；当本次揭露使至少一个大地图格的视野等级实际发生提升时返回 `true`，否则返回 `false`。

<!-- ccb-lua-function:CcbOvermapApi.reveal_route -->
#### `ccb.services.overmap.reveal_route(start_abs_omt, end_abs_omt, radius, road_only)` {#ccbovermapapi-reveal_route}

在起点所在的 Z 层上搜索从起点通往终点水平坐标的大地图路线，并沿途按给定半径揭露路径节点的视野（可能惰性加载或生成沿途大地图）。当成功寻得路线时，无论沿途大地图格此前是否早已完全可见，函数均返回 `true` 并递增所有已追踪大地图格的修订号。

- **参数**
    - `start_abs_omt`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 路线起点的显式绝对大地图格坐标（`abs_omt` `TripointCoord`，拒绝局部或地图格坐标）。
    - `end_abs_omt`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 路线终点的显式绝对大地图格坐标（`abs_omt` `TripointCoord`；原生寻路读取其 `x`/`y` 并保持在 `start_abs_omt` 的 Z 层上寻路）。
    - `radius`（<code>integer</code>）— 沿途每个路径节点传递给原生揭露的半径整数（受 `CIRCLEDIST` 影响），取值范围为 `0..30`。
    - `road_only`（<code>boolean</code>）— 为 `true` 时严格限制在起点所推断的道路/连接网络地形上寻路；为 `false` 时允许带代价惩罚地穿过非道路地形，但仍会避开河流。
- **返回值**
    - 返回布尔值；成功找到连接路径时为 `true`，起点本身无连接属性或无法寻得路径时为 `false`。

<!-- ccb-lua-function:CcbOvermapApi.search -->
#### `ccb.services.overmap.search(origin, options)` {#ccbovermapapi-search}

在已存在的大地图缓冲区内按条件扫描三维邻域，将匹配的大地图格按切比雪夫距离及 `(z, y, x)` 排序后分页返回快照。仅扫描已生成的大地图格（`existing_only = true`），不会生成缺失的大地图。

- **参数**
    - `origin`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 扫描中心的显式绝对大地图格坐标（`abs_omt` `TripointCoord`）。
    - `options`（[<code>CcbOvermapSearchOptions</code>](#ccbovermapsearchoptions)，可选）— 可选的 `CcbOvermapSearchOptions` 表：支持 `types`/`exclude_types`（各最多 16 个地形选择器）、`special` 字符串、`minimum_radius`（默认 `0`）、`radius`（`0..60`，默认 `20`）、`radius_z`（`0..5`，默认 `0`）、`seen`、`explored`、`offset`（`0..1000000`，默认 `0`）与 `limit`（`0..256`，默认 `64`）；省略时返回同层半径 20 OMT 内的前 64 个已存在格。
- **返回值**
    - 返回分页结果表 `{ items, total, offset, limit, returned, has_more, scanned, existing, minimum_radius, radius, radius_z, existing_only, maximum_radius, maximum_radius_z, maximum_limit }`，其中 `items` 为 `CcbOvermapTileSnapshot` 数组。

<!-- ccb-lua-function:CcbOvermapApi.snapshot -->
#### `ccb.services.overmap.snapshot(token)` {#ccbovermapapi-snapshot}

读取指定 `OvermapTileToken` 对应大地图格的独立状态快照，并开始追踪该坐标的单格修订号 `revision`（供后续 `edit` 做并发校验）。若该坐标所在的大地图尚未在内存中创建，快照仍会成功返回，其中 `exists = false` 且省略具体地形字段。

- **参数**
    - `token`（[<code>OvermapTileToken</code>](content.md#overmaptiletoken)）— 通过 `tile_token` 获取的有效 `OvermapTileToken`。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为 `CcbOvermapTileSnapshot` 快照表（始终包含 `position`、`exists`、`epoch` 与 `revision`；当 `exists == true` 时附带完整地形、视野、探索、笔记、是否已地图生成、营地及载具标记）。

<!-- ccb-lua-function:CcbOvermapApi.tile_token -->
#### `ccb.services.overmap.tile_token(position)` {#ccbovermapapi-tile_token}

校验显式的绝对大地图格坐标（`abs_omt`）是否位于世界合法的 Z 层范围内，并签发绑定当前运行时、世界及令牌所有者代次的 `OvermapTileToken`。

- **参数**
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 显式的绝对大地图格坐标（`abs_omt` `TripointCoord`；局部坐标、地图格 `abs_ms` 坐标或普通表均会被拒绝）。
- **返回值**
    - 返回 `CcbResult`；合法时 `value` 为对应的 `OvermapTileToken`；Z 层越界或坐标尺度不符时 `ok = false` 并返回 `'out_of_world'` 或 `'invalid_position'` 错误。

### `ccb.services.relocation` {#ccbrelocationapi}

<!-- ccb-lua-class:CcbRelocationApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15364</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15364)

实体位移、安全传送、跨大地图旅行与维度切换的高权限迁移服务（挂载于 `ccb.services.relocation`）。Mod 作者在将玩家、NPC、怪物、载具或地面物品迁移至新位置，或驱动跨大地图跳转、跨维度旅行与维度存档清理时使用本模块。本模块所有函数均要求具备危险位移授权并在活跃回调（绝大多数还需可写阶段）中运行；其中 `move` 与 `travel_to_omt` 执行严格前置条件检查且不支持强制挤占，而 `teleport_*` 系列则遵循引擎原生安全传送与落点策略。

**函数与方法 (12):**

<!-- ccb-lua-function:CcbRelocationApi.clear_dimension -->
#### `ccb.services.relocation.clear_dimension(dimension)` {#ccbrelocationapi-clear_dimension}

彻底删除指定非活跃维度在当前世界存档目录下的已保存数据文件夹。仅接受安全且已注册的维度 ID；不允许清理当前正处于激活状态的维度（会返回 `active_dimension` 错误）。

- **参数**
    - `dimension`（<code>string</code>）— 要清除存档数据的已注册维度标识符字符串（1 至 256 字节，且不能包含路径分隔符、`.`、`..` 或 NUL）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为表 `{ dimension, existed, cleared, removed_entries }`，记录该维度存档目录原先是否存在、是否已被清除以及删除的文件系统条目数。

<!-- ccb-lua-function:CcbRelocationApi.item_at -->
#### `ccb.services.relocation.item_at(item, position)` {#ccbrelocationapi-item_at}

将当前已加载地图上的一件顶层地面物品（连同其内部容物与连线物品偏移）搬移到指定的绝对地图格目标位置。落地时采用 `add_item` 保持独立堆叠而不强行合并充能，若目标在现实泡泡外会自动加载临时 `tinymap` 写入；若目标格拒绝放置，原物品会完好保留在原位置（`source_removed = false`）。

- **参数**
    - `item`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 当前位于已加载地图顶层地面的实时物品 `GameHandle`（作用域须为 `map`）。
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 显式的目标绝对地图格坐标（`abs_ms` `TripointCoord`）。
- **返回值**
    - 返回 `CcbResult`；成功执行流程时 `value` 为 `CcbItemRelocationValue` 表 `{ accepted, changed, source_removed, before, requested, after?, handle?, remote?, reason? }`（远端落点或被拒绝时请检查 `accepted` 与 `handle`）。

<!-- ccb-lua-function:CcbRelocationApi.local_at -->
#### `ccb.services.relocation.local_at(position)` {#ccbrelocationapi-local_at}

在单人模式下将玩家角色安全安置到当前已加载地图内的目标绝对地图格上，并将现实泡泡中心重新对齐到该位置。多人联机模式下不可用（返回 `multiplayer` 错误）；当玩家正骑乘、乘车或拖拽物品，或目标格不可通行、存在危险地形/场地、已有其他生物占据时，均会安全拒绝并返回对应错误码。

- **参数**
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 用于安置玩家并重定现实泡泡中心的绝对地图格坐标（`abs_ms` `TripointCoord`，须在当前已加载地图内）。
- **返回值**
    - 返回 `CcbResult`；成功（含同格无操作）时 `value` 为表 `{ changed, position, overmap_terrain }`，包含玩家更新后的 `abs_ms` 与 `abs_omt` 坐标。

<!-- ccb-lua-function:CcbRelocationApi.move -->
#### `ccb.services.relocation.move(entity, target, options)` {#ccbrelocationapi-move}

以严格前置校验模式，将当前已加载地图内的精确 `Monster`、`Avatar`、`NPC` 或 `Vehicle` 句柄同层平移至目标 `MapTileToken`。源位置与目标位置必须处于同一 Z 层且均已加载，目标区域须可通行且无载具或生物阻挡（载具会检查整车全部非线缆部件的碰撞，且拒绝载有乘客、遥控中、牵引中或被玩家抓取的载具；生物拒绝骑乘、乘车、抓取、拖拽、执行活动/自动移动或带驻守职责的状态）；平移时会自动修正连线物品偏移并在怪物追踪器异常时回滚。

- **参数**
    - `entity`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 精确的实时 `Monster`、`Avatar`、`NPC` 或 `Vehicle` `GameHandle`（泛化的 `Character` 或其他子类型会返回 `unsupported` 错误）。
    - `target`（[<code>MapTileToken</code>](content.md#maptiletoken)）— 指向目标地图格的精确 `MapTileToken`（不支持直接传原始坐标或隐式回退查找附近空位）。
    - `options`（[<code>CcbRelocationMoveOptions</code>](#ccbrelocationmoveoptions)，可选）— 可选的 `CcbRelocationMoveOptions` 表：仅支持 `{ strict = true }`（不支持 `force` 或 `strict = false`）；省略时默认启用严格模式。
- **返回值**
    - 返回 `CcbRelocationMoveResult`：成功（或同格无操作）时 `value` 为 `CcbRelocationMoveValue` 表 `{ changed, scope, handle, position, overmap_terrain }`（载具移动后原有的 `VehiclePart` 句柄依然保持有效）；前置条件不满足时 `ok = false`。

<!-- ccb-lua-function:CcbRelocationApi.set_position -->
#### `ccb.services.relocation.set_position(creature, position)` {#ccbrelocationapi-set_position}

直接通过底层原生 `Creature::setpos` 改写存活生物的绝对地图格坐标，并递增地图修改纪元。此操作绕过地形通行性、碰撞检测、现实泡泡重加载与安全传送规则，仅适用于由脚本自行保证坐标安全性的底层位置修正。

- **参数**
    - `creature`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活生物的精确实时 `GameHandle`（`kind` 须为 `'creature'`）。
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 要直接写入的目标绝对地图格坐标（`abs_ms` `TripointCoord`）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为生物更新后的绝对地图格坐标 `TripointCoord`。

<!-- ccb-lua-function:CcbRelocationApi.teleport_avatar -->
#### `ccb.services.relocation.teleport_avatar(avatar, position, options)` {#ccbrelocationapi-teleport_avatar}

按原生安全传送规则（`teleport_to_point`，无传送眩晕 `teleglow`，不刷内部提示消息）将玩家角色（`Avatar`）传送至目标绝对地图格坐标。若目标超出当前现实泡泡会自动加载并重定主地图，成功后同步平移玩家身上连线物品的目标坐标；注意即使传送最终未被接受，原生前置检查仍可能使乘车中的玩家先下车（此时 `accepted = false` 但 `changed = true`）。

- **参数**
    - `avatar`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 精确的玩家角色实时 `GameHandle`（子类型必须为 `'avatar'`；NPC、怪物、泛化角色或载具均返回 `unsupported`）。
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 目标绝对地图格坐标（`abs_ms` `TripointCoord`；局部、相对或大地图坐标会抛出错误）。
    - `options`（[<code>CcbAvatarTeleportOptions</code>](#ccbavatarteleportoptions)，可选）— 可选的 `CcbAvatarTeleportOptions` 表：支持布尔字段 `force`（目标为实心障碍时寻找附近可通行格并允许传送挤压伤害）与 `force_safe`（寻找附近可通行且无生物占据的安全格而不造成挤压伤害）；省略时两者均默认为 `false`。
- **返回值**
    - 返回 `CcbAvatarTeleportResult`；句柄有效时 `value` 为 `CcbAvatarTeleportValue` 表 `{ accepted, changed, scope = 'avatar', handle, position, overmap_terrain }`。

<!-- ccb-lua-function:CcbRelocationApi.teleport_character -->
#### `ccb.services.relocation.teleport_character(character, position, options)` {#ccbrelocationapi-teleport_character}

按原生安全传送规则将精确的玩家角色（`Avatar`）或 `NPC` 传送至目标绝对地图格坐标，不附加传送眩晕（`teleglow`）与内部消息。保留原生的远端地图加载/重定中心行为，并在传送被接受时自动平移角色携带的连线物品偏移。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 精确的实时 `Avatar` 或 `NPC` `GameHandle`（其他子类型返回 `unsupported` 错误）。
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 处于原生地图加载坐标合法范围内的目标绝对地图格坐标（`abs_ms` `TripointCoord`）。
    - `options`（[<code>CcbCharacterTeleportOptions</code>](services-characters.md#ccbcharacterteleportoptions)，可选）— 可选的 `CcbCharacterTeleportOptions` 表：支持布尔值 `force` 与 `force_safe`；省略时两者均默认为 `false`。
- **返回值**
    - 返回 `CcbCharacterTeleportResult`；句柄有效时 `value` 为 `CcbCharacterTeleportValue` 表 `{ accepted, changed, scope, handle, position, overmap_terrain }`，其中 `scope` 为 `'avatar'` 或 `'npc'`。

<!-- ccb-lua-function:CcbRelocationApi.teleport_creature -->
#### `ccb.services.relocation.teleport_creature(creature, position, options)` {#ccbrelocationapi-teleport_creature}

对任意存活生物（包括怪物、NPC 与玩家角色）执行原生安全传送策略（`teleport_to_point`，不产生传送眩晕与内部提示消息）。

- **参数**
    - `creature`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活生物的精确实时 `GameHandle`（支持怪物、NPC 与玩家）。
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 目标绝对地图格坐标（`abs_ms` `TripointCoord`）。
    - `options`（[<code>CcbAvatarTeleportOptions</code>](#ccbavatarteleportoptions)，可选）— 可选的 `CcbAvatarTeleportOptions` 表：支持布尔值 `force` 与 `force_safe`；省略时两者均默认为 `false`。
- **返回值**
    - 返回 `CcbCreatureTeleportResult`；句柄有效时 `value` 为 `CcbCreatureTeleportValue` 表 `{ accepted, changed, scope, handle, position, overmap_terrain }`。

<!-- ccb-lua-function:CcbRelocationApi.teleport_deceased_avatar -->
#### `ccb.services.relocation.teleport_deceased_avatar(position, options)` {#ccbrelocationapi-teleport_deceased_avatar}

仅限在玩家死亡最终回调（`avatar_death`）执行期间、原生死亡镜头定位与遗体生成之前，将已死亡的玩家躯体传送至新的绝对地图格位置。不会复活玩家或改变死亡状态，也不会签发新的存活句柄；在 `avatar_death` 回调之外或玩家未处于死亡状态时运行会直接抛出运行时错误。

- **参数**
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 遗体与死亡镜头将要落位的目标绝对地图格坐标（`abs_ms` `TripointCoord`）。
    - `options`（[<code>CcbAvatarTeleportOptions</code>](#ccbavatarteleportoptions)，可选）— 可选的 `CcbAvatarTeleportOptions` 表：支持布尔值 `force` 与 `force_safe`；省略时两者均默认为 `false`。
- **返回值**
    - 返回布尔值，表示原生 `teleport_to_point` 是否接受并完成了本次位置转移。

<!-- ccb-lua-function:CcbRelocationApi.teleport_item -->
#### `ccb.services.relocation.teleport_item(item, position)` {#ccbrelocationapi-teleport_item}

按原生 `add_item_or_charges` 语义将当前已加载地图上的一件顶层地面物品传送至目标绝对地图格（可合并同类型充能堆叠，并同步平移内容物与连线偏移）。与 `item_at` 的关键区别在于：无论目标格是否接受放置，源位置上的原物品在尝试放置后都必定会被移除（`source_removed = true`；若目标格拒绝接收，原物品即被销毁且 `after = nil`）。

- **参数**
    - `item`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 当前位于已加载地图顶层地面的实时物品 `GameHandle`（作用域须为 `map`）。
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 显式的目标绝对地图格坐标（`abs_ms` `TripointCoord`；远端未加载目标会通过临时 `tinymap` 写入，且远端落点不会伪造实时 `handle`）。
- **返回值**
    - 返回 `CcbResult`；成功执行流程时 `value` 为 `CcbItemRelocationValue` 表，请分别检查 `accepted`（目标是否成功接收）与 `source_removed`（源物品是否已被移除）。

<!-- ccb-lua-function:CcbRelocationApi.travel_to_dimension -->
#### `ccb.services.relocation.travel_to_dimension(dimension, options)` {#ccbrelocationapi-travel_to_dimension}

保存并切换当前激活的游戏世界维度，同时可按玩家周围半径筛选随行的 NPC、地面物品以及脚下的载具一同跨维度迁移。必须在存在激活地图的可写回调中运行；若目标维度就是当前所在维度，则不发生迁移，返回 `ok = true` 且 `value.reason = 'already_there'`。

- **参数**
    - `dimension`（<code>string</code>）— 已注册的目标维度 ID 字符串（主世界维度为空字符串 `""`）。
    - `options`（[<code>CcbRelocationDimensionTravelOptions</code>](#ccbrelocationdimensiontraveloptions)，可选）— 可选的 `CcbRelocationDimensionTravelOptions` 表：支持随行 NPC 搜索半径 `npc_travel_radius`（`0..60`，默认 `0` 即不带 NPC）、NPC 过滤条件 `npc_travel_filter`（`'all'`、`'follower'`、`'enemy'` 或 `'none'`，默认 `'all'`）、随行地面物品半径 `item_travel_radius`（`-1..60`，默认 `-1` 即不带地面物品）以及是否携带玩家当前所在格载具 `take_vehicle`（布尔值，默认 `false`，设为 `true` 但脚下无载具时返回 `no_vehicle` 错误）；省略时仅玩家独自跨维度切换。
- **返回值**
    - 返回 `CcbRelocationDimensionTravelResult`：维度有效时 `ok = true`，`value` 为 `{ accepted, changed, before, after, npc_travellers?, items?, vehicle?, reason? }`；维度 ID 无效或请求携带的载具不存在时 `ok = false`。

<!-- ccb-lua-function:CcbRelocationApi.travel_to_omt -->
#### `ccb.services.relocation.travel_to_omt(avatar, target, options)` {#ccbrelocationapi-travel_to_omt}

以严格前置校验模式将玩家角色（`Avatar`）直接迁移至目标 `OvermapTileToken` 所在的大地图格，并按需平移/加载当前激活地图。若玩家当前已位于该大地图格则不重复加载地图（`changed = false`）；当玩家处于骑乘、乘车、抓取、拖拽、执行活动或自动移动状态时，均会拒绝迁移并返回 `unsupported_state` 错误。

- **参数**
    - `avatar`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 精确的玩家角色实时 `GameHandle`（子类型必须为 `'avatar'`，其他子类型均返回 `unsupported`）。
    - `target`（[<code>OvermapTileToken</code>](content.md#overmaptiletoken)）— 指向目标绝对大地图格的 `OvermapTileToken`。
    - `options`（[<code>CcbRelocationMoveOptions</code>](#ccbrelocationmoveoptions)，可选）— 可选的 `CcbRelocationMoveOptions` 表：仅支持 `{ strict = true }`（不支持强制或回退策略）；省略时默认启用严格模式。
- **返回值**
    - 返回 `CcbRelocationMoveResult`：成功时 `value` 为 `CcbRelocationMoveValue` 表 `{ changed, scope = 'avatar', handle, position, overmap_terrain }`；前置校验未通过时 `ok = false`。

### `ccb.services.vehicles` {#ccbvehiclesapi}

<!-- ccb-lua-class:CcbVehiclesApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16708</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16708)

`ccb.services.vehicles` 提供载具原型定义查询、当前现实气泡内活动载具与部件的状态快照、燃料统计、载具生成/销毁/传送/驾驶控制（巡航车速、停机、大地图追踪、部件启停、阵营归属），以及与技工 NPC 联动的整车翻修和部件维修拆装界面服务。Mod 作者可在场景刷车、任务载具奖励、自动驾驶或遥控脚本，以及自定义汽修工对话中使用本模块。只读查询可在任意可读阶段运行，而生成、销毁、传送、控制修改及技工服务均要求可写运行时阶段；所有活动载具与部件均通过精确的 `GameHandle` 访问，载具销毁或部件被拆换后旧句柄即失效。

**函数与方法 (22):**

<!-- ccb-lua-function:CcbVehiclesApi.definition -->
#### `ccb.services.vehicles.definition(id)` {#ccbvehiclesapi-definition}

按载具原型 ID 读取单个已注册载具原型的只读快照，包含本地化名称、部件定义列表（最多截断至前 256 个部件）、物品刷出点数量、预设区域数量、是否含蓝图及配色方案 ID。传入非 `vehicle_prototype` 类型或未注册的无效 ID 时会直接抛出参数错误。

- **参数**
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要查询的载具原型 `GameId<vehicle_prototype>`，必须指向已注册的有效载具原型。
- **返回值**
    - 返回脱离底层引用的 `CcbVehicleDefinitionSnapshot` 快照表（含 `id`、`name`、受限分页表 `parts`、`item_spawn_count`、`zone_count`、`has_blueprint` 及可选的 `color_palette`）。

<!-- ccb-lua-function:CcbVehiclesApi.definitions -->
#### `ccb.services.vehicles.definitions(options)` {#ccbvehiclesapi-definitions}

分页检索所有已注册的载具原型定义快照，结果按原型 ID 的字节序升序排列。可通过关键字同时对原型 ID 和本地化名称做不区分大小写的子串过滤。

- **参数**
    - `options`（[<code>CcbVehicleDefinitionQueryOptions</code>](#ccbvehicledefinitionqueryoptions)，可选）— 可选的 `CcbVehicleDefinitionQueryOptions` 查询表：支持 `offset`（分页起始偏移，整数 `0..1000000`，默认 `0`）、`limit`（单页条数上限，整数 `0..256`，默认 `64`）与 `query`（最长 `128` 字节的不区分大小写搜索词，默认不过滤）；省略时从偏移 `0` 起返回最多 `64` 条原型。
- **返回值**
    - 返回 `CcbVehicleDefinitionPage` 分页表（含 `items` 快照数组、`offset`、`limit`、`total` 总匹配数、`returned` 实际返回数及 `has_more` 是否有下一页）。

<!-- ccb-lua-function:CcbVehiclesApi.destroy -->
#### `ccb.services.vehicles.destroy(vehicle)` {#ccbvehiclesapi-destroy}

从当前活动地图中销毁并移除指定活动载具，同时立即注销其句柄身份；要求处于可写运行时阶段。若载具上仍有乘客或生物占据任何可登乘部件（`boarded_parts` 非空），操作会被拒绝并返回 `error.code = "blocked"`。

- **参数**
    - `vehicle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 指向待销毁活动载具的精确 `GameHandle`。
- **返回值**
    - 返回 `CcbResult`：成功（`ok == true`）时 `value` 为 `{ name, position, destroyed = true, handle_stale = true }`（记录销毁前的显示名称与绝对地图格坐标，原句柄随即失效）；若句柄失效或车上有人则 `ok == false` 并附带错误信息。

<!-- ccb-lua-function:CcbVehiclesApi.fuels -->
#### `ccb.services.vehicles.fuels(vehicle)` {#ccbvehiclesapi-fuels}

统计指定活动载具当前储存或引擎消耗涉及的全部燃料种类、剩余量、总容量及基础消耗功率。返回列表按燃料物品 ID 排序，最多返回前 128 种燃料。

- **参数**
    - `vehicle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 指向目标活动载具的精确 `GameHandle`。
- **返回值**
    - 返回 `CcbResult`：成功（`ok == true`）时 `value` 为燃料分页表 `{ items, total, returned, truncated }`，其中 `items` 每项包含燃料物品 `id`（`GameId<item>`）、剩余量 `remaining`、总容量 `capacity` 及基础消耗功率 `basic_consumption_milliwatts`（毫瓦）。

<!-- ccb-lua-function:CcbVehiclesApi.get -->
#### `ccb.services.vehicles.get(vehicle)` {#ccbvehiclesapi-get}

捕获活动地图上指定载具的完整只读快照，汇总其原型 ID、世界绝对坐标、部件数、空载质量、友方/敌对乘客数、阵营归属、电池充放电状态、动力学与传动指标（转速、功率、挡位、效率、车速）、旋翼/气囊升力裕度以及各类驾驶与浮沉布尔状态。

- **参数**
    - `vehicle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 指向目标活动载具的精确 `GameHandle`。
- **返回值**
    - 返回 `CcbResult`：成功（`ok == true`）时 `value` 为脱离底层对象的 `CcbVehicleSnapshot` 表；若句柄已过期或当前无活动地图则 `ok == false`。

<!-- ccb-lua-function:CcbVehiclesApi.has_part_flag -->
#### `ccb.services.vehicles.has_part_flag(vehicle, flag, enabled)` {#ccbvehiclesapi-has_part_flag}

检查指定活动载具是否拥有至少一个未损坏且带有特定部件标志（如 `"CONTROLS"`、`"ENGINE"`、`"CAMERA"`）的载具部件。可按需进一步限制只统计当前处于开启状态的部件。

- **参数**
    - `vehicle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 指向目标活动载具的精确 `GameHandle`。
    - `flag`（<code>string</code>）— 要匹配的载具部件标志字符串（长度 `1..128` 字节且不得包含 ASCII 控制字符，否则抛出参数错误）。
    - `enabled`（<code>boolean</code>，可选）— 可选布尔值：`true` 表示仅当带有该标志的可用部件当前已开启（`enabled == true`）时才算匹配；省略或为 `false` 时只要存在未损坏的该标志部件即匹配。
- **返回值**
    - 返回 `CcbResult`：成功（`ok == true`）时 `value` 为布尔值，表示载具上是否存在满足条件的部件。

<!-- ccb-lua-function:CcbVehiclesApi.is_player_controlling -->
#### `ccb.services.vehicles.is_player_controlling(vehicle)` {#ccbvehiclesapi-is_player_controlling}

判断主玩家角色（Avatar）当前是否正在主动操控（亲自驾驶或通过有效控制器远程遥控）这辆活动载具。

- **参数**
    - `vehicle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 指向目标活动载具的精确 `GameHandle`。
- **返回值**
    - 返回 `CcbResult`：成功（`ok == true`）时 `value` 为布尔值，`true` 表示玩家当前正控制该载具，`false` 表示未控制。

<!-- ccb-lua-function:CcbVehiclesApi.loaded -->
#### `ccb.services.vehicles.loaded(options)` {#ccbvehiclesapi-loaded}

列举当前现实气泡（已加载活动地图）内的所有活动载具，支持按平面切比雪夫距离半径和 Z 层范围做空间过滤。

- **参数**
    - `options`（[<code>CcbVehiclesLoadedOptions</code>](#ccbvehiclesloadedoptions)，可选）— 可选的 `CcbVehiclesLoadedOptions` 空间过滤表：支持 `center`（绝对地图格坐标 `TripointCoord`，省略时默认取主玩家当前坐标）、`radius`（非负整数切比雪夫距离半径，省略时不限水平距离）、`z_min`（包含的最小 Z 层，省略时不限下界）与 `z_max`（包含的最大 Z 层，省略时不限上界）。
- **返回值**
    - 返回 `CcbResult`：成功（`ok == true`）时 `value` 为 `{ items, total }`，其中 `items` 数组的每项为 `{ handle, position, name }`（活动载具 `GameHandle`、绝对地图格坐标与显示名称）。

<!-- ccb-lua-function:CcbVehiclesApi.open_part_service -->
#### `ccb.services.vehicles.open_part_service(vehicle, mechanic, repair_multiplier, install_multiplier)` {#ccbvehiclesapi-open_part_service}

为指定载具与技工 NPC 打开原生的载具部件维修/拆装交互界面；要求处于可写运行时阶段，且载具必须归当前玩家所有、当前未被玩家操控。界面支持单部件修理、拆卸（需技工所属阵营的 `VEHICLE_SERVICE_OUTPUT` 区域内且技工附近已加载 `f_counter` 工作台）、安装及单种部件矩形批量安装（最多覆盖 4096 个挂载点，部分位置不兼容或库存不足时会提示取消或仅按实际安装数扣费扣件并安排工时），费用与备件结算均走该技工的库存、交易定价和信用账本。函数在界面取消或成功派发作业活动后立即返回（此时活动刚启动尚未完工）。

- **参数**
    - `vehicle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 指向玩家所有且当前未被玩家操控的活动载具 `GameHandle`。
    - `mechanic`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 指向技工 NPC 的活动 `GameHandle`（必须解析为 NPC，传入玩家自身句柄会返回 `ok = false` 且错误码为 `wrong_subtype`）。
    - `repair_multiplier`（<code>number</code>，可选）— 可选的部件修理价格倍率，必须为 `(0, 1000]` 区间内的有限数值（越界会抛出错误）；省略时默认为 `1`。
    - `install_multiplier`（<code>number</code>，可选）— 可选的部件安装价格倍率，必须为 `(0, 1000]` 区间内的有限数值（越界会抛出错误）；省略时默认为 `1`。
- **返回值**
    - 返回 `CcbResult`：成功（`ok == true`）时 `value` 为 `CcbVehiclePartServiceResult` 表 `{ status }`，`status` 取值为 `"cancelled"`（界面取消）、`"payment_cancelled"`（付款取消）、`"no_vehicle"`、`"no_value"`、`"no_output"`、`"invalidated"`、`"repairing"`、`"removing"` 或 `"installing"`。

<!-- ccb-lua-function:CcbVehiclesApi.parts -->
#### `ccb.services.vehicles.parts(vehicle, options)` {#ccbvehiclesapi-parts}

按底层顺序分页读取指定活动载具上的部件快照（含耐久、挂载坐标、朝向、功能特性，以及引擎、变速箱、轮胎、弹药等专有元数据），并为所有未拆除、非虚拟且具有有效底层物品 UID 的真实部件签发精确稳定的 `VehiclePart` `GameHandle`。分页偏移与 `index` 仅供诊断遍历，不可作为跨回合部件持久身份。

- **参数**
    - `vehicle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 指向目标活动载具的精确 `GameHandle`。
    - `options`（[<code>CcbVehiclePartPageOptions</code>](#ccbvehiclepartpageoptions)，可选）— 可选的 `CcbVehiclePartPageOptions` 分页过滤表：支持 `offset`（整数 `0..1000000`，默认 `0`）、`limit`（整数 `0..256`，默认 `128`）、`include_fake`（是否包含虚拟衍生部件，布尔值，默认 `false`）及 `include_removed`（是否包含已拆毁移除的部件，布尔值，默认 `false`）；省略时返回前 `128` 个真实在位部件。
- **返回值**
    - 返回 `CcbResult`：成功（`ok == true`）时 `value` 为 `CcbVehiclePartsPage` 分页表（含 `items` 部件快照数组、`offset`、`limit`、`total`、`returned`、`has_more`、`include_fake` 与 `include_removed`）。

<!-- ccb-lua-function:CcbVehiclesApi.prototype_value -->
#### `ccb.services.vehicles.prototype_value(id, post_cataclysm)` {#ccbvehiclesapi-prototype_value}

计算指定载具原型蓝图中全部基础部件的总基准价值（以美分为单位，`100` 代表 `$1.00`）。若该载具原型未生成有效蓝图，则返回 `0`。

- **参数**
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要估价的载具原型 `GameId<vehicle_prototype>`。
    - `post_cataclysm`（<code>boolean</code>，可选）— 可选布尔值：`true` 按大灾变后以物易物估值计算，`false` 按灾变前零售价计算；省略时默认为 `true`。
- **返回值**
    - 返回整数，表示该载具原型全部部件的基准价值（单位：美分；无蓝图时为 `0`）。

<!-- ccb-lua-function:CcbVehiclesApi.quote_full_repair -->
#### `ccb.services.vehicles.quote_full_repair(vehicle, mechanic, repair_multiplier)` {#ccbvehiclesapi-quote_full_repair}

针对指定活动载具与技工 NPC 计算整车翻修报价（不扣款、不启动维修活动），由于会在载具和技工身上写入报价上下文变量，调用时要求处于可写运行时阶段。整车翻修总耗时上限封顶为 3 小时。

- **参数**
    - `vehicle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 指向待评估活动载具的精确 `GameHandle`。
    - `mechanic`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 指向负责报价的技工 NPC `GameHandle`（传入非 NPC 会返回 `wrong_subtype` 错误）。
    - `repair_multiplier`（<code>number</code>，可选）— 可选的整车修理价格倍率，必须为 `(0, 1000]` 区间内的有限数值；省略时默认为 `1`。
- **返回值**
    - 返回 `CcbResult`：成功（`ok == true`）时 `value` 为报价表 `{ status, vehicle_name, part_count, cost_cents, cost_text, time_turns, time_text }`，其中 `status` 为 `"quoted"`（有可修部件且费用大于 0）、`"no_repairs"`（无需修理）、`"no_value"` 或 `"no_vehicle"`。

<!-- ccb-lua-function:CcbVehiclesApi.rename -->
#### `ccb.services.vehicles.rename(vehicle, name)` {#ccbvehiclesapi-rename}

修改指定活动载具的自定义名称；要求处于可写运行时阶段。

- **参数**
    - `vehicle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 指向目标活动载具的精确 `GameHandle`。
    - `name`（<code>string</code>）— 新的载具名称字符串，长度须为 `1..256` 字节，不得为空且不得包含 ASCII 控制字符（`< 0x20` 或 `0x7F`），否则抛出参数错误。
- **返回值**
    - 返回 `CcbResult`：成功（`ok == true`）时 `value` 为 `{ before, after }`，分别记录改名前后的载具名称字符串。

<!-- ccb-lua-function:CcbVehiclesApi.set_cruise_velocity -->
#### `ccb.services.vehicles.set_cruise_velocity(vehicle, velocity)` {#ccbvehiclesapi-set_cruise_velocity}

设置活动载具的目标定速巡航速度，并自动按当前地图工况将请求值钳制在该载具的最大倒车速度与最大前进速度之间；要求处于可写运行时阶段。

- **参数**
    - `vehicle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 指向目标活动载具的精确 `GameHandle`。
    - `velocity`（<code>integer</code>）— 请求设定的巡航速度整数，单位为引擎内部车速单位 `vmiph`（`100` 等于 `1 mph`，负值表示倒车），允许传入范围为 `-1000000..1000000`（超出此范围抛出参数错误，范围内超出车辆极限的部分会被自动钳制）。
- **返回值**
    - 返回 `CcbResult`：成功（`ok == true`）时 `value` 为 `{ requested, minimum, maximum, clamped, before, after }`（记录请求值、倒车/前进极限、是否发生钳制以及修改前后的巡航车速，单位均为 `vmiph`）。

<!-- ccb-lua-function:CcbVehiclesApi.set_owner -->
#### `ccb.services.vehicles.set_owner(vehicle, owner)` {#ccbvehiclesapi-set_owner}

将活动载具的所有权指派给指定阵营，并同时清除旧阵营记录（`old_owner`）；要求处于可写运行时阶段。

- **参数**
    - `vehicle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 指向目标活动载具的精确 `GameHandle`。
    - `owner`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 新的归属阵营 `GameId<faction>`，必须为已注册的有效阵营 ID。
- **返回值**
    - 返回 `CcbResult`：成功（`ok == true`）时 `value` 为 `{ before, after }`，其中 `before` 为原先的 `GameId<faction>`（原先无主时为 `nil`），`after` 为新设定的阵营 ID。

<!-- ccb-lua-function:CcbVehiclesApi.set_part_enabled -->
#### `ccb.services.vehicles.set_part_enabled(vehicle, part, enabled)` {#ccbvehiclesapi-set_part_enabled}

开启或关闭指定活动载具上的单个真实部件并刷新载具状态；要求处于可写运行时阶段。若目标部件是引擎，会按原生点火/熄火逻辑启停该引擎并同步更新整车的 `engine_on` 状态；若部件已被拆除、属于虚拟部件或因损坏无供电无法开启，则返回 `ok == false`。

- **参数**
    - `vehicle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 指向所属活动载具的精确 `GameHandle`。
    - `part`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 由 `vehicles.parts` 返回且隶属于 `vehicle` 的精确 `VehiclePart` `GameHandle`。
    - `enabled`（<code>boolean</code>）— 目标启停状态：`true` 为开启/启动该部件，`false` 为关闭/熄火该部件。
- **返回值**
    - 返回 `CcbResult`：成功（`ok == true`）时 `value` 为 `CcbVehiclePartMutationResult` 表（含 `changed`、`before`、`after`、`vehicle`、最新部件句柄 `part`、`part_stale` 及失效时的 `part_error`）。

<!-- ccb-lua-function:CcbVehiclesApi.set_tracking -->
#### `ccb.services.vehicles.set_tracking(vehicle, enabled)` {#ccbvehiclesapi-set_tracking}

开启或关闭活动载具的大地图位置追踪标记；要求处于可写运行时阶段。仅当目标状态与当前 `tracking_on` 不一致时才会切换底层追踪开关。

- **参数**
    - `vehicle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 指向目标活动载具的精确 `GameHandle`。
    - `enabled`（<code>boolean</code>）— `true` 开启大地图追踪，`false` 关闭大地图追踪。
- **返回值**
    - 返回 `CcbResult`：成功（`ok == true`）时 `value` 为 `{ before, after, changed }`，记录修改前后的追踪状态布尔值及是否实际发生了改变。

<!-- ccb-lua-function:CcbVehiclesApi.spawn -->
#### `ccb.services.vehicles.spawn(prototype, position, options)` {#ccbvehiclesapi-spawn}

在当前已加载活动地图的指定绝对坐标处按载具原型生成一辆新载具；要求处于可写运行时阶段。若目标坐标不在当前现实气泡范围内会直接抛出参数错误；若因地形障碍或碰撞无法放置而未开启残骸合并，则返回 `ok == false`（`error.code = "blocked"`）。

- **参数**
    - `prototype`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要实例化的载具原型 `GameId<vehicle_prototype>`。
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 位于当前已加载活动地图内的绝对地图格生成坐标 `TripointCoord`。
    - `options`（[<code>CcbVehicleSpawnOptions</code>](#ccbvehiclespawnoptions)，可选）— 可选的 `CcbVehicleSpawnOptions` 生成配置表：支持 `rotation_degrees`（初始朝向角度，整数 `-360..360`，默认 `0`）、`fuel_percent`（初始燃料百分比，整数 `-1..100`，`-1` 表示使用默认随机油量，默认 `-1`）、`status`（车况枚举整数 `-1..2`：`-1` 默认轻微受损、`0` 完好无损、`1` 关键部件损毁瘫痪、`2` 无故障无防盗报警的全新出厂状态，默认 `-1`）、`merge_wrecks`（与已有载具重叠时是否合并为残骸，布尔值，默认 `false`）及 `owner`（可选归属阵营 `GameId<faction>`，省略时保持默认无主状态）。
- **返回值**
    - 返回 `CcbResult`：成功（`ok == true`）时 `value` 为 `CcbVehicleSpawnResult` 表 `{ handle, vehicle }`，包含新载具的精确 `GameHandle` 与 `CcbVehicleSnapshot` 快照。

<!-- ccb-lua-function:CcbVehiclesApi.start_full_repair -->
#### `ccb.services.vehicles.start_full_repair(vehicle, mechanic, repair_multiplier)` {#ccbvehiclesapi-start_full_repair}

对指定活动载具执行技工整车翻修报价、通过技工交易系统向玩家结算费用，并在扣款成功后为玩家/技工派发整车翻修作业活动（同时为技工附加忙碌状态）；要求处于可写运行时阶段。若车辆无需修理则直接返回报价结果不扣款；若玩家取消支付或余额不足，则 `ok == true` 且 `value.status` 为 `"payment_cancelled"`。

- **参数**
    - `vehicle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 指向待翻修活动载具的精确 `GameHandle`。
    - `mechanic`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 指向执行翻修的技工 NPC `GameHandle`。
    - `repair_multiplier`（<code>number</code>，可选）— 可选的整车修理价格倍率，必须为 `(0, 1000]` 区间内的有限数值；省略时默认为 `1`。
- **返回值**
    - 返回 `CcbResult`：成功（`ok == true`）时 `value` 为 `{ status, vehicle_name, part_count, cost_cents, cost_text, time_turns, time_text }`，翻修活动成功启动时 `status` 为 `"repairing"`，付款取消时为 `"payment_cancelled"`，无可修项时为 `"no_repairs"` / `"no_value"`。

<!-- ccb-lua-function:CcbVehiclesApi.stop -->
#### `ccb.services.vehicles.stop(vehicle, options)` {#ccbvehiclesapi-stop}

停止指定活动载具的运动、引擎运转和/或自动驾驶状态；要求处于可写运行时阶段。默认一次性清零车速与巡航速度、关闭所有引擎并退出全部自动驾驶/跟随/巡逻模式。

- **参数**
    - `vehicle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 指向目标活动载具的精确 `GameHandle`。
    - `options`（[<code>CcbVehicleStopOptions</code>](#ccbvehiclestopoptions)，可选）— 可选的停止动作控制表：仅接受布尔键 `motion`（使车辆立即停稳并将 `cruise_velocity` 归零，默认 `true`）、`engines`（熄灭所有运行中的引擎，默认 `true`）和 `autopilot`（关闭 `autopilot_on`、自动驾驶、跟随与巡逻状态，默认 `true`）。省略时三项全部执行；传入表时不得包含未知键，且三项中至少须有一项为 `true`（全为 `false` 会抛出参数错误）。
- **返回值**
    - 返回 `CcbResult`：成功（`ok == true`）时 `value` 为 `{ before, after }`，分别保存执行停止前后的完整 `CcbVehicleSnapshot` 快照。

<!-- ccb-lua-function:CcbVehiclesApi.teleport -->
#### `ccb.services.vehicles.teleport(vehicle, destination, options)` {#ccbvehiclesapi-teleport}

将已加载的活动载具瞬移至目标绝对地图格坐标，并在成功位移后同步平移与该载具相连的缆绳等关联物品；要求处于可写运行时阶段。

- **参数**
    - `vehicle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 指向目标活动载具的精确 `GameHandle`。
    - `destination`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 目标位置的绝对地图格坐标 `TripointCoord`（传入相对坐标或非地图格尺度坐标会抛出参数错误）。
    - `options`（[<code>CcbVehicleTeleportOptions</code>](#ccbvehicleteleportoptions)，可选）— 可选的 `CcbVehicleTeleportOptions` 表：支持 `force`（布尔值，`true` 表示跳过目标位置的碰撞阻挡检查强制放置；省略或为 `false` 时执行常规碰撞检查）。
- **返回值**
    - 返回 `CcbResult`：成功（`ok == true`）时 `value` 为 `{ moved, before, after }`，其中 `moved` 为布尔值表示载具是否成功完成传送，`before` 与 `after` 为传送前后的绝对地图格坐标。

<!-- ccb-lua-function:CcbVehiclesApi.value -->
#### `ccb.services.vehicles.value(vehicle, options)` {#ccbvehiclesapi-value}

评估指定活动载具当前在位部件及油箱内液态引擎燃料的货币总价值（单位：美分，`100` 代表 `$1.00`）。

- **参数**
    - `vehicle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 指向目标活动载具的精确 `GameHandle`。
    - `options`（[<code>CcbVehicleValueOptions</code>](#ccbvehiclevalueoptions)，可选）— 可选的 `CcbVehicleValueOptions` 估价选项表：支持 `post_cataclysm`（布尔值，`true` 按灾变后价值计算，`false` 按灾变前零售价计算，默认 `true`）与 `include_liquid_engine_fuel`（布尔值，在 `post_cataclysm` 为 `true` 时是否计入油箱内液态引擎燃料的价值，默认 `true`；灾变前模式下燃料项恒为 `0`）。
- **返回值**
    - 返回 `CcbResult`：成功（`ok == true`）时 `value` 为 `{ parts_cents, liquid_engine_fuel_cents, total_cents, post_cataclysm }`，分别给出部件价值、液态燃料价值、合计总价值（均为整数美分）及生效的估值模式。

### `ccb.services.weather` {#ccbweatherapi}

<!-- ccb-lua-class:CcbWeatherApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15630</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15630)

天气服务：查询当前天气与预报，或临时覆盖温度、光照、风力和天气类型。

**函数与方法 (21):**

<!-- ccb-lua-function:CcbWeatherApi.activate_lightning -->
#### `ccb.services.weather.activate_lightning()` {#ccbweatherapi-activate_lightning}

在当前活动世界中激活天气系统的闪电状态（`lightning_active = true`）；要求处于可写运行时阶段。沿用原生地面高度门控：仅当主玩家当前处于地面或空中（`z >= 0`）时才会激活闪电，若玩家身处地下（`z < 0`）则保持原状态不变（也不会清除已有的待发闪电）。

- **参数**
    - 无需传参
- **返回值**
    - 返回 `CcbResult`：成功（`ok == true`）时 `value` 为最新的 `CcbWeatherCurrentSnapshot` 当前天气快照（可通过其中的 `lightning_active` 查看闪电是否处于激活态）。

<!-- ccb-lua-function:CcbWeatherApi.append_light_event -->
#### `ccb.services.weather.append_light_event(level, duration, key)` {#ccbweatherapi-append_light_event}

按底层原生 `CUSTOM_LIGHT_LEVEL` 定时事件语义直接向队列尾部追加一条自定义环境光照事件，过期时刻为“当前回合 + `duration` + 1 秒”；要求处于可写运行时阶段。与带安全边界和同键覆盖逻辑的 `override_light` 不同，本函数接受完整的底层有符号整数强度与有符号时长，不限制待处理事件总数，且即使 `key` 与已有事件相同也始终追加新事件（环境自然光查询会优先消费队列中最早的一条该类事件）。

- **参数**
    - `level`（<code>integer</code>）— 原生有符号整数光照事件强度（写入定时事件的 `strength`）。
    - `duration`（[<code>TimeDuration</code>](entrypoint-and-core.md#timeduration)）— 叠加底层 `1 秒` 偏移前的有符号持续时长 `TimeDuration`（只要换算后的过期回合数未超出引擎整型时间范围即可）。
    - `key`（<code>string</code>，可选）— 可选的原生定时事件键字符串；省略时默认为空字符串 `""`，传入重复键时同样直接追加而不会替换已有事件。
- **返回值**
    - 返回 `CcbResult`：成功（`ok == true`）时 `value` 为 `CcbWeatherLightOverrideResult` 表（含 `level`、`duration`、`expires_at`、`key`、`accepted = true`，且 `replaced` 恒为 `false`）。

<!-- ccb-lua-function:CcbWeatherApi.clear_override -->
#### `ccb.services.weather.clear_override()` {#ccbweatherapi-clear_override}

清除当前的持久天气类型覆写（`weather_override`），将下次天气更新时间标记为当前回合（立即到期等待刷新），并保留任何已设定的温度或风力覆写；要求处于可写运行时阶段。

- **参数**
    - 无需传参
- **返回值**
    - 返回 `CcbResult`：成功（`ok == true`）时 `value` 为清除天气类型覆写后的 `CcbWeatherCurrentSnapshot` 快照。

<!-- ccb-lua-function:CcbWeatherApi.clear_overrides -->
#### `ccb.services.weather.clear_overrides()` {#ccbweatherapi-clear_overrides}

一次性清除天气管理器上的全部持久覆写项（包括天气类型覆写、强制温度覆写、风速覆写与风向覆写），清空温度缓存并将下次天气更新时间设为当前回合；要求处于可写运行时阶段。

- **参数**
    - 无需传参
- **返回值**
    - 返回 `CcbResult`：成功（`ok == true`）时 `value` 为所有覆写字段均已清空的 `CcbWeatherCurrentSnapshot` 快照。

<!-- ccb-lua-function:CcbWeatherApi.clear_temperature_override -->
#### `ccb.services.weather.clear_temperature_override()` {#ccbweatherapi-clear_temperature_override}

清除持久环境温度覆写（`forced_temperature`）并清空温度缓存，不影响已生效的天气类型或风力覆写；要求处于可写运行时阶段。

- **参数**
    - 无需传参
- **返回值**
    - 返回 `CcbResult`：成功（`ok == true`）时 `value` 为 `temperature_override` 已清空的 `CcbWeatherCurrentSnapshot` 快照。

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
      -- weather.value 包含当前天气 ID、气温、湿度与风速等字段
  end
  ```

<!-- ccb-lua-function:CcbWeatherApi.forecast -->
#### `ccb.services.weather.forecast(options)` {#ccbweatherapi-forecast}

基于当前活动世界的天气生成器与世界随机种子，按固定步长对指定地点和时间区间进行确定性天气预报采样，不会改动当前世界天气状态。整段预报跨度 `(limit - 1) * step` 最长不得超过 14 天，否则会抛出参数错误。

- **参数**
    - `options`（[<code>CcbWeatherForecastOptions</code>](#ccbweatherforecastoptions)，可选）— 可选的 `CcbWeatherForecastOptions` 采样选项表：支持 `start`（起始时间点 `TimePoint`，省略时默认取当前回合）、`position`（绝对地图格坐标 `TripointCoord`，省略时默认取主玩家当前位置）、`step`（采样时间步长 `TimeDuration`，须在 `1 分钟 .. 24 小时` 之间，默认 `1 小时`）、`limit`（采样点数量，整数 `0..168`，默认 `24` 且受 14 天总跨度约束）与 `respect_override`（当前存在 `weather_override` 时是否用该覆写替换预报天气状况，布尔值，默认 `true`）。
- **返回值**
    - 返回 `CcbWeatherForecastPage` 预报分页表（含 `items` 逐点 `CcbWeatherPointSnapshot` 数组、`returned`、`limit`、实际生效的 `start`、`step`、`position` 以及 `respected_override`）。

<!-- ccb-lua-function:CcbWeatherApi.generator -->
#### `ccb.services.weather.generator()` {#ccbweatherapi-generator}

读取当前活动世界所在区域生效的天气生成器（`weather_generator`）配置快照，包括气候站编号、基准温湿度/气压/风速、四季温湿度修正值、黑白名单及按优先级排列的候选天气类型列表。

- **参数**
    - 无需传参
- **返回值**
    - 返回脱离底层对象的 `CcbWeatherGeneratorSnapshot` 快照表。

<!-- ccb-lua-function:CcbWeatherApi.limits -->
#### `ccb.services.weather.limits()` {#ccbweatherapi-limits}

查询 `ccb.services.weather` 模块各项参数与分页结果的硬性上限配置（如天气目录单页上限 256、预报最多 168 点与最长 14 天跨度、风速覆写上限 300 mph、最高温度 1000 K，以及 `override_light` 的强度、时长、键长和最大 256 条待处理光照事件限制）。无需活动游戏世界即可读取。

- **参数**
    - 无需传参
- **返回值**
    - 返回包含全部边界常量与时长上下限的 `CcbWeatherLimits` 表。

<!-- ccb-lua-function:CcbWeatherApi.override_light -->
#### `ccb.services.weather.override_light(level, duration, key)` {#ccbweatherapi-override_light}

创建或按协调键原地更新一条带安全边界校验的自定义环境光照定时事件（`CUSTOM_LIGHT_LEVEL`），实际过期时刻为“当前回合 + `duration` + 1 秒”；要求处于可写运行时阶段。若提供了非空 `key` 且队列中已存在同键的该类事件，则直接更新其强度与过期时间（`replaced = true`）；否则新增一条事件（当前待处理的该类事件总数已达 256 条上限时会抛出错误）。

- **参数**
    - `level`（<code>integer</code>）— 自定义环境光照等级整数，取值范围必须为 `0..1000000`（越界抛出参数错误）。
    - `duration`（[<code>TimeDuration</code>](entrypoint-and-core.md#timeduration)）— 光照覆写持续时长 `TimeDuration`，范围必须为 `0 回合 .. 10000 天`（底层会在此时长基础上额外加 `1 秒` 作为过期点）。
    - `key`（<code>string</code>，可选）— 可选的协调键字符串，最长 `256` 字节且不得包含空字符 `'\0'`；省略或传空字符串 `""` 时不做同键替换，每次均新增一条无键光照事件。
- **返回值**
    - 返回 `CcbResult`：成功（`ok == true`）时 `value` 为 `CcbWeatherLightOverrideResult` 表（含 `level`、`duration`、`expires_at`、`key`、`accepted = true` 及表示是否覆盖了既有同键事件的 `replaced`）。

<!-- ccb-lua-function:CcbWeatherApi.refresh -->
#### `ccb.services.weather.refresh()` {#ccbweatherapi-refresh}

将天气管理器的下次天气更新时间（`next_update`）设为当前回合使其立即到期，并返回当前天气快照；要求处于可写运行时阶段。

- **参数**
    - 无需传参
- **返回值**
    - 返回 `CcbResult`：成功（`ok == true`）时 `value` 为最新的 `CcbWeatherCurrentSnapshot` 当前天气快照。

<!-- ccb-lua-function:CcbWeatherApi.request_update -->
#### `ccb.services.weather.request_update()` {#ccbweatherapi-request_update}

将常规天气更新的到期时间设为当前回合，使引擎在本回合正常更新阶段重新计算天气，但调用当下不会立即重算天气，也不会构造快照；要求处于可写运行时阶段。

- **参数**
    - 无需传参
- **返回值**
    - 无返回值（返回 nil）。

<!-- ccb-lua-function:CcbWeatherApi.set_current_temperature -->
#### `ccb.services.weather.set_current_temperature(temperature)` {#ccbweatherapi-set_current_temperature}

直接修改当前瞬时天气采样点的环境温度并清空温度缓存；要求处于可写运行时阶段。注意这不会设置持久覆写，下一次常规天气刷新时该采样值可能会被新采样的天气温度替换（若需持久锁温请使用 `set_temperature_override`）。

- **参数**
    - `temperature`（[<code>UnitValue</code>](entrypoint-and-core.md#unitvalue)）— 新的瞬时环境温度 `UnitValue<temperature>`，换算为开尔文后须在 `0..1000 K` 范围内，否则抛出参数错误。
- **返回值**
    - 返回 `CcbResult`：成功修改采样并清缓存后（`ok == true`），`value` 为布尔值 `true`。

<!-- ccb-lua-function:CcbWeatherApi.set_humidity -->
#### `ccb.services.weather.set_humidity(humidity)` {#ccbweatherapi-set_humidity}

直接修改当前瞬时天气采样点的湿度数值并清空温度缓存；要求处于可写运行时阶段。下次常规天气刷新可能会覆盖该瞬时采样值。

- **参数**
    - `humidity`（<code>number</code>）— 新的瞬时湿度数值，必须为 `-1000..1000` 范围内的有限实数。
- **返回值**
    - 返回 `CcbResult`：成功修改采样后（`ok == true`），`value` 为布尔值 `true`。

<!-- ccb-lua-function:CcbWeatherApi.set_override -->
#### `ccb.services.weather.set_override(id)` {#ccbweatherapi-set_override}

设置持久生效的天气类型覆写（`weather_override`），同时将下次天气更新时间设为当前回合；要求处于可写运行时阶段。设定后世界天气将锁定为该类型，直至调用 `clear_override` 或 `clear_overrides` 解除。

- **参数**
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要强制生效的天气类型 `GameId<weather_type>`，必须为已注册的有效天气 ID。
- **返回值**
    - 返回 `CcbResult`：成功（`ok == true`）时 `value` 为包含最新 `weather_override` 的 `CcbWeatherCurrentSnapshot` 快照。

<!-- ccb-lua-function:CcbWeatherApi.set_pressure -->
#### `ccb.services.weather.set_pressure(pressure)` {#ccbweatherapi-set_pressure}

直接修改当前瞬时天气采样点的气压数值并清空温度缓存；要求处于可写运行时阶段。下次常规天气刷新可能会覆盖该瞬时采样值。

- **参数**
    - `pressure`（<code>number</code>）— 新的瞬时气压采样值，必须为 `-10000..100000` 范围内的有限实数。
- **返回值**
    - 返回 `CcbResult`：成功修改采样后（`ok == true`），`value` 为布尔值 `true`。

<!-- ccb-lua-function:CcbWeatherApi.set_temperature_override -->
#### `ccb.services.weather.set_temperature_override(temperature)` {#ccbweatherapi-set_temperature_override}

设置持久生效的强制环境温度覆写（`forced_temperature`）并清空温度缓存；要求处于可写运行时阶段。与 `set_current_temperature` 不同，该覆写不会因常规天气刷新而失效，直到调用 `clear_temperature_override` 或 `clear_overrides` 清除。

- **参数**
    - `temperature`（[<code>UnitValue</code>](entrypoint-and-core.md#unitvalue)）— 要持久锁定的环境温度 `UnitValue<temperature>`，换算为开尔文后须在 `0..1000 K` 范围内。
- **返回值**
    - 返回 `CcbResult`：成功（`ok == true`）时 `value` 为更新后的 `CcbWeatherCurrentSnapshot` 快照。

<!-- ccb-lua-function:CcbWeatherApi.set_wind -->
#### `ccb.services.weather.set_wind(options)` {#ccbweatherapi-set_wind}

单独或同时设置、清除持久生效的风速与风向覆写，并将下次天气更新时间设为当前回合；要求处于可写运行时阶段。

- **参数**
    - `options`（[<code>CcbWeatherWindOptions</code>](#ccbweatherwindoptions)）— 风力覆写配置表 `CcbWeatherWindOptions`：支持 `speed_mph`（风速覆写整数，单位 mph，范围 `0..300`）、`direction_degrees`（风向角度覆写整数，范围 `0..359`）、`clear_speed`（布尔值，清除风速覆写）与 `clear_direction`（布尔值，清除风向覆写）。表中至少须包含一项有效变更，不得传入未知键，且同一维度不得同时既设值又置清除为 `true`，否则抛出参数错误。
- **返回值**
    - 返回 `CcbResult`：成功（`ok == true`）时 `value` 为更新后的 `CcbWeatherCurrentSnapshot` 快照。

<!-- ccb-lua-function:CcbWeatherApi.set_windpower -->
#### `ccb.services.weather.set_windpower(windpower)` {#ccbweatherapi-set_windpower}

直接修改当前瞬时天气采样点的风力（`windpower`，单位 mph）并清空温度缓存；要求处于可写运行时阶段。下次常规天气刷新可能会覆盖该瞬时采样值。

- **参数**
    - `windpower`（<code>number</code>）— 新的瞬时风力采样值，必须为 `-1000..1000` 范围内的有限实数。
- **返回值**
    - 返回 `CcbResult`：成功修改采样后（`ok == true`），`value` 为布尔值 `true`。

<!-- ccb-lua-function:CcbWeatherApi.type -->
#### `ccb.services.weather.type(id)` {#ccbweatherapi-type}

按天气类型 ID 读取单个已注册天气定义的完整属性快照（含显示符号、远程/视野惩罚、光照乘数、声音衰减、降水量与等级、温度修正、持续时长上下限、前置天气及定义来源 Mod）。无需活动游戏世界即可查询。

- **参数**
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要查询的天气类型 `GameId<weather_type>`，传入错误类型或未注册 ID 会抛出参数错误。
- **返回值**
    - 返回脱离底层对象的 `CcbWeatherTypeSnapshot` 快照表。

<!-- ccb-lua-function:CcbWeatherApi.types -->
#### `ccb.services.weather.types(options)` {#ccbweatherapi-types}

分页检索所有已注册的天气类型定义快照，结果按天气 ID 的字节序升序排列，支持按关键字、是否危险天气以及是否降雨进行过滤。无需活动游戏世界即可查询。

- **参数**
    - `options`（[<code>CcbWeatherListOptions</code>](#ccbweatherlistoptions)，可选）— 可选的 `CcbWeatherListOptions` 过滤分页表：支持 `offset`（整数 `0..1000000`，默认 `0`）、`limit`（整数 `0..256`，默认 `64`）、`query`（最长 `128` 字节的不区分大小写 ID/名称搜索子串）、`dangerous`（按 `dangerous` 标志过滤的布尔值）与 `rains`（按 `rains` 标志过滤的布尔值）；省略时返回前 `64` 条天气类型，传入未知键会抛出参数错误。
- **返回值**
    - 返回 `CcbWeatherListPage` 分页表（含 `items` 快照数组、`total`、`returned`、`offset`、`limit` 及 `truncated`）。

### `ccb.services.zones` {#ccbzonesapi}

<!-- ccb-lua-class:CcbZonesApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15830</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15830)

`ccb.services.zones` 提供区域类型定义查询，以及阵营全局区域（`global`）、随玩家移动的个人相对区域（`personal`）和车载区域（`vehicle`）的列表检索、坐标命中判定、创建、重命名、启停、移动与删除服务。Mod 作者可用它自动化规划据点仓储/农场/维修输出区，或在任务脚本中动态检测和划定功能作业范围。所有活动区域实例通过带生命周期与身份校验的 `ZoneToken` 引用（重命名或移动区域会使旧令牌失效，后续操作须改用返回快照中的新 `zone.token`）；个人区域在创建和改位时必须传入相对地图格坐标，全局区域必须传入绝对地图格坐标，而车载区域仅作为当前已加载地图的只读视图提供，任何创建或修改车载区域的请求都会返回 `unsupported_vehicle_mutation` 错误。

**函数与方法 (12):**

<!-- ccb-lua-function:CcbZonesApi.at -->
#### `ccb.services.zones.at(position, options)` {#ccbzonesapi-at}

查询指定阵营名下所有覆盖了给定绝对地图格坐标的活动区域（含全局区域、当前视图下的个人区域及已加载地图内的车载区域），结果按区域种类、阵营、类型、名称与边界坐标稳定排序。

- **参数**
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 要检测覆盖关系的绝对地图格坐标 `TripointCoord`（传入相对坐标或非地图格尺度会抛出参数错误）。
    - `options`（[<code>CcbZoneListOptions</code>](#ccbzonelistoptions)，可选）— 可选的 `CcbZoneListOptions` 过滤分页表：支持 `offset`（整数 `0..1000000`，默认 `0`）、`limit`（整数 `0..256`，默认 `64`）、`query`（匹配区域名称或区域类型 ID 的不区分大小写子串，最长 `128` 字节）、`faction`（所属阵营 `GameId<faction>`，省略时默认为玩家追随者阵营 `"your_followers"`）、`type`（按区域类型 `GameId<zone>` 过滤）及 `kind`（按 `"global"`、 `"personal"` 或 `"vehicle"` 过滤）。
- **返回值**
    - 返回 `CcbResult`：成功（`ok == true`）时 `value` 为 `CcbZoneListPage` 分页表（含 `items` 区域快照数组、`faction`、查询坐标 `position`、`offset`、`limit`、`total`、`returned` 及 `has_more`）。

<!-- ccb-lua-function:CcbZonesApi.contains -->
#### `ccb.services.zones.contains(token, position)` {#ccbzonesapi-contains}

判断给定的绝对地图格坐标是否落在指定 `ZoneToken` 所代表的活动区域内部（遵循该区域自身的边界与 `invert` 反转包含规则）。

- **参数**
    - `token`（[<code>ZoneToken</code>](content.md#zonetoken)）— 指向目标活动区域的 `ZoneToken` 令牌。
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 要测试的绝对地图格坐标 `TripointCoord`。
- **返回值**
    - 返回 `CcbResult`：成功（`ok == true`）时 `value` 为布尔值（`true` 表示该坐标在区域内）；若令牌已过期或区域已被删除/改名/移位则 `ok == false`。

<!-- ccb-lua-function:CcbZonesApi.create -->
#### `ccb.services.zones.create(options)` {#ccbzonesapi-create}

在当前活动世界中创建一个新的全局区域（`"global"`）或个人相对区域（`"personal"`），自动将起止角点规范化为同一 Z 层上的左上与右下边界；要求处于可写运行时阶段。区域单轴边长不得超过 256 格且总面积不得超过 65536 格；车载区域（`"vehicle"`）为只读地图视图，无法通过本接口创建（会返回 `error.code = "unsupported_vehicle_mutation"`），若已存在完全相同的区域则返回 `"duplicate_zone"`。

- **参数**
    - `options`（[<code>CcbZoneCreateOptions</code>](#ccbzonecreateoptions)）— 必填的 `CcbZoneCreateOptions` 创建配置表：必须提供 `name`（非空名称，最长 `55` 字节）、`type`（有效的 `GameId<zone>`；当 `kind == "personal"` 时该类型必须支持个人区域 `can_be_personal`）、`kind`（必填字符串 `"global"` 或 `"personal"`）、`start` 与 `end`（同一 Z 层上的两个对角 `TripointCoord`：`"personal"` 必须用相对地图格坐标，`"global"` 必须用绝对地图格坐标）；可选提供 `faction`（所属 `GameId<faction>`，默认 `"your_followers"`）、`invert`（是否反转包含规则，默认 `false`）及 `enabled`（初始是否启用，默认 `true`）。
- **返回值**
    - 返回 `CcbResult`：成功（`ok == true`）时 `value` 为新建区域的 `CcbZoneSnapshot` 快照（其中的 `value.token` 即为后续操作该区域所需的 `ZoneToken`）。

<!-- ccb-lua-function:CcbZonesApi.get -->
#### `ccb.services.zones.get(token)` {#ccbzonesapi-get}

解析给定的 `ZoneToken` 并读取该活动区域的最新只读快照（包含边界坐标、个人区域相对坐标、启用/临时禁用状态及区域可配置选项摘要）。

- **参数**
    - `token`（[<code>ZoneToken</code>](content.md#zonetoken)）— 目标活动区域的 `ZoneToken` 令牌。
- **返回值**
    - 返回 `CcbResult`：成功（`ok == true`）时 `value` 为 `CcbZoneSnapshot` 表；若令牌所属存档/运行时已切换，或原区域已被删除、改名、移位导致身份变更，则 `ok == false`。

<!-- ccb-lua-function:CcbZonesApi.list -->
#### `ccb.services.zones.list(options)` {#ccbzonesapi-list}

分页列举指定阵营名下的全部活动区域快照，支持按区域种类（全局/个人/车载）、区域类型及名称/类型关键字筛选，结果按确定性顺序排列。

- **参数**
    - `options`（[<code>CcbZoneListOptions</code>](#ccbzonelistoptions)，可选）— 可选的 `CcbZoneListOptions` 过滤分页表：支持 `offset`（整数 `0..1000000`，默认 `0`）、`limit`（整数 `0..256`，默认 `64`）、`query`（匹配名称或类型 ID 的不区分大小写子串，最长 `128` 字节）、`faction`（所属阵营 `GameId<faction>`，省略时默认 `"your_followers"`）、`type`（按 `GameId<zone>` 过滤）及 `kind`（按 `"global"`、`"personal"` 或 `"vehicle"` 过滤）。
- **返回值**
    - 返回 `CcbResult`：成功（`ok == true`）时 `value` 为 `CcbZoneListPage` 分页表（含 `items`、`faction`、`offset`、`limit`、`total`、`returned` 与 `has_more`）。

<!-- ccb-lua-function:CcbZonesApi.remove -->
#### `ccb.services.zones.remove(token)` {#ccbzonesapi-remove}

从世界区域管理器中删除指定的全局或个人区域并刷新区域缓存；要求处于可写运行时阶段。车载区域不可修改，传入车载 `ZoneToken` 会返回 `ok == false` 且 `error.code = "unsupported_vehicle_mutation"`。

- **参数**
    - `token`（[<code>ZoneToken</code>](content.md#zonetoken)）— 指向待删除非车载活动区域的 `ZoneToken` 令牌（删除成功后该令牌即失效）。
- **返回值**
    - 返回 `CcbResult`：成功（`ok == true`）时 `value` 为 `CcbZoneRemoveResult` 表 `{ removed = true, zone }`，其中 `zone` 保存了移除前瞬间的 `CcbZoneSnapshot` 快照。

<!-- ccb-lua-function:CcbZonesApi.rename -->
#### `ccb.services.zones.rename(token, name)` {#ccbzonesapi-rename}

重命名指定的全局或个人区域；要求处于可写运行时阶段。若改名后会与同阵营既有区域完全重名同界，则返回 `duplicate_zone` 错误；车载区域返回 `unsupported_vehicle_mutation`。注意区域名称属于 `ZoneToken` 身份的一部分，改名成功后旧 `token` 会失效，后续操作须改用返回结果中的 `value.zone.token`。

- **参数**
    - `token`（[<code>ZoneToken</code>](content.md#zonetoken)）— 指向待重命名非车载区域的 `ZoneToken` 令牌。
    - `name`（<code>string</code>）— 新的区域名称字符串，非空且长度不得超过 `55` 字节（为空或超长会抛出参数错误）。
- **返回值**
    - 返回 `CcbResult`：成功（`ok == true`）时 `value` 为 `{ before, after, changed, zone }`，包含修改前后的名称、是否发生变更及携带新 `token` 的 `CcbZoneSnapshot`。

<!-- ccb-lua-function:CcbZonesApi.set_enabled -->
#### `ccb.services.zones.set_enabled(token, enabled)` {#ccbzonesapi-set_enabled}

设置指定非车载区域的启用状态，并同时将该区域的临时禁用标志（`temporarily_disabled`）清零后刷新缓存；要求处于可写运行时阶段。车载区域令牌会返回 `unsupported_vehicle_mutation` 错误。

- **参数**
    - `token`（[<code>ZoneToken</code>](content.md#zonetoken)）— 指向目标非车载区域的 `ZoneToken` 令牌。
    - `enabled`（<code>boolean</code>）— `true` 启用该区域，`false` 禁用该区域（两种情况都会将 `temporarily_disabled` 重置为 `false`）。
- **返回值**
    - 返回 `CcbResult`：成功（`ok == true`）时 `value` 为 `{ before, after, temporary_before, temporary_after, changed, zone }`，记录修改前后的启用与临时禁用状态以及最新 `CcbZoneSnapshot`。

<!-- ccb-lua-function:CcbZonesApi.set_position -->
#### `ccb.services.zones.set_position(token, start, finish)` {#ccbzonesapi-set_position}

调整指定全局或个人区域的矩形起止边界并刷新缓存；要求处于可写运行时阶段。两个对角坐标必须位于同一 Z 层，规范化后的单边长度不超过 256 格且总面积不超过 65536 格；车载区域返回 `unsupported_vehicle_mutation`，与既有区域完全重合时返回 `duplicate_zone`。注意移动边界会改变区域身份并使旧 `token` 失效，后续请改用 `value.zone.token`。

- **参数**
    - `token`（[<code>ZoneToken</code>](content.md#zonetoken)）— 指向目标非车载区域的 `ZoneToken` 令牌。
    - `start`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 新的起始角点 `TripointCoord`：个人区域（`personal`）必须传入相对地图格坐标（可配合快照的 `relative_start` 往返读写），全局区域（`global`）必须传入绝对地图格坐标。
    - `finish`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 与 `start` 处于同一 Z 层的对角终点 `TripointCoord`（坐标系原点与尺度要求同 `start`）。
- **返回值**
    - 返回 `CcbResult`：成功（`ok == true`）时 `value` 为 `{ before_start, before_end, after_start, after_end, changed, zone }`，其中 `zone.token` 为更新边界后的新有效 `ZoneToken`。

<!-- ccb-lua-function:CcbZonesApi.set_temporary_disabled -->
#### `ccb.services.zones.set_temporary_disabled(token, disabled)` {#ccbzonesapi-set_temporary_disabled}

设置或解除非车载区域的临时禁用状态（`temporarily_disabled`），并同步将 `enabled` 设为 `!disabled` 后刷新区域缓存；要求处于可写运行时阶段。车载区域令牌会返回 `unsupported_vehicle_mutation` 错误。

- **参数**
    - `token`（[<code>ZoneToken</code>](content.md#zonetoken)）— 指向目标非车载区域的 `ZoneToken` 令牌。
    - `disabled`（<code>boolean</code>）— `true` 将区域标记为临时禁用并把 `enabled` 置为 `false`；`false` 解除临时禁用并恢复 `enabled = true`。
- **返回值**
    - 返回 `CcbResult`：成功（`ok == true`）时 `value` 为 `{ before, after, enabled_before, enabled_after, changed, zone }`，记录临时禁用与启用标志在修改前后的布尔值及最新区域快照。

<!-- ccb-lua-function:CcbZonesApi.type -->
#### `ccb.services.zones.type(id)` {#ccbzonesapi-type}

按区域类型 ID 读取单个已注册区域类型定义的静态快照，包含本地化名称、功能描述、是否允许作为个人区域（`can_be_personal`）、是否隐藏、关联地形场 ID 及定义来源 Mod。

- **参数**
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要查询的区域类型 `GameId<zone>`，传入非 `zone` 类别或未注册 ID 会抛出参数错误。
- **返回值**
    - 返回脱离底层对象的 `CcbZoneTypeSnapshot` 快照表。

<!-- ccb-lua-function:CcbZonesApi.types -->
#### `ccb.services.zones.types(options)` {#ccbzonesapi-types}

分页检索所有已注册的区域类型定义快照，结果按区域类型 ID 的字节序升序排列，支持对 ID 与本地化名称做不区分大小写的子串搜索。

- **参数**
    - `options`（[<code>CcbZoneTypeListOptions</code>](#ccbzonetypelistoptions)，可选）— 可选的 `CcbZoneTypeListOptions` 查询表：支持 `offset`（整数 `0..1000000`，默认 `0`）、`limit`（整数 `0..256`，默认 `64`）与 `query`（最长 `128` 字节的不区分大小写搜索词）；省略时返回前 `64` 条区域类型定义。
- **返回值**
    - 返回 `CcbZoneTypePage` 分页表（含 `items` 快照数组、`offset`、`limit`、`total`、`returned` 及 `has_more`）。

### `ccb.services.space` {#ccbspaceapi}

<!-- ccb-lua-class:CcbSpaceApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:22312</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L22312)

轨道力学与地月空间计算服务：传播轨道、查月球星历、过境预报、转移规划、辐射与通视。

**函数与方法 (9):**

<!-- ccb-lua-function:CcbSpaceApi.line_of_sight -->
#### `ccb.services.space.line_of_sight(from, to)` {#ccbspaceapi-line_of_sight}

检测同一模拟时刻空间中两点之间的几何连线是否被球形地球（半径 `6371 km`）或球形月球（半径 `1737.4 km`，位置取自该时刻离线月球星历）遮挡，并计算直线距离与单程真空光行时。若起点与终点的 `time_s` 不一致会抛出参数错误。

- **参数**
    - `from`（[<code>CcbSpaceState</code>](#ccbspacestate)）— 视线起点的空间状态 `CcbSpaceState`（`frame` 须为 `"simulation_inertial"`，`center` 可为 `"earth"` 或 `"moon"`）。
    - `to`（[<code>CcbSpaceState</code>](#ccbspacestate)）— 视线终点的空间状态 `CcbSpaceState`（`time_s` 必须与 `from.time_s` 完全相同，`center` 可以与起点不同，内部会自动统一到地心系计算）。
- **返回值**
    - 返回 `CcbSpaceSightline` 表 `{ earth_blocked, moon_blocked, visible, distance_km, light_time_s }`（当地球与月球均未遮挡时 `visible` 为 `true`；即使被遮挡也会照常返回几何距离与秒级单程光行时 `light_time_s`）。

<!-- ccb-lua-function:CcbSpaceApi.moon_ephemeris -->
#### `ccb.services.space.moon_ephemeris(time_s)` {#ccbspaceapi-moon_ephemeris}

计算指定时刻月球相对地球的位置与速度。

- **参数**
    - `time_s`（<code>number</code>）— 时刻（秒）。
- **返回值**
    - 返回 `CcbResult`（含月球星历数据）。

<!-- ccb-lua-function:CcbSpaceApi.next_pass -->
#### `ccb.services.space.next_pass(elements, site, begin_s, end_s, minimum_elevation_deg)` {#ccbspaceapi-next_pass}

在给定时间窗口内对围绕地球或月球运行的二体轨道按自适应步长（`1..120 秒`）采样，搜索目标相对于旋转球形地球地面测站首次升至最低仰角掩码之上的过境窗口，并用二分与三分搜索精化升起、落入和最高仰角时刻。极短的擦边过境可能因短于采样步长而被漏检；若搜索时间跨度过长导致所需采样步数超过 32768 步，会抛出参数错误提醒缩短窗口。

- **参数**
    - `elements`（[<code>CcbSpaceOrbit</code>](#ccbspaceorbit)）— 被观测目标的开普勒轨道根数表 `CcbSpaceOrbit`（`center` 为 `"earth"` 或 `"moon"`，含近拱点/远拱点高度及可选轨道角度与历元）。
    - `site`（[<code>CcbSpaceObserver</code>](#ccbspaceobserver)）— 地球测站位置表 `CcbSpaceObserver`：含球面纬度 `latitude_deg`（`-90..90`）、东经为正的经度 `longitude_deg`（`-180..180`）及可选海拔 `altitude_km`（`0..100 km`，省略时默认为 `0`）。
    - `begin_s`（<code>number</code>）— 搜索起始模拟时间（单位：秒，范围 `±1e11`）。
    - `end_s`（<code>number</code>）— 搜索结束模拟时间（单位：秒，范围 `±1e11`，必须严格大于 `begin_s`）。
    - `minimum_elevation_deg`（<code>number</code>，可选）— 可选的最低几何仰角掩码（单位：度，取值范围 `[0, 90)`，即含 `0` 不含 `90`）；省略时默认为 `0`（当地地平线）。
- **返回值**
    - 若区间内存在满足仰角掩码的过境，返回 `CcbSpacePass` 表 `{ rise_s, peak_s, set_s, peak_elevation_deg, clipped_at_start, clipped_at_end }`（含起落/峰值时刻、峰值仰角，以及过境是否在查询窗口起点已在进行或在终点仍未结束的截断标记）；若窗口内无过境则返回 `nil`。

<!-- ccb-lua-function:CcbSpaceApi.observe -->
#### `ccb.services.space.observe(target, site, minimum_elevation_deg)` {#ccbspaceapi-observe}

计算指定空间状态在旋转球形地球测站（恒星日自转周期 `86164.0905 秒`）处的瞬时站心几何方位角、仰角、斜距、径向距离变化率以及是否高于给定几何仰角掩码。仅做纯几何视线仰角判断，不计大气折射、地球以外遮挡或无线电链路预算；若目标与测站坐标重合会抛出错误。

- **参数**
    - `target`（[<code>CcbSpaceState</code>](#ccbspacestate)）— 被观测目标的空间状态 `CcbSpaceState`（`frame = "simulation_inertial"`，`center` 为 `"earth"` 或 `"moon"`）。
    - `site`（[<code>CcbSpaceObserver</code>](#ccbspaceobserver)）— 地球测站参数表 `CcbSpaceObserver`（`latitude_deg` 在 `-90..90`，`longitude_deg` 在 `-180..180`，可选 `altitude_km` 在 `0..100`，默认 `0`）。
    - `minimum_elevation_deg`（<code>number</code>，可选）— 可选的最低几何可见仰角掩码（单位：度，范围 `[0, 90)`）；省略时默认为 `0`。
- **返回值**
    - 返回 `CcbSpaceObservation` 表 `{ azimuth_deg, elevation_deg, distance_km, range_rate_km_s, visible }`（`azimuth_deg` 从正北顺时针计 `0..360` 度，天顶/天底处不确定；`range_rate_km_s` 距离增大时为正；`visible` 表示 `elevation_deg >= minimum_elevation_deg`）。

<!-- ccb-lua-function:CcbSpaceApi.plan_lunar_transfer -->
#### `ccb.services.space.plan_lunar_transfer(departure_s, earth_parking_altitude_km, lunar_parking_altitude_km)` {#ccbspaceapi-plan_lunar_transfer}

规划从指定时刻出发、与遭遇时刻月球轨道共面的简化霍曼式地月滑行转移椭圆，求解首次进入月球简化引力影响球（距月心 `66100 km`）的时刻与月心状态，并估算地球圆轨道出发加速脉冲与月球目标圆轨道切向捕获脉冲的速度增量（不含轨道调相与变轨倾角修正）。

- **参数**
    - `departure_s`（<code>number</code>）— 地球停泊轨道出发时刻（共享模拟秒，范围 `±1e11`）。
    - `earth_parking_altitude_km`（<code>number</code>）— 地球初始圆形停泊轨道距 `6371 km` 参考球面的高度（单位：km，允许范围 `160..100000`）。
    - `lunar_parking_altitude_km`（<code>number</code>）— 目标月球圆形停泊轨道距 `1737.4 km` 参考球面的高度（单位：km，允许范围 `20..20000`）。
- **返回值**
    - 返回 `CcbSpaceLunarTransfer` 规划结果表（含仅在 `[departure_s, lunar_entry_s]` 有效的地心转移椭圆 `earth_leg`、`departure_s`、进入月球影响球时刻 `lunar_entry_s`、名义月心交会时刻 `lunar_encounter_s`、出发/捕获/总速度增量 `*_delta_v_km_s`、所需初始共面圆轨道状态 `required_parking_state` 及进入月球影响球时的月心状态 `lunar_entry`）。

<!-- ccb-lua-function:CcbSpaceApi.propagate -->
#### `ccb.services.space.propagate(elements, time_s)` {#ccbspaceapi-propagate}

围绕球形地球或球形月球进行无摄动束缚二体开普勒轨道解析外推，计算指定模拟时刻的位置、速度、参考球面高度及轨道周期。

- **参数**
    - `elements`（[<code>CcbSpaceOrbit</code>](#ccbspaceorbit)）— 轨道根数表 `CcbSpaceOrbit`：必填 `center`（`"earth"` 或 `"moon"`）、`periapsis_altitude_km`（近拱点距中心天体参考球面的正高度，须 `> 0`）与 `apoapsis_altitude_km`（远拱点高度，须 `>= periapsis_altitude_km`，且远拱点轨道半径对地球不超过 `450000 km`、对月球不超过 `66100 km`）；可选 `inclination_deg`（`0..180`）、`ascending_node_deg`（`0..360`）、`argument_of_periapsis_deg`（`0..360`）、`mean_anomaly_deg`（`0..360`）与历元 `epoch_s`（`±1e11`），所有可选字段省略时均默认为 `0`。
    - `time_s`（<code>number</code>）— 目标外推模拟时间（单位：秒，范围 `±1e11`，可早于或晚于 `epoch_s`）。
- **返回值**
    - 返回 `CcbSpaceOrbitalState` 表（含 `center`、`frame = "simulation_inertial"`、`time_s`、`position_km`、`velocity_km_s`、距中心参考球面的径向高度 `altitude_km` 及轨道周期 `period_s`）。

<!-- ccb-lua-function:CcbSpaceApi.radiation -->
#### `ccb.services.space.radiation(target, options)` {#ccbspaceapi-radiation}

在给定空间位置处估算面向游戏玩法的电离辐射剂量率（银河宇宙射线、约 3500 km 与 20000 km 双层捕获辐射带以及太阳粒子事件）和静态驻留累积剂量。若采样点位于地球或月球参考球体内部会抛出参数错误；该曲线为可调游戏危险度模型，不可用于现实辐射防护评估。

- **参数**
    - `target`（[<code>CcbSpaceState</code>](#ccbspacestate)）— 位于地球与月球表面之外的采样点空间状态 `CcbSpaceState`。
    - `options`（[<code>CcbSpaceRadiationOptions</code>](#ccbspaceradiationoptions)，可选）— 可选的 `CcbSpaceRadiationOptions` 屏蔽与暴露参数表：支持 `shield_g_cm2`（等效屏蔽面密度，单位 `g/cm²`，范围 `0..10000`，默认 `0`）、`solar_event_strength`（游戏太阳风暴强度系数，范围 `0..100`，默认 `0`）与 `duration_s`（在该单点静态暴露的持续秒数，范围 `0..1e9`，默认 `0`，不做沿轨积分）；省略时按无屏蔽、无太阳风暴、暴露 `0` 秒计算瞬时剂量率。
- **返回值**
    - 返回 `CcbSpaceRadiationSample` 表 `{ galactic_msv_h, trapped_msv_h, solar_msv_h, total_msv_h, dose_msv }`（各分量与总剂量率单位为 `mSv/h`，`dose_msv` 为 `total_msv_h * duration_s / 3600` 的累积毫西弗剂量）。

<!-- ccb-lua-function:CcbSpaceApi.recenter -->
#### `ccb.services.space.recenter(target, center)` {#ccbspaceapi-recenter}

利用内置离线月球星历，在同一模拟时刻将空间状态的位置和速度原点在地球（`"earth"`）与月球（`"moon"`）之间平移，不旋转平行的 `"simulation_inertial"` 坐标轴。若目标的当前中心已与 `center` 相同则原样返回。

- **参数**
    - `target`（[<code>CcbSpaceState</code>](#ccbspacestate)）— 待转换原点的空间状态 `CcbSpaceState`（`frame` 须为 `"simulation_inertial"`，`time_s` 在 `±1e11` 内，位置和速度模长不超过 `1e9`）。
    - `center`（<code>CcbSpaceBody</code>）— 新的参考中心天体 `CcbSpaceBody`，取值为 `"earth"` 或 `"moon"`。
- **返回值**
    - 返回以 `center` 为新原点的 `CcbSpaceState` 表（保持相同的 `time_s` 与 `"simulation_inertial"` 坐标轴方向）。

<!-- ccb-lua-function:CcbSpaceApi.sunlit -->
#### `ccb.services.space.sunlit(target, direction_to_sun)` {#ccbspaceapi-sunlit}

根据调用方给定的指向太阳惯性方向向量，检测目标空间位置是否未被球形地球或该时刻的球形月球遮挡（纯几何本影圆柱射线测试，不含半影渐变或大气折射）。

- **参数**
    - `target`（[<code>CcbSpaceState</code>](#ccbspacestate)）— 待检测光照状态的空间位置状态 `CcbSpaceState`。
    - `direction_to_sun`（[<code>CcbSpaceVector</code>](#ccbspacevector)）— 在 `"simulation_inertial"` 坐标系下指向太阳的非零三维方向向量 `CcbSpaceVector`（`{ x, y, z }`，模长须在 `(1e-12, 1e9]` 内，函数内部会自动归一化）。
- **返回值**
    - 返回布尔值：`true` 表示目标处于阳光直射下，`false` 表示被地球或月球阴影遮挡。

### `ccb.services.environment_models` {#ccbenvironmentmodelsapi}

<!-- ccb-lua-class:CcbEnvironmentModelsApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:22212</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L22212)

`ccb.services.environment_models` 提供三个独立的地球物理与近地轨道玩法近似计算模型：电离层 D/E/F 层 Chapman 电子密度剖面、干空气静力对流层温压密与声速剖面，以及无摄动近地开普勒二体轨道外推。Mod 作者可在短波无线电传播推演、高空气球与飞行器大气参数计算或低轨卫星脚本中使用这些纯函数工具。所有接口均为只读、确定性且无状态的计算调用（不读取也不影响世界当前天气或空间天气），输入参数超出各自物理定义区间时会直接抛出参数错误。

**函数与方法 (3):**

<!-- ccb-lua-function:CcbEnvironmentModelsApi.ionosphere -->
#### `ccb.services.environment_models.ionosphere(altitude_km, solar_elevation_deg)` {#ccbenvironmentmodelsapi-ionosphere}

采用 D/E/F 三层 Chapman 剖面近似计算指定高度与太阳仰角下的玩法电离层电子数密度及当地电子等离子体频率（不含太阳活动周期或地磁暴等空间天气输入）。

- **参数**
    - `altitude_km`（<code>number</code>）— 距地表高度（单位：km），必须为 `60..1000` 范围内的有限数值（越界抛出参数错误）。
    - `solar_elevation_deg`（<code>number</code>）— 当地地平线以上的太阳仰角（单位：度），必须为 `-90..90` 范围内的有限数值（负值代表夜间，此时日照因子归零、D 层消失）。
- **返回值**
    - 返回 `CcbIonosphereSample` 采样表 `{ d_electrons_m3, e_electrons_m3, f_electrons_m3, total_electrons_m3, plasma_frequency_hz }`（各层与总电子密度单位为 `电子数/m³`，`plasma_frequency_hz` 为当地电子等离子体频率 Hz，并非斜向无线电链路最高可用频率预测）。

<!-- ccb-lua-function:CcbEnvironmentModelsApi.near_earth_orbit -->
#### `ccb.services.environment_models.near_earth_orbit(elements, elapsed_s)` {#ccbenvironmentmodelsapi-near_earth_orbit}

在以地球球心为原点、`+Z` 指北、`+X` 指向升交点赤经 0 度方向的惯性坐标系中，对近地开普勒二体轨道（地球参考半径 `6371 km`）进行无摄动解析外推；不计大气阻力衰减、J2 进动与地球自转。

- **参数**
    - `elements`（[<code>CcbNearEarthOrbitElements</code>](#ccbnearearthorbitelements)）— `elapsed_s = 0` 历元处的近地轨道根数表 `CcbNearEarthOrbitElements`：必须同时包含数值键 `perigee_altitude_km`（近地点高度 `>= 160 km`）、`apogee_altitude_km`（远地点高度，满足 `perigee_altitude_km <= apogee_altitude_km <= 2000 km`）、`inclination_deg`（轨道倾角 `0..180` 度）、`ascending_node_deg`（升交点赤经 `0..360` 度）、`argument_of_perigee_deg`（近地点幅角 `0..360` 度）与 `mean_anomaly_deg`（初始平近点角 `0..360` 度）。
    - `elapsed_s`（<code>number</code>）— 距 `elements` 所定义初始历元的时间偏移量（单位：秒），须为有限实数，正值向未来外推、负值向过去回推。
- **返回值**
    - 返回 `CcbNearEarthOrbitState` 状态表 `{ position_km, velocity_km_s, altitude_km, period_s }`（地心惯性位置向量 km、速度向量 km/s、距 `6371 km` 参考球面的高度 km 及轨道周期秒数）。

<!-- ccb-lua-function:CcbEnvironmentModelsApi.troposphere -->
#### `ccb.services.environment_models.troposphere(altitude_m, reference)` {#ccbenvironmentmodelsapi-troposphere}

按固定温度直减率（`0.0065 K/m`）的干空气静力平衡气柱公式，计算指定海拔高度处的气温、气压、干空气密度与声速（不考虑水汽湿度及当前游戏世界的实际天气波动）。

- **参数**
    - `altitude_m`（<code>number</code>）— 目标平均海平面以上海拔高度（单位：m），必须为 `-500..11000` 范围内的有限数值。
    - `reference`（[<code>CcbTroposphereReference</code>](#ccbtropospherereference)，可选）— 可选的基准层大气状态表 `CcbTroposphereReference`：传入时必须同时包含 `altitude_m`（基准海拔 `-500..11000 m`）、`temperature_k`（基准绝对温度 `180..340 K`）与 `pressure_pa`（基准气压 `10000..120000 Pa`）；省略时默认采用国际标准大气海平面基准（`0 m`、`288.15 K`、`101325 Pa`）。
- **返回值**
    - 返回 `CcbTroposphereSample` 采样表 `{ temperature_k, pressure_pa, density_kg_m3, speed_of_sound_m_s }`（分别为开尔文温度、帕斯卡气压、`kg/m³` 干空气密度与 `m/s` 声速）。

### `ccb.services.coords` {#ccbcoordsapi}

<!-- ccb-lua-class:CcbCoordsApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:71</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L71)

services.coords 是引擎的类型安全空间坐标构造、尺度换算与几何范围枚举服务，用于创建携带明确原点（origin）与尺度（scale）标记的二维 PointCoord 和三维 TripointCoord。Mod 作者在访问地图地块、放置实体、编写地图生成逻辑或规划大地图行程时应通过本模块构造对应坐标系的坐标，避免混用局部现实泡坐标与世界绝对坐标。所有坐标构造与投影都会严格校验 18 种合法坐标系组合及 32 位有符号整数轴边界，线段、矩形与长方体枚举单次最多返回 max_range_points（4096）个点。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>max_range_points</code> | <code>integer</code> | 最大范围点列表的数值。 |

**函数与方法 (45):**

<!-- ccb-lua-function:CcbCoordsApi.box -->
#### `ccb.services.coords.box(from, to, max_points)` {#ccbcoordsapi-box}

枚举由两个三维对角顶点 from 与 to 围成的闭区间轴对齐长方体内的全部 TripointCoord 坐标。两个顶点无需预先按轴大小排序，但必须处于同一坐标系（相同 origin 与 scale）；结果按外层 Z 轴、中层 Y 轴、内层 X 轴递增顺序生成，若总点数超过 max_points 则直接抛出异常。

- **参数**
    - `from`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 长方体的一个三维对角顶点（TripointCoord，包含在返回结果内）。
    - `to`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 同一坐标系（相同 origin 与 scale）下的长方体另一个对角顶点（TripointCoord，包含在返回结果内）。
    - `max_points`（<code>integer</code>）— 允许返回的最大坐标点数上限，必须为 1..4096（services.coords.max_range_points）之间的正整数。
- **返回值**
    - 返回按 Z -> Y -> X 递增顺序排列的长方体区域三维坐标数组（TripointCoord[]）。

<!-- ccb-lua-function:CcbCoordsApi.kinds -->
#### `ccb.services.coords.kinds()` {#ccbcoordsapi-kinds}

返回坐标服务支持的全部 18 种命名坐标系组合标签列表（例如 'rel_ms'、'abs_ms'、'abs_omt'、'bub_ms' 等）。每个标签均对应一组同名后缀的 point_&lt;kind&gt; 与 tripoint_&lt;kind&gt; 快捷构造函数。

- **参数**
    - 无需传参
- **返回值**
    - 返回按固定注册顺序排列的坐标系名称字符串数组（string[]，共 18 项）。

<!-- ccb-lua-function:CcbCoordsApi.line -->
#### `ccb.services.coords.line(from, to, max_points)` {#ccbcoordsapi-line}

使用引擎原生 Bresenham 直线算法生成从起点 from 到终点 to（含首尾两端点）的连续坐标序列。起点与终点必须同为二维或同为三维，且原点与尺度完全相同；当路径总点数（切比雪夫距离 + 1）超过 max_points 时不会静默截断，而是直接抛出长度超限异常。

- **参数**
    - `from`（<code>PointCoord|TripointCoord</code>）— 直线起点坐标（PointCoord 或 TripointCoord，固定作为返回数组的第 1 个元素）。
    - `to`（<code>PointCoord|TripointCoord</code>）— 同一坐标系（维度、origin 和 scale 与 from 完全一致）下的直线终点坐标（包含在返回数组末尾）。
    - `max_points`（<code>integer</code>）— 允许生成的最大坐标点数上限，必须为 1..4096（即 services.coords.max_range_points）之间的正整数。
- **返回值**
    - 返回按起点至终点顺序排列的坐标数组（PointCoord[] 或 TripointCoord[]，包含首尾端点）。

<!-- ccb-lua-function:CcbCoordsApi.point -->
#### `ccb.services.coords.point(origin, scale, x, y)` {#ccbcoordsapi-point}

根据显式指定的坐标原点标签与尺度标签构造二维 PointCoord 坐标对象。仅接受引擎支持的 18 种「原点_尺度」组合（可通过 kinds() 查询），若传入未知标签、不支持的组合或超出 32 位有符号整数范围的坐标轴值，将抛出异常。

- **参数**
    - `origin`（<code>string</code>）— 坐标原点标签字符串，支持 'abs'（或 'absolute'，世界绝对原点）、'rel'（或 'relative'，相对偏移）、'bub'（或 'bubble'/'reality_bubble'，当前现实泡原点）、'sm'（或 'submap'，子地图原点）、'omt'（或 'overmap_terrain'，大地图地形格原点）与 'om'（或 'overmap'，单张大地图原点）。
    - `scale`（<code>string</code>）— 坐标尺度标签字符串，支持 'ms'（或 'map_square'，1×1 地图格）、'sm'（或 'submap'，12×12 地图格）、'omt'（或 'overmap_terrain'，24×24 地图格）、'seg'（或 'segment'，32×32 个 OMT 存档分块）与 'om'（或 'overmap'，180×180 个 OMT 整张大地图）。
    - `x`（<code>integer</code>）— X 轴整数坐标（向东为正），必须在 32 位有符号整数范围内。
    - `y`（<code>integer</code>）— Y 轴整数坐标（向南为正），必须在 32 位有符号整数范围内。
- **返回值**
    - 返回绑定了指定 origin 与 scale 的二维 PointCoord 坐标对象。

<!-- ccb-lua-function:CcbCoordsApi.point_abs_ms -->
#### `ccb.services.coords.point_abs_ms(x, y)` {#ccbcoordsapi-point_abs_ms}

构造一个处于世界绝对原点（'abs'）、单格地图格尺度（'ms'，1×1 地图格）坐标系（'abs_ms'）下的二维 PointCoord 坐标。用于跨现实泡唯一定位世界平面上的具体地图格位置。若任一坐标轴超出 32 位有符号整数范围，将抛出溢出异常。

- **参数**
    - `x`（<code>integer</code>）— 世界绝对地图格 X 坐标（向东为正，32 位有符号整数范围）。
    - `y`（<code>integer</code>）— 世界绝对地图格 Y 坐标（向南为正，32 位有符号整数范围）。
- **返回值**
    - 返回坐标系为 'abs_ms'（type 为 'Point_abs_ms'）的二维 PointCoord 坐标对象。

<!-- ccb-lua-function:CcbCoordsApi.point_abs_om -->
#### `ccb.services.coords.point_abs_om(x, y)` {#ccbcoordsapi-point_abs_om}

构造一个处于世界绝对原点（'abs'）、整张大地图尺度（'om'，每单位对应 180×180 个大地图地形格即 4320×4320 地图格）坐标系（'abs_om'）下的二维 PointCoord 坐标。用于在宏观世界上定位某一张 180×180 大地图区块。若任一坐标轴超出 32 位有符号整数范围，将抛出溢出异常。

- **参数**
    - `x`（<code>integer</code>）— 世界绝对大地图区块 X 轴索引（每 1 单位横跨 180 个大地图地形格）。
    - `y`（<code>integer</code>）— 世界绝对大地图区块 Y 轴索引（每 1 单位纵跨 180 个大地图地形格）。
- **返回值**
    - 返回坐标系为 'abs_om'（type 为 'Point_abs_om'）的二维 PointCoord 坐标对象。

<!-- ccb-lua-function:CcbCoordsApi.point_abs_omt -->
#### `ccb.services.coords.point_abs_omt(x, y)` {#ccbcoordsapi-point_abs_omt}

构造一个处于世界绝对原点（'abs'）、大地图地形格尺度（'omt'，每单位对应 2×2 子地图即 24×24 地图格）坐标系（'abs_omt'）下的二维 PointCoord 坐标。用于在全局平面上定位大地图建筑格、道路格或设施区块。若任一坐标轴超出 32 位有符号整数范围，将抛出溢出异常。

- **参数**
    - `x`（<code>integer</code>）— 世界绝对大地图地形格 X 坐标（每 1 单位等于 24 个地图格，向东为正）。
    - `y`（<code>integer</code>）— 世界绝对大地图地形格 Y 坐标（每 1 单位等于 24 个地图格，向南为正）。
- **返回值**
    - 返回坐标系为 'abs_omt'（type 为 'Point_abs_omt'）的二维 PointCoord 坐标对象。

<!-- ccb-lua-function:CcbCoordsApi.point_abs_seg -->
#### `ccb.services.coords.point_abs_seg(x, y)` {#ccbcoordsapi-point_abs_seg}

构造一个处于世界绝对原点（'abs'）、地形存档分块尺度（'seg'，每单位对应 32×32 个大地图地形格即 768×768 地图格）坐标系（'abs_seg'）下的二维 PointCoord 坐标。用于在世界平面上定位地图存档目录对应的地形分块（Segment）。若任一坐标轴超出 32 位有符号整数范围，将抛出溢出异常。

- **参数**
    - `x`（<code>integer</code>）— 世界绝对存档分块 X 轴索引（每 1 单位等于 32 个 OMT / 768 个地图格）。
    - `y`（<code>integer</code>）— 世界绝对存档分块 Y 轴索引（每 1 单位等于 32 个 OMT / 768 个地图格）。
- **返回值**
    - 返回坐标系为 'abs_seg'（type 为 'Point_abs_seg'）的二维 PointCoord 坐标对象。

<!-- ccb-lua-function:CcbCoordsApi.point_abs_sm -->
#### `ccb.services.coords.point_abs_sm(x, y)` {#ccbcoordsapi-point_abs_sm}

构造一个处于世界绝对原点（'abs'）、子地图尺度（'sm'，每单位对应 12×12 地图格）坐标系（'abs_sm'）下的二维 PointCoord 坐标。用于在全局平面网格中按子地图块索引地形分区。若任一坐标轴超出 32 位有符号整数范围，将抛出溢出异常。

- **参数**
    - `x`（<code>integer</code>）— 世界绝对子地图 X 轴索引（每 1 单位等于 12 个地图格，向东为正）。
    - `y`（<code>integer</code>）— 世界绝对子地图 Y 轴索引（每 1 单位等于 12 个地图格，向南为正）。
- **返回值**
    - 返回坐标系为 'abs_sm'（type 为 'Point_abs_sm'）的二维 PointCoord 坐标对象。

<!-- ccb-lua-function:CcbCoordsApi.point_bub_ms -->
#### `ccb.services.coords.point_bub_ms(x, y)` {#ccbcoordsapi-point_bub_ms}

构造一个处于当前现实泡局部原点（'bub'）、单格地图格尺度（'ms'，常规现实泡范围为 132×132 地图格）坐标系（'bub_ms'）下的二维 PointCoord 坐标。以当前加载现实泡左上角为 (0, 0) 索引局部平面地块；原点会随玩家移动平移，仅限当次局部地图操作使用，切勿跨回合持久保存。若任一坐标轴超出 32 位有符号整数范围，将抛出溢出异常。

- **参数**
    - `x`（<code>integer</code>）— 现实泡局部地图格 X 坐标（常规加载区域内为 0..131，允许任意 32 位有符号整数）。
    - `y`（<code>integer</code>）— 现实泡局部地图格 Y 坐标（常规加载区域内为 0..131，允许任意 32 位有符号整数）。
- **返回值**
    - 返回坐标系为 'bub_ms'（type 为 'Point_bub_ms'）的二维 PointCoord 坐标对象。

<!-- ccb-lua-function:CcbCoordsApi.point_bub_sm -->
#### `ccb.services.coords.point_bub_sm(x, y)` {#ccbcoordsapi-point_bub_sm}

构造一个处于当前现实泡局部原点（'bub'）、子地图尺度（'sm'，常规现实泡由 11×11 个子地图组成）坐标系（'bub_sm'）下的二维 PointCoord 坐标。用于在当前活动现实泡内按局部子地图网格（常规为 0..10）定位平面子地图。若任一坐标轴超出 32 位有符号整数范围，将抛出溢出异常。

- **参数**
    - `x`（<code>integer</code>）— 现实泡局部子地图 X 轴索引（常规加载区域内为 0..10）。
    - `y`（<code>integer</code>）— 现实泡局部子地图 Y 轴索引（常规加载区域内为 0..10）。
- **返回值**
    - 返回坐标系为 'bub_sm'（type 为 'Point_bub_sm'）的二维 PointCoord 坐标对象。

<!-- ccb-lua-function:CcbCoordsApi.point_om_ms -->
#### `ccb.services.coords.point_om_ms(x, y)` {#ccbcoordsapi-point_om_ms}

构造一个处于单张大地图内部原点（'om'）、单格地图格尺度（'ms'，单张大地图覆盖 4320×4320 地图格）坐标系（'om_ms'）下的二维 PointCoord 坐标。表示相对于单张大地图左上角原点的局部地图格平面位置，也可作为 project_remain 投影到 'om' 尺度时的细粒度余数坐标。若任一坐标轴超出 32 位有符号整数范围，将抛出溢出异常。

- **参数**
    - `x`（<code>integer</code>）— 单张大地图内部的地图格 X 坐标（标准非负余数范围为 0..4319）。
    - `y`（<code>integer</code>）— 单张大地图内部的地图格 Y 坐标（标准非负余数范围为 0..4319）。
- **返回值**
    - 返回坐标系为 'om_ms'（type 为 'Point_om_ms'）的二维 PointCoord 坐标对象。

<!-- ccb-lua-function:CcbCoordsApi.point_om_omt -->
#### `ccb.services.coords.point_om_omt(x, y)` {#ccbcoordsapi-point_om_omt}

构造一个处于单张大地图内部原点（'om'）、大地图地形格尺度（'omt'，单张大地图包含 180×180 个地形格）坐标系（'om_omt'）下的二维 PointCoord 坐标。表示单张大地图内部的局部地形格平面坐标（标准余数范围为 0..179），常与 project_remain / project_combine 配合拆分或还原大地图坐标。若任一坐标轴超出 32 位有符号整数范围，将抛出溢出异常。

- **参数**
    - `x`（<code>integer</code>）— 单张大地图内部的大地图地形格 X 坐标（标准非负余数范围为 0..179）。
    - `y`（<code>integer</code>）— 单张大地图内部的大地图地形格 Y 坐标（标准非负余数范围为 0..179）。
- **返回值**
    - 返回坐标系为 'om_omt'（type 为 'Point_om_omt'）的二维 PointCoord 坐标对象。

<!-- ccb-lua-function:CcbCoordsApi.point_om_sm -->
#### `ccb.services.coords.point_om_sm(x, y)` {#ccbcoordsapi-point_om_sm}

构造一个处于单张大地图内部原点（'om'）、子地图尺度（'sm'，单张大地图包含 360×360 个子地图）坐标系（'om_sm'）下的二维 PointCoord 坐标。表示相对于单张大地图左上角原点的子地图平面位置，也可作为子地图坐标向 'om' 尺度取余后的局部余数。若任一坐标轴超出 32 位有符号整数范围，将抛出溢出异常。

- **参数**
    - `x`（<code>integer</code>）— 单张大地图内部的子地图 X 轴索引（标准非负余数范围为 0..359）。
    - `y`（<code>integer</code>）— 单张大地图内部的子地图 Y 轴索引（标准非负余数范围为 0..359）。
- **返回值**
    - 返回坐标系为 'om_sm'（type 为 'Point_om_sm'）的二维 PointCoord 坐标对象。

<!-- ccb-lua-function:CcbCoordsApi.point_omt_ms -->
#### `ccb.services.coords.point_omt_ms(x, y)` {#ccbcoordsapi-point_omt_ms}

构造一个处于单个大地图地形格内部原点（'omt'）、单格地图格尺度（'ms'，单个 OMT 包含 24×24 地图格）坐标系（'omt_ms'）下的二维 PointCoord 坐标。表示单个 24×24 大地图地形格内部的局部平面地块坐标（标准范围为 0..23），常用于 mapgen 布局与 OMT 级尺度取余。若任一坐标轴超出 32 位有符号整数范围，将抛出溢出异常。

- **参数**
    - `x`（<code>integer</code>）— 单个大地图地形格内部的地图格 X 坐标（标准非负余数范围为 0..23）。
    - `y`（<code>integer</code>）— 单个大地图地形格内部的地图格 Y 坐标（标准非负余数范围为 0..23）。
- **返回值**
    - 返回坐标系为 'omt_ms'（type 为 'Point_omt_ms'）的二维 PointCoord 坐标对象。

<!-- ccb-lua-function:CcbCoordsApi.point_omt_sm -->
#### `ccb.services.coords.point_omt_sm(x, y)` {#ccbcoordsapi-point_omt_sm}

构造一个处于单个大地图地形格内部原点（'omt'）、子地图尺度（'sm'，单个 OMT 由 2×2 个子地图拼成）坐标系（'omt_sm'）下的二维 PointCoord 坐标。表示单个大地图地形格内部四个子地图象限的平面坐标（标准余数范围为 0..1）。若任一坐标轴超出 32 位有符号整数范围，将抛出溢出异常。

- **参数**
    - `x`（<code>integer</code>）— 单个大地图地形格内的子地图 X 轴象限索引（标准非负余数范围为 0..1）。
    - `y`（<code>integer</code>）— 单个大地图地形格内的子地图 Y 轴象限索引（标准非负余数范围为 0..1）。
- **返回值**
    - 返回坐标系为 'omt_sm'（type 为 'Point_omt_sm'）的二维 PointCoord 坐标对象。

<!-- ccb-lua-function:CcbCoordsApi.point_rel_ms -->
#### `ccb.services.coords.point_rel_ms(x, y)` {#ccbcoordsapi-point_rel_ms}

构造一个处于相对偏移原点（'rel'）、单格地图格尺度（'ms'）坐标系（'rel_ms'）下的二维 PointCoord 坐标。表示平面地图格位移向量，可与任意同为 'ms' 尺度的坐标相加减，并支持整数倍缩放（scale_by / *）与取反。若任一坐标轴超出 32 位有符号整数范围，将抛出溢出异常。

- **参数**
    - `x`（<code>integer</code>）— X 轴方向的地图格相对偏移量（向东为正，向西为负）。
    - `y`（<code>integer</code>）— Y 轴方向的地图格相对偏移量（向南为正，向北为负）。
- **返回值**
    - 返回坐标系为 'rel_ms'（type 为 'Point_rel_ms'）的二维 PointCoord 坐标对象。

<!-- ccb-lua-function:CcbCoordsApi.point_rel_om -->
#### `ccb.services.coords.point_rel_om(x, y)` {#ccbcoordsapi-point_rel_om}

构造一个处于相对偏移原点（'rel'）、整张大地图尺度（'om'，每单位跨 180×180 个大地图地形格）坐标系（'rel_om'）下的二维 PointCoord 坐标。表示整张大地图层级的平面位移向量，用于对 'om' 尺度坐标进行平移或求差。若任一坐标轴超出 32 位有符号整数范围，将抛出溢出异常。

- **参数**
    - `x`（<code>integer</code>）— X 轴方向的大地图区块相对偏移量。
    - `y`（<code>integer</code>）— Y 轴方向的大地图区块相对偏移量。
- **返回值**
    - 返回坐标系为 'rel_om'（type 为 'Point_rel_om'）的二维 PointCoord 坐标对象。

<!-- ccb-lua-function:CcbCoordsApi.point_rel_omt -->
#### `ccb.services.coords.point_rel_omt(x, y)` {#ccbcoordsapi-point_rel_omt}

构造一个处于相对偏移原点（'rel'）、大地图地形格尺度（'omt'，每单位跨 24×24 地图格）坐标系（'rel_omt'）下的二维 PointCoord 坐标。表示大地图地形格层级的平面偏移向量，适用于多格大地图建筑的邻居偏移与相对距离计算。若任一坐标轴超出 32 位有符号整数范围，将抛出溢出异常。

- **参数**
    - `x`（<code>integer</code>）— X 轴方向的大地图地形格相对偏移量（向东为正，向西为负）。
    - `y`（<code>integer</code>）— Y 轴方向的大地图地形格相对偏移量（向南为正，向北为负）。
- **返回值**
    - 返回坐标系为 'rel_omt'（type 为 'Point_rel_omt'）的二维 PointCoord 坐标对象。

<!-- ccb-lua-function:CcbCoordsApi.point_rel_seg -->
#### `ccb.services.coords.point_rel_seg(x, y)` {#ccbcoordsapi-point_rel_seg}

构造一个处于相对偏移原点（'rel'）、地形存档分块尺度（'seg'，每单位跨 32×32 个大地图地形格）坐标系（'rel_seg'）下的二维 PointCoord 坐标。表示地形存档分块层级的平面相对位移向量，可与 'seg' 尺度坐标相加减或缩放。若任一坐标轴超出 32 位有符号整数范围，将抛出溢出异常。

- **参数**
    - `x`（<code>integer</code>）— X 轴方向的存档分块相对偏移量。
    - `y`（<code>integer</code>）— Y 轴方向的存档分块相对偏移量。
- **返回值**
    - 返回坐标系为 'rel_seg'（type 为 'Point_rel_seg'）的二维 PointCoord 坐标对象。

<!-- ccb-lua-function:CcbCoordsApi.point_rel_sm -->
#### `ccb.services.coords.point_rel_sm(x, y)` {#ccbcoordsapi-point_rel_sm}

构造一个处于相对偏移原点（'rel'）、子地图尺度（'sm'，每单位跨 12×12 地图格）坐标系（'rel_sm'）下的二维 PointCoord 坐标。表示子地图层级的平面相对位移向量，可与任意同为 'sm' 尺度的坐标相加减或按整数缩放。若任一坐标轴超出 32 位有符号整数范围，将抛出溢出异常。

- **参数**
    - `x`（<code>integer</code>）— X 轴方向的子地图相对偏移量（每 1 单位等于 12 个地图格）。
    - `y`（<code>integer</code>）— Y 轴方向的子地图相对偏移量（每 1 单位等于 12 个地图格）。
- **返回值**
    - 返回坐标系为 'rel_sm'（type 为 'Point_rel_sm'）的二维 PointCoord 坐标对象。

<!-- ccb-lua-function:CcbCoordsApi.point_sm_ms -->
#### `ccb.services.coords.point_sm_ms(x, y)` {#ccbcoordsapi-point_sm_ms}

构造一个处于单个子地图内部原点（'sm'）、单格地图格尺度（'ms'，单个子地图包含 12×12 地图格）坐标系（'sm_ms'）下的二维 PointCoord 坐标。表示单个 12×12 子地图内部的局部平面地块坐标（标准余数范围为 0..11），常由 project_remain(..., 'sm') 拆分得到。若任一坐标轴超出 32 位有符号整数范围，将抛出溢出异常。

- **参数**
    - `x`（<code>integer</code>）— 单个子地图内部的地图格 X 坐标（标准非负余数范围为 0..11）。
    - `y`（<code>integer</code>）— 单个子地图内部的地图格 Y 坐标（标准非负余数范围为 0..11）。
- **返回值**
    - 返回坐标系为 'sm_ms'（type 为 'Point_sm_ms'）的二维 PointCoord 坐标对象。

<!-- ccb-lua-function:CcbCoordsApi.project_combine -->
#### `ccb.services.coords.project_combine(coarse, remainder)` {#ccbcoordsapi-project_combine}

将粗尺度基准坐标 coarse 与其内部的细尺度局部余数坐标 remainder 重新合成为完整的细尺度坐标（即 project_remain 的逆运算）。若 coarse 为三维 TripointCoord，合成后的结果会保留 coarse.z；若余数的原点与 coarse.scale 不对应，或余数 X、Y 超出 [0, 倍率 - 1] 的合法非负范围，将抛出异常。

- **参数**
    - `coarse`（<code>PointCoord|TripointCoord</code>）— 粗尺度的二维 PointCoord 或三维 TripointCoord 基准坐标（其尺度须为 'sm'、'omt' 或 'om'）。
    - `remainder`（<code>PointCoord|TripointCoord</code>）— 位于该粗尺度内部原点的细尺度二维余数坐标（注意底层 C++ 重载仅接受二维 PointCoord，例如 coarse 为 'omt' 尺度时，remainder 须为 'omt_ms' 或 'omt_sm' 且 X、Y 非负）。
- **返回值**
    - 返回合成后的细尺度坐标对象（维度及 origin 与 coarse 相同，scale 与 remainder 相同）。

<!-- ccb-lua-function:CcbCoordsApi.project_remain -->
#### `ccb.services.coords.project_remain(value, scale)` {#ccbcoordsapi-project_remain}

将细尺度坐标按更粗的目标尺度拆分为「粗尺度商坐标」与「局部非负余数坐标」两部分（底层 C++ 实际返回 coarse, remainder 双返回值）。负数坐标同样按向下整除拆分，确保余数的 X、Y 轴始终落在 [0, 倍率 - 1] 的非负区间内，可直接传给 project_combine 无损还原。目标尺度必须严格粗于源尺度、可整除源尺度，且仅支持拥有局部原点的 'sm'、'omt' 或 'om'。

- **参数**
    - `value`（<code>PointCoord|TripointCoord</code>）— 待拆分的细尺度二维 PointCoord 或三维 TripointCoord 坐标对象。
    - `scale`（<code>string</code>）— 目标粗尺度标签字符串，仅支持严格粗于 value.scale 的 'sm'、'omt' 或 'om'（'ms' 与 'seg' 无对应余数原点，传入会抛出异常）。
- **返回值**
    - 底层向 Lua 依次返回两个坐标值：第 1 个返回值为投影到目标粗尺度的商坐标（维度与 value 相同，TripointCoord 保留原 z），第 2 个返回值为以该粗尺度为局部原点、保留原细尺度的二维非负余数坐标（PointCoord）。

<!-- ccb-lua-function:CcbCoordsApi.project_to -->
#### `ccb.services.coords.project_to(value, scale)` {#ccbcoordsapi-project_to}

将二维或三维坐标在同一原点下投影换算到目标尺度 scale。从细尺度换算到粗尺度时对 X、Y 轴执行向负无穷方向的向下整除（floor division），从粗尺度换算到细尺度时乘以精确尺度倍率；若输入为 TripointCoord，Z 轴保持不变。源尺度与目标尺度必须成整数倍整除关系（例如 32 OMT 的 'seg' 与 180 OMT 的 'om' 无法互转），且目标「原点_尺度」组合必须合法，否则抛出异常。

- **参数**
    - `value`（<code>PointCoord|TripointCoord</code>）— 待转换尺度的二维 PointCoord 或三维 TripointCoord 坐标对象。
    - `scale`（<code>string</code>）— 目标坐标尺度标签字符串（'ms'、'sm'、'omt'、'seg' 或 'om'），必须与 value.scale 满足整除换算关系。
- **返回值**
    - 返回保留原 origin、维度与输入一致且已换算至目标 scale 的新 PointCoord 或 TripointCoord。

<!-- ccb-lua-function:CcbCoordsApi.rectangle -->
#### `ccb.services.coords.rectangle(from, to, max_points)` {#ccbcoordsapi-rectangle}

枚举由两个二维对角顶点 from 与 to 围成的闭区间轴对齐矩形内的全部 PointCoord 坐标。两个顶点无需预先按大小排序，但必须处于同一坐标系（相同 origin 与 scale）；结果按外层 Y 轴递增、内层 X 轴递增的行优先顺序排列，若矩形总格数超过 max_points 则直接抛出异常。

- **参数**
    - `from`（[<code>PointCoord</code>](entrypoint-and-core.md#pointcoord)）— 矩形的一个对角顶点（PointCoord，包含在返回结果内）。
    - `to`（[<code>PointCoord</code>](entrypoint-and-core.md#pointcoord)）— 同一坐标系（相同 origin 与 scale）下的矩形另一个对角顶点（PointCoord，包含在返回结果内）。
    - `max_points`（<code>integer</code>）— 允许返回的最大坐标点数上限，必须为 1..4096（services.coords.max_range_points）之间的正整数。
- **返回值**
    - 返回按先 Y 后 X 递增顺序排列的矩形区域二维坐标数组（PointCoord[]）。

<!-- ccb-lua-function:CcbCoordsApi.tripoint -->
#### `ccb.services.coords.tripoint(origin, scale, x, y, z)` {#ccbcoordsapi-tripoint}

根据显式指定的坐标原点标签与尺度标签构造包含 Z 轴层高的三维 TripointCoord 坐标对象。仅接受引擎支持的 18 种「原点_尺度」组合，若组合不受支持或任一轴值超出 32 位有符号整数范围，将抛出异常。

- **参数**
    - `origin`（<code>string</code>）— 坐标原点标签字符串，支持 'abs'、'rel'、'bub'、'sm'、'omt'、'om'（及其完整英文别名）。
    - `scale`（<code>string</code>）— 坐标尺度标签字符串，支持 'ms'、'sm'、'omt'、'seg'、'om'（及其完整英文别名）。
    - `x`（<code>integer</code>）— X 轴整数坐标（向东为正），必须在 32 位有符号整数范围内。
    - `y`（<code>integer</code>）— Y 轴整数坐标（向南为正），必须在 32 位有符号整数范围内。
    - `z`（<code>integer</code>）— Z 轴整数高度层坐标（绝对坐标下地面为 0，向上为正、向下为负；相对坐标下表示层数偏移），必须在 32 位有符号整数范围内。
- **返回值**
    - 返回绑定了指定 origin 与 scale 的三维 TripointCoord 坐标对象。

<!-- ccb-lua-function:CcbCoordsApi.tripoint_abs_ms -->
#### `ccb.services.coords.tripoint_abs_ms(x, y, z)` {#ccbcoordsapi-tripoint_abs_ms}

构造一个处于世界绝对原点（'abs'）、单格地图格尺度（'ms'，1×1 地图格）坐标系（'abs_ms'）下的三维 TripointCoord 坐标。用于跨现实泡唯一定位世界中的具体三维地块、实体生成点或 NPC 驻守哨位（如 set_guard_position）。若任一坐标轴超出 32 位有符号整数范围，将抛出溢出异常。

- **参数**
    - `x`（<code>integer</code>）— 世界绝对地图格 X 坐标（向东为正，32 位有符号整数范围）。
    - `y`（<code>integer</code>）— 世界绝对地图格 Y 坐标（向南为正，32 位有符号整数范围）。
    - `z`（<code>integer</code>）— 世界高度层 Z 坐标（地面为 0，向上为正、地下为负，常规世界边界为 -10..10）。
- **返回值**
    - 返回坐标系为 'abs_ms'（type 为 'Tripoint_abs_ms'）的三维 TripointCoord 坐标对象。

<!-- ccb-lua-function:CcbCoordsApi.tripoint_abs_om -->
#### `ccb.services.coords.tripoint_abs_om(x, y, z)` {#ccbcoordsapi-tripoint_abs_om}

构造一个处于世界绝对原点（'abs'）、整张大地图尺度（'om'，每单位对应 180×180 个大地图地形格即 4320×4320 地图格）坐标系（'abs_om'）下的三维 TripointCoord 坐标。用于定位带高度层维度的整张大地图（Overmap）宏区块。若任一坐标轴超出 32 位有符号整数范围，将抛出溢出异常。

- **参数**
    - `x`（<code>integer</code>）— 世界绝对大地图区块 X 轴索引（每 1 单位横跨 180 个大地图地形格）。
    - `y`（<code>integer</code>）— 世界绝对大地图区块 Y 轴索引（每 1 单位纵跨 180 个大地图地形格）。
    - `z`（<code>integer</code>）— 大地图区块所在的世界高度层 Z 坐标。
- **返回值**
    - 返回坐标系为 'abs_om'（type 为 'Tripoint_abs_om'）的三维 TripointCoord 坐标对象。

<!-- ccb-lua-function:CcbCoordsApi.tripoint_abs_omt -->
#### `ccb.services.coords.tripoint_abs_omt(x, y, z)` {#ccbcoordsapi-tripoint_abs_omt}

构造一个处于世界绝对原点（'abs'）、大地图地形格尺度（'omt'，每单位对应 2×2 子地图即 24×24 地图格）坐标系（'abs_omt'）下的三维 TripointCoord 坐标。广泛用于大地图地形查询、营地坐标、NPC 远行目标（plan_travel / set_goal / lead_to）及跨层建筑定位。若任一坐标轴超出 32 位有符号整数范围，将抛出溢出异常。

- **参数**
    - `x`（<code>integer</code>）— 世界绝对大地图地形格 X 坐标（每 1 单位等于 24 个地图格，向东为正）。
    - `y`（<code>integer</code>）— 世界绝对大地图地形格 Y 坐标（每 1 单位等于 24 个地图格，向南为正）。
    - `z`（<code>integer</code>）— 大地图地形格所在的世界高度层 Z 坐标（地面为 0，常规大地图层高范围为 -10..10）。
- **返回值**
    - 返回坐标系为 'abs_omt'（type 为 'Tripoint_abs_omt'）的三维 TripointCoord 坐标对象。

<!-- ccb-lua-function:CcbCoordsApi.tripoint_abs_seg -->
#### `ccb.services.coords.tripoint_abs_seg(x, y, z)` {#ccbcoordsapi-tripoint_abs_seg}

构造一个处于世界绝对原点（'abs'）、地形存档分块尺度（'seg'，每单位对应 32×32 个大地图地形格即 768×768 地图格）坐标系（'abs_seg'）下的三维 TripointCoord 坐标。用于定位包含高度层信息的世界地形存档分块（注意 32 与整张大地图边长 180 不整除，不能与 'om' 尺度直接投影互转）。若任一坐标轴超出 32 位有符号整数范围，将抛出溢出异常。

- **参数**
    - `x`（<code>integer</code>）— 世界绝对存档分块 X 轴索引（每 1 单位等于 32 个 OMT / 768 个地图格）。
    - `y`（<code>integer</code>）— 世界绝对存档分块 Y 轴索引（每 1 单位等于 32 个 OMT / 768 个地图格）。
    - `z`（<code>integer</code>）— 存档分块所在的世界高度层 Z 坐标。
- **返回值**
    - 返回坐标系为 'abs_seg'（type 为 'Tripoint_abs_seg'）的三维 TripointCoord 坐标对象。

<!-- ccb-lua-function:CcbCoordsApi.tripoint_abs_sm -->
#### `ccb.services.coords.tripoint_abs_sm(x, y, z)` {#ccbcoordsapi-tripoint_abs_sm}

构造一个处于世界绝对原点（'abs'）、子地图尺度（'sm'，每单位对应 12×12 地图格）坐标系（'abs_sm'）下的三维 TripointCoord 坐标。用于在全局三维空间中定位具体的子地图（Submap）体块。若任一坐标轴超出 32 位有符号整数范围，将抛出溢出异常。

- **参数**
    - `x`（<code>integer</code>）— 世界绝对子地图 X 轴索引（每 1 单位等于 12 个地图格，向东为正）。
    - `y`（<code>integer</code>）— 世界绝对子地图 Y 轴索引（每 1 单位等于 12 个地图格，向南为正）。
    - `z`（<code>integer</code>）— 子地图所在的世界高度层 Z 坐标（地面为 0）。
- **返回值**
    - 返回坐标系为 'abs_sm'（type 为 'Tripoint_abs_sm'）的三维 TripointCoord 坐标对象。

<!-- ccb-lua-function:CcbCoordsApi.tripoint_bub_ms -->
#### `ccb.services.coords.tripoint_bub_ms(x, y, z)` {#ccbcoordsapi-tripoint_bub_ms}

构造一个处于当前现实泡局部原点（'bub'）、单格地图格尺度（'ms'，常规现实泡范围为 132×132 地图格）坐标系（'bub_ms'）下的三维 TripointCoord 坐标。以当前加载现实泡左上角为基准定位三维局部地块；因现实泡会随活动中心发生移位，持久化存储请改用 abs_ms。若任一坐标轴超出 32 位有符号整数范围，将抛出溢出异常。

- **参数**
    - `x`（<code>integer</code>）— 现实泡局部地图格 X 坐标（常规加载区域内为 0..131，允许任意 32 位有符号整数）。
    - `y`（<code>integer</code>）— 现实泡局部地图格 Y 坐标（常规加载区域内为 0..131，允许任意 32 位有符号整数）。
    - `z`（<code>integer</code>）— 现实泡内的高度层 Z 坐标（地面为 0）。
- **返回值**
    - 返回坐标系为 'bub_ms'（type 为 'Tripoint_bub_ms'）的三维 TripointCoord 坐标对象。

<!-- ccb-lua-function:CcbCoordsApi.tripoint_bub_sm -->
#### `ccb.services.coords.tripoint_bub_sm(x, y, z)` {#ccbcoordsapi-tripoint_bub_sm}

构造一个处于当前现实泡局部原点（'bub'）、子地图尺度（'sm'，常规现实泡由 11×11 个子地图组成）坐标系（'bub_sm'）下的三维 TripointCoord 坐标。用于在当前活动现实泡内按三维网格定位局部加载的子地图体块。若任一坐标轴超出 32 位有符号整数范围，将抛出溢出异常。

- **参数**
    - `x`（<code>integer</code>）— 现实泡局部子地图 X 轴索引（常规加载区域内为 0..10）。
    - `y`（<code>integer</code>）— 现实泡局部子地图 Y 轴索引（常规加载区域内为 0..10）。
    - `z`（<code>integer</code>）— 子地图所在的高度层 Z 坐标。
- **返回值**
    - 返回坐标系为 'bub_sm'（type 为 'Tripoint_bub_sm'）的三维 TripointCoord 坐标对象。

<!-- ccb-lua-function:CcbCoordsApi.tripoint_om_ms -->
#### `ccb.services.coords.tripoint_om_ms(x, y, z)` {#ccbcoordsapi-tripoint_om_ms}

构造一个处于单张大地图内部原点（'om'）、单格地图格尺度（'ms'，单张大地图覆盖 4320×4320 地图格）坐标系（'om_ms'）下的三维 TripointCoord 坐标。表示相对于单张大地图左上角原点的三维局部地图格位置。若任一坐标轴超出 32 位有符号整数范围，将抛出溢出异常。

- **参数**
    - `x`（<code>integer</code>）— 单张大地图内部的地图格 X 坐标（标准非负余数范围为 0..4319）。
    - `y`（<code>integer</code>）— 单张大地图内部的地图格 Y 坐标（标准非负余数范围为 0..4319）。
    - `z`（<code>integer</code>）— 单张大地图内的高度层 Z 坐标。
- **返回值**
    - 返回坐标系为 'om_ms'（type 为 'Tripoint_om_ms'）的三维 TripointCoord 坐标对象。

<!-- ccb-lua-function:CcbCoordsApi.tripoint_om_omt -->
#### `ccb.services.coords.tripoint_om_omt(x, y, z)` {#ccbcoordsapi-tripoint_om_omt}

构造一个处于单张大地图内部原点（'om'）、大地图地形格尺度（'omt'，单张大地图包含 180×180 个地形格）坐标系（'om_omt'）下的三维 TripointCoord 坐标。表示单张 180×180 大地图内部带高度层 Z 的局部大地图地形格坐标。若任一坐标轴超出 32 位有符号整数范围，将抛出溢出异常。

- **参数**
    - `x`（<code>integer</code>）— 单张大地图内部的大地图地形格 X 坐标（标准非负余数范围为 0..179）。
    - `y`（<code>integer</code>）— 单张大地图内部的大地图地形格 Y 坐标（标准非负余数范围为 0..179）。
    - `z`（<code>integer</code>）— 大地图地形格所在的高度层 Z 坐标。
- **返回值**
    - 返回坐标系为 'om_omt'（type 为 'Tripoint_om_omt'）的三维 TripointCoord 坐标对象。

<!-- ccb-lua-function:CcbCoordsApi.tripoint_om_sm -->
#### `ccb.services.coords.tripoint_om_sm(x, y, z)` {#ccbcoordsapi-tripoint_om_sm}

构造一个处于单张大地图内部原点（'om'）、子地图尺度（'sm'，单张大地图包含 360×360 个子地图）坐标系（'om_sm'）下的三维 TripointCoord 坐标。表示单张大地图内部带高度层 Z 的子地图网格坐标。若任一坐标轴超出 32 位有符号整数范围，将抛出溢出异常。

- **参数**
    - `x`（<code>integer</code>）— 单张大地图内部的子地图 X 轴索引（标准非负余数范围为 0..359）。
    - `y`（<code>integer</code>）— 单张大地图内部的子地图 Y 轴索引（标准非负余数范围为 0..359）。
    - `z`（<code>integer</code>）— 子地图所在的高度层 Z 坐标。
- **返回值**
    - 返回坐标系为 'om_sm'（type 为 'Tripoint_om_sm'）的三维 TripointCoord 坐标对象。

<!-- ccb-lua-function:CcbCoordsApi.tripoint_omt_ms -->
#### `ccb.services.coords.tripoint_omt_ms(x, y, z)` {#ccbcoordsapi-tripoint_omt_ms}

构造一个处于单个大地图地形格内部原点（'omt'）、单格地图格尺度（'ms'，单个 OMT 包含 24×24 地图格）坐标系（'omt_ms'）下的三维 TripointCoord 坐标。表示单个 24×24 大地图地形格内部带高度层 Z 的局部地图格坐标。若任一坐标轴超出 32 位有符号整数范围，将抛出溢出异常。

- **参数**
    - `x`（<code>integer</code>）— 单个大地图地形格内部的地图格 X 坐标（标准非负余数范围为 0..23）。
    - `y`（<code>integer</code>）— 单个大地图地形格内部的地图格 Y 坐标（标准非负余数范围为 0..23）。
    - `z`（<code>integer</code>）— 局部地块所在的高度层 Z 坐标。
- **返回值**
    - 返回坐标系为 'omt_ms'（type 为 'Tripoint_omt_ms'）的三维 TripointCoord 坐标对象。

<!-- ccb-lua-function:CcbCoordsApi.tripoint_omt_sm -->
#### `ccb.services.coords.tripoint_omt_sm(x, y, z)` {#ccbcoordsapi-tripoint_omt_sm}

构造一个处于单个大地图地形格内部原点（'omt'）、子地图尺度（'sm'，单个 OMT 由 2×2 个子地图拼成）坐标系（'omt_sm'）下的三维 TripointCoord 坐标。表示单个大地图地形格内部带高度层 Z 的子地图象限坐标。若任一坐标轴超出 32 位有符号整数范围，将抛出溢出异常。

- **参数**
    - `x`（<code>integer</code>）— 单个大地图地形格内的子地图 X 轴象限索引（标准非负余数范围为 0..1）。
    - `y`（<code>integer</code>）— 单个大地图地形格内的子地图 Y 轴象限索引（标准非负余数范围为 0..1）。
    - `z`（<code>integer</code>）— 子地图象限所在的高度层 Z 坐标。
- **返回值**
    - 返回坐标系为 'omt_sm'（type 为 'Tripoint_omt_sm'）的三维 TripointCoord 坐标对象。

<!-- ccb-lua-function:CcbCoordsApi.tripoint_rel_ms -->
#### `ccb.services.coords.tripoint_rel_ms(x, y, z)` {#ccbcoordsapi-tripoint_rel_ms}

构造一个处于相对偏移原点（'rel'）、单格地图格尺度（'ms'）坐标系（'rel_ms'）下的三维 TripointCoord 坐标。表示包含跨层偏移的三维地图格位移向量，可与同为 'ms' 尺度的三维坐标相加减、倍乘或取反。若任一坐标轴超出 32 位有符号整数范围，将抛出溢出异常。

- **参数**
    - `x`（<code>integer</code>）— X 轴方向的地图格相对偏移量（向东为正，向西为负）。
    - `y`（<code>integer</code>）— Y 轴方向的地图格相对偏移量（向南为正，向北为负）。
    - `z`（<code>integer</code>）— Z 轴方向的高度层相对偏移量（向上为正，向下为负）。
- **返回值**
    - 返回坐标系为 'rel_ms'（type 为 'Tripoint_rel_ms'）的三维 TripointCoord 坐标对象。

<!-- ccb-lua-function:CcbCoordsApi.tripoint_rel_om -->
#### `ccb.services.coords.tripoint_rel_om(x, y, z)` {#ccbcoordsapi-tripoint_rel_om}

构造一个处于相对偏移原点（'rel'）、整张大地图尺度（'om'，每单位跨 180×180 个大地图地形格）坐标系（'rel_om'）下的三维 TripointCoord 坐标。表示整张大地图层级的三维位移向量，支持与 'om' 尺度三维坐标加减及标量倍乘。若任一坐标轴超出 32 位有符号整数范围，将抛出溢出异常。

- **参数**
    - `x`（<code>integer</code>）— X 轴方向的大地图区块相对偏移量。
    - `y`（<code>integer</code>）— Y 轴方向的大地图区块相对偏移量。
    - `z`（<code>integer</code>）— Z 轴方向的高度层相对偏移量。
- **返回值**
    - 返回坐标系为 'rel_om'（type 为 'Tripoint_rel_om'）的三维 TripointCoord 坐标对象。

<!-- ccb-lua-function:CcbCoordsApi.tripoint_rel_omt -->
#### `ccb.services.coords.tripoint_rel_omt(x, y, z)` {#ccbcoordsapi-tripoint_rel_omt}

构造一个处于相对偏移原点（'rel'）、大地图地形格尺度（'omt'，每单位跨 24×24 地图格）坐标系（'rel_omt'）下的三维 TripointCoord 坐标。表示大地图地形格层级的三维偏移向量，支持在 abs_omt / om_omt 等坐标上做跨格与跨层平移。若任一坐标轴超出 32 位有符号整数范围，将抛出溢出异常。

- **参数**
    - `x`（<code>integer</code>）— X 轴方向的大地图地形格相对偏移量（向东为正，向西为负）。
    - `y`（<code>integer</code>）— Y 轴方向的大地图地形格相对偏移量（向南为正，向北为负）。
    - `z`（<code>integer</code>）— Z 轴方向的高度层相对偏移量（向上为正，向下为负）。
- **返回值**
    - 返回坐标系为 'rel_omt'（type 为 'Tripoint_rel_omt'）的三维 TripointCoord 坐标对象。

<!-- ccb-lua-function:CcbCoordsApi.tripoint_rel_seg -->
#### `ccb.services.coords.tripoint_rel_seg(x, y, z)` {#ccbcoordsapi-tripoint_rel_seg}

构造一个处于相对偏移原点（'rel'）、地形存档分块尺度（'seg'，每单位跨 32×32 个大地图地形格）坐标系（'rel_seg'）下的三维 TripointCoord 坐标。表示地形存档分块层级的三维相对位移向量。若任一坐标轴超出 32 位有符号整数范围，将抛出溢出异常。

- **参数**
    - `x`（<code>integer</code>）— X 轴方向的存档分块相对偏移量。
    - `y`（<code>integer</code>）— Y 轴方向的存档分块相对偏移量。
    - `z`（<code>integer</code>）— Z 轴方向的高度层相对偏移量。
- **返回值**
    - 返回坐标系为 'rel_seg'（type 为 'Tripoint_rel_seg'）的三维 TripointCoord 坐标对象。

<!-- ccb-lua-function:CcbCoordsApi.tripoint_rel_sm -->
#### `ccb.services.coords.tripoint_rel_sm(x, y, z)` {#ccbcoordsapi-tripoint_rel_sm}

构造一个处于相对偏移原点（'rel'）、子地图尺度（'sm'，每单位跨 12×12 地图格）坐标系（'rel_sm'）下的三维 TripointCoord 坐标。表示子地图层级的三维相对位移向量。若任一坐标轴超出 32 位有符号整数范围，将抛出溢出异常。

- **参数**
    - `x`（<code>integer</code>）— X 轴方向的子地图相对偏移量（每 1 单位等于 12 个地图格）。
    - `y`（<code>integer</code>）— Y 轴方向的子地图相对偏移量（每 1 单位等于 12 个地图格）。
    - `z`（<code>integer</code>）— Z 轴方向的高度层相对偏移量。
- **返回值**
    - 返回坐标系为 'rel_sm'（type 为 'Tripoint_rel_sm'）的三维 TripointCoord 坐标对象。

<!-- ccb-lua-function:CcbCoordsApi.tripoint_sm_ms -->
#### `ccb.services.coords.tripoint_sm_ms(x, y, z)` {#ccbcoordsapi-tripoint_sm_ms}

构造一个处于单个子地图内部原点（'sm'）、单格地图格尺度（'ms'，单个子地图包含 12×12 地图格）坐标系（'sm_ms'）下的三维 TripointCoord 坐标。表示单个 12×12 子地图内部带高度层 Z 的局部地图格坐标。若任一坐标轴超出 32 位有符号整数范围，将抛出溢出异常。

- **参数**
    - `x`（<code>integer</code>）— 单个子地图内部的地图格 X 坐标（标准非负余数范围为 0..11）。
    - `y`（<code>integer</code>）— 单个子地图内部的地图格 Y 坐标（标准非负余数范围为 0..11）。
    - `z`（<code>integer</code>）— 局部地块所在的高度层 Z 坐标。
- **返回值**
    - 返回坐标系为 'sm_ms'（type 为 'Tripoint_sm_ms'）的三维 TripointCoord 坐标对象。

## 参数与返回值结构表 (109)

#### `CcbAvatarTeleportOptions` {#ccbavatarteleportoptions}

<!-- ccb-lua-class:CcbAvatarTeleportOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15347</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15347)

配置ccb 主角 teleport时传入的选项表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>force?</code> | <code>boolean</code> | 是否开启强制。 |
| <code>force_safe?</code> | <code>boolean</code> | 是否开启强制安全。 |

#### `CcbAvatarTeleportResult` {#ccbavatarteleportresult}

<!-- ccb-lua-class:CcbAvatarTeleportResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15359</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15359) · **继承:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

ccb 主角 teleport的返回结果表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>value?</code> | [<code>CcbAvatarTeleportValue</code>](#ccbavatarteleportvalue) | 操作成功时返回的具体结果数据。 |
| <code>error?</code> | [<code>CcbPlatformResultError</code>](entrypoint-and-core.md#ccbplatformresulterror) | 操作失败时的错误信息表（含 `code` 和 `message`）。 |

#### `CcbAvatarTeleportValue` {#ccbavatarteleportvalue}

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

#### `CcbColorGradingMask` {#ccbcolorgradingmask}

<!-- ccb-lua-class:CcbColorGradingMask -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17402</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17402)

用于描述颜色分级遮罩的平台接口或数据结构。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>color?</code> | <code>string&#124;integer[]</code> | 显示颜色名。 |
| <code>intensity?</code> | <code>number</code> | 强度的数值。 |
| <code>opacity?</code> | <code>number</code> | `opacity`的数值。 |

#### `CcbEnvironmentModelVector` {#ccbenvironmentmodelvector}

<!-- ccb-lua-class:CcbEnvironmentModelVector -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:22201</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L22201)

用于描述环境 model 向量的平台接口或数据结构。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>x</code> | <code>number</code> | 横坐标。 |
| <code>y</code> | <code>number</code> | 纵坐标。 |
| <code>z</code> | <code>number</code> | 楼层/高度坐标（地表为 `0`，负数为地下）。 |

#### `CcbIonosphereSample` {#ccbionospheresample}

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

#### `CcbMapColorGradingMask` {#ccbmapcolorgradingmask}

<!-- ccb-lua-class:CcbMapColorGradingMask -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4618</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4618)

用于描述地图颜色分级遮罩的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>color?</code> | <code>string&#124;integer[]</code> | 显示颜色名。 |
| <code>intensity?</code> | <code>number</code> | 强度的数值。 |

#### `CcbMapSnapshotOptions` {#ccbmapsnapshotoptions}

<!-- ccb-lua-class:CcbMapSnapshotOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:557</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L557)

配置ccb 地图快照时传入的选项表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>field_limit?</code> | <code>integer</code> | 最多返回的场地效果条数。 |
| <code>signage_limit?</code> | <code>integer</code> | signage 上限（数值）。 |

#### `CcbMapTileChanges` {#ccbmaptilechanges}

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

#### `CcbMapTileFieldChange` {#ccbmaptilefieldchange}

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

#### `CcbMapTileSnapshot` {#ccbmaptilesnapshot}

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

#### `CcbMapgenApplyOptions` {#ccbmapgenapplyoptions}

<!-- ccb-lua-class:CcbMapgenApplyOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:13892</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13892)

配置ccb 地图生成应用时传入的选项表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>cancel_on_collision?</code> | <code>true</code> | 对应取消在 collision的配置项。 |

#### `CcbMapgenRunOptions` {#ccbmapgenrunoptions}

<!-- ccb-lua-class:CcbMapgenRunOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14003</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14003)

配置ccb 地图生成运行时传入的选项表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>mission?</code> | [<code>MissionToken</code>](services-npcs.md#missiontoken) | 对应任务的配置项。 |
| <code>mission_source?</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | 任务来源的临时句柄。 |
| <code>cancel_on_collision?</code> | <code>boolean</code> | 是否开启取消在 collision。 |

#### `CcbMapgenTransactionError` {#ccbmapgentransactionerror}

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

#### `CcbMapgenTransactionResult` {#ccbmapgentransactionresult}

<!-- ccb-lua-class:CcbMapgenTransactionResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:13888</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13888) · **继承:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

ccb 地图生成 transaction的返回结果表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>value?</code> | [<code>MapgenTransactionResult</code>](content.md#mapgentransactionresult) | 操作成功时返回的具体结果数据。 |
| <code>error?</code> | [<code>CcbMapgenTransactionError</code>](#ccbmapgentransactionerror) | 操作失败时的错误信息表（含 `code` 和 `message`）。 |

#### `CcbNearEarthOrbitElements` {#ccbnearearthorbitelements}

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

#### `CcbNearEarthOrbitState` {#ccbnearearthorbitstate}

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

#### `CcbOvermapEditResult` {#ccbovermapeditresult}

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

#### `CcbOvermapNoteClearChange` {#ccbovermapnoteclearchange}

<!-- ccb-lua-class:CcbOvermapNoteClearChange -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:887</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L887)

用于描述大地图备注清除变更的平台接口或数据结构。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>clear</code> | <code>true</code> | 对应清除的配置项。 |

#### `CcbOvermapNoteDangerChange` {#ccbovermapnotedangerchange}

<!-- ccb-lua-class:CcbOvermapNoteDangerChange -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:892</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L892)

用于描述大地图备注 danger 变更的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>dangerous</code> | <code>boolean</code> | 是否开启危险。 |
| <code>radius</code> | <code>integer</code> | 搜索或作用半径（格数）。 |

#### `CcbOvermapNoteValueChange` {#ccbovermapnotevaluechange}

<!-- ccb-lua-class:CcbOvermapNoteValueChange -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:884</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L884)

用于描述大地图备注值变更的平台接口或数据结构。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>value</code> | <code>string</code> | 操作成功时返回的具体结果数据。 |

#### `CcbOvermapRevealResult` {#ccbovermaprevealresult}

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

#### `CcbOvermapSearchOptions` {#ccbovermapsearchoptions}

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

#### `CcbOvermapTargetOptions` {#ccbovermaptargetoptions}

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

#### `CcbOvermapTargetSelector` {#ccbovermaptargetselector}

<!-- ccb-lua-class:CcbOvermapTargetSelector -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:983</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L983)

用于描述大地图目标选择器的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>terrain</code> | <code>string&#124;GameId</code> | 对应地形的配置项。 |
| <code>match?</code> | [<code>GameEnum</code>](entrypoint-and-core.md#gameenum) | 对应匹配的配置项。 |

#### `CcbOvermapTileChanges` {#ccbovermaptilechanges}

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

#### `CcbOvermapTileSnapshot` {#ccbovermaptilesnapshot}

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

#### `CcbPlatformFieldAreaOptions` {#ccbplatformfieldareaoptions}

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

#### `CcbPlatformMapgenRegistrationOptions` {#ccbplatformmapgenregistrationoptions}

<!-- ccb-lua-class:CcbPlatformMapgenRegistrationOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:13851</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13851)

配置ccb 平台地图生成 registration时传入的选项表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>terrain_ids?</code> | <code>string[]</code> | 地形ID 列表。 |
| <code>z_min?</code> | <code>integer</code> | 楼层 Z最小的数值。 |
| <code>z_max?</code> | <code>integer</code> | 楼层 Z最大的数值。 |

#### `CcbRelocationDimensionTravelOptions` {#ccbrelocationdimensiontraveloptions}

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

#### `CcbRelocationDimensionTravelResult` {#ccbrelocationdimensiontravelresult}

<!-- ccb-lua-class:CcbRelocationDimensionTravelResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15343</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15343) · **继承:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

ccb 传送与迁移维度 travel的返回结果表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>value?</code> | [<code>CcbRelocationDimensionTravelValue</code>](#ccbrelocationdimensiontravelvalue) | 操作成功时返回的具体结果数据。 |
| <code>error?</code> | [<code>CcbPlatformResultError</code>](entrypoint-and-core.md#ccbplatformresulterror) | 操作失败时的错误信息表（含 `code` 和 `message`）。 |

#### `CcbRelocationDimensionTravelValue` {#ccbrelocationdimensiontravelvalue}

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

#### `CcbRelocationMoveOptions` {#ccbrelocationmoveoptions}

<!-- ccb-lua-class:CcbRelocationMoveOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15313</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15313)

配置ccb 传送与迁移移动时传入的选项表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>strict?</code> | <code>true</code> | 对应严格模式的配置项。 |

#### `CcbRelocationMoveResult` {#ccbrelocationmoveresult}

<!-- ccb-lua-class:CcbRelocationMoveResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15323</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15323) · **继承:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

ccb 传送与迁移移动的返回结果表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>value?</code> | [<code>CcbRelocationMoveValue</code>](#ccbrelocationmovevalue) | 操作成功时返回的具体结果数据。 |
| <code>error?</code> | [<code>CcbPlatformResultError</code>](entrypoint-and-core.md#ccbplatformresulterror) | 操作失败时的错误信息表（含 `code` 和 `message`）。 |

#### `CcbRelocationMoveValue` {#ccbrelocationmovevalue}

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

#### `CcbSpaceLunarTransfer` {#ccbspacelunartransfer}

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

#### `CcbSpaceObservation` {#ccbspaceobservation}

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

#### `CcbSpaceObserver` {#ccbspaceobserver}

<!-- ccb-lua-class:CcbSpaceObserver -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:22262</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L22262)

用于描述空间观察者的平台接口或数据结构。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>latitude_deg</code> | <code>number</code> | latitude 角度的数值。 |
| <code>longitude_deg</code> | <code>number</code> | longitude 角度的数值。 |
| <code>altitude_km?</code> | <code>number</code> | 高度 km的数值。 |

#### `CcbSpaceOrbit` {#ccbspaceorbit}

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

#### `CcbSpaceOrbitalState` {#ccbspaceorbitalstate}

<!-- ccb-lua-class:CcbSpaceOrbitalState -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:22258</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L22258) · **继承:** [<code>CcbSpaceState</code>](#ccbspacestate)

用于描述空间 orbital 状态的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>altitude_km</code> | <code>number</code> | 高度 km的数值。 |
| <code>period_s</code> | <code>number</code> | `period_s`的数值。 |

#### `CcbSpacePass` {#ccbspacepass}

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

#### `CcbSpaceRadiationOptions` {#ccbspaceradiationoptions}

<!-- ccb-lua-class:CcbSpaceRadiationOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:22300</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L22300)

配置ccb 空间辐射时传入的选项表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>shield_g_cm2?</code> | <code>number</code> | `shield_g_cm2`的数值。 |
| <code>solar_event_strength?</code> | <code>number</code> | solar 事件强度的数值。 |
| <code>duration_s?</code> | <code>number</code> | 时长 s的数值。 |

#### `CcbSpaceRadiationSample` {#ccbspaceradiationsample}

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

#### `CcbSpaceSightline` {#ccbspacesightline}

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

#### `CcbSpaceState` {#ccbspacestate}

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

#### `CcbSpaceVector` {#ccbspacevector}

<!-- ccb-lua-class:CcbSpaceVector -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:22235</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L22235)

用于描述空间向量的平台接口或数据结构。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>x</code> | <code>number</code> | 横坐标。 |
| <code>y</code> | <code>number</code> | 纵坐标。 |
| <code>z</code> | <code>number</code> | 楼层/高度坐标（地表为 `0`，负数为地下）。 |

#### `CcbTroposphereReference` {#ccbtropospherereference}

<!-- ccb-lua-class:CcbTroposphereReference -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:22182</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L22182)

用于描述`TroposphereReference`的平台接口或数据结构。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>altitude_m</code> | <code>number</code> | 高度 m的数值。 |
| <code>temperature_k</code> | <code>number</code> | 温度 k的数值。 |
| <code>pressure_pa</code> | <code>number</code> | 压力 pa的数值。 |

#### `CcbTroposphereSample` {#ccbtropospheresample}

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

#### `CcbVehicleDefinitionPage` {#ccbvehicledefinitionpage}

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

#### `CcbVehicleDefinitionQueryOptions` {#ccbvehicledefinitionqueryoptions}

<!-- ccb-lua-class:CcbVehicleDefinitionQueryOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:436</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L436)

配置ccb 载具定义查询时传入的选项表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | 偏移的数值。 |
| <code>limit?</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>query?</code> | <code>string</code> | 查询的名称或 ID。 |

#### `CcbVehicleDefinitionSnapshot` {#ccbvehicledefinitionsnapshot}

<!-- ccb-lua-class:CcbVehicleDefinitionSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16671</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16671)

ccb 载具定义的只读状态快照。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 唯一标识 ID。 |
| <code>name</code> | <code>string</code> | 显示名称（或稳定名称）。 |
| <code>parts</code> | <code>integer</code> | 部件的数值。 |

#### `CcbVehiclePartMutationResult` {#ccbvehiclepartmutationresult}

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

#### `CcbVehiclePartPageOptions` {#ccbvehiclepartpageoptions}

<!-- ccb-lua-class:CcbVehiclePartPageOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:441</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L441)

配置ccb 载具部件分页时传入的选项表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | 偏移的数值。 |
| <code>limit?</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |

#### `CcbVehiclePartServiceResult` {#ccbvehiclepartserviceresult}

<!-- ccb-lua-class:CcbVehiclePartServiceResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16704</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16704)

ccb 载具部件 service的返回结果表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>status</code> | <code>&quot;cancelled&quot;&#124;&quot;no_vehicle&quot;&#124;&quot;no_value&quot;&#124;&quot;no_output&quot;&#124;&quot;payment_cancelled&quot;&#124;&quot;invalidated&quot;&#124;&quot;repairing&quot;&#124;&quot;removing&quot;&#124;&quot;installing&quot;</code> | 对应状态的配置项。 |

#### `CcbVehiclePartSnapshot` {#ccbvehiclepartsnapshot}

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

#### `CcbVehiclePartsPage` {#ccbvehiclepartspage}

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

#### `CcbVehicleSnapshot` {#ccbvehiclesnapshot}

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

#### `CcbVehicleSpawnOptions` {#ccbvehiclespawnoptions}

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

#### `CcbVehicleSpawnResult` {#ccbvehiclespawnresult}

<!-- ccb-lua-class:CcbVehicleSpawnResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16691</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16691)

ccb 载具生成的返回结果表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>handle</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | 目标对象的临时句柄。 |
| <code>vehicle</code> | [<code>CcbVehicleSnapshot</code>](#ccbvehiclesnapshot) | 对应载具的配置项。 |

#### `CcbVehicleStopOptions` {#ccbvehiclestopoptions}

<!-- ccb-lua-class:CcbVehicleStopOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:445</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L445)

配置ccb 载具 stop时传入的选项表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>disable_cruise?</code> | <code>boolean</code> | 是否开启禁用 cruise。 |

#### `CcbVehicleTeleportOptions` {#ccbvehicleteleportoptions}

<!-- ccb-lua-class:CcbVehicleTeleportOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16810</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16810)

配置ccb 载具 teleport时传入的选项表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>force?</code> | <code>boolean</code> | 是否开启强制。 |

#### `CcbVehicleValueOptions` {#ccbvehiclevalueoptions}

<!-- ccb-lua-class:CcbVehicleValueOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:448</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L448)

配置ccb 载具值时传入的选项表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>post_cataclysm?</code> | <code>boolean</code> | 是否开启后置 cataclysm。 |

#### `CcbVehiclesLoadedOptions` {#ccbvehiclesloadedoptions}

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

#### `CcbWeatherCurrentSnapshot` {#ccbweathercurrentsnapshot}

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

#### `CcbWeatherForecastOptions` {#ccbweatherforecastoptions}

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

#### `CcbWeatherForecastPage` {#ccbweatherforecastpage}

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

#### `CcbWeatherGeneratorSnapshot` {#ccbweathergeneratorsnapshot}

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

#### `CcbWeatherLightOverrideResult` {#ccbweatherlightoverrideresult}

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

#### `CcbWeatherLimits` {#ccbweatherlimits}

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

#### `CcbWeatherListOptions` {#ccbweatherlistoptions}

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

#### `CcbWeatherListPage` {#ccbweatherlistpage}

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

#### `CcbWeatherPointSnapshot` {#ccbweatherpointsnapshot}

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

#### `CcbWeatherSeasonModifiers` {#ccbweatherseasonmodifiers}

<!-- ccb-lua-class:CcbWeatherSeasonModifiers -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15573</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15573)

用于描述天气季节 modifiers的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>temperature_modifier</code> | <code>integer</code> | 温度修正值（数值）。 |
| <code>humidity_modifier</code> | <code>integer</code> | 湿度修正值（数值）。 |

#### `CcbWeatherSeasonalSnapshot` {#ccbweatherseasonalsnapshot}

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

#### `CcbWeatherSnapshot` {#ccbweathersnapshot}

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

#### `CcbWeatherSourcePage` {#ccbweathersourcepage}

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

#### `CcbWeatherSourceSnapshot` {#ccbweathersourcesnapshot}

<!-- ccb-lua-class:CcbWeatherSourceSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15483</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15483)

ccb 天气来源的只读状态快照。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>weather</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 天气的游戏 ID。 |
| <code>mod</code> | <code>string</code> | `mod`的名称或 ID。 |

#### `CcbWeatherStringPage` {#ccbweatherstringpage}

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

#### `CcbWeatherTypeIdPage` {#ccbweathertypeidpage}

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

#### `CcbWeatherTypeSnapshot` {#ccbweathertypesnapshot}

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

#### `CcbWeatherWindOptions` {#ccbweatherwindoptions}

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

#### `CcbWorldFindLocationOptions` {#ccbworldfindlocationoptions}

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

#### `CcbWorldFindLocationResult` {#ccbworldfindlocationresult}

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

#### `CcbWorldLocationCopyResult` {#ccbworldlocationcopyresult}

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

#### `CcbWorldLocationRevertResult` {#ccbworldlocationrevertresult}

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

#### `CcbWorldLocationSelector` {#ccbworldlocationselector}

<!-- ccb-lua-class:CcbWorldLocationSelector -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:762</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L762)

用于描述世界位置选择器的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>kind</code> | <code>string</code> | 类型的名称或 ID。 |
| <code>id?</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 唯一标识 ID。 |

#### `CcbWorldNearbyOptions` {#ccbworldnearbyoptions}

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

#### `CcbWorldNearbyPoint` {#ccbworldnearbypoint}

<!-- ccb-lua-class:CcbWorldNearbyPoint -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:592</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L592)

用于描述世界附近点的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>position</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | 坐标。 |
| <code>distance</code> | <code>integer</code> | 距离的数值。 |

#### `CcbWorldNearbyPointsPage` {#ccbworldnearbypointspage}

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

#### `CcbWorldPlaceNameOverrideResult` {#ccbworldplacenameoverrideresult}

<!-- ccb-lua-class:CcbWorldPlaceNameOverrideResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:834</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L834)

ccb 世界地点名称覆盖的返回结果表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>name</code> | <code>string</code> | 显示名称（或稳定名称）。 |
| <code>when</code> | [<code>TimePoint</code>](entrypoint-and-core.md#timepoint) | 条件的游戏时刻。 |
| <code>key</code> | <code>string</code> | 键的名称或 ID。 |

#### `CcbWorldPointsNearbyOptions` {#ccbworldpointsnearbyoptions}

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

#### `CcbWorldRegionOptions` {#ccbworldregionoptions}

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

#### `CcbWorldRescheduleEventsResult` {#ccbworldrescheduleeventsresult}

<!-- ccb-lua-class:CcbWorldRescheduleEventsResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:847</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L847)

ccb 世界重排事件的返回结果表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>key</code> | <code>string</code> | 键的名称或 ID。 |
| <code>matched</code> | <code>integer</code> | 匹配的数值。 |
| <code>when</code> | [<code>TimePoint</code>](entrypoint-and-core.md#timepoint) | 条件的游戏时刻。 |

#### `CcbWorldSpawnItemResult` {#ccbworldspawnitemresult}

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

#### `CcbWorldSpawnedItem` {#ccbworldspawneditem}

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

#### `CcbWorldTransformRadiusOptions` {#ccbworldtransformradiusoptions}

<!-- ccb-lua-class:CcbWorldTransformRadiusOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:792</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L792)

配置ccb 世界变形半径时传入的选项表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>delay?</code> | [<code>TimeDuration</code>](entrypoint-and-core.md#timeduration) | 延迟的持续时长。 |
| <code>key?</code> | <code>string</code> | 键的名称或 ID。 |

#### `CcbWorldTransformRadiusResult` {#ccbworldtransformradiusresult}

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

#### `CcbWorldVehicleQueryOptions` {#ccbworldvehiclequeryoptions}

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

#### `CcbZoneCreateOptions` {#ccbzonecreateoptions}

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

#### `CcbZoneListOptions` {#ccbzonelistoptions}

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

#### `CcbZoneListPage` {#ccbzonelistpage}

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

#### `CcbZoneMutationResult` {#ccbzonemutationresult}

<!-- ccb-lua-class:CcbZoneMutationResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15822</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15822)

ccb 区域突变的返回结果表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>changed</code> | <code>boolean</code> | 是否开启变更。 |
| <code>zone</code> | [<code>CcbZoneSnapshot</code>](#ccbzonesnapshot) | 对应区域的配置项。 |

#### `CcbZoneOptionDescription` {#ccbzoneoptiondescription}

<!-- ccb-lua-class:CcbZoneOptionDescription -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15769</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15769)

用于描述区域选项说明的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>label</code> | <code>string</code> | 界面上显示的按钮或选项文字。 |
| <code>value</code> | <code>string</code> | 操作成功时返回的具体结果数据。 |

#### `CcbZoneOptionPage` {#ccbzoneoptionpage}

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

#### `CcbZoneRemoveResult` {#ccbzoneremoveresult}

<!-- ccb-lua-class:CcbZoneRemoveResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15826</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15826)

ccb 区域移除的返回结果表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>removed</code> | <code>boolean</code> | 是否开启已移除。 |
| <code>zone</code> | [<code>CcbZoneSnapshot</code>](#ccbzonesnapshot) | 对应区域的配置项。 |

#### `CcbZoneSnapshot` {#ccbzonesnapshot}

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

#### `CcbZoneTypeListOptions` {#ccbzonetypelistoptions}

<!-- ccb-lua-class:CcbZoneTypeListOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15748</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15748)

配置ccb 区域类型列表时传入的选项表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | 偏移的数值。 |
| <code>limit?</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>query?</code> | <code>string</code> | 查询的名称或 ID。 |

#### `CcbZoneTypePage` {#ccbzonetypepage}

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

#### `CcbZoneTypeSnapshot` {#ccbzonetypesnapshot}

<!-- ccb-lua-class:CcbZoneTypeSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15744</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15744)

ccb 区域类型的只读状态快照。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 唯一标识 ID。 |
| <code>name</code> | <code>string</code> | 显示名称（或稳定名称）。 |
