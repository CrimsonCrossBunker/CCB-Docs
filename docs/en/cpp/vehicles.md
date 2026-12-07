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
source_fingerprint: 9e52e4d9e4dc6221844c85481d5ca2302cd0bf4992b77eca6d4ac6ab15d7e5bb
authority: source-and-tests
verified_commit: 3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
verified_at: '2026-12-07'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 8a5bb836426c6753f69d30a9b7b6de9fe5519e52f413feb930a5215f51ffe51c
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
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
source_urls:
- path: src/domains/vehicles/vehicle.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/vehicles/vehicle.h
- path: src/domains/vehicles/vehicle.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/vehicles/vehicle.cpp
- path: src/domains/savegame/savegame_json.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/savegame/savegame_json.cpp
- path: src/legacy_frontends/veh_interact.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/legacy_frontends/veh_interact.cpp
- path: tests/vehicle_test.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tests/vehicle_test.cpp
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28cpp.vehicles%29%3A+&body=Document+ID%3A+cpp.vehicles%0ALanguage%3A+en%0AVerified+commit%3A+3f9787e8f742d65abf6a85a51a6e99ac7bec5f31%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Vehicles subsystem

## Responsibilities

`vehicle` (`src/domains/vehicles/vehicle.h`) models a rigid-body assembly of `vehicle_part` slots, covering mount coordinates, cargo/tanks, engines, batteries, controls, faults, zones, power grids, collision, aero/water drag (`vehicle_aero_water`), and `vehicle_autodrive`. Interactive UI lives quarantined in L3 `src/legacy_frontends/veh_interact.cpp`, while simulation prompts route through `ChoiceSpec` / `ChoiceSession`.

## Entry points

- Core class & domain splits: `src/domains/vehicles/vehicle.h`, `src/domains/vehicles/vehicle.cpp`, `src/domains/vehicles/vehicle_construct_parts.cpp`, `vehicle_aero_water.cpp`, `vehicle_cargo_tanks.cpp`, `vehicle_autodrive*.cpp`
- Prototypes & appliances: `src/domains/vehicles/veh_type.{h,cpp}`, `src/domains/vehicles/veh_appliance.{h,cpp}`
- L3 frontend: `src/legacy_frontends/veh_interact.cpp`
- Persistence: `src/domains/savegame/savegame_json.cpp`

## Data ownership

A `vehicle` owns its `parts` vector and contained cargo items; its hosting `submap` owns the `vehicle` instance while `map` maintains an occupancy index. `vehicle_part_location` is a checked locator rather than ownership.

## Dependencies

Depends on `map` coordinates/vehicle cache, `item_pocket`, part/type registries, fuel/energy units, `Character`, `Creature`, `clzones`, `player_activity`, and `WorldRuntime&`—with zero modal popups or render headers in L1.

## Lifecycle

Instantiated from prototypes or savegames, mutated via part installation/removal with physics cache refreshes, stepped across map tiles/collisions, split cleanly into separate owners, and retired via `retire_vehicle_handle_identity` when destroyed or split so stale Lua handles fail safely.

## Invariants

- Part mount points stay aligned with `map` vehicle cache entries; part changes invalidate power and mass caches.
- Cargo items have one authoritative owner; splitting never duplicates parts or labels.
- Autodrive and service confirmations obey non-blocking `ChoiceSpec` / `player_activity` contracts.

## Extension points

Use **Lua Platform v1** (`ccb.content.VehiclePlacement`, `VehicleSpawn`, `ccb.services.vehicles`) or static part prototypes first; place native physics/part logic in focused `src/domains/vehicles/` modules.

## Serialization

`vehicle::serialize` / `deserialize` and part persistence reside in `src/domains/savegame/savegame_json.cpp`. Derived physics and map caches rebuild on load; new part fields require legacy defaults.

## Validation

```sh
# validation: cpp-tests
./out/build/linux-tiles-sounds-x64/RelWithDebInfo/cata_test-tiles "[vehicle]" --rng-seed 20261207
```

## Performance

Vehicle movement recalculates occupied tiles and physics frequently; preserve dirty flags and avoid scanning all parts per query.

## CCB differences

CCB moved vehicle simulation into `src/domains/vehicles/`, quarantined `veh_interact.cpp` inside L3 `src/legacy_frontends/`, added installation requirement pre-snapshots, and enforces Lua handle retirement on vehicle destruction/split.
