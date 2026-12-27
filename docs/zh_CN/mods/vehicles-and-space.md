---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: mods.vehicles-and-space
title: 载具改装与近地轨道太空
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
- src/scripting/lua_platform/vehicles/vehicle_live.cpp
source_symbols:
- Vehicle
- VehiclePart
- CcbVehiclesApi
- CcbSpaceApi
- CcbEnvironmentModelsApi
source_queries: []
source_fingerprint: ec209aa034e0cdb482fb1702fa6b8cb5d7304777e3b062c45791cb1488dcb4fb
authority: source-and-tests
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 4438ae5de6954408a3b5eb8dd877f82c0d64b95b3684ebc6a7f27b23e8b0bbef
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/mods/vehicles-and-space/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/mods/vehicles-and-space/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/mods/vehicles-and-space/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/mods/vehicles-and-space/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua
- path: src/scripting/lua_platform/vehicles/vehicle_live.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/vehicles/vehicle_live.cpp
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28mods.vehicles-and-space%29%3A+&body=Document+ID%3A+mods.vehicles-and-space%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# 载具改装与近地轨道太空

从废土公路上拼装的太阳能装甲房车、万米高空的旋翼侦察机，到深埋地底的加压掩体与环绕地球飞行的近地轨道空间站，《大灾变：净化协议》用一套严谨的物理与工程接口把地面载具和空天场景衔接在一起。

在动手设计新车与太空剧本之前，先掌握这三套子系统的核心运转机制与安全边界：

1. **加载期蓝图校验与延迟炮塔解析**：载具零件（`ccb.content.VehiclePart` / `define_vehicle_part`）与整车原型蓝图（`ccb.content.Vehicle` / `define_vehicle`）在 Mod 加载期声明。引擎会在全局终结阶段统一核验所有挂载坐标、底盘前置约束、燃料物品与由枪械自动派生的车载炮塔（如 `turret_*`）；任何悬空引用或越界参数都会使整笔候选定义安全回滚。
2. **双层世代句柄，绝不用数组下标指代零件**：进入游戏后（`world_ready`），`ccb.services.vehicles` 使用 `GameHandle`（`kind == "vehicle"`）指向现实气泡中存活的载具实例。查询零件列表时，快照里的 `part.index` **仅供诊断排序展示**——一旦车体发生撞击脱落或拆装，下标就会漂移。开关引擎车灯或读取货舱物资时，**必须使用 `vehicles.parts` 返回的稳定零件句柄 `part.handle`**（`kind == "vehicle_part"`），并在操作前检查 `:is_valid()` 与返回表中的 `res.ok`。
3. **纯函数式的物理环境与地月轨道模型**：`ccb.services.environment_models` 与 `ccb.services.space` 是无副作用的确定性物理计算服务。它们不隐式篡改世界状态，可在任何 `world_ready` 之后的回调（包括只读界面刷新与定时任务）中随时求值，用来驱动地下掩体气压差、高空缺氧低温、电离层短波通信盲区、空间站过顶通讯窗口以及舱壁屏蔽后的电离辐射剂量。
4. **单位约定**：整车空载与总质量以 `UnitValue<mass>`（底层毫克 `mg`，可调用 `:value("kilogram")` 换算千克）返回；蓄电池电量单位为千焦（`kJ`），充放电净功率为毫瓦（`mW`），零件标称机械与电力功率为瓦（`W`）；车价与维修费统一采用美分（`cents`）；大气压单位为帕斯卡（`Pa`），热力学温度为开尔文（`K`），轨道距离与速度分别为千米（`km`）和千米每秒（`km/s`），辐射剂量为毫西弗（`mSv`）。

开发时建议配合 [内容定义字典](../api/lua/v1/reference/content.md) 与 [世界、地图与载具服务字典](../api/lua/v1/reference/services-world.md) 查阅每个选项表的完整签名。

---

## 定义自定义载具零件与蓝图

在 CCB 中造一辆新车分为两步：先定义可安装到车架特定槽位上的**载具零件**（`VehiclePart`），再在二维车架坐标系上把车架、引擎、油箱、电池、车灯、炮塔与货舱组装成**整车原型蓝图**（`Vehicle`）。

### 载具零件槽位、动力与折叠维修属性

根据零件是否携带自定义 Lua 激活回调或位于 `.data.lua` 批量资产包中，CCB 提供了两种互补的声明入口：

- **`ccb.content.VehiclePart`（配合 `content.add`）**：适合在 `main.lua` 模块中注册带 `on_activate` 命名回调、精确瓦特功率（`power_watts` / `epower_watts`）、毫升货舱容积（`size_ml`）以及气动外壳/轮胎变速箱结构参数的零件。
- **`ccb.content.define_vehicle_part`**：专用于 `*.data.lua` 有序数据文件，支持直观的带单位字符串（如 `size = "120 L"`、`folded_volume = "15 L"`、`folding_time = "20 seconds"`、`epower = "180 W"`）以及内联工时与工具等级配方。

下面先在 `main.lua` 中定义一个装在车顶槽位、自带持续发电与激活自检回调的“净水太阳能辅助阵列”：

