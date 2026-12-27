---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: api.lua.v1.reference.services-utility
title: 时间、弹窗与工具
language: zh_CN
status: active
doc_type: generated-api
audiences:
- mod-author
- api-user
- experienced-contributor
owners:
- CCB Lua API maintainers
reviewers:
- Documentation reviewers
- Lua API reviewers
review_interval_days: 30
last_human_reviewer: LYHGLYTX
source_paths:
- data/lua/reference/ccb_platform_api_v1.json
- data/lua/types/ccb_platform_v1.d.lua
source_symbols:
- CcbPlatformV1
- ModDefinition
source_queries: []
source_fingerprint: 319bc9dc97be7e8e8782cebe3c1fbfb2a47a80571a14c49d66fe0f2ddc92a81f
authority: api-contract
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: true
generated_by: scripts/generate_lua_platform_v1_reference.py
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 64348747467045b4b2c11df21948e88c1d2fddcf239efdbe6299712f957f457c
prerequisites:
- api.lua.v1.index
depends_on: []
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: Generated from CCB Lua Platform v1 contracts; CCB contributors retain source attribution.
example_validation_ids: []
api_version: '1'
deprecated: false
deprecation_replacement: null
risk_group: lua-api
risk_level: high
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/reference/services-utility/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/reference/services-utility/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/api/lua/v1/reference/services-utility/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/reference/services-utility/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: data/lua/reference/ccb_platform_api_v1.json
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/reference/ccb_platform_api_v1.json
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28api.lua.v1.reference.services-utility%29%3A+&body=Document+ID%3A+api.lua.v1.reference.services-utility%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# 时间、弹窗与工具

时间与单位、随机数、常量与枚举、读写变量、序列化、提示消息、音效、贴图和设置查询。

[Mod API 首页](../index.md) · [常用写法速查](../cheatsheet.md) · [游戏事件列表](../hooks-reference.md) · [全部类与函数索引](class-index.md) · 配套教程: [给游戏写逻辑](../../../../mods/scripting-and-services.md)

<!-- ccb-lua-api-v1-summary: total_classes=1494 total_functions=2098 volume_classes=42 volume_functions=113 -->

> **小提醒：** 大多数操作函数返回带 `ok = true/false` 的结果（`CcbResult`）；`nearby` / `visible_monsters` 这类查询成功时直接返回列表表，出错时才返回 `{ ok = false, error = ... }`。详情见 [接口返回值与常见坑](services-contracts.md)。

**生成安全的确定性随机整数并输出提示**

```lua
local ccb = require("ccb")
local res = ccb.services.random.int(1, 6)
if res.ok then
    ccb.services.message("掷出了：" .. tostring(res.value))
end
```

## 本页包含的子模块

