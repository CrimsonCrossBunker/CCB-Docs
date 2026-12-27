---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: cpp.vehicles
title: Vehicles subsystem
language: en
status: active
doc_type: reference
audiences:
- experienced-contributor
- maintainer
- mod-author
- api-user
owners:
- CCB maintainers
reviewers:
- Documentation reviewers
review_interval_days: 120
last_human_reviewer: LYHGLYTX
source_paths:
- src/domains/vehicles/vehicle.h
- src/domains/vehicles/vehicle.cpp
- src/domains/savegame/savegame_json.cpp
- src/legacy_frontends/veh_interact.cpp
- tests/vehicle_test.cpp
source_symbols:
- class vehicle
source_queries: []
source_fingerprint: ef42f51b6c3db52cd12352a4bf9d71e3c0a8d5a16216b38bbcb8d1d407fc0345
authority: source-and-tests
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 813637a350fa3b83e10bfb8e39c30128800801b217a97033002c54925d0abc4e
prerequisites:
- cpp.map
- cpp.items
depends_on: []
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: CCB contributors; see source paths and Git history.
example_validation_ids:
- cpp-tests
api_version: null
deprecated: false
deprecation_replacement: null
risk_group: cpp-vehicles
risk_level: normal
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/cpp/vehicles/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/vehicles/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/cpp/vehicles/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/vehicles/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: src/domains/vehicles/vehicle.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/vehicles/vehicle.h
- path: src/domains/vehicles/vehicle.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/vehicles/vehicle.cpp
- path: src/domains/savegame/savegame_json.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/savegame/savegame_json.cpp
- path: src/legacy_frontends/veh_interact.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/legacy_frontends/veh_interact.cpp
- path: tests/vehicle_test.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tests/vehicle_test.cpp
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28cpp.vehicles%29%3A+&body=Document+ID%3A+cpp.vehicles%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Vehicles subsystem

## What it does (in 3 sentences)

The Vehicles subsystem turns frames, wheels, engines, tanks, batteries, cargo racks, and appliances into a single drivable, crashable, modifiable "building-block machine."
It handles part installation, fuel burn, aero and water drag, power grids, collisions, splitting, and autodrive, while keeping interactive menus isolated in the UI layer so simulation rules never mix with popups.
If you only want to spawn a vehicle or read its fuel from Lua, start with the [Vehicles subsystem overview](../subsystems/vehicles.md) and the [Lua API cheatsheet](../api/lua/v1/cheatsheet.md) instead of reading C++ internals.

## Common tasks and source entry points

- **Change vehicle physics, part installation, or splitting**: start with `class vehicle` (`src/domains/vehicles/vehicle.h`, `vehicle.cpp`). Part install/removal checks live in `vehicle_construct_parts.cpp`, aero and water drag in `vehicle_aero_water.cpp`, cargo and tanks in `vehicle_cargo_tanks.cpp`, and damage/repair in `vehicle_damage_repair.cpp`.
- **Change autodrive or vehicle appliances**: routing and control live in `vehicle_autodrive.cpp`, `vehicle_autodrive_nav.cpp`, and `vehicle_autodrive_control.cpp`; appliances and part prototypes live in `veh_appliance.{h,cpp}` and `veh_type.{h,cpp}`.
- **Inspect the modification menu or material pre-checks**: the UI lives in L3 `src/legacy_frontends/veh_interact.cpp`. Its `installation_requirement_availability` helper (declared in `src/legacy_frontends/menus/veh_interact.h`) snapshots available component types once so missing parts are skipped quickly without rescanning every item on every part.
- **Read or place vehicles from Lua**: use `ccb.content.VehiclePlacement` / `VehicleSpawn` for static placement and `ccb.services.vehicles` (`definitions`, `definition`, `get`, `parts`, `fuels`) at runtime.

## Key rules and pitfalls

- **Invalidate caches whenever parts change**: mass, center of gravity, power, and map occupancy are cached. Editing `parts` directly without invalidating derived caches causes phantom collisions or stale power figures.
- **Never duplicate items when splitting**: when a vehicle breaks apart into two vehicles, every cargo item must keep a single owner without copying parts or labels.
- **Retire old Lua handles on destroy or split**: `retire_vehicle_handle_identity` (`src/scripting/lua_platform/handle/handle_identity.cpp`) invalidates handles immediately so scripts cannot touch a removed vehicle.
- **Never pop blocking dialogs from L1**: `src/domains/vehicles/` cannot call `uilist` or `popup`. Confirmation prompts (such as autodrive prompts) route through non-blocking `ChoiceSpec` / `ChoiceSession`.
- **Do not confuse `vehicle_part_location` with a part pointer**: `vpart_location` in `src/domains/vehicles/vehicle_part_location.cpp` is the static registry of mounting slot categories (such as "under" or "roof"), not a per-vehicle runtime handle.

## Engineering details (persistence / performance / verification)

### Ownership, dependencies, and lifecycle

- **Ownership**: each loaded `submap` owns its `vehicle` instances while `map` keeps an occupancy cache. A `vehicle` owns its `parts` vector and contained cargo items.
- **Dependencies**: `map` coordinates and vehicle cache, `item_pocket`, part/type registries, fuel/energy units, `Character`, `Creature`, `clzones`, `player_activity`, and `WorldRuntime&`.
- **Lifecycle**: constructed from prototypes or saves -> mutated via part install/removal with cache refreshes -> moved and collided across `map` -> split into independent instances or retired via `retire_vehicle_handle_identity` when destroyed.

### Persistence and performance

- **Persistence**: `vehicle::serialize` / `deserialize` and part persistence live in `src/domains/savegame/savegame_json.cpp`. Derived physics and map caches rebuild on load; new persistent fields need safe defaults for older saves.
- **Performance**: every tile of movement updates occupancy and physics state. Keep dirty flags granular so routine queries do not rescan all `parts`.

### Verification

```sh
# validation: cpp-tests
./out/build/linux-tiles-sounds-x64/RelWithDebInfo/cata_test-tiles "[vehicle]" --rng-seed 20261207
```

<details>
<summary>CCB differences from upstream</summary>

CCB moved vehicle simulation into `src/domains/vehicles/`, quarantined `veh_interact.cpp` in L3 `src/legacy_frontends/`, added installation requirement pre-snapshots, and enforces Lua `GameHandle` retirement on vehicle destruction or split.

</details>