```lua
local ccb = require("ccb")
local content = ccb.content

-- 注册玩家在车载控制菜单激活该零件时的命名回调
ccb.runtime.handler("my_mod_solar_array_ping", function()
    ccb.services.messages.add("车顶净水光伏阵列已完成除尘自检。", "good")
end)
-- 声明车顶太阳能零件；name 与 description 严禁传入 plural_text
content.add(content.VehiclePart {
    id = "cleanwater_solar_array",
    name = content.text("净水太阳能辅助阵列"),
    description = content.text("带自洁涂层的强化车载光伏板。"),
    item = "solar_panel",          -- 拆下或安装时对应的基础物品 ID
    location = "on_roof",          -- 挂载槽位，同一坐标同一槽位只能装一个零件
    durability = 180,              -- 零件最大耐久度
    epower_watts = 160,            -- 日照基准净发电功率（正数发电，负数耗电，单位 W）
    categories = { "energy" },
    flags = { "SOLAR_PANEL", "ENABLED_DRAINS_EPOWER" },
    install = { skills = { mechanics = 3, electronics = 3 }, time_minutes = 30 },
    repair = { id = "welding_standard", multiplier = 1, skills = { mechanics = 2 }, time_minutes = 15 },
    on_activate = "my_mod_solar_array_ping",
})
```

如果要做一辆可折叠塞进背包或后备箱的便携侦察小车，车上的**每一个**零件都必须具备折叠体积。在 `*.data.lua` 中使用 `define_vehicle_part` 可以一次写清货舱容量、折叠后体积与拆装工时：

```lua
local ccb = require("ccb")

-- 在 .data.lua 有序文件中定义支持折叠收纳的轻量化铝合金货篮
ccb.content.define_vehicle_part {
    id = "cleanwater_foldable_basket",
    name = ccb.content.text("轻量化折叠货篮"),
    item = "foldable_wire_basket",
    location = "center",           -- 占据车格中心槽位（与座椅/货箱同槽互斥）
    durability = 90,
    size = "75 L",                 -- 展开后提供 75 升（75000 ml）车载储物空间
    folded_volume = "6 L",         -- 整车折叠后该零件占用的体积；未设此项会导致整车无法折叠
    folding_time = "15 seconds",
    unfolding_time = "15 seconds",
    flags = { "CARGO", "FOLDABLE", "BOARDABLE" },
    requirements = {
        install = { skills = { { "mechanics", 1 } }, duration = "10 m" },
        removal = { skills = { { "mechanics", 1 } }, duration = "5 m" },
    },
}
```

设计引擎、电池、油箱、太阳能板、车载炮塔与货舱零件时，各类核心属性与标志的对应关系如下：

| 零件功能定位 | 关键属性字段（`VehiclePart` / `define_vehicle_part`） | 必备或常用 `flags` |
| :--- | :--- | :--- |
| **结构车架与舱门装甲** | `location`（`"structure"` 底层车架必装在其他件之前；`"armor"` 外挂装甲；`"center"` 舱门/座椅）、`durability`、`hardness`、`damage_modifier`（碰撞伤害系数）、`damage_reduction`、`shell`（风阻系数 `drag_coeff` 与溃缩吸能） | `"INITIAL_PART"`（可作为造车首块车架）、`"OBSTACLE"`、`"OPAQUE"`、`"DOOR"`、`"OPENCLOSE_INSIDE"` |
| **内燃机、电机与航空动力** | `power_watts` / `power`（轴输出功率）、`energy_consumption_watts` / `energy_consumption`（燃料热耗率）、`fuel_type`、`fuel_options`、`displacement_ml`（排量毫升）、`rated_rpm`、`idle_rpm`（默认 `750`）、`peak_torque_nm`、`transmission`（`'AT'` / `'MT'` / `'CVT'` 齿比）、`max_flight_altitude_m`（旋翼或气球升限米数） | `"ENGINE"`、`"E_ALTERNATOR"`（可带动发电机）、`"E_COLD_START"`、`"ROTOR"` |
| **蓄电池、油箱与光伏板** | 蓄电池与液态储罐均用 `size_ml` / `size` 表示容量（液体为毫升 `ml`），配合 `fuel_type`（填 `"battery"`、`"gasoline"`、`"diesel"`、`"jp8"` 或 `"water_clean"`）；光伏与车载电器填 `epower_watts` / `epower` | `"BATTERY"`、`"FUEL_TANK"`、`"SOLAR_PANEL"` |
| **车载炮塔与车灯** | 炮塔通常对应枪械 `item` 并搭配 `default_ammo`；车灯可配置照射强度 `bonus` 与 `light_color` RGB 三元组 | `"TURRET"`、`"TURRET_MOUNT"`、`"CONE_LIGHT"`、`"CIRCLE_LIGHT"`、`"AISLE_LIGHT"` |
| **货舱与折叠结构** | `size_ml` / `size`（货舱容积）、`cargo_passable_size`、`folded_volume`、`folding_time`、`unfolding_time`、`folding_tools` | `"CARGO"`、`"COVERED"`（遮雨防偷窥）、`"LOCKABLE_CARGO"`、`"FOLDABLE"` |
| **安装、拆卸与维修要求** | `install`、`repair`、`removal`：在 `VehiclePart` 中传 `{ id?, multiplier?, using?, skills?, time_minutes? }` 引用既有 `Requirement`；使用 `copy_from` 继承原版零件时，用 `patch = { extend_flags = {...}, delete_flags = {...} }` 增删标志 | `"NEEDS_JACKING"`、`"NO_UNINSTALL"`、`"NO_REPAIR"` |

