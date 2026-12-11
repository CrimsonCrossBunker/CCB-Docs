---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: subsystems.water
title: 有限水体与环境物理系统技术手册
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/subsystems/water/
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
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28subsystems.water%29%3A+&body=Document+ID%3A+subsystems.water%0ALanguage%3A+zh_CN%0AVerified+commit%3A+3f9787e8f742d65abf6a85a51a6e99ac7bec5f31%0A%0ADescribe+the+documentation+problem%3A%0A
---

# 有限水体与环境物理系统技术手册

本手册介绍 **Cataclysm: Cleanwater Bomb（CCB）** 特色的**有限水体流体力学（`finite_water`）**、气象与天气系统（`weather` / `ccb.services.weather`）以及环境物理场扩散机制（`field` / `emit`）。

---

## 1. 有限水体物理动力学（L1 `src/domains/map/finite_water.{h,cpp}`）

在 CCB 中，水体不是无穷取用的静态贴图，而是遵循**体积守恒**的网格流体系统：

* **水源分类（`water_source_kind`）**：明确区分淡水/咸水与有限/无限来源（`none`、`fresh_infinite`、`salt_infinite`、`fresh_finite`、`salt_finite`、`conflict`）。
* **水道连通与重力流动**：`finite_water` 追踪连通沟渠、低洼聚水、抽水泵汲取耗竭、降雨回补与阻水建筑（密闭门/防洪堤）。
* **回合推进与独立测试**：有限水体步进在 `TurnScheduler` 的 `world_systems` 阶段运行，不依赖全局 `g->`，并由 `tests/finite_water_test.cpp` 验证边界与守恒逻辑。

---

## 2. 气象模拟与 Lua Platform v1 天气接口

`src/domains/worldgen/weather.cpp` 与 `WorldRuntime` 维护动态气压、温度、风速风向与降水。Lua Mod 通过 `ccb.services.weather` 读取当前快照或有界预报页面（已替代旧版 `game.weather.get_storm_forecast`）：

```lua
local ccb = require("ccb")

local function check_storm_alert()
    local cur = ccb.services.weather.current()
    local page = ccb.services.weather.forecast({ limit = 6 })
    if cur.lightning_active or cur.wind_speed_mph >= 35 then
        ccb.services.message("气象警报：检测到强对流或大风天气。")
    end
    return cur, page
end
```

---

## 3. 环境物理场扩散（`src/domains/map/field.cpp` & `emit.cpp`）

火焰（`fd_fire`）、浓烟（`fd_smoke`）、毒气与酸液等物理场通过 `field_entry` 与 `emit` 在三维网格间按温度、风向、遮挡和衰减速率演化，并在 `WorldMutationLog` 中记录关键地块变化供前端与联机消费。

更多地图与环境底层细节请见 [C++ Map 子系统](../cpp/map.md)与 [Platform v1 服务参考](../api/lua/v1/reference/services.md)。
