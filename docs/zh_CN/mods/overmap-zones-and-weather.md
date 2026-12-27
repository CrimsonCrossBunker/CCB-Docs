---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: mods.overmap-zones-and-weather
title: 大地图、功能区与天气气候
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
- src/scripting/lua_platform/weather/weather_forecast.cpp
- src/scripting/lua_platform/zones/zone_create.cpp
source_symbols:
- CcbOvermapApi
- CcbZonesApi
- CcbWeatherApi
- WeatherType
source_queries: []
source_fingerprint: fc692aec661a51c758e5d6b4d6c4f48cf2eafa68f83262788336a00a4639066e
authority: source-and-tests
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 33a4a5f8bf7f098331a31b4a7e7d3d4c6a56729fba18e74da9430e90c80944d5
prerequisites:
- mods.local-map-and-mapgen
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/mods/overmap-zones-and-weather/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/mods/overmap-zones-and-weather/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/mods/overmap-zones-and-weather/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/mods/overmap-zones-and-weather/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua
- path: src/scripting/lua_platform/weather/weather_forecast.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/weather/weather_forecast.cpp
- path: src/scripting/lua_platform/zones/zone_create.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/zones/zone_create.cpp
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28mods.overmap-zones-and-weather%29%3A+&body=Document+ID%3A+mods.overmap-zones-and-weather%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# 大地图、功能区与天气气候

在《大灾变：净化协议》中，玩家脚下 `24×24` 格的战术房间只是世界的一粒像素。决定城市与荒野如何铺展、据点同伴去哪块田耕作分拣物资、以及天空何时降下酸雨或传送门风暴的，是三套跨越宏观与微观的引擎子系统：**大地图**、**活动与派系功能区**以及**天气气候**。

动手编写代码前，先理清这三套系统在引擎中的运转边界与安全契约：

1. **加载期注册与运行期服务分离**：新的大地图地形、跨层特殊建筑、区域生态配置（`ccb.content.OvermapTerrain`、`OvermapSpecial`、`CityBuilding`、`OvermapLocation`、`RegionSettings`）以及自定义天气类型（`ccb.content.WeatherType`、`WeatherGenerator`），都在游戏启动加载 Mod 时通过 `ccb.content` 声明。引擎会在全局终结阶段统一校验所有地形引用、层数与概率区间；一旦某处配置非法，整笔内容事务会自动回滚，不会污染世界数据。进入游戏（`world_ready`）之后，则由 `ccb.services.overmap`、`ccb.services.zones` 与 `ccb.services.weather` 负责动态查询与修改。
2. **严格的坐标尺度隔离**：CCB 不会让你拿普通 `{ x, y, z }` 裸表去猜它是地图方格还是大地图格。`ccb.services.overmap` 的所有接口**只接受绝对大地图地形坐标**（`abs_omt`，每格对应地面 `24×24` 个 `ms` 地图方格，Z 轴覆盖 `-10..+10` 共 21 层）；而 `ccb.services.zones` 与天气采样则使用地图方格坐标（全局功能区用 `abs_ms`，随身个人功能区用 `rel_ms`）。传错坐标尺度会直接触发参数校验报错。
3. **带代数的令牌与乐观并发写入**：大地图单格编辑采用 `OvermapTileToken` 搭配快照版本号 `expected_revision`（Compare-And-Swap 乐观并发校验），防止多个脚本在同一回合互相覆盖地形或玩家备注；功能区管理则通过 `ZoneToken` 绑定当前世界与运行时世代，读档或功能区被删除后 `:is_valid()` 会立即返回 `false`。
4. **明确的物理与时间单位**：天气时长使用游戏回合（`turns`，1 回合 = 1 秒）或 `TimeDuration`，温度底层以开尔文（`K`）为单位并同时在快照中提供摄氏度（`temperature_c`），风速单位为英里每小时（`mph`），降水量单位为毫米每小时（`mm/h`）。

编写本章功能时，建议将 [内容定义字典](../api/lua/v1/reference/content.md) 与 [世界、地图与载具服务字典](../api/lua/v1/reference/services-world.md) 留在手边随时查阅完整签名。

---

## 注册大地图地形与地标

大地图（Overmap）决定了世界生成时每一块 `24×24` 方格区域长什么样、能不能通行、刷多少怪物，以及道路和地铁如何把城市串联起来。

### 大地图地形与选址归类

每一种大地图格子的外观、视野遮挡、刷怪密度与进出回调都由大地图地形定义；而“哪些地形算作荒野空地、哪些算作森林或水岸”则由 `OvermapLocation` 选址集合统一归类，供后续特殊建筑挑选落脚点。

你可以在 `main.lua` 中使用 `ccb.content.OvermapTerrain` 与 `ccb.content.OvermapLocation` 注册地形和选址标签，并在角色踏入该大地图格时触发命名回调：

```lua
local ccb = require("ccb")
local content = ccb.content

-- 注册角色踏入该大地图格时的提示回调
ccb.runtime.handler("my_mod_enter_relay", function()
    ccb.services.messages.add("便携电台捕捉到了微弱的净水信标载波。", "info")
end)

-- 定义新的大地图地形；name 必须用单数文本 text()，严禁传 plural_text
content.add(content.OvermapTerrain {
    id = "cleanwater_relay_tower",
    name = content.text("净水中继塔"),
    symbol = "T",
    color = "c_cyan",
    see_cost = "low",          -- 低视野遮挡，方便远距离发现
    travel_cost = "road",      -- 按道路级通行成本参与大地图寻路
    monster_density = 2,       -- 较低的初始静态怪群密度
    flags = { "NO_ROTATE" },   -- 固定朝向，不自动生成东南西北四个旋转变体
    on_entry = "my_mod_enter_relay",
})
```