需要扩展全新的挂载部位或改装菜单分页时，可先注册 `content.VehiclePartLocation` 与 `content.VehiclePartCategory`。

### 二维车架拼装、初始油电与预设货舱物资

有了零件定义，下一步就是用 `ccb.content.Vehicle`（或在 `.data.lua` 中用 `ccb.content.define_vehicle`）把整辆车拼出来。

理解载具二维挂载坐标 `(x, y)` 是避免拼歪车体的关键：

- **`x` 轴代表前后方向**：**`+x` 朝向车头正前方**，`-x` 朝向车尾。
- **`y` 轴代表左右横向**：**`-y` 为车体左侧（原版默认驾驶席一侧）**，`+y` 为车体右侧（副驾一侧）。
- **同格安装先后顺序**：每一个新 `(x, y)` 挂载点上，**数组里的第一件零件必须是带有 `"INITIAL_PART"` 的基础车架**（如 `"frame"` 或 `"hdframe"`），随后才能在同坐标叠装座椅、方向盘（`"controls"`）、引擎、油箱、车顶与炮塔底座（`"turret_mount"`）加炮塔。

下面的示例拼装了一辆全轮驱动的“净水巡逻车”：预充汽油与车载激光炮弹药，往后排封闭货箱预置净水补给，并在货箱格上绑定一块随车移动的车载分类区：

```lua
local content = require("ccb").content

-- 拼装纵列巡逻车：每个新 (x, y) 挂载点必须先放带 INITIAL_PART 的车架，再叠装其他部件
content.add(content.Vehicle {
    id = "cleanwater_patrol_rover",
    name = content.text("净水巡逻车"),
    drive_layout = "AWD",          -- 自动补齐四驱传动参数（'FWD' | 'RWD' | 'AWD'）
    curb_mass_grams = 950000,      -- 目标整备质量 950 kg（单位克 g），用于底盘配重标定
    parts = {
        { x = 1, y = 0, part = "hdframe" }, { x = 1, y = 0, part = "wheel_mount_medium_steerable" },
        { x = 1, y = 0, part = "wheel_offroad" }, { x = 1, y = 0, part = "v6_combustion" },
        { x = 1, y = 0, part = "battery_car" }, { x = 1, y = 0, part = "headlight_reinforced" },
        { x = 0, y = -1, part = "hdframe" }, { x = 0, y = -1, part = "seat" },
        { x = 0, y = -1, part = "controls" }, { x = 0, y = 0, part = "hdframe" },
        { x = 0, y = 0, part = "turret_mount" },
        { x = 0, y = 0, part = "turret_laser_rifle", with_ammo = 100 },
        { x = -1, y = 0, part = "hdframe" }, { x = -1, y = 0, part = "wheel_mount_medium" },
        { x = -1, y = 0, part = "wheel_offroad" }, { x = -1, y = 0, part = "trunk" },
        { x = -1, y = 0, part = "tank_medium", fuel = "gasoline" },
        { x = -1, y = 0, part = "cleanwater_solar_array" },
    },
})
```

若要给上面的巡逻车或任意原版车辆追加出厂随车物资、车载物资分拣区，或是基于 `copy_from` 派生武装改型，只需配置 `items`、`zones` 与 `patch.extend_parts`：

```lua
local ccb = require("ccb")
local content = ccb.content

-- 基于刚定义的巡逻车派生出厂满配版：预塞净水物资并挂上车载食品分拣区
content.add(content.Vehicle {
    id = "cleanwater_patrol_stocked",
    copy_from = "cleanwater_patrol_rover",
    name = content.text("净水巡逻补给车"),
    patch = {
        -- 在车顶额外加装一盏全向探照灯，不改动父蓝图其余挂载点
        extend_parts = { { x = 0, y = -1, part = "roof" }, { x = 0, y = -1, part = "floodlight" } },
    },
    items = {
        -- 在后备箱 (x=-1, y=0) 以 100% 概率刷出净水片与急救包，80% 概率抽选生存工具组
        { x = -1, y = 0, chance = 100, items = { "water_clean", "1st_aid" } },
        { x = -1, y = 0, chance = 80, groups = { "tools_survival" } },
    },
    zones = {
        -- 随车移动的只读车载功能区（在运行期 ccb.services.zones 中表现为 kind = "vehicle"）
        { x = -1, y = 0, type = "LOOT_FOOD", name = "车载净水储藏箱" },
    },
})
```

`Vehicle` 蓝图与世界刷车投放的配套要点：

- **初始油电与弹药规则**：在 `parts` 单项中指定 `fuel = "gasoline"` 可为储罐指定出厂液体类型；`with_ammo`（`0..100` 百分比）、`ammo_types` 与二元区间 `ammo_quantity = { min, max }`（须满足 `min <= max`）用于控制炮塔或弹药架装弹量。实际在地图上刷出车辆时，最终油量和电池电量百分比还会受刷车参数 `fuel_percent`（或地图生成器的车辆 `fuel` / `status`）调控。
- **投入随机载具组**：定义完 `Vehicle` 原型后，用 `content.add(content.VehicleGroup({ id = "city_parked_cars" }):vehicle("cleanwater_patrol_rover", 15))`（或在 `.data.lua` 中调 `define_vehicle_group`）即可按权重混入道路和停车场随机刷车池。

