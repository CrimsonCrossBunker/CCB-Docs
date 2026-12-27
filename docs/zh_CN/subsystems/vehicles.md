---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: subsystems.vehicles
title: 车辆与部件系统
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
source_fingerprint: 096a84fef131f9063a9399dec87a54c77650cffee7f38f8c5153e71507c386dc
authority: source-and-tests
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 69b3caddbb44e0b4a505a95b54a9c3a5df676490ea96866e66a14673d1c899eb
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
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: src/domains/vehicles/vehicle.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/vehicles/vehicle.h
- path: src/domains/vehicles/vehicle.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/vehicles/vehicle.cpp
- path: src/domains/vehicles/veh_appliance.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/vehicles/veh_appliance.h
- path: src/scripting/lua_platform/lua_platform_handle.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_handle.h
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28subsystems.vehicles%29%3A+&body=Document+ID%3A+subsystems.vehicles%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# 车辆动力学与模块化部件系统技术手册

把 CCB 里的每辆车想成一张**乐高底盘图纸**：车架是一个个网格坐标，引擎、油箱、轮子、座椅和货箱都是扣在格子上的积木（`vehicle_part`）。引擎会实时算出整辆车的重心、阻力、电力和抓地力。

## 1. 核心概念与 C++ 源码位置

| 概念 | 大白话作用 | C++ 权威路径（`src/domains/vehicles/`） |
| --- | --- | --- |
| 整车刚体 | 维护底盘框架、质心、质量分布、水陆阻力和供电网 | `vehicle.h`、`vehicle.cpp`、`vehicle_aero_water.cpp` |
| 自动驾驶与电器 | 管自动驾驶路径规划与可部署家用电器 | `vehicle_autodrive.cpp`、`veh_appliance.h` |
| 句柄安全注销 | 车子被撞散或拆毁时立刻作废旧 Lua 句柄，防止闪退 | `retire_vehicle_handle_identity`（`src/scripting/lua_platform/lua_platform_handle.h`） |

## 2. Lua 示例：读取载具状态和燃料

`ccb.services.vehicles` 替代了旧版直接挂在车对象上的 `vehicle:fuel_left` 方法：

```lua
local ccb = require("ccb")
local function check_vehicle_status(veh_handle)
    -- 读取整车只读快照（电量、整备质量、功率等，功率单位为瓦 watts）与有界燃料列表
    local snap_res = ccb.services.vehicles.get(veh_handle)
    local fuel_res = ccb.services.vehicles.fuels(veh_handle)
    -- 载具被拆毁或撞裂成多段后旧句柄会立即作废（ok = false），必须先校验再读 value
    if snap_res.ok and fuel_res.ok then
        return snap_res.value, fuel_res.value
    end
    return nil, nil
end
```

**返回值说明：**
- `vehicles.get(veh_handle)`：结果表 `value` 是只读快照，包含车名、原型、坐标、部件数、电量表 `power`、整备重量 `unloaded_mass`，以及 `motion`（含 `drive_layout`、`shaft_power_watts`、`wheel_power_watts`、`driveline_efficiency`）。
- `vehicles.fuels(veh_handle)`：返回有界的燃料分页结果；如果车子已被拆毁或分裂，两个调用都会安全返回 `ok = false`。

## 3. 道路载具进阶特性速查

- **精细网格（`"grid_scale": 8`）**：标准车辆支持按 `1/8` 格坐标拼装（用 `"sub_size": [长, 宽]` 描述部件尺寸），并新增 `"VEHICLE_SHELL"` 外壳、前备箱和紧凑型管状车架（如 `xlframe_narrow` `5x1`、`xlframe_small` `5x4`）。无遮挡裸车架可作为站立乘员位。
- **变速箱与引擎**：引擎支持 `idle_rpm`（默认 `750`）、`redline_rpm`、`continuous_rpm` 和参考标定 `typical_acceleration`；变速箱支持手动 `MT`（`-` 降档/`=` 升档，高档起步会熄火）、自动 `AT`、`DCT`、`AMT`（`^` 切换自动/手动）与 `CVT`。
- **物理传动系与轮胎**：支持 `drive_layout`（`FWD`/`RWD`/`AWD`）、`engine_orientation`、差速器、传动轴、分动箱与换挡杆，起步抓地力随前后轴载荷转移变化。轮胎按 `width_mm`、`aspect_ratio`、`rim_diameter_in` 算周长，并按配方区分干地/湿地/越野/冰面抓地力。
- **配重、排气与安全**：原厂轮胎与连通排气管装完后再算 `curb_mass` 配重；车内射击会准确判定未降下/未破碎的车窗；能开门的怪物不会直接解锁锁住的车门。
- **音效与 Lua 字段**：音效包支持按转速/负载分层的 `vehicle_engine_internal` / `vehicle_engine_external`；Lua 定义侧支持 `typical_acceleration`、`transmission`、`wheel.tire`、`front_tire`/`rear_tire` 与 `direction`，查询快照还会返回 `rpm` 与 `tire.overall_diameter_m`。

延伸阅读：[C++ Vehicles 子系统](../cpp/vehicles.md)、[服务字典参考](../api/lua/v1/reference/services.md)。