接着把新地形连同开阔野地归入自定义的 `OvermapLocation` 选址集合，供特殊建筑或任务目标检索：

```lua
local content = require("ccb").content

-- 只要目标格属于列表中的任一地形 ID，即满足 cleanwater_relay_sites 选址条件
content.add(content.OvermapLocation {
    id = "cleanwater_relay_sites",
    terrains = { "field", "cleanwater_relay_tower" },
})
```

如果你在开启了 `ordered_data_files = true` 的 `*.data.lua` 有序数据文件中批量编写大地图地形，也可以直接调用 `ccb.content.define_overmap_terrain(options)`（支持内联 `mapgen`、`directional_mapgen`、`spawns`、`copy_from` 与 `abstract` 模板），或用 `ccb.content.patch_overmap_terrain(options)` 批量修改一组既有地形的外观与视野属性。

配置大地图地形与选址归类时的核心字段和边界规则如下：

- **`OvermapTerrain` 常用选项**：
    - `id`（`string`，必填）：稳定的大地图地形 ID。若未加 `"NO_ROTATE"` 等非旋转标志，引擎在部分场景下会按方向派生后缀（如 `_north`）。
    - `name`（`string | LocalizedText`）：玩家打开大地图看到的名称，默认回退为 `id`。**注意**：此处严禁传入 `plural_text`，否则加载期直接报错拒绝。
    - `symbol` 与 `color`（`string`）：大地图字符模式与图块回退使用的单字符符号及原生颜色名（如 `"c_cyan"`、`"c_green"`）。
    - `see_cost` 与 `travel_cost`（`string`）：原生大地图视线遮挡枚举（如 `"none"`、`"low"`、`"medium"`、`"high"`、`"opaque"`）和自动寻路通行开销枚举（如 `"road"`、`"field"`、`"forest"`、`"impassable"`）。
    - `vision_levels`（`string`，默认 `"default"`）：关联 `content.OvermapVision` 定义的远近渐进侦察外观（从模糊轮廓到看清细节）。
    - `on_entry` / `on_exit`（`string`，可选）：角色进入或离开该大地图格时触发的 `ccb.runtime.handler` 名称。
    - `monster_density`（`integer`，可选）与 `flags`（`string[]`，可选）：控制该地形的怪群密度及线性道路（`"LINEAR"`）、允许旋转（`"SHOULD_ROTATE"`）、河道水体（`"RIVER"`）等行为标记。
- **`patch_overmap_terrain` 易错提醒**：在 `.data.lua` 中使用 `patch_overmap_terrain` 继承 `copy_from` 修改地形时，如果省略了 `uniform_terrain` 字段，原生继承规则会**清空**父模板的统一填充地形，需要保留时请显式填写。
- **`OvermapLocation` 与配套构建器**：
    - `content.OvermapLocation { id = ..., terrains = {...}, flags = {...} }` 还支持链式调用 `:terrain(terrain_type_id)` 与 `:terrain_flag(flag)`，只要地形匹配任一 ID 或任一标志即视为合法落点。
    - 需要自定义土地利用编码或道路铺设规则时，还可搭配 `content.OvermapLandUseCode`、`content.OvermapVision` 与 `content.OvermapConnection`。

### 多格跨层特殊地点与城市建筑

单个大地图格装不下大型研究所、地下两层掩体或带专用引道的雷达站。`ccb.content.OvermapSpecial` 用于把多个相对坐标 `(dx, dy, dz)` 上的大地图地形拼成一座完整的多格跨层地标，而 `ccb.content.CityBuilding` 则是专供城市街区池抽取的固定布局建筑别名（在 `.data.lua` 有序文件中分别对应 `define_fixed_overmap_special`、`define_mutable_overmap_special` 与 `define_city_building`）。

下面的例子定义了一座占地上地下两层、自动向邻近公路延伸土路连接线的野外净水掩体，以及一栋投放到城市商业区的净水服务站：

```lua
local content = require("ccb").content

-- 定义跨 Z=0 地面与 Z=-1 地下的双层野外特殊地点，并自动接出一条土路引道
content.add(content.OvermapSpecial {
    id = "Cleanwater_Field_Bunker",
    terrains = {
        { point = { 0, 0, 0 }, terrain = "cleanwater_relay_tower", locations = { "field" } },
        { point = { 0, 0, -1 }, terrain = "bunker_basement", locations = { "subterranean_empty" } },
    },
    connections = {
        { point = { 0, -1, 0 }, from = { 0, 0, 0 }, connection = "local_road" },
    },
    city_distance = { 6, 30 }, -- 距离最近城市边缘至少 6 格、至多 30 格
    city_size = { 2, 16 },     -- 仅在规模 2..16 的城市周边生成
    occurrences = { 1, 2 },    -- 每块 180×180 大地图扇区出现 1..2 座
    rotate = true,             -- 允许整座建筑连同引道一起随机四向旋转
    flags = { "SAFE_AT_WORLDGEN" },
})
```

如果要定义投放到城市街道商店池中的单栋建筑，则改用 `ccb.content.CityBuilding`：

```lua
local content = require("ccb").content

-- 定义供城市商店池按权重抽取的单格城市建筑
content.add(content.CityBuilding {
    id = "city_cleanwater_kiosk",
    terrains = { { point = { 0, 0, 0 }, terrain = "cleanwater_kiosk" } },
    locations = { "land" },
    flags = { "CLASSIC" },
})
```

如果你只想给原版已有的特殊地点追加自定义标志（例如把原版避难所标为免受某类袭击），无需复制整座建筑定义，直接调用 `ccb.content.extend_overmap_special_flags("evac_center", { "MY_MOD_SAFE_HAVEN" })` 即可。