---

## 运行时载具检索、操控与改装

当车辆真正生成到战术地图上后，`ccb.services.vehicles` 负责管理它的完整生命周期：检索周边或脚下载具、生成与传送、读取速度质量与油电遥测、切换引擎车灯炮塔开关，以及对接机修工 NPC 完成维修与零件拆装。

### 查找载具、生成刷出与读取车况油电

在脚本里最常见的两个起点是：**在指定空地上刷出一辆新车**（`vehicles.spawn`），或者**找到某个坐标格上停着的车、以及角色当前搭乘/驾驶的那辆车**（`characters.is_in_vehicle` 搭配 `vehicles.loaded` 与 `vehicles.get`）。

```lua
local services = require("ccb").services

-- 查找主角周围 6 格内已加载的载具，并打印主角当前搭乘座驾的总质量 (kg) 与蓄电池电量 (kJ)
local function inspect_boarded_vehicle()
    local avatar = services.handles.avatar()
    if not (avatar:is_valid() and services.characters.is_in_vehicle(avatar).value) then return end
    local list_res = services.vehicles.loaded({ radius = 6 })
    if not list_res.ok then return end
    for _, entry in ipairs(list_res.value.items) do
        local snap = entry.handle:is_valid() and services.vehicles.get(entry.handle)
        if snap and snap.ok and snap.value.state.avatar_passenger then
            local v = snap.value
            services.messages.add(string.format(
                "当前座驾：%s | 总重 %.0f kg | 电池 %d / %d kJ",
                v.display_name, v.lift.mass:value("kilogram"),
                v.power.battery_kilojoules, v.power.battery_capacity_kilojoules
            ), "info")
        end
    end
end
```

若要在任务地点凭空投放一辆满油且归属玩家派系的新车，并读取各路油箱余量与车辆估值，可调用 `vehicles.spawn`、`vehicles.fuels` 与 `vehicles.value`：

```lua
local ccb = require("ccb")
local services = ccb.services

local proto = services.types.id("vehicle_prototype", "cleanwater_patrol_stocked")
local pos = services.coords.tripoint_abs_ms(60, 60, 0)

-- 在已加载的绝对地图方格刷出载具：朝东 90 度、100% 满油满电、0 代表完好无损车况
local sp = services.vehicles.spawn(proto, pos, {
    rotation_degrees = 90,
    fuel_percent = 100,        -- 范围 -1..100；传 -1 使用原型默认随机油量，100 充满所有油箱与电池
    status = 0,                -- 范围 -1..2：-1 轻度随机磨损，0 完好无损，1 重度损坏，2 禁用引擎轮胎
    owner = services.types.id("faction", "your_followers"),
})
if sp.ok and sp.value.handle:is_valid() then
    local veh = sp.value.handle
    local fuels = services.vehicles.fuels(veh)
    local val = services.vehicles.value(veh, { post_cataclysm = true })
    if fuels.ok and val.ok then
        -- 估值以美分 (cents) 计，包含零件净值 parts_cents 与液态燃料价值
        services.messages.add("巡逻车已投放，估值美分：" .. tostring(val.value.total_cents), "good")
    end
end
```

车辆检索、遥测快照（`CcbVehicleSnapshot`）与生命周期接口的核心细节：

- **定位某格或全局载具的三种方式**：
    - `services.vehicles.loaded({ center?, radius?, z_min?, z_max? })`：以 `center`（默认主角 `abs_ms`）为中心按切比雪夫距离 `radius` 检索已加载车辆；传 `{ center = tile_pos, radius = 0 }` 即可定位锚点位于该格的车辆；若要判断任意一格地图方格上是否覆盖了车体部件，也可读取 `services.map.snapshot(tile_token).value.vehicle_part.present`。
    - `services.world.vehicles({ uses_energy = true, limit = 32 })`：从世界现实气泡维度按是否消耗能源等条件做分页摘要检索。
    - `services.vehicles.definitions({ query?, offset?, limit? })`、`definition(proto_id)` 与 `prototype_value(proto_id, post_cataclysm?)`：无需刷出实车，直接查询已注册蓝图目录与基准价格（美分）。
- **`vehicles.get(veh)` 四大子快照**：
    - `motion`：`velocity`（当前车速）、`cruise_velocity`（定速巡航目标）、`maximum_velocity`、`safe_velocity`、`acceleration`、`transmission_gear`、`engine_load`、`shaft_power_watts`、`wheel_power_watts`、`driveline_efficiency`、`moving`、`skidding`、`facing`（`UnitValue<angle>`）。
    - `power`：`battery_kilojoules`（当前电量 `kJ`）、`battery_capacity_kilojoules`（总容量 `kJ`）、`battery_available`、`net_battery_milliwatts`（正数为太阳能/发电机净充电，负数为净耗电，单位 `mW`）。
    - `lift`：`mass`（含货舱与乘员的实时总重 `UnitValue<mass>`，对比顶层 `unloaded_mass` 空车重）、`rotor_lift_newtons`、`balloon_lift_newtons`、`lift_margin_newtons`、`flying`、`flyable`。
    - `state`：`engine_on`、`tracking_on`、`locked`、`alarm_on`、`camera_on`、`autopilot_on`、`driven`（主角正在操控，等价于 `vehicles.is_player_controlling(veh)`）、`avatar_passenger`、`watercraft`、`floating`、`sinking`。
