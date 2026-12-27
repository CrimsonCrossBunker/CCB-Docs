---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: mods.local-map-and-mapgen
title: 局部地图、坐标与建筑生成
language: zh_CN
status: active
doc_type: tutorial
audiences:
- mod-author
- api-user
- new-contributor
owners:
- CCB maintainers
reviewers:
- Documentation reviewers
review_interval_days: 90
last_human_reviewer: Pending human review
source_paths:
- data/lua/types/ccb_platform_v1.d.lua
- src/scripting/lua_platform/world/world_coords_queries.cpp
- src/scripting/lua_platform/world/world_map_mutate.cpp
source_symbols:
- CcbCoordsApi
- CcbMapApi
- CcbWorldApi
- CcbRelocationApi
- ScriptMapgenContext
source_queries: []
source_fingerprint: 245ab68e55fb5c9afc3c7ee7ba45076ba31971502d23577d26ef8431ff3a7ec0
authority: source-and-tests
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: b402da892e5dc7d35923cd0149ba3c92fd4e0228320780e90113387a1aa8763e
prerequisites:
- mods.scripting-and-services
depends_on: []
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: CCB contributors; verified against Cataclysm-Cleanwater-Bomb source.
example_validation_ids: []
api_version: '1'
deprecated: false
deprecation_replacement: null
risk_group: mods
risk_level: normal
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/mods/local-map-and-mapgen/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/mods/local-map-and-mapgen/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/mods/local-map-and-mapgen/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/mods/local-map-and-mapgen/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua
- path: src/scripting/lua_platform/world/world_coords_queries.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/world/world_coords_queries.cpp
- path: src/scripting/lua_platform/world/world_map_mutate.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/world/world_map_mutate.cpp
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28mods.local-map-and-mapgen%29%3A+&body=Document+ID%3A+mods.local-map-and-mapgen%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# 局部地图、坐标与建筑生成

想在地下三层埋一座带自动净化气闸的实验掩体，给墙壁终端挂上交互回调，再在玩家拉下闸刀时安全炸开暗门、传送小队或无损改造一栋原版加油站？在 CCB 中，从脚下的一个方格到横跨数公里的城市街区，全都建立在同一套强类型坐标与事务化地图契约之上。