`OvermapSpecial` 与 `CityBuilding` 的关键配置字段如下：

| 字段 | 类型与默认值 | 作用与校验规则 |
| :--- | :--- | :--- |
| `terrains` | `OvermapSpecialTerrainOptions[]` | 固定布局的相对大地图格数组。每项含三元数组 `point = { dx, dy, dz }`、`terrain`（留空表示仅占位校验选址而不改地形）、单格覆盖的 `locations`、可选据点归属 `camp` / `camp_name` 及 `flags`。 |
| `connections` | `OvermapSpecialConnectionOptions[]` | 自动铺设道路、地铁或下水道连接线。`point` 为接出点相对坐标，`from` 为建筑内起点，`connection` 为既有连接类型 ID（如 `"local_road"`、`"subway_tunnel"`），`existing = true` 时要求目标点本身已有路网。 |
| `locations` | `string[]`（可选） | 所有未单独指定 `locations` 的组成格默认采用的 `OvermapLocation` ID 列表。 |
| `city_distance` | `[min, max]`（可选） | 距离城市边缘的最小与最大大地图格距离（闭区间，仅野外特殊地点生效）。 |
| `city_size` | `[min, max]`（可选） | 允许关联的城市尺寸闭区间 `[min, max]`。 |
| `occurrences` | `[min, max]` | 默认按每块大地图扇区生成次数计；若 `flags` 含有 `"GLOBALLY_UNIQUE"` 或百分比标志，则按全局唯一或概率语义结算。 |
| `rotate` | `boolean`（默认 `true`） | 是否允许随机四向旋转。若内部使用了固定朝向且带方向后缀（如 `_north`）的地形，或形状必须严格朝北，请显式观察旋转对齐或设为 `false`。 |
| `priority` | `integer`（默认 `0`） | 大地图扇区排布优先级，数值越大越先抢占落点。 |
| `condition_handler` / `on_place` | `string`（可选） | 绑定 `ccb.runtime.handler` 注册的自定义放置条件判定函数与成功落位后的通知回调。 |

### 区域生成配置与生态覆写

做完城市建筑或新气候后，怎样让世界生成器真的把那栋建筑塞进城市商业街、或者改变整个地区的森林河流与默认天气？答案是 `ccb.content.RegionSettingsCity` 与 `ccb.content.RegionSettings`。

通过 `extends = "default"` 克隆原版区域配置，再用增量字段（如 `add_shops`）打补丁，可以在不破坏原版建筑池的前提下把你的新内容混入世界生成：

```lua
local ccb = require("ccb")
local content = ccb.content

-- 基于原版城市配置派生新城市模板，往商店池追加净水服务站（权重 150）
content.add(content.RegionSettingsCity {
    id = "cleanwater_city_profile",
    extends = "default",
    add_shops = {
        { "city_cleanwater_kiosk", 150 },
    },
})

-- 基于原版区域配置微调宏观生态：换用新城市模板，关闭高速公路并绑定天气生成器
content.add(content.RegionSettings {
    id = "cleanwater_region",
    extends = "default",
    cities = "cleanwater_city_profile",
    highways = false,          -- 传 false 可显式关停从父区域继承的高速路网
    place_swamps = true,       -- 保留沼泽生态
    max_urbanity = 6,          -- 限制最大城市化稠密度（原版默认 8）
})
```

编写区域与维度生态覆写时需注意以下要点：

- **增量追加 vs 整表替换**：在 `RegionSettingsCity` 中，`add_houses`、`add_shops`、`add_parks` 只会在继承池里追加或重设同名建筑权重；而 `houses`、`shops`、`parks` 会**彻底清空并替换**原版建筑池（适合太空殖民地或荒漠全转换 Mod）。
- **21 层默认大地图地层 `default_oter`**：如果你要彻底重做星球或维度地貌，传入 `default_oter` 时**必须提供恰好 21 个大地图地形 ID**，严格按**从最高空（`z = +10`）到最深地底（`z = -10`）**的顺序排列（例如前 10 层填 `"open_air"`，第 11 层地面填 `"field"`，下方填岩石或冰川）。
- **关闭继承地貌与连接开关**：`forests`、`forest_trails`、`rivers`、`lakes`、`ocean`、`highways`、`ravines` 均支持传入子配置 ID 字符串（分别由 `RegionSettingsForest`、`RegionSettingsRiver`、`RegionSettingsLake` 等构建）或直接传 `false` 彻底禁用该地貌；`place_roads`（默认 `true`）、`place_railroads`（默认 `false`）、`place_specials`（默认 `true`）控制路网和特殊地点总开关。
- **应用到原版或自定义维度**：若想直接覆盖原版默认区域，可将 `id` 设为 `"default"` 并调用 `content.replace(...)`；若为独立异界维度配置地貌，则搭配 `content.DimensionRegionLayout`（`uniform_region = "cleanwater_region"`）与 `content.Dimension` 使用。

---

## 运行时大地图查询与标记

进入游戏世界后，`ccb.services.overmap` 允许你在任务、电台道具、侦察无人机或据点事件中安全地换算坐标、揭露战争迷雾、修改大地图格状态与玩家备注，以及检索最近的城市和特殊地标。

### 坐标系换算与视野揭露

角色和载具的快照位置通常处于绝对地图方格尺度（`abs_ms`）。在传给 `ccb.services.overmap` 之前，必须先用坐标对象的 `:project_to("omt")` 方法（或 `ccb.services.coords.project_to(pos, "omt")`）投影为绝对大地图格坐标（`abs_omt`）：