| 子模块 | 用途说明 | 函数数 |
| --- | --- | --- |
| [<code>ccb.services.time</code>](#ccbtimeapi) | 创建时长、读取当前时间并快进游戏时钟 | 13 |
| [<code>ccb.services.units</code>](#ccbunitsapi) | 创建和查询重量、体积等游戏数值单位 | 3 |
| [<code>ccb.services.random</code>](#ccbplatformrandomapi) | 生成确定性随机整数、小数、概率判定与抽样 | 10 |
| [<code>ccb.services.constants</code>](#ccbconstantsapi) | 读取游戏常量快照 | 1 |
| [<code>ccb.services.variables</code>](#ccbvariablesapi) | 读写全局、角色或对话上下文变量 | 19 |
| [<code>ccb.services.enums</code>](#ccbenumsapi) | 查询枚举类型、合法值与说明 | 5 |
| [<code>ccb.services.types</code>](#ccbtypesapi) | 构造带类型检查的 ID（物品、怪物、效果等） | 2 |
| [<code>ccb.services.registry</code>](#ccbregistryapi) | 读取游戏里已注册的内容定义与版本信息 | 5 |
| [<code>ccb.services.serde</code>](#ccbserdeapi) | 把简单 Lua 数据编码或解码成可保存格式 | 3 |
| [<code>ccb.services.mods</code>](#ccbmodsapi) | 查询当前存档启用了哪些 Mod | 2 |
| [<code>ccb.services.options</code>](#ccboptionsapi) | 读取游戏设置项当前取值 | 1 |
| [<code>ccb.services.safety</code>](#ccbsafetyapi) | 读取当前安全检查与上限快照 | 1 |
| [<code>ccb.services.messages</code>](#ccbplatformmessagesapi) | 向消息栏发送提示并读取近期日志 | 4 |
| [<code>ccb.services.sound</code>](#ccbplatformsoundapi) | 播放音效、环境音或发出带位置的声音 | 6 |
| [<code>ccb.services.tileset</code>](#ccbplatformtilesetapi) | 查询上限或注册自定义贴图集条目 | 2 |
| [<code>ccb.services.gameplay</code>](#ccbplatformgameplayapi) | 按分类访问游戏字符串、Mod、环境与选项查询 | 0 |
| [<code>ccb.services.native_events</code>](runtime-and-events.md#ccbplatformnativeeventsapi) | 手动触发一个游戏事件通知 | 1 |

## 类型与函数详情

### CcbTimeApi

<!-- ccb-lua-class:CcbTimeApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:357</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L357)

时间与日历服务：读取当前时间、构造时长、比较时刻与快进游戏时钟。

**函数与方法 (13):**

<!-- ccb-lua-function:CcbTimeApi.advance -->
#### `ccb.services.time.advance(duration, expected)` {#ccbtimeapi-advance}

调用推进。

- **参数**
    - `duration`（[<code>TimeDuration</code>](entrypoint-and-core.md#timeduration)）— 持续时长（可用 `ccb.services.time.turns(...)` 生成）。
    - `expected`（[<code>TimePoint</code>](entrypoint-and-core.md#timepoint)，可选）— `expected`的游戏时刻。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbTimeApi.before_time_starts -->
#### `ccb.services.time.before_time_starts()` {#ccbtimeapi-before_time_starts}

调用之前时间 starts。

- **参数**
    - 无需传参
- **返回值**
    - 返回 [<code>TimePoint</code>](entrypoint-and-core.md#timepoint)。

<!-- ccb-lua-function:CcbTimeApi.calendar -->
#### `ccb.services.time.calendar()` {#ccbtimeapi-calendar}

调用日历。

- **参数**
    - 无需传参
- **返回值**
    - 返回 键值表。

<!-- ccb-lua-function:CcbTimeApi.duration -->
#### `ccb.services.time.duration(value, unit)` {#ccbtimeapi-duration}

调用时长。

- **参数**
    - `value`（<code>integer</code>）— 要写入的值。
    - `unit`（<code>string</code>）— 单位的名称或 ID。
- **返回值**
    - 返回 [<code>TimeDuration</code>](entrypoint-and-core.md#timeduration)。

<!-- ccb-lua-function:CcbTimeApi.duration_from_turns -->
#### `ccb.services.time.duration_from_turns(turns)` {#ccbtimeapi-duration_from_turns}

按回合数创建一个 `TimeDuration` 时长对象。

- **参数**
    - `turns`（<code>number</code>）— 回合数整数。
- **返回值**
    - 返回 `TimeDuration` 对象。
- **常见用法**（构造 30 回合的时长对象）

  ```lua
  local ccb = require("ccb")
  local dur = ccb.services.time.duration_from_turns(30)
  ```

<!-- ccb-lua-function:CcbTimeApi.infinite_duration -->
#### `ccb.services.time.infinite_duration()` {#ccbtimeapi-infinite_duration}

调用infinite 时长。

- **参数**
    - 无需传参
- **返回值**
    - 返回 [<code>TimeDuration</code>](entrypoint-and-core.md#timeduration)。

<!-- ccb-lua-function:CcbTimeApi.limits -->
#### `ccb.services.time.limits()` {#ccbtimeapi-limits}

调用上限。

- **参数**
    - 无需传参
- **返回值**
    - 返回 键值表。

<!-- ccb-lua-function:CcbTimeApi.now -->
#### `ccb.services.time.now()` {#ccbtimeapi-now}

读取当前游戏世界的精确时刻。

- **参数**
    - 无需传参
- **返回值**
    - 返回 `TimePoint` 对象。

<!-- ccb-lua-function:CcbTimeApi.point -->
#### `ccb.services.time.point(turn)` {#ccbtimeapi-point}

调用点。

- **参数**
    - `turn`（<code>integer</code>）— 回合的数值。
- **返回值**
    - 返回 [<code>TimePoint</code>](entrypoint-and-core.md#timepoint)。

<!-- ccb-lua-function:CcbTimeApi.reschedule -->
#### `ccb.services.time.reschedule(key, duration)` {#ccbtimeapi-reschedule}

调用重排。

- **参数**
    - `key`（<code>string</code>）— 键名。
    - `duration`（[<code>TimeDuration</code>](entrypoint-and-core.md#timeduration)）— 持续时长（可用 `ccb.services.time.turns(...)` 生成）。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbTimeApi.set_now -->
#### `ccb.services.time.set_now(point, expected)` {#ccbtimeapi-set_now}

设置当前。

- **参数**
    - `point`（[<code>TimePoint</code>](entrypoint-and-core.md#timepoint)）— 二维坐标点。
    - `expected`（[<code>TimePoint</code>](entrypoint-and-core.md#timepoint)，可选）— `expected`的游戏时刻。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbTimeApi.snapshot -->
#### `ccb.services.time.snapshot(point)` {#ccbtimeapi-snapshot}

读取当前状态快照。

- **参数**
    - `point`（[<code>TimePoint</code>](entrypoint-and-core.md#timepoint)，可选）— 二维坐标点。
- **返回值**
    - 返回 键值表。

<!-- ccb-lua-function:CcbTimeApi.turn_zero -->
#### `ccb.services.time.turn_zero()` {#ccbtimeapi-turn_zero}

调用回合 zero。

- **参数**
    - 无需传参
- **返回值**
    - 返回 [<code>TimePoint</code>](entrypoint-and-core.md#timepoint)。

### CcbUnitsApi

<!-- ccb-lua-class:CcbUnitsApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16411</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16411)

单位相关接口集合。

**函数与方法 (3):**

<!-- ccb-lua-function:CcbUnitsApi.kinds -->
#### `ccb.services.units.kinds()` {#ccbunitsapi-kinds}

调用类型列表。

- **参数**
    - 无需传参
- **返回值**
    - 返回 列表（数组）。

<!-- ccb-lua-function:CcbUnitsApi.new -->
#### `ccb.services.units.new(kind, value, unit)` {#ccbunitsapi-new}

调用新。

- **参数**
    - `kind`（<code>string</code>）— 类型的名称或 ID。
    - `value`（<code>integer|number</code>）— 要写入的值。
    - `unit`（<code>string</code>）— 单位的名称或 ID。
- **返回值**
    - 返回 [<code>UnitValue</code>](entrypoint-and-core.md#unitvalue)。

<!-- ccb-lua-function:CcbUnitsApi.units -->
#### `ccb.services.units.units(kind)` {#ccbunitsapi-units}

调用单位。

- **参数**
    - `kind`（<code>string</code>）— 类型的名称或 ID。
- **返回值**
    - 返回 列表（数组）。

### CcbPlatformRandomApi

<!-- ccb-lua-class:CcbPlatformRandomApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:20101</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20101) · **继承:** [<code>CcbRandomApi</code>](#ccbrandomapi)

平台随机相关接口集合。

**函数与方法 (10):**

<!-- ccb-lua-function:CcbPlatformRandomApi.chance -->
#### `ccb.services.random.chance(numerator, denominator)` {#ccbplatformrandomapi-chance}

调用概率。

- **参数**
    - `numerator`（<code>integer</code>）— 分子的数值。
    - `denominator`（<code>integer</code>）— 分母的数值。
- **返回值**
    - 返回布尔值（`true` / `false`）。

<!-- ccb-lua-function:CcbPlatformRandomApi.contested -->
#### `ccb.services.random.contested(check, difficulty, die_size)` {#ccbplatformrandomapi-contested}

调用`contested`。

- **参数**
    - `check`（<code>number</code>）— 检查的数值。
    - `difficulty`（<code>number</code>）— 难度的数值。
    - `die_size`（<code>integer</code>，可选）— 死亡大小的数值。
- **返回值**
    - 返回布尔值（`true` / `false`）。

<!-- ccb-lua-function:CcbPlatformRandomApi.int -->
#### `ccb.services.random.int(minimum, maximum)` {#ccbplatformrandomapi-int}

调用`int`。

- **参数**
    - `minimum`（<code>integer</code>）— 最小的数值。
    - `maximum`（<code>integer</code>）— 最大的数值。
- **返回值**
    - 返回整数。

<!-- ccb-lua-function:CcbPlatformRandomApi.native_float -->
#### `ccb.services.random.native_float(minimum, maximum)` {#ccbplatformrandomapi-native_float}

调用原生 float。

- **参数**
    - `minimum`（<code>number</code>）— 最小的数值。
    - `maximum`（<code>number</code>）— 最大的数值。
- **返回值**
    - 返回数值。

<!-- ccb-lua-function:CcbPlatformRandomApi.native_int -->
#### `ccb.services.random.native_int(minimum, maximum)` {#ccbplatformrandomapi-native_int}

调用原生 int。

- **参数**
    - `minimum`（<code>integer</code>）— 最小的数值。
    - `maximum`（<code>integer</code>）— 最大的数值。
- **返回值**
    - 返回整数。

<!-- ccb-lua-function:CcbPlatformRandomApi.native_probability -->
#### `ccb.services.random.native_probability(numerator, denominator)` {#ccbplatformrandomapi-native_probability}

调用原生概率。

- **参数**
    - `numerator`（<code>number</code>）— 分子的数值。
    - `denominator`（<code>number</code>）— 分母的数值。
- **返回值**
    - 返回布尔值（`true` / `false`）。

<!-- ccb-lua-function:CcbPlatformRandomApi.one_in -->
#### `ccb.services.random.one_in(denominator)` {#ccbplatformrandomapi-one_in}

调用one 内。

- **参数**
    - `denominator`（<code>number</code>）— 分母的数值。
- **返回值**
    - 返回布尔值（`true` / `false`）。

<!-- ccb-lua-function:CcbPlatformRandomApi.probability -->
#### `ccb.services.random.probability(numerator, denominator)` {#ccbplatformrandomapi-probability}

调用概率。

- **参数**
    - `numerator`（<code>number</code>）— 分子的数值。
    - `denominator`（<code>number</code>）— 分母的数值。
- **返回值**
    - 返回布尔值（`true` / `false`）。

<!-- ccb-lua-function:CcbPlatformRandomApi.sample_integers -->
#### `ccb.services.random.sample_integers(minimum, maximum, count, with_replacement)` {#ccbplatformrandomapi-sample_integers}

调用抽样 integers。

- **参数**
    - `minimum`（<code>integer</code>）— 最小的数值。
    - `maximum`（<code>integer</code>）— 最大的数值。
    - `count`（<code>integer</code>）— 用于决定单复数或循环次数。
    - `with_replacement`（<code>boolean</code>，可选）— 是否开启带 replacement。
- **返回值**
    - 返回 列表（数组）。

<!-- ccb-lua-function:CcbPlatformRandomApi.weighted_index -->
#### `ccb.services.random.weighted_index(weights)` {#ccbplatformrandomapi-weighted_index}

调用weighted 索引。

- **参数**
    - `weights`（<code>integer[]</code>）— `weights`列表。
- **返回值**
    - 返回 枚举取值。

### CcbRandomApi

<!-- ccb-lua-class:CcbRandomApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:20093</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20093)

基于确定性种子的随机数工具，保证回放和联机结果一致。

**函数与方法 (1):**

<!-- ccb-lua-function:CcbRandomApi.real -->
#### `CcbRandomApi.real(minimum, maximum)` {#ccbrandomapi-real}

在 `[minimum, maximum)` 区间内生成一个确定性随机小数。

- **参数**
    - `minimum`（<code>number</code>）— 下界。
    - `maximum`（<code>number</code>）— 上界。
- **返回值**
    - 返回随机小数。

### CcbConstantsApi

<!-- ccb-lua-class:CcbConstantsApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16272</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16272)

常量相关接口集合。

**函数与方法 (1):**

<!-- ccb-lua-function:CcbConstantsApi.snapshot -->
#### `ccb.services.constants.snapshot()` {#ccbconstantsapi-snapshot}

读取当前状态快照。

- **参数**
    - 无需传参
- **返回值**
    - 返回 键值表。

### CcbVariablesApi

<!-- ccb-lua-class:CcbVariablesApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19108</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19108)

变量相关接口集合。

**函数与方法 (19):**

<!-- ccb-lua-function:CcbVariablesApi.copy -->
#### `ccb.services.variables.copy(source_owner, source_key, destination_owner, destination_key)` {#ccbvariablesapi-copy}

调用复制。

- **参数**
    - `source_owner`（<code>GameHandle|CcbDialogueParticipant|nil</code>）— 指定来源所属方。
    - `source_key`（<code>string</code>）— 来源键的名称或 ID。
    - `destination_owner`（<code>GameHandle|CcbDialogueParticipant|nil</code>）— 指定目标位置所属方。
    - `destination_key`（<code>string</code>）— 目标位置键的名称或 ID。
- **返回值**
    - 返回 [<code>CcbVariableCopyResult</code>](#ccbvariablecopyresult)。

<!-- ccb-lua-function:CcbVariablesApi.get -->
#### `ccb.services.variables.get(owner, key)` {#ccbvariablesapi-get}

调用读取。

- **参数**
    - `owner`（<code>GameHandle|CcbDialogueParticipant</code>）— 指定所属方。
    - `key`（<code>string</code>）— 键名。
- **返回值**
    - 返回 [<code>CcbVariableReadResult</code>](#ccbvariablereadresult)。

<!-- ccb-lua-function:CcbVariablesApi.get_context_number -->
#### `ccb.services.variables.get_context_number(context, key, options)` {#ccbvariablesapi-get_context_number}

读取上下文数值。

- **参数**
    - `context`（<code>table&lt;string, any&gt;|nil</code>）— 翻译上下文标签，用于区分同词不同义。
    - `key`（<code>string</code>）— 键名。
    - `options`（[<code>CcbVariableNumberReadOptions</code>](#ccbvariablenumberreadoptions)，可选）— 配置选项表。
- **返回值**
    - 返回 [<code>CcbVariableNumberReadResult</code>](#ccbvariablenumberreadresult)。

<!-- ccb-lua-function:CcbVariablesApi.get_context_string -->
#### `ccb.services.variables.get_context_string(context, key)` {#ccbvariablesapi-get_context_string}

读取上下文字符串。

- **参数**
    - `context`（<code>table&lt;string, any&gt;|nil</code>）— 翻译上下文标签，用于区分同词不同义。
    - `key`（<code>string</code>）— 键名。
- **返回值**
    - 返回 [<code>CcbVariableStringReadResult</code>](#ccbvariablestringreadresult)。

<!-- ccb-lua-function:CcbVariablesApi.get_context_tripoint -->
#### `ccb.services.variables.get_context_tripoint(context, key)` {#ccbvariablesapi-get_context_tripoint}

读取上下文三维坐标。

- **参数**
    - `context`（<code>table&lt;string, any&gt;|nil</code>）— 翻译上下文标签，用于区分同词不同义。
    - `key`（<code>string</code>）— 键名。
- **返回值**
    - 返回 [<code>CcbVariableTripointReadResult</code>](#ccbvariabletripointreadresult)。

<!-- ccb-lua-function:CcbVariablesApi.get_global -->
#### `ccb.services.variables.get_global(key)` {#ccbvariablesapi-get_global}

读取全局。

- **参数**
    - `key`（<code>string</code>）— 键名。
- **返回值**
    - 返回 [<code>CcbVariableReadResult</code>](#ccbvariablereadresult)。

<!-- ccb-lua-function:CcbVariablesApi.get_global_number -->
#### `ccb.services.variables.get_global_number(key, options)` {#ccbvariablesapi-get_global_number}

读取全局数值。

- **参数**
    - `key`（<code>string</code>）— 键名。
    - `options`（[<code>CcbVariableNumberReadOptions</code>](#ccbvariablenumberreadoptions)，可选）— 配置选项表。
- **返回值**
    - 返回 [<code>CcbVariableNumberReadResult</code>](#ccbvariablenumberreadresult)。

<!-- ccb-lua-function:CcbVariablesApi.get_global_string -->
#### `ccb.services.variables.get_global_string(key)` {#ccbvariablesapi-get_global_string}

读取全局字符串。

- **参数**
    - `key`（<code>string</code>）— 键名。
- **返回值**
    - 返回 [<code>CcbVariableStringReadResult</code>](#ccbvariablestringreadresult)。

<!-- ccb-lua-function:CcbVariablesApi.get_global_tripoint -->
#### `ccb.services.variables.get_global_tripoint(key)` {#ccbvariablesapi-get_global_tripoint}

读取全局三维坐标。

- **参数**
    - `key`（<code>string</code>）— 键名。
- **返回值**
    - 返回 [<code>CcbVariableTripointReadResult</code>](#ccbvariabletripointreadresult)。

<!-- ccb-lua-function:CcbVariablesApi.get_number -->
#### `ccb.services.variables.get_number(owner, key, options)` {#ccbvariablesapi-get_number}

读取数值。

- **参数**
    - `owner`（<code>GameHandle|CcbDialogueParticipant</code>）— 指定所属方。
    - `key`（<code>string</code>）— 键名。
    - `options`（[<code>CcbVariableNumberReadOptions</code>](#ccbvariablenumberreadoptions)，可选）— 配置选项表。
- **返回值**
    - 返回 [<code>CcbVariableNumberReadResult</code>](#ccbvariablenumberreadresult)。

<!-- ccb-lua-function:CcbVariablesApi.get_string -->
#### `ccb.services.variables.get_string(owner, key)` {#ccbvariablesapi-get_string}

读取字符串。

- **参数**
    - `owner`（<code>GameHandle|CcbDialogueParticipant</code>）— 指定所属方。
    - `key`（<code>string</code>）— 键名。
- **返回值**
    - 返回 [<code>CcbVariableStringReadResult</code>](#ccbvariablestringreadresult)。

<!-- ccb-lua-function:CcbVariablesApi.get_tripoint -->
#### `ccb.services.variables.get_tripoint(owner, key)` {#ccbvariablesapi-get_tripoint}

读取三维坐标。

- **参数**
    - `owner`（<code>GameHandle|CcbDialogueParticipant</code>）— 指定所属方。
    - `key`（<code>string</code>）— 键名。
- **返回值**
    - 返回 [<code>CcbVariableTripointReadResult</code>](#ccbvariabletripointreadresult)。

<!-- ccb-lua-function:CcbVariablesApi.remove -->
#### `ccb.services.variables.remove(owner, key, options)` {#ccbvariablesapi-remove}

调用移除。

- **参数**
    - `owner`（<code>GameHandle|CcbDialogueParticipant</code>）— 指定所属方。
    - `key`（<code>string</code>）— 键名。
    - `options`（<code>CcbVariableMutationOptions?</code>）— 配置选项表。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbVariablesApi.remove_global -->
#### `ccb.services.variables.remove_global(key, options)` {#ccbvariablesapi-remove_global}

移除或清除全局。

- **参数**
    - `key`（<code>string</code>）— 键名。
    - `options`（<code>CcbVariableMutationOptions?</code>）— 配置选项表。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbVariablesApi.resolve -->
#### `ccb.services.variables.resolve(context, actor, scope, key, participants)` {#ccbvariablesapi-resolve}

调用`resolve`。

- **参数**
    - `context`（<code>table&lt;string, any&gt;|nil</code>）— 翻译上下文标签，用于区分同词不同义。
    - `actor`（<code>GameHandle|CcbDialogueParticipant|nil</code>）— 指定角色。
    - `scope`（<code>&#x27;u&#x27;|&#x27;npc&#x27;|&#x27;global&#x27;|&#x27;context&#x27;|&#x27;var&#x27;</code>）— 指定作用域。
    - `key`（<code>string</code>）— 键名。
    - `participants`（<code>{alpha: (GameHandle|CcbDialogueParticipant)?, beta: (GameHandle|CcbDialogueParticipant)?}?</code>）— 参与对话的角色说明。
- **返回值**
    - 返回 [<code>CcbVariableReadResult</code>](#ccbvariablereadresult)。

<!-- ccb-lua-function:CcbVariablesApi.set -->
#### `ccb.services.variables.set(owner, key, value, options)` {#ccbvariablesapi-set}

调用设置。

- **参数**
    - `owner`（<code>GameHandle|CcbDialogueParticipant</code>）— 指定所属方。
    - `key`（<code>string</code>）— 键名。
    - `value`（<code>boolean|number|string|TripointCoord|NullValue|any[]|nil</code>）— 要写入的值。
    - `options`（<code>CcbVariableMutationOptions?</code>）— 配置选项表。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbVariablesApi.set_global -->
#### `ccb.services.variables.set_global(key, value, options)` {#ccbvariablesapi-set_global}

设置全局。

- **参数**
    - `key`（<code>string</code>）— 键名。
    - `value`（<code>boolean|number|string|TripointCoord|NullValue|any[]|nil</code>）— 要写入的值。
    - `options`（<code>CcbVariableMutationOptions?</code>）— 配置选项表。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbVariablesApi.set_resolved -->
#### `ccb.services.variables.set_resolved(context, actor, scope, key, value, participants, options)` {#ccbvariablesapi-set_resolved}

设置`resolved`。

- **参数**
    - `context`（<code>table&lt;string, any&gt;|nil</code>）— 翻译上下文标签，用于区分同词不同义。
    - `actor`（<code>GameHandle|CcbDialogueParticipant|nil</code>）— 指定角色。
    - `scope`（<code>&#x27;u&#x27;|&#x27;npc&#x27;|&#x27;global&#x27;|&#x27;context&#x27;|&#x27;var&#x27;</code>）— 指定作用域。
    - `key`（<code>string</code>）— 键名。
    - `value`（<code>boolean|number|string|TripointCoord|NullValue|any[]|nil</code>）— 要写入的值。
    - `participants`（<code>{alpha: (GameHandle|CcbDialogueParticipant)?, beta: (GameHandle|CcbDialogueParticipant)?}?</code>）— 参与对话的角色说明。
    - `options`（<code>CcbVariableMutationOptions?</code>）— 配置选项表。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbVariablesApi.set_string_notifying -->
#### `ccb.services.variables.set_string_notifying(character, key, value)` {#ccbvariablesapi-set_string_notifying}

设置字符串 notifying。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `key`（<code>string</code>）— 键名。
    - `value`（<code>string</code>）— 要写入的值。
- **返回值**
    - 无返回值（仅执行操作）

### CcbEnumsApi

<!-- ccb-lua-class:CcbEnumsApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16278</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16278)

枚举相关接口集合。

**函数与方法 (5):**

<!-- ccb-lua-function:CcbEnumsApi.describe -->
#### `ccb.services.enums.describe(kind)` {#ccbenumsapi-describe}

调用`describe`。

- **参数**
    - `kind`（<code>string</code>）— 类型的名称或 ID。
- **返回值**
    - 返回 键值表。

<!-- ccb-lua-function:CcbEnumsApi.has -->
#### `ccb.services.enums.has(kind, name)` {#ccbenumsapi-has}

调用是否拥有。

- **参数**
    - `kind`（<code>string</code>）— 类型的名称或 ID。
    - `name`（<code>string</code>）— 名称。
- **返回值**
    - 返回布尔值（`true` / `false`）。

<!-- ccb-lua-function:CcbEnumsApi.kinds -->
#### `ccb.services.enums.kinds()` {#ccbenumsapi-kinds}

调用类型列表。

- **参数**
    - 无需传参
- **返回值**
    - 返回 列表（数组）。

<!-- ccb-lua-function:CcbEnumsApi.value -->
#### `ccb.services.enums.value(kind, name)` {#ccbenumsapi-value}

调用值。

- **参数**
    - `kind`（<code>string</code>）— 类型的名称或 ID。
    - `name`（<code>string</code>）— 名称。
- **返回值**
    - 返回 [<code>GameEnum</code>](entrypoint-and-core.md#gameenum)。

<!-- ccb-lua-function:CcbEnumsApi.values -->
#### `ccb.services.enums.values(kind, offset, limit)` {#ccbenumsapi-values}

调用数值。

- **参数**
    - `kind`（<code>string</code>）— 类型的名称或 ID。
    - `offset`（<code>integer</code>，可选）— 跳过的条目数，用于翻页读取。
    - `limit`（<code>integer</code>，可选）— 单次最多返回的条数，不填则用默认值。
- **返回值**
    - 返回 键值表。

### CcbTypesApi

<!-- ccb-lua-class:CcbTypesApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19085</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19085)

强类型游戏 ID 工厂：把字符串 ID 校验并转换成 `GameId`，防止拼写错误。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>null</code> | [<code>NullValue</code>](entrypoint-and-core.md#nullvalue) | 对应空值的配置项。 |

**函数与方法 (2):**

<!-- ccb-lua-function:CcbTypesApi.id -->
#### `ccb.services.types.id(kind, value)` {#ccbtypesapi-id}

把类型名和字符串 ID 转换成带校验的强类型 `GameId`（例如 `types.id("itype", "scrap")`）。

- **参数**
    - `kind`（<code>string</code>）— ID 类别名（如 `"itype"`、`"effect_type"`、`"damage_type"`）。
    - `value`（<code>string</code>）— 字符串 ID。
- **返回值**
    - 返回 `GameId` 对象。
- **常见用法**（构造带校验的强类型 ID）

  ```lua
  local ccb = require("ccb")
  local item_id = ccb.services.types.id("itype", "scrap")
  local eff_id = ccb.services.types.id("effect_type", "poison")
  ```

<!-- ccb-lua-function:CcbTypesApi.id_kinds -->
#### `ccb.services.types.id_kinds()` {#ccbtypesapi-id_kinds}

调用ID 类型列表。

- **参数**
    - 无需传参
- **返回值**
    - 返回 列表（数组）。

### CcbRegistryApi

<!-- ccb-lua-class:CcbRegistryApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:20863</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20863)

注册表相关接口集合。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>definitions</code> | [<code>CcbRegistryDefinitionsApi</code>](#ccbregistrydefinitionsapi) | 对应定义的配置项。 |

**函数与方法 (5):**

<!-- ccb-lua-function:CcbRegistryApi.get -->
#### `ccb.services.registry.get(kind, id)` {#ccbregistryapi-get}

调用读取。

- **参数**
    - `kind`（<code>string</code>）— 类型的名称或 ID。
    - `id`（<code>string</code>）— 唯一 ID。
- **返回值**
    - 返回 `CcbRegistryRawSnapshot?` 对象。

<!-- ccb-lua-function:CcbRegistryApi.kinds -->
#### `ccb.services.registry.kinds()` {#ccbregistryapi-kinds}

调用类型列表。

- **参数**
    - 无需传参
- **返回值**
    - 返回 列表（数组）。

<!-- ccb-lua-function:CcbRegistryApi.list -->
#### `ccb.services.registry.list(kind, options)` {#ccbregistryapi-list}

列出当前条目。

- **参数**
    - `kind`（<code>string</code>）— 类型的名称或 ID。
    - `options`（[<code>CcbRegistryQuery</code>](#ccbregistryquery)，可选）— 配置选项表。
- **返回值**
    - 返回 键值表。

<!-- ccb-lua-function:CcbRegistryApi.monster_default_faction -->
#### `ccb.services.registry.monster_default_faction(id)` {#ccbregistryapi-monster_default_faction}

调用怪物默认派系。

- **参数**
    - `id`（<code>string</code>）— 唯一 ID。
- **返回值**
    - 返回字符串。

<!-- ccb-lua-function:CcbRegistryApi.revision -->
#### `ccb.services.registry.revision()` {#ccbregistryapi-revision}

调用版本号。

- **参数**
    - 无需传参
- **返回值**
    - 返回整数。

### CcbRegistryDefinitionsApi

<!-- ccb-lua-class:CcbRegistryDefinitionsApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:20837</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20837)

注册表定义相关接口集合。

**函数与方法 (6):**

<!-- ccb-lua-function:CcbRegistryDefinitionsApi.describe -->
#### `CcbRegistryDefinitionsApi.describe(kind)` {#ccbregistrydefinitionsapi-describe}

调用`describe`。

- **参数**
    - `kind`（<code>string</code>）— 类型的名称或 ID。
- **返回值**
    - 返回 键值表。

<!-- ccb-lua-function:CcbRegistryDefinitionsApi.exists -->
#### `CcbRegistryDefinitionsApi.exists(id)` {#ccbregistrydefinitionsapi-exists}

调用是否存在。

- **参数**
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 唯一 ID。
- **返回值**
    - 返回布尔值（`true` / `false`）。

<!-- ccb-lua-function:CcbRegistryDefinitionsApi.get -->
#### `CcbRegistryDefinitionsApi.get(id)` {#ccbregistrydefinitionsapi-get}

调用读取。

- **参数**
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 唯一 ID。
- **返回值**
    - 返回 `CcbRegistryTypedSnapshot?` 对象。

<!-- ccb-lua-function:CcbRegistryDefinitionsApi.kinds -->
#### `CcbRegistryDefinitionsApi.kinds()` {#ccbregistrydefinitionsapi-kinds}

调用类型列表。

- **参数**
    - 无需传参
- **返回值**
    - 返回 列表（数组）。

<!-- ccb-lua-function:CcbRegistryDefinitionsApi.list -->
#### `CcbRegistryDefinitionsApi.list(kind, options)` {#ccbregistrydefinitionsapi-list}

列出当前条目。

- **参数**
    - `kind`（<code>string</code>）— 类型的名称或 ID。
    - `options`（[<code>CcbRegistryQuery</code>](#ccbregistryquery)，可选）— 配置选项表。
- **返回值**
    - 返回 键值表。

<!-- ccb-lua-function:CcbRegistryDefinitionsApi.revision -->
#### `CcbRegistryDefinitionsApi.revision()` {#ccbregistrydefinitionsapi-revision}

调用版本号。

- **参数**
    - 无需传参
- **返回值**
    - 返回整数。

### CcbSerdeApi

<!-- ccb-lua-class:CcbSerdeApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16341</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16341)

序列化相关接口集合。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>format</code> | <code>string</code> | 格式化的名称或 ID。 |
| <code>version</code> | <code>integer</code> | 版本的数值。 |
| <code>max_bytes</code> | <code>integer</code> | 最大 bytes的数值。 |
| <code>max_depth</code> | <code>integer</code> | 最大深度的数值。 |
| <code>max_nodes</code> | <code>integer</code> | 最大 nodes的数值。 |
| <code>max_table_entries</code> | <code>integer</code> | 最大表条目的数值。 |

**函数与方法 (3):**

<!-- ccb-lua-function:CcbSerdeApi.decode -->
#### `ccb.services.serde.decode(input)` {#ccbserdeapi-decode}

调用`decode`。

- **参数**
    - `input`（<code>string</code>）— 输入的名称或 ID。
- **返回值**
    - 返回 `CcbLuaValue` 对象。

<!-- ccb-lua-function:CcbSerdeApi.encode -->
#### `ccb.services.serde.encode(value)` {#ccbserdeapi-encode}

调用编码。

- **参数**
    - `value`（<code>CcbLuaValue</code>）— 要写入的值。
- **返回值**
    - 返回字符串。

<!-- ccb-lua-function:CcbSerdeApi.types -->
#### `ccb.services.serde.types()` {#ccbserdeapi-types}

调用类型。

- **参数**
    - 无需传参
- **返回值**
    - 返回 列表（数组）。

### CcbModsApi

<!-- ccb-lua-class:CcbModsApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16318</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16318)

`Mods`相关接口集合。

**函数与方法 (2):**

<!-- ccb-lua-function:CcbModsApi.active -->
#### `ccb.services.mods.active()` {#ccbmodsapi-active}

调用启用。

- **参数**
    - 无需传参
- **返回值**
    - 返回 列表（数组）。

<!-- ccb-lua-function:CcbModsApi.is_active -->
#### `ccb.services.mods.is_active(id)` {#ccbmodsapi-is_active}

检查是否处于启用状态。

- **参数**
    - `id`（<code>string</code>）— 唯一 ID。
- **返回值**
    - 返回布尔值（`true` / `false`）。

### CcbOptionsApi

<!-- ccb-lua-class:CcbOptionsApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16328</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16328)

选项相关接口集合。

**函数与方法 (1):**

<!-- ccb-lua-function:CcbOptionsApi.get -->
#### `ccb.services.options.get(name)` {#ccboptionsapi-get}

调用读取。

- **参数**
    - `name`（<code>string</code>）— 名称。
- **返回值**
    - 返回字符串。

### CcbSafetyApi

<!-- ccb-lua-class:CcbSafetyApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16335</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16335)

安全相关接口集合。

**函数与方法 (1):**

<!-- ccb-lua-function:CcbSafetyApi.snapshot -->
#### `ccb.services.safety.snapshot()` {#ccbsafetyapi-snapshot}

读取当前状态快照。

- **参数**
    - 无需传参
- **返回值**
    - 返回 键值表。

### CcbPlatformMessagesApi

<!-- ccb-lua-class:CcbPlatformMessagesApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7668</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7668)

平台消息相关接口集合。

**函数与方法 (4):**

<!-- ccb-lua-function:CcbPlatformMessagesApi.add -->
#### `ccb.services.messages.add(message, type)` {#ccbplatformmessagesapi-add}

调用添加。

- **参数**
    - `message`（<code>string</code>）— 提示文本。
    - `type`（<code>CcbPlatformMessageType</code>，可选）— 指定类型。
- **返回值**
    - 返回布尔值（`true` / `false`）。

<!-- ccb-lua-function:CcbPlatformMessagesApi.add_from_outdoors -->
#### `ccb.services.messages.add_from_outdoors(message, type)` {#ccbplatformmessagesapi-add_from_outdoors}

添加起始 outdoors。

- **参数**
    - `message`（<code>string</code>）— 提示文本。
    - `type`（<code>CcbPlatformMessageType</code>，可选）— 指定类型。
- **返回值**
    - 返回 `any` 对象。

<!-- ccb-lua-function:CcbPlatformMessagesApi.add_if_audible -->
#### `ccb.services.messages.add_if_audible(message, type)` {#ccbplatformmessagesapi-add_if_audible}

添加如果 audible。

- **参数**
    - `message`（<code>string</code>）— 提示文本。
    - `type`（<code>CcbPlatformMessageType</code>，可选）— 指定类型。
- **返回值**
    - 返回 `any` 对象。

<!-- ccb-lua-function:CcbPlatformMessagesApi.recent -->
#### `ccb.services.messages.recent(limit)` {#ccbplatformmessagesapi-recent}

调用`recent`。

- **参数**
    - `limit`（<code>integer</code>，可选）— 单次最多返回的条数，不填则用默认值。
- **返回值**
    - 返回 键值表。

### CcbPlatformSoundApi

<!-- ccb-lua-class:CcbPlatformSoundApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7712</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7712)

平台音效相关接口集合。

**函数与方法 (6):**

<!-- ccb-lua-function:CcbPlatformSoundApi.channels -->
#### `ccb.services.sound.channels()` {#ccbplatformsoundapi-channels}

调用`channels`。

- **参数**
    - 无需传参
- **返回值**
    - 返回 列表（数组）。

<!-- ccb-lua-function:CcbPlatformSoundApi.emit -->
#### `ccb.services.sound.emit(position, volume, category, description, ambient, id, variant)` {#ccbplatformsoundapi-emit}

调用释放。

- **参数**
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 坐标。
    - `volume`（<code>integer</code>）— 体积的数值。
    - `category`（<code>CcbPlatformSoundCategory</code>）— 指定分类。
    - `description`（<code>string</code>）— 说明的名称或 ID。
    - `ambient`（<code>boolean</code>，可选）— 是否开启`ambient`。
    - `id`（<code>string</code>，可选）— 唯一 ID。
    - `variant`（<code>string</code>，可选）— 变体的名称或 ID。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbPlatformSoundApi.play -->
#### `ccb.services.sound.play(id, variant, volume, options)` {#ccbplatformsoundapi-play}

调用播放。

- **参数**
    - `id`（<code>string</code>）— 唯一 ID。
    - `variant`（<code>string</code>）— 变体的名称或 ID。
    - `volume`（<code>integer</code>）— 体积的数值。
    - `options`（[<code>CcbSoundPlayOptions</code>](#ccbsoundplayoptions)，可选）— 配置选项表。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbPlatformSoundApi.play_ambient -->
#### `ccb.services.sound.play_ambient(id, variant, volume, options)` {#ccbplatformsoundapi-play_ambient}

调用播放 ambient。

- **参数**
    - `id`（<code>string</code>）— 唯一 ID。
    - `variant`（<code>string</code>）— 变体的名称或 ID。
    - `volume`（<code>integer</code>）— 体积的数值。
    - `options`（[<code>CcbSoundAmbientOptions</code>](#ccbsoundambientoptions)，可选）— 配置选项表。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbPlatformSoundApi.play_from_outdoors -->
#### `ccb.services.sound.play_from_outdoors(id, variant, volume)` {#ccbplatformsoundapi-play_from_outdoors}

调用播放起始 outdoors。

- **参数**
    - `id`（<code>string</code>）— 唯一 ID。
    - `variant`（<code>string</code>）— 变体的名称或 ID。
    - `volume`（<code>integer</code>，可选）— 体积的数值。
- **返回值**
    - 返回布尔值（`true` / `false`）。

<!-- ccb-lua-function:CcbPlatformSoundApi.play_if_audible -->
#### `ccb.services.sound.play_if_audible(id, variant, volume, native_direction)` {#ccbplatformsoundapi-play_if_audible}

调用播放如果 audible。

- **参数**
    - `id`（<code>string</code>）— 唯一 ID。
    - `variant`（<code>string</code>）— 变体的名称或 ID。
    - `volume`（<code>integer</code>，可选）— 体积的数值。
    - `native_direction`（<code>boolean</code>，可选）— 是否开启原生方向。
- **返回值**
    - 返回布尔值（`true` / `false`）。

### CcbPlatformTilesetApi

<!-- ccb-lua-class:CcbPlatformTilesetApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7797</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7797)

平台贴图集相关接口集合。

**函数与方法 (2):**

<!-- ccb-lua-function:CcbPlatformTilesetApi.limits -->
#### `ccb.services.tileset.limits()` {#ccbplatformtilesetapi-limits}

调用上限。

- **参数**
    - 无需传参
- **返回值**
    - 返回 `any` 对象。

<!-- ccb-lua-function:CcbPlatformTilesetApi.register -->
#### `ccb.services.tileset.register(descriptor)` {#ccbplatformtilesetapi-register}

调用注册。

- **参数**
    - `descriptor`（<code>table</code>）— 描述配置表。
- **返回值**
    - 返回 `any` 对象。

### CcbPlatformGameplayApi

<!-- ccb-lua-class:CcbPlatformGameplayApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:20317</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20317)

平台玩法查询相关接口集合。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>strings</code> | [<code>CcbPlatformStringPredicates</code>](#ccbplatformstringpredicates) | 对应`strings`的配置项。 |
| <code>mods</code> | [<code>CcbPlatformModQueries</code>](#ccbplatformmodqueries) | 对应`mods`的配置项。 |
| <code>environment</code> | [<code>CcbPlatformEnvironmentQueries</code>](#ccbplatformenvironmentqueries) | 对应环境的配置项。 |
| <code>options</code> | [<code>CcbPlatformGameplayOptionsApi</code>](#ccbplatformgameplayoptionsapi) | 对应选项的配置项。 |

### CcbPlatformGameplayOptionsApi

<!-- ccb-lua-class:CcbPlatformGameplayOptionsApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7631</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7631)

平台玩法查询选项相关接口集合。

**函数与方法 (5):**

<!-- ccb-lua-function:CcbPlatformGameplayOptionsApi.get -->
#### `CcbPlatformGameplayOptionsApi.get(id)` {#ccbplatformgameplayoptionsapi-get}

调用读取。

- **参数**
    - `id`（<code>string</code>）— 唯一 ID。
- **返回值**
    - 返回 `CcbGameplayOptionSnapshot?` 对象。

<!-- ccb-lua-function:CcbPlatformGameplayOptionsApi.get_number -->
#### `CcbPlatformGameplayOptionsApi.get_number(id)` {#ccbplatformgameplayoptionsapi-get_number}

读取数值。

- **参数**
    - `id`（<code>string</code>）— 唯一 ID。
- **返回值**
    - 返回数值。

<!-- ccb-lua-function:CcbPlatformGameplayOptionsApi.get_string -->
#### `CcbPlatformGameplayOptionsApi.get_string(id)` {#ccbplatformgameplayoptionsapi-get_string}

读取字符串。

- **参数**
    - `id`（<code>string</code>）— 唯一 ID。
- **返回值**
    - 返回字符串。

<!-- ccb-lua-function:CcbPlatformGameplayOptionsApi.has -->
#### `CcbPlatformGameplayOptionsApi.has(id)` {#ccbplatformgameplayoptionsapi-has}

调用是否拥有。

- **参数**
    - `id`（<code>string</code>）— 唯一 ID。
- **返回值**
    - 返回布尔值（`true` / `false`）。

<!-- ccb-lua-function:CcbPlatformGameplayOptionsApi.value -->
#### `CcbPlatformGameplayOptionsApi.value(id)` {#ccbplatformgameplayoptionsapi-value}

调用值。

- **参数**
    - `id`（<code>string</code>）— 唯一 ID。
- **返回值**
    - 返回 `string?` 对象。

### CcbGameplayOptionSnapshot

<!-- ccb-lua-class:CcbGameplayOptionSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7618</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7618)

ccb 玩法查询选项的只读状态快照。

**字段 (10):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>type</code> | <code>string</code> | 类型的名称或 ID。 |
| <code>value</code> | <code>string</code> | 操作成功时返回的具体结果数据。 |
| <code>display_value</code> | <code>string</code> | 显示值的名称或 ID。 |
| <code>default_value</code> | <code>string</code> | 默认值的名称或 ID。 |
| <code>name</code> | <code>string</code> | 显示名称（或稳定名称）。 |
| <code>description</code> | <code>string</code> | 可读说明文字。 |
| <code>page</code> | <code>string</code> | 分页的名称或 ID。 |
| <code>hidden</code> | <code>boolean</code> | 是否开启`hidden`。 |
| <code>prerequisite_satisfied</code> | <code>boolean</code> | 是否开启`prerequisite_satisfied`。 |

### CcbPlatformEnvironmentQueries

<!-- ccb-lua-class:CcbPlatformEnvironmentQueries -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7612</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7612)

用于描述平台环境 queries的平台接口或数据结构。

**函数与方法 (19):**

<!-- ccb-lua-function:CcbPlatformEnvironmentQueries.add_field_area -->
#### `CcbPlatformEnvironmentQueries.add_field_area(position, field_id, options)` {#ccbplatformenvironmentqueries-add_field_area}

添加场区域。

- **参数**
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 坐标。
    - `field_id`（<code>string</code>）— 场 ID。
    - `options`（[<code>CcbPlatformFieldAreaOptions</code>](services-world.md#ccbplatformfieldareaoptions)，可选）— 配置选项表。
- **返回值**
    - 返回整数。

<!-- ccb-lua-function:CcbPlatformEnvironmentQueries.clear_saved_dimension -->
#### `CcbPlatformEnvironmentQueries.clear_saved_dimension(dimension)` {#ccbplatformenvironmentqueries-clear_saved_dimension}

移除或清除saved 维度。

- **参数**
    - `dimension`（<code>string</code>）— 维度的名称或 ID。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformEnvironmentQueries.dimension -->
#### `CcbPlatformEnvironmentQueries.dimension()` {#ccbplatformenvironmentqueries-dimension}

调用维度。

- **参数**
    - 无需传参
- **返回值**
    - 返回字符串。

<!-- ccb-lua-function:CcbPlatformEnvironmentQueries.field_exists -->
#### `CcbPlatformEnvironmentQueries.field_exists(position, field_id, alive_only)` {#ccbplatformenvironmentqueries-field_exists}

调用场是否存在。

- **参数**
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 坐标。
    - `field_id`（<code>string</code>）— 场 ID。
    - `alive_only`（<code>boolean</code>，可选）— 是否开启alive 仅。
- **返回值**
    - 返回布尔值（`true` / `false`）。

<!-- ccb-lua-function:CcbPlatformEnvironmentQueries.furniture_has_flag -->
#### `CcbPlatformEnvironmentQueries.furniture_has_flag(position, flag)` {#ccbplatformenvironmentqueries-furniture_has_flag}

调用家具是否拥有标记。

- **参数**
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 坐标。
    - `flag`（<code>string</code>）— 标志名。
- **返回值**
    - 返回布尔值（`true` / `false`）。

<!-- ccb-lua-function:CcbPlatformEnvironmentQueries.furniture_id -->
#### `CcbPlatformEnvironmentQueries.furniture_id(position)` {#ccbplatformenvironmentqueries-furniture_id}

调用家具 ID。

- **参数**
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 坐标。
- **返回值**
    - 返回字符串。

<!-- ccb-lua-function:CcbPlatformEnvironmentQueries.is_divable -->
#### `CcbPlatformEnvironmentQueries.is_divable(position)` {#ccbplatformenvironmentqueries-is_divable}

检查是否处于可潜水状态。

- **参数**
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 坐标。
- **返回值**
    - 返回布尔值（`true` / `false`）。

<!-- ccb-lua-function:CcbPlatformEnvironmentQueries.is_indoor_tile -->
#### `CcbPlatformEnvironmentQueries.is_indoor_tile(position)` {#ccbplatformenvironmentqueries-is_indoor_tile}

检查是否处于indoor 方格状态。

- **参数**
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 坐标。
- **返回值**
    - 返回布尔值（`true` / `false`）。

<!-- ccb-lua-function:CcbPlatformEnvironmentQueries.is_night -->
#### `CcbPlatformEnvironmentQueries.is_night()` {#ccbplatformenvironmentqueries-is_night}

检查是否处于夜晚状态。

- **参数**
    - 无需传参
- **返回值**
    - 返回布尔值（`true` / `false`）。

<!-- ccb-lua-function:CcbPlatformEnvironmentQueries.is_outside -->
#### `CcbPlatformEnvironmentQueries.is_outside(position)` {#ccbplatformenvironmentqueries-is_outside}

检查是否处于室外状态。

- **参数**
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 坐标。
- **返回值**
    - 返回布尔值（`true` / `false`）。

<!-- ccb-lua-function:CcbPlatformEnvironmentQueries.is_passable -->
#### `CcbPlatformEnvironmentQueries.is_passable(position)` {#ccbplatformenvironmentqueries-is_passable}

检查是否处于`passable`状态。

- **参数**
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 坐标。
- **返回值**
    - 返回布尔值（`true` / `false`）。

<!-- ccb-lua-function:CcbPlatformEnvironmentQueries.line_of_sight -->
#### `CcbPlatformEnvironmentQueries.line_of_sight(from, to, range, with_fields)` {#ccbplatformenvironmentqueries-line_of_sight}

调用连线的视线。

- **参数**
    - `from`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 起始的地图坐标。
    - `to`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 到的地图坐标。
    - `range`（<code>number</code>）— 范围的数值。
    - `with_fields`（<code>boolean</code>，可选）— 是否开启带场。
- **返回值**
    - 返回布尔值（`true` / `false`）。

<!-- ccb-lua-function:CcbPlatformEnvironmentQueries.marlossify -->
#### `CcbPlatformEnvironmentQueries.marlossify(position)` {#ccbplatformenvironmentqueries-marlossify}

调用`marlossify`。

- **参数**
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 坐标。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbPlatformEnvironmentQueries.safe_mode_dangerous -->
#### `CcbPlatformEnvironmentQueries.safe_mode_dangerous(direction)` {#ccbplatformenvironmentqueries-safe_mode_dangerous}

调用安全模式危险。

- **参数**
    - `direction`（<code>string</code>）— 方向的名称或 ID。
- **返回值**
    - 返回布尔值（`true` / `false`）。

<!-- ccb-lua-function:CcbPlatformEnvironmentQueries.set_furniture -->
#### `CcbPlatformEnvironmentQueries.set_furniture(position, furniture_id, radius, square, avoid_creatures)` {#ccbplatformenvironmentqueries-set_furniture}

设置家具。

- **参数**
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 坐标。
    - `furniture_id`（<code>string</code>）— 家具 ID。
    - `radius`（<code>number</code>，可选）— 作用或搜索半径（格数）。
    - `square`（<code>boolean</code>，可选）— 是否开启方格。
    - `avoid_creatures`（<code>boolean</code>，可选）— 是否开启avoid 生物。
- **返回值**
    - 返回整数。

<!-- ccb-lua-function:CcbPlatformEnvironmentQueries.set_terrain -->
#### `CcbPlatformEnvironmentQueries.set_terrain(position, terrain_id, radius, square, avoid_creatures)` {#ccbplatformenvironmentqueries-set_terrain}

设置地形。

- **参数**
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 坐标。
    - `terrain_id`（<code>string</code>）— 地形 ID。
    - `radius`（<code>number</code>，可选）— 作用或搜索半径（格数）。
    - `square`（<code>boolean</code>，可选）— 是否开启方格。
    - `avoid_creatures`（<code>boolean</code>，可选）— 是否开启avoid 生物。
- **返回值**
    - 返回整数。

<!-- ccb-lua-function:CcbPlatformEnvironmentQueries.set_trap_area -->
#### `CcbPlatformEnvironmentQueries.set_trap_area(position, trap_id, radius, square)` {#ccbplatformenvironmentqueries-set_trap_area}

设置陷阱区域。

- **参数**
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 坐标。
    - `trap_id`（<code>string</code>）— 陷阱 ID。
    - `radius`（<code>number</code>，可选）— 作用或搜索半径（格数）。
    - `square`（<code>boolean</code>，可选）— 是否开启方格。
- **返回值**
    - 返回整数。

<!-- ccb-lua-function:CcbPlatformEnvironmentQueries.terrain_has_flag -->
#### `CcbPlatformEnvironmentQueries.terrain_has_flag(position, flag)` {#ccbplatformenvironmentqueries-terrain_has_flag}

调用地形是否拥有标记。

- **参数**
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 坐标。
    - `flag`（<code>string</code>）— 标志名。
- **返回值**
    - 返回布尔值（`true` / `false`）。

<!-- ccb-lua-function:CcbPlatformEnvironmentQueries.terrain_id -->
#### `CcbPlatformEnvironmentQueries.terrain_id(position)` {#ccbplatformenvironmentqueries-terrain_id}

调用地形 ID。

- **参数**
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 坐标。
- **返回值**
    - 返回字符串。

### CcbPlatformModQueries

<!-- ccb-lua-class:CcbPlatformModQueries -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16581</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16581)

用于描述平台 Mod queries的平台接口或数据结构。

**函数与方法 (3):**

<!-- ccb-lua-function:CcbPlatformModQueries.is_active_in_world -->
#### `CcbPlatformModQueries.is_active_in_world(mod_id)` {#ccbplatformmodqueries-is_active_in_world}

检查是否处于启用内世界状态。

- **参数**
    - `mod_id`（<code>string</code>）— 目标 Mod 的 ID。
- **返回值**
    - 返回布尔值（`true` / `false`）。

<!-- ccb-lua-function:CcbPlatformModQueries.is_loaded -->
#### `CcbPlatformModQueries.is_loaded(mod_id)` {#ccbplatformmodqueries-is_loaded}

检查是否处于已加载状态。

- **参数**
    - `mod_id`（<code>string</code>）— 目标 Mod 的 ID。
- **返回值**
    - 返回布尔值（`true` / `false`）。

<!-- ccb-lua-function:CcbPlatformModQueries.load_order -->
#### `CcbPlatformModQueries.load_order(id)` {#ccbplatformmodqueries-load_order}

调用加载顺序。

- **参数**
    - `id`（<code>string</code>）— 唯一 ID。
- **返回值**
    - 返回 `any` 对象。

### CcbPlatformStringPredicates

<!-- ccb-lua-class:CcbPlatformStringPredicates -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:20187</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20187)

用于描述平台字符串条件的平台接口或数据结构。

**函数与方法 (2):**

<!-- ccb-lua-function:CcbPlatformStringPredicates.all_equal -->
#### `CcbPlatformStringPredicates.all_equal(values)` {#ccbplatformstringpredicates-all_equal}

调用全部 equal。

- **参数**
    - `values`（<code>string[]</code>）— 数值列表。
- **返回值**
    - 返回布尔值（`true` / `false`）。

<!-- ccb-lua-function:CcbPlatformStringPredicates.any_equal -->
#### `CcbPlatformStringPredicates.any_equal(values)` {#ccbplatformstringpredicates-any_equal}

调用任意 equal。

- **参数**
    - `values`（<code>string[]</code>）— 数值列表。
- **返回值**
    - 返回布尔值（`true` / `false`）。

### CcbRegistryQuery

<!-- ccb-lua-class:CcbRegistryQuery -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:20816</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20816)

用于描述注册表查询的平台接口或数据结构。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | 偏移的数值。 |
| <code>limit?</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>query?</code> | <code>string</code> | 查询的名称或 ID。 |
| <code>details?</code> | <code>boolean</code> | 是否开启`details`。 |
| <code>order?</code> | <code>&quot;id&quot;&#124;&quot;native&quot;</code> | 对应顺序的配置项。 |

### CcbRegistryRawSnapshot

<!-- ccb-lua-class:CcbRegistryRawSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:20828</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20828) · **继承:** [<code>CcbRegistrySnapshot</code>](#ccbregistrysnapshot)

ccb 注册表 raw的只读状态快照。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

### CcbRegistrySnapshot

<!-- ccb-lua-class:CcbRegistrySnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:20823</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20823)

ccb 注册表的只读状态快照。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>kind</code> | <code>string</code> | 类型的名称或 ID。 |
| <code>name?</code> | <code>string</code> | 显示名称（或稳定名称）。 |
| <code>book_skill?</code> | <code>string</code> | 书籍技能的名称或 ID。 |

### CcbRegistryTypedSnapshot

<!-- ccb-lua-class:CcbRegistryTypedSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:20831</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20831) · **继承:** [<code>CcbRegistrySnapshot</code>](#ccbregistrysnapshot)

ccb 注册表 typed的只读状态快照。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 唯一标识 ID。 |
| <code>value</code> | <code>string</code> | 操作成功时返回的具体结果数据。 |
| <code>valid</code> | <code>true</code> | 对应是否有效的配置项。 |
| <code>detail_level</code> | <code>&quot;snapshot&quot;&#124;&quot;identity&quot;</code> | 对应detail 等级的配置项。 |

### CcbSoundAmbientOptions

<!-- ccb-lua-class:CcbSoundAmbientOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7706</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7706)

配置ccb 音效 ambient时传入的选项表。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>channel?</code> | <code>string</code> | `channel`的名称或 ID。 |
| <code>fade_in_ms?</code> | <code>integer</code> | fade 内 ms的数值。 |
| <code>pitch?</code> | <code>number</code> | `pitch`的数值。 |
| <code>loops?</code> | <code>integer</code> | `loops`的数值。 |

### CcbSoundPlayOptions

<!-- ccb-lua-class:CcbSoundPlayOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7701</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7701)

配置ccb 音效播放时传入的选项表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>angle_degrees?</code> | <code>number</code> | 角度 degrees的数值。 |
| <code>pitch_min?</code> | <code>number</code> | pitch 最小的数值。 |
| <code>pitch_max?</code> | <code>number</code> | pitch 最大的数值。 |

### CcbTimeSnapshot

<!-- ccb-lua-class:CcbTimeSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:20637</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20637)

ccb 时间的只读状态快照。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>turn</code> | <code>integer</code> | 回合的数值。 |
| <code>year</code> | <code>integer</code> | `year`的数值。 |
| <code>season_id</code> | <code>string</code> | 季节 ID。 |
| <code>season_name</code> | <code>string</code> | 季节名称。 |

### CcbVariableCopyResult

<!-- ccb-lua-class:CcbVariableCopyResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19118</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19118) · **继承:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

ccb 变量复制的返回结果表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>value?</code> | [<code>CcbVariableCopyValue</code>](#ccbvariablecopyvalue) | 操作成功时返回的具体结果数据。 |

### CcbVariableCopyValue

<!-- ccb-lua-class:CcbVariableCopyValue -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19114</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19114)

用于描述变量复制值的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>source_exists</code> | <code>boolean</code> | 是否开启来源是否存在。 |
| <code>destination_existed</code> | <code>boolean</code> | 是否开启目标位置 existed。 |

### CcbVariableMutationOptions

<!-- ccb-lua-class:CcbVariableMutationOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19105</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19105)

配置ccb 变量突变时传入的选项表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>include_before?</code> | <code>boolean</code> | 是否开启包含之前。 |

### CcbVariableNumberReadOptions

<!-- ccb-lua-class:CcbVariableNumberReadOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19199</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19199)

配置ccb 变量数值读取时传入的选项表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>strict?</code> | <code>boolean</code> | 是否开启严格模式。 |

### CcbVariableNumberReadResult

<!-- ccb-lua-class:CcbVariableNumberReadResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19196</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19196) · **继承:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

ccb 变量数值读取的返回结果表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>value?</code> | [<code>CcbVariableNumberReadValue</code>](#ccbvariablenumberreadvalue) | 操作成功时返回的具体结果数据。 |

### CcbVariableNumberReadValue

<!-- ccb-lua-class:CcbVariableNumberReadValue -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19192</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19192)

用于描述变量数值读取值的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>exists</code> | <code>boolean</code> | 控制是否存在。 |
| <code>value?</code> | <code>number</code> | 操作成功时返回的具体结果数据。 |

### CcbVariableReadResult

<!-- ccb-lua-class:CcbVariableReadResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19102</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19102) · **继承:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

ccb 变量读取的返回结果表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>value?</code> | [<code>CcbVariableReadValue</code>](#ccbvariablereadvalue) | 操作成功时返回的具体结果数据。 |

### CcbVariableReadValue

<!-- ccb-lua-class:CcbVariableReadValue -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19098</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19098)

用于描述变量读取值的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>exists</code> | <code>boolean</code> | 控制是否存在。 |
| <code>value?</code> | <code>any</code> | 操作成功时返回的具体结果数据。 |

### CcbVariableStringReadResult

<!-- ccb-lua-class:CcbVariableStringReadResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19167</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19167) · **继承:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

ccb 变量字符串读取的返回结果表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>value?</code> | [<code>CcbVariableStringReadValue</code>](#ccbvariablestringreadvalue) | 操作成功时返回的具体结果数据。 |

### CcbVariableStringReadValue

<!-- ccb-lua-class:CcbVariableStringReadValue -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19163</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19163)

用于描述变量字符串读取值的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>exists</code> | <code>boolean</code> | 控制是否存在。 |
| <code>value?</code> | <code>string</code> | 操作成功时返回的具体结果数据。 |

### CcbVariableTripointReadResult

<!-- ccb-lua-class:CcbVariableTripointReadResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19233</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19233) · **继承:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

ccb 变量三维坐标读取的返回结果表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>value?</code> | [<code>CcbVariableTripointReadValue</code>](#ccbvariabletripointreadvalue) | 操作成功时返回的具体结果数据。 |

### CcbVariableTripointReadValue

<!-- ccb-lua-class:CcbVariableTripointReadValue -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19229</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19229)

用于描述变量三维坐标读取值的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>exists</code> | <code>boolean</code> | 控制是否存在。 |
| <code>value?</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | 操作成功时返回的具体结果数据。 |