完整接口卡片可随时查阅：[世界、地图与坐标接口](../api/lua/v1/reference/services-world.md#ccbcoordsapi) · [地形与建筑生成构建器](../api/lua/v1/reference/content.md#scriptmapgencontext) · [对话与地图生成联动](dialogue-and-mapgen.md)。

---

## 坐标空间与多层立体地图

刚接触地图脚本的作者最容易犯的错误，就是把普通的 `{ x = 10, y = 20, z = 0 }` 裸表直接传给地图服务，或者把“局部现实泡坐标”当成“世界绝对坐标”存进存档。CCB 为每个 `PointCoord` 与三维 `TripointCoord` 都绑定了**原点（origin）**与**尺度（scale）**标签，不同坐标系的混算在底层就会被直接拦截。

### 尺度层级、原点与垂直楼层

整个游戏世界在水平面上按严格的整数倍逐级嵌套，垂直方向则共享统一的 Z 轴楼层（有效楼层范围 `-10..10`，地面层为 `z = 0`，地下室与矿井为负数，楼顶与高空为正数）：

| 尺度标签 | 名称 | 几何换算关系 | 典型用途 |
| --- | --- | --- | --- |
| **`ms`** | 地图小格 | `1×1` 最小战术方格 | 角色站位、家具/陷阱摆放、`ccb.services.map` 与 `world` 精细读写。 |
| **`sm`** | 子地图 | `12×12` 个地图小格 | 引擎磁盘流式加载与存档快照的底层存储块。 |
| **`omt`** | 大地图格 | `2×2` 子地图 = **`24×24` 个地图小格** | 大地图上的一个图标，也是**建筑生成（Mapgen）**的标准画布尺寸。 |
| **`seg`** | 大地图分片 | `32×32` 个大地图格 | 大地图分块缓存区。 |
| **`om`** | 单张大地图 | `180×180` 个大地图格 | 区域级世界生成与跨区长途导航。 |

与尺度配对的常见**原点标签**决定了 `(0, 0)` 在哪里：

- **`abs`（世界绝对原点）**：从世界零点算起、永不随玩家走动而漂移的全局坐标（如 `abs_ms`、`abs_omt`）。**几乎所有 `ccb.services.map`、`world`、`relocation`、`spawns` 与 `overmap` 接口都强制要求传入 `abs_ms` 或 `abs_omt`**。
- **`bub`（局部现实泡原点）**：以当前已加载局部地图左上角为 `(0, 0)` 的滑动窗口坐标（常见尺寸为 `11×11` 子地图 = `132×132` 地图小格）。玩家每走过半个子地图，现实泡就会平移一次，因此切勿跨回合缓存 `bub_ms`，需要互转时调用 `ccb.services.world.to_absolute(bub_pos)` 与 `to_bubble(abs_pos)`。
- **`omt` / `sm`（块内局部余数）**：例如 `omt_ms` 的 `x, y` 固定落在 `0..23` 之间，正对应 `24×24` 建筑图纸内的相对格位。
- **`rel`（相对偏移向量）**：如 `rel_ms`，专门用于跟同尺度的 `abs_ms` 或 `bub_ms` 做加减位移运算。

### 坐标换算、距离与几何图形

`ccb.services.coords` 提供零副作用的坐标构造、跨尺度投影、距离计算以及线段/矩形/立方体遍历：

```lua
local ccb = require("ccb")

local function inspect_coordinate_frames(avatar_abs_ms)
    local coords = ccb.services.coords
    -- 1. 向下整除投影出所在的大地图格（abs_omt），并取出格内 0..23 的局部余数（omt_ms）
    local omt_pos = coords.project_to(avatar_abs_ms, "omt")
    local local_rem = coords.project_remain(avatar_abs_ms, "omt")
    -- project_combine 可把粗尺度坐标与块内余数重新无损拼回精细 abs_ms 坐标
    local rebuilt = coords.project_combine(omt_pos, local_rem)

    -- 2. 用同尺度的 rel_ms 偏移向量向东平移 4 格、向南平移 3 格（Z 轴不变）
    local target = rebuilt + coords.tripoint_rel_ms(4, 3, 0)
    -- game_distance 会自动遵循当前世界的方格/三角距离设置
    local dist = rebuilt:game_distance(target)

    -- 3. 生成两点之间的闭合直线路径点（上限受 coords.max_range_points 保护）
    local ray = coords.line(rebuilt, target, 32)
    return omt_pos, dist, #ray
end
```

`ccb.services.coords` 与坐标对象的核心方法：

- **快捷构造器**：三维用 `tripoint_abs_ms(x, y, z)`、`tripoint_abs_omt(x, y, z)`、`tripoint_abs_sm(x, y, z)`、`tripoint_bub_ms(x, y, z)`、`tripoint_omt_ms(x, y, z)`、`tripoint_rel_ms(dx, dy, dz)`、`tripoint_rel_omt(dx, dy, dz)`；二维平面用对应的 `point_*` 前缀，或通用构造 `coords.tripoint(origin, scale, x, y, z)`（可用 `coords.kinds()` 查看全部受支持标签）。
- **加减与对称变换**：同坐标系对象支持 `+`、`-`、`*`（整数倍缩放 `:scale_by(k)`）以及三维中心对称反射 `pos:mirror_around(center)`；三维坐标调 `:xy()` 可提取二维 `PointCoord`。
- **四种距离测度**：`:game_distance(other)`（遵循游戏距离选项）、`:square_distance(other)`（切比雪夫棋盘距离）、`:manhattan_distance(other)`（曼哈顿折线距离）和 `:euclidean_distance(other)`（浮点直线距离）。
- **有界几何点集**：`coords.line(from, to, max_points)`（线段）、`coords.rectangle(from2d, to2d, max_points)`（二维实心矩形）与 `coords.box(from3d, to3d, max_points)`（三维实心长方体），`max_points` 不得超过 `coords.max_range_points`。

---

## 定义地形、家具、陷阱与环境场

地图上的每一格由底层**地形**（地板、墙壁、水面）、可选的一件**家具**（控制台、货架）、可选的一个**陷阱**以及可多层叠加的**环境场**（烟雾、毒气、电弧）共同构成。这四类原型均在加载期通过 `ccb.content.*` 注册。

### 自定义地形与交互家具

地形使用 `ccb.content.Terrain`，家具使用 `ccb.content.Furniture`。若想在玩家按检查键（`e`）调查该格时运行自定义 Lua 逻辑，只需先注册 `ccb.runtime.handler`，再用 `:on_examine(handler_id)` 挂载上去：

```lua
local ccb = require("ccb")
-- 注册检查回调（payload.position 是含 x/y/z 的 abs_ms 纯表，转成强类型坐标后再查光照）
ccb.runtime.handler("cleanwater_valve_examine", function(payload)
    local p = payload.position
    local pos = ccb.services.coords.tripoint_abs_ms(p.x, p.y, p.z)
    ccb.services.message(string.format("净水阀读数正常，当前格光照强度：%d。", ccb.services.world.light_level(pos)))
end, 1)

-- 定义防爆强化玻璃墙地形（支持继承 copy_from，配置砸毁 bash 产物）
local glass = ccb.content.Terrain {
    id = "t_cleanwater_reinforced_glass",
    copy_from = "t_reinforced_glass",
    name = ccb.content.text("净水站防爆视窗"),
    move_cost = 0, transparent = true, -- move_cost 为 0 且不带通行标记即为不可穿行墙体
    bash = { minimum_strength = 45, maximum_strength = 90, result = "t_metal_floor", drops = "ig_glass_shards" },
}
glass:flag("NOITEM")
ccb.content.add(glass)
```

接着定义不可推动的控制阀家具，并把刚才注册的 `cleanwater_valve_examine` 回调绑定上去：

```lua
local ccb = require("ccb")
-- 定义不可推动的净化控制阀家具（容量单位 ml，质量单位 g）
local valve = ccb.content.Furniture {
    id = "f_cleanwater_purifier_valve",
    name = ccb.content.text("高压净化控制阀"),
    symbol = "&", color = "c_light_cyan",
    move_cost_mod = -1,    -- 负数使该家具不可站立穿过
    required_str = -1,     -- -1 禁止玩家徒手推拉移动
    max_volume_ml = 50000, -- 格子储物容积 50000 ml（不填则用 DEFAULT_TILE_VOLUME）
    mass_grams = 85000,    -- 家具自身质量 85000 g（85 千克）
    transparent = true,
}
valve:flag("TRANSPARENT"):on_examine("cleanwater_valve_examine")
ccb.content.add(valve)
```

`Terrain`、`Furniture` 与检查回调要点：

- **通行成本区别**：`Terrain` 用非负整数 `move_cost`（平地通常为 `2`，`0` 代表墙体阻挡）；`Furniture` 用有符号修正值 `move_cost_mod`（正数增加跨过耗时，**负数代表彻底阻挡通行**）。
- **物理与交互字段**：两者均支持 `coverage`（掩体遮蔽率）、`light_emitted`、`comfort`、`max_volume_ml`（毫升 `ml`）、`open` / `close` / `lockpick_result`（开关门/撬锁变成的目标 ID）以及 `bash`（砸毁所需力量与掉落物品组 `drops`，家具 `result` 默认清空为 `"f_null"`）；`Terrain` 额外支持 `shoot`（弹道减伤与激光抗性）、`heat_radiation`、`roof`、`trap` 和墙壁自动连线 `connect_groups` / `connects_to`，`Furniture` 额外支持 `mass_grams`（克 `g`）、`keg_capacity_ml`（液体桶容量 `ml`）、`crafting_pseudo_item`（内置制作台伪物品）与 `deconstruct_drops`。
- **`:on_examine` 回调载荷**：收到 `{ target_kind = "terrain" | "furniture", target_id, terrain_id, furniture_id, character = GameHandle, position = { coordinate_space = "abs_ms", x, y, z } }`。

### 触发式陷阱与多层环境场

`ccb.content.FieldType` 用来定义随半衰期自然扩散与衰减的气体、液体或等离子场；`ccb.content.Trap` 则定义踩踏或投掷重物触发的机关，其 `:on_trigger(handler_id)` 回调可以完全接管或放行引擎原生陷阱动作：

```lua
local ccb = require("ccb")
-- 定义两档浓度的净化水雾气体场（半衰期 15 回合，每周期 40% 概率向外扩散）
local mist = ccb.content.FieldType {
    id = "fd_cleanwater_mist", phase = "gas",
    half_life_turns = 15, percent_spread = 40, moppable = false,
}
mist:intensity { name = ccb.content.text("稀薄净化雾"), symbol = "*", color = "c_cyan", transparent = true }
mist:intensity { name = ccb.content.text("浓密净化雾"), symbol = "*", color = "c_light_cyan", scent_neutralization = 15 }
mist:immune_monster("mon_cleanwater_drone") -- 己方巡逻无人机免疫该环境场
ccb.content.add(mist)
```

再注册踩踏触发回调，并定义一次性消耗的压力踏板陷阱（`Trap`）：

```lua
local ccb = require("ccb")
-- 在踩踏格喷出 2 级净化雾；返回 false 表示已由 Lua 完整处理（返回 true 则继续走原生 action）
ccb.runtime.handler("cleanwater_plate_triggered", function(ctx)
    local pos = ccb.services.coords.tripoint_abs_ms(ctx.position.x, ctx.position.y, ctx.position.z)
    local tok = ccb.services.map.tile(pos)
    local snap = (tok.ok and tok.value:is_valid()) and ccb.services.map.snapshot(tok.value) or nil
    if snap and snap.ok then
        local fid = ccb.services.types.id("field", "fd_cleanwater_mist")
        ccb.services.map.edit(tok.value, snap.value.revision, {
            field = { id = fid, intensity = 2, age = ccb.services.time.duration_from_turns(0) },
        })
    end
    return false
end, 1)
-- 触发重量门槛默认 500 g；带 CONSUME_ON_TRIGGER 标记时触发一次即自动移除
local trap = ccb.content.Trap {
    id = "tr_cleanwater_mist_plate", name = ccb.content.text("净化喷雾踏板"),
    symbol = "^", color = "c_cyan", visibility = 3, avoidance = 4, difficulty = 6,
    action = "none", trigger_weight_grams = 500,
}
trap:flag("CONSUME_ON_TRIGGER"):drop("scrap", 2, 1):on_trigger("cleanwater_plate_triggered")
ccb.content.add(trap)
```

- **`FieldType` 档位与效果**：按顺序多次调用 `:intensity(options)` 即为 1 级、2 级、3 级浓度；`:effect(one_based_intensity, options)` 为指定浓度档位（从 `1` 开始计数）挂载踏入时的状态效果（支持 `effect`、`duration_min_turns`、`duration_max_turns`、`intensity`、`body_part`、`environmental`）；`:block_monster(id)` 可阻止特定怪物踏入该场。
- **`Trap` 与 `CcbTrapTriggerContext`**：`difficulty` 范围 `0..99`（`0` 为必定拆除成功，拆解产出由 `:drop(item_id, qty?, charges?)` 配置）；`trigger_weight_grams` 默认 `500` 克。回调参数 `ctx` 包含 `trap_id`、`position`、可选的 `creature`（物品或环境触发时为 `nil`）以及 `trigger_kind`（`'creature' | 'item' | 'environment'`）；添加 `"CONSUME_ON_TRIGGER"` 标记后，只要 Lua 回调处理完毕（返回 `false` 或 `nil`）或原生 `action` 成功，陷阱就会自动移除。

---

## 实时地图读写、世界检索与位移

进入世界后，实时查看和修改局部地图由三个分工清晰的服务协同完成：`ccb.services.map` 负责带乐观锁的**单格原子读写**，`ccb.services.world` 负责**区域扫描、刷物品与大范围地形变换**，`ccb.services.relocation` 负责**生物、物品与现实泡的安全搬运**。

### 令牌与乐观锁单格读写

为了彻底杜绝嵌套回调把同一格改出一半脏数据，`ccb.services.map` 采用严格的**三步乐观锁（CAS）流程**：先用 `abs_ms` 坐标换取 `MapTileToken`，再读取带 `revision` 版本号的快照，最后携带 `expected_revision` 一次性提交地形、家具、陷阱和环境场变更：

```lua
local ccb = require("ccb")
local function breach_door_with_smoke(door_abs_ms)
    -- 第一步：签发绑定当前现实泡代数的单格令牌（拒绝局部坐标与裸表）
    local tok_res = ccb.services.map.tile(door_abs_ms)
    if not tok_res.ok or not tok_res.value:is_valid() then return tok_res end
    -- 第二步：读取脱离底层的快照，拿到当前地图修订号 revision
    local snap_res = ccb.services.map.snapshot(tok_res.value, { field_limit = 16 })
    if not snap_res.ok then return snap_res end
    -- 第三步：携带 snap_res.value.revision 原子提交“拆门铺地板 + 清家具陷阱 + 铺 2 级烟雾”
    return ccb.services.map.edit(tok_res.value, snap_res.value.revision, {
        terrain = ccb.services.types.id("terrain", "t_metal_floor"),
        furniture_clear = true,
        trap_clear = true,
        field = {
            id = ccb.services.types.id("field", "fd_smoke"),
            intensity = 2,
            age = ccb.services.time.duration_from_turns(0),
        },
    })
end
```

`ccb.services.map` 的快照字段与事务回滚保证：

- **`CcbMapTileSnapshot` 可读信息**：包含 `position`、`terrain` / `terrain_name`、`furniture?` / `furniture_name?`、`trap?` / `trap_name?` / `trap_benign?`、`fields`、`signage`（标牌/涂鸦文字，默认上限 4096 字节）、`vehicle_part`（含 `present`、`hp`、`broken` 等载具部件摘要）、`item_count`（地面物品总数）以及 `revision`。
- **原子提交与自动回滚**：`map.edit(tile, expected_revision, changes)` 支持同时修改 `terrain`、`furniture`（或 `furniture_clear = true`）、`trap`（或 `trap_clear = true`）、`field` / `fields` 以及 `remove_field`。如果版本号已被其他改动推进，返回 `error.code == "revision_conflict"`；如果组合非法（例如往 `NO_FLOOR` 悬空格放非气体场，或往 `SWIMMABLE` 深水格放液体场），底层会自动把该格地形、家具、陷阱和全部环境场**完整回滚到编辑前状态**。
- **重设原生陷阱**：若需要在已有同 ID 陷阱时依然强制重跑一次底层 `map::trap_set`，可调用 `map.trap_set(tile, expected_revision, trap_id)`。

### 世界扫描、刷物品与声光爆破

当你需要检索周边地形或地面物品、检测光照与场强、在地上生成战利品，或者制造声响、爆炸与范围破坏时，使用 `ccb.services.world` 及其配套的环境声光/爆破接口：

```lua
local ccb = require("ccb")
local function trigger_cache_breach(actor_handle, origin_abs_ms)
    -- 在周围 20 格内搜索一个可通行的目标家具锚点
    local found = ccb.services.world.find_location(origin_abs_ms, {
        kind = "furniture", id = ccb.services.types.id("furniture", "f_rack"),
    }, { target_max_radius = 20, passable_only = true })
    local pos = found.found and found.position or origin_abs_ms

    -- 查询该格实时光照与水雾场强（不存在时返回 0），并在地面投放一整组战利品
    local light = ccb.services.world.light_level(pos)
    local mist_str = ccb.services.world.field_strength(pos, ccb.services.types.id("field", "fd_cleanwater_mist"))
    ccb.services.world.spawn_item_group(pos, ccb.services.types.id("item_group", "tools_electronics"))

    -- 发出音量 80 的游戏声响（惊动附近听觉怪物），并在目标格引爆破拆冲击
    ccb.services.sound.emit(pos, 80, "combat", ccb.services.translate("轰隆一声金属爆裂！"))
    if actor_handle:is_valid() then
        ccb.services.characters.explosion(actor_handle, { target = pos, power = 25, fire = false, max_noise = 90 })
    end
    return light, mist_str
end
```

`ccb.services.world` 与环境交互常用方法速查：

| 任务目标 | 调用的精确接口 | 参数要点与返回说明 |
| --- | --- | --- |
| **现实泡边界与维度** | `world.bounds()`、`world.dimension()`、`world.to_absolute(p)`、`world.to_bubble(p)` | `bounds()` 返回当前现实泡的 `minimum` / `maximum`（`abs_ms`）、`map_squares`、`submaps` 与 `z`。 |
| **视线、光照、标记与场强** | `world.has_line_of_sight(p1, p2, range?, with_fields?)`、`world.light_level(pos)`、`world.field_strength(pos, field_id)`、`world.tile_has_flag(pos, layer, flag)` | `tile_has_flag` 的 `layer` 传 `"terrain"` 或 `"furniture"`；`field_id` 为 `GameId<"field">`。 |
| **扫描区域、物品与特征点** | `world.region(center, opts?)`、`world.items_nearby(origin, opts?)`、`world.points_nearby(origin, opts?)`、`world.find_location(origin, selector?, opts?)`、`world.vehicles(opts?)` | `find_location` 的 `selector.kind` 支持 `"terrain"`、`"furniture"`、`"field"`、`"trap"`、`"monster"`、`"species"`、`"npc"`、`"zone"`。 |
| **刷物品与清陷阱** | `world.spawn_item(pos, item_id, qty, allow_overflow?, flags?)`、`world.spawn_item_group(pos, group_id, flags?)`、`world.spawn_item_in_container(...)`、`world.remove_item(pos, handle)`、`world.remove_trap(pos)` | `spawn_item` 返回 `CcbWorldSpawnItemResult`（含所有落地实例的 `GameHandle`）；非充能物品单次上限 100 件。 |
| **范围地形改造与释放物** | `world.transform_radius(pos, radius, transform_id, opts?)`、`world.transform_line(p1, p2, transform_id)`、`world.emit(pos, emit_id, chance?)` | 按 `TerrainTransform` 规则在 `0..60` 格半径或直线上批量碎墙、烧焦或坍塌（`opts.delay` 支持延时触发）；`schedule_location_revert` / `schedule_location_copy` 可定时还原或复制整格 OMT。 |
| **爆炸破墙、声响与辐射** | `characters.explosion(actor, opts)`、`sound.emit(pos, vol, cat, desc)`、角色/背包辐射接口 | `explosion` 支持 `target`、`power`、`fire`、`emp_blast`、`flashbang` 并按物理威力震碎墙体家具；`sound.emit` 音量 `0..1000`；辐射剂量通过角色 `radiation` 快照、`inventory.item_radiation` 或静态地图 `tile_edits` `'radiation'` 读写。 |

### 生物、物品与现实泡安全位移

在地图上移动活体或地面物品时，请统一使用 `ccb.services.relocation`，它会妥善处理载具上下车状态、容器连带偏移、远距地图加载以及现实泡重居中：

```lua
local ccb = require("ccb")

local function evacuate_team_and_crate(avatar_handle, crate_item_handle, safe_abs_ms)
    -- 1. 安全传送玩家：开启 force_safe 会在目标格被堵死时自动挑选紧邻的无障碍空位，且不产生传送眩晕病
    local tp_res = ccb.services.relocation.teleport_avatar(avatar_handle, safe_abs_ms, {
        force_safe = true,
    })
    if not tp_res.ok or not tp_res.value.accepted then
        return false
    end
    -- 2. 无损搬运地面顶层物资箱：若目标格拒收，item_at 会保留原位置物品不丢失！
    if crate_item_handle:is_valid() then
        local item_res = ccb.services.relocation.item_at(crate_item_handle, tp_res.value.position)
        return item_res.ok and item_res.value.accepted
    end
    return true
end
```

按场景选对 `ccb.services.relocation` 的位移函数：

- **严格令牌单步落位 `relocation.move(entity, map_tile_token, { strict = true })`**：支持精确的 `Avatar`、`NPC`、`Monster` 或**整辆载具（`Vehicle`）**句柄（搬运载具后原有的 `VehiclePart` 部件句柄依然保持有效！），不做任何挤占回退，被挡住直接失败返回错误码。
- **带避障策略的原生安全传送**：`teleport_avatar(avatar, abs_ms, opts)`、`teleport_character(char, abs_ms, opts)` 与支持怪物的 `teleport_creature(creature, abs_ms, opts)`。`opts` 支持 `{ force_safe = true }`（优先找邻近无人可通行格，绝不踩爆生物）或 `{ force = true }`（允许落点挤压伤害）；传送玩家跨越远距离时会自动加载并重居中活跃地图。另有底层直写坐标的 `set_position(creature, abs_ms)`。
- **地面物品搬运的两条语义（务必分清！）**：`item_at(item, abs_ms)` 保持独立堆叠，**一旦目标格拒绝放置会完整保留原物品**；而 `teleport_item(item, abs_ms)` 走充能合并逻辑，**尝试放置后无论目标格是否接收都会销毁源物品**（务必分别检查 `res.value.accepted` 与 `source_removed`）。
- **远距大地图与跨维度旅行**：`travel_to_omt(avatar, omt_token)` 直接把玩家迁往目标 `OvermapTileToken`；`local_at(abs_ms)` 重居中局部现实泡；`travel_to_dimension(dim_id, opts)` 支持携带附近队友（`npc_travel_radius`、`npc_travel_filter`）、地面物资（`item_travel_radius`）与脚下载具（`take_vehicle = true`）切换世界维度。

---

## 程序化建筑生成与无损原版补丁

每一个大地图格（OMT）展开后都是一张 `24×24`（局部坐标 `x = 0..23, y = 0..23`）的建筑画布。CCB 提供三套配合默契的生成与打补丁工具，注意区分它们在 `ccb.content` 与 `ccb.services.mapgen` 中的精确函数名：

### 调色板与二十四格字符画布局

结构规整的房间最适合用“调色板 + ASCII 字符行（`rows`）”绘制。在 `main.lua` 启动期可使用 `ccb.services.mapgen.register_palette` 与 `ccb.services.mapgen.define`；若在有序静态数据文件（`*.data.lua`）中编写原生布局（含 `tile_edits` 预设辐射/砸毁/燃烧等操作），对应入口为 `ccb.content.define_mapgen_palette` 与 `ccb.content.define_mapgen`：

```lua
local ccb = require("ccb")
-- 在 main.lua 启动期（world_ready 之前）注册调色板：把单字符映射为地形、家具与战利品组
ccb.services.mapgen.register_palette {
    id = "cleanwater_bunker_palette",
    symbols = {
        ["#"] = "t_wall_metal", ["."] = "t_metal_floor", ["+"] = "t_door_metal_c",
        ["V"] = { terrain = "t_metal_floor", furniture = "f_cleanwater_purifier_valve" },
        ["S"] = { terrain = "t_metal_floor", furniture = "f_rack", item_group = "tools_electronics", item_group_chance = 90 },
    },
}
-- 在野外草地（field）地面层（z = 0）中央叠加绘制 8x5 金属泵房（primary = false 不覆盖原版草地底图）
ccb.services.mapgen.define {
    id = "cleanwater_field_pump_hut",
    terrain_ids = { "field" }, z_min = 0, z_max = 0,
    primary = false, offset_x = 8, offset_y = 9,
    palettes = { "cleanwater_bunker_palette" },
    rows = { "########", "#V....S#", "#......#", "#......#", "###+####" },
}
```

- **启动期约束与配额**：`register_palette` 与 `define` 只能在世界就绪前调用（配额可通过 `ccb.services.mapgen.limits()` 查询，上限各 4096 条，且 `offset_x + 行宽 <= 24`、`offset_y + 行高 <= 24`）。
- **`primary` 主从开关与钩子**：`primary = true`（默认）作为新自定义大地图格的主生成器；`primary = false` 则在原版地形生成完毕后叠加上去。`define` 还支持 `fill_terrain`（铺底地形）以及 `before_generate` / `after_generate` 回调。

### 脚本过程生成沙箱

当房间隔断、破损程度或连通朝向需要按相邻大地图地形（`ctx:north()` 等）和随机数动态推算时，使用 `ccb.services.mapgen.on_generate`（主生成）或 `on_postprocess`（后处理）挂载 `ScriptMapgenContext` 回调：

```lua
local ccb = require("ccb")
ccb.runtime.handler("build_cleanwater_outpost", function(payload)
    local ctx = payload and payload.context
    -- 仅在上下文有效时运行，并用确定性的 ctx:random_chance 控制 25% 出现率
    if not ctx or not ctx:valid() or not ctx:random_chance(1, 4) then return end
    -- 在 24x24 画布中央砌一圈金属舱室，并朝北侧开门
    for x = 7, 16 do
        for y = 7, 16 do
            local border = (x == 7 or x == 16 or y == 7 or y == 16)
            ctx:set_terrain_id(x, y, border and "t_wall_metal" or "t_metal_floor")
        end
    end
    ctx:set_terrain_id(11, 7, "t_door_metal_c")
    ctx:set_furniture_id(10, 10, "f_cleanwater_purifier_valve")
    ctx:place_item_group(12, 9, 14, 11, "tools_electronics", 85, "your_followers")
    -- 静态区域与 NPC 必须通过 queue_* 排队，待子地图事务提交成功后自动依次发布
    ctx:queue_zone(12, 9, 14, 11, "LOOT_UNSORTED", "your_followers", "净水站备件区", "")
    ctx:queue_npc(11, 12, "cleanwater_field_scout", "cleanwater_outpost_guard_01")
end, 1)
ccb.services.mapgen.on_postprocess("build_cleanwater_outpost", { terrain_ids = { "field" }, z_min = 0, z_max = 0 })
```

`ScriptMapgenContext` 的沙箱规则与能力分组：

- **严格子地图事务保护**：回调内**严禁调用普通 `ccb.services.*` 写入接口**；所有操作都记入子地图事务并受操作步数配额保护（可用 `ctx:operations_remaining()` 查询）。一旦脚本中途报错，已砌的墙壁、物品和排队的 NPC 都会**自动完整回滚**。随机分支必须用 `ctx:random_int(min, max)` 与 `ctx:random_chance(num, den)` 以保证种子可复现。
- **周边环境与单格读写**：`ctx:id()`、`ctx:zlevel()`、`ctx:get_rotation()`、`ctx:north()` / `east()` / `south()` / `west()` / `above()` / `below()` 查询当前及六向相邻 OMT；`terrain_at` / `furniture_at` / `trap_at` 读取当前格；`reset(ter_id)`、`set_terrain_id`、`set_furniture_id`、`set_trap_id`、`add_field` / `remove_field`、`make_rubble`、`fill_groundcover` 修改地表。
- **物件、终端、生物与排队发布**：支持 `place_item`、`place_item_group`、`set_item_faction`、`place_sealed_item`、`place_liquid`、`place_vending_machine`、`place_gas_pump`、`place_computer`（配合 `add_computer_option` / `set_computer_access_handler` / `add_computer_chat_topic`）、`place_sign`、`set_graffiti`、`place_monster`、`place_monster_group` 与 `place_corpse`。区域与 NPC 须通过 `queue_zone` 和 `queue_npc` 排队（各上限 128 条；`unique_id` 已存在时自动跳过防克隆）。

### 无损注入原版建筑与运行时补丁

想往原版商店、医院或据点里添置新货架、专属战利品和任务 NPC，**绝不需要复制整张原版地图文件**！除了在生成期挂 `on_postprocess` 外，更推荐用 `ccb.content.add_update_mapgen`（或 `add_nested_mapgen`）通过 `MapgenPatch` 编写增量补丁，并在运行时凭 `MapgenUpdateToken` 安全落盘：

```lua
local ccb = require("ccb")
-- 加载期预注册可复用的无损增量补丁（layout 即为 MapgenPatch 实例）
ccb.content.add_update_mapgen {
    id = "cleanwater_upgrade_relay_room",
    build = function(layout)
        layout:keep_orientation()       -- 保持目标大地图格原有的旋转朝向
        layout:preserve_tile_contents() -- 铺设新地板时保留格上原有的家具、陷阱与物品
        layout:terrain({ 9, 14 }, { 9, 14 }, "t_metal_floor")
        layout:furniture(11, 11, "f_cleanwater_purifier_valve")
        layout:place_item_group("tools_electronics", { 12, 13 }, 11, { chance = 100 })
        layout:spawn_npc("cleanwater_field_scout", 10, 12, { unique_id = "relay_chief_01" })
    end,
}
```

进入存档后，解析出目标大地图格的 `OvermapTileToken` 与补丁的 `MapgenUpdateToken`，即可走严格事务提交：

```lua
local ccb = require("ccb")
local function apply_relay_upgrade(target_abs_omt)
    local omt_res = ccb.services.overmap.tile_token(target_abs_omt)
    local upd_res = ccb.services.mapgen.update_token(
        ccb.services.types.id("update_mapgen", "cleanwater_upgrade_relay_room")
    )
    if not omt_res.ok or not upd_res.ok then return false end
    -- apply 会先做碰撞预检，失败自动回滚，仅当 state == "committed" 时 ok 为 true
    local tx = ccb.services.mapgen.apply(omt_res.value, upd_res.value)
    return tx.ok and tx.value.state == "committed"
end
```

`MapgenPatch` 常用方法与三种运行时执行路径对比：

- **`MapgenPatch` 构建方法**（坐标 `x, y` 均支持单整数 `0..23` 或闭区间 `{ 起, 止 }`）：`keep_orientation()`、`preserve_tile_contents()` vs `erase_before_terrain()`、`clear_items(x1, y1, x2, y2)`、`terrain(x, y, id_or_weighted)`、`furniture(x, y, id_or_weighted)`、`place_item_group(group, x, y, opts?)`、`set_faction_owner(faction, x, y)`、`spawn_monster`、`spawn_group`、`spawn_npc`、`remove_npc(tpl, unique_id)`，以及嵌套盖章 `stamp_named(nested_id, x, y, z?)` 与 `stamp(other_patch, x, y, opts?)`。
- **`mapgen.apply(omt_tok, upd_tok, opts?)`**：只接受已注册的 `MapgenUpdateToken`，具备**严格碰撞预检与事务回滚**（失败返回 `'rejected' | 'rolled_back' | 'rollback_failed'`），适合正式据点升级。
- **`mapgen.run_update(omt_tok, upd_or_patch, opts?)`**：既接受 `MapgenUpdateToken`，也接受运行时用 `ccb.services.mapgen.patch()` 现场拼装的临时 `MapgenPatch`，还可通过 `opts = { mission = ... }` 绑定活跃任务目标，但**不提供外部副作用回滚**。
- **`mapgen.schedule_update(omt_tok, upd_tok, delay, key?)`**：排入定时事件队列，在正数 `TimeDuration` 延迟到期后（加 1 秒原生事件偏移）自动完成远方或脚下建筑的延时改造。

---

## 相关教程与 API 字典

- **进阶教程推荐**：
  - [运行时脚本与服务调用](scripting-and-services.md)：掌握读写阶段边界、代数句柄与 `CcbResult` 错误处理模式。
  - [编写对话树与地图生成](dialogue-and-mapgen.md)：把 NPC 对话动作 `act.update_map` 与本章的 `add_update_mapgen` 串联成剧情基地升级。
  - [大地图、区域与天气环境](overmap-zones-and-weather.md)：学习 `ccb.services.overmap` 搜索选址、`OvermapSpecial` 特殊地点放置与战利品分区管理。
  - [怪物、掉落表与大地图尸潮](monsters-loot-and-hordes.md)：定制建筑内驻守的 `MonsterGroup`、搜刮用的 `ItemGroup` 以及周边尸潮联动。
  - [合成配方与建筑施工](recipes-and-construction.md)：用 `ccb.content.Construction` 让玩家在游戏内亲手建造本章定义的自定义地形与家具。
  - [载具改装与轨道空间](vehicles-and-space.md)：深入载具生成、部件控制与空间辐射计算。
- **API 参考字典分册**：
  - [世界、地图与载具服务](../api/lua/v1/reference/services-world.md#ccbcoordsapi)：查阅 `ccb.services.coords`、`map`、`world`、`relocation`、`mapgen` 与 `overmap` 完整函数卡片。
  - [内容构建字典](../api/lua/v1/reference/content.md#terraindefinition)：查阅 `TerrainDefinition`、`FurnitureDefinition`、`TrapDefinition`、`FieldTypeDefinition`、`ScriptMapgenContext` 与 `MapgenPatch` 全部参数。
  - [常用接口速查表](../api/lua/v1/cheatsheet.md)。