```lua
local ccb = require("ccb")
local services = ccb.services

-- 从主角当前所在的地图方格 (abs_ms) 投影到绝对大地图格 (abs_omt)
local avatar = services.handles.avatar()
if avatar:is_valid() then
    local snap = services.creatures.snapshot(avatar)
    if snap.ok then
        local center_omt = snap.value.position:project_to("omt")
        -- 揭露主角周围方形半径 5 格内已存在的大地图格（最大半径 30）
        local rev = services.overmap.reveal(center_omt, 5)
        if rev.ok then
            -- rev.value.changed 记录本次实际提升视野等级的大地图格数量
            local target_omt = center_omt + services.coords.tripoint_rel_omt(12, 0, 0)
            -- 沿路网揭露通往东侧 12 格目标点的路线（每节点视野半径 1，false 允许走野地绕行但避开河流）
            services.overmap.reveal_route(center_omt, target_omt, 1, false)
        end
    end
end
```

坐标转换与大地图揭露的三个核心接口区别如下：

- **双向尺度投影**：
    - `abs_ms_pos:project_to("omt")`：将地图方格坐标向下取整投影到所属的 `abs_omt` 大地图格；`abs_ms_pos:project_remain("omt")` 则取该方格在 `24×24` 大地图格内部的余数偏移。
    - `abs_omt_pos:project_to("ms")`：将该大地图格还原为其左上角起点的 `abs_ms` 绝对地图方格坐标；也可用 `services.coords.tripoint_abs_omt(x, y, z)` 与 `tripoint_rel_omt(dx, dy, dz)` 直接构造坐标与相对偏移。
- `overmap.reveal(center, radius)`：安全受限揭露。`radius` 取值 `0..30`（方形范围），**只揭露缓冲区中已存在的大地图格**（`existing_only = true`），绝不会在后台悄悄触发新扇区地图生成，返回 `CcbResult<CcbOvermapRevealResult>`（含 `scanned`、`existing`、`changed`、`vision`）。
- `overmap.reveal_native(center, radius)`：原生圆形距离（`CIRCLEDIST`）揭露，`radius` 取值 `0..36`。当边缘跨入尚未生成的大地图扇区时，**会惰性创建并生成新大地图**，返回布尔值表示是否至少改变了一格视野。
- `overmap.reveal_route(start_abs_omt, end_abs_omt, radius, road_only)`：模拟“拿到一张路线图”的效果，在同一 Z 层寻找连接起点和终点的路径并揭露沿途 `0..30` 半径的大地图格；`road_only = true` 时严格限制在起点路网内，找不到通路时返回 `false`。可通过 `overmap.limits()` 查询当前运行时的全部半径与分页上限。

### 令牌化读写地形与玩家地图备注

大地图上的玩家手写备注（黄字标记）、危险警示圈半径、已探索勾选状态以及大地图地形本身，都通过“拿令牌 → 读快照与版本号 → 带期望版本号提交修改”的三步流程操作：

```lua
local services = require("ccb").services

-- 获取指定绝对大地图格的世代绑定令牌；扇区已存在时才基于 snap.revision 提交编辑
local tok_res = services.overmap.tile_token(services.coords.tripoint_abs_omt(10, 15, 0))
if tok_res.ok and tok_res.value:is_valid() then
    local snap_res = services.overmap.snapshot(tok_res.value)
    if snap_res.ok and snap_res.value.exists then
        local full_vision = services.enums.value("OmVisionLevel", "full")
        -- 传入 snap.revision 做乐观并发校验，一次性写入视野、备注与 3 格危险规避圈
        local edit_res = services.overmap.edit(tok_res.value, snap_res.value.revision, {
            set_seen = full_vision,
            set_explored = true,
            set_note = { value = "污染水源：高浓度酸液，勿近！" },
            set_note_danger = { dangerous = true, radius = 3 },
        })
        if edit_res.ok and edit_res.value.changed then
            services.messages.add("已在大地图标出污染警示区。", "warning")
        end
    end
end
```

读写 `CcbOvermapTileSnapshot` 与提交 `CcbOvermapTileChanges` 时的字段细则如下：

- **快照核心只读字段（`overmap.snapshot(token)`）**：
    - `exists`（`boolean`）：该大地图格所在的扇区是否已生成加载。若为 `false`，仅包含 `position`、`epoch` 与 `revision`，其余地形字段均为 `nil`。
    - `revision`（`integer`）：单格递增修订号，传给 `overmap.edit` 的第二个参数 `expected_revision`；若中间已被其他逻辑改过，`edit` 会安全拒绝，避免脏写。
    - `terrain`（`GameId<overmap_terrain>`）、`terrain_type`（去除了方向连接后缀的基础类型字符串）、`name`、`visible_name`、`rotation`、`generated`（局部 `24×24` 战术地图是否已实际实例化）。
    - `vision`（`GameEnum<OmVisionLevel>`，枚举值依次为 `"unseen"`、`"vague"`、`"outlines"`、`"details"`、`"full"`）、`seen`（`boolean`）、`explored`（`boolean`）。
    - `note`（`string | nil`）、`note_dangerous`（`boolean`）、`note_danger_radius`（`integer`，未标危险时为 `-1`，标危险时自动寻路会绕开该半径）、`extra`、`has_camp`、`has_vehicle`。
- **单格修改表（`CcbOvermapTileChanges`）**：
    - `set_terrain`：传入 `services.types.id("overmap_terrain", "...")` 替换大地图地形。
    - `set_seen`：传入 `services.enums.value("OmVisionLevel", "...")` 修改侦察精细度；`set_explored` 传布尔值切换“已搜刮探索”标记。
    - `set_note`：**二选一互斥结构**——写备注传 `{ value = "文本" }`，删备注必须传 `{ clear = true }`（不能同时填两个键）。
    - `set_note_danger`：必须同时提供两个键 `{ dangerous = boolean, radius = integer }`，其中 `radius` 范围为 `0..100`。

