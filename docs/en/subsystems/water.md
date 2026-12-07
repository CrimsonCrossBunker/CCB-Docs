---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: subsystems.water
title: Finite Water and Environment Manual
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
- src/domains/map/finite_water.h
- src/domains/map/finite_water.cpp
- src/domains/map/field.cpp
- src/domains/worldgen/weather.cpp
- data/lua/types/ccb_platform_v1.d.lua
source_symbols:
- water_source_kind
- CcbWeatherApi.current
- CcbWeatherApi.forecast
source_queries: []
source_fingerprint: 02ab2d88f965b580fd8852d10713caef257f94996d76ebd2f4307ad61d5d6704
authority: source-and-tests
verified_commit: 3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
verified_at: '2026-12-07'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 050e9b7f3c4b61ae2189e5f34d4f2bfe45a91faff2b01f4124b734bd7a0b33fc
prerequisites:
- architecture.overview
depends_on:
- cpp.map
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/subsystems/water/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/subsystems/water/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/subsystems/water/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/subsystems/water/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
source_urls:
- path: src/domains/map/finite_water.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/map/finite_water.h
- path: src/domains/map/finite_water.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/map/finite_water.cpp
- path: src/domains/map/field.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/map/field.cpp
- path: src/domains/worldgen/weather.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/worldgen/weather.cpp
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/data/lua/types/ccb_platform_v1.d.lua
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28subsystems.water%29%3A+&body=Document+ID%3A+subsystems.water%0ALanguage%3A+en%0AVerified+commit%3A+3f9787e8f742d65abf6a85a51a6e99ac7bec5f31%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Finite Water and Environment Manual

This manual documents **Cataclysm: Cleanwater Bomb (CCB)**'s mass-conserving **Finite Water System (`finite_water`)**, weather simulation (`weather` / `ccb.services.weather`), and environmental field diffusion (`field` / `emit`).

---

## 1. Finite Water Hydrodynamics (L1 `src/domains/map/finite_water.{h,cpp}`)

Unlike static infinite water tiles, CCB models surface and channeled water with explicit volume conservation:

* **Source classification (`water_source_kind`)**: Distinguishes `none`, `fresh_infinite`, `salt_infinite`, `fresh_finite`, `salt_finite`, and `conflict` sources.
* **Channel routing & drainage**: `finite_water` traces excavated waterways, gravity-driven flow across z-levels, pump depletion, rainfall replenishment, and sealed flood barriers.
* **Turn execution & testing**: Hydrodynamic steps execute inside `TurnScheduler`'s `world_systems` phase without touching global `g->`, covered by `tests/finite_water_test.cpp`.

---

## 2. Weather Simulation & Lua Platform v1 Weather API

`src/domains/worldgen/weather.cpp` and `WorldRuntime` manage pressure, temperature, wind, and precipitation. Lua mods query bounded weather snapshots and forecasts via `ccb.services.weather` (replacing retired `game.weather.get_storm_forecast`):

```lua
local ccb = require("ccb")

local function check_storm_alert()
    local cur = ccb.services.weather.current()
    local page = ccb.services.weather.forecast({ limit = 6 })
    if cur.lightning_active or cur.wind_speed_mph >= 35 then
        ccb.services.message("Weather alert: severe convection or high winds detected.")
    end
    return cur, page
end
```

---

## 3. Environmental Field Diffusion (`src/domains/map/field.cpp` & `emit.cpp`)

Fire (`fd_fire`), smoke (`fd_smoke`), toxic vents, and acid fields propagate via `field_entry` and `emit` rules across 3D tiles, recording tile changes through `WorldMutationLog` for frontend and multiplayer consumers.

See [C++ Map Subsystem](../cpp/map.md) and [Platform v1 Services Reference](../api/lua/v1/reference/services.md).