- **转移、易主与销毁**：`vehicles.teleport(veh, dest_abs_ms, { force = false })` 可连同车载关联物品一起跨格瞬移；`vehicles.rename(veh, name)`（`1..256` 字节非控制字符）与 `vehicles.set_owner(veh, faction_id)` 修改车名和派系所有权；`vehicles.destroy(veh)` 销毁空车（车上有人时返回 `"blocked"` 错误，销毁成功后原句柄立即作废，`value.handle_stale == true`）。

### 巡航制动、部件开关与货舱物品读取

要控制车上的单台发动机、大灯、自动炮塔、反应堆或车载冰箱，先调用 `vehicles.parts(veh, options?)` 分页枚举部件快照，筛选出带有稳定 `part.handle` 的目标零件，再调用 `vehicles.set_part_enabled(veh, part.handle, enabled)`；读取某个车载货箱内的物品则把 `veh` 和 `part.handle` 一并传给 `ccb.services.items.page`：

```lua
local ccb = require("ccb")
local services = ccb.services

local function secure_and_light_up(veh)
    if not veh or not veh:is_valid() then return end
    -- 立即刹停车身、熄灭全部引擎并解除自动驾驶；随后关闭大地图航迹记录
    services.vehicles.stop(veh)
    services.vehicles.set_tracking(veh, false)

    local parts_res = services.vehicles.parts(veh, { limit = 128 })
    if not parts_res.ok then return end
    for _, p in ipairs(parts_res.value.items) do
        -- 仅对未损毁、可用且拥有稳定句柄的照明或炮塔零件开启电源
        if p.handle and p.handle:is_valid() and p.available and not p.broken then
            if p.features.light or p.features.turret then
                services.vehicles.set_part_enabled(veh, p.handle, true)
            end
        end
    end
end
```

若要清点某格货箱（如 `trunk`）里存放了多少物资，同样严禁传整数下标，必须把 `vehicle` 与 `part` 两个 `GameHandle` 传入物品分页接口：

```lua
local ccb = require("ccb")
local services = ccb.services

local function count_cargo_entries(veh, cargo_part_handle)
    -- 两个句柄都必须存活且归属匹配，否则 items.page 会安全拒绝
    if not veh:is_valid() or not cargo_part_handle:is_valid() then return 0 end
    local page = services.items.page({
        kind = "vehicle_cargo",
        vehicle = veh,
        part = cargo_part_handle,
    })
    return page.ok and page.value.returned or 0
end
```

操控车辆运动与部件状态时的关键注意事项：

- **快速检测特定功能部件**：如果只想判断车上是否装有某种标志的可用零件（例如是否装有开启中的 `"CONE_LIGHT"` 车灯或 `"STEREO"` 音响），无需遍历全车零件，直接调 `vehicles.has_part_flag(veh, "CONE_LIGHT", true)` 即可（第三个参数 `enabled` 省略或传 `false` 时只查是否安装，传 `true` 时要求该零件当前处于启用状态）。
- **`set_cruise_velocity` 与 `stop`**：`vehicles.set_cruise_velocity(veh, velocity)` 会自动将请求速度钳制在当前车辆的 `[max_reverse_velocity, max_velocity]` 合法区间内，并在返回值中给出 `clamped`、`minimum` 与 `maximum`；`vehicles.stop(veh, options?)` 不传 `options` 时默认同时刹停移动、关闭引擎并取消自动驾驶。
- **零件快照（`CcbVehiclePartSnapshot`）诊断字段**：除了 `hp`、`durability`、`damage_percent`、`broken`、`enabled` 外，还能读取舱门/车窗开闭锁止状态（`open`、`locked`、`inside`）、炮塔余弹（`ammo.id`、`ammo.remaining`、`ammo.remaining_capacity`）以及发动机实时转速（`engine.rpm`、`engine.rated_shaft_power_watts`）。注意：当 `set_part_enabled` 因底层零件被替换或移除而导致 `res.value.part_stale == true` 时，请重新获取 `res.value.part` 或重新调用 `vehicles.parts`。

### 零件安装、整车维修与机修工服务台

在运行期脚本中检修受损零件、拆旧件或批量加装新装甲时，CCB 将完整扣费、备件核销、工时计算与联机回放安全封装在机修工服务接口族中：`quote_full_repair`、`start_full_repair` 与 `open_part_service`。任何派系的同伴或车库商人 NPC，只要传入其 `GameHandle`，都能充当指定车辆的机修工：

```lua
local ccb = require("ccb")
local services = ccb.services

local function service_player_rover(veh, mechanic_npc)
    if not veh:is_valid() or not mechanic_npc:is_valid() then return end
    -- 1. 按 0.8 倍友好折扣为整车所有受损零件询价（返回费用单位为美分 cents，工时为 turns）
    local quote = services.vehicles.quote_full_repair(veh, mechanic_npc, 0.8)
    if quote.ok and quote.value.status == "quoted" then
        services.messages.add(string.format(
            "整车待修 %d 处，报价 %s，预计耗时 %s。",
            quote.value.part_count, quote.value.cost_text, quote.value.time_text
        ), "info")
    end
    -- 2. 打开单件维修、拆解、安装与矩形批量加装服务界面（维修 0.8 折，安装原价 1.0）
    local svc = services.vehicles.open_part_service(veh, mechanic_npc, 0.8, 1.0)
    if svc.ok and svc.value.status == "installing" then
        services.messages.add("机修工已开始为你加装新车载部件。", "good")
    end
end
```