### 搜索最近特殊地点与城市

想做一张“指向最近未探索净水掩体的藏宝图”，或者判断角色是否正站在城市与派系营地附近，`ccb.services.overmap` 提供了两类搜索工具：**只扫已存在缓冲区的分页快照搜索**（`closest`、`search`、`random`、`closest_city`），以及**与原生任务同款、支持现场按需补刷特殊地点的目标定位器**（`find_target`）。

```lua
local ccb = require("ccb")
local services = ccb.services

local origin_omt = services.coords.tripoint_abs_omt(0, 0, 0)

-- 1. 查询最近的一座玩家已发现城市（known = true；传 false 则包含未见过的城市）
local city_res = services.overmap.closest_city(origin_omt, true)
if city_res.ok and city_res.value ~= nil then
    services.messages.add("最近已知城镇方向已锁定。", "info")
end

-- 2. 按任务选址规则寻找未揭露的特殊地点；务必要把 fallback_to_origin 设为 false！
local bunker_omt = services.overmap.find_target(origin_omt, "cleanwater_relay_tower", {
    special = services.types.id("overmap_special", "Cleanwater_Field_Bunker"),
    unseen_only = true,
    create_special = true,      -- 若周边尚未刷出该特殊地点，允许在可写回调中现场补放一座
    fallback_to_origin = false, -- 关键：设为 false 时找不到返回 nil，避免静默退回起点！
})
if bunker_omt ~= nil then
    services.overmap.reveal(bunker_omt, 1)
end
```

使用大地图搜索与位置判定函数时，请对照下表区分适用场景与默认陷阱：

| 函数 | 返回类型 | 核心用途与高频注意事项 |
| :--- | :--- | :--- |
| `overmap.search(origin, options?)` | 分页表 `table` | 在已加载大地图中按 `types`、`exclude_types`、`special`、`minimum_radius`、`radius`、`radius_z`、`seen`、`explored`、`offset`、`limit` 批量检索匹配的 `CcbOvermapTileSnapshot`。 |
| `overmap.closest(origin, options?)` | `CcbResult` | 返回满足 `CcbOvermapSearchOptions` 的最近单格快照（找不到时 `value` 为 `nil`）；随机抽取一格用 `overmap.random(origin, options?)`。 |
| `overmap.closest_city(origin, known?)` | `CcbResult` | 查询最近城市快照，`known` 默认为 `false`（不限是否见过）。 |
| `overmap.find_target(origin, selector, options?)` | `TripointCoord \| nil` | 原生任务目标查找器。**最大易错点**：`options.fallback_to_origin` **默认为 `true`**（没找到时原样返回 `origin` 起点）！凡是需要区分“找到了”和“没找到”的逻辑，**必须显式传 `fallback_to_origin = false`**。 |
| `overmap.matches(pos, selector, match?)` | `boolean` | 按指定 `OtMatchType` 枚举（默认 `"type"`）测试单格地形是否匹配，另有忽略方向连接后缀的 `matches_terrain(pos, terrain_id)`。 |
| `overmap.matches_location(pos, loc_id)` | `boolean` | 判断该格是否属于某个 `OvermapLocation`（或特殊串 `"FACTION_CAMP_ANY"` / `"FACTION_CAMP_START"`）；检测周边 `0..30` 格方形范围用 `matches_location_near(origin, loc_id, radius)`。 |
| `overmap.is_in_city(pos)` / `is_safe(pos)` | `boolean` | 分别判定该大地图格是否处于城市边界内、以及格上所有怪群是否处于安全状态；营地判定另有 `is_camp(pos, include_legacy?)` 与 `is_camp_start(pos)`。 |

---

## 活动与派系功能区管理

玩家按 `Y` 键划定的物资分拣区、农田耕作区、建筑蓝图区和禁止自动拾取区，是驱动主角批量整理基地与同伴 NPC 自动化劳作的指挥棒。通过 `ccb.content.ZoneType` 与 `ccb.services.zones`，你可以在脚本中注册自定义功能区类别，或直接为据点和随身背包动态划定、移动、启停与清理各类功能区。

### 创建物资分拣与农耕建造功能区

在 CCB 中，每一个功能区都带有明确的存储与坐标归属类别（`kind`），决定了它的坐标如何解释以及能否被脚本修改：

- **`"global"`（全局/派系固定功能区）**：锚定在世界绝对地图方格（`abs_ms`）上，适合基地的物资分类存放区（如 `"LOOT_FOOD"`、`"LOOT_UNSORTED"`、`"LOOT_TOOLS"`）、农田地块（`"FARM_PLOT"`）、建造拆解区（`"CONSTRUCTION_BLUEPRINT"`）或机修出料区（`"VEHICLE_SERVICE_OUTPUT"`）。
- **`"personal"`（角色随身相对功能区）**：始终跟随主角移动，创建和改位置时**必须传入相对地图方格偏移坐标**（`rel_ms`，以主角脚下为 `(0, 0, 0)`），非常适合划定随身周边的禁捡区（`"NO_AUTO_PICKUP"`、`"NO_NPC_PICKUP"`）。
- **`"vehicle"`（车载功能区只读视图）**：绑定在载具蓝图零件上的车载分区。它们**只能**通过 `zones.list` / `zones.at` 读取当前已加载地图上的投影视图，**不能**通过 `zones.create` 创建，也不能调用改名、移动、启停或删除接口（强行修改会返回 `ok = false` 且 `error.code == "unsupported_vehicle_mutation"`）。

