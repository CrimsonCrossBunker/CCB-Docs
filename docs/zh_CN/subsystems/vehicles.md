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
translation_source_fingerprint: 069b9ecc8490d5c297fdaccf445f645f98e6f550bffcd4df9aff21dd9650ad4b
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

关于载具分裂、脏标记缓存、存档持久化与 C++ 扩展点，请参阅 [C++ Vehicle 子系统](../cpp/vehicles.md)与 [Platform v1 服务参考](../api/lua/v1/reference/services.md)。