机修工维修与拆装接口的参数契约和前置条件如下：

| 接口方法 | 参数说明 | 前置条件与返回状态 `status` |
| :--- | :--- | :--- |
| `vehicles.quote_full_repair(veh, mechanic, repair_mult?)` | `mechanic` 必须是解析为 NPC 的 `GameHandle`；`repair_mult` 取值 `(0, 1000]`，默认 `1.0` | 计算整车修复报价而不扣款，返回 `status`、`part_count`、`cost_cents`、`cost_text`、`time_turns`、`time_text`。 |
| `vehicles.start_full_repair(veh, mechanic, repair_mult?)` | 同上 | 自动先执行询价，若 `status == "quoted"` 且费用 `> 0`，则通过该 NPC 的交易信用账本扣款并排入整车维修活动；玩家取消付款时返回 `status = "payment_cancelled"`。 |
| `vehicles.open_part_service(veh, mechanic, repair_mult?, install_mult?)` | `repair_mult` 与 `install_mult` 均在 `(0, 1000]` 内，默认 `1.0` | 必须在可写回调阶段调用；目标车辆**必须归属当前玩家且当前未被玩家手握方向盘驾驶**。提供单件维修、单件拆卸、单件安装及最多 `4096` 个挂载点的矩形批量安装（`BATCH_INSTALL`）。**拆卸零件额外要求**：该机修工附近存在位于其所属派系 `"VEHICLE_SERVICE_OUTPUT"` 功能区内的已加载柜台（`f_counter`）用于摆放拆下的旧件。立即返回 `status`（`"repairing"`、`"installing"`、`"removing"`、`"cancelled"`、`"payment_cancelled"`、`"no_output"` 等）。 |

如果你在纯过场剧情中需要把整辆车无交互地直接替换为战损版或满改升级版，推荐预先注册带 `copy_from` 与 `patch` 的变体 `Vehicle` 蓝图，在脚本中记录原车 `position` 后依次调用 `vehicles.destroy` 与 `vehicles.spawn(..., { status = 1 })` 原地无缝切换。

---

## 大气物理模型与近地轨道太空

当你的 Mod 舞台延伸到深地封闭掩体、万米高空飞艇、加压生态穹顶乃至近地轨道（LEO）与地月转移航线时，`ccb.services.environment_models` 和 `ccb.services.space` 提供了开箱即用的大气、电离层、轨道星历、地面站过顶预测与太空辐射求解器。

### 地下掩体、密封舱与高空大气环境模型

`ccb.services.environment_models` 包含三个确定性环境求解函数，分别覆盖对流层流体静力学柱、电离层查普曼电子密度剖面以及近地二体轨道：

```lua
local ccb = require("ccb")
local env = ccb.services.environment_models

-- 1. 采样地下 -300 米深井与 8500 米高空巡航层的气压 (Pa)、温度 (K)、干空气密度与声速
local deep_bunker = env.troposphere(-300)
local high_flight = env.troposphere(8500)
-- 按标准干空气 20.95% 氧体积分数估算高空环境氧分压，低于约 10000 Pa 需开启机载供氧面罩
local o2_partial_pa = high_flight.pressure_pa * 0.2095

-- 2. 自定义基准面采样：模拟加压密封舱（基准 0 m、295.15 K 恒温、82000 Pa 减压舱环境）
local habitat_air = env.troposphere(15, {
    altitude_m = 0,
    temperature_k = 295.15,
    pressure_pa = 82000,
})

-- 3. 采样 320 km 轨道高度、太阳仰角 40 度时的电离层等离子体频率（用于短波通信反射判定）
local iono = env.ionosphere(320, 40)
if o2_partial_pa < 10000 and habitat_air.pressure_pa > 75000 and iono.plasma_frequency_hz > 0 then
    ccb.services.messages.add("高空外舱缺氧告警！密封舱增压正常，电离层链路稳定。", "warning")
end
```

`ccb.services.environment_models` 的全部函数、精确定义域与返回字段如下（**注意**：传入超出上下界的高度或角度会直接抛出 Lua 参数异常，动态输入请先用 `math.max` / `math.min` 钳制或用 `pcall` 包裹）：