> [!IMPORTANT]
> 在 Lua 语法中，`end` 是保留关键字！给 `zones.create` 构造配置表时，终点坐标字段**必须写成 `["end"] = ...`**；读取快照或令牌上的终点坐标时，同样**必须写成 `snap["end"]` 或 `token["end"]`**，直接写 `.end` 会引发 Lua 语法解析错误。

下面演示如何以主角当前位置为基准，分别创建一块 `5×5` 的基地全局农耕功能区和一个覆盖身边 `1` 格的随身禁止自动拾取区：

```lua
local services = require("ccb").services

local snap = services.creatures.snapshot(services.handles.avatar())
if snap.ok then
    local c = snap.value.position
    -- 全局农耕区：kind = "global" 必须使用 abs_ms 绝对地图方格坐标，注意 ["end"] 写法！
    local farm_res = services.zones.create({
        name = "东侧净水试验田",
        type = services.types.id("zone", "FARM_PLOT"),
        faction = services.types.id("faction", "your_followers"),
        start = c + services.coords.tripoint_rel_ms(2, -2, 0),
        ["end"] = c + services.coords.tripoint_rel_ms(6, 2, 0),
        kind = "global",
        enabled = true,
    })
    if farm_res.ok then
        services.messages.add("东侧农耕试验田已划定。", "good")
    end
end
```

若要创建始终跟随主角移动的随身禁捡圈，则把 `kind` 设为 `"personal"` 并改传 `rel_ms` 相对偏移坐标：

```lua
local services = require("ccb").services

-- 随身禁捡区：kind = "personal" 必须使用相对主角脚下 (0,0,0) 的 rel_ms 偏移坐标
local nopick_res = services.zones.create({
    name = "脚下免拾取圈",
    type = services.types.id("zone", "NO_AUTO_PICKUP"),
    start = services.coords.tripoint_rel_ms(-1, -1, 0),
    ["end"] = services.coords.tripoint_rel_ms(1, 1, 0),
    kind = "personal",
})
```

如果你需要为自己的 Mod 自动化脚本新增专属的功能区类型，可在加载期调用 `ccb.content.add(ccb.content.ZoneType { id = "MY_MOD_PURIFIER_INPUT", name = ccb.content.text("净水原料投放区"), description = ccb.content.text("供营地同伴自动搬运待过滤原水。") })`（`name` 与 `description` 同样只接受单数文本），运行期还可用 `services.zones.types({ query = "LOOT" })` 或 `services.zones.type(zone_id)` 检索系统中已注册的全部功能区类型目录。

### 查询、缩放、启停与删除功能区

`zones.create`、`zones.list` 与 `zones.at` 返回的每一条 `CcbZoneSnapshot` 都携带一枚世代安全的 `ZoneToken`（位于 `zone.token`）。后续对该功能区做范围检测、扩建缩放、改名、临时停用或彻底删除，全部以这枚 `ZoneToken` 作为唯一身份凭证：

```lua
local ccb = require("ccb")
local services = ccb.services

-- 列出当前世界中的所有全局功能区（可按 faction、type、kind 或名称关键字 query 过滤）
local page_res = services.zones.list({ kind = "global", limit = 32 })
if page_res.ok then
    for _, z in ipairs(page_res.value.items) do
        -- 操作前先校验 ZoneToken 仍然有效且不是只读的车载功能区
        if z.token:is_valid() and not z.vehicle and z.name == "东侧净水试验田" then
            -- 将矩形终点向东南方向扩建 2 格（set_position 使用位置参数 start, finish）
            local new_end = z["end"] + services.coords.tripoint_rel_ms(2, 2, 0)
            services.zones.set_position(z.token, z.start, new_end)
            -- 冬季休耕时可先关停该功能区而不必删除；若要彻底移除则调 zones.remove(z.token)
            local toggle_res = services.zones.set_enabled(z.token, false)
            if toggle_res.ok and toggle_res.value.changed then
                services.messages.add("已扩建并暂停东侧试验田排班。", "info")
            end
        end
    end
end
```

`ccb.services.zones` 全部运行时方法与坐标往返规则汇总如下：

- **查询与点位包含测试**：
    - `zones.list(options?)`：分页列出功能区（`options` 支持 `offset`、`limit`、`query`、`faction`、`type`、`kind`），返回 `CcbResult<CcbZoneListPage>`。
    - `zones.at(position, options?)`：查询覆盖指定 `abs_ms` 地图方格的所有功能区。
    - `zones.get(token)`：凭 `ZoneToken` 重新拉取最新 `CcbZoneSnapshot`（含 `center`、`invert`、`enabled`、`temporarily_disabled`、`displayed`、`options` 配置描述页）。
    - `zones.contains(token, position)`：判断某个 `abs_ms` 方格是否落在该功能区生效范围内（自动考虑 `invert` 反转规则），返回 `CcbResult<boolean>`。
- **修改与删除（均拒绝车载 `vehicle` 令牌）**：
    - `zones.set_position(token, start, finish)`：调整功能区的对角线边界。**特别注意个人功能区的坐标往返**：当 `z.personal == true` 时，`z.start` 与 `z["end"]` 是换算到当前主角脚下的**绝对视图坐标**，不能直接传回 `set_position`！修改个人功能区尺寸时，**必须读取 `z.relative_start` 与 `z.relative_end`**（或重新构造 `rel_ms` 偏移）传入 `set_position`。
    - `zones.rename(token, name)`：重命名功能区，返回 `CcbResult<CcbZoneMutationResult>`（含 `changed` 与更新后的 `zone` 快照）。
    - `zones.set_enabled(token, enabled)` 与 `zones.set_temporary_disabled(token, disabled)`：分别切换玩家持久启用开关与引擎本轮活动临时挂起标记（如某区域无可搬运物资时被临时跳过）。
    - `zones.remove(token)`：彻底删除功能区，返回 `CcbResult<CcbZoneRemoveResult>`；删除后原 `ZoneToken:is_valid()` 即变为 `false`。

