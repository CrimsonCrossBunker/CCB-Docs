---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: subsystems.water
title: 有限水体与环境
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/subsystems/water/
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
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28subsystems.water%29%3A+&body=Document+ID%3A+subsystems.water%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# 有限水体与环境物理系统技术手册

在传统同类游戏里，一个小水坑能无限装满一千个水桶。**CCB 最大的不同是水有“真实的账本”**：水坑蓄水量有限，抽干就会见底；挖通水渠水会往低处流；下雨则会慢慢把水补回来。

## 1. 有限水体、天气与物理场各自在哪

| 系统 | 大白话职责 | C++ 权威路径 |
| --- | --- | --- |
| 有限水体 | 区分水源类型、跟踪挖通的沟渠、计算体积守恒与水泵抽排 | `src/domains/map/finite_water.{h,cpp}` |
| 天气模拟 | 计算气压、温度、风速风向、闪电与降水 | `src/domains/worldgen/weather.cpp` |
| 环境物理场 | 火焰、浓烟、毒气和酸液在格子间的扩散与消散 | `src/domains/map/field.cpp`、`emit.cpp` |

### 水源类型（`water_source_kind`）
- `none`：没有水源（干渠）。
- `fresh_infinite` / `salt_infinite`：无限淡水 / 无限咸水（如大海或大型自然水源）。
- `fresh_finite` / `salt_finite`：有限淡水 / 有限咸水（抽干即竭，靠降水等补给）。
- `conflict`：同时连到了淡水和咸水等冲突水源。

这些计算都在回合循环的 `world_systems` 阶段推进，不依赖全局 `g->`，并由 `tests/finite_water_test.cpp` 验证水量守恒。

## 2. Lua 示例：读取当前天气并拉取预报

```lua
local ccb = require("ccb")
local function check_storm_alert()
    -- 读取当前天气快照（温度单位 °C，风速单位 mph）
    local cur = ccb.services.weather.current()
    -- 拉取未来 6 条天气预报分页（limit 允许范围 0..168）
    local page = ccb.services.weather.forecast({ limit = 6 })
    -- 出现闪电或风速达到 35 mph 时向玩家消息栏发送预警
    if cur.lightning_active or cur.wind_speed_mph >= 35 then
        ccb.services.message("气象警报：检测到雷暴或强风。")
    end
    return cur, page
end
```

**字段与参数说明：**
- `ccb.services.weather.current()`：直接返回当前天气快照，常用字段有 `temperature_c`（摄氏度）、`wind_speed_mph`（风速）、`wind_direction_degrees`（风向）、`lightning_active`（是否闪电）。
- `ccb.services.weather.forecast(options)`：拉取有界预报分页；`limit` 范围是 `0..168`，还可选 `start`、`position`、`step`（1 分钟到 24 小时）。
- `ccb.services.message(text)`：向玩家消息栏发送提示文本。旧版 `game.weather.get_storm_forecast` 已移除。

延伸阅读：[C++ Map 子系统](../cpp/map.md)、[服务字典参考](../api/lua/v1/reference/services.md)。
