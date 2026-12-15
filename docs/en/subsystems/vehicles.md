---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: subsystems.vehicles
title: Vehicles and Parts Manual
language: en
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/subsystems/vehicles/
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
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28subsystems.vehicles%29%3A+&body=Document+ID%3A+subsystems.vehicles%0ALanguage%3A+en%0AVerified+commit%3A+3f9787e8f742d65abf6a85a51a6e99ac7bec5f31%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Vehicles and Parts Manual

This manual covers **Cataclysm: Cleanwater Bomb (CCB)**'s L1 vehicle rigid-body physics and modular part architecture (`src/domains/vehicles/`), along with **Lua Platform v1 (`ccb.services.vehicles`)** generation-checked handles and snapshots.

---

## 1. Rigid-Body & Modular Part Architecture (L1 `src/domains/vehicles/`)

* **Multi-part rigid body (`vehicle.h` / `vehicle.cpp`)**: Vehicles combine mounted chassis frames and `vehicle_part` slots, dynamically caching center of mass, mass distribution, aerodynamic/water drag (`vehicle_aero_water.cpp`), and power grids.
* **Modular components & appliances**: Covers engines, batteries/alternators, liquid tanks, cargo, armor, autodrive (`vehicle_autodrive.cpp`), and deployable appliances (`veh_appliance.cpp`).
* **Interactive & handle boundaries**: Vehicle service prompts route through `ChoiceSpec` / `ChoiceSession` without modal UI calls in L1. Lua vehicle and part `GameHandle` values are generation-checked and invalidated immediately on destruction or split via `retire_vehicle_handle_identity`.

---

## 2. Lua Platform v1 Vehicle Services (`ccb.services.vehicles`)

Use `ccb.services.vehicles` to inspect detached vehicle snapshots, part pages, and fuel/battery inventories (replacing retired direct methods like `vehicle:fuel_left`):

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

## 3. Road Vehicle Powertrains, Drivelines, Tires & Exhaust Systems

* **Sub-tile vehicles (`"grid_scale": 8`) & tubular frames**: Stock vehicles use 1/8-tile coordinates around `(0, 0)` with `"sub_size": [length, width]` footprints, `"VEHICLE_SHELL"` outer bodies, openable frunks/`ENGINE_HOOD` panels, and compact frames (`xlframe_narrow` `5x1`, `xlframe_small`/`foldxlframe_small` `5x4`). Unobstructed bare structural frames provide standing passenger mounts on sub-tile vehicles without marking frames `BOARDABLE`.
* **Transmissions & gearing (`TRANSMISSION`)**: Engines model `idle_rpm` (default `750`), `redline_rpm`, `continuous_rpm`, piecewise torque curves, and optional `typical_acceleration` benchmarks (`mass_kg`, `zero_to_100_kmh_seconds`, `transmission`). Supported gearbox types are `MT` (manual `-` down / `=` up, stall risk in tall gears, mechanical over-rev damage), `AT`, `DCT`, `AMT` (`^` menu switches `AMT-A`/`AMT-M`), and continuous `CVT` (`cvt_min_ratio`/`cvt_max_ratio`).
* **Physical drivelines & orientation**: `drive_layout` (`FWD`/`RWD`/`AWD`), `engine_orientation` (`longitudinal`/`transverse`), `gear_selector` (`floor`/`column`), `SELECTABLE_ORIENTATION` (`0°`/`90°`), `axle_differential`, `drive_shaft`, `transfer_case`, and `gear_shifter*` assemble explicit mechanical drivelines (`DRIVELINE_REQUIRED` saved tag). Acceleration transfers launch grip rearward between front/rear driven axles.
* **Tires (`"tire"` + `front_tire`/`rear_tire`)**: Full circumference is computed from `width_mm`, `aspect_ratio`, and `rim_diameter_in`; compounds (`all_season`, `summer`, `performance`, `semi_slick`, `slick`, `winter`, `all_terrain`, `mud_terrain`) specify `rolling_coefficient` and surface-dependent `dry_grip`/`wet_grip`/`offroad_grip`/`ice_grip`.
* **Curb-mass ballast & connected exhausts**: `curb_mass` ballast applies after factory fitments (`atlas_cabin_hvac` replaces duplicate `integrated_cooler`) and connected combustion exhaust routing (`exhaust_pipe`, `exhaust_pipe_short`, `muffler_motorcycle`).
* **Cabin glass & door locks**: Seated occupant shots trace cabin glass footprints accurately (skipping rolled-down/broken/open-panel glass). Monsters able to open doors cannot unlock vehicle locks, and opening linked panels never unlocks adjacent locked doors implicitly.
* **Audio interfaces & Lua Platform v1**: Soundpacks can author RPM/load-layered `vehicle_engine_internal`/`vehicle_engine_external` (`<engine_id>/<state>/<low|mid|high>`, shift/start/stop transients) with legacy loop pitch fallbacks. In Lua (`ccb.content.VehiclePart` / `Vehicle`), configure `typical_acceleration`, `transmission`, `wheel.tire`, `front_tire`/`rear_tire`, and `VehiclePartPlacementOptions.direction`; detached snapshots in `ccb.services.vehicles` expose live `rpm`, `drive_layout`, `shaft_power_watts`, `wheel_power_watts`, `driveline_efficiency`, `direction_degrees`, and `tire.overall_diameter_m`.

See [C++ Vehicles Subsystem](../cpp/vehicles.md) and [Platform v1 Services Reference](../api/lua/v1/reference/services.md).