---

## 自定义天气与气候控制

天气不仅改变屏幕粒子动画和环境音效，还会实时扣减视野距离、削弱太阳能发电与光照、打断户外长时间作业，并周期性地对暴露在室外的生物施加淋湿、酸蚀或异界辐射状态。

### 定义酸雨、传送门风暴与天气生成器

使用 `ccb.content.WeatherType` 可以声明全新的天气类型，并通过链式方法挂接持续时长、字符动画、屏幕滤镜染色、前置天气链、户外被动状态效果以及动态气候抽选条件。

下面的例子定义了一场高优先级的“腐蚀酸雾”：仅在空气湿度高于 `85` 且气压偏低时由气候系统自动抽中，降低远程命中与视野，将画面染上淡黄绿色滤镜，并对未躲入载具车厢内的暴露角色施加轻微酸蚀状态：

```lua
local content = require("ccb").content

-- 第一步：声明天气基础光学、降水与声学惩罚参数
local acid_mist = content.WeatherType {
    id = "cleanwater_acid_mist",
    name = content.text("腐蚀酸雾"),
    color = "light_green",
    map_color = "green",
    symbol = "%",
    sun_symbol = "☣",
    precipitation = "light",       -- 降水强度：'none' | 'very_light' | 'light' | 'heavy'
    rains = true,                  -- 以液态雨滴落下，参与淋湿与集雨器结算
    dangerous = true,              -- 初入该天气时提示玩家是否中断户外长时间作业
    sight_penalty = 1.15,          -- 每格视野衰减系数（>= 1.0，越大看得越近）
    ranged_penalty = 2,
    light_modifier = -25,
    sun_multiplier = 0.25,         -- 日照强度削减至 25%
    temperature_delta_kelvin = -2, -- 令环境气温下降 2 K（即 2 °C）
    sound_attenuation = 3,
    sound_category = "drizzle",
    priority = 65,                 -- 同时满足条件时覆盖低优先级天气
}
```

接着注册气候抽选条件回调，用链式方法挂上持续回合区间、屏幕染色、前置天气与户外被动酸蚀效果，最后调用 `content.upsert` 提交：

```lua
local ccb = require("ccb")

-- 条件回调接收只读气象采样 WeatherConditionPayload，必须返回单个布尔值
ccb.runtime.handler("my_mod_acid_mist_cond", function(sample)
    return sample.humidity >= 85 and sample.pressure < 1005
end)

acid_mist:duration(300, 1800)      -- 单次持续 300..1800 回合（5..30 分钟）
    :tint({ red = 170, green = 220, blue = 120, strength = 0.25 })
    :requires("cloudy")
    :condition("my_mod_acid_mist_cond")
    :passive_effect({
        effect = "corroding",
        minimum_duration_turns = 5,
        maximum_duration_turns = 15,
        immune_inside_vehicle = true, -- 躲在封闭车厢内部可免受酸雾侵蚀
        chance_outside_vehicle = 25,  -- 暴露在户外时每次判定的触发百分比概率
        environmental_resistance = { torso = 4, head = 4 },
        message = ccb.content.text("酸雾刺痛了你裸露的皮肤！"),
    })
ccb.content.upsert(acid_mist)
```

定义好 `WeatherType` 后，若要让某个区域的自然气候循环收录或剔除特定天气，可使用 `ccb.content.WeatherGenerator`（支持 `inherits = "default"`、设置 `base_temperature` / `base_humidity` / `base_pressure` / `base_wind` 与四季修正，并链式调用 `:whitelisted_weather("cleanwater_acid_mist")` 或 `:blacklisted_weather("portal_storm")`），再把该生成器的 `id` 填进前文 `RegionSettings` 的 `weather` 字段。

`WeatherType` 链式方法的补充要点：

- `:condition(handler_id)`：若不绑定条件回调，该天气视为**无条件候选**（完全靠优先级与生成器白名单竞争）；回调收到的 `sample` 包含 `daylight`、`dimension`、`temperature_kelvin`、`temperature_celsius`、`humidity`、`pressure`、`windpower`、`wind_direction`、`turn` 与采样点 `location`。
- `:animation({ factor, color, symbol })`：配置字符界面或附加层降水粒子密度与单字符符号。
- `:debug_actions({ enter_handler?, leave_handler? })`：**仅**在玩家通过调试菜单手动强制切入或切出该天气时按“先旧天气 `leave`、后新天气 `enter`”顺序触发，正常自然天气演变不会调用它。

### 读取气象指标、天气预报与强制覆写

在运行期脚本中，`ccb.services.weather` 既能读取当前温湿度、风力、日照辐照度和未来数天的逐小时天气预报，也能在剧情高潮时强制锁定暴风雪、骤降气温或劈下闪电：

```lua
local services = require("ccb").services

-- 读取当前实时气象采样，并预测未来 6 小时（步长 1 小时，共 6 个采样点）的天气走势
local cur = services.weather.current()
local fc = services.weather.forecast({
    step = services.time.duration(1, "hours"),
    limit = 6,
    respect_override = true,
})
if fc.returned > 0 and cur.precise.sun_irradiance > 200 and cur.precise.humidity < 90 then
    services.messages.add(string.format(
        "当前气温 %.1f°C，未来首小时天气：%s", cur.temperature_c, fc.items[1].weather.value
    ), "info")
end
```