| 函数签名 | 参数取值范围与默认值 | 返回结构与典型玩法用途 |
| :--- | :--- | :--- |
| `environment_models.troposphere(altitude_m, reference?)` | `altitude_m`：`-500..11000` 米；可选 `reference` 默认 `{ altitude_m = 0, temperature_k = 288.15, pressure_pa = 101325 }`（自定义基准范围：高度 `-500..11000 m`，温度 `180..340 K`，气压 `10000..120000 Pa`） | 返回 `CcbTroposphereSample`：`temperature_k`（开尔文）、`pressure_pa`（帕斯卡）、`density_kg_m3`（`kg/m³`）、`speed_of_sound_m_s`（`m/s`）。可用于计算密封舱气闸内外压差 $\Delta P$、地下深层增压温升、旋翼机空气密度升力衰减以及高空低温冻伤。 |
| `environment_models.ionosphere(altitude_km, solar_elevation_deg)` | `altitude_km`：`60..1000` 千米；`solar_elevation_deg`：`-90..90` 度 | 返回 `CcbIonosphereSample`：`d_electrons_m3`、`e_electrons_m3`、`f_electrons_m3`、`total_electrons_m3`（`e⁻/m³`）与 `plasma_frequency_hz`（`Hz`）。昼夜太阳仰角变化会显著改变 D/E/F 层电子浓度，适合驱动远距离天波电台昼夜通联窗口。 |
| `environment_models.near_earth_orbit(elements, elapsed_s)` | `elements`：`perigee_altitude_km`（`>= 160`）、`apogee_altitude_km`（`perigee..2000`）、`inclination_deg`（`0..180`）及升交点/近地点幅角/平近点角（`0..360`）；`elapsed_s` 为相对历元秒数 | 返回 `CcbNearEarthOrbitState`：地心惯性系 `position_km`、`velocity_km_s`、`altitude_km`（相对 `6371 km` 参考球面高度）与轨道周期 `period_s`（秒）。适合轻量级近地卫星快速推演；涉及月球、地面站过顶与辐射时请改用功能更全的 `ccb.services.space`。 |

### 地月轨道推演、地面站过顶窗口与太空辐射

`ccb.services.space` 构建在统一的离线游戏惯性系 `'simulation_inertial'` 之上（`t = 0` 时地球本初子午线指向 `+X`，北极指向 `+Z`，时间轴使用共享模拟秒 `time_s`，范围为 `±1e11` 秒，不依赖真实世界 UTC 日历）。

下面第一段示例将游戏当前回合秒数对齐到轨道时钟，推演一座近地轨道补给站的实时位置，搜索它在未来 3 小时内飞临地面掩体上空 `10°` 仰角以上的首个通信窗口，并同时检测空间站是否处于日照区以及与月球中继星的几何视线是否被地球遮挡：

```lua
local services = require("ccb").services
local space = services.space

-- 以游戏回合数作为共享模拟秒 t_s（1 回合 = 1 秒），定义 405×420 km 近地轨道与地面掩体测站
local t_s = services.time.now().turn
local orbit = { center = "earth", periapsis_altitude_km = 405, apoapsis_altitude_km = 420, inclination_deg = 51.6 }
local bunker_site = { latitude_deg = 42.36, longitude_deg = -71.06, altitude_km = 0.05 }

-- 推演当前状态、测算地面站仰角，并搜索未来 10800 秒内高于 10 度遮蔽角的过顶窗口
local st = space.propagate(orbit, t_s)
local obs = space.observe(st, bunker_site, 10)
local pass = space.next_pass(orbit, bunker_site, t_s, t_s + 10800, 10)

-- 检查空间站光伏翼是否受日照（太阳指向 +X），以及与月球星历之间是否无地月遮挡
local in_sun = space.sunlit(st, { x = 1, y = 0, z = 0 })
local los = space.line_of_sight(st, space.moon_ephemeris(t_s))
if obs.visible or (pass ~= nil and in_sun and los.visible) then
    services.messages.add("轨道补给站下行遥测窗口已锁定！", "good")
end
```

当剧情进入高轨变轨、登月转移或太阳质子事件爆发时，可以用 `space.plan_lunar_transfer` 估算地月霍曼式转移所需的脉冲速度增量（$\Delta v$），并用 `space.radiation` 计算飞船或轨道栖息舱在特定面密度屏蔽层（`g/cm²`）下的累积辐射剂量：

```lua
local ccb = require("ccb")
local space = ccb.services.space

-- 1. 规划从 250 km 地球停泊轨道前往 100 km 环月停泊轨道的共面转移方案
local plan = space.plan_lunar_transfer(0, 250, 100)
-- plan.lunar_entry 已处于以 "moon" 为中心的状态，可用 recenter 平移回 "earth" 坐标系比对
local entry_earth = space.recenter(plan.lunar_entry, "earth")

-- 2. 评估穿梭机在转移途中的舱内辐射：15 g/cm² 铝合金屏蔽、太阳风暴强度 20、暴露 3600 秒
local mid_state = space.propagate(plan.earth_leg, (plan.departure_s + plan.lunar_entry_s) * 0.5)
local rad = space.radiation(mid_state, {
    shield_g_cm2 = 15,         -- 舱壁等效面密度（0..10000 g/cm²，默认 0 代表无屏蔽舱外裸露）
    solar_event_strength = 20, -- 太阳粒子事件游戏强度系数（0..100，默认 0）
    duration_s = 3600,         -- 采样点驻留时长（秒），用于计算 dose_msv = total_msv_h * 小时数
})
if entry_earth.time_s > 0 and rad.dose_msv > 1.5 then
    ccb.services.messages.add(string.format(
        "转移总 Delta-V %.2f km/s；本小时舱内剂量 %.2f mSv！",
        plan.total_delta_v_km_s, rad.dose_msv
    ), "warning")
end
```

`ccb.services.space` 全部 9 个空间力学与环境接口汇总如下：

