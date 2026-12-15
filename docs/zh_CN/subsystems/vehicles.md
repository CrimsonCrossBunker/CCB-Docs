---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: subsystems.vehicles
title: 车辆动力学与模块化部件系统技术手册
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
- src/domains/vehicles/vehicle.h
- src/domains/vehicles/vehicle.cpp
- src/domains/vehicles/veh_appliance.h
- src/scripting/lua_platform/lua_platform_handle.h
- data/lua/types/ccb_platform_v1.d.lua
source_symbols:
- class vehicle
- retire_vehicle_handle_identity
- CcbVehiclesApi.get
- CcbVehiclesApi.fuels
source_queries: []
source_fingerprint: 94c9c5da0d4ab1edbf3d65a38abad16e7ba16f7d0f9a856b2790be69aa0eece4
authority: source-and-tests
verified_commit: 3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
verified_at: '2026-12-07'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 496b71597af254c655a1b3308a0d2dde97ef8ed60813faa46960e7ab2868688f
prerequisites:
- architecture.overview
depends_on:
- cpp.vehicles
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/subsystems/vehicles/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/subsystems/vehicles/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/subsystems/vehicles/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/subsystems/vehicles/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
source_urls:
- path: src/domains/vehicles/vehicle.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/vehicles/vehicle.h
- path: src/domains/vehicles/vehicle.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/vehicles/vehicle.cpp
- path: src/domains/vehicles/veh_appliance.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/vehicles/veh_appliance.h
- path: src/scripting/lua_platform/lua_platform_handle.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/scripting/lua_platform/lua_platform_handle.h
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/data/lua/types/ccb_platform_v1.d.lua
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28subsystems.vehicles%29%3A+&body=Document+ID%3A+subsystems.vehicles%0ALanguage%3A+zh_CN%0AVerified+commit%3A+3f9787e8f742d65abf6a85a51a6e99ac7bec5f31%0A%0ADescribe+the+documentation+problem%3A%0A
---

# 车辆动力学与模块化部件系统技术手册

本手册介绍 **Cataclysm: Cleanwater Bomb（CCB）** 在 L1（`src/domains/vehicles/`）的车辆刚体与动力架构、模块化部件槽位（`vehicle_part`），以及 **Lua Platform v1（`ccb.services.vehicles`）** 句柄与快照查询契约。

---

## 1. 车辆刚体与模块化部件架构（L1 `src/domains/vehicles/`）

* **刚体多体结构（`vehicle.h` / `vehicle.cpp`）**：车辆由安装在网格坐标上的底盘框架与 `vehicle_part` 构成；动态维护质心、质量分布、空气动力学阻力、水陆阻力（`vehicle_aero_water.cpp`）及供电网络。
* **模块化部件与载具电器**：涵盖引擎、蓄电池/发电机、车载净水箱、货箱、装甲与自动驾驶（`vehicle_autodrive.cpp`）及可部署电器（`veh_appliance.cpp`）。
* **交互与身份边界**：所有车辆交互门禁通过 `ChoiceSpec` / `ChoiceSession` 完成而不直接弹窗；Lua 端持有的车辆与部件均通过代际检查的 `GameHandle` 保护，当载具解体（split）或摧毁时通过 `retire_vehicle_handle_identity` 立即使旧句柄失效。

---

## 2. Lua Platform v1 车辆服务接口（`ccb.services.vehicles`）

使用 `ccb.services.vehicles` 读取载具快照、零件分页与燃料/电量状态（取代已移除的 `vehicle:fuel_left` 全局方法）：

```lua
local ccb = require("ccb")

local function check_vehicle_status(veh_handle)
    local snap_res = ccb.services.vehicles.get(veh_handle)
    local fuel_res = ccb.services.vehicles.fuels(veh_handle)
    if snap_res.ok and fuel_res.ok then
        return snap_res.value, fuel_res.value
    end
    return nil, nil
end
```

---

## 3. 道路载具动力总成、传动轴系、轮胎与排气系统

* **亚格载具（`"grid_scale": 8`）与小型管状车架**：标准载具在 `(0, 0)` 局部坐标下按 `1/8` 格坐标装配，部件通过 `"sub_size": [length, width]` 定义旋转前的占用尺度；新增 `"VEHICLE_SHELL"` 外壳体、可开启前备箱（frunk）与紧凑车架（`xlframe_narrow` `5x1`、`xlframe_small`/`foldxlframe_small` `5x4`）。无遮挡的结构裸车架可在亚格载具上作为乘客站立位，而无需为车架添加 `BOARDABLE`。
* **变速箱与齿比模型（`TRANSMISSION`）**：引擎支持 `idle_rpm`（默认 `750`）、`redline_rpm`、`continuous_rpm`、分段扭矩曲线及参考标定 `typical_acceleration`（`mass_kg`、`zero_to_100_kmh_seconds`、`transmission`）。变速箱支持 `MT`（`-` 降档/`=` 升档，高档起步熄火与机械超转损伤）、`AT`、`DCT`、`AMT`（`^` 控制菜单切换 `AMT-A`/`AMT-M`）与无级 `CVT`（`cvt_min_ratio`/`cvt_max_ratio`）。
* **物理传动系与安装方向**：通过 `drive_layout`（`FWD`/`RWD`/`AWD`）、`engine_orientation`（`longitudinal`/`transverse`）、`gear_selector`（`floor`/`column`）、`SELECTABLE_ORIENTATION`（`0°`/`90°`）与实体部件 `axle_differential`、`drive_shaft`、`transfer_case`、`gear_shifter*` 装配传动系（已装配物理传动件的载具记录 `DRIVELINE_REQUIRED` 标签）。起步抓地力随前/后驱动轴与重心载荷转移计算。
* **轮胎几何与配方（`"tire"` + `front_tire`/`rear_tire`）**：依据 `width_mm`、`aspect_ratio`、`rim_diameter_in` 计算完整轮胎周长，并按橡胶配方区分 `rolling_coefficient` 及分路面 `dry_grip`/`wet_grip`/`offroad_grip`/`ice_grip`。
* **整备质量配重与连通排气**：原厂轮胎与连通排气管（`exhaust_pipe`、`exhaust_pipe_short`、`muffler_motorcycle`）装配完毕后再计算 `curb_mass` 配重（配备 `atlas_cabin_hvac` 的原型不再重复安装 `integrated_cooler`）。
* **乘员舱玻璃与门锁安全**：乘员在车内射击准确检测座舱车窗足迹（跳过降下、破碎或随车门开启的玻璃）；可开门的怪物无法解锁载具门锁，打开联动面板也不会隐式解锁其他锁定车门。
* **引擎音效接口与 Lua Platform v1**：音效包支持 `vehicle_engine_internal`/`vehicle_engine_external`（`<engine_id>/<state>/<low|mid|high>` 分频段与 `shift`/`start`/`stop` 瞬态），同时兼容旧版连续变调回退。在 `ccb.content.VehiclePart`/`Vehicle` 中可声明 `typical_acceleration`、`transmission`、`wheel.tire`、`front_tire`/`rear_tire` 与 placement `direction`；`ccb.services.vehicles` 快照暴露实时 `rpm`、`drive_layout`、`shaft_power_watts`、`wheel_power_watts`、`driveline_efficiency`、`direction_degrees` 与 `tire.overall_diameter_m`。

关于载具分裂、脏标记缓存、存档持久化与 C++ 扩展点，请参阅 [C++ Vehicle 子系统](../cpp/vehicles.md)与 [Platform v1 服务参考](../api/lua/v1/reference/services.md)。
