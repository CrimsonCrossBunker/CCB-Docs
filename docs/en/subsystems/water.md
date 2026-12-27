---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: subsystems.water
title: Finite Water & Physics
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
source_fingerprint: 22e471382d3eb6ca93e42d38c3998a29f35bcca2834aa9a34790eb9b84175dcc
authority: source-and-tests
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 614e5e51bcd56d6c13d56b241a9e4d18b67941a601c2c7c19def4ec604b02ebd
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
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: src/domains/map/finite_water.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/map/finite_water.h
- path: src/domains/map/finite_water.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/map/finite_water.cpp
- path: src/domains/map/field.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/map/field.cpp
- path: src/domains/worldgen/weather.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/worldgen/weather.cpp
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28subsystems.water%29%3A+&body=Document+ID%3A+subsystems.water%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Finite Water and Environment Manual

In traditional roguelikes, a tiny puddle can fill a thousand buckets forever. **CCB keeps an honest water ledger instead**: finite pools run dry when pumped out, dug channels route water downhill by gravity, and rain replenishes reserves over time.

## 1. Where Each System Lives

| System | Plain job | Authoritative C++ path |
| --- | --- | --- |
| Finite water | Classifies sources, traces channels, conserves volume, handles pumps | `src/domains/map/finite_water.{h,cpp}` |
| Weather simulation | Tracks pressure, temperature, wind, lightning, and rain | `src/domains/worldgen/weather.cpp` |
| Environmental fields | Diffuses fire, smoke, gas, and acid across 3D tiles | `src/domains/map/field.cpp`, `emit.cpp` |

### Water Source Kinds (`water_source_kind`)
- `none`: No connected source (dry channel).
- `fresh_infinite` / `salt_infinite`: Unlimited fresh or salt water sources.
- `fresh_finite` / `salt_finite`: Finite pools that deplete when drawn down.
- `conflict`: Connected to conflicting source types (e.g., fresh and salt mixed).

All flow updates step inside `TurnScheduler`'s `world_systems` phase without touching `g->`, backed by `tests/finite_water_test.cpp`.

## 2. Lua Example: Check Current Weather and Forecast

```lua
local ccb = require("ccb")
local function check_storm_alert()
    -- Read the detached current weather snapshot (temperature in °C, wind speed in mph)
    local cur = ccb.services.weather.current()
    -- Fetch a bounded forecast page capped at 6 entries (limit accepts 0..168)
    local page = ccb.services.weather.forecast({ limit = 6 })
    -- Post a player log warning when lightning is active or wind reaches 35 mph
    if cur.lightning_active or cur.wind_speed_mph >= 35 then
        ccb.services.message("Weather alert: lightning or high winds.")
    end
    return cur, page
end
```

**Parameters and fields:**
- `ccb.services.weather.current()`: Returns a detached weather snapshot containing `temperature_c`, `wind_speed_mph`, `wind_direction_degrees`, and `lightning_active`.
- `ccb.services.weather.forecast(options)`: Returns a bounded forecast page; `limit` accepts `0..168`, with optional `start`, `position`, and `step` (`1 min` to `24 h`).
- `ccb.services.message(text)`: Posts a message to the player log. Legacy `game.weather.get_storm_forecast` is retired.

Further reading: [C++ Map Subsystem](../cpp/map.md) and [Services Reference](../api/lua/v1/reference/services.md).