| 函数 | 核心参数与边界限制 | 返回值与物理语义 |
| :--- | :--- | :--- |
| `space.propagate(elements, time_s)` | `center` 为 `'earth'`（远地点半径上限 `450000 km`）或 `'moon'`（上限 `66100 km`）；`periapsis_altitude_km > 0`；角度可选默认 `0` | 返回 `CcbSpaceOrbitalState`（含 `position_km`、`velocity_km_s`、`altitude_km`、`period_s`）。无摄动二体解析轨道推演。 |
| `space.moon_ephemeris(time_s)` | `time_s` 在 `±1e11` 秒内 | 返回地心惯性系（`center = "earth"`）下的离线月球位置与速度状态 `CcbSpaceState`。 |
| `space.recenter(target, center)` | `target` 为 `CcbSpaceState`，`center` 为 `'earth'` 或 `'moon'` | 在不旋转惯性坐标轴的前提下，将位置与速度原点在地心与月心之间平移转换。 |
| `space.plan_lunar_transfer(dep_s, earth_alt_km, lunar_alt_km)` | 地球停泊高度 `160..100000 km`；月球停泊高度 `20..20000 km` | 返回 `CcbSpaceLunarTransfer`：给出转移椭圆 `earth_leg`（仅在 `departure_s..lunar_entry_s` 间有效）、`departure_delta_v_km_s`、环月捕获估算 `capture_delta_v_km_s`、`total_delta_v_km_s` 及月心入口状态 `lunar_entry`。 |
| `space.observe(target, site, min_elev_deg?)` | `site` 含纬度 `-90..90`、东经 `-180..180`、海拔 `0..100 km`（默认 `0`）；`min_elev_deg` 为 `[0, 90)` 默认 `0` | 计算旋转球形地球地面站的测站几何 `CcbSpaceObservation`：`azimuth_deg`（正北顺时针方位角）、`elevation_deg`（仰角）、`distance_km`、径向速率 `range_rate_km_s`（远离为正）与高于遮蔽角的 `visible`。 |
| `space.next_pass(elements, site, begin_s, end_s, min_elev_deg?)` | 时间窗口 `[begin_s, end_s]`，遮蔽仰角 `[0, 90)` 默认 `0` | 返回首个采样的过顶窗口 `CcbSpacePass`（`rise_s`、`peak_s`、`set_s`、`peak_elevation_deg`、`clipped_at_start`、`clipped_at_end`），窗口内无过顶时返回 `nil`（极短掠地过境可能被采样跳过，长跨度建议分段查询）。 |
| `space.line_of_sight(from, to)` | 两个同一时刻的 `CcbSpaceState` | 返回 `CcbSpaceSightline`：`earth_blocked`、`moon_blocked`、`visible`（均未遮挡时为 `true`）、`distance_km` 与单程光行时 `light_time_s`（秒）。 |
| `space.sunlit(target, direction_to_sun)` | `direction_to_sun` 为指向太阳的非零惯性方向向量 `{ x, y, z }` | 测试目标是否免于地球与月球的圆柱本影遮挡（不计半影），返回 `boolean`，可直接驱动轨道光伏板发电与热控脚本。 |
| `space.radiation(target, options?)` | `shield_g_cm2`（`0..10000`，默认 `0`）、`solar_event_strength`（`0..100`，默认 `0`）、`duration_s`（`0..1e9`，默认 `0`） | 返回游戏向电离辐射采样 `CcbSpaceRadiationSample`：分别给出银河宇宙射线 `galactic_msv_h`、范艾伦辐射带捕获粒子 `trapped_msv_h`、太阳事件 `solar_msv_h`、总剂量率 `total_msv_h`（`mSv/h`）以及单点乘算剂量 `dose_msv`（不做沿轨积分）。 |

---

## 相关教程与 API 字典

- **局部地图与车载功能区联动**：想在生成的车库建筑里静态摆放车辆，或管理地面与车载功能区、区域天气，请结合阅读 [局部地图与地图生成](local-map-and-mapgen.md) 与 [大地图、功能区与天气气候](overmap-zones-and-weather.md)。
- **拆装配方、机修工同伴与辐射状态效果**：车辆零件依赖的工具等级与 `Requirement` 配方见 [合成配方与建造工程](recipes-and-construction.md)，营地机修工 NPC 与派系所有权见 [NPC、派系与营地](npcs-factions-and-camps.md)，高空缺氧或太空辐射剂量触发角色病症见 [状态效果、突变与义体](effects-mutations-and-bionics.md)。
- **完整 API 参考手册**：
    - [内容定义字典](../api/lua/v1/reference/content.md)（查阅 `VehiclePart`、`define_vehicle_part`、`Vehicle`、`define_vehicle`、`VehicleGroup`、`VehiclePartLocation` 与 `VehiclePartCategory` 全量字段）
    - [世界、地图与载具服务字典](../api/lua/v1/reference/services-world.md)（查阅 `ccb.services.vehicles`、`ccb.services.space` 与 `ccb.services.environment_models` 的完整签名与返回值）
    - [物品、背包与交易服务字典](../api/lua/v1/reference/services-items.md)（查阅 `ccb.services.items.page` 对 `vehicle_cargo` 车载货舱的读写规范）
    - [时间、坐标、单位与工具服务字典](../api/lua/v1/reference/services-utility.md)（查阅 `UnitValue` 质量角度换算与 `TripointCoord` 坐标构造）
    - [常用写法速查](../api/lua/v1/cheatsheet.md)
