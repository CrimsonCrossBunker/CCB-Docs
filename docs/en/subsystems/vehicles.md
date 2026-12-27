---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: subsystems.vehicles
title: Vehicles & Parts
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/subsystems/vehicles/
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
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28subsystems.vehicles%29%3A+&body=Document+ID%3A+subsystems.vehicles%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Vehicles and Parts Manual

Think of every vehicle in CCB as a **modular grid chassis**: engines, fuel tanks, wheels, seats, and cargo boxes snap onto frame tiles as `vehicle_part` entries, and the simulation recomputes center of mass, drag, power grids, and grip from the assembled parts.

## 1. Core Concepts and C++ Locations

| Concept | Plain meaning | Authoritative C++ path (`src/domains/vehicles/`) |
| --- | --- | --- |
| Rigid-body chassis | Tracks frame grid, center of mass, drag, and power grid | `vehicle.h`, `vehicle.cpp`, `vehicle_aero_water.cpp` |
| Autodrive & appliances | Route automation and deployable vehicle appliances | `vehicle_autodrive.cpp`, `veh_appliance.h` |
| Handle retirement | Invalidates old Lua handles immediately when a vehicle splits or is destroyed | `retire_vehicle_handle_identity` (`src/scripting/lua_platform/lua_platform_handle.h`) |

## 2. Lua Example: Read Vehicle Status and Fuel

`ccb.services.vehicles` replaces retired direct methods such as `vehicle:fuel_left`:

```lua
local ccb = require("ccb")
local function check_vehicle_status(veh_handle)
    -- Query a detached vehicle snapshot (power, mass, driveline watts) and bounded fuel page
    local snap_res = ccb.services.vehicles.get(veh_handle)
    local fuel_res = ccb.services.vehicles.fuels(veh_handle)
    -- Split or destroyed vehicles immediately retire veh_handle (ok = false), so check both first
    if snap_res.ok and fuel_res.ok then
        return snap_res.value, fuel_res.value
    end
    return nil, nil
end
```

**Return notes:**
- `vehicles.get(veh_handle)`: Returns a result whose `value` holds name, prototype, position, part count, `power`, `unloaded_mass`, and `motion` (`drive_layout`, `shaft_power_watts`, `wheel_power_watts`, `driveline_efficiency`).
- `vehicles.fuels(veh_handle)`: Returns a bounded fuel page. If the vehicle has split or been destroyed, both calls safely return `ok = false`.

## 3. Road Vehicle Features at a Glance

- **Sub-tile vehicles (`"grid_scale": 8`)**: Stock vehicles use 1/8-tile placement with `"sub_size": [length, width]`, `"VEHICLE_SHELL"` bodies, openable frunks, and compact frames (`xlframe_narrow` `5x1`, `xlframe_small` `5x4`). Bare unobstructed frames can carry standing passengers.
- **Engines & gearboxes**: Engines define `idle_rpm` (default `750`), `redline_rpm`, `continuous_rpm`, and optional `typical_acceleration` benchmarks. Gearboxes support `MT` (`-` down / `=` up, stalling in tall gears), `AT`, `DCT`, `AMT` (`^` toggles `AMT-A`/`AMT-M`), and `CVT`.
- **Drivelines & tires**: Explicit `drive_layout` (`FWD`/`RWD`/`AWD`), `engine_orientation`, differentials, drive shafts, transfer cases, and shifters drive weight-transferred launch grip. Tire circumference derives from `width_mm`, `aspect_ratio`, and `rim_diameter_in` with surface-specific grip compounds.
- **Curb mass, exhausts & security**: `curb_mass` ballast applies after factory fitments and connected exhaust routing; seated shots check intact cabin glass; door-opening monsters cannot bypass locked vehicle doors.
- **Audio & Lua fields**: Soundpacks support RPM/load-layered `vehicle_engine_internal` / `vehicle_engine_external`. Lua builders accept `typical_acceleration`, `transmission`, `wheel.tire`, `front_tire`/`rear_tire`, and `direction`, while snapshots expose live `rpm` and `tire.overall_diameter_m`.

Further reading: [C++ Vehicles Subsystem](../cpp/vehicles.md) and [Services Reference](../api/lua/v1/reference/services.md).