进入剧情高潮时，可以同时施加天气、温度与风力持久覆写（事件结束后调 `services.weather.clear_overrides()` 一键还原）：

```lua
local services = require("ccb").services

-- 强制锁定暴风雪天气、将气温覆写为 -15°C（底层自动换算开尔文），并刮起 35 mph 西北风
local storm_id = services.types.id("weather_type", "snowstorm")
local freeze_temp = services.units.new("temperature", -15, "celsius")
local w_res = services.weather.set_override(storm_id)
local t_res = services.weather.set_temperature_override(freeze_temp)
local v_res = services.weather.set_wind({ speed_mph = 35, direction_degrees = 315 })
if w_res.ok and t_res.ok and v_res.ok then
    services.weather.activate_lightning()
end
```

`ccb.services.weather` 的全套查询与覆写接口分工清晰，使用时尤其要区分**持久覆写**与**瞬时采样改写**：

| 接口方法 | 参数与单位限制 | 行为说明与常见易错点 |
| :--- | :--- | :--- |
| `weather.current()` | 无参数，直接返回 `CcbWeatherCurrentSnapshot` | 包含当前 `weather`（`GameId<weather_type>`）、`temperature`（`UnitValue<temperature>`，开尔文）、`temperature_c`（摄氏度数字）、`wind_speed_mph`、`wind_direction_degrees`、`lightning_active`、当前生效的各项 `*_override` 以及 `precise`（含 `humidity`、`pressure`、`precipitation_mm_per_hour`、`sunlight`、`sun_irradiance`、`moonlight`、`is_day` / `is_night`）。 |
| `weather.forecast(options?)` | `step`：`1 分钟..24 小时`；`limit`：`0..168` | 默认从当前回合与主角坐标起算，返回稠密采样数组 `items`（元素结构同 `precise`）。`respect_override` 控制是否把当前强制覆写计入预报。 |
| `weather.types(options?)` / `type(id)` / `generator()` | `options` 支持 `query`、`dangerous`、`rains`、`offset`、`limit` | 分页浏览已加载的全部天气定义快照，或查看当前区域 `WeatherGenerator` 的四季基准温湿度与黑白名单。 |
| `weather.set_override(id)` / `clear_override()` | `GameId<weather_type>` | **持久强制锁定**当前天气类型，自然天气刷新不会顶掉它，直到调 `clear_override()` 或 `clear_overrides()`。 |
| `weather.set_temperature_override(uv)` / `clear_temperature_override()` | `UnitValue<temperature>`（支持 `"kelvin"`、`"celsius"`、`"fahrenheit"`） | **持久锁定**环境气温；而 `set_current_temperature(uv)`（`0..1000 K`）、`set_humidity(n)`、`set_pressure(n)`、`set_windpower(n)` 仅改写**当前单次采样并清缓存**，下一次自然天气刷新时就会被正常气候值替换。 |
| `weather.set_wind(options)` / `clear_overrides()` | `{ speed_mph?, direction_degrees?, clear_speed?, clear_direction? }` | 独立锁定或清除风速（`mph`）与风向（角度），调 `clear_overrides()` 可一次性清空天气、温度与风力全部持久覆写。 |
| `weather.refresh()` / `request_update()` | 无参数 | `refresh()` 立即重算并返回最新天气快照；`request_update()` 仅将下次天气更新标记为本回合到期，不在当前调用栈内立刻重算。 |
| `weather.override_light(level, duration, key?)` | `level` 为光照等级，`duration` 为 `TimeDuration` | 施加带键去重的限时全局环境光照覆写（如闪光照明弹、日食黑昼，相同 `key` 会替换旧事件并返回 `replaced = true`）；若需无上限追加原生定时光照事件则用 `append_light_event`。搭配 `activate_lightning()` 可立刻激活当前雷暴闪电。 |

---

## 相关教程与 API 字典

- **局部战术地图与程序化建图**：想把本章注册的大地图地形真正填满墙壁、家具、战利品和动态更新补丁，请参阅上一章 [局部地图与地图生成](local-map-and-mapgen.md)。
- **载具、地下掩体气压与近地轨道环境**：了解车载只读功能区的蓝图声明、高空对流层气压温度曲线与电离层通信模型，请继续阅读下一章 [载具改装与近地轨道太空](vehicles-and-space.md)。
- **派系营地、怪群迁徙与状态抗性**：大地图营地建设与同伴排班见 [NPC、派系与营地](npcs-factions-and-camps.md)，大地图尸潮追踪见 [怪物、掉落与尸潮](monsters-loot-and-hordes.md)，天气被动效果关联的状态与环境防护见 [状态效果、突变与义体](effects-mutations-and-bionics.md)。
- **完整 API 参考手册**：
    - [内容定义字典](../api/lua/v1/reference/content.md)（查阅 `OvermapTerrain`、`OvermapSpecial`、`CityBuilding`、`OvermapLocation`、`RegionSettings`、`ZoneType`、`WeatherType` 与 `WeatherGenerator` 的全量字段）
    - [世界、地图与载具服务字典](../api/lua/v1/reference/services-world.md)（查阅 `ccb.services.overmap`、`ccb.services.zones` 与 `ccb.services.weather` 的逐函数签名与错误码）
    - [时间、坐标、单位与工具服务字典](../api/lua/v1/reference/services-utility.md)（查阅 `ccb.services.coords`、`ccb.services.units`、`ccb.services.enums` 与 `ccb.services.time`）
    - [常用写法速查](../api/lua/v1/cheatsheet.md)
